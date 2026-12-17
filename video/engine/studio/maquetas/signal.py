"""Señal luminosa sobre el recorrido de una conexión."""

from props import Z, amber, ball, co, group, ice, ink, line, lit, move, ring


def link_signal(parent, points, start, end, color=co, *, smooth=True):
    line(parent, points, 0.047, ink, soft=smooth)
    line(parent, [(x, y, z + 0.04) for x, y, z in points], 0.021, lit(color), soft=smooth)
    pulse = group("Señal", parent)
    ball(pulse, Z, 0.112, lit(amber, 2.4))
    ring(pulse, Z, 0.145, 0.016, ice)
    move(
        pulse,
        *((round(start + (end - start) * i / (len(points) - 1)), point) for i, point in enumerate(points)),
    )
    return pulse
