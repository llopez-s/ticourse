"""Puntos clave de las piezas de red, en geometría pura: sin Blender, para poder probarlos.

Cada función recibe la colocación de una pieza (posición, giro en grados y escala) y devuelve
sus puntos con nombre en coordenadas de la maqueta. `maquetas.piezas` construye las mallas con
las mismas medidas.
"""

from math import cos, sin, radians

Z = (0, 0, 0)


def punto(pos, turn, scale, off):
    a = radians(turn)
    x, y, z = off
    return (
        round(pos[0] + scale * (x * cos(a) - y * sin(a)), 4),
        round(pos[1] + scale * (x * sin(a) + y * cos(a)), 4),
        round(pos[2] + scale * z, 4),
    )


def _puntos(pos, turn, scale, **offs):
    return {name: punto(pos, turn, scale, off) for name, off in offs.items()}


def alto_distribucion(nucleo=False):
    return 1.05 if nucleo else 0.78


def alto_bastidor(unidades=4):
    return 0.42 + 0.3 * unidades


def alto_edificio(plantas=3):
    return 0.55 * plantas + 0.2


def acceso(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 0.4), frente=(0, -0.4, 0.17), luz=(0.55, -0.4, 0.16))


def distribucion(pos=Z, turn=0, scale=1, nucleo=False):
    h = alto_distribucion(nucleo)
    return _puntos(pos, turn, scale, arriba=(0, 0, h + 0.15), frente=(0, -0.47, h / 2))


def encaminador(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 0.6), frente=(0, -0.68, 0.3))


def bastidor(pos=Z, turn=0, scale=1, unidades=4):
    h = alto_bastidor(unidades)
    return _puntos(pos, turn, scale, arriba=(0, 0, h + 0.2), frente=(0, -0.45, h / 2))


def persona(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, cabeza=(0, 0, 1.36))


# Where the person stands beside the desk, in the desk's own coordinates.
PUESTO_PERSONA = ((0.78, -0.25, 0), -25, 0.95)


def puesto(pos=Z, turn=0, scale=1):
    (px, py, pz), pturn, pscale = PUESTO_PERSONA
    return _puntos(pos, turn, scale, pantalla=(0, 0.27, 1.13), persona=(px, py, pz + 1.36 * pscale))


def edificio(pos=Z, turn=0, scale=1, plantas=3):
    alto = alto_edificio(plantas)
    return _puntos(pos, turn, scale, arriba=(0, 0, alto + 0.3), bandera=(0.78, 0.3, alto + 0.86), puerta=(0, -0.55, 0.22))


def oficina(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 1.2), puerta=(-0.22, -0.43, 0.3))


def candado(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 1.15), cuerpo=(0, -0.18, 0.7), bocallave=(0, -0.2, 0.42))


def cortafuegos(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 1.05), escudo=(0, -0.3, 0.6))


def nube(pos=Z, turn=0, scale=1):
    return _puntos(pos, turn, scale, arriba=(0, 0, 0.9))
