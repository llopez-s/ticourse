"""Model geometry and pose cache isolated from everything on the timeline."""

from functools import lru_cache

from anchors import checked, literal
from cache import Cache, HERE, atomic, key, load, require
from crop import DETAIL, POSE


@lru_cache(maxsize=None)
def opaque_box(path):
    """Bounding box (x0, y0, x1, y1) of pixels with alpha > 16, in image pixels; None if fully transparent."""
    from PIL import Image

    with Image.open(path) as image:
        alpha = image.convert("RGBA").getchannel("A").point(lambda v: 255 if v > 16 else 0)
    return alpha.getbbox()


MODELS = load(HERE / "library.json")["actions"]
# A receipt key binds the exact geometry, settings, options and Blender build.
WINDOWS = load(HERE / "regions.json")["models"]


def model_sources(name, root=HERE):
    """Follow explicit local imports. Changes to a different miniature are not dependencies."""
    import ast

    require(name in MODELS and name.isidentifier(), "Maqueta desconocida · " + name)
    files = {"props.py", "models.py", "cycles.py"}
    pending = ["maquetas/__init__.py", f"maquetas/{name}.py"]
    while pending:
        file = pending.pop()
        if file in files:
            continue
        files.add(file)
        tree = ast.parse((root / file).read_text(encoding="utf-8-sig"), filename=file)
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                require(not node.level, "Usa importación absoluta en " + file)
                modules = [node.module]
            elif isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            else:
                continue
            for module in modules:
                if module.startswith("maquetas."):
                    pending.append(module.replace(".", "/") + ".py")
    return sorted(files)


def art_store(job):
    shared = Cache(job.library / "estudio-3d", job.record, reuse=job.cache.base)
    shared.digests = job.cache.digests
    return shared


def model_entries(art):
    """The scene art, each beat that names a model and each `doble` second that names one, in order.
    A second without a model shows another pose of the current one: nothing new to build."""
    entries = [art]
    for beat in art.get("beats", []):
        if beat.get("model"):
            entries.append(beat)
        if (beat.get("second") or {}).get("model"):
            entries.append(beat["second"])
    return entries


def assemble(job):
    store = art_store(job)
    jobs, by_id, picks = [], {}, {}
    for scene in job.scenes:
        art = scene.get("art") or {}
        for data in model_entries(art):
            name = data.get("model", "network")
            require(name in MODELS, "Maqueta desconocida · " + name)
            options = data.get("options", {})
            ident = name + "-" + key(options)[:8]
            data["modelId"] = ident
            picks[ident] = options
            if ident in by_id:
                continue
            params = dict(name=name, options=options, id=ident, samples=8, adaptive=True)
            build_rev = store.version(*model_sources(name))
            signature = key([build_rev, job.blender_revision, params, MODELS[name]])
            item = store.artifact("modelo-" + ident, ".blend", signature)
            if not item.valid:
                jobs.append(dict(**params, key=signature))
            by_id[ident] = (name, signature, item)
        scene["art"] = art
    if jobs:
        job.reserve(760)
        job.blender("cycles.py", dict(action="build", jobs=jobs, cache=str(store.base)), "construir")
    result = {}
    for ident, (name, signature, item) in by_id.items():
        if not item.valid:
            item = recover(store, item, ".blend", signature)
        require(
            item.receipt["clips"] == MODELS[name],
            "Las acciones de la maqueta difieren de la biblioteca · " + name,
        )
        result[ident] = dict(
            name=name,
            source=str(item.file),
            uncalibrated=WINDOWS.get(ident, {}).get("key") != item.key,
            anchors=checked(name, picks[ident]),
            **item.receipt,
        )
    job.cache.absorb(store)
    atomic(job.home / "maquetas.json", result)
    return result


def recover(store, item, ext, signature):
    actual = Cache(store.base).artifact(item.name, ext, signature)
    require(actual.valid, "Falta el resultado de Blender · " + item.name)
    store.bytes += actual.receipt["size"]
    store.event(
        task=item.name,
        cached=False,
        bytes=actual.receipt["size"],
        seconds=actual.receipt.get("renderSeconds", 0),
    )
    return actual


