"""Short scripted interjections. Only when requested by the script. Never clone the narrator."""

import math
import platform
import shutil
import sys
import tempfile
from pathlib import Path
from cache import atomic, require
from resources import run


def supplement(row):
    text = " ".join(row["intercept"]["text"].split())
    return dict(
        id=row["id"] + "-intercept",
        display=text,
        spoken=text,
        tokens=[dict(spokenStart=i) for i in range(len(text.split()))],
        pauseMs=330,
    )


def synthesize_messages(job):
    config = job.cfg.get("adversaryVoice")
    lines = [supplement(t) for t in job.takes if config and t.get("intercept")]
    if not lines:
        return [], {}
    import importlib.metadata as meta
    import soundfile as sf

    rev = [
        job.cache.version("messages.py", "../scripts/sapi_tts.ps1", "../scripts/adversary_fx.py"),
        platform.version(),
        [meta.version(p) for p in ("numpy", "librosa", "scipy", "soundfile")],
    ]
    scripts = job.engine / "scripts"
    waves = {}
    for line in lines:
        uid = line["id"]
        require(uid not in job.cfg["ids"], "Nombre de toma reservado · " + uid)
        item = job.cache.artifact("mensaje-" + uid, ".wav", [rev, config, line["display"]])
        if not item.valid:
            job.reserve(560)
            pwsh = shutil.which("pwsh")
            require(pwsh, "Para la segunda voz del guion hace falta PowerShell 7 y SAPI local")
            with tempfile.TemporaryDirectory(dir=job.logs) as d:
                words, raw = Path(d) / "mensaje.txt", Path(d) / "voz.wav"
                atomic(words, line["display"])
                run(
                    [
                        pwsh,
                        "-NoProfile",
                        "-File",
                        scripts / "sapi_tts.ps1",
                        "-Voice",
                        config["voice"].removeprefix("sapi/"),
                        "-Rate",
                        config["rate"],
                        "-TextFile",
                        words,
                        "-Out",
                        raw,
                    ],
                    capture=True,
                    timeout=60,
                )
                sys.path.insert(0, str(scripts))
                try:
                    from adversary_fx import PRESETS
                finally:
                    sys.path.pop(0)
                from scipy.signal import resample_poly

                data, sr = sf.read(raw)
                require(data.ndim == 1 and len(data) >= sr // 2, "Mensaje vacío · " + uid)
                data = PRESETS[config["fx"]](data, sr)
                divisor = math.gcd(24000, sr)
                audio = resample_poly(data, 24000 // divisor, sr // divisor)
                sf.write(item.temp, audio, 24000, subtype="FLOAT")
                item.commit()
        waves[uid] = item.file
    return lines, waves


def message_checks(job, report, lines, asr):
    from alignment import compare

    if lines:
        for line in lines:
            uid = line["id"]
            report[uid] = dict(voice=job.cfg["adversaryVoice"], **compare(line, asr[uid]))
        atomic(job.home / "diccion.json", report)


def speech(tl):
    """The secondary voice has its own timings, captions and ducking, outside the count."""
    rows = [*tl["segments"], *(card["voice"] for card in tl.get("intercepts", []) if "voice" in card)]
    return sorted(rows, key=lambda x: x["from"])


def transcript_rows(tl):
    rows = [(s["from"], s["text"]) for s in tl["segments"]]
    return sorted([*rows, *((c["from"], "Mensaje · " + c["text"]) for c in tl.get("intercepts", []))])
