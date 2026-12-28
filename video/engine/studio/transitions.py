"""Version 2 changes of model that dress the cut: the model rises, takes over or is wiped.

A transition ends on the first frame of its beat, the word that opens it. It runs over the tail of the
beat before: the incoming strip starts early, still on its first pose, and the outgoing one must be still.
`layout` is imported inside the functions, since it imports this module.
"""

import acabado
from cache import require
from crop import window_at
from graphics import CYAN, shape
from keys import ease, sample

FRAMES = {"fundido": 0, "empuje": 14, "relevo": 14, "cortina": 16}  # `fundido` is the crossfade of always
# Window of each composition; the wide ones are of version 3.
STAGES = {"lateral": (960, 130, 1840, 850), "protagonista": (40, 250, 1880, 770), **acabado.STAGES}
OPEN = (-8192, -8192, 8192, 8192)  # a window that hides nothing: outside its transition a strip is whole
SHRINK, GROW = 0.7, 0.85  # `relevo`: share of its scale where the old model ends, and the new one starts
FADE_OUT, FADE_IN = (0, 10), (1, 11)  # `relevo`: frames of the two fades; one of the models is always seen
BAR, BAR_FADE, BAR_LAYER = 6, 3, 11  # `cortina`: width of the line, frames of its fades, layer over the models


def bind(beat):
    kind = beat.get("transition")
    require(
        kind is None or (isinstance(kind, str) and kind in FRAMES),
        f"Transición desconocida · {kind}. Usa {', '.join(FRAMES)}",
    )
    return beat


def reserve(board, events, n):
    """Keep two low channels for the models around each transition: two strips overlap there, and the second
    must not climb over the graphics of the beats, or it would hide the travellers and the pin strokes."""
    spans = []
    for i, (_, kind, data, _) in enumerate(events):
        if i and kind == "beat" and FRAMES.get(data.get("transition")):
            spans.append((events[i - 1][0] if i > 1 else 0, events[i + 1][0] if i + 1 < len(events) else n))
    if spans:
        taken = {row["ch"] for row in board.items}
        board.lanes = [ch for ch in range(7, 30) if ch not in taken][:2], spans


def lead(board, runs, events, i, data, changed):
    """Frames the incoming strip starts before its beat (0: a cut or the usual fade), once checked."""
    kind = data.get("transition")
    if not kind:
        return 0
    who = f" · paso «{data['big']}»"
    layout = data.get("layout", "lateral")
    before = events[i - 1] if i else None
    require(
        before and before[1] == "beat" and changed and layout in STAGES
        and before[2].get("layout", "lateral") == layout,
        "Transición sin cambio de maqueta en la misma composición" + who,
    )  # fmt: skip
    frames = FRAMES[kind]
    if not frames:
        return 0
    at, run, last = events[i][0], runs[-1], board.data["beats"][-1]
    start = at - frames
    require(
        start > last["a"], f"El paso anterior es demasiado breve · {kind} necesita {frames} fotogramas" + who
    )
    row = board.items[run["index"]]
    shown = run.get("shots") or []
    require(
        not shown or shown[-1]["b"] < at or shown[-1]["steps"][-1]["anchor"] is None,
        "El plano anterior no vuelve al conjunto · transición" + who,
    )
    poses = row["frames"]
    changes = [row["a"] + k for k, pose in enumerate(poses) if k and pose != poses[k - 1]]
    settled = max([row["a"] + (row.get("fade") or 0), run.get("start", row["a"]), *changes])
    if len(run["places"]) > 1:
        from layout import MOVE

        settled = max(settled, run["places"][-1][0] + MOVE)
    if shown:
        settled = max(settled, shown[-1]["end"])
    require(
        settled <= start,
        f"La maqueta anterior aún se mueve · transición · {kind} necesita {frames} fotogramas quietos" + who,
    )
    run["out"] = start
    return frames


def frame_window(row, keys):
    """Give a row these window keys. On both sides of them it opens, so that the row is whole elsewhere."""
    first, last = keys[0][0], keys[-1][0]
    old = row.get("window") or []
    kept = [k for k in old if not first <= k[0] <= last]
    if first - 1 >= row["a"] and (not old or window_at(row, first - 1) == OPEN):
        kept = [k for k in kept if k[0] != first - 1] + [[first - 1, *OPEN]]
    later = min((k for k in kept if k[0] > last), default=None)
    if last + 1 < row["b"] and (later is None or (later[0] > last + 1 and tuple(later[1:]) == OPEN)):
        kept.append([last + 1, *OPEN])
    row["window"] = sorted([*kept, *([int(k[0]), *(round(v, 2) for v in k[1:])] for k in keys)])


