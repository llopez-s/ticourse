"""Las garitas: la misma cabina turquesa en medio de la carretera, y tres manos distintas que la ponen ahí.

Una carretera gris pizarra cruza un campo de trigo, de la casa de la conductora a la tienda de toldo violeta. La garita
la planta ella junto a su casa, el dueño ante su tienda o la cuadrilla en un ramal. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  elige      1 la conductora señala el expositor; las tres garitas brincan y coge la turquesa (10)   reposo 10-11
            12 la lanza: crece en el aire y cae junto a su casa (16); ella salta al coche (20)       reposo 20-21
            22 el coche frena ante la barrera (24), que sube (26), y sigue hacia la tienda (29)      reposo 31-32
  duena     33 el dueño sale de la tienda con la garita pequeña en alto y la deja en la calle (40)   reposo 41-42
            43 la garita crece (45), la empuja hasta su puerta (49) y se abre el toldo violeta (50)  reposo 52-53
            54 llega el coche (60), ella saluda a la garita y el dueño levanta el pulgar (61)        reposo 62-64
  tuerce    65 la cuadrilla se agacha y levanta el tramo suelto (72); el coche frena                 reposo 74-76
            77 el tramo gira 50 grados y cae ante el ramal (87); una valla corta la recta (87)       reposo 89-90
            91 el coche acaba en la garita del ramal (96), pasa y vuelve (101); ella mira atrás      reposo 102-104
  quien    105 la conductora salta junto a la suya, que bota y luce un aro cian (110)                reposo 114-115
           116 el dueño de la tienda, con la segunda: aro violeta (121)                              reposo 125-126
           127 la cuadrilla, con la tercera: aro ámbar (132)                                         reposo 136-138
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, rims, ring

CAMERA = (7.8, 1.25, -10, 32)
ACCIONES = dict(elige=[1, 32], duena=[33, 64], tuerce=[65, 104], quien=[105, 138])
# Garitas del expositor en alto, la turquesa en el aire, salto al coche, barreras pasadas de alto, la garita crecida de
# más, el tramo en alto y pasado de giro, la valla que cae y los brincos del final.
EXTREMOS = [5, 7, 9, 14, 18, 25, 35, 45, 47, 50, 60, 72, 79, 84, 86, 96, 99, 109, 110, 120, 121, 131, 132]
# Las garitas que aún no están en su sitio, el toldo abierto, el tramo ya girado y el último aro.
LATE_ANCHORS = {"garita1": 16, "garita2": 51, "garita3": 65, "elige": 16, "duena": 51, "tuerce": 88, "quien": 132}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "garita1": (-1.5119, 0.0635, 1.12),  # la ventanilla de la de la conductora (16-32 y 105-138)
    "garita2": (1.6985, -0.1573, 1.72),  # el remate de la del dueño, ante la tienda (51-64 y 105-138)
    "garita3": (0.5015, 0.8864, 1.12),  # la ventanilla de la del ramal (65-138)
    "elige": (-1.4529, 0.3983, 1.72),  # el remate de la primera, recién plantada (16-32 y 105-138)
    "duena": (1.6169, -0.6202, 1.26),  # el toldo de la segunda (51-64 y 105-138)
    "tuerce": (-0.1488, 0.2878, 0.49),  # donde el tramo girado da al ramal (88-138)
    "quien": (0.5606, 1.2212, 2.02),  # el aro ámbar de la tercera (132-138)
    "foco": (0.0, 0.0, 1.2),  # el centro de la escena
}

S, T = 0.36, 0.43  # campo de trigo; calzada
FIN = ACCIONES["quien"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"
EJE_X = (0, pi / 2, 0)

PIZARRA, PIZARRA_2, TRIGO, TRIGO_2, TRIGO_3, TIERRA = "#5b667b", "#4a5468", "#e2cf94", "#c4a65c", "#eddca6", "#a98a5c"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f9a94", "#177873", "#4db8b1"
VIOLETA, VIOLETA_2, CIAN, CIAN_2, AMBAR, AMBAR_2 = "#7a5cc0", "#5b41a0", "#22bdd3", "#148fa6", "#f0a73c", "#c9821f"
CREMA, MARFIL, MADERA, MADERA_2, VIDRIO = "#f7efdc", "#f1e7d0", "#c99b66", "#94683f", "#bfe3f2"
AZUL, AZUL_2, LILA, GRIS = "#7f9bc0", "#5d7ca6", "#b9a9dc", "#aab4c2"
HOJA, HOJA_2, GOMA, GRANATE = "#5b9a76", "#7db593", "#1d2129", "#7a2f3a"
PIEL_1, PIEL_2, PIEL_3, PIEL_G = "#e8b894", "#e0a67c", "#be7556", "#8f5b3e"

# Planta: la recta va por y = EJE; un tramo suelto gira alrededor de P y, girado, da al ramal en E.
EJE, MEDIO, RADIO = -0.7, 0.37, 2.93
P, LARGO, TUERCE, MEDIO_R = (-1.0, EJE), 1.25, 50.0, 0.35
CASA, TIENDA = (-2.05, 1.06), (1.95, 1.15)
G1, G2, G3 = (-1.5, 0.14), (1.7, 0.14), (0.34, 1.3)
EXPOSITOR, BALDA, MINI = (0.35, 1.34), 0.62, 0.5
MINI_1 = (-0.15, 1.1, S + BALDA)
VALLA = (0.43, EJE)
BOCA = (0.6, 1.42)  # donde el ramal vuelve a la recta: ahí no hay bordillo
K, HOMBRO, BRAZO, CADERA = 0.74, (0.27, -0.02, 0.86), 0.58, 0.48
GRANDE, ASIENTO = 1.12, -0.07  # talla del coche y avance de la conductora dentro de él
JUNTO_CASA = (-2.2, 0.0)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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


def pulsos(*golpes):
    """Suma de medias ondas [(inicio, fin, altura)]: un brinco, un cabeceo, un bote."""
    return lambda f: sum(h * sin(pi * (f - a) / (b - a)) for a, b, h in golpes if a < f < b)


def temblor(*tramos):
    """Vaivén que se apaga: 1 como mucho, y cero fuera de los tramos [(primera, última)]."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                t = (f - a) / (b - a)
                return sin(3 * pi * t) * (1 - t)
        return 0.0
    return valor


def tramo_de(f):
    return next(n for n, (a, b) in ACCIONES.items() if a <= f <= b)


def por_accion(**pistas):
    """Una pista o un valor fijo por acción: los cortes entre acciones no se mezclan."""
    def valor(f):
        v = pistas[tramo_de(f)]
        return v(f) if callable(v) else v
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def sube(a, b):
    """Una barrera que se abre: retrocede, se pasa y se asienta."""
    return valores_gesto(a, b, 0.0, 84.0, 0.09, 0.07)


def baja(a, b):
    """Una barrera que cae con rebote."""
    toca = a + round((b - a) * 0.55)
    return (a, 84.0), (toca, 0.0), (toca + 1, 8.0), (b, 0.0)


# El ramal y el camino del coche ----------------------------------------------------------------------


def camino(x, y, rumbo, *tramos, paso=0.02):
    """Puntos [(x, y, rumbo)] cada `paso`, con tramos («r», largo) rectos y («c», radio, grados) curvos."""
    lugares = [(x, y, rumbo)]
    for t in tramos:
        largo = t[1] if t[0] == "r" else t[1] * abs(deg(t[2]))
        n = max(1, round(largo / paso))
        for _ in range(n):
            giro = t[2] / n if t[0] == "c" else 0.0
            x += largo / n * cos(deg(rumbo + giro / 2))
            y += largo / n * sin(deg(rumbo + giro / 2))
            rumbo += giro
            lugares.append((x, y, rumbo))
    return lugares


BAJADA = 75.0
E = suma(P, gira((LARGO, 0), TUERCE))
CIMA_Y = E[1] + 0.7 * (1 - cos(deg(TUERCE)))
RECTO = (CIMA_Y - EJE - 1.05 * (1 - cos(deg(BAJADA)))) / sin(deg(BAJADA))
VUELTA = (("c", 0.7, -TUERCE), ("c", 0.55, -BAJADA), ("r", RECTO), ("c", 0.5, BAJADA))
RAMAL = camino(*E, TUERCE, *VUELTA)
CURVA = 0.6 * sin(deg(TUERCE / 2)) / cos(deg(TUERCE / 2))
DESVIO = camino(-2.5, EJE, 0.0, ("r", P[0] - CURVA + 2.5), ("c", 0.6, TUERCE), ("r", LARGO - CURVA), *VUELTA,
                ("r", 1.2))


def recorre(lugares, s):
    """Punto y rumbo a la distancia `s` del principio de un camino."""
    i = max(0.0, min(len(lugares) - 1.001, s / 0.02))
    n = int(i)
    return mezcla(lugares[n], lugares[n + 1], i - n)


def hasta_x(x, desde=0):
    """Distancia a la que el desvío pasa por primera vez por la x pedida, a partir del punto `desde`."""
    return next(i for i in range(desde, len(DESVIO)) if DESVIO[i][0] >= x) * 0.02


S_0, S_1, S_2 = (hasta_x(x) for x in (-2.3, -1.8, -1.56))
S_G, S_3 = hasta_x(0.14, 90), hasta_x(1.92, 90)


# El coche: avance en la recta o por el desvío, botes y cabeceo ---------------------------------------

