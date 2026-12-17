"""Short Spanish words sometimes absorb a silence assigned by the recognizer."""

# Conservative allowlist: don't move a name, acronym, figure, or stop consonant
# based on a drop in energy. We only have independent evidence of a vowel onset.
CONNECTORS = {"a", "e", "es", "o", "u", "y", "no", "en", "el", "al", "un"}


def annotate(words, samples, sr):
    """Keep the original ASR interval. Refine only a clear interior break in a dry voice."""
    import numpy as np

    if sr != 24000 or len(samples) < 2400:
        return words
    # 10 ms RMS of the low band attenuates fricatives and breath noise.
    frames = samples[: len(samples) // 240 * 240].reshape(-1, 24, 10).mean(axis=-1)
    rms = np.sqrt(np.mean(frames**2, axis=-1))
    reference = np.quantile(rms, 0.95)
    if not np.isfinite(reference) or reference < 0.001:
        return words
    low = rms < reference * 10 ** (-31 / 20)
    boundaries = np.flatnonzero(np.diff(np.r_[False, low, False])).reshape(-1, 2)
    gaps = [(int(a), int(b)) for a, b in boundaries if b - a >= 18]
    result = list(words)
    for i in range(1, len(words) - 1):
        row = words[i]
        word = row["w"].strip("¡!¿?«».,…")
        if word not in CONNECTORS or not 0.34 <= row["b"] - row["a"] <= 0.8:
            continue
        if abs(row["a"] - words[i - 1]["b"]) > 0.021 or row["b"] > words[i + 1]["a"] + 0.021:
            continue
        raw = round(row["a"] * 100)
        end = round(row["b"] * 100)
        candidates = [(a, b) for a, b in gaps if raw - 2 <= a <= raw + 20 and raw + 15 <= b <= end - 4]
        if len(candidates) != 1:
            continue
        a, b = candidates[0]
        if np.count_nonzero(rms[b : b + 4] >= reference * 10 ** (-24 / 20)) < 3:
            continue
        result[i] = dict(row, onset=b / 100, quietMs=(b - a) * 10)
    return result
