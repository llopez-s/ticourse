"""Non-destructive voice conform, caption retiming, transcript and effective credits."""

import math
import shutil
from alignment import FPS, boundaries, captions, subtitle_text, timecode, timeline
from cache import atomic, load, require
from resources import run
from voces import voice_id, voice_name


def soften(src, output, regions):
    import numpy as np
    import soundfile as sf

    a, sr = sf.read(src)
    for start, end, db in regions:
        i, j = round(start * sr), round(end * sr)
        require(0 <= i < j <= len(a) and 0.06 < end - start < 1 and 0 < db <= 12, "Atenuación no válida")
        fade = min(round(sr * 0.026), (j - i) // 3)
        shape = np.ones(j - i)
        shape[:fade] = np.sin(np.linspace(0, np.pi / 2, fade)) ** 2
        shape[-fade:] = shape[:fade][::-1]
        a[i:j] *= 10 ** (-db * shape / 20)
    sf.write(output, a, sr, subtype="FLOAT")


def conform(job, waves, asr, messages=()):
    import soundfile as sf

    store = job.cache
    timing, audio = {}, {}
    ff = job.tools["ffmpeg"]
    rev = store.version("conform.py", "alignment.py")
    lines = [*job.takes, *messages]
    for index, row in enumerate(lines):
        job.checkpoint()
        uid = row["id"]
        job.progress(index, len(lines), uid)
        source = waves[uid]
        if row.get("breath"):
            air = store.artifact("aire-" + uid, ".wav", [rev, store.digest(source), row["breath"]])
            source = air.build(lambda dst: soften(waves[uid], dst, row["breath"]))
        seconds = sf.info(source).duration
        text = row["display"]
        # Never speed up a voice. Keep the NTP lower bound, then require a new take if necessary.
        rate = row.get(
            "tempo", max(0.858, min(1.0, seconds / max(len(text.split()) / 2.75, len(text) / 16.25)))
        )
        require(0.858 <= rate <= 1, "Tempo fuera de rango · " + uid)
        tail = min(4, round(row["pauseMs"] * 0.03))
        while True:
            rate = round(rate, 4)
            item = store.artifact(
                "conformado-" + uid, ".wav", [rev, store.digest(source), rate, job.ff_revision]
            )

            def write_wav(dest):
                if rate == 1:
                    shutil.copyfile(source, dest)
                else:
                    run(
                        [
                            ff,
                            "-nostdin",
                            "-y",
                            "-v",
                            "error",
                            "-threads",
                            1,
                            "-filter_threads",
                            1,
                            "-i",
                            source,
                            "-af",
                            f"apad=pad_dur=0.075,atempo={rate}",
                            "-ar",
                            24000,
                            "-c:a",
                            "pcm_f32le",
                            dest,
                        ]
                    )

            wav = item.build(write_wav)
            align = store.artifact(
                "tiempo-" + uid,
                ".json",
                [
                    rev,
                    item.receipt["sha256"],
                    seconds,
                    asr[uid],
                    text,
                    row["spoken"],
                    row.get("scriptedSpoken"),
                    row["tokens"],
                    tail,
                    rate,
                ],
            )
            if not align.valid:
                frames = math.ceil(sf.info(wav).duration * FPS)
                times = boundaries(row, asr[uid]["words"], seconds, frames)
                normal = captions(text, times, tail)
                atomic(align.temp, dict(frames=frames, tempo=rate, words=times, captions=normal))
                align.commit()
            data = load(align.file)
            if data["captions"]:
                break
            require(
                rate > 0.858 and "tempo" not in row,
                "No caben los subtítulos a ritmo natural. Escucha y regenera " + uid,
            )
            rate = max(0.858, rate - 0.015)
        if "captionBreaks" in row:
            data["captions"] = captions(text, data["words"], tail, row["captionBreaks"])
            require(data["captions"], "Saltos incompatibles con la lectura · " + uid)
        timing[uid], audio[uid] = data, wav
    result = timeline(job.scenes, timing)
    atomic(job.home / "timeline.json", result)
    return result, audio


def transcript(title, plan):
    text = [title, "Alertópolis", ""]
    headings = {s["from"] + 12: timecode(s["from"])[:8] + "  " + s["title"] for s in plan["scenes"]}
    questions = {q["from"]: q for q in plan["questions"]}
    from messages import transcript_rows

    for frame, phrase in transcript_rows(plan):
        if frame in headings:
            text += ["", headings[frame], ""]
        text.append(phrase)
        if frame in questions:
            text.extend(
                f"{letter}. {option}"
                for letter, option in zip("ABCD", questions[frame]["options"], strict=True)
            )
    return "\n".join(text) + "\n"


def texts(job, tl):
    cfg = job.cfg
    prefix = cfg["manifest"]["output"]
    effective = {
        **cfg["manifest"],
        "clarity": True,
        "music": cfg["music"],
        "renderer": f"Blender {'EEVEE' if cfg['manifest'].get('renderer') == 'eevee' else 'Cycles'} + VSE",
        "scope": cfg["scope"],
        "sourceHash": cfg["sourceHash"],
        "selected": cfg["ids"],
        "credits": [
            "Maquetas originales en Blender",
            f"Voz sintética {voice_name(job)} · Qwen3-TTS Base 1.7B",
            *(
                ["Mensajes de simulación · " + cfg["adversaryVoice"]["voice"]]
                if cfg.get("adversaryVoice")
                else []
            ),
            cfg["music"],
            cfg["notice"],
        ],
        "locucion": {"modelo": "Qwen3-TTS Base 1.7B · ONNX", "id": voice_id(job), "idioma": "es-ES"},
        "encoding": {"crf": 15, "audioKbps": 256},
    }
    files = {
        prefix + "-captions.vtt": subtitle_text(tl["captions"], True),
        prefix + "-captions.srt": subtitle_text(tl["captions"], False),
        prefix + "-transcript.txt": transcript(cfg["title"], tl),
        "blender/produccion.json": effective,
        "blender/timeline.json": tl,
    }
    for path, data in files.items():
        dest = job.output / path
        if not dest.is_file() or (dest.read_text("utf-8") if isinstance(data, str) else load(dest)) != data:
            atomic(dest, data)
    return job.output / (prefix + "-captions.srt")
