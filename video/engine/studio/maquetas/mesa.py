"""La mesa: el puesto recién cambiado abre los expedientes, pero no la web de fuera, por una dirección mala.

Un monitor enorme sobre una mesa de haya, con alfombra azul polvo. De la pantalla salen en relieve dos láminas: la de
expedientes, ocre, a la izquierda; la web de fuera, violeta, a la derecha. Delante, el teclado y la placa de dirección,
con cinco cuentas de latón. A un lado, Informática y una planta; al otro, la caja del equipo. Detrás, tras un biombo
bajo, el puesto vecino. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  abre       1 saca el teclado de la caja, lo posa (8) y el monitor se enciende (9)               reposo 10-11
            12 el borde de la lámina ocre asoma de la pantalla (19); ella camina mirándola        reposo 20-21
            22 sale entera (26), baja su mitad de abajo (28) y bota un visto menta (29)           reposo 31-32
  cuelga    33 la violeta empuja dos veces y se queda a medias (42)                               reposo 42-43
            44 el aro de carga aparece y da más de una vuelta (52)                                reposo 52-53
            54 la lámina se hunde (58), queda un hueco gris y ella abre los brazos (60)           reposo 62-64
  lupa      65 cruza con la lupa enorme y la pone ante el hueco (72)                              reposo 74-75
            76 la lupa se aparta y del hueco sale una carta con un punto coral (81)               reposo 84-86
            87 la carta se abre (91) y la mano que la trae la acerca (95)                         reposo 97-98
  vecino    99 el biombo se pliega (104), el puesto vecino se adelanta y crece (107)              reposo 109
           110 su lámina violeta se despliega (117), con visto menta; levanta el brazo (116)      reposo 120
           121 Informática se vuelve y señala el puesto nuevo (126), que tiembla (126-131)        reposo 131-132
  falla    133 la placa se levanta y se agranda ante la pantalla (139)                            reposo 142-143
           144 la tercera cuenta se ladea y resulta ser un cubo coral (146-150)                   reposo 153-154
           155 una carta vuela al atril vacío (160), rebota y cae a su pie (163)                 reposo 165-166
  corrige  167 quita el cubo (170), que cae en la mesa (173) y rueda (177)                        reposo 177
           178 encaja la bola (183); el marco pasa a menta (184) y la placa bota (186)            reposo 188
           189 la placa vuelve a su sitio y la violeta se despliega (195), con visto menta        reposo 199-200

La escena está girada hacia la cámara: x es la derecha de la imagen e y, el fondo.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims, ring

CAMERA = (7.0, 1.5, -18, 14)
ACCIONES = dict(abre=[1, 32], cuelga=[33, 64], lupa=[65, 98], vecino=[99, 132], falla=[133, 166], corrige=[167, 200])
# El teclado en alto, el visto y las láminas pasados de talla, la lupa cruzando, la carta con la mano, el puesto vecino
# a medio camino y pasado de talla, la placa más grande, la carta en lo alto y en el atril, la bola y los brazos.
EXTREMOS = [5, 25, 29, 39, 49, 60, 69, 71, 79, 92, 95, 105, 107, 118, 127, 139, 148, 157, 160, 171, 181, 186, 195, 197]
LATE_ANCHORS = {"placa": 141, "vecina": 118, "abre": 28, "cuelga": 46, "lupa": 95, "vecino": 118, "falla": 148,
                "corrige": 195}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "pantalla": (-1.1159, 0.7726, 2.96),  # la barra de arriba de la pantalla, a la izquierda (9-200)
    "placa": (0.4786, -0.8377, 2.3187),  # extremo derecho de la placa, ya levantada (142-183)
    "vecina": (1.6893, -0.9169, 1.66),  # la lámina violeta en la pantalla del puesto vecino (118-132)
    "abre": (-1.0224, 0.1219, 2.1),  # la lámina ocre, abierta (28-200)
    "cuelga": (0.2577, -0.2099, 2.32),  # el aro de carga (46-55)
    "lupa": (-0.2447, -0.8819, 1.933),  # el punto coral de la carta, ya en la mano (95-98)
    "vecino": (2.2101, -1.1912, 2.08),  # el visto menta del puesto vecino (118-132)
    "falla": (-0.64, -0.8311, 2.1464),  # la tercera cuenta: el cubo coral (148-169)
    "corrige": (0.233, -0.286, 2.72),  # la banda de la lámina violeta, abierta (195-200)
    "foco": (-0.3947, -0.0821, 1.75),  # la parte baja de la pantalla, en el centro
}

S, T = 0.36, 0.86  # suelo (la alfombra) y tablero de la mesa
FIN = ACCIONES["corrige"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara
VUELCO = 90.0 - CAMERA[3]
GIRO, EJE_X = "rotation_euler", (0, pi / 2, 0)

HAYA, HAYA_2, HAYA_3 = "#e3c594", "#cfa871", "#a97f4e"
POLVO, POLVO_2, POLVO_3 = "#9db4cc", "#7f9ab8", "#c3d2e1"
MARFIL, CREMA, CIAN, CORAL, AMBAR = "#f1e7d0", "#f7efdc", "#16c3dc", "#e5604d", "#f0a73c"
OCRE, OCRE_2, VIOLETA, VIOLETA_2 = "#c98f3a", "#e6c48b", "#7a5cc0", "#b9a5e3"
GRIS, GRIS_2, GRIS_3 = "#a4abb3", "#757d87", "#c9ced4"
CARTON, CARTON_2, CARTON_3 = "#c79a63", "#a87c48", "#7c5a34"
AZUL, AZUL_2, PIEL, PIEL_2, MONO, PELO = "#8297b5", "#657b9b", "#e0a67c", "#be7556", "#5a3425", "#2f2a33"
MANGA_AJENA, HOJA, HOJA_2, BARRO = "#46536b", "#4f9070", "#74b08c", "#c27d5c"

# Monitor: caja de 2,9 × 1,8 con la cara en FRENTE. Las láminas esperan dentro de la caja.
XM, YM, ZM, FRENTE = -0.35, 0.54, 2.26, 0.42
XO, XV, ZL = XM - 0.66, XM + 0.66, 2.2  # centros de la lámina ocre y de la violeta
MEDIA = 0.66  # alto de media lámina
TECLA_0, TECLA_1 = (1.66, -1.4, 0.94, 80.0, 82.0), (0.62, -0.42, T + 0.028, 0.0, 0.0)
CAJA_0, CAJA_1 = (1.85, -1.4), (0.95, -2.08)
ATRIL = (2.25, -0.4, 1.42)
CUBO, PASO = 0.19, 0.235  # lado del cubo y separación de las cuentas, con la placa a escala 1
PLACA_0, PLACA_1 = (-0.85, -0.17, 1.03, -50.0, 0.0, 1.0), (XM, -0.6, 2.12, -8.0, 0.0, 1.9)
K, HOMBRO, BRAZO, CADERA = 0.79, (0.3, -0.02, 0.86), 0.58, 0.48
ESCALON = 0.5  # alto de la escalerilla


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


def coloca(p, pose):
    """Punto `p` de una pieza con pose (x, y, z, vuelco, ladeo, talla)."""
    x, y, z = (v * pose[5] for v in p)
    y, z = gira((y, z), pose[3])
    z, x = gira((z, x), pose[4])
    return x + pose[0], y + pose[1], z + pose[2]


# Las láminas: (x, y, z, vuelco, talla). Con vuelco positivo, el borde de arriba sale primero de la pantalla.
DENTRO_O, DENTRO_V = (XO, 0.54, ZL, 0.0, 1.0), (XV, 0.54, ZL, 0.0, 1.0)
ABIERTA_O, ABIERTA_V = (XO, -0.15, ZL + 0.03, 0.0, 1.06), (XV, -0.15, ZL + 0.03, 0.0, 1.06)
MEDIAS = (XV, 0.42, ZL, 18.0, 1.0)
OCRE_POSE = pista((1, DENTRO_O), (12, DENTRO_O), (16, (XO, 0.56, ZL, 12.0, 1.0)), (19, (XO, 0.5, ZL, 21.0, 1.0)),
                  (20, (XO, 0.53, ZL, 18.0, 1.0)), (22, (XO, 0.53, ZL, 18.0, 1.0)), (23, (XO, 0.56, ZL, 15.0, 1.0)),
                  (26, (XO, -0.34, ZL, 0.0, 1.0)), (29, (XO, -0.2, ZL + 0.03, 0.0, 1.12)), (30, ABIERTA_O))
OCRE_PLIEGUE = pista((1, 180.0), (24, 180.0), (28, -9.0), (29, 0.0))
VIOLETA_POSE = pista((1, DENTRO_V), (33, DENTRO_V), (34, DENTRO_V), (36, (XV, 0.36, ZL, 23.0, 1.0)),
                     (38, (XV, 0.5, ZL, 13.0, 1.0)), (39, (XV, 0.33, ZL, 25.0, 1.0)), (41, (XV, 0.48, ZL, 14.0, 1.0)),
                     (42, MEDIAS), (54, MEDIAS), (55, (XV, 0.37, ZL, 22.0, 1.0)), (58, DENTRO_V), (189, DENTRO_V),
                     (191, (XV, 0.52, ZL, 17.0, 1.0)), (193, (XV, -0.34, ZL, 0.0, 1.0)),
                     (196, (XV, -0.2, ZL + 0.04, 0.0, 1.14)), (198, ABIERTA_V))
VIOLETA_PLIEGUE = pista((1, 0.0), (188, 0.0), (189, 180.0), (191, 180.0), (195, -9.0), (197, 0.0))
DENTRO_2, ABIERTA_2 = (0.0, 0.13, 1.22, 0.0, 0.66), (0.0, -0.16, 1.27, 0.0, 0.8)
VECINA_POSE = pista((1, DENTRO_2), (110, DENTRO_2), (112, (0.0, 0.11, 1.22, 16.0, 0.66)),
                    (114, (0.0, -0.45, 1.24, 0.0, 0.68)), (117, (0.0, -0.2, 1.28, 0.0, 0.86)), (119, ABIERTA_2),
                    (132, ABIERTA_2), (133, DENTRO_2))
VECINA_PLIEGUE = pista((1, 180.0), (112, 180.0), (116, -9.0), (118, 0.0), (132, 0.0), (133, 180.0))

TECLADO_1 = (1.5, -1.42, 1.3, 68.0, 34.0)
_VUELO = dict(valores_lanza(4, 8, TECLADO_1[:3], TECLA_1[:3], 0.16))
_SACA = pista((1, TECLA_0), (2, suma(TECLA_0, (0.0, 0.0, -0.05, 0.0, 0.0))), (4, TECLADO_1))


def teclado(f):
    """Pose completa: sale de pie de la caja y llega tumbado a la mesa."""
    if f <= 4:
        return (*_SACA(f), 1.0)
    vuelco, ladeo = mezcla(TECLADO_1[3:], TECLA_1[3:], suave(min(1, (f - 4) / 4)))
    return (*_VUELO[min(f, 8)], vuelco, ladeo, 1.0)


# La placa, su cuenta del medio y el cubo. Poses completas: (x, y, z, vuelco, ladeo, talla).
_BOTE_PLACA = pista((1, PLACA_0), (134, PLACA_0), (135, (-0.85, -0.17, 1.06, -38.0, 0.0, 0.96)),
                    (139, (XM, -0.68, 2.2, -2.0, 0.0, 2.04)), (142, PLACA_1), (183, PLACA_1),
                    (184, (XM, -0.56, 2.02, -14.0, 0.0, 1.84)), (186, (XM, -0.64, 2.24, -2.0, 0.0, 2.02)),
                    (188, PLACA_1), (189, PLACA_1), (190, (XM, -0.6, 2.16, -8.0, 0.0, 1.9)), (195, PLACA_0))
_LADEA_PLACA = pista((144, 0.0), (146, 5.0), (149, -6.0), (152, 2.0), (153, 0.0), (166, 0.0))


def placa(f):
    p = _BOTE_PLACA(f)
    return (*p[:4], p[4] + _LADEA_PLACA(f), p[5])


def ranura(f):
    """Centro de la tercera cuenta."""
    return coloca((0, -0.1, 0), placa(f))


LADO = CUBO * PLACA_1[5]
QUITADO = suma(ranura(167), (0.02, -0.4, -0.08))
CAE_CUBO = (-0.95, -0.56, T + LADO / 2)
BOLA_0, BOLA_1, BOLA_2 = (0.66, -1.26, 1.56), (0.3, -1.04, 2.23), (-0.18, -1.08, 2.22)  # por encima de la cabeza
_CAIDA = dict(valores_lanza(170, 173, QUITADO, CAE_CUBO, 0.05))
_TIRON = pista((168, ranura(167)), (170, QUITADO))
_BOLA = pista((167, BOLA_0), (178, BOLA_0), (179, suma(BOLA_0, (0.0, 0.0, -0.06))), (181, BOLA_1),
              (182, BOLA_2), (183, ranura(183)))
_RESALTO = pista((146, 0.55), (148, 1.36), (150, 0.95), (152, 1.0))
_LADEA_CUBO = pista((146, 0.0), (148, 62.0), (150, 14.0), (152, 22.0), (167, 22.0), (170, 0.0), (173, -90.0))


def cubo(f):
    """(centro, ladeo, talla): en la placa, en la mano, en el aire y rodando sobre sus aristas hacia la izquierda."""
    if f < 167:
        return ranura(f), _LADEA_CUBO(f) + placa(f)[4], PLACA_1[5] * _RESALTO(f)
    if f <= 173:
        return (_TIRON(f) if f <= 170 else _CAIDA[f]), _LADEA_CUBO(f), PLACA_1[5]
    t = min(1, (f - 173) / 4)
    avance = 180 * (1 - (1 - t) ** 1.6)
    vueltas = min(1, int(avance // 90))
    a = avance - 90 * vueltas
    arista = CAE_CUBO[0] - LADO / 2 - LADO * vueltas
    r = LADO / 2 ** 0.5
    return (arista + r * cos(deg(45 + a)), CAE_CUBO[1], T + r * sin(deg(45 + a))), -90.0 - avance, PLACA_1[5]


def bola(f):
    """(centro, talla) de la tercera cuenta de latón."""
    if 167 <= f < 183:
        return _BOLA(f), PLACA_1[5]
    return ranura(f), placa(f)[5] * (1 - 0.15 * (f - 143) if 143 < f < 146 else 1)


# La lupa: el mango gira en el plano de la lente, que mira a la cámara.
R_LUPA, MANGO = 0.46, 1.0
LENTE = pista((65, (-1.22, -1.4, 0.92)), (67, (-1.28, -1.4, 0.88)), (71, (0.3, -0.8, 2.42)), (73, (0.28, -0.78, 2.4)),
              (76, (0.28, -0.78, 2.4)), (77, (0.33, -0.78, 2.42)), (81, (-0.76, -1.04, 2.14)),
              (83, (-0.7, -1.04, 2.19)),
              (87, (-0.7, -1.04, 2.19)), (91, (-1.08, -1.12, 1.9)), (94, (-1.0, -1.11, 1.96)))
MANGO_G = pista((65, 165.0), (67, 165.0), (71, 238.0), (77, 238.0), (81, 300.0), (87, 300.0), (91, 328.0), (94, 325.0))


def en_mango(f, h=MANGO):
    a = deg(MANGO_G(f))
    return suma(LENTE(f), (h * cos(a), h * sin(a) * cos(deg(VUELCO)), h * sin(a) * sin(deg(VUELCO))))


# Las cartas y la mano que trae la primera.
CARTA = pista((76, (XV, 0.53, 2.3, 0.0, 0.0, 0.5)), (77, (XV, 0.53, 2.3, 0.0, 0.0, 0.5)),
              (81, (XV, -0.44, 2.36, 0.0, -7.0, 1.08)), (84, (XV, -0.35, 2.3, 0.0, 0.0, 1.0)),
              (91, (XV, -0.35, 2.3, 0.0, 0.0, 1.0)), (95, (0.0, -0.8, 1.98, -4.0, 9.0, 1.1)),
              (97, (0.05, -0.75, 2.03, -3.0, 6.0, 1.06)))
SOLAPA = pista((87, -13.5), (88, -8.0), (91, -202.0), (93, -188.0))
MANO_0, MUNON = (0.76, 0.56, 2.62), (0.74, 0.55, 2.66)
AGARRE = (0.55, 0.0, 0.02)
_LLEGA = pista((88, MANO_0), (91, coloca(AGARRE, CARTA(91))))


def mano_ajena(f):
    return _LLEGA(f) if f <= 91 else coloca(AGARRE, CARTA(f))


SALE, FUERA = (XV, 0.53, 2.64, 0.0, 0.0, 0.5), (0.62, -0.05, 2.74, 0.0, -10.0, 0.66)
TOCA, SUELO = (2.25, -0.5, 1.5, -35.0, 0.0, 0.7), (2.1, -0.98, 0.62, 14.0, -6.0, 0.7)
APOYADA = (2.12, -0.6, 0.577, -22.0, 0.0, 0.7)
_IDA = dict(valores_lanza(156, 160, FUERA[:3], TOCA[:3], 0.42))
_VUELTA = dict(valores_lanza(160, 163, TOCA[:3], SUELO[:3], 0.42))


def devuelta(f):
    """La carta que no encuentra a nadie: sale de la pantalla, pega en el atril, cae y queda apoyada en su zócalo."""
    if f <= 156:
        return mezcla(SALE, FUERA, f - 155)
    if f <= 160:
        t = (f - 156) / 4
        return (*_IDA[f], mezcla(0.0, -35.0, t), mezcla(-10.0, 0.0, t) + 24 * sin(pi * t), mezcla(0.66, 0.7, t))
    if f <= 163:
        t = (f - 160) / 3
        return (*_VUELTA[f], mezcla(TOCA[3], SUELO[3], t), mezcla(0.0, SUELO[4], t) - 24 * sin(pi * t), 0.7)
    return mezcla(SUELO, APOYADA, suave((f - 163) / 2) if f < 165 else 1)


# El puesto vecino: (x, y, talla), y el biombo, que se pliega hacia la izquierda.
VECINO = pista((1, (1.85, 1.7, 0.56)), (101, (1.85, 1.7, 0.56)), (102, (1.85, 1.74, 0.55)), (107, (2.03, -0.19, 1.03)),
               (109, (2.03, -0.15, 1.0)), (132, (2.03, -0.15, 1.0)), (133, (1.85, 1.7, 0.56)))
BIOMBO = pista((1, 14.0), (99, 14.0), (100, 9.0), (104, 82.0), (106, 79.0), (132, 79.0), (133, 14.0))
CAJA = pista((1, CAJA_0), (102, CAJA_0), (106, (0.9, -2.12)), (108, CAJA_1))


# Las personas ----------------------------------------------------------------------------------------


class Guion:
    """Papel de una persona: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Con rumbo 0 mira a la cámara; con 90, a la derecha de la imagen. Las manos van a un punto del cuerpo («c», sin
    escalar) o de la escena («e», función de la pose); el brazo apunta hacia él y se estira lo justo."""

    def __init__(self, planta, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.planta, self.anda, self.manos = planta, anda, manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def pierna(self, f):
        """Apertura de las piernas en grados: con los pies juntos al empezar y al acabar cada paso."""
        for a, b in self.anda:
            if a < f < b:
                return 26 * sin(2 * pi * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return self.planta + self.sube(f)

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


def _tecla_a(f):
    return coloca((-0.47, 0.0, 0.05), teclado(f))


def _tecla_b(f):
    return coloca((-0.3, -0.19, 0.03), teclado(f))


def _en_cubo(f):
    return suma(cubo(f)[0], (0.1, -0.2, -0.1))


def _en_bola(f):
    return suma(bola(f)[0], (0.08, -0.06, -0.21))


def lados(x, y, z):
    return (-x, y, z), (x, y, z)


CAE_I, CAE_D = lados(0.4, -0.08, 0.31)
ALTO_I, ALTO_D = lados(0.56, -0.28, 1.3)
ABRE_I, ABRE_D = lados(0.8, -0.3, 0.86)
JARRA_I, JARRA_D = lados(0.44, -0.3, 0.52)
SENALA, BARBILLA, SUSTO = (-0.3, -0.62, 1.14), (-0.12, -0.38, 0.98), (0.56, -0.36, 1.16)
IZQ, CENTRO, SUBIDA = (-1.75, -1.1), (-0.6, -1.02), (0.2, -1.06)

INFORMATICA = Guion(
    planta=S,
    cuerpo=((1, (1.02, -1.5)), (4, (1.02, -1.5)), (8, (0.1, -0.99)), (12, (0.1, -0.99)), (19, (-0.85, -1.2)),
            (22, (-0.85, -1.2)), (29, IZQ), (67, IZQ), (72, CENTRO), (132, CENTRO), (133, IZQ), (166, IZQ),
            (167, SUBIDA)),
    rumbo=((1, 80), (4, 84), (8, 150), (12, 150), (15, 235), (19, 170), (22, 170), (25, 255), (29, 395), (32, 395),
           (33, 140), (54, 140), (59, 25), (64, 25), (65, 40), (67, 40), (72, 150), (76, 150), (81, 170), (98, 170),
           (99, 70), (120, 75), (126, 150), (132, 150), (133, 125), (154, 125), (159, 80), (166, 80), (167, 215),
           (178, 215), (182, 285), (184, 285), (189, 290), (194, 360), (200, 360)),
    sube=((1, 0.0), (28, 0.0), (29, 0.07), (31, 0.0), (48, 0.0), (49, 0.05), (50, 0.0), (76, 0.0), (78, 0.08),
          (80, 0.0), (91, 0.0), (93, 0.08), (95, 0.0), (112, 0.0), (114, 0.08), (116, 0.0), (135, 0.0), (137, 0.07),
          (139, 0.0), (160, 0.0), (162, 0.08), (164, 0.0), (166, 0.0), (167, ESCALON), (179, ESCALON),
          (181, ESCALON + 0.06), (184, ESCALON), (195, ESCALON), (196, ESCALON + 0.07), (198, ESCALON)),
    # Tronco: adelante, de lado (+ a su izquierda) y lo que baja.
    tronco=((1, (4, 0, 0)), (2, (16, 0, 0.05)), (4, (-4, 0, 0)), (8, (16, 0, 0.04)), (10, (10, 0, 0)), (13, (2, 0, 0)),
            (19, (-8, 0, 0)), (22, (-8, 0, 0)), (25, (4, 0, 0)), (29, (-6, 0, 0)), (32, (0, 0, 0)),
            (33, (0, 0, 0)), (36, (12, 0, 0)), (38, (-6, 0, 0)), (39, (14, 0, 0)), (41, (-4, 0, 0)), (43, (4, 0, 0)),
            (46, (0, 9, 0)), (49, (0, -9, 0)), (52, (4, 6, 0)), (54, (4, 6, 0)), (56, (10, 0, 0)), (60, (-9, 0, 0.02)),
            (62, (-4, 0, 0)), (64, (-4, 0, 0)), (65, (8, 0, 0.02)), (67, (14, 0, 0.05)), (71, (-4, 0, 0)),
            (73, (2, 0, 0)), (76, (2, 0, 0)),
            (78, (-10, 0, 0)), (82, (0, 0, 0)), (87, (0, 0, 0)), (89, (8, 0, 0)), (94, (-13, 0, 0.02)),
            (97, (-8, 0, 0)),
            (98, (-8, 0, 0)), (99, (0, 0, 0)), (102, (-8, 0, 0)), (107, (8, 0, 0)), (109, (2, 0, 0)),
            (115, (-6, 0, 0)), (120, (0, 0, 0)),
            (122, (-4, -8, 0)), (126, (11, 0, 0)), (128, (7, 0, 0)), (132, (7, 0, 0)), (133, (0, 0, 0)),
            (135, (10, 0, 0)),
            (139, (-10, 0, 0)), (142, (-3, 0, 0)), (144, (-3, 0, 0)), (148, (12, 0, 0)), (151, (8, 0, 0)),
            (154, (8, 0, 0)),
            (157, (-4, 0, 0)), (161, (10, 0, 0)), (165, (4, 0, 0)), (167, (4, 0, 0)), (170, (-6, 0, 0)),
            (174, (8, 0, 0)),
            (177, (2, 0, 0)), (179, (-3, 0, 0.03)), (183, (8, 0, 0)), (187, (0, 0, 0)), (192, (4, 0, 0.03)),
            (196, (-6, 0, 0)), (198, (-3, 0, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (14, 0, 0)), (4, (2, 0, 0)), (8, (18, 0, 0)), (11, (-8, 0, -20)), (19, (-20, 0, 0)), (22, (-20, 0, 0)),
            (26, (-8, 0, 20)), (29, (-10, 0, 24)), (32, (-6, 0, 24)), (33, (-14, 0, 0)), (54, (-16, 0, 0)),
            (59, (6, 0, 0)), (61, (4, 10, 0)), (64, (4, 10, 0)), (65, (10, 0, -50)), (67, (10, 0, -40)),
            (72, (-20, 0, 0)),
            (76, (-20, 0, 0)), (81, (-22, 0, 0)), (98, (-22, 0, 0)), (99, (-4, 0, 0)), (120, (-6, 0, 6)),
            (126, (-18, 0, 0)), (132, (-18, 0, 0)), (133, (4, 0, -10)), (139, (-20, 0, 0)), (154, (-16, 0, 0)),
            (158, (-20, 0, 4)), (161, (-4, 0, 6)), (164, (12, 0, 0)), (166, (12, 0, 0)), (167, (-4, 0, 0)),
            (170, (0, 0, 0)),
            (173, (22, 0, 20)), (177, (20, 0, 42)), (181, (-6, 0, 0)), (187, (-4, 0, 0)), (194, (-4, 0, 0)),
            (196, (-12, 0, 0)), (198, (-8, 0, 0))),
    anda=((4, 8), (12, 16), (16, 20), (22, 26), (26, 29), (67, 70), (70, 73), (122, 126)),
    manos={
        -1: ((1, "e", _tecla_b), (9, "e", _tecla_b), (12, "c", CAE_I), (24, "c", CAE_I), (29, "c", ALTO_I),
             (32, "c", ALTO_I), (33, "c", JARRA_I), (43, "c", JARRA_I), (46, "c", BARBILLA), (54, "c", BARBILLA),
             (60, "c", ABRE_I), (64, "c", ABRE_I), (65, "e", en_mango), (98, "e", en_mango), (99, "c", CAE_I),
             (110, "c", CAE_I), (115, "c", ALTO_I), (119, "c", JARRA_I), (122, "c", JARRA_I), (126, "c", SENALA),
             (132, "c", SENALA), (133, "c", CAE_I), (144, "c", CAE_I), (148, "c", SENALA), (155, "c", SENALA),
             (159, "c", CAE_I), (163, "c", ABRE_I), (166, "c", ABRE_I), (167, "e", _en_bola), (184, "e", _en_bola),
             (188, "c", JARRA_I), (190, "c", CAE_I), (195, "c", ALTO_I), (200, "c", ALTO_I)),
        1: ((1, "e", _tecla_a), (9, "e", _tecla_a), (12, "c", CAE_D), (24, "c", CAE_D), (29, "c", ALTO_D),
            (32, "c", ALTO_D), (33, "c", JARRA_D), (54, "c", JARRA_D), (60, "c", ABRE_D), (64, "c", ABRE_D),
            (65, "c", CAE_D), (76, "c", CAE_D), (79, "c", ABRE_D), (84, "c", CAE_D), (90, "c", CAE_D), (94, "c", SUSTO),
            (98, "c", SUSTO), (99, "c", CAE_D), (110, "c", CAE_D), (115, "c", ALTO_D), (119, "c", JARRA_D),
            (132, "c", JARRA_D), (133, "c", CAE_D), (137, "c", ABRE_D), (142, "c", CAE_D), (159, "c", CAE_D),
            (163, "c", ABRE_D), (166, "c", ABRE_D), (167, "e", _en_cubo), (170, "e", _en_cubo), (173, "c", ABRE_D),
            (178, "c", JARRA_D), (190, "c", CAE_D), (195, "c", ALTO_D), (200, "c", ALTO_D)),
    },
)

OTRO = Guion(  # quien usa el puesto vecino, en las coordenadas de ese puesto
    planta=0.0,
    cuerpo=((1, (0.34, -0.7)),),
    rumbo=((1, 205), (111, 205), (116, 360), (120, 360), (125, 320), (132, 320), (133, 205)),
    sube=((1, 0.0), (114, 0.0), (116, 0.1), (118, 0.0)),
    tronco=((1, (0, 0, 0)), (103, (-8, 0, 0)), (108, (9, 0, 0)), (110, (0, 0, 0)), (113, (10, 0, 0.04)),
            (116, (-6, 0, 0)),
            (119, (0, 0, 0)), (132, (0, 0, 0))),
    cabeza=((1, (-8, 0, 0)), (111, (-14, 0, 0)), (116, (-10, 0, 0)), (120, (-4, 0, 0)), (126, (-10, 0, -20)),
            (132, (-10, 0, -20)), (133, (-8, 0, 0))),
    anda=((112, 116),),
    manos={
        -1: ((1, "c", CAE_I), (112, "c", CAE_I), (116, "c", JARRA_I), (132, "c", JARRA_I), (133, "c", CAE_I)),
        1: ((1, "c", CAE_D), (112, "c", CAE_D), (116, "c", (0.5, -0.2, 1.4)), (118, "c", (0.56, -0.2, 1.36)),
            (132, "c", (0.56, -0.2, 1.36)), (133, "c", CAE_D)),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for lado in (-1, 1):
        for f in range(1, FIN + 1):
            a, b = INFORMATICA.tramo_mano(lado, f)
            if a[1:] == b[1:] and a[1] == "e":
                falta = hypot(*resta(INFORMATICA.a_la_escena(INFORMATICA.mano(lado, f), f), a[2](f)))
                estira = INFORMATICA.brazo(lado, f)[1][2]
                if falta > 0.02 or estira > 1.5:
                    salida.append(f"pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, s = VECINO(120)
    escena = dict(
        pantalla=(XM - 0.95, FRENTE - 0.03, ZM + 0.7),
        placa=coloca((0.56, -0.04, 0.1), PLACA_1),
        vecina=(x - 0.14 * s, y - 0.2 * s, 1.3 * s + S),
        abre=(XO, -0.2, ZL - 0.1),
        cuelga=(XV, -0.12, ZL + 0.12),
        lupa=coloca((0, -0.15, -0.1), CARTA(98)),
        vecino=(x + 0.44 * s, y - 0.3 * s, 1.72 * s + S),
        falla=suma(ranura(150), (0, -0.2, 0)),
        corrige=(XV, -0.2, ZL + 0.52),
        foco=(XM, -0.2, 1.75),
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


def sigue(ob, pose):
    """Mueve `ob` con una pose completa: sitio, vuelco y ladeo, y talla."""
    graba(ob, "location", lambda f: tuple(pose(f)[:3]))
    graba(ob, GIRO, lambda f: (deg(pose(f)[3]), deg(pose(f)[4]), 0))
    graba(ob, "scale", lambda f: (pose(f)[5],) * 3)


# Piezas ----------------------------------------------------------------------------------------------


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


def marco(par, ancho, alto, grueso, fondo, color, pos=Z, canto=0.01):
    """Marco rectangular de una pieza, de cara a la cámara."""
    def cuadro(a, h):
        return [(-a / 2, -h / 2), (a / 2, -h / 2), (a / 2, h / 2), (-a / 2, h / 2)]
    c = 2 * canto
    dentro = cuadro(ancho - 2 * grueso + c, alto - 2 * grueso + c)
    return chapa(par, [cuadro(ancho - c, alto - c), dentro], fondo, color, pos, FRONT, "Marco", canto)


def hacer_lamina(par, color, claro, toldo):
    """Lámina-página en dos mitades: banda de color y dos bloques. Devuelve la lámina y la mitad que se pliega."""
    g = group("Lámina", par)
    box(g, (0, 0, MEDIA / 2 + 0.004), (1.2, 0.03, MEDIA), MARFIL, 0.012)
    box(g, (0, -0.014, MEDIA - 0.115), (1.16, 0.022, 0.2), lit(color, 0.25), 0.009)
    for i in range(2):
        cyl(g, (-0.49 + i * 0.1, -0.029, MEDIA - 0.115), 0.034, 0.014, CREMA, 0.004, FRONT, n=20)
    box(g, (0.24, -0.029, MEDIA - 0.115), (0.52, 0.014, 0.07), claro, 0.005)
    if toldo:  # festón de tienda
        for i in range(6):
            tono = CREMA if i % 2 else color
            cyl(g, (-0.475 + i * 0.19, -0.02, MEDIA - 0.225), 0.088, 0.02, tono, 0.006, FRONT, n=28)
    else:  # lomo de carpeta
        box(g, (-0.4, -0.012, MEDIA - 0.235), (0.3, 0.02, 0.07), color, 0.008)
    box(g, (-0.29, -0.014, 0.17), (0.5, 0.022, 0.26), claro, 0.009)
    for i in range(3):
        corto = 0.1 * (i == 2)
        box(g, (0.29 - corto / 2, -0.014, 0.255 - i * 0.085), (0.46 - corto, 0.022, 0.034), GRIS_3, 0.007)
    b = group("Mitad de abajo", g, (0, 0.021, 0))
    box(b, (0, -0.021, -MEDIA / 2 - 0.004), (1.2, 0.03, MEDIA), MARFIL, 0.012)
    box(b, (0.19, -0.035, -0.25), (0.7, 0.022, 0.36), claro, 0.009)
    box(b, (0.19, -0.048, -0.37), (0.56, 0.014, 0.05), color, 0.005)
    for i in range(3):
        box(b, (-0.37, -0.035, -0.12 - i * 0.13), (0.3 - 0.09 * (i % 2), 0.022, 0.04), GRIS_3, 0.007)
    box(b, (0, -0.035, -0.56), (1.04, 0.022, 0.06), GRIS_3, 0.008)
    return g, b


def anima_lamina(par, color, claro, toldo, pose, pliegue):
    g, b = hacer_lamina(par, color, claro, toldo)
    sigue(g, lambda f: (*pose(f)[:4], 0.0, pose(f)[4]))
    graba(b, GIRO, lambda f: (deg(pliegue(f)), 0, 0))


def hacer_visto(par, sitio, giro, llega, hasta, talla=1.0):
    """Disco menta con su visto, que aparece botando en la pose `llega`."""
    g = group("Visto", par, sitio)
    d = group("Disco", g, Z, (0, 0, deg(giro)), talla)
    cyl(d, Z, 0.3, 0.08, lit(mint, 0.7), 0.022, FRONT, n=56)
    ring(d, (0, -0.036, 0), 0.25, 0.013, PORCELANA, rot=FRONT)
    line(d, [(-0.125, -0.05, 0.0), (-0.035, -0.05, -0.1), (0.14, -0.05, 0.11)], 0.03, PORCELANA)
    crece = pista((llega - 2, HIDE), (llega, 1.25), (llega + 1, 0.92), (llega + 2, 1.0), (hasta, 1.0),
                  (hasta + 1, HIDE))
    graba(g, "scale", lambda f: (crece(f),) * 3)
    salta = pista((llega - 2, 0.0), (llega, 0.16), (llega + 2, 0.0))
    graba(g, "location", lambda f: suma(sitio, (0, 0, salta(f))))


def hacer_teclado(par, ancho):
    """Teclado porcelana con cuatro filas de teclas."""
    k = ancho / 0.98
    box(par, Z, (ancho, 0.34 * k, 0.05 * k), PORCELANA, 0.014)
    box(par, (0, 0, 0.022 * k), (ancho - 0.05 * k, 0.3 * k, 0.014), GRIS_3, 0.004)
    for fila in range(4):
        y = (0.105 - fila * 0.07) * k
        if ancho < 0.9:
            box(par, (0, y, 0.036 * k), (0.86 * k, 0.052 * k, 0.026 * k), CREMA if fila < 3 else POLVO, 0.004)
            continue
        for x, a in ((-0.18, 0.5), (0.27, 0.34)) if fila < 3 else ((-0.34, 0.18), (0.1, 0.64)):
            box(par, (x * k, y, 0.036 * k), (a * k, 0.052 * k, 0.026 * k), CREMA if fila < 3 else POLVO, 0.006)


def hacer_monitor(e):
    """El monitor: pie, caja, pantalla apagada y encendida, y el hueco gris. Devuelve el grupo de las láminas."""
    m = group("Monitor", e, (XM, YM, T))
    c = group("Cabezal", m, (-XM, -YM, -T))
    cyl(m, (0, 0.04, 0.025), 0.46, 0.05, PORCELANA, 0.016, n=64)
    ring(m, (0, 0.04, 0.05), 0.4, 0.009, brass())
    box(m, (0, 0.06, 0.34), (0.3, 0.1, 0.6), GRIS_3, 0.03)
    box(m, (0, 0.002, 0.3), (0.1, 0.03, 0.34), brass(rims), 0.01)
    box(c, (XM, YM, ZM), (2.9, 2 * (YM - FRENTE), 1.8), PORCELANA, 0.06)
    box(c, (XM, YM + 0.15, ZM - 0.1), (1.3, 0.1, 0.9), NIEBLA, 0.04)
    marco(c, 2.8, 1.7, 0.045, 0.05, GRIS_3, (XM, FRENTE, ZM), 0.012)
    box(c, (XM, FRENTE - 0.006, ZM - 0.874), (0.34, 0.03, 0.022), brass(), 0.006)
    apagada = group("Pantalla apagada", c)
    box(apagada, (XM, FRENTE - 0.003, ZM), (2.7, 0.02, 1.6), CARA, 0.006)
    for x, a in ((-0.5, 0.16), (-0.2, 0.07)):  # reflejos
        box(apagada, (XM + x, FRENTE - 0.014, ZM), (a, 0.012, 1.3), POLVO_2, 0.004, (0, deg(24), 0))
    visible(apagada, (1, 8))
    viva = group("Pantalla encendida", c)
    box(viva, (XM, FRENTE - 0.003, ZM), (2.7, 0.02, 1.6), lit(PANTALLA, 0.5), 0.006)
    box(viva, (XM, FRENTE - 0.018, ZM + 0.7), (2.6, 0.02, 0.12), POLVO_3, 0.008)
    box(viva, (XM + 0.16, FRENTE - 0.03, ZM + 0.7), (1.9, 0.014, 0.06), CREMA, 0.005)
    for i, color in enumerate((GRIS_2, GRIS, AMBAR)):
        cyl(viva, (XM - 1.2 + i * 0.1, FRENTE - 0.03, ZM + 0.7), 0.032, 0.014, color, 0.004, FRONT, n=20)
    for x in (XO, XV):  # huellas donde irán las láminas
        marco(viva, 1.16, 1.28, 0.02, 0.016, POLVO_2, (x, FRENTE - 0.016, ZL - 0.02), 0.004)
    visible(viva, (9, FIN))
    hueco = group("Hueco", c)
    box(hueco, (XV, FRENTE - 0.02, ZL - 0.02), (1.2, 0.02, 1.32), GRIS, 0.008)
    box(hueco, (XV, FRENTE - 0.03, ZL - 0.02), (0.98, 0.014, 1.1), GRIS_2, 0.005)
    for s in (-1, 1):
        for d in (-1, 1):
            box(hueco, (XV + s * 0.545, FRENTE - 0.032, ZL - 0.02 + d * 0.28), (0.03, 0.016, 0.3), CREMA, 0.005)
            box(hueco, (XV + d * 0.26, FRENTE - 0.032, ZL - 0.02 + s * 0.605), (0.28, 0.016, 0.03), CREMA, 0.005)
    visible(hueco, (57, 191))
    salta = pista((8, 0.0), (9, 0.05), (10, -0.02), (11, 0.0))
    meneo = temblor((34, 43), (55, 63), (192, 199))
    tiembla = pista((126, 0.0), (127, 1.0), (128, -0.9), (129, 0.7), (130, -0.4), (131, 0.0))
    graba(m, "location", lambda f: (XM, YM, T + salta(f) + 0.05 * abs(tiembla(f))))
    graba(m, GIRO, lambda f: (0, deg(1.2 * meneo(f) + 4.5 * tiembla(f)), 0))
    return c


def hacer_aro(e):
    """Aro de carga ámbar: un arco grueso con cabeza que gira sobre una pista clara."""
    ve = group("Aro", e, (XV, -0.12, ZL + 0.06))
    ring(ve, (0, 0.02, 0), 0.42, 0.03, PORCELANA, rot=FRONT)
    g = group("Arco", ve)
    ring(g, (0, -0.02, 0), 0.42, 0.062, lit(AMBAR, 0.5), a0=0.1, a1=1.35 * pi, rot=FRONT)
    ball(g, (0.42 * cos(0.1), -0.02, 0.42 * sin(0.1)), 0.105, lit(AMBAR, 0.7), n=24)
    talla = pista((44, HIDE), (46, 1.12), (47, 1.0), (54, 1.0), (55, 1.1), (57, HIDE))
    graba(ve, "scale", lambda f: (talla(f),) * 3)
    vuelta = pista((44, 0.0), (52, 470.0), (54, 470.0), (57, 560.0))
    graba(g, GIRO, lambda f: (0, deg(vuelta(f)), 0))


def hacer_mesa(e):
    """Mesa de haya, atril de la placa, taza y teclado."""
    x, y, ancho, fondo = -0.34, 0.12, 3.12, 1.76
    box(e, (x, y, T - 0.04), (ancho, fondo, 0.08), HAYA, 0.03)
    box(e, (x, y, T - 0.115), (ancho - 0.2, fondo - 0.2, 0.09), HAYA_2, 0.02)
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(e, (x + s * (ancho / 2 - 0.17), y + d * (fondo / 2 - 0.15), S + 0.19), 0.045, 0.4, HAYA_3, 0.01, n=20,
                top=0.07)
    for s in (-1, 1):  # cajones bajo el tablero
        box(e, (x + s * 1.02, y - fondo / 2 + 0.09, T - 0.15), (0.72, 0.04, 0.11), HAYA, 0.012)
        box(e, (x + s * 1.02, y - fondo / 2 + 0.066, T - 0.15), (0.2, 0.024, 0.024), brass(), 0.007)
    px, py = PLACA_0[:2]
    box(e, (px, py, T + 0.02), (1.0, 0.34, 0.04), HAYA_3, 0.012)
    box(e, (px, py - 0.18, T + 0.045), (1.0, 0.03, 0.09), brass(), 0.009)
    box(e, (px, py + 0.055, T + 0.115), (0.8, 0.045, 0.2), HAYA_3, 0.012, (deg(-50), 0, 0))
    t = group("Taza", e, (-0.06, -0.3, T))
    cyl(t, (0, 0, 0.01), 0.11, 0.02, MARFIL, 0.007, n=32)
    cyl(t, (0, 0, 0.1), 0.06, 0.16, POLVO_2, 0.018, n=32, top=0.075)
    cyl(t, (0, 0, 0.176), 0.062, 0.014, CARTON_3, 0.004, n=28)
    ring(t, (0.085, 0, 0.1), 0.042, 0.014, POLVO_2, rot=FRONT)
    bote = pista((8, 0.0), (9, 0.05), (10, 0.0), (126, 0.0), (128, 0.06), (130, 0.0), (173, 0.0), (174, 0.05),
                 (176, 0.0))
    graba(t, "location", lambda f: (-0.06, -0.3, T + bote(f)))
    k = group("Teclado", e)
    hacer_teclado(k, 0.98)
    sigue(k, teclado)


def hacer_caja(e):
    """Caja de cartón abierta, con sus solapas, la cinta y el plástico arrugado."""
    g = group("Caja", e)
    a, b, h = 0.84, 0.64, 0.5
    box(g, (0, 0, 0.02), (a - 0.02, b - 0.02, 0.04), CARTON_3, 0.008)
    for s in (-1, 1):
        box(g, (s * (a / 2 - 0.02), 0, h / 2), (0.04, b - 0.01, h), CARTON, 0.01)
        box(g, (0, s * (b / 2 - 0.02), h / 2 - 0.003), (a - 0.084, 0.034, h), CARTON, 0.01)
    box(g, (0, -b / 2 - 0.003, h / 2), (0.14, 0.014, h - 0.03), CARTON_2, 0.004)
    for x in (-0.2, 0.2):  # asas troqueladas
        box(g, (x, -b / 2 - 0.002, 0.34), (0.13, 0.012, 0.045), CARTON_3, 0.005)
    tiembla = temblor((3, 11), (103, 112))
    for s in (-1, 1):
        p = group("Solapa de lado", g, (s * a / 2, 0, h))
        box(p, (s * 0.1, 0, 0.012), (0.2, b - 0.03, 0.022), CARTON_2, 0.007)
        graba(p, GIRO, lambda f, s=s: (0, deg(s * (22 + 26 * tiembla(f))), 0))
        p = group("Solapa de frente", g, (0, s * b / 2, h))
        box(p, (0, s * 0.085, 0.012), (a - 0.03, 0.17, 0.022), CARTON_2, 0.007)
        graba(p, GIRO, lambda f, s=s: (deg(-s * (26 + 26 * tiembla(f))), 0, 0))
    p = group("Plástico", g, (0.06, 0.04, 0.34))
    for x, y, z, r in ((0.18, 0.08, 0.06, 0.16), (0.14, -0.1, 0.02, 0.15), (-0.01, 0.06, 0.04, 0.15)):
        ball(p, (x, y, z), (r, r * 0.9, r * 0.8), NIEBLA, n=10)
    infla = pista((1, 1.0), (2, 0.85), (5, 1.5), (7, 1.05), (9, 1.15), (102, 1.15), (105, 1.4), (108, 1.15))
    graba(p, "scale", lambda f: (1, 1, infla(f)))
    graba(g, "location", lambda f: (*CAJA(f), S))


def hacer_placa(e):
    """Placa de dirección: tira marfil con cinco cuentas de latón. El marco cambia de latón a menta al corregirla."""
    g = group("Placa", e)
    box(g, Z, (1.3, 0.06, 0.3), MARFIL, 0.02)
    dorado = group("Marco de latón", g)
    marco(dorado, 1.34, 0.34, 0.035, 0.085, brass())
    visible(dorado, (1, 183))
    menta = group("Marco menta", g)
    marco(menta, 1.37, 0.37, 0.055, 0.095, lit(mint, 0.8))
    visible(menta, (184, FIN))
    for i in range(-2, 3):
        cyl(g, (i * PASO, -0.032, 0), 0.112, 0.014, CARTON_3, 0.004, FRONT, n=36)
        if i:
            ball(g, (i * PASO, -0.1, 0), 0.105, brass(), n=36)
    sigue(g, placa)
    b = group("Tercera cuenta", e)
    ball(b, Z, 0.105, brass(), n=36)
    graba(b, "location", lambda f: bola(f)[0])
    graba(b, "scale", lambda f: (HIDE if 146 <= f <= 166 else bola(f)[1],) * 3)
    c = group("Cubo", e)
    box(c, Z, (CUBO,) * 3, lit(CORAL, 0.3), 0.016)
    for s in (-1, 1):  # una equis en la cara de delante
        box(c, (0, -CUBO / 2 - 0.001 * (s + 2), 0), (CUBO * 0.86, 0.008, 0.022), CREMA, 0.003, (0, deg(45 * s), 0))
    graba(c, "location", lambda f: cubo(f)[0])
    graba(c, GIRO, lambda f: (0, deg(cubo(f)[1]), 0))
    graba(c, "scale", lambda f: (cubo(f)[2] if f >= 146 else HIDE,) * 3)


def hacer_carta(par, sello):
    """Sobre marfil de canto cian con su solapa y el papel de dentro. Devuelve el sobre, la solapa y el papel."""
    g = group("Carta", par)
    marco(g, 0.99, 0.66, 0.035, 0.094, lit(CIAN, 0.4), (0, -0.034, 0), 0.01)
    box(g, (0, 0.0, 0), (0.94, 0.024, 0.61), MARFIL, 0.008)
    box(g, (0, -0.062, -0.09), (0.935, 0.024, 0.42), CREMA, 0.008)
    for s in (-1, 1):  # pliegues del bolsillo
        box(g, (s * 0.27, -0.073, -0.12), (0.5, 0.01, 0.014), GRIS_3, 0.003, (0, deg(-33 * s), 0))
    if sello:
        cyl(g, (0, -0.11, -0.1), 0.12, 0.07, lit(CORAL, 0.4), 0.026, FRONT, n=36)
    papel = group("Papel", g)
    box(papel, (0, -0.031, 0), (0.84, 0.014, 0.54), PORCELANA, 0.005)
    for i in range(3 if sello else 0):
        box(papel, (-0.06 * (i == 2), -0.039, 0.2 - i * 0.08), (0.62 - 0.12 * (i == 2), 0.01, 0.032), GRIS, 0.004)
    solapa = group("Solapa", g, (0, -0.02, 0.29), (deg(-16), 0, 0))
    chapa(solapa, [[(-0.44, 0), (0, -0.3), (0.44, 0)]], 0.016, POLVO_3, Z, FRONT, "Solapa", 0.005)
    return g, solapa, papel


def hacer_cartas(e):
    """La carta de la pantalla con la mano que la trae, y la que no encuentra a nadie en el atril."""
    ve = group("Carta enviada", e)
    g, solapa, papel = hacer_carta(ve, True)
    sigue(g, CARTA)
    graba(solapa, GIRO, lambda f: (deg(SOLAPA(f)), 0, 0))
    sale = pista((88, 0.0), (92, 0.32), (94, 0.27))
    graba(papel, "location", lambda f: (0, 0, sale(f)))
    visible(ve, (77, 98))
    ve = group("Mano que la envía", e)
    m = group("Mano", ve)
    ball(m, (0.02, 0.0, 0), (0.1, 0.085, 0.14), PIEL_2, n=24)
    cyl(m, (-0.09, -0.105, 0.05), 0.036, 0.2, PIEL_2, 0.03, EJE_X, n=18)
    for i in range(4):
        cyl(m, (-0.07, 0.055, 0.105 - i * 0.068), 0.032, 0.2, PIEL_2, 0.028, EJE_X, n=16)
    graba(m, "location", mano_ajena)
    graba(m, GIRO, lambda f: (0, deg(CARTA(f)[4]), 0))

    def hacia_dentro(f):
        return apunta(resta(MUNON, mano_ajena(f)) if f > 88 else (0, 1, 0.3))
    puno = group("Puño", ve)
    cyl(puno, (0, 0, -0.15), 0.15, 0.1, CREMA, 0.02, n=32, top=0.12)
    manga = group("Manga", ve)
    cyl(manga, (0, 0, -0.57), 0.135, 0.86, MANGA_AJENA, 0.02, n=32)
    for pieza in (puno, manga):
        graba(pieza, "location", mano_ajena)
        graba(pieza, GIRO, hacia_dentro)
    graba(manga, "scale", lambda f: (1, 1, max(0.05, hypot(*resta(MUNON, mano_ajena(f))))))
    visible(ve, (89, 98))
    ve = group("Carta devuelta", e)
    g, _, _ = hacer_carta(ve, False)
    sigue(g, lambda f: devuelta(min(166, max(155, f))))
    visible(ve, (155, 166))


def hacer_lupa(e):
    """Lupa enorme de latón, sin cristal opaco, para que el hueco se vea dentro."""
    ve = group("Lupa a la vista", e)
    g = group("Lupa", ve, Z, (deg(VUELCO), 0, 0))
    ring(g, Z, R_LUPA, 0.045, brass())
    ring(g, (0, 0, 0.016), R_LUPA - 0.058, 0.016, PORCELANA)
    ring(g, Z, R_LUPA - 0.13, 0.016, PORCELANA, a0=0.6 * pi, a1=0.95 * pi)
    m = group("Mango", g)
    cyl(m, (R_LUPA + 0.08, 0, 0), 0.045, 0.14, brass(rims), 0.01, EJE_X, n=24)
    cyl(m, (R_LUPA + 0.38, 0, 0), 0.06, 0.48, HAYA_3, 0.022, EJE_X, n=28)
    cyl(m, (R_LUPA + 0.63, 0, 0), 0.05, 0.05, brass(), 0.014, EJE_X, n=24)
    graba(g, "location", LENTE)
    graba(m, GIRO, lambda f: (0, 0, deg(MANGO_G(f))))
    visible(ve, (65, 98))


def hacer_atril(e, giro):
    """Atril vacío, con la silueta de la carta que falta, y el aviso coral que salta al rebotar."""
    x, y, z = ATRIL
    ve = group("Atril a la vista", e)
    g = group("Atril", ve, (x, y, S))
    box(g, (0, 0.05, 0.15), (0.56, 0.3, 0.3), HAYA_2, 0.03)
    box(g, (0, 0.05, 0.02), (0.64, 0.36, 0.04), HAYA_3, 0.012)
    cyl(g, (0, 0.05, 0.62), 0.05, 0.7, HAYA_3, 0.01, n=24)
    cyl(g, (0, 0.05, 0.31), 0.09, 0.05, brass(), 0.016, n=28)
    t = group("Tablero", g, (0, 0, z - S), (deg(-35), 0, 0))
    box(t, (0, 0.02, 0), (0.94, 0.05, 0.62), HAYA, 0.02)
    marco(t, 0.96, 0.64, 0.05, 0.07, HAYA_3, (0, 0.01, 0), 0.012)
    box(t, (0, -0.05, -0.3), (0.94, 0.12, 0.04), HAYA_3, 0.012)
    marco(t, 0.68, 0.45, 0.024, 0.016, GRIS, (0, -0.008, 0.01), 0.004)
    meneo = temblor((160, 165))
    graba(g, GIRO, lambda f: (deg(-7 * meneo(f)), deg(5 * meneo(f)), 0))
    d = group("Aviso", ve, (x, y + 0.24, z + 0.66), (0, 0, deg(giro)))
    cyl(d, Z, 0.24, 0.07, lit(CORAL, 0.6), 0.02, FRONT, n=48)
    cyl(d, (0, 0.01, -0.38), 0.026, 0.36, brass(), 0.006, n=16)
    for i, s in enumerate((-1, 1)):
        box(d, (0, -0.04 - 0.003 * i, 0), (0.28, 0.02, 0.055), PORCELANA, 0.008, (0, deg(45 * s), 0))
    talla = pista((159, HIDE), (161, 1.25), (163, 1.0), (166, 1.0), (167, HIDE))
    graba(d, "scale", lambda f: (talla(f),) * 3)
    visible(ve, (133, FIN))


def hacer_escalerilla(e):
    """Escalerilla de haya de dos peldaños, para llegar a la placa."""
    g = group("Escalerilla", e, (SUBIDA[0], SUBIDA[1], S))
    box(g, (0, 0, ESCALON - 0.03), (0.56, 0.38, 0.06), HAYA, 0.018)
    box(g, (0, -0.28, ESCALON / 2 - 0.02), (0.56, 0.26, 0.05), HAYA, 0.016)
    for s in (-1, 1):
        box(g, (s * 0.24, 0, ESCALON / 2 - 0.03), (0.05, 0.3, ESCALON - 0.06), HAYA_3, 0.012)
        box(g, (s * 0.24, -0.28, ESCALON / 4 - 0.022), (0.05, 0.22, ESCALON / 2 - 0.044), HAYA_3, 0.012)
    visible(g, (167, FIN))


def hacer_persona(par, guion, nombre, torso, manga, piel, adorno):
    """Persona articulada que sigue su guion; `adorno` le pone la ropa y el pelo."""
    raiz = group(nombre, par)
    c = group("Cuerpo", raiz, Z, Z, K)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.11, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.105)
        box(p, (0, -0.04, -0.435), (0.16, 0.27, 0.09), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.pierna(f)), 0, 0))
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.21), 0.22, 0.5, torso, 0.08, top=0.205)
    cyl(t, (0, 0, 0.48), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.095, manga)
        cyl(b, (0, 0, -0.24), 0.068, 0.48, manga, 0.02, top=0.09)
        cyl(b, (0, 0, -0.475), 0.074, 0.05, GRIS_3, 0.012)
        ball(b, (0, 0, -BRAZO), 0.082, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.205), piel)
    ball(n, (0, -0.19, 0.115), (0.028, 0.026, 0.03), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.155), (0.021, 0.013, 0.029), ink, n=14)
        ball(n, (s * 0.198, 0, 0.14), (0.025, 0.035, 0.045), piel, n=14)
    line(n, [(-0.05, -0.183, 0.07), (0, -0.19, 0.058), (0.05, -0.183, 0.07)], 0.009, MONO, soft=True)
    adorno(t, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def aire_informatica(t, n):
    """Chaleco ocre abierto sobre camisa clara, con bolsillos, y moño castaño."""
    cyl(t, (0, 0.004, 0.19), 0.243, 0.43, OCRE, 0.05, top=0.226)
    box(t, (0, -0.208, 0.2), (0.11, 0.07, 0.44), CREMA, 0.02)
    for s in (-1, 1):
        box(t, (s * 0.135, -0.218, 0.1), (0.1, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(32 * s)))
        box(t, (s * 0.062, -0.236, 0.2), (0.018, 0.03, 0.4), brass(), 0.006)
    ring(t, (0, 0, 0.45), 0.1, 0.028, CREMA)
    ball(n, (0, 0.05, 0.19), (0.214, 0.18, 0.2), MONO)
    ball(n, (0, 0.17, 0.37), 0.105, MONO)
    ring(n, (0, 0.14, 0.31), 0.07, 0.02, OCRE, rot=(deg(-28), 0, 0))


def aire_vecino(t, n):
    """Jersey azul gris con cuello claro y pelo corto oscuro."""
    cyl(t, (0, 0, -0.02), 0.228, 0.06, AZUL_2, 0.016)
    ring(t, (0, 0, 0.45), 0.1, 0.03, CREMA)
    box(t, (0, -0.212, 0.22), (0.3, 0.03, 0.06), CREMA, 0.012)
    ball(n, (0, 0.045, 0.2), (0.215, 0.18, 0.2), PELO)
    ball(n, (-0.05, -0.08, 0.32), (0.14, 0.1, 0.06), PELO, n=18)


def hacer_vecino(e, giro):
    """El puesto vecino, más pequeño, con quien lo usa, y el biombo bajo que lo tapa."""
    g = group("Puesto vecino", e)
    box(g, (0, 0.06, 0.47), (1.46, 0.72, 0.06), HAYA, 0.02)
    box(g, (0, 0.06, 0.415), (1.3, 0.58, 0.06), HAYA_2, 0.016)
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(g, (s * 0.62, 0.06 + d * 0.26, 0.2), 0.03, 0.4, HAYA_3, 0.008, n=16, top=0.045)
    cyl(g, (0, 0.14, 0.512), 0.22, 0.03, PORCELANA, 0.01, n=40)
    box(g, (0, 0.17, 0.64), (0.14, 0.05, 0.26), GRIS_3, 0.014)
    box(g, (0, 0.14, 1.24), (1.3, 0.18, 1.0), PORCELANA, 0.04)
    box(g, (0, 0.049, 1.24), (1.18, 0.02, 0.88), lit(PANTALLA, 0.5), 0.006)
    box(g, (0, 0.036, 1.62), (1.1, 0.016, 0.07), POLVO_3, 0.006)
    t = group("Teclado vecino", g, (-0.22, -0.17, 0.513))
    hacer_teclado(t, 0.5)
    anima_lamina(g, VIOLETA, VIOLETA_2, True, VECINA_POSE, VECINA_PLIEGUE)
    hacer_visto(g, (0.44, -0.25, 1.74), giro, 118, 132, 0.72)
    hacer_persona(g, OTRO, "Quien usa el puesto vecino", AZUL, AZUL, PIEL_2, aire_vecino)
    graba(g, "location", lambda f: (*VECINO(f)[:2], S))
    graba(g, "scale", lambda f: (VECINO(f)[2],) * 3)
    ancho = 0.5
    for i in range(3):
        h = group("Hoja del biombo", e)
        box(h, (ancho / 2, 0, 0.66), (ancho - 0.02, 0.036, 1.24), HAYA_3, 0.012)
        box(h, (ancho / 2, 0, 0.66), (ancho - 0.1, 0.05, 1.12), POLVO_3 if i % 2 else CREMA, 0.01)
        box(h, (ancho / 2, 0, 0.024), (ancho - 0.08, 0.07, 0.05), HAYA_3, 0.01)
        sentido = 1 if i % 2 else -1

        def esquina(f, i=i, sentido=sentido):
            a = deg(BIOMBO(f))
            return 1.1 + i * ancho * cos(a), 1.05 - sentido * ancho * sin(a) / 2, S - 0.008 + 0.004 * i
        graba(h, "location", esquina)
        graba(h, GIRO, lambda f, sentido=sentido: (0, 0, deg(sentido * BIOMBO(f))))


def hacer_fondo(e):
    """Alfombra, panel de fieltro con papeles prendidos, lámpara de pie y planta."""
    cyl(e, (0, 0, S - 0.006), 2.62, 0.012, POLVO, 0.004, n=112)
    for r, color in ((2.5, CREMA), (2.38, POLVO_2)):
        ring(e, (0, 0, S - 0.004), r, 0.014, color)
    x, y, ancho, alto = -0.6, 1.5, 3.3, 3.5
    box(e, (x, y, (S + alto) / 2), (ancho - 0.06, 0.07, alto - S - 0.06), POLVO_2, 0.02)
    marco(e, ancho, alto - S, 0.07, 0.12, HAYA, (x, y, (S + alto) / 2), 0.016)
    for i in range(2):
        box(e, (x - 0.54 + i * 1.08, y - 0.037, (S + alto) / 2), (0.018, 0.014, alto - S - 0.18), POLVO_3, 0.005)
    viento = temblor((8, 16), (17, 22), (26, 31), (36, 43), (47, 52), (56, 63), (68, 74), (78, 85), (90, 97),
                     (102, 109), (114, 120), (126, 131), (136, 142), (146, 153), (158, 165), (171, 177), (183, 188),
                     (192, 199))
    for i, (px, color) in enumerate(((-1.72, CREMA), (-1.12, OCRE_2), (-0.42, CREMA), (0.24, POLVO_3), (0.72, CREMA))):
        p = group("Papel prendido", e, (px, y - 0.06, 3.38))
        box(p, (0, 0, -0.13), (0.26, 0.014, 0.28), color, 0.005)
        box(p, (0, -0.009, -0.16), (0.17, 0.012, 0.04), GRIS, 0.004)
        ball(p, (0, -0.02, -0.03), 0.026, brass(), n=14)
        graba(p, GIRO, lambda f, i=i: (0, deg(9 * viento(f) * (-1) ** i), 0))
    x, y = 1.5, 2.3
    cyl(e, (x, y, S + 0.02), 0.22, 0.06, CARA, 0.02, n=40)
    cyl(e, (x, y, 1.85), 0.03, 2.94, brass(), 0.006, n=20)
    pantalla = group("Pantalla de la lámpara", e, (x, y, 3.3))
    cyl(pantalla, (0, 0, 0.02), 0.325, 0.44, lit(CREMA, 0.35), 0.02, n=56, top=0.23)
    ring(pantalla, (0, 0, -0.195), 0.322, 0.014, brass())
    graba(pantalla, GIRO, lambda f: (0, deg(5 * viento(f)), 0))
    m = group("Planta", e, (-2.38, 0.45, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, BARRO, 0.03, top=0.23)
    ring(m, (0, 0, 0.36), 0.225, 0.024, BARRO)
    cyl(m, (0, 0, 0.365), 0.2, 0.02, CARTON_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((180, 5, 1.95), (80, 9, 1.5), (250, 12, 1.55), (200, 15, 1.1),
                                            (290, 20, 1.15), (110, 20, 0.85), (225, 26, 0.72), (350, 10, 1.3))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.016, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.14, 0.27), HOJA if i % 2 else HOJA_2, n=16)
    graba(mata, GIRO, lambda f: (0, deg(6 * viento(f)), 0))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_fondo(e)
    hacer_mesa(e)
    hacer_caja(e)
    cabezal = hacer_monitor(e)
    anima_lamina(cabezal, OCRE, OCRE_2, False, OCRE_POSE, OCRE_PLIEGUE)
    anima_lamina(cabezal, VIOLETA, VIOLETA_2, True, VIOLETA_POSE, VIOLETA_PLIEGUE)
    hacer_visto(cabezal, (XO + 0.6, -0.27, 2.9), giro, 29, FIN)
    hacer_visto(cabezal, (XV + 0.56, -0.27, 2.9), giro, 197, FIN)
    hacer_aro(e)
    hacer_placa(e)
    hacer_cartas(e)
    hacer_lupa(e)
    hacer_atril(e, giro)
    hacer_escalerilla(e)
    hacer_vecino(e, giro)
    hacer_persona(e, INFORMATICA, "Informática", CREMA, CREMA, PIEL, aire_informatica)
    return dict(ACCIONES)
