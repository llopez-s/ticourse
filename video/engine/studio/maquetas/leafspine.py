"""Hojas y espinas: cada hoja sube a todas las espinas y el tráfico se reparte."""

from props import Z, amber, ball, base, blue, box, co, cyl, group, ice, ink, line, lit, move, navy, rims, zoom
from maquetas import METAL
from maquetas.server import server
from maquetas.campus import HIDE, toggle

CAMERA = (7.6, 1.35, 14, 25)
# Rest-pose anchors for 2D labels: top of each leaf switch and of each spine (the fourth appears in «grow»).
ANCHORS = {
    "hoja-1": (-2.04, -0.95, 1.22),
    "hoja-2": (-0.68, -0.95, 1.22),
    "hoja-3": (0.68, -0.95, 1.22),
    "hoja-4": (2.04, -0.95, 1.22),
    "espina-1": (-1.8, 1.05, 1.74),
    "espina-2": (-0.6, 1.05, 1.74),
    "espina-3": (0.6, 1.05, 1.74),
    "espina-4": (1.8, 1.05, 1.74),
}

# First pose of «grow» in which each late anchor is whole (the spine scales in from pose 38 to 45).
LATE_ANCHORS = {"espina-4": 45}

LEAVES = (-2.04, -0.68, 0.68, 2.04)
SPINES = (-1.8, -0.6, 0.6, 1.8)  # The last one only appears in «grow».
LEAF_Y, SPINE_Y = -0.95, 1.05
LEAF_Z, SPINE_Z = 1.22, 1.74


def leaf(parent, x):
    server(parent, (x, LEAF_Y, 0.35), 2, 0.52)
    top = (x, LEAF_Y, LEAF_Z)
    box(parent, (x, LEAF_Y, LEAF_Z - 0.1), (0.9, 0.52, 0.16), blue, 0.04)
    box(parent, (x, LEAF_Y - 0.262, LEAF_Z - 0.1), (0.7, 0.012, 0.05), lit(co, 1.2), 0.006)
    return top


def spine(parent, x):
    g = group("Espina", parent, (x, SPINE_Y, 0.35))
    cyl(g, (0, 0, 0.7), 0.07, 1.4, METAL, 0.02)
    box(g, (0, 0, 1.52), (0.88, 0.56, 0.3), navy, 0.05)
    box(g, (0, -0.002, 1.69), (0.86, 0.54, 0.05), METAL, 0.02)
    box(g, (0, -0.285, 1.56), (0.68, 0.012, 0.07), lit(amber, 1.3), 0.006)
    for k in range(6):
        box(g, (-0.25 + k * 0.1, -0.286, 1.45), (0.05, 0.01, 0.05), ink, 0.004)
    return g, (x, SPINE_Y, SPINE_Z)


def link(parent, a, b, glow=True):
    dark = line(parent, [a, b], 0.026, ink)
    lightline = line(parent, [(a[0], a[1], a[2] + 0.025), (b[0], b[1], b[2] + 0.025)], 0.011, lit(co, 0.9)) if glow else None
    return dark, lightline


def build(parent, cfg):
    base(parent, 3.02)
    tops = [leaf(parent, x) for x in LEAVES]
    spines = [spine(parent, x) for x in SPINES]
    for i, (g, s) in enumerate(spines):
        for t in tops:
            dark, glowing = link(parent, t, s)
            if i == 3:
                # The new spine and its uplinks arrive one by one.
                at = 46 + 3 * tops.index(t)
                toggle(dark, (1, False), (at, True))
                toggle(glowing, (1, False), (at, True))
    new, _ = spines[3]
    zoom(new, (1, HIDE), (37, HIDE), (38, 0.2), (43, 1.06), (45, 1))
    # ECMP: three flows leave the first leaf, each through a different spine, and meet at the last one.
    src, dst = tops[0], tops[3]
    for i in range(3):
        s = spines[i][1]
        hot = [line(parent, [(a[0], a[1], a[2] + 0.03), (b[0], b[1], b[2] + 0.03)], 0.02, lit(amber, 1.6)) for a, b in ((src, s), (s, dst))]
        for h in hot:
            toggle(h, (1, False), (3, True), (37, False))
        p = group("Flujo", parent, src)
        ball(p, Z, 0.11, lit(amber, 2.6))
        start = 5 + i * 3
        move(p, (start, src), (start + 12, s), (start + 24, dst))
        toggle(p, (1, False), (start, True), (start + 25, False))
    return dict(ecmp=[1, 36], grow=[37, 58])
