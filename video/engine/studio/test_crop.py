"""A model strip seen through a window: the pure crop, its caches and QA, and the pixels Blender really draws."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from cache import HERE
from compact import changes, compressed, identity
from crop import crop_at, cropped_frames, folder, visible_at, window_at
from frames import moved
from keys import sample
from motion import Motion, guide


def blender():
    """The engine's Blender: the environment, the local tools file or the PATH (scripts/lib/studio-tools.mjs)."""
    base = HERE.parent / ".cache"
    local = base / "studio.local.json"
    known = json.loads(local.read_text("utf-8")).get("blender") if local.is_file() else None
    return shutil.which(os.environ.get("BLENDER") or (str(base / known) if known else "blender"))


def model(**extra):
    return {**dict(kind="model", name="m", id="mq", ch=7, a=0, b=20, x=960, y=540, scale=1, frames=[1]), **extra}


def still(*box):
    return [[0, *box]]


class CropTests(unittest.TestCase):
    # At scale 1 and centred the pose covers x 400-1520 and y 28-1052.
    def test_no_window_no_crop(self):
        self.assertEqual(crop_at(model(), 3), (0, 0, 0, 0))
        self.assertEqual(cropped_frames(model(keys=[[0, 1, 1, 1, 1], [5, 9, 9, 1, 1]])), [])

    def test_inside_and_each_side(self):
        for box, expected in (
            ((0, 0, 1920, 1080), (0, 0, 0, 0)),
            ((410, 0, 1920, 1080), (10, 0, 0, 0)),
            ((0, 48, 1920, 1080), (0, 20, 0, 0)),
            ((0, 0, 1490, 1080), (0, 0, 30, 0)),
            ((0, 0, 1920, 1012), (0, 0, 0, 40)),
            ((410, 48, 1490, 1012), (10, 20, 30, 40)),
        ):
            with self.subTest(box=box):
                self.assertEqual(crop_at(model(window=still(*box)), 0), expected)

    def test_scale_and_detail_count_file_pixels(self):
        # At 0.5 the pose covers x 680-1240: 10 screen pixels are 20 of the pose and 40 of its detail file.
        row = model(scale=0.5, window=still(690, 0, 1920, 1080))
        self.assertEqual(crop_at(row, 0), (20, 0, 0, 0))
        self.assertEqual(crop_at({**row, "detail": True}, 0), (40, 0, 0, 0))
        self.assertEqual((folder(row), folder({**row, "detail": True})), ("mq", "mq@2"))

    def test_nothing_visible_takes_one_whole_side_and_never_more(self):
        for detail in (False, True):
            for box in ((0, 0, 400, 1080), (1520, 0, 1920, 1080), (0, 0, 1920, 28), (0, 1052, 1920, 1080),
                        (700.3, 0, 700.3, 1080), (0, 0, 10, 10)):  # fmt: skip
                with self.subTest(box=box, detail=detail):
                    row = model(window=still(*box), detail=detail)
                    left, top, right, bottom = crop_at(row, 0)
                    w, h = (2240, 2048) if detail else (1120, 1024)
                    self.assertTrue(left + right == w or top + bottom == h)
                    self.assertTrue(left + right <= w and top + bottom <= h)
                    self.assertIsNone(visible_at(row, 0, [400, 28, 1520, 1052]))

    def test_moving_strip_and_window_never_hide_the_inside_nor_show_a_pixel_beyond(self):
        row = model(
            b=40,
            keys=[[2, 960, 1500, 0.6, 1], [16, 980, 500, 0.83, 1]],
            window=[[10, 500, 130, 700, 850], [26, 500, 130, 1310, 850]],
        )
        for frame in range(40):
            x, y, s, _ = sample(row, frame)
            left, top, right, bottom = crop_at(row, frame)
            box = [x - 560 * s, y - 512 * s, x + 560 * s, y + 512 * s]
            shown = [box[0] + left * s, box[1] + top * s, box[2] - right * s, box[3] - bottom * s]
            wanted = visible_at(row, frame, box)
            if wanted is None:
                self.assertTrue(left + right == 1120 or top + bottom == 1024)
                continue
            for got, want, sign in zip(shown, wanted, (1, 1, -1, -1)):
                self.assertTrue(-1e-3 <= (want - got) * sign <= s, (frame, shown, wanted))

    def test_the_crop_holds_between_its_frames(self):
        row = model(
            a=5, b=60, keys=[[8, 960, 540, 0.6, 1], [12, 990, 540, 0.7, 1], [50, 990, 540, 0.7, 1]],
            window=[[0, 500, 0, 900, 1080], [7, 500, 0, 1200, 1080], [30, 500, 0, 1200, 1080], [70, 500, 0, 1000, 1080]],
        )  # fmt: skip
        frames = cropped_frames(row)
        self.assertEqual(frames, sorted(set(frames)))
        self.assertEqual((frames[0], frames[-1]), (5, 59))
        self.assertNotIn(20, frames)
        for frame in range(5, 60):
            held = max(f for f in frames if f <= frame)
            self.assertEqual(crop_at(row, frame), crop_at(row, held), frame)
        # A still window is no movement: vse.py cuts the strip from its first frame anyway.
        self.assertEqual(cropped_frames(model(a=5, window=still(500, 0, 900, 1080))), [])


