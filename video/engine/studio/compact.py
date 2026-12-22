"""CFR edit of a VSE score. Render every action, hold unchanged frames losslessly."""

from importlib.metadata import version
import time
from cache import atomic, key, require
from crop import crop_at, cropped_frames
from edit import common, sources, visual_key
from plates import recover
from keys import keyed_frames, sample
from encode_stills import encode


def split_progress(score):
    (bar,) = [s for s in score["items"] if s.get("role") == "progress"]
    require(
        bar["a"] == 0
        and bar["b"] == score["duration"]
        and bar["grow"] == score["duration"] - 1
        and bar["kind"] == "image"
        and bar["y"] == 1076.5,
        "Barra incompatible con la edición por estados",
    )
    # Rebuild the completed and current sections as a single strip. Otherwise
    # their overlapping, partially transparent lower edges brighten twice.
    start = bar["x"] - bar["width"] / 2
    require(0 <= start < start + bar["width"] <= 1920 and score["duration"] > 1, "Progreso fuera de cuadro")
    previous = [
        item
        for item in score["items"]
        if item.get("kind") == "image"
        and item.get("role") == "line"
        and item.get("ch") == 7
        and item.get("y") == bar["y"]
        and item.get("width") == start
        and item.get("x") == start / 2
        and item["a"] == 0
        and item["b"] == bar["b"]
        and not item.get("grow")
    ]
    require(len(previous) == int(start > 0), "No coincide la sección anterior de la barra")
    fixed = previous[0] if previous else None
    return {**score, "items": [s for s in score["items"] if s is not bar and s is not fixed]}, bar


def changes(score):
    n = score["duration"]
    frames = {0}
    for row in score["items"]:
        a, b = row["a"], row["b"]
        frames.update([a, b])
        frames.update(range(a, min(b, a + max(row.get("fade", 0), row.get("grow", 0)) + 1)))
        frames.update(keyed_frames(row))
        frames.update(cropped_frames(row))
        if row["kind"] == "model":
            poses = row["frames"]
            frames.update(a + i for i, f in enumerate(poses) if i and f != poses[i - 1])
    return sorted(f for f in frames if f < n)


def compressed(score, frames, tasks):
    """The VSE can render a contiguous reel of unique states, including every interpolation."""
    index = {f: i for i, f in enumerate(frames)}
    index[score["duration"]] = len(frames)
    rows = []
    for row in score["items"]:
        a, b = index[row["a"]], index[row["b"]]
        data = {**row, "a": a, "b": b}
        require(b > a, "Tira vacía al compactar")
        if row["kind"] == "model":
            poses = row["frames"]
            sequence = [poses[min(f - row["a"], len(poses) - 1)] for f in frames[a:b]]
            while len(sequence) > 1 and sequence[-1] == sequence[-2]:
                sequence.pop()
            data["frames"] = sequence
        for prop in ("grow", "fade"):
            if row.get(prop):
                span = min(row[prop], row["b"] - row["a"] - 1)
                require(index[row["a"] + span] == a + span, "Interpolación incompleta")
        keys = row.get("keys")
        if keys:
            for f in keyed_frames(row):
                require(f in index, "Interpolación incompleta")
            # A moving span stays contiguous; a hold between two equal keys may collapse.
            for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
                require(p == q or index[f1] - index[f0] == f1 - f0, "Interpolación incompleta")
            data["keys"] = [[index[k[0]], *k[1:]] for k in keys]
            if row.get("linear"):
                data["linear"] = [index[f] for f in row["linear"]]
        window = row.get("window")
        if window:
            for f in cropped_frames(row):
                require(f in index, "Recorte incompleto")

            def place(f):
                # A key outside the strip keeps its distance to the nearest end, and so its easing.
                return a + f - row["a"] if f < row["a"] else b + f - row["b"] if f >= row["b"] else index[f]

            data["window"] = [[place(k[0]), *k[1:]] for k in window]
            for (f0, *p), (f1, *q) in zip(window, window[1:]):
                seen = f0 < row["b"] and f1 > row["a"]
                require(p == q or not seen or place(f1) - place(f0) == f1 - f0, "Recorte incompleto")
        rows.append(data)
    reel = dict(id=score.get("id", "reel"), items=rows, markers={}, duration=len(frames))
    return dict(scores=[reel], tasks={str(index[int(f)]): spec for f, spec in tasks.items()})


def identity(score, frame, media, rev):
    layers = []
    for row in score["items"]:
        if not row["a"] <= frame < row["b"]:
            continue
        skip = ("a", "b", "name", "frames", "role", "paper", "box", "linear", "poseExtents")  # keys: sampled below
        data = {k: v for k, v in row.items() if k not in skip}
        if row["kind"] == "model":
            frames = row["frames"]
            data["frames"] = [frames[min(frame - row["a"], len(frames) - 1)]]
        if row.get("keys"):
            data["keys"] = [round(v, 6) for v in sample(row, frame)]
        if row.get("window"):
            data["window"] = crop_at(row, frame)  # what is cut on this frame, not the course of the window
        for prop in ["grow", "fade"]:
            if row.get(prop):
                span = min(row[prop], row["b"] - row["a"] - 1)
                data[prop] = [min(frame - row["a"], span), span]
        layers.append(data)
    assets = {name: media[name] for name in sources({"items": layers})}
    return key([layers, assets, rev])


def compact(job, root, scores, preview):
    store = job.cache
    # Rendering the backdrop and encoding the resulting movie have different inputs.
    rev = [store.version("vse.py", "compact.py", "crop.py", "keys.py"), job.blender_revision, preview]
    output_rev = [rev, job.ff_revision, store.version("encode_stills.py"), version("Pillow")]
    prefix = "pre-" if preview else "fin-"
    clips = []
    for i, score in enumerate(scores):
        media = {p: store.digest(root / p) for p in sources(score)}
        signature = visual_key(score, media, output_rev, preview)
        name = ("previa-" if preview else "video-") + score["id"]
        result = store.artifact(name, ".mp4", signature)
        if not result.valid:
            then = time.monotonic()
            body, bar = split_progress(score)
            transitions = changes(body)
            job.reserve(1050, 400 + len(transitions) * (2 if preview else 6))
            unique = {}
            by_frame = {}
            tasks = {}
            for f in transitions:
                hash_id = identity(body, f, media, rev)
                by_frame[f] = hash_id
                if hash_id in unique:
                    continue
                tag = "estado-" + prefix + score["id"]
                item = unique[hash_id] = store.artifact(tag, ".png", hash_id)
                if not item.valid:
                    tasks[str(f)] = {"name": tag, "key": hash_id}
            if tasks:
                job.blender(
                    "vse.py",
                    dict(**common(job, root, "hold", preview), **compressed(body, transitions, tasks)),
                    "estados-" + prefix + score["id"],
                )
                for spec in tasks.values():
                    k = spec["key"]
                    unique[k] = recover(store, unique[k], ".png", k)
            paths = {f: unique[by_frame[f]].file for f in transitions}
            job.progress(i, len(scores), "Codificar " + score["id"])
            moment = time.monotonic()
            encode(job, root, body, bar, paths, preview, result.temp)
            result.commit(
                frames=score["duration"],
                states=len(unique),
                newFrames=len(tasks),
                renderSeconds=round(time.monotonic() - then, 3),
                encodeSeconds=round(time.monotonic() - moment, 3),
            )
        require(result.receipt["frames"] == score["duration"], "Duración de edición incorrecta")
        clips.append(result.file)
        job.checkpoint()
    atomic(job.home / ("previa.json" if preview else "clips.json"), [str(p) for p in clips])
    return clips
