"""La chuleta del navegador: una ventana con brazos y piernas consulta un archivo enorme antes de mandar cada carta.

Un escritorio azul tinta con tapete crema. A la izquierda, el navegador; a la derecha, colgado de un atril de latón, el
archivo: un pergamino con tres renglones (círculo, triángulo y cuadrado), cada uno con su flecha ocre, un hueco y una
última franja turquesa. Las cartas salen de una ranura y paran en una cuna. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  trae      1 tira del cordel (3) y el archivo cae enrollado de la estantería (7)                 reposo 10-11
           12 otro tirón lo sube al atril (15) y se despliega de golpe, de arriba abajo (18)      reposo 21-22
           23 llega la carta de la luna y la para con la mano (28); repasa los renglones con el
              dedo, se inclina y señala la franja turquesa, que se adelanta (32)                  reposo 33-34
  dueno    35 llega la carta estrella con una casita ocre colgada (42)                            reposo 43-44
           45 el dedo aparta la casita (49), que cae (51) y rueda hasta quedar tumbada (53)       reposo 53-54
           55 pone la estrella junto al círculo (58), el triángulo (61) y el cuadrado (64); tres
              negaciones y tres aspas coral (59, 62, 65)                                          reposo 66
  anade    67 la lupa pasa por el círculo (69), el triángulo (72) y el cuadrado (75), que crecen  reposo 76-77
           78 se rasca la cabeza (80-85) y mira la estrella, que bota en su cuna (84)             reposo 86-88
           89 la pluma baja (92) y escribe el cuarto renglón (92-95), que se ilumina (96); la
              carta salta con un disco menta (97)                                                 reposo 99-100
"""

from functools import lru_cache
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import (D, Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, link, lit, material, mint,
                   rims, ring)

CAMERA = (6.8, 1.5, -30, 17)
ACCIONES = dict(trae=[1, 34], dueno=[35, 66], anade=[67, 100])
# El tirón, el archivo en el aire y en lo alto, la carta en sus arcos, la casita rodando, la lupa arriba, la mano en la
# cabeza, la pluma en lo alto y el salto de alegría.
EXTREMOS = [3, 5, 7, 12, 15, 18, 26, 32, 40, 47, 50, 56, 58, 69, 81, 90, 91, 93, 97]
# El archivo se despliega en la 18, la carta estrella llega a la cuna en la 42 y el cuarto renglón se acaba en la 95.
LATE_ANCHORS = {"archivo": 18, "franja": 18, "trae": 15, "dueno": 42, "anade": 95}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "archivo": (0.7761, -0.4158, 2.36),  # el centro de los renglones (18-34 y siempre en las otras dos)
    "navegador": (-1.2757, 0.6027, 2.59),  # la barra de su ventana, de pie y quieto (siempre)
    "franja": (0.881, -0.5341, 1.15),  # la franja turquesa (18-34 y siempre en las otras dos)
    "trae": (1.0792, -0.5908, 3.12),  # la varilla de arriba, con el archivo ya colgado (desde la 15)
    "dueno": (-1.8882, 0.1895, 1.11),  # la estrella de la carta, en la cuna (42-55 y 67-100)
    "anade": (0.7994, -0.4754, 1.52),  # el cuarto renglón, recién escrito (95-100)
    "foco": (-0.3098, 0.0634, 1.8),  # entre el navegador y el archivo
}