class CompactCropTests(unittest.TestCase):
    def cases(self):
        slide = [[20, 960, 1500, 0.6, 1], [34, 980, 500, 0.8, 1]]
        yield "same frames", model(a=10, b=90, keys=slide, window=[[20, 500, 130, 700, 850], [34, 500, 130, 1300, 850]])
        yield "overlap", model(a=10, b=90, keys=slide, window=[[28, 500, 130, 700, 850], [44, 500, 130, 1300, 850]])
        yield "apart", model(a=10, b=90, keys=slide, window=[[60, 500, 130, 700, 850], [76, 500, 130, 1300, 850]])
        yield "window only", model(a=10, b=90, window=[[60, 500, 130, 500, 850], [76, 500, 130, 1300, 850]])
        yield "still window", model(a=10, b=90, keys=slide, window=still(500, 130, 1300, 850))
        yield "before", model(a=10, b=90, window=[[4, 500, 130, 700, 850], [20, 500, 130, 1300, 850]])
        yield "after", model(a=10, b=90, window=[[80, 500, 130, 700, 850], [96, 500, 130, 1300, 850]])
        yield "through", model(a=10, b=30, window=[[2, 500, 130, 700, 850], [40, 500, 130, 1300, 850]])
        yield (
            "hold and return",
            model(a=10, b=90, detail=True, keys=[*slide, [70, 980, 500, 0.8, 1]],
                  window=[[12, 0, 0, 1920, 1080], [30, 500, 130, 1300, 850], [60, 500, 130, 1300, 850],
                          [78, 0, 0, 1920, 1080]]),
        )  # fmt: skip

    def test_every_compacted_frame_shows_the_same_crop_and_place(self):
        for name, row in self.cases():
            with self.subTest(name):
                score = dict(id="s", duration=100, items=[row])
                frames = changes(score)
                self.assertLess(len(frames), 100)
                (reel,) = compressed(score, frames, {})["scores"]
                (packed,) = reel["items"]
                self.assertEqual(packed.get("detail"), row.get("detail"))
                for i, frame in enumerate(frames):
                    if row["a"] <= frame < row["b"]:
                        self.assertEqual(crop_at(packed, i), crop_at(row, frame), frame)
                        held = max(f for f in [packed["a"], *cropped_frames(packed)] if f <= i)  # the key vse.py holds there
                        self.assertEqual(crop_at(packed, held), crop_at(row, frame), frame)
                        self.assertTrue(np.allclose(sample(packed, i), sample(row, frame)))
                        self.assertTrue(np.allclose(window_at(packed, i), window_at(row, frame)))

    def test_no_change_between_the_compacted_states(self):
        for name, row in self.cases():
            with self.subTest(name):
                score = dict(id="s", duration=100, items=[row])
                media = {f"media/planos/{folder(row)}/f0001.png": "x", "media/planos/mq/f0001.png": "x"}
                frames = changes(score)
                for frame in range(100):
                    held = max(f for f in frames if f <= frame)
                    self.assertEqual(identity(score, frame, media, "r"), identity(score, held, media, "r"), frame)

    def test_identity_sees_the_crop_and_the_detail(self):
        media = {f"media/planos/{d}/f0001.png": d for d in ("mq", "mq@2")}

        def of(row, frame):
            return identity(dict(items=[row]), frame, media, "r")

        row = model(window=[[4, 500, 0, 700, 1080], [12, 500, 0, 1300, 1080]])
        self.assertEqual(len({of(row, f) for f in range(4, 13)}), 9)
        self.assertEqual(of(row, 0), of(row, 4))
        self.assertEqual(of(row, 12), of(row, 19))
        # The course of the window does not matter, only what it cuts now.
        self.assertEqual(of(row, 12), of(model(window=still(500, 0, 1300, 1080)), 12))
        self.assertNotEqual(of(row, 12), of({**row, "detail": True}, 12))
        self.assertNotEqual(of(model(), 3), of(model(detail=True), 3))

    def test_rows_without_window_are_left_as_they_were(self):
        row = model(b=50, keys=[[3, 960, 540, 0.7, 1], [9, 960, 540, 0.8, 1]])
        score = dict(id="s", duration=50, items=[row])
        self.assertEqual(changes(score), [0, *range(3, 10)])
        (packed,) = compressed(score, changes(score), {})["scores"][0]["items"]
        self.assertEqual(set(packed), set(row))


class QaCropTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name, k in (("mq", 1), ("mq@2", 2)):
            (self.root / name).mkdir()
            for f in (1, 2):
                image = Image.new("RGBA", (1120 * k, 1024 * k))
                ImageDraw.Draw(image).rectangle((200 * k, 200 * k, (600 + 200 * f) * k - 1, 800 * k - 1), fill="#fff")
                image.save(self.root / name / f"f{f:04}.png")

    def pose(self, row, i=0, factor=4):
        tl = dict(scenes=[{"from": 0}])
        return Motion(dict(scenes=[dict(items=[row])]), tl, self.root).pose(row, i, factor)

    def test_the_footprint_is_the_whole_one_behind_the_window(self):
        row = model(x=1300, y=500, scale=0.6)
        whole = self.pose(row)
        shown = self.pose({**row, "window": still(1160, 420, 1280, 520)})
        backdrop = int(whole[0, 0])
        ys, xs = np.nonzero(shown > (backdrop + 255) / 2)  # half covered: Lanczos rings faintly around an edge
        for got, want in zip((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1), (290, 105, 320, 130)):
            self.assertLessEqual(abs(int(got) - want), 1)
        self.assertTrue(np.array_equal(shown[109:126, 294:316], whole[109:126, 294:316]))
        self.assertTrue((self.pose({**row, "window": still(0, 0, 100, 100)}) == backdrop).all())

    def test_detail_keeps_the_place_and_size(self):
        row = model(x=1300, y=500, scale=0.6, window=still(1160, 420, 1280, 520))
        normal, detail = self.pose(row), self.pose({**row, "detail": True})
        self.assertLess(np.abs(normal - detail).mean(), 0.05)
        path = self.root / "mq@2" / "f0001.png"
        crop = crop_at({**row, "detail": True}, 0)
        self.assertTrue(np.array_equal(detail, guide(path, 0.3, 1300, 500, 4, crop)))

    def test_a_moving_window_is_read_on_each_frame(self):
        row = model(frames=[1] * 20, window=[[0, 600, 0, 700, 1080], [10, 600, 0, 1100, 1080]])
        study = Motion(dict(scenes=[dict(items=[row])]), dict(scenes=[{"from": 0}]), self.root)
        widths = [int((study.pose(row, i)[130] > 200).sum()) for i in range(12)]
        self.assertTrue(all(b > a for a, b in zip(widths[:10], widths[1:11])), widths)
        self.assertEqual(widths[10], widths[11])

    def test_rows_without_window_keep_the_exact_footprint(self):
        path = self.root / "mq" / "f0001.png"
        self.assertTrue(np.array_equal(self.pose(model(scale=0.77)), guide(path, 0.77, 960, 540, 4)))

    def test_qa_expects_windows_and_approaches_but_not_a_push(self):
        curtain = model(a=100, b=300, window=[[90, 500, 0, 500, 1080], [106, 500, 0, 1300, 1080]])
        self.assertEqual(moved(curtain), set(range(100, 107)))
        shot = [[20, 960, 540, 0.8, 1], [38, 700, 400, 1.6, 1]]
        self.assertEqual(moved(model(b=60, keys=shot, window=still(500, 130, 1300, 850))), set(range(20, 39)))
        self.assertEqual(moved(model(b=60, keys=shot, detail=True)), set(range(20, 39)))
        self.assertEqual(moved(model(b=60, keys=shot, detail=True, linear=[20])), set())
        self.assertEqual(moved(model(b=60, keys=shot)), set())