AVANCE = por_accion(
    elige=pista((1, -2.3), (22, -2.3), (24, -1.68), (25, -1.72), (29, 1.32), (30, 1.28)),
    duena=pista((33, -2.3), (46, -2.3), (47, -2.33), (50, -1.52), (51, -1.56), (54, -1.56), (55, -1.64), (60, 1.46),
                (62, 1.42)),
    tuerce=pista((65, S_0), (66, S_0 - 0.04), (70, S_1 + 0.03), (72, S_1), (78, S_1), (82, S_2), (91, S_2),
                 (92, S_2 - 0.07), (96, S_G), (97, S_G + 0.16), (101, S_3 + 0.03), (102, S_3)),
    quien=1.38,
)
BOTE = pulsos((16, 18, 0.06), (19, 21, -0.03), (24, 26, 0.03), (29, 31, 0.03), (37, 39, 0.03), (45, 47, 0.04),
              (50, 52, 0.03), (60, 62, 0.04), (72, 74, 0.03), (87, 89, 0.08), (94, 96, 0.03), (101, 103, 0.04),
              (110, 113, 0.06), (121, 124, 0.06), (132, 135, 0.06))
CABECEO = pulsos((22, 24, -4), (23, 26, 5), (25, 28, -4), (28, 31, 5), (46, 49, -4), (49, 52, 4), (54, 58, -4),
                 (58, 62, 6), (65, 69, -4), (69, 72, 5), (91, 95, -5), (95, 98, 4), (99, 103, 5))


def coche(f):
    """(x, y, rumbo) del coche."""
    a = AVANCE(f)
    return recorre(DESVIO, a) if tramo_de(f) == "tuerce" else (a, EJE, 0.0)


def en_coche(p, f):
    x, y, rumbo = coche(f)
    dx, dy = gira((p[0] * GRANDE, p[1] * GRANDE), rumbo)
    return x + dx, y + dy, T + 0.004 + BOTE(f) + p[2] * GRANDE


# El tramo suelto de la carretera ---------------------------------------------------------------------

LOSA_G = por_accion(elige=0.0, duena=0.0, quien=TUERCE,
                    tuerce=pista((77, 0.0), (79, -6.0), (86, TUERCE + 5), (88, TUERCE - 1), (89, TUERCE)))
LOSA_Z = por_accion(elige=0.0, duena=0.0, quien=0.0,
                    tuerce=pista((68, 0.0), (72, 0.24), (74, 0.19), (77, 0.19), (80, 0.25), (84, 0.22), (87, 0.0),
                                 (88, 0.03), (89, 0.0)))
LOSA_I = por_accion(elige=0.0, duena=0.0, quien=0.0,
                    tuerce=pista((68, 0.0), (72, 15.0), (74, 12.0), (84, 11.0), (87, 0.0)))


def en_losa(p, f):
    """De las coordenadas del tramo (origen en su eje de giro, a ras de calzada) a la escena."""
    i = deg(LOSA_I(f))
    x, y = gira((p[0] * cos(i) - p[2] * sin(i), p[1]), LOSA_G(f))
    return P[0] + x, P[1] + y, T + 0.003 + LOSA_Z(f) + p[0] * sin(i) + p[2] * cos(i)


# Las tres garitas: sitio y talla ---------------------------------------------------------------------


def aplasta(a):
    """Claves del brinco que empieza en `a`: se agacha, se estira en el aire y se aplasta al caer."""
    return ((a, 0.0), (a + 2, 0.13), (a + 3, -0.1), (a + 5, -0.06), (a + 6, 0.16), (a + 7, 0.05), (a + 8, -0.04),
            (a + 9, 0.0))


def forma(talla, k):
    return talla * (1 + k / 2), talla * (1 + k / 2), talla * (1 - k)


SALTO = {1: 105, 2: 116, 3: 127}  # pose en que empieza el brinco final de cada garita
ALTURA = {n: pulsos((a + 2, a + 6, 0.34)) for n, a in SALTO.items()}
BLANDA = {n: pista(*aplasta(a)) for n, a in SALTO.items()}

COGIDA = alza(MINI_1, -0.08, -0.06, 0.16)
COGE_1 = pista((12, MINI_1), (13, COGIDA))
VUELO_1 = dict(valores_lanza(13, 16, COGIDA, (*G1, S), 0.72))
SALTITO_1 = pulsos((7, 10, 0.2))
TALLA_1 = pista((6, MINI), (8, MINI * 1.16), (10, MINI), (13, MINI), (16, 1.0))
GOLPE_1 = pista((15, 0.0), (16, 0.16), (17, 0.08), (18, -0.06), (20, 0.0))


def garita1(f):
    """(sitio, talla) de la garita de la conductora: en el expositor, en el aire y en su sitio."""
    if f >= ACCIONES["quien"][0]:
        return (*G1, S + ALTURA[1](f)), forma(1, BLANDA[1](f))
    sitio = VUELO_1.get(f) or (COGE_1(f) if f < 13 else (*G1, S))
    return alza(sitio, 0, 0, SALTITO_1(f)), forma(TALLA_1(f), GOLPE_1(f))


PARED = 0.34  # del centro de una garita a la pared que se empuja
APOYO_2 = 0.54  # donde queda la pared izquierda al posarla; desde ahí crece hacia la derecha
EN_ALTO = 1.05  # base de la garita pequeña, sobre las manos del dueño
PASEO_2 = pista((34, (1.95, 0.28)), (39, (0.12, 0.14)))
ZANCADA = pulsos((34, 36, 0.07))
POSA_2 = dict(valores_lanza(37, 40, (*PASEO_2(37), S + EN_ALTO), (APOYO_2 + PARED * MINI, G2[1], S), 0.12))
TALLA_2 = pista((43, MINI), (44, MINI * 0.9), (45, 1.1), (46, 1.0))
TRECHO = G2[0] - APOYO_2 - PARED
EMPUJE_2 = pista((46, 0.0), (47, -0.02), (49, TRECHO + 0.03), (51, TRECHO))
GOLPE_2 = pista((39, 0.0), (40, 0.14), (41, 0.0), (48, 0.0), (49, 0.08), (51, 0.0))
GOLPE_3 = pista((95, 0.0), (97, 0.07), (99, -0.04), (101, 0.0))


def garita2(f):
    """(sitio, talla) de la garita del dueño: en alto, en la acera y empujada hasta su puerta."""
    if f >= ACCIONES["quien"][0]:
        return (*G2, S + ALTURA[2](f)), forma(1, BLANDA[2](f))
    if f < 37:
        return (*PASEO_2(f), S + EN_ALTO + ZANCADA(f)), forma(MINI, 0)
    s = TALLA_2(f)
    return POSA_2.get(f, (APOYO_2 + PARED * s + EMPUJE_2(f), G2[1], S)), forma(s, GOLPE_2(f))


def garita3(f):
    """(sitio, talla) de la garita del ramal, que bota cuando pasa el coche."""
    return (*G3, S + ALTURA[3](f)), forma(1, GOLPE_3(f) + BLANDA[3](f))


BARRERA = {
    1: por_accion(elige=pista((15, 84.0), (18, 0.0), (19, 7.0), (20, 0.0), *sube(22, 26), *baja(27, 31)), duena=0.0,
                  tuerce=0.0, quien=pista(*sube(107, 113))),
    2: por_accion(elige=0.0, duena=pista(*baja(47, 52)), tuerce=0.0, quien=pista(*sube(118, 124))),
    3: por_accion(elige=0.0, duena=0.0, tuerce=pista(*sube(92, 97), *baja(99, 103)), quien=pista(*sube(129, 135))),
}
# Quien atiende cada garita: giro de la cabeza y brazo (0 caído, 1 saludando).
MIRA_G = {
    1: pista((20, 0.0), (23, -50.0), (26, -20.0), (29, 50.0), (104, 50.0), (105, -30.0), (115, -30.0), (118, 50.0)),
    2: pista((52, 0.0), (55, -60.0), (59, -25.0), (64, -25.0), (105, -50.0), (116, -20.0), (122, 20.0)),
    3: pista((76, -40.0), (80, -10.0), (91, -45.0), (96, -10.0), (100, 45.0), (104, 45.0), (105, -40.0), (115, -40.0),
             (118, 40.0), (127, 40.0), (131, -10.0)),
}
SALUDA_G = {
    1: pista((23, 0.0), (26, 1.0), (27, 0.75), (28, 1.0), (30, 0.0), (106, 0.0), (110, 1.0)),
    2: pista((57, 0.0), (60, 1.0), (61, 0.7), (62, 1.0), (64, 1.0), (65, 0.0), (117, 0.0), (121, 1.0)),
    3: pista((93, 0.0), (96, 1.0), (97, 0.7), (98, 1.0), (102, 0.0), (128, 0.0), (132, 1.0)),
}
TOLDO_2 = por_accion(elige=HIDE, tuerce=HIDE, quien=1.0, duena=pista((47, HIDE), (48, 0.1), (50, 1.22), (51, 1.0)))


# Las personas ----------------------------------------------------------------------------------------


