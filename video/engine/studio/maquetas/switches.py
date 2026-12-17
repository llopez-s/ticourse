"""Dos palancas sobre el mismo servicio."""

from math import pi, radians as deg
from props import amber, base, box, brass, co, cyl, group, ink, lit, navy, rims, spin
from maquetas import METAL
from maquetas.server import server

CAMERA = (6.28, 1.39, 23, 24)


def build(parent, cfg):
    base(parent, 2.79)
    server(parent, (0, 0.78, 0.35), cfg.get("units", 3), 1.29)
    box(parent, (0, -0.831, 0.596), (3.85, 1.5, 0.547), navy, 0.14)
    box(parent, (0, -0.839, 0.919), (3.689, 1.376, 0.132), METAL, 0.049)
    for i, color in enumerate([co, amber]):
        x = (2 * i - 1) * 0.92
        box(parent, (x, -0.784, 0.995), (1.371, 1.09, 0.096), ink, 0.044)
        for side in (-1, 1):
            box(parent, (x + side * 0.393, -0.826, 1.207), (0.127, 0.597, 0.455), brass(rims), 0.054)
        cyl(parent, (x, -0.826, 1.307), 0.113, 1.044, brass(), 0.025, (0, pi / 2, 0))
        lever = group("Mando", parent, (x, -0.826, 1.307))
        cyl(lever, (0, 0, 0.361), 0.086, 0.717, brass(rims))
        cyl(lever, (0, 0, 0.791), 0.148, 0.807, color, 0.073, (0, pi / 2, 0))
        spin(lever, (1, (deg(40), 0, 0)), (1 + i * 14, (deg(40), 0, 0)), (14 + i * 14, (deg(-41), 0, 0)))
        box(parent, (x, -1.594, 0.597), (1.046, 0.062, 0.079), lit(color, 0.9), 0.02)
    return dict(lever=[1, 28])
