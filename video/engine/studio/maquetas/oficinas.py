"""Dos equipos de red, o un equipo y una persona: entre oficinas el túnel se monta solo; con alguien en casa, no.

Dos cajas violeta con patas, brazos, antenas y ojos de piloto, cada una delante de su edificio azul acero, en un suelo
de arena. En `persona` y `conversa`, la mitad derecha cambia: la casa de tejado de barro y quien teletrabaja, con jersey
verde. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  dos        1 los dos equipos, dormidos y encogidos, se yerguen y abren los ojos                  reposo 10-11
            12 estiran los brazos, se dan la mano (18) y la sacuden                                reposo 22-23
            23 el arco cian crece desde los dos y se cierra (30); se encienden dos filas de luces   reposo 31-32
  persona   33 el equipo da un paso y tiende la mano; la persona se vuelve                         reposo 41-42
            42 ella salta y saluda con el brazo; él retira la mano y ladea la cabeza               reposo 50-51
            51 él saca una lupa enorme y la mira de arriba (56) abajo (59) y otra vez a la cara    reposo 62-64
  conversa  65 carta del equipo a la persona (72), que asiente; la escalera pasa de 4 a 6 peldaños reposo 75
            76 carta de la persona al equipo (83), que asiente; la escalera pasa de 6 a 8          reposo 86
            87 dos cartas a la vez se cruzan (92) junto a la escalera; asienten los dos            reposo 96-98
  callan    99 cada equipo saca de detrás media pieza de latón                                     reposo 108-109
           110 las separan para coger impulso y las encajan de golpe (115)                         reposo 118-119
           120 la silla vacía se aparta sola y la carta que tenía encima cae al suelo (125)        reposo 126-128
"""

from functools import lru_cache
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, key, lit, mint, ring

CAMERA = (7.4, 1.5, 12, 22)
ACCIONES = dict(dos=[1, 32], persona=[33, 64], conversa=[65, 98], callan=[99, 128])
# Estirados de más, la mano arriba, el arco cerrado, el salto, la lupa arriba y abajo, las cartas en lo alto, las piezas
# al salir y al chocar, y la silla pasada de largo.
EXTREMOS = [7, 19, 30, 45, 56, 59, 70, 81, 92, 104, 112, 116, 124]
LATE_ANCHORS = {"casa": 33, "teletrabajo": 33, "escalera": 65, "dos": 30, "persona": 62, "conversa": 86, "callan": 116}

ANCHORS = {
    "equipo1": (-1.1324, -1.4062, 1.32),  # la cara del equipo de la izquierda (siempre)
    "equipo2": (1.6064, -0.824, 1.32),  # la cara del de la derecha (1-32 y 99-128)
    "casa": (1.5992, 0.7489, 1.95),  # el tejado de la casa (33-98)
    "teletrabajo": (1.5032, -0.7233, 0.96),  # el pecho de quien teletrabaja (33-98)
    "escalera": (0.2149, -0.4339, 1.135),  # el tercer peldaño (65-98)
    "dos": (0.1375, -0.647, 3.3509),  # lo alto del arco cian (30-32)
    "persona": (1.1968, -1.0133, 1.55),  # el borde de la lupa, parada ante la cara (62-64)
    "conversa": (0.1499, -0.1282, 2.485),  # la tapa de la escalera, con ocho peldaños (85-98)
    "callan": (0.2828, -1.3303, 2.04),  # el encaje de las dos medias piezas (115-128)
    "foco": (-0.1614, -0.4432, 1.5),  # entre los dos
}

