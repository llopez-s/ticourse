"""Version 2 data beats: counters, bars and timelines that build up on their words."""

import json
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from cache import HERE, Cache
from compact import changes, compressed, split_progress
from font_store import fonts
from frames import schedule
from graphics import Artwork
from keys import sample
from layout import scene_score
from test_diagram import SPOKEN, WORD_FRAMES, at

import datos

CIFRA = {"kind": "cifra", "from": 0, "to": 72, "unit": "horas", "word": "cliente"}
BARRAS = {
    "kind": "barras",
    "unit": "h",
    "rows": [
        {"label": "Dos nueves", "value": 87.6, "word": "cliente"},
        {"label": "Tres nueves", "value": 8.76, "word": "hora", "color": "amber"},
    ],
}
LINEA = {
    "kind": "linea",
    "items": [
        {"label": "Alerta temprana", "when": "24 h", "word": "cliente", "at": 24},
        {"label": "Notificación", "when": "72 h", "word": "hora", "at": 72},
        {"label": "Informe final", "when": "1 mes", "word": "responde", "at": 720},
    ],
}


def without(data, *fields):
    return {k: v for k, v in data.items() if k not in fields}


def rows_of(data, *rows):
    return {**data, "rows": list(rows)}


def role(score, name):
    return sorted((r for r in score["items"] if r.get("role") == name), key=lambda r: (r["a"], r["x"]))


def body(score, until):
    """Text rows of the first beat under its headline."""
    return [r for r in score["items"] if r["kind"] == "text" and r["a"] < until and r["y"] > 250]


class Datos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def score(self, data, after=None, version=2, follow=None, **beat):
        n = 460 if after else 330
        cues = [{"id": "c1", "displayIndex": 0}, {"id": "c2", "displayIndex": 17}]
        take = {"id": "t", "display": SPOKEN, "cues": cues}
        clock = {
            "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 12, "wordFrames": WORD_FRAMES}],
            "think": [],
            "questions": [],
            "cues": {"c1": 5, **({"c2": after} if after else {})},
        }
        beats = [{"at": "c1", "big": "El plazo", "layout": "datos", "data": data, **beat}]
        if after:
            beats.append({"at": "c2", **(follow or {"big": "Vuelve la maqueta"})})
        sc = {"id": "s", "title": "La hora", "takes": [take], "art": {"modelId": "network", "beats": beats}}
        assets = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"CPD": [560, 512]}}}
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        try:
            return scene_score(self.art, sc, clock, assets, "opo", ["s"], version=version)
        finally:
            del self.art.pose_box

    def side(self, data=CIFRA, **extra):
        return self.score(data, **{"layout": "lateral", "style": "cifra", **extra})

    def fails(self, message, data, **extra):
        with self.assertRaisesRegex(ValueError, message) as caught:
            self.score(data, **extra)
        self.assertIn("El plazo", str(caught.exception))

    def reel(self, score):
        """The compact edit accepts the score: every interpolation frame is among the changes."""
        rest, _ = split_progress(score)
        frames = changes(rest)
        compressed(rest, frames, {})
        return set(frames)


class NumberTests(unittest.TestCase):
    def test_spanish_format(self):
        for value, decimals, text in (
            (0, 0, "0"), (72, 0, "72"), (999, 0, "999"), (1500, 0, "1 500"), (8760, 0, "8 760"),
            (10000000, 0, "10 000 000"), (0.95, 2, "0,95"), (99.9, 2, "99,90"), (1234.5, 1, "1 234,5"),
            (-5, 0, "−5"), (-0.0, 1, "0,0"),
        ):  # fmt: skip
            with self.subTest(value=value):
                self.assertEqual(datos.spanish(value, decimals), text)


