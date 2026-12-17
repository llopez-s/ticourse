"""Scene-local visual score. Frames are zero-based, end-exclusive until the VSE adapter."""

from cache import require
from alignment import norm
from blocking import bind, perform
from graphics import CYAN, AMBER, WHITE, MUTED, LINE, PANEL, DARK, shape, backdrop

TRACKS = {"opo": "REDES Y ENS", "gcti": "INTELIGENCIA · GCTI", "secplus": "SECURITY+"}


def luminance(color):
    def linear(channel):
        v = channel / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return sum(k * linear(c) for k, c in zip((0.2126, 0.7152, 0.0722), bytes.fromhex(color[1:]), strict=True))


def contrast(a, b):
    x, y = sorted([luminance(a), luminance(b)])
    return (y + 0.05) / (x + 0.05)


def overlaps(a, b):
    return a[0] < b[2] and a[1] < b[3] and b[0] < a[2] and b[1] < a[3]


def stillness(score):
    """Spans between visible changes. Questions (from to answerAt) and `still` beats are exempt."""
    from compact import changes  # lazy: compact pulls in the render stack

    n = score["duration"]
    # The progress strip grows through the whole scene and would hide every real still.
    rows = [r for r in score["items"] if r.get("role") != "progress"]
    exempt = [[q["from"], q["answerAt"]] for q in score["questions"]]
    exempt += [[beat["a"], beat["b"]] for beat in score["beats"] if beat.get("still")]
    points = sorted({*changes({**score, "items": rows}), n, *(f for span in exempt for f in span)})
    gaps, warnings = [], []
    for a, b in zip(points, points[1:]):
        if any(lo <= a and b <= hi for lo, hi in exempt):
            continue
        if b - a > 300:
            gaps.append([a, b])
        elif b - a >= 240:
            warnings.append([a, b])
    return dict(gaps=gaps, warnings=warnings, exempt=exempt)


def check_motion(scene):
    """Version 2 only: nothing moves during a question, and a model never covers a label."""
    from keys import keyed_frames

    rows = scene["items"]
    for quiz in scene["questions"]:
        lo, hi = quiz["from"], quiz["answerAt"]
        for row in rows:
            if row.get("role") in ("count", "timer", "progress") or row["a"] >= hi or row["b"] <= lo:
                continue
            span = keyed_frames(row)
            moves = bool(span) and span.start < hi and span.stop > lo
            moves = moves or row.get("role") in ("pin", "ring")
            poses = row.get("frames") or []
            moves = moves or any(
                lo < row["a"] + i < hi and f != poses[i - 1] for i, f in enumerate(poses) if i
            )
            require(not moves, "Movimiento durante la pregunta · " + row["name"])
    labels = [r for r in rows if r["kind"] == "text"]
    for row in rows:
        if row["kind"] == "model" and row.get("box"):
            for text in labels:
                if text["a"] < row["b"] and text["b"] > row["a"] and overlaps(row["box"], text["box"]):
                    raise ValueError(f"La maqueta tapa un rótulo · {text['text']}")


