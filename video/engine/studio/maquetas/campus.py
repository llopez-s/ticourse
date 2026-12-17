"""La sede en corte: plantas, conmutadores de acceso, CPD y las dos distribuciones."""

from props import Z, amber, ball, base, blue, box, co, coral, group, ice, ink, line, lit, move, navy, ring, rims, shade, text3, violet, zoom
from maquetas import FRONT, METAL, TEAL, LIGHT
from maquetas.server import server

CAMERA = (7.9, 1.75, 24, 15)
# Rest-pose anchors for 2D labels: top of each distribution cabinet, the CPD roof, each floor's access switch.
ANCHORS = {
    "DIST1": (-0.3, -1.55, 1.05),
    "DIST2": (1.25, -1.05, 1.05),
    "CPD": (1.05, 0.9, 1.37),
    "planta-1": (0.05, -0.2, 0.58),
    "planta-2": (0.05, -0.2, 1.5),
    "planta-3": (0.05, -0.2, 2.42),
}

FLOORS = (0.42, 1.34, 2.26)
SINGLE = 1  # The floor that loses its second uplink in the question.
STORM_FLOOR = 0  # The only floor whose storm survives the layer-3 border.
HIDE = 0.0001


def toggle(ob, *points):
    """Visibility switches between consecutive integer frames, never a visible shrink."""
    keys, last = [], None
    for f, on in points:
        if last is not None and f - 1 > keys[-1][0]:
            keys.append((f - 1, last))
        keys.append((f, 1 if on else HIDE))
        last = keys[-1][1]
    return zoom(ob, *keys)


def access(parent, z):
    """Floor slab, two desks and the access switch at the front edge."""
    box(parent, (-0.92, 0.32, z), (2.46, 1.62, 0.1), LIGHT, 0.035)
    for x in (-1.62, -0.98):
        box(parent, (x, 0.62, z + 0.2), (0.48, 0.3, 0.04), rims, 0.012)
        box(parent, (x, 0.7, z + 0.36), (0.36, 0.03, 0.24), ink, 0.012)
        box(parent, (x, 0.684, z + 0.37), (0.31, 0.02, 0.18), "#133e62", 0.008)
        for s in (-1, 1):
            box(parent, (x + s * 0.2, 0.62, z + 0.1), (0.03, 0.26, 0.18), METAL, 0.008)
    sw = (0.05, -0.2, z + 0.16)
    box(parent, sw, (0.66, 0.34, 0.15), blue, 0.04)
    for i in range(6):
        box(parent, (sw[0] - 0.24 + i * 0.096, sw[1] - 0.172, sw[2]), (0.06, 0.01, 0.05), ink, 0.005)
    ok = box(parent, (sw[0] + 0.21, sw[1] - 0.176, sw[2] + 0.035), (0.13, 0.012, 0.028), lit(co, 1.4), 0.006)
    bad = box(parent, (sw[0] + 0.21, sw[1] - 0.18, sw[2] + 0.035), (0.13, 0.012, 0.028), lit(coral, 1.9), 0.006)
    return (sw[0] + 0.33, sw[1], sw[2]), ok, bad


def distribution(parent, pos, name):
    x, y, z = pos
    box(parent, (x, y, z + 0.32), (0.86, 0.62, 0.64), navy, 0.07)
    box(parent, (x, y - 0.006, z + 0.66), (0.84, 0.6, 0.07), METAL, 0.03)
    box(parent, (x, y - 0.316, z + 0.2), (0.72, 0.02, 0.12), LIGHT, 0.012)
    for k in range(7):
        box(parent, (x - 0.27 + k * 0.09, y - 0.33, z + 0.2), (0.05, 0.01, 0.06), ink, 0.004)
    text3(parent, (x, y - 0.335, z + 0.45), name, 0.25, ice, FRONT, 0.012)
    ok = box(parent, (x, y - 0.322, z + 0.05), (0.62, 0.014, 0.04), lit(co, 1.4), 0.008)
    bad = box(parent, (x, y - 0.326, z + 0.05), (0.62, 0.014, 0.04), lit(coral, 2.0), 0.008)
    return (x, y, z + 0.7), ok, bad


def uplink(parent, a, b, color=co):
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, max(a[2], b[2]) + 0.25)
    pts = [a, ((a[0] + mid[0]) / 2, (a[1] + mid[1]) / 2, mid[2]), ((mid[0] + b[0]) / 2, (mid[1] + b[1]) / 2, mid[2]), b]
    dark = line(parent, pts, 0.032, ink, soft=True)
    glow = line(parent, [(x, y, z + 0.03) for x, y, z in pts], 0.016, lit(color), soft=True)
    hot = line(parent, [(x, y, z + 0.03) for x, y, z in pts], 0.02, lit(coral, 1.8), soft=True)
    return pts, dark, glow, hot


def pulse(parent, pts, start, end):
    p = group("Señal", parent, pts[0])
    ball(p, Z, 0.1, lit(amber, 2.4))
    steps = len(pts) - 1
    move(p, *((round(start + (end - start) * i / steps), q) for i, q in enumerate(pts)))
    toggle(p, (1, False), (start, True), (end + 1, False))
    return p


