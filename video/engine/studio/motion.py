"""Verify the image changes where a specific pose or exam digit is due."""

from collections import defaultdict
from functools import lru_cache

from cache import require
from crop import crop_at, density, folder
from keys import sample

# Luma of the #123047 backdrop that guide() paints under the strip.
BACKDROP = 0.2126 * 0x12 + 0.7152 * 0x30 + 0.0722 * 0x47


def runs(frames, first, label):
    """Exclude deliberate holds, even if an action resumes much later."""
    start = None
    for i, current in enumerate(frames):
        moving = i and current != frames[i - 1]
        if moving and start is None:
            start = first + i
        if not moving and start is not None:
            yield start, first + i, label
            start = None
    if start is not None:
        yield start, first + len(frames), label


def guide(path, scale, x, y, factor=4, crop=(0, 0, 0, 0)):
    """Predict the footprint at the same resolution as the decoded luma.

    Only strong differences in consecutive poses are used. The exact backdrop,
    compositing and resampling filters can vary between VSE and the decoder.
    `scale` and `crop` (left, top, right, bottom) count pixels of the file.
    """
    import numpy as np
    from PIL import Image

    with Image.open(path) as pose:
        w, h = (round(n * scale / factor) for n in pose.size)
        if any(crop):
            left, top, right, bottom = crop
            shown = Image.new("RGBA", pose.size)  # what remains stays in place, as in Blender
            if left + right < pose.width and top + bottom < pose.height:
                inside = (left, top, pose.width - right, pose.height - bottom)
                shown.paste(pose.crop(inside), inside[:2])
            pose = shown
        small = pose.resize((w, h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (1920 // factor, 1080 // factor), "#123047")
    canvas.paste(small, (round(x / factor - w / 2), round(y / factor - h / 2)), small.getchannel("A"))
    return np.asarray(canvas.convert("L", (0.2126, 0.7152, 0.0722, 0)), dtype="int16")


def support(expected, actual):
    """Return signed support in active pixels, without counting unrelated titles."""
    import numpy as np

    mask = np.abs(expected) >= 16
    pixels = int(mask.sum())
    if pixels < 6:
        return pixels, None
    signal = actual[mask] * np.sign(expected[mask])
    return pixels, round(float((signal >= 6).mean()), 4)


def decoded_step(job, master, frame):
    """Seek into a 30 fps master between PTSs. Decode only the two frames of interest."""
    import numpy as np
    from resources import run

    job.checkpoint()
    data = run(
        [
            job.tools["ffmpeg"],
            "-nostdin",
            "-v",
            "error",
            "-ss",
            str(max(0, frame - 1.25) / 30),
            "-threads",
            str(min(2, job.threads)),
            "-i",
            master,
            "-frames:v",
            "2",
            "-an",
            "-filter_threads",
            "1",
            "-vf",
            "extractplanes=y",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ],
        capture=True,
    )
    require(len(data) == 2 * 1920 * 1080, f"Par de fotogramas incompleto · f{frame}")
    before, after = np.frombuffer(data, np.uint8).reshape((2, 1080, 1920)).astype("int16")
    # The master uses limited-range BT.709. Promote before scaling the signed delta.
    return (after - before).astype("float32") * (255 / 219)


def check_digit(gray, previous, box, frame, start):
    import numpy as np

    x, y, u, v = box
    region = np.s_[y // 4 : (v + 3) // 4, x // 4 : (u + 3) // 4]
    delta = np.abs(gray[region] - previous[region])
    require((int((delta > 30).sum()) >= 8) == start, f"Cuenta fuera de tiempo · f{frame}")


class Motion:
    def __init__(self, specs, tl, folder):
        self.steps = defaultdict(list)
        self.digits = {}
        self.read = lru_cache(maxsize=3)(guide)
        self.folder = folder
        self.rows = []
        self.weak = []
        self.ticks = []
        for score, source in zip(specs["scenes"], tl["scenes"], strict=True):
            for item in score["items"]:
                first = source["from"] + item["a"]
                if item.get("role") == "count":
                    for i in range(item["b"] - item["a"]):
                        self.digits[first + i] = (item["box"], i == 0)
                if item["kind"] == "model":
                    poses = item["frames"]
                    for i in range(1, len(poses)):
                        if poses[i] != poses[i - 1]:
                            self.steps[first + i].append((item, i))

    def pose(self, item, i, factor=4):
        number = item["frames"][i]
        # Pose index i is relative to the row start; transform keys use scene-local frames.
        x, y, scale, alpha = sample(item, item["a"] + i)
        if not item.get("keys"):
            # Static rows keep the exact values they always had.
            x, y, scale, alpha = item["x"], item["y"], item["scale"], 1
        # Rounded so float noise from the easing cannot defeat the cache; sub-0.01 px and 1e-4 scale are invisible.
        footprint = self.read(
            self.folder / folder(item) / f"f{number:04}.png",
            round(scale / density(item), 4),
            round(x, 2),
            round(y, 2),
            factor,
            crop_at(item, item["a"] + i),
        )
        if alpha >= 1:
            return footprint
        # A translucent strip changes the backdrop proportionally less.
        return BACKDROP + (footprint - BACKDROP) * alpha

    def update(self, frame, gray, previous):
        if frame in self.digits:
            box, start = self.digits[frame]
            check_digit(gray, previous, box, frame, start)
            if start:
                self.ticks.append(frame)
        for item, i in self.steps.get(frame, ()):
            expected = self.pose(item, i) - self.pose(item, i - 1)
            pixels, ratio = support(expected, gray - previous)
            fading = i <= item.get("fade", 0)
            if ratio is None and not fading:
                self.weak.append((frame, item, i))
            self.rows.append(
                dict(
                    frame=frame,
                    model=item["id"],
                    pose=item["frames"][i],
                    pixels=pixels,
                    support=ratio,
                    fading=fading,
                )
            )

    def refine(self, job, master):
        import numpy as np

        for frame, item, i in self.weak:
            delta = self.pose(item, i, 1) - self.pose(item, i - 1, 1)
            same = not np.any(delta)
            pixels, ratio = (0, None) if same else support(delta, decoded_step(job, master, frame))
            # Preserve the area threshold of six strong pixels at quarter scale.
            significant = pixels >= 6 * 4 * 4
            if significant:
                require(ratio >= 0.18, f"Pose desfasada o inmóvil a 1080p · {item['id']} · f{frame}")
            yield dict(
                frame=frame,
                model=item["id"],
                pose=item["frames"][i],
                pixels=pixels,
                support=ratio,
                samePose=same,
                verified=significant,
            )

    def check(self, job=None, master=None):
        self.read.cache_clear()
        require(len(self.rows) == sum(map(len, self.steps.values())), "Movimiento sin revisar")
        require(len(self.ticks) == sum(start for _, start in self.digits.values()), "Cuenta incompleta")
        weak = []
        for row in self.rows:
            if row["fading"] or row["support"] is None:
                weak.append(row["frame"])
                continue
            require(row["support"] >= 0.18, f"Pose desfasada o inmóvil · {row['model']} · f{row['frame']}")
        full = list(self.refine(job, master)) if master is not None else []
        self.read.cache_clear()
        return dict(
            ticks=self.ticks,
            changes=len(self.rows),
            insufficientSignal=weak,
            fullResolution=full,
            samples=self.rows,
        )
