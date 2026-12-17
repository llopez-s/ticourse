"""Propose, never activate, crop windows using matched full renders.

A pose can only borrow the background of an uncropped reference. Compare the
premultiplied RGBA image so transparent edges and cast shadows also count.
The simulation cannot predict border noise. Re-render and compare before use.
"""

from functools import lru_cache


def area(rect):
    if not rect:
        return 1.0
    x, y, r, t = rect
    return (r - x) * (t - y)


def candidate(image, reference):
    import numpy as np
    from PIL import ImageChops

    w, h = image.size
    delta = np.asarray(ImageChops.difference(image, reference)).max(axis=2)
    square = np.square(delta, dtype=np.float32)
    total = np.sum(square, dtype=np.float64)
    # Allow very small scattered differences but do not omit a strong local
    # reflection. Pad the seam for the feather and the Cycles denoiser.
    pad = max(36, round(min(w, h) * 0.039))
    for cutoff in (28, 22, 17, 12, 8, 4, 0):
        active = delta > cutoff
        rows = np.flatnonzero(active.any(axis=1))
        if not rows.size:
            continue
        cols = np.flatnonzero(active.any(axis=0))
        left = max(0, int(cols[0]) - pad)
        right = min(w, int(cols[-1]) + pad + 1)
        top = max(0, int(rows[0]) - pad)
        bottom = min(h, int(rows[-1]) + pad + 1)
        bounds = tuple(round(float(v), 5) for v in (left / w, 1 - bottom / h, right / w, 1 - top / h))
        if area(bounds) >= 0.72:
            return None
        # Reserve at least 20 px of the padding for the actual blend.
        inner = square[top + 20 : bottom - 20, left + 20 : right - 20]
        if (total - np.sum(inner, dtype=np.float64)) / (w * h) <= 0.48:
            return bounds
    return None


def group(spans):
    """Merge similar adjacent windows, keeping a stable edge through motion."""
    rows = []
    for frame, (base, box) in sorted(spans.items()):
        if not box:
            continue
        if rows and rows[-1][1] + 1 == frame and rows[-1][2] == base:
            first, prev, _, old = rows[-1]
            union = tuple(op(x, y) for x, y, op in zip(old, box, (min, min, max, max)))
            cost = sum(area(spans[i][1]) for i in range(first, frame + 1))
            if area(union) < 0.72 and area(union) * (frame - first + 1) <= 1.13 * cost:
                rows[-1] = [first, frame, base, union]
                continue
        rows.append([frame, frame, base, box])
    return rows


def select(frames, costs):
    """Charge for every additional background, including for its own pose."""
    anchors = {1}

    def best(f):
        if f in anchors:
            return None, None
        return min(((a, costs[a].get(f)) for a in sorted(anchors)), key=lambda row: area(row[1]))

    while True:
        plan = {f: best(f) for f in frames}

        def benefit(a):
            return sum(
                area(plan[f][1]) - area(costs[a].get(f))
                if f == a
                else max(0, area(plan[f][1]) - area(costs[a].get(f)))
                for f in frames
                if f not in anchors
            )

        remaining = sorted(set(costs) - anchors)
        if not remaining:
            return plan
        winner = max(remaining, key=benefit)
        if benefit(winner) < 0.35:
            return plan
        anchors.add(winner)


def propose(clips, files, update):
    """Bound memory independently of the duration of a lesson."""
    from PIL import Image

    numbers = sorted(files)
    targets = {1}
    for lo, hi in clips.values():
        targets.update([lo, (lo + hi) // 2, hi])
        if hi - lo > 24:
            targets.update([lo + (hi - lo) // 4, hi - (hi - lo) // 4])

    @lru_cache(maxsize=12)
    def reference(f):
        with Image.open(files[f]) as im:
            return im.convert("RGBa")

    costs = {p: {} for p in targets}
    for i, frame in enumerate(numbers):
        update(i, len(numbers))
        with Image.open(files[frame]) as im:
            image = im.convert("RGBa")
        # A long action library may have many other unrelated clips.
        near = sorted(targets - {1}, key=lambda p: (abs(frame - p), p))[:9]
        for base in [1, *near]:
            if frame != base:
                costs[base][frame] = candidate(image, reference(base))
    reference.cache_clear()
    update(len(numbers), len(numbers))
    return group(select(numbers, costs))


def proposal_cost(entries, frames):
    return round(1 - sum((b - a + 1) * (1 - area(box)) for a, b, _, box in entries) / frames, 4)