class CounterTests(Datos):
    def test_counts_on_its_word_and_ends_exact(self):
        for data, last in (
            (CIFRA, "72"),
            ({**CIFRA, "from": 100, "to": 5}, "5"),
            ({**CIFRA, "from": 10000000, "to": 5}, "5"),
            ({**CIFRA, "to": 99.95, "unit": "%"}, "99,95 %"),
            ({**CIFRA, "from": -20, "to": 1500}, "1 500"),
        ):
            for score in (self.score(data), self.side(data)):
                with self.subTest(data=data, layout=score["beats"][0]["layout"]):
                    tally = role(score, "tally")
                    f = at("cliente")
                    self.assertEqual([r["a"] for r in tally], list(range(f, f + 21, 2)))
                    self.assertTrue(all(u["b"] == v["a"] for u, v in zip(tally, tally[1:])))
                    self.assertEqual(tally[-1]["text"], last)
                    self.assertNotIn(last, [r["text"] for r in tally[:-1]])
                    self.assertEqual(tally[-1]["b"], score["duration"])
                    # One size and one edge for every figure: the digits do not jump.
                    self.assertEqual(len({(r["size"], r["x"], r["y"], r["align"], r["font"]) for r in tally}), 1)
                    self.assertEqual(tally[0]["font"], "Cifras")
                    # Every frame of the rise, and every figure after it, is a state of its own.
                    self.assertTrue({*range(f, f + 9), *(r["a"] for r in tally)} <= self.reel(score))

    def test_alone_on_the_screen_it_never_dims_while_it_counts(self):
        # The screen would go empty between two data steps, so the figure enters lit: all of it, not its first rows.
        words = SPOKEN.split()
        follow = {"big": "Se cuentan", "layout": "datos", "data": {**CIFRA, "word": words[17].strip(".,:;¿?")}}
        score = self.score(BARRAS, after=WORD_FRAMES[17], follow=follow)
        tally = role(score, "tally")
        light = [sample(r, f)[3] for r in tally for f in range(r["a"], r["b"])]
        first = tally[0]["a"]
        self.assertEqual(light[0], 1, first)
        self.assertEqual({*light}, {1})

    def test_moves_towards_the_value_and_never_past_it(self):
        def number(row):
            return float(row["text"].replace("−", "-").replace(" ", "").replace(",", "."))

        for start, stop in ((0, 8760), (8760, 0), (0, 3), (3, 0), (0, 1), (0.5, 0.95)):
            with self.subTest(start=start, stop=stop):
                tally = role(self.score({**CIFRA, "from": start, "to": stop}), "tally")
                values = [number(r) for r in tally]
                self.assertEqual(values, sorted(values, reverse=start > stop))
                self.assertEqual(len(set(values)), len(values))  # repeated figures share one row
                self.assertEqual((values[0], values[-1]), (start, stop))
                self.assertEqual(tally[-1]["a"], at("cliente") + 20)

    def test_only_the_headline_before_the_word(self):
        score = self.score({**CIFRA, "note": "Desde que se conoce la brecha"}, after=340)
        early = [r for r in score["items"] if r["kind"] == "text" and r["y"] > 150 and r["a"] < at("cliente")]
        self.assertEqual([r["text"] for r in early], ["El plazo"])
        (unit,) = [r for r in score["items"] if r["name"] == "horas"]
        self.assertEqual(unit["a"], at("cliente"))
        self.assertEqual((unit["b"], unit["keys"][-1][4]), (340, 0))  # leaves with its beat
        # The largest label holds the picture until the cut to the model (layout.bridge).
        last = role(score, "tally")[-1]
        self.assertEqual((last["b"], last["keys"][-1][0]), (340, 339))

    def test_a_long_wait_with_only_the_headline_is_rejected(self):
        with patch.object(datos, "EMPTY", at("cliente")):
            self.score(CIFRA)
        with patch.object(datos, "EMPTY", at("cliente") - 1):
            with self.assertRaisesRegex(ValueError, "solo con el titular"):
                self.score(CIFRA)
        # «sin escala» is on screen from the start and says nothing by itself.
        unscaled = {**LINEA, "items": [{k: v for k, v in item.items() if k != "at"} for item in LINEA["items"]]}
        for data in (BARRAS, LINEA, unscaled):
            with self.subTest(data=data), patch.object(datos, "EMPTY", 5):
                with self.assertRaisesRegex(ValueError, "solo con el titular"):
                    self.score(data)

    def test_short_unit_stays_beside_the_figure(self):
        self.assertTrue(all(r["text"].endswith(" %") for r in role(self.score({**CIFRA, "unit": "%"}), "tally")))

    def test_lateral_column(self):
        data = {**CIFRA, "to": 10000000, "unit": "euros"}
        score = self.side(data, big="La multa máxima por no notificar", detail="O el dos por ciento de lo que factura")
        self.assertTrue([r for r in score["items"] if r["kind"] == "model"])
        rows = body(score, 330)
        self.assertTrue(all(80 <= r["box"][0] and r["box"][2] <= 912 for r in rows))
        self.assertTrue(all(270 <= r["box"][1] and r["box"][3] <= 850 for r in rows))
        self.assertIn("O el dos", " ".join(r["text"] for r in rows))
        for start in (1, 10000000):
            last = role(self.side({**CIFRA, "from": start, "to": 5}), "tally")[-1]
            ink = self.art.face("Cifras", last["size"]).getbbox(last["text"])[0]
            self.assertAlmostEqual(last["box"][0] + ink, 108, delta=2)  # flush with the headline

    def test_lateral_leaves_with_its_beat(self):
        last = role(self.side(after=340), "tally")[-1]
        self.assertEqual((last["b"], last["keys"][-1][4]), (340, 0))

    def test_errors(self):
        for value in ("72", "1.500", "0,95", "8 760", True, None, float("nan"), float("inf"), [1]):
            with self.subTest(value=value):
                self.fails("Número no válido.*to", {**CIFRA, "to": value})
        self.fails("Número no válido.*from", {**CIFRA, "from": "0"})
        self.fails("Número demasiado grande", {**CIFRA, "to": 1e15})
        self.fails("decimals va de 0 a 3", {**CIFRA, "decimals": 4})
        self.fails("decimals va de 0 a 3", {**CIFRA, "decimals": True})
        self.fails("0,95.*necesita 2 decimales", {**CIFRA, "to": 0.95, "decimals": 1})
        self.fails("necesita 4 decimales", {**CIFRA, "to": 0.0001})
        self.fails("empieza y acaba en el mismo valor", {**CIFRA, "from": 72})
        self.fails("Falta la unidad", without(CIFRA, "unit"))
        self.fails("Falta la palabra", without(CIFRA, "word"))
        self.fails("No se encuentra", {**CIFRA, "word": "ausente"})
        self.fails("Campo desconocido.*sube", {**CIFRA, "sube": 1})
        self.fails("Entra sin tiempo.*cifra", CIFRA, after=70)
        self.fails("Entra sin tiempo.*cifra", CIFRA, after=70, layout="lateral", style="cifra")
        self.fails("detail o note", {**CIFRA, "note": "a"}, layout="lateral", style="cifra", detail="b")


