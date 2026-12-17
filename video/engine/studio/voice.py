"""Per-take dependencies, explicit model lifetimes and independent Spanish ASR."""

import gc
import importlib.metadata
import os
import time
from pathlib import Path
from cache import Cache, atomic, key, load, require
from resources import MIB


def fingerprint(cache, path):
    """Reuse fingerprints only for unchanged model inputs. Generated media are always rehashed."""
    path = Path(path)
    st = path.stat()
    if st.st_size < MIB:
        return cache.digest(path)
    index = cache.base / "_models" / (key(str(path.resolve())) + ".json")
    stamp = [st.st_size, st.st_dev, st.st_ino, st.st_mtime_ns, st.st_ctime_ns]
    if os.environ.get("STUDIO_REHASH") != "1":
        try:
            row = load(index)
            if row["stamp"] == stamp and len(row["sha"]) == 64 and key([stamp, row["sha"]]) == row["check"]:
                return row["sha"]
        except (ValueError, KeyError, TypeError, OSError):
            pass
    digest = cache.digest(path)
    atomic(index, dict(sha=digest, stamp=stamp, check=key([stamp, digest])))
    return digest


def voice_profile(cfg, machine):
    """Keep one reproducible policy across restarts, including a one-line correction."""
    lanes = max(1, min(machine["logical"] - 2, machine["physical"] - 1))
    threads = min(4, lanes, cfg.get("threads") or 4)
    batch = min(2 if machine["ramMiB"] < 8192 else 6, cfg.get("batch") or 4)
    return threads, batch


def voice_key(row, revision, profile=(4, 4)):
    # Never key a take to *which other lines* currently need rendering.
    return [revision, row["spoken"], row["seed"], "contexto", "Spanish", 0.77, 0.84, 50, 1.05, profile]


def bundles(rows, size):
    ordered = sorted(rows, key=lambda x: -len(x["spoken"]))
    for i in range(0, len(ordered), size):
        yield ordered[i : i + size]


