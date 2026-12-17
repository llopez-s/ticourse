"""Version 2 default motion: model push, one continuous model strip, label entrances and exits."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

from cache import HERE, Cache
from frames import schedule
from graphics import Artwork
from keys import sample
from anchors import screen
from layout import Board, bind_travel, overlaps, scene_score, stillness

ASSETS = {"network": {"clips": {"connect": [1, 38]}}}
BASE = {"id": "s", "title": "El tiempo", "takes": [{"id": "t"}]}
QUIZ = {
    "tag": "Ejemplo",
    "objective": "Reloj",
    "q": "¿Cuántas horas hay en un día?",
    "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"],
    "count": 230,
    "revealAt": "ok",
    "trapAt": "nota",
    "answer": 1,
    "trap": 3,
    "why": "Dos veces doce.",
    "trapWhy": "Doce es medio día.",
    "from": 200,
}


def clock(n, cues=None, questions=None):
    return {
        "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
        "segments": [{"id": "t", "from": 12}],
        "think": [],
        "questions": questions or [],
        "cues": cues or {},
    }


def models(score):
    return [r for r in score["items"] if r["kind"] == "model"]


class DefaultMotionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.tmp = Path(tmp.name)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name)))

    def score(self, art, tl, beats=None):
        sc = {**BASE, "art": {"modelId": "network", **({"beats": beats} if beats else {})}}
        return scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2)

    def test_push_grows_8_percent_per_300_frames(self):
        b = Board(self.art, "p", 300)
        i = b.model(0, 300, "network", [1])
        b.push(i, 0, 300)
        keys = b.items[i]["keys"]
        self.assertEqual(keys[0][3], 0.77)
        self.assertAlmostEqual(keys[-1][3], 0.77 * 1.08, delta=1e-3)
        self.assertLess(keys[-1][0], 300)

    def test_push_clamps_at_native_resolution(self):
        b = Board(self.art, "p", 1800)
        i = b.model(0, 1800, "network", [1])
        b.push(i, 0, 1800)
        scales = [k[3] for k in b.items[i]["keys"]]
        self.assertEqual(max(scales), 1.0)
        # The push ends where it reaches the limit: a frozen plateau must not count as motion.
        self.assertLess(b.items[i]["keys"][-1][0], 1100)

    def test_push_keeps_the_focus_anchor_in_place(self):
        b = Board(self.art, "p", 600)
        i = b.model(0, 600, "network", [1])
        b.push(i, 0, 600, focus=(900, 300))
        row = b.items[i]

        def spot(frame):
            x, y, s, _ = sample(row, frame)
            return x + (900 - 560) * s, y + (300 - 512) * s

        for got, want in zip(spot(599), spot(0)):
            self.assertAlmostEqual(got, want, delta=0.05)
        self.assertGreater(sample(row, 599)[2], 0.8)

    def test_put_rejects_keys_with_fade(self):
        b = Board(self.art, "p", 100)
        with self.assertRaisesRegex(ValueError, "fundido"):
            b.put("image", 0, 100, 10, 10, 9, "x", path="p.png", fade=5, keys=[[0, 1, 1, 1, 0], [9, 1, 1, 1, 1]])

    def test_text_moves_never_scale(self):
        b = Board(self.art, "p", 100)
        b.text(0, 100, 110, 400, "Texto", 42, 800)
        i = len(b.items) - 1
        with self.assertRaisesRegex(ValueError, "escala"):
            b.move(i, 10, 12, 150, 400, 1.2)
        b.move(i, 10, 12, 150, 400)
        self.assertEqual({k[3] for k in b.items[i]["keys"]}, {1})

    def test_continuous_strip_breaks_at_question(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700}, [QUIZ])
        score = self.score(None, tl, [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}])
        strips = models(score)
        self.assertEqual([(r["a"], r["b"]) for r in strips], [(0, 200), (700, 1200)])
        q = score["questions"][0]
        self.assertFalse(any(r["a"] < q["answerAt"] and r["b"] > q["from"] for r in strips))

    def test_consecutive_beats_share_one_pushed_strip(self):
        tl = clock(900, {"c1": 5, "c2": 400})
        score = self.score(None, tl, [{"at": "c1", "big": "Primera idea"}, {"at": "c2", "big": "Segunda idea"}])
        (strip,) = models(score)
        self.assertEqual((strip["a"], strip["b"]), (0, 900))
        self.assertGreater(sample(strip, 400)[2], 0.77)
        self.assertGreater(sample(strip, 899)[2], sample(strip, 400)[2])

    def test_scale_returns_to_base_before_the_next_action(self):
        tl = clock(900, {"c1": 5, "c2": 400})
        beats = [{"at": "c1", "big": "Primera idea"}, {"at": "c2", "big": "Segunda idea", "motion": "connect"}]
        (strip,) = models(self.score(None, tl, beats))
        poses = strip["frames"]
        change = next(i for i, f in enumerate(poses) if i and f != poses[i - 1]) + strip["a"]
        peak = max(k[3] for k in strip["keys"] if k[0] < change)
        self.assertGreater(peak, 0.77)
        self.assertAlmostEqual(sample(strip, change - 1)[2], 0.77)
        back = [k[0] for k in strip["keys"] if k[0] < change]
        self.assertTrue(12 <= back[-1] - back[-2] <= 15)
        self.assertEqual(back[-1], change - 1)

    def test_headlines_slide_in_and_exit(self):
        tl = clock(900, {"c1": 5, "c2": 400})
        score = self.score(None, tl, [{"at": "c1", "big": "Primera idea"}, {"at": "c2", "big": "Segunda idea"}])
        rows = [r for r in score["items"] if r["kind"] == "text" and r["text"] == "Primera idea"]
        enter = min(rows, key=lambda r: r["a"])
        (k0, k1, *_) = enter["keys"]
        self.assertTrue(8 <= k1[0] - k0[0] <= 12)
        self.assertEqual((k0[4], k1[4]), (0, 1))
        self.assertTrue(24 <= k0[2] - k1[2] <= 40)
        self.assertEqual({k[3] for r in rows for k in r["keys"]}, {1})
        leave = max(rows, key=lambda r: r["b"])
        self.assertEqual(leave["b"], 400)
        *_, e0, e1 = leave["keys"]
        self.assertTrue(6 <= e1[0] - e0[0] <= 8)
        self.assertEqual((e0[4], e1[4]), (1, 0))
        self.assertLess(e1[0], 400)
        # The second headline ends the scene: it enters but never exits.
        second = [r for r in score["items"] if r["kind"] == "text" and r["text"] == "Segunda idea"]
        self.assertEqual([r["keys"][-1][4] for r in second], [1])
        # A label whose keys sit only at its edges does not count as motion in between.
        self.assertTrue(all(r["keys"][-1][0] - r["keys"][0][0] <= 12 for r in rows + second))

    def test_still_beat_has_no_push(self):
        tl = clock(600, {"c1": 5})
        beat = {"at": "c1", "big": "Quieto", "still": True, "stillWhy": "Lectura del cuadro"}
        score = self.score(None, tl, [beat])
        self.assertTrue(all(not r.get("keys") for r in models(score)))

    def test_v2_automatic_scene_has_no_gap_over_300(self):
        tl = clock(600)
        score = self.score(None, tl)
        self.assertEqual(score["version"], 2)
        self.assertEqual(stillness(score)["gaps"], [])
        self.assertTrue(models(score)[0]["keys"])
        schedule({"scenes": [score]}, tl)

    def test_model_box_and_push_stay_clear_of_labels(self):
        pose = self.tmp / "pose.png"
        image = Image.new("RGBA", (1120, 1024), (0, 0, 0, 0))
        image.paste((200, 200, 200, 255), (0, 100, 1120, 924))
        image.save(pose)
        self.art.pose_path = lambda uid, frame: pose
        try:
            score = self.score(None, clock(900, {"c1": 5}), [{"at": "c1", "big": "Una idea"}])
        finally:
            del self.art.pose_path
        (strip,) = models(score)
        top = max(k[3] for k in strip["keys"])
        self.assertTrue(0.85 < top < 0.96, top)
        x, y, u, v = strip["box"]
        self.assertAlmostEqual(y, 488 - 412 * top, delta=1.5)
        self.assertAlmostEqual(u, 1395 + 560 * top, delta=1.5)
        labels = [r for r in score["items"] if r["kind"] == "text"]
        self.assertFalse(any(overlaps(strip["box"], t["box"]) for t in labels))


STAGE = (40, 250, 1880, 770)  # protagonista: opaque model box (spec §4)


def inside(box, area):
    return area[0] <= box[0] and area[1] <= box[1] and box[2] <= area[2] and box[3] <= area[3]


class LayoutTests(unittest.TestCase):
    """Version 2 compositions: protagonista, doble and the moves between them (spec §4)."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.tmp = Path(tmp.name)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name)))

    def pose(self, name, box):
        path = self.tmp / (name + ".png")
        image = Image.new("RGBA", (1120, 1024), (0, 0, 0, 0))
        image.paste((200, 200, 200, 255), box)
        image.save(path)
        return path

    def score(self, tl, beats, pose=None, assets=None):
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        if pose is not None:
            self.art.pose_path = lambda uid, frame: pose
        try:
            return scene_score(self.art, sc, tl, assets or ASSETS, "opo", ["s"], version=2)
        finally:
            if pose is not None:
                del self.art.pose_path

    def explained(self, score):
        brand = {"ALERT", "ÓPOLIS", "REDES Y ENS"}
        return [r for r in score["items"] if r["kind"] == "text" and r["text"] not in brand and r["y"] > 150]

    def test_protagonista_fits_stage_and_scales_down_not_text(self):
        beat = {"at": "c1", "big": "La sede", "detail": "Dos distribuidores y un núcleo", "layout": "protagonista"}
        small = self.score(clock(240, {"c1": 5}), [beat], self.pose("small", (300, 412, 820, 612)))
        tall = self.score(clock(240, {"c1": 5}), [beat], self.pose("tall", (0, 0, 1120, 1024)))
        (one,), (two,) = models(small), models(tall)
        self.assertAlmostEqual(one["scale"], 1.0, delta=1e-3)  # never above native resolution
        self.assertLess(two["scale"], 0.77)
        self.assertAlmostEqual(two["scale"], 520 / 1024, delta=4e-3)
        for strip in (one, two):
            self.assertTrue(inside(strip["box"], STAGE), strip["box"])
            # Centred on the opaque part, not on the image.
            self.assertAlmostEqual((strip["box"][0] + strip["box"][2]) / 2, 960, delta=2)
            self.assertAlmostEqual((strip["box"][1] + strip["box"][3]) / 2, 510, delta=2)
        sizes = lambda s: [(r["text"], r["size"]) for r in self.explained(s)]
        self.assertEqual(sizes(small), sizes(tall))
        head = next(r for r in self.explained(tall) if r["text"] == "La sede")
        self.assertGreaterEqual(head["size"], 48)
        self.assertTrue(190 <= head["box"][1] and head["box"][3] <= 250, head["box"])
        detail = next(r for r in self.explained(tall) if r["text"] == beat["detail"])
        self.assertGreaterEqual(detail["size"], 40)
        self.assertTrue(780 <= detail["box"][1] and detail["box"][3] <= 850, detail["box"])
        self.assertEqual([b["layout"] for b in tall["beats"]], ["protagonista"])

    def test_protagonista_rejects_formula_style(self):
        beat = {"at": "c1", "style": "formula", "big": "x", "layout": "protagonista"}
        with self.assertRaisesRegex(ValueError, "Estilo solo en lateral"):
            self.score(clock(240, {"c1": 5}), [beat], self.pose("small", (300, 412, 820, 612)))

    def test_protagonista_needs_the_pose_images(self):
        beat = {"at": "c1", "big": "La sede", "layout": "protagonista"}
        with self.assertRaisesRegex(ValueError, "Falta la imagen de la pose"):
            self.score(clock(240, {"c1": 5}), [beat])

    def test_unknown_and_unbuilt_layouts_fail_clearly(self):
        with self.assertRaisesRegex(ValueError, "Un diagrama usa la composición «diagrama» con el estilo «diagram»"):
            self.score(clock(240, {"c1": 5}), [{"at": "c1", "big": "x", "layout": "diagrama"}])
        with self.assertRaisesRegex(ValueError, "Composición desconocida · central"):
            self.score(clock(240, {"c1": 5}), [{"at": "c1", "big": "x", "layout": "central"}])

    def test_same_model_layout_change_moves_strip(self):
        beats = [
            {"at": "c1", "big": "Primera idea"},
            {"at": "c2", "big": "La sede", "detail": "Vista de cerca", "layout": "protagonista"},
        ]
        score = self.score(clock(400, {"c1": 5, "c2": 200}), beats, self.pose("small", (300, 412, 820, 612)))
        (strip,) = models(score)
        self.assertEqual((strip["a"], strip["b"]), (0, 400))
        moves = [(k0, k1) for k0, k1 in zip(strip["keys"], strip["keys"][1:]) if k0[0] == 200]
        self.assertEqual(len(moves), 1)
        k0, k1 = moves[0]
        self.assertTrue(12 <= k1[0] - k0[0] <= 15)
        self.assertAlmostEqual(k0[1], 1395, delta=1)  # from the lateral place
        self.assertAlmostEqual(k1[3], 1.0, delta=1e-3)  # to the protagonista scale
        self.assertAlmostEqual(sample(strip, 300)[0], 960 - (560 - 560), delta=2)
        self.assertEqual([b["layout"] for b in score["beats"]], ["lateral", "protagonista"])
        # The new labels enter while the model moves and are fully visible once it lands.
        head = next(r for r in self.explained(score) if r["text"] == "La sede")
        self.assertEqual(sample(head, k1[0])[3], 1)

    def test_doble_places_two_models_with_labels(self):
        beat = {
            "at": "c1",
            "big": "Antes y después",
            "detail": "Antes",
            "layout": "doble",
            "second": {"modelId": "network", "pose": 38, "label": "Después"},
        }
        score = self.score(clock(240, {"c1": 5}), [beat], self.pose("small", (300, 412, 820, 612)))
        left, right = sorted(models(score), key=lambda r: r["x"])
        self.assertEqual(right["frames"], [38])
        self.assertLess(left["x"], 960)
        self.assertGreater(right["x"], 960)
        self.assertFalse(overlaps(left["box"], right["box"]))
        labels = {r["text"]: r for r in self.explained(score)}
        under = [labels["Antes"], labels["Después"]]
        self.assertTrue(all(r["size"] >= 40 for r in under))
        self.assertLess(labels["Antes"]["x"], 960)
        self.assertGreater(labels["Después"]["x"], 960)
        rows = [left["box"], right["box"], *(r["box"] for r in labels.values())]
        for i, a in enumerate(rows):
            for b in rows[i + 1 :]:
                self.assertFalse(overlaps(a, b), (a, b))
        self.assertEqual([b["layout"] for b in score["beats"]], ["doble"])

    def test_model_change_keeps_crossfade(self):
        assets = {**ASSETS, "sede": {"clips": {"open": [1, 20]}}}
        beats = [{"at": "c1", "big": "Primera"}, {"at": "c2", "big": "Segunda", "modelId": "sede"}]
        score = self.score(clock(220, {"c1": 5, "c2": 100}), beats, assets=assets)
        first, second = models(score)
        self.assertEqual((first["id"], second["id"]), ("network", "sede"))
        self.assertEqual(second["a"], first["b"])
        self.assertEqual(second["fade"], 6)
        self.assertFalse(second.get("keys"))

    def test_doble_back_to_lateral_moves_first_and_fades_second(self):
        beats = [
            {"at": "c1", "big": "Dos vistas", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 38, "label": "Después"}},
            {"at": "c2", "big": "Vuelta al lado"},
        ]  # fmt: skip
        score = self.score(clock(400, {"c1": 5, "c2": 200}), beats, self.pose("small", (300, 412, 820, 612)))
        strips = models(score)
        first = next(r for r in strips if r["a"] == 0 and r["b"] == 400)
        self.assertLess(sample(first, 199)[0], 960)
        self.assertAlmostEqual(sample(first, 212)[0], 1395, delta=0.5)
        self.assertAlmostEqual(sample(first, 212)[2], 0.77, delta=1e-4)
        second = [r for r in strips if r["frames"] == [38]]
        self.assertEqual(max(r["b"] for r in second), 200)
        last = max(second, key=lambda r: r["b"])
        self.assertEqual((sample(last, 192)[3], sample(last, 199)[3]), (1, 0))
        self.assertEqual([b["layout"] for b in score["beats"]], ["doble", "lateral"])

    def test_long_still_doble_is_not_hidden_by_the_second_exit(self):
        beats = [
            {"at": "c1", "big": "Dos vistas", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 38, "label": "Después"}},
            {"at": "c2", "big": "Vuelta al lado"},
        ]  # fmt: skip
        with self.assertRaisesRegex(ValueError, "Escena quieta"):
            self.score(clock(440, {"c1": 5, "c2": 400}), beats, self.pose("small", (300, 412, 820, 612)))

    def test_validator_rejects_a_model_above_native_resolution(self):
        from layout import check_motion

        b = Board(self.art, "p", 200)
        i = b.model(0, 200, "network", [1])
        check_motion(dict(items=b.items, questions=[]))
        b.move(i, 50, 12, 960, 510, 1.2)
        with self.assertRaisesRegex(ValueError, "Maqueta ampliada"):
            check_motion(dict(items=b.items, questions=[]))

    def test_check_motion_per_frame_on_a_strip_that_changes_place(self):
        from layout import check_motion

        b = Board(self.art, "p", 200)
        i = b.model(0, 200, "network", [1])
        b.move(i, 100, 12, 960, 510, 1.0)
        b.text(100, 200, 800, 500, "Visible", 42, 400)
        row = b.items[i]
        row["extent"] = [[1120, 1024], [300, 412, 820, 612]]
        row["box"] = [0, 0, 1920, 1080]
        scene = dict(items=b.items, questions=[])
        with self.assertRaisesRegex(ValueError, "tapa un rótulo · Visible"):
            check_motion(scene)  # the label stays visible while the model passes under it
        text = b.items[-1]
        b.slide(len(b.items) - 1, 12)
        text["b"] = 112  # visible only while the model is still moving in: allowed
        check_motion(scene)

    def test_assemble_registers_the_second_model(self):
        from plates import model_entries

        art = {"model": "campus", "beats": [
            {"big": "a"},
            {"big": "b", "model": "sede", "second": {"model": "perimetro", "pose": 3}},
            {"big": "c", "second": {"pose": 5}},  # the same model, another pose: nothing to register
        ]}  # fmt: skip
        names = [d.get("model") for d in model_entries(art)]
        self.assertEqual(names, ["campus", "sede", "perimetro"])