class Guion:
    """Papel de una persona: sitio, rumbo, altura, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, alto, tronco, cabeza, anda, manos):
        self.cuerpo, self.rumbo, self.alto, self.anda, self.manos = cuerpo, rumbo, alto, anda, manos
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def pierna(self, f):
        """Apertura de las piernas en grados: con los pies juntos al empezar y al acabar cada paseo."""
        for a, b in self.anda:
            if a < f < b:
                return 27 * sin(pi * max(1, round((b - a) / 2.5)) * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return S + self.alto(f)

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, hunde = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / K, y / K, (p[2] - self.suelo(f)) / K - CADERA + hunde
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, hunde = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * K, y * K), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - hunde) * K

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el tronco."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        largo = max(hypot(*d), 0.6 * BRAZO)  # entre dos gestos, el brazo no se encoge: la mano da un rodeo
        if a[1:] != b[1:] or a[1] == "c":  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.15 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


CAE_I, CAE_D = (-0.36, -0.08, 0.31), (0.36, -0.08, 0.31)
ATRAS_I, ATRAS_D = (-0.42, 0.14, 0.36), (0.42, 0.14, 0.36)
ARRIBA_I, ARRIBA_D = (-0.4, -0.16, 1.4), (0.4, -0.16, 1.4)
ABRE_I, ABRE_D = (-0.72, -0.2, 1.02), (0.72, -0.2, 1.02)
SALUDA_I, SALUDA_D = (-0.56, -0.28, 1.26), (0.56, -0.28, 1.26)
SENALA, JARRAS, PULGAR = (0.26, -0.62, 0.92), (0.5, -0.1, 0.5), (-0.5, -0.34, 1.2)


def volante(y):
    return lambda f: en_coche((0.155, y, 0.5), f)


def pared(garita, y, z):
    """Un punto de la pared izquierda de una garita, a su talla."""
    def punto(f):
        (x0, y0, z0), (a, b, c) = garita(f)
        return x0 - (PARED + 0.03) * a, y0 + y * b, z0 + z * c
    return punto


def bajos(garita, x):
    """El canto de abajo de una garita que se lleva en alto."""
    def punto(f):
        (x0, y0, z0), (a, b, _) = garita(f)
        return x0 + x * a, y0 - 0.05 * b, z0 - 0.045
    return punto


def canto(x, y):
    """Un punto del borde del tramo suelto."""
    return lambda f: en_losa((x, y, -0.03), f)


VOLANTE_I, VOLANTE_D = volante(-0.1), volante(0.1)
TOCA_1I, TOCA_1D = pared(garita1, -0.16, 0.34), pared(garita1, 0.16, 0.34)
TOCA_2I, TOCA_2D = pared(garita2, 0.16, 0.44), pared(garita2, -0.16, 0.44)
LLEVA_I, LLEVA_D = bajos(garita2, -0.3), bajos(garita2, 0.3)

# La conductora. En el coche, el sitio y el rumbo son los del asiento.
AL_COCHE = (17, 20)
SENTADA = T + 0.085 - S
_BRINCO_C = dict(valores_lanza(*AL_COCHE, (*JUNTO_CASA, 0.0), (-2.3 + GRANDE * ASIENTO, EJE, SENTADA), 0.42))
_ANDA_C = pista((1, (-0.86, 0.5)), (4, (-0.9, 0.48)), (8, (-0.6, 0.76)), (13, (-0.6, 0.76)), (16, JUNTO_CASA))
_ALTO_C = pulsos((7, 9, 0.05), (13, 16, 0.16), (106, 111, 0.3), (112, 114, 0.08), (131, 135, 0.1))


def en_marcha(f):
    return AL_COCHE[1] <= f < ACCIONES["quien"][0]


def cuerpo_c(f):
    if en_marcha(f):
        return en_coche((ASIENTO, 0, 0), f)[:2]
    if tramo_de(f) == "quien":
        return JUNTO_CASA
    return _BRINCO_C[f][:2] if f in _BRINCO_C else _ANDA_C(f)


def alto_c(f):
    if en_marcha(f):
        return SENTADA + BOTE(f)
    return _BRINCO_C[f][2] if f in _BRINCO_C else _ALTO_C(f)


_GIRA_C = por_accion(
    elige=pista((1, 20.0), (4, 74.0), (6, 74.0), (8, 112.0), (13, 112.0), (16, 42.0), (17, 42.0), (20, 90.0)),
    duena=pista((57, 90.0), (60, 118.0)),
    tuerce=pista((97, 90.0), (99, 98.0), (102, -14.0)),
    quien=pista((115, 14.0), (118, 34.0)),
)
CONDUCTORA = Guion(
    cuerpo=cuerpo_c, alto=alto_c,
    rumbo=lambda f: _GIRA_C(f) + (coche(f)[2] if en_marcha(f) else 0.0),
    tronco=((1, (0, 0, 0)), (3, (-6, 0, 0.02)), (6, (10, 0, 0)), (8, (8, 0, 0)), (10, (12, 0, 0)), (11, (12, 0, 0)),
            (12, (18, 0, 0.05)), (14, (-10, 0, 0)), (16, (16, 0, 0.07)), (17, (8, 0, 0.05)), (18, (-4, 0, 0)),
            (20, (4, 0, 0)), (22, (-3, 0, 0)), (24, (9, 0, 0)), (26, (-6, 0, 0)), (29, (9, 0, 0)), (31, (0, 0, 0)),
            (46, (0, 0, 0)), (48, (-6, 0, 0)), (50, (8, 0, 0)), (52, (0, 0, 0)), (55, (-6, 0, 0)), (60, (10, 0, 0)),
            (62, (4, -6, 0)), (64, (4, -6, 0)), (65, (0, 0, 0)), (67, (-5, 0, 0)), (71, (9, 0, 0)), (74, (0, 0, 0)),
            (91, (0, 0, 0)), (93, (-8, 0, 0)), (96, (6, 0, 0)), (99, (-4, 0, 0)), (102, (-8, 0, 0)), (104, (-8, 0, 0)),
            (105, (0, 0, 0)), (107, (14, 0, 0.1)), (109, (-8, 0, 0)), (111, (10, 0, 0.07)), (113, (-3, 6, 0)),
            (115, (0, 6, 0)), (118, (0, 0, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen, de frente).
    cabeza=((1, (0, 0, 0)), (3, (0, 0, 30)), (6, (-6, 0, 12)), (9, (4, 0, -14)), (11, (4, 0, -14)), (14, (-22, 0, 0)),
            (16, (10, 0, 10)), (20, (0, 0, -16)), (23, (0, 0, 30)), (26, (-10, 0, 20)), (29, (0, 0, 0)),
            (32, (0, 0, 0)), (33, (0, 0, -20)), (38, (0, 0, 20)), (44, (-6, 0, 20)), (51, (0, 0, 10)), (58, (0, 0, 10)),
            (60, (-8, 0, 14)), (64, (-8, 0, 14)), (65, (0, 0, 0)), (70, (6, 0, -6)), (74, (-4, 0, 14)),
            (82, (-4, 0, 30)), (88, (0, 0, 10)), (91, (0, 0, 10)), (95, (0, 0, 34)), (98, (0, 0, 20)),
            (102, (-4, 0, -50)), (104, (-4, 0, -50)), (105, (0, 0, 10)), (109, (-12, 0, 0)), (113, (0, 0, 16)),
            (115, (0, 0, 16)), (118, (0, 0, 44)), (126, (0, 0, 44)), (130, (-4, 0, 54))),
    anda=((5, 8), (13, 16)),
    manos={
        -1: ((1, "c", CAE_I), (7, "c", CAE_I), (10, "e", TOCA_1I), (13, "e", TOCA_1I), (15, "c", ARRIBA_I),
             (17, "c", ABRE_I), (18, "c", ARRIBA_I), (20, "e", VOLANTE_I), (57, "e", VOLANTE_I), (59, "c", SALUDA_I),
             (60, "c", (-0.75, -0.24, 1.1)), (61, "c", (-0.48, -0.28, 1.34)), (62, "c", SALUDA_I), (64, "c", SALUDA_I),
             (65, "e", VOLANTE_I), (98, "e", VOLANTE_I), (101, "c", ABRE_I), (104, "c", ABRE_I), (105, "c", CAE_I),
             (107, "c", ATRAS_I), (110, "c", ABRE_I), (113, "c", CAE_I)),
        1: ((1, "c", CAE_D), (3, "c", ATRAS_D), (6, "c", SENALA), (7, "c", SENALA), (10, "e", TOCA_1D),
            (13, "e", TOCA_1D), (15, "c", ARRIBA_D), (17, "c", ABRE_D), (18, "c", ARRIBA_D), (20, "e", VOLANTE_D),
            (98, "e", VOLANTE_D), (101, "c", SALUDA_D), (104, "c", SALUDA_D), (105, "c", CAE_D), (107, "c", ATRAS_D),
            (109, "c", ARRIBA_D), (138, "c", ARRIBA_D)),
    },
)

# El dueño de la tienda.
TRAS_2, JUNTO_2, EN_PUERTA = (1.0, 0.74), (2.44, 0.1), (2.36, 0.28)
SEPARA = 0.42  # de la pared que empuja al centro del cuerpo
_PASO_ATRAS = pista((54, (G2[0] - PARED - SEPARA, 0.14)), (57, TRAS_2))


def cuerpo_d(f):
    if tramo_de(f) == "quien":
        return JUNTO_2
    if tramo_de(f) != "duena":
        return EN_PUERTA
    if f >= 54:
        return _PASO_ATRAS(f)
    return PASEO_2(f) if f < 46 else (APOYO_2 - SEPARA + EMPUJE_2(f), 0.14)


DUENO = Guion(
    cuerpo=cuerpo_d,
    alto=pulsos((28, 30, 0.07), (34, 36, 0.07), (36, 38, 0.07), (44, 46, 0.08), (59, 62, 0.14), (101, 103, 0.05),
                (117, 122, 0.3), (123, 125, 0.08), (131, 135, 0.1)),
    rumbo=por_accion(elige=-40.0, tuerce=-30.0, quien=pista((115, -40.0), (118, -8.0)),
                     duena=pista((33, 0.0), (35, -48.0), (37, -20.0), (39, 84.0), (54, 84.0), (57, 20.0))),
    tronco=((1, (0, 0, 0)), (26, (0, 0, 0)), (29, (8, 0, 0)), (31, (4, 0, 0)), (32, (4, 0, 0)), (33, (0, 0, 0)),
    (36, (-4, 0, 0)),
            (37, (0, 0, 0)), (40, (24, 0, 0.05)), (41, (16, 0, 0.03)), (43, (16, 0, 0.03)), (45, (-8, 0, 0)),
            (46, (14, 0, 0.05)), (48, (32, 0, 0.08)), (49, (22, 0, 0.05)), (51, (6, 0, 0)), (54, (6, 0, 0)),
            (57, (0, 0, 0)), (59, (8, 0, 0.06)), (61, (-5, 6, 0)), (62, (0, 6, 0)), (64, (0, 6, 0)), (65, (0, 0, 0)),
            (72, (0, 0, 0)), (74, (0, 8, 0)), (77, (0, 8, 0)), (83, (0, -8, 0)), (88, (0, 0, 0)), (95, (0, 0, 0)),
            (102, (6, 0, 0)), (104, (6, 0, 0)), (105, (0, 0, 0)), (116, (0, 0, 0)), (118, (14, 0, 0.1)),
            (120, (-8, 0, 0)), (122, (10, 0, 0.07)), (124, (0, -6, 0))),
    cabeza=((1, (0, 0, -30)), (22, (0, 0, -30)), (30, (6, 0, -10)), (32, (6, 0, -10)), (33, (0, 0, 30)),
    (35, (0, 0, -24)),
            (37, (0, 0, 20)), (40, (10, 0, 0)), (41, (4, 0, -30)), (43, (4, 0, -30)), (45, (-16, 0, 0)),
            (48, (4, 0, 0)), (51, (-14, 0, -10)), (54, (-14, 0, -10)), (55, (0, 0, -40)), (57, (0, 0, 0)),
            (61, (-8, 0, 10)), (64, (-8, 0, 10)), (65, (0, 0, -30)), (73, (-6, 0, -40)), (77, (-6, 0, -40)),
            (87, (4, 0, -50)), (91, (4, 0, -50)), (95, (-4, 0, -40)),
            (102, (4, 0, 0)), (104, (4, 0, 0)), (105, (0, 0, -40)), (115, (0, 0, -40)), (120, (-12, 0, 0)),
            (124, (0, 0, -10)), (126, (0, 0, -10)), (130, (-4, 0, -46))),
    anda=((34, 39), (47, 50), (54, 57)),
    manos={
        -1: ((1, "c", CAE_I), (27, "c", CAE_I), (30, "c", SALUDA_I), (32, "c", SALUDA_I), (33, "e", LLEVA_I),
             (37, "e", LLEVA_I), (39, "e", TOCA_2D), (43, "e", TOCA_2D), (44, "c", ABRE_I), (46, "e", TOCA_2D),
             (54, "e", TOCA_2D), (57, "c", CAE_I), (59, "c", (-0.4, -0.3, 0.5)), (61, "c", PULGAR), (64, "c", PULGAR),
             (65, "c", CAE_I), (77, "c", CAE_I), (80, "c", SALUDA_I), (84, "c", SALUDA_I), (88, "c", CAE_I),
             (116, "c", CAE_I), (118, "c", ATRAS_I), (120, "c", ARRIBA_I), (138, "c", ARRIBA_I)),
        1: ((1, "c", CAE_D), (32, "c", CAE_D), (33, "e", LLEVA_D), (37, "e", LLEVA_D), (39, "e", TOCA_2I),
            (43, "e", TOCA_2I), (44, "c", ABRE_D), (46, "e", TOCA_2I), (54, "e", TOCA_2I), (57, "c", CAE_D),
            (116, "c", CAE_D), (118, "c", ATRAS_D), (121, "c", JARRAS), (138, "c", JARRAS)),
    },
)

# La cuadrilla: uno empuja la punta del tramo desde delante; la otra tira desde detrás y se queda al lado.
EMPUJA, TIRA, SUELTA = (1.02, -0.68), (0.62, 0.68), 83
_RETIRA = pista((SUELTA, en_losa((*EMPUJA, 0), SUELTA)[:2]), (88, (0.0, -1.72)))
_RUMBO_E = pista((SUELTA, 190.0 + LOSA_G(SUELTA)), (88, 120.0), (93, 120.0), (99, 60.0))
_RUMBO_T = pista((91, TUERCE), (95, 0.6 * TUERCE))
ESPERA_E, ESPERA_T = (-0.36, 1.22), (-0.9, 1.36)


def cuerpo_e(f):
    if tramo_de(f) == "quien":
        return ESPERA_E
    return en_losa((*EMPUJA, 0), max(65, f))[:2] if f < SUELTA else _RETIRA(f)


def cuerpo_t(f):
    return ESPERA_T if tramo_de(f) == "quien" else en_losa((*TIRA, 0), max(65, f))[:2]


EMPUJON = Guion(
    cuerpo=cuerpo_e, alto=pulsos((84, 86, 0.07), (86, 88, 0.07), (128, 133, 0.28), (134, 136, 0.07)),
    rumbo=por_accion(elige=0.0, duena=0.0, quien=pista((126, 20.0), (129, 0.0)),
                     tuerce=lambda f: 190.0 + LOSA_G(f) if f < SUELTA else _RUMBO_E(f)),
    tronco=((65, (0, 0, 0)), (66, (-6, 0, 0)), (68, (58, 0, 0.12)), (69, (58, 0, 0.12)), (72, (12, 0, 0.0)),
            (74, (20, 0, 0.03)), (77, (20, 0, 0.03)), (79, (4, 0, 0)), (82, (32, 0, 0.03)), (84, (10, 0, 0)),
            (88, (0, 0, 0)), (92, (0, 0, 0)), (95, (-6, 0, 0)), (100, (0, 0, 0)), (105, (0, 0, 0)), (127, (0, 0, 0)),
            (129, (14, 0, 0.1)), (131, (-8, 0, 0)), (133, (10, 0, 0.07)), (135, (0, 0, 0))),
    cabeza=((65, (0, 0, 0)), (68, (-24, 0, 0)), (72, (-6, 0, -20)), (77, (-6, 0, -20)), (82, (-16, 0, 0)),
            (88, (0, 0, 30)), (91, (0, 0, 30)), (96, (-8, 0, 40)), (102, (0, 0, 20)), (104, (0, 0, 20)),
            (105, (0, 0, -40)), (115, (0, 0, -40)), (119, (0, 0, 40)), (126, (0, 0, 40)), (131, (-12, 0, 0)),
            (135, (0, 0, 10))),
    anda=((78, 83), (83, 88)),
    manos={
        -1: ((65, "c", CAE_I), (68, "e", canto(1.2, -0.4)), (SUELTA, "e", canto(1.2, -0.4)), (86, "c", ABRE_I),
             (89, "c", CAE_I), (94, "c", CAE_I), (98, "c", ARRIBA_I), (104, "c", ARRIBA_I), (105, "c", CAE_I),
             (127, "c", CAE_I), (131, "c", ABRE_I), (134, "c", CAE_I)),
        1: ((65, "c", CAE_D), (68, "e", canto(0.86, -0.4)), (SUELTA, "e", canto(0.86, -0.4)), (86, "c", ABRE_D),
            (89, "c", CAE_D), (127, "c", CAE_D), (129, "c", ATRAS_D), (131, "c", ARRIBA_D), (138, "c", ARRIBA_D)),
    },
)
TIRADORA = Guion(
    cuerpo=cuerpo_t, alto=pulsos((88, 90, 0.07), (128, 133, 0.3), (134, 136, 0.06)),
    rumbo=por_accion(elige=0.0, duena=0.0, tuerce=lambda f: LOSA_G(f) if f < 88 else _RUMBO_T(f),
                     quien=pista((126, 20.0), (129, 6.0))),
    tronco=((65, (0, 0, 0)), (66, (-6, 0, 0)), (68, (58, 0, 0.12)), (69, (58, 0, 0.12)), (72, (12, 0, 0)),
            (74, (22, 0, 0.03)), (77, (22, 0, 0.03)), (79, (30, 0, 0.03)), (83, (8, 0, 0)), (86, (34, 0, 0.06)),
            (87, (50, 0, 0.12)), (89, (0, 0, 0)), (127, (0, 0, 0)), (129, (14, 0, 0.1)), (131, (-8, 0, 0)),
            (133, (10, 0, 0.06)), (135, (0, 0, 0))),
    cabeza=((65, (0, 0, 0)), (68, (-30, 0, 0)), (72, (-6, 0, 20)), (77, (-6, 0, 20)), (83, (-4, 0, -20)),
            (87, (-20, 0, 0)), (89, (0, 0, -10)), (91, (0, 0, -10)), (93, (0, 0, -30)), (95, (0, 0, 40)),
            (100, (0, 0, 70)), (104, (0, 0, 70)), (105, (0, 0, -30)), (115, (0, 0, -30)), (119, (0, 0, 40)),
            (126, (0, 0, 40)), (131, (-12, 0, 0)), (135, (0, 0, 14))),
    anda=((78, 86),),
    manos={
        -1: ((65, "c", CAE_I), (68, "e", canto(0.46, 0.4)), (87, "e", canto(0.46, 0.4)), (89, "c", CAE_I),
             (127, "c", CAE_I), (129, "c", ATRAS_I), (131, "c", ARRIBA_I), (138, "c", ARRIBA_I)),
        1: ((65, "c", CAE_D), (68, "e", canto(0.8, 0.4)), (87, "e", canto(0.8, 0.4)), (89, "c", CAE_D),
            (91, "c", CAE_D), (94, "c", ABRE_D), (104, "c", ABRE_D), (105, "c", CAE_D), (127, "c", CAE_D),
            (131, "c", ABRE_D), (134, "c", CAE_D)),
    },
)
REPARTO = dict(conductora=CONDUCTORA, dueno=DUENO, empuja=EMPUJON, tira=TIRADORA)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    ventana = -0.34
    escena = dict(
        garita1=(G1[0], G1[1] + ventana, S + 0.76),
        garita2=(*G2, S + 1.36),
        garita3=(G3[0], G3[1] + ventana, S + 0.76),
        elige=(*G1, S + 1.36),
        duena=(G2[0], G2[1] - 0.47, S + 0.9),
        tuerce=(*E, T + 0.06),
        quien=(*G3, S + 1.66),
        foco=(0.0, 0.0, 1.2),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def chapa(par, contorno, fondo, color, pos=Z, rot=Z, nombre="Chapa", borde=0.012):
    """Pieza plana de un solo contorno (x, y). El borde redondeado crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - borde
    datos.bevel_depth = borde
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def tejadillo(par, pos, ancho, fondo, alto, color, encoge=0.34):
    """Tronco de pirámide de base rectangular."""
    g = group("Tejadillo", par, pos, Z, (ancho, fondo, 1))
    return cyl(g, Z, 1 / sqrt(2), alto, color, 0.014, (0, 0, pi / 4), n=4, top=encoge / sqrt(2))


