"""Version 2 text with intent: marks over the key words, entrances and rows on their words. All optional."""

import copy
import json
import tempfile
import unittest
from types import SimpleNamespace

from PIL import Image

import emphasis
from cache import HERE, Cache
from compact import changes, compressed, identity
from emphasis import FRAMES, HOLD, OUT, SIDE, STAGGER, bind, spot, whole_words
from font_store import fonts
from graphics import AMBER, Artwork, DARK
from keys import sample
from layout import Board, contrast, scene_score
from test_transitions import Montage

SPOKEN = "El paquete sale de la sede pasa por el switch y llega al centro"
WORD_FRAMES = [20, 30, 60, 70, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280]
ASSETS = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"CPD": [750, 550]}}}
STEPS = [["Pedir", "El cliente pregunta"], ["Resolver", "El servidor busca"], ["Responder", "Vuelve la dirección"]]


def rgb(color):
    return tuple(bytes.fromhex(color[1:]))


def marks(score):
    return [r for r in score["items"] if r.get("role") == "emphasis"]


def label(score, text, a=None):
    return next(r for r in score["items"] if r["kind"] == "text" and r["text"] == text and a in (None, r["a"]))


def entered(row):
    """(first frame of the movement, frame at rest) of a label."""
    keys = row["keys"]
    moving = next(i for i in range(1, len(keys)) if keys[i][1:] != keys[0][1:])
    return keys[moving - 1][0], keys[moving][0]


class Media(dict):
    def __missing__(self, name):
        return "x"


class Emphasis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def beats(self, *steps, n=600, version=2, second=200, collect_only=False):
        cues = [{"id": "c1", "displayIndex": 0}, {"id": "c2", "displayIndex": 9}]
        clock = {
            "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 12, "wordFrames": WORD_FRAMES}],
            "think": [],
            "questions": [],
            "cues": {"c1": 5, "c2": second},
        }
        take = {"id": "t", "display": SPOKEN, "cues": cues}
        sc = {"id": "s", "title": "El tiempo", "takes": [take], "art": {"modelId": "network", "beats": list(steps)}}
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        try:
            return scene_score(self.art, sc, clock, ASSETS, "opo", ["s"], version=version, collect_only=collect_only)
        finally:
            del self.art.pose_box

    def score(self, *items, big="Diez días", detail="El plazo son diez días hábiles", then=0, n=600, **beat):
        """One beat, or two if `then` gives the frame of the second."""
        step = {"at": "c1", "big": big, "detail": detail, **beat}
        if items:
            step["emphasis"] = list(items)
        return self.beats(step, *([{"at": "c2", "big": "Otra cosa"}] if then else []), n=n, second=then or 200)

    def fails(self, message, *items, **beat):
        with self.assertRaisesRegex(ValueError, message):
            self.score(*items, **beat)

    def image(self, row):
        return Image.open(self.art.media[row["path"]]).convert("RGBA")


def mark(text="diez días", kind="subraya", word="sede", **extra):
    return {"text": text, "as": kind, "word": word, **extra}


