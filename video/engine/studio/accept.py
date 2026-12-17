"""Combine independent acceptance gates without turning a technical pass into editorial approval."""

import json
import os
import re
from cache import atomic, load, require, sha
from frames import review
from passages import passages
from portable import unpack, verify_project
from resources import run


def node_checks(job):
    cmd = [job.cfg["node"], job.engine / "scripts/qa-blender.mjs", "--video", job.slug, "--studio", job.scope]
    if job.scope == "piloto":
        cmd += ["--design", job.cfg.get("designFile", str(job.home / "diseno-sugerido.json"))]
    if job.home.parent.parent.name == "ensayos":
        cmd += ["--ensayo", job.home.parent.name]
    # The Node parent owns the heavy lock across the entire production.
    out = run(cmd, capture=True, env={**os.environ, "RENDER_LOCK": "0"})
    data = json.loads(out)
    require(230 <= data["audioKbps"] <= 275, "AAC muy alejado del objetivo de 256 kb/s")
    return data


def complete_evidence(home, report):
    """The log commit follows the QA receipt. A crash between them leaves no reviewable proof."""
    try:
        proof = load(report)
        uid = proof["run"]
        if not re.fullmatch(r"[0-9]{8}-[0-9]{6}-[0-9]+", uid):
            return False
        log = home / "logs" / uid
        stats = load(log / "resumen.json")
        return (
            stats["run"] == uid
            and stats["state"] == "complete"
            and sha(log / "control.json") == sha(report)
            and sha(log / "diccion.json") == proof["evidence"]["diction"]
            and sha(log / "tomas.json") == proof["evidence"]["takes"]
        )
    except (ValueError, KeyError, TypeError, OSError):
        return False


def restore_viewer(job, data, study, files):
    # Reuse a verified extraction from the most recent repair, even if the cached
    # acceptance originally referred to an older copy. Never edit a historical log.
    ids = [data["study"]["run"]]
    try:
        previous = load(job.home / "control.json")["study"]
        if previous["sha256"] == data["study"]["sha256"]:
            ids.insert(0, previous["run"])
    except (ValueError, KeyError, TypeError, OSError):
        pass
    for uid in dict.fromkeys(
        i for i in ids if isinstance(i, str) and re.fullmatch(r"[0-9]{8}-[0-9]{6}-[0-9]+", i)
    ):
        folder = job.home / "logs" / uid / "visor"
        if all((folder / f).is_file() and sha(folder / f) == digest for f, digest in files.items()):
            data["study"]["run"] = uid
            return
    unpack(study, job.logs / "visor", files)
    data["study"]["run"] = job.run_id


def accept(job, tl, specs, assets, master, package, known, page):
    store = job.cache
    study, files = page
    diction = load(job.home / "diccion.json")
    versions = [
        store.version(
            "accept.py",
            "passages.py",
            "frames.py",
            "motion.py",
            "stillness.py",
            "layout.py",
            "portable.py",
            "vse.py",
            "editable_vse.py",
            "../scripts/qa-blender.mjs",
            "../scripts/lib/blender-quality.mjs",
            "../scripts/lib/profiles.mjs",
            "../scripts/lib/studio.mjs",
            "../scripts/lib/studio-plan.mjs",
            "library.json",
            "../scripts/lib/text.mjs",
        ),
        job.blender_revision,
        job.ff_revision,
        run([job.tools["ffprobe"], "-version"], capture=True).decode().splitlines()[0],
    ]
    deps = [
        versions,
        store.digest(master),
        store.digest(package),
        known,
        store.digest(study),
        files,
        diction,
        job.cfg["sourceHash"],
        store.digest(job.logs / "tomas.json"),
    ]
    report = store.artifact(
        "revision", ".json", deps, ready=lambda path: job.phase != "qa" and complete_evidence(job.home, path)
    )
    if not report.valid:
        job.reserve(570)
        job.progress(0, 4, "Archivo, capítulos, voz y subtítulos")
        metadata = node_checks(job)
        atomic(job.logs / "archivo.json", metadata)
        job.progress(1, 4, "Extracción y reapertura de copia independiente")
        portable = verify_project(job, specs, assets, package, known)
        job.progress(2, 4, "Cotejo con editable")
        frames = review(job, master, tl, specs, portable)
        job.progress(3, 4, "Descomprimir el visor de estudio")
        unpack(study, job.logs / "visor", files)
        alerts = {k: v["flags"] for k, v in diction.items() if v["flags"]}
        # A later voice-only pass can change the working report. Keep a snapshot tied
        # to this exact decode, independently of the files in the portable projects.
        atomic(job.logs / "diccion.json", diction)
        evidence = dict(
            takes=store.digest(job.logs / "tomas.json"),
            diction=store.digest(job.logs / "diccion.json"),
            script=known["guion.json"],
            score=known["montaje.json"],
            listening=passages(tl, job.output / "blender/media/audio/Voz.wav", known),
            blender=job.blender_revision[0],
            ffmpeg=job.ff_revision,
        )
        data = dict(
            run=job.run_id,
            evidence=evidence,
            technical="verificado",
            scope=job.scope,
            media=metadata,
            project=portable,
            frames=frames,
            archive=store.digest(package),
            study=dict(run=job.run_id, sha256=store.digest(study), files=files),
            voiceAlerts=alerts,
            editorial="Pendiente de escucha y visionado completos",
            release=False,
        )
        atomic(report.temp, data)
        report.commit()
    else:
        data = load(report.file)
        restore_viewer(job, data, study, files)
    atomic(job.logs / "control.json", data)
    atomic(job.home / "control.json", data)
    print("Control técnico ·", data["media"]["renderedHash"], "· Revisar", len(data["voiceAlerts"]), "tomas.")
