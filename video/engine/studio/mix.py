"""Resolve audio dependencies before loading any signal processors."""

from importlib.metadata import version
from cache import HERE, load, atomic, require
from prerequisites import music_source

PROFILES = load(HERE / "library.json")["mixes"]
DEFAULT_ENERGY = 0.4


def audio_revision(store, ff_revision):
    return [
        store.version(
            "mix.py",
            "mix_audio.py",
            "../scripts/master_mix.py",
            "../scripts/balance_voice.py",
            "../scripts/music_kit.py",
        ),
        ff_revision,
        {
            name: version(name)
            for name in ("numpy", "scipy", "pedalboard", "soundfile", "pyloudnorm", "librosa")
        },
    ]


def spoken_cuts(store, segments, audio):
    """Include actual audio in timeline order, also for a second speaker."""
    return [(s["id"], s["from"], s["audioFrames"], store.digest(audio[s["id"]])) for s in segments]


AUTO_GAP = 120  # minimum frames between automatic effects, and from a directed one
AUTO_WINDOW, AUTO_MAX = 1800, 6


def auto_sfx(specs, tl, directed, enabled, bank=None):
    """Admit the montage's automatic effects (absolute frames) and report the dropped ones."""
    if not enabled:
        return [], []
    bank = bank if bank is not None else load(HERE.parent / "sfx/sfx.json")["sounds"]
    found = []
    for score, source in zip(specs["scenes"], tl["scenes"], strict=True):
        windows = [(q["from"], q["answerAt"]) for q in score.get("questions", [])]
        for name, frame, why in score.get("sfx", []):
            require(name in bank, f"Sonido automático desconocido: {name}")
            found.append((source["from"] + frame, name, why, windows, source["from"]))
    kept, dropped = [], []
    for frame, name, why, windows, origin in sorted(found, key=lambda x: x[0]):
        reason = None
        if any(a <= frame - origin <= b for a, b in windows):
            reason = "pregunta"
        elif any(abs(frame - f) < AUTO_GAP for _, f in directed):
            reason = "dirigido"
        elif kept and frame - kept[-1][1] < AUTO_GAP:
            reason = "ritmo"
        elif sum(1 for _, f in kept if frame - f < AUTO_WINDOW) >= AUTO_MAX:
            reason = "ritmo"
        if reason:
            dropped.append(dict(name=name, frame=frame, event=why, reason=reason))
        else:
            kept.append((name, frame))
    return kept, dropped


def montage_scenes(scenes, tl):
    """The timeline scenes the montage scores belong to, matched by id: a stale montage fails instead of
    placing sound effects on another scene's frames."""
    by_id = {s["id"]: s for s in tl["scenes"]}
    missing = [s["id"] for s in scenes if s["id"] not in by_id]
    require(not missing, "El montaje no coincide con la línea de tiempo · " + ", ".join(missing) + ". Vuelve a montar.")
    return [by_id[s["id"]] for s in scenes]


def mix(job, tl, audio):
    store = job.cache
    cfg = job.cfg
    mix = cfg.get("mix", {})
    profile = PROFILES[mix.get("profile", "claro")]
    target = profile["voiceLufs"]
    bed = profile["bedLufs"] + mix.get("musicDb", 0)
    fx = profile["fxGain"] * mix.get("fxGain", 1)
    energy = mix.get("musicEnergy", DEFAULT_ENERGY)
    require(0 <= energy <= 1, "Energía musical fuera de rango")
    require(-31 <= bed <= -21 and 0.1 <= fx <= 1.25, "Nivel fuera de rango")
    track, track_hash = music_source(job)
    rev = audio_revision(store, job.ff_revision)
    total = tl["durationInFrames"]
    cuts = spoken_cuts(store, tl["segments"], audio)
    cues = tl["cues"]
    events = [(fx, cues[m]) for m, fx in cfg.get("sfx", {}).items() if m in cues]
    bank = load(job.engine / "sfx/sfx.json")["sounds"]
    automatic = None
    if cfg.get("designVersion", 1) >= 2 and cfg.get("autoSfx", True):
        # The montage is written by the «montar» phase; no montage means nothing to add.
        montage = job.home / "montaje.json"
        scenes = load(montage)["scenes"] if montage.exists() else []
        automatic = auto_sfx({"scenes": scenes}, {"scenes": montage_scenes(scenes, tl)}, events, True, bank)
        events = events + automatic[0]
    for q in tl["questions"]:
        require(not any(q["count"] <= f < cues[q["revealAt"]] for _, f in events), "Pista sonora prematura")
    sfx_rev = {
        name: [bank[name], store.digest(job.engine / "sfx" / bank[name]["file"])] for name, _ in events
    }
    voice = store.artifact("voz", ".wav", [rev, total, target, cuts])
    effects_item = store.artifact(
        "efectos",
        ".wav",
        [rev, total, fx, events, sfx_rev, [[q["count"], tl["cues"][q["revealAt"]]] for q in tl["questions"]]],
    )
    music = store.artifact(
        "partitura",
        ".wav",
        [rev, total, track_hash, energy, [[q["count"], tl["cues"][q["revealAt"]]] for q in tl["questions"]]],
    )
    if not all(a.valid for a in (music, effects_item, voice)):
        job.reserve(640)
    if not voice.valid:
        from mix_audio import render_voice

        levels = render_voice(job, tl, audio, voice.temp, target)
        voice.commit(levels=levels)
    if not effects_item.valid:
        from mix_audio import effects

        effects_item.build(lambda path: effects(job, tl, path, bank, events, fx))
    if not music.valid:
        from mix_audio import arrange

        score = arrange(job, track, track_hash, tl, music.temp, energy)
        music.commit(score=score)
    bed_item = store.artifact(
        "musica",
        ".wav",
        [rev, store.digest(music.file), store.digest(voice.file), [x[1:3] for x in cuts], bed],
    )
    if not bed_item.valid:
        job.reserve(640)
        from mix_audio import duck

        amount = duck(tl, music.file, voice.file, bed_item.temp, bed)
        bed_item.commit(duckDb=amount)
    stems = dict(Voz=voice.file, Musica=bed_item.file, Efectos=effects_item.file)
    master = store.artifact(
        "mezcla", ".wav", [rev, {name: store.digest(path) for name, path in stems.items()}]
    )
    if not master.valid:
        job.reserve(640)
        from mix_audio import HOP, mix_master

        metrics = mix_master(stems, master.temp, total * HOP)
        master.commit(**metrics)
    stems["Mezcla"] = master.file
    aac = store.artifact("aac", ".m4a", [job.ff_revision, store.digest(master.file), 48000, 256])
    if not aac.valid:
        job.reserve(160)
        from mix_audio import SR, ff

        aac.build(
            lambda path: ff(job, "-i", master.file, "-c:a", "aac", "-b:a", "256k", "-ac", 2, "-ar", SR, path)
        )
    job.cache.install(master.file, job.output / "blender/media/audio/Mezcla.wav")
    atomic(
        job.home / "mezcla.json",
        {
            **master.receipt,
            "levels": voice.receipt["levels"],
            "music": track_hash,
            "energy": energy,
            "score": music.receipt["score"],
            "duckDb": bed_item.receipt["duckDb"],
            **({} if automatic is None else {"autoSfx": {"admitted": automatic[0], "dropped": automatic[1]}}),
        },
    )
    return stems, aac.file
