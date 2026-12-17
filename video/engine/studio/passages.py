"""Locate short editorial checks on the final 48 kHz sample clock. Store no extra media."""

from cache import require
import math

SR = 48000
HOP = SR // 30


def speech_points(stream, segments):
    """Choose contrasting windows within a take, leaving out pauses instead of selecting silence."""
    import numpy as np
    import pyloudnorm as pyln

    length = min(90, max((row["audioFrames"] for row in segments), default=0))
    if length <= 12:  # Too short for the 400 ms loudness gate.
        return []
    width = length * HOP
    meter = pyln.Meter(SR)
    best = []
    for row in segments:
        first = row["from"]
        last = first + row["audioFrames"] - length
        if last < first:
            continue
        for frame in sorted({*range(first, last + 1, 15), last}):
            stream.seek(frame * HOP)
            samples = stream.read(width, dtype="float32")
            require(len(samples) == width, "Voz incompleta · " + row["id"])
            # Admit at most 24% quiet 50 ms blocks. The RMS gate is only for finding passages.
            blocks = samples[: (width // 2400) * 2400].reshape(-1, 2400)
            if np.mean(np.mean(blocks**2, axis=1) > 1e-5) < 0.76:
                continue
            # The mono stem feeds both sides of the stereo bus.
            level = meter.integrated_loudness(np.column_stack((samples, samples)))
            if math.isfinite(level):
                best.append((level, frame, row["id"]))
    if not best:
        return []
    soft = min(best)
    other = [r for r in best if abs(r[1] - soft[1]) >= length]
    chosen = [("Suave", soft), ("Fuerte", max(other))] if other else [("Voz", soft)]
    return [
        dict(label=label, start=frame, end=frame + length, take=uid, lufs=round(level, 2))
        for label, (level, frame, uid) in chosen
    ]


def passages(tl, voice, known):
    """Return exact frame bounds, including the end of the question and its reveal."""
    import soundfile as sf

    total = tl["durationInFrames"]
    with sf.SoundFile(voice) as stream:
        require(
            stream.channels == 1 and stream.samplerate == SR and len(stream) == total * HOP,
            "La pista de voz no coincide con la duración del montaje",
        )
        points = speech_points(stream, tl["segments"])

    def add(label, a, b):
        start, end = max(0, a), min(total, b)
        require(0 <= start < end <= total, "Pasaje incorrecto · " + label)
        points.append(dict(label=label, start=start, end=end))

    if len(tl["scenes"]) > 1:
        boundary = tl["scenes"][1]["from"]
        add("Transición", boundary - 45, boundary + 75)
    for i, question in enumerate(tl["questions"], 1):
        name = "Pausa" if len(tl["questions"]) == 1 else f"Pausa {i}"
        add(name, question["count"] - 30, tl["cues"][question["revealAt"]] + 50)
    add("Cierre", total - 150, total)
    return dict(
        voice=known["media/audio/Voz.wav"],
        mix=known["media/audio/Mezcla.wav"],
        points=points,
    )
