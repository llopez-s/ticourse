"""Los porteadores: un tubo de correo con dos anillas pasa de mano en mano, y cada una manda en un tramo.

Una pista curva azul acero con cuatro puestos: la garita de entrada, con un brazo mecánico; dos porteadores de chaqueta
gris azulada; y la garita de salida. El tubo marfil va siempre delante. La anilla de fuera, ancha y de gran diámetro,
es ámbar y después violeta; la de dentro, estrecha y cian, no cambia nunca. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  viste      1 el tubo salta del carro a la garita de entrada, sin anillas; el brazo baja la cian  reposo 10-11
            12 el brazo enfila la cian (15) y después la ámbar (22)                                reposo 22-23
            24 el tubo salta al primer porteador, que lo coge (31)                                 reposo 33-34
  cambia    35 el porteador se inclina y pone la lupa ante la ámbar (40)                           reposo 43-44
            45 saca la ámbar (48), que cae en el poste de delante (52), y mete la violeta (54)     reposo 54-55
            56 lanza el tubo en arco al segundo (63)                                               reposo 65-66
  dentro    67 la anilla cian crece alrededor del tubo (71-73) y vuelve a su sitio (76)            reposo 76-77
            78 el tubo recorre los puestos: la de fuera cambia al tocar el primero (81)            reposo 87-88
            89 la garita de salida levanta una paleta cian con la misma forma (94)                 reposo 96-98
  ciega     99 el porteador mira y toca la de fuera; un visillo gira hasta quedar delante (106)    reposo 106-107
           108 el visillo baja y tapa la cian (113)                                                reposo 116-117
           118 se encoge de hombros y lanza el tubo al segundo (125)                               reposo 125-126
  atajo    127 el segundo porteador da un paso al frente con el tubo (133)                         reposo 134-135
           136 saca la violeta (140) y la deja caer en la percha (144)                             reposo 144-145
           146 el tubo, solo con la cian, salta a la garita de salida (151), que bota              reposo 153-154
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims, ring

CAMERA = (7.8, 1.45, 10, 19)
ACCIONES = dict(viste=[1, 34], cambia=[35, 66], dentro=[67, 98], ciega=[99, 126], atajo=[127, 154])
# El tubo en lo alto de sus arcos, el brazo mecánico y la lupa lejos, la ámbar en el aire, la cian crecida, la paleta
# pasada de alto, el visillo a medio giro y la violeta sobre la percha.
EXTREMOS = [3, 6, 17, 28, 40, 50, 60, 72, 79, 83, 86, 94, 103, 113, 123, 131, 142, 149, 152]
# Las anillas de fuera y de dentro, con el tubo ante el primer porteador; el visillo, abajo; el tubo, en la salida.
LATE_ANCHORS = {"exterior": 31, "interior": 31, "viste": 22, "ciega": 113, "atajo": 151}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "exterior": (-0.2365, -1.0774, 1.11),  # la ámbar o la violeta, ante el primer porteador (31-56 y 99-119)
    "interior": (-0.7993, -1.1107, 1.11),  # la cian, ante el primer porteador (31-56 y 99-107)
    "ultimo": (0.7858, -0.1979, 1.4764),  # la cara del segundo porteador (siempre)
    "viste": (-1.771, -0.8403, 1.06),  # la ámbar recién puesta, en la garita de entrada (22-24 y 67-78)
    "cambia": (-0.2886, -0.782, 1.42),  # sobre la anilla de fuera del primer porteador (35-56)
    "dentro": (-2.3338, -0.8735, 1.11),  # la cian, en la garita de entrada (15-24 y 67-78)
    "ciega": (-0.7481, -1.4012, 1.6),  # el visillo bajado (113-126)
    "atajo": (2.0979, -0.0921, 1.11),  # la cian, en la garita de salida (151-154 y 87-98)
    "foco": (0.0695, -0.3939, 1.4),  # entre los dos porteadores
}

S, T = 0.36, 0.56  # suelo de gravilla; tapa de la pista
FIN = ACCIONES["atajo"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"

ACERO, ACERO_2, ACERO_3 = "#5d7fa3", "#47678a", "#86a3c0"
TINTA, TINTA_2, TINTA_3, MARFIL, CREMA = "#2f4f8f", "#253f74", "#3f63a8", "#f1e7d0", "#f7efdc"
AMBAR, AMBAR_2, VIOLETA, VIOLETA_2, CIAN = "#f0a73c", "#cf8420", "#7a5cc0", "#5b41a0", "#16c3dc"
CHAQUETA, CHAQUETA_2, GRAVILLA, GRAVILLA_2 = "#8b9db3", "#6b7e97", "#c6ced6", "#aab6c2"
PELO, PIEL_1, PIEL_2, TECNICA = "#231f26", "#e0a67c", "#8f5b3e", "#be7556"
HOJA, HOJA_2, MADERA, MADERA_2, VISILLO, VISILLO_2 = "#4f9070", "#74b08c", "#c99b66", "#94683f", "#9299a5", "#7c8490"

# Tubo: eje en x, origen en su centro. La anilla de fuera va hacia la derecha, junto al extremo por el que se enfilan.
LARGO, R_TUBO = 1.3, 0.18
FUERA, DENTRO = 0.36, -0.2
R_FUERA, R_DENTRO, HUECO = 0.3, 0.235, 0.192
HZ = 1.06
Q0, Q1, Q2, Q3 = (-2.25, -0.22, HZ), (-0.78, -0.72, HZ), (0.78, -0.72, HZ), (2.25, -0.22, HZ)
CARRO = (-1.6, -1.75, 0.84)
CENTRO, R_EXT, R_INT, BORDE = (0.0, 2.3), 3.45, 2.1, 2.93  # la pista: arco recortado por el borde de la peana
GARITA_Y = 0.7
REPISA = (-1.4, 0.5, 1.62)  # la ámbar, colgada en la garita de entrada
RECAMBIO = (0.06, -0.02, 1.32)  # la violeta, en alto entre los dos porteadores
POSTE, PERCHA = (0.1, -1.6), (1.8, -1.02)
CAIDA_Z = S + 0.2 + 0.176  # centro de la anilla tumbada en el plato de un poste
LUPA_0, LUPA_1, R_LUPA, MANGO = (-1.5, -0.18, 1.24), (-0.42, -1.06, 1.18), 0.3, 0.48
MASTIL, BRAZO_V, ROLLO_Z = (-0.98, 0.16), 1.33, 2.34
K, HOMBRO, BRAZO, CADERA = 0.79, (0.3, -0.02, 0.86), 0.58, 0.48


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
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def codo(a, b, tramo, hacia):
    """Codo de un brazo de dos tramos iguales entre `a` y `b`, doblado hacia `hacia`."""
    d = resta(b, a)
    largo = hypot(*d)
    u = tuple(v / largo for v in d)
    por = sum(p * q for p, q in zip(hacia, u))
    n = tuple(p - por * q for p, q in zip(hacia, u))
    alto = max(0, tramo ** 2 - largo ** 2 / 4) ** 0.5 / hypot(*n)
    return tuple(p + v / 2 + q * alto for p, v, q in zip(a, d, n))


# El tubo ---------------------------------------------------------------------------------------------

U0, U1, U2 = alza(Q0, -0.02, -0.1, 0.22), alza(Q1, -0.13, 0.08, 0.24), alza(Q2, -0.13, 0.08, 0.24)
C1, B1, B2, B3 = alza(CARRO, -0.05, -0.03, 0.06), alza(Q1, 0, 0, 0.06), alza(Q2, 0, 0, 0.06), alza(Q3, 0, 0, 0.06)
ATRAS = (0.78, -0.38, HZ + 0.06)  # en manos del segundo, un paso atrás
ATRAS_1, V1 = alza(ATRAS, 0, 0.03, -0.07), alza(Q1, 0.0, 0.08, 0.22)

TUBO = ruta(
    (1, CARRO, 3, C1), (3, C1, 9, Q0, 0.75), (9, Q0, 24, Q0), (24, Q0, 26, U0), (26, U0, 31, Q1, 0.7), (31, Q1, 32, B1),
    (32, B1, 33, Q1), (33, Q1, 34, Q1),
    (35, Q1, 56, Q1), (56, Q1, 58, U1), (58, U1, 63, Q2, 0.75), (63, Q2, 64, B2), (64, B2, 65, Q2), (65, Q2, 66, Q2),
    (67, Q0, 78, Q0), (78, Q0, 81, Q1, 0.55), (81, Q1, 84, Q2, 0.6), (84, Q2, 87, Q3, 0.55), (87, Q3, 98, Q3),
    (99, Q1, 119, Q1), (119, Q1, 121, V1), (121, V1, 125, Q2, 0.75), (125, Q2, 126, Q2),
    (127, ATRAS, 129, ATRAS_1), (129, ATRAS_1, 133, Q2, 0.42), (133, Q2, 145, Q2), (145, Q2, 147, U2),
    (147, U2, 151, Q3, 0.65), (151, Q3, 152, B3), (152, B3, 153, Q3), (153, Q3, 154, Q3),
)
# Inclinación en el plano de la imagen: positiva, el extremo derecho abajo.
CABECEO = pista((1, 0.0), (3, -9.0), (7, 10.0), (9, 0.0), (24, 0.0), (26, -12.0), (29, 12.0), (31, 0.0), (56, 0.0),
                (58, -14.0), (61, 14.0), (63, 0.0), (78, 0.0), (79, -9.0), (80, 8.0), (81, 0.0), (82, -9.0), (83, 8.0),
                (84, 0.0), (85, -9.0), (86, 8.0), (87, 0.0), (119, 0.0), (121, -12.0), (123, 12.0), (125, 0.0),
                (129, 0.0), (131, -10.0), (133, 0.0), (145, 0.0), (147, -14.0), (149, 14.0), (151, 0.0))


def en_tubo(p, f):
    c, s = cos(deg(CABECEO(f))), sin(deg(CABECEO(f)))
    return suma((p[0] * c + p[2] * s, p[1], p[2] * c - p[0] * s), TUBO(f))


# Las anillas: (centro, giro en y, giro en z). Puestas, siguen al tubo; sueltas, llevan su propio camino.
SACADA = 0.86  # del centro del tubo al de la anilla recién sacada
POSTE_ALTO, PERCHA_ALTO, EN_POSTE, EN_PERCHA = (*POSTE, 1.5), (*PERCHA, 1.5), (*POSTE, CAIDA_Z), (*PERCHA, CAIDA_Z)
ANTE_0, ANTE_1, ANTE_2 = alza(Q0, 0.89), alza(Q1, SACADA), alza(Q2, SACADA)
CIAN_ALTA = (-1.2, 0.02, 2.4)
SUELTA_CIAN = ruta((1, CIAN_ALTA, 4, alza(CIAN_ALTA, 0, 0, 0.1)), (4, alza(CIAN_ALTA, 0, 0, 0.1), 11, ANTE_0),
                   (11, ANTE_0, 12, alza(ANTE_0, 0.04)), (12, alza(ANTE_0, 0.04), 15, alza(Q0, DENTRO)))
SUELTA_AMBAR = ruta((1, REPISA, 18, REPISA), (18, REPISA, 20, ANTE_0), (20, ANTE_0, 22, alza(Q0, FUERA)))
AMBAR_AL_POSTE = ruta((46, alza(Q1, FUERA), 48, ANTE_1), (48, ANTE_1, 50, POSTE_ALTO), (50, POSTE_ALTO, 52, EN_POSTE))
VIOLETA_AL_TUBO = ruta((35, RECAMBIO, 50, RECAMBIO), (50, RECAMBIO, 52, ANTE_1), (52, ANTE_1, 54, alza(Q1, FUERA)))
VIOLETA_A_PERCHA = ruta((138, alza(Q2, FUERA), 140, ANTE_2), (140, ANTE_2, 142, PERCHA_ALTO),
                        (142, PERCHA_ALTO, 144, EN_PERCHA))
TUMBA_AMBAR, TUMBA_VIOLETA = pista((48, 0.0), (50, 90.0)), pista((140, 0.0), (142, 90.0))
CRECE = pista((67, 1.0), (68, 0.96), (71, 2.15), (73, 2.1), (76, 1.0))


def puesta(x, f):
    return en_tubo((x, 0, 0), f), CABECEO(f), 0.0


def cian(f):
    if f <= 15:
        return SUELTA_CIAN(f), 0.0, 0.0
    centro, tumba, _ = puesta(DENTRO, f)
    k = max(0.0, (CRECE(f) - 1) / 1.1)
    return alza(centro, 0, -0.05 * k, 0.16 * k), tumba, -34.0 * k


def ambar(f):
    if f <= 22:
        return SUELTA_AMBAR(f), 0.0, 0.0
    return (AMBAR_AL_POSTE(f), TUMBA_AMBAR(f), 0.0) if 46 <= f <= 66 else puesta(FUERA, f)


def violeta(f):
    if f <= 54 or 99 <= f <= 126:
        return VIOLETA_AL_TUBO(f if f <= 54 else 35), 0.0, 0.0
    return (VIOLETA_A_PERCHA(f), TUMBA_VIOLETA(f), 0.0) if f >= 138 else puesta(FUERA, f)


# El brazo mecánico: la mano va pegada a lo alto de la anilla que lleva.
HOMBRO_M, TRAMO_M, RETIRADA = (-1.66, 0.42, 2.16), 0.7, (-1.28, 0.1, 2.4)
SALUDO = alza(RETIRADA, -0.5, -0.3, 0.05)
_P15, _P16, _P18, _P22 = (alza(Q0, DENTRO, 0, R_DENTRO), alza(Q0, DENTRO + 0.1, 0.05, R_DENTRO + 0.28),
                          alza(REPISA, 0, 0, R_FUERA), alza(Q0, FUERA, 0, R_FUERA))
_P25 = alza(_P22, 0.1, 0, 0.4)
_LIBRE = ruta((15, _P15, 16, _P16), (16, _P16, 18, _P18), (22, _P22, 23, _P22), (23, _P22, 25, _P25),
              (25, _P25, 30, RETIRADA), (30, RETIRADA, 67, RETIRADA), (67, RETIRADA, 71, SALUDO),
              (71, SALUDO, 73, SALUDO), (73, SALUDO, 77, RETIRADA))


def mano_m(f):
    if f <= 15:
        return alza(cian(f)[0], 0, 0, R_DENTRO)
    return alza(ambar(f)[0], 0, 0, R_FUERA) if 18 <= f <= 22 else _LIBRE(f)


def codo_m(f):
    return codo(HOMBRO_M, mano_m(f), TRAMO_M, (0.5, -0.3, 0.8))


# La lupa: el mango gira en el plano de la lente, que mira a la cámara.
LENTE = pista((35, LUPA_0), (36, alza(LUPA_0, -0.02, 0, 0.05)), (40, LUPA_1), (42, alza(LUPA_1, 0.03, 0, -0.04)),
              (43, LUPA_1), (45, LUPA_1), (49, LUPA_0))
MANGO_G = pista((36, 50.0), (40, 148.0), (45, 148.0), (49, 50.0))
VUELCO = 90.0 - CAMERA[3]


def en_mango(f, h=MANGO):
    a = deg(MANGO_G(f))
    return suma(LENTE(f), (h * cos(a), h * sin(a) * cos(deg(VUELCO)), h * sin(a) * sin(deg(VUELCO))))


# Los porteadores -------------------------------------------------------------------------------------


class Guion:
    """Papel de un porteador: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def pierna(self, f):
        """Apertura de las piernas en grados: con los pies juntos al empezar y al acabar cada paso."""
        for a, b in self.anda:
            if a < f < b:
                return 24 * sin(2 * pi * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return T + self.sube(f)

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / K, y / K, (p[2] - self.suelo(f)) / K - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, baja = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * K, y * K), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * K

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
        if a[1:] != b[1:]:  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.3 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def _izquierda(f):
    return en_tubo((-0.45, 0.12, 0.2), f)


