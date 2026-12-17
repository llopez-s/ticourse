"""Operaria de mantenimiento con casco y uniforme personalizables."""

from math import radians as deg
from props import Z, amber, ball, box, cyl, group, ice, ink, navy
from maquetas import LIGHT


def person(parent, pos=Z, scale=1, jacket=amber, skin="#be7556", helmet=True, turn=0):
    """Small maintenance worker, boots, joints, workwear and helmet."""
    p = group("Operaria", parent, pos, (0, 0, deg(turn)), scale)
    for side in (-1, 1):
        x = side * 0.117
        box(p, (x, -0.043, 0.075), (0.176, 0.285, 0.14), ink, 0.056)
        cyl(p, (x, 0, 0.34), 0.096, 0.48, navy, 0.052, top=0.105)
        cyl(p, (x, 0, 0.247), 0.098, 0.051, LIGHT, 0.01)
    cyl(p, (0, 0, 0.735), 0.238, 0.49, jacket, 0.06, top=0.19)
    cyl(p, (0, 0, 0.59), 0.24, 0.061, ice, 0.011)
    box(p, (0, -0.215, 0.737), (0.027, 0.01, 0.34), navy, 0.006)
    for s in (-1, 1):
        a = group("Brazo", p, (0.224 * s, 0, 0.91), (deg(-9), deg(-12 * s), 0))
        cyl(a, (0, 0, -0.13), 0.078, 0.36, jacket, 0.067)
        ball(a, (0, 0, -0.26), 0.078, jacket)
        cyl(a, (0, -0.063, -0.335), 0.071, 0.226, ink, 0.04, (deg(-34), 0, 0))
        ball(a, (0, -0.126, -0.43), 0.079, ink)
    cyl(p, (0, 0, 1.0), 0.092, 0.15, skin)
    ball(p, (0, 0, 1.18), (0.205, 0.192, 0.218), skin)
    ball(p, (0, 0.072, 1.24), (0.214, 0.174, 0.214), "#332435")
    for s in (-1, 1):
        ball(p, (s * 0.079, -0.181, 1.18), (0.019, 0.011, 0.027), ink)
        ball(p, (s * 0.193, 0.007, 1.155), 0.043, skin)
    if helmet:
        ball(p, (0, 0.011, 1.33), (0.24, 0.215, 0.179), amber)
        cyl(p, (0, -0.045, 1.293), 0.269, 0.038, amber, 0.014)
        box(p, (0, 0.005, 1.49), (0.049, 0.23, 0.046), "#ffcb77", 0.021)
    return p