def hacer_toldo(par, ancho, franjas, pos):
    """Toldo violeta de franjas crema, con faldón ondulado. Se despliega desde la pared (y = 0) hacia delante."""
    g = group("Toldo", par, pos)
    fondo, caida = 0.26, 0.19
    largo, giro = hypot(fondo, caida), atan2(caida, fondo)
    box(g, (0, -fondo / 2, -caida / 2), (ancho, largo, 0.03), VIOLETA, 0.01, (giro, 0, 0))
    paso = ancho / (2 * franjas + 1)
    for i in range(franjas):
        box(g, ((2 * i + 1 - franjas) * paso, -fondo / 2, -caida / 2), (paso, largo + 0.01, 0.042), CREMA, 0.008,
            (giro, 0, 0))
    onda = [(-ancho / 2, 0.02), (ancho / 2, 0.02)]
    for i in range(2 * franjas + 1):  # un festón por franja, de derecha a izquierda
        x = ancho / 2 - (i + 0.5) * paso
        onda += [(x + paso / 2 * cos(pi * j / 8), -0.05 - paso * 0.36 * sin(pi * j / 8)) for j in range(9)]
    chapa(g, onda, 0.026, VIOLETA_2, (0, -fondo - 0.004, -caida), FRONT, "Faldón", 0.006)
    cyl(g, (0, 0, 0.012), 0.026, ancho + 0.03, brass(), 0.008, EJE_X, n=20)
    return g