class ReadableTests(Datos):
    def test_the_final_check_reads_the_figure_where_the_count_stops_and_no_other(self):
        for score in (self.score(CIFRA), self.side()):
            tl = dict(
                scenes=[{"id": score["id"], "from": 0, "durationInFrames": score["duration"]}],
                cues=score["markers"],
                questions=[],
            )
            text = schedule(dict(scenes=[score]), tl)[0]
            read = [(row, at) for at, rows in text.items() for row in rows]
            self.assertEqual([row["text"] for row, _ in read if row.get("role") == "tally"], ["72"])
            for row, at in read:
                alpha = sample(row, at)[3] if row.get("keys") else 1
                self.assertGreater(alpha, 0.9, row["text"])


class BarTests(Datos):
    def bars(self, score):
        return [r for r in role(score, "bar") if not r.get("grow")]

    def test_bars_are_proportional_and_grow_on_their_words(self):
        rows = [
            {"label": f"Opción {i}", "value": v, "word": w}
            for i, (v, w) in enumerate(zip((100, 50, 25, 12.5, 4), ("cliente", "la", "hora", "al", "que")))
        ]
        for count in range(2, 6):
            with self.subTest(count=count):
                score = self.score(rows_of(BARRAS, *rows[:count]), after=340)
                bars = self.bars(score)
                widths = [r["width"] for r in bars]
                for row, width in zip(rows, widths):
                    self.assertAlmostEqual(width / widths[0], row["value"] / 100, delta=0.001)
                self.assertEqual(len({r["x"] - r["width"] / 2 for r in bars}), 1)  # one zero for all
                growing = [r for r in role(score, "bar") if r.get("grow")]
                self.assertEqual([r["a"] for r in growing], [at(r["word"]) for r in rows[:count]])
                self.assertEqual([(r["b"], r["path"]) for r in growing], [(r["a"], r["path"]) for r in bars])
                self.assertTrue(all(r["keys"][-1][4] == 0 for r in bars))
                self.assertTrue(all(270 <= r["box"][1] and r["box"][3] <= 850 for r in body(score, 340)))
                self.reel(score)

    def test_the_value_rides_on_the_tip(self):
        score = self.score(BARRAS)
        for value, bar in zip(role(score, "bar-value"), [r for r in role(score, "bar") if r.get("grow")]):
            left = bar["x"] - bar["width"] / 2
            for f in range(bar["a"], bar["b"]):
                tip = left + bar["width"] * (f - bar["a"]) / bar["grow"]
                self.assertAlmostEqual(sample(value, f)[0] - tip, 24, delta=1)
        self.assertEqual([r["text"] for r in role(score, "bar-value")], ["87,6 h", "8,76 h"])

    def test_max_fixes_the_scale(self):
        score = self.score({**BARRAS, "unit": "%", "max": 100})
        tracks = role(score, "bar-track")
        self.assertEqual(len(tracks), 2)
        for bar, row in zip(self.bars(score), BARRAS["rows"]):
            self.assertAlmostEqual(bar["width"] / tracks[0]["width"], row["value"] / 100, delta=0.001)
        self.fails("max.*menor que la barra «Dos nueves»", {**BARRAS, "max": 50})
        self.fails("Número no válido.*max", {**BARRAS, "max": "100"})

    def test_six_pixels(self):
        def pair(small):
            return rows_of(BARRAS, {**BARRAS["rows"][0], "value": 1000}, {**BARRAS["rows"][1], "value": small})

        full = self.bars(self.score(pair(500)))[0]["width"]
        self.assertEqual(self.bars(self.score(pair(round(6010 / full, 3))))[1]["width"], 6)
        for small in (round(5900 / full, 3), 0):
            self.fails("«Tres nueves» mide menos de 6 px.*otra imagen", pair(small))

    def test_errors(self):
        one, two = BARRAS["rows"]
        self.fails("de 2 a 5 barras", rows_of(BARRAS, one))
        self.fails("de 2 a 5 barras", rows_of(BARRAS, *[one] * 6))
        self.fails("de 2 a 5 barras", {**BARRAS, "rows": "x"})
        self.fails("Número no válido.*barra «Tres nueves»", rows_of(BARRAS, one, {**two, "value": "8,76"}))
        self.fails("no puede ser negativo.*Tres nueves", rows_of(BARRAS, one, {**two, "value": -1}))
        self.fails("Color de barra desconocido", rows_of(BARRAS, one, {**two, "color": "rojo"}))
        self.fails("Color de barra desconocido", rows_of(BARRAS, one, {**two, "color": ["cyan"]}))
        self.fails("Falta el rótulo", rows_of(BARRAS, one, without(two, "label")))
        self.fails("Falta la palabra.*Tres nueves", rows_of(BARRAS, one, without(two, "word")))
        self.fails("Falta la unidad", without(BARRAS, "unit"))
        self.fails("Entra sin tiempo.*barra «Tres nueves»", BARRAS, after=125)
        self.fails("no dejan sitio a las barras", {**BARRAS, "unit": "solicitudes atendidas por minuto"})


