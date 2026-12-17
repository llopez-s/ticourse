"""48 kHz stereo. Render stems independently. Keep the NTP leveller and true-peak limiter."""

import math
import sys
import numpy as np
import soundfile as sf
from scipy import signal
from scipy.ndimage import uniform_filter1d
import pyloudnorm as pyln
from pedalboard import Pedalboard, Compressor
from cache import HERE, Cache, load, atomic, require
from resources import run

sys.path.insert(0, str(HERE.parent / "scripts"))
import balance_voice as bal
import master_mix as bus
import music_kit as mk

SR, HOP = 48000, 1600
BLOCK = SR * 8
METER = pyln.Meter(24000)


def amp(db):
    return 10 ** (db / 20)


def ff(job, *args):
    return run(
        [
            job.tools["ffmpeg"],
            "-nostdin",
            "-hide_banner",
            "-y",
            "-v",
            "error",
            "-threads",
            min(3, job.threads),
            "-filter_threads",
            min(2, job.threads),
            *args,
        ],
        capture=True,
    )


def loudness(path):
    """BS.1770 energies with 100 ms hop. Bounded overlaps reproduce the NTP meter."""
    energies = []
    meter = pyln.Meter(SR)
    with sf.SoundFile(path) as stream:
        require(stream.samplerate == SR, "Frecuencia incorrecta")
        for i in range(0, len(stream), BLOCK):
            pad = min(i, SR)
            stream.seek(i - pad)
            x = stream.read(BLOCK + pad, always_2d=True)
            for f in meter._filters.values():
                for ch in range(x.shape[1]):
                    x[:, ch] = f.apply_filter(x[:, ch])
            x = x[pad:]
            samples = x[: len(x) // 4800 * 4800].reshape(-1, 4800, x.shape[1])
            energies.extend(np.sum(samples**2, axis=(1, 2)) / 4800)
    e = np.convolve(energies, [0.25] * 4, "valid")
    ls = -0.691 + 10 * np.log10(e + 1e-14)
    require(np.any(ls >= -70), "Pista muda")
    gate = -0.691 + 10 * np.log10(e[ls >= -70].mean()) - 10
    return float(-0.691 + 10 * np.log10(e[(ls >= -70) & (ls >= gate)].mean()))


def render_voice(job, tl, audio, dest, target):
    levels = {}
    with sf.SoundFile(dest, "w", samplerate=SR, channels=1, subtype="PCM_24") as out:
        for seg in tl["segments"]:
            uid = seg["id"]
            a, sr = sf.read(audio[uid])
            require(
                sr == 24000 and math.ceil(len(a) / 800) == seg["audioFrames"], "Voz desincronizada · " + uid
            )
            a = signal.sosfilt(signal.butter(2, 65, btype="high", fs=24000, output="sos"), a)
            a = bal.leveller(a)
            a *= amp(target - METER.integrated_loudness(a))
            a = Pedalboard([Compressor(threshold_db=target + 5, ratio=3, attack_ms=4, release_ms=80)])(
                a.astype("float32"), sr
            ).astype("float64")
            a *= amp(float(np.clip(target - METER.integrated_loudness(a), 0, 3)))
            a, env = bal.limit(a, target + 12.6)
            levels[uid] = round(float(METER.integrated_loudness(a)), 3)
            require(abs(levels[uid] - target) <= 2.5, "Nivel anómalo · " + uid)
            out.seek(seg["from"] * HOP)
            out.write(signal.resample_poly(a, 2, 1))
        out.seek(tl["durationInFrames"] * HOP - 1)
        out.write(np.zeros(1))
    return levels


def effects(job, tl, dest, bank, events, gain):
    n = tl["durationInFrames"] * HOP
    sources = {}
    with sf.SoundFile(dest, "w+", samplerate=SR, channels=2, subtype="PCM_24") as out:
        out.seek(n - 1)
        out.write(np.zeros((1, 2)))

        def add(a, frame):
            start = frame * HOP
            count = min(len(a), n - start)
            require(start >= 0 and count > 0, "Efecto fuera de tiempo")
            out.seek(start)
            mixed = out.read(count) + gain * a[:count, None]
            require(np.max(np.abs(mixed)) < 0.98, "Efecto saturado")
            out.seek(start)
            out.write(mixed)

        for name, frame in events:
            if name not in sources:
                sound = bank[name]
                data = ff(
                    job, "-i", job.engine / "sfx" / sound["file"], "-ar", SR, "-ac", 1, "-f", "f32le", "-"
                )
                sources[name] = (
                    np.frombuffer(data, "<f4")
                    * sound["volume"]
                    * amp(-2.2)
                    * (0.73 if name == "block" else 0.96)
                )
            add(sources[name], frame)
        for q in tl["questions"]:
            for k in range(0, (tl["cues"][q["revealAt"]] - q["count"] + 29) // 30):
                s = np.arange(int(SR * 0.17)) / SR
                tone = 2 * np.pi * (610 + 28 * k) * s
                tick = (
                    (np.sin(tone) + 0.39 * np.sin(2.7 * tone) + 0.13 * np.sin(4.25 * tone))
                    * np.minimum(1, s * 1200)
                    * np.exp(-36 * s)
                )
                add(tick * 0.044, q["count"] + k * 30)


def arrange(job, track, track_hash, tl, dest, energy):
    # Reuse analysis across episodes. Decode once, read only the bars needed per block.
    cache = Cache(job.library / "estudio-musica", job.record)
    revision = [track_hash, job.ff_revision, job.cache.digest(HERE.parent / "scripts/music_kit.py")]
    song = cache.artifact("biblioteca", ".wav", revision)
    song.build(lambda path: ff(job, "-i", track, "-ac", 2, "-ar", SR, "-c:a", "pcm_f32le", path))
    from importlib.metadata import version

    analysis = cache.artifact(
        "compases",
        ".json",
        [revision, {name: version(name) for name in ("numpy", "scipy", "librosa", "soundfile")}],
    )
    if not analysis.valid:
        samples = ff(job, "-i", song.file, "-ar", 22050, "-ac", 1, "-f", "f32le", "-")
        blocks = mk.phrases(np.frombuffer(samples, "<f4").copy())
        atomic(analysis.temp, blocks)
        analysis.commit()
    job.cache.absorb(cache)
    blocks = load(analysis.file)
    n = tl["durationInFrames"] * HOP

    def want(a, b):
        hold = sum(
            max(0, min(tl["cues"][q["revealAt"]] / 30, b) - max(q["count"] / 30, a)) for q in tl["questions"]
        )
        return energy + (1 - energy) * min(1, 2 * hold / (b - a)), 0

    plan = mk.arrange(blocks, n / SR, want)
    h = int(mk.XFADE_S * SR / 2)
    ramp = np.sin(np.linspace(0, np.pi / 2, 2 * h))
    with sf.SoundFile(song.file) as src, sf.SoundFile(dest, "w", SR, 2, subtype="FLOAT") as out:
        for pos in range(0, n, BLOCK):
            x = np.zeros((min(BLOCK, n - pos), 2), np.float32)
            for j, (k, t, d) in enumerate(plan):
                origin = int(blocks[k]["start"] * SR)
                pre = min(h, origin) if j else 0
                offset = int(t * SR) - pre
                length = min(len(src) - origin + pre, pre + int(d * SR) + (0 if j + 1 == len(plan) else h))
                a, b = max(0, pos - offset), min(length, pos + len(x) - offset)
                if b <= a:
                    continue
                src.seek(origin - pre + a)
                chunk = src.read(b - a, dtype="float32")
                if j and a < 2 * h:
                    chunk[: 2 * h - a] *= ramp[a:b, None]
                if j + 1 < len(plan) and length > 2 * h and b > length - 2 * h:
                    f = max(a, length - 2 * h)
                    chunk[f - a :] *= ramp[::-1][f - length + 2 * h : b - length + 2 * h, None]
                x[offset + a - pos : offset + b - pos] += chunk
            t = (np.arange(len(x)) + pos) / SR
            x *= np.minimum(np.clip(t, 0, 1), np.clip((n / SR - t) / 3, 0, 1))[:, None]
            out.write(x)
    return plan


def duck(tl, music, voice, dest, target):
    n = tl["durationInFrames"] * HOP
    trim = amp(target - loudness(music))
    sos = signal.butter(2, bus.MUSIC_LOWPASS_HZ, btype="low", fs=SR, output="sos")
    # Calculate control signals at 100 Hz instead of holding two 48 kHz envelopes.
    mask, drop = np.zeros((2, math.ceil(n / 480) + 1), np.float32)
    with sf.SoundFile(music) as bed, sf.SoundFile(voice) as speech:
        for start, end in bus.speech_spans(tl):
            a, b = start * HOP, end * HOP
            bed.seek(a)
            speech.seek(a)
            gap = 10 * math.log10(
                (np.mean(speech.read(b - a) ** 2) + 1e-12) / (np.mean((bed.read(b - a) * trim) ** 2) + 1e-12)
            )
            mask[max(0, a // 480 - 15) : b // 480 + 15] = 1
            window = drop[max(0, a // 480 - 22) : b // 480 + 32]
            np.maximum(window, np.clip(19.0 - gap, 8, 14), out=window)
    mask = uniform_filter1d(mask, 25, mode="constant")
    drop = uniform_filter1d(drop, 40, mode="constant")
    with sf.SoundFile(music) as bed, sf.SoundFile(dest, "w", SR, 2, subtype="PCM_24") as out:
        for pos in range(0, n, BLOCK):
            pad = min(pos, SR // 3)
            count = min(n - pos, BLOCK)
            bed.seek(pos - pad)
            x = bed.read(count + pad + SR // 3)
            low = signal.sosfiltfilt(sos, x, axis=0)[pad : pad + count]
            x = x[pad : pad + count]
            at = (np.arange(count) + pos) / 480
            x += np.interp(at, np.arange(len(mask)), mask)[:, None] * (low - x)
            x *= trim * amp(-np.interp(at, np.arange(len(drop)), drop))[:, None]
            out.write(x)
    return float(drop.max())


def mix_master(stems, dest, n):
    def blocks(pad):
        with (
            sf.SoundFile(stems["Voz"]) as voice,
            sf.SoundFile(stems["Musica"]) as music,
            sf.SoundFile(stems["Efectos"]) as fx,
        ):
            for i in range(0, n, BLOCK):
                left, count = min(pad, i), min(n - i, BLOCK)
                for stream in (voice, music, fx):
                    stream.seek(i - left)
                m = count + left + pad
                yield left, count, voice.read(m, always_2d=True) + music.read(m) + fx.read(m)

    with sf.SoundFile(dest, "w", SR, 2, subtype="FLOAT") as out:
        for _, _, audio in blocks(0):
            out.write(audio)
    gain = -16 - loudness(dest)
    peak, reduction = -100, 0.0
    with sf.SoundFile(dest, "w", SR, 2, subtype="PCM_24") as out:
        for left, count, audio in blocks(SR // 2):
            limited, gr = bus.limit(audio * amp(gain), -2.2)
            result = limited[left : left + count]
            peak = max(peak, float(bus.true_peak_db(result)))
            reduction = max(reduction, -float(gr.min()))
            out.write(result)
    measured = loudness(dest)
    require(abs(measured + 16) <= 0.35 and peak <= -1.65, "Revisar el máster antes del AAC")
    return dict(lufs=measured, peak=peak, gain=gain, maxReduction=reduction)
