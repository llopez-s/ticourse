"""Simulated voice of the dry run: known takes keep their length and an uneven voice repeats itself."""

import unittest

from seco import FPS, lengths, simulated

TAKES = [
    {"id": "a", "tokens": [{"text": t} for t in ("La", "medida", "no", "basta.")]},
    {"id": "b", "tokens": [{"text": t} for t in ("Hace", "falta,", "además,", "probarla.")]},
]


class PaceTests(unittest.TestCase):
    def test_punctuation_and_letters_make_a_word_longer(self):
        short, long, stop = lengths([{"text": "no"}, {"text": "medida"}, {"text": "medida."}])
        self.assertLess(short, long)
        self.assertGreater(stop, long + 8)

    def test_a_slow_voice_takes_longer(self):
        self.assertAlmostEqual(simulated(TAKES, 1.5)["a"]["frames"], simulated(TAKES)["a"]["frames"] * 1.5, delta=1)

    def test_a_finished_take_keeps_its_length_at_any_pace(self):
        for pace, seed in ((0.8, 0), (1.4, 0), (1, 3)):
            times = simulated(TAKES, pace, seed, {"a": 4.0})
            self.assertEqual(times["a"]["frames"], 4 * FPS)
            self.assertEqual(times["a"]["words"], sorted(times["a"]["words"]))

    def test_an_uneven_voice_is_the_same_each_time(self):
        self.assertEqual(simulated(TAKES, seed=2), simulated(TAKES, seed=2))
        self.assertNotEqual(simulated(TAKES, seed=2), simulated(TAKES, seed=1))


if __name__ == "__main__":
    unittest.main()