class MarkTests(Emphasis):
    def test_every_mark_starts_on_its_word_and_stays(self):
        for kind, frames in FRAMES.items():
            with self.subTest(kind=kind):
                rows = marks(self.score(mark(kind=kind)))
                self.assertEqual(rows[0]["a"], 120)
                self.assertEqual(rows[-1]["b"], 600)
                self.assertEqual({r["b"] for r in rows[:-1]} - {r["a"] for r in rows}, set())  # no gap
                self.assertLessEqual(rows[-1]["a"], 120 + frames)
                self.assertNotIn("keys", rows[-1])  # the scene ends with it: a cut, no fade
                for row in rows:
                    self.assertTrue(row["name"].endswith("diez días"))
                    size = self.image(row).size
                    self.assertEqual(size[0], row["width"])
                    self.assertEqual([v % 2 for v in size], [0, 0])
                    self.assertEqual((row["x"] % 1, row["y"] % 1), (0, 0))  # whole pixels

    def test_the_mark_sits_on_its_words(self):
        for kind in FRAMES:
            with self.subTest(kind=kind):
                score = self.score(mark(kind=kind))
                row = label(score, "El plazo son diez días hábiles")
                left, right, base = spot(SimpleNamespace(art=self.art), row, 13, "diez días")
                last = marks(score)[-1]
                x0, x1 = last["x"] - last["width"] / 2, last["x"] + last["width"] / 2
                h = self.image(last).height
                y0, y1 = last["y"] - h / 2, last["y"] + h / 2
                space = self.art.face("Medio", 1000).getlength(" ") * row["size"] / 1000
                if kind in ("subraya", "tacha"):
                    self.assertAlmostEqual(x0, left, delta=1.5)
                    self.assertAlmostEqual(x1, right, delta=1.5)
                else:
                    self.assertTrue(left - space / 2 - 2 <= x0 < left and right < x1 <= right + space / 2 + 2)
                    self.assertLess(y0, base - 0.73 * row["size"])
                    self.assertGreater(y1, base + 0.2 * row["size"])
                if kind == "subraya":
                    self.assertGreater(y0, base)
                if kind == "tacha":
                    self.assertTrue(base - 0.4 * row["size"] < y0 < y1 < base)

    def test_position_follows_the_alignment(self):
        face = self.art.face("Medio", 1000)
        row = dict(text="uno dos tres", font="Medio", size=50, x=900, y=300)
        board = SimpleNamespace(art=self.art)
        whole = face.getlength("uno dos tres") * 0.05
        before = face.getlength("uno ") * 0.05
        for align, start in (("LEFT", 900), ("CENTER", 900 - whole / 2), ("RIGHT", 900 - whole)):
            left, right, base = spot(board, {**row, "align": align}, 4, "dos")
            self.assertAlmostEqual(left, start + before, delta=0.01)
            self.assertAlmostEqual(right, start + face.getlength("uno dos") * 0.05, delta=0.01)
            self.assertAlmostEqual(base, 317.5)

    def test_underline_and_strike_grow_from_the_left(self):
        for kind in ("subraya", "tacha"):
            with self.subTest(kind=kind):
                growing, whole = marks(self.score(mark(kind=kind)))
                self.assertEqual(growing["grow"], 9)
                self.assertEqual((growing["a"], growing["b"], whole["a"]), (120, 130, 130))
                self.assertEqual(growing["path"], whole["path"])
        self.assertEqual(self.image(whole).getpixel((whole["width"] // 2, 3))[:3], rgb(emphasis.CORAL))

    def test_the_plate_covers_the_words_in_dark_ink_with_contrast(self):
        self.assertGreaterEqual(contrast(DARK, AMBER), 4.5)
        score = self.score(mark(kind="marca"))
        rows = marks(score)
        row = label(score, "El plazo son diez días hábiles")
        self.assertTrue(all(r["ch"] > t["ch"] for r in rows for t in score["items"] if t["kind"] == "text"))
        full = self.image(rows[-1])
        self.assertEqual(full.getpixel((full.width // 2, 2)), (*rgb(AMBER), 255))
        colors = {color: n for n, color in full.getcolors(full.width * full.height)}
        self.assertGreater(colors[(*rgb(DARK), 255)], 300)
        # Opaque wherever the label has ink: nothing of the white words shows through.
        left, _, base = spot(SimpleNamespace(art=self.art), row, 13, "diez días")
        x0, y0 = rows[-1]["x"] - full.width / 2, rows[-1]["y"] - full.height / 2
        mask = self.art.face("Medio", row["size"]).getbbox("diez días", anchor="ls")
        for x in range(round(left + mask[0]), round(left + mask[2])):
            for y in (round(base + mask[1]), round(base), round(base + mask[3]) - 1):
                self.assertEqual(full.getpixel((int(x - x0), int(y - y0)))[3], 255)
        # It is uncovered from the left, a bit more on every frame.
        solid = [self.image(r).getchannel("A").getbbox() for r in rows]
        widths = [b[2] for b in solid]
        self.assertEqual(widths, sorted(set(widths)))
        self.assertEqual(widths[-1], full.width)
        self.assertLessEqual({b[0] for b in solid}, {0, 1, 2, 3})

    def test_the_frame_draws_itself_around_the_words(self):
        rows = marks(self.score(mark(kind="recuadra")))
        self.assertEqual(len(rows), 14)
        amount = [sum(self.image(r).getchannel("A").histogram()[129:]) for r in rows]
        self.assertEqual(amount, sorted(set(amount)))
        full = self.image(rows[-1])
        w, h = full.size
        for point in ((w // 2, 1), (w // 2, h - 2), (1, h // 2), (w - 2, h // 2)):
            self.assertGreater(full.getpixel(point)[3], 200)
        self.assertEqual(full.getpixel((w // 2, h // 2))[3], 0)

    def test_the_accent_follows_the_beat(self):
        colors = []
        for style in ("normal", "warning"):
            last = marks(self.score(mark(kind="subraya"), style=style))[-1]
            colors.append(self.image(last).getpixel((last["width"] // 2, 3))[:3])
        self.assertEqual(colors, [rgb(emphasis.CYAN), rgb(AMBER)])

    def test_marks_leave_with_their_label(self):
        for kind in FRAMES:
            with self.subTest(kind=kind):
                score = self.score(mark(kind=kind, word="paquete"), then=200)
                last = marks(score)[-1]
                row = label(score, "El plazo son diez días hábiles")
                self.assertEqual(last["b"], 200)
                for f in range(190, 200):
                    self.assertAlmostEqual(sample(last, f)[3], sample(row, f)[3], delta=1e-3)
                    self.assertEqual(sample(last, f)[:3], (last["x"], last["y"], 1))

    def test_a_label_cut_by_the_bridge_takes_its_mark_with_it(self):
        """layout.bridge keeps a lone headline opaque: it slides in without a fade and leaves by a cut."""
        for last, fades in ((1, False), (0, True)):
            board = Board(self.art, "x", 400)
            board.text(0, 200, 110, 220, "Diez días", 52, 1700, font="Titulo")
            row = board.items[0]
            row["keys"] = [[0, 110, 188, 1, 1], [10, 110, 220, 1, 1], [192, 110, 220, 1, 1], [199, 110, 220, 1, last]]
            data = {"big": "Diez días", "emphasis": [mark("Diez días", "marca")], "emphasisTimed": [4]}
            emphasis.place(board, [dict(data=data, a=0, b=200, rows=(0, 1))])
            self.assertEqual(board.items[1]["a"], 10)  # opaque from the start, but at rest only here
            self.assertEqual("keys" in board.items[-1], fades)
            self.assertEqual(board.items[-1]["b"], 200)

    def test_a_word_during_the_entrance_waits_for_the_label(self):
        def first(word, **extra):
            step = {"at": "c2", "big": "Llega", "detail": "Un plazo de diez días", **extra}
            step["emphasis"] = [mark(word=word)]
            score = self.beats({"at": "c1", "big": "Antes"}, step)
            row = label(score, "Un plazo de diez días")
            return marks(score)[0]["a"], entered(row)[1]

        self.assertEqual(first("switch"), (210, 210))
        self.assertEqual(first("y")[0], 220)
        start, settled = first("switch", enter="escalonada")
        self.assertEqual(start, settled)
        self.assertGreater(start, 210)

    def test_every_composition(self):
        second = {"second": {"label": "Otra parte", "pose": 3}}
        nodes = [{"id": "a", "label": "Uno", "color": "cyan", "word": "paquete"},
                 {"id": "b", "label": "Dos", "color": "amber", "word": "sale"}]  # fmt: skip
        drawn = dict(style="diagram", arrange="linea", nodes=nodes, edges=[], detail=None)
        cases = {
            "lateral": {},
            "protagonista": {"layout": "protagonista"},
            "doble": {"layout": "doble", **second},
            "diagrama": {"layout": "diagrama", **drawn},
        }
        for name, extra in cases.items():
            for kind in FRAMES:
                with self.subTest(layout=name, kind=kind):
                    texts = ["Diez días"] if name == "diagrama" else ["Diez días", "diez días"]
                    for text in texts:
                        last = marks(self.score(mark(text, kind), n=400, **extra))[-1]
                        self.assertEqual(last["b"], 400)

    def test_the_headline_of_a_data_beat(self):
        data = {"kind": "cifra", "from": 0, "to": 10, "unit": "días", "word": "sale"}
        for kind in FRAMES:
            with self.subTest(kind=kind):
                rows = marks(self.score(mark("Diez días", kind), n=400, detail=None, layout="datos", data=data))
                self.assertEqual((rows[0]["a"], rows[-1]["b"]), (120, 400))

    def test_marks_on_the_other_styles(self):
        steps = dict(style="steps", rows=STEPS, detail=None)
        self.assertTrue(marks(self.score(mark("servidor", "marca"), **steps)))
        formula = dict(style="formula", detail="Tiempo activo", top="8 700 h", bottom="8 760 h", result="99,3 %")
        self.assertTrue(marks(self.score(mark("8 760 h", "recuadra"), **formula)))
        self.assertTrue(marks(self.score(mark("99,3 %", "marca"), **formula)))

    def test_two_marks_in_one_beat(self):
        score = self.score(mark("Diez días", "marca"), mark("hábiles", "tacha", "pasa"))
        self.assertEqual({r["name"] for r in marks(score)}, {"Énfasis · Diez días", "Énfasis · hábiles"})
        for a in marks(score):
            for b in marks(score):
                if a is not b and a["ch"] == b["ch"]:
                    self.assertTrue(a["b"] <= b["a"] or b["b"] <= a["a"])

    def test_the_box_takes_the_punctuation_stuck_to_the_words(self):
        plain = marks(self.score(mark("días", "marca"), big="Plazo", detail="Son diez días hábiles"))[-1]
        comma = marks(self.score(mark("días", "marca"), big="Plazo", detail="Son diez días, hábiles"))[-1]
        self.assertGreater(comma["width"], plain["width"] + 5)
        plain = marks(self.score(mark("días"), big="Plazo", detail="Son diez días hábiles"))[-1]
        comma = marks(self.score(mark("días"), big="Plazo", detail="Son diez días, hábiles"))[-1]
        self.assertEqual(comma["width"], plain["width"])

    def test_nothing_happens_twice_and_the_design_is_not_touched(self):
        beat = {"at": "c1", "big": "Diez días", "emphasis": [mark("Diez días", "marca")], "enter": "lado"}
        before = copy.deepcopy(beat)
        first = self.beats(beat)
        self.assertEqual(json.dumps(first), json.dumps(self.beats(beat)))
        self.assertEqual(beat, before)

    def test_the_compact_edit_keeps_every_state(self):
        for kind in FRAMES:
            with self.subTest(kind=kind):
                score = self.score(mark(kind=kind, word="paquete"), then=200)
                frames = changes(score)
                self.assertTrue(compressed(score, frames, {})["scores"][0]["items"])
                self.assertTrue(set(range(30, 30 + FRAMES[kind])) <= set(frames))
                seen = {identity(score, f, Media(), "r") for f in range(30, 30 + FRAMES[kind])}
                self.assertEqual(len(seen), FRAMES[kind])


class MarkErrors(Emphasis):
    def test_what_a_mark_says(self):
        self.fails("Énfasis desconocido · negrita · usa subraya, tacha, marca, recuadra · paso «Diez días»", mark(kind="negrita"))
        self.fails("Énfasis desconocido · None", {"text": "diez días", "word": "sede"})
        self.fails("Énfasis desconocido", mark(kind=["marca"]))
        self.fails("Un énfasis necesita su texto", mark(text=" "))
        self.fails("Falta la palabra · énfasis diez días", mark(word=None))
        self.fails("Campo de énfasis desconocido · color · diez días", mark(color="amber"))
        self.fails("Como mucho 2 énfasis por paso", mark(), mark(), mark())
        self.fails("emphasis es una lista", emphasis=mark())
        self.fails("emphasis es una lista", emphasis=["diez días"])
        self.fails("No se encuentra jamás desde c1 · paso «Diez días»", mark(word="jamás"))
        with self.assertRaisesRegex(ValueError, "Falta la marca «at» del paso · énfasis diez"):
            bind({"big": "Diez", "emphasis": [mark("diez")]}, lambda word: 0)

    def test_where_the_words_are(self):
        self.fails("no está en los rótulos del paso · veinte días · paso «Diez días»", mark("veinte días"))
        self.fails("aparece 2 veces en el paso · días", mark("días"))
        self.fails("aparece 2 veces en el paso · diez", mark("diez"), big="Plazo", detail="De diez en diez")
        self.fails("corta una palabra · hábil", mark("hábil"))
        self.fails("corta una palabra · 10.20", mark("10.20"), detail="La red 10.20.72.0")
        long = "Cada una de las medidas de seguridad del Consorcio de Arcedo"
        lines = [r["text"] for r in self.score(detail=long)["items"] if r["kind"] == "text" and r["text"] in long]
        self.assertEqual(len(lines), 2)
        across = lines[0].split()[-1] + " " + lines[1].split()[0]
        self.fails("partido en dos líneas · " + across, mark(across), detail=long)
        self.assertTrue(marks(self.score(mark(lines[1].split()[-1], "marca"), detail=long)))

    def test_when_the_word_comes(self):
        self.fails("Palabra fuera del paso · switch", mark(word="switch"), then=200)
        self.fails("Énfasis sin tiempo antes de acabar el paso · diez días", mark(word="por"), then=180)
        # The last word that still leaves room: drawn, half a second on screen and the fade.
        for kind, frames in FRAMES.items():
            limit = 200 - 1 - OUT - HOLD - frames
            draw = lambda f: self.beats(  # noqa: E731
                {"at": "c1", "big": "Diez días", "emphasis": [mark("Diez días", kind, "por")]},
                {"at": "c2", "big": "Otra"}, second=200 + 160 - f, n=700,
            )  # fmt: skip
            self.assertTrue(marks(draw(limit)))
            with self.assertRaisesRegex(ValueError, "Énfasis sin tiempo"):
                draw(limit + 1)
        late = dict(style="steps", rows=STEPS, detail=None, rowCues={"3": "centro"})
        self.fails("llega antes que su rótulo · Responder", mark("Responder", word="sede"), **late)

    def test_two_marks_never_meet(self):
        self.fails("Se pisan dos énfasis · diez días · diez", mark("diez", "marca"), mark("diez días", "recuadra"))
        self.fails("Se pisan dos énfasis", mark("Diez días", "marca"), mark("Diez días", "recuadra"))
        self.assertTrue(marks(self.score(mark("diez", "marca"), mark("días", "marca"), big="Plazo")))

    def test_only_version_2(self):
        for extra in ({"emphasis": [mark("Uno")]}, {"enter": "lado"}):
            with self.assertRaisesRegex(ValueError, "exige la versión 2"):
                self.beats({"at": "c1", "big": "Uno", **extra}, version=1)

    def test_whole_words(self):
        self.assertEqual(whole_words("red", "La red, las redes y la (red)"), [3, 24])
        self.assertEqual(whole_words("TLS", "TLS/HTTPS o TLS."), [12])
        self.assertEqual(whole_words("72 %", "Un 72 % más"), [3])


class EnterTests(Emphasis):
    def second(self, n=600, **beat):
        step = {"at": "c2", "big": "Llega el plazo", "detail": "Son diez días", **beat}
        return self.beats({"at": "c1", "big": "Antes"}, step, n=n)

    def test_sube_is_the_default(self):
        self.assertEqual(json.dumps(self.second()), json.dumps(self.second(enter="sube")))

    def test_lado_comes_from_the_left(self):
        score = self.second(enter="lado")
        for text in ("Llega el plazo", "Son diez días"):
            row = label(score, text)
            self.assertEqual(row["keys"][0], [200, row["x"] - SIDE, row["y"], 1, 0])
            self.assertEqual(row["keys"][1], [210, row["x"], row["y"], 1, 1])
            self.assertFalse(row["fade"])

    def test_escalonada_enters_line_by_line(self):
        score = self.second(enter="escalonada", big="Un plazo de diez días para todos", detail="Son diez días")
        rows = [r for r in score["items"] if r["kind"] == "text" and r["a"] == 200 and r.get("keys") and r["keys"][0][4] == 0]
        self.assertGreaterEqual(len(rows), 3)
        starts = [entered(r)[0] for r in rows]
        self.assertEqual(starts, [starts[0] + STAGGER * i for i in range(len(rows))])
        self.assertIn(starts[0], (200, 204))
        for row, start in zip(rows, starts):
            self.assertEqual(sample(row, start)[3], 0)
            self.assertEqual(sample(row, start + 10), (row["x"], row["y"], 1, 1))

    def test_escalonada_brings_each_figure_with_its_row(self):
        score = self.second(enter="escalonada", style="steps", rows=STEPS, detail=None)
        for i, (term, text) in enumerate(STEPS):
            figure = label(score, str(i + 1))
            disc = score["items"][score["items"].index(figure) - 1]
            self.assertEqual(entered(figure), entered(label(score, term)))
            self.assertEqual(entered(label(score, text))[0], entered(label(score, term))[0] + STAGGER)
            for f in range(200, 260):
                self.assertEqual(sample(disc, f)[:2], sample(figure, f)[:2])
                self.assertEqual(sample(disc, f)[3], sample(figure, f)[3])

    def test_the_headline_of_a_front_composition(self):
        for mode in ("lado", "escalonada"):
            score = self.second(500, enter=mode, layout="protagonista")
            row = label(score, "Llega el plazo")
            self.assertEqual(sample(row, 499), (row["x"], row["y"], 1, 1))

    def test_errors(self):
        for wrong in ("zoom", ["lado"]):
            with self.assertRaisesRegex(ValueError, "Entrada desconocida · .* · usa sube, lado, escalonada · paso «Llega"):
                self.second(enter=wrong)
        with self.assertRaisesRegex(ValueError, "Un paso con still no mueve sus rótulos"):
            self.second(enter="lado", still=True, stillWhy="lectura")
        with self.assertRaisesRegex(ValueError, "El paso es corto para la entrada escalonada"):
            self.beats({"at": "c1", "big": "Un plazo de diez días para todos", "detail": "Son diez", "enter": "escalonada"},
                       {"at": "c2", "big": "Otra"}, second=24)  # fmt: skip

    def test_the_collect_pass_accepts_everything(self):
        step = {"at": "c1", "big": "Diez días", "enter": "escalonada", "emphasis": [mark("Diez días", "marca")]}
        self.assertTrue(self.beats(step, collect_only=True)["items"])


class ShortEntrances(Montage):
    def test_every_label_is_in_place_by_the_middle_of_its_life(self):
        rows = [["Uno", "a uno"], ["Dos", "a dos"], ["Tres", "a tres"]]
        steps = {"enter": "escalonada", "style": "steps", "title": "Los pasos", "rows": rows}
        built = 0
        for length in (44, 50, 60, 80, 100):
            end = 200 + length
            try:
                score = self.score({}, steps, {}, n=560, sigue=end, todo=end + 20, hasta=end + 30, final=end + 40,
                                   viene=205, torre=206, despues=207)  # fmt: skip
            except ValueError as error:
                self.assertIn("El paso es corto para la entrada escalonada", str(error))
                continue
            built += 1
            for row in score["items"]:
                if row["kind"] == "text" and row.get("keys"):
                    self.assertGreater(sample(row, (row["a"] + row["b"]) // 2)[3], 0.9, (length, row["text"]))
        self.assertGreaterEqual(built, 2)


class RowTests(Emphasis):
    def rows(self, cues, style="steps", rows=STEPS, **beat):
        return self.score(detail=None, style=style, rows=rows, rowCues=cues, **beat)

    def test_each_row_appears_on_its_word(self):
        for style in ("steps", "times"):
            score = self.rows({"1": "sale", "2": "sede", "3": "switch"}, style)
            for (term, text), figure, frame in zip(STEPS, "123", (60, 120, 200)):
                for name in (term, text, figure):
                    row = label(score, name)
                    self.assertEqual(row["a"], frame)
                    self.assertEqual(sample(row, frame)[3], 0)
                    self.assertEqual(sample(row, frame + 10)[3], 1)
        score = self.rows({"3": "switch"})
        self.assertEqual([label(score, t)["a"] for t, _ in STEPS], [0, 0, 200])

    def test_rows_that_add_up_over_the_beats(self):
        first = {"at": "c1", "style": "steps", "big": "Pedir", "detail": "El cliente pregunta"}
        then = {"at": "c2", "style": "steps", "big": "Resolver", "detail": "El servidor busca", "rowCues": {"2": "centro"}}
        score = self.beats(first, then)
        self.assertEqual(label(score, "Resolver")["a"], 280)
        with self.assertRaisesRegex(ValueError, "La fila 3 no existe · el paso muestra 2 · paso «Resolver»"):
            self.beats(first, {**then, "rowCues": {"3": "centro"}})

    def test_rows_with_the_rest(self):
        """Staggered entrance, a row on its word and a mark on that row, all in the same beat."""
        cues = {"2": "sede", "3": "switch"}
        extra = dict(enter="escalonada", emphasis=[mark("busca", "marca", "sede"), mark("Vuelve", "subraya", "centro")])
        score = self.rows(cues, **extra)
        self.assertEqual(entered(label(score, "Resolver"))[0], 120)
        self.assertEqual(entered(label(score, "El servidor busca"))[0], 124)
        self.assertEqual(entered(label(score, "Responder"))[0], 200)
        starts = {r["name"]: r["a"] for r in reversed(marks(score))}
        self.assertEqual(starts, {"Énfasis · busca": 134, "Énfasis · Vuelve": 280})
        disc = score["items"][score["items"].index(label(score, "2")) - 1]
        self.assertEqual((disc["a"], sample(disc, 120)[3]), (120, 0))

    def test_errors(self):
        cases = {
            "La fila 2 entra antes que la 1": {"1": "sede", "2": "sale"},
            "Falta la palabra de la fila 3 · entraría antes que la anterior": {"1": "sale", "2": "sede"},
            "Fila desconocida · 0 · usa de 1 a 3": {"0": "sale"},
            "Fila desconocida · 4": {"4": "sale"},
            "Falta la palabra · fila 3": {"3": ""},
            "rowCues va por fila": ["sale"],
        }
        for message, cues in cases.items():
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                self.rows(cues)
        with self.assertRaisesRegex(ValueError, "La fila 3 no existe · el paso muestra 2"):
            self.rows({"3": "sale"}, rows=STEPS[:2])
        with self.assertRaisesRegex(ValueError, "rowCues solo vale con el estilo steps o times"):
            self.score(rowCues={"1": "sale"})
        with self.assertRaisesRegex(ValueError, "Palabra fuera del paso · fila 3 · switch"):
            self.rows({"3": "switch"}, then=200)
        with self.assertRaisesRegex(ValueError, "La fila 3 entra sin tiempo para leerse"):
            self.rows({"3": "por"}, then=185)


if __name__ == "__main__":
    unittest.main()