def synthesize(job):
    models = Path(job.tools["models"])
    profile = Path(job.tools["profile"])
    base = models / "base-1.7B/cpu_int8"
    cache = job.cache
    prompt_key = [cache.digest(profile / ("referencia." + ext)) for ext in ("wav", "npy", "txt")]
    prompt_key += [
        fingerprint(cache, base / (name + ".onnx"))
        for name in ("speaker_encoder", "codec_embed", "residual_embed")
    ]
    model_key = [
        fingerprint(cache, base / (name + ".onnx")) for name in ("talker", "text_embed", "code_predictor")
    ]
    revision = [
        cache.version("norte.py"),
        prompt_key,
        model_key,
        cache.digest(base / "config.json"),
        fingerprint(cache, models / "qwen/tokenizer.json"),
        {m: importlib.metadata.version(m) for m in ["onnxruntime", "numpy", "tokenizers"]},
    ]
    decoder_file = models / "qwen/decoder_12hz_fp32.onnx"
    decoder_hash = fingerprint(cache, decoder_file)
    threads, size = voice_profile(job.cfg, job.initial)
    codes, waves, pending = {}, {}, []
    for row in job.takes:
        uid = row["id"]
        a = cache.artifact("codigo-" + uid, ".npy", voice_key(row, revision, (threads, size)))
        codes[uid] = a
        if not a.valid:
            pending.append(row)
    if pending:
        import norte

        gc.collect()
        job.reserve(600 if model_key[1] == norte.TABLE_SHA else 2600, cpus=threads)
        library = Cache(job.library / "estudio-norte", job.record)
        require(
            cache.digest(base / "text_embed.onnx") == model_key[1], "La tabla de texto cambió durante la toma"
        )
        library.digests = cache.digests
        prompts, pad = norte.embeddings(
            library,
            base,
            models,
            profile,
            [r["spoken"] for r in pending],
            threads,
            prompt_key + [revision[0]],
        )
        job.cache.absorb(library)
        job.checkpoint()
        gc.collect()
        # We observed ~3.1 GiB including the process, weights, K/V and scratch
        # tensors. Reserve before loading, even when the acoustic prompt was cached.
        job.reserve(2660 + min(len(pending), size) * 90, cpus=threads)
        start = time.monotonic()
        actor = norte.Actor(base, threads)
        job.record(task="sesion-norte", seconds=time.monotonic() - start, threads=threads, batch=size)
        done = 0
        for group in bundles(pending, size):
            ids = [r["id"] for r in group]
            expected = max(1, max(len(r["spoken"]) for r in group) * 0.82)
            print("  Norte ·", ", ".join(ids), "·", threads, "hilos")

            def report(frame):
                job.emergency_checkpoint()
                job.progress(done + min(0.98, frame / expected) * len(group), len(pending), ", ".join(ids))

            begin = time.monotonic()
            generated = actor.generate(group, prompts, pad, report)
            for uid, data in zip(ids, generated, strict=True):
                item = codes[uid]
                norte.np.save(item.temp, data, allow_pickle=False)
                item.commit(frames=len(data), threads=threads, batch=len(group))
            done += len(group)
            job.record(task="lote", ids=ids, seconds=time.monotonic() - begin)
            job.checkpoint()
        del actor, prompts
        gc.collect()
    for row in job.takes:
        uid = row["id"]
        item = cache.artifact(
            "voz-" + uid,
            ".wav",
            [codes[uid].receipt["sha256"], decoder_hash, revision[0], prompt_key, threads],
        )
        waves[uid] = item
    missing = [k for k, item in waves.items() if not item.valid]
    if missing:
        import soundfile as sf
        import norte

        job.reserve(950, cpus=threads)
        decoder = norte.session(decoder_file, threads)
        ref = norte.np.load(profile / "referencia.npy", allow_pickle=False)
        for i, uid in enumerate(missing):
            job.checkpoint()
            job.progress(i, len(missing), "Decodificar " + uid)
            data = norte.np.load(codes[uid].file, allow_pickle=False)
            raw = norte.decode(decoder, ref, data)
            sf.write(waves[uid].temp, raw, 24000, "PCM_24")
            waves[uid].commit(secondsAudio=len(raw) / 24000)
        del decoder
        gc.collect()
    takes = {
        r["id"]: {
            **r,
            "sha256": waves[r["id"]].receipt["sha256"],
            "seconds": waves[r["id"]].receipt["secondsAudio"],
            "code": codes[r["id"]].key,
            "wav": str(waves[r["id"]].file),
            "modelo": "Qwen3-TTS Base 1.7B",
            "voice": "qwc-norte-plaza",
            "lang": "es-ES",
            "temperature": 0.77,
            "sub": 0.84,
            "topK": 50,
            "repetitionPenalty": 1.05,
            "revision": key(revision),
            "threads": threads,
            "batch": codes[r["id"]].receipt["batch"],
            "batchLimit": size,
            "reference": prompt_key[0],
        }
        for r in job.takes
    }
    atomic(job.logs / "tomas.json", takes)
    return {k: a.file for k, a in waves.items()}


def asr_threads(cfg, machine):
    """Preserve the recognizer settings across resumes and selective timeline edits."""
    return min(4, voice_profile(cfg, machine)[0])


def recognize(job, waves):
    threads = asr_threads(job.cfg, job.initial)
    folder = Path(job.tools["asr"])
    cache = job.cache
    hashes = {p.name: fingerprint(cache, p) for p in sorted(folder.iterdir()) if p.is_file()}
    require("model.bin" in hashes, "Falta el modelo local de Whisper")
    opts = dict(
        language="es",
        beam_size=3,
        best_of=2,
        word_timestamps=True,
        temperature=0.0,
        condition_on_previous_text=False,
        vad_filter=False,
    )
    revision = [
        hashes,
        opts,
        "int8",
        "padding300-720",
        threads,
        importlib.metadata.version("numpy"),
        importlib.metadata.version("scipy"),
        importlib.metadata.version("soundfile"),
        importlib.metadata.version("faster-whisper"),
        importlib.metadata.version("ctranslate2"),
        cache.version("voice.py", "onsets.py"),
    ]
    items = {
        uid: cache.artifact("asr-" + uid, ".json", [cache.digest(path), revision])
        for uid, path in waves.items()
    }
    todo = [uid for uid, item in items.items() if not item.valid]
    if todo:
        job.reserve(1150, cpus=threads)
        start = time.monotonic()
        import soundfile as sf
        import numpy as np
        from scipy.signal import resample_poly
        from faster_whisper import WhisperModel
        from onsets import annotate

        model = WhisperModel(
            str(folder),
            device="cpu",
            compute_type="int8",
            cpu_threads=threads,
            num_workers=1,
            local_files_only=True,
        )
        job.record(task="sesion-whisper", seconds=time.monotonic() - start, threads=threads, takes=len(todo))
        for i, uid in enumerate(todo):
            job.progress(i, len(todo), "Whisper " + uid)
            job.checkpoint()
            samples, sr = sf.read(waves[uid])
            require(samples.ndim == 1 and np.isfinite(samples).all(), "Toma no válida · " + uid)
            audio = np.pad(resample_poly(samples, 16000, sr).astype("float32"), (4800, 11520))
            segments, _ = model.transcribe(audio, **opts)
            words = [
                dict(
                    w=w.word.strip(),
                    a=round(max(0, w.start - 0.30), 3),
                    b=round(min(w.end - 0.30, len(samples) / sr), 3),
                    prob=round(w.probability, 3),
                )
                for s in segments
                for w in s.words
                if w.word.strip()
            ]
            require(words, "Whisper no identificó ninguna palabra en " + uid)
            words = annotate(words, samples, sr)
            atomic(items[uid].temp, dict(words=words, text=" ".join(w["w"] for w in words)))
            items[uid].commit()
        del model
        gc.collect()
    return {uid: load(item.file) for uid, item in items.items()}


