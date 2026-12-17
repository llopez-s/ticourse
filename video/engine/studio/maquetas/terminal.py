"""Pantalla y teclado para las maquetas de servicio y conectividad."""

from math import radians as deg
from props import amber, ball, blue, box, brass, co, coral, group, ice, ink, lit, mint, navy, rims
from maquetas import METAL, TEAL, LIGHT


def terminal(parent, pos, scale=1, turn=0):
    p = group("Puesto", parent, pos, (0, 0, deg(turn)), scale)
    box(p, (0, 0, 0.06), (1.0, 0.67, 0.12), brass(rims))
    box(p, (0, 0.08, 0.35), (0.26, 0.21, 0.62), METAL)
    box(p, (0, 0, 1.03), (1.94, 0.18, 1.29), ink, 0.079)
    box(p, (0, -0.098, 1.04), (1.76, 0.031, 1.10), "#133e62", 0.014)
    box(p, (0, -0.12, 1.47), (1.74, 0.027, 0.19), blue, 0.012)
    for i, c in enumerate([coral, amber, mint]):
        ball(p, (-0.754 + i * 0.105, -0.14, 1.47), 0.032, lit(c), n=12)
    box(p, (-0.486, -0.125, 0.921), (0.53, 0.028, 0.594), TEAL, 0.018)
    for i, w in enumerate((0.76, 0.91, 0.61)):
        box(p, (-0.066 + w / 2, -0.125, 1.153 - i * 0.142), (w, 0.028, 0.058), ice, 0.012)
    box(p, (0.161, -0.125, 0.677), (0.46, 0.028, 0.131), lit(co), 0.014)
    box(p, (0, -0.689, 0.061), (1.62, 0.46, 0.095), navy, 0.043)
    for i in range(10):
        for j in range(3):
            box(p, (-0.65 + i * 0.144, -0.81 + j * 0.127, 0.117), (0.109, 0.098, 0.038), LIGHT, 0.012)
    return p
