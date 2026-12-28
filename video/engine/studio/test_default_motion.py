"""Version 2 default motion: model push, one continuous model strip, label entrances and exits."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from PIL import Image

from cache import HERE, Cache
from font_store import fonts
from frames import schedule
from graphics import Artwork
from keys import keyed_frames, sample
from anchors import screen
from layout import (
    POSE, Board, bind_travel, inside, overlaps, push_room, scene_score, screen_box, stillness, time_of, validate,
)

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
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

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
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        try:
            score = self.score(None, tl, [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}])
        finally:
            del self.art.pose_box
        strips = models(score)
        self.assertEqual([(r["a"], r["b"]) for r in strips], [(0, 200), (400, 700), (700, 1200)])
        q = score["questions"][0]
        self.assertFalse(any(r["a"] < q["answerAt"] and r["b"] > q["from"] for r in strips))

    def test_reveal_motion_starts_after_answer(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700}, [QUIZ])
        reveal = {"motion": "connect"}
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]}}
        tl["questions"] = [{**QUIZ, "reveal": reveal}]
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        try:
            score = scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2)
        finally:
            del self.art.pose_box
        answer = score["questions"][0]["answerAt"]
        (strip,) = [r for r in models(score) if r["a"] == answer]
        poses = strip["frames"]
        change = next(i for i, f in enumerate(poses) if i and f != poses[i - 1]) + strip["a"]
        self.assertEqual(strip["a"], answer)
        self.assertGreaterEqual(change, answer)
        self.assertEqual(poses[-1], 38)

    def test_reveal_poses_wait_for_their_words(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 700, "c2": 800}, [QUIZ])
        beats = [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}

        def strip(reveal):
            tl["questions"] = [{**QUIZ, "reveal": reveal}]
            with mock.patch("layout.time_of", side_effect=lambda beat, *rest: 520 if beat.get("target") == "medir" else time_of(beat, *rest)):
                score = scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2, collect_only=True)
            return next(r for r in models(score) if r["a"] == 400)

        cued = strip({"motion": "connect", "actionCues": {"20": "medir"}})
        self.assertEqual(cued["frames"].index(20) + cued["a"], 520)
        self.assertEqual(cued["frames"][-1], 38)
        self.assertLess(strip({"motion": "connect"})["frames"].index(20) + 400, 440)
        with self.assertRaisesRegex(ValueError, "necesita su acción"):
            strip({"actionCues": {"20": "medir"}})

    def test_collect_pass_tolerates_missing_box_but_the_real_pass_does_not(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700}, [QUIZ])
        reveal = {"motion": "connect", "pins": [{"anchor": "connect", "text": "Aquí"}]}
        tl["questions"] = [{**QUIZ, "reveal": reveal}]
        beats = [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        assets = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"connect": [600, 500]}}}
        first = scene_score(self.art, sc, tl, assets, "opo", ["s"], version=2, collect_only=True)
        poses = {f for r in models(first) for f in r["frames"]}
        self.assertTrue(38 in poses)
        self.assertFalse([r for r in first["items"] if r.get("role") in ("pin", "ring")])
        with self.assertRaisesRegex(ValueError, "caja"):
            scene_score(self.art, sc, tl, assets, "opo", ["s"], version=2)

    def test_reveal_without_room_fails_in_spanish(self):
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700})
        why = "Cada reloj de la red consulta a su servidor y corrige su propia hora sin saltos bruscos. " * 3
        tl["questions"] = [{**QUIZ, "why": why, "reveal": {"motion": "connect"}}]
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "A"}, {"at": "c2", "big": "B"}]}}
        with self.assertRaisesRegex(ValueError, "no deja sitio para la maqueta"):
            scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], version=2)

    def two_pass(self, sc, tl, assets, box=(200, 200, 900, 800)):
        """composition's two passes: the real pass only gets boxes of the poses the first pass listed
        (each listed pose brings the whole clip it belongs to, as preview_boxes measures it)."""
        from edit import needed

        first = scene_score(self.art, sc, tl, assets, "opo", ["s"], version=2, collect_only=True)
        boxed = set()
        for uid, frames in needed([first]).items():
            for f in frames:
                boxed.add((uid, f))
                for lo, hi in assets[uid]["clips"].values():
                    if lo <= f <= hi:
                        boxed.update((uid, g) for g in range(lo, hi + 1))

        def pose_box(uid, frame):
            if (uid, frame) not in boxed:
                raise ValueError(f"Falta la caja de la pose · {uid} · {frame}")
            return list(box)

        self.art.pose_box = pose_box
        try:
            return scene_score(self.art, sc, tl, assets, "opo", ["s"], version=2)
        finally:
            del self.art.pose_box

    LONG_WHY = "Cada reloj de la red consulta a su servidor y corrige su propia hora sin saltos bruscos. " * 3

    def test_an_answer_without_its_column_never_asks_for_a_box(self):
        # B1: the box was read before the quiz knew whether the column is used; a question that opens the
        # scene with a long explanation stopped the real pass with «Falta la caja de la pose · network · 1».
        sc = {**BASE, "art": {"modelId": "network"}}
        for why in (self.LONG_WHY, QUIZ["why"]):
            q = {**QUIZ, "from": 5, "count": 40, "why": why}
            score = self.two_pass(sc, clock(600, {"ok": 250, "nota": 368}, [q]), ASSETS)
            self.assertEqual(bool([r for r in models(score) if r["a"] == 250]), why == QUIZ["why"])
        two = {"network": {"clips": {"connect": [1, 38], "fault": [39, 60]}}}
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]}}
        tl = clock(1200, {"c1": 5, "ok": 400, "nota": 500, "c2": 700}, [{**QUIZ, "reveal": {"motion": "fault"}}])
        self.two_pass(sc, tl, two)
        tl["questions"] = [{**QUIZ, "why": self.LONG_WHY, "reveal": {"motion": "fault"}}]
        with self.assertRaisesRegex(ValueError, "no deja sitio para la maqueta"):
            self.two_pass(sc, tl, two)

    def test_the_answer_model_is_pushed_in_its_column(self):
        # B2: the answer strip was outside the runs, so a trap 13 s after the answer failed as a still scene.
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]}}
        tl = clock(1500, {"c1": 5, "ok": 400, "nota": 800, "c2": 1100}, [QUIZ])
        score = self.two_pass(sc, tl, ASSETS)
        (strip,) = [r for r in models(score) if r["a"] == 400]
        x0, y0, s0, _ = sample(strip, 410)
        self.assertEqual(sample(strip, 400)[3], 0)  # it still slides in first
        self.assertGreater(sample(strip, 790)[2], s0)  # then it is pushed
        self.assertEqual(sample(strip, 790)[3], 1)
        for f in range(410, 1100, 15):
            x, y, s, _ = sample(strip, f)
            box = screen_box(((1120, 1024), [200, 200, 900, 800]), [(x, y, s)])
            self.assertTrue(inside(box, (1150, 150, 1780, 668 - 12)), (f, box))  # column and floor
        self.assertFalse(stillness(score)["gaps"])
        # C5: after the question the scene's model comes back with a fade, not a pop.
        (after,) = [r for r in models(score) if r["a"] == 1100]
        self.assertEqual(sample(after, 1100)[3], 0)  # the push keys it, so the fade is in its alpha keys
        self.assertEqual(sample(after, 1106)[3], 1)

    def test_a_still_answer_names_the_question_and_suggests_reveal(self):
        sc = {**BASE, "art": {"modelId": "network", "beats": [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}]}}
        tl = clock(1500, {"c1": 5, "ok": 400, "nota": 800, "c2": 1100}, [QUIZ])
        # A model that fills the column has no room to be pushed.
        with self.assertRaisesRegex(ValueError, r"quieta.*pregunta «¿Cuántas horas.*reveal\.still.*reveal\.motion") as caught:
            self.two_pass(sc, tl, ASSETS, box=(100, 150, 1020, 950))
        self.assertNotIn("still y stillWhy", str(caught.exception))
        tl["questions"] = [{**QUIZ, "reveal": {"still": True, "stillWhy": "Se lee la explicación"}}]
        self.two_pass(sc, tl, ASSETS, box=(100, 150, 1020, 950))

    def test_eyebrows_slide_like_the_other_labels_and_stay_when_repeated(self):
        # C4: the eyebrow enters like the explain labels; the same eyebrow on the next beat simply stays.
        tl = clock(700, {"c1": 5, "c2": 300})
        score = self.score(None, tl, [{"at": "c1", "big": "Antes"}, {"at": "c2", "big": "Después"}])
        brows = [r for r in score["items"] if r["kind"] == "text" and r["text"] == "EL TIEMPO"]
        self.assertEqual([(r["a"], r["b"]) for r in brows], [(0, 300), (300, 700)])
        first, second = brows
        self.assertEqual(first["keys"][0][4], 0)  # slides in from transparent
        self.assertGreater(first["keys"][0][2], first["keys"][1][2])  # from below, as the labels do
        self.assertFalse(second.get("keys") or second.get("fade"))  # the same eyebrow just stays
        bars = [r for r in score["items"] if r["kind"] == "image" and (r["x"], r["y"]) == (131, 213)]
        self.assertTrue(bars and not any(r.get("keys") for r in bars))  # the accent bar is cut, never slid

    def test_a_beat_refuses_reveal(self):
        # B3: reveal belongs to the question's take (design.takes[<id>].reveal); in a beat it was ignored.
        tl = clock(900, {"c1": 5})
        with self.assertRaisesRegex(ValueError, r"reveal va en design\.takes"):
            self.score(None, tl, [{"at": "c1", "big": "Antes", "reveal": {"motion": "connect"}}])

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

    def test_clip_boxes_take_the_union_of_start_middle_and_end(self):
        from layout import preview_boxes

        blocks = {1: (100, 60, 300, 300), 5: (200, 100, 460, 450), 9: (150, 80, 250, 400), 20: (0, 0, 10, 10)}
        paths = {}
        for frame, block in blocks.items():
            pose = Image.new("RGBA", (560, 512), (0, 0, 0, 0))
            pose.paste((255, 0, 0, 255), block)
            paths[frame] = self.tmp / f"clip-{frame}.png"
            pose.save(paths[frame])
        asked = []

        def frames_for(job, assets, requests, preview=False, **_):
            asked.append(requests)
            return {"m": {f: paths[f] for f in requests["m"]}}

        assets = {"m": {"clips": {"a": [1, 9]}}}
        from unittest.mock import patch

        with patch("plates.frames_for", frames_for):
            box = preview_boxes(None, assets, {"m": {3, 20}})
        self.assertEqual(asked, [{"m": [1, 5, 9, 20]}])
        self.assertEqual(box("m", 3), [188, 108, 932, 912])
        self.assertEqual(box("m", 9), box("m", 1))
        self.assertEqual(box("m", 20), [0, 0, 32, 32])
        with self.assertRaisesRegex(ValueError, "Falta la caja de la pose"):
            box("m", 12)

    def test_stillness_names_the_beat_without_room_to_push(self):
        self.art.pose_box = lambda uid, frame: [0, 200, 1120, 1024]  # base bottom 882: on the caption band
        try:
            with self.assertRaisesRegex(ValueError, r"quieta.*escena s.*paso c1.*sin sitio para acercar la maqueta"):
                self.score(None, clock(600, {"c1": 5}), [{"at": "c1", "big": "Una idea"}])
        finally:
            del self.art.pose_box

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
            job, tl = stub_job(Path(tmp) / "job", Cache(tmp, reuse=fonts()), 2)
            from unittest.mock import patch

            with patch("plates.frames_for", fake_previews(tmp, calls=calls)):
                artwork, specs = composition(job, tl, ASSETS)
            (requests, preview), = calls
            self.assertTrue(preview)
            # Only the start, middle and end of the clip the strips use, as `previa` renders them.
            self.assertEqual(requests, {"network": [1, 19, 38]})
            used = {f for s in specs["scenes"] for r in models(s) for f in r["frames"]}
            self.assertGreater(len(used), 3)
            # 560 x 512 block (100, 60, 460, 450), doubled, and every pose of the clip padded 12 px.
            for frame in (1, 7, 38):
                self.assertEqual(artwork.pose_box("network", frame), [188, 108, 932, 912])
            self.assertTrue(all(r.get("box") for s in specs["scenes"] for r in models(s)))
            empty = lambda job, assets, requests, preview=False, **_: {}
            job, tl = stub_job(Path(tmp) / "otro", Cache(tmp), 2)
            with patch("plates.frames_for", empty), self.assertRaisesRegex(ValueError, "Falta la pose de vista previa"):
                composition(job, tl, ASSETS)


STAGE = (40, 250, 1880, 770)  # protagonista: opaque model box (spec §4)


class LayoutTests(unittest.TestCase):
    """Version 2 compositions: protagonista, doble and the moves between them (spec §4)."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.tmp = Path(tmp.name)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def pose(self, name, box):
        """Stub of Task 5's accessor: every pose has this opaque box, in 1120 x 1024 pose pixels."""
        return list(box)

    def score(self, tl, beats, pose=None, assets=None, collect_only=False):
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        if pose is not None:
            self.art.pose_box = pose if callable(pose) else (lambda uid, frame: pose)
        try:
            return scene_score(self.art, sc, tl, assets or ASSETS, "opo", ["s"], 2, collect_only)
        finally:
            if pose is not None:
                del self.art.pose_box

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

    def test_protagonista_without_boxes_fails_outside_the_first_pass(self):
        beat = {"at": "c1", "big": "La sede", "layout": "protagonista"}
        with self.assertRaisesRegex(ValueError, "Falta la caja de la pose para encajar la maqueta · network"):
            self.score(clock(240, {"c1": 5}), [beat])
        # composition's first pass has no accessor yet: the whole pose stands in for the opaque box.
        (strip,) = models(self.score(clock(240, {"c1": 5}), [beat], collect_only=True))
        self.assertAlmostEqual(strip["scale"], 520 / 1024, delta=4e-3)

        def missing(uid, frame):
            raise ValueError(f"Falta la caja de la pose · {uid} · {frame}")

        with self.assertRaisesRegex(ValueError, "Falta la caja de la pose"):
            self.score(clock(240, {"c1": 5}), [beat], missing)

    def test_first_pass_skips_what_depends_on_the_box_but_not_real_errors(self):
        beats = [
            {"at": "c1", "big": "Primera idea"},
            {"at": "c2", "big": "La sede", "detail": "De cerca", "layout": "protagonista"},
        ]
        tl = clock(300, {"c1": 5, "c2": 150})
        whole = [0, 0, 1120, 1024]  # a fully opaque pose would cover the header in lateral
        with self.assertRaisesRegex(ValueError, "tapa un rótulo"):
            self.score(tl, beats, whole)
        for pose in (whole, None):
            score = self.score(tl, beats, pose, collect_only=True)
            self.assertEqual({f for r in models(score) for f in r["frames"]}, {1})
        self.score(tl, beats, self.pose("small", (300, 412, 820, 612)))  # the real box fits
        with self.assertRaisesRegex(ValueError, "Composición desconocida · central"):
            self.score(tl, [{"at": "c1", "big": "x", "layout": "central"}], collect_only=True)
        second = {"modelId": "network", "pose": 99, "label": "Después"}
        with self.assertRaisesRegex(ValueError, "Pose fuera de la maqueta"):
            self.score(tl, [{"at": "c1", "big": "x", "detail": "a", "layout": "doble", "second": second}],
                       collect_only=True)  # fmt: skip

    def test_first_pass_skips_pins_and_rings(self):
        assets = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"DIST1": [400, 600]}}}
        beats = [{"at": "c1", "big": "Una idea", "pins": [{"anchor": "DIST1", "text": "DIST1"}],
                  "rings": [{"anchor": "DIST1"}]}]  # fmt: skip
        with self.assertRaisesRegex(ValueError, "Falta la caja de la maqueta"):
            self.score(clock(240, {"c1": 5}), beats, assets=assets)  # pins need the box
        score = self.score(clock(240, {"c1": 5}), beats, assets=assets, collect_only=True)
        self.assertFalse([r for r in score["items"] if r.get("role") in ("pin", "ring")])
        self.assertEqual(len(models(score)), 1)

    def test_stillness_failure_names_scene_and_beat(self):
        # An inset (conversion) beat has no push: a long hold over it is still, with no blocked push to explain.
        beat = {"at": "c1", "big": "Una idea", "conversion": "1 h = 3 600 s"}
        with self.assertRaises(ValueError) as caught:
            self.score(clock(700, {"c1": 5}), [beat])
        message = str(caught.exception)
        self.assertRegex(message, r"^Escena quieta más de 10 s · \[\[\d+, \d+\]\] · escena s · paso c1 \(fotogramas")
        self.assertNotIn("sin sitio para acercar", message)

    def test_static_model_may_not_cross_an_entering_label(self):
        from layout import check_motion

        b = Board(self.art, "p", 200)
        i = b.model(0, 200, "network", [1], x=960, y=510, scale=1.0)
        b.text(100, 200, 800, 500, "Visible", 42, 400)
        row = b.items[i]
        row["extent"] = [[1120, 1024], [300, 412, 820, 612]]
        row["box"] = [700, 410, 1220, 610]
        b.slide(len(b.items) - 1, 12)
        b.items[-1]["b"] = 112  # only seen while it enters: a strip that never changes place gets no waiver
        with self.assertRaisesRegex(ValueError, "tapa un rótulo · Visible"):
            check_motion(dict(items=b.items, questions=[]))

    def test_pin_after_a_layout_change_clears_the_headline(self):
        # Reviewer's probe: opaque box (200, 150, 920, 874), lateral then protagonista, a pin in the second.
        assets = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"DIST1": [560, 512]}}}
        beats = [
            {"at": "c1", "big": "Primera idea"},
            {"at": "c2", "big": "La sede", "detail": "De cerca", "layout": "protagonista",
             "pins": [{"anchor": "DIST1", "text": "Distribuidor"}]},
        ]  # fmt: skip
        score = self.score(clock(330, {"c1": 5, "c2": 200}), beats, [200, 150, 920, 874], assets)
        (strip,) = models(score)
        self.assertEqual(strip["cuts"], [200])
        label = next(r for r in score["items"] if r.get("role") == "pin" and r["kind"] == "text")
        stroke = next(r for r in score["items"] if r.get("role") == "pin" and r["kind"] == "image")
        texts = [r for r in self.explained(score) if r.get("role") != "pin" and r["a"] < label["b"] and r["b"] > label["a"]]
        with Image.open(self.art.media[stroke["path"]]) as image:
            hw, hh = image.size[0] / 2, image.size[1] / 2
        extent = strip["extent"]
        for f in range(label["a"], label["b"]):
            lx, ly, _, alpha = sample(label, f)
            if alpha < 1:
                continue
            dx, dy = lx - label["x"], ly - label["y"]
            box = [label["box"][0] + dx, label["box"][1] + dy, label["box"][2] + dx, label["box"][3] + dy]
            cx, cy = sample(stroke, f)[:2]
            line = [cx - hw, cy - hh, cx + hw, cy + hh]
            self.assertFalse(overlaps(box, screen_box(extent, [sample(strip, f)[:3]])), f)
            for t in texts:
                self.assertFalse(overlaps(box, t["box"]), (f, t["text"]))
                self.assertFalse(overlaps(line, t["box"]), (f, t["text"]))
            if f >= 212:  # in protagonista the 190-250 band belongs to the headline
                band = [40, 190, 1880, 250]
                self.assertFalse(overlaps(box, band) or overlaps(line, band), (f, box, line))

    def test_doble_pin_follows_the_first_model(self):
        # The second model carries on from the first doble beat, so its strip comes before the new first one.
        assets = {"network": {"clips": {"connect": [1, 38]}}, "sede": {"clips": {"open": [1, 20]}, "anchors": {"CPD": [400, 600]}}}
        second = {"modelId": "network", "pose": 38, "label": "Después"}
        beats = [
            {"at": "c1", "big": "Dos vistas", "detail": "Antes", "layout": "doble", "second": second},
            {"at": "c2", "big": "Otra sede", "detail": "Ahora", "layout": "doble", "second": second,
             "modelId": "sede", "pins": [{"anchor": "CPD", "text": "CPD"}]},
        ]  # fmt: skip
        tl = clock(400, {"c1": 5, "c2": 150})
        score = self.score(tl, beats, self.pose("small", (300, 412, 820, 612)), assets)
        sede = next(r for r in models(score) if r["id"] == "sede")
        kept = next(r for r in models(score) if set(r["frames"]) == {38})
        self.assertLess(score["items"].index(kept), score["items"].index(sede))
        (stroke,) = [r for r in score["items"] if r.get("role") == "pin" and r["kind"] == "image"]
        f = stroke["a"] + 20
        cx = sample(stroke, f)[0]
        self.assertLess(abs(screen([400, 600], sede, f)[0] - cx), abs(screen([400, 600], kept, f)[0] - cx))

    def test_composition_places_protagonista_with_the_preview_box(self):
        from unittest.mock import patch

        from layout import composition
        from test_compat import fake_previews

        beat = {"at": "c1", "big": "La sede", "detail": "De cerca", "layout": "protagonista"}
        cfg = {
            "manifest": {"track": "opo", "lesson": "op0m0"},
            "scenes": [{"id": "s"}],
            "title": "Episodio de prueba",
            "designVersion": 2,
        }
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "job"
            home.mkdir()
            scene = {**BASE, "art": {"modelId": "network", "beats": [beat]}}
            job = SimpleNamespace(cfg=cfg, scenes=[scene], slug="prueba", home=home, engine=HERE.parent,
                                  cache=Cache(tmp, reuse=fonts()))  # fmt: skip
            # 560 x 512 block (150, 150, 410, 350): far smaller than the whole pose.
            with patch("plates.frames_for", fake_previews(tmp, box=(150, 150, 410, 350))):
                artwork, specs = composition(job, clock(300, {"c1": 5}), ASSETS)
        (strip,) = models(specs["scenes"][0])
        self.assertAlmostEqual(strip["scale"], 1.0, delta=1e-3)  # whole pose: 0.5078
        self.assertTrue(inside(strip["box"], STAGE), strip["box"])

    def test_entering_doble_fades_the_second_in_as_the_move_ends(self):
        beats = [
            {"at": "c1", "big": "Primera idea"},
            {"at": "c2", "big": "Dos vistas", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 38, "label": "Después"}},
        ]  # fmt: skip
        score = self.score(clock(400, {"c1": 5, "c2": 200}), beats, self.pose("small", (300, 412, 820, 612)))
        second = next(r for r in models(score) if r["frames"] == [38])
        self.assertEqual((second["a"], second["fade"]), (200 + 12 - 6, 6))

    def test_unknown_layout_and_lone_diagram_fail_clearly(self):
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

    def test_protagonista_and_doble_headlines_slide_from_above(self):
        # C3: from below, the headline would cross the model as it enters.
        second = {"modelId": "network", "pose": 38, "label": "Después"}
        for beat in (
            {"at": "c1", "big": "La sede", "detail": "De cerca", "layout": "protagonista"},
            {"at": "c1", "big": "Dos vistas", "detail": "Antes", "layout": "doble", "second": second},
        ):
            score = self.score(clock(240, {"c1": 5}), [beat], self.pose("small", (300, 412, 820, 612)))
            head = next(r for r in self.explained(score) if r["text"] == beat["big"])
            self.assertLess(head["keys"][0][2], head["keys"][1][2], beat["layout"])
            under = next(r for r in self.explained(score) if r["text"] == beat["detail"])
            self.assertGreater(under["keys"][0][2], under["keys"][1][2])  # the labels under the models: below

    def test_doble_to_doble_with_another_second_pose_crossfades(self):
        # C8: the new second fades in while the old one fades out over the same 6 frames; no dip through empty.
        beats = [
            {"at": "c1", "big": "Dos vistas", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 38, "label": "Después"}},
            {"at": "c2", "big": "Otra vista", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 20, "label": "A medias"}},
        ]  # fmt: skip
        score = self.score(clock(400, {"c1": 5, "c2": 200}), beats, self.pose("small", (300, 412, 820, 612)))
        (old,) = [r for r in models(score) if r["frames"][0] == 38 and r["x"] > 960]
        (new,) = [r for r in models(score) if r["frames"] == [20]]
        self.assertEqual((new["a"], new["fade"]), (200, 6))
        self.assertEqual(old["b"], 207)
        self.assertNotEqual(old["ch"], new["ch"])
        for f in range(200, 207):
            fading = sample(old, f)[3]
            coming = min(1, 0.08 + 0.92 * (f - 200) / 6)
            self.assertGreaterEqual(fading + coming, 0.99, f)  # together they never leave the place empty
        self.assertEqual(sample(old, 199)[3], 1)
        self.assertEqual(sample(old, 206)[3], 0)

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
        row["cuts"] = [100]  # the strip changes place there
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
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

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
            ("Curva de viajero no válida", trip(curve=500)),  # true, or a height up to 400 px (test_creative)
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
