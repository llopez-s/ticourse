"""Un conmutador de acceso: muchas bocas hacia los puestos y pocas subidas."""

from props import Z, amber, ball, base, blue, box, co, coral, group, ink, line, lit, move, navy, shade
from maquetas import METAL, LIGHT
from maquetas.campus import HIDE, toggle

CAMERA = (7.2, 1.55, 8, 12)

PORTS = 24  # Drawn per row; two rows suggest the 48 of the example without counting them on screen.
UPLINKS = (-0.55, 0.55)


def build(parent, cfg):
    base(parent, 2.9)
    # The distribution above, reached by two uplinks.
    box(parent, (0, 0.35, 2.85), (2.2, 0.8, 0.42), navy, 0.07)
    box(parent, (0, -0.06, 2.85), (1.9, 0.02, 0.2), LIGHT, 0.012)
    box(parent, (0, -0.075, 2.73), (1.5, 0.012, 0.04), lit(co, 1.2), 0.006)
    # The access switch, front view.
    box(parent, (0, 0.2, 1.05), (3.6, 0.9, 0.5), blue, 0.06)
    box(parent, (0, -0.255, 1.05), (3.4, 0.02, 0.4), ink, 0.02)
    for row in range(2):
        for k in range(PORTS):
            x = -1.5 + k * 3.0 / (PORTS - 1)
            z = 0.98 + row * 0.15
            box(parent, (x, -0.27, z), (0.085, 0.015, 0.085), shade, 0.006)
            box(parent, (x, -0.28, z + 0.055), (0.05, 0.01, 0.014), lit(co, 1.1), 0.003)
    # Cables down to the desks: a fan of thin lines.
    for k in range(0, PORTS, 2):
        x = -1.5 + k * 3.0 / (PORTS - 1)
        line(parent, [(x, -0.3, 0.95), (x * 1.25, -0.9, 0.5), (x * 1.45, -1.6, 0.38)], 0.012, ink, soft=True)
    flows = []
    for i, x in enumerate(UPLINKS):
        pts = [(x, 0.2, 1.3), (x, 0.25, 2.0), (x * 0.9, 0.3, 2.62)]
        dark = line(parent, pts, 0.05, ink, soft=True)
        glow = line(parent, [(a, b - 0.06, c) for a, b, c in pts], 0.024, lit(co, 1.2), soft=True)
        hot = line(parent, [(a, b - 0.06, c) for a, b, c in pts], 0.03, lit(coral, 2.0), soft=True)
        flows.append((pts, dark, glow, hot))
        for n in range(3):
            p = group("Coche", parent, pts[0])
            ball(p, Z, 0.075, lit(amber, 2.4))
            start = 3 + n * 8 + i * 4
            move(p, (start, pts[0]), (start + 5, pts[1]), (start + 10, pts[2]))
            toggle(p, (1, False), (start, True), (start + 11, False))
    _, dark, glow, hot = flows[1]
    toggle(glow, (1, True), (33, False))
    toggle(hot, (1, False), (33, True), (35, False), (37, True), (39, False))
    toggle(dark, (1, True), (39, False))
    _, _, glow0, hot0 = flows[0]
    toggle(glow0, (1, True))
    toggle(hot0, (1, False))
    # The surviving uplink carries twice the load: its cars come closer together.
    p0 = flows[0][0]
    for n in range(4):
        p = group("Coche", parent, p0[0])
        ball(p, Z, 0.075, lit(amber, 2.4))
        start = 40 + n * 1
        move(p, (start, p0[0]), (start + 2, p0[1]), (start + 4, p0[2]))
        toggle(p, (1, False), (start, True), (start + 5, False))
    return dict(lanes=[1, 30], down=[31, 48])
