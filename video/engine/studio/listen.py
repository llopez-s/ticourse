"""Listen locally to one take or a blind A/B pair with constant gain and no limiter."""

import html
import secrets
from pathlib import Path
from cache import atomic, key, load, publish, require, sha
from voces import voice_id


def match_level(source, output, target=-18.0):
    import numpy as np
    import soundfile as sf
    import pyloudnorm as pyln

    samples, sr = sf.read(source)
    require(
        sr == 24000 and samples.ndim == 1 and len(samples) >= sr * 0.4,
        "Se espera una toma mono de la voz a 24 kHz",
    )
    meter = pyln.Meter(sr)
    before = meter.integrated_loudness(samples)
    gain = target - before
    y = samples * 10 ** (gain / 20)
    require(np.isfinite(y).all() and np.abs(y).max() < 1, "No hay margen para igualar niveles sin limitar")
    sf.write(output, y, sr, subtype="PCM_24")
    actual = meter.integrated_loudness(sf.read(output)[0])
    require(abs(actual - target) < 0.02, "Las muestras tienen distinta sonoridad")
    return dict(before=round(before, 3), gain=round(gain, 3), lufs=round(actual, 3))


def shared_level(paths, target=-18):
    """The usual level, or the highest one that none of these takes needs a limiter for."""
    import numpy as np
    import soundfile as sf
    import pyloudnorm as pyln

    for path in paths:
        x, sr = sf.read(path)
        require(x.ndim == 1 and sr == 24000 and len(x) >= 9600 and np.abs(x).max() > 0.01, "Toma incorrecta")
        ceiling = pyln.Meter(sr).integrated_loudness(x) - 20 * np.log10(abs(x).max()) - 1
        target = min(target, float(ceiling))
    return target


def playlist(job, waves):
    origin = job.cfg.get("compareTakes")
    other = load(origin) if origin else {}
    selection = {}
    store = job.cache
    job.reserve(140)
    for row in job.takes:
        uid = row["id"]
        candidates = [("Actual", waves[uid])]
        if origin:
            old = other.get(uid)
            require(
                old and old["display"] == row["display"] and old.get("voice") == voice_id(job),
                "La versión anterior debe ser la misma frase con la misma voz · " + uid,
            )
            src = Path(old["wav"])
            require(
                src.suffix.lower() == ".wav" and sha(src) == old["sha256"], "Ha cambiado la toma · " + uid
            )
            candidates.append(("Anterior", src))
        # Never change articulation or trim the ends in a listening comparison.
        target = shared_level([path for _, path in candidates])
        selection[uid] = (row["display"], target, candidates)
    revision = store.version("listen.py")
    ident = key(
        [
            revision,
            [
                (k, txt, [(label, store.digest(p)) for label, p in candidates])
                for k, (txt, _, candidates) in selection.items()
            ],
        ]
    )
    path = job.home / "audicion" / ident[:12]
    page = path / "index.html"
    order = path / "orden.json"
    if not order.exists():
        atomic(order, {uid: secrets.randbelow(2) for uid in selection})
    swaps = load(order)
    cards = []
    metrics = {}
    for i, (uid, (text, target, candidates)) in enumerate(selection.items()):
        job.checkpoint()
        job.progress(i, len(waves), uid)
        if swaps[uid]:
            candidates.reverse()
        records = []
        play = []
        for letter, (label, src) in zip("AB", candidates):
            source = store.digest(src)
            audio = store.artifact("audicion", ".wav", [revision, source, target])
            if not audio.valid:
                audio.commit(**match_level(src, audio.temp, target))
            name = uid + "-" + letter + ".wav"
            publish(audio.file, path / name)
            records.append(
                dict(
                    version=label,
                    letter=letter,
                    source=source,
                    sha256=audio.receipt["sha256"],
                    lufs=audio.receipt["lufs"],
                    gain=audio.receipt["gain"],
                )
            )
            play.append(f'<label>{letter} <audio preload="none" controls src="{name}"></audio></label>')
        metrics[uid] = records
        reveal = " · ".join(f"{r['letter']} = {r['version']}" for r in records)
        if len(records) == 2:
            reveal += " · " + (
                "WAV idénticos" if records[0]["source"] == records[1]["source"] else "WAV distintos"
            )
        cards.append(
            f"<article><small>{uid} · {target:.2f} LUFS</small><p>{html.escape(text)}</p>"
            + "".join(play)
            + f"<details><summary>Ver procedencia</summary>{reveal}</details></article>"
        )
    atomic(path / "niveles.json", metrics)
    atomic(
        page,
        """<!doctype html><html lang="es"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>Comparar tomas · Alertópolis</title>
    <style>body{margin:4vw auto;max-width:48rem;padding:1rem;background:#081525;color:#f5faff;font:1.15rem/1.5 system-ui}
    small,label{color:#60edf8}article{padding:1.4rem 0;border-top:1px solid #33506a;margin-top:1.5rem}
    audio{max-width:92%;vertical-align:middle}label{display:inline-block;margin:.35rem 1rem .35rem 0}
    summary{color:#ffc467;cursor:pointer;font-size:1rem}details{margin-top:1rem}</style>
    <h1>Escucha de la voz</h1><p>Compara cifras, siglas, pausas, respiraciones y finales de frase. Las tomas
    conservan el ritmo original. Solo se ha ajustado la ganancia.</p>"""
        + "".join(cards)
        + """<script>document.addEventListener('play',e=>{for(const a of document.querySelectorAll('audio'))
    if(a!==e.target)a.pause()},true)</script></html>""",
    )
    print(page)
