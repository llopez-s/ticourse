"""Turns between the voice and the poses, without running either."""

import unittest
from datetime import datetime, timedelta

from turnos import FREED, PAUSED, VOICE, Turns, clock

NOW = datetime(2026, 12, 27, 18, 0)


class TurnTests(unittest.TestCase):
    def test_key_poses_go_first_even_when_the_voice_fits(self):
        turns = Turns()
        self.assertEqual(turns.next(NOW, VOICE + 5000, 5), "hitos")
        turns.ended("hitos", 0, NOW)
        self.assertEqual(turns.next(NOW, VOICE, 5), "voz")

    def test_poses_fill_the_time_in_which_the_voice_does_not_fit(self):
        turns = Turns()
        turns.ended("hitos", 0, NOW)
        self.assertEqual(turns.next(NOW, VOICE - 1, 5), "pases")
        self.assertEqual(turns.next(NOW, VOICE, 95), "pases")
        # Our own poses give their memory back; a CPU busy with other programs still rules the voice out.
        self.assertEqual(turns.next(NOW, VOICE - FREED, 20, posing=True), "voz")
        self.assertEqual(turns.next(NOW, VOICE - FREED, 95, posing=True), "pases")

    def test_poses_paused_by_the_machine_rest_a_minute(self):
        turns = Turns()
        turns.ended("hitos", PAUSED, NOW)
        self.assertIsNone(turns.next(NOW + timedelta(seconds=59), VOICE, 5))
        self.assertEqual(turns.next(NOW + timedelta(minutes=1), VOICE, 5), "hitos")

    def test_the_voice_waits_for_its_hour(self):
        turns = Turns(clock("22:00", NOW))
        turns.ended("hitos", 0, NOW)
        self.assertEqual(turns.next(NOW, VOICE, 5), "pases")
        self.assertEqual(turns.next(NOW + timedelta(hours=4), VOICE, 5), "voz")

    def test_each_fall_of_the_voice_waits_longer_and_asks_for_more_memory(self):
        turns = Turns()
        turns.ended("hitos", 0, NOW)
        turns.ended("voz", PAUSED, NOW)
        self.assertEqual(turns.next(NOW + timedelta(minutes=9), VOICE * 2, 5), "pases")
        later = NOW + timedelta(minutes=10)
        self.assertEqual(turns.next(later, VOICE + 399, 5), "pases")
        self.assertEqual(turns.next(later, VOICE + 400, 5), "voz")
        turns.ended("voz", PAUSED, later)
        self.assertFalse(turns.voice_allowed(later + timedelta(minutes=19)))

    def test_it_ends_when_everything_is_done(self):
        turns = Turns()
        for phase in ("hitos", "pases", "voz"):
            turns.ended(phase, 0, NOW)
        self.assertIsNone(turns.next(NOW, VOICE, 5))
        self.assertEqual(turns.left, [])

    def test_an_hour_just_gone_is_today_and_an_old_one_is_tomorrow(self):
        self.assertEqual(clock("17:30", NOW).day, 27)
        self.assertEqual(clock("02:00", NOW), datetime(2026, 12, 28, 2, 0))


if __name__ == "__main__":
    unittest.main()
