"""A recognizer timestamp must not put a word at the start of a long pause."""

import unittest
import numpy as np
from onsets import annotate
from alignment import boundaries, compare


class PauseTests(unittest.TestCase):
    def setUp(self):
        self.words = [
            dict(w="media", a=0.01, b=0.2, prob=0.99),
            dict(w="y", a=0.2, b=0.74, prob=0.60),
            dict(w="tarda", a=0.74, b=0.99, prob=0.99),
        ]
        self.take = dict(
            id="demo",
            spoken="media y tarda",
            display="media y tarda",
            tokens=[dict(spokenStart=i) for i in range(3)],
        )
        self.voice = np.sin(2 * np.pi * 163 * np.arange(24000) / 24000) * 0.36
        self.voice[8640:16080] = 0

    def test_move_only_when_the_dry_take_contains_a_clear_break(self):
        marked = annotate(self.words, self.voice, 24000)
        self.assertAlmostEqual(marked[1]["onset"], 0.67)
        self.assertEqual(marked[1]["quietMs"], 310)
        self.assertEqual(marked[1]["a"], 0.2)
        self.assertNotIn("onset", self.words[1])
        self.assertEqual(boundaries(self.take, marked, 1, 30), [0, 20, 22, 30])
        result = compare(self.take, dict(words=marked, text="media y tarda"))
        self.assertEqual(result["adjustedStarts"], [dict(word="y", raw=0.2, onset=0.67, quietMs=310)])

    def test_do_not_move_acronyms_names_pauses_between_words_or_single_transients(self):
        for value in ["IP", "2", "Día", "Más"]:
            altered = [self.words[0], {**self.words[1], "w": value}, self.words[2]]
            self.assertEqual(annotate(altered, self.voice, 24000), altered)
        for signal in [np.zeros(24000), np.ones(24000), np.r_[self.voice[:16081], np.zeros(7919)]]:
            self.assertEqual(annotate(self.words, signal, 24000), self.words)
        self.words[0]["b"] = 0.10
        self.assertEqual(annotate(self.words, self.voice, 24000), self.words)

    def test_refined_onset_does_not_change_an_unmatched_previous_word(self):
        take = dict(
            id="demo",
            spoken="de media y tarda",
            display="de media y tarda",
            tokens=[dict(spokenStart=i) for i in range(4)],
        )
        recognition = [{"w": "de", "a": 0, "b": 0.1}, *[{**r} for r in self.words]]
        recognition[1].update(w="medio", a=0.1)
        raw = boundaries(take, recognition, 1, 30)
        revised = boundaries(take, annotate(recognition, self.voice, 24000), 1, 30)
        self.assertEqual(revised, [0, raw[1], 20, 22, 30])
