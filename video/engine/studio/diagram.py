"""Pure geometry for diagrams that build up with the narration (no bpy, no layout).

Every node has its own box size, normally measured from its label with
`node_size` (text width comes from a `measure(text, size) -> px` callable, so
the caller passes the studio's real font metrics, e.g.
`lambda t, s: art.face(f, s).getlength(t)` with the face that draws the label).
`place` computes the centres from those sizes and refuses, in Spanish, layouts
that do not fit AREA or leave arrows shorter than MIN_ARROW.

Arrow labels go above the top arrow and below the bottom one (for a paired
exchange: above the forward arrow, below the return arrow). A vertical pair
sits side by side instead: forward on the left, return on the right.
"""

KINDS = ("linea", "extremos", "pila", "estrella")
AREA = (110, 250, 1810, 800)  # x0, y0, x1, y1 that every node box must fit in
LABEL_PT = 40  # minimum label size on diagrams
PAD_X, PAD_Y = 28, 10
MAX_LINES = 2
MAX_NODE_W = 420
LANE = 22  # vertical shift of paired arrows (forward up, return down)
GAP = 8  # space left between an arrow end and a node box
MIN_ARROW = 60  # visible length of a horizontal arrow
MIN_ARROW_V = 30  # same for a vertical one (the stage is much shorter)
SAFETY = 1.035  # same margin graphics.Artwork.lines uses


def node_size(label, measure, size=LABEL_PT, max_w=MAX_NODE_W):
    """(w, h) of a box that holds label at `size` px on at most two lines."""
    words = label.split()
    if not words:
        raise ValueError("Un nodo necesita una etiqueta")
    inner = max_w - 2 * PAD_X

    def width(text):
        return measure(text, size) * SAFETY

    lines, line = [], ""
    for word in words:
        attempt = (line + " " + word).strip()
        if line and width(attempt) > inner:
            lines.append(line)
            line = word
        else:
            line = attempt
    lines.append(line)
    if len(lines) > MAX_LINES or any(width(t) > inner for t in lines):
        raise ValueError(f"La etiqueta «{label}» no cabe en un nodo a {size} px")
    w = round(max(width(t) for t in lines)) + 2 * PAD_X
    h = round(len(lines) * size * 1.25) + 2 * PAD_Y
    return max(w, 160) + max(w, 160) % 2, h + h % 2  # even, so centres stay on whole pixels


def _too_wide(kind, n):
    return ValueError(f"Las etiquetas son demasiado grandes para la disposición «{kind}» con {n} nodos")


def place(kind, sizes):
    """Centres of the nodes, in declaration order; sizes is a list of (w, h)."""
    if kind not in KINDS:
        raise ValueError(f"Disposición desconocida: {kind}. Usa " + ", ".join(KINDS))
    n = len(sizes)
    if n < 2 or n > 5:
        raise ValueError("Un diagrama admite de 2 a 5 nodos")
    x0, y0, x1, y1 = AREA
    mid_x, mid_y = (x0 + x1) / 2, (y0 + y1) / 2
    need_h, need_v = MIN_ARROW + 2 * GAP, MIN_ARROW_V + 2 * GAP
    if kind == "extremos" and n != 2:
        raise ValueError("La disposición «extremos» lleva exactamente 2 nodos")
    if kind in ("linea", "extremos"):
        free = (x1 - x0) - sum(w for w, _ in sizes)
        if free / (n - 1) < need_h or any(h > y1 - y0 for _, h in sizes):
            raise _too_wide(kind, n)
        step = free / (n - 1)
        x, centres = x0, []
        for w, _ in sizes:
            centres.append((x + w / 2, mid_y))
            x += w + step
    elif kind == "pila":
        free = (y1 - y0) - sum(h for _, h in sizes)
        if free / (n - 1) < need_v or any(w > x1 - x0 for w, _ in sizes):
            raise _too_wide(kind, n)
        step = free / (n - 1)
        y, centres = y0, []
        for _, h in sizes:
            centres.append((mid_x, y + h / 2))
            y += h + step
    else:
        around = [(x0 + sizes[1][0] / 2, mid_y)]
        if n > 2:
            around.append((x1 - sizes[2][0] / 2, mid_y))
        if n > 3:
            around.append((mid_x, y0 + sizes[3][1] / 2))
        if n > 4:
            around.append((mid_x, y1 - sizes[4][1] / 2))
        centres = [(mid_x, mid_y)] + around
        cw, ch = sizes[0]
        for i in range(1, n):
            (px, py), (w, h) = centres[i], sizes[i]
            if py == mid_y:
                gap, need = abs(px - mid_x) - (cw + w) / 2, need_h
            else:
                gap, need = abs(py - mid_y) - (ch + h) / 2, need_v
            if gap < need:
                raise _too_wide(kind, n)
    centres = [(round(x), round(y)) for x, y in centres]
    if not fits(boxes_of(centres, sizes)):
        raise _too_wide(kind, n)
    return centres