def compose_region(path, back, region, box):
    from PIL import Image, ImageFilter, ImageDraw

    with Image.open(back) as im, Image.open(region) as part:
        canvas = im.convert("RGBA")
        x, y = int(box[0] * canvas.width), canvas.height - int(box[1] * canvas.height) - part.height
        # The region includes the real backdrop, shadows and occlusions. Replace, don't alpha-over.
        mask = Image.new("L", part.size, 0)
        edge = 12
        ImageDraw.Draw(mask).rectangle((edge, edge, part.width - edge, part.height - edge), fill=255)
        canvas.paste(part.convert("RGBA"), (x, y), mask.filter(ImageFilter.GaussianBlur(4)))
        canvas.save(path, compress_level=2)


# Normalized Cycles borders for the calibrated camera only. An entry names
# a full pose with the corresponding shadows, landing and indicator state.
def matching_windows(data, assets):
    require(
        isinstance(data, dict) and data.get("format") == 1 and isinstance(data.get("models"), dict),
        "Perfil de regiones desconocido",
    )
    rows = {}
    for uid, asset in assets.items():
        proposal = data["models"].get(uid)
        require(
            isinstance(proposal, dict)
            and proposal.get("key") == asset["key"]
            and isinstance(proposal.get("windows"), list),
            "Perfil para otra versión de la maqueta · " + uid,
        )
        rows[uid] = proposal["windows"]
    return rows


def pose_plan(asset, wanted, *, crop=True, rules=None):
    """Add any background dependencies, even when the anchor comes later in the action."""
    steps = sorted(set([1, *wanted]))
    spans = asset["clips"].values()
    valid = {frame for a, b in spans for frame in range(a, b + 1)}
    require(valid.issuperset(steps), "Fotograma fuera de maqueta · " + asset["name"])
    plan = {frame: (None, None) for frame in steps}
    if not crop or not all(asset["regions"].values()):
        return plan
    if rules is None:
        return plan
    covered = set()
    for a, b, base, box in rules:
        require(
            all(type(v) is int and v in valid for v in (a, b, base))
            and 1 < a <= b
            and isinstance(box, (tuple, list))
            and len(box) == 4
            and all(type(n) in (float, int) for n in box),
            "Ventana de pose inválida",
        )
        frames = set(range(a, b + 1))
        require(
            frames and frames.issubset(valid) and base in valid and frames.isdisjoint(covered),
            "Rango 3D incoherente · " + asset["name"],
        )
        left, bottom, right, top = box
        require(
            0 <= left < right <= 1 and 0 <= bottom < top <= 1 and (right - left) * (top - bottom) < 0.79,
            "Región no válida · " + asset["name"],
        )
        covered.update(frames)
        uses = frames.intersection(steps)
        if uses:
            plan[base] = (None, None)
            for frame in uses:
                plan[frame] = (base, box)
    require(all(base not in covered for _, _, base, _ in rules), "El fondo tiene que ser un cuadro completo")
    return plan


def twins(plan, states):
    """Map each pose to an earlier one that renders the same image: same fingerprint, same crop."""
    first, result = {}, {}
    for frame, (_, box) in sorted(plan.items()):
        state = (states or {}).get(str(frame))
        if state is None:
            continue
        mark = (state, tuple(box) if box else None)
        if mark in first:
            result[frame] = first[mark]
        else:
            first[mark] = frame
    return result