def voice_checks(job, waves, asr):
    from alignment import compare

    cache = job.cache
    encoder = Path(job.tools["models"]) / "base-1.7B/cpu_int8/speaker_encoder.onnx"
    reference = Path(job.tools["profile"]) / "referencia.wav"
    threads = min(3, asr_threads(job.cfg, job.initial))
    revision = [
        fingerprint(cache, encoder),
        cache.digest(reference),
        cache.version("norte.py", "voice.py"),
        threads,
        {lib: importlib.metadata.version(lib) for lib in ("numpy", "scipy", "soundfile", "onnxruntime")},
    ]
    items = {
        uid: cache.artifact("timbre-" + uid, ".json", [cache.digest(wav), revision])
        for uid, wav in waves.items()
    }
    pending = [uid for uid, item in items.items() if not item.valid]
    if pending:
        import numpy as np
        import soundfile as sf
        from norte import session, mel
        from scipy.signal import butter, sosfilt

        job.reserve(360, cpus=threads)
        model = session(encoder, threads)

        def vector(x):
            z = model.run(None, {"mel": mel(x)})[0].reshape(-1)
            return z / np.linalg.norm(z)

        ref = vector(sf.read(reference)[0])
        for uid in pending:
            job.checkpoint()
            samples, sr = sf.read(waves[uid])

            def rms(x):
                return np.sqrt(np.mean(x[: len(x) // 480 * 480].reshape(-1, 480) ** 2, axis=1))

            levels = rms(samples)
            energy = rms(sosfilt(butter(3, 3800, fs=sr, btype="high", output="sos"), samples))
            voice = np.flatnonzero(levels > max(0.0015, levels.max() * 0.02))
            breath = (
                (energy > levels * 0.27) & (levels < levels.max() * 0.11) & (levels > levels.max() * 0.006)
            )
            bounds = np.flatnonzero(np.diff(np.r_[False, breath, False])).reshape(-1, 2)
            events = [[round(a * 0.02, 2), round(b * 0.02, 2)] for a, b in bounds if b - a >= 10]
            row = dict(
                cosine=round(float(vector(samples) @ ref), 5),
                pause=round(max(np.diff(voice), default=0) * 0.02, 2),
                rmsDb=round(20 * np.log10(np.linalg.norm(samples) / np.sqrt(len(samples))), 2),
                breaths=events,
                edgeDb=round(20 * np.log10(max(1.0e-7, levels[0], levels[-1])), 2),
            )
            atomic(items[uid].temp, row)
            items[uid].commit()
        del model
        gc.collect()
    metrics = {uid: load(item.file) for uid, item in items.items()}
    import statistics

    center = statistics.median(x["rmsDb"] for x in metrics.values())
    report = {}
    for take in job.takes:
        uid = take["id"]
        row = metrics[uid]
        result = compare(take, asr[uid])
        flags = result["flags"]
        if row["cosine"] < 0.98:
            flags.append("timbre")
        if row["pause"] > 1.2:
            flags.append("pausa")
        if row["breaths"]:
            flags.append("posible aspiración o sibilante")
        if abs(row["rmsDb"] - center) > 5:
            flags.append("nivel")
        if row["edgeDb"] > -30:
            flags.append("borde sonoro")
        report[uid] = {**row, **result}
    atomic(job.home / "diccion.json", report)
    return report
