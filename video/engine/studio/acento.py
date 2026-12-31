"""Castilian check for Norte: does «c/z» sound like the interdental of Spain or like an «s» (seseo)?

Qwen only receives «Spanish». The variety comes from the example and can still drift with the seed, while
Whisper writes «vecina» either way. Every strong hiss is matched in order with the letter that should
produce it. What is not clear is named as doubtful, so that someone listens to that second and not to the
whole take. Melody and vocabulary still need a listener.
Kept apart from voice.py, whose fingerprint keys every delivered recognition.
"""

import re
from pathlib import Path
from alignment import norm
from cache import atomic, require, sha

HOP = 0.005
MIN_EVENT = 0.035
REACH = 0.11  # s, farthest that a hiss can be from the centre expected for its letter
STRONG = -15.5  # dB over the loud vowels. Norte: «s» about -10, Castilian «c/z» about -21
EDGE = -18  # a «c/z» between EDGE and STRONG is doubtful if its hiss is also as sharp as an «s»
SHARP = 4100  # Hz, centre of the hiss. Norte: «s» 4700-6000, Castilian «c/z» 3200-4000
SOFT = (-27, -20)  # dB of the unvoiced breath of a Castilian «c/z»; a stop closure is lower
MUTE = -15  # dB of the low voice below which a moment is unvoiced
WEAK = -24  # a final «s» below this is lost or aspirated
VOICED = tuple("bdglmnrvyzñ")  # before these sounds a Spanish «s» softens by itself


def hisses(word):
    """Fricatives of a Spanish word as (kind, position 0..1, letter index). «z» = c/z, «s» = any other hiss."""
    w = word.lower().strip("¡!¿?«»\"'().,:;…")
    found = []
    for m in re.finditer(r"z|c(?=[eiéí])|ch|s|x", w):
        kind = "z" if m[0] in ("z", "c") else "s"
        found.append((kind, (m.start() + len(m[0]) / 2) / len(w), m.start()))
    return found


def expected(words, spoken):
    """Letters come from the script and times from the recognizer; only words that both share count."""
    known = {norm(t) for t in spoken.split()}
    rows = []
    for i, w in enumerate(words):
        judged = norm(w["w"]) in known and w["b"] - w["a"] > 0.08
        for kind, at, index in hisses(w["w"]):
            rows.append(
                dict(kind=kind, t=w["a"] + at * (w["b"] - w["a"]), word=w["w"], i=i, index=index, judged=judged)
            )
    # «las cinco», «ascenso»: one continuous hiss cannot be split between two letters.
    for a, b in zip(rows, rows[1:]):
        near = b["t"] - a["t"] < 0.075
        if near and {a["kind"], b["kind"]} == {"s", "z"}:
            (a if a["kind"] == "z" else b)["judged"] = False
    return rows


def spectrum(samples, sr):
    """Time, dB of the hiss and of the low voice over the loud vowels of the take, and centre of the hiss in Hz."""
    import numpy as np
    from scipy.signal import stft

    hop = round(sr * HOP)
    f, t, z = stft(samples, sr, nperseg=hop * 4, noverlap=hop * 3, boundary=None, padded=False)
    p = np.abs(z) ** 2
    high = 10 * np.log10(p[(f >= 3500) & (f < 9500)].sum(0) + 1e-12)
    low = 10 * np.log10(p[(f >= 150) & (f < 3000)].sum(0) + 1e-12)
    band = (f > 2500) & (f < 11000)
    centre = (f[band, None] * p[band]).sum(0) / (p[band].sum(0) + 1e-20)
    voice = 10 * np.log10(p[(f >= 100) & (f < 900)].sum(0) + 1e-12)
    loud = np.quantile(low, 0.9)
    return t, high - loud, centre, voice - loud


def events(shape, floor=STRONG):
    """Sustained hisses above the floor: (centre in s, dB, centre in Hz)."""
    import numpy as np

    t, level, centre, _ = shape
    edges = np.flatnonzero(np.diff(np.r_[False, level > floor, False])).reshape(-1, 2)
    return [
        (float(t[a:b].mean()), float(np.median(level[a:b])), float(np.median(centre[a:b])))
        for a, b in edges
        if (b - a) * HOP >= MIN_EVENT
    ]


