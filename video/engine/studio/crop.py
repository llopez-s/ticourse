"""What a model strip shows through its window: one pure function for the VSE, the checks and the caches.

A model row may carry `window`: keys [scene frame, x0, y0, x1, y1] in screen pixels, eased between neighbours
like `keys`, held before the first and after the last. The strip is cut to that rectangle while it moves or
grows behind it. A row without `window` is never cropped, and its output does not change.
A row with `detail` shows its poses rendered at twice the resolution; its `scale` keeps meaning pose pixels.
"""

from math import floor

from keys import ease, keyed_frames, sample

POSE = (1120, 1024)
DETAIL = 2  # resolution factor of a `detail` pose


def window_at(row, frame):
    """The window (x0, y0, x1, y1) on a scene frame, or None."""
    keys = row.get("window")
    if not keys:
        return None
    if frame <= keys[0][0]:
        return tuple(keys[0][1:])
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        if f0 <= frame <= f1:
            k = ease((frame - f0) / (f1 - f0))
            return tuple(u + (v - u) * k for u, v in zip(p, q))
    return tuple(keys[-1][1:])


def density(row):
    """Image pixels per pose pixel of the files the row shows."""
    return DETAIL if row.get("detail") else 1


def folder(row):
    """Subfolder of media/planos with the poses of the row."""
    return row["id"] + ("@2" if row.get("detail") else "")


def crop_at(row, frame, size=POSE):
    """Whole image pixels removed on each side (left, top, right, bottom); zeros without a window.
    Rounded down, so less than one image pixel shows beyond each edge of the window. When nothing shows,
    the crop takes the whole width or height and never more: Blender 5.3 then draws nothing, but it ignores
    the crop if the two sides add up to more than the image."""
    window = window_at(row, frame)
    if window is None:
        return 0, 0, 0, 0
    x, y, scale, _ = sample(row, frame)
    k = density(row)
    sides = []
    for centre, length, lo, hi in ((x, size[0], window[0], window[2]), (y, size[1], window[1], window[3])):
        start = centre - length * scale / 2
        before = min(max((lo - start) / scale, 0), length)  # pose pixels hidden before the window
        after = min(max(length - (hi - start) / scale, 0), length)
        if before + after > length - 1e-6:  # outside, or a window without width: no sliver from the rounding
            sides.append((length * k, 0))
        else:
            sides.append((floor(before * k + 1e-6), floor(after * k + 1e-6)))
    return sides[0][0], sides[1][0], sides[0][1], sides[1][1]


def visible_at(row, frame, box):
    """The part of a screen box of the strip that its window lets through, or None if nothing shows."""
    window = window_at(row, frame)
    if window is None:
        return list(box)
    cut = [max(box[0], window[0]), max(box[1], window[1]), min(box[2], window[2]), min(box[3], window[3])]
    return cut if cut[0] < cut[2] and cut[1] < cut[3] else None


def cropped_frames(row):
    """Sorted scene frames of the row where the crop may change: every key, and every frame while the
    window moves or the strip moves behind it. The crop holds in between, and from the start to the first."""
    keys = row.get("window")
    if not keys:
        return []
    frames = {*(k[0] for k in keys), *keyed_frames(row)}
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        if p != q:
            frames.update(range(max(f0, row["a"]), min(f1, row["b"] - 1) + 1))
    return sorted(f for f in frames if row["a"] <= f < row["b"])