BLENDER = blender()
BACK = (18, 48, 71)


def coded(k):
    """A pose whose colour tells the place of each pixel, with a transparent margin and a hole."""
    w, h = 1120 * k, 1024 * k
    ys, xs = np.mgrid[0:h, 0:w]
    data = np.zeros((h, w, 4), dtype="uint8")
    data[..., 0] = 60 + 190 * xs / w
    data[..., 1] = 60 + 190 * ys / h
    data[..., 2] = np.where((xs // (70 * k) + ys // (64 * k)) % 2, 230, 90)
    data[..., 3] = 255
    data[: 40 * k] = data[-30 * k :] = 0
    data[:, : 60 * k] = data[:, -20 * k :] = 0
    data[400 * k : 480 * k, 500 * k : 620 * k] = 0
    return Image.fromarray(data)


@unittest.skipUnless(BLENDER, "Se requiere Blender")
class BlenderCropTests(unittest.TestCase):
    """vse.py against Pillow. The prediction masks the whole composite with the window: it never asks crop_at."""

    WINDOW = [[2, 420, 130, 640, 850], [10, 500, 180, 1330, 790]]
    ROWS = dict(
        # Strip and window on different frames; then a still strip uncovered; then a pose at double resolution.
        both=model(b=14, keys=[[4, 1000, 700, 0.6, 1], [12, 900, 500, 0.9, 1]], window=WINDOW),
        window=model(b=14, x=940, y=500, scale=0.7, window=WINDOW),
        detail=model(b=14, detail=True, keys=[[4, 960, 540, 0.8, 1], [12, 700, 400, 1.7, 1]], window=WINDOW),
        outside=model(b=14, keys=[[0, 960, 1500, 0.7, 1], [12, 960, 500, 0.7, 1]], window=still(420, 130, 1330, 850)),
    )
    FRAMES = (0, 5, 8, 13)

    def predict(self, pose, row, frame, k):
        x, y, scale, _ = sample(row, frame)
        size = [round(n * scale / k) for n in (1120, 1024)]
        layer = Image.new("RGBA", (1920 // k, 1080 // k))
        layer.paste(pose.resize(size, Image.Resampling.BOX), (round(x / k - size[0] / 2), round(y / k - size[1] / 2)))
        mask = np.zeros((1080 // k, 1920 // k), dtype=bool)
        x0, y0, x1, y1 = (round(v / k) for v in window_at(row, frame))
        mask[y0:y1, x0:x1] = True
        data = np.asarray(layer).copy()
        data[~mask] = 0
        out = Image.new("RGB", layer.size, BACK)
        layer = Image.fromarray(data)
        out.paste(layer, (0, 0), layer.getchannel("A"))
        return np.asarray(out, dtype="int16"), data[..., 3] > 128

    def draw(self, root, preview):
        """Render every row as its own scene of one vse.py project; return the images by row and frame."""
        scores = []
        for name, row in self.ROWS.items():
            row = dict(row)
            if preview:
                row.pop("detail", None)  # as edit.materialize does
            backdrop = dict(kind="image", name="fondo", path="media/fondo.png", ch=5, a=0, b=14, x=960, y=540)
            scores.append(dict(id=name, duration=14, markers={}, items=[backdrop, row]))
        samples = root / ("previa" if preview else "final")
        samples.mkdir()
        config = root / f"{samples.name}.json"
        payload = dict(
            root=str(root), cache=str(root / "cache"), action="samples", preview=preview, title="Recorte",
            scores=scores, samples=str(samples), cacheMiB=256,
            frames=[14 * s + f for s in range(len(scores)) for f in self.FRAMES],
        )  # fmt: skip
        config.write_text(json.dumps(payload), "utf-8")
        command = [BLENDER, "-b", "--factory-startup", "-noaudio", "-t", "2", "--python-exit-code", "1"]
        done = subprocess.run(
            [*command, "-P", str(HERE / "vse.py"), "--", str(config)], capture_output=True, text=True, errors="replace"
        )
        self.assertEqual(done.returncode, 0, done.stdout[-1500:] + done.stderr[-1500:])
        for s, name in enumerate(self.ROWS):
            for frame in self.FRAMES:
                yield name, frame, samples / f"f{14 * s + frame:05d}.png"

    def test_pixels_match_the_window(self):
        for preview, k in ((False, 1), (True, 2)):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                poses = {1: coded(1), 2: coded(2)}
                (root / "media/planos/mq").mkdir(parents=True)
                (root / "media/planos/mq@2").mkdir()
                (root / "media/fonts").mkdir()
                small = poses[1].resize((560, 512), Image.Resampling.BOX)
                (small if preview else poses[1]).save(root / "media/planos/mq/f0001.png")
                poses[2].save(root / "media/planos/mq@2/f0001.png")
                # A faint noise strip at the foot keeps an empty frame above still_frame's minimum size.
                back = np.full((1080, 1920, 3), BACK, dtype="uint8")
                back[1000:] = np.random.default_rng(7).integers(0, 60, (80, 1920, 3))
                Image.fromarray(back).save(root / "media/fondo.png")
                for name, frame, path in self.draw(root, preview):
                    with self.subTest(preview=preview, row=name, frame=frame):
                        actual = np.asarray(Image.open(path).convert("RGB"), dtype="int16")
                        self.assertEqual(actual.shape[:2], (1080 // k, 1920 // k))
                        expected, solid = self.predict(poses[1], self.ROWS[name], frame, k)
                        actual, expected, solid = (v[: 990 // k] for v in (actual, expected, solid))
                        shown = np.abs(actual - np.array(BACK)).max(axis=2) > 60
                        if not solid.any():
                            self.assertEqual(int(shown.sum()), 0)
                            continue
                        edges = []
                        for ink in (shown, solid):
                            ys, xs = np.nonzero(ink)
                            edges.append([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1])
                        gap = int(np.abs(np.subtract(*edges)).max())
                        # Colours change at the squares and edges; elsewhere they give the place of the pixel.
                        delta = np.abs(actual - expected).max(axis=2)
                        median = float(np.median(delta[solid]))
                        stray = float((delta > 40).mean() * 100)
                        if os.environ.get("CROP_REPORT"):
                            print(f"{'pre' if preview else 'fin'} {name:8} f{frame:<3} edge {gap}px "
                                  f"median {median} off {stray:.3f}%")  # fmt: skip
                        self.assertLessEqual(gap, 2, edges)
                        self.assertLessEqual(median, 2)
                        self.assertLess(stray, 1.5)


if __name__ == "__main__":
    unittest.main()
