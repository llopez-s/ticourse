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
        },
    )
    return stems, aac.file