class TimelineTests(Datos):
    def test_the_point_reaches_each_stop_twelve_frames_after_its_word(self):
        score = self.score(LINEA, after=340)
        (point,) = role(score, "line-point")
        stops = role(score, "line-stop")
        self.assertEqual(len(stops), 3)
        for item, stop in zip(LINEA["items"], stops):
            f = at(item["word"])
            self.assertEqual(stop["a"], f + 12)
            self.assertAlmostEqual(sample(point, f + 12)[0], stop["x"], delta=0.01)
        self.assertLess(sample(point, at("cliente"))[0], stops[0]["x"])
        # The line is painted right behind the point, on every frame of the way.
        drawn = [r for r in role(score, "line-done") if r.get("grow")]
        self.assertEqual(len(drawn), 3)
        for row in drawn:
            self.assertEqual(row["grow"], 12)
            for f in range(row["a"], row["b"]):
                tip = row["x"] - row["width"] / 2 + row["width"] * (f - row["a"]) / 12
                self.assertAlmostEqual(sample(point, f)[0], tip, delta=1)
        self.reel(score)

    def test_distances(self):
        xs = [r["x"] for r in role(self.score(LINEA), "line-stop")]
        self.assertAlmostEqual((xs[1] - xs[0]) / (xs[2] - xs[0]), 48 / 696, delta=0.001)
        plain = {**LINEA, "items": [without(i, "at") for i in LINEA["items"]]}
        score = self.score(plain)
        xs = [r["x"] for r in role(score, "line-stop")]
        self.assertAlmostEqual(xs[1] - xs[0], xs[2] - xs[1], delta=1)
        texts = [[r["text"] for r in s["items"] if r["kind"] == "text"] for s in (score, self.score(LINEA))]
        self.assertEqual(["sin escala" in t for t in texts], [True, False])

    def test_two_to_five_stops(self):
        words = ("cliente", "la", "hora", "servidor", "responde")
        labels = ("Detección", "Aviso a la dirección", "Contención", "Recuperación", "Lecciones aprendidas")
        items = [{"label": t, "when": f"Día {i + 1}", "word": w} for i, (t, w) in enumerate(zip(labels, words))]
        for count in range(2, 6):
            for scale in (False, True):
                with self.subTest(count=count, scale=scale):
                    rows = [{**r, **({"at": i * i + i} if scale else {})} for i, r in enumerate(items[:count])]
                    score = self.score({"kind": "linea", "items": rows}, after=340)
                    self.assertTrue(all(270 <= r["box"][1] and r["box"][3] <= 850 for r in body(score, 340)))
                    names = [r for r in body(score, 340) if r["role"].startswith("line-label")]
                    self.assertEqual(len({r["size"] for r in names}), 1)
                    self.reel(score)

    def test_errors(self):
        one, two, three = LINEA["items"]

        def items(*rows):
            return {"kind": "linea", "items": list(rows)}

        self.fails("de 2 a 5 hitos", items(one))
        self.fails("at en todos los hitos o en ninguno", items(one, without(two, "at"), three))
        self.fails("Número no válido.*at.*Notificación", items(one, {**two, "at": "72"}))
        self.fails("en orden", items(one, {**two, "at": 24}))
        self.fails("Falta cuándo", items(one, without(two, "when")))
        self.fails("Falta el rótulo", items(one, without(two, "label")))
        self.fails("Falta la palabra", items(one, without(two, "word")))
        self.fails("sin tiempo para llegar.*«Alerta temprana».*«Notificación»", items(one, {**two, "word": "cliente"}))
        self.fails("sin tiempo para llegar", items({**one, "word": "hora"}, {**two, "word": "cliente"}))
        self.fails("demasiado juntos", items(one, {**two, "at": 25}, {**three, "at": 9000}))
        self.fails("Entra sin tiempo.*hito «Informe final»", LINEA, after=210)


