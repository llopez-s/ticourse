"""Mostrar el recorrido completo entre terminal, encaminador y servicio."""

from props import base, blue, box, brass, co, cyl, ink, lit
from maquetas import FRONT
from maquetas.server import server
from maquetas.terminal import terminal
from maquetas.signal import link_signal

CAMERA = (6.97, 1.25, 16, 29)


def router(parent, pos, ports=6):
    x, y, z = pos
    box(parent, (x, y, z + 0.21), (1.86, 1.05, 0.42), blue, 0.074)
    for i in range(ports):
        px = x + (i - (ports - 1) / 2) * 1.51 / ports
        box(parent, (px, y - 0.523, z + 0.223), (1.1 / ports, 0.026, 0.18), ink, 0.011)
        box(parent, (px, y - 0.545, z + 0.104), (0.083, 0.02, 0.036), lit(co), 0.006)


def route():
    """Both the light tube and the pulse share the same 38 integer frame positions."""

    def arc(a, b, c, d, steps):
        for frame in range(1, steps + 1):
            t = frame / steps
            u = 1 - t
            yield tuple(
                u**3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t**3 * s for p, q, r, s in zip(a, b, c, d)
            )

    start = (-1.51, -0.10, 0.54)
    left = (-0.64, -1.89, 0.59)
    right = (0.64, -1.89, 0.59)
    end = (1.68, 0.04, 0.67)
    return [
        start,
        *arc(start, (-2.39, -0.76, 0.48), (-1.91, -1.96, 0.52), left, 14),
        *arc(left, (-0.21, -1.89, 0.59), (0.21, -1.89, 0.59), right, 8),
        *arc(right, (1.93, -1.90, 0.49), (2.29, -0.81, 0.56), end, 15),
    ]


def build(parent, cfg):
    base(parent, 3.08)
    server(parent, (1.42, 0.97, 0.35), cfg.get("units", 4), 1.05, -8)
    terminal(parent, (-1.46, 0.78, 0.35), 0.99, 22)
    router(parent, (0, -1.22, 0.35))
    for x in (-0.64, 0.64):
        cyl(parent, (x, -1.813, 0.59), 0.095, 0.148, brass(), 0.007, FRONT)
    path = route()
    link_signal(parent, path, 1, len(path), smooth=False)
    return dict(connect=[1, len(path)])
