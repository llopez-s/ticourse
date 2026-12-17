"""De la sede electrónica al servidor que responde."""

from props import base, blue, box, brass, co, cyl, group, ice, ink, lit, navy, ring
from maquetas import FRONT, TEAL, LIGHT
from maquetas.server import server
from maquetas.terminal import terminal
from maquetas.signal import link_signal

CAMERA = (6.93, 1.61, 21, 22)


def building(p, pos, size=1):
    g = group("Casa consistorial", p, pos, scale=size)
    for i in range(3):
        box(
            g,
            (0, -0.12 + 0.063 * i, 0.066 + i * 0.119),
            (3.53 - i * 0.17, 1.94 - i * 0.135, 0.145),
            LIGHT,
            0.045,
        )
    box(g, (0, 0.157, 1.052), (2.94, 1.04, 1.59), "#317499", 0.071)
    for x in (-1.07, 0, 1.07):
        box(g, (x, -0.39, 1.06), (0.533, 0.078, 1.27), ink, 0.02)
        for s in (-1, 1):
            box(g, (x + s * 0.111, -0.439, 1.1), (0.197, 0.032, 1.12), TEAL if x else blue, 0.012)
    for x in (-1.351, -0.739, 0.739, 1.351):
        cyl(g, (x, -0.611, 1.073), 0.116, 1.42, ice, 0.02, top=0.097)
        for z in (0.417, 1.717):
            cyl(g, (x, -0.611, z), 0.158, 0.123, brass(), 0.022)
    box(g, (0, -0.005, 1.875), (3.42, 1.76, 0.232), ice, 0.056)
    box(g, (0, -0.002, 2.052), (3.58, 1.89, 0.138), brass(), 0.042)
    for i in range(5):
        box(
            g,
            (0, 0, 2.193 + i * 0.112),
            (3.28 - i * 0.444, 1.70 - i * 0.203, 0.154),
            navy if i % 2 else blue,
            0.044,
        )
    cyl(g, (0, 0, 3.061), 0.028, 0.93, brass(), 0.006)
    box(g, (0.319, 0, 3.33), (0.638, 0.047, 0.381), lit(co, 0.42), 0.022)
    ring(g, (0, -0.481, 1.585), 0.107, 0.03, brass(), rot=FRONT)
    for x in (-1.809, 1.809):
        cyl(g, (x, -0.07, 0.428), 0.052, 0.813, brass(), 0.018)
        for i in range(3):
            cyl(g, (x, -0.07, 0.712 + i * 0.249), 0.342 - i * 0.063, 0.621, TEAL, 0.028, top=0.045)


def build(parent, cfg):
    base(parent, 3.13)
    building(parent, (-0.376, 0.825, 0.35), 1.01)
    terminal(parent, (-0.882, -1.302, 0.359), 0.948, 21)
    server(parent, (1.548, -0.543, 0.35), 3, 0.788, -5)
    link_signal(
        parent,
        [
            (-0.5, -1.66, 0.55),
            (0.23, -1.876, 0.543),
            (0.98, -1.738, 0.528),
            (1.636, -1.392, 0.581),
            (1.764, -1.01, 0.616),
        ],
        1,
        32,
    )
    return dict(connect=[1, 32])
