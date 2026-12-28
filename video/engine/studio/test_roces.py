"""Overlap of coplanar faces, without Blender."""

import unittest

from roces import area, shared

SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


class SharedTests(unittest.TestCase):
    def test_the_common_area_does_not_depend_on_the_turn(self):
        moved = [(x + 0.5, y + 0.5) for x, y in SQUARE]
        self.assertAlmostEqual(shared(SQUARE, moved), 0.25)
        self.assertAlmostEqual(shared(SQUARE[::-1], moved), 0.25)
        self.assertAlmostEqual(shared(SQUARE, moved[::-1]), 0.25)

    def test_one_inside_the_other_counts_whole(self):
        inside = [(0.5, 0.2), (0.8, 0.5), (0.5, 0.8), (0.2, 0.5)]
        self.assertAlmostEqual(shared(SQUARE, inside), area(inside))
        self.assertAlmostEqual(shared(inside, SQUARE), area(inside))

    def test_faces_that_only_touch_or_are_apart_share_nothing(self):
        for step in (1, 3):
            self.assertAlmostEqual(shared(SQUARE, [(x + step, y) for x, y in SQUARE]), 0)


if __name__ == "__main__":
    unittest.main()
