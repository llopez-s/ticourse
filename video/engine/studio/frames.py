"""Inspect rendered pixels, including the last frame. Bounded memory, independent of duration."""

import subprocess
import sys
from collections import defaultdict
from cache import atomic, require
from keys import sample
from layout import validate
import stillness
from motion import Motion, runs
from resources import child_flags

W, H = 480, 270
SHOT = 18  # version 2: length of an approach to a detail (`shots`); uncovering a model takes less
BRIEF = 15  # version 2: a keyed model change this short is a move, a slide or a fade, never a slow push
PASSING = 4  # frames: a figure of a counter this brief is not read by itself


def moved(item):
    """Version 2: frames where a model strip changes fast, as the montage directs it (a layout move, the doble
    second model's entry or crossfade, a fade back in after a diagram or a question). QA expects large
    changes there; a slow push or a hold is left out, so a jump during one is still an error.
    A strip seen through a window, or in detail, may move for up to SHOT frames; a slow push of it runs at
    constant speed (`linear`), so BRIEF still applies to it."""
    frames = set()
    if item.get("fade"):
        frames.update(range(item["a"], item["a"] + item["fade"] + 1))
    keys = item.get("keys") or []
    for (f0, *p), (f1, *q) in zip(keys, keys[1:]):
        directed = (item.get("window") or item.get("detail")) and f0 not in item.get("linear", ())
        if p != q and f1 - f0 <= (SHOT if directed else BRIEF):
            frames.update(range(f0, f1 + 1))
    window = item.get("window") or []
    for (f0, *p), (f1, *q) in zip(window, window[1:]):
        if p != q and f1 - f0 <= SHOT:
            frames.update(range(max(f0, item["a"]), min(f1, item["b"]) + 1))
    return frames


def counting(item):
    """True for a figure of a counter that is passing by: two frames, or still coming in at its middle frame.
    The one where the count stops is checked like any other label."""
    middle = (item["a"] + item["b"]) // 2
    return item.get("role") == "tally" and (item["b"] - item["a"] <= PASSING or sample(item, middle)[3] < 1)


def schedule(specs, tl):
    text = defaultdict(list)
    cuts = set()
    actions = []
    quizzes = []
    for score, source in zip(specs["scenes"], tl["scenes"], strict=True):
        validate(score, score.get("version", 1))
        base = source["from"]
        require(
            score["id"] == source["id"] and score["duration"] == source["durationInFrames"],
            "Corte incoherente",
        )
        for marker, at in score["markers"].items():
            require(tl["cues"][marker] == base + at, "Desfase de marca · " + marker)
        for beat in score["beats"]:
            if beat.get("mark") and not beat.get("word"):
                require(beat["frame"] == score["markers"][beat["mark"]], "Desfase de rótulo")
        for item in score["items"]:
            a, b = base + item["a"], base + item["b"]
            cuts.update([a, b])
            if item["kind"] == "text" and not counting(item):
                text[(a + b) // 2].append(item)
            # The bars of a chart leave together and cover as much of the picture as a model.
            if (item["kind"] == "model" or item.get("role") == "bar") and score.get("version", 1) >= 2:
                cuts.update(base + f for f in moved(item))
            if item["kind"] == "model" and len(set(item["frames"])) > 1:
                actions.extend(runs(item["frames"], a, item["id"]))
        for q in score["questions"]:
            quizzes.append([base + q[k] for k in ("from", "count", "answerAt", "trapAt")])
    require(len(quizzes) == len(tl["questions"]), "Pregunta sin imagen")
    for (_, count, answer, trap), q in zip(quizzes, tl["questions"], strict=True):
        require((count, answer) == (q["count"], tl["cues"][q["revealAt"]]), "Respuesta fuera de tiempo")
        if q.get("trapAt"):
            require(trap == tl["cues"][q["trapAt"]], "Distractor fuera de tiempo")
    return text, cuts, actions, quizzes


def decoded(job, source):
    import numpy as np

    command = [
        job.tools["ffmpeg"],
        "-nostdin",
        "-hide_banner",
        "-v",
        "error",
        "-xerror",
        "-threads",
        str(min(3, job.threads)),
        "-filter_threads",
        "1",
        "-i",
        str(source),
        "-map",
        "0:v:0",
        "-fps_mode",
        "passthrough",
        "-vf",
        # Direct RGB/gray negotiation can rematrix the picture and shift dark tones.
        # Extract the Rec. 709 Y plane at full range to compare with the editor's RGB stills.
        f"scale={W}:{H}:flags=lanczos:out_range=pc,format=yuv420p,extractplanes=y",
        "-pix_fmt",
        "gray",
        "-f",
        "rawvideo",
        "-",
    ]
    log = job.logs / "lectura.log"
    with (
        log.open("wb") as err,
        subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=err,
            creationflags=child_flags(),
        ) as proc,
    ):
        try:
            while True:
                data = proc.stdout.read(W * H)
                if not data:
                    break
                require(len(data) == W * H, "Imagen incompleta")
                yield np.frombuffer(data, "uint8").reshape(H, W).astype("int16")
        finally:
            proc.stdout.close()
            if sys.exc_info()[0] is not None and proc.poll() is None:
                # Close only our private decoder; no process discovery or system-wide signals.
                proc.terminate()
            proc.wait()
    require(proc.returncode == 0, "Error de lectura de imagen · " + str(log))


