import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from motion import Motion, runs, check_digit


class MotionTest(unittest.TestCase):
    def test_long_spoken_pause_outside_motion(self):
        self.assertEqual(list(runs([1, 2] + [2] * 180 + [3, 4], 7, "m")), [(8, 9, "m"), (189, 191, "m")])
        self.assertEqual(list(runs([1, 1, 1], 1, "m")), [])

    def test_clock_must_change_at_each_second_only(self):
        before = np.zeros((270, 480), dtype="int16")
        gray = before.copy()
        gray[60:70, 420:426] = 200
        args = ([1600, 200, 1720, 300], 152)
        check_digit(gray, before, *args, True)
        check_digit(gray, gray, *args, False)
        with self.assertRaisesRegex(ValueError, "Cuenta"):
            check_digit(gray, gray, *args, True)
        with self.assertRaisesRegex(ValueError, "Cuenta"):
            check_digit(gray, before, *args, False)

    def test_fine_details_disappear_at_480_but_full_resolution_exposes_a_freeze(self):
        row = dict(a=0, b=3, kind="model", id="reja", frames=[1, 2, 3], scale=1, x=840, y=480)
        score = dict(scenes=[dict(items=[row])])
        tl = dict(scenes=[{"from": 0}])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "reja").mkdir()
            for f in (1, 2, 3):
                # Alternating stripes exchange polarity in the first step, hold in the second.
                arr = (np.indices((128, 128))[1] + int(f == 1)) % 2
                pixels = np.full((128, 128), 128, dtype="uint8")
                pixels[16:112, 16:112] = arr[16:112, 16:112] * 96 + 80
                im = Image.fromarray(pixels).convert("RGBA")
                im.save(root / "reja" / f"f{f:04}.png")
            study = Motion(score, tl, root)
            for i in [1, 2]:
                study.update(i, study.pose(row, i), study.pose(row, i - 1))
            self.assertEqual(study.check()["insufficientSignal"], [1, 2])
            delta = study.pose(row, 1, 1) - study.pose(row, 0, 1)
            with patch("motion.decoded_step", return_value=delta) as decoder:
                verified, held = study.check("job", "movie")["fullResolution"]
                self.assertEqual(verified["support"], 1)
                self.assertTrue(verified["verified"])
                self.assertTrue(held["samePose"])
                self.assertFalse(held["verified"])
                decoder.assert_called_once_with("job", "movie", 1)
            with patch("motion.decoded_step", return_value=np.zeros_like(delta)):
                with self.assertRaisesRegex(ValueError, "inmóvil a 1080p"):
                    study.check("job", "movie")

    def test_new_label_cannot_disguise_a_frozen_model(self):
        row = dict(a=0, b=10, kind="model", id="accion", frames=[1, 1, 2], scale=1, x=1200, y=520)
        score = dict(scenes=[dict(items=[row])])
        tl = dict(scenes=[{"from": 20}])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "accion").mkdir()
            for f, x in ((1, 0), (2, 40)):
                im = Image.new("RGBA", (80, 80))
                ImageDraw.Draw(im).rectangle((x, 0, x + 39, 79), fill="#ffffff")
                im.save(root / "accion" / f"f{f:04}.png")
            study = Motion(score, tl, root)
            a = study.pose(row, 0)
            b = study.pose(row, 2)
            study.update(22, b, a)
            data = study.check()
            self.assertEqual(data["insufficientSignal"], [])
            self.assertEqual(data["changes"], 1)
            for image in (a.copy(), a - b + a):
                bad = Motion(score, tl, root)
                image[55:190, 8:210] = 250
                bad.update(22, image, a)
                with self.assertRaisesRegex(ValueError, "inmóvil"):
                    bad.check()