# Word index:   0    1       2    3   4    5    6     7    8   9       10  11     12  13
SPOKEN = "El paquete sale de la sede pasa por el switch y llega al centro"
WORD_FRAMES = [20, 30, 60, 70, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280]
ANCHORED = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"DIST1": [400, 600], "CPD": [750, 550]}}}


def spoken_clock(n):
    return {
        "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
        "segments": [{"id": "t", "from": 12, "wordFrames": WORD_FRAMES}],
        "think": [],
        "questions": [],
        "cues": {"c1": 5},
    }


def trip(**extra):
    return {
        "icon": "packet",
        "path": [{"anchor": "DIST1"}, [700, 300], {"anchor": "CPD"}],
        "from": "sale",
        "stops": {"1": "switch"},
        "to": "centro",
        **extra,
    }


def travellers(score):
    return [r for r in score["items"] if r.get("role") == "traveller"]


class TravelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name)))

    def score(self, travel, n=600, version=2, **beat):
        take = {"id": "t", "display": SPOKEN, "cues": [{"id": "c1", "displayIndex": 0}]}
        sc = {
            **BASE,
            "takes": [take],
            "art": {"modelId": "network", "beats": [{"at": "c1", "big": "El viaje", "travel": travel, **beat}]},
        }
        return scene_score(self.art, sc, spoken_clock(n), ANCHORED, "opo", ["s"], version=version)

    def resolver(self, word):
        return WORD_FRAMES[SPOKEN.split().index(word)]

    def test_travel_reaches_each_point_on_its_word(self):
        score = self.score([trip()])
        (row,) = travellers(score)
        (strip,) = models(score)
        anchors = ANCHORED["network"]["anchors"]
        expected = {
            60: screen(anchors["DIST1"], strip, 60),
            200: (700, 300),
            280: screen(anchors["CPD"], strip, 280),
        }
        for frame, (x, y) in expected.items():
            got = sample(row, frame)
            self.assertAlmostEqual(got[0], x, delta=1)
            self.assertAlmostEqual(got[1], y, delta=1)
            self.assertEqual(got[3], 1)
        # The anchor follows the pushed strip: at its base scale the destination would be elsewhere.
        base = (1395 + (750 - 560) * 0.77, 488 + (550 - 512) * 0.77)
        self.assertGreater(abs(sample(row, 280)[0] - base[0]), 3)
        self.assertEqual({k[3] for k in row["keys"]}, {1})
        schedule({"scenes": [score]}, spoken_clock(600))

    def test_travel_fades_in_before_leaving_and_exits_after_arrival(self):
        (row,) = travellers(self.score([trip()]))
        first, second = row["keys"][:2]
        self.assertEqual((first[4], second[4]), (0, 1))
        self.assertEqual(second[0], 60)
        self.assertEqual(first[1:3], second[1:3])
        last = row["keys"][-1]
        self.assertEqual(last[4], 0)
        self.assertTrue(6 <= last[0] - 280 <= 8)
        self.assertLessEqual(row["b"] - 280, 8)
        self.assertEqual(row["kind"], "image")
        self.assertIn("packet", row["path"])

    def test_untimed_points_are_spread_by_distance(self):
        path = [[200, 500], [500, 500], [1400, 500]]
        (row,) = travellers(self.score([trip(path=path, stops={})]))
        moving = [k[0] for k in row["keys"] if k[4] == 1]
        self.assertEqual(moving[0], 60)
        self.assertEqual(moving[-1], 280)
        self.assertEqual(moving[1], 60 + round(220 * 300 / 1200))

    def test_travel_speed_limit(self):
        far = [[200, 500], [1700, 500]]
        with self.assertRaisesRegex(ValueError, "Viajero demasiado rápido"):
            self.score([trip(path=far, stops={}, to="de")])  # 1,500 px in 10 frames
        (row,) = travellers(self.score([trip(path=far, stops={}, to="la")]))  # 40 frames: fine
        self.assertEqual(row["keys"][-2][0], 100)

    def test_travel_ring_on_arrival(self):
        beat = {"at": "c1", "big": "x", "rings": [{"anchor": "DIST1", "word": "sale"}], "travel": [trip(ring=True)]}
        data = bind_travel(beat, self.resolver)
        self.assertEqual(data["rings"], [{"anchor": "DIST1", "word": "sale"}, {"anchor": "CPD", "word": "centro"}])
        self.assertEqual(len(beat["rings"]), 1)  # the authored design is never changed
        # The ring word is the arrival word: it starts on the frame the traveller reaches the anchor.
        (spec,) = data["travel"]
        self.assertEqual(self.resolver(data["rings"][-1]["word"]), spec["timed"][2])
        (row,) = travellers(self.score([trip(ring=True)]))
        self.assertEqual(max(k[0] for k in row["keys"] if k[4] == 1), self.resolver("centro"))
        plain = {"at": "c1", "big": "x", "travel": [trip()]}
        self.assertNotIn("rings", bind_travel(plain, self.resolver))

    def test_ring_needs_an_anchor_at_the_destination(self):
        with self.assertRaisesRegex(ValueError, "anillo"):
            self.score([trip(path=[[200, 500], [600, 500]], stops={}, ring=True)])

    def test_travel_rejections(self):
        cases = [
            ("Nodo de diagrama fuera de un diagrama · R1", trip(path=[{"node": "R1"}, [600, 500]], stops={})),
            ("Viajero de maqueta", trip(icon={"model": "network", "pose": 3})),
            ("Icono de viajero desconocido", trip(icon="globo")),
            ("Ancla desconocida · XX", trip(path=[{"anchor": "XX"}, [600, 500]], stops={})),
            ("Parada fuera del camino", trip(stops={"2": "switch"})),
            ("Viajero sin tiempo", trip(stops={"1": "centro"}, to="switch")),
            ("Viajero fuera del escenario", trip(path=[[10, 500], [600, 500]], stops={})),
        ]
        for message, spec in cases:
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.score([spec])
        with self.assertRaisesRegex(ValueError, "versión 2"):
            self.score([trip()], version=1)


if __name__ == "__main__":
    unittest.main()
