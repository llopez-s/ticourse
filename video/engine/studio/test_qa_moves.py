"""QA of a version 2 master: the montage's own fast changes are expected (frames.schedule)."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from cache import HERE, Cache
from frames import moved, schedule
from font_store import fonts
from graphics import Artwork
from layout import scene_score

ASSETS = {"network": {"clips": {"connect": [1, 38]}}}


def clock(n, cues):
    return {
        "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
        "segments": [{"id": "t", "from": 12}],
        "think": [],
        "questions": [],
        "cues": cues,
    }


class LayoutMoveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))
        cls.art.pose_box = lambda uid, frame: [300, 412, 820, 612]

    def test_qa_expects_the_frames_of_a_layout_move(self):
        # QA stopped with «Corte brusco ajeno al montaje» two frames into a lateral to protagonista move.
        beats = [
            {"at": "c1", "big": "Primera idea"},
            {"at": "c2", "big": "La sede", "detail": "Vista de cerca", "layout": "protagonista"},
            {"at": "c3", "big": "Dos vistas", "detail": "Antes", "layout": "doble",
             "second": {"modelId": "network", "pose": 38, "label": "Después"}},
        ]  # fmt: skip
        tl = clock(600, {"c1": 5, "c2": 200, "c3": 400})
        sc = {"id": "s", "title": "El tiempo", "takes": [{"id": "t"}], "art": {"modelId": "network", "beats": beats}}
        score = scene_score(self.art, sc, tl, ASSETS, "opo", ["s"], 2)
        _, cuts, _, _ = schedule({"scenes": [score]}, tl)
        self.assertTrue(set(range(200, 213)) <= cuts)  # the move into protagonista
        self.assertTrue(set(range(400, 413)) <= cuts)  # the move into doble
        (second,) = [r for r in score["items"] if r["kind"] == "model" and r["frames"] == [38]]
        self.assertTrue(set(range(second["a"], second["a"] + 7)) <= cuts)  # the second model fades in
        # A slow push and a still hold are not changes QA should expect: a jump there is still an error.
        self.assertFalse({100, 300, 500} & cuts)

    def test_only_brief_key_segments_and_fades_count(self):
        push = dict(a=0, b=400, keys=[[0, 1395, 488, 0.77, 1], [300, 1395, 488, 0.83, 1]])
        self.assertEqual(moved(push), set())
        move = dict(a=0, b=400, fade=6, keys=[[100, 1395, 488, 0.77, 1], [112, 960, 510, 1.0, 1]])
        self.assertEqual(moved(move), set(range(0, 7)) | set(range(100, 113)))

    def test_the_bars_of_a_chart_may_fade_together(self):
        # Three wide bars leaving at once change more of the picture than a cut does.
        keys = [[92, 900, 400, 1, 1], [99, 900, 400, 1, 0]]
        bar = dict(kind="image", role="bar", a=10, b=100, keys=keys)
        score = {"id": "s", "duration": 200, "version": 2, "markers": {}, "beats": [], "questions": [], "items": [bar]}
        with patch("frames.validate"):
            _, cuts, _, _ = schedule({"scenes": [score]}, clock(200, {}))
        self.assertEqual(cuts, {10, 100, *range(92, 100)})


if __name__ == "__main__":
    unittest.main()