def match(rows, heard):
    """Cheapest ordered assignment. A Castilian «c/z» needs no strong hiss; an «s» usually has one."""
    n, m = len(rows), len(heard)
    cost = [[(0.0, None)] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if not i and not j:
                continue
            options = []
            if i:
                skip = 0.9 if rows[i - 1]["kind"] == "s" else 0.0
                options.append((cost[i - 1][j][0] + skip, "letter"))
            if j:
                options.append((cost[i][j - 1][0] + 2.2, "event"))
            if i and j:
                gap = abs(rows[i - 1]["t"] - heard[j - 1][0])
                if gap <= REACH:
                    extra = 0.7 if rows[i - 1]["kind"] == "z" else 0.0
                    options.append((cost[i - 1][j - 1][0] + gap / 0.07 + extra, "pair"))
            cost[i][j] = min(options)
    pairs, i, j = {}, n, m
    while i or j:
        step = cost[i][j][1]
        if step == "pair":
            pairs[i - 1] = j - 1
        i -= step != "event"
        j -= step != "letter"
    return pairs


def breaths(shape):
    """Centres of the soft unvoiced breaths, which is how a Castilian «c/z» sounds."""
    import numpy as np

    t, level, _, voice = shape
    soft = (voice < MUTE) & (level < STRONG)
    edges = np.flatnonzero(np.diff(np.r_[False, soft, False])).reshape(-1, 2)
    return [
        float(t[a:b].mean())
        for a, b in edges
        if (b - a) * HOP >= 0.045 and SOFT[0] <= float(np.median(level[a:b])) <= SOFT[1]
    ]


def own_breath(row, word, at, soft):
    """The recognizer often starts a word early: the accused hiss is then the «s» of the word before.

    The «c» follows later, soft and unvoiced. Words with other soft fricatives («f», «j», «ge») prove nothing.
    """
    if re.search(r"[fj]|g[eiéí]", word.lower()):
        return False
    return any(at + 0.06 <= b <= row["t"] + 0.16 for b in soft)


def closest(rows, at):
    """Letter nearest to a hiss, or None if there is none within reach."""
    gap, k = min((abs(r["t"] - at), k) for k, r in enumerate(rows))
    return k if gap <= REACH else None


def doubtful(rows, pairs, heard, faint, soft=()):
    """«c/z» not proven wrong: its hiss went to a farther «s», or is almost as strong and sharp as one."""
    owner = {j: i for i, j in pairs.items()}
    found = []
    for k, r in enumerate(rows):
        if r["kind"] != "z" or not r["judged"] or k in pairs:
            continue
        near = [(abs(e[0] - r["t"]), j, e) for j, e in enumerate(heard) if abs(e[0] - r["t"]) <= REACH]
        taken = [e for gap, j, e in near if j in owner and gap < abs(rows[owner[j]]["t"] - e[0])]
        edge = [e for e in faint if e[2] >= SHARP and closest(rows, e[0]) == k]
        if taken or edge:
            at, db, _ = (taken or edge)[0]
            if own_breath(r, r["word"], at, soft):
                continue
            found.append(dict(word=r["word"], at=round(at, 2), db=round(db, 1)))
    return found


def lost(rows, words, shape):
    """Final «s» that is hardly heard. Before a voiced sound it softens by itself, so it does not count."""
    t, level, *_ = shape
    found = []
    for k, r in enumerate(rows):
        word = norm(r["word"])
        after = norm(words[r["i"] + 1]["w"]) if r["i"] + 1 < len(words) else ""
        if r["kind"] != "s" or not word.endswith("s") or after.startswith((*VOICED, "s")):
            continue
        if k + 1 < len(rows) and rows[k + 1]["i"] == r["i"]:
            continue
        near = level[abs(t - r["t"]) <= REACH]
        if len(near) and near.max() < WEAK:
            found.append(dict(word=r["word"], at=round(r["t"], 2), db=round(float(near.max()), 1)))
    return found


def seseo(samples, sr, words, spoken):
    rows = expected(words, spoken)
    shape = spectrum(samples, sr)
    heard = events(shape)
    pairs = match(rows, heard)
    judged = [k for k, r in enumerate(rows) if r["kind"] == "z" and r["judged"]]
    soft = breaths(shape)
    wrong = [
        dict(word=rows[k]["word"], at=round(heard[pairs[k]][0], 2), db=round(heard[pairs[k]][1], 1))
        for k in judged
        if k in pairs and not own_breath(rows[k], rows[k]["word"], heard[pairs[k]][0], soft)
    ]
    return dict(
        letters=sum(kind == "z" for w in spoken.split() for kind, *_ in hisses(w)),
        judged=len(judged),
        seseo=wrong,
        doubtful=doubtful(rows, pairs, heard, events(shape, EDGE), soft),
        weak=lost(rows, words, shape),
    )


FLAG = "acento: ce o zeta como ese"
# Reviewing a delivered video or listening to takes only informs. What spends hours of image stops.
COSTLY = {"previa", "render", "exportar", "editable", "producir"}


def describe(found, what="seseo"):
    return ", ".join(f"«{x['word'].strip('.,?!¿¡')}» ({x['at']:.1f} s)" for x in found[what])


def check_example_accents(job):
    """An example teaches its accent to every take that copies it: reject it before spending time on speech."""
    import soundfile as sf
    import voice
    from emociones import emotion

    names = sorted({emotion(row) for row in job.takes} - {None})
    if not names:
        return
    folders = {"ejemplo-" + n: Path(job.tools["profile"]) / "emociones" / n for n in names}
    asr = voice.recognize(job, {uid: folder / "referencia.wav" for uid, folder in folders.items()})
    for name, (uid, folder) in zip(names, folders.items(), strict=True):
        samples, sr = sf.read(folder / "referencia.wav")
        found = seseo(samples, sr, asr[uid]["words"], (folder / "referencia.txt").read_text("utf-8-sig"))
        require(
            not found["seseo"],
            f"El ejemplo de {name} no suena a español de España · {describe(found)}. Cambia la muestra",
        )


def check_accent(job, waves, asr, report):
    """Write acento.json, flag diccion.json and stop before the image if a take has seseo."""
    import soundfile as sf
    from dudas import approved

    result, wrong = {}, []
    for row in job.takes:
        uid = row["id"]
        samples, sr = sf.read(waves[uid])
        found = result[uid] = seseo(samples, sr, asr[uid]["words"], row["spoken"])
        if found["seseo"]:
            report[uid]["flags"].append(FLAG)
            if row.get("acento") != "escuchado" and not approved(job, uid, sha(waves[uid])):
                wrong.append(f"{uid} · {describe(found)}")
    atomic(job.home / "acento.json", result)
    if any(found["seseo"] for found in result.values()):
        atomic(job.home / "diccion.json", report)
    missed = [uid for uid, found in result.items() if found["letters"] and not found["judged"]]
    without = [uid for uid, found in result.items() if not found["letters"]]
    if missed:
        print("  Acento sin medir, hay que escucharlas ·", ", ".join(missed))
    if without:
        print("  Sin ce ni zeta, escucha la melodía y las eses ·", ", ".join(without))
    for what, title in (("doubtful", "ce o zeta dudosa"), ("weak", "ese final floja")):
        for uid, found in result.items():
            if found[what]:
                print(f"  Escucha · {uid} · {title} · {describe(found, what)}")
    for line in wrong:
        print("  Acento ·", line)
    require(
        not wrong or job.phase not in COSTLY,
        "Hay tomas que no suenan a español de España\n"
        + "\n".join(wrong)
        + "\nCambia su semilla o su emoción. Si alguien la ha escuchado y está bien, guarda su «vale» con «dudas --respuestas»",
    )
    return result
