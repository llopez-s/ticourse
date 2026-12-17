"""Crop proposals require a complete ground truth, without changing its files."""

import unittest
import tempfile
from pathlib import Path
from calibration import select, group, proposal_cost, candidate, propose
from PIL import Image, ImageDraw


class CalibrationTests(unittest.TestCase):
    def test_partial_reflection_and_alpha_are_inside_the_padded_window(self):
        im = Image.new("RGBA", (600, 480), "#051529")
        other = im.copy()
        draw = ImageDraw.Draw(other)
        draw.rectangle((178, 140, 261, 236), fill="#346889")
        draw.point((322, 301), fill=(5, 21, 41, 180))
        left, bottom, right, top = candidate(im.convert("RGBa"), other.convert("RGBa"))
        self.assertLess(left, 178 / 600)
        self.assertLess(bottom, 1 - 301 / 480)
        self.assertGreater(right, 322 / 600)
        self.assertGreater(top, 1 - 140 / 480)
        third = Image.new("RGBA", im.size, "#eab855")
        self.assertIsNone(candidate(im.convert("RGBa"), third.convert("RGBa")))

    def test_beneficial_extra_background_is_charged_and_never_uses_another(self):
        small = (0.2, 0.1, 0.4, 0.5)
        big = (0.1, 0.1, 0.9, 0.95)
        other = (0.201, 0.1, 0.404, 0.521)
        plans = {
            1: {2: small, 3: big, 4: big, 5: big, 6: big},
            3: {4: small, 5: other, 6: other},
            2: {3: big},
        }
        selected = select(range(1, 7), plans)
        self.assertEqual(selected[1], (None, None))
        self.assertEqual(selected[3], (None, None))
        self.assertEqual(selected[4][0], 3)
        rows = group(selected)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1][:3], [4, 6, 3])
        self.assertLess(proposal_cost(rows, 6), 0.42)

    def test_full_render_sample_never_becomes_a_production_rule(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = {}
            for frame in range(1, 8):
                im = Image.new("RGBA", (560, 480), "#071929")
                x = 100 + frame * 10
                ImageDraw.Draw(im).rectangle([x, 206, x + 22, 256], fill="white")
                files[frame] = Path(tmp) / f"{frame}.png"
                im.save(files[frame])
            steps = []
            rows = propose({"up": [1, 7]}, files, lambda f, total: steps.append((f, total)))
            self.assertTrue(rows)
            self.assertEqual(steps[-1], (7, 7))
            self.assertEqual(sorted(Path(tmp).iterdir()), list(files.values()))
            self.assertTrue(all(1 <= x <= y <= 7 and f not in range(x, y + 1) for x, y, f, _ in rows))
