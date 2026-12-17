import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from motion import Motion, runs, check_digit, guide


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

    def _keyed_row(self, root, keys):
        (root / "mq").mkdir()
        for f in (1, 2):
            im = Image.new("RGBA", (200, 300))
            ImageDraw.Draw(im).rectangle((0, 0, 99 + 60 * (f - 1), 299), fill="#ffffff")
            im.save(root / "mq" / f"f{f:04}.png")
        return dict(a=10, b=60, kind="model", id="mq", frames=[1] * 10 + [2] * 40, scale=0.77, x=960, y=540, keys=keys)

    def test_pose_footprint_follows_keys(self):
        keys = [[0, 960, 540, 0.77, 1], [40, 960, 540, 0.85, 1]]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            row = self._keyed_row(root, keys)
            study = Motion(dict(scenes=[dict(items=[row])]), dict(scenes=[{"from": 0}]), root)
            path = root / "mq" / "f0002.png"
            # i = 10 is scene frame 20 (a = 10, so i = 10 -> 20), halfway through the keys: scale 0.81, not the fixed 0.77.
            self.assertTrue(np.array_equal(study.pose(row, 10), guide(path, 0.81, 960, 540, 4)))
            self.assertFalse(np.array_equal(study.pose(row, 10), guide(path, 0.77, 960, 540, 4)))

    def test_pose_footprint_scales_with_alpha_and_static_rows_are_unchanged(self):
        keys = [[0, 960, 540, 0.8, 0.5], [100, 960, 540, 0.8, 0.5]]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            row = self._keyed_row(root, keys)
            study = Motion(dict(scenes=[dict(items=[row])]), dict(scenes=[{"from": 0}]), root)
            path = root / "mq" / "f0002.png"
            full = guide(path, 0.8, 960, 540, 4).astype("float64")
            bg = 0.2126 * 0x12 + 0.7152 * 0x30 + 0.0722 * 0x47
            self.assertTrue(np.allclose(study.pose(row, 10), bg + (full - bg) * 0.5))
            plain = {k: v for k, v in row.items() if k != "keys"}
            study = Motion(dict(scenes=[dict(items=[plain])]), dict(scenes=[{"from": 0}]), root)
            self.assertTrue(np.array_equal(study.pose(plain, 10), guide(path, 0.77, 960, 540, 4)))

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