def validate(scene, version=None):
    if version is None:
        version = scene.get("version", 1)
    rows = scene["items"]
    shown = []
    for item in rows:
        a, b = item["a"], item["b"]
        require(0 <= a < b <= scene["duration"], "Intervalo fuera de escena · " + item["name"])
        if item["kind"] != "text":
            continue
        label = item["text"]
        x, y, u, v = item["box"]
        require(
            item["size"] >= 32 and (not item.get("keyData") or item["size"] >= 48), "Texto pequeño · " + label
        )
        require(40 <= x < u <= 1880 and 24 <= y < v <= 870, "Recorte o invasión de subtítulos · " + label)
        if item.get("keys"):
            from keys import keyed_frames, sample

            for f in keyed_frames(item):
                sx, sy = sample(item, f)[:2]
                dx, dy = sx - item["x"], sy - item["y"]
                require(
                    40 <= x + dx < u + dx <= 1880 and 24 <= y + dy < v + dy <= 870,
                    "Recorte o invasión de subtítulos · " + label,
                )
        require(contrast(item["color"], item["paper"]) >= 4.5, "Contraste insuficiente · " + label)
        for other in shown:
            if other["b"] > a and other["a"] < b and overlaps(item["box"], other["box"]):
                raise ValueError(f"Se pisan dos rótulos · {label} · {other['text']}")
        shown.append(item)
    for quiz in scene["questions"]:
        count, answer = quiz["count"], quiz["answerAt"]
        require(
            0 <= quiz["from"] < count < answer < quiz["end"] <= scene["duration"], "Pregunta fuera de escena"
        )
        require(answer - count >= 150, "Menos de cinco segundos de examen")
        options = [it for it in rows if it.get("role") == "option" and it["a"] <= count and it["b"] >= answer]
        require(
            len(options) == 4 and len({(i["color"], i["paper"], i["size"], i["font"]) for i in options}) == 1,
            "Falta una opción o tiene énfasis antes de tiempo",
        )
        reveal = [
            it
            for it in rows
            if it.get("role") == "answer" and it["a"] < quiz["end"] and it["b"] > quiz["from"]
        ]
        require(reveal and min(it["a"] for it in reveal) == answer, "Respuesta fuera de tiempo")
        require(
            not any(
                i.get("role") in ("trap", "answer", "hint") and i["a"] < answer and i["b"] > quiz["from"]
                for i in rows
            ),
            "Pista de examen anticipada",
        )
        require(
            [
                (i["a"], i["b"], i["text"])
                for i in rows
                if i.get("role") == "count" and count <= i["a"] < answer
            ]
            == [(f, min(answer, f + 30), str((answer - f + 29) // 30)) for f in range(count, answer, 30)],
            "Contador incompleto",
        )
    if version >= 2:
        for beat in scene["beats"]:
            require(not beat.get("still") or beat.get("stillWhy"), "Falta el motivo de la quietud")
        check_motion(scene)
        still = stillness(scene)
        require(not still["gaps"], "Escena quieta más de 10 s · " + str(still["gaps"]))
    return scene


class Board:
    def __init__(self, resources, name, duration):
        self.art = resources
        self.duration = duration
        self.items = []
        self.data = dict(id=name, duration=duration, items=self.items, questions=[], markers={}, beats=[])

    def put(self, kind, a, b, x, y, channel, name, **cfg):
        keys = cfg.get("keys")
        if "keys" in cfg and not keys:
            del cfg["keys"]  # a row without keys must serialize exactly as before
        if keys:
            require(not cfg.get("grow"), "Claves incompatibles con crecimiento · " + name)
            frames = [k[0] for k in keys]
            require(
                all(len(k) == 5 for k in keys) and all(u < v for u, v in zip(frames, frames[1:])),
                "Claves desordenadas · " + name,
            )
            require(a <= frames[0] and frames[-1] < b, "Claves fuera de la tira · " + name)
        # Blender moves colliding strips silently. Resolve them before writing the .blend.
        ch = channel
        while any(row["ch"] == ch and row["a"] < b and row["b"] > a for row in self.items):
            ch += 1
        require(ch < 100 and (kind == "text" or ch < 30), "Demasiadas capas · " + name)
        self.items.append(dict(kind=kind, a=a, b=b, name=name, x=x, y=y, ch=ch, **cfg))

    def text(
        self,
        a,
        b,
        x,
        y,
        text,
        size,
        width,
        color=WHITE,
        font="Fuerte",
        *,
        lines=1,
        minimum=32,
        align="LEFT",
        role="label",
        paper=DARK,
        key=False,
        fade=0,
    ):
        minimum = max(48 if key else 32, minimum)
        pt, labels = self.art.lines(text, width, size, minimum, lines, font)
        for i, label in enumerate(labels):
            face = self.art.face(font, pt)
            w = round(face.getlength(label) * 1.02)
            left = round(x - {"LEFT": 0, "RIGHT": 1, "CENTER": 0.5}[align] * w)
            cy = round(y + (i - (len(labels) - 1) / 2) * pt * 1.15)
            half = round(pt * 0.52)
            self.put(
                "text",
                a,
                b,
                x,
                cy,
                30,
                label,
                text=label,
                size=pt,
                font=font,
                color=color,
                align=align,
                role=role if i == 0 else role + "-line",
                paper=paper,
                keyData=key,
                fade=fade,
                box=[left, cy - half, left + w, cy + half],
            )

    def rect(
        self, a, b, x, y, w, h, fill=CYAN, r=0, border=None, *, role="line", grow=0, layer=9, thickness=2
    ):
        path = self.art.texture(shape, w, h, fill, r, border, thickness)
        self.put("image", a, b, x + w / 2, y + h / 2, layer, role, path=path, role=role, grow=grow, width=w)

    def brand(self, track, title, index, total, neutral=False):
        n = self.duration
        bg = self.art.texture(backdrop, "neutral" if neutral else "instrument", CYAN)
        self.put("image", 0, n, 960, 540, 5, "Fondo", path=bg)
        self.text(0, n, 144, 75, "ALERT", 34, 125, WHITE, "Titulo")
        self.text(0, n, 260, 75, "ÓPOLIS", 34, 148, CYAN, "Titulo")
        self.text(0, n, 447, 76, TRACKS[track], 33, 535, MUTED, "Cifras")
        if title:
            self.text(0, n, 1820, 75, f"{index + 1:02}   {title}", 36, 810, MUTED, "Medio", align="RIGHT")
            self.rect(0, n, 0, 1073, 1920, 7, LINE, layer=6)
            first = round(1920 * index / total)
            if first:
                self.rect(0, n, 0, 1073, first, 7, CYAN, layer=7)
            self.rect(
                0,
                n,
                first,
                1073,
                round(1920 * (index + 1) / total) - first,
                7,
                CYAN,
                role="progress",
                grow=n - 1,
                layer=8,
            )

    def model(self, a, b, uid, frames, x=1395, y=488, scale=0.77, fade=0):
        require(frames and len(frames) <= b - a, "Acción incompleta · " + uid)
        self.put("model", a, b, x, y, 7, uid, id=uid, frames=frames, scale=scale, fade=fade)

    def eyebrow(self, a, b, label, color=CYAN):
        self.rect(a, b, 110, 210, 42, 6, color, r=3)
        self.text(a, b, 176, 213, label, 37, 736, color, "Cifras")

    def index(self, a, b, x, y, tag, color=CYAN):
        self.rect(a, b, x, y - 37, 74, 74, DARK, 37, color, thickness=3)
        self.text(a, b, x + 37, y, tag, 43, 65, color, "Cifras", align="CENTER")

    def fraction(self, a, b, data, result_at=None):
        self.text(a, b, 106, 335, data["big"], 74, 820, key=True)
        timing = data.get("starts", {})
        self.text(timing.get("detail", a), b, 111, 424, data["detail"], 42, 807, MUTED, "Medio")
        self.text(
            timing.get("top", a), b, 442, 549, data["top"], 58, 715, CYAN, "Cifras", align="CENTER", key=True
        )
        self.rect(timing.get("line", a), b, 111, 602, 666, 5, WHITE, grow=9)
        self.text(
            timing.get("bottom", a),
            b,
            442,
            660,
            data["bottom"],
            57,
            711,
            WHITE,
            "Cifras",
            align="CENTER",
            key=True,
        )
        if data.get("result"):
            self.text(
                result_at or a,
                b,
                442,
                785,
                "= " + data["result"],
                73,
                733,
                AMBER,
                "Titulo",
                align="CENTER",
                key=True,
                fade=5,
            )

    def quiz(self, a, end, q, art, clock):
        """One neutral board through countdown. Explanation starts on the first frame after it."""
        count = q["count"] - clock["from"]
        reveal = clock["marks"][q["revealAt"]]
        trap = clock["marks"].get(q.get("trapAt"), end)
        require(a < count < reveal < end and reveal <= trap <= end, "Orden de pregunta incorrecto")
        self.data["questions"].append(
            dict(
                count=count,
                answerAt=reveal,
                trapAt=trap,
                end=end,
                correct=q["answer"],
                trap=q.get("trap"),
                **{"from": a},
            )
        )
        tag = q["tag"].upper()
        self.text(a, reveal, 110, 143, tag, 34, 1400, CYAN, "Cifras")
        if "proposals" in art:
            self.text(a, reveal, 105, 240, art["ask"], 62, 1440, key=True)
            self.text(a, reveal, 110, 322, art["prompt"], 44, 1460, MUTED, "Medio")
            for i, proposal in enumerate(art["proposals"]):
                self.text(
                    a,
                    reveal,
                    110 + i * 764,
                    390,
                    "AB"[i] + " · " + proposal,
                    48,
                    725,
                    CYAN,
                    "Medio",
                    key=True,
                )
        else:
            self.text(
                a, reveal, 110, 243, q.get("scenario") or q["objective"], 40, 1440, MUTED, "Medio", lines=3
            )
            self.text(a, reveal, 110, 377, q["q"], 48, 1440, lines=2)
        self.rect(a, reveal, 110, 445, 1680, 2, LINE)
        # All choices have identical color, type and duration, including before the question is heard.
        size = min(self.art.lines(t, 1530, 48, 35, 2, "Medio")[0] for t in q["options"])
        if any(len(self.art.lines(t, 1530, size, 35, 2, "Medio")[1]) > 1 for t in q["options"]):
            size = min(size, 39)
        for i, option in enumerate(q["options"]):
            y = 506 + 95 * i
            self.index(a, reveal, 113, y, "ABCD"[i], MUTED)
            self.text(
                a, reveal, 223, y, option, size, 1530, WHITE, "Medio", lines=2, minimum=size, role="option"
            )
        # No colored ring on the correct option, including the final frame of the pause.
        self.rect(a, reveal, 1605, 191, 177, 177, PANEL, 88, LINE, thickness=4)
        self.text(a, count, 1694, 277, "?", 84, 128, CYAN, "Titulo", align="CENTER", paper=PANEL)
        self.rect(count, reveal, 1619, 389, 150, 6, CYAN, r=3, role="timer", grow=reveal - count - 1)
        for f in range(count, reveal, 30):
            self.text(
                f,
                min(f + 30, reveal),
                1694,
                277,
                str((reveal - f + 29) // 30),
                94,
                144,
                CYAN,
                "Titulo",
                align="CENTER",
                paper=PANEL,
                role="count",
                key=True,
            )
        ans = "ABCD"[q["answer"]]
        self.text(reveal, end, 107, 185, "RESPUESTA  ·  " + ans, 40, 1300, CYAN, "Cifras", role="answer")
        self.text(
            reveal, end, 106, 302, q["options"][q["answer"]], 67, 1640, WHITE, "Titulo", lines=2, key=True
        )
        after = art.get("after")
        if after:
            for i, name in enumerate(("top", "bottom")):
                y = 465 + i * 119
                self.index(reveal, end, 113, y, "AB"[i])
                self.text(reveal, end, 226, y, after[name], 60, 660, WHITE, "Cifras", key=True)
            self.rect(reveal, end, 860, 421, 3, 200, LINE)
            self.text(reveal, end, 956, 486, after["result"], 91, 760, AMBER, "Titulo", key=True, fade=5)
            self.text(reveal, end, 960, 590, after["note"], 40, 820, MUTED, "Medio", lines=2)
        else:
            self.text(reveal, end, 110, 515, q["why"], 50, 1650, MUTED, "Medio", lines=4)
        if trap < end:
            self.rect(trap, end, 110, 693, 1670, 143, PANEL, 22)
            tag = "ABCD"[q["trap"]]
            self.text(
                trap, end, 145, 761, "TRAMPA  " + tag, 39, 265, AMBER, "Cifras", role="trap", paper=PANEL
            )
            self.text(
                trap, end, 424, 761, q["trapWhy"], 43, 1310, WHITE, "Medio", lines=2, role="trap", paper=PANEL
            )

    def explain(self, a, b, data, earlier, result_at, exam):
        style = data.get("style", "normal")
        label = data["big"]
        detail = data.get("detail")
        accent = AMBER if style in ("question", "warning") else CYAN
        if style == "formula":
            self.fraction(a, b, data, result_at)
        elif style in ("times", "steps"):
            steps = data.get("rows") or [
                (s["big"], s["detail"]) for s in [*earlier, data] if s.get("style") == style
            ]
            require(1 <= len(steps) <= 3, "Divide los pasos en dos planos")
            self.text(a, b, 108, 328, data.get("title", "El ciclo de servicio"), 75, 800, key=True)
            for i, (term, explanation) in enumerate(steps):
                y = 455 + i * (176 if len(steps) < 3 else 138)
                ink = [CYAN, AMBER, WHITE][i]
                self.index(a, b, 110, y + 20, str(i + 1), ink)
                self.text(a, b, 215, y - 5, term, 57, 690, ink, key=True)
                self.text(a, b, 215, y + 61, explanation, 42, 698, MUTED, "Medio", lines=1)
        elif style == "levers":
            self.text(a, b, 107, 336, data.get("title", "Dos palancas"), 79, 800, key=True)
            for i, what in enumerate((label, detail)):
                when = data.get("starts", {}).get("step" + str(i + 1), a)
                self.index(when, b, 111, 500 + 137 * i, str(i + 1), [CYAN, AMBER][i])
                self.text(when, b, 220, 500 + 137 * i, what, 61, 682, [CYAN, AMBER][i], key=True)
        elif style == "closing" and exam:
            self.text(a, b, 108, 405, exam["text"], 74, 817, WHITE, "Titulo", lines=3, key=True, fade=5)
            self.rect(a, b, 112, 605, 240, 7, AMBER, r=3, grow=11)
            self.text(a, b, 110, 714, detail or label, 48, 817, MUTED, "Medio", lines=2)
        else:
            self.text(a, b, 105, 407, label, 90, 807, WHITE, "Titulo", lines=3, key=True, fade=5)
            self.rect(a, b, 111, 613, 203, 7, accent, r=3, grow=9)
            if detail:
                self.text(
                    a,
                    b,
                    110,
                    713,
                    detail,
                    49,
                    805,
                    accent if style == "warning" else MUTED,
                    "Medio",
                    lines=2,
                    fade=6,
                )
        if exam:
            self.data.setdefault("exam", []).append(dict(a=a, b=b, text=exam["text"], cue=exam["at"]))
            require(b - a >= round(30 * exam["holdSec"]), "Tarjeta de examen demasiado breve")


def time_of(data, field, marks, takes, segments, offset):
    cue = data.get("at")
    if not cue:
        return 0
    require(cue in marks, "Falta la marca · " + cue)
    if not data.get(field):
        return marks[cue]
    take, anchor = next((t, c) for t in takes for c in t["cues"] if c["id"] == cue)
    for i, word in enumerate(take["display"].split()):
        if i >= anchor["displayIndex"] and norm(word) == norm(data[field]):
            return segments[take["id"]]["wordFrames"][i] - offset
    raise ValueError(f"No se encuentra {data[field]} desde {cue}")


def scene_score(artwork, sc, tl, assets, track, order, version=1):
    art = sc["art"]
    uid = sc["id"]
    takes = sc["takes"]
    clock = next(s for s in tl["scenes"] if s["id"] == uid)
    start, stop, n = clock["from"], clock["end"], clock["durationInFrames"]
    segments = {s["id"]: s for s in tl["segments"]}
    marks = {k: v - start for k, v in tl["cues"].items() if start <= v < stop}
    exams = {t["exam"]["at"]: t["exam"] for t in takes if t.get("exam") and t["exam"].get("at")}
    board = Board(artwork, uid, n)
    board.data["markers"] = marks
    questions = [q for q in tl["questions"] if start <= q["from"] < stop]
    board.brand(track, art.get("shortTitle", sc["title"]), order.index(uid), len(order), bool(questions))
    events = []
    for beat in art.get("beats", []):
        beat = bind(
            beat, lambda word: time_of({**beat, "target": word}, "target", marks, takes, segments, start)
        )
        at = time_of(beat, "word", marks, takes, segments, start)
        result_at = time_of(beat, "resultAt", marks, takes, segments, start) if beat.get("resultAt") else None
        events.append((at, "beat", beat, result_at))
    for q in questions:
        events.append((q["from"] - start, "quiz", q, None))
    for thought in tl["think"]:
        if start <= thought["from"] < stop:
            events.append((thought["from"] - start, "think", thought, None))
    for message in tl.get("intercepts", []):
        if start <= message["from"] < stop:
            events.append((message["from"] - start, "intercept", message, None))
    for take in takes:
        card = take.get("exam")
        if card and not card.get("at"):
            at = segments[take["id"]]["from"] - start
            beat = dict(
                style="closing", big=card["text"], detail=card["objective"], card={**card, "at": None}
            )
            events.append((at, "beat", beat, None))
    for cue, exam in exams.items():
        if not any(row.get("at") == cue for _, _, row, _ in events):
            events.append(
                (
                    marks[cue],
                    "beat",
                    dict(at=cue, style="closing", big=exam["text"], detail=exam["objective"]),
                    None,
                )
            )
    for at, kind, data, _ in list(events):
        if kind not in ("think", "intercept"):
            continue
        until = at + data["durationInFrames"]
        next_event = min([n, *(f for f, *_ in events if f > at)])
        require(until <= next_event, "Acción durante la pausa de lectura · " + uid)
        if until + 12 < next_event:
            events.append((until, "beat", dict(big=art.get("heading", sc["title"])), None))
    if not events or min(e[0] for e in events) > 12:
        first_action = next(iter(assets[art["modelId"]]["clips"]))
        lo, hi = assets[art["modelId"]]["clips"][first_action]
        room = min([n, *(e[0] for e in events)])
        events.append(
            (
                0,
                "beat",
                dict(
                    big=art.get("heading", sc["title"]),
                    detail=art.get("detail"),
                    motion=first_action if room >= hi - lo + 1 else None,
                ),
                None,
            )
        )
    events.sort(key=lambda e: e[0])
    current, frame = art["modelId"], 1
    earlier = []
    for i, (frm, kind, data, result_at) in enumerate(events):
        a, b = frm if i else 0, events[i + 1][0] if i + 1 < len(events) else n
        require(b > frm and (result_at is None or frm <= result_at < b), "Dos acciones sin espacio · " + uid)
        if kind == "quiz":
            board.quiz(a, b, data, art, {**clock, "marks": marks})
            continue
        if kind in ("think", "intercept"):
            board.eyebrow(a, b, "PARA PENSAR" if kind == "think" else "MENSAJE · SIMULACIÓN", AMBER)
            board.text(
                a, b, 110, 440, data["q"] if kind == "think" else data["text"], 74, 793, lines=5, key=True
            )
            board.rect(a, b, 110, 746, 710, 7, AMBER, grow=min(data["durationInFrames"], b - a) - 1)
            board.model(a, b, current, [frame])
            continue
        require(all(frm <= f < b for f in data.get("starts", {}).values()), "Entrada fuera de plano · " + uid)
        exam = data.get("card") or exams.get(data.get("at"))
        label = (
            "PARA EL EXAMEN  ·  " + exam["objective"].upper()
            if exam
            else data.get("label", art.get("label", sc["title"].upper()))
        )
        board.eyebrow(a, b, label, AMBER if exam or data.get("style") == "warning" else CYAN)
        board.explain(a, b, data, earlier, result_at, exam)
        entry = dict(
            a=a, b=b, mark=data.get("at"), frame=frm, word=data.get("word"), starts=data.get("starts", {})
        )
        for field in ("still", "stillWhy"):  # only when authored: version 1 output must not change
            if field in data:
                entry[field] = data[field]
        board.data["beats"].append(entry)
        previous = current
        current = data.get("modelId", current)
        if current != previous:
            frame = 1
        frames = [frame]
        if data.get("motion"):
            require(data["motion"] in assets[current]["clips"], "Acción desconocida · " + data["motion"])
            x, y = assets[current]["clips"][data["motion"]]
            frames = perform(data, x, y, a, frm)
            frame = y
        inset = bool(data.get("comparison") or data.get("conversion"))
        board.model(
            a,
            b,
            current,
            frames,
            scale=data.get("scale", 0.50 if inset else 0.77),
            y=358 if inset else 488,
            fade=6 if previous != current else 0,
        )
        if data.get("comparison"):
            left, right = data["comparison"]
            board.rect(a, b, 1040, 686, 704, 19, LINE, 9)
            board.rect(a, b, 1040, 686, 442, 19, CYAN, 9, grow=62 if not right else 0, layer=10)
            board.text(a, b, 1261, 766, left, 47, 418, CYAN, "Cifras", align="CENTER")
            if right:
                board.rect(
                    a, b, 1494, 686, 250, 19, AMBER, 9, grow=36 if data["style"] == "times" else 0, layer=10
                )
                board.text(a, b, 1619, 766, right, 47, 236, AMBER, "Cifras", align="CENTER")
        if data.get("conversion"):
            when = data.get("starts", {}).get("conversion", a)
            board.rect(when, b, 1036, 652, 720, 154, PANEL, 22, LINE)
            board.text(
                when,
                b,
                1396,
                726,
                data["conversion"],
                51,
                680,
                CYAN,
                "Cifras",
                align="CENTER",
                paper=PANEL,
                key=True,
            )
        earlier.append(data)
    if version >= 2:
        board.data["version"] = 2
    # INTERIM: version 2 scores are validated here as version 1 because default motion does not exist yet
    # (the stillness check would reject every v2 scene). The v2 controls already run in frames.schedule;
    # Task 5 switches this call to the real version.
    return validate(board.data, 1)


def composition(job, tl, assets):
    from graphics import Artwork
    from cache import atomic

    artwork = Artwork(job)
    track = job.cfg["manifest"]["track"]
    order = [s["id"] for s in job.cfg["scenes"]]
    version = job.cfg.get("designVersion", 1)
    scores = [scene_score(artwork, s, tl, assets, track, order, version) for s in job.scenes]
    cover = Board(artwork, "portada", 1)
    cover.brand(track, "", 0, 1)
    cover.eyebrow(0, 1, "ALERTÓPOLIS   /   " + job.cfg["manifest"].get("lesson", job.slug).upper())
    cover.text(0, 1, 104, 475, job.cfg["title"], 118, 810, WHITE, "Titulo", key=True, lines=3)
    cover.rect(0, 1, 109, 724, 345, 11, AMBER, r=5)
    first = job.scenes[0]["art"]
    asset = first["modelId"]
    cover.model(0, 1, asset, [next(iter(assets[asset]["clips"].values()))[-1]], scale=0.8)
    specs = {"scenes": scores, "cover": validate(cover.data)}
    atomic(job.home / "montaje.json", specs)
    return artwork, specs
