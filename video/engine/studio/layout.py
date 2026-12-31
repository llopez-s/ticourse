"""Scene-local visual score. Frames are zero-based, end-exclusive until the VSE adapter."""

from math import atan2, ceil, degrees, floor, hypot, log

from cache import require
from alignment import norm
import acabado
from blocking import bind, perform
import datos
import diagram
import emphasis
from graphics import CYAN, AMBER, WHITE, MUTED, LINE, PANEL, DARK, shape, backdrop, packet, envelope, arrow
import icons
from keys import ease, sample
import shots
import transitions

TRACKS = {"opo": "REDES Y ENS", "gcti": "INTELIGENCIA · GCTI", "secplus": "SECURITY+"}

# Version 2 default motion (spec §5).
PUSH = 1.08  # scale factor per PUSH_SPAN frames of a held pose
PUSH_SPAN = 300
HOLD = 120  # a pose held longer than this (4 s) is pushed during the whole hold
MAX_SCALE = 1.0  # a model strip never magnifies its pose beyond native resolution (spec §7)
SETTLE = 14  # frames to return to the base scale before the next action
POSE = (1120, 1024)  # pose pixels in which anchors are expressed (anchors.POSE)
PIN_SIDES = ("derecha", "izquierda", "arriba", "abajo")  # in the order a pin tries them
PIN_SIZE = 40  # a pin label is never smaller than this
ANSWER_WIDTH = 960  # the answer column of version 2 (spec §8)
ANSWER_LEFT, ANSWER_RIGHT = 1150, 1780  # and the room of its model
AFTER_STEP, AFTER_SLIDE = 45, 10  # R22: stagger of the `after` panel entries, and their slide
REVEAL_DELAY = 12  # the model slides in first; what the answer shows starts after it
PIN_GAP = 24  # clear space between a label and the opaque part of the model
PIN_SLIDE, PIN_EXIT, PIN_STROKE = 10, 7, 3
PIN_TEXT_GAP = 24  # clear space between a pin label and any other text: touching, they read as one line
RING_FRAMES, RING_SIZE = 14, 140

# Version 2 compositions (spec §4). `diagrama` goes with `style: "diagram"` (spec §6).
LAYOUTS = ("lateral", "protagonista", "doble", "diagrama", "datos", *acabado.WIDE)
DRAWN = ("diagrama", "datos")  # compositions without a model on screen
FITTED = ("node-label", "bar-label")  # their box is already measured with the breaks of Artwork.lines
FRONT_STYLES = ("normal", "warning", "closing")  # the only styles outside `lateral`
BESIDE = ("lateral", *acabado.WIDE)  # the text goes beside the model, not above it
LATERAL_X = 1395
# Opaque model box allowed per place: protagonista at the centre, doble's two halves.
STAGES = {
    "protagonista": (40, 250, 1880, 770),
    "izquierda": (60, 250, 930, 750),
    "derecha": (990, 250, 1860, 750),
    **acabado.STAGES,  # version 3
}
MOVE = 12  # frames of a layout change on the same model (12-15)
CROSS = 6  # frames of a crossfade between two second models of doble
SCREEN = (40, 24, 1880, 870)  # stage of every opaque model box: the caption band stays free

# Version 2 travellers (spec §3).
ICONS = {"packet": packet, "envelope": envelope, **icons.PAINTERS}
TRAVELLER = 96  # icon size in pixels
TRAVEL_IN = 6  # fade in on the departure point, before leaving
TRAVEL_OUT = 7  # fade out on the destination, after arriving (6-8, like exit)
TRAVEL_REACH = 1400  # never more than this many pixels...
TRAVEL_SPAN = 15  # ...in less than this many frames
TRAVEL_LAYER = 11  # above the model and the bars, below the labels
CURVE_MAX = 400  # px: the highest arc of a curved traveller
CURVE_AUTO, CURVE_AUTO_MAX = 0.22, 260  # `curve: true`: this share of the leg, never above this height
CURVE_STEP = 2  # frames between two keys of an arc
TRAIL = ((2, 0.55, 0.82), (4, 0.34, 0.66), (6, 0.18, 0.5))  # ghosts of a trail: frames behind, alpha, scale

# Version 2 stamps: an ink seal that slams on the picture and stays until its beat ends.
STAMP_LAYER = 13  # over the rings
STAMP_IN = ((0, 1.6, 0), (4, 0.92, 1), (8, 1, 1))  # frames after the word, scale and alpha: fall, squash, settle
STAMP_OUT = 7
STAMP_MIN = 30  # a stamp shown for less than a second cannot be read
STAMP_STEP = 4  # frames between two keys of a stamp that follows a moving anchor
STAMPS_PER_BEAT = 2
STAMP_AREA = (200, 150, 1700, 800)  # where a stamp placed by `at` may have its centre

# Version 2 diagrams (spec §6).
NODE_COLORS = {"cyan": CYAN, "amber": AMBER, "coral": "#ff6b6b"}  # system, warning, failure (coral as stillness.py)
NODE_FONT = "Fuerte"  # the face that measures and draws node labels
NODE_ICON = 56  # optional icon inside a node, left of its label
NODE_RADIUS = 14
ENTER = 10  # frames of the slide of a node, an arrow label or a mark
GROW = 10  # frames of an arrow's shaft growing from its origin; the head appears right after
SHAFT, HEAD_W, HEAD = 6, 24, 22  # arrow thickness, image height (= head width) and head length
EDGE_LABEL = 34  # px of an arrow label
MARK = 36  # px of a mark (a time or a value next to an arrow)
SIDE = 38  # from an arrow's line to the centre of a label above or below it
SIDE_X = 22  # from a vertical arrow to the near edge of a label beside it
MARK_STEP = 42  # a mark on the same side as the arrow's label goes one row further out
DIAGRAM_PAIR = "Un diagrama usa la composición «diagrama» con el estilo «diagram»"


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
    exempt += [[q["answerAt"], q["end"]] for q in score["questions"] if q.get("still")]  # reveal.still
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
    from crop import cropped_frames, density
    from keys import keyed_frames

    rows = scene["items"]
    for quiz in scene["questions"]:
        lo, hi = quiz["from"], quiz["answerAt"]
        for row in rows:
            if row.get("role") in ("count", "timer", "progress") or row["a"] >= hi or row["b"] <= lo:
                continue
            moves = any(lo <= f < hi for f in keyed_frames(row))
            moves = moves or row.get("role") in ("pin", "ring")
            moves = moves or any(lo <= f < hi for f in cropped_frames(row))
            grown = row["a"] + min(row.get("grow") or 0, row["b"] - row["a"] - 1)  # its last growing frame
            moves = moves or max(row["a"] + 1, lo) <= min(grown, hi - 1)
            poses = row.get("frames") or []
            moves = moves or any(
                lo < row["a"] + i < hi and f != poses[i - 1] for i, f in enumerate(poses) if i
            )
            require(not moves, "Movimiento durante la pregunta · " + row["name"])
    for row in rows:
        if row["kind"] == "model":
            scales = [row["scale"], *(k[3] for k in row.get("keys") or [])]
            require(max(scales) <= MAX_SCALE * density(row), "Maqueta ampliada por encima de su resolución · " + row["name"])
    labels = [r for r in rows if r["kind"] == "text"]
    for row in rows:
        if row["kind"] == "model" and row.get("box"):
            for text in labels:
                if text["a"] < row["b"] and text["b"] > row["a"] and overlaps(row["box"], text["box"]):
                    # The box is the union over the whole strip; a strip that changes place is checked per frame.
                    if row.get("extent") and not covers(row, text, waive=bool(row.get("cuts"))):
                        continue
                    raise ValueError(f"La maqueta tapa un rótulo · {text['text']}")


# Pins stay clear of the header row (brand and chapter title, centred at y 75): one just under it reads as a
# second line of the header.
PIN_TOP = 120


def covers(row, text, waive=False):
    """True if the model's opaque box meets the label on some frame. With `waive` (a strip that changes place)
    only frames where the label is fully visible count: a label entering or leaving (alpha below 1) may be
    crossed by the model while it moves. Only what the window of the strip lets through covers anything."""
    from crop import visible_at

    x, y, u, v = text["box"]
    per, poses = row.get("poseExtents") or {}, row.get("frames") or []
    for f in range(max(row["a"], text["a"]), min(row["b"], text["b"])):
        tx, ty, _, alpha = sample(text, f)
        if waive and alpha < 1:
            continue
        dx, dy = tx - text["x"], ty - text["y"]
        extent = per.get(str(poses[min(f - row["a"], len(poses) - 1)]), row["extent"]) if poses else row["extent"]
        seen = visible_at(row, f, screen_box(extent, [sample(row, f)[:3]]))
        if seen and overlaps(seen, [x + dx, y + dy, u + dx, v + dy]):
            return True
    return False


BODY = (72, 116, 1848, 868)  # the area QA reads for a black frame (frames.review, 480 px rows 29-217)
SEEN = 0.5  # a row at this alpha or more counts as on screen


def alpha_at(row, f):
    """Opacity of a row on scene frame f: its keys, or the VSE's linear fade from 0.08 (vse.animate)."""
    if row.get("keys"):
        return sample(row, f)[3]
    fade = min(row.get("fade") or 0, row["b"] - row["a"] - 1)
    if fade > 0 and f < row["a"] + fade:
        return 0.08 + 0.92 * (f - row["a"]) / fade
    return 1


def in_body(row, f):
    """True if a text or model row lies in the body area on frame f (its box follows its keys)."""
    if row["kind"] == "model" and not row.get("box"):
        x, y = sample(row, f)[:2]
        return BODY[0] <= x < BODY[2] and BODY[1] <= y < BODY[3]
    box = row["box"]
    if row["kind"] == "text":
        x, y = sample(row, f)[:2]
        dx, dy = x - row["x"], y - row["y"]
        box = [box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy]
    return overlaps(box, BODY)


def blank_frames(scene):
    """Version 2: frames on which no text or model row of the body area is at alpha 0.5 or more.
    Only the frames where something changes are checked: between them nothing does."""
    from compact import changes  # lazy: compact pulls in the render stack

    rows = [r for r in scene["items"] if r["kind"] in ("text", "model")]
    frames = set(changes(scene)) | {r["b"] - 1 for r in rows}
    return [
        f
        for f in sorted(frames)
        if 0 <= f < scene["duration"]
        and not any(r["a"] <= f < r["b"] and alpha_at(r, f) >= SEEN and in_body(r, f) for r in rows)
    ]


def opaque_ramp(row, f):
    """Raise to 1 the alpha of the entrance or exit around frame f; the row still moves, only fully visible."""
    if not row.get("keys"):
        row["fade"] = 0
        return
    keys = row["keys"]
    j = max([i for i, k in enumerate(keys) if k[0] <= f] or [0])
    near = next((i for i in (j, j + 1) if i < len(keys) and keys[i][4] < 1), None)
    if near is None:
        return
    ramp = {near}
    for step in (-1, 1):
        i = near + step
        while 0 <= i < len(keys) and keys[i][4] < 1:
            ramp.add(i)
            i += step
    for i in ramp:
        keys[i] = [*keys[i][:4], 1]


COUNTING = 20  # frames: a counter's figures this close belong to the same count (datos.COUNT)


def bridge(board):
    """Version 2: the body never goes empty (spec §4: labels slide and exit; here nothing else is on screen,
    such as a diagram's first frames, its last ones, or a model fading in after a question or a diagram).
    On such a frame the largest label of the body keeps its movement at full alpha: it slides without
    the fade, or is cut instead of fading out. A frame with no label to keep is left to validate."""
    rows = board.items
    for _ in range(len(rows)):
        blank = blank_frames(board.data)
        if not blank:
            return
        f = blank[0]
        candidates = [
            i
            for i, r in enumerate(rows)
            if r["kind"] == "text" and r["a"] <= f < r["b"] and in_body(r, f) and (r.get("keys") or r.get("fade"))
        ]
        if not candidates:
            return
        row = rows[max(candidates, key=lambda i: (rows[i]["size"], -i))]
        opaque_ramp(row, f)
        if row.get("role") == "tally":
            # The entrance of a counter runs across its first figures, a row each: all of it, or it would dim again.
            for other in rows:
                if other.get("role") == "tally" and (other["x"], other["y"]) == (row["x"], row["y"]) and other.get("keys"):
                    if other["keys"][0][4] < 1 and abs(other["a"] - row["a"]) <= COUNTING:
                        opaque_ramp(other, other["a"])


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
        blank = blank_frames(scene)
        require(not blank, f"Fotograma sin imagen · escena {scene['id']} · fotograma {blank[0] if blank else ''}")
        still = stillness(scene)
        require(not still["gaps"], "Escena quieta más de 10 s · " + str(still["gaps"]))
        scene["stillWarnings"] = still["warnings"]  # 8-10 s holds: allowed, but composition reports them
    return scene


def still_warnings(scores):
    """Print each scene's 8-10 s holds (version 2) to the job log; they warn, they never fail."""
    for score in scores:
        for a, b in score.get("stillWarnings", []):
            seconds = f"{(b - a) / 30:.1f}".replace(".", ",")
            print(f"Aviso · escena {score['id']} quieta {seconds} s (fotogramas {a}-{b})", flush=True)