def hacer_garita(escena, n, garita, color):
    """Cabina turquesa con tejadillo de latón, quien la atiende, su barrera y el aro que luce al final."""
    ve = group("Garita a la vista", escena)
    g = group("Garita", ve)
    box(g, (0, 0, 0.035), (0.74, 0.64, 0.07), brass(), 0.018)
    box(g, (0, 0, 0.3), (0.66, 0.56, 0.49), TURQUESA, 0.045)
    box(g, (0, -0.276, 0.27), (0.48, 0.03, 0.28), TURQUESA_3, 0.012)
    box(g, (-0.326, 0, 0.27), (0.03, 0.36, 0.28), TURQUESA_3, 0.012)
    box(g, (0, 0, 0.472), (0.672, 0.572, 0.028), brass(), 0.008)
    box(g, (0, -0.02, 0.566), (0.75, 0.66, 0.05), PORCELANA, 0.018)
    for x in (-0.295, 0.295):
        box(g, (x, -0.245, 0.79), (0.06, 0.06, 0.42), TURQUESA, 0.014)
    box(g, (0, 0.25, 0.79), (0.64, 0.04, 0.42), NIEBLA, 0.006)
    box(g, (0, 0, 1.015), (0.78, 0.68, 0.075), TURQUESA, 0.024)
    tejadillo(g, (0, 0, 1.155), 0.84, 0.74, 0.21, brass())
    ball(g, (0, 0, 1.295), 0.06, TURQUESA_2, n=20)
    # Quien la atiende.
    p = group("Quien atiende", g, (0.02, -0.03, 0.59))
    cyl(p, (0, 0, 0.07), 0.15, 0.2, TURQUESA_2, 0.05, n=28, top=0.11)
    box(p, (0, -0.126, 0.075), (0.05, 0.03, 0.13), CREMA, 0.008, (deg(-10), 0, 0))
    c = group("Cabeza", p, (0, 0, 0.17))
    ball(c, (0, 0, 0.075), (0.1, 0.097, 0.108), PIEL_G, n=20)
    ball(c, (0, 0.028, 0.096), (0.107, 0.09, 0.098), "#231f26", n=20)
    for s in (-1, 1):
        ball(c, (s * 0.037, -0.092, 0.078), (0.012, 0.008, 0.016), ink, n=10)
    b = group("Brazo", p, (-0.13, -0.06, 0.12))
    cyl(b, (0, 0, -0.1), 0.034, 0.2, CREMA, 0.012, n=16)
    ball(b, (0, 0, -0.22), 0.045, PIEL_G, n=14)
    saluda, mira = SALUDA_G[n], MIRA_G[n]
    graba(b, GIRO, lambda f: (deg(-38 - 64 * saluda(f)), deg(26 * saluda(f)), 0))
    graba(c, GIRO, lambda f: (deg(4), 0, deg(mira(f))))
    # La barrera cierra el paso hacia la cámara.
    box(g, (0.43, -0.2, 0.3), (0.1, 0.13, 0.6), TURQUESA_2, 0.022)
    box(g, (0.43, -0.2, 0.61), (0.13, 0.16, 0.035), brass(), 0.01)
    a = group("Barrera", g, (0.505, -0.2, 0.5))
    cyl(a, (-0.006, 0, 0), 0.055, 0.066, brass(), 0.012, EJE_X, n=24)
    box(a, (0, -0.4, 0), (0.044, 0.9, 0.07), PORCELANA, 0.014)
    for i in range(3):
        box(a, (0, -0.22 - 0.24 * i, 0), (0.051, 0.12, 0.077), TURQUESA, 0.014)
    box(a, (0, 0.11, 0), (0.07, 0.13, 0.12), CARA, 0.02)
    giro = BARRERA[n]
    graba(a, GIRO, lambda f: (deg(-giro(f)), 0, 0))
    graba(g, "location", lambda f: garita(f)[0])
    graba(g, "scale", lambda f: garita(f)[1])
    # El aro: sale del tejadillo, se pasa de talla y queda flotando.
    h = group("Aro", ve)
    ring(h, Z, 0.34, 0.042, lit(color, 1.0))
    ring(h, Z, 0.262, 0.012, PORCELANA)
    sitio, a0 = (G1, G2, G3)[n - 1], SALTO[n]
    talla = pista((a0 + 2, HIDE), (a0 + 3, 0.3), (a0 + 5, 1.18), (a0 + 7, 0.96), (a0 + 8, 1.0))
    alto = pista((a0 + 2, S + 1.2), (a0 + 5, S + 1.9), (a0 + 7, S + 1.62), (a0 + 9, S + 1.66))
    meneo = temblor((a0 + 3, a0 + 9))
    graba(h, "location", lambda f: (*sitio, alto(f)))
    graba(h, "scale", lambda f: (talla(f),) * 3)
    graba(h, GIRO, lambda f: (deg(24), deg(22 * meneo(f)), 0))
    return ve, g


def corte(y):
    return sqrt(RADIO * RADIO - y * y)


