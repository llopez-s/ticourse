"""One intonation example per take. The voice's identity always comes from the original reference.

Kept apart from norte.py and voice.py on purpose: their fingerprints are part of the keys of every
delivered take, recognition and timbre check, so a single changed byte there would invalidate them all.
"""

import gc
import importlib.metadata
import time
from pathlib import Path
import voice
from cache import HERE, Cache, atomic, key, load, require
from voces import NORTE, voice_id, voice_name

EMOTIONS = load(HERE / "emociones.json")
NEUTRAL = "neutra"


def emotion(row):
    """None for a take read with the original reference, declared or not."""
    name = row.get("emocion")
    if name is None or name == NEUTRAL:
        return None
    require(
        isinstance(name, str) and name in EMOTIONS,
        f"Emoción desconocida · {row['id']} · {name}. Usa {', '.join([NEUTRAL, *EMOTIONS])}",
    )
    return name


class Context:
    """Stands in for the profile folder: the original WAV (identity) with the codes and text of an emotion."""

    def __init__(self, profile, name=None):
        self.profile = Path(profile)
        self.example = self.profile / "emociones" / name if name else self.profile

    def __truediv__(self, file):
        return (self.profile if file == "referencia.wav" else self.example) / file


def check_example(profile, name, uid):
    """Validate the three files without loading a model. The emotion's WAV is only for listening."""
    import numpy as np
    import soundfile as sf

    folder = Path(profile) / "emociones" / name
    here = f" · {name} · {uid} · "
    wav, npy, txt = (folder / ("referencia." + ext) for ext in ("wav", "npy", "txt"))
    for file in (wav, npy, txt):
        require(file.is_file() and file.stat().st_size, "Falta la referencia de la emoción" + here + str(file))
    try:
        with npy.open("rb") as src:
            codes = np.lib.format.read_array(src, allow_pickle=False)
    except (ValueError, OSError, EOFError) as e:
        raise ValueError("No se pueden leer los códigos de la emoción" + here + str(npy)) from e
    require(
        codes.ndim == 2
        and codes.shape[1] == 16
        and len(codes) >= 24
        and codes.dtype == np.int64
        and codes.min() >= 0
        and codes.max() < 2048,
        "Códigos de la emoción incorrectos" + here + "se esperan [24 o más tramas, 16], int64, de 0 a 2047",
    )
    try:
        info = sf.info(wav)
    except RuntimeError as e:
        raise ValueError("No se puede leer el WAV de la emoción" + here + str(wav)) from e
    require(
        info.samplerate == 24000 and info.channels == 1,
        "La referencia de la emoción debe ser mono a 24 kHz"
        + here
        + f"tiene {info.channels} canales a {info.samplerate} Hz",
    )
    try:
        text = txt.read_text("utf-8-sig").strip()
    except UnicodeDecodeError as e:
        raise ValueError("La transcripción de la emoción debe estar en UTF-8" + here + str(txt)) from e
    require(text, "La transcripción de la emoción está vacía" + here + str(txt))


def check_examples(job):
    """Fail before the first model if any take asks for a missing or malformed example."""
    first = {}
    for row in job.takes:
        name = emotion(row)
        if name:
            first.setdefault(name, row["id"])
    for name, uid in first.items():
        check_example(job.tools["profile"], name, uid)


def groups(rows, size):
    """Same batches as voice.py. Norte finds each prompt by its text, so the same sentence
    with two emotions cannot share a batch."""
    for rest in voice.bundles(rows, size):
        while rest:
            seen, now, later = {}, [], []
            for row in rest:
                name = emotion(row)
                (now if seen.setdefault(row["spoken"], name) == name else later).append(row)
            yield now
            rest = later


