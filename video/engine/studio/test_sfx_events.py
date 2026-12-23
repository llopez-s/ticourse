"""Version 2 scores record their motion events in `score["sfx"]` for the automatic effects (spec §10)."""

import tempfile
import unittest
from types import SimpleNamespace

from cache import HERE, Cache
from font_store import fonts
from graphics import Artwork
from layout import scene_score
from test_default_motion import ANCHORED, ASSETS, BASE, SPOKEN, WORD_FRAMES, clock, spoken_clock, trip


class SfxEventTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def travel(self, travel, version=2, **beat):
        take = {"id": "t", "display": SPOKEN, "cues": [{"id": "c1", "displayIndex": 0}]}
        art = {"modelId": "network", "beats": [{"at": "c1", "big": "El viaje", "travel": travel, **beat}]}
        sc = {**BASE, "takes": [take], "art": art}
        return scene_score(self.art, sc, spoken_clock(600), ANCHORED, "opo", ["s"], version=version)

    def layouts(self, **second):
        beats = [{"at": "c1", "big": "Primera idea"}, {"at": "c2", "big": "La sede", "layout": "protagonista", **second}]
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        self.art.pose_box = lambda uid, frame: (300, 412, 820, 612)
        try:
            return scene_score(self.art, sc, clock(400, {"c1": 5, "c2": 200}), ASSETS, "opo", ["s"], version=2)
        finally:
            del self.art.pose_box

    def test_traveller_arrival_is_a_ping2(self):
        score = self.travel([trip()])
        self.assertEqual(score["sfx"], [["ping2", WORD_FRAMES[SPOKEN.split().index("centro")], "llegada"]])

    def test_ring_starts_a_ding_and_replaces_the_arrival_ping(self):
        # trip(ring=True) rings on the arrival frame: one effect, the ring's.
        arrival = WORD_FRAMES[SPOKEN.split().index("centro")]
        self.assertEqual(self.travel([trip(ring=True)])["sfx"], [["ding", arrival, "anillo"]])
        explicit = self.travel([trip()], rings=[{"anchor": "DIST1", "word": "sale"}])["sfx"]
        self.assertEqual(explicit, [["ding", 60, "anillo"], ["ping2", arrival, "llegada"]])

    def test_layout_change_between_beats_is_a_whoosh(self):
        self.assertEqual(self.layouts()["sfx"], [["whoosh", 200, "composición"]])

    def test_step_can_opt_out(self):
        self.assertEqual(self.layouts(sfx=False)["sfx"], [])
        self.assertEqual(self.travel([trip(ring=True)], sfx=False)["sfx"], [])

    def test_model_change_and_first_beat_have_no_whoosh(self):
        beats = [{"at": "c1", "big": "Primera idea"}, {"at": "c2", "big": "Otra", "model": "network"}]
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        score = scene_score(self.art, sc, clock(400, {"c1": 5, "c2": 200}), ASSETS, "opo", ["s"], version=2)
        self.assertEqual(score["sfx"], [])
        self.assertEqual([e for e in self.layouts()["sfx"] if e[1] < 100], [])

    def test_ring_just_before_arrival_keeps_only_the_ding(self):
        arrival = WORD_FRAMES[SPOKEN.split().index("centro")]
        # "pasa" is a word some frames before the arrival: the ring ends inside the arrival's window.
        late = self.travel([trip()], rings=[{"anchor": "CPD", "word": "al"}])["sfx"]
        self.assertEqual([e[0] for e in late], ["ding"])
        self.assertLess(late[0][1], arrival)

    def test_silent_ring_does_not_hide_the_arrival(self):
        both = self.travel([trip()], rings=[{"anchor": "CPD", "word": "al"}], sfx=False)["sfx"]
        self.assertEqual(both, [])

    def test_version_1_has_no_sfx_key(self):
        beats = [{"at": "c1", "big": "Primera idea"}]
        sc = {**BASE, "art": {"modelId": "network", "beats": beats}}
        self.assertNotIn("sfx", scene_score(self.art, sc, clock(400, {"c1": 5}), ASSETS, "opo", ["s"], version=1))

    def test_events_are_sorted_and_deterministic(self):
        one = self.travel([trip()], rings=[{"anchor": "DIST1", "word": "sale"}])["sfx"]
        two = self.travel([trip()], rings=[{"anchor": "DIST1", "word": "sale"}])["sfx"]
        self.assertEqual(one, two)
        self.assertEqual(one, sorted(one, key=lambda e: (e[1], e[0])))


if __name__ == "__main__":
    unittest.main()
