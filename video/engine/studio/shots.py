"""Version 2 shots: the picture closes in on parts of a still model and returns to the whole.

The strip keeps its place in `layout`: the shots only add transform keys and a window to it. At the end
`split` gives the frames of the shots their own strip when they need the poses at twice the resolution.
`layout` is imported inside the functions, since it imports this module.
"""

from math import floor

from cache import require
from crop import DETAIL, cropped_frames, visible_at, window_at
from graphics import CYAN, shape
from keys import sample
from transitions import OPEN, STAGES, frame_window, resting, stage

MOVE = 18  # frames of each move, from its word
LIMIT = 3  # shots of a beat
ZOOM = (1.2, 2.2)  # over the resting scale
# The close-up frame of each composition. In `protagonista` it hugs the model and leaves air under the headline.
FRAMED = {**STAGES, "protagonista": (420, 268, 1500, 768)}
BORDER, BORDER_LAYER = 3, 11  # thin frame of the window: over the model, under the labels
EDGE = 2  # px of the frame outside the window: it covers the rounding of the crop


def bind(beat, resolve):
    """Check the shots of a beat and resolve their words: `shotsTimed`, [{frame, anchor (None: whole), zoom}]."""
    shots = beat.get("shots")
    if not shots:
        return beat
    who = f" · paso «{beat['big']}»"
    require(beat.get("at"), "Un plano necesita la marca de su paso" + who)
    require(
        isinstance(shots, list) and len(shots) <= LIMIT and all(isinstance(s, dict) for s in shots),
        f"Como mucho {LIMIT} planos por paso" + who,
    )
    odd = next((f for f in ("pins", "still", "comparison", "conversion", "second") if beat.get(f)), None)
    require(not odd, f"Un paso con shots no lleva {odd}" + who)
    require(beat.get("layout", "lateral") in STAGES, "Los planos van en lateral o en protagonista" + who)
    timed = []
    for shot in shots:
        extra = sorted(set(shot) - {"anchor", "zoom", "whole", "word"})
        require(not extra, "Campo de plano desconocido · " + ", ".join(extra) + who)
        require(isinstance(shot.get("word"), str) and shot["word"].strip(), "Falta la palabra del plano" + who)
        require(
            (shot.get("whole") is True) != ("anchor" in shot) and shot.get("whole") in (None, True),
            "Un plano va a un ancla (anchor) o al conjunto (whole)" + who,
        )
        anchor, zoom = shot.get("anchor"), shot.get("zoom")
        if "whole" in shot:
            require(zoom is None, "El conjunto no lleva zoom" + who)
            require(timed and timed[-1]["anchor"], "El conjunto va después de un acercamiento" + who)
        else:
            require(isinstance(anchor, str) and anchor, "Ancla desconocida · " + str(anchor) + who)
            require(
                isinstance(zoom, (int, float)) and not isinstance(zoom, bool) and ZOOM[0] <= zoom <= ZOOM[1],
                f"El zoom de un plano va de 1,2 a 2,2 · {anchor}" + who,
            )
        frame = resolve(shot["word"])
        require(
            not timed or frame >= timed[-1]["frame"] + MOVE,
            f"Dos planos sin tiempo entre ellos · cada uno necesita {MOVE} fotogramas · {shot['word']}" + who,
        )
        timed.append(dict(frame=frame, anchor=anchor, zoom=zoom))
    return {**beat, "shotsTimed": timed}


def direct(board, runs, data, a, b, frames):
    """Leave the shots of a beat on its run: the strip rests at its base scale during the whole beat."""
    from layout import MOVE as GLIDE

    steps = data.get("shotsTimed")
    if not steps:
        return
    who = f" · paso «{data['big']}»"
    run = runs[-1]
    row = board.items[run["index"]]
    still = max([a, *(a + i for i, pose in enumerate(frames) if i and pose != frames[i - 1])])
    if len(run["places"]) > 1 and run["places"][-1][0] == a:
        still = max(still, a + GLIDE)
    if row["a"] == a:
        still = max(still, a + (row.get("fade") or 0))
    require(steps[0]["frame"] >= still, "El plano empieza antes de que la maqueta esté quieta" + who)
    end = steps[-1]["frame"] + MOVE
    require(end < b, f"El último plano no cabe en su paso · necesita {MOVE} fotogramas" + who)
    shown = dict(a=a, b=b, end=end, steps=steps, layout=data.get("layout", "lateral"), who=who)
    run.setdefault("shots", []).append(shown)