class BeatTests(Datos):
    def test_beats_without_data_are_untouched(self):
        beat = {"at": "c1", "big": "A", "emphasis": []}
        self.assertIs(datos.bind(beat, None), beat)

    def test_pairing(self):
        self.fails("Falta data", None)
        self.fails("Falta data", None, layout="lateral", style="cifra")
        self.fails("«datos».*«cifra»", CIFRA, layout="lateral")
        self.fails("Solo la cifra", BARRAS, layout="lateral", style="cifra")
        self.fails("Dato desconocido.*tarta.*cifra, barras, linea", {"kind": "tarta"})
        self.fails("Dato desconocido", [1])
        self.fails("necesita la marca", CIFRA, at=None)

    def test_the_first_word_may_open_the_beat(self):
        # A model beat before it, and the data's word on the very first frame of the beat.
        f = at("cliente")
        for data in (CIFRA, BARRAS, LINEA):
            with self.subTest(kind=data["kind"]):
                score = self.score(data, word="cliente", after=340)
                self.assertEqual([b["a"] for b in score["beats"]], [0, f, 340])
                self.reel(score)
        (point,) = role(score, "line-point")
        self.assertEqual((point["a"], sample(point, f)[3], sample(point, f + 12)[3]), (f, 0, 1))

    def test_no_model_and_same_score_from_json(self):
        for data in (CIFRA, BARRAS, LINEA):
            score = self.score(data)
            self.assertFalse([r for r in score["items"] if r["kind"] == "model"])
            json.dumps(score)
            self.assertEqual(score["items"], self.score(json.loads(json.dumps(data)))["items"])


if __name__ == "__main__":
    unittest.main()