def hacer_carretera(escena):
    """Campo de trigo con surcos, la recta en dos tramos fijos, el lecho del tramo suelto y sus bordillos."""
    cyl(escena, (0, 0, S - 0.006), RADIO + 0.02, 0.012, TRIGO, 0.004, n=112)
    for i, y in enumerate((-2.66, -2.3, -1.94, -1.55, 1.9, 2.3, 2.66)):
        x = corte(y) - 0.12
        line(escena, [(-x, y, S), (x, y, S)], 0.016, TRIGO_2 if i % 2 else TRIGO_3, "Surco")
    y0, y1, fin = EJE - MEDIO, EJE + MEDIO, P[0] + LARGO + 0.012
    cantos = [y0 + 2 * MEDIO * i / 8 for i in range(9)]
    medio, alto = (T + S - 0.006) / 2, T - S + 0.006
    izquierda = [(P[0], y1), *((0.02 - corte(y), y) for y in reversed(cantos)), (P[0], y0)]
    derecha = [(fin, y0), *((corte(y) - 0.02, y) for y in cantos), (fin, y1)]
    for contorno in (izquierda, derecha):
        chapa(escena, contorno, alto, PIZARRA, (0, 0, medio), nombre="Recta", borde=0.01)
    enteros = group("Bordillos sin ramal", escena)
    visible(enteros, (1, 64))
    for par, y, a, b in ((escena, y0 - 0.02, -2.68, P[0] - 0.05), (escena, y0 - 0.02, fin + 0.04, 2.68),
                         (escena, y1 + 0.02, -2.68, -1.27), (enteros, y1 + 0.02, -1.26, P[0] - 0.05),
                         (escena, y1 + 0.02, fin + 0.04, BOCA[0]), (enteros, y1 + 0.02, BOCA[0] + 0.01, BOCA[1] - 0.01),
                         (escena, y1 + 0.02, BOCA[1], 2.68)):
        box(par, ((a + b) / 2, y, S + 0.04), (b - a, 0.06, 0.1), PORCELANA, 0.016)
    for x in (-2.55, -2.08, -1.61, 0.6, 1.07, 1.54, 2.01, 2.48):
        box(escena, (x, EJE, T + 0.002), (0.26, 0.05, 0.012), CREMA, 0.004)
    box(escena, (P[0] + LARGO / 2, EJE, S + 0.001), (LARGO - 0.02, 2 * MEDIO + 0.05, 0.012), TIERRA, 0.004)
    for x, y, r in ((-0.55, -0.85, 0.05), (-0.2, -0.55, 0.035), (0.04, -0.9, 0.04)):
        ball(escena, (x, y, S + 0.008), (r, r * 0.8, r * 0.45), TRIGO_2, n=12)
    cyl(escena, (*P, T - 0.033), MEDIO, 0.06, PIZARRA_2, 0.008, n=64)


def hacer_tramo(escena):
    """El tramo suelto: losa con bordillos, trazos, dos placas de latón y el perno sobre el que gira."""
    g = group("Tramo suelto", escena)
    box(g, (LARGO / 2, 0, -0.0325), (LARGO - 0.016, 2 * MEDIO - 0.01, 0.065), PIZARRA, 0.01)
    for s in (-1, 1):
        box(g, (LARGO / 2 + 0.03, s * (MEDIO + 0.015), -0.008), (LARGO - 0.12, 0.055, 0.09), PORCELANA, 0.016)
        box(g, (LARGO - 0.1, s * (MEDIO - 0.1), 0.001), (0.12, 0.12, 0.012), brass(), 0.004)
    for x in (0.4, 0.84):
        box(g, (x, 0, 0.001), (0.26, 0.05, 0.012), CREMA, 0.004)
    cyl(g, (0.1, 0, 0.004), 0.1, 0.02, brass(), 0.006, n=36)
    graba(g, "location", lambda f: (*P, T + 0.003 + LOSA_Z(f)))
    graba(g, GIRO, lambda f: (0, deg(-LOSA_I(f)), deg(LOSA_G(f))))


def orilla(lado, lejos):
    """Borde del ramal: el camino desplazado hacia la izquierda (1) o la derecha (-1) de la marcha."""
    return [(x - lado * lejos * sin(deg(r)), y + lado * lejos * cos(deg(r))) for x, y, r in RAMAL[::4]]


def hacer_ramal(escena):
    """El ramal, solo en las dos últimas acciones: sale de la punta del tramo girado y vuelve a la recta."""
    g = group("Ramal", escena)
    alto = T - S + 0.002
    chapa(g, orilla(1, MEDIO_R) + orilla(-1, MEDIO_R)[::-1], alto, PIZARRA_2, (0, 0, S - 0.006 + alto / 2),
          nombre="Ramal", borde=0.008)
    cyl(g, (*E, T - 0.04), MEDIO_R + 0.02, 0.06, PIZARRA_2, 0.008, n=56)
    for lado in (1, -1):
        borde = [(x, y, T - 0.002) for x, y in orilla(lado, MEDIO_R) if y > EJE + MEDIO + 0.06]
        line(g, borde, 0.028, PORCELANA, "Bordillo")
    for s in (0.3, 0.72, 1.14, 1.56):
        x, y, r = recorre(RAMAL, s)
        box(g, (x, y, T + 0.001), (0.22, 0.045, 0.012), CREMA, 0.004, (0, 0, deg(r)))
    visible(g, (65, FIN))


def hacer_valla(escena):
    """Valla de obra a rayas que cae al otro lado del hueco: por la recta ya no se pasa."""
    ve = group("Valla a la vista", escena)
    g = group("Valla", ve, Z, (0, 0, deg(38)))
    for s in (-1, 1):
        box(g, (s * 0.24, 0, 0.2), (0.045, 0.045, 0.4), CARA, 0.01)
        box(g, (s * 0.24, 0, 0.018), (0.06, 0.26, 0.035), CARA, 0.01)
        ball(g, (s * 0.24, -0.01, 0.46), 0.05, lit(AMBAR, 1.0), n=16)
    box(g, (0, -0.03, 0.34), (0.62, 0.035, 0.15), PORCELANA, 0.014)
    for i in range(3):
        box(g, (-0.2 + 0.2 * i, -0.03, 0.34), (0.09, 0.043, 0.157), AMBAR, 0.012)
    golpe = pista((86, 0.0), (87, 0.16), (88, -0.05), (89, 0.0))
    graba(g, "location", lambda f: (*VALLA, T + 1.3 * (1 - min(1, max(0, f - 83) / 4) ** 2)))
    graba(g, "scale", lambda f: forma(1, golpe(f)))
    visible(ve, (84, FIN))


def hacer_casa(escena):
    """La casa de la conductora: hastial claro de una pieza, tejado azul, puerta cian, ventana y chimenea."""
    g = group("Casa", escena, (*CASA, S))
    m, h, c, fondo = 0.5, 0.95, 1.42, 0.76
    chapa(g, [(-m, 0.0), (m, 0.0), (m, h), (0, c), (-m, h)], fondo, PORCELANA, Z, FRONT, "Hastial", 0.02)
    box(g, (0, 0, 0.05), (2 * m + 0.08, fondo + 0.08, 0.1), AZUL_2, 0.02)
    a = atan2(c - h, m)
    largo = hypot(m, c - h) + 0.14
    lejos = largo / 2 - 0.02
    for s in (-1, 1):
        x, z = s * lejos * cos(a), c + 0.055 - lejos * sin(a)
        box(g, (x, 0, z), (largo, fondo + 0.14, 0.07), AZUL, 0.02, (0, s * a, 0))
        box(g, (x, -fondo / 2 - 0.06, z - 0.005), (largo - 0.02, 0.035, 0.1), CREMA, 0.012, (0, s * a, 0))
    cyl(g, (0, 0, c + 0.07), 0.05, fondo + 0.16, AZUL_2, 0.014, FRONT, n=24)
    box(g, (0.28, 0.14, 1.5), (0.17, 0.17, 0.5), CREMA, 0.02)
    box(g, (0.28, 0.14, 1.76), (0.23, 0.23, 0.06), AZUL_2, 0.016)
    y = -fondo / 2
    box(g, (-0.2, y - 0.01, 0.46), (0.36, 0.05, 0.74), CREMA, 0.014)
    box(g, (-0.2, y - 0.03, 0.44), (0.28, 0.04, 0.68), CIAN_2, 0.014)
    ball(g, (-0.1, y - 0.06, 0.42), 0.024, brass(), n=12)
    box(g, (0.22, y - 0.01, 0.6), (0.32, 0.05, 0.34), CREMA, 0.014)
    box(g, (0.22, y - 0.03, 0.6), (0.25, 0.03, 0.27), lit(VIDRIO, 0.5), 0.008)
    box(g, (0.22, y - 0.046, 0.6), (0.025, 0.02, 0.27), CREMA, 0.006)
    box(g, (0.22, y - 0.08, 0.4), (0.36, 0.11, 0.08), MADERA, 0.016)
    for i in range(3):
        ball(g, (0.11 + 0.11 * i, y - 0.08, 0.465), 0.05, HOJA_2 if i == 1 else HOJA, n=14)
    ring(g, (0, y - 0.012, 1.13), 0.085, 0.018, AZUL_2, rot=FRONT)
    bota = pista((15, 0.0), (16, 0.05), (18, -0.03), (20, 0.0), (110, 0.0), (111, 0.04), (112, -0.02), (114, 0.0))
    graba(g, "scale", lambda f: forma(1, bota(f)))


