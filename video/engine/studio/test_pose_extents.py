import unittest

from layout import covers


class PoseExtentTests(unittest.TestCase):
    """A strip is judged by the pose it shows in each frame, not by the union of all its poses."""

    def row(self, **extra):
        # 600 × 400 frame centred at (960, 540); the union reaches the right edge, pose 10 stays on the left half.
        return {
            "a": 0,
            "b": 20,
            "x": 960,
            "y": 540,
            "scale": 1,
            "extent": [[600, 400], [0, 0, 600, 400]],
            **extra,
        }

    def label(self):
        # A label over the right half of the strip, fully visible for the whole span.
        return {"a": 0, "b": 20, "x": 1150, "y": 540, "box": [1100, 500, 1240, 580]}

    def test_union_extent_blocks_a_label_beside_a_quiet_pose(self):
        self.assertTrue(covers(self.row(), self.label()))

    def test_pose_extent_of_the_frame_shown_is_used(self):
        row = self.row(frames=[10] * 20, poseExtents={"10": [[600, 400], [0, 0, 280, 400]]})
        self.assertFalse(covers(row, self.label()))

    def test_a_pose_that_reaches_the_label_still_blocks_it(self):
        frames = [10] * 10 + [30] * 10
        extents = {"10": [[600, 400], [0, 0, 280, 400]], "30": [[600, 400], [0, 0, 600, 400]]}
        self.assertTrue(covers(self.row(frames=frames, poseExtents=extents), self.label()))


if __name__ == "__main__":
    unittest.main()
