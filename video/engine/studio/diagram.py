"""Pure geometry for diagrams that build up with the narration (no bpy, no layout).

Nodes are boxes of NODE_W x NODE_H (a 40 px label fits with margin). Node
centres are chosen so every box lies inside AREA, which is inside the stage
(x 40-1880, y 24-870, caption band below 872). Label width is not measured
here: callers pass it as box size if they ever need a different one.
"""

KINDS = ("linea", "extremos", "pila", "estrella")
AREA = (110, 250, 1810, 800)  # x0, y0, x1, y1 that every node box must fit in
NODE_W, NODE_H = 260, 72
LANE = 22  # vertical shift of paired arrows (forward up, return down)
GAP = 8  # space left between an arrow end and a node box


def place(kind, n):
    """Centres of n nodes, in the order they are declared."""
    if kind not in KINDS:
        raise ValueError(f"Disposición desconocida: {kind}. Usa " + ", ".join(KINDS))
    if not isinstance(n, int) or not 2 <= n <= 5:
        raise ValueError("Un diagrama admite de 2 a 5 nodos")
    x0, y0, x1, y1 = AREA
    hw, hh = NODE_W / 2, NODE_H / 2
    left, right, top, bottom = x0 + hw, x1 - hw, y0 + hh, y1 - hh
    mid_x, mid_y = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "linea":
        return [(round(left + (right - left) * i / (n - 1)), round(mid_y)) for i in range(n)]
    if kind == "extremos":
        if n != 2:
            raise ValueError("La disposición «extremos» lleva exactamente 2 nodos")
        return [(round(left), round(mid_y)), (round(right), round(mid_y))]
    if kind == "pila":
        return [(round(mid_x), round(top + (bottom - top) * i / (n - 1))) for i in range(n)]
    around = [(left, mid_y), (right, mid_y), (mid_x, top), (mid_x, bottom)]
    return [(round(mid_x), round(mid_y))] + [(round(x), round(y)) for x, y in around[: n - 1]]


def box(center, w=NODE_W, h=NODE_H):
    x, y = center
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)


def node_boxes(kind, n, w=NODE_W, h=NODE_H):
    return [box(c, w, h) for c in place(kind, n)]


def fits(boxes, area=AREA):
    """True if every box is inside area and no two boxes overlap."""
    x0, y0, x1, y1 = area
    for b in boxes:
        if b[0] < x0 or b[1] < y0 or b[2] > x1 or b[3] > y1:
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


def edge(a, b, back=False, paired=False, gap=GAP, w=NODE_W, h=NODE_H):
    """Arrow from node centre a to node centre b, clipped outside both boxes.

    Paired arrows (an exchange with a reply) are shifted vertically: the
    forward one up (-LANE), the return one (back=True) down (+LANE). A lone
    edge stays on the line between the centres.
    """
    dy = LANE if back else (-LANE if paired else 0)
    p = (a[0], a[1] + dy)
    q = (b[0], b[1] + dy)
    d = (q[0] - p[0], q[1] - p[1])
    if d == (0, 0):
        raise ValueError("Una flecha necesita dos nodos distintos")
    grow = (w + 2 * gap, h + 2 * gap)
    ra = (p[0] - grow[0] / 2, p[1] - grow[1] / 2, p[0] + grow[0] / 2, p[1] + grow[1] / 2)
    rb = (q[0] - grow[0] / 2, q[1] - grow[1] / 2, q[0] + grow[0] / 2, q[1] + grow[1] / 2)
    t0 = _exit_t(p, d, ra)
    t1 = 1 - _exit_t(q, (-d[0], -d[1]), rb)
    if t1 <= t0:
        raise ValueError("Los nodos están demasiado juntos para dibujar la flecha")
    return (p[0] + d[0] * t0, p[1] + d[1] * t0, p[0] + d[0] * t1, p[1] + d[1] * t1)