def build(parent, cfg):
    base(parent, 3.0)
    # Building shell, cut away at the front so every floor is visible.
    box(parent, (-0.92, 1.18, 1.72), (2.6, 0.12, 2.9), navy, 0.05)
    box(parent, (-2.26, 0.32, 1.72), (0.12, 1.74, 2.9), navy, 0.05)
    box(parent, (-0.92, 0.32, 3.2), (2.62, 1.78, 0.12), METAL, 0.04)
    for z in FLOORS[1:]:
        box(parent, (-2.2, 0.32, z + 0.45), (0.02, 1.5, 0.05), lit(TEAL, 0.4), 0.01)
    # CPD: a room on the same ground, with its own rack. How it joins DIST1/2 is not fixed: no link drawn.
    box(parent, (1.05, 1.32, 0.82), (1.3, 0.08, 0.95), shade, 0.03)
    box(parent, (1.68, 0.9, 0.82), (0.08, 0.9, 0.95), shade, 0.03)
    box(parent, (1.05, 0.9, 1.33), (1.38, 0.98, 0.08), METAL, 0.03)
    box(parent, (1.05, 0.46, 1.25), (1.3, 0.04, 0.08), lit(amber, 0.9), 0.012)
    server(parent, (1.05, 0.98, 0.37), 2, 0.4)
    d1, d1_ok, d1_bad = distribution(parent, (-0.3, -1.55, 0.35), "DIST1")
    d2, d2_ok, d2_bad = distribution(parent, (1.25, -1.05, 0.35), "DIST2")
    toggle(d1_ok, (1, True), (33, False), (59, True))
    toggle(d1_bad, (1, False), (33, True), (59, False))
    toggle(d2_ok, (1, True))
    toggle(d2_bad, (1, False))
    alarm = group("Avería", parent, (d1[0], d1[1], d1[2] + 0.18))
    ball(alarm, Z, 0.11, lit(coral, 2.6))
    ring(alarm, Z, 0.17, 0.014, coral)
    zoom(alarm, (1, HIDE), (32, HIDE), (36, 1.25), (39, 1), (58, 1), (59, HIDE))
    for i, z in enumerate(FLOORS):
        port, ok, bad = access(parent, z)
        links = []
        for j, (d, color) in enumerate(((d1, co), (d2, co))):
            pts, dark, glow, hot = uplink(parent, port, d, color)
            links.append((pts, dark, glow, hot))
            pulse(parent, pts, 4 + i * 5 + j * 2, 18 + i * 5 + j * 2)
            if j == 0:
                # DIST1 breaks: its links go dark.
                toggle(glow, (1, True), (35, False), (59, True))
                toggle(hot, (1, False))
            elif i == SINGLE:
                # This floor's second uplink flickers and is gone.
                toggle(glow, (1, True), (45, False), (59, True))
                toggle(hot, (1, False), (45, True), (47, False), (49, True), (51, False))
                toggle(dark, (1, True), (51, False), (59, True))
            else:
                toggle(glow, (1, True))
                toggle(hot, (1, False))
        if i == SINGLE:
            toggle(ok, (1, True), (53, False), (59, True))
            toggle(bad, (1, False), (53, True), (59, False))
            island = ring(parent, (-0.92, 0.3, z + 0.08), 1.42, 0.03, lit(coral, 2.0))
            zoom(island, (1, HIDE), (52, HIDE), (53, 0.6), (58, 1), (59, HIDE))
        else:
            toggle(ok, (1, True))
            toggle(bad, (1, False))
        # A VLAN stretched over every floor: a broadcast storm lights every access switch.
        x, y, h = port[0] + 0.1, port[1], port[2]
        flash = ring(parent, (x - 0.43, y, h), 0.52, 0.022, lit(coral, 2.2))
        storm = [(1, False), (64, True), (66, False), (68, True), (70, False), (72, True), (74, False), (76, True), (82, False)]
        if i == STORM_FLOOR:
            # Behind the layer-3 border the storm stays on its own floor.
            storm += [(90, True), (92, False), (94, True), (96, False), (98, True)]
        toggle(flash, *storm)
        piece = box(parent, (x, y, h + 0.22), (0.13, 0.13, 0.56), lit((amber, co, violet)[i], 1.8), 0.03)
        toggle(piece, (1, False), (82, True))
        for pos, dims in (
            ((-0.92, -0.52, z + 0.84), (2.52, 0.035, 0.035)),
            ((-2.17, -0.52, z + 0.45), (0.035, 0.035, 0.8)),
            ((0.33, -0.52, z + 0.45), (0.035, 0.035, 0.8)),
        ):
            wall = box(parent, pos, dims, lit(TEAL, 1.6), 0.012)
            zoom(wall, (1, HIDE), (85, HIDE), (90, 1))
    band = box(parent, (0.48, -0.2, 1.48), (0.13, 0.13, 2.05), lit(amber, 1.8), 0.03)
    toggle(band, (1, False), (59, True), (82, False))
    return dict(
        connect=[1, 30], fault=[31, 44], single=[45, 58], vlan=[59, 62], storm=[63, 80], border=[81, 84], contain=[85, 100]
    )
