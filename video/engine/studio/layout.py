"""Scene-local visual score. Frames are zero-based, end-exclusive until the VSE adapter."""

from functools import lru_cache
from math import atan2, ceil, degrees, floor, hypot, log
from pathlib import Path

from cache import require
from alignment import norm
from blocking import bind, perform
import diagram
from graphics import CYAN, AMBER, WHITE, MUTED, LINE, PANEL, DARK, shape, backdrop, packet, envelope, arrow
from keys import sample

TRACKS = {"opo": "REDES Y ENS", "gcti": "INTELIGENCIA · GCTI", "secplus": "SECURITY+"}

# Version 2 default motion (spec §5).
PUSH = 1.08  # scale factor per PUSH_SPAN frames of a held pose
PUSH_SPAN = 300
HOLD = 120  # a pose held longer than this (4 s) is pushed during the whole hold
MAX_SCALE = 1.0  # a model strip never magnifies its pose beyond native resolution (spec §7)
SETTLE = 14  # frames to return to the base scale before the next action
POSE = (1120, 1024)  # pose pixels in which anchors are expressed (anchors.POSE)

# Version 2 compositions (spec §4). `diagrama` goes with `style: "diagram"` (spec §6).
LAYOUTS = ("lateral", "protagonista", "doble", "diagrama")
FRONT_STYLES = ("normal", "warning", "closing")  # the only styles outside `lateral`
LATERAL_X = 1395
# Opaque model box allowed per place: protagonista at the centre, doble's two halves.
STAGES = {
    "protagonista": (40, 250, 1880, 770),
    "izquierda": (60, 250, 930, 750),
    "derecha": (990, 250, 1860, 750),
}
MOVE = 12  # frames of a layout change on the same model (12-15)

# Version 2 travellers (spec §3).
ICONS = {"packet": packet, "envelope": envelope}
TRAVELLER = 96  # icon size in pixels
TRAVEL_IN = 6  # fade in on the departure point, before leaving
TRAVEL_OUT = 7  # fade out on the destination, after arriving (6-8, like exit)
TRAVEL_REACH = 1400  # never more than this many pixels...
TRAVEL_SPAN = 15  # ...in less than this many frames
TRAVEL_LAYER = 11  # above the model and the bars, below the labels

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
    for row in rows:
        if row["kind"] == "model":
            scales = [row["scale"], *(k[3] for k in row.get("keys") or [])]
            require(max(scales) <= MAX_SCALE, "Maqueta ampliada por encima de su resolución · " + row["name"])
    labels = [r for r in rows if r["kind"] == "text"]
    for row in rows:
        if row["kind"] == "model" and row.get("box"):
            for text in labels:
                if text["a"] < row["b"] and text["b"] > row["a"] and overlaps(row["box"], text["box"]):
                    # The box is the union over the whole strip; a strip that changes place is checked per frame.
                    if row.get("extent") and not covers(row, text):
                        continue
                    raise ValueError(f"La maqueta tapa un rótulo · {text['text']}")


