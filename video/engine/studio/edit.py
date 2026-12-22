"""Independent renders by scene, using only the actual strips and their referenced media."""

from copy import deepcopy
from cache import key, require, atomic
from crop import folder
from plates import frames_for, recover


def needed(scores, detail=None):
    """Poses the strips use, by model: all of them, or only the ones with (or without) double resolution."""
    by_asset = {}
    for score in scores:
        for item in score["items"]:
            if item["kind"] == "model" and detail in (None, bool(item.get("detail"))):
                by_asset.setdefault(item["id"], set()).update(item["frames"])
    return by_asset


def materialize(job, specs, artwork, assets, preview):
    root = job.home / "borrador" if preview else job.output / "blender"
    # The preview uses the same layout, timing and fonts at 50%, with sparse poses.
    scores = deepcopy(specs["scenes"])
    cover = specs["cover"]
    if preview:
        # A preview shows the close-ups with its normal poses, at half size like everything else.
        for score in scores:
            for item in score["items"]:
                item.pop("detail", None)
    requests, closeups = needed([*scores, cover], False), needed(scores, True)
    if preview:
        for uid, wanted in requests.items():
            anchors = {i for a, b in assets[uid]["clips"].values() for i in [a, (a + b) // 2, b]}
            requests[uid] = sorted(wanted.intersection(anchors) or [min(wanted)])
        for score in scores:
            for item in score["items"]:
                if item["kind"] == "model":
                    candidates = requests[item["id"]]
                    item["frames"] = [min(candidates, key=lambda x: abs(f - x)) for f in item["frames"]]
    poses = frames_for(job, assets, requests, preview, job.cfg.get("fullFrame", False))
    artwork.install(root)
    for uid, frames in poses.items():
        for number, src in frames.items():
            job.cache.install(src, root / "media/planos" / uid / f"f{number:04}.png")
    if closeups:
        for uid, frames in frames_for(job, assets, closeups, detail=True).items():
            for number, src in frames.items():
                name = folder(dict(id=uid, detail=True))
                job.cache.install(src, root / "media/planos" / name / f"f{number:04}.png")
    return root, scores


def sources(score):
    paths = set()
    for item in score["items"]:
        if item["kind"] == "text":
            paths.add("media/fonts/" + item["font"] + ".ttf")
        elif item["kind"] == "image":
            paths.add(item["path"])
        elif item["kind"] == "model":
            paths.update(f"media/planos/{folder(item)}/f{f:04}.png" for f in item["frames"])
    return sorted(paths)


def visual_key(score, media, revision, preview):
    # poseExtents only feeds the layout check: it draws nothing, so it must not change what is cached.
    items = [{k: v for k, v in item.items() if k != "poseExtents"} for item in score["items"]]
    return key([score["duration"], items, [[rel, media[rel]] for rel in sources(score)], revision, preview])


def common(job, root, action, preview=False):
    return dict(
        root=str(root),
        cache=str(job.cache.base),
        probe=job.tools["ffprobe"],
        action=action,
        preview=preview,
        title=job.cfg["title"],
    )


def markers(scores):
    base = 0
    frames = set()
    for sc in scores:
        frames.update([base, base + sc["duration"] // 2, base + sc["duration"] - 1])
        for beat in sc["beats"]:
            frames.add(base + (beat["a"] + beat["b"]) // 2)
        for q in sc["questions"]:
            frames.update(
                base + t
                for t in (
                    q["from"] + 15,
                    q["count"],
                    q["answerAt"] - 1,
                    q["answerAt"],
                    (q["answerAt"] + q["trapAt"]) // 2,
                    q["end"] - 1,
                )
            )
        base += sc["duration"]
    return sorted(frames)


def sample(job, specs, artwork, assets):
    root, scores = materialize(job, specs, artwork, assets, True)
    folder = job.home / "bocetos"
    folder.mkdir(exist_ok=True)
    frames = markers(scores)
    current = {f"f{frame:05d}.png" for frame in frames}
    # Sketches of an earlier timing or of another selection would be reviewed as if they were current.
    for old in folder.glob("f[0-9]*.png"):
        if old.name not in current:
            old.unlink()
    job.reserve(740)
    job.blender(
        "vse.py",
        dict(
            **common(job, root, "samples", True), scores=scores, frames=frames, samples=str(folder)
        ),
        "bocetos",
    )


def render(job, specs, artwork, assets, preview):
    root, scores = materialize(job, specs, artwork, assets, preview)
    return render_clips(job, root, scores, preview)


def vse_limits(preview, available_mib):
    """Return the cache limit and the RAM to reserve before each Blender process."""
    if preview:
        return 640, 1200
    # Keep space for the desktop if another application starts work after the preflight.
    if available_mib < 3200:
        return 256, 1824
    return 640, 2160


def sequence(job, root, pending, preview):
    from resources import psutil, MIB

    # Bound simultaneous strips to the tested three-scene session. Each score is local
    # to its own clip and does not inherit timing from another scene in this batch.
    for i in range(0, len(pending), 3):
        items = pending[i : i + 3]
        frames = sum(s["score"]["duration"] for s in items)
        job.tune()
        available = psutil.virtual_memory().available // MIB
        cache_mib, reserve = vse_limits(preview, available)
        job.reserve(reserve, 500 + frames // 12)
        label = "secuenciador-previo" if preview else "secuenciador"
        worker = label if not i else f"{label}-{i + 1:04d}"
        job.record(
            task="presupuesto-vse",
            worker=worker,
            frames=frames,
            cacheMiB=cache_mib,
            reserveMiB=reserve,
            availableMiB=available,
        )
        job.blender(
            "vse.py",
            dict(**common(job, root, "render", preview), jobs=items, cacheMiB=cache_mib),
            worker,
        )


def render_clips(job, root, scores, preview=False):
    """Render a prepared board independently of synthesis, alignment and Cycles."""
    store = job.cache
    if job.cfg.get("compact"):
        from compact import compact

        return compact(job, root, scores, preview)
    revision = [store.version("vse.py", "crop.py", "keys.py"), job.blender_revision]
    pending, clips = [], []
    for score in scores:
        media = {p: store.digest(root / p) for p in sources(score)}
        signature = visual_key(score, media, revision, preview)
        name = ("previa-" if preview else "video-") + score["id"]
        item = store.artifact(name, ".mp4", signature)
        if not item.valid:
            pending.append(dict(score=score, key=signature, kind=name))
        clips.append((item, signature, score["duration"]))
    if pending:
        sequence(job, root, pending, preview)
    result = []
    for item, signature, length in clips:
        if not item.valid:
            item = recover(store, item, ".mp4", signature)
        require(item.receipt["frames"] == length, "Tramo con duración incorrecta")
        result.append(item.file)
    atomic(job.home / ("previa.json" if preview else "clips.json"), [str(p) for p in result])
    return result
