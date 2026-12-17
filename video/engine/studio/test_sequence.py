"""Memory limits and local scene timing in a long sequence. No Blender needed."""

import unittest
from unittest.mock import Mock, patch
from pathlib import Path
from types import SimpleNamespace
from edit import sequence, vse_limits
from resources import MIB


class SequenceTests(unittest.TestCase):
    def test_avoid_reserving_the_large_cache_on_a_busy_desktop(self):
        for free in (0, 1700, 2607, 3199):
            self.assertEqual(vse_limits(False, free), (256, 1824))
        self.assertEqual(vse_limits(False, 3200), (640, 2160))
        self.assertEqual(vse_limits(True, 2800), (640, 1200))

    def test_bound_the_strip_count_and_reassess_memory_between_groups(self):
        job = Mock(tools={"ffprobe": "probe"}, cfg={"title": "Serie"})
        job.cache.base = Path("cache")
        parts = [dict(score=dict(id=i, duration=120)) for i in range(7)]
        remaining = [SimpleNamespace(available=n * MIB) for n in (2607, 3650, 2450)]
        with patch("resources.psutil.virtual_memory", side_effect=remaining):
            sequence(job, Path("root"), parts, False)
        self.assertEqual(job.tune.call_count, 3)
        self.assertEqual(
            [x.args for x in job.reserve.call_args_list], [(1824, 530), (2160, 530), (1824, 510)]
        )
        self.assertEqual([x.kwargs["frames"] for x in job.record.call_args_list], [360, 360, 120])
        calls = job.blender.call_args_list
        self.assertEqual([x.args[1]["cacheMiB"] for x in calls], [256, 640, 256])
        self.assertEqual(
            [x.args[2] for x in calls], ["secuenciador", "secuenciador-0004", "secuenciador-0007"]
        )
        self.assertEqual([part for x in calls for part in x.args[1]["jobs"]], parts)

    def test_no_blender_until_all_required_memory_is_available(self):
        job = Mock()
        job.reserve.side_effect = RuntimeError("recursos")
        with self.assertRaisesRegex(RuntimeError, "recursos"):
            sequence(job, Path("root"), [{"score": {"duration": 60}}], True)
        job.blender.assert_not_called()