def visible(frame, row):
    import numpy as np

    x, y, u, v = row["box"]
    crop = frame[y // 4 : (v + 3) // 4, x // 4 : (u + 3) // 4]
    # Antialiasing and chroma subsampling affect strokes. Use a robust local foreground threshold.
    low, high = np.percentile(crop, [10, 98])
    ink = crop > max(90, low + 0.52 * (high - low))
    cols = np.flatnonzero(ink.any(axis=0))
    rows = np.flatnonzero(ink.any(axis=1))
    require(len(cols) and len(rows) and high - low >= 49, "Sin tinta o contraste · " + row["text"])
    width = int(cols[-1] - cols[0] + 1)
    height = int(rows[-1] - rows[0] + 1)
    require(
        width >= 0.48 * crop.shape[1] and height >= 0.39 * row["size"] / 4,
        "Texto ausente o recortado a 480 px · " + row["text"],
    )
    return dict(width=width, height=height, delta=round(float(high - low), 1))


def stills(inactive, movement, minimum=45):
    # Include terminal holds. Only holds covering an expected action are errors.
    result = []
    start = 0
    for i, held in enumerate([*inactive, False]):
        if not held:
            if i - start >= minimum:
                result.append([int(start), int(i)])
            start = i + 1
    frozen = []  # all of them in one message: each new attempt costs a whole render
    for begin, end, label in movement:
        duration = end - begin
        if duration < 3:
            # A one- or two-pose nudge before a hold (an action cue that waits on its first poses) may change
            # no visible pixel at 480 px; it is not an action the viewer is meant to see.
            continue
        actual = sum(not quiet for quiet in inactive[begin:end])
        if actual < max(1, duration // 4):
            frozen.append(f"{label} · f{begin}")
    require(not frozen, "Acción congelada · " + "; ".join(frozen))
    return result


def review(job, master, tl, specs, proof):
    import numpy as np
    from PIL import Image

    text, cuts, moves, questions = schedule(specs, tl)
    samples = set(proof["samples"])
    total = tl["durationInFrames"]
    frozen = []
    widths = []
    comparisons = {}
    jumps = []
    last = None
    motion = Motion(specs, tl, job.output / "blender/media/planos")
    before = {}
    # Ignore the progress bar. It must not conceal a freeze in the subject.
    for i, gray in enumerate(decoded(job, master)):
        if not i % 60:
            job.progress(i, total, "Lectura a 480 px")
            job.checkpoint()
        body = gray[29:217, 18:-18]
        require(int(body.max()) > 85, "Fotograma negro · " + str(i))
        if last is None:
            frozen.append(False)
        else:
            motion.update(i, gray, last)
            diff = np.abs(last[29:217, 18:-18] - body)
            changed = int((diff > 22).sum())
            frozen.append(changed < 7)
            if changed > body.size * 0.115:
                require(i in cuts, "Corte brusco ajeno al montaje · " + str(i))
                jumps.append(i)
        last = gray
        for row in text.get(i, []):
            widths.append(visible(gray, row))
        for begin, count, answer, trap in questions:
            options = gray[116:210, 24:450]
            if i == count:
                before[count] = options.copy()
            if count < i < answer:
                require(np.mean(np.abs(options - before[count])) < 1.8, "Pista durante el examen · " + str(i))
            if i == answer:
                require(np.mean(np.abs(options - before[count])) > 3.5, "La respuesta no aparece en su marca")
        if i in samples:
            path = job.logs / "reapertura" / f"f{i:05}.png"
            with Image.open(path) as figure:
                require(figure.size == (1920, 1080), "Tamaño distinto al reabrir")
                reference = np.asarray(
                    figure.convert("RGB").resize((W, H), Image.Resampling.LANCZOS), "float32"
                )
                luma = reference @ np.array([0.2126, 0.7152, 0.0722], dtype="float32")
                delta = np.abs(gray - luma)
                err = float(delta.mean())
                pct = float((delta > 30).mean() * 100)
                comparisons[i] = dict(mae=round(err, 3), over30Pct=round(pct, 3))
                require(
                    err < 3.1 and pct < 1.9,
                    f"El montaje difiere del editable · f{i} · error medio {err:.3f}, >30 en {pct:.3f} %",
                )
    require(len(frozen) == total and len(comparisons) == len(samples), "Lectura incompleta del vídeo")
    report = dict(
        frames=total,
        holds=stills(frozen, moves),
        moves=moves,
        motion=motion.check(job, master),
        cuts=jumps,
        questions=questions,
        labels=len(widths),
        minInk480=min(x["height"] for x in widths),
        minContrastDelta=min(x["delta"] for x in widths),
        framesCompared=comparisons,
        # Stillness is a warning, never a failure: stillness.report catches its own errors.
        stillness=stillness.report(
            job.tools["ffmpeg"], master, tl, specs, job.logs / "quietud", job.cfg.get("designVersion", 1)
        ),
    )
    atomic(job.logs / "imagen.json", report)
    return report
