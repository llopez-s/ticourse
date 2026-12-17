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
from layout import Board, overlaps, scene_score, stillness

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


if __name__ == "__main__":
    unittest.main()
