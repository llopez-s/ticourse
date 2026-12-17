"""Un conmutador de capa 3 entre dos redes: una tabla compartida o una por red."""

from props import Z, amber, ball, base, blue, box, co, coral, cyl, group, ice, ink, line, lit, move, navy, ring, rims, zoom
from maquetas import METAL, TEAL, LIGHT
from maquetas.server import server
from maquetas.terminal import terminal
from maquetas.campus import HIDE, toggle

CAMERA = (7.4, 1.5, 12, 18)

LEFT, RIGHT = -1.75, 1.75


def table(parent, pos, color, rows=4):
    """A route table drawn as a signboard: one lit bar per destination."""
    g = group("Tabla", parent, pos)
    cyl(g, (0, 0.05, -0.55), 0.04, 1.1, METAL, 0.01)
    box(g, Z, (1.0, 0.08, 0.72), navy, 0.04)
    box(g, (0, -0.045, 0.27), (0.9, 0.01, 0.1), lit(color, 1.4), 0.006)
    bars = []
    for r in range(rows):
        bars.append(box(g, (-0.05, -0.046, 0.1 - r * 0.13), (0.7, 0.01, 0.06), LIGHT, 0.006))
    return g, bars


def build(parent, cfg):
    base(parent, 3.0)
    # Two networks, each on its own coloured pad.
    for x, color in ((LEFT, co), (RIGHT, amber)):
        cyl(parent, (x, -0.35, 0.37), 0.95, 0.04, lit(color, 0.35), 0.01, n=64)
    terminal(parent, (LEFT, -0.25, 0.39), 0.42, 14)
    terminal(parent, (LEFT - 0.55, -0.85, 0.39), 0.34, 22)
    server(parent, (RIGHT, -0.2, 0.39), 2, 0.45, -12)
    # The layer-3 switch in the middle.
    box(parent, (0, 0.05, 0.62), (1.3, 0.9, 0.5), blue, 0.06)
    box(parent, (0, -0.405, 0.62), (1.1, 0.02, 0.3), ink, 0.015)
    for k in range(8):
        box(parent, (-0.42 + k * 0.12, -0.42, 0.6), (0.07, 0.01, 0.07), lit(co if k < 4 else amber, 1.0), 0.004)
    a = (LEFT + 0.3, -0.2, 0.75)
    m = (0, -0.1, 0.9)
    b = (RIGHT - 0.35, -0.2, 0.75)
    line(parent, [a, m], 0.03, ink)
    line(parent, [m, b], 0.03, ink)
    line(parent, [(a[0], a[1], a[2] + 0.03), (m[0], m[1], m[2] + 0.03)], 0.014, lit(co, 1.0))
    line(parent, [(m[0], m[1], m[2] + 0.03), (b[0], b[1], b[2] + 0.03)], 0.014, lit(amber, 1.0))
    # One shared table at first; it splits into two (one per VRF) in «split».
    shared, _ = table(parent, (0, 0.45, 2.05), ice, 4)
    toggle(shared, (1, True), (27, False))
    left, lbars = table(parent, (-0.62, 0.45, 2.05), co, 3)
    right, _ = table(parent, (0.62, 0.45, 2.05), amber, 3)
    # In «cut» the new table lacks the route to the other side.
    toggle(lbars[2], (1, True), (46, False))
    for g in (left, right):
        zoom(g, (1, HIDE), (26, HIDE), (27, 0.5), (32, 1.06), (34, 1))
    wall = box(parent, (0, 0.45, 1.75), (0.05, 0.5, 1.3), lit(TEAL, 1.5), 0.015)
    zoom(wall, (1, HIDE), (34, HIDE), (40, 1))
    # «route»: a packet crosses from one network to the other through the shared table.
    p = group("Paquete", parent, a)
    ball(p, Z, 0.1, lit(ice, 2.6))
    move(p, (3, a), (11, m), (19, b))
    toggle(p, (1, False), (3, True), (20, False))
    # «cut»: the same packet stops at the switch; nothing reaches the other side.
    q = group("Paquete", parent, a)
    ball(q, Z, 0.1, lit(co, 2.6))
    move(q, (44, a), (52, m))
    toggle(q, (1, False), (44, True), (58, False))
    stop = ring(parent, (m[0], m[1] - 0.05, m[2]), 0.22, 0.03, lit(coral, 2.2), rot=(1.5708, 0, 0))
    zoom(stop, (1, HIDE), (52, HIDE), (55, 1.2), (58, 1))
    return dict(route=[1, 24], split=[25, 42], cut=[43, 60])