def hacer_tienda(escena):
    """La tienda: bloque crema alto con cornisa, escaparate, puerta, bolsa de la compra y toldo violeta."""
    g = group("Tienda", escena, (*TIENDA, S))
    ancho, fondo, alto = 1.22, 0.78, 1.95
    y = -fondo / 2
    box(g, (0, 0, alto / 2), (ancho, fondo, alto), CREMA, 0.03)
    box(g, (0, 0, 0.05), (ancho + 0.05, fondo + 0.05, 0.1), VIOLETA_2, 0.02)
    box(g, (0, 0, alto + 0.03), (ancho + 0.1, fondo + 0.1, 0.1), VIOLETA, 0.03)
    box(g, (0, 0, alto + 0.1), (ancho - 0.06, fondo - 0.06, 0.06), PORCELANA, 0.018)
    cyl(g, (0, y + 0.07, alto + 0.36), 0.25, 0.07, VIOLETA, 0.018, FRONT, n=48)
    ring(g, (0, y + 0.034, alto + 0.36), 0.215, 0.012, brass(), rot=FRONT)
    box(g, (0, y + 0.03, alto + 0.32), (0.19, 0.04, 0.16), CREMA, 0.016)
    ring(g, (0, y + 0.02, alto + 0.4), 0.05, 0.013, CREMA, a0=0, a1=pi, rot=FRONT)
    box(g, (0.33, y - 0.012, 0.52), (0.38, 0.04, 0.94), VIOLETA_2, 0.014)
    box(g, (0.33, y - 0.03, 0.56), (0.29, 0.03, 0.74), lit(VIDRIO, 0.4), 0.01)
    ball(g, (0.22, y - 0.06, 0.5), 0.026, brass(), n=12)
    box(g, (-0.22, y - 0.012, 0.7), (0.6, 0.04, 0.58), VIOLETA_2, 0.014)
    box(g, (-0.22, y - 0.03, 0.7), (0.52, 0.03, 0.5), lit(VIDRIO, 0.4), 0.01)
    for x, talla, color in ((-0.38, 0.22, LILA), (-0.22, 0.3, MARFIL), (-0.06, 0.18, AZUL)):
        box(g, (x, y - 0.045, 0.47 + talla / 2), (0.12, 0.03, talla), color, 0.01)
    hacer_toldo(g, 1.24, 4, (0, y, 1.69))


def hacer_expositor(escena):
    """Letrero de madera con una balda y tres garitas pequeñas; la turquesa es la que se llevará."""
    ve = group("Expositor a la vista", escena)
    g = group("Expositor", ve, (*EXPOSITOR, S))
    for s in (-1, 1):
        box(g, (s * 0.72, 0.05, 0.85), (0.08, 0.08, 1.7), MADERA_2, 0.016)
    box(g, (0, 0, 1.13), (1.62, 0.06, 1.06), MADERA, 0.024)
    box(g, (0, -0.03, 1.13), (1.48, 0.03, 0.92), MARFIL, 0.014)
    tejadillo(g, (0, 0, 1.73), 1.8, 0.34, 0.16, MADERA_2, 0.8)
    box(g, (0, -0.24, BALDA - 0.025), (1.56, 0.44, 0.05), MADERA, 0.016)
    for x in (-0.5, 0.0, 0.5):  # un fondo redondo detrás de cada una
        cyl(g, (x, -0.048, 1.3), 0.2, 0.02, TRIGO_3, 0.006, FRONT, n=40)
    meneo = temblor((2, 9), (12, 20))
    graba(g, GIRO, lambda f: (0, deg(3 * meneo(f)), 0))
    for x, color, tejado, a in ((0.35, CREMA, GRIS, 3), (0.85, AZUL, AZUL_2, 5)):
        m = group("Garita pequeña", ve, Z, Z, MINI)
        box(m, (0, 0, 0.3), (0.68, 0.58, 0.6), color, 0.05)
        box(m, (0, 0, 0.78), (0.54, 0.46, 0.4), CARA, 0.02)
        for s in (-1, 1):
            box(m, (s * 0.29, -0.24, 0.78), (0.07, 0.07, 0.42), color, 0.014)
        box(m, (0, 0, 0.6), (0.75, 0.65, 0.05), PORCELANA, 0.016)
        tejadillo(m, (0, 0, 1.1), 0.84, 0.74, 0.26, tejado)
        brinca, baila = pulsos((a, a + 4, 0.22), (11, 14, 0.08)), temblor((a, a + 6), (13, 20))
        graba(m, "location", lambda f, x=x, v=brinca: (x, MINI_1[1], MINI_1[2] + v(f)))
        graba(m, GIRO, lambda f, v=baila: (0, 0, deg(24 * v(f))))
    visible(ve, (1, 32))


def hacer_coche(escena):
    """Descapotable cian de cantos redondos, morro hacia +x y origen en el suelo."""
    raiz = group("Coche", escena, Z, Z, GRANDE)
    c = group("Carrocería", raiz)
    box(c, (0, 0, 0.135), (0.88, 0.5, 0.08), CARA, 0.02)
    box(c, (0, 0, 0.27), (1.0, 0.58, 0.24), CIAN, 0.1, seg=5)
    box(c, (0.335, 0, 0.385), (0.3, 0.5, 0.13), CIAN, 0.06, seg=5)
    box(c, (-0.36, 0, 0.395), (0.24, 0.5, 0.15), CIAN, 0.065, seg=5)
    for s in (-1, 1):
        box(c, (-0.02, s * 0.252, 0.4), (0.52, 0.06, 0.11), CIAN, 0.026)
        cyl(c, (0.478, s * 0.175, 0.3), 0.068, 0.05, brass(rims), 0.012, EJE_X, n=28)
        cyl(c, (0.494, s * 0.175, 0.3), 0.052, 0.035, lit(CREMA, 1.2), 0.01, EJE_X, n=28)
        box(c, (-0.497, s * 0.19, 0.3), (0.03, 0.1, 0.07), lit(GRANATE, 0.8), 0.01)
        box(c, (s * 0.485, 0, 0.19), (0.06, 0.56, 0.07), PORCELANA, 0.024)
    box(c, (-0.02, 0, 0.385), (0.46, 0.45, 0.03), CARA, 0.008)
    box(c, (-0.235, 0, 0.49), (0.07, 0.42, 0.2), MARFIL, 0.03, (0, deg(-10), 0))
    box(c, (0, 0, 0.262), (1.008, 0.588, 0.036), PORCELANA, 0.014)
    box(c, (-0.06, -0.294, 0.335), (0.09, 0.016, 0.022), brass(), 0.006)
    box(c, (0.34, 0, 0.45), (0.2, 0.05, 0.014), PORCELANA, 0.005)
    box(c, (0.225, 0, 0.525), (0.02, 0.44, 0.15), lit(VIDRIO, 0.3), 0.008, (0, deg(-20), 0))
    box(c, (0.197, 0, 0.604), (0.03, 0.47, 0.026), brass(rims), 0.01, (0, deg(-20), 0))
    ring(c, (0.15, 0, 0.5), 0.085, 0.014, CARA, rot=(0, deg(-62), 0))
    for x in (-0.29, 0.3):
        ring(c, (x, -0.291, 0.15), 0.165, 0.02, CIAN_2, a0=0, a1=pi, rot=FRONT)
        e = group("Eje", raiz, (x, 0, 0.145))
        for s in (-1, 1):
            cyl(e, (0, s * 0.265, 0), 0.145, 0.11, GOMA, 0.025, FRONT, n=36)
        cyl(e, (0, -0.32, 0), 0.09, 0.014, brass(rims), 0.004, FRONT, n=28)
        for i in range(2):
            box(e, (0, -0.33 - 0.003 * i, 0), (0.15, 0.012, 0.03), PORCELANA, 0.004, (0, i * pi / 2, 0))
        graba(e, GIRO, lambda f: (0, AVANCE(f) / (0.145 * GRANDE), 0))
    graba(raiz, "location", lambda f: (*coche(f)[:2], T + 0.004))
    graba(raiz, GIRO, lambda f: (0, 0, deg(coche(f)[2])))
    graba(c, "location", lambda f: (0, 0, BOTE(f) / GRANDE + 0.3 * abs(sin(deg(CABECEO(f))))))
    graba(c, GIRO, lambda f: (0, deg(CABECEO(f)), 0))