def free(run, h0, h1):
    """Parts of a hold [h0, h1) that the slow push may use: all of it, except the beats with shots."""
    for shown in run.get("shots") or ():
        if shown["a"] < h1 and shown["b"] > h0:
            yield h0, shown["a"]
            h0 = shown["b"]
    yield h0, h1


def frame_anchor(px, extent, scale, window):
    """Centre (x, y) of a strip at `scale` with the anchor in the middle of the window, or as near as the
    model lets it: no empty band beside a model larger than the window, and no cut in a smaller one."""
    size, box = extent
    centre = []
    for k, length in enumerate(size):
        lo, hi = window[k], window[k + 2]
        wanted = (lo + hi) / 2 - (px[k] - length / 2) * scale
        first, last = lo - (box[k] - length / 2) * scale, hi - (box[k + 2] - length / 2) * scale
        centre.append(round(min(max(wanted, min(first, last)), max(first, last)), 2))
    return tuple(centre)


def apply(board, run, assets, pose_box):
    """Write the moves of each beat with shots, once the strip has its place and its other keys."""
    from layout import MAX_SCALE, late_pose, pose_extent, poses_between

    i = run["index"]
    row = board.items[i]
    anchors = assets[row["id"]].get("anchors") or {}
    for shown in run.get("shots") or ():
        b, steps, who = shown["b"], shown["steps"], shown["who"]
        first = steps[0]["frame"]
        window = FRAMED[shown["layout"]]
        extent = pose_extent(row["id"], poses_between(row, first, first + 1), pose_box)
        x, y, s, _ = sample(row, first)
        rest = (x, y, s), stage(shown["layout"], resting(row, first, pose_box))
        now, keys, windows, border, closed = rest, [], [], {}, False
        for step in steps:
            f, name = step["frame"], step["anchor"]
            then = rest
            if name is not None:
                require(name in anchors, "Ancla desconocida · " + name + who)
                board.require_visible(row, late_pose(assets[row["id"]].get("name", row["id"]), name), f, b, name)
                scale = s * step["zoom"]
                most = f"{floor(MAX_SCALE * DETAIL / s * 100 + 1e-9) / 100:.2f}".replace(".", ",")
                require(
                    scale <= MAX_SCALE * DETAIL + 1e-9,
                    f"Sin resolución para acercar el plano · {name} · como mucho {most}" + who,
                )
                spot = frame_anchor(anchors[name], extent, scale, window) if extent else (x, y)
                then = (*spot, scale), window
            keys += [[f, *now[0], 1], [f + MOVE, *then[0], 1]]
            windows += [[f, *now[1]], [f + MOVE, *then[1]]]
            border.update({f: int(closed), f + MOVE: int(name is not None)})
            now, closed = then, name is not None
        if closed:
            windows.append([b - 1, *window])  # held to the last frame of the beat
        if closed and b < row["b"]:
            # The next beat comes in by a cut: the strip is back in its place on its first frame.
            keys += [[b - 1, *now[0], 1], [b, *rest[0], 1]]
        board.keyed(i, keys)
        frame_window(row, sorted({w[0]: w for w in windows}.values()))
        w, h = (window[k + 2] - window[k] + 2 * EDGE for k in (0, 1))
        path = board.art.texture(shape, w, h, None, 0, CYAN, BORDER)
        cx, cy = (window[0] + window[2]) / 2, (window[1] + window[3]) / 2
        board.put(
            "image", first, b if closed else shown["end"] + 1, cx, cy, BORDER_LAYER, "Marco del plano", path=path,
            role="window", grow=0, width=w, keys=[[f, cx, cy, 1, alpha] for f, alpha in sorted(border.items())],
        )  # fmt: skip
        if any(k[3] > MAX_SCALE for k in keys):
            board.splits.append((i, first, b))


