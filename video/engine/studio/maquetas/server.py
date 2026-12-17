"""Bastidor de altura configurable con mallas de módulos enlazadas."""

from math import radians as deg
from props import amber, box, brass, co, cyl, group, ink, lit, navy, shade
from maquetas import FRONT, METAL, LIGHT


def server(parent, pos, units=3, scale=1, turn=0, accent=co):
    p = group("Bastidor", parent, pos, (0, 0, deg(turn)), scale)
    h = 0.46 * units + 0.28
    box(p, (0, 0, h / 2), (1.84, 1.23, h), navy, 0.1)
    box(p, (0, -0.026, h - 0.04), (1.82, 1.22, 0.11), METAL, 0.047)
    for i in range(units):
        z = 0.36 + i * 0.46
        box(p, (0, -0.621, z), (1.64, 0.094, 0.39), LIGHT, 0.03)
        box(p, (-0.139, -0.685, z), (1.21, 0.044, 0.24), ink, 0.019)
        for k in range(8):
            box(p, (-0.65 + k * 0.092, -0.709, z), (0.045, 0.022, 0.16), shade, 0.006)
        for k in range(3):
            cyl(
                p,
                (0.17 + 0.105 * k, -0.712, z),
                0.035,
                0.028,
                lit(accent if k != 2 else amber),
                0.006,
                FRONT,
                n=16,
            )
        cyl(p, (0.624, -0.692, z), 0.078, 0.047, brass(), 0.012, FRONT)
    for k in range(8):
        box(p, (-0.527 + k * 0.15, 0, h + 0.02), (0.054, 0.56, 0.016), ink, 0.006)
    return p