FIN = ACCIONES["anade"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"
UNO = (1, 1, 1)

TINTA, TINTA_2, TINTA_3, CREMA, CREMA_2 = "#2f4f8f", "#253f74", "#4a6cb0", "#f3e8cf", "#dccba6"
PAPEL, PAPEL_2, PAPEL_3, MARFIL = "#f5e59c", "#e4cf7c", "#cdb35c", "#f1e7d0"
TURQUESA, TURQUESA_2, OCRE, OCRE_2, CIAN = "#1f9a94", "#16756f", "#c98f3a", "#9c6a22", "#16c3dc"
MADERA, MADERA_2, HOJA, HOJA_2, CAFE = "#b98552", "#8a5c36", "#4f9070", "#74b08c", "#5a3524"

T, TP = 0.72, 0.75  # tapa del escritorio; cara del tapete
# El archivo: cuelga de la varilla de arriba, que está en el origen de su grupo.
XF, YF, ZG = 0.78, 0.1, 3.12
ANCHO, LARGO, RR, CARA_Y = 1.66, 2.25, 0.17, -0.072
RENGLONES, FRANJA = (0.34, 0.76, 1.18, 1.6), 1.97  # bajo la varilla
FORMA_X = -0.56
BALDA_Z = T + 1.36
GANCHO, EN_BALDA, EN_TAPETE = (XF, YF, ZG), (XF, 0.98, BALDA_Z + RR), (XF, -0.5, TP + RR)
POLEA_1, POLEA_2 = (XF, 0.24, 3.38), (-0.5, 0.24, 3.38)
COLGADO = (-0.5, 0.2, 1.95)
# La carta, medida en su centro.
CW, CH = 0.9, 0.62
RANURA, FUERA, CUNA = (-0.72, -1.2, 0.36), (-0.72, -1.2, 1.3), (-1.95, -0.72, TP + 0.05 + CH / 2)
ESTRELLA_X, CASA_X = 0.22, -0.22
COMPARA_Y = -0.62
TINTERO, FLEXO, PLANTA = (2.03, -0.7, TP), (-2.02, 1.12, TP), (2.02, 1.1, BALDA_Z)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def rota(p, g):
    """Gira `p` como Blender: primero en x, después en y y por último en z (grados)."""
    x, y, z = p
    y, z = gira((y, z), g[0])
    z, x = gira((z, x), g[1])
    x, y = gira((x, y), g[2])
    return x, y, z


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def alza(p, x=0.0, y=0.0, z=0.0):
    return p[0] + x, p[1] + y, p[2] + z


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def ruta(*tramos):
    """Función de la pose a partir de tramos (pose, punto, pose, punto[, altura]). Con altura, el tramo es un arco."""
    listos = [(a, p, b, q, dict(valores_lanza(a, b, p, q, h[0])) if h else None) for a, p, b, q, *h in tramos]

    def valor(f):
        for a, p, b, q, arco in listos:
            if f <= b:
                return p if f <= a else arco[f] if arco else mezcla(p, q, suave((f - a) / (b - a)))
        return listos[-1][3]
    return valor


def temblor(*tramos):
    """Vaivén que se apaga: 1 como mucho, y cero fuera de los tramos [(primera, última)]."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                t = (f - a) / (b - a)
                return sin(3 * pi * t) * (1 - t)
        return 0.0
    return valor


def apunta(d):
    """Giro (radianes) que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def dobla(hombro, mano, largo, hacia):
    """(codo, mano) de un brazo de dos tramos iguales; si la mano queda lejos, se acerca hasta donde llega."""
    d = resta(mano, hombro)
    n = max(hypot(*d), 0.02)
    u = tuple(c / n for c in d)
    n = min(n, 2 * largo - 0.004)
    alto = (largo ** 2 - n * n / 4) ** 0.5
    e = sum(p * q for p, q in zip(hacia, u))
    w = tuple(p - e * q for p, q in zip(hacia, u))
    m = hypot(*w)
    return (tuple(a + b * n / 2 + c / m * alto for a, b, c in zip(hombro, u, w)),
            tuple(a + b * n for a, b in zip(hombro, u)))


# El archivo -----------------------------------------------------------------------------------------

SUELTO, CASI = alza(EN_BALDA, 0, -0.34, 0.1), alza(GANCHO, 0, -0.14, 0.02)
VARILLA = ruta((1, EN_BALDA, 2, EN_BALDA), (2, EN_BALDA, 4, SUELTO), (4, SUELTO, 7, EN_TAPETE, 0.18),
               (7, EN_TAPETE, 10, EN_TAPETE, 0.13), (10, EN_TAPETE, 12, EN_TAPETE), (12, EN_TAPETE, 14, CASI),
               (14, CASI, 15, GANCHO))
RUEDA = pista((2, 0.0), (7, 300.0), (10, 360.0), (12, 360.0), (15, 720.0))
SUELTA = pista((15, 0.0), (16, 0.3), (18, 1.035), (19, 0.975), (20, 1.01), (21, 1.0))  # parte desplegada
VUELO = temblor((17, 21))  # el archivo se mece en sus ganchos
GROSOR = pista((15, 1.0), (18, 0.42))


def en_archivo(x, baja, y=0.0):
    """Punto de la cara del archivo desplegado."""
    return XF + x, YF + CARA_Y + y, ZG - baja


def crece(k):
    """Tamaño de la forma del renglón `k`: crece cuando la estrella o la lupa se le acercan."""
    a, b = 57 + 3 * k, 68 + 3 * k
    return pista((a, 1.0), (a + 1, 1.35), (a + 3, 1.0), (b - 1, 1.0), (b + 1, 1.45), (b + 2, 1.45), (b + 4, 1.0),
                 (78, 1.0))


# La carta, la casita, la lupa y la pluma --------------------------------------------------------------

COMPARA = tuple((-0.02 - CW / 2, COMPARA_Y, ZG - baja + 0.195) for baja in RENGLONES[:3])
CARTA = ruta((23, RANURA, 25, FUERA), (25, FUERA, 28, CUNA, 0.4), (28, CUNA, 30, CUNA, 0.07), (30, CUNA, 34, CUNA),
             (35, RANURA, 38, FUERA), (38, FUERA, 42, CUNA, 0.45), (42, CUNA, 55, CUNA),
             (55, CUNA, 58, COMPARA[0], 0.2), (58, COMPARA[0], 59, COMPARA[0]), (59, COMPARA[0], 61, COMPARA[1]),
             (61, COMPARA[1], 62, COMPARA[1]), (62, COMPARA[1], 64, COMPARA[2]), (64, COMPARA[2], 66, COMPARA[2]),
             (67, CUNA, 81, CUNA), (81, CUNA, 84, CUNA, 0.24), (84, CUNA, 86, CUNA, 0.06), (86, CUNA, 95, CUNA),
             (95, CUNA, 99, CUNA, 0.5))
LADEO = pista((23, 0.0), (25, 0.0), (26, -12.0), (28, 0.0), (35, 0.0), (38, 0.0), (40, -12.0), (42, 0.0),
              (55, 0.0), (56, 12.0), (58, 0.0), (81, 0.0), (82, -9.0), (84, 0.0), (95, 0.0), (96, -9.0), (98, 9.0),
              (99, 0.0))


def en_carta(p, f):
    return suma(rota(p, (0, LADEO(f), 0)), CARTA(f))


CASA = ((-0.2, -0.2), (0.2, -0.2), (0.25, 0.05), (0.0, 0.27), (-0.25, 0.05))  # silueta (x, z) desde su centro
TUMBADA = 281.3  # apoyada en el alero y en la base del muro
CASA_Y = -0.145
VUELTAS = pista((48, 0.0), (49, 16.0), (51, 96.0), (53, TUMBADA))
BOTE, QUIETA = (-1.45, -0.87, 0.0), (-0.78, -0.87, 0.0)
CASA_RUTA = ruta((49, (-2.02, CUNA[1] + CASA_Y, 1.1), 51, BOTE, 0.1), (51, BOTE, 53, QUIETA))


def apoyo(grados):
    """Lo que baja la casita desde su centro con ese giro."""
    return max(x * sin(deg(grados)) - z * cos(deg(grados)) for x, z in CASA)


def casa(f):
    """(centro, giro): cuelga de la carta hasta el golpe y después cae y rueda sin separarse del tapete."""
    if f < 49:
        return en_carta((CASA_X, CASA_Y, -0.05), f), LADEO(f) * 0.4
    x, y, z = CASA_RUTA(f)
    suelo = TP + 0.004 + apoyo(VUELTAS(f))
    return (x, y, max(z, suelo) if f < 51 else suelo), VUELTAS(f)


LENTE_R, MANGO = 0.27, 0.62
SOBRE = tuple((XF + FORMA_X, -0.3, ZG - baja + 0.1) for baja in RENGLONES[:3])
BAJADA = (-0.34, -0.5, 1.7)
LENTE = pista((67, (-0.3, -0.5, 1.95)), (69, SOBRE[0]), (70, SOBRE[0]), (72, SOBRE[1]), (73, SOBRE[1]), (75, SOBRE[2]),
              (78, SOBRE[2]), (82, BAJADA))
LUPA_G = pista((67, -62.0), (69, -32.0), (75, -12.0), (78, -12.0), (82, -64.0))


def lente(f):
    return alza(LENTE(f), 0, 0, SALTO(f))


def en_mango(f):
    return suma(lente(f), rota((-MANGO, 0, 0), (0, LUPA_G(f), 0)))


def trazo(x, z=0.0):
    return en_archivo(x, RENGLONES[3] - z, -0.05)


PUNTA = alza(TINTERO, 0, 0, 0.14)
SALE, VUELVE = alza(PUNTA, -0.1, 0.04, 0.95), alza(PUNTA, 0, 0, 0.7)
PLUMA = ruta((89, PUNTA, 90, SALE), (90, SALE, 92, trazo(-0.68, 0.06), 0.25),
             (92, trazo(-0.68, 0.06), 93, trazo(-0.44, -0.08)), (93, trazo(-0.44, -0.08), 94, trazo(0.06)),
             (94, trazo(0.06), 95, trazo(0.66)), (95, trazo(0.66), 97, VUELVE, 0.3), (97, VUELVE, 98, PUNTA))
PLUMA_G = pista((89, (4.0, 11.0, 0.0)), (90, (14.0, -6.0, 0.0)), (92, (24.0, 24.0, 0.0)), (93, (24.0, 40.0, 0.0)),
                (94, (24.0, 26.0, 0.0)), (95, (24.0, 36.0, 0.0)), (97, (8.0, 0.0, 0.0)), (98, (4.0, 11.0, 0.0)))


# El navegador ---------------------------------------------------------------------------------------

VW, VH, VF = 1.64, 1.4, 0.28  # la ventana: ancho, alto y fondo; su origen está en el centro del canto de abajo
SITIO, PIERNA, BRAZO = (-1.44, 0.02, TP), 0.56, 0.58
HOMBRO, CADERA = (VW / 2 + 0.03, 0.0, 0.64), (0.4, 0.0, 0.03)

# Cuerpo: lo que se desplaza (x, y, z) y su giro: adelante, de lado (+ derecha) y rumbo (+ hacia el archivo).
CUERPO = pista(
    (1, (0, 0, 0, 0, 0, 12)), (3, (-0.08, -0.05, -0.12, 7, -8, 10)), (4, (-0.06, -0.04, -0.1, 5, -6, 10)),
    (7, (0.05, 0, 0.1, -5, 7, 16)), (10, (0.02, 0, 0.03, -2, 3, 14)), (12, (0.02, 0, 0.03, -2, 3, 14)),
    (15, (-0.1, -0.07, -0.15, 11, -10, 10)), (16, (-0.1, -0.07, -0.15, 10, -9, 10)),
    (19, (-0.05, 0.05, 0.05, -8, -4, 20)), (21, (0, 0, 0, 0, 0, 16)), (23, (0, 0, 0, 0, 0, 14)),
    (26, (-0.05, -0.04, 0.03, 4, -7, -6)), (28, (0, 0, 0.04, -7, 2, 18)), (29, (0, 0, 0.05, -7, 3, 20)),
    (32, (0.02, -0.08, -0.12, 17, 5, 20)), (33, (0.02, -0.07, -0.1, 15, 4, 20)), (34, (0.02, -0.07, -0.1, 15, 4, 20)),
    (35, (0, 0, 0, 0, 0, 12)), (38, (0.03, 0, 0.05, -4, 5, 4)), (42, (-0.06, -0.05, -0.07, 9, -7, -6)),
    (43, (-0.04, -0.04, -0.03, 6, -5, -4)), (45, (-0.04, -0.04, -0.03, 6, -5, -4)), (47, (-0.02, 0.04, 0.03, -3, 4, 2)),
    (49, (-0.04, -0.12, -0.1, 16, 3, 4)), (51, (-0.02, -0.06, -0.04, 9, 6, 10)), (53, (0, 0, 0, 4, 2, 8)),
    (55, (0, 0, 0, 4, 2, 8)), (56, (-0.05, 0, -0.05, 2, -6, 2)), (58, (0, 0, 0.05, -5, 3, 4)),
    (59, (0.03, -0.09, 0.03, 3, 3, 20)), (61, (0, 0, 0.01, 0, 2, 2)), (62, (0, 0, 0, 1, 2, 24)),
    (64, (0, -0.02, -0.05, 4, 2, 2)), (65, (0, -0.02, -0.05, 4, 1, 24)), (66, (0, -0.02, -0.05, 4, 1, 14)),
    (67, (0, 0, 0, 0, 0, 14)), (69, (0, 0, 0.06, -6, 4, 22)), (72, (0, 0, 0, 1, 4, 22)),
    (75, (0.01, -0.05, -0.09, 11, 6, 22)), (78, (0.01, -0.05, -0.09, 11, 6, 22)), (81, (0, 0.02, 0.02, -2, -9, -4)),
    (83, (0, 0.02, 0.02, -2, -5, -6)), (86, (0, 0, 0, 3, -8, -6)), (89, (0, 0, 0, 3, -8, -6)),
    (91, (-0.03, 0.02, 0.02, -6, -3, 14)), (94, (0, 0, 0, 2, 2, 20)), (96, (0, 0, -0.1, 6, 0, 8)),
    (98, (0, 0, 0.04, -4, 0, 2)), (99, (0, 0, 0, 0, -2, 2)),
)
SALTO = pista((5, 0.0), (7, 0.06), (9, 0.0), (17, 0.0), (18, 0.09), (20, 0.0), (95, 0.0), (97, 0.2), (99, 0.0))

LADO_I, LADO_D = (-1.0, -0.12, -0.28), (1.0, -0.12, -0.28)
TIRA_1, TIRA_2, ALTO_1, ALTO_2 = (-0.8, -0.62, 1.6), (-0.86, -0.66, 1.34), (-0.56, -0.28, 2.78), (-0.58, -0.3, 2.6)
CASI_COLGADO = alza(COLGADO, 0.0, -0.12, 0.1)
CABO = ruta((1, (-0.66, -0.42, 2.15), 3, TIRA_1), (3, TIRA_1, 4, alza(TIRA_1, 0, 0, 0.05)),
            (4, alza(TIRA_1, 0, 0, 0.05), 7, ALTO_1), (7, ALTO_1, 10, ALTO_2), (10, ALTO_2, 12, ALTO_2),
            (12, ALTO_2, 15, TIRA_2), (15, TIRA_2, 16, TIRA_2), (16, TIRA_2, 19, CASI_COLGADO),
            (19, CASI_COLGADO, 21, COLGADO))


def _dedo(baja):
    return lambda f: en_archivo(-ANCHO / 2 - 0.2, baja, -0.1)


def _sobre_carta(f):
    return en_carta((-0.26, 0.0, CH / 2 + 0.1), f)


def _pie_carta(f):
    return en_carta((-0.1, -0.1, -CH / 2 + 0.02), f)


def _toque(f):
    return en_carta((CASA_X - 0.34, CASA_Y - 0.02, 0.02), f)


def _en(x, y, z):
    return lambda f: alza(CUNA, x, y, z)


RASCA = (-0.7, -0.29, VH - 0.06)
RASCA_2 = alza(RASCA, 0.18)
# Las manos van a un punto del cuerpo («c») o de la escena («e», función de la pose).
MANOS = {
    -1: ((1, "c", LADO_I), (3, "c", (-1.15, -0.2, 0.1)), (7, "c", (-1.12, -0.2, 1.1)), (10, "c", LADO_I),
         (12, "c", LADO_I), (15, "c", (-1.15, -0.3, 0.2)), (19, "c", (-1.15, -0.2, 1.15)), (21, "c", LADO_I),
         (24, "c", LADO_I), (26, "e", _en(-0.3, -0.06, 0.62)), (28, "e", _sobre_carta), (34, "e", _sobre_carta),
         (35, "c", LADO_I), (38, "c", (-1.1, -0.35, 0.5)), (42, "e", _sobre_carta), (45, "e", _sobre_carta),
         (47, "e", _en(-0.64, -0.2, 0.32)), (48, "e", _toque), (50, "e", _en(0.27, -0.38, 0.22)),
         (53, "e", _sobre_carta), (55, "e", _sobre_carta), (57, "c", (-1.15, -0.35, 0.7)),
         (59, "c", LADO_I), (67, "c", LADO_I),
         (69, "c", (-0.98, -0.3, 0.1)), (78, "c", (-0.98, -0.3, 0.1)), (79, "c", (-1.15, -0.28, 0.95)),
         (80, "c", RASCA), (81, "c", RASCA_2),
         (82, "c", RASCA), (83, "c", RASCA_2), (84, "c", RASCA), (85, "c", RASCA_2), (86, "c", RASCA), (89, "c", RASCA),
         (90, "c", (-1.05, -0.2, 1.45)), (92, "c", (-1.05, -0.3, 0.4)), (95, "c", (-1.05, -0.3, 0.2)),
         (97, "c", (-1.25, -0.2, 1.35)),
         (99, "c", (-1.2, -0.2, 1.2)), (100, "c", (-1.2, -0.2, 1.2))),
    1: ((1, "e", CABO), (17, "e", CABO), (19, "c", (1.0, -0.35, 0.95)), (21, "c", LADO_D), (26, "c", LADO_D),
        (28, "e", _dedo(RENGLONES[0])), (29, "e", _dedo(RENGLONES[0])), (32, "e", _dedo(FRANJA)),
        (34, "e", _dedo(FRANJA)), (35, "c", LADO_D), (38, "c", (1.08, -0.2, 0.2)), (42, "c", LADO_D), (47, "c", LADO_D),
        (51, "c", (1.05, -0.3, 0.5)), (53, "c", LADO_D), (55, "c", LADO_D), (58, "e", _pie_carta),
        (66, "e", _pie_carta),
        (67, "e", en_mango), (100, "e", en_mango)),
}


@lru_cache(None)
def en_cuerpo(p, f):
    v = CUERPO(f)
    return suma(rota(p, v[3:]), suma(alza(SITIO, 0, 0, PIERNA + SALTO(f)), v[:3]))


def tramo_mano(lado, f):
    filas = MANOS[lado]
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            return a, b
    return (filas[-1],) * 2


def destino(lado, f):
    a, b = tramo_mano(lado, f)
    p, q = (en_cuerpo(c[2], f) if c[1] == "c" else c[2](f) for c in (a, b))
    return mezcla(p, q, suave((f - a[0]) / max(1, b[0] - a[0])))


CODO = {-1: pista((78, (0.3, -0.45)), (80, (-0.7, 0.1)), (89, (-0.7, 0.1)), (91, (0.3, -0.45))),  # hacia atrás y arriba
        1: lambda f: (0.3, -0.45)}


@lru_cache(None)
def brazo(lado, f):
    """(hombro, codo, mano) en la escena. El codo cae hacia fuera y un poco atrás; al rascarse, adelante."""
    h = en_cuerpo((lado * HOMBRO[0], *HOMBRO[1:]), f)
    return h, *dobla(h, destino(lado, f), BRAZO, (lado * 0.9, *CODO[lado](f)))


# Mirada: a la derecha y arriba.
MIRA = pista(
    (1, (0.05, 0.05)), (3, (0.07, 0.02)), (7, (0.07, -0.05)), (10, (0.07, -0.06)), (12, (0.07, -0.05)),
    (15, (0.07, 0.07)),
    (18, (0.07, -0.03)), (21, (0.07, 0.02)), (23, (0.03, -0.05)), (26, (-0.05, -0.06)), (28, (0.07, 0.07)),
    (29, (0.07, 0.07)), (32, (0.07, -0.07)), (34, (0.07, -0.07)), (35, (0.0, 0.0)), (38, (0.02, -0.07)),
    (42, (-0.06, -0.07)), (49, (-0.06, -0.07)), (51, (-0.02, -0.08)), (53, (0.05, -0.08)), (55, (0.05, -0.06)),
    (58, (0.07, 0.07)), (61, (0.07, 0.02)), (64, (0.07, -0.05)), (66, (0.07, -0.05)), (67, (0.06, 0.0)),
    (69, (0.07, 0.07)),
    (72, (0.07, 0.01)), (75, (0.07, -0.05)), (78, (0.07, -0.05)), (81, (-0.05, -0.07)), (89, (-0.05, -0.07)),
    (91, (0.07, 0.05)), (94, (0.07, -0.04)), (96, (0.0, 0.0)), (99, (-0.03, -0.03)))
PARPADEO = pista((9, 1.0), (10, 0.12), (11, 1.0), (58, 1.0), (59, 0.3), (60, 1.0), (61, 1.0), (62, 0.3), (63, 1.0),
                 (64, 1.0),
                 (65, 0.3), (66, 1.0), (79, 1.0), (80, 0.12), (81, 1.0))
CEJAS = pista((1, 0.0), (7, 0.09), (11, 0.0), (17, 0.0), (18, 0.1), (21, 0.0), (35, 0.0), (38, 0.07), (43, 0.0),
              (57, 0.0),
              (58, -0.1), (66, -0.1), (67, 0.0), (79, 0.0), (81, 0.08), (88, 0.08), (91, 0.1), (94, 0.0), (97, 0.09),
              (99, 0.04))


SENALA = pista((26, 0.0), (28, 1.0), (34, 1.0), (35, 0.0))  # la muñeca se dobla para señalar el archivo


def rumbo_mano(lado, f):
    _, codo, mano = brazo(lado, f)
    d = resta(mano, codo)
    return mezcla(d, (BRAZO, 0.0, -0.06), SENALA(f)) if lado > 0 else d


def contactos():
    """Avisos de las poses en que una mano no llega a lo que toca."""
    salida = []
    for lado in MANOS:
        for f in range(1, FIN + 1):
            a, b = tramo_mano(lado, f)
            falta = hypot(*resta(brazo(lado, f)[2], destino(lado, f)))
            if a[1] == b[1] == "e" and falta > 0.03:
                salida.append(f"pose {f}, lado {lado}: falta {falta:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        archivo=en_archivo(0.1, RENGLONES[1]),
        navegador=en_cuerpo((0, -VF / 2, VH - 0.12), 67),
        franja=en_archivo(0.25, FRANJA, -0.05),
        trae=en_archivo(0.45, 0.0),
        dueno=alza(CUNA, ESTRELLA_X, -0.06, 0.0),
        anade=en_archivo(0.15, RENGLONES[3], -0.04),
        foco=(-0.3, -0.1, 1.8),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ---------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: UNO if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def talla(ob, valor):
    graba(ob, "scale", lambda f: (valor(f),) * 3)


def enlaza(ob, desde, hasta, largo):
    """Lleva un tramo que cuelga hacia -z, de medida `largo`, de un punto a otro."""
    graba(ob, "location", desde)
    graba(ob, GIRO, lambda f: apunta(resta(hasta(f), desde(f))))
    graba(ob, "scale", lambda f: (1, 1, hypot(*resta(hasta(f), desde(f))) / largo))


# Piezas ---------------------------------------------------------------------------------------------

EJE_X = (0, pi / 2, 0)


def chapa(par, contorno, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.01):
    """Pieza plana de un solo contorno (x, alto) que mira al frente, con el canto redondeado."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def redondo(ancho, alto, r, n=6):
    """Contorno de un rectángulo de esquinas redondeadas."""
    salida = []
    for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(n + 1):
            a = (i + j / n) * pi / 2
            salida.append((sx * (ancho / 2 - r) + r * cos(a), sy * (alto / 2 - r) + r * sin(a)))
    return salida


def arco(r, a0, a1, n, x=0.0):
    return [(x + r * cos(a0 + (a1 - a0) * i / n), r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


DISCO = arco(0.145, 0, 2 * pi * 47 / 48, 47)
TRIANGULO = [(-0.16, -0.125), (0.16, -0.125), (0.0, 0.155)]
CUADRADO = redondo(0.27, 0.27, 0.015, 2)
ASTRO = [(r * sin(pi * i / 5), r * cos(pi * i / 5) - 0.01) for i, r in enumerate((0.18, 0.08) * 5)]
LUNA = arco(0.17, deg(50), deg(310), 30) + arco(0.1305, deg(274), deg(86), 20, 0.1)
FLECHA = [(-0.25, -0.045), (0.05, -0.045), (0.05, -0.12), (0.25, 0.0), (0.05, 0.12), (0.05, 0.045), (-0.25, 0.045)]


def hacer_escritorio(escena):
    """Escritorio azul tinta con cajones, tapete crema cosido, la ranura de las cartas y la cuna donde paran."""
    box(escena, (0, -0.04, 0.5), (4.7, 2.96, 0.32), TINTA_2, 0.05)
    box(escena, (0, -0.04, T - 0.045), (4.86, 3.12, 0.09), TINTA, 0.03)
    for x in (-1.52, 0.0, 1.52):
        box(escena, (x, -1.52, 0.515), (1.42, 0.04, 0.22), TINTA_3, 0.016)
        box(escena, (x, -1.56, 0.515), (0.34, 0.04, 0.045), brass(), 0.014)
    chapa(escena, redondo(4.7, 2.36, 0.12), 0.05, CREMA, (-0.05, 0.22, TP - 0.025), Z, "Tapete", 0.008)
    costura = [(x - 0.05, y + 0.22, TP + 0.001) for x, y in redondo(4.56, 2.22, 0.08)]
    line(escena, costura, 0.01, CREMA_2, "Costura", True)
    x, y = RANURA[:2]
    box(escena, (x, y - 0.03, T + 0.004), (1.12, 0.38, 0.018), brass(), 0.006)
    box(escena, (x, y - 0.03, T + 0.012), (1.02, 0.3, 0.014), ink, 0.004)
    g = group("Cuna", escena, (CUNA[0], CUNA[1], TP))
    box(g, (0, 0, 0.022), (1.04, 0.24, 0.044), CARA, 0.014)
    for s in (-1, 1):
        box(g, (0, s * 0.065, 0.065), (0.9, 0.03, 0.09), brass(), 0.01)


def hacer_estanteria(escena):
    """Estantería baja de madera con libros y papeles enrollados; arriba espera el archivo."""
    x0, x1, y, fondo = -0.02, 2.24, 1.1, 0.48
    alto, medio = BALDA_Z - TP, (x0 + x1) / 2
    for x in (x0 + 0.03, x1 - 0.03):
        box(escena, (x, y, TP + alto / 2 - 0.02), (0.06, fondo - 0.02, alto - 0.04), MADERA, 0.014)
    for z in (TP + 0.05, TP + 0.66, BALDA_Z - 0.035):
        box(escena, (medio, y, z), (x1 - x0 + (0.06 if z > 2 else -0.13), fondo, 0.07), MADERA, 0.014)
    box(escena, (medio, y + 0.22, TP + 0.66), (x1 - x0 - 0.13, 0.03, 1.1), MADERA_2, 0.006)
    box(escena, (medio, y - fondo / 2 - 0.006, BALDA_Z - 0.035), (x1 - x0, 0.02, 0.026), brass(), 0.006)
    for base_z, filas in ((TP + 0.087, ((0.16, 0.4, TINTA_3), (0.13, 0.46, CREMA), (0.17, 0.36, TINTA))),
                          (TP + 0.697, ((0.14, 0.42, CREMA_2), (0.16, 0.36, TINTA_3), (0.12, 0.44, TINTA)))):
        for desde in (0.1, 1.68):
            x = desde
            for ancho, h, color in filas:
                box(escena, (x + ancho / 2, y - 0.03, base_z + h / 2), (ancho - 0.008, 0.34, h), color, 0.014)
                box(escena, (x + ancho / 2, y - 0.2, base_z + h * 0.72), (ancho - 0.04, 0.014, 0.03), brass(), 0.004)
                x += ancho
        for i, (dx, dz) in enumerate(((0.0, 0.09), (0.19, 0.09), (0.095, 0.25))):  # papeles enrollados
            cyl(escena, (0.85 + dx, y - 0.02, base_z + dz), 0.09, 0.38, (MARFIL, NIEBLA, PAPEL)[i], 0.012, FRONT, n=28)
            cyl(escena, (0.85 + dx, y - 0.214, base_z + dz), 0.045, 0.012, CREMA_2, 0.003, FRONT, n=20)
    p = group("Planta", escena, PLANTA)
    cyl(p, (0, 0, 0.11), 0.11, 0.22, PORCELANA, 0.02, n=28, top=0.15)
    ring(p, (0, 0, 0.21), 0.146, 0.016, CELESTE)
    mata = group("Mata", p, (0, 0, 0.2))
    ramas = ((20, 6, 0.62), (100, 26, 0.5), (190, 24, 0.5), (280, 22, 0.44), (330, 16, 0.56))
    for i, (giro, incl, h) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, h * 0.45), 0.012, h * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, h), (0.035, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    viento = temblor((6, 11), (15, 21), (29, 33), (38, 43), (49, 53), (58, 65), (70, 76), (80, 86), (91, 99))
    graba(mata, GIRO, lambda f: (0, deg(13 * viento(f)), 0))


def hacer_atril(escena):
    """Dos postes de latón con ganchos, el travesaño y las dos poleas por las que corre el cordel."""
    for s in (-1, 1):
        x = XF + s * 1.06
        cyl(escena, (x, 0.34, TP + 0.025), 0.13, 0.05, CARA, 0.014, n=36)
        cyl(escena, (x, 0.34, (TP + 3.38) / 2 + 0.02), 0.034, 3.34 - TP, brass(), 0.008, n=24)
        ball(escena, (x, 0.34, 3.46), 0.06, brass(rims), n=20)
        box(escena, (x - s * 0.06, 0.34, ZG - 0.08), (0.14, 0.07, 0.07), CARA, 0.014)
        box(escena, (x - s * 0.13, 0.22, ZG - 0.085), (0.045, 0.31, 0.04), brass(), 0.01)
        ball(escena, (x - s * 0.13, 0.03, ZG - 0.055), 0.034, brass(), n=14)
    cyl(escena, (XF - 0.11, 0.34, 3.38), 0.03, 2.42, brass(), 0.008, EJE_X, n=20)
    for x, y, z in (POLEA_1, POLEA_2):
        box(escena, (x, 0.31, z), (0.07, 0.12, 0.07), CARA, 0.012)
        cyl(escena, (x, y, z), 0.075, 0.05, PORCELANA, 0.012, FRONT, n=32)
        cyl(escena, (x, y - 0.028, z), 0.03, 0.02, brass(), 0.006, FRONT, n=20)
    line(escena, [(POLEA_2[0], 0.24, 3.462), (POLEA_1[0], 0.24, 3.462)], 0.014, OCRE, "Cordel alto")
    for nombre, polea, cabo in (("Cordel del archivo", POLEA_1, VARILLA), ("Cordel de la mano", POLEA_2, CABO)):
        g = group(nombre, escena)
        cyl(g, (0, 0, -0.5), 0.016, 1.0, OCRE, 0.003, n=12)
        enlaza(g, lambda f, p=polea: alza(p, 0, 0, -0.05), cabo, 1.0)
    b = group("Borla", escena)
    ball(b, Z, 0.055, brass(), n=20)
    cyl(b, (0, 0, -0.12), 0.06, 0.2, OCRE, 0.012, n=20, top=0.025)
    vaiven = temblor((2, 10), (13, 21))
    graba(b, "location", CABO)
    graba(b, GIRO, lambda f: (0, deg(28 * vaiven(f)), 0))


def hacer_renglon(par, contorno):
    """Renglón grueso: forma, trazo y flecha ocre. Devuelve los tres grupos."""
    a = group("Forma", par, (FORMA_X, CARA_Y - 0.012, 0))
    chapa(a, contorno, 0.05, TINTA)
    b = group("Trazo", par, (-0.34, CARA_Y - 0.008, 0))
    box(b, (0.2, 0, 0), (0.4, 0.036, 0.1), TINTA_3, 0.012)
    c = group("Flecha", par, (0.42, CARA_Y - 0.01, 0))
    chapa(c, FLECHA, 0.046, OCRE)
    return a, b, c


def hacer_rollo(g):
    """La parte enrollada: baja mientras suelta papel y acaba en una varilla fina con pomos."""
    rollo = group("Rollo", g)
    vuelta = group("Vuelta", rollo)
    cyl(vuelta, Z, RR, ANCHO + 0.02, PAPEL, 0.016, EJE_X, n=56)
    box(vuelta, (0, -RR + 0.006, 0), (ANCHO - 0.1, 0.02, 0.035), PAPEL_3, 0.005)
    for s in (-1, 1):
        for r in (0.07, 0.12):
            ring(vuelta, (s * (ANCHO / 2 + 0.011), 0, 0), r, 0.006, PAPEL_3, rot=EJE_X)
        c = group("Cinta", rollo, (s * 0.46, 0, 0))  # solo mientras está enrollado
        cyl(c, Z, RR + 0.008, 0.07, TURQUESA, 0.006, EJE_X, n=56)
        visible(c, (1, 15))
        b = group("Pomo", g)
        ball(b, (s * 0.88, 0, 0), 0.05, brass(rims), n=18)
        graba(b, "location", lambda f: (0, 0, -LARGO * SUELTA(f)))
    graba(vuelta, GIRO, lambda f: (deg(RUEDA(f) + 900 * SUELTA(f)), 0, 0))
    graba(rollo, "location", lambda f: (0, 0, -LARGO * SUELTA(f)))
    graba(rollo, "scale", lambda f: (1, GROSOR(f), GROSOR(f)))


def hacer_archivo(escena):
    """El pergamino: varilla de latón, papel que se desenrolla, tres renglones, el cuarto y la franja turquesa."""
    g = group("Archivo", escena)
    graba(g, "location", VARILLA)
    graba(g, GIRO, lambda f: (deg(7 * VUELO(f)), 0, 0))
    cyl(g, Z, 0.045, 1.8, brass(), 0.01, EJE_X, n=28)
    hoja = group("Papel", g)
    box(hoja, (0, CARA_Y + 0.013, -LARGO / 2), (ANCHO, 0.026, LARGO), PAPEL, 0.006)
    for s in (-1, 1):
        ball(g, (s * 0.9, 0, 0), 0.062, brass(rims), n=20)
        box(hoja, (s * (ANCHO / 2 - 0.05), CARA_Y - 0.001, -LARGO / 2), (0.022, 0.012, LARGO - 0.02), PAPEL_3, 0.003)
    graba(hoja, "scale", lambda f: (1, 1, SUELTA(f)) if SUELTA(f) > 0 else (HIDE,) * 3)
    hacer_rollo(g)
    for k, contorno in enumerate((DISCO, TRIANGULO, CUADRADO)):
        ve = group("Renglón", g, (0, 0, -RENGLONES[k]))
        visible(ve, ((16, 17, 17)[k], FIN))
        talla(hacer_renglon(ve, contorno)[0], crece(k))
        box(ve, (0, CARA_Y - 0.002, -0.21), (1.42, 0.014, 0.014), PAPEL_2, 0.003)
        aspa = group("Aspa", ve, (0.42, CARA_Y - 0.075, 0))
        for lado in (-1, 1):
            box(aspa, (0, 0.006 * lado, 0), (0.4, 0.05, 0.085), lit(coral, 0.7), 0.018, (0, deg(45 * lado), 0))
        entra = 59 + 3 * k
        talla(aspa, pista((entra - 1, HIDE), (entra, 1.3), (entra + 1, 1.0), (66, 1.0), (67, HIDE)))
    anima_cuarto(g)
    ve = group("Franja a la vista", g, (0, CARA_Y, -FRANJA))
    visible(ve, (18, FIN))
    franja = group("Franja", ve)
    chapa(franja, redondo(1.44, 0.3, 0.05), 0.06, TURQUESA, (0, -0.014, 0))
    chapa(franja, redondo(0.34, 0.1, 0.045), 0.03, TURQUESA_2, (-0.38, -0.04, 0))
    chapa(franja, FLECHA, 0.036, MARFIL, (0.36, -0.045, 0))
    for s in (-1, 1):
        cyl(franja, (s * 0.655, -0.046, 0), 0.028, 0.018, brass(), 0.005, FRONT, n=18)
    sale = pista((30, 0.0), (32, 1.25), (33, 1.0), (34, 1.0), (35, 0.0))
    graba(franja, "location", lambda f: (0, -0.12 * sale(f), 0))
    talla(franja, lambda f: 1 + 0.12 * sale(f))


def anima_cuarto(g):
    """El cuarto renglón, que escribe la pluma, y la placa luminosa que se enciende detrás."""
    ve = group("Cuarto renglón", g, (0, 0, -RENGLONES[3]))
    a, b, c = hacer_renglon(ve, ASTRO)
    talla(a, pista((92, HIDE), (93, 1.25), (94, 1.0), (95, 1.0), (97, 1.3), (99, 1.0)))
    graba(b, "scale", lambda f: UNO if f > 93 else (HIDE,) * 3)
    talla(c, pista((94, HIDE), (95, 1.0), (96, 1.25), (98, 1.0)))
    p = group("Placa encendida", ve, (0, CARA_Y - 0.004, 0))
    chapa(p, redondo(1.5, 0.37, 0.07), 0.024, lit("#fff3b8", 0.9), nombre="Luz", canto=0.006)
    line(p, [(x, -0.012, y) for x, y in redondo(1.5, 0.37, 0.07)], 0.016, lit(mint, 0.8), "Filo menta", True)
    talla(p, pista((95, HIDE), (97, 1.06), (98, 1.0)))


def hacer_mano(par):
    """Guante con pulgar y dos posturas: mano abierta y dedo que señala. Apunta hacia -z."""
    g = group("Mano", par)
    cyl(g, (0, 0, 0.055), 0.078, 0.06, CIAN, 0.016, n=28)
    ball(g, (0, 0, -0.035), (0.1, 0.078, 0.105), PORCELANA, n=24)
    ball(g, (0.085, -0.03, -0.03), (0.042, 0.04, 0.062), PORCELANA, n=16)
    abierta, dedo = group("Abierta", g), group("Dedo", g)
    for i in range(3):
        ball(abierta, (-0.055 + 0.055 * i, -0.01, -0.13), (0.034, 0.036, 0.065 - 0.008 * (i != 1)), PORCELANA, n=14)
    cyl(dedo, (0.03, -0.01, -0.17), 0.034, 0.2, PORCELANA, 0.014, n=18)
    ball(dedo, (0.03, -0.01, -0.265), 0.036, PORCELANA, n=16)
    for i in range(2):
        ball(dedo, (-0.045 + 0.05 * i, -0.05, -0.1), (0.032, 0.042, 0.04), PORCELANA, n=14)
    return g, abierta, dedo


def hacer_cara(v):
    """Ojos con pupilas que miran, cejas y tres bocas que se relevan."""
    y = -VF / 2
    ojos = group("Ojos", v, (0, 0, 0.66))
    pupilas = group("Pupilas", ojos)
    for s in (-1, 1):
        x = s * 0.27
        ball(ojos, (x, y - 0.025, 0), (0.165, 0.035, 0.19), "#ffffff", n=36)
        borde = group("Borde del ojo", ojos, (x, y - 0.024, 0), Z, (0.97, 1, 1.11))
        ring(borde, Z, 0.172, 0.01, TINTA_3, rot=FRONT)
        ball(pupilas, (x, y - 0.052, 0), (0.088, 0.022, 0.105), ink, n=28)
        ball(pupilas, (x - 0.03, y - 0.072, 0.04), (0.026, 0.01, 0.03), "#ffffff", n=14)
        ceja = group("Ceja", v)
        box(ceja, Z, (0.24, 0.04, 0.042), TINTA_2, 0.016)
        graba(ceja, "location", lambda f, x=x: (x, y - 0.03, 0.9 + 0.55 * CEJAS(f)))
        graba(ceja, GIRO, lambda f, s=s: (0, deg(s * (4 + 90 * CEJAS(f))), 0))
    graba(pupilas, "location", lambda f: (MIRA(f)[0], 0, MIRA(f)[1]))
    graba(ojos, "scale", lambda f: (1, 1, PARPADEO(f)))
    sonrie, seria, sorpresa = (group(n, v, (0, y - 0.016, 0.34)) for n in ("Sonrisa", "Boca seria", "Boca redonda"))
    ring(sonrie, (0, 0, 0.1), 0.15, 0.02, TINTA_2, a0=1.17 * pi, a1=1.83 * pi, rot=FRONT)
    line(seria, [(-0.1, 0, 0.0), (0.1, 0, 0.0)], 0.02, TINTA_2)
    ball(sorpresa, Z, (0.065, 0.022, 0.08), TINTA_2, n=24)
    visible(sonrie, (1, 2), (20, 25), (29, 37), (51, 57), (67, 78), (96, FIN))
    visible(seria, (3, 5), (12, 15), (43, 50), (58, 66), (79, 89))
    visible(sorpresa, (6, 11), (16, 19), (26, 28), (38, 42), (90, 95))


def hacer_navegador(escena):
    """La ventana marfil con barra cian, tres bolitas, caja de dirección y cara."""
    v = group("Ventana", escena)
    box(v, (0, 0, VH / 2), (VW, VF, VH), MARFIL, 0.07)
    chapa(v, redondo(VW - 0.14, VH - 0.42, 0.07), 0.03, PORCELANA, (0, -VF / 2 - 0.004, 0.55))
    box(v, (0, 0, VH - 0.12), (VW + 0.03, VF + 0.03, 0.27), lit(CIAN, 0.25), 0.07)
    for i, color in enumerate((PORCELANA, CREMA, CARA)):
        ball(v, (-0.66 + i * 0.15, -VF / 2 - 0.02, VH - 0.12), (0.052, 0.03, 0.052), color, n=24)
    chapa(v, redondo(0.86, 0.13, 0.06), 0.03, PORCELANA, (0.26, -VF / 2 - 0.02, VH - 0.12))
    box(v, (0.1, -VF / 2 - 0.038, VH - 0.12), (0.34, 0.014, 0.03), TINTA_3, 0.006)
    for s in (-1, 1):
        box(v, (s * 0.34, -VF / 2 - 0.02, 0.145), (0.5, 0.024, 0.05), NIEBLA, 0.01)
        cyl(v, (s * (VW / 2 + 0.005), 0, HOMBRO[2]), 0.1, 0.05, brass(), 0.014, EJE_X, n=32)
        cyl(v, (s * CADERA[0], 0, -0.005), 0.09, 0.05, brass(), 0.012, n=28)
    graba(v, "location", lambda f: en_cuerpo(Z, f))
    graba(v, GIRO, lambda f: tuple(deg(c) for c in CUERPO(f)[3:]))
    hacer_cara(v)
    for s in (-1, 1):
        hacer_miembros(escena, s)


def hacer_miembros(escena, s):
    """Pierna, zapato y brazo de dos tramos con su guante, en el lado `s`."""
    x, y = SITIO[0] + s * CADERA[0], SITIO[1]
    p = group("Pierna", escena)
    cyl(p, (0, 0, -0.225), 0.055, 0.45, CARA, 0.014, n=20)
    enlaza(p, lambda f: en_cuerpo((s * CADERA[0], 0, 0), f), lambda f: (x, y, TP + 0.1 + SALTO(f)), 0.45)
    b = group("Zapato", escena)
    ball(b, (0, -0.06, 0.068), (0.125, 0.2, 0.085), TINTA, n=28)
    box(b, (0, -0.06, 0.02), (0.25, 0.39, 0.036), CARA, 0.016)
    ball(b, (0, 0, 0.11), (0.075, 0.075, 0.05), CIAN, n=20)
    graba(b, "location", lambda f: (x, y, TP + SALTO(f)))
    graba(b, GIRO, lambda f: (0, 0, deg(s * 12)))
    a, c = group("Brazo", escena), group("Antebrazo", escena)
    ball(a, Z, 0.08, CARA, n=24)
    cyl(a, (0, 0, -BRAZO / 2), 0.055, BRAZO, CARA, 0.01, n=20)
    ball(c, Z, 0.057, CARA, n=20)
    cyl(c, (0, 0, -BRAZO / 2 + 0.03), 0.053, BRAZO - 0.06, CARA, 0.01, n=20)
    m, abierta, dedo = hacer_mano(escena)
    for i, ob in enumerate((a, c, m)):
        graba(ob, "location", lambda f, i=i: brazo(s, f)[i])
    for i, ob in enumerate((a, c)):
        graba(ob, GIRO, lambda f, i=i: apunta(resta(brazo(s, f)[i + 1], brazo(s, f)[i])))
    graba(m, GIRO, lambda f: apunta(rumbo_mano(s, f)))
    senala, abre = (((46, 52),), ((1, 45), (53, FIN))) if s < 0 else (((27, 34),), ((1, 26), (35, FIN)))
    visible(dedo, *senala)
    visible(abierta, *abre)


def hacer_carta(escena):
    """Carta marfil de canto cian. La primera lleva una luna; las demás, una estrella. Luce el disco menta al final."""
    g = group("Carta", escena)
    box(g, (0, 0.012, 0), (CW, 0.03, CH), CIAN, 0.012)
    box(g, (0, -0.012, 0), (CW - 0.05, 0.034, CH - 0.05), MARFIL, 0.012)
    for i, largo in enumerate((0.34, 0.26, 0.3)):
        box(g, (-0.37 + largo / 2, -0.032, 0.13 - i * 0.12), (largo, 0.014, 0.034), CREMA_2, 0.005)
    for contorno, tramos in ((LUNA, (1, 34)), (ASTRO, (35, FIN))):
        d = group("Dibujo", g, (ESTRELLA_X, -0.034, 0))
        chapa(d, contorno, 0.036, TINTA)
        visible(d, tramos)
    for s in (-1, 1):
        cyl(g, (s * (CW / 2 - 0.05), -0.032, CH / 2 - 0.05), 0.018, 0.012, brass(), 0.004, FRONT, n=14)
    graba(g, "location", CARTA)
    graba(g, GIRO, lambda f: (0, deg(LADEO(f)), 0))
    d = group("Acierto", g, (-CW / 2 + 0.06, -0.07, CH / 2 + 0.02))
    cyl(d, Z, 0.26, 0.06, lit(mint, 0.8), 0.018, FRONT, n=56)
    ring(d, (0, -0.028, 0), 0.222, 0.012, PORCELANA, rot=FRONT)
    line(d, [(-0.11, -0.04, 0.0), (-0.03, -0.04, -0.09), (0.12, -0.04, 0.09)], 0.026, PORCELANA)
    talla(d, pista((95, HIDE), (97, 1.3), (98, 1.0)))


def hacer_casita(escena):
    """La casita ocre, con tejado, puerta, ventana y el cordón del que cuelga."""
    g = group("Casita", escena)
    visible(g, (35, 66))
    c = group("Casita que rueda", g)
    chapa(c, [(-0.2, -0.2), (0.2, -0.2), (0.2, 0.07), (0.0, 0.23), (-0.2, 0.07)], 0.16, OCRE, canto=0.012)
    for s in (-1, 1):
        box(c, (s * 0.122, 0, 0.156), (0.34, 0.185, 0.04), OCRE_2, 0.012, (0, deg(s * 41.5), 0))
    box(c, (-0.07, -0.084, -0.11), (0.11, 0.02, 0.17), OCRE_2, 0.008)
    box(c, (0.09, -0.084, -0.04), (0.1, 0.02, 0.1), CREMA, 0.008)
    ball(c, (-0.04, -0.097, -0.11), 0.012, brass(), n=12)
    graba(c, "location", lambda f: casa(f)[0])
    graba(c, GIRO, lambda f: (0, deg(casa(f)[1]), 0))
    lazo = group("Cordón", g)
    visible(lazo, (35, 48))
    hilo = group("Hilo", lazo)
    ring(hilo, (0, 0, 0.3), 0.045, 0.012, brass(), rot=FRONT)
    line(hilo, [(0, 0, 0.26), (0, 0, 0.18)], 0.01, OCRE_2)
    graba(hilo, "location", lambda f: casa(min(f, 48))[0])
    graba(hilo, GIRO, lambda f: (0, deg(casa(min(f, 48))[1]), 0))


def hacer_lupa(escena):
    """Lupa de latón sin cristal opaco, para que la forma se vea dentro."""
    ve = group("Lupa a la vista", escena)
    visible(ve, (67, FIN))
    g = group("Lupa", ve)
    ring(g, Z, LENTE_R, 0.032, brass(), rot=FRONT)
    ring(g, (0, -0.014, 0), LENTE_R - 0.036, 0.01, PORCELANA, rot=FRONT)
    ring(g, Z, LENTE_R - 0.075, 0.011, PORCELANA, a0=0.58 * pi, a1=0.92 * pi, rot=FRONT)
    cyl(g, (-LENTE_R - 0.06, 0, 0), 0.03, 0.1, brass(rims), 0.008, EJE_X, n=20)
    cyl(g, (-LENTE_R - 0.3, 0, 0), 0.045, 0.4, MADERA_2, 0.018, EJE_X, n=24)
    graba(g, "location", lente)
    graba(g, GIRO, lambda f: (0, deg(LUPA_G(f)), 0))


def hacer_pluma(escena):
    """Pluma gigante con el origen en la punta, y su tintero, que se aplasta cuando vuelve."""
    t = group("Tintero", escena, TINTERO)
    cyl(t, (0, 0, 0.012), 0.25, 0.024, brass(), 0.008, n=40)
    cyl(t, (0, 0, 0.14), 0.2, 0.24, CARA, 0.04, n=40, top=0.15)
    ring(t, (0, 0, 0.1), 0.196, 0.012, brass())
    cyl(t, (0, 0, 0.275), 0.13, 0.05, brass(), 0.014, n=32)
    cyl(t, (0, 0, 0.297), 0.1, 0.014, ink, 0.003, n=28)
    bote = pista((89, 0.0), (90, 0.12), (91, -0.06), (92, 0.0), (97, 0.0), (98, -0.14), (99, 0.0))
    graba(t, "scale", lambda f: (1 - bote(f) / 2, 1 - bote(f) / 2, 1 + bote(f)))
    g = group("Pluma", escena)
    cyl(g, (0, 0, 0.1), 0.004, 0.2, CARA, 0.001, n=16, top=0.038)
    cyl(g, (0, 0, 0.25), 0.042, 0.11, brass(), 0.012, n=20)
    cyl(g, (0, 0, 0.74), 0.02, 0.9, PORCELANA, 0.005, n=14)
    barbas = [(0.0, -0.44), (0.1, -0.3), (0.17, -0.04), (0.15, 0.2), (0.05, 0.42), (-0.04, 0.47), (-0.11, 0.3),
              (-0.15, 0.06), (-0.13, -0.18), (-0.07, -0.34)]
    chapa(g, barbas, 0.05, CELESTE, (0, 0, 0.82), nombre="Barbas", canto=0.014)
    for i in range(4):
        for s in (-1, 1):
            line(g, [(0, -0.026, 0.56 + i * 0.14), (s * 0.1, -0.026, 0.63 + i * 0.14)], 0.006, PORCELANA)
    graba(g, "location", PLUMA)
    graba(g, GIRO, lambda f: tuple(deg(c) for c in PLUMA_G(f)))


def hacer_flexo(escena):
    """Flexo de dos brazos, detrás del navegador: la pantalla sigue lo que pasa."""
    g = group("Flexo", escena, FLEXO)
    cyl(g, (0, 0, 0.04), 0.26, 0.08, PORCELANA, 0.03, n=48)
    ring(g, (0, 0, 0.082), 0.18, 0.012, brass())
    codo, cabeza = (-0.3, 0.0, 1.5), (0.3, -0.1, 2.48)
    for a, b, r in (((0, 0, 0.08), codo, 0.03), (codo, cabeza, 0.027)):
        line(g, [a, b], r, brass())
        ball(g, a, 0.066, brass(rims), n=20)
    c = group("Pantalla", g, cabeza)
    ball(c, Z, 0.07, brass(rims), n=20)
    cyl(c, (0.05, 0, 0), 0.1, 0.1, CARA, 0.02, EJE_X, n=32)
    cyl(c, (0.27, 0, 0), 0.1, 0.38, CELESTE, 0.016, EJE_X, n=48, top=0.29)
    ring(c, (0.455, 0, 0), 0.285, 0.016, brass(), rot=EJE_X)
    cyl(c, (0.457, 0, 0), 0.235, 0.02, lit("#fff1c4", 1.2), 0.006, EJE_X, n=36)
    # (rumbo, caída): al archivo, al tapete y a la cuna de las cartas.
    alto, bajo, medio, carta = (-20.0, 14.0), (-34.0, 42.0), (-24.0, 32.0), (-84.0, 42.0)
    mira = pista(
        (1, alto), (4, alto), (8, bajo), (12, bajo), (15, (-18.0, 2.0)), (18, medio), (20, alto), (23, alto),
        (28, carta), (29, carta), (33, medio), (34, medio), (35, alto), (41, carta), (48, carta),
        (53, (-60.0, 50.0)), (55, (-60.0, 50.0)), (59, alto), (64, medio), (66, medio), (67, alto),
        (70, (-20.0, 6.0)), (75, medio), (78, medio), (83, carta), (89, carta), (93, medio), (95, medio), (98, carta))
    graba(c, GIRO, lambda f: (0, deg(mira(f)[1]), deg(mira(f)[0])))
    vibra = temblor((7, 11), (17, 21), (95, 99))
    graba(g, GIRO, lambda f: (0, deg(2.5 * vibra(f)), 0))


def hacer_taza(escena):
    """Taza de café con plato y cucharilla: salta con los golpes."""
    t = group("Taza", escena, (1.28, -1.23, T))
    cyl(t, (0, 0, 0.014), 0.21, 0.028, CREMA, 0.01, n=40, top=0.235)
    line(t, [(-0.19, -0.1, 0.034), (0.02, -0.18, 0.034)], 0.012, brass(rims))
    c = group("Taza que salta", t)
    cyl(c, (0, 0, 0.12), 0.1, 0.22, PORCELANA, 0.024, n=36, top=0.13)
    cyl(c, (0, 0, 0.226), 0.108, 0.014, CAFE, 0.004, n=32)
    ring(c, (0.15, 0, 0.12), 0.06, 0.02, PORCELANA, rot=FRONT)
    ring(c, (0, 0, 0.07), 0.112, 0.01, CIAN)
    bota = pista((7, 0.0), (8, 0.11), (10, 0.0), (18, 0.0), (19, 0.07), (21, 0.0), (51, 0.0), (52, 0.06), (53, 0.0))
    graba(c, "location", lambda f: (0, 0, 0.022 + bota(f)))
    graba(c, GIRO, lambda f: (0, deg(70 * bota(f)), 0))


# Montaje --------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    for hacer in (hacer_escritorio, hacer_estanteria, hacer_flexo, hacer_atril, hacer_archivo, hacer_navegador,
                  hacer_carta, hacer_casita, hacer_lupa, hacer_pluma, hacer_taza):
        hacer(escena)
    return dict(ACCIONES)
