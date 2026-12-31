"""Resolve dependencies of the requested phase. No implicit skip of a stale input."""

from acento import check_accent, check_example_accents
from emociones import synthesize
from voice import recognize, voice_checks
from cache import publish

ROUTES = {
    "voz": ["voz"],
    "escuchar": ["voz", "escuchar"],
    "alinear": ["voz", "alinear"],
    "dudas": ["voz", "alinear", "dudas"],
    "maquetas": ["maquetas"],
    "pases": ["maquetas", "pases"],
    "comparar": ["maquetas", "comparar"],
    "subtitulos": ["voz", "alinear", "dudas", "tiempos", "subtitulos"],
    "mezcla": ["voz", "alinear", "tiempos", "mezcla"],
    "montar": ["voz", "alinear", "tiempos", "maquetas", "montar"],
    "bocetos": ["voz", "alinear", "tiempos", "maquetas", "montar", "bocetos"],
    "previa": ["voz", "alinear", "tiempos", "subtitulos", "maquetas", "montar", "mezcla", "previa"],
    "render": ["voz", "alinear", "tiempos", "maquetas", "montar", "render"],
}
FULL = [
    "voz",
    "alinear",
    "tiempos",
    "subtitulos",
    "maquetas",
    "montar",
    "mezcla",
    "previa",
    "render",
    "exportar",
    "editable",
    "qa",
]
for last in ("exportar", "editable", "qa"):
    ROUTES[last] = FULL[: FULL.index(last) + 1]
ROUTES["producir"] = FULL


def route(phase, cfg):
    """The automatic effects of version 2 come from the montage: a mix on its own must not hear an old one."""
    phases = list(ROUTES[phase])
    if phase == "mezcla" and cfg.get("designVersion", 1) >= 2 and cfg.get("autoSfx", True):
        phases[phases.index("mezcla") :] = ["maquetas", "montar", "mezcla"]
    return phases


def produce(job):
    phases = route(job.phase, job.cfg)
    from resources import run
    from messages import synthesize_messages, message_checks, speech

    from prerequisites import check_inputs

    check_inputs(job, phases)
    if "tiempos" in phases:
        job.ff_revision = run([job.tools["ffmpeg"], "-version"], capture=True).decode().splitlines()[0]
    if "maquetas" in phases:
        job.blender_revision = (
            run([job.tools["blender"], "--version"], capture=True).decode().splitlines()[:4]
        )
    job.todo = list(phases)
    for phase in phases:
        with job.stage(phase):
            if phase == "voz":
                if "alinear" in phases:
                    check_example_accents(job)
                waves = synthesize(job)
                lines, extras = synthesize_messages(job)
                if job.phase in {"voz", "alinear", "escuchar"}:
                    publish(job.logs / "tomas.json", job.home / "tomas.json")
                    if job.cfg.get("partial"):
                        for uid, source in {**waves, **extras}.items():
                            dest = job.home / (uid + ".wav")
                            publish(source, dest)
                            print(dest)
            elif phase == "escuchar":
                from listen import playlist

                playlist(job, waves)
            elif phase == "alinear":
                asr = recognize(job, {**waves, **extras})
                report = voice_checks(job, waves, asr)
                message_checks(job, report, lines, asr)
                accent = check_accent(job, waves, asr, report)
            elif phase == "dudas":
                from dudas import write

                texts = {t["id"]: t["display"] for t in [*job.takes, *lines]}
                write(job, {**waves, **extras}, texts, report, accent)
            elif phase == "tiempos":
                from conform import conform

                tl, audio = conform(job, {**waves, **extras}, asr, lines)
            elif phase == "subtitulos":
                from conform import texts

                srt = texts(job, tl)
            elif phase == "maquetas":
                from plates import assemble, extremes

                assets = assemble(job)
                if job.phase == "maquetas":
                    extremes(job, assets)
            elif phase == "comparar":
                from compare import compare_poses

                compare_poses(job, assets)
            elif phase == "pases":
                from plates import render_library

                render_library(job, assets)
            elif phase == "montar":
                from layout import composition

                artwork, specs = composition(job, tl, assets)
            elif phase == "mezcla":
                from mix import mix

                stems, aac = mix(job, {**tl, "segments": speech(tl)}, audio)
            elif phase == "bocetos":
                from edit import sample

                sample(job, specs, artwork, assets)
            elif phase == "previa":
                from edit import render
                from mux import mux

                preview = render(job, specs, artwork, assets, True)
                mux(job, tl, preview, aac, srt, True)
            elif phase == "render":
                from edit import render

                clips = render(job, specs, artwork, assets, False)
                if job.phase == "render":
                    for scene, source in zip(job.scenes, clips, strict=True):
                        dest = job.home / (scene["id"] + "-imagen.mp4")
                        publish(source, dest)
                        print(dest)
            elif phase == "exportar":
                from mux import mux

                master = mux(job, tl, clips, aac, srt)
            elif phase == "editable":
                from portable import project
                from viewer import viewer

                package, known = project(job, specs, stems, assets)
                page = viewer(job, tl)
            elif phase == "qa":
                from accept import accept

                accept(job, tl, specs, assets, master, package, known, page)
            else:
                raise ValueError(phase)
