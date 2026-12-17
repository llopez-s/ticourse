"""Frame-accurate Spanish timing and subtitles. Intervals are always [a,b)."""

import difflib
import math
import unicodedata
from functools import lru_cache
from cache import require

FPS = 30
WEAK = set("el su un la los en de del a al con y que por se una o sin es las te lo para le sus".split())
UNITS = set("% s ms h min kb/s mb gb km mhz khz".split())


def norm(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if c.isascii() and c.isalnum())


def words(text):
    return [norm(t) for t in text.split() if norm(t)]


def compare(take, asr):
    """Report differences, including zero-length words. Recognition is not an approval."""
    got = words(asr["text"])
    candidates = [
        difflib.SequenceMatcher(None, words(take[k]), got, autojunk=False) for k in ("display", "spoken")
    ]
    model = max(candidates, key=lambda x: x.ratio())
    flags = []
    differences = []
    for op, i, j, a, b in model.get_opcodes():
        if op != "equal":
            differences.append(dict(op=op, expected=" ".join(model.a[i:j]), heard=" ".join(got[a:b])))
    notation = []
    if differences and any(c.isdigit() for c in asr["text"]):
        from numerals import expand_digits

        normalized = words(expand_digits(asr["text"]))
        # An alternative spelling is informational only if the entire utterance matches.
        if normalized == words(take["spoken"]):
            notation, differences = differences, []
    if take.get("scriptedSpoken"):
        flags.append("comprobar lectura alternativa con el guion")
    if differences:
        flags.append("cotejar dicción u omisión")
    if any(w["a"] >= w["b"] for w in asr["words"]):
        flags.append("palabra sin duración en ASR")
    if any(w["prob"] < 0.35 for w in asr["words"]):
        flags.append("baja confianza ASR")
    return dict(
        flags=flags,
        score=round(model.ratio(), 4),
        differences=differences,
        numberSpellings=notation,
        adjustedStarts=[
            dict(word=w["w"], raw=w["a"], onset=w["onset"], quietMs=w["quietMs"])
            for w in asr["words"]
            if "onset" in w
        ],
        heard=asr["text"],
    )


def boundaries(take, recognized, seconds, frames):
    tokens = take["display"].split()
    weights = [max(2, len(norm(t))) + (2 if t.endswith((",", ".", "?")) else 0) for t in tokens]
    sums = [0]
    for wt in weights:
        sums.append(sums[-1] + wt)
    require(frames >= len(tokens), "No caben las palabras de " + take["id"])
    anchors = {0: 0, len(tokens): frames}
    refined = {}
    # Try literal display tokens (Whisper can spell out an acronym) and their spoken expansion.
    for field in ("display", "spoken"):
        # spokenStart belongs to the parsed script. A pronunciation edit may
        # insert several spoken tokens and shift later words in the actual wave.
        canonical = take.get("scriptedSpoken", take["spoken"]) if field == "spoken" else take[field]
        source = [norm(t) for t in canonical.split()]
        found = [norm(w["w"]) for w in recognized]
        matcher = difflib.SequenceMatcher(None, source, found, autojunk=False)
        indices = {
            k if field == "display" else token["spokenStart"]: k for k, token in enumerate(take["tokens"])
        }
        for i, j, n in matcher.get_matching_blocks():
            for d in range(n):
                index = indices.get(i + d)
                r = recognized[j + d]
                at = r["a"]
                if not index or index in anchors or not source[i + d] or at < 0.04 or r["b"] - at < 0.032:
                    continue
                if at < seconds - 0.04 and abs(at - seconds * sums[index] / sums[-1]) < 1.4:
                    anchors[index] = round(at * frames / seconds)
                    if "onset" in r and at < r["onset"] < r["b"]:
                        refined[index] = round(r["onset"] * frames / seconds)
    times = [0] * (len(tokens) + 1)
    ordered = sorted(anchors)
    times[-1] = frames
    for i, j in zip(ordered, ordered[1:]):
        for k in range(i, j):
            alpha = (sums[k] - sums[i]) / (sums[j] - sums[i])
            pos = round(anchors[i] + alpha * (anchors[j] - anchors[i]))
            if k:
                times[k] = min(frames - (len(tokens) - k), max(times[k - 1] + 1, pos))
    # Resolve interior silences last. An uncertain *previous* word must not shift
    # because the recognizer attached its trailing pause to a conjunction.
    for index, frame in refined.items():
        if times[index] < frame < times[index + 1]:
            times[index] = frame
    return times


def pair(a, b):
    return any(c.isdigit() for c in a) and b.lower().rstrip(".,") in UNITS


def lines(tokens):
    flat = " ".join(tokens)
    if len(flat) <= 42:
        return flat
    choices = []
    for i in range(1, len(tokens)):
        a, b = " ".join(tokens[:i]), " ".join(tokens[i:])
        if max(len(a), len(b)) > 42 or pair(tokens[i - 1], tokens[i]):
            continue
        cost = abs(len(a) - len(b)) * 0.46 + (10 if norm(tokens[i - 1]) in WEAK else 0)
        if a.endswith((".", ",", "?")):
            cost -= 6
        choices.append((cost, a + "\n" + b))
    return min(choices)[1] if choices else None