def hacer_persona(escena, guion, nombre, ropa, mangas, pelo, piel):
    """Persona que sigue su guion. Devuelve el tronco, la cabeza y las piernas, para vestirla."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, K)
    piernas = group("Piernas", c)
    for s in (-1, 1):
        p = group("Pierna", piernas, (s * 0.105, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.035, n=28, top=0.1)
        box(p, (0, -0.04, -0.438), (0.16, 0.26, 0.084), ink, 0.034)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.pierna(f)), 0, 0))
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.21), 0.215, 0.48, ropa, 0.08, n=40, top=0.2)
    cyl(t, (0, 0, 0.48), 0.082, 0.1, piel, n=24)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.096, mangas, n=20)
        cyl(b, (0, 0, -0.25), 0.068, 0.48, mangas, 0.018, n=24, top=0.09)
        cyl(b, (0, 0, -0.47), 0.076, 0.045, CREMA, 0.012, n=24)
        ball(b, (0, 0, -BRAZO), 0.084, piel, n=20)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.16), (0.19, 0.182, 0.2), piel)
    ball(n, (0, 0.05, 0.205), (0.202, 0.17, 0.185), pelo)
    ball(n, (0, -0.184, 0.125), (0.027, 0.025, 0.028), piel, n=12)
    for s in (-1, 1):
        ball(n, (s * 0.072, -0.17, 0.165), (0.021, 0.013, 0.029), ink, n=12)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return t, n, piernas


def hacer_conductora(escena):
    """Chaqueta azul gris, pañuelo crema y coleta cobriza. Sentada en el coche, las piernas no se ven."""
    cobre = "#8a4a2b"
    t, n, piernas = hacer_persona(escena, CONDUCTORA, "Conductora", AZUL, AZUL, cobre, PIEL_1)
    cyl(t, (0, 0, 0.44), 0.125, 0.07, CREMA, 0.025, n=28)
    box(t, (0.05, -0.2, 0.34), (0.075, 0.035, 0.2), CREMA, 0.014, (deg(-4), 0, deg(8)))
    box(t, (0, -0.212, 0.13), (0.024, 0.02, 0.26), brass(rims), 0.006)
    ball(n, (0, 0.21, 0.27), (0.085, 0.08, 0.085), cobre, n=18)
    cola = group("Coleta", n, (0, 0.26, 0.26))
    ball(cola, (0, 0.07, -0.13), (0.075, 0.07, 0.17), cobre, n=18)
    vuela = pista((13, 0.0), (15, 46.0), (17, 0.0), (18, 50.0), (20, 0.0), (22, 0.0), (24, 30.0), (25, 0.0), (27, 60.0),
                  (30, 0.0), (54, 0.0), (57, 60.0), (62, 0.0), (91, 0.0), (94, 60.0), (97, 20.0), (99, 56.0),
                  (102, 0.0), (105, 0.0), (108, -10.0), (110, 64.0), (113, 0.0))
    graba(cola, GIRO, lambda f: (deg(vuela(f)), 0, 0))
    visible(piernas, (1, AL_COCHE[1] - 1), (105, FIN))


def hacer_dueno(escena):
    """Camisa crema, delantal violeta, pelo gris y bigote; con el pulgar que levanta al ver parar el coche."""
    cana = "#8c8f99"
    t, n, _ = hacer_persona(escena, DUENO, "Dueño de la tienda", CREMA, CREMA, cana, PIEL_2)
    box(t, (0, -0.196, 0.12), (0.27, 0.05, 0.42), VIOLETA, 0.02, (deg(-2), 0, 0))
    cyl(t, (0, 0, 0.06), 0.222, 0.045, VIOLETA_2, 0.012, n=36)
    for s in (-1, 1):
        ball(n, (s * 0.045, -0.176, 0.092), (0.055, 0.024, 0.022), cana, n=14)
    u = group("Pulgar", escena)
    ball(u, Z, (0.084, 0.078, 0.078), PIEL_2, n=20)
    cyl(u, (0.045, -0.02, 0.085), 0.047, 0.13, PIEL_2, 0.04, (0, deg(-14), 0), n=20)
    for i in range(3):
        box(u, (0.0, -0.064, 0.037 - 0.039 * i), (0.14, 0.044, 0.035), PIEL_2, 0.015)
    crece = pista((59, HIDE), (60, 0.8), (61, 1.25), (62, 1.1), (64, 1.1), (65, HIDE))
    graba(u, "scale", lambda f: (crece(f),) * 3)
    graba(u, "location", lambda f: DUENO.a_la_escena(DUENO.mano(-1, f), f))


def hacer_cuadrilla(escena):
    """Dos personas de chaleco ámbar con bandas claras y casco."""
    ve = group("Cuadrilla a la vista", escena)
    for guion, nombre, pelo, piel, mangas in ((EMPUJON, "Quien empuja", "#2b2530", PIEL_3, AZUL_2),
                                              (TIRADORA, "Quien tira", "#6b3d24", PIEL_1, GRIS)):
        t, n, _ = hacer_persona(ve, guion, nombre, AMBAR, mangas, pelo, piel)
        for z, r in ((0.09, 0.219), (0.27, 0.212)):
            cyl(t, (0, 0, z), r, 0.05, CREMA, 0.01, n=36)
        box(t, (0, -0.206, 0.2), (0.022, 0.024, 0.34), AMBAR_2, 0.006)
        ball(n, (0, 0.012, 0.25), (0.212, 0.205, 0.15), CREMA)
        cyl(n, (0, -0.02, 0.25), 0.232, 0.026, CREMA, 0.01, n=36)
        box(n, (0, 0.012, 0.335), (0.05, 0.34, 0.14), AMBAR, 0.025)
    visible(ve, (65, FIN))


VIENTO = temblor((3, 10), (14, 20), (24, 31), (35, 41), (44, 52), (55, 63), (67, 75), (79, 88), (93, 102), (107, 114),
                 (118, 125), (129, 137))


def hacer_paisaje(escena):
    """Chopos altos al fondo; gavillas, una bala de paja y un pájaro delante."""
    for x, y, alto, r in ((-0.98, 2.3, 2.8, 0.3), (-0.42, 2.52, 2.35, 0.25), (1.06, 2.34, 2.62, 0.28),
                          (-1.95, 1.98, 1.75, 0.23)):
        g = group("Chopo", escena, (x, y, S))
        cyl(g, (0, 0, 0.3), 0.05, 0.62, MADERA_2, 0.012, n=16)
        ball(g, (0, 0, 0.3 + alto * 0.36), (r, r, alto * 0.3), HOJA, n=28)
        ball(g, (r * 0.18, -r * 0.3, 0.3 + alto * 0.58), (r * 0.72, r * 0.72, alto * 0.3), HOJA_2, n=28)
        graba(g, GIRO, lambda f: (0, deg(4 * VIENTO(f)), 0))
    for x, y, k in ((-2.02, -1.72, 1.0), (-1.55, -2.08, 0.85), (1.72, -2.0, 1.0), (2.2, -1.6, 0.9)):
        g = group("Gavilla", escena, (x, y, S), Z, k)
        cyl(g, (0, 0, 0.15), 0.17, 0.3, TRIGO_2, 0.014, n=20, top=0.085)
        cyl(g, (0, 0, 0.41), 0.085, 0.26, TRIGO_3, 0.014, n=20, top=0.2)
        cyl(g, (0, 0, 0.29), 0.1, 0.05, MADERA_2, 0.014, n=20)
        ball(g, (0, 0, 0.53), (0.17, 0.17, 0.11), TRIGO_2, n=18)
        graba(g, GIRO, lambda f: (0, deg(9 * VIENTO(f)), 0))
    bx, by = -0.62, -2.34
    cyl(escena, (bx, by, S + 0.235), 0.24, 0.46, TRIGO_2, 0.03, EJE_X, n=40)
    for r in (0.1, 0.17):
        ring(escena, (bx + 0.232, by, S + 0.235), r, 0.012, TRIGO_3, rot=EJE_X)
    for x in (-0.12, 0.12):
        cyl(escena, (bx + x, by, S + 0.235), 0.245, 0.03, MADERA_2, 0.006, EJE_X, n=40)
    p = group("Pájaro", escena)
    ball(p, (0, 0, 0.1), (0.13, 0.095, 0.1), AZUL_2, n=18)
    ball(p, (0.1, 0, 0.2), 0.07, AZUL_2, n=18)
    ball(p, (0.02, 0, 0.065), (0.11, 0.08, 0.07), CREMA, n=18)
    cyl(p, (0.185, 0, 0.195), 0.024, 0.07, AMBAR, 0.003, EJE_X, n=12, top=0.004)
    box(p, (-0.15, 0, 0.12), (0.14, 0.07, 0.024), AZUL, 0.008, (0, deg(18), 0))
    ball(p, (0.13, -0.06, 0.215), 0.013, ink, n=10)
    salta = pulsos((5, 8, 0.12), (15, 19, 0.3), (27, 30, 0.1), (43, 46, 0.16), (48, 51, 0.1), (59, 62, 0.14),
                   (70, 73, 0.12), (86, 89, 0.3), (98, 101, 0.12), (110, 113, 0.18), (121, 124, 0.18), (133, 136, 0.18))
    mira = por_accion(elige=pista((16, 30.0), (20, 110.0), (26, 110.0), (30, 40.0)),
                      duena=pista((41, 20.0), (44, 60.0), (51, 130.0), (54, 130.0), (61, 40.0)),
                      tuerce=pista((87, 60.0), (91, 120.0), (98, 120.0), (101, 20.0)),
                      quien=pista((111, 130.0), (114, 60.0), (122, 60.0), (125, 80.0)))
    graba(p, "location", lambda f: (bx, by, S + 0.48 + salta(f)))
    graba(p, GIRO, lambda f: (0, 0, deg(mira(f))))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_carretera(escena)
    hacer_tramo(escena)
    hacer_ramal(escena)
    hacer_valla(escena)
    hacer_paisaje(escena)
    hacer_casa(escena)
    hacer_tienda(escena)
    hacer_expositor(escena)
    ve, _ = hacer_garita(escena, 1, garita1, CIAN)
    visible(ve, (1, 32), (105, FIN))
    ve, g = hacer_garita(escena, 2, garita2, VIOLETA)
    visible(ve, (33, 64), (105, FIN))
    toldo = hacer_toldo(g, 0.78, 2, (0, -0.345, 0.985))
    graba(toldo, "scale", lambda f: (TOLDO_2(f),) * 3)
    ve, _ = hacer_garita(escena, 3, garita3, AMBAR)
    visible(ve, (65, FIN))
    hacer_coche(escena)
    hacer_conductora(escena)
    hacer_dueno(escena)
    hacer_cuadrilla(escena)
    return dict(ACCIONES)
