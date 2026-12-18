"""Fail before spending minutes on speech if a later resource is missing."""

import shutil
from pathlib import Path
from importlib.util import find_spec
from cache import load, require


def music_source(job):
    name = job.cfg["music"]
    track = job.engine / "music/library" / name
    require(track.is_file(), "Falta la música de biblioteca · " + name)
    track_hash = job.cache.digest(track)
    rows = (job.engine / "music/LICENSES.md").read_text("utf-8-sig").splitlines()
    require(
        any(("\x60" + name + "\x60") in line and track_hash in line for line in rows),
        "Pista o licencia sin verificar · " + name,
    )
    return track, track_hash


def check_inputs(job, phases):
    """Only request tools for phases that will run. Never load a model here."""
    tools, files, modules = set(), [], set()
    if "voz" in phases:
        root = Path(job.tools["models"])
        base = root / "base-1.7B/cpu_int8"
        files += [base / "config.json", root / "qwen/tokenizer.json", root / "qwen/decoder_12hz_fp32.onnx"]
        files.extend(
            base / (n + ".onnx")
            for n in (
                "speaker_encoder",
                "codec_embed",
                "residual_embed",
                "talker",
                "text_embed",
                "code_predictor",
            )
        )
        modules.update(["onnxruntime", "onnx", "tokenizers", "soundfile", "numpy", "scipy"])
        if job.cfg.get("adversaryVoice") and any(t.get("intercept") for t in job.takes):
            tools.add("pwsh")
            modules.add("librosa")
    if "escuchar" in phases:
        modules.add("pyloudnorm")
    if "alinear" in phases:
        modules.update(["ctranslate2", "faster_whisper"])
        files.append(Path(job.tools["asr"]) / "model.bin")
    if "tiempos" in phases:
        tools.add("ffmpeg")
    if "maquetas" in phases:
        tools.add("blender")
        modules.add("PIL")
    if "montar" in phases:
        modules.add("fontTools")
        files.extend(
            job.engine / "src/fonts" / name
            for name in ("InterVariable-latin.woff2", "JetBrainsMonoVariable-latin.woff2", "OFL.txt")
        )
    if "mezcla" in phases:
        modules.update(["pyloudnorm", "pedalboard", "librosa"])
        music_source(job)
        bank = load(job.engine / "sfx/sfx.json")["sounds"]
        cues = {c["id"] for t in job.takes for c in t["cues"]}
        for mark, fx in job.cfg.get("sfx", {}).items():
            if mark in cues:
                require(fx in bank, "Efecto desconocido · " + fx)
                files.append(job.engine / "sfx" / bank[fx]["file"])
    if "previa" in phases or "render" in phases:
        tools.add("ffprobe")
    missing = [str(p) for p in files if not p.is_file() or not p.stat().st_size]
    missing.extend(name for name in sorted(tools) if not shutil.which(job.tools.get(name, name)))
    missing.extend("Python · " + name for name in sorted(modules) if find_spec(name) is None)
    require(not missing, "Faltan recursos para " + job.phase + "\n" + "\n".join(missing))
    if "voz" in phases:
        from emociones import check_examples

        check_examples(job)
