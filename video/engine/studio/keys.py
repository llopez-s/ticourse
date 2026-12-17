"""Per-row transform keys [frame, x, y, scale, alpha] with a sine ease-in-out between neighbours.

Blender evaluates the same curve with SINE interpolation and EASE_IN_OUT, so this math must stay in step.
A row may list in `linear` the key frames whose segment to the next key runs at constant speed
(Blender LINEAR): a long push must not read as frozen at its slow ends.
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
    linear = row.get("linear") or ()
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        if f0 <= frame <= f1:
            t = (frame - f0) / (f1 - f0)
            k = t if f0 in linear else ease(t)
            return tuple(u + (v - u) * k for u, v in zip(p, q))


def keyed_frames(row):
    """Sorted frames where a keyed row changes: every key, and every frame between two keys that differ.
    A hold between two equal keys is not motion, so it is left out."""
    keys = row.get("keys")
    if not keys:
        return []
    frames = {k[0] for k in keys}
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        if p != q:
            frames.update(range(f0, f1 + 1))
    return sorted(frames)