S = 0.36
G = S + 0.005  # donde se apoyan las piezas: las losas sobresalen 4 mm del suelo
SUELO_CODO = S + 0.14
FIN = ACCIONES["callan"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"
PAREJA = ((1, 32), (99, 128))  # cuando hay dos equipos y dos oficinas
EN_CASA = ((33, 98),)

ARENA, ARENA_2, LOSA = "#d8bd8c", "#bb9c66", "#e4d2a8"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#443786"
ACERO, ACERO_2, ACERO_3 = "#5d7fa3", "#46658a", "#86a4c2"
MARFIL, BARRO, BARRO_2, MADERA, MADERA_2 = "#f1e7d0", "#b9603f", "#9a4d32", "#c99b66", "#94683f"
NOCHE, SOMBRA, VERDE, HOJA, HOJA_2 = "#1d3350", "#1c1f26", "#3f8f6c", "#4f9a6d", "#76b985"
PELO, PIEL, LUZ, PETROLEO, AMBAR = "#2b2330", "#be7556", "#ffd98a", "#1f5c6b", "#f0a73c"
LATON_2, VERDE_2 = "#b5792f", "#357a5c"

K = 1.17  # talla de los equipos
EQ = (-1.5, -0.72)
PATA = 0.34
HOMBRO_E, BRAZO_E = (0.6, -0.04, 0.36), 0.52
KP = 0.8  # talla de la persona
SITIO = (1.32, -0.84)
HOMBRO_P, BRAZO_P = (0.235, -0.02, 0.85), 0.28 * KP
EDIFICIO, CASA = (-1.74, 0.98), (1.72, 0.9)
APRETON = (0.0, -0.9, 1.2)
ARCO_Z, ARCO_ALTO, SEGMENTOS = G + (PATA + 0.93) * K, 1.5, 12
ESCALERA, PASO, CAE_ATRAS = (0.12, -0.5), 0.25, 0.17


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def rota(p, g):
    """Gira `p` como un objeto de Blender con giro (x, y, z) en grados."""
    x, y, z = p
    y, z = gira((y, z), g[0])
    z, x = gira((z, x), g[1])
    x, y = gira((x, y), g[2])
    return x, y, z


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def apunta(d):
    """Giro (radianes) que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def eje(d):
    """Giro que lleva el eje z a la dirección `d`."""
    return apunta(tuple(-c for c in d))


def dobla(hombro, mano, largo, hacia):
    """(codo, mano) de un brazo de dos tramos iguales; si la mano queda lejos, se acerca hasta donde llega."""
    d = resta(mano, hombro)
    n = max(hypot(*d), 0.02)
    u = tuple(c / n for c in d)
    n = min(n, 2 * largo - 0.004)
    h = (largo ** 2 - n * n / 4) ** 0.5
    e = sum(p * q for p, q in zip(hacia, u))
    w = tuple(p - e * q for p, q in zip(hacia, u))
    m = hypot(*w)
    codo = tuple(a + b * n / 2 + c / m * h for a, b, c in zip(hombro, u, w))
    return codo, tuple(a + b * n for a, b in zip(hombro, u))


class Figura:
    """Un cuerpo con dos brazos. `sitio`, `giro` y `forma` dan su postura; las manos van a un punto del cuerpo («c») o
    de la escena («e»), y pasan de uno a otro sin saltos."""

    def __init__(self, talla, hombro, largo, manos, sitio, giro, forma):
        self.talla, self.hombro, self.largo, self.manos = talla, hombro, largo, manos
        self.sitio, self.giro, self.forma = map(lru_cache(None), (sitio, giro, forma))
        self.brazo = lru_cache(None)(self._brazo)

    def escala(self, f):
        k = self.forma(f)
        return self.talla * (1.5 - 0.5 * k), self.talla * (1.5 - 0.5 * k), self.talla * k

    def punto(self, p, f):
        return suma(rota(tuple(a * b for a, b in zip(p, self.escala(f))), self.giro(f)), self.sitio(f))

    def _mano(self, lado, f):
        def en(clave):
            return self.punto(clave[2], f) if clave[1] == "c" else clave[2]
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return mezcla(en(a), en(b), suave((f - a[0]) / (b[0] - a[0])))
        return en(filas[0] if f < filas[0][0] else filas[-1])

    def _brazo(self, lado, f):
        """(hombro, codo, mano) en la escena. El codo cae hacia abajo y hacia fuera, y no toca el suelo."""
        h = self.punto((lado * self.hombro[0], *self.hombro[1:]), f)
        m = self._mano(lado, f)

        def con(sube):
            return dobla(h, m, self.largo, rota((lado * 0.8, 0.25, sube - 0.6), (0, 0, self.giro(f)[2])))
        bajo, alto = 0.0, 2.0
        if con(bajo)[0][2] >= SUELO_CODO:
            return (h, *con(bajo))
        for _ in range(12):
            medio = (bajo + alto) / 2
            bajo, alto = (bajo, medio) if con(medio)[0][2] >= SUELO_CODO else (medio, alto)
        return (h, *con(alto))

    def mano(self, lado, f):
        return self.brazo(lado, f)[2]


# Los equipos. El guion es el del izquierdo; el derecho es su reflejo. Mano 1, la de dentro; mano -1, la de fuera.
CUELGA_D, CUELGA_F = (0.72, -0.2, -0.08), (-0.74, -0.16, -0.08)
RECOGE_D, RECOGE_F = (0.4, -0.46, 0.2), (-0.4, -0.46, 0.2)
JARRAS = (-0.62, -0.3, 0.12)
DETRAS = (0.4, 0.46, 0.5)
MANO_CARTA = (0.72, -0.5, 0.36)

LUPA_LARGO, LUPA_R = 0.98, 0.37
LENTE = pista((53, (-0.2, -0.3, 1.5)), (56, (1.24, -1.24, 1.5)), (57, (1.26, -1.24, 1.42)), (59, (1.22, -1.24, 0.79)),
              (60, (1.22, -1.24, 0.84)), (62, (1.26, -1.24, 1.3)))
LUPA_G = pista((53, 80.0), (56, 24.0), (57, 20.0), (59, -14.0), (60, -12.0), (62, 14.0))


def agarre_lupa(f):
    """La mano, en el extremo del mango: la lente está a `LUPA_LARGO` en la dirección del mango."""
    x, y, z = LENTE(f)
    a = deg(LUPA_G(f))
    return x - LUPA_LARGO * cos(a), y + 0.07, z - LUPA_LARGO * sin(a)


# Las medias piezas: centro de la izquierda; la derecha es su reflejo.
PIEZA_W, PIEZA_H, PIEZA_Y, PIEZA_Z = 0.72, 0.8, -1.3, 2.04
FUERA, LEJOS = (-0.68, PIEZA_Y, PIEZA_Z), (-1.08, PIEZA_Y, PIEZA_Z + 0.06)
JUNTA = (-PIEZA_W / 2 - 0.004, PIEZA_Y, PIEZA_Z)
MEDIA = pista((99, (-1.35, -0.1, 1.15)), (101, (-1.35, -0.1, 1.15)), (103, (-1.2, -0.2, 2.5)),
              (104, (-1.02, -0.62, 2.76)), (105, (-0.62, PIEZA_Y, PIEZA_Z + 0.25)),
              (107, (-0.7, PIEZA_Y, PIEZA_Z - 0.04)), (108, FUERA), (110, FUERA), (112, LEJOS), (115, JUNTA),
              (116, suma(JUNTA, (0, 0, 0.16))), (118, JUNTA))
MEDIA_K = pista((100, HIDE), (101, 0.3), (103, 0.8), (105, 1.06), (107, 1.0))
MEDIA_G = pista((101, 40.0), (105, -10.0), (107, 3.0), (108, 0.0), (110, 0.0), (112, 13.0), (115, 0.0))


def agarre_media(f):
    """La mano sujeta la pieza por debajo, con los dedos por delante."""
    return suma(MEDIA(f), rota((0.05, -0.112, -(PIEZA_H / 2 + 0.04) * MEDIA_K(f)), (0, MEDIA_G(f), 0)))


def manos_equipo():
    x, y, z = APRETON
    a = (x - 0.03, y - 0.058, z)
    dentro = [(1, "c", RECOGE_D), (4, "c", RECOGE_D), (8, "c", (0.86, -0.3, 0.12)), (10, "c", CUELGA_D),
              (12, "c", CUELGA_D), (14, "c", (0.7, -0.4, 0.3)), (18, "e", a), (19, "e", suma(a, (0, 0, 0.24))),
              (20, "e", suma(a, (0, 0, -0.15))), (21, "e", suma(a, (0, 0, 0.07))), (22, "e", a), (32, "e", a)]
    dentro += [(33, "c", CUELGA_D), (35, "c", (0.66, -0.3, 0.1)), (39, "e", (0.42, -1.12, 1.3)),
               (41, "e", (0.32, -1.12, 1.2)), (42, "e", (0.32, -1.12, 1.2)), (46, "c", CUELGA_D), (51, "c", CUELGA_D),
               (53, "c", DETRAS)]
    dentro += [(f, "e", agarre_lupa(f)) for f in range(54, 65)]
    lleva_, baja, tira, coge = MANO_CARTA, (0.7, -0.42, 0.2), (0.98, -0.34, 0.86), (0.96, -0.36, 0.74)
    dentro += [(65, "c", lleva_), (66, "c", baja), (68, "c", tira), (71, "c", lleva_), (81, "c", lleva_),
               (83, "c", coge), (85, "c", lleva_), (87, "c", lleva_), (88, "c", baja), (90, "c", tira),
               (92, "c", lleva_), (94, "c", coge), (96, "c", lleva_), (98, "c", lleva_)]
    dentro += [(99, "c", DETRAS), (100, "c", DETRAS)] + [(f, "e", agarre_media(f)) for f in range(101, 129)]
    pensativa = (-0.5, -0.46, 0.38)
    fuera = [(1, "c", RECOGE_F), (4, "c", RECOGE_F), (8, "c", (-0.9, -0.3, 0.14)), (10, "c", CUELGA_F),
             (23, "c", CUELGA_F), (27, "c", (-0.86, -0.3, 0.98)), (29, "c", (-0.84, -0.3, 0.88)),
             (32, "c", (-0.84, -0.3, 0.88)), (33, "c", CUELGA_F), (42, "c", CUELGA_F), (46, "c", pensativa),
             (51, "c", pensativa), (55, "c", JARRAS), (98, "c", JARRAS), (99, "c", CUELGA_F), (110, "c", CUELGA_F),
             (113, "c", (-0.92, -0.2, 0.5)), (117, "c", JARRAS), (128, "c", JARRAS)]
    return {1: dentro, -1: fuera}


ALTO = ((1, 0.05), (3, 0.03), (7, 0.44), (9, 0.32), (10, PATA), (12, PATA), (14, 0.27), (17, 0.38), (18, 0.33),
        (19, 0.39), (20, 0.28), (22, PATA), (33, PATA), (35, 0.24), (37, 0.42), (39, 0.3), (41, PATA), (51, PATA),
        (53, 0.24), (56, 0.42), (57, 0.4), (59, 0.16), (60, 0.18), (62, PATA), (65, PATA), (66, 0.26), (68, 0.42),
        (70, PATA), (83, PATA), (84, 0.24), (86, PATA), (87, PATA), (88, 0.26), (90, 0.42), (92, PATA), (94, PATA),
        (95, 0.24), (96, PATA), (99, PATA), (101, 0.2), (104, 0.44), (106, 0.31), (108, PATA), (110, PATA), (112, 0.26),
        (115, 0.4), (116, 0.24), (118, PATA))
# El de la derecha se levanta un poco después.
ALTO_2 = tuple((f + 2 if 3 <= f <= 7 else f + 1 if f in (9, 10) else f, v) for f, v in ALTO)
FORMA = ((1, 0.95), (3, 0.9), (7, 1.08), (9, 0.97), (11, 1.0), (28, 1.0), (29, 0.95), (31, 1.0), (83, 1.0), (84, 0.94),
         (86, 1.0), (94, 1.0), (95, 0.94), (96, 1.0), (115, 1.0), (116, 0.9), (117, 1.05), (118, 1.0))
# Cabeceo (adelante +), ladeo (hacia dentro +) y giro (hacia dentro +).
PORTE = ((1, (9, 0, 16)), (3, (13, 0, 16)), (7, (-7, 0, 16)), (10, (0, 0, 16)), (12, (0, 0, 16)), (14, (-3, -9, 14)),
         (18, (3, 8, 18)), (20, (5, 5, 18)), (22, (0, 4, 18)), (32, (0, 4, 18)), (33, (0, 0, 16)), (35, (-4, -8, 14)),
         (39, (6, 8, 26)), (41, (3, 5, 24)), (42, (3, 5, 24)), (44, (2, 6, 24)), (48, (0, -18, 24)),
         (50, (0, -15, 24)), (51, (0, -15, 24)), (53, (4, 0, 10)), (56, (-6, 6, 28)), (59, (12, 8, 28)),
         (60, (11, 8, 28)), (62, (2, 7, 28)), (64, (2, 7, 28)), (65, (0, 0, 22)), (66, (-2, -10, 18)),
         (68, (4, 9, 26)), (71, (0, 0, 22)), (83, (-3, -5, 22)), (84, (15, 0, 22)), (86, (0, 0, 22)),
         (87, (0, 0, 22)), (88, (-2, -10, 18)), (90, (4, 9, 26)), (92, (0, 0, 22)), (94, (-3, -5, 22)),
         (95, (15, 0, 22)), (96, (0, 0, 22)), (98, (0, 0, 22)), (99, (0, 0, 14)), (101, (7, 0, 20)),
         (104, (-8, 0, 12)), (107, (0, 0, 16)), (110, (0, 0, 16)), (112, (-3, -11, 12)), (115, (3, 9, 18)),
         (116, (0, -5, 16)), (118, (0, 0, 16)), (121, (0, 0, 16)), (125, (13, 0, 24)), (126, (11, 0, 23)))
PASEO = pista((33, 0.0), (35, 0.0), (39, 0.5), (64, 0.5), (65, 0.0))
BRINCO = pista((35, 0.0), (37, 0.12), (39, 0.0), (103, 0.0), (104, 0.06), (105, 0.0), (115, 0.0), (116, 0.09),
               (117, 0.0))


def crea_equipo(lado):
    """`lado` -1 es el izquierdo; el 1, su reflejo."""
    alto, porte, forma = pista(*(ALTO if lado < 0 else ALTO_2)), pista(*PORTE), pista(*FORMA)
    # En el apretón, las dos palmas quedan una delante de la otra.
    manos = {-lado * m: [(f, t, (-lado * p[0], p[1] + (0.116 if lado > 0 and t == "e" and f < 33 else 0), p[2]))
                         for f, t, p in filas] for m, filas in manos_equipo().items()}

    def sitio(f):
        return -lado * (EQ[0] + PASEO(f)), EQ[1], G + BRINCO(f) + alto(f) * K

    def giro(f):
        x, y, z = porte(f)
        return x, -lado * y, -lado * z
    return Figura(K, HOMBRO_E, BRAZO_E * K, manos, sitio, giro, forma)


E1, E2 = crea_equipo(-1), crea_equipo(1)

# Quien teletrabaja. Mano 1, la del lado de la cámara: lanza; mano -1: recibe.
BAJA = {s: (s * 0.31, -0.06, 0.45) for s in (-1, 1)}
CADERA = {s: (s * 0.34, -0.16, 0.56) for s in (-1, 1)}
CARTA_P, CARTA_P2 = (0.2, -0.38, 0.54), (-0.3, -0.36, 0.58)
ATRAS = pista((33, 0.12), (37, 0.12), (40, 0.0), (54, 0.0), (57, 0.14), (62, 0.06), (64, 0.06), (65, 0.0))
SALTO = pista((37, 0.0), (38, 0.05), (40, 0.0), (43, 0.0), (45, 0.17), (47, 0.0), (48, 0.06), (49, 0.0), (77, 0.0),
              (79, 0.08), (81, 0.0), (88, 0.0), (90, 0.08), (92, 0.0))
FORMA_P = pista((42, 1.0), (43, 0.9), (45, 1.05), (47, 0.95), (49, 1.0), (55, 1.0), (57, 1.05), (59, 0.93), (62, 1.0),
                (72, 1.0), (73, 0.92), (75, 1.0), (76, 1.0), (77, 0.92), (79, 1.04), (81, 1.0), (87, 1.0), (88, 0.92),
                (90, 1.04), (92, 1.0), (94, 1.0), (95, 0.92), (96, 1.0))
PORTE_P = pista((33, (0, 0, 34)), (37, (0, 0, 34)), (40, (0, 0, -48)), (42, (0, 0, -48)), (45, (0, 0, -16)),
                (51, (0, 0, -20)), (54, (0, 0, -48)), (57, (-9, 0, -44)), (59, (6, 0, -36)), (62, (0, 0, -36)),
                (64, (0, 0, -36)), (65, (0, 0, -46)), (72, (-4, 0, -46)), (73, (8, 0, -46)), (75, (0, 0, -46)),
                (77, (-6, 0, -30)), (79, (9, 0, -56)), (81, (0, 0, -46)), (88, (-6, 0, -56)), (90, (9, 0, -40)),
                (92, (0, 0, -46)), (94, (-4, 0, -46)), (95, (8, 0, -46)), (96, (0, 0, -46)))
CARA_P = pista((33, (0, 0, 22)), (35, (0, 0, 22)), (38, (-6, 0, -34)), (41, (-4, 0, -14)), (43, (6, 0, -8)),
               (45, (-12, 10, -30)), (47, (-6, -10, -30)), (50, (-8, 6, -28)), (51, (-8, 6, -28)), (54, (-6, 0, -8)),
               (57, (-16, 0, 4)), (59, (32, 0, 6)), (60, (30, 0, 6)), (62, (-4, 0, 10)), (64, (-4, 0, 10)),
               (65, (-8, 0, -8)), (69, (-22, 0, -4)), (72, (4, 0, 0)), (73, (26, 0, 0)), (75, (-6, 0, -8)),
               (80, (-24, 0, -4)), (83, (-6, 0, -8)), (91, (-26, 0, 0)), (94, (4, 0, 0)), (95, (26, 0, 0)),
               (96, (-6, 0, -8)))


def en_cuerpo(*filas):
    return tuple((f, "c", p) for f, p in filas)


PERSONA = Figura(
    KP, HOMBRO_P, BRAZO_P,
    {1: en_cuerpo((33, BAJA[1]), (42, BAJA[1]), (43, (0.36, -0.1, 0.5)), (45, (0.62, -0.02, 1.26)),
                  (46, (0.38, -0.06, 1.38)), (47, (0.74, -0.02, 1.06)), (48, (0.38, -0.06, 1.38)),
                  (49, (0.72, -0.02, 1.1)), (50, (0.6, -0.02, 1.27)), (51, (0.6, -0.02, 1.27)), (54, BAJA[1]),
                  (57, (0.5, -0.12, 0.62)), (59, (0.44, -0.2, 0.56)), (62, CADERA[1]), (64, CADERA[1]), (65, CARTA_P),
                  (76, CARTA_P), (77, (0.3, -0.3, 0.52)), (79, (0.2, -0.44, 1.2)), (82, CARTA_P), (92, CARTA_P),
                  (94, (0.22, -0.44, 1.02)), (96, CARTA_P), (98, CARTA_P)),
     -1: en_cuerpo((33, BAJA[-1]), (43, BAJA[-1]), (46, (-0.36, -0.14, 0.56)), (54, BAJA[-1]),
                   (57, (-0.5, -0.12, 0.62)), (59, (-0.44, -0.2, 0.56)), (62, CADERA[-1]), (64, CADERA[-1]),
                   (65, BAJA[-1]), (68, BAJA[-1]), (72, (-0.26, -0.42, 1.06)), (74, CARTA_P2), (87, CARTA_P2),
                   (88, (-0.4, -0.2, 0.6)), (90, (-0.2, -0.46, 1.2)), (93, CARTA_P2), (98, CARTA_P2))},
    lambda f: (SITIO[0] + ATRAS(f), SITIO[1], G + SALTO(f)), PORTE_P, FORMA_P,
)

ANTENA = pista((1, 74.0), (4, 80.0), (8, -14.0), (10, 5.0), (11, 0.0), (14, 14.0), (18, -12.0), (20, 14.0), (22, 0.0),
               (28, 0.0), (29, -16.0), (31, 0.0), (33, 0.0), (35, 18.0), (39, -14.0), (41, 0.0), (45, 0.0),
               (48, 40.0), (50, 34.0), (51, 34.0), (55, -10.0), (59, 16.0), (62, 0.0), (65, 0.0), (66, 14.0),
               (68, -16.0), (71, 0.0), (83, 0.0), (84, 24.0), (86, 0.0), (87, 0.0), (88, 14.0), (90, -16.0),
               (92, 0.0), (94, 0.0), (95, 24.0), (96, 0.0), (99, 0.0), (101, 16.0), (104, -18.0), (107, 0.0),
               (110, 0.0), (112, 18.0), (115, -14.0), (116, 26.0), (118, 0.0), (122, 0.0), (125, 20.0), (126, 16.0))
# A dónde miran los ojos: (hacia dentro, hacia arriba).
MIRA = pista((6, (0, 0)), (12, (0, 0)), (15, (0.035, 0)), (23, (0.035, 0)), (27, (0.02, 0.035)), (32, (0.02, 0.035)),
             (33, (0, 0)), (37, (0.04, 0)), (55, (0.04, 0)), (56, (0.04, 0.03)), (59, (0.04, -0.035)),
             (62, (0.04, 0)), (65, (0.04, 0)), (69, (0.035, 0.04)), (74, (0.04, 0)), (76, (0.04, 0)),
             (80, (0.035, 0.04)), (84, (0.04, 0)), (87, (0.04, 0)), (91, (0.035, 0.04)), (95, (0.04, 0)),
             (98, (0.04, 0)), (99, (0, 0)), (105, (0.03, 0.035)), (119, (0.03, 0.035)), (122, (0.035, -0.04)))


def en_arco(t):
    a = pi * (1 - t)
    return -EQ[0] * cos(a), EQ[1] + 0.05 * K, ARCO_Z + ARCO_ALTO * sin(a)


def crece_arco(i, f):
    """Los tramos crecen desde los dos extremos; los del centro, los últimos."""
    a = 23 + min(i, SEGMENTOS - 1 - i) * 0.85
    return pista((a, 0.0), (a + 1.5, 1.3), (a + 2.8, 1.0))(f)


# La escalera: cuántos peldaños mide en cada pose y dónde queda cada altura.
PELDANOS = pista((65, 4.0), (69, 4.0), (72, 6.35), (73, 5.9), (74, 6.0), (80, 6.0), (83, 8.35), (84, 7.9), (85, 8.0),
                 (93, 8.0), (94, 7.7), (96, 8.0))


def en_escalera(n):
    """(y, z) de la altura `n`, en peldaños, sobre los largueros de delante."""
    h = n * PASO + 0.02
    return ESCALERA[1] + h * CAE_ATRAS, G + h


# Las cartas de `conversa`. A sale del equipo y B, de la persona.
SOBRE_MANO, SOBRE_EQUIPO = (0.0, -0.08, 0.15), (0.0, -0.28, 0.15)  # los dedos del equipo son más gordos


def carta_en(mano, f):
    return suma(mano(f), SOBRE_EQUIPO if mano is _equipo else SOBRE_MANO)


def vuelo(inicio, fin, de, a, altura, saca=0.0):
    """Trayecto en arco de una carta entre dos manos; `saca` la adelanta hacia la cámara a mitad de camino."""
    camino_ = valores_lanza(inicio, fin, carta_en(de, inicio), carta_en(a, fin), altura)
    n = fin - inicio
    return {f: (x, y - 4 * saca * (f - inicio) * (fin - f) / n / n, z) for f, (x, y, z) in camino_}


def lleva(mano):
    return lambda f: carta_en(mano, f)


def camino(*tramos):
    """Junta tramos (primera, última, función o tabla) en una función de la pose."""
    def valor(f):
        f = max(tramos[0][0], min(tramos[-1][1], f))
        que = next(que for a, b, que in tramos if a <= f <= b)
        return que[f] if isinstance(que, dict) else que(f)
    return valor


def _equipo(f):
    return E1.mano(1, f)


def _lanza(f):
    return PERSONA.mano(1, f)


def _recibe(f):
    return PERSONA.mano(-1, f)


CARTA_A = camino((65, 67, lleva(_equipo)), (68, 72, vuelo(68, 72, _equipo, _recibe, 1.35)), (73, 89, lleva(_recibe)),
                 (90, 94, vuelo(90, 94, _recibe, _equipo, 1.5)), (95, 98, lleva(_equipo)))
CARTA_B = camino((65, 78, lleva(_lanza)), (79, 83, vuelo(79, 83, _lanza, _equipo, 1.6)), (84, 89, lleva(_equipo)),
                 (90, 94, vuelo(90, 94, _equipo, _lanza, 0.75, 0.5)), (95, 98, lleva(_lanza)))
VUELTA_A = pista((68, 0.0), (70, 22.0), (72, 0.0), (90, 0.0), (92, -22.0), (94, 0.0))
VUELTA_B = pista((79, 0.0), (81, -22.0), (83, 0.0), (90, 0.0), (92, 22.0), (94, 0.0))

# La silla vacía y su carta.
SILLA, APARTADA = (0.0, -1.62), (0.74, -2.1)
SILLA_P = pista((114, (*SILLA, 0.0)), (115, (*SILLA, 0.025)), (116, (*SILLA, 0.025)), (118, (*SILLA, 0.0)),
                (120, (*SILLA, 0.0)), (121, (SILLA[0] - 0.08, SILLA[1], 0.045)), (123, (0.5, -1.94, 0.16)),
                (124, (0.82, -2.12, 0.04)), (125, (0.78, -2.11, 0.02)), (126, (*APARTADA, 0.0)))
SILLA_G = pista((114, (0, 0)), (115, (0, 5)), (116, (0, -5)), (118, (0, 0)), (120, (0, 0)), (121, (0, -9)),
                (123, (-20, 12)), (124, (-42, -8)), (125, (-37, 4)), (126, (-38, 0)))
SUELTA = (SILLA[0], SILLA[1] + 0.02, G + 0.72)
CAIDA = pista((114, SUELTA), (115, suma(SUELTA, (0, 0, 0.05))), (116, SUELTA), (120, SUELTA),
              (121, suma(SUELTA, (0, 0, 0.04))), (122, suma(SUELTA, (0.02, -0.02, 0.08))),
              (125, (-0.16, -1.76, G + 0.03)))
CAIDA_G = pista((121, (-14.0, 0.0)), (122, (-8.0, 4.0)), (125, (-90.0, 24.0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    y, z = en_escalera(3)
    y8, z8 = en_escalera(8)
    escena = dict(
        equipo1=(EQ[0] + 0.1, EQ[1] - 0.42, 1.32),
        equipo2=(-EQ[0] - 0.1, EQ[1] - 0.42, 1.32),
        casa=(CASA[0], CASA[1] - 0.5, 1.95),
        teletrabajo=(SITIO[0], SITIO[1] - 0.18, 0.96),
        escalera=(ESCALERA[0], y - 0.1, z),
        dos=en_arco(0.5),
        persona=(1.26 - 0.3, -1.24, 1.55),
        conversa=(ESCALERA[0], y8, z8 + 0.1),
        callan=(0.0, PIEZA_Y - 0.06, PIEZA_Z),
        foco=(-0.25, -0.4, 1.5),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def en_grados(funcion):
    return lambda f: tuple(deg(v) for v in funcion(f))


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_equipo(par, quien, lado):
    """Equipo de red: caja violeta con cara, puertos, antenas, toma de latón en la tapa, patas y brazos."""
    pies = group("Pies", par, Z, (0, 0, deg(-lado * 14)))
    for s in (-1, 1):
        cyl(pies, (s * 0.31, 0.02, 0.31), 0.075, 0.5, PORCELANA, 0.015, n=28)
        cyl(pies, (s * 0.31, 0.02, 0.115), 0.1, 0.05, brass(), 0.012, n=28)
        box(pies, (s * 0.31, -0.06, 0.05), (0.28, 0.42, 0.1), VIOLETA_3, 0.04)
    graba(pies, "location", lambda f: (*quien.sitio(f)[:2], G + BRINCO(f)))

    c = group("Equipo", par)
    graba(c, "location", quien.sitio)
    graba(c, GIRO, en_grados(quien.giro))
    graba(c, "scale", quien.escala)
    box(c, (0, 0, 0.4), (1.1, 0.7, 0.8), VIOLETA, 0.09)
    box(c, (0, 0, 0.075), (1.13, 0.73, 0.1), VIOLETA_3, 0.03)
    box(c, (0, 0, 0.8), (0.96, 0.56, 0.05), VIOLETA_2, 0.02)
    box(c, (0, -0.354, 0.53), (0.9, 0.03, 0.38), VIOLETA_3, 0.013)
    ojos = group("Pupilas", c, (0, -0.412, 0.53))
    parpados = group("Párpados", c, (0, -0.4, 0.53))
    for s in (-1, 1):
        cyl(c, (s * 0.49, -0.352, 0.74), 0.028, 0.02, brass(), 0.006, FRONT, n=14)
        cyl(c, (s * 0.22, -0.376, 0.53), 0.165, 0.05, PORCELANA, 0.015, FRONT, n=40)
        cyl(c, (s * 0.22, -0.395, 0.53), 0.13, 0.03, NOCHE, 0.008, FRONT, n=36)
        ball(ojos, (s * 0.22, 0, 0), (0.08, 0.03, 0.08), lit(co, 1.5), n=24)
        ball(ojos, (s * 0.22 - 0.03, -0.026, 0.03), (0.022, 0.012, 0.022), PORCELANA, n=12)
        cyl(parpados, (s * 0.22, -0.012, 0), 0.17, 0.05, VIOLETA_2, 0.015, FRONT, n=40)
        box(parpados, (s * 0.22, -0.04, -0.03), (0.24, 0.02, 0.03), VIOLETA_3, 0.008)
        cyl(c, (s * 0.565, *HOMBRO_E[1:]), 0.125, 0.06, brass(), 0.015, (0, pi / 2, 0), n=32)
        a = group("Antena", c, (s * 0.41, 0.2, 0.83))
        ball(a, Z, 0.07, brass(), n=18)
        cyl(a, (0, 0, 0.29), 0.036, 0.52, PORCELANA, 0.01, n=18, top=0.026)
        ball(a, (0, 0, 0.58), 0.07, lit(co, 1.2), n=20)

        def abre(f, s=s):
            """Se abren hacia fuera; al dudar, la de dentro casi no cae."""
            return 0, s * deg(ANTENA(f) * (0.25 if s != lado and 42 <= f <= 54 else 1) + 7), 0
        graba(a, GIRO, abre)
    graba(ojos, "location", lambda f: (-lado * MIRA(f)[0], -0.412, 0.53 + MIRA(f)[1]))
    despierta = 6 if lado < 0 else 8
    visible(ojos, (despierta, FIN))
    visible(parpados, (1, despierta - 1))
    # Fila de puertos y dos pilotos.
    box(c, (0, -0.354, 0.22), (0.9, 0.03, 0.15), NIEBLA, 0.012)
    for k in range(5):
        box(c, (-0.34 + k * 0.135, -0.369, 0.22), (0.1, 0.016, 0.085), NOCHE, 0.005)
    for x, color in ((0.33, mint), (0.4, AMBAR)):
        cyl(c, (x, -0.37, 0.22), 0.026, 0.02, lit(color, 1.4), 0.006, FRONT, n=14)
    cyl(c, (0, 0.05, 0.86), 0.19, 0.09, brass(), 0.02, n=40)
    cyl(c, (0, 0.05, 0.905), 0.14, 0.016, NOCHE, 0.004, n=36)
    for s in (-1, 1):
        hacer_brazo(par, quien, s, 0.078 * K, (PORCELANA, VIOLETA_2, brass()), mano_equipo)


def hacer_brazo(par, quien, lado, r, colores, mano):
    """Brazo de dos tramos que sigue a `quien.brazo`."""
    largo, (manga, antebrazo, junta) = quien.largo, colores
    a, b, m = group("Brazo", par), group("Antebrazo", par), group("Mano", par)
    ball(a, Z, r * 1.3, junta, n=20)
    cyl(a, (0, 0, -largo / 2), r * 0.95, largo, manga, r * 0.3, n=24, top=r * 1.1)
    ball(b, Z, r * 1.22, junta, n=20)
    cyl(b, (0, 0, -largo / 2 + 0.02), r * 1.15, largo - 0.04, antebrazo, r * 0.3, n=24, top=r)
    mano(b, m, lado, r, largo)
    graba(a, "location", lambda f: quien.brazo(lado, f)[0])
    graba(a, GIRO, lambda f: apunta(resta(quien.brazo(lado, f)[1], quien.brazo(lado, f)[0])))
    graba(b, "location", lambda f: quien.brazo(lado, f)[1])
    graba(m, "location", lambda f: quien.brazo(lado, f)[2])
    for ob in (b, m):
        graba(ob, GIRO, lambda f: apunta(resta(quien.brazo(lado, f)[2], quien.brazo(lado, f)[1])))


def mano_equipo(b, m, lado, r, largo):
    """Manopla de porcelana con tres dedos y pulgar; su cara plana mira a la cámara."""
    cyl(b, (0, 0, 0.12 - largo), r * 1.4, 0.055, brass(), 0.012, n=28)
    box(m, (0, 0, -0.02), (0.18, 0.105, 0.18), PORCELANA, 0.045)
    for x, largo in ((-0.057, 0.13), (0.0, 0.17), (0.057, 0.146)):
        cyl(m, (x, 0, -0.065 - x / 5 - largo / 2), 0.031, largo, PORCELANA, 0.014, n=14)
    cyl(m, (lado * 0.11, -0.015, -0.05), 0.033, 0.14, PORCELANA, 0.015, (0, deg(-lado * 38), 0), n=14)


def mano_persona(b, m, lado, r, largo):
    cyl(b, (0, 0, 0.055 - largo), r * 1.25, 0.04, VERDE_2, 0.008, n=20)
    ball(m, Z, 0.062, PIEL, n=18)
    ball(m, (lado * 0.045, -0.015, -0.03), (0.024, 0.024, 0.045), PIEL, n=12)


def hacer_edificio(par, lado):
    """Oficinas azul acero de 1.9 de alto, con cornisa marfil y dos filas de ventanas. Devuelve luces y azotea."""
    e = group("Oficinas", par, (-lado * EDIFICIO[0], EDIFICIO[1], G), (0, 0, deg(-lado * 10)))
    box(e, (0, 0, 0.06), (1.62, 0.98, 0.12), ACERO_2, 0.025)
    box(e, (0, 0, 0.94), (1.5, 0.86, 1.8), ACERO, 0.03)
    box(e, (0, 0, 0.8), (1.55, 0.91, 0.07), MARFIL, 0.015)
    for x in (-0.71, 0.71):  # pilastras
        box(e, (x, -0.435, 1.3), (0.1, 0.05, 0.94), ACERO_3, 0.012)
    box(e, (0, 0, 1.84), (1.66, 1.02, 0.12), MARFIL, 0.03)
    box(e, (0, 0, 1.915), (1.5, 0.86, 0.05), ACERO_2, 0.012)
    box(e, (0, -0.435, 0.42), (0.5, 0.03, 0.62), MARFIL, 0.012)
    box(e, (0, -0.448, 0.4), (0.4, 0.03, 0.54), NOCHE, 0.01)
    box(e, (lado * -0.752, 0.0, 1.32), (0.02, 0.36, 0.56), NOCHE, 0.006)
    luces = []
    for z in (1.12, 1.53):
        box(e, (0, -0.437, z), (1.24, 0.035, 0.33), MARFIL, 0.012)
        box(e, (0, -0.47, z - 0.175), (1.28, 0.09, 0.035), MARFIL, 0.01)
        apagada, encendida = group("Fila apagada", e, (0, -0.452, z)), group("Fila encendida", e, (0, -0.452, z))
        for k in range(3):
            box(apagada, ((k - 1) * 0.4, 0, 0), (0.34, 0.03, 0.26), NOCHE, 0.008)
            box(encendida, ((k - 1) * 0.4, -0.004, 0), (0.34, 0.04, 0.26), lit(LUZ, 1.0), 0.008)
        luces.append((apagada, encendida))
    t = group("Azotea", e, (0, 0, 1.93))
    if lado < 0:  # máquina de aire y parabólica
        box(t, (0.36, 0.05, 0.14), (0.5, 0.42, 0.26), NIEBLA, 0.03)
        cyl(t, (0.36, 0.05, 0.275), 0.15, 0.03, NOCHE, 0.008, n=32)
        cyl(t, (-0.38, 0.05, 0.34), 0.035, 0.66, ACERO_2, 0.01, n=18)
        plato = group("Parabólica", t, (-0.38, 0.0, 0.8), (deg(-28), 0, deg(26)))
        cyl(plato, Z, 0.38, 0.09, PORCELANA, 0.015, FRONT, n=48, top=0.12)
        ring(plato, (0, -0.045, 0), 0.375, 0.022, CELESTE, rot=FRONT)
        cyl(plato, (0, -0.15, 0), 0.018, 0.26, brass(), 0.005, FRONT, n=12)
        ball(plato, (0, -0.29, 0), 0.05, brass(), n=16)
        return e, luces, plato
    # Depósito y mástil con bandera lisa.
    cyl(t, (-0.38, 0.05, 0.25), 0.24, 0.42, NIEBLA, 0.03, n=40)
    cyl(t, (-0.38, 0.05, 0.5), 0.27, 0.12, ACERO_2, 0.012, n=40, top=0.04)
    cyl(t, (0.3, 0.05, 0.6), 0.026, 1.18, PORCELANA, 0.008, n=16)
    ball(t, (0.3, 0.05, 1.21), 0.05, brass(), n=16)
    tela = group("Bandera", t, (0.3, 0.05, 0.98))
    box(tela, (0.24, 0, 0), (0.44, 0.03, 0.3), PETROLEO, 0.012)
    return e, luces, tela


def hacer_casa(par):
    """La casa de quien teletrabaja: marfil, tejado de barro a dos aguas, puerta verde, ventana y chimenea."""
    c = group("Casa", par, (*CASA, G), (0, 0, deg(-10)))
    box(c, (0, 0, 0.05), (1.5, 1.0, 0.1), BARRO_2, 0.02)
    box(c, (0, 0, 0.66), (1.36, 0.86, 1.2), MARFIL, 0.03)
    box(c, (0, 0, 1.27), (0.92, 0.85, 0.92), MARFIL, 0.02, (0, deg(45), 0))
    box(c, (0.42, 0.12, 1.86), (0.2, 0.22, 0.56), MARFIL, 0.02)
    box(c, (0.42, 0.12, 2.15), (0.26, 0.28, 0.07), BARRO_2, 0.015)
    for s in (-1, 1):
        box(c, (s * 0.41, -0.02, 1.57), (1.22, 1.02 + 0.01 * s, 0.09), BARRO, 0.025, (0, s * deg(45), 0))
        for k in range(4):  # tejas del alero
            x = s * (0.14 + 0.2 * k)
            box(c, (x, -0.535, 2.0 - abs(x)), (0.17, 0.07, 0.13), BARRO_2, 0.02, (0, s * deg(45), 0))
    box(c, (0, -0.02, 2.03), (0.14, 1.05, 0.1), BARRO_2, 0.03)
    cyl(c, (0, -0.435, 1.42), 0.17, 0.04, MADERA_2, 0.01, FRONT, n=36)
    cyl(c, (0, -0.45, 1.42), 0.13, 0.04, lit(LUZ, 0.9), 0.008, FRONT, n=36)
    box(c, (0.36, -0.438, 0.46), (0.42, 0.04, 0.76), MADERA_2, 0.012)
    box(c, (0.36, -0.455, 0.45), (0.33, 0.04, 0.68), VERDE, 0.012)
    ball(c, (0.25, -0.49, 0.44), 0.03, brass(), n=14)
    box(c, (-0.3, -0.438, 0.78), (0.52, 0.04, 0.46), MADERA_2, 0.012)
    for s in (-1, 1):
        box(c, (-0.3 + s * 0.115, -0.455, 0.78), (0.2, 0.035, 0.37), lit(LUZ, 0.9), 0.008)
    box(c, (-0.3, -0.49, 0.53), (0.58, 0.14, 0.07), BARRO, 0.015)
    flores = group("Flores", c, (-0.3, -0.5, 0.56))
    for k in range(4):
        ball(flores, (-0.2 + k * 0.133, 0, 0.05), (0.075, 0.06, 0.08), HOJA if k % 2 else HOJA_2, n=14)
    return flores


def hacer_persona(par):
    """Quien teletrabaja: jersey verde hoja y pelo negro rizado."""
    c = group("Quien teletrabaja", par)
    graba(c, "location", PERSONA.sitio)
    graba(c, GIRO, en_grados(PERSONA.giro))
    graba(c, "scale", PERSONA.escala)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.03, top=0.095)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.09), SOMBRA, 0.035)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, VERDE, 0.08, top=0.18)
    cyl(c, (0, 0, 0.485), 0.225, 0.06, VERDE_2, 0.015)
    ring(c, (0, 0, 0.905), 0.095, 0.028, VERDE_2)
    cyl(c, (0, 0, 0.95), 0.078, 0.12, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.2), (0.212, 0.18, 0.2), PELO)
    for x, y, z, r in ((-0.15, -0.06, 0.31, 0.085), (0, -0.09, 0.355, 0.09), (0.15, -0.06, 0.31, 0.085),
                       (-0.21, 0.05, 0.2, 0.09), (0.21, 0.05, 0.2, 0.09), (-0.09, 0.08, 0.38, 0.1),
                       (0.1, 0.08, 0.38, 0.1), (0, 0.22, 0.27, 0.11), (-0.16, 0.17, 0.12, 0.09),
                       (0.16, 0.17, 0.12, 0.09)):
        ball(n, (x, y, z), r, PELO, n=16)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), SOMBRA, n=14)
    graba(n, GIRO, en_grados(CARA_P))
    for s in (-1, 1):
        hacer_brazo(par, PERSONA, s, 0.062 * KP, (VERDE,) * 3, mano_persona)


def hacer_lupa(par):
    """Lupa con el mango en el origen y la lente a `LUPA_LARGO` hacia +z. La lente va abierta: deja ver a la persona."""
    g = group("Lupa", par)
    ring(g, (0, 0, LUPA_LARGO), LUPA_R, 0.045, brass(), rot=FRONT)
    ring(g, (0, 0, LUPA_LARGO), LUPA_R - 0.055, 0.016, PORCELANA, rot=FRONT)
    cyl(g, (0, 0, LUPA_LARGO - LUPA_R - 0.08), 0.04, 0.16, brass(), 0.01, n=20)
    cyl(g, (0, 0, 0.2), 0.055, 0.56, MADERA_2, 0.02, n=20, top=0.045)
    cyl(g, (0, 0, -0.09), 0.062, 0.05, brass(), 0.014, n=20)
    graba(g, "location", lambda f: suma(agarre_lupa(f), (0, -0.07, 0)))
    graba(g, GIRO, lambda f: (0, deg(90 - LUPA_G(f)), 0))
    talla = pista((53, HIDE), (54, 0.4), (56, 1.0))
    graba(g, "scale", lambda f: (talla(f) if f <= 64 else HIDE,) * 3)


def hacer_carta(par, nombre="Carta"):
    """Sobre marfil grande de pie, con solapa y lacre."""
    g = group(nombre, par)
    box(g, Z, (0.56, 0.05, 0.4), MARFIL, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.125, -0.033, 0.085), (0.31, 0.014, 0.026), MADERA_2, 0.004, (0, s * deg(36), 0))
    cyl(g, (0, -0.04, -0.005), 0.06, 0.024, CELESTE, 0.006, FRONT, n=24)
    return g


def hacer_escalera(par):
    """Escalera de tijera: peldaños marfil anchos, largueros petróleo y tapa de latón. Crece con `PELDANOS`."""
    def cima(f):
        return en_escalera(PELDANOS(f) + 0.35)

    for s in (-1, 1):
        for x, y0, r, atras in ((s * 0.4, -0.004, 0.042, 0.0), (s * 0.34, 0.86, 0.034, 0.08)):
            pie = (ESCALERA[0] + x, ESCALERA[1] + y0, G + 0.01)
            g = group("Larguero", par, pie)
            cyl(g, (0, 0, 0.5), r, 1.0, PETROLEO, 0.001, n=20)

            def hacia(f, pie=pie, atras=atras):
                y, z = cima(f)
                return resta((pie[0], y + atras, z), pie)
            graba(g, GIRO, lambda f, hacia=hacia: eje(hacia(f)))
            graba(g, "scale", lambda f, hacia=hacia: (1, 1, hypot(*hacia(f))))
            cyl(par, (*pie[:2], G + 0.03), r + 0.022, 0.06, SOMBRA, 0.012, n=20)
    for n in range(1, 9):
        y, z = en_escalera(n)
        p = group("Peldaño", par, (ESCALERA[0], y - 0.05, z))
        box(p, Z, (0.88, 0.24, 0.05), MARFIL, 0.014)
        box(p, (0, -0.122, 0.002), (0.84, 0.014, 0.036), AMBAR if n > 4 else CELESTE, 0.004)
        if n > 4:
            sale = 69.4 + (n - 5) * 1.4 if n < 7 else 80.4 + (n - 7) * 1.4
            crece = pista((sale, HIDE), (sale + 1.6, 1.22), (sale + 3, 1.0))
            graba(p, "scale", lambda f, crece=crece: (crece(f),) * 3)
    t = group("Tapa de la escalera", par)
    box(t, (0, 0.03, 0.02), (0.98, 0.3, 0.07), brass(), 0.02)
    graba(t, "location", lambda f: (ESCALERA[0], *cima(f)))


def hacer_media(par, lado):
    """Media pieza de rompecabezas de latón. La izquierda lleva el saliente; la derecha, el hueco."""
    w, h, color = PIEZA_W, PIEZA_H, brass() if lado < 0 else brass(LATON_2)
    g = group("Media pieza", par)
    if lado < 0:
        box(g, Z, (w, 0.11, h), color, 0.025)
        box(g, (w / 2 + 0.03, 0, 0), (0.12, 0.096, 0.13), color, 0.008)
        cyl(g, (w / 2 + 0.17, 0, 0), 0.138, 0.106, color, 0.02, FRONT, n=40)
        box(g, (-0.06, -0.05, 0), (0.42, 0.02, 0.6), brass(LATON_2), 0.006)
    else:
        box(g, (0.1625, 0, 0), (0.395, 0.11, h), color, 0.025)
        for s in (-1, 1):
            box(g, (-0.17, 0, s * 0.275), (0.38, 0.102, 0.24), color, 0.02)
            box(g, (-0.319, 0, s * 0.125), (0.07, 0.094, 0.1), color, 0.008)
        ring(g, (-0.19, 0, 0), 0.176, 0.034, color, a0=deg(-150), a1=deg(150), rot=FRONT)
        box(g, (0.17, -0.05, 0), (0.25, 0.02, 0.6), brass(), 0.006)
    x = lado * 0.04
    box(g, (x, 0, h / 2 + 0.02), (0.13, 0.09, 0.1), color, 0.008)
    cyl(g, (x, 0, h / 2 + 0.15), 0.13, 0.106, color, 0.02, FRONT, n=40)
    graba(g, "location", lambda f: (-lado * MEDIA(f)[0], *MEDIA(f)[1:]))
    graba(g, GIRO, lambda f: (0, deg(-lado * MEDIA_G(f)), 0))
    graba(g, "scale", lambda f: (MEDIA_K(f),) * 3)


def hacer_silla(par):
    """Silla de madera con cojín verde, vacía."""
    g = group("Silla", par)
    box(g, (0, 0, 0.44), (0.54, 0.5, 0.06), MADERA_2, 0.02)
    box(g, (0, -0.01, 0.485), (0.47, 0.43, 0.06), VERDE, 0.026)
    for s in (-1, 1):
        cyl(g, (s * 0.21, -0.19, 0.21), 0.03, 0.42, MADERA_2, 0.006, n=14)
        cyl(g, (s * 0.21, 0.22, 0.5), 0.03, 1.0, MADERA_2, 0.006, n=14)
        ball(g, (s * 0.21, 0.22, 1.01), 0.042, brass(), n=14)
    for z, h in ((0.88, 0.16), (0.66, 0.08)):
        box(g, (0, 0.22, z), (0.42, 0.04, h), MADERA, 0.015)
    graba(g, "location", lambda f: suma(SILLA_P(f), (0, 0, G)))
    graba(g, GIRO, lambda f: (0, deg(SILLA_G(f)[1]), deg(SILLA_G(f)[0])))


def hacer_suelo(par):
    """Arena con un paseo de losas, un árbol al fondo y dos macetas. Devuelve las copas, que se mecen."""
    cyl(par, (0, 0, S - 0.006), 2.82, 0.012, ARENA, 0.004, n=112)
    ring(par, (0, 0, S + 0.001), 2.5, 0.008, ARENA_2)
    for k in range(5):
        box(par, ((k - 2) * 0.6, -1.9 + 0.035 * abs(k - 2) ** 1.6, S), (0.54, 0.66, 0.008), LOSA, 0.002)
    copas = []
    for x, y, r, tronco in ((0.0, 1.75, 0.52, 0.86), (-2.2, -1.5, 0.23, 0.0), (2.22, -1.46, 0.23, 0.0)):
        m = group("Planta", par, (x, y, G))
        cyl(m, (0, 0, 0.11), 0.15, 0.22, BARRO, 0.02, n=28, top=0.19)
        if tronco:
            cyl(m, (0, 0, 0.2 + tronco / 2), 0.06, tronco, MADERA_2, 0.01, n=18, top=0.045)
        copa = group("Copa", m, (0, 0, 0.2 + tronco))
        ball(copa, (0, 0, r * 0.75), (r, r, r * 1.05), HOJA, n=28)
        ball(copa, (r * 0.5, -r * 0.35, r * 0.95), r * 0.6, HOJA_2, n=22)
        copas.append(copa)
    return copas


# Montaje ---------------------------------------------------------------------------------------------


def anima_edificio(par, lado):
    e, luces, azotea = hacer_edificio(par, lado)
    for (apagada, encendida), f in zip(luces, (26, 29)):
        visible(apagada, (1, f - 1))
        visible(encendida, (f, FIN))
    bote = pista((25, 1.0), (26, 0.965), (27, 1.03), (28, 1.0), (29, 0.965), (30, 1.03), (31, 1.0))
    graba(e, "scale", lambda f: (1.5 - 0.5 * bote(f), 1.5 - 0.5 * bote(f), bote(f)))
    tiembla(azotea, (5, 11, (4, 0, 10)), (18, 23, (4, 0, 10)), (26, 31, (4, 0, 12)), (36, 42, (3, 0, 8)),
                    (45, 50, (3, 0, 8)), (72, 77, (3, 0, 8)), (83, 88, (3, 0, 8)), (115, 121, (5, 0, 14)))


def anima_arco(par):
    ve = group("Arco cian", par)
    for i in range(SEGMENTOS):
        a, b = en_arco(i / SEGMENTOS), en_arco((i + 1) / SEGMENTOS)
        d = resta(b, a)
        g = group("Tramo del arco", ve, mezcla(a, b, 0.5), eje(d))
        cyl(g, Z, 0.125, round(hypot(*d) + 0.05, 3), "#12a9c4", 0.015, n=32)
        if i:
            cyl(g, (0, 0, -hypot(*d) / 2), 0.15, 0.066, brass() if i % 2 == 0 else PORCELANA, 0.012, n=32)

        def talla(f, i=i):
            k = crece_arco(i, f)
            return (k, k, min(1.0, k)) if k > 0.3 else (HIDE,) * 3
        graba(g, "scale", talla)
    visible(ve, (23, 32))


def anima_conversa(par):
    hacer_escalera(par)
    for sitio, vuelta in ((CARTA_A, VUELTA_A), (CARTA_B, VUELTA_B)):
        c = hacer_carta(par)
        graba(c, "location", sitio)
        graba(c, GIRO, lambda f, vuelta=vuelta: (0, deg(vuelta(f)), 0))
    visible(par, ACCIONES["conversa"])


def anima_callan(par):
    for lado in (-1, 1):
        hacer_media(par, lado)
    chispas = group("Golpe", par, (0, PIEZA_Y, PIEZA_Z + 0.1))
    for a in (8, 38, 142, 172, 200, 340):
        c, s = cos(deg(a)), sin(deg(a))
        box(chispas, (0.98 * c, 0, 0.86 * s), (0.24, 0.05, 0.06), lit("#ffd35c", 1.0), 0.02, (0, -deg(a), 0))
    visible(chispas, (115, 116))
    hacer_silla(par)
    c = hacer_carta(par, "Carta de la silla")
    graba(c, "location", CAIDA)
    graba(c, GIRO, lambda f: (deg(CAIDA_G(f)[0]), 0, deg(CAIDA_G(f)[1])))
    visible(par, ACCIONES["callan"])


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    for i, copa in enumerate(hacer_suelo(e)):
        g = 3 - 6 * (i % 2)
        tiembla(copa, *((a, a + 7, (g, 6, 0)) for a in (5, 18, 25, 36, 45, 56, 72, 83, 91, 104, 115)))
    anima_edificio(e, -1)
    hacer_equipo(e, E1, -1)
    derecha = group("Segunda oficina", e)
    anima_edificio(derecha, 1)
    hacer_equipo(derecha, E2, 1)
    visible(derecha, *PAREJA)
    casa = group("En casa", e)
    tiembla(hacer_casa(casa), (39, 45, (6, 6, 0)), (47, 53, (6, 6, 0)), (73, 79, (6, 6, 0)), (84, 90, (6, 6, 0)))
    hacer_persona(casa)
    visible(casa, *EN_CASA)
    hacer_lupa(e)
    anima_arco(e)
    anima_conversa(group("Conversación", e))
    anima_callan(group("Encaje", e))
    return dict(ACCIONES)