class Board:
    def __init__(self, resources, name, duration):
        self.art = resources
        self.duration = duration
        self.items = []
        self.data = dict(id=name, duration=duration, items=self.items, questions=[], markers={}, beats=[])
        self.enter = {}  # version 2: first row of a beat's labels -> its `enter` mode
        self.lanes = None  # version 2: channels kept for the models around a transition, and those spans
        self.splits = []  # version 2: (row, from, to) of the shots that need their own strip
        self.answer = None  # version 2: the answer strip of the last question, and its room (answer_model)
        self.finish = False  # version 3: the finish of acabado.py

    def put(self, kind, a, b, x, y, channel, name, **cfg):
        keys = cfg.get("keys")
        if "keys" in cfg and not keys:
            del cfg["keys"]  # a row without keys must serialize exactly as before
        if keys:
            require(not cfg.get("grow"), "Claves incompatibles con crecimiento · " + name)
            # The VSE ignores fade on a keyed strip: a keyed fade goes through the alpha of its keys.
            require(not cfg.get("fade"), "Claves incompatibles con fundido · " + name)
            frames = [k[0] for k in keys]
            require(
                all(len(k) == 5 for k in keys) and all(u < v for u, v in zip(frames, frames[1:])),
                "Claves desordenadas · " + name,
            )
            require(a <= frames[0] and frames[-1] < b, "Claves fuera de la tira · " + name)
            require(set(cfg.get("linear", ())) <= set(frames), "Tramo lineal sin clave · " + name)
        else:
            require(not cfg.get("linear"), "Tramo lineal sin clave · " + name)
        # Blender moves colliding strips silently. Resolve them before writing the .blend.
        ch = channel
        kept = ()
        if self.lanes and kind == "image" and any(a < hi and b > lo for lo, hi in self.lanes[1]):
            kept = self.lanes[0]
        while ch in kept or any(row["ch"] == ch and row["a"] < b and row["b"] > a for row in self.items):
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
        if self.finish and role not in FITTED:
            labels = acabado.rebreak(self.art, text, labels, pt, width, font)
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
        if not self.finish:  # version 3 lays it once the compositions of the scene are known
            bg = self.art.texture(backdrop, "neutral" if neutral else "instrument", CYAN)
            self.put("image", 0, n, 960, 540, 5, "Fondo", path=bg)
        self.text(0, n, 144, 75, "ALERT", 34, 125, WHITE, "Titulo")
        self.text(0, n, 260, 75, "ÓPOLIS", 34, 148, CYAN, "Titulo")
        self.text(0, n, 447, 76, TRACKS[track], 33, 535, MUTED, "Cifras")
        if title:
            self.text(0, n, 1820, 75, f"{index + 1:02}   {title}", 36, 810, MUTED, "Medio", align="RIGHT")
            if not self.finish:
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

    def model(self, a, b, uid, frames, x=1395, y=488, scale=0.77, fade=0, box=None):
        require(frames and len(frames) <= b - a, "Acción incompleta · " + uid)
        extra = {} if box is None else {"box": box}  # version 1 rows never carry a box
        self.put("model", a, b, x, y, 7, uid, id=uid, frames=frames, scale=scale, fade=fade, **extra)
        return len(self.items) - 1

    def keyed(self, row_index, new):
        """Merge transform keys into a row (same frame: the new key wins). A fade becomes alpha keys."""
        row = self.items[row_index]
        require(not row.get("grow"), "Claves incompatibles con crecimiento · " + row["name"])
        merged = {k[0]: k for k in row.get("keys", [])}
        merged.update(
            (k[0], [int(k[0]), round(k[1], 2), round(k[2], 2), round(k[3], 5), round(k[4], 4)]) for k in new
        )
        keys = [merged[f] for f in sorted(merged)]
        if row.get("fade"):
            a = row["a"]
            n = min(row["fade"], row["b"] - a - 1)
            probe = {**row, "keys": keys}
            head = [[a, *sample(probe, a)[:3], 0], [a + n, *sample(probe, a + n)[:3], 1]]
            keys = head + [k for k in keys if k[0] > a + n]
            row["fade"] = 0
        require(row["a"] <= keys[0][0] and keys[-1][0] < row["b"], "Claves fuera de la tira · " + row["name"])
        row["keys"] = keys
        frames = {k[0] for k in keys}
        linear = [f for f in row.get("linear", ()) if f in frames]
        if linear:
            row["linear"] = linear
        else:
            row.pop("linear", None)

    def linear(self, row_index, a, b):
        """Run the key segments that start in [a, b) at constant speed (keys.sample, Blender LINEAR)."""
        row = self.items[row_index]
        starts = {k[0] for k in row.get("keys", []) if a <= k[0] < b}
        if starts:
            row["linear"] = sorted(starts | set(row.get("linear", ())))

    def slide(self, row_index, frames=10, dy=32):
        """Enter from dy pixels below (above if negative) with a fade in. It replaces the row's fade.
        A label without room on that side comes from the other one, or from a shorter offset."""
        row = self.items[row_index]
        require(8 <= frames <= 12 and 24 <= abs(dy) <= 40, "Entrada fuera de medida · " + row["name"])
        a = row["a"]
        require(a + frames < row["b"], "Tira demasiado corta para entrar · " + row["name"])
        if row["kind"] == "text":
            top, bottom = row["box"][1], row["box"][3]
            fits = [d for d in (dy, -dy, 24, -24) if 24 <= top + d and bottom + d <= 870]
            require(fits, "Sin sitio para la entrada · " + row["name"])
            dy = fits[0]
        if row.get("fade"):
            row["fade"] = 0
        x, y, scale, _ = sample(row, a)
        self.keyed(row_index, [[a, x, y + dy, scale, 0], [a + frames, x, y, scale, 1]])
        return row_index

    def exit(self, row_index, frames=7):
        """Fade out over the last frames of the row. The hold between entrance and exit has equal keys,
        so keyed_frames does not count it as motion. Returns the row index."""
        row = self.items[row_index]
        require(6 <= frames <= 8, "Salida fuera de medida · " + row["name"])
        b = row["b"]
        start = b - 1 - frames
        require(start > row["a"], "Tira demasiado corta para salir · " + row["name"])
        require(not row.get("keys") or row["keys"][-1][0] < start, "Salida encima de otra animación · " + row["name"])
        x, y, scale, alpha = sample(row, start)
        self.keyed(row_index, [[start, x, y, scale, alpha], [b - 1, x, y, scale, 0]])
        return row_index

    def move(self, row_index, at, frames, x, y, scale=None):
        """Eased move from the row's state at `at` to (x, y, scale). Labels never change scale."""
        row = self.items[row_index]
        require(frames > 0 and row["a"] <= at and at + frames < row["b"], "Movimiento fuera de la tira · " + row["name"])
        sx, sy, ss, alpha = sample(row, at)
        scale = ss if scale is None else scale
        require(row["kind"] != "text" or scale == ss, "Un rótulo no cambia de escala · " + row["name"])
        self.keyed(row_index, [[at, sx, sy, ss, alpha], [at + frames, x, y, scale, alpha]])
        return row_index

    def push(self, row_index, a, b, focus=None, limit=MAX_SCALE):
        """Slow push on a model held from a to b: x1.08 per 300 frames at constant speed, up to `limit`
        (never above 1.0).
        With a focus (pose pixel) the zoom pivots on it, so that point stays still on screen."""
        row = self.items[row_index]
        require(row["kind"] == "model", "Solo se acerca una maqueta · " + row["name"])
        require(row["a"] <= a < b <= row["b"], "Acercamiento fuera de la tira · " + row["name"])
        x0, y0, s0, alpha = sample(row, a)
        top = min(limit, MAX_SCALE)
        if s0 >= top or b - a < 2:
            return row_index
        end = b - 1
        reach = a + PUSH_SPAN * log(top / s0) / log(PUSH)
        if reach < end:
            end = max(a + 1, ceil(reach))  # stop where the limit is reached: no frozen plateau
        scale = min(top, s0 * PUSH ** ((end - a) / PUSH_SPAN))
        dx, dy = (focus[0] - POSE[0] / 2, focus[1] - POSE[1] / 2) if focus else (0, 0)
        self.keyed(
            row_index, [[a, x0, y0, s0, alpha], [end, x0 - dx * (scale - s0), y0 - dy * (scale - s0), scale, alpha]]
        )
        # Constant speed: an eased push reads as frozen at its slow ends (freezedetect, 2026-12-17).
        self.linear(row_index, a, end)
        return row_index

    @staticmethod
    def anchor_moves(row, px, f0, f1):
        """(strip key frame, next key frame) segments of the row that overlap [f0, f1] and move the anchor."""
        from anchors import screen

        keys = [k[0] for k in row.get("keys", [])]
        found = []
        for k0, k1 in zip(keys, keys[1:]):
            if k0 < f1 and k1 > f0:
                (x0, y0), (x1, y1) = screen(px, row, k0), screen(px, row, k1)
                if max(abs(x1 - x0), abs(y1 - y0)) > 1e-3:
                    found.append((k0, k1))
        return found

    def anchor_track(self, row, px, at, end, leaves):
        """Rigid motion of an anchored overlay: (frame, dx, dy, alpha) keys that follow the anchor on screen,
        and the key frames whose segment must run linear. Where the strip is static there are no extra keys;
        on its linear segments the overlay mirrors the strip's key frames (and runs linear too); on the
        others (sine) every frame is keyed from `screen`, since two sine curves on different spans differ."""
        from anchors import screen

        base = screen(px, row, at)
        stop = end - 1 - PIN_EXIT if leaves else end - 1
        keys = [k[0] for k in row.get("keys", [])]
        linear = set(row.get("linear", ()))
        marks = sorted({at, at + PIN_SLIDE, stop, end - 1, *(f for f in keys if at < f < end - 1)})
        frames, runs = set(marks), set()
        moving = dict(self.anchor_moves(row, px, at, end - 1))
        for g0, g1 in zip(marks, marks[1:]):
            seg = next(((k0, k1) for k0, k1 in moving.items() if k0 <= g0 and g1 <= k1), None)
            if seg is None:
                continue
            if seg[0] in linear:
                runs.add(g0)
            else:
                frames.update(range(g0, g1 + 1))

        def alpha(f):
            if f < at + PIN_SLIDE:
                return ease((f - at) / PIN_SLIDE)
            return 1 - ease((f - stop) / (end - 1 - stop)) if leaves and f > stop else 1

        track = []
        for f in sorted(frames):
            x, y = screen(px, row, f)
            track.append((f, x - base[0], y - base[1], alpha(f)))
        return base, track, sorted(runs)

    @staticmethod
    def visible(row, late, at, end):
        if late is None:
            return True
        poses = row["frames"]
        return all(poses[min(f - row["a"], len(poses) - 1)] >= late for f in range(at, end))

    def require_visible(self, row, late, at, end, anchor):
        require(
            self.visible(row, late, at, end),
            f"Ancla oculta en esa pose · {anchor} (visible desde la pose {late})",
        )

    @staticmethod
    def ring_box(x, y):
        half = RING_SIZE / 2
        return [x - half, y - half, x + half, y + half]

    def ring_fits(self, row, px, at):
        """The ring, at its final size, stays inside the stage at every frame."""
        from anchors import screen

        for f in sorted({*range(at, at + RING_FRAMES, 2), at + RING_FRAMES - 1}):
            box = self.ring_box(*screen(px, row, f))
            if not (40 <= box[0] and box[2] <= 1880 and 24 <= box[1] and box[3] <= 870):
                return False
        return True

    @staticmethod
    def pin_room(row, px, at, end, base):
        """The model's opaque box over the pin's own life [at, end), taken relative to the anchor and put back
        at the anchor's place on `at`: the label follows the anchor, so it clears the model on every frame.
        A strip that changes place (or is pushed) is not judged by its union over the whole strip."""
        from anchors import screen

        rel = None
        for f in range(at, end):
            x, y = screen(px, row, f)
            u = screen_box(row["extent"], [sample(row, f)[:3]])
            r = [u[0] - x, u[1] - y, u[2] - x, u[3] - y]
            rel = r if rel is None else [min(rel[0], r[0]), min(rel[1], r[1]), max(rel[2], r[2]), max(rel[3], r[3])]
        return [base[0] + rel[0], base[1] + rel[1], base[0] + rel[2], base[1] + rel[3]]

    def pin(self, strip, px, name, text, at, end, late=None, blocked=(), side=None):
        """A label tied to a model anchor by a 3 px stroke. The label sits outside the model's opaque box,
        on the first side with room, and both follow the anchor at every frame (slide in, fade out).
        `side` asks for one side only, when the stroke would cross another part and seem to name it."""
        require(side in (None, *PIN_SIDES), "Lado de rótulo desconocido · " + str(side))
        row = self.items[strip]
        require(row["kind"] == "model" and row["a"] <= at < end <= row["b"], "Rótulo fuera de la tira · " + name)
        leaves = end < self.duration
        need = PIN_SLIDE + PIN_EXIT + 2 if leaves else PIN_SLIDE + 2
        require(end - at >= need, "Rótulo demasiado breve · " + name)
        self.require_visible(row, late, at, end, name)
        require(row.get("box"), "Falta la caja de la maqueta · " + name)
        (ax, ay), track, runs = self.anchor_track(row, px, at, end, leaves)
        face = self.art.face("Fuerte", PIN_SIZE)
        w, h = round(face.getlength(text) * 1.02), round(PIN_SIZE * 0.52)
        box = row.get("box")
        require(box, "Falta la caja de la maqueta · " + name)
        if row.get("extent"):
            box = self.pin_room(row, px, at, end, (ax, ay))
        solid = [box]
        others = [t["box"] for t in self.items if t["kind"] == "text" and t["a"] < end and t["b"] > at]
        tx = min(max(ax - w / 2, 40), 1880 - w)
        sides = [  # label box, stroke from the label edge to the anchor, whether the stroke meets the label
            ([box[2] + PIN_GAP, ay - h, box[2] + PIN_GAP + w, ay + h], (ax, ay, box[2] + PIN_GAP, ay), True),
            ([box[0] - PIN_GAP - w, ay - h, box[0] - PIN_GAP, ay + h], (box[0] - PIN_GAP, ay, ax, ay), True),
            ([tx, box[1] - PIN_GAP - 2 * h, tx + w, box[1] - PIN_GAP], (ax, box[1] - PIN_GAP, ax, ay),
             tx + 8 <= ax <= tx + w - 8),
            ([tx, box[3] + PIN_GAP, tx + w, box[3] + PIN_GAP + 2 * h], (ax, ay, ax, box[3] + PIN_GAP),
             tx + 8 <= ax <= tx + w - 8),
        ]  # fmt: skip
        chosen = None
        for rect, line, joined in sides if side is None else [sides[PIN_SIDES.index(side)]]:
            if not joined or max(abs(line[2] - line[0]), abs(line[3] - line[1])) < 1:
                continue
            at_rest = [[rect[0] + dx, rect[1] + dy, rect[2] + dx, rect[3] + dy] for _, dx, dy, _ in track]
            for enter in (PIN_SLIDE * 3 + 2, -(PIN_SLIDE * 3 + 2)):
                start = at_rest[0]
                first = [start[0], start[1] + enter, start[2], start[3] + enter]  # where the slide begins
                inside = all(
                    40 <= m[0] and m[2] <= 1880 and PIN_TOP <= m[1] and m[3] <= 870 for m in [first, *at_rest]
                )
                near = [[o[0] - PIN_TEXT_GAP, o[1] - PIN_TEXT_GAP, o[2] + PIN_TEXT_GAP, o[3] + PIN_TEXT_GAP]
                        for o in others]  # fmt: skip
                clear = not any(overlaps(m, o) for m in at_rest for o in [*near, *solid, *blocked])
                clear = clear and not any(overlaps(first, o) for o in others)
                # The stroke may cross the model, never a label (a headline above, a detail below).
                lx0, ly0, lx1, ly1 = line
                seg = [min(lx0, lx1) - PIN_STROKE, min(ly0, ly1) - PIN_STROKE,
                       max(lx0, lx1) + PIN_STROKE, max(ly0, ly1) + PIN_STROKE]  # fmt: skip
                clear = clear and not any(
                    overlaps([seg[0] + dx, seg[1] + dy, seg[2] + dx, seg[3] + dy], o)
                    for _, dx, dy, _ in track
                    for o in others
                )
                if inside and clear:
                    chosen = (rect, line, enter)
                    break
            if chosen:
                break
        require(chosen, "Sin sitio para el rótulo · " + name)
        rect, (x0, y0, x1, y1), enter = chosen
        keys = [(f, dx, dy + (enter * (1 - ease((f - at) / PIN_SLIDE)) if f < at + PIN_SLIDE else 0), alpha)
                for f, dx, dy, alpha in track]  # fmt: skip
        self.text(at, end, round(rect[0]), round((rect[1] + rect[3]) / 2), text, PIN_SIZE, w + 20, WHITE, "Fuerte",
                  minimum=PIN_SIZE, role="pin")  # fmt: skip
        index = len(self.items) - 1
        label = self.items[index]
        self.keyed(index, [[f, label["x"] + dx, label["y"] + dy, 1, alpha] for f, dx, dy, alpha in keys])
        if runs:
            label["linear"] = runs
        horizontal = y0 == y1
        length = max(PIN_STROKE, ceil(abs(x1 - x0) if horizontal else abs(y1 - y0)))
        sw, sh = (length, PIN_STROKE) if horizontal else (PIN_STROKE, length)
        path = self.art.texture(shape, sw, sh, CYAN, 0, None, 1)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        self.put("image", at, end, cx, cy, 11, name + " · trazo", path=path, role="pin", grow=0, width=sw,
                 keys=[[f, round(cx + dx, 2), round(cy + dy, 2), 1, alpha] for f, dx, dy, alpha in keys],
                 **({"linear": runs} if runs else {}))  # fmt: skip
        return strip

    def ring(self, strip, px, name, at, late=None, color=CYAN):
        """A ring that grows once over the anchor (RING_FRAMES frames) and fades away."""
        from anchors import screen

        row = self.items[strip]
        end = at + RING_FRAMES
        require(row["kind"] == "model" and row["a"] <= at and end <= row["b"], "Anillo fuera de la tira · " + name)
        self.require_visible(row, late, at, end, name)
        require(self.ring_fits(row, px, at), "Sin sitio para el anillo · " + name)
        # Only two keys on a still strip; every frame when the anchor moves (a ring lasts 14 frames).
        frames = [at, end - 1]
        if self.anchor_moves(row, px, at, end - 1):
            frames = list(range(at, end))
        keys = []
        for f in frames:
            e = ease((f - at) / (RING_FRAMES - 1))
            x, y = screen(px, row, f)
            keys.append([f, round(x, 2), round(y, 2), round(0.3 + 0.7 * e, 4), round(1 - e, 4)])
        path = self.art.texture(shape, RING_SIZE, RING_SIZE, None, RING_SIZE // 2, color, 5)
        self.put("image", at, end, keys[0][1], keys[0][2], 12, name + " · anillo", path=path, role="ring", grow=0,
                 width=RING_SIZE, keys=keys)  # fmt: skip
        return strip

    def icon(self, icon, size, color=None):
        """Texture of a traveller or node icon. The two original icons are cyan only; the others take a tone."""
        if icon in icons.PAINTERS:
            require(color is None or color in NODE_COLORS, "Color de icono desconocido · " + str(color))
            return self.art.texture(ICONS[icon], size, NODE_COLORS[color or "cyan"], icons.REV)
        require(color in (None, "cyan"), f"El icono {icon} solo va en cian · usa uno de {', '.join(icons.PAINTERS)}")
        return self.art.texture(ICONS[icon], size)

    def travel(
        self, icon, points, a, b, size=TRAVELLER, layer=TRAVEL_LAYER, *, linear=False, trail=False, color=None
    ):
        """A traveller (spec §3): an icon through screen points [(frame, x, y)], one eased key per point.
        It fades in on the first point before leaving and fades out on the last one after arriving,
        inside [a, b). With `linear` the points already carry their easing (an arc): every leg runs at
        constant speed. With `trail`, three ghosts follow it and die out. Returns the row index."""
        name = "Viajero · " + icon
        half = size / 2
        for _, x, y in points:
            require(
                40 + half <= x <= 1880 - half and 24 + half <= y <= 870 - half, "Viajero fuera del escenario · " + icon
            )
        depart, arrive = points[0][0], points[-1][0]
        require(a <= depart and arrive < b, "Viajero fuera de su paso · " + icon)
        tail = min(TRAVEL_OUT, b - 1 - arrive)
        require(tail >= 6, "El viajero llega sin tiempo para salir · " + icon)
        lead = min(TRAVEL_IN, depart - a)
        keys = [[f, round(x, 2), round(y, 2), 1, 1] for f, x, y in points]
        if lead:
            keys.insert(0, [depart - lead, *keys[0][1:3], 1, 0])
        keys.append([arrive + tail, *keys[-1][1:3], 1, 0])
        # Distance covered along the eased path, frame by frame: no window under 15 frames above 1,400 px.
        straight = [k[0] for k in keys if depart <= k[0] < arrive] if linear else []
        probe = {"keys": keys, "linear": straight}
        spots = [sample(probe, f)[:2] for f in range(depart, arrive + 1)]
        run = [0.0]
        for (x0, y0), (x1, y1) in zip(spots, spots[1:]):
            run.append(run[-1] + ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
        span = TRAVEL_SPAN - 1
        require(
            all(run[min(i + span, len(run) - 1)] - run[i] <= TRAVEL_REACH for i in range(len(run))),
            "Viajero demasiado rápido · " + icon,
        )
        art = self.icon(icon, size, color)
        if trail:
            # Put first, so the traveller itself takes a higher channel and stays on top.
            for delay, alpha, scale in TRAIL:
                last = arrive + delay
                ghost = [
                    [f, *(round(v, 2) for v in spots[min(f - delay, arrive) - depart]), scale,
                     round(alpha * min(1, (last - f) / delay), 4)]
                    for f in range(depart + delay, last + 1)
                ]  # fmt: skip
                # The traveller's own tail (6 frames or more) covers the longest delay: never dropped in silence.
                require(len(ghost) > 1 and last <= keys[-1][0], "Estela sin tiempo · " + icon)
                self.put(
                    "image", ghost[0][0], last + 1, *ghost[0][1:3], layer, name + " · estela",
                    path=art, role="trail", keys=ghost, linear=[k[0] for k in ghost[:-1]],
                )  # fmt: skip
        extra = {"linear": straight} if straight else {}
        self.put(
            "image", keys[0][0], keys[-1][0] + 1, *keys[0][1:3], layer, name,
            path=art, role="traveller", keys=keys, **extra,
        )  # fmt: skip
        return len(self.items) - 1

    def stamp(self, text, color, tilt, at, end, spot, moving=False):
        """An ink stamp (version 2): it falls on `spot(frame)` at `at`, squashes, settles and stays until
        the beat ends, where it fades out. It follows its anchor when the strip under it moves, with a key
        every `moving` frames."""
        name = "Sello · " + text
        require(end - at >= STAMP_MIN, "Sello sin tiempo para leerse · " + text)
        face = self.art.face("Fuerte", icons.SEAL_SIZE)
        w, h = icons.seal_box(face.getlength(text), tilt)
        path = self.art.texture(icons.seal, text, NODE_COLORS[color], tilt, str(self.art.fonts["Fuerte"]), icons.REV)
        out = end - 1 - STAMP_OUT
        settled = at + STAMP_IN[-1][0]
        frames = {at + f: (scale, alpha) for f, scale, alpha in STAMP_IN}
        if moving:
            frames.update({f: (1, 1) for f in range(settled, out, moving)})
        frames[out] = (1, 1)
        frames[end - 1] = (1, 0)
        keys = []
        for f in sorted(frames):
            x, y = spot(f)
            scale, alpha = frames[f]
            keys.append([f, round(x, 2), round(y, 2), scale, alpha])
            if alpha and scale == 1:
                box = [x - w / 2, y - h / 2, x + w / 2, y + h / 2]
                require(inside(box, SCREEN), "Sello fuera del escenario · " + text)
                for row in self.items:
                    if row["kind"] == "text" and row["a"] <= f < row["b"] and sample(row, f)[3] > 0:
                        tx, ty = sample(row, f)[:2]
                        dx, dy = tx - row["x"], ty - row["y"]
                        x0, y0, x1, y1 = row["box"]
                        require(
                            not overlaps(box, [x0 + dx, y0 + dy, x1 + dx, y1 + dy]),
                            f"El sello pisa un rótulo · {text} · {row['text']}",
                        )
        self.put(
            "image", at, end, *keys[0][1:3], STAMP_LAYER, name, path=path, role="stamp", keys=keys, width=w,
            linear=[k[0] for k in keys if settled <= k[0] < out],
        )  # fmt: skip
        return len(self.items) - 1

    def diagram(self, a, b, data, n):
        """A diagram beat (spec §6), already bound by `bind_diagram`. Nodes, arrows and marks enter on
        their words and stay to the end of the beat. Returns {node id: (x, y, frame fully on screen)}."""
        timed, nodes, edges = data["timed"], data["nodes"], data.get("edges") or []

        def measure(text, size):
            return self.art.face(NODE_FONT, size).getlength(text)

        sizes = []
        for node in nodes:
            w, h = diagram.node_size(node["label"], measure)
            sizes.append((w + (NODE_ICON + diagram.PAD_X // 2 if node.get("icon") else 0), h))
        centres = diagram.place(data["arrange"], sizes)
        boxes = diagram.boxes_of(centres, sizes)
        slides, leaves, where = [], [], {}

        def on_time(f, what):
            require(a <= f and f + max(ENTER, GROW) < b, "Entra sin tiempo dentro de su paso · " + what)

        def clear_of_nodes(first, what):
            for row in self.items[first:]:
                clear = not any(overlaps(row["box"], box) for box in boxes)
                require(clear, "Un rótulo del diagrama pisa un nodo · " + what)

        for node, (cx, cy), (w, h) in zip(nodes, centres, sizes):
            f = timed["nodes"][node["id"]]
            on_time(f, "nodo " + node["id"])
            ink = NODE_COLORS[node["color"]]
            path = self.art.texture(shape, w, h, PANEL, NODE_RADIUS, ink, 3)
            self.put("image", f, b, cx, cy, 9, "Nodo · " + node["id"], path=path, role="node", width=w, height=h)
            slides.append(len(self.items) - 1)
            x = cx
            if node.get("icon"):
                left = cx - w / 2 + diagram.PAD_X
                icon = self.icon(node["icon"], NODE_ICON)
                name = "Icono · " + node["id"]
                self.put("image", f, b, left + NODE_ICON / 2, cy, 9, name, path=icon, role="node-icon")
                slides.append(len(self.items) - 1)
                x = cx + (NODE_ICON + diagram.PAD_X // 2) / 2
            first = len(self.items)
            # Same face, size and width as node_size measured: the same line breaks, never a smaller size.
            inner = diagram.MAX_NODE_W - 2 * diagram.PAD_X
            size = diagram.LABEL_PT
            self.text(f, b, x, cy, node["label"], size, inner, ink, NODE_FONT, lines=diagram.MAX_LINES,
                      minimum=size, align="CENTER", role="node-label", paper=PANEL)  # fmt: skip
            slides += range(first, len(self.items))
            where[node["id"]] = (cx, cy, f + ENTER)
        index = {node["id"]: i for i, node in enumerate(nodes)}
        returns = {(e["from"], e["to"]) for e in edges if e.get("back")}
        lines = []
        for k, e in enumerate(edges):
            name = f"{e['from']} → {e['to']}"
            i, j = index[e["from"]], index[e["to"]]
            back = bool(e.get("back"))
            paired = not back and (e["to"], e["from"]) in returns
            seg = diagram.edge(centres[i], centres[j], sizes[i], sizes[j], back, paired)
            require(
                not any(diagram.crosses(seg, box) for m, box in enumerate(boxes) if m not in (i, j)),
                "La flecha cruza otro nodo · " + name,
            )
            f = timed["edges"][k]
            on_time(f, "flecha " + name)
            x0, y0, x1, y1 = seg
            length = round(hypot(x1 - x0, y1 - y0))
            angle = round(degrees(atan2(y1 - y0, x1 - x0)), 2) % 360
            turn = {"angle": angle} if angle else {}  # a row without angle grows left to right, as before
            cx, cy = round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2)
            shaft = self.art.texture(arrow, length, HEAD_W, MUTED, SHAFT, 0)
            full = self.art.texture(arrow, length, HEAD_W, MUTED, SHAFT, HEAD)
            row = dict(role="arrow", width=length, **turn)
            self.put("image", f, f + GROW, cx, cy, 10, "Flecha · " + name, path=shaft, grow=GROW - 1, **row)
            self.put("image", f + GROW, b, cx, cy, 10, "Flecha · " + name, path=full, **row)
            leaves.append(len(self.items) - 1)
            vertical = abs(y1 - y0) > abs(x1 - x0)
            # Horizontal: the label above (a return arrow: below). Vertical: beside the arrow's own lane.
            above = not back
            lines.append((seg, vertical, above, bool(e.get("label")), paired))  # paired: a vertical label on the left
            if e.get("label"):
                first = len(self.items)
                if vertical:
                    left = paired
                    tx = cx - SIDE_X if left else cx + SIDE_X
                    self.text(f, b, tx, cy, e["label"], EDGE_LABEL, 560, MUTED, "Medio",
                              align="RIGHT" if left else "LEFT", role="arrow-label")  # fmt: skip
                else:
                    ty = cy - SIDE if above else cy + SIDE
                    self.text(f, b, cx, ty, e["label"], EDGE_LABEL, length + 2 * diagram.GAP, MUTED, "Medio",
                              align="CENTER", role="arrow-label")  # fmt: skip
                clear_of_nodes(first, e["label"])
                slides += range(first, len(self.items))
        marks = data.get("marks") or []
        groups = {}
        for k, mark in enumerate(marks):
            groups.setdefault((timed["mark_edges"][k], mark["side"]), []).append(k)
        for (edge, side), members in groups.items():
            (x0, y0, x1, y1), vertical, above, labelled, label_left = lines[edge]
            for rank, k in enumerate(members):
                mark = marks[k]
                f = timed["marks"][k]
                on_time(f, "marca " + mark["text"])
                t = (rank + 0.5) / len(members)  # in declaration order, along the arrow's direction
                px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                first = len(self.items)
                if vertical:
                    left = side == "top"
                    # On the label's side the mark steps one row away from the label (the arrow's middle),
                    # as a horizontal arrow's mark steps one row further out.
                    if labelled and left == label_left:
                        py += MARK_STEP if py >= (y0 + y1) / 2 else -MARK_STEP
                    self.text(f, b, px - SIDE_X if left else px + SIDE_X, py, mark["text"], MARK, 360, AMBER, "Cifras",
                              align="RIGHT" if left else "LEFT", role="mark")  # fmt: skip
                else:
                    out = SIDE + (MARK_STEP if labelled and above == (side == "top") else 0)
                    self.text(f, b, px, py - out if side == "top" else py + out, mark["text"], MARK, 360, AMBER,
                              "Cifras", align="CENTER", role="mark")  # fmt: skip
                clear_of_nodes(first, mark["text"])
                slides += range(first, len(self.items))
        for i in slides:
            self.slide(i, ENTER)
        if b < n:
            # Everything leaves with the beat, as the labels of `explain` do (an exit splits a keyed row).
            for i in [*slides, *leaves]:
                row = self.items[i]
                if row["b"] - 8 > (row["keys"][-1][0] if row.get("keys") else row["a"]):
                    self.exit(i)
        return where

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

    def answer_column(self, q, trapped):
        """Version 2: lay out the answer and its explanation in a 960 px column, or None if they do not fit.
        Returns (answer size, explanation size, explanation line count, explanation centre y, model bottom,
        drop), where `drop` lowers the whole column to share its axis with the model (version 3; 0 before)."""
        try:
            size, lines = self.art.lines(q["options"][q["answer"]], ANSWER_WIDTH, 67, 56, 2, "Titulo")
        except ValueError:
            return None
        floor = 668 if trapped else 850  # the trap panel starts at 693
        bottom = 302 + (len(lines) - 1) * size * 0.575 + size * 0.52
        for pt in range(50, 43, -1):
            try:
                _, rows = self.art.lines(q["why"], ANSWER_WIDTH, pt, pt, 12, "Medio")
            except ValueError:
                return None
            first = bottom + 36 + pt * 0.52
            last = first + (len(rows) - 1) * pt * 1.15 + pt * 0.52
            if last <= floor:
                spare = (150 + floor - 12 - (164 + last)) / 2 if self.finish else 0
                drop = round(min(max(spare, 0), acabado.ANSWER_DROP))
                return size, pt, len(rows), first + (len(rows) - 1) * pt * 0.575, floor, drop
        return None

    def answer_model(self, reveal, end, model, floor):
        """Version 2: the scene's model enters at the answer, on the right. Returns its strip index.
        The box may be a callable: it is read only here, once the column is known to be used, so a question
        whose answer takes the full width never asks for a box the first pass did not list.
        `self.answer` keeps the strip and its room (the column above the floor) for the default push."""
        uid, frame, box = model
        frames = list(frame) if isinstance(frame, (list, tuple)) else [frame]
        box = box() if callable(box) else box
        cx, top = (ANSWER_LEFT + ANSWER_RIGHT) / 2, 150
        require(box, "La maqueta no tiene caja de vista previa · " + self.data["id"])
        wide, high = box[2] - box[0], box[3] - box[1]
        scale = min(0.77, (ANSWER_RIGHT - ANSWER_LEFT) / wide, (floor - 12 - top) / high)
        x = cx - ((box[0] + box[2]) / 2 - POSE[0] / 2) * scale
        y = (top + floor - 12) / 2 - ((box[1] + box[3]) / 2 - POSE[1] / 2) * scale
        frame_box = screen_box((POSE, box), [(x, y, scale)])
        i = self.model(reveal, end, uid, frames, round(x, 2), round(y, 2), round(scale, 4), 0, frame_box)
        self.answer = dict(index=i, stage=(ANSWER_LEFT, top, ANSWER_RIGHT, floor - 12), settled=reveal + 10)
        return self.slide(i, 10)

    def quiz(self, a, end, q, art, clock, version=1, model=None):
        """One neutral board through countdown. Explanation starts on the first frame after it.
        Version 2 with a model: the answer shares its column with the scene's model (spec §8)."""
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
        low = acabado.QUIZ_DROP if self.finish else 0  # version 3: air between the brand and the question
        self.text(a, reveal, 110, 143 + low, tag, 34, 1400, CYAN, "Cifras")
        if "proposals" in art:
            self.text(a, reveal, 105, 240 + low, art["ask"], 62, 1440, key=True)
            self.text(a, reveal, 110, 322 + low, art["prompt"], 44, 1460, MUTED, "Medio")
            for i, proposal in enumerate(art["proposals"]):
                self.text(
                    a,
                    reveal,
                    110 + i * 764,
                    390 + low,
                    "AB"[i] + " · " + proposal,
                    48,
                    725,
                    CYAN,
                    "Medio",
                    key=True,
                )
        else:
            self.text(
                a, reveal, 110, 243 + low, q.get("scenario") or q["objective"], 40, 1440, MUTED, "Medio", lines=3
            )
            self.text(a, reveal, 110, 377 + low, q["q"], 48, 1440, lines=2)
        self.rect(a, reveal, 110, 445 + low, 1680, 2, LINE)
        # All choices have identical color, type and duration, including before the question is heard.
        size = min(self.art.lines(t, 1530, 48, 35, 2, "Medio")[0] for t in q["options"])
        if any(len(self.art.lines(t, 1530, size, 35, 2, "Medio")[1]) > 1 for t in q["options"]):
            size = min(size, 39)
        for i, option in enumerate(q["options"]):
            y = 506 + low + 95 * i
            self.index(a, reveal, 113, y, "ABCD"[i], MUTED)
            self.text(
                a, reveal, 223, y, option, size, 1530, WHITE, "Medio", lines=2, minimum=size, role="option"
            )
        # No colored ring on the correct option, including the final frame of the pause.
        self.rect(a, reveal, 1605, 191 + low, 177, 177, PANEL, 88, LINE, thickness=4)
        self.text(a, count, 1694, 277 + low, "?", 84, 128, CYAN, "Titulo", align="CENTER", paper=PANEL)
        self.rect(count, reveal, 1619, 389 + low, 150, 6, CYAN, r=3, role="timer", grow=reveal - count - 1)
        for f in range(count, reveal, 30):
            self.text(
                f,
                min(f + 30, reveal),
                1694,
                277 + low,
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
        after = art.get("after")
        if version >= 2 and (q.get("reveal") or {}).get("still"):
            require((q["reveal"]).get("stillWhy"), "Falta el motivo de la quietud · pregunta " + self.data["id"])
            self.data["questions"][-1]["still"] = True
            self.data["questions"][-1]["stillWhy"] = q["reveal"]["stillWhy"]
        column = self.answer_column(q, trap < end) if version >= 2 and model and not after else None
        if column:
            size, pt, count_lines, middle, floor, drop = column
            self.text(reveal, end, 107, 185 + drop, "RESPUESTA  ·  " + ans, 40, ANSWER_WIDTH, CYAN, "Cifras", role="answer")
            self.text(reveal, end, 106, 302 + drop, q["options"][q["answer"]], size, ANSWER_WIDTH, WHITE, "Titulo",
                      lines=2, minimum=size, key=True)  # fmt: skip
            self.text(reveal, end, 110, round(middle) + drop, q["why"], pt, ANSWER_WIDTH, MUTED, "Medio",
                      lines=count_lines, minimum=pt)  # fmt: skip
            self.answer_model(reveal, end, model, floor)
            if trap < end:
                self.trap_panel(trap, end, q)
            return
        self.text(reveal, end, 107, 185, "RESPUESTA  ·  " + ans, 40, 1300, CYAN, "Cifras", role="answer")
        self.text(
            reveal, end, 106, 302, q["options"][q["answer"]], 67, 1640, WHITE, "Titulo", lines=2, key=True
        )
        if after and version >= 2:
            self.after_panel(reveal, end, after)
        elif after:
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
            self.trap_panel(trap, end, q)

    def after_panel(self, reveal, end, after):
        """Version 2 (R22): the calculation builds up. The answer line («RESPUESTA · X» and the option) is on
        screen, fully visible, at the answer, as in version 1: the question rows are gone on that frame, so
        sliding it in from alpha 0 left the body empty. Then top, bottom, the divider with the result, and the
        note enter ~45 frames apart, each text sliding in."""
        step = min(AFTER_STEP, (end - reveal - 2 * AFTER_SLIDE) // 4)
        require(step >= 12, "La explicación no deja tiempo para entrar poco a poco · " + self.data["id"])
        at = reveal

        def enter(draw):
            nonlocal at
            at += step
            before = len(self.items)
            draw(at)
            for row in range(before, len(self.items)):
                if self.items[row]["kind"] == "text":
                    self.slide(row, AFTER_SLIDE)

        for i, name in enumerate(("top", "bottom")):
            y = 465 + i * 119

            def draw(t, i=i, name=name, y=y):
                self.index(t, end, 113, y, "AB"[i])
                self.text(t, end, 226, y, after[name], 60, 660, WHITE, "Cifras", key=True)

            enter(draw)

        def result(t):
            self.rect(t, end, 860, 421, 3, 200, LINE)
            self.text(t, end, 956, 486, after["result"], 91, 760, AMBER, "Titulo", key=True)

        enter(result)
        enter(lambda t: self.text(t, end, 960, 590, after["note"], 40, 820, MUTED, "Medio", lines=2))

    def trap_panel(self, trap, end, q):
        self.rect(trap, end, 110, 693, 1670, 143, PANEL, 22)
        tag = "ABCD"[q["trap"]]
        self.text(trap, end, 145, 761, "TRAMPA  " + tag, 39, 265, AMBER, "Cifras", role="trap", paper=PANEL)
        self.text(
            trap, end, 424, 761, q["trapWhy"], 43, 1310, WHITE, "Medio", lines=2, role="trap", paper=PANEL
        )

    def explain(self, a, b, data, earlier, result_at, exam, layout="lateral", eyebrow=None):
        style = data.get("style", "normal")
        start = a
        label = data["big"]
        detail = data.get("detail")
        accent = AMBER if style in ("question", "warning") else CYAN
        if self.columned(layout, style):
            card = exam if style == "closing" and exam else None
            tone = AMBER if exam or style == "warning" else CYAN
            acabado.column(self, a, b, layout, eyebrow, card["text"] if card else label, detail or (label if card else None),
                           tone, accent if style == "warning" else MUTED, bool(card))  # fmt: skip
            if exam:
                self.exam_card(a, b, exam)
            return
        if layout != "lateral":
            # A short headline in the eyebrow's band (190-250); the model scales down, never the text.
            self.text(a, b, 110, acabado.CAPTION if self.finish else 220, label, 52, 1700, WHITE, "Titulo", minimum=48, key=True)
            if layout == "protagonista" and detail:
                ink = AMBER if style == "warning" else MUTED
                self.text(a, b, 960, 815, detail, 44, 1700, ink, "Medio", minimum=40, align="CENTER")
            if layout == "doble":
                under = (detail, (data.get("second") or {}).get("label"))
                require(all(under), "Falta el rótulo de cada maqueta · doble")
                for x, words in zip((STAGES["izquierda"], STAGES["derecha"]), under):
                    centre = (x[0] + x[2]) // 2
                    self.text(a, b, centre, 805, words, 44, 840, WHITE, "Medio", minimum=40, align="CENTER")
            return
        if style == "formula":
            self.fraction(a, b, data, result_at)
        elif style in ("times", "steps"):
            steps = data.get("rows") or [
                (s["big"], s["detail"]) for s in [*earlier, data] if s.get("style") == style
            ]
            require(1 <= len(steps) <= 3, "Divide los pasos en dos planos")
            self.text(a, b, 108, 328, data.get("title", "El ciclo de servicio"), 75, 800, key=True)
            for i, (term, explanation) in enumerate(steps):
                a = data.get("rowFrames", {}).get(i + 1, start)
                y = 455 + i * (176 if len(steps) < 3 else 138)
                ink = [CYAN, AMBER, WHITE][i]
                self.index(a, b, 110, y + 20, str(i + 1), ink)
                self.text(a, b, 215, y - 5, term, 57, 690, ink, key=True)
                self.text(a, b, 215, y + 61, explanation, 42, 698, MUTED, "Medio", lines=1)
        elif style == "cifra":
            datos.counter(self, a, b, data)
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
            self.exam_card(start, b, exam)

    def columned(self, layout, style):
        """True if the step writes its text in the column of version 3 (acabado.column), eyebrow included."""
        return self.finish and layout in BESIDE and (layout != "lateral" or style in FRONT_STYLES)

    def exam_card(self, a, b, exam):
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


def extend_strip(board, runs, a, b, uid, frames, placement, spot, still, push=True, place=None):
    """Version 2: consecutive beats with the same model share one strip while they keep its place.
    A question, a reading pause, a message, a model change or a still beat starts a new one.
    `spot` is (model, focus, inset); `place` is ("lateral", y, scale) or a named place of STAGES.
    A change of layout keeps the strip and records a cut where default_motion moves it.
    A change of `focus` alone is part of `spot`, so it starts a new strip (a cut, no move)."""
    place = place or ("lateral", placement.get("y", 488), placement.get("scale", 0.77))
    run = runs[-1] if runs else None
    row = board.items[run["index"]] if run else None
    if run and not still and not run["still"] and run["spot"] == spot and row["b"] == a:
        last = run["places"][-1][1]
        if place == last or place[0] != last[0]:
            require(
                not any(
                    r is not row and r["ch"] == row["ch"] and r["a"] < b and r["b"] > row["b"]
                    for r in board.items
                ),
                "Demasiadas capas · " + uid,
            )
            poses = row["frames"]
            row["frames"] = poses + [poses[-1]] * (a - row["a"] - len(poses)) + frames
            row["b"] = b
            if place != last:
                run["places"].append((a, place))
            return
    index = board.model(a, b, uid, frames, **placement)
    runs.append(
        dict(index=index, spot=spot, still=still, push=push and not still, focus=spot[1], places=[(a, place)])
    )


def preview_boxes(job, assets, wanted, pad=12):
    """Opaque box of each (model, pose) in full pose pixels (1120 x 1024). Only the start, middle and
    end of each clip the strips use are measured (and its EXTREMOS, if the miniature declares any), on
    the 560 x 512 previews that `previa` renders anyway; every pose of the clip gets the union of those
    boxes, padded to cover the poses between.
    A pose outside every clip is measured on its own. Returns the accessor `pose_box(uid, frame)`."""
    from PIL import Image

    from plates import frames_for, opaque_box, peaks

    groups = {}  # (uid, measured frames) -> poses that take their union
    for uid, frames in wanted.items():
        clips = list(assets[uid]["clips"].values())
        tops = peaks(uid, assets[uid])
        for frame in frames:
            spans = [(lo, hi) for lo, hi in clips if lo <= frame <= hi]
            for lo, hi in spans:
                measured = lo, (lo + hi) // 2, hi, *(f for f in tops if lo < f < hi)
                groups.setdefault((uid, measured), set()).update(range(lo, hi + 1))
            if not spans:
                groups.setdefault((uid, (frame,)), set()).add(frame)
    requests = {}
    for uid, measured in groups:
        requests.setdefault(uid, set()).update(measured)
    images = frames_for(job, assets, {uid: sorted(f) for uid, f in requests.items()}, preview=True)
    measures = {}
    for uid, frames in requests.items():
        for frame in frames:
            path = images.get(uid, {}).get(frame)
            require(path is not None, f"Falta la pose de vista previa · {uid} · {frame}")
            with Image.open(path) as image:
                w, h = image.size
            box = opaque_box(str(path))
            require(box, f"Pose vacía · {uid} · {frame}")
            kx, ky = POSE[0] / w, POSE[1] / h
            measures[uid, frame] = [box[0] * kx, box[1] * ky, box[2] * kx, box[3] * ky]
    boxes = {}
    for (uid, measured), poses in groups.items():
        found = [measures[uid, f] for f in measured]
        union = [min(b[0] for b in found), min(b[1] for b in found), max(b[2] for b in found), max(b[3] for b in found)]
        for frame in poses:
            old = boxes.get((uid, frame), union)
            boxes[uid, frame] = [min(old[0], union[0]), min(old[1], union[1]),
                                 max(old[2], union[2]), max(old[3], union[3])]  # fmt: skip
    for key, (x0, y0, x1, y1) in boxes.items():
        boxes[key] = [max(0, x0 - pad), max(0, y0 - pad), min(POSE[0], x1 + pad), min(POSE[1], y1 + pad)]

    def pose_box(uid, frame):
        require((uid, frame) in boxes, f"Falta la caja de la pose · {uid} · {frame}")
        return boxes[uid, frame]

    return pose_box


def opaque_extent(row, pose_box):
    """Pose size and opaque box over every pose of a model row, or None without an accessor."""
    return pose_extent(row["id"], row["frames"], pose_box)


def pose_extent(uid, frames, pose_box):
    """Pose size and opaque box over the given poses of one model, or None without an accessor."""
    if pose_box is None:
        return None
    boxes = [pose_box(uid, f) for f in sorted(set(frames))]
    return POSE, [min(b[0] for b in boxes), min(b[1] for b in boxes),
                  max(b[2] for b in boxes), max(b[3] for b in boxes)]  # fmt: skip


def screen_box(extent, placements):
    """Screen box of an opaque extent for strips centred at (x, y) with a scale, over all placements."""
    (w, h), (u0, v0, u1, v1) = extent
    xs, ys = [], []
    for x, y, s in placements:
        xs += [x + (u0 - w / 2) * s, x + (u1 - w / 2) * s]
        ys += [y + (v0 - h / 2) * s, y + (v1 - h / 2) * s]
    return [int(min(xs)), int(min(ys)), ceil(max(xs)), ceil(max(ys))]


def inside(box, area):
    return area[0] <= box[0] and area[1] <= box[1] and box[2] <= area[2] and box[3] <= area[3]


def fit(extent, stage, most=MAX_SCALE):
    """(x, y, scale) that centres the opaque box in the stage at the largest scale that fits (≤ `most`)."""
    (w, h), (u0, v0, u1, v1) = extent
    left, top, right, bottom = stage
    s = floor(min(most, (right - left) / (u1 - u0), (bottom - top) / (v1 - v0)) * 1e4) / 1e4
    while True:
        x = round((left + right) / 2 - ((u0 + u1) / 2 - w / 2) * s, 2)
        y = round((top + bottom) / 2 - ((v0 + v1) / 2 - h / 2) * s, 2)
        if inside(screen_box(extent, [(x, y, s)]), stage):
            return x, y, s
        s = round(s - 1e-4, 4)  # rounding of the screen box: shave a hair off the scale


def push_room(row, extent, focus, labels, base=None, stage=None):
    """Largest push scale (≤ 1.0) whose opaque box stays on stage (x 40-1880, y 24-870, so the caption
    band stays free), inside the composition's `stage` if one is given, and clear of the labels around
    the strip, from the place `base` (x, y, scale)."""
    if extent is None:
        return MAX_SCALE
    x0, y0, s0 = base or (row["x"], row["y"], row["scale"])
    dx, dy = (focus[0] - POSE[0] / 2, focus[1] - POSE[1] / 2) if focus else (0, 0)

    def clear(s):
        box = screen_box(extent, [(x0 - dx * (s - s0), y0 - dy * (s - s0), s)])
        on_stage = inside(box, SCREEN) and (stage is None or inside(box, stage))
        return on_stage and not any(overlaps(box, t["box"]) for t in labels)

    if not clear(s0):
        return s0  # off stage or on a label already at the base scale: no push
    if clear(MAX_SCALE):
        return MAX_SCALE
    lo, hi = s0, MAX_SCALE
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if clear(mid) else (lo, mid)
    return lo


def holds(row):
    """Spans [h0, h1) of the row's scene frames that show one pose."""
    poses = row["frames"]
    sequence = [poses[min(i, len(poses) - 1)] for i in range(row["b"] - row["a"])]
    spans, start = [], 0
    for i in range(1, len(sequence) + 1):
        if i == len(sequence) or sequence[i] != sequence[start]:
            spans.append((row["a"] + start, row["a"] + i))
            start = i
    return spans


def default_motion(board, runs, explained, assets, pose_box, collect_only=False):
    """Version 2 motion that needs no direction (spec §5): label entrances and exits, and the push."""
    rows = board.items
    n = board.duration
    texts = [r for r in rows if r["kind"] == "text"]

    def same(r):
        return r["text"], r["x"], r["y"], r["size"], r["font"], r["color"]

    starts = {(same(r), r["a"]) for r in texts}
    ends = {(same(r), r["b"]) for r in texts}
    cuts = {a for run in runs for a, _ in run["places"][1:]}  # a layout change moves the model there
    for lo, hi, still, layout in explained:
        heads = [i for i in range(lo, hi) if rows[i]["kind"] == "text"][:1] if layout not in BESIDE else []
        for i in range(lo, hi):
            row = rows[i]
            if row["kind"] != "text" or still or row.get("role") == "tally":
                continue  # a counter's figures change in place
            a, b = row["a"], row["b"]
            # Across a layout change the new labels enter for as long as the model moves.
            frames = MOVE if a in cuts else 10
            enters = (same(row), a) not in ends  # an identical label just before: it simply stays
            leaves = b < n and (same(row), b) not in starts
            slid = enters and b - a > frames
            if not enters and row.get("fade"):
                row["fade"] = 0
            if slid:
                # Outside lateral the headline sits above the model: from below it would cross it (C3).
                emphasis.entrance(board, i, board.enter.get(lo), i - lo, frames, -32 if i in heads else 32)
            if leaves and b - 8 > (a + frames if slid else a):
                board.exit(i)
    models = [r for r in rows if r["kind"] == "model"]
    # Every strip takes its first place before any key is written, so that `follows` compares real places.
    segments = {}
    for run in runs:
        row = rows[run["index"]]
        bounds = [a for a, _ in run["places"][1:]] + [row["b"]]
        spans = [(a, b, place) for (a, place), b in zip(run["places"], bounds, strict=True)]
        segments[run["index"]] = [(a, b, place, settle(row, a, b, place, pose_box, collect_only)) for a, b, place in spans]
        row["x"], row["y"], row["scale"] = segments[run["index"]][0][3]
        if len(spans) > 1:
            row["cuts"] = [a for a, _, _ in spans[1:]]  # frames where the strip moves to another place
    blocked = []  # holds that needed a push and had no room for it: (h0, h1, reason)
    for run in runs:
        i = run["index"]
        row = rows[i]
        parts = segments[i]
        if run["push"]:
            anchors = assets[row["id"]].get("anchors") or {}
            if run["focus"]:
                require(run["focus"] in anchors, "Ancla desconocida · " + run["focus"])
            focus = anchors.get(run["focus"] or "foco")
            follows = any(
                r is not row and r["a"] == row["b"] and r["id"] == row["id"]
                and (r["x"], r["y"], r["scale"]) == parts[-1][3]
                for r in models
            )  # fmt: skip
        for k, (lo, hi, place, base) in enumerate(parts):
            if k == len(parts) - 1:
                hi = min(hi, run.get("out", hi))  # a transition takes the strip from here on
            start = run.get("start", lo) if not k else lo  # the answer strip is pushed once it has slid in
            if k:
                require(hi - lo > MOVE, "Composición demasiado breve para el cambio · " + place[0])
                board.move(i, lo, MOVE, *base)  # from wherever the push of the previous place left it
                start = lo + MOVE
            if not run["push"]:
                continue
            last = k == len(parts) - 1
            labels = [t for t in texts if t["a"] < hi and t["b"] > start]
            extent = pose_extent(row["id"], poses_between(row, lo, hi), pose_box)
            stage = place[4] if place[0] == "respuesta" else STAGES.get(place[0])
            limit = push_room(row, extent, focus, labels, base, stage)
            for h0, h1 in (part for hold in holds(row) for part in shots.free(run, *hold)):
                h0, h1 = max(h0, start), min(h1, hi)
                if h1 - h0 <= HOLD:
                    continue
                if limit <= base[2] + 1e-3:
                    blocked.append((h0, h1, push_blocker(row, extent, focus, labels, base, stage)))
                    continue
                # Back to the base scale before the next action, or before the same model continues on a
                # cut. Before a layout change the move itself starts from the pushed state.
                back = h1 < hi or (last and follows)
                stop = h1 - SETTLE if back else h1
                board.push(i, h0, stop, focus, limit)
                if back and tuple(sample(row, stop - 1)[:3]) != base:
                    board.move(i, stop - 1, SETTLE, *base)
        if run.get("cross"):
            # Crossfaded into the next doble's second model (C8): linear, like the VSE fade it meets.
            board.exit(i, CROSS)
            board.linear(i, row["b"] - 1 - CROSS, row["b"])
        elif run.get("leave") and row["b"] < n and row["b"] - row["a"] > 20:
            board.exit(i)  # a doble's second model fades out when the composition ends
    for run in runs:
        shots.apply(board, run, assets, pose_box)
    for before, run in zip(runs, runs[1:]):
        if run.get("transition"):
            transitions.apply(board, before, run, assets, pose_box)
    for row in models:
        measure(row, pose_box)
    return blocked


def measure(row, pose_box):
    """Record the opaque box of a finished model strip, for the checks and the pins."""
    extent = opaque_extent(row, pose_box)
    if extent:
        keys = row.get("keys") or []
        row["box"] = screen_box(extent, [(row["x"], row["y"], row["scale"])] + [k[1:4] for k in keys])
        if row.get("window"):
            row["box"] = shots.visible_box(row, extent)
        # The box is a union over the strip; check_motion refines it per frame with the extent of the pose
        # shown then, so a strip whose other actions reach further (a seal that hops, cards that enter) is
        # not blamed for them in a composition where it only shows its quieter poses.
        row["extent"] = [list(extent[0]), list(extent[1])]
        if pose_box is not None and row.get("frames"):
            row["poseExtents"] = {
                str(f): [list(e[0]), list(e[1])]
                for f in set(row["frames"])
                for e in [pose_extent(row["id"], [f], pose_box)]
            }


def push_blocker(row, extent, focus, labels, base=None, stage=None):
    """Why a model held at its base placement cannot be pushed, in words for the author."""
    x0, y0, s0 = base or (row["x"], row["y"], row["scale"])
    if extent is None:
        return "la maqueta ya está a su escala máxima"
    box = screen_box(extent, [(x0, y0, s0)])
    if not inside(box, SCREEN):
        return "la maqueta ya toca el borde del escenario o la franja de subtítulos"
    dx, dy = (focus[0] - POSE[0] / 2, focus[1] - POSE[1] / 2) if focus else (0, 0)
    s = min(MAX_SCALE, s0 * 1.01)
    grown = screen_box(extent, [(x0 - dx * (s - s0), y0 - dy * (s - s0), s)])
    if stage and s > s0 and not inside(grown, stage):
        return "la maqueta ya llena su sitio en la composición"
    hit = next((t for t in labels if overlaps(grown, t["box"])), None)
    if hit:
        return "el rótulo «" + hit["text"] + "» no deja sitio"
    return "la maqueta ya está a su escala máxima"


def poses_between(row, lo, hi):
    """Poses a model row shows on scene frames [lo, hi)."""
    poses = row["frames"]
    return sorted({poses[min(f - row["a"], len(poses) - 1)] for f in range(lo, hi)})


def settle(row, lo, hi, place, pose_box, collect_only=False):
    """(x, y, scale) of a strip in one place. Outside `lateral` it fits the opaque box of its poses.
    composition's first pass (`collect_only`) only lists the poses the strips use and has no boxes yet:
    there the whole pose stands in for the opaque box."""
    if place[0] == "lateral":
        return LATERAL_X, place[1], place[2]
    if place[0] == "respuesta":
        return tuple(place[1:4])  # the answer column, as answer_model placed it
    extent = pose_extent(row["id"], poses_between(row, lo, hi), pose_box)
    if extent is None:
        require(collect_only, "Falta la caja de la pose para encajar la maqueta · " + row["id"])
        extent = POSE, [0, 0, *POSE]
    if place[0] in acabado.WIDE:
        left, top, right, bottom = STAGES[place[0]]
        dx, dy = acabado.INSET
        return fit(extent, (left + dx, top + dy, right - dx, bottom - dy), acabado.FIT)
    return fit(extent, STAGES[place[0]])


def bind_travel(beat, resolve):
    """Version 2: check each traveller and resolve its words to frames (`timed`: point index → frame).
    A ring on arrival joins the beat's `rings`, on a new list so the authored design never changes."""
    if not beat.get("travel"):
        return beat
    require(beat.get("at"), "Un viajero necesita la marca de su paso")
    data, rings, resolved = dict(beat), list(beat.get("rings") or []), []
    for spec in beat["travel"]:
        icon = spec.get("icon")
        require(
            not isinstance(icon, dict) and "model" not in spec,
            "Viajero de maqueta sin implementar · usa el icono packet o envelope",
        )
        require(icon in ICONS, "Icono de viajero desconocido · " + str(icon))
        curve = spec.get("curve")
        require(
            curve is None
            or isinstance(curve, bool)
            or (isinstance(curve, (int, float)) and curve and abs(curve) <= CURVE_MAX),
            f"Curva de viajero no válida · true o entre -{CURVE_MAX} y {CURVE_MAX} px, sin cero · " + icon,
        )
        require(spec.get("trail") is None or isinstance(spec["trail"], bool), "La estela de un viajero es true o false · " + icon)
        color = spec.get("color")
        require(color is None or color in NODE_COLORS, "Color de viajero desconocido · " + str(color))
        require(
            icon in icons.PAINTERS or color in (None, "cyan"),
            f"El icono {icon} solo va en cian · usa uno de {', '.join(icons.PAINTERS)}",
        )
        path = spec.get("path") or []
        require(len(path) >= 2, "Un viajero necesita al menos dos puntos · " + icon)
        for point in path:
            if isinstance(point, dict):
                if "node" in point:
                    node = point["node"]
                    require(beat.get("layout") == "diagrama", "Nodo de diagrama fuera de un diagrama · " + str(node))
                    ids = [n.get("id") for n in beat.get("nodes") or []]
                    require(isinstance(node, str) and node in ids, "Nodo desconocido · " + str(node))
                    continue
                require(isinstance(point.get("anchor"), str), "Punto de viajero no válido · " + str(point))
                require(beat.get("layout") != "diagrama", "Ancla en un diagrama sin maqueta · " + point["anchor"])
            else:
                require(
                    isinstance(point, (list, tuple))
                    and len(point) == 2
                    and all(isinstance(v, (int, float)) for v in point),
                    "Punto de viajero no válido · " + str(point),
                )
        require(spec.get("from") and spec.get("to"), "Falta la palabra de salida o de llegada del viajero")
        words = {0: spec["from"], len(path) - 1: spec["to"]}
        for index, word in (spec.get("stops") or {}).items():
            require(str(index).isdigit() and 0 < int(index) < len(path) - 1, "Parada fuera del camino · " + str(index))
            words[int(index)] = word
        timed = {i: resolve(words[i]) for i in sorted(words)}
        frames = list(timed.values())
        require(all(u < v for u, v in zip(frames, frames[1:])), "Viajero sin tiempo entre dos puntos · " + icon)
        if spec.get("ring"):
            require(
                isinstance(path[-1], dict) and path[-1].get("anchor"),
                "Un anillo de llegada necesita un ancla de destino · " + icon,
            )
            rings.append({"anchor": path[-1]["anchor"], "word": spec["to"]})
        resolved.append({**spec, "timed": timed})
    data["travel"] = resolved
    if len(rings) > len(beat.get("rings") or []):
        data["rings"] = rings
    return data


def arc(points, curve):
    """Bend each leg of a traveller into an arc: a key every CURVE_STEP frames along a quadratic curve whose
    top is `curve` pixels above the straight line (below if negative). `True` picks the height from the
    length of the leg and keeps the arc on stage. Time is eased along each leg, so the keys run linearly."""
    half = TRAVELLER / 2
    out = [points[0]]
    for (f0, x0, y0), (f1, x1, y1) in zip(points, points[1:]):
        if curve is True:
            height = min(CURVE_AUTO * hypot(x1 - x0, y1 - y0), CURVE_AUTO_MAX)
            height = max(0, min(height, (y0 + y1) / 2 - (24 + half)))  # the top stays on stage
        else:
            height = curve
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 2 * height  # control point: the curve passes at half its offset
        for f in [*range(f0 + CURVE_STEP, f1, CURVE_STEP), f1]:
            t = ease((f - f0) / (f1 - f0))
            u = 1 - t
            out.append((f, u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1))
    return out


def place_travellers(board, pending, assets):
    """After the default motion, so that an anchor follows its model strip, push included.
    In a diagram beat there is no strip: a {"node"} point is the node's centre, once it is on screen."""
    from anchors import screen  # lazy: anchors pulls in numpy

    for data, a, b, strip, nodes in pending:
        row = board.items[strip] if strip is not None else None
        anchors = (assets[row["id"]].get("anchors") or {}) if row else {}

        def spot(point, frame):
            if isinstance(point, dict):
                if "node" in point:
                    return nodes[point["node"]][:2]
                require(point["anchor"] in anchors, "Ancla desconocida · " + point["anchor"])
                if row.get("window"):  # past the beat its model is leaving or out of the picture
                    require(frame < b, "Viajero fuera de su paso · " + spec["icon"])
                    shots.require_seen(row, anchors[point["anchor"]], frame, frame + 1, point["anchor"])
                return screen(anchors[point["anchor"]], row, frame)
            return tuple(point)

        layer = TRAVEL_LAYER
        if nodes is not None:
            # Over every diagram image of the beat (put only bumps up to the first free channel).
            layer = 1 + max([TRAVEL_LAYER - 1, *(r["ch"] for r in board.items
                                                 if r["kind"] != "text" and r["a"] < b and r["b"] > a)])  # fmt: skip

        for spec in data["travel"]:
            path, timed = spec["path"], spec["timed"]
            frames = {}
            known = sorted(timed)
            for i, j in zip(known, known[1:]):
                f0, f1 = timed[i], timed[j]
                # Points without a word are spread by distance between their timed neighbours.
                where = [spot(p, f0) for p in path[i : j + 1]]
                run = [0.0]
                for (x0, y0), (x1, y1) in zip(where, where[1:]):
                    run.append(run[-1] + ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
                for k in range(i, j + 1):
                    share = run[k - i] / run[-1] if run[-1] else (k - i) / (j - i)
                    frames[k] = round(f0 + (f1 - f0) * share)
            order = [frames[k] for k in range(len(path))]
            require(all(u < v for u, v in zip(order, order[1:])), "Viajero sin tiempo entre dos puntos · " + spec["icon"])
            for f, p in zip(order, path):  # timed or spread, every node point must already be on screen
                if isinstance(p, dict) and "node" in p:
                    require(f >= nodes[p["node"]][2], "El viajero llega al nodo antes de que aparezca · " + p["node"])
            points = [(f, *spot(p, f)) for f, p in zip(order, path)]
            curve = spec.get("curve")
            if curve:
                points = arc(points, curve)
            try:
                board.travel(
                    spec["icon"], points, a, b, layer=layer,
                    linear=bool(curve), trail=bool(spec.get("trail")), color=spec.get("color"),
                )  # fmt: skip
            except ValueError as error:
                raise ValueError(f"{error} · paso «{data.get('big')}»") from error


def bind_diagram(beat, resolve):
    """Version 2: check a diagram beat and resolve the word of each node, arrow and mark to its frame.
    `timed` holds the frames, and `mark_edges` the arrow index each mark refers to."""
    require(beat.get("at"), "Un diagrama necesita la marca de su paso")
    require(
        beat.get("arrange") in diagram.KINDS,
        "Disposición desconocida · " + str(beat.get("arrange")) + ". Usa " + ", ".join(diagram.KINDS),
    )
    nodes, edges = beat.get("nodes") or [], beat.get("edges") or []
    ids = [node.get("id") for node in nodes]
    require(all(isinstance(i, str) and i for i in ids) and len(set(ids)) == len(ids), "Nodos sin identificador único")

    def word(item, what):
        require(item.get("word"), "Falta la palabra de entrada · " + what)
        return resolve(item["word"])

    entered = {}
    for node in nodes:
        what = "nodo " + node["id"]
        label, icon = node.get("label"), node.get("icon")
        require(isinstance(label, str) and label.strip(), "Un nodo necesita una etiqueta · " + what)
        require(node.get("color") in NODE_COLORS, "Color de nodo desconocido · " + str(node.get("color")))
        require(icon is None or icon in ICONS, "Icono de nodo desconocido · " + str(icon))
        entered[node["id"]] = word(node, what)
    arrows = []
    for edge in edges:
        name = f"{edge.get('from')} → {edge.get('to')}"
        for end in (edge.get("from"), edge.get("to")):
            require(end in entered, "Nodo desconocido · " + str(end))
        require(edge["from"] != edge["to"], "Una flecha necesita dos nodos distintos · " + name)
        f = word(edge, "flecha " + name)
        require(f >= max(entered[edge["from"]], entered[edge["to"]]), "La flecha entra antes que sus nodos · " + name)
        arrows.append(f)
    names = {edge["id"]: k for k, edge in enumerate(edges) if edge.get("id")}
    marks, owners = [], []
    for mark in beat.get("marks") or []:
        ref = mark.get("edge")
        k = names.get(ref) if isinstance(ref, str) else ref
        require(
            isinstance(k, int) and not isinstance(k, bool) and 0 <= k < len(edges), "Flecha desconocida · " + str(ref)
        )
        require(
            mark.get("side") in ("top", "bottom"),
            "Lado de marca desconocido · " + str(mark.get("side")) + ". Usa top o bottom",
        )
        require(isinstance(mark.get("text"), str) and mark["text"].strip(), "Una marca necesita texto")
        f = word(mark, "marca " + mark["text"])
        require(f >= arrows[k], "La marca entra antes que su flecha · " + mark["text"])
        marks.append(f)
        owners.append(k)
    return {**beat, "timed": dict(nodes=entered, edges=arrows, marks=marks, mark_edges=owners)}


SFX_NEAR = 30  # a ring this close (1 s) to an arrival takes the arrival's effect


def record_sfx(board, directed, runs):
    """Version 2: the motion events the automatic effects hang on, as [sound, scene frame, event] (spec §10).
    Read from the final board: a traveller's arrival (ping2), a ring's start (ding) and a model strip taking a new
    place at a beat boundary (whoosh; a new model is a new strip, so it never counts). An arrival with a ring within SFX_NEAR
    frames is the ring's ding, never both. A step with `sfx: false` records none. Admission (spacing, questions,
    directed effects) is `mix.auto_sfx`."""

    def silent(frame):
        return any(d["a"] <= frame < d["b"] and d["data"].get("sfx") is False for d in directed)

    rings = [row["a"] for row in board.items if row.get("role") == "ring" and not silent(row["a"])]
    found = [("ding", f, "anillo") for f in rings]
    for row in board.items:
        if row.get("role") == "traveller":
            arrival = row["keys"][-2][0]  # the last key is the fade out after arriving
            if not any(abs(f - arrival) <= SFX_NEAR for f in rings):
                found.append(("ping2", arrival, "llegada"))
    found += [("whoosh", a, "composición") for run in runs for a, _ in run["places"][1:]]
    found += [("lock", row["a"] + STAMP_IN[1][0], "sello") for row in board.items if row.get("role") == "stamp"]
    board.data["sfx"] = [list(e) for e in sorted(set(found), key=lambda e: (e[1], e[0])) if not silent(e[1])]


def late_pose(model, anchor):
    """First pose in which an anchored part is whole, from the miniature's LATE_ANCHORS literal (or None)."""
    from anchors import literal
    from cache import HERE

    if not model.isidentifier() or not (HERE / "maquetas" / (model + ".py")).is_file():
        return None
    return (literal(model, "LATE_ANCHORS") or {}).get(anchor)


def anchored(board, directed, assets):
    """Version 2: pins and rings of each beat, plus the ring of an action whose name is an anchor (spec §5.3).
    Runs after the default motion, when the strips carry their final keys and boxes."""

    from anchors import screen  # lazy: anchors pulls in numpy

    def strip_at(frame, name, prefer=None):
        # The beat's own model strip (the first model in `doble`), if it shows that frame.
        if prefer is not None and board.items[prefer]["a"] <= frame < board.items[prefer]["b"]:
            return prefer, board.items[prefer]
        hit = [i for i, r in enumerate(board.items) if r["kind"] == "model" and r["a"] <= frame < r["b"]]
        require(hit, "No hay maqueta para el ancla · " + name)
        return hit[0], board.items[hit[0]]

    def anchor_of(row, name):
        anchors = assets[row["id"]].get("anchors") or {}
        require(name in anchors, "Ancla desconocida · " + name)
        return anchors[name], late_pose(assets[row["id"]].get("name", row["id"]), name)

    for d in directed:
        try:
            data, a, b = d["data"], d["a"], d.get("until", d["b"])  # a transition closes the beat earlier
            accent = AMBER if data.get("style") == "warning" else CYAN
            explicit = set()
            for pin in data.get("pins", []):
                at = d["when"](pin)
                require(a <= at < b, "Palabra fuera del paso · " + str(pin.get("word")))
                i, row = strip_at(at, pin["anchor"], d.get("strip"))
                px, late = anchor_of(row, pin["anchor"])
                board.pin(i, px, pin["anchor"], pin["text"], at, b, late, d.get("avoid", ()), pin.get("side"))
            for ring in data.get("rings", []):
                at = d["when"](ring)
                require(a <= at < b, "Palabra fuera del paso · " + str(ring.get("word")))
                i, row = strip_at(at, ring["anchor"], d.get("strip"))
                px, late = anchor_of(row, ring["anchor"])
                explicit.add(ring["anchor"])
                require("until" not in d or at + RING_FRAMES <= b, "Anillo sin tiempo dentro de su paso · " + ring["anchor"])
                shots.require_seen(row, px, at, at + RING_FRAMES, ring["anchor"])
                board.ring(i, px, ring["anchor"], at, late, accent)
            stamps = data.get("stamps") or []
            require(
                isinstance(stamps, list) and len(stamps) <= STAMPS_PER_BEAT,
                f"Como mucho {STAMPS_PER_BEAT} sellos por paso",
            )
            require(not stamps or data.get("layout") != "diagrama", "Un diagrama no admite sellos")
            for stamp in stamps:
                text = stamp.get("text")
                require(
                    isinstance(text, str) and text.strip() and len(text) <= icons.SEAL_LIMIT and text == text.upper(),
                    f"Un sello lleva hasta {icons.SEAL_LIMIT} caracteres en mayúsculas · " + str(text),
                )
                color = stamp.get("color", "coral")
                require(color in NODE_COLORS, "Color de sello desconocido · " + str(color))
                tilt = stamp.get("tilt", -8)
                require(
                    isinstance(tilt, (int, float)) and abs(tilt) <= 12, "Giro de sello fuera de ±12 grados · " + text
                )
                require(stamp.get("word"), "Falta la palabra del sello · " + text)
                require(
                    ("anchor" in stamp) != ("at" in stamp),
                    "Un sello va en un ancla o en un punto, no en los dos · " + text,
                )
                at = d["when"](stamp)
                require(a <= at < b, "Palabra fuera del paso · " + str(stamp.get("word")))
                if "anchor" in stamp:
                    require(d.get("strip") is not None, "Un sello con ancla necesita una maqueta · " + text)
                    i, row = strip_at(at, stamp["anchor"], d.get("strip"))
                    px, late = anchor_of(row, stamp["anchor"])
                    end = min(b, row["b"])
                    board.require_visible(row, late, at, end, stamp["anchor"])
                    shots.require_seen(row, px, at, end, stamp["anchor"])
                    spot = lambda f, px=px, row=row: screen(px, row, f)  # noqa: E731
                    moving = board.anchor_moves(row, px, at, end - 1) and (1 if row.get("window") else STAMP_STEP)
                else:
                    point = stamp["at"]
                    require(
                        isinstance(point, (list, tuple)) and len(point) == 2
                        and STAMP_AREA[0] <= point[0] <= STAMP_AREA[2] and STAMP_AREA[1] <= point[1] <= STAMP_AREA[3],
                        "Punto de sello fuera de 200-1700 × 150-800 · " + text,
                    )  # fmt: skip
                    end, moving = b, False
                    spot = lambda f, point=point: tuple(point)  # noqa: E731
                board.stamp(text, color, tilt, at, end, spot, moving)
            motion = data.get("motion")
            if motion and not data.get("still") and motion not in explicit:
                hit = [i for i, r in enumerate(board.items) if r["kind"] == "model" and r["a"] <= d["frm"] < r["b"]]
                own = d.get("strip")
                if own in hit:
                    hit = [own]
                if hit and motion in (assets[board.items[hit[0]]["id"]].get("anchors") or {}):
                    row = board.items[hit[0]]
                    px, late = anchor_of(row, motion)
                    at = d["frm"]
                    # No room before the strip ends, off stage, or the part not whole yet: the engine does not guess.
                    room = at + RING_FRAMES <= min(row["b"], d.get("until", row["b"]))
                    room = room and board.visible(row, late, at, at + RING_FRAMES)
                    if room and shots.seen(row, px, at, at + RING_FRAMES) and board.ring_fits(row, px, at):
                        board.ring(hit[0], px, motion, at, late, accent)
        except ValueError as error:
            # Name the beat: «Sin sitio para el rótulo · torre» alone does not say which beat failed.
            at = d["data"].get("at")
            big = d["data"].get("big")
            where = f"paso «{big}»" if big else "respuesta"  # a reveal has no headline of its own
            raise ValueError(f"{error} · {where}" + (f" ({at})" if at else "")) from error


def scene_score(artwork, sc, tl, assets, track, order, version=1, collect_only=False):
    """One scene's visual score. `collect_only` (version 2, composition's first pass, without boxes) only
    lists the strips and their poses: it skips what depends on the opaque boxes, that is the travellers,
    the pins and rings, and the validation, while every other error still stops it."""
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
    board.finish = version >= 3
    questions = [q for q in tl["questions"] if start <= q["from"] < stop]
    board.brand(track, art.get("shortTitle", sc["title"]), order.index(uid), len(order), bool(questions))
    events = []
    for beat in art.get("beats", []):
        require("reveal" not in beat, "reveal va en design.takes[<toma>].reveal, no en un paso · " + uid)
        big = beat.get("big")
        name = str(beat.get("at") or beat.get("word") or "sin marca")
        require(isinstance(big, str) and big.strip(), f"Falta el titular big del paso · {name} · {uid}")
        beat = bind(
            beat, lambda word: time_of({**beat, "target": word}, "target", marks, takes, segments, start)
        )
        if beat.get("travel"):
            require(version >= 2, "Los viajeros exigen la versión 2 del diseño · " + uid)
            beat = bind_travel(
                beat, lambda word: time_of({**beat, "target": word}, "target", marks, takes, segments, start)
            )
        if beat.get("stamps"):
            require(version >= 2, "Los sellos exigen la versión 2 del diseño · " + uid)
        extra = next((f for f in ("data", "emphasis", "enter", "rowCues", "transition", "shots") if beat.get(f)), None)
        if extra or beat.get("layout") == "datos":
            require(version >= 2, f"{extra or 'datos'} exige la versión 2 del diseño · " + uid)

            def spoken(word, beat=beat):
                return time_of({**beat, "target": word}, "target", marks, takes, segments, start)

            beat = emphasis.bind(datos.bind(beat, spoken), spoken)
            beat = shots.bind(transitions.bind(beat), spoken)
        if beat.get("layout") == "diagrama" or beat.get("style") == "diagram":
            require(version >= 2, "Los diagramas exigen la versión 2 del diseño · " + uid)
            require(beat.get("layout") == "diagrama" and beat.get("style") == "diagram", DIAGRAM_PAIR)
            try:
                beat = bind_diagram(
                    beat, lambda word: time_of({**beat, "target": word}, "target", marks, takes, segments, start)
                )
            except ValueError as error:
                raise ValueError(f"{error} · diagrama «{beat.get('big')}»") from error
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
    if version >= 2:
        transitions.reserve(board, events, n)
    current, frame = art["modelId"], 1
    earlier = []
    directed = []
    runs, explained = [], []  # version 2: continuous model strips, and the label rows of each beat
    seconds = []  # version 2: the second model of `doble` beats
    pending = []  # version 2: travellers of each beat, placed once the model strips are final
    hidden = False  # version 2: a diagram beat just took the model off screen
    for i, (frm, kind, data, result_at) in enumerate(events):
        a, b = frm if i else 0, events[i + 1][0] if i + 1 < len(events) else n
        require(b > frm and (result_at is None or frm <= result_at < b), "Dos acciones sin espacio · " + uid)
        if kind == "quiz":
            if version < 2:
                board.quiz(a, b, data, art, {**clock, "marks": marks})
                continue
            hidden = True  # a question clears the screen: the model that follows fades back in (C5)
            frames, directing = [frame], data.get("reveal") or {}
            answer_at = marks[data["revealAt"]]
            if directing.get("actionCues"):
                told = {"at": data["revealAt"]}
                directing = bind(
                    directing, lambda word, told=told: time_of({**told, "target": word}, "target", marks, takes, segments, start)
                )
            if directing.get("motion"):
                motion = directing["motion"]
                require(motion in assets[current]["clips"], "Acción desconocida · " + motion)
                x, y = assets[current]["clips"][motion]
                frames = perform(directing, x, y, answer_at, answer_at + REVEAL_DELAY)
            def answer_box(frames=frames):
                # Read only when the answer column is used (B1): the collect-only pass has no boxes yet and
                # only names the poses, so there the whole pose stands in.
                seen = opaque_extent(dict(id=current, frames=frames), getattr(artwork, "pose_box", None))
                return seen[1] if seen else ([0, 0, *POSE] if collect_only else None)

            before = len(board.items)
            board.answer = None
            board.quiz(a, b, data, art, {**clock, "marks": marks}, version, (current, frames, answer_box))
            shown = any(r["kind"] == "model" for r in board.items[before:])
            require(shown or not any(directing.get(k) for k in ("motion", "pins", "rings")), "La respuesta no deja sitio para la maqueta · " + uid)
            if shown:  # reveal pins and rings are placed by `anchored`, which the collect-only pass skips
                # The answer strip is pushed like any other (B2), inside its column and above the floor.
                strip = board.items[board.answer["index"]]
                still_answer = bool(directing.get("still"))
                place = ("respuesta", strip["x"], strip["y"], strip["scale"], board.answer["stage"])
                runs.append(dict(index=board.answer["index"], spot=(current, None, "respuesta"), still=still_answer,
                                 push=not still_answer, focus=None, places=[(answer_at, place)],
                                 start=board.answer["settled"]))  # fmt: skip
                frame = frames[-1]
                when = answer_at + REVEAL_DELAY
                panel = [[110, 693, 1780, 836]] if data.get("trapAt") in marks else []  # the trap panel
                directed.append(
                    dict(data=directing, a=answer_at, b=b, frm=when, when=lambda item, when=when: when, avoid=panel)
                )
            continue
        if kind in ("think", "intercept"):
            board.eyebrow(a, b, "PARA PENSAR" if kind == "think" else "MENSAJE · SIMULACIÓN", AMBER)
            board.text(
                a, b, 110, 440, data["q"] if kind == "think" else data["text"], 74, 793, lines=5, key=True
            )
            board.rect(a, b, 110, 746, 710, 7, AMBER, grow=min(data["durationInFrames"], b - a) - 1)
            board.model(a, b, current, [frame], fade=6 if version >= 2 and hidden else 0)
            hidden = False  # the model is back on screen
            continue
        require(all(frm <= f < b for f in data.get("starts", {}).values()), "Entrada fuera de plano · " + uid)
        exam = data.get("card") or exams.get(data.get("at"))
        label = (
            "PARA EL EXAMEN  ·  " + exam["objective"].upper()
            if exam
            else data.get("label", art.get("label", sc["title"].upper()))
        )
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
        placement = dict(
            scale=data.get("scale", 0.50 if inset else 0.77),
            y=358 if inset else 488,
            fade=6 if previous != current or hidden else 0,
        )
        still = bool(data.get("still"))
        layout = data.get("layout", "lateral") if version >= 2 else "lateral"
        drawn = layout in DRAWN  # its own composition: no model on screen
        if version >= 2:
            require(layout in LAYOUTS, "Composición desconocida · " + str(layout))
            require(version >= 3 or layout not in acabado.WIDE, f"La composición «{layout}» exige la versión 3 del diseño · {uid}")
            if drawn:
                odd = ("detail", "motion", "second", "comparison", "conversion", "focus", "rows", "label", "pins", "rings")
                if layout == "datos":
                    odd += ("travel", "stamps", "model")
                    require(data.get("style", "normal") == "normal", "Un paso de datos no lleva estilo · " + data["big"])
                odd = next((f for f in odd if data.get(f)), None)
                require(not odd, f"Un {'paso de datos' if layout == 'datos' else 'diagrama'} no lleva " + str(odd) + " · " + data["big"])
            elif layout != "lateral":
                style = data.get("style", "normal")
                odd = next((f for f in ("comparison", "conversion") if data.get(f)), None)
                require(style in FRONT_STYLES and not odd, "Estilo solo en lateral · " + (odd or style))
            if layout != "lateral":
                require(not exam, "Tarjeta de examen solo en lateral")
            hidden = drawn
            lead = transitions.lead(board, runs, events, i, data, current != previous)
            if lead:
                # The new model comes in over the tail of the beat before, whose overlays end there.
                placement["fade"] = 0
                directed[-1]["until"] = a - lead
                pending = [(d, u, min(v, a - lead), *rest) for d, u, v, *rest in pending]
        if version >= 2 and not drawn:
            # The model goes first so that a strip continued over several beats keeps its channel.
            place = {"lateral": None, "doble": ("izquierda",)}.get(layout, (layout,))
            spot = (current, data.get("focus"), inset)
            extend_strip(board, runs, a - lead, b, current, [frames[0]] * lead + frames, placement, spot, still,
                         push=not inset, place=place)  # fmt: skip
            if lead:
                runs[-1].update(start=a, transition=data["transition"], layout=layout)
            shots.direct(board, runs, data, a, b, frames)
            if layout == "doble":
                second = data.get("second")
                require(second, "Falta la segunda maqueta · doble")
                other = second.get("modelId", current)
                require(other in assets, "Maqueta desconocida · " + other)
                pose = second.get("pose", 1)
                last = max(y for _, y in assets[other]["clips"].values())
                require(isinstance(pose, int) and 1 <= pose <= last, "Pose fuera de la maqueta · " + other)
                spot = (other, None, ("segunda", pose))  # no focus: the second model is never pushed
                # Entering doble moves the first model aside: the second fades in as that move ends.
                moved = len(runs[-1]["places"]) > 1 and runs[-1]["places"][-1][0] == a
                enter = a + MOVE - 6 if moved else a
                before = seconds[-1] if seconds else None
                kept = board.items[before["index"]] if before else None
                if kept and kept["b"] == a and before["spot"] != spot and not moved and b - a > CROSS + 1:
                    # doble to doble with another second model: crossfade in place (C8). The old one is
                    # stretched first, so the new one takes another channel, and fades out over the same
                    # frames the new one fades in: the right half never goes empty.
                    require(
                        not any(r is not kept and r["ch"] == kept["ch"] and r["a"] < a + CROSS + 1 and r["b"] > a
                                for r in board.items),
                        "Demasiadas capas · " + other,
                    )  # fmt: skip
                    kept["b"] = a + CROSS + 1
                    before["cross"] = True
                extend_strip(board, seconds, enter, b, other, [pose], dict(fade=6), spot, still, False, ("derecha",))
            if data.get("travel"):
                pending.append((data, a, b, runs[-1]["index"], None))
        first = len(board.items)  # version 2: the eyebrow slides like the other labels (C4); its bar is cut
        if layout == "lateral" and not board.columned(layout, data.get("style", "normal")):
            board.eyebrow(a, b, label, AMBER if exam or data.get("style") == "warning" else CYAN)
        board.explain(a, b, data, earlier, result_at, exam, layout, label)
        if version >= 2:
            explained.append((first, len(board.items), still, layout))
            if data.get("enter"):
                board.enter[first] = data["enter"]

            def when(item, data=data, frm=frm):
                if item.get("word"):
                    require(data.get("at"), "Palabra sin marca en el paso · " + item["word"])
                    return time_of({"at": data["at"], "word": item["word"]}, "word", marks, takes, segments, start)
                return frm

            # A diagram has no strip of its own (and refuses pins and rings): it is listed only so that
            # its `sfx: false` silences the arrivals of its travellers.
            strip = None if drawn else runs[-1]["index"]
            directed.append(dict(data=data, a=a, b=b, frm=frm, when=when, strip=strip, rows=(first, len(board.items))))
        if drawn:
            # Drawn after `explained`: default_motion moves the headline, the diagram moves itself.
            # It needs no pose boxes, so the collect-only pass builds it too.
            try:
                nodes = datos.draw(board, a, b, data, n) if layout == "datos" else board.diagram(a, b, data, n)
            except ValueError as error:
                raise ValueError(f"{error} · {'datos' if layout == 'datos' else 'diagrama'} «{data['big']}»") from error
            if data.get("travel"):
                pending.append((data, a, b, None, nodes))
        entry = dict(
            a=a, b=b, mark=data.get("at"), frame=frm, word=data.get("word"), starts=data.get("starts", {})
        )
        if version >= 2:
            entry["layout"] = layout  # the stillness review counts distinct compositions
        for field in ("still", "stillWhy"):  # only when authored: version 1 output must not change
            if field in data:
                entry[field] = data[field]
        board.data["beats"].append(entry)
        if version < 2:
            board.model(a, b, current, frames, **placement)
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
    blocked = []
    if version >= 2:
        for run in seconds:
            run["leave"] = True
        pose_box = getattr(artwork, "pose_box", None)
        blocked = default_motion(board, runs + seconds, explained, assets, pose_box, collect_only)
        board.data["version"] = version
        if collect_only:
            return board.data
        if board.finish:
            places = [acabado.NEUTRAL if kind == "quiz" else data.get("layout", "lateral") for _, kind, data, _ in events]
            starts = [0, *(e[0] for e in events[1:]), n]
            acabado.scenery(board, list(zip(starts, starts[1:], places)), order.index(uid))
        place_travellers(board, pending, assets)
        anchored(board, directed, assets)
        bridge(board)
        emphasis.place(board, directed)  # after the bridge, which may turn a fade of its label into a cut
        shots.split(board, pose_box)
        record_sfx(board, directed, runs)
    try:
        return validate(board.data)
    except ValueError as error:
        if "quieta" not in str(error):
            # The checks run per scene; say which one, since the same label text can appear in several.
            raise ValueError(str(error) if "escena " in str(error) else f"{error} · escena {uid}") from error
        # Name the scene and the beats of each still span; with a blocked push, say why it could not move.
        gaps = stillness(board.data)["gaps"]
        asked = board.data["questions"]

        def question(lo, hi):
            return next((k for k, q in enumerate(asked) if q["answerAt"] <= lo and hi <= q["end"]), None)

        answers = [(lo, hi, question(lo, hi)) for lo, hi in gaps if question(lo, hi) is not None]
        if answers:
            # A still answer is directed with reveal, not with a beat's still.
            notes = []
            for lo, hi, k in answers:
                reason = next((r for h0, h1, r in blocked if lo < h1 and h0 < hi), None)
                room = f", sin sitio para acercar la maqueta: {reason}" if reason else ""
                notes.append(f"pregunta «{questions[k]['q']}» (fotogramas {lo}-{hi}){room}")
            raise ValueError(
                f"{error} · escena {uid} · {'; '.join(notes)}. Dirige la respuesta con reveal: reveal.still y "
                "reveal.stillWhy, o una acción reveal.motion."
            ) from None
        why = [
            (h0, h1, reason) for h0, h1, reason in blocked if any(lo < h1 and h0 < hi for lo, hi in gaps)
        ]
        if why:
            notes = "; ".join(
                f"paso {beat_name(board.data, h0)} (fotogramas {h0}-{h1}): sin sitio para acercar la maqueta, {reason}"
                for h0, h1, reason in why
            )
            raise ValueError(f"{error} · escena {uid} · {notes}. Cambia la composición o dirige el paso.") from None
        notes = "; ".join(f"paso {beat_name(board.data, lo)} (fotogramas {lo}-{hi})" for lo, hi in gaps)
        raise ValueError(f"{error} · escena {uid} · {notes}. Dirige el paso o márcalo con still y stillWhy.") from None


def beat_name(score, frame):
    """The beat that shows a frame, named by its cue, its word or its first frame."""
    for beat in score["beats"]:
        if beat["a"] <= frame < beat["b"]:
            return beat.get("mark") or beat.get("word") or "desde el fotograma " + str(beat["a"])
    return "desde el fotograma " + str(frame)


def compose_each(scenes, compose, errors):
    """Compose the scenes that no earlier pass rejected. Their errors join the list."""
    done, broken = [], {uid for uid, _ in errors}
    for scene in scenes:
        if scene["id"] in broken:
            continue
        try:
            done.append(compose(scene))
        except ValueError as error:
            errors.append((scene["id"], error))
    return done


def report_scenes(errors):
    """Every broken scene in one message: each new attempt costs a whole phase."""
    if len(errors) == 1:
        raise errors[0][1]
    if errors:
        raise ValueError(
            f"Hay {len(errors)} escenas por corregir:" + "".join(f"\n- {uid} · {error}" for uid, error in errors)
        )


def composition(job, tl, assets):
    from graphics import Artwork
    from cache import atomic

    artwork = Artwork(job)
    track = job.cfg["manifest"]["track"]
    order = [s["id"] for s in job.cfg["scenes"]]
    version = job.cfg.get("designVersion", 1)
    errors = []
    if version >= 2:
        from edit import needed

        # A first pass, without boxes, tells which poses the strips use; their opaque boxes come from the
        # cached preview renders, so the first run already stores every box and the result is stable.
        unboxed = compose_each(job.scenes, lambda s: scene_score(artwork, s, tl, assets, track, order, version, True), errors)
        artwork.pose_box = preview_boxes(job, assets, needed(unboxed))
    scores = compose_each(job.scenes, lambda s: scene_score(artwork, s, tl, assets, track, order, version), errors)
    report_scenes(errors)
    still_warnings(scores)
    cover = Board(artwork, "portada", 1)
    cover.finish = version >= 3
    cover.brand(track, "", 0, 1)
    if cover.finish:
        acabado.scenery(cover, [(0, 1, "lateral")], 0, track=False)  # a cover has no progress
    cover.eyebrow(0, 1, "ALERTÓPOLIS   /   " + job.cfg["manifest"].get("lesson", job.slug).upper())
    cover.text(0, 1, 104, 475, job.cfg["title"], 118, 810, WHITE, "Titulo", key=True, lines=3)
    cover.rect(0, 1, 109, 724, 345, 11, AMBER, r=5)
    first = job.scenes[0]["art"]
    asset = first["modelId"]
    cover.model(0, 1, asset, [next(iter(assets[asset]["clips"].values()))[-1]], scale=0.8)
    specs = {"scenes": scores, "cover": validate(cover.data)}
    atomic(job.home / "montaje.json", specs)
    return artwork, specs
