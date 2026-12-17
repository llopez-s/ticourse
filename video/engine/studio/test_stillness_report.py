"""Stillness measurement on tiny synthetic videos (no Blender, no private media)."""

from pathlib import Path
import subprocess
import tempfile
import unittest

from PIL import Image

import stillness

FF = "D:/LLM projects/TICourse/video/hora-arcedo/out/blender/tools/lib/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"


def make(root, name, filter_complex, seconds):
    dest = Path(root) / name
    subprocess.run(
        [FF, "-y", "-loglevel", "error", "-f", "lavfi", "-i", filter_complex, "-t", str(seconds),
         "-pix_fmt", "yuv420p", "-c:v", "libx264", str(dest)],
        check=True,
    )
    return str(dest)


@unittest.skipUnless(Path(FF).exists(), "Se requiere FFmpeg")
class StillnessTests(unittest.TestCase):
    def test_static_file_counts_terminal_freeze(self):
        with tempfile.TemporaryDirectory() as root:
            video = make(root, "still.mp4", "color=c=0x224466:s=320x180:r=25", 6)
            spans = stillness.freeze_spans(FF, video)
            self.assertEqual(len(spans), 1)
            self.assertAlmostEqual(spans[0][0], 0, delta=0.2)
            self.assertAlmostEqual(spans[0][1], 6, delta=0.2)

    def test_push_is_not_frozen(self):
        with tempfile.TemporaryDirectory() as root:
            src = "testsrc2=s=320x180:r=25,zoompan=z='1+0.0004*on':d=1:s=320x180:fps=25"
            video = make(root, "push.mp4", src, 10)
            self.assertEqual(stillness.freeze_spans(FF, video), [])

    def test_summary_excludes_exempt(self):
        out = stillness.summary([[0, 10], [20, 40]], [[20, 40]], 100)
        self.assertEqual(out["pct"], 10.0)
        self.assertEqual(out["longest"], 10.0)
        self.assertEqual(out["exemptPct"], 20.0)
        self.assertEqual(out["overTen"], [])
        out = stillness.summary([[0, 12]], [], 100)
        self.assertEqual(out["overTen"], [[0, 12]])

    def test_band_colours(self):
        with tempfile.TemporaryDirectory() as root:
            dest = Path(root) / "band.png"
            stillness.band([[0, 5], [20, 40]], [[50, 60]], 100, dest)
            image = Image.open(dest).convert("RGB")
            self.assertEqual(image.size, (1600, 40))
            self.assertEqual(image.getpixel((int(1600 * 0.30), 20)), stillness.hex_rgb(stillness.CORAL))
            self.assertEqual(image.getpixel((int(1600 * 0.025), 20)), stillness.hex_rgb(stillness.AMBER))
            self.assertEqual(image.getpixel((int(1600 * 0.55), 20)), stillness.hex_rgb(stillness.GREY))

    def test_exempt_spans_in_seconds_from_the_montage(self):
        specs = {
            "scenes": [
                {"questions": [{"from": 60, "answerAt": 150}], "beats": [{"a": 0, "b": 30}], "items": []},
                {
                    "questions": [],
                    "beats": [{"a": 30, "b": 90, "still": True}, {"a": 90, "b": 120}],
                    "items": [],
                },
            ]
        }
        tl = {"scenes": [{"from": 0, "title": "Uno"}, {"from": 300, "title": "Dos"}]}
        self.assertEqual(stillness.exempt_spans(specs, tl), [[2.0, 5.0], [11.0, 13.0]])
        self.assertEqual(stillness.chapters(tl), [(0.0, "Uno"), (10.0, "Dos")])

    def test_question_with_reveal_still_exempts_its_explanation(self):
        specs = {"scenes": [{"questions": [{"from": 60, "answerAt": 150, "end": 600, "still": True}], "beats": [], "items": []}]}
        tl = {"scenes": [{"from": 0, "title": "Uno"}]}
        self.assertEqual(stillness.exempt_spans(specs, tl), [[2.0, 5.0], [5.0, 20.0]])

    def test_compositions_counts_distinct_layouts_and_defaults_to_one(self):
        plain = {"scenes": [{"items": [{"a": 0}], "beats": []}]}
        self.assertEqual(stillness.compositions(plain), 1)
        mixed = {
            "scenes": [
                {"layout": "lado", "items": [{"layout": "centro"}], "beats": [{"layout": "lado"}]},
                {"items": [], "beats": [{"layout": "pila"}]},
            ]
        }
        self.assertEqual(stillness.compositions(mixed), 3)

    def test_report_writes_files_and_warns_instead_of_raising(self):
        specs = {"scenes": [{"questions": [], "beats": [{"a": 0, "b": 60, "still": True}], "items": []}]}
        tl = {"scenes": [{"from": 0, "title": "Inicio"}]}
        with tempfile.TemporaryDirectory() as root:
            video = make(root, "still.mp4", "color=c=0x224466:s=320x180:r=25", 14)
            out = stillness.report(FF, video, tl, specs, Path(root) / "quietud")
            self.assertEqual(out["reference"], stillness.REFERENCE)
            self.assertEqual(out["compositions"], 1)
            self.assertEqual(out["exempt"], [[0.0, 2.0]])
            self.assertTrue(out["pending"])
            self.assertEqual(len(out["summary"]["overTen"]), 1)
            self.assertTrue((Path(root) / out["band"]).is_file() or Path(out["band"]).is_file())
            self.assertTrue(Path(out["sheet"]).is_file() or (Path(root) / out["sheet"]).is_file())
            self.assertFalse(out.get("informative"))
            # B6: a version 1 master keeps the measurement but never stays pending; it is informative.
            old = stillness.report(FF, video, tl, specs, Path(root) / "q1", version=1)
            self.assertEqual(old["summary"], out["summary"])
            self.assertFalse(old["pending"])
            self.assertTrue(old["informative"])
            bad = stillness.report(FF, str(Path(root) / "missing.mp4"), tl, specs, Path(root) / "q2")
            self.assertIn("error", bad)
            self.assertFalse(bad["pending"])

    def test_contact_sheet(self):
        with tempfile.TemporaryDirectory() as root:
            video = make(root, "a.mp4", "testsrc2=s=320x180:r=10", 5)
            dest = Path(root) / "sheet.jpg"
            stillness.contact_sheet(FF, video, dest, every_s=2, chapters=[(0, "Inicio"), (3, "Final")])
            self.assertTrue(dest.exists())
            with Image.open(dest) as sheet:
                self.assertEqual(sheet.format, "JPEG")


if __name__ == "__main__":
    unittest.main()