def synthesize(job):
    """voice.synthesize, untouched, for Norte without emotions: it signs every take as Norte.

    With emotions, neutral takes keep the keys they would have in voice.synthesize, and takes of any
    emotion share one actor and its batches. An emotional key depends on the content of its example,
    not on the emotion's name nor on this file.
    """
    if voice_id(job) == NORTE and not any(emotion(row) for row in job.takes):
        return voice.synthesize(job)
    check_examples(job)
    models = Path(job.tools["models"])
    base = models / "base-1.7B/cpu_int8"
    cache = job.cache

    def prints(*names):
        return [voice.fingerprint(cache, base / (name + ".onnx")) for name in names]

    prompt_models = prints("speaker_encoder", "codec_embed", "residual_embed")
    model_key = prints("talker", "text_embed", "code_predictor")
    code = cache.version("norte.py")
    common = [
        model_key,
        cache.digest(base / "config.json"),
        voice.fingerprint(cache, models / "qwen/tokenizer.json"),
        {m: importlib.metadata.version(m) for m in ["onnxruntime", "numpy", "tokenizers"]},
    ]
    contexts, prompt_keys, revisions = {}, {}, {}
    for name in dict.fromkeys(emotion(row) for row in job.takes):
        context = contexts[name] = Context(job.tools["profile"], name)
        prompt_keys[name] = [cache.digest(context / ("referencia." + ext)) for ext in ("wav", "npy", "txt")]
        prompt_keys[name] += prompt_models
        revisions[name] = [code, prompt_keys[name], *common]
    decoder_file = models / "qwen/decoder_12hz_fp32.onnx"
    decoder_hash = voice.fingerprint(cache, decoder_file)
    threads, size = voice.voice_profile(job.cfg, job.initial)
    codes, waves = {}, {}
    for row in job.takes:
        signature = voice.voice_key(row, revisions[emotion(row)], (threads, size))
        codes[row["id"]] = cache.artifact("codigo-" + row["id"], ".npy", signature)
    pending = [row for row in job.takes if not codes[row["id"]].valid]
    if pending:
        signatures = {name: prompt + [code] for name, prompt in prompt_keys.items()}
        generate(job, base, models, pending, codes, contexts, signatures, model_key[1], threads, size)
    for row in job.takes:
        uid = row["id"]
        waves[uid] = cache.artifact(
            "voz-" + uid,
            ".wav",
            [codes[uid].receipt["sha256"], decoder_hash, code, prompt_keys[emotion(row)], threads],
        )
    missing = [row for row in job.takes if not waves[row["id"]].valid]
    if missing:
        decode(job, decoder_file, missing, codes, waves, contexts, threads)
    takes = {}
    for row in job.takes:
        uid, name = row["id"], emotion(row)
        takes[uid] = {
            **row,
            "sha256": waves[uid].receipt["sha256"],
            "seconds": waves[uid].receipt["secondsAudio"],
            "code": codes[uid].key,
            "wav": str(waves[uid].file),
            "modelo": "Qwen3-TTS Base 1.7B",
            "voice": voice_id(job),
            "lang": "es-ES",
            "temperature": 0.77,
            "sub": 0.84,
            "topK": 50,
            "repetitionPenalty": 1.05,
            "revision": key(revisions[name]),
            "threads": threads,
            "batch": codes[uid].receipt["batch"],
            "batchLimit": size,
            "reference": prompt_keys[name][0],
        }
        if name:
            takes[uid]["ejemplo"] = dict(codigos=prompt_keys[name][1], texto=prompt_keys[name][2])
    atomic(job.logs / "tomas.json", takes)
    return {uid: item.file for uid, item in waves.items()}


def generate(job, base, models, pending, codes, contexts, signatures, table, threads, size):
    import norte

    cache = job.cache
    gc.collect()
    job.reserve(600 if table == norte.TABLE_SHA else 2600, cpus=threads)
    library = Cache(job.library / "estudio-norte", job.record)
    require(cache.digest(base / "text_embed.onnx") == table, "La tabla de texto cambió durante la toma")
    library.digests = cache.digests
    prompts = {}
    for name in dict.fromkeys(emotion(row) for row in pending):
        texts = [row["spoken"] for row in pending if emotion(row) == name]
        # `pad` is the projection of one fixed token, the same for every example.
        prompts[name], pad = norte.embeddings(
            library, base, models, contexts[name], texts, threads, signatures[name]
        )
        job.checkpoint()
        gc.collect()
    cache.absorb(library)
    # The budget measured in voice.py. Prompts only differ in the length of their example.
    job.reserve(2660 + min(len(pending), size) * 90, cpus=threads)
    start = time.monotonic()
    actor = norte.Actor(base, threads)
    job.record(task="sesion-norte", seconds=time.monotonic() - start, threads=threads, batch=size)
    done = 0
    for group in groups(pending, size):
        ids = [row["id"] for row in group]
        moods = [emotion(row) or NEUTRAL for row in group]
        expected = max(1, max(len(row["spoken"]) for row in group) * 0.82)
        print(f"  {voice_name(job)} ·", ", ".join(f"{a} ({b})" for a, b in zip(ids, moods)), "·", threads, "hilos")

        def report(frame):
            job.emergency_checkpoint()
            job.progress(done + min(0.98, frame / expected) * len(group), len(pending), ", ".join(ids))

        begin = time.monotonic()
        inputs = {row["spoken"]: prompts[emotion(row)][row["spoken"]] for row in group}
        for uid, data in zip(ids, actor.generate(group, inputs, pad, report), strict=True):
            item = codes[uid]
            norte.np.save(item.temp, data, allow_pickle=False)
            item.commit(frames=len(data), threads=threads, batch=len(group))
        done += len(group)
        job.record(task="lote", ids=ids, emociones=moods, seconds=time.monotonic() - begin)
        job.checkpoint()
    del actor, prompts
    gc.collect()


def decode(job, decoder_file, missing, codes, waves, contexts, threads):
    import soundfile as sf
    import norte

    job.reserve(950, cpus=threads)
    decoder = norte.session(decoder_file, threads)
    for i, row in enumerate(missing):
        uid = row["id"]
        job.checkpoint()
        job.progress(i, len(missing), "Decodificar " + uid)
        # The decoder warms up with the end of the example that this take continues.
        ref = norte.np.load(contexts[emotion(row)] / "referencia.npy", allow_pickle=False)
        raw = norte.decode(decoder, ref, norte.np.load(codes[uid].file, allow_pickle=False))
        sf.write(waves[uid].temp, raw, 24000, "PCM_24")
        waves[uid].commit(secondsAudio=len(raw) / 24000)
    del decoder
    gc.collect()
