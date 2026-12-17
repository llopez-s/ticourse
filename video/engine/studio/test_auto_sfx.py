from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import mix
from cache import Cache, atomic
import test_mix

SOUNDS = {n: {"file": n + ".mp3"} for n in ("ping2", "ding", "whoosh")}


def specs(*scenes):
    return {"scenes": list(scenes)}


def scene(sfx, questions=()):
    return {"sfx": [list(x) for x in sfx], "questions": list(questions)}


def tl_of(*starts):
    return {"scenes": [{"from": s} for s in starts]}


class AutoSfxTests(unittest.TestCase):
    def test_rate_limits(self):
        events = [("ping2", 150 * i, "llegada") for i in range(10)]
        kept, dropped = mix.auto_sfx(specs(scene(events)), tl_of(0), [], True, SOUNDS)
        self.assertLessEqual(len(kept), 6)
        self.assertEqual(len(kept) + len(dropped), 10)
        frames = [f for _, f in kept]
        self.assertTrue(all(b - a >= 120 for a, b in zip(frames, frames[1:])))
        for f in frames:
            self.assertLessEqual(sum(1 for g in frames if f <= g < f + 1800), 6)

    def test_drops_inside_countdown_and_near_directed(self):
        q = {"from": 300, "count": 400, "answerAt": 700}
        events = [("ding", 500, "anillo"), ("whoosh", 1060, "cambio"), ("ping2", 2000, "llegada")]
        kept, dropped = mix.auto_sfx(
            specs(scene(events, [q])), tl_of(1000 - 1000), [("check", 1120)], True, SOUNDS
        )
        self.assertEqual(kept, [("ping2", 2000)])
        self.assertEqual({d["name"]: d["reason"] for d in dropped}, {"ding": "pregunta", "whoosh": "dirigido"})

    def test_scene_offset_is_added(self):
        kept, _ = mix.auto_sfx(specs(scene([]), scene([("ding", 10, "anillo")])), tl_of(0, 500), [], True, SOUNDS)
        self.assertEqual(kept, [("ding", 510)])

    def test_disabled_returns_nothing(self):
        events = [("ding", 10, "anillo")]
        self.assertEqual(mix.auto_sfx(specs(scene(events)), tl_of(0), [], False, SOUNDS), ([], []))

    def test_unknown_sound_is_a_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Sonido automático desconocido"):
            mix.auto_sfx(specs(scene([("nada", 10, "x")])), tl_of(0), [], True, SOUNDS)


class MixIntegrationTests(test_mix.MixTests):
    def setUp(self):
        super().setUp()
        atomic(self.home / "sfx/sfx.json", {"sounds": {**SOUNDS, "check": {"file": "check.mp3"}}})
        for n in ("ping2", "ding", "whoosh", "check"):
            (self.home / "sfx" / (n + ".mp3")).write_bytes(n.encode())
        self.tl["cues"] = {"m": 50}
        self.job.cfg = {"sfx": {"m": "check"}}
        montage = {**scene([("ding", 300, "anillo"), ("whoosh", 60, "cambio")]), "id": "s1"}
        atomic(self.home / "montaje.json", specs(montage))
        self.tl["scenes"] = [{"id": "s1", "from": 0}]  # mix matches montage scenes by id (C6)
        self.seen = []
        real = self.processor.effects.side_effect

        def spy(*args):
            self.seen.append(list(args[4]))
            return real(*args)

        self.processor.effects.side_effect = spy

    def test_v1_mix_key_unchanged(self):
        stems, _ = self.invoke(self.processor)
        base = (stems["Efectos"], self.seen[-1])
        self.assertEqual(base[1], [("check", 50)])
        self.job.cfg = {"sfx": {"m": "check"}, "designVersion": 1, "autoSfx": True}
        stems, _ = self.invoke(self.processor)
        self.assertEqual(stems["Efectos"], base[0])

    def test_v2_adds_automatic_events_and_reports_drops(self):
        self.job.cfg = {"sfx": {"m": "check"}, "designVersion": 2, "autoSfx": True}
        self.invoke(self.processor)
        self.assertEqual(self.seen[-1], [("check", 50), ("ding", 300)])
