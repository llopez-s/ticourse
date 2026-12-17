"""Per-row transform keys [frame, x, y, scale, alpha] with a sine ease-in-out between neighbours.

Blender evaluates the same curve with SINE interpolation and EASE_IN_OUT, so this math must stay in step.
"""

from math import cos, pi


def ease(t):
    return (1 - cos(pi * t)) / 2


def sample(row, frame):
    keys = row.get("keys")
    if not keys:
        return row["x"], row["y"], row.get("scale", 1), 1
    if frame <= keys[0][0]:
        return tuple(keys[0][1:])
    if frame >= keys[-1][0]:
        return tuple(keys[-1][1:])
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        if f0 <= frame <= f1:
            k = ease((frame - f0) / (f1 - f0))
            return tuple(u + (v - u) * k for u, v in zip(p, q))


def keyed_frames(row):
    keys = row.get("keys")
    return range(keys[0][0], keys[-1][0] + 1) if keys else range(0)