def fingerprints(job, store, assets, idents):
    """Per-frame fingerprints of each model, cached with the model. None where unsafe."""
    found, pending = {}, []
    for ident in idents:
        asset = assets[ident]
        item = store.artifact(
            "estados-" + ident, ".json", [asset["key"], job.blender_revision, store.version("estados.py")]
        )
        if item.valid:
            found[ident] = load(item.file)
            continue
        frames = sorted({f for a, b in asset["clips"].values() for f in range(a, b + 1)})
        pending.append((ident, item, dict(id=ident, source=asset["source"], frames=frames)))
    if pending:
        job.reserve(760)
        output = job.logs / "estados-salida.json"
        job.blender("estados.py", dict(jobs=[p[2] for p in pending], output=str(output)), "estados")
        data = load(output)
        for ident, item, _ in pending:
            require(ident in data, "Faltan las huellas de la maqueta · " + ident)
            atomic(item.temp, data[ident])
            item.commit()
            found[ident] = data[ident]
    for ident, row in found.items():
        if row["reason"]:
            job.record(task="huellas-" + ident, reused=False, reason=row["reason"])
    return {ident: row["states"] for ident, row in found.items() if not row["reason"]}


def copy_pose(artifact, source, frame, leader, box):
    """Install a twin pose from its leader's PNG. The receipt says where it came from."""
    import shutil

    shutil.copyfile(source.file, artifact.temp)
    artifact.commit(frame=frame, renderSeconds=0, region=box, sameAs=leader)
    return artifact


def peaks(ident, asset):
    """Poses where a miniature reaches furthest between the ones always measured: its optional EXTREMOS."""
    name = asset.get("name", ident)
    if not name.isidentifier() or not (HERE / "maquetas" / (name + ".py")).is_file():
        return []
    found = literal(name, "EXTREMOS")
    if found is None:
        return []
    spans = asset["clips"].values()
    require(
        isinstance(found, (list, tuple))
        and all(type(f) is int and any(a <= f <= b for a, b in spans) for f in found),
        "EXTREMOS lleva poses de sus acciones · " + name,
    )
    return sorted(set(found))


def renderer(job):
    """Engine of every pose of the episode: shadows differ, so one video never mixes two.
    Crop calibration measures Cycles whatever the episode says."""
    chosen = (job.cfg.get("manifest") or {}).get("renderer", "cycles")
    require(chosen in ("cycles", "eevee"), "Motor de imagen desconocido · " + str(chosen))
    return "cycles" if job.phase == "comparar" else chosen


