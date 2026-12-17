"""La ciudad del guion: calles con portales, una avenida por barrio y la circunvalación."""

from math import cos, sin, radians as deg
from props import Z, amber, ball, base, blue, box, co, coral, cyl, group, ice, ink, line, lit, mint, move, navy, ring, rims, shade, zoom
from maquetas import METAL, TEAL, LIGHT
from maquetas.campus import HIDE, toggle

CAMERA = (7.6, 0.9, 18, 34)

RING = 2.3
INNER = 0.62
BARRIOS = (90, 210, 330)
ROAD_Z = 0.37


def polar(r, a, z=ROAD_Z):
    return (r * cos(deg(a)), r * sin(deg(a)), z)


def street_points(a, along, side):
    """A street leaves the avenue at distance «along», to one side, and ends among the doorways."""
    start = polar(along, a, ROAD_Z + 0.05)
    off = deg(a + 90 * side)
    end = (start[0] + 0.62 * cos(off), start[1] + 0.62 * sin(off), start[2])
    return end, start


def build(parent, cfg):
    base(parent, 3.0)
    # Ring road (the core): a dark road and a light that can switch off.
    ring(parent, (0, 0, ROAD_Z), RING, 0.09, ink)
    halo = ring(parent, (0, 0, ROAD_Z + 0.06), RING, 0.03, lit(co, 1.4))
    toggle(halo, (1, False), (25, True), (49, False))
    plaza = cyl(parent, (0, 0, ROAD_Z + 0.02), INNER, 0.05, lit(amber, 0.9), 0.01, n=64)
    zoom(plaza, (1, HIDE), (50, HIDE), (55, 1))
    cars_on_ring = []
    for a in BARRIOS:
        # The avenue of this barrio, from the centre to the ring.
        mid = (RING + INNER) / 2
        box(parent, polar(mid, a, ROAD_Z), (RING - INNER, 0.26, 0.04), shade, 0.01, (0, 0, deg(a)))
        box(parent, polar(mid, a, ROAD_Z + 0.03), (RING - INNER, 0.05, 0.02), lit(mint, 0.8), 0.006, (0, 0, deg(a)))
        for k, along in enumerate((1.05, 1.55)):
            for side in (-1, 1):
                end, start = street_points(a, along, side)
                cx, cy = (end[0] + start[0]) / 2, (end[1] + start[1]) / 2
                box(parent, (cx, cy, ROAD_Z), (0.62, 0.12, 0.03), shade, 0.008, (0, 0, deg(a + 90)))
                # Doorways: little blocks along the street.
                for d in (0.25, 0.5):
                    for lane in (-1, 1):
                        off = deg(a + 90 * side)
                        px = start[0] + d * cos(off) + lane * 0.15 * cos(deg(a))
                        py = start[1] + d * sin(off) + lane * 0.15 * sin(deg(a))
                        h = 0.18 + 0.08 * ((k + d * 4 + lane) % 3)
                        box(parent, (px, py, ROAD_Z + h / 2), (0.13, 0.13, h), blue if lane > 0 else navy, 0.02)
                        box(parent, (px, py, ROAD_Z + h + 0.004), (0.12, 0.12, 0.01), lit(co, 0.35), 0.003)
                # «streets»: cars leave the doorways, join the avenue and reach the ring.
                car = group("Coche", parent, end)
                ball(car, Z, 0.06, lit(amber, 2.4))
                t0 = 2 + k * 4 + (side + 1) * 2
                move(car, (t0, end), (t0 + 6, start), (t0 + 14, polar(RING, a, ROAD_Z + 0.05)))
                toggle(car, (1, False), (t0, True), (t0 + 15, False))
        # «ring»: cars go round the ring road. They keep moving during the jam.
        for n in range(2):
            c = group("Coche", parent, polar(RING, a))
            ball(c, Z, 0.065, lit(ice, 2.2))
            keys = []
            for f in range(26, 49, 2):
                keys.append((f, polar(RING, a + 40 * n + (f - 26) * 3.2, ROAD_Z + 0.07)))
            for f in range(61, 83, 2):
                keys.append((f, polar(RING, a + 40 * n + (f - 61) * 3.2, ROAD_Z + 0.07)))
            move(c, *keys)
            toggle(c, (1, False), (26, True), (49, False), (61, True), (83, False))
    # «jam»: one street fills with stopped cars; the ring keeps flowing.
    end, start = street_points(BARRIOS[0], 1.55, 1)
    for n in range(5):
        t = n / 4
        pos = (end[0] + (start[0] - end[0]) * t, end[1] + (start[1] - end[1]) * t, ROAD_Z + 0.06)
        c = group("Coche parado", parent, pos)
        ball(c, Z, 0.06, lit(coral, 2.0))
        zoom(c, (1, HIDE), (61 + n * 2, HIDE), (62 + n * 2, 1), (82, 1), (83, HIDE))
    # «signs»: one signpost that every car reads; «own»: a second, shorter one.
    post = group("Poste", parent, (0, 0, ROAD_Z))
    cyl(post, (0, 0, 0.55), 0.035, 1.1, METAL, 0.01)
    for i, color in enumerate((co, amber, ice)):
        box(post, (0.22, 0, 0.95 - i * 0.2), (0.42, 0.05, 0.14), lit(color, 1.2), 0.02)
    zoom(post, (1, HIDE), (84, HIDE), (90, 1))
    own = group("Poste propio", parent, polar(1.1, 300, ROAD_Z))
    cyl(own, (0, 0, 0.35), 0.035, 0.7, METAL, 0.01)
    box(own, (0.22, 0, 0.6), (0.42, 0.05, 0.14), lit(amber, 1.3), 0.02)
    zoom(own, (1, HIDE), (102, HIDE), (108, 1))
    for i, color in enumerate((co, amber)):
        c = group("Coche", parent, polar(0.9, 150 + 60 * i, ROAD_Z + 0.06))
        ball(c, Z, 0.07, lit(color, 2.4))
        toggle(c, (1, False), (90, True))
        if i == 1:
            move(c, (1, polar(0.9, 210, ROAD_Z + 0.06)), (108, polar(0.9, 210, ROAD_Z + 0.06)),
                 (116, polar(0.75, 290, ROAD_Z + 0.06)))
    return dict(streets=[1, 24], ring=[25, 48], collapsed=[49, 60], jam=[61, 82], signs=[83, 100], own=[101, 118])