def box(center, size):
    (x, y), (w, h) = center, size
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)


def boxes_of(centres, sizes):
    return [box(c, s) for c, s in zip(centres, sizes)]


def node_boxes(kind, sizes):
    return boxes_of(place(kind, sizes), sizes)


def fits(boxes, area=AREA):
    """True if every box is inside area and no two boxes overlap."""
    x0, y0, x1, y1 = area
    for b in boxes:
        if b[0] < x0 - 0.5 or b[1] < y0 - 0.5 or b[2] > x1 + 0.5 or b[3] > y1 + 0.5:
            return False
    for i, a in enumerate(boxes):
        for b in boxes[i + 1 :]:
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                return False
    return True


def _exit_t(p, d, rect):
    """Parameter t in [0, 1] where the ray p + t*d leaves rect (p inside it)."""
    t = 1.0
    for axis in (0, 1):
        if d[axis] > 0:
            t = min(t, (rect[2 + axis] - p[axis]) / d[axis])
        elif d[axis] < 0:
            t = min(t, (rect[axis] - p[axis]) / d[axis])
    return t


def edge(a, b, size_a, size_b, back=False, paired=False, gap=GAP):
    """Arrow from node centre a to node centre b, clipped outside both boxes.

    An exchange with a reply is two paired arrows: the forward one (paired=True)
    shifts up by LANE, the return one (back=True, paired by definition) down.
    Between nodes stacked vertically the shift is sideways: forward left, return right.
    A lone edge (neither flag) stays on the line between the centres.
    """
    shift = LANE if back else (-LANE if paired else 0)
    vertical = abs(b[1] - a[1]) > abs(b[0] - a[0])
    dx, dy = (shift, 0) if vertical else (0, shift)
    p, q = (a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)
    d = (q[0] - p[0], q[1] - p[1])
    if d == (0, 0):
        raise ValueError("Una flecha necesita dos nodos distintos")

    def grown(c, s):
        return (c[0] - s[0] / 2 - gap, c[1] - s[1] / 2 - gap, c[0] + s[0] / 2 + gap, c[1] + s[1] / 2 + gap)

    t0 = _exit_t(p, d, grown(p, size_a))
    t1 = 1 - _exit_t(q, (-d[0], -d[1]), grown(q, size_b))
    if t1 <= t0:
        raise ValueError("Los nodos están demasiado juntos para dibujar la flecha")
    return (p[0] + d[0] * t0, p[1] + d[1] * t0, p[0] + d[0] * t1, p[1] + d[1] * t1)


def crosses(seg, rect):
    """True if the segment (x0, y0, x1, y1) passes through the inside of rect (Liang-Barsky clip)."""
    x0, y0, x1, y1 = seg
    dx, dy = x1 - x0, y1 - y0
    lo, hi = 0.0, 1.0
    for p, q in ((-dx, x0 - rect[0]), (dx, rect[2] - x0), (-dy, y0 - rect[1]), (dy, rect[3] - y0)):
        if p == 0:
            if q <= 0:
                return False
        elif p < 0:
            lo = max(lo, q / p)
        else:
            hi = min(hi, q / p)
    return lo < hi