def frames_for(
    job, assets, requests, preview=False, full_frame=False, measurements=None, candidates=None, detail=False
):
    """Resolve the minimal full backgrounds and re-render a damaged frame independently.
    With `detail`, only the requested poses, whole and at twice the resolution, for the shots."""
    from PIL import Image

    require(not (detail and preview), "Una pose de detalle no tiene vista previa")
    store = art_store(job)
    eevee = renderer(job) == "eevee"
    script = "eevee.py" if eevee else "cycles.py"
    jobs, tasks, results, requested = [], {}, {}, {}
    # Timing measurements need real renders of every pose.
    states = {} if measurements is not None else fingerprints(job, store, assets, list(requests))
    copies = {}
    for ident, wanted in requests.items():
        asset = assets[ident]
        queue = []
        tasks[ident] = {}
        requested[ident] = sorted(set(wanted if detail else [1, *wanted]))
        rules = None
        if candidates is not None:
            require(job.phase == "comparar", "Los recortes de prueba se admiten solo al comparar")
            rules = candidates[ident]
        elif not asset["uncalibrated"]:
            rules = WINDOWS[ident]["windows"]
        plan = pose_plan(asset, requested[ident], crop=not (preview or full_frame or detail or eevee), rules=rules)
        if detail:
            plan = {frame: plan[frame] for frame in requested[ident]}  # without pose 1, which nothing shows
        copies[ident] = twins(plan, states.get(ident))
        for frame, (anchor, box) in sorted(plan.items()):
            mode = "detalle" if detail else "previo" if preview else "region" if box else "completo"
            kind = f"{'eevee-' if eevee else ''}{mode}-{ident}-{frame:04d}"
            sign = key([asset["key"], frame, box, mode, job.blender_revision, store.version(script)])
            artifact = store.artifact(kind, ".png", sign)
            spec = dict(kind=kind, key=sign, frame=frame, box=box, anchor=anchor)
            if not artifact.valid and frame not in copies[ident]:
                queue.append(spec)
            tasks[ident][frame] = (artifact, spec)
        if queue:
            jobs.append(
                dict(
                    name=ident,
                    source=asset["source"],
                    frames=queue,
                    resolution=100 * DETAIL if detail else 50 if preview else 100,
                )
            )
    if jobs:
        count = sum(len(s["frames"]) for s in jobs)
        # Four times the pixels: more memory for the buffers and the denoiser, and larger files.
        memory, disk = (1900, 8) if detail else (1050, 1)
        if eevee:  # nine full poses peaked at 1781 MiB
            memory += 800
        job.reserve(memory, 200 + disk * count)
        label = "poses-detalle" if detail else "poses-previas" if preview else "poses"
        payload = dict(action="render", jobs=jobs, cache=str(store.base))
        if detail or eevee:
            payload["reserve"] = [memory, disk]
        job.blender(script, payload, label)
    total = sum(len(plan) for plan in tasks.values())
    done = 0
    for ident, tasks_for_asset in tasks.items():
        results[ident] = {}
        poses = {}
        # Resolve all full backgrounds before compositing. Keep only the originally requested poses.
        for frame, (artifact, spec) in sorted(
            tasks_for_asset.items(), key=lambda pair: bool(pair[1][1]["box"])
        ):
            job.checkpoint()
            job.progress(done, total, "Componer pases · " + ident + " · " + str(frame))
            fresh = not artifact.valid
            leader = copies[ident].get(frame)
            if fresh and leader is not None:
                artifact = copy_pose(artifact, poses[leader], frame, leader, spec["box"])
            elif fresh:
                artifact = recover(store, artifact, ".png", spec["key"])
            poses[frame] = artifact
            if measurements is not None:
                measurements[(ident, frame)] = artifact.receipt["renderSeconds"]
            image = artifact.file
            if spec["box"]:
                base = results[ident][spec["anchor"]]
                target = store.artifact(
                    f"pase-{ident}-{frame:04d}",
                    ".png",
                    [store.digest(base), artifact.receipt["sha256"], spec["box"], store.version("plates.py")],
                )
                image = target.build(lambda dest: compose_region(dest, base, artifact.file, spec["box"]))
            with Image.open(image) as im:
                expected = tuple(n * DETAIL if detail else n // 2 if preview else n for n in POSE)
                require(im.size == expected and im.mode == "RGBA", "Pase incompatible · " + str(image))
                if fresh or frame == 1:
                    im.verify()
            results[ident][frame] = image
            done += 1
        results[ident] = {f: results[ident][f] for f in requested[ident]}
    job.progress(done, total, "Pases verificados")
    job.cache.absorb(store)
    return results


def extremes(job, assets):
    wanted = {
        k: sorted({*peaks(k, v), *(i for a, b in v["clips"].values() for i in [a, (a + b) // 2, b])})
        for k, v in assets.items()
    }
    result = frames_for(job, assets, wanted, preview=True)
    from PIL import Image

    folder = job.home / "pruebas"
    folder.mkdir(exist_ok=True)
    for name, images in result.items():
        for number, path in images.items():
            with Image.open(path) as figure:
                require(figure.getbbox(), "Maqueta vacía")
                a, b, c, d = figure.getbbox()
                require(min(a, b, figure.width - c, figure.height - d) >= 2, "Encuadre cortado · " + name)
                out = Image.new("RGB", figure.size, "#10243b")
                out.paste(figure, mask=figure.getchannel("A"))
                out.save(folder / f"{name}-{number:04}.png")
    return result


def render_library(job, assets):
    """Render a reusable set of actions, independently of timing, text and audio."""

    def needed(asset):
        frames = set()
        for start, end in asset["clips"].values():
            frames.update(
                [start, (start + end) // 2, end] if job.cfg.get("anchors") else range(start, end + 1)
            )
        return sorted(frames)

    requests = {uid: needed(asset) for uid, asset in assets.items()}
    return frames_for(job, assets, requests, full_frame=job.cfg.get("fullFrame", False))