def covers(row, text):
    """True if the model's opaque box meets the label on a frame where the label is fully visible.
    A label entering or leaving (alpha below 1) may be crossed by a model that is changing place."""
    x, y, u, v = text["box"]
    for f in range(max(row["a"], text["a"]), min(row["b"], text["b"])):
        tx, ty, _, alpha = sample(text, f)
        if alpha < 1:
            continue
        dx, dy = tx - text["x"], ty - text["y"]
        if overlaps(screen_box(row["extent"], [sample(row, f)[:3]]), [x + dx, y + dy, u + dx, v + dy]):
            return True
    return False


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
            # The VSE ignores fade on a keyed strip: a keyed fade goes through the alpha of its keys.
            require(not cfg.get("fade"), "Claves incompatibles con fundido · " + name)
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

    def slide(self, row_index, frames=10, dy=32):
        """Enter from dy pixels below with a fade in. It replaces the row's fade."""
        row = self.items[row_index]
        require(8 <= frames <= 12 and 24 <= abs(dy) <= 40, "Entrada fuera de medida · " + row["name"])
        a = row["a"]
        require(a + frames < row["b"], "Tira demasiado corta para entrar · " + row["name"])
        if row.get("fade"):
            row["fade"] = 0
        x, y, scale, _ = sample(row, a)
        self.keyed(row_index, [[a, x, y + dy, scale, 0], [a + frames, x, y, scale, 1]])
        return row_index

    def exit(self, row_index, frames=7):
        """Fade out over the last frames. A row that already moves is split first, so that the
        unchanged middle never counts as motion. Returns the index of the row that exits."""
        row = self.items[row_index]
        require(6 <= frames <= 8, "Salida fuera de medida · " + row["name"])
        b = row["b"]
        start = b - 1 - frames
        require(start > row["a"], "Tira demasiado corta para salir · " + row["name"])
        if row.get("keys"):
            require(row["keys"][-1][0] < start, "Salida encima de otra animación · " + row["name"])
            state = sample(row, start)
            row["b"] = start
            skip = ("kind", "a", "b", "x", "y", "ch", "name", "keys")
            self.put(row["kind"], start, b, row["x"], row["y"], row["ch"], row["name"],
                     **{k: v for k, v in row.items() if k not in skip})  # fmt: skip
            row_index = len(self.items) - 1
            require(self.items[row_index]["ch"] == row["ch"], "Demasiadas capas · " + row["name"])
            x, y, scale, alpha = state
        else:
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
        """Slow push on a model held from a to b: x1.08 per 300 frames, up to `limit` (never above 1.0).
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
        return row_index

    def travel(self, icon, points, a, b, size=TRAVELLER, layer=TRAVEL_LAYER):
        """A traveller (spec §3): an icon through screen points [(frame, x, y)], one eased key per point.
        It fades in on the first point before leaving and fades out on the last one after arriving,
        inside [a, b). Returns the row index."""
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
        spots = [sample({"keys": keys}, f)[:2] for f in range(depart, arrive + 1)]
        run = [0.0]
        for (x0, y0), (x1, y1) in zip(spots, spots[1:]):
            run.append(run[-1] + ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
        span = TRAVEL_SPAN - 1
        require(
            all(run[min(i + span, len(run) - 1)] - run[i] <= TRAVEL_REACH for i in range(len(run))),
            "Viajero demasiado rápido · " + icon,
        )
        self.put(
            "image", keys[0][0], keys[-1][0] + 1, *keys[0][1:3], layer, name,
            path=self.art.texture(ICONS[icon], size), role="traveller", keys=keys,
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
                icon = self.art.texture(ICONS[node["icon"]], NODE_ICON)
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
            lines.append((seg, vertical, above, bool(e.get("label"))))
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
            (x0, y0, x1, y1), vertical, above, labelled = lines[edge]
            for rank, k in enumerate(members):
                mark = marks[k]
                f = timed["marks"][k]
                on_time(f, "marca " + mark["text"])
                t = (rank + 0.5) / len(members)  # in declaration order, along the arrow's direction
                px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                first = len(self.items)
                if vertical:
                    left = side == "top"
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

    def explain(self, a, b, data, earlier, result_at, exam, layout="lateral"):
        style = data.get("style", "normal")
        label = data["big"]
        detail = data.get("detail")
        accent = AMBER if style in ("question", "warning") else CYAN
        if layout != "lateral":
            # A short headline in the eyebrow's band (190-250); the model scales down, never the text.
            self.text(a, b, 110, 220, label, 52, 1700, WHITE, "Titulo", minimum=48, key=True)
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


def extend_strip(board, runs, a, b, uid, frames, placement, spot, still, push=True, place=None):
    """Version 2: consecutive beats with the same model share one strip while they keep its place.
    A question, a reading pause, a message, a model change or a still beat starts a new one.
    `spot` is (model, focus, inset); `place` is ("lateral", y, scale) or a named place of STAGES.
    A change of layout keeps the strip and records a cut where default_motion moves it."""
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


@lru_cache(maxsize=512)
def pose_shape(path):
    """(width, height) of a pose image and its opaque box in image pixels, or None if empty."""
    from PIL import Image

    from plates import opaque_box

    with Image.open(path) as image:
        size = image.size
    return size, opaque_box(path)


def opaque_extent(row, pose_path):
    """Image size and opaque box over every pose of a model row; None when any pose is unavailable."""
    return pose_extent(row["id"], row["frames"], pose_path)


def pose_extent(uid, frames, pose_path):
    """Image size and opaque box over the given poses of one model; None when any pose is unavailable."""
    if pose_path is None:
        return None
    paths = [pose_path(uid, f) for f in sorted(set(frames))]
    if not paths or any(p is None or not Path(p).is_file() for p in paths):
        return None
    shapes = [pose_shape(str(p)) for p in paths]
    sizes = {size for size, _ in shapes}
    boxes = [box for _, box in shapes if box]
    if len(sizes) != 1 or not boxes:
        return None
    return sizes.pop(), [min(b[0] for b in boxes), min(b[1] for b in boxes),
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


def fit(extent, stage):
    """(x, y, scale) that centres the opaque box in the stage at the largest scale that fits (≤ 1.0)."""
    (w, h), (u0, v0, u1, v1) = extent
    left, top, right, bottom = stage
    s = floor(min(MAX_SCALE, (right - left) / (u1 - u0), (bottom - top) / (v1 - v0)) * 1e4) / 1e4
    while True:
        x = round((left + right) / 2 - ((u0 + u1) / 2 - w / 2) * s, 2)
        y = round((top + bottom) / 2 - ((v0 + v1) / 2 - h / 2) * s, 2)
        if inside(screen_box(extent, [(x, y, s)]), stage):
            return x, y, s
        s = round(s - 1e-4, 4)  # rounding of the screen box: shave a hair off the scale


def push_room(row, extent, focus, labels, base=None, stage=None):
    """Largest push scale (≤ 1.0) whose opaque box stays clear of the labels around the strip,
    from the place `base` (x, y, scale) and, with a `stage`, inside it."""
    if extent is None:
        return MAX_SCALE
    x0, y0, s0 = base or (row["x"], row["y"], row["scale"])
    dx, dy = (focus[0] - POSE[0] / 2, focus[1] - POSE[1] / 2) if focus else (0, 0)

    def clear(s):
        box = screen_box(extent, [(x0 - dx * (s - s0), y0 - dy * (s - s0), s)])
        if stage and not inside(box, stage):
            return False
        return not any(overlaps(box, t["box"]) for t in labels)

    if not clear(s0):
        return s0  # already covered at the base scale: validate names the label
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


def default_motion(board, runs, explained, assets, pose_path):
    """Version 2 motion that needs no direction (spec §5): label entrances and exits, and the push."""
    rows = board.items
    n = board.duration
    texts = [r for r in rows if r["kind"] == "text"]

    def same(r):
        return r["text"], r["x"], r["y"], r["size"], r["font"], r["color"]

    starts = {(same(r), r["a"]) for r in texts}
    ends = {(same(r), r["b"]) for r in texts}
    cuts = {a for run in runs for a, _ in run["places"][1:]}  # a layout change moves the model there
    for lo, hi, still in explained:
        for i in range(lo, hi):
            row = rows[i]
            if row["kind"] != "text" or still:
                continue
            a, b = row["a"], row["b"]
            # Across a layout change the new labels enter for as long as the model moves.
            frames = MOVE if a in cuts else 10
            enters = (same(row), a) not in ends  # an identical label just before: it simply stays
            leaves = b < n and (same(row), b) not in starts
            slid = enters and b - a > frames
            if not enters and row.get("fade"):
                row["fade"] = 0
            if slid:
                board.slide(i, frames)
            if leaves and b - 8 > (a + frames if slid else a):
                board.exit(i)
    models = [r for r in rows if r["kind"] == "model"]
    # Every strip takes its first place before any key is written, so that `follows` compares real places.
    segments = {}
    for run in runs:
        row = rows[run["index"]]
        bounds = [a for a, _ in run["places"][1:]] + [row["b"]]
        spans = [(a, b, place) for (a, place), b in zip(run["places"], bounds, strict=True)]
        segments[run["index"]] = [(a, b, place, settle(row, a, b, place, pose_path)) for a, b, place in spans]
        row["x"], row["y"], row["scale"] = segments[run["index"]][0][3]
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
            start = lo
            if k:
                require(hi - lo > MOVE, "Composición demasiado breve para el cambio · " + place[0])
                board.move(i, lo, MOVE, *base)  # from wherever the push of the previous place left it
                start = lo + MOVE
            if not run["push"]:
                continue
            last = k == len(parts) - 1
            labels = [t for t in texts if t["a"] < hi and t["b"] > start]
            extent = pose_extent(row["id"], poses_between(row, lo, hi), pose_path)
            limit = push_room(row, extent, focus, labels, base, STAGES.get(place[0]))
            for h0, h1 in holds(row):
                h0, h1 = max(h0, start), min(h1, hi)
                if h1 - h0 <= HOLD:
                    continue
                # Back to the base scale before the next action, or before the same model continues on a
                # cut. Before a layout change the move itself starts from the pushed state.
                back = h1 < hi or (last and follows)
                stop = h1 - SETTLE if back else h1
                board.push(i, h0, stop, focus, limit)
                if back and tuple(sample(row, stop - 1)[:3]) != base:
                    board.move(i, stop - 1, SETTLE, *base)
        if run.get("leave") and row["b"] < n and row["b"] - row["a"] > 20:
            if row.get("fade"):
                board.keyed(i, [])  # the fade becomes keys first, so the exit splits off the still middle
            board.exit(i)  # a doble's second model fades out when the composition ends
    for row in [r for r in rows if r["kind"] == "model"]:
        extent = opaque_extent(row, pose_path)
        if extent:
            keys = row.get("keys") or []
            row["box"] = screen_box(extent, [(row["x"], row["y"], row["scale"])] + [k[1:4] for k in keys])
            # The box is a union over the strip; check_motion refines it per frame with the extent.
            row["extent"] = [list(extent[0]), list(extent[1])]


def poses_between(row, lo, hi):
    """Poses a model row shows on scene frames [lo, hi)."""
    poses = row["frames"]
    return sorted({poses[min(f - row["a"], len(poses) - 1)] for f in range(lo, hi)})


def settle(row, lo, hi, place, pose_path):
    """(x, y, scale) of a strip in one place. Outside `lateral` it needs the opaque box of its poses."""
    if place[0] == "lateral":
        return LATERAL_X, place[1], place[2]
    extent = pose_extent(row["id"], poses_between(row, lo, hi), pose_path)
    require(extent, "Falta la imagen de la pose para encajar la maqueta · " + row["id"])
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
            board.travel(spec["icon"], points, a, b, layer=layer)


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
        if beat.get("travel"):
            require(version >= 2, "Los viajeros exigen la versión 2 del diseño · " + uid)
            beat = bind_travel(
                beat, lambda word: time_of({**beat, "target": word}, "target", marks, takes, segments, start)
            )
        if beat.get("layout") == "diagrama" or beat.get("style") == "diagram":
            require(version >= 2, "Los diagramas exigen la versión 2 del diseño · " + uid)
            require(beat.get("layout") == "diagrama" and beat.get("style") == "diagram", DIAGRAM_PAIR)
            beat = bind_diagram(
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
    runs, explained = [], []  # version 2: continuous model strips, and the label rows of each beat
    seconds = []  # version 2: the second model of `doble` beats
    pending = []  # version 2: travellers of each beat, placed once the model strips are final
    hidden = False  # version 2: a diagram beat just took the model off screen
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
        drawn = layout == "diagrama"  # a diagram is its own composition: no model on screen
        if version >= 2:
            require(layout in LAYOUTS, "Composición desconocida · " + str(layout))
            if drawn:
                odd = ("detail", "motion", "second", "comparison", "conversion", "focus", "rows", "label")
                odd = next((f for f in odd if data.get(f)), None)
                require(not odd, "Un diagrama no lleva " + str(odd) + " · " + data["big"])
            elif layout != "lateral":
                style = data.get("style", "normal")
                odd = next((f for f in ("comparison", "conversion") if data.get(f)), None)
                require(style in FRONT_STYLES and not odd, "Estilo solo en lateral · " + (odd or style))
            if layout != "lateral":
                require(not exam, "Tarjeta de examen solo en lateral")
            hidden = drawn
        if version >= 2 and not drawn:
            # The model goes first so that a strip continued over several beats keeps its channel.
            place = {"protagonista": ("protagonista",), "doble": ("izquierda",)}.get(layout)
            spot = (current, data.get("focus"), inset)
            extend_strip(board, runs, a, b, current, frames, placement, spot, still, push=not inset, place=place)
            if data.get("travel"):
                pending.append((data, a, b, runs[-1]["index"], None))
            if layout == "doble":
                second = data.get("second")
                require(second, "Falta la segunda maqueta · doble")
                other = second.get("modelId", current)
                require(other in assets, "Maqueta desconocida · " + other)
                pose = second.get("pose", 1)
                last = max(y for _, y in assets[other]["clips"].values())
                require(isinstance(pose, int) and 1 <= pose <= last, "Pose fuera de la maqueta · " + other)
                spot = (other, None, ("segunda", pose))  # no focus: the second model is never pushed
                extend_strip(board, seconds, a, b, other, [pose], dict(fade=6), spot, still, False, ("derecha",))
        if layout == "lateral":
            board.eyebrow(a, b, label, AMBER if exam or data.get("style") == "warning" else CYAN)
        first = len(board.items)
        board.explain(a, b, data, earlier, result_at, exam, layout)
        if version >= 2:
            explained.append((first, len(board.items), still))
        if drawn:
            # Drawn after `explained`: default_motion moves the headline, the diagram moves itself.
            try:
                nodes = board.diagram(a, b, data, n)
            except ValueError as error:
                raise ValueError(f"{error} · diagrama «{data['big']}»") from error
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
    if version >= 2:
        for run in seconds:
            run["leave"] = True
        default_motion(board, runs + seconds, explained, assets, getattr(artwork, "pose_path", None))
        place_travellers(board, pending, assets)
        board.data["version"] = 2
    return validate(board.data)


def composition(job, tl, assets):
    from graphics import Artwork
    from cache import atomic

    artwork = Artwork(job)
    track = job.cfg["manifest"]["track"]
    order = [s["id"] for s in job.cfg["scenes"]]
    version = job.cfg.get("designVersion", 1)
    output = getattr(job, "output", None)
    if version >= 2 and output is not None:
        # Poses installed by an earlier render. On a first run they are missing and no box is stored.
        planos = Path(output) / "blender/media/planos"
        artwork.pose_path = lambda uid, frame: planos / uid / f"f{frame:04}.png"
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