def _derecha(f):
    return en_tubo((0.03, 0.12, 0.2), f)


def _en_ambar(f):
    return alza(ambar(f)[0], 0, 0.195, 0.292)


def _en_violeta(f):
    return alza(violeta(f)[0], 0, 0.195, 0.292)


CAE_I, CAE_D = (-0.4, -0.08, 0.31), (0.4, -0.08, 0.31)
ARRIBA_I, ARRIBA_D = (-0.34, -0.46, 1.14), (0.34, -0.46, 1.14)
SUELTA_I, SUELTA_D = (-0.42, -0.4, 0.8), (0.42, -0.44, 0.92)
SALUDA = (0.5, -0.45, 1.15)
A, B = (-0.78, -0.22), (0.78, -0.22)

PRIMERO = Guion(
    cuerpo=((1, (-0.68, -0.1)), (26, (-0.68, -0.1)), (30, A), (35, A), (40, (-0.76, -0.22)), (44, (-0.76, -0.22)),
            (47, (-0.52, -0.2)), (52, (-0.52, -0.2)), (56, A), (99, A), (103, (-0.54, -0.18)), (126, (-0.54, -0.18)),
            (127, A)),
    rumbo=((1, -26), (12, -26), (15, -42), (23, -42), (27, -30), (31, 0), (56, 0), (59, 6), (63, 30), (66, 30),
           (67, -34), (77, -34), (81, 0), (85, 36), (98, 36), (99, 0), (121, 0), (125, 30), (126, 30), (127, 34)),
    sube=((1, 0.0), (6, 0.0), (7, 0.06), (9, 0.0), (58, 0.0), (60, 0.09), (62, 0.0), (81, 0.0), (82, 0.07), (84, 0.0),
          (91, 0.0), (93, 0.08), (95, 0.0), (117, 0.0), (119, 0.09), (120, 0.0), (121, 0.0), (123, 0.07), (125, 0.0),
          (150, 0.0), (152, 0.08), (154, 0.0)),
    # Tronco: adelante, de lado (+ a la derecha de la imagen, de frente) y lo que baja.
    tronco=((1, (0, 0, 0)), (12, (0, 0, 0)), (15, (10, 0, 0)), (20, (10, 0, 0)), (24, (0, 0, 0)), (28, (-4, -6, 0)),
            (31, (8, 0, 0.06)), (33, (0, 0, 0)), (35, (0, 0, 0)), (37, (-6, -4, 0)), (40, (26, 0, 0.02)),
            (44, (26, 0, 0.02)), (47, (5, 6, 0)), (50, (2, 12, 0)), (52, (6, 8, 0)), (55, (0, 0, 0)), (56, (0, 0, 0)),
            (58, (-3, -10, 0.04)), (61, (10, 8, 0)), (65, (0, 0, 0)), (67, (0, 0, 0)), (71, (10, 0, 0)),
            (73, (10, 0, 0)), (77, (0, 0, 0)), (99, (0, 0, 0)), (101, (-5, -5, 0)), (105, (14, 7, 0.02)),
            (108, (14, 7, 0.02)), (112, (2, 3, 0)), (117, (2, 3, 0)), (119, (-5, 4, -0.07)), (121, (-3, -5, 0.03)),
            (123, (9, 7, 0)), (125, (0, 0, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen, de frente).
    cabeza=((1, (4, 0, 0)), (3, (4, 0, 14)), (9, (2, 0, -24)), (12, (2, 0, -24)), (15, (12, 0, -10)),
            (23, (12, 0, -10)), (26, (-8, 0, -20)), (31, (16, 0, 0)), (34, (2, 0, 0)), (35, (0, 0, 0)),
            (37, (-8, 0, -16)), (40, (-10, 0, 16)), (44, (-10, 0, 16)), (47, (8, 0, 12)), (50, (0, 0, 34)),
            (54, (14, 0, 14)), (56, (4, 0, 0)), (58, (-6, 0, 20)), (63, (-4, 0, 30)), (66, (-4, 0, 30)),
            (67, (0, 0, -24)), (77, (0, 0, -24)), (81, (12, 0, 0)), (85, (0, 0, 28)), (98, (-8, 0, 28)),
            (99, (2, 0, 0)), (101, (-6, 0, -14)), (105, (16, 0, 20)), (108, (16, 0, 20)), (110, (4, 0, 26)),
            (112, (4, 0, 2)), (114, (4, 0, 26)), (116, (8, 0, 16)), (117, (8, 0, 16)), (119, (-4, 20, 0)),
            (120, (-4, 20, 0)), (122, (-4, 0, 18)), (125, (-4, 0, 30)), (126, (-4, 0, 30)), (127, (0, 0, 26))),
    anda=((26, 30), (36, 40), (52, 56), (99, 103)),
    manos={
        -1: ((1, "c", CAE_I), (5, "c", CAE_I), (7, "c", (-0.6, -0.25, 0.8)), (10, "c", CAE_I), (25, "c", CAE_I),
             (28, "c", ARRIBA_I), (31, "e", _izquierda), (34, "e", _izquierda), (35, "e", en_mango),
             (49, "e", en_mango), (53, "e", _izquierda), (58, "e", _izquierda), (62, "c", SUELTA_I), (66, "c", CAE_I),
             (78, "c", CAE_I), (80, "e", _izquierda), (81, "e", _izquierda), (86, "c", CAE_I), (90, "c", CAE_I),
             (94, "c", (-0.55, -0.2, 0.62)), (98, "c", (-0.55, -0.2, 0.62)), (99, "e", _izquierda),
             (121, "e", _izquierda), (125, "c", SUELTA_I), (126, "c", SUELTA_I), (127, "c", CAE_I), (154, "c", CAE_I)),
        1: ((1, "c", CAE_D), (25, "c", CAE_D), (28, "c", ARRIBA_D), (31, "e", _derecha), (44, "e", _derecha),
            (46, "e", _en_ambar), (48, "e", _en_ambar), (50, "e", _en_violeta), (54, "e", _en_violeta),
            (56, "e", _derecha), (58, "e", _derecha), (62, "c", SUELTA_D), (66, "c", SUELTA_D), (67, "c", CAE_D),
            (78, "c", CAE_D), (80, "e", _derecha), (81, "e", _derecha), (86, "c", CAE_D), (90, "c", CAE_D),
            (94, "c", SALUDA), (98, "c", SALUDA), (99, "e", _derecha), (101, "e", _derecha), (104, "e", _en_ambar),
            (109, "e", _en_ambar), (112, "e", _derecha), (117, "e", _derecha),
            (119, "c", (0.66, -0.3, 1.0)), (121, "e", _derecha), (125, "c", SUELTA_D),
            (126, "c", SUELTA_D), (127, "c", CAE_D), (149, "c", CAE_D), (152, "c", SALUDA), (154, "c", SALUDA)),
    },
)

SEGUNDO = Guion(
    cuerpo=((1, B), (126, B), (127, (0.78, 0.12)), (129, (0.78, 0.15)), (133, B), (135, B), (138, (1.08, -0.2)),
            (142, (1.12, -0.24)), (144, (1.0, -0.22)), (145, B)),
    rumbo=((1, -20), (24, -20), (28, -34), (34, -34), (35, -20), (56, -20), (60, -34), (63, 0), (66, 0), (67, -30),
           (80, -30), (84, 0), (88, 40), (98, 40), (99, -30), (117, -30), (121, -34), (125, 0), (135, 0), (138, 8),
           (142, 16), (145, 0), (147, 4), (151, 34)),
    sube=((1, 0.0), (28, 0.0), (30, 0.06), (32, 0.0), (47, 0.0), (49, 0.07), (51, 0.0), (84, 0.0), (85, 0.07),
          (87, 0.0), (92, 0.0), (94, 0.08), (96, 0.0), (129, 0.0), (131, 0.08), (133, 0.0), (147, 0.0), (149, 0.09),
          (151, 0.0)),
    tronco=((1, (0, 0, 0)), (35, (0, 0, 0)), (38, (0, -8, 0)), (44, (0, -8, 0)), (48, (0, 4, 0)), (55, (0, 0, 0)),
            (57, (0, 0, 0)), (60, (-4, 6, 0)), (63, (10, 0, 0.07)), (65, (0, 0, 0)), (111, (0, 0, 0)),
            (114, (0, -8, 0)), (118, (0, 0, 0)), (122, (-4, 6, 0)), (125, (5, 0, 0.03)), (126, (5, 0, 0.03)),
            (127, (0, 0, 0)), (129, (-7, 0, 0.03)), (131, (6, 0, 0)), (133, (8, 0, 0.05)), (135, (0, 0, 0)),
            (138, (6, 6, 0)), (142, (8, 12, 0)), (145, (0, 0, 0)), (147, (-3, -10, 0.04)), (149, (9, 8, 0)),
            (152, (0, 0, 0))),
    cabeza=((1, (0, 0, -14)), (11, (0, 0, -14)), (15, (6, 0, -24)), (34, (0, 0, -20)), (35, (0, 0, -20)),
            (44, (4, 0, -26)), (50, (10, 0, -20)), (56, (0, 0, -24)), (60, (-14, 0, -14)), (63, (16, 0, 0)),
            (66, (4, 0, 0)), (67, (0, 0, -22)), (80, (-6, 0, -22)), (84, (12, 0, 0)), (88, (0, 0, 24)),
            (94, (-12, 0, 24)), (98, (-12, 0, 24)), (99, (0, 0, -20)), (111, (0, 0, -20)), (114, (8, 0, -26)),
            (118, (0, 0, -20)), (122, (-14, 0, -14)), (125, (14, 0, 0)), (126, (14, 0, 0)), (127, (4, 0, 0)),
            (129, (12, 0, 0)), (131, (-8, 0, 0)), (133, (14, 0, 0)), (135, (6, 0, 8)), (138, (16, 0, 22)),
            (142, (10, 0, 30)), (144, (14, 0, 34)), (146, (4, 0, 0)), (149, (-6, 0, 24))),
    anda=((128, 133), (135, 138), (142, 145)),
    manos={
        -1: ((1, "c", CAE_I), (57, "c", CAE_I), (60, "c", ARRIBA_I), (63, "e", _izquierda), (66, "e", _izquierda),
             (67, "c", CAE_I), (81, "c", CAE_I), (83, "e", _izquierda), (85, "e", _izquierda), (89, "c", CAE_I),
             (119, "c", CAE_I), (122, "c", ARRIBA_I), (125, "e", _izquierda), (135, "e", _izquierda),
             (137, "c", SUELTA_I), (143, "c", SUELTA_I), (145, "e", _izquierda), (147, "e", _izquierda),
             (151, "c", SUELTA_I), (154, "c", CAE_I)),
        1: ((1, "c", CAE_D), (57, "c", CAE_D), (60, "c", ARRIBA_D), (63, "e", _derecha), (66, "e", _derecha),
            (67, "c", CAE_D), (81, "c", CAE_D), (83, "e", _derecha), (85, "e", _derecha), (89, "c", CAE_D),
            (92, "c", CAE_D), (95, "c", SALUDA), (98, "c", SALUDA), (99, "c", CAE_D), (119, "c", CAE_D),
            (122, "c", ARRIBA_D), (125, "e", _derecha), (136, "e", _derecha), (138, "e", _en_violeta),
            (140, "e", _en_violeta), (142, "c", (0.4, -0.5, 1.0)), (145, "e", _derecha), (147, "e", _derecha),
            (151, "c", SUELTA_D), (154, "c", (0.42, -0.4, 0.85))),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for quien, guion in (("primero", PRIMERO), ("segundo", SEGUNDO)):
        for lado in (-1, 1):
            for f in range(1, FIN + 1):
                a, b = guion.tramo_mano(lado, f)
                if a[1:] == b[1:] and a[1] == "e":
                    falta = hypot(*resta(guion.a_la_escena(guion.mano(lado, f), f), a[2](f)))
                    estira = guion.brazo(lado, f)[1][2]
                    if falta > 0.02 or estira > 1.5:
                        salida.append(f"{quien}, pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        exterior=alza(Q1, FUERA, -R_FUERA, 0.05),
        interior=alza(Q1, DENTRO, -R_DENTRO, 0.05),
        ultimo=SEGUNDO.a_la_escena((0, -0.15, 1.16), 1),
        viste=alza(Q0, FUERA, -R_FUERA, 0.0),
        cambia=alza(Q1, FUERA, 0, R_FUERA + 0.06),
        dentro=alza(Q0, DENTRO, -R_DENTRO, 0.05),
        ciega=(MASTIL[0], MASTIL[1] - BRAZO_V - 0.08, 1.6),
        atajo=alza(Q3, DENTRO, -R_DENTRO, 0.05),
        foco=(0.0, -0.4, 1.4),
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

EJE_X = (0, pi / 2, 0)


def chapa(par, contornos, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.012):
    """Pieza plana de un solo contorno (x, y); los demás son huecos. El canto redondeado crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, y) in zip(sp.points, contorno):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def aro(par, fuera, dentro, ancho, color, pos=Z, rot=EJE_X, canto=0.012):
    """Anillo hueco de sección rectangular, con el eje en x si no se dice otra cosa."""
    def circulo(r):
        return [(r * cos(pi * i / 36), r * sin(pi * i / 36)) for i in range(72)]
    return chapa(par, [circulo(fuera - canto), circulo(dentro + canto)], ancho, color, pos, rot, "Aro", canto)


def hacer_ancha(escena, nombre, color, canto):
    """La anilla de fuera: banda ancha de gran diámetro con dos rebordes y remaches claros."""
    g = group(nombre, escena)
    aro(g, R_FUERA - 0.022, HUECO, 0.34, color)
    for s in (-1, 1):
        aro(g, R_FUERA, HUECO + 0.004, 0.06, canto, (s * 0.145, 0, 0))
    for i in range(6):
        a = pi * i / 3
        ball(g, (0, (R_FUERA - 0.024) * cos(a), (R_FUERA - 0.024) * sin(a)), 0.026, CREMA, n=12)
    return g


def hacer_estrecha(escena):
    """La de dentro: estrecha, cian y luminosa, con un filo claro."""
    g = group("Anilla cian", escena)
    aro(g, R_DENTRO, HUECO, 0.13, lit(CIAN, 0.75))
    aro(g, R_DENTRO + 0.006, HUECO + 0.004, 0.026, PORCELANA, canto=0.005)
    return g


def hacer_tubo(escena):
    """El tubo de correo: cartón marfil con costuras, renglones y tapas de latón."""
    g = group("Tubo", escena)
    cyl(g, Z, R_TUBO - 0.002, LARGO - 0.12, MARFIL, 0.008, EJE_X, n=72)
    for s in (-1, 1):
        cyl(g, (s * (LARGO / 2 - 0.055), 0, 0), 0.186, 0.09, brass(), 0.02, EJE_X, n=64)
        cyl(g, (s * (LARGO / 2 - 0.0125), 0, 0), 0.07, 0.025, brass(rims), 0.008, EJE_X, n=32)
    for x in (-0.37, 0.135):
        cyl(g, (x, 0, 0), R_TUBO + 0.002, 0.014, ACERO_2, 0.003, EJE_X, n=64)
    for i, largo in enumerate((0.15, 0.1)):  # renglones entre las anillas
        box(g, (0.005 - (0.15 - largo) / 2, -0.174, 0.035 - i * 0.05), (largo, 0.016, 0.018), ACERO_2, 0.004)
    graba(g, "location", TUBO)
    graba(g, GIRO, lambda f: (0, deg(CABECEO(f)), 0))


def contorno_pista():
    """El arco de la pista: borde exterior recortado por la peana, y borde interior."""
    cx, cy = CENTRO
    fuera = []
    for i in range(-72, 73):
        p = cx + R_EXT * sin(deg(i)), cy - R_EXT * cos(deg(i))
        lejos = max(1, hypot(*p) / BORDE)
        p = p[0] / lejos, p[1] / lejos
        if p[1] < 1.27:
            fuera.append(p)
    dentro = [(cx + R_INT * sin(deg(i)), cy - R_INT * cos(deg(i))) for i in range(60, -61, -3)]
    return fuera, dentro


def hacer_pista(escena):
    """Suelo de gravilla y pista curva con filo de latón, trazos de guía y una marca por porteador."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, GRAVILLA, 0.004, n=112)
    fuera, dentro = contorno_pista()
    chapa(escena, [fuera + dentro], T - 0.33, ACERO, (0, 0, (T + 0.33) / 2), canto=0.02, nombre="Pista")
    line(escena, [(x * 0.982, y * 0.982 + 0.02, T + 0.002) for x, y in fuera[8:-8]], 0.016, brass(), "Filo")
    line(escena, [(x * 1.02, y - 0.05, T + 0.002) for x, y in dentro[2:-2]], 0.012, brass(rims), "Filo interior")
    for x, y in (A, B):
        ring(escena, (x, y, T), 0.4, 0.014, CREMA)
    for grados in (-34, -28, -4, 4, 28, 34):
        x, y = 2.86 * sin(deg(grados)), CENTRO[1] - 2.86 * cos(deg(grados))
        box(escena, (x, y, T + 0.002), (0.17, 0.05, 0.01), ACERO_3, 0.003, (0, 0, deg(grados)))
    for x, y, r in ((-0.75, -2.1, 0.07), (0.9, -1.55, 0.05), (-0.2, -2.35, 0.05), (1.0, 1.1, 0.06)):  # guijarros
        ball(escena, (x, y, S + 0.01), (r, r * 0.8, r * 0.5), GRAVILLA_2, n=14)


def hacer_garita(escena, x, nombre, farol):
    """Garita azul tinta con ventanilla abierta y alero. Devuelve el grupo que bota y la persona de dentro."""
    g = group(nombre, escena, (x, GARITA_Y, T))
    ancho, fondo = 0.95, 0.8
    box(g, (0, 0, 0.05), (ancho + 0.05, fondo + 0.05, 0.1), CARA, 0.02)
    box(g, (0, 0, 0.47), (ancho, fondo, 0.78), TINTA, 0.035)
    for z in (0.2, 0.72):
        box(g, (0, -fondo / 2 - 0.004, z), (ancho - 0.1, 0.03, 0.03), brass(), 0.008)
    for s in (-1, 1):
        box(g, (s * 0.21, -fondo / 2 - 0.002, 0.46), (0.34, 0.03, 0.36), TINTA_2, 0.012)
        for dy in (-1, 1):
            box(g, (s * (ancho / 2 - 0.05), dy * (fondo / 2 - 0.05), 1.2), (0.09, 0.09, 0.76), TINTA, 0.018)
    box(g, (0, fondo / 2 - 0.05, 1.2), (ancho - 0.12, 0.05, 0.76), NIEBLA, 0.012)
    box(g, (0, -fondo / 2 - 0.03, 0.885), (ancho + 0.06, 0.2, 0.05), MARFIL, 0.016)
    box(g, (0, 0, 1.63), (ancho + 0.01, fondo + 0.01, 0.18), TINTA, 0.03)
    box(g, (0, -fondo / 2 - 0.012, 1.63), (ancho - 0.14, 0.03, 0.05), brass(), 0.01)
    box(g, (0, -0.02, 1.76), (ancho + 0.17, fondo + 0.14, 0.1), MARFIL, 0.03)
    box(g, (0, 0, 1.845), (ancho - 0.1, fondo - 0.1, 0.1), TINTA, 0.035)
    if farol:
        cyl(g, (0, 0.2, 1.92), 0.09, 0.06, brass(), 0.012, n=32)
        ball(g, (0, 0.2, 2.02), 0.095, lit(CREMA, 0.7), n=24)
        cyl(g, (0, 0.2, 2.12), 0.05, 0.03, brass(), 0.008, n=24)
    p = group("Persona de la garita", g, (0, -0.02, 0.84))
    cyl(p, (0, 0, 0.1), 0.19, 0.3, TINTA_3, 0.05, n=32, top=0.13)
    box(p, (0, -0.165, 0.1), (0.028, 0.03, 0.22), brass(), 0.006, (deg(-10), 0, 0))
    n = group("Cabeza", p, (0, 0, 0.27))
    ball(n, (0, 0, 0.1), (0.14, 0.135, 0.15), TECNICA)
    ball(n, (0, 0.035, 0.09), (0.15, 0.125, 0.13), PELO)
    ball(n, (0, 0.005, 0.155), (0.165, 0.16, 0.115), MARFIL)
    cyl(n, (0, -0.02, 0.15), 0.18, 0.022, MARFIL, 0.006, n=36)
    for s in (-1, 1):
        ball(n, (s * 0.052, -0.128, 0.095), (0.016, 0.01, 0.021), ink, n=12)
        ball(g, (s * 0.24, -0.33, 0.955), 0.052, TECNICA, n=16)
        cyl(g, (s * 0.21, -0.17, 0.99), 0.045, 0.3, TINTA_3, 0.012, (deg(-76), 0, deg(-6 * s)), n=20)
    return g, p, n


def hacer_brazo(escena):
    """Brazo mecánico de la garita de entrada, con su repisa para la anilla ámbar."""
    box(escena, (-1.735, 0.42, 2.16), (0.12, 0.2, 0.2), brass(), 0.02)
    ball(escena, HOMBRO_M, 0.085, CARA, n=28)
    for nombre, desde, hasta in (("Tramo alto", lambda f: HOMBRO_M, codo_m), ("Tramo bajo", codo_m, mano_m)):
        g = group(nombre, escena)
        cyl(g, (0, 0, -TRAMO_M / 2), 0.05, TRAMO_M - 0.08, MARFIL, 0.014, n=28, top=0.058)
        cyl(g, (0, 0, -0.14), 0.066, 0.05, TINTA, 0.01, n=28)
        if nombre == "Tramo bajo":
            ball(g, Z, 0.08, brass(), n=24)
        graba(g, "location", desde)
        graba(g, GIRO, lambda f, a=desde, b=hasta: apunta(resta(b(f), a(f))))
    m = group("Mano mecánica", escena)
    cyl(m, (0, 0, 0.022), 0.075, 0.04, brass(), 0.01, n=32)
    cyl(m, (0, 0, 0.066), 0.05, 0.05, CARA, 0.012, n=28)
    graba(m, "location", mano_m)
    x, y, z = REPISA
    box(escena, (x - 0.1, y, z - R_FUERA - 0.03), (0.56, 0.3, 0.05), MARFIL, 0.014)
    for s in (-1, 1):
        box(escena, (x, y + s * 0.13, z - R_FUERA - 0.007), (0.3, 0.05, 0.05), brass(), 0.012)


def cuna(par, pos, a0, a1, r=R_TUBO + 0.025, b=0.025):
    """Arco de apoyo en el plano perpendicular al tubo; los ángulos se miden desde atrás hacia arriba."""
    return ring(par, pos, r, b, brass(), "Cuna", a0, a1, (pi / 2, 0, pi / 2))


def hacer_pie(par, x, y, z, r, talla):
    """Pie de latón desde la pista hasta `z`."""
    cyl(par, (x, y, T + 0.018), talla, 0.032, brass(rims), 0.01, n=32)
    cyl(par, (x, y, (T + z) / 2), r, z - T, brass(), 0.004, n=20)


def hacer_apoyos(escena):
    """Tres horquillas de latón, la abrazadera de la garita de entrada y el pie de la anilla de recambio."""
    for x, y, z in (Q1, Q2, Q3):
        hacer_pie(escena, x + 0.03, y, z - 0.21, 0.026, 0.1)
        cuna(escena, (x + 0.03, y, z), pi, 2 * pi)
    x, y, z = Q0[0] - 0.43, Q0[1], Q0[2]
    box(escena, (x, (y + 0.215 + GARITA_Y - 0.4) / 2, z - 0.04), (0.08, GARITA_Y - 0.4 - y - 0.19, 0.12), TINTA_2, 0.02)
    cuna(escena, (x, y, z), pi, 2 * pi, 0.208, 0.028)
    tapa = group("Abrazadera", escena, (x, y + 0.208, z))
    cuna(tapa, (0, -0.208, 0), 0, pi, 0.208, 0.028)
    ball(tapa, (0, -0.45, 0), 0.036, brass(rims), n=16)
    cierre = pista((1, -112.0), (9, -112.0), (11, 0.0), (23, 0.0), (25, -112.0), (66, -112.0), (67, 0.0), (76, 0.0),
                   (78, -112.0))
    graba(tapa, GIRO, lambda f: (deg(cierre(f)), 0, 0))
    x, y, z = RECAMBIO
    hacer_pie(escena, x, y, z - R_FUERA - 0.03, 0.03, 0.12)
    for s in (-1, 1):
        cuna(escena, (x + s * 0.145, y, z), 1.5 * pi - 0.75, 1.5 * pi + 0.75, R_FUERA + 0.022, 0.022)
    box(escena, (x, y, z - R_FUERA - 0.026), (0.34, 0.07, 0.03), brass(), 0.008)


def hacer_poste(escena, sitio, golpe_):
    """Percha: un poste sobre un plato, en el que la anilla cae tumbada. Se aplasta un poco con el golpe."""
    g = group("Percha", escena, (*sitio, S))
    cyl(g, (0, 0, 0.03), 0.27, 0.06, CARA, 0.018, n=48)
    cyl(g, (0, 0, 0.11), 0.1, 0.12, brass(), 0.02, n=32)
    cyl(g, (0, 0, 0.18), 0.33, 0.04, MARFIL, 0.012, n=56)
    ring(g, (0, 0, 0.18), 0.332, 0.012, brass())
    cyl(g, (0, 0, 0.42), 0.055, 0.46, ACERO_2, 0.012, n=28)
    ball(g, (0, 0, 0.68), 0.085, brass(), n=24)
    meneo = temblor(golpe_)
    graba(g, GIRO, lambda f: (0, deg(4 * meneo(f)), 0))


def hacer_carro(escena):
    """Carro bajo de mensajero, delante a la izquierda, con dos calzos para el tubo."""
    g = group("Carro", escena, (CARRO[0], CARRO[1], S))
    box(g, (0, 0, 0.17), (1.12, 0.5, 0.07), MADERA, 0.018)
    box(g, (0, 0, 0.125), (0.98, 0.4, 0.04), CARA, 0.01)
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(g, (s * 0.38, d * 0.2, 0.076), 0.076, 0.06, ink, 0.014, FRONT, n=28)
            box(g, (s * 0.36, d * 0.15, 0.255), (0.12, 0.08, 0.12), MADERA_2, 0.018, (deg(d * 30), 0, 0))
    meneo = temblor((3, 11), (84, 92), (133, 141))
    graba(g, GIRO, lambda f: (0, 0, deg(5 * meneo(f))))
    empuje = pista((1, 0.0), (3, 0.0), (6, -0.1), (10, 0.0))
    graba(g, "location", lambda f: (CARRO[0] + empuje(f), CARRO[1], S))


def hacer_porteador(escena, guion, nombre, pelo, piel, bigote):
    """Porteador robusto que sigue su guion: chaqueta con bandas claras, cinturón, gorra y brazos grandes."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, K)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.12, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.095, 0.46, CARA, 0.04, top=0.115)
        box(p, (0, -0.04, -0.435), (0.18, 0.28, 0.09), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.pierna(f)), 0, 0))
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.21), 0.25, 0.5, CHAQUETA, 0.09, top=0.235)
    cyl(t, (0, 0, 0.0), 0.259, 0.07, CARA, 0.016)
    box(t, (0, -0.258, 0.0), (0.09, 0.025, 0.06), brass(), 0.008)
    box(t, (0, -0.242, 0.2), (0.026, 0.026, 0.3), brass(rims), 0.006)
    for s in (-1, 1):
        box(t, (s * 0.12, -0.216, 0.13), (0.11, 0.03, 0.1), CHAQUETA_2, 0.012, (0, 0, deg(28 * s)))
    cyl(t, (0, 0, 0.44), 0.13, 0.07, CREMA, 0.02)
    cyl(t, (0, 0, 0.48), 0.09, 0.09, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.11, CHAQUETA)
        cyl(b, (0, 0, -0.24), 0.08, 0.48, CHAQUETA, 0.02, top=0.105)
        cyl(b, (0, 0, -0.27), 0.098, 0.06, CREMA, 0.008)
        cyl(b, (0, 0, -0.47), 0.086, 0.045, CHAQUETA_2, 0.012)
        ball(b, (0, 0, -BRAZO), 0.088, MADERA)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.205), piel)
    ball(n, (0, 0.05, 0.17), (0.209, 0.175, 0.19), pelo)
    ball(n, (0, 0.02, 0.25), (0.22, 0.2, 0.135), ACERO_2)
    cyl(n, (0, 0.02, 0.255), 0.218, 0.035, brass(), 0.01)
    box(n, (0, -0.2, 0.262), (0.24, 0.12, 0.028), CARA, 0.013, (deg(-8), 0, 0))
    ball(n, (0, -0.195, 0.115), (0.03, 0.028, 0.032), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.155), (0.021, 0.013, 0.029), ink, n=14)
        if bigote:
            ball(n, (s * 0.045, -0.183, 0.078), (0.055, 0.022, 0.022), pelo, n=14)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def hacer_lupa(escena):
    """Lupa de latón sin cristal opaco, para que la anilla se vea dentro, y el pie donde descansa."""
    ve = group("Lupa a la vista", escena)
    g = group("Lupa", ve, Z, (deg(VUELCO), 0, 0))
    ring(g, Z, R_LUPA, 0.03, brass())
    ring(g, (0, 0, 0.012), R_LUPA - 0.04, 0.012, PORCELANA)
    ring(g, Z, R_LUPA - 0.085, 0.012, PORCELANA, a0=0.6 * pi, a1=0.95 * pi)
    m = group("Mango", g)
    cyl(m, (R_LUPA + 0.05, 0, 0), 0.032, 0.09, brass(), 0.008, EJE_X, n=20)
    cyl(m, (R_LUPA + 0.2, 0, 0), 0.042, 0.24, MADERA_2, 0.016, EJE_X, n=24)
    graba(g, "location", LENTE)
    graba(m, GIRO, lambda f: (0, 0, deg(MANGO_G(f))))
    x, y, z = en_mango(35, 0.36)
    hacer_pie(ve, x, y, z - 0.05, 0.02, 0.09)
    visible(ve, (35, 66))


def hacer_visillo(escena):
    """Mástil con un brazo giratorio y, en la punta, un rollo del que baja la tela gris."""
    x, y = MASTIL
    cyl(escena, (x, y, T + 0.02), 0.11, 0.036, CARA, 0.012, n=32)
    cyl(escena, (x, y, (T + ROLLO_Z + 0.12) / 2), 0.028, ROLLO_Z + 0.12 - T, brass(rims), 0.006, n=20)
    ball(escena, (x, y, ROLLO_Z + 0.16), 0.055, brass(), n=20)
    g = group("Brazo del visillo", escena, (x, y, ROLLO_Z))
    cyl(g, Z, 0.055, 0.13, CARA, 0.014, n=28)
    cyl(g, (0, -BRAZO_V / 2, 0.03), 0.024, BRAZO_V, brass(rims), 0.006, FRONT, n=20)
    cyl(g, (0, -BRAZO_V, 0), 0.062, 0.5, VISILLO_2, 0.012, EJE_X, n=32)
    for s in (-1, 1):
        cyl(g, (s * 0.262, -BRAZO_V, 0), 0.076, 0.03, brass(), 0.008, EJE_X, n=32)
    vuelta = pista((99, 90.0), (101, 97.0), (105, -7.0), (106, 0.0), (126, 0.0), (127, 90.0))
    graba(g, GIRO, lambda f: (0, 0, deg(vuelta(f))))
    alto = 1.68
    baja = pista((108, 0.09), (109, 0.05), (113, 1.03), (115, 0.98), (116, 1.0), (126, 1.0), (127, 0.09))
    tela = group("Tela", g, (0, -BRAZO_V - 0.05, 0))
    box(tela, (0, 0, -alto / 2), (0.46, 0.014, alto), VISILLO, 0.004)
    for i in range(5):  # pliegues
        cyl(tela, (-0.176 + i * 0.088, -0.006, -alto / 2), 0.026, alto - 0.02, VISILLO, 0.004, n=16)
    graba(tela, "scale", lambda f: (1, 1, baja(f)))
    barra = group("Barra", g)
    cyl(barra, Z, 0.034, 0.52, brass(), 0.01, EJE_X, n=24)
    for s in (-1, 1):
        ball(barra, (s * 0.27, 0, 0), 0.045, CARA, n=16)
    graba(barra, "location", lambda f: (0, -BRAZO_V - 0.05, -alto * baja(f) - 0.02))


def hacer_paleta(escena):
    """La paleta de la garita de salida: la misma anilla estrecha, enorme, que sube desde detrás del tejado."""
    g = group("Paleta", escena)
    aro(g, 0.42, 0.3, 0.09, lit(CIAN, 0.75), rot=FRONT, canto=0.018)
    aro(g, 0.367, 0.353, 0.108, PORCELANA, rot=FRONT, canto=0.004)
    cyl(g, (0, 0, -0.83), 0.045, 0.86, brass(), 0.012, n=24)
    sube = pista((89, 1.72), (91, 1.62), (94, 3.17), (96, 3.1), (98, 3.1), (99, 1.72))
    graba(g, "location", lambda f: (Q3[0], 1.32, sube(f)))
    meneo = temblor((90, 97))
    graba(g, GIRO, lambda f: (0, deg(9 * meneo(f)), 0))


def hacer_acierto(escena, giro):
    """Disco menta con su visto, que asoma sobre el tejado de la salida."""
    g = group("Acierto", escena, (Q3[0], 0.3, T + 1.8))
    cyl(g, (0, 0, 0.2), 0.024, 0.42, brass(), 0.006, n=16)
    d = group("Disco", g, (0, 0, 0.72), (0, 0, deg(giro)))
    cyl(d, Z, 0.36, 0.08, lit(mint, 0.8), 0.022, FRONT, n=64)
    ring(d, (0, -0.036, 0), 0.31, 0.014, PORCELANA, rot=FRONT)
    line(d, [(-0.15, -0.05, 0.0), (-0.04, -0.05, -0.12), (0.17, -0.05, 0.13)], 0.034, PORCELANA)
    talla = pista((150, HIDE), (152, 1.1), (153, 1.0))
    graba(g, "scale", lambda f: (talla(f),) * 3)


def hacer_fondo(escena):
    """Detrás, dos farolas con una guirnalda y un árbol en su jardinera; delante, un macizo de flores."""
    alto = 3.27
    for s in (-1, 1):
        x, y = s * 1.38, 1.72
        cyl(escena, (x, y, S + 0.05), 0.13, 0.1, CARA, 0.025, n=32)
        cyl(escena, (x, y, (S + alto) / 2), 0.032, alto - S, TINTA_2, 0.006, n=20)
        cyl(escena, (x, y, alto + 0.01), 0.1, 0.04, brass(), 0.012, n=28)
        ball(escena, (x, y, alto + 0.14), 0.125, lit(CREMA, 0.6), n=28)
    g = group("Guirnalda", escena, (0, 1.72, alto - 0.08))

    def cuelga(x):
        return -0.42 * (1 - (x / 1.36) ** 2)
    line(g, [(-1.36 + i * 0.17, 0, cuelga(-1.36 + i * 0.17)) for i in range(17)], 0.012, CARA, soft=True)
    for i in range(9):
        x = -1.12 + i * 0.28
        chapa(g, [[(-0.1, 0), (0, -0.2), (0.1, 0)]], 0.02, (CREMA, ACERO_3, TINTA)[i % 3], (x, 0, cuelga(x) - 0.012),
              FRONT, "Banderín", 0.005)
    viento = temblor((9, 17), (17, 23), (26, 34), (40, 44), (52, 60), (63, 66), (68, 76), (81, 88), (91, 98),
                     (102, 107), (113, 117), (119, 126), (131, 135), (142, 145), (147, 154))
    graba(g, GIRO, lambda f: (deg(22 * viento(f)), 0, 0))
    m = group("Jardinera", escena, (0, 1.62, S))
    box(m, (0, 0, 0.16), (0.72, 0.5, 0.32), MARFIL, 0.03)
    box(m, (0, 0, 0.31), (0.78, 0.56, 0.06), MADERA, 0.018)
    box(m, (0, 0, 0.338), (0.66, 0.44, 0.02), MADERA_2, 0.005)
    copa = group("Árbol", m, (0, 0, 0.33))
    cyl(copa, (0, 0, 0.42), 0.06, 0.86, MADERA_2, 0.012, n=20, top=0.045)
    for x, y, z, r, color in ((0, 0, 1.12, 0.42, HOJA), (-0.3, -0.06, 0.95, 0.27, HOJA_2),
                              (0.31, -0.02, 1.0, 0.29, HOJA), (0.1, -0.16, 1.38, 0.28, HOJA_2)):
        ball(copa, (x, y, z), r, color, n=28)
    graba(copa, GIRO, lambda f: (0, deg(5 * viento(f)), 0))
    j = group("Macizo", escena, (1.0, -2.2, S))
    box(j, (0, 0, 0.09), (0.86, 0.36, 0.18), MARFIL, 0.03)
    box(j, (0, 0, 0.172), (0.76, 0.27, 0.03), MADERA_2, 0.006)
    flores = group("Flores", j, (0, 0, 0.18))
    for i in range(4):
        x, h = -0.285 + i * 0.19, 0.12 + 0.05 * (i % 2)
        ball(flores, (x, 0.02, h * 0.6), (0.11, 0.11, h * 0.75), HOJA if i % 2 else HOJA_2, n=18)
        ball(flores, (x, -0.03, h * 1.28), 0.042, CREMA, n=14)
    graba(flores, GIRO, lambda f: (0, deg(7 * viento(f)), 0))


# Montaje ---------------------------------------------------------------------------------------------


def anima_anillas(escena):
    """Las tres anillas; la ámbar y la violeta se relevan, la cian está siempre."""
    anillas = ((hacer_ancha(escena, "Anilla ámbar", AMBAR, AMBAR_2), ambar),
               (hacer_ancha(escena, "Anilla violeta", VIOLETA, VIOLETA_2), violeta), (hacer_estrecha(escena), cian))
    for g, valor in anillas:
        graba(g, "location", lambda f, v=valor: v(f)[0])
        graba(g, GIRO, lambda f, v=valor: (0, deg(v(f)[1]), deg(v(f)[2])))
        if valor is ambar:
            visible(g, (1, 80), (99, 126))
        elif valor is violeta:
            visible(g, (35, 66), (81, 98), (127, 154))
        else:
            graba(g, "scale", lambda f: (CRECE(f),) * 3)


def anima_garitas(escena):
    """Las personas de dentro miran y saludan; la garita de salida bota al recibir el tubo y al alzar la paleta."""
    _, p, n = hacer_garita(escena, Q0[0], "Garita de entrada", True)
    asoma = pista((1, 0.0), (3, 6.0), (9, -5.0), (12, 0.0), (15, -9.0), (18, 5.0), (22, 5.0), (26, -7.0), (31, 4.0),
                  (34, 0.0), (67, 0.0), (71, -10.0), (73, -10.0), (77, 0.0), (79, 9.0), (84, 0.0))
    mira = pista((1, 0.0), (3, 10.0), (9, -12.0), (15, 14.0), (22, 14.0), (31, 38.0), (66, 38.0), (67, 0.0),
                 (71, -16.0), (77, 0.0), (81, 38.0))
    graba(p, GIRO, lambda f: (0, deg(asoma(f)), 0))
    graba(n, GIRO, lambda f: (deg(8), 0, deg(mira(f))))
    g, p, n = hacer_garita(escena, Q3[0], "Garita de salida", False)
    bote = pista((89, 0.0), (91, 0.09), (94, -0.07), (96, 0.0), (149, 0.0), (150, -0.03), (151, 0.12), (152, -0.08),
                 (153, 0.0))
    graba(g, "scale", lambda f: (1 + bote(f) / 2, 1 + bote(f) / 2, 1 - bote(f)))
    asoma_2 = pista((26, 0.0), (30, -6.0), (34, 0.0), (58, 0.0), (62, -8.0), (66, 0.0), (84, 0.0), (87, 6.0),
                    (90, -6.0), (94, 7.0), (97, 0.0), (113, 0.0), (117, -6.0), (124, 0.0), (147, 0.0), (149, -8.0),
                    (152, 5.0), (154, 0.0))
    mira_2 = pista((1, -34.0), (84, -34.0), (87, 0.0), (98, 0.0), (99, -34.0), (147, -34.0), (151, 0.0))
    graba(p, GIRO, lambda f: (0, deg(asoma_2(f)), 0))
    graba(n, GIRO, lambda f: (deg(8), 0, deg(mira_2(f))))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_pista(escena)
    hacer_fondo(escena)
    anima_garitas(escena)
    hacer_brazo(escena)
    hacer_apoyos(escena)
    hacer_carro(escena)
    hacer_poste(escena, POSTE, (52, 57))
    hacer_poste(escena, PERCHA, (144, 149))
    hacer_visillo(escena)
    hacer_paleta(escena)
    hacer_porteador(escena, PRIMERO, "Primer porteador", "#5a3425", PIEL_1, True)
    hacer_porteador(escena, SEGUNDO, "Segundo porteador", PELO, PIEL_2, False)
    hacer_lupa(escena)
    hacer_tubo(escena)
    anima_anillas(escena)
    hacer_acierto(escena, cfg.get("angle", CAMERA[2]) - ESC)
    return dict(ACCIONES)
