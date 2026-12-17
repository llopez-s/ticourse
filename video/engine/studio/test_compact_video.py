"""Exercise the actual encoder with two short lossless holds, without Blender or private media."""

from pathlib import Path
import os
import shutil
import tempfile
from types import SimpleNamespace
import unittest

import numpy as np
from PIL import Image

from encode_stills import encode
from resources import run

FF = os.environ.get("FFMPEG", "ffmpeg")
PROBE = os.environ.get("FFPROBE", "ffprobe")


@unittest.skipUnless(shutil.which(FF) and shutil.which(PROBE), "Se requieren FFmpeg y FFprobe")
class CompactVideoTests(unittest.TestCase):
    def test_exact_hold_boundary_and_continuous_progress_at_both_sizes(self):
        for preview, width, height in ((True, 960, 540), (False, 1920, 1080)):
            with self.subTest(width=width), tempfile.TemporaryDirectory() as name:
                root = Path(name)
                job = SimpleNamespace(
                    logs=root, run_id="smoke", threads=3, tools={"ffmpeg": FF, "ffprobe": PROBE}
                )
                score = dict(id="s02", duration=11)
                bar = dict(path="line.png", x=960, width=640)
                Image.new("RGBA", (640, 7), (83, 233, 252, 255)).save(root / "line.png")
                paths = {0: root / "a.png", 5: root / "b.png"}
                for frame, path in paths.items():
                    image = Image.new("RGB", (width, height), (0, 0, 0))
                    if frame == 5:
                        image.paste((225, 225, 225), (10, 10, 90, 90))
                    image.save(path)
                dest = root / "video.mp4"
                encode(job, root, score, bar, paths, preview, dest)
                data = run(
                    [
                        FF,
                        "-nostdin",
                        "-v",
                        "error",
                        "-threads",
                        1,
                        "-i",
                        dest,
                        "-filter_threads",
                        1,
                        "-vf",
                        "extractplanes=y",
                        "-threads",
                        1,
                        "-f",
                        "rawvideo",
                        "-",
                    ],
                    capture=True,
                )
                planes = np.frombuffer(data, "uint8").reshape(11, height, width)
                self.assertEqual((planes[:, 44, 44] > 132).tolist(), [False] * 5 + [True] * 6)
                lengths = (planes[:, -2, :] > 135).sum(axis=1)
                self.assertTrue(np.all(np.diff(lengths) > 0), lengths)
                wanted = np.linspace(width / 3, 2 * width / 3, 11)
                self.assertLessEqual(np.max(abs(lengths - wanted)), 3)
                # The last row is a partial edge. There is no bright line above the ruler.
                self.assertTrue(np.all(planes[:, -1, 50] < 115))
                self.assertTrue(np.all(planes[:, -4 if preview else -7, 50] < 45))
