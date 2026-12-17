"""Version 2 default motion: model push, one continuous model strip, label entrances and exits."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

from cache import HERE, Cache
from frames import schedule
from graphics import Artwork
from keys import keyed_frames, sample
from layout import POSE, Board, overlaps, push_room, scene_score, screen_box, stillness, validate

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
        self.assertEqual([(r["a"], r["b"]) for r in strips], [(0, 200), (400, 700), (700, 1200)])
        q = score["questions"][0]
        self.assertFalse(any(r["a"] < q["answerAt"] and r["b"] > q["from"] for r in strips))

    def test_reveal_motion_starts_after_answer(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700}, [QUIZ])
        reveal = {"motion": "connect"}
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]}}
        tl["questions"] = [{**QUIZ, "reveal": reveal}]
        score = scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2)
        answer = score["questions"][0]["answerAt"]
        (strip,) = [r for r in models(score) if r["a"] == answer]
        poses = strip["frames"]
        change = next(i for i, f in enumerate(poses) if i and f != poses[i - 1]) + strip["a"]
        self.assertEqual(strip["a"], answer)
        self.assertGreaterEqual(change, answer)
        self.assertEqual(poses[-1], 38)

    def test_reveal_without_room_fails_in_spanish(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700})
        why = "Cada reloj de la red consulta a su servidor y corrige su propia hora sin saltos bruscos. " * 3
        tl["questions"] = [{**QUIZ, "why": why, "reveal": {"motion": "connect"}}]
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "A"}, {"at": "c2", "big": "B"}]}}
        with self.assertRaisesRegex(ValueError, "no deja sitio para la maqueta"):
            scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2)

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
        # One row per label: the hold between its entrance and its exit is not motion.
        self.assertEqual(len(rows), 1)
        self.assertNotIn(200, keyed_frames(rows[0]))
        self.assertEqual(len(keyed_frames(rows[0])), 11 + 8)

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
        # Wide pose: the stage edge x 1880 stops the push before the header title (y <= 94) does.
        self.art.pose_box = lambda uid, frame: [0, 300, 1120, 800]
        try:
            score = self.score(None, clock(700, {"c1": 5}), [{"at": "c1", "big": "Una idea"}])
        finally:
            del self.art.pose_box
        (strip,) = models(score)
        top = max(k[3] for k in strip["keys"])
        self.assertAlmostEqual(top, (1880 - 1395) / 560, delta=2e-3)
        x, y, u, v = strip["box"]
        self.assertLessEqual(u, 1880)
        self.assertAlmostEqual(v, 488 + 288 * top, delta=1.5)
        labels = [r for r in score["items"] if r["kind"] == "text"]
        self.assertFalse(any(overlaps(strip["box"], t["box"]) for t in labels))

    def test_push_keeps_the_caption_band_free(self):
        row = dict(x=1395, y=488, scale=0.77)
        tall = (POSE, [400, 300, 700, 1000])
        limit = push_room(row, tall, None, [])
        self.assertAlmostEqual(limit, (870 - 488) / 488, delta=1e-3)
        self.assertLessEqual(screen_box(tall, [(1395, 488, limit)])[3], 870)
        # Already below 870 at the base scale: no push at all.
        self.assertEqual(push_room(row, (POSE, [0, 0, 1120, 1024]), None, []), 0.77)

    def test_static_plateau_between_equal_keys_is_still(self):
        b = Board(self.art, "p", 1600)
        i = b.model(0, 1500, "network", [1])
        b.push(i, 0, 1486, None, 0.8)
        b.move(i, 1485, 14, 1395, 488, 0.77)
        b.model(1500, 1600, "network", [2])
        reach = b.items[i]["keys"][1][0]
        self.assertLess(reach, 200)
        frames = keyed_frames(b.items[i])
        self.assertNotIn(1000, frames)
        self.assertEqual(stillness(b.data)["gaps"], [[reach, 1485]])
        with self.assertRaisesRegex(ValueError, "quieta"):
            validate({**b.data, "version": 2})

    def test_push_runs_at_constant_speed(self):
        b = Board(self.art, "p", 600)
        i = b.model(0, 600, "network", [1], fade=6)
        b.push(i, 0, 600)
        row = b.items[i]
        (_, *_), *_, (end, _, _, last, _) = row["keys"]
        middle = sample(row, (6 + end) // 2)[2]
        start = sample(row, 6)[2]
        self.assertAlmostEqual(middle, start + (last - start) * ((6 + end) // 2 - 6) / (end - 6), places=4)
        self.assertEqual(sample(row, 0)[3], 0)  # the fade survives as alpha keys
        self.assertEqual(sample(row, 6)[3], 1)

    def test_compact_reel_keeps_linear_segments_and_drops_holds(self):
        from compact import changes, compressed, identity

        b = Board(self.art, "p", 1200)
        i = b.model(0, 1200, "network", [1])
        b.push(i, 0, 1100, None, 0.8)
        b.move(i, 1099, 14, 1395, 488, 0.77)
        score = {**b.data, "duration": 1200}
        timeline = changes(score)
        self.assertLess(len(timeline), 400)  # the hold at 0.8 collapses
        reel = compressed(score, timeline, {})["scores"][0]
        row = reel["items"][0]
        self.assertEqual(row["linear"], [timeline.index(b.items[i]["linear"][0])])
        media = {"media/planos/network/f0001.png": "x"}
        for j, f in enumerate(timeline):
            self.assertEqual(identity(score, f, media, "r"), identity(reel, j, media, "r"))

    def test_slide_near_the_caption_band_comes_from_above(self):
        b = Board(self.art, "p", 100)
        b.text(0, 100, 110, 840, "Pie de cuadro", 32, 800)
        i = len(b.items) - 1
        self.assertGreater(b.items[i]["box"][3] + 32, 870)
        b.slide(i)
        k0, k1 = b.items[i]["keys"]
        self.assertTrue(24 <= k1[2] - k0[2] <= 40)
        validate(b.data)

    def test_composition_measures_boxes_on_previews(self):
        from layout import composition
        from test_compat import fake_previews, stub_job

        with tempfile.TemporaryDirectory() as tmp:
            calls = []
            job, tl = stub_job(Path(tmp) / "job", Cache(tmp), 2)
            from unittest.mock import patch

            with patch("plates.frames_for", fake_previews(tmp, calls=calls)):
                artwork, specs = composition(job, tl, ASSETS)
            (requests, preview), = calls
            self.assertTrue(preview)
            used = {f for s in specs["scenes"] for r in models(s) for f in r["frames"]}
            self.assertEqual(requests, {"network": sorted(used)})
            # 560 x 512 block (100, 60, 460, 450), doubled and padded 4 px.
            self.assertEqual(artwork.pose_box("network", 1), [196, 116, 924, 904])
            self.assertTrue(all(r.get("box") for s in specs["scenes"] for r in models(s)))
            empty = lambda job, assets, requests, preview=False, **_: {}
            job, tl = stub_job(Path(tmp) / "otro", Cache(tmp), 2)
            with patch("plates.frames_for", empty), self.assertRaisesRegex(ValueError, "Falta la pose de vista previa"):
                composition(job, tl, ASSETS)


if __name__ == "__main__":
    unittest.main()