def pivot(row, assets, pose_box):
    """Pose pixel `relevo` turns around, from the centre of the pose: `foco`, or the middle of the model."""
    from layout import POSE, pose_extent

    point = (assets[row["id"]].get("anchors") or {}).get("foco")
    if point is None:
        extent = pose_extent(row["id"], row["frames"], pose_box)
        x0, y0, x1, y1 = extent[1] if extent else [0, 0, *POSE]
        point = (x0 + x1) / 2, (y0 + y1) / 2
    return point[0] - POSE[0] / 2, point[1] - POSE[1] / 2


def stage(layout, boxes):
    """The window of a composition, stretched to what the models already take at rest: closing it cuts nothing."""
    from layout import SCREEN

    x0, y0, x1, y1 = STAGES[layout]
    for box in boxes:
        x0, y0, x1, y1 = min(x0, box[0]), min(y0, box[1]), max(x1, box[2]), max(y1, box[3])
    return max(x0, SCREEN[0]), max(y0, SCREEN[1]), min(x1, SCREEN[2]), min(y1, SCREEN[3])


def resting(row, frame, pose_box):
    """Opaque screen box of the pose a row shows on a frame, as a list with one box, or none without boxes."""
    from layout import pose_extent, poses_between, screen_box

    extent = pose_extent(row["id"], poses_between(row, frame, frame + 1), pose_box)
    return [screen_box(extent, [sample(row, frame)[:3]])] if extent else []


def apply(board, leaving, coming, assets, pose_box):
    """Write the transition between two runs, once their places, pushes and shots are final."""
    kind, start, at = coming["transition"], leaving["out"], coming["start"]
    i, j = leaving["index"], coming["index"]
    old, new = board.items[i], board.items[j]
    total = at - start
    x0, y0, s0, _ = sample(old, start)
    x1, y1, s1, _ = sample(new, at)
    steps = [(f, ease((f - start) / total)) for f in range(start, at)]  # the old strip never reaches the word
    if kind == "relevo":
        dx, dy = pivot(old, assets, pose_box)
        ex, ey = pivot(new, assets, pose_box)

        def fade(f, span):
            return ease(min(max((f - start - span[0]) / (span[1] - span[0]), 0), 1))

        out, into = [], []
        for f, k in [*steps, (at, 1)]:
            s, t = s0 * (1 + (SHRINK - 1) * k), s1 * (GROW + (1 - GROW) * k)
            out.append([f, x0 - dx * (s - s0), y0 - dy * (s - s0), s, 1 - fade(f, FADE_OUT)])
            into.append([f, x1 - ex * (t - s1), y1 - ey * (t - s1), t, fade(f, FADE_IN)])
        board.keyed(i, out[:-1])
        board.keyed(j, into)
        return
    u0, v0, u1, v1 = stage(coming["layout"], resting(old, start, pose_box) + resting(new, at, pose_box))
    if kind == "empuje":
        rise = v1 - v0
        board.keyed(i, [[f, x0, y0 - rise * k, s0, 1] for f, k in steps])
        board.keyed(j, [[start, x1, y1 + rise, s1, 1], [at, x1, y1, s1, 1]])
        frame_window(old, [[start, u0, v0, u1, v1], [at - 1, u0, v0, u1, v1]])
        frame_window(new, [[start, u0, v0, u1, v1], [at, u0, v0, u1, v1]])
        return
    edges = [(f, u0 + (u1 - u0) * k) for f, k in steps]
    frame_window(old, [[f, x, v0, u1, v1] for f, x in edges])
    frame_window(new, [[start, u0, v0, u0, v1], [at, u0, v0, u1, v1]])
    path = board.art.texture(shape, BAR, round(v1 - v0), CYAN, 0, None, 1)
    keys = [
        [f, round(x, 2), (v0 + v1) / 2, 1, round(min(1, (f - start) / BAR_FADE, (at - f) / BAR_FADE), 4)]
        for f, x in edges
    ]
    board.put(
        "image", start, at, keys[0][1], keys[0][2], BAR_LAYER, "Cortina", path=path, role="curtain", grow=0,
        width=BAR, keys=keys,
    )  # fmt: skip