def seen(row, px, at, end):
    """True if the window of the row shows the anchor on every frame of [at, end)."""
    if not row.get("window"):
        return True
    from anchors import screen

    for f in range(at, end):
        x, y = screen(px, row, f)
        x0, y0, x1, y1 = window_at(row, f)
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            return False
    return True


def require_seen(row, px, at, end, anchor):
    require(seen(row, px, at, end), "Ancla fuera del plano · " + anchor)


def visible_box(row, extent):
    """Screen box of what the windows of a row let through, over its whole life."""
    from layout import screen_box

    frames = {row["a"], row["b"] - 1, *(k[0] for k in row.get("keys") or ()), *cropped_frames(row)}
    boxes = [visible_at(row, f, screen_box(extent, [sample(row, f)[:3]])) for f in sorted(frames)]
    boxes = [box for box in boxes if box] or [screen_box(extent, [sample(row, row["a"])[:3]])]
    low, high = zip(*((box[:2], box[2:]) for box in boxes))
    return [floor(min(v[k] for v in low)) for k in (0, 1)] + [-floor(-max(v[k] for v in high)) for k in (0, 1)]


def piece(row, lo, hi, detail=False):
    """The row between two scene frames, with the same picture on each of them."""
    poses = row["frames"]
    shown = [poses[min(f - row["a"], len(poses) - 1)] for f in range(lo, hi)]
    while len(shown) > 1 and shown[-1] == shown[-2]:
        shown.pop()
    x, y, scale, _ = sample(row, lo)
    part = {**row, "a": lo, "b": hi, "frames": shown, "x": round(x, 2), "y": round(y, 2), "scale": round(scale, 5)}
    if lo != row["a"]:
        part["fade"] = 0
    for field, at in (("keys", sample), ("window", window_at)):
        keys = part.pop(field, None)
        if not keys:
            continue
        own = {k[0]: k for k in keys if lo <= k[0] < hi}
        wanted = {lo, *own}
        for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
            if p == q or f1 <= lo or f0 >= hi - 1 or (f0 >= lo and f1 < hi):
                continue
            first, last = max(f0, lo), min(f1, hi - 1)
            if field == "keys" and f0 in (row.get("linear") or ()):
                wanted.update((first, last))
                part["linear"] = [*part["linear"], first]
            else:  # an eased move cut by an end of the piece: one key per frame, or its curve would change
                wanted.update(range(first, last + 1))
        cut = [own.get(f) or [f, *(round(v, 5) for v in at(row, f))] for f in sorted(wanted)]
        plain = [part["x"], part["y"], part["scale"], 1] if field == "keys" else list(OPEN)
        if any(k[1:] != plain for k in cut):
            part[field] = cut
    for field, known in (("linear", {k[0] for k in part.get("keys", [])[:-1]}), ("cuts", range(lo, hi))):
        kept = sorted({f for f in part.pop(field, ()) if f in known})
        if kept:
            part[field] = kept
    if detail:
        part["detail"] = True
    return part


def split(board, pose_box):
    """Give the frames of each group of shots their own strip, with the poses at twice the resolution.
    It runs last: until then every overlay follows one continuous strip."""
    from layout import measure

    for index, lo, hi in sorted(board.splits, key=lambda s: -s[1]):
        row = board.items[index]
        parts = [piece(row, lo, hi, True)]
        if row["a"] < lo:
            parts.insert(0, piece(row, row["a"], lo))
        if hi < row["b"]:
            parts.append(piece(row, hi, row["b"]))
        for part in parts:
            measure(part, pose_box)
        board.items[index] = parts[0]
        board.items += parts[1:]