def captions(text, times, tail=0, override=None):
    """Find a feasible path through word boundaries with at most four frames of slack."""
    tokens = text.split()
    require(
        len(times) == len(tokens) + 1 and all(a < b for a, b in zip(times, times[1:])), "Palabras sin tiempo"
    )
    fixed = {}
    if override is not None:
        require(
            isinstance(override, list)
            and all(isinstance(s, str) and s.strip() for s in override)
            and " ".join(" ".join(override).split()) == text,
            "La corrección cambia el guion",
        )
        start = 0
        for line in override:
            require(
                len(line.splitlines()) <= 2
                and max(map(len, line.splitlines())) <= 42
                and all(t.strip() == t and t for t in line.split("\n")),
                "Salto de línea inválido",
            )
            fixed[start] = line
            start += len(line.split())

    @lru_cache(None)
    def wrap(i, j):
        if fixed:
            return fixed[i] if i in fixed and j == i + len(fixed[i].split()) else None
        return lines(tokens[i:j])

    @lru_cache(None)
    def solve(i, a):
        if i == len(tokens):
            return 0.0, []
        best, path = math.inf, None
        for j in range(i + 1, len(tokens) + 1):
            if times[j] - a > 190 or len(" ".join(tokens[i:j])) > 85:
                break
            if j < len(tokens) and pair(tokens[j - 1], tokens[j]):
                continue
            block = wrap(i, j)
            if not block:
                continue
            floor = max(42, math.ceil(len(block) * FPS / 17))
            lo = max(a + floor, times[j] - (4 if j < len(tokens) else 0))
            hi = min(a + 186, times[j] + (4 if j < len(tokens) else min(4, tail)))
            if lo > hi:
                continue
            cost = 2.4 + (8 if norm(tokens[j - 1]) in WEAK else 0)
            if tokens[j - 1].endswith(("?", ".")):
                cost -= 2.0
            elif tokens[j - 1].endswith(","):
                cost -= 1.1
            cost += sum(1.7 for t in tokens[i : j - 1] if t.endswith((".", "?")))
            for b in range(lo, hi + 1):
                rest, following = solve(j, b)
                penalty = 0.16 * abs(b - times[j]) + 0.19 * ((b - a) / FPS - 3.45) ** 2
                if cost + penalty + rest < best:
                    best, path = cost + penalty + rest, [dict(a=a, b=b, text=block), *following]
        return best, path

    return solve(0, 0)[1]


def timecode(frame, sep="."):
    s, ms = divmod(round(frame * 1000 / FPS), 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02}:{m:02}:{s:02}{sep}{ms:03}"


def subtitle_text(blocks, vtt):
    result = ["WEBVTT", ""] if vtt else []
    sep = "." if vtt else ","
    for i, c in enumerate(blocks, 1):
        if not vtt:
            result.append(str(i))
        result.extend([timecode(c["a"], sep) + " --> " + timecode(c["b"], sep), c["text"], ""])
    return "\n".join(result) + "\n"


def timeline(scenes, timing):
    plan = dict(fps=FPS, scenes=[], segments=[], cues={}, questions=[], think=[], draft=False, captions=[])
    head = 0
    for scene in scenes:
        start = head
        head += 12
        for row in scene["takes"]:
            uid = row["id"]
            t = timing[uid]
            if row.get("intercept"):
                card = row["intercept"]
                message = {**card, "id": uid, "from": head}
                hold = round(card["holdMs"] * 0.03)
                key = uid + "-intercept"
                if key in timing:
                    sound = timing[key]
                    # See src/overlay/intercept-timing.json and scripts/lib/sfx.mjs.
                    start_voice = head + 4
                    hold = max(hold, 4 + sound["frames"] + 10)
                    message["voice"] = {
                        "id": key,
                        "from": start_voice,
                        "text": " ".join(card["text"].split()),
                        "audioFrames": sound["frames"],
                        "wordFrames": [start_voice + f for f in sound["words"]],
                        "durationInFrames": sound["frames"],
                        "tempo": sound["tempo"],
                    }
                    for cap in sound["captions"]:
                        plan["captions"].append(
                            dict(a=start_voice + cap["a"], b=start_voice + cap["b"], text=cap["text"])
                        )
                message["durationInFrames"] = hold
                plan.setdefault("intercepts", []).append(message)
                head += hold
            times = [head + i for i in t["words"]]
            pause = round(row["pauseMs"] * 0.03)
            for cue in row["cues"]:
                require(cue["id"] not in plan["cues"], "Marca duplicada")
                plan["cues"][cue["id"]] = times[cue["displayIndex"]]
            q = row.get("question")
            if q:
                require(not row.get("think") and not row.get("intercept"), "Pausa duplicada en pregunta")
                count = head + t["frames"] + pause
                plan["questions"].append({**q, "from": head, "count": count})
                pause += round(q.get("countdownMs", 5000) * 0.03)
            if row.get("think"):
                hold = round(row["think"]["holdMs"] * 0.03)
                plan["think"].append({**row["think"], "from": head + t["frames"], "durationInFrames": hold})
                pause += hold
            plan["segments"].append(
                {
                    "id": uid,
                    "from": head,
                    "text": row["display"],
                    "audioFrames": t["frames"],
                    "wordFrames": times,
                    "tempo": t["tempo"],
                    "durationInFrames": t["frames"] + pause,
                }
            )
            for cap in t["captions"]:
                plan["captions"].append(dict(a=head + cap["a"], b=head + cap["b"], text=cap["text"]))
            head += t["frames"] + pause
        head += 12
        plan["scenes"].append(
            {
                "id": scene["id"],
                "from": start,
                "end": head,
                "title": scene["title"],
                "chapter": scene.get("chapter") or scene["title"],
                "durationInFrames": head - start,
            }
        )
    plan["durationInFrames"] = head
    for q in plan["questions"]:
        require(
            plan["cues"][q["revealAt"]] - q["count"] == round(q.get("countdownMs", 5000) * 0.03) >= 150,
            "La solución debe empezar al terminar la cuenta atrás",
        )
        require(
            not any(c["a"] < plan["cues"][q["revealAt"]] and c["b"] > q["count"] for c in plan["captions"]),
            "Subtítulo durante la cuenta atrás",
        )
    return plan
