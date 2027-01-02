"""La criba: un tablero cereza donde cada ficha prueba las reglas de arriba abajo y decide la primera que vale.

Cada compuerta tiene un hueco con forma y acaba en punta: la punta ocre tira a la izquierda (bandeja ocre, sin proxy) y
la turquesa, a la derecha (bandeja turquesa, el proxy). La ficha espera de pie en la repisa de la compuerta. Si encaja,
entra en el hueco y la compuerta se la lleva a su canal; si no, rebota y la rodea por la derecha: nunca cruza un hueco
ajeno.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  reglas     1 se adelanta la redonda; el disco entra (7), sale a la izquierda y cae en la ocre (12)     reposo 13
            14 se adelanta la triangular; el triángulo rodea la primera y entra en la suya (21)          reposo 25
            26 se adelanta la cuadrada; el cuadrado rodea las dos, entra (33) y se apila (36)            reposo 37-38
  resto     39 el triángulo toca la redonda (44), rebota y pasa a la repisa de la segunda (50)           reposo 50-51
            52 encaja (56) y va a la ocre (61); un cerrojo cierra la tercera (60), que no se mira        reposo 62-63
            64 se abre el cerrojo; la estrella pasa de largo por las tres y cae en la turquesa (72)      reposo 75-76
  ninguna   77 la estrella prueba la redonda (82) y rebota                                               reposo 85-86
            87 prueba la triangular (92) y rebota                                                        reposo 95-96
            97 prueba la cuadrada (102) y rebota                                                         reposo 104-105
           106 cae en la turquesa (110) y salta un disco menta (112)                                     reposo 113-114
  primera  115 dos compuertas; el disco con muesca asoma y baja a la repisa de la ancha (120)            reposo 122-125
           126 entra por la ancha (129), que se lo lleva a la izquierda (133)                            reposo 134-135
           136 cae en la bandeja ocre (141) y da un bote                                                 reposo 145-146
  segunda  147 la de la muesca se adelanta, en ámbar (150)                                               reposo 155-156
           157 se abre y se cierra dos veces (159 y 163), esperando                                      reposo 166
           167 le cae encima una manta gris (172) y se apaga                                             reposo 175-176
  cambia   177 la persona de Informática la engancha con la pértiga (181) y la saca                      reposo 187
           188 las dos se cruzan en el aire y encajan en el sitio de la otra (195)                       reposo 197-198
           199 el disco entra en la suya (203), va al canal derecho y cae en la turquesa (208)           reposo 209-210
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims
from props import ring

CAMERA = (6.9, 1.7, 20, 15)
ACCIONES = dict(reglas=[1, 38], resto=[39, 76], ninguna=[77, 114], primera=[115, 146], segunda=[147, 176],
                cambia=[177, 210])
# Las fichas contra los topes o en pleno rebote, las compuertas abiertas y la manta y las dos compuertas en el aire.
EXTREMOS = [9, 18, 22, 29, 34, 45, 47, 58, 68, 73, 83, 89, 93, 99, 103, 111, 117, 128, 133, 142, 159, 163, 168, 170,
            179, 185, 191, 193, 206]
# La ficha en la tercera repisa, el disco en la ancha, la compuerta de la muesca ya adelantada y el disco en la suya.
LATE_ANCHORS = {"ninguna": 102, "primera": 129, "segunda": 150, "cambia": 203}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "regla1": (-0.4528, 0.2918, 2.659),  # la redonda (1-114); en las acciones de dos, la compuerta de arriba
    "regla2": (-0.3844, 0.2042, 2.0287),  # la triangular (1-114)
    "regla3": (-0.3159, 0.1166, 1.3984),  # la cuadrada (1-114); en las acciones de dos, la compuerta de abajo
    "directo": (-0.7358, -0.5804, 0.9014),  # la bandeja ocre (siempre)
    "proxy": (0.4619, 0.3554, 0.9014),  # la bandeja turquesa (siempre)
    "reglas": (-0.9244, -0.0142, 2.6503),  # la punta ocre de la redonda (1-38)
    "resto": (-0.8087, -0.0648, 2.02),  # la punta ocre de la triangular, que acepta el triángulo (39-63)
    "ninguna": (0.0396, 0.1489, 1.4528),  # la cuadrada, la última que rechaza la estrella (102-106)
    "primera": (-0.6852, 0.0045, 2.4746),  # el disco con muesca, dentro de la ancha (129-137)
    "segunda": (-0.2346, 0.175, 1.6632),  # la compuerta de la muesca, abajo (150-171)
    "cambia": (-0.1754, 0.424, 2.5692),  # la compuerta de la muesca, ya arriba, con el disco (203)
    "foco": (-0.4186, 0.248, 2.3438),  # entre las dos compuertas de arriba
}

S = 0.36  # suelo
FIN = ACCIONES["cambia"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"
TRES, DOS = (1, 114), (115, FIN)  # cuándo hay tres compuertas y cuándo dos

CEREZA, CEREZA_2, CEREZA_3 = "#9c3f3a", "#6f2b2b", "#b9605a"
OCRE, OCRE_2, TURQUESA, TURQUESA_2 = "#c98f3a", "#9c6c26", "#1f9a94", "#157570"
PLACA, MARFIL, CREMA, CIAN = "#a9c3d8", "#f1e7d0", "#f7efdc", "#16c3dc"
CORAL, HONDO, TINTA = "#e5604d", "#251519", "#7f94ab"
MANTA, MANTA_2, SUELO, SUELO_2 = "#9299a5", "#747c89", "#cdd6dc", "#b3c0ca"
PELO, PIEL, HOJA, HOJA_2, MADERA = "#5a3425", "#e0a67c", "#4f9070", "#74b08c", "#94683f"

# Tablero: coordenadas propias (u a la derecha, y hacia el fondo, v hacia arriba), con la cara del panel en y = 0.
SITIO, VUELTA, CAE_ATRAS = (-0.3, 0.35, 0.46), 18.0, 10.0
MEDIO, ALTO = 1.46, 3.07  # hueco interior del marco y altura total
FRENTE, FICHA_F, AVANZA = -0.19, 0.12, 0.1  # cara de las compuertas, grueso de la ficha, lo que se adelantan
Y = -0.43  # plano por el que viajan las fichas, por delante de las compuertas
DENTRO = -0.155  # la ficha, metida en su hueco
PIE = 0.25  # del centro de cualquier ficha a su borde de abajo
BALDA = 2.548  # la cola de arriba
V1, V2, V3 = 2.18, 1.54, 0.9  # las tres compuertas
VA, VB = 2.08, 1.16  # las dos
R_ANCHA = 0.35
HUNDE = PIE - R_ANCHA + 0.004  # el disco pequeño se apoya abajo del hueco ancho
CANAL_I, CANAL_D = -0.99, 0.835
TOPES = ((1.28, 1.93), (1.28, 1.28))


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
            if f <= f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def camino(*claves):
    """Como `pista`, pero sin pararse. Un punto puede ser una función de la pose: así la ficha sigue a su compuerta."""
    def sitio(p, f):
        return p(f) if callable(p) else p

    def valor(f):
        if f <= claves[0][0]:
            return sitio(claves[0][1], f)
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(sitio(a, f), sitio(b, f), (f - f0) / (f1 - f0))
        return sitio(claves[-1][1], f)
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


def golpes(*tabla):
    """Golpe seco en cada (pose, fuerza): entero en su pose, un poco en contra en la siguiente y nada después."""
    def valor(f):
        return sum(k * {0: 1.0, 1: -0.35}.get(f - g, 0.0) for g, k in tabla)
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_escena(p):
    """De las coordenadas del tablero, inclinado y girado, a las de la escena."""
    c, s = cos(deg(CAE_ATRAS)), sin(deg(CAE_ATRAS))
    x, y = gira((p[0], p[1] * c + p[2] * s), VUELTA)
    return suma(SITIO, (x, y, p[2] * c - p[1] * s))


# Formas: contornos (x, z) en sentido contrario a las agujas, todas con el borde de abajo en -PIE.
def circulo(r, n=72):
    return [(r * cos(2 * pi * i / n), r * sin(2 * pi * i / n)) for i in range(n)]


def _estrella():
    puntas = [(0.285 if i % 2 == 0 else 0.128, pi / 2 + pi * i / 5) for i in range(10)]
    baja = PIE - 0.285 * cos(pi / 5)
    return [(r * cos(a), r * sin(a) - baja) for r, a in puntas]


def _muesca():
    abre = asin(0.085 / PIE)
    vuelta = [pi / 2 + abre + (2 * pi - 2 * abre) * i / 60 for i in range(61)]
    return [(PIE * cos(a), PIE * sin(a)) for a in vuelta] + [(0.085, 0.085), (-0.085, 0.085)]


FORMAS = dict(disco=circulo(PIE), triangulo=[(-0.28, -PIE), (0.28, -PIE), (0, 0.235)],
              cuadrado=[(-0.225, -PIE), (0.225, -PIE), (0.225, 0.2), (-0.225, 0.2)], estrella=_estrella(),
              muesca=_muesca(), ancha=circulo(R_ANCHA))


def crece(contorno, d):
    """El mismo contorno, `d` más grande por todos los lados (o más pequeño si es negativo)."""
    salida, n = [], len(contorno)
    for i, p in enumerate(contorno):
        normales = []
        for a, b in ((contorno[i - 1], p), (p, contorno[(i + 1) % n])):
            dx, dz = b[0] - a[0], b[1] - a[1]
            largo = hypot(dx, dz)
            normales.append((dz / largo, -dx / largo))
        (ax, az), (bx, bz) = normales
        k = d / (1 + ax * bx + az * bz)
        salida.append((p[0] + (ax + bx) * k, p[1] + (az + bz) * k))
    return salida


# Las compuertas --------------------------------------------------------------------------------------


class Compuerta:
    """Una regla: su hueco, hacia dónde apunta y su sitio en cada pose (corrimiento, avance, tamaño y giro)."""

    def __init__(self, forma, lado, v, corre, sale_, tiembla, luces, medio=0.43, alto=0.295, vuelo=None, ladeo=None,
                 v2=None):
        self.forma, self.lado, self.v, self.v2, self.medio, self.alto = forma, lado, v, v2, medio, alto
        self.corre, self.luces, self.vuelo = pista(*corre), luces, vuelo
        self.ladeo = ladeo
        self.sale, self.talla = sale_
        self.tiembla = temblor(*tiembla)

    def sitio(self, f):
        if self.vuelo and 177 <= f <= 198:
            return self.vuelo(f)
        return self.corre(f), -AVANZA * self.sale(f), self.v2 if self.v2 and f > 198 else self.v

    def giro(self, f):
        return 3.5 * self.tiembla(f) + (self.ladeo(f) if self.ladeo else 0.0)

    def hueco(self, hunde=0.0):
        """La ficha, metida en el hueco, con la compuerta donde esté."""
        return lambda f: suma(self.sitio(f), (0, DENTRO, hunde))


def sale(*arranques):
    """Avance y tamaño: en cada (pose, hasta) coge impulso hacia atrás, sale, se pasa un poco y ha vuelto en `hasta`."""
    avance, talla = [], []
    for a, b in arranques:
        avance += [(a, 0.0), (a + 1, -0.15), (a + 3, 1.15), (a + 4, 1.0), (b - 2, 1.0), (b, 0.0)]
        talla += [(a, 1.0), (a + 1, 0.95), (a + 3, 1.13), (a + 5, 1.0)]
    return pista(*avance), pista(*talla)


LADEO_B = pista((182, 0.0), (185, 9.0), (187, 5.0), (188, 5.0), (190, -4.0), (192, 12.0), (195, 0.0))
LADEO_A = pista((188, 0.0), (189, 4.0), (192, -14.0), (195, 0.0))
# Las dos se cruzan en el aire: la de la muesca sube por delante y por la derecha; la ancha baja por la izquierda.
VUELO_B = camino((177, (0, 0, VB)), (182, (0, 0, VB)), (183, (0.03, -0.1, VB)), (184, (0.16, -0.3, VB + 0.03)),
                 (185, (0.36, -0.46, VB + 0.03)), (186, (0.47, -0.53, VB - 0.02)), (187, (0.44, -0.5, VB)),
                 (188, (0.44, -0.5, VB)), (189, (0.5, -0.54, VB - 0.07)), (190, (0.6, -0.64, 1.35)),
                 (191, (0.64, -0.76, 1.62)), (192, (0.58, -0.76, 1.86)), (193, (0.42, -0.64, 1.99)),
                 (194, (0.18, -0.36, 2.07)), (195, (0, 0.012, VA)), (196, (0, -0.05, VA)), (197, (0, 0, VA)))
VUELO_A = camino((177, (0, 0, VA)), (188, (0, 0, VA)), (189, (0, -0.1, VA)), (190, (-0.22, -0.34, 2.0)),
                 (191, (-0.5, -0.42, 1.8)), (192, (-0.58, -0.42, 1.5)), (193, (-0.46, -0.36, 1.27)),
                 (194, (-0.2, -0.18, 1.18)), (195, (0, 0.012, VB)), (196, (0, -0.05, VB)), (197, (0, 0, VB)))

G1 = Compuerta("disco", -1, V1, ((7, 0.0), (9, -0.34), (10, -0.34), (13, 0.0)), sale((1, 13), (39, 48), (77, 87)),
               ((15, 20), (27, 32), (43, 49), (66, 71), (81, 87)),
               ((amber, 3, 6), (mint, 7, 11), (CORAL, 16, 18), (CORAL, 28, 29), (amber, 41, 43), (CORAL, 44, 47),
                (amber, 65, 66), (CORAL, 67, 69), (amber, 79, 81), (CORAL, 82, 86)))
G2 = Compuerta("triangulo", -1, V2,
               ((21, 0.0), (22, -0.34), (23, -0.34), (25, 0.0), (56, 0.0), (58, -0.34), (59, -0.34), (62, 0.0)),
               sale((14, 25), (51, 62), (86, 97)), ((29, 34), (68, 73), (91, 97)),
               ((amber, 16, 20), (mint, 21, 24), (amber, 53, 55), (mint, 56, 60), (amber, 68, 68), (CORAL, 69, 71),
                (amber, 88, 91), (CORAL, 92, 96)))
G3 = Compuerta("cuadrado", -1, V3, ((33, 0.0), (34, -0.34), (35, -0.34), (37, 0.0)), sale((26, 38), (96, 107)),
               ((59, 63), (70, 75), (101, 106)),
               ((amber, 28, 32), (mint, 33, 36), (amber, 68, 69), (CORAL, 70, 72), (amber, 98, 101), (CORAL, 102, 105)))
GA = Compuerta("ancha", -1, VA, ((130, 0.0), (131, 0.03), (133, -0.4), (134, -0.36), (138, -0.36), (142, 0.0)),
               sale((115, 142)), ((119, 124), (195, 198)), ((amber, 118, 138),), 0.46, 0.42, VUELO_A, LADEO_A, VB)
GB = Compuerta("muesca", 1, VB,
               ((157, 0.0), (159, 0.36), (161, 0.0), (163, 0.36), (165, -0.03), (166, 0.0), (203, 0.0), (205, 0.36),
                (206, 0.36), (209, 0.0)), sale((147, 172), (199, 209)), ((150, 156), (172, 176), (195, 198)),
               ((amber, 149, 171), (amber, 201, 202), (mint, 203, 207)), 0.46, 0.42, VUELO_B, LADEO_B,
               VA)


# Las fichas ------------------------------------------------------------------------------------------

ALTURA = BALDA + PIE + 0.002
COLA = (0, Y, ALTURA)  # sobre la trampilla, la siguiente en bajar
COLA_2, COLA_3 = (-0.6, Y, ALTURA), (-1.18, Y, ALTURA)
_BAJA = 0.13 + PIE + 0.003
PILA = (-1.13, -0.14, _BAJA), (-0.79, -0.3, _BAJA), (-0.45, -0.46, _BAJA)  # apiladas de canto en la bandeja ocre
OCRE_S, PROXY_S = PILA[1], (0.76, -0.3, _BAJA)
TOCA = FRENTE - AVANZA - FICHA_F / 2 - 0.002  # apoyada en la cara de una compuerta adelantada


def ante(v, u=0.0, dv=0.0, y=Y):
    return u, y, v + dv


def prueba(f, v):
    """Cinco poses desde `f`: llega a la repisa, toca, sale rebotada hacia la cámara, cae y se queda de pie."""
    return ((f, ante(v)), (f + 1, ante(v, 0, 0, TOCA)), (f + 2, ante(v, -0.03, 0.13, -0.63)),
            (f + 3, ante(v, 0.01, 0.05, -0.52)), (f + 4, ante(v)))


DISCO = camino((1, COLA), (4, COLA), (5, (0, Y, 2.52)), (6, ante(V1)), (7, G1.hueco()), (9, G1.hueco()),
               (10, (-0.82, Y, 2.1)), (11, (-1.0, Y, 1.42)), (12, PILA[0]))
TRI_1 = camino((1, COLA_2), (9, COLA_2), (12, COLA), (15, COLA), (16, ante(V1)), (17, ante(V1, 0.36, 0.05, -0.5)),
               (18, (0.84, Y, 1.94)), (19, (0.42, Y, V2 + 0.05)), (20, ante(V2)), (21, G2.hueco()), (22, G2.hueco()),
               (23, (-0.88, Y, 1.42)), (24, PILA[1]))
TRI_2 = camino((39, COLA), (42, COLA), (43, ante(V1)), (44, ante(V1, 0, 0, TOCA)), (45, ante(V1, 0.04, 0.1, -0.62)),
               (46, ante(V1, 0.44, 0.05, -0.52)), (47, (0.85, Y, 1.94)), (48, (0.46, Y, V2 + 0.06)),
               (49, ante(V2, 0, 0.05)), (50, ante(V2)), (52, ante(V2, 0, 0.013)), (54, ante(V2, 0, -0.033)),
               (55, ante(V2, 0, 0, -0.5)), (56, G2.hueco()), (58, G2.hueco()), (59, (-0.86, Y, 1.46)),
               (60, (-0.98, Y, 0.95)), (61, OCRE_S))
CUADRADO = camino((1, COLA_3), (9, COLA_3), (12, COLA_2), (20, COLA_2), (24, COLA), (27, COLA), (28, ante(V1)),
                  (29, (0.76, Y, 1.98)), (30, (0.84, Y, 1.42)), (31, (0.44, Y, V3 + 0.06)), (32, ante(V3)),
                  (33, G3.hueco()), (34, G3.hueco()), (35, (-0.86, -0.46, 0.86)), (36, PILA[2]))
ESTRELLA_1 = camino((39, COLA_2), (63, COLA_2), (65, COLA), (66, COLA), (67, ante(V1)), (68, (0.74, Y, 1.94)),
                    (69, (0.8, Y, 1.54)), (70, (0.8, Y, 1.12)), (71, (0.78, -0.38, 0.72)), (72, PROXY_S),
                    (73, suma(PROXY_S, (0, 0, 0.15))), (74, PROXY_S))
ESTRELLA_2 = camino((77, COLA), (79, COLA), (80, (0, Y, 2.48)), *prueba(81, V1), (87, ante(V1)),
                    (88, ante(V1, 0.36, 0.05, -0.5)), (89, (0.83, Y, 1.93)), (90, (0.46, Y, V2 + 0.06)),
                    *prueba(91, V2), (97, ante(V2)), (98, ante(V2, 0.36, 0.05, -0.5)), (99, (0.83, Y, 1.28)),
                    (100, (0.46, Y, V3 + 0.06)), *prueba(101, V3), (106, ante(V3)), (107, ante(V3, 0.34, 0.1, -0.5)),
                    (108, ante(V3, 0.7, 0.05, -0.46)), (109, (0.76, -0.36, 0.68)), (110, PROXY_S),
                    (111, suma(PROXY_S, (0, 0, 0.18))), (112, PROXY_S))
_ANCHA = VA + HUNDE
MUESCA_1 = camino((115, COLA), (117, suma(COLA, (0, 0, 0.035))), (118, COLA), (119, (0, Y, 2.46)), (120, ante(_ANCHA)),
                  (121, ante(_ANCHA, 0, 0.1)), (122, ante(_ANCHA)), (126, ante(_ANCHA)),
                  (128, ante(_ANCHA, 0, 0.13, -0.6)), (129, GA.hueco(HUNDE)), (137, GA.hueco(HUNDE)),
                  (138, (-0.86, Y, 1.9)), (139, (-1.0, Y, 1.4)), (140, (-0.98, Y, 0.85)), (141, OCRE_S),
                  (142, suma(OCRE_S, (0, 0, 0.22))), (143, suma(OCRE_S, (0, 0, 0.16))), (144, OCRE_S), (172, OCRE_S),
                  (173, suma(OCRE_S, (0, 0, 0.1))), (174, OCRE_S))
MUESCA_2 = camino((177, COLA), (194, COLA), (195, suma(COLA, (0, 0, 0.03))), (196, COLA), (200, COLA),
                  (201, (0, Y, 2.4)), (202, ante(VA)), (203, GB.hueco()), (205, GB.hueco()), (206, (0.82, Y, 2.0)),
                  (207, (0.83, Y, 1.15)), (208, PROXY_S))
# Cada ficha: forma, tramo en que se ve, camino, giro en el plano (+ hacia la derecha) y golpes que la aplastan.
FICHAS = (
    ("disco", (1, 38), DISCO, pista((1, 0), (2, -9), (4, 0), (9, 0), (12, -360)), golpes((6, 0.07), (12, 0.14))),
    ("triangulo", (1, 38), TRI_1, pista((16, 0), (20, 360), (22, 360), (24, 0)),
     golpes((16, 0.07), (20, 0.08), (24, 0.14))),
    ("triangulo", (39, 76), TRI_2,
     pista((39, 0), (40, -7), (42, 0), (44, 0), (45, -14), (49, 360), (52, 360), (53, 352), (55, 360), (58, 360),
     (61, 0)),
     golpes((43, 0.07), (50, 0.09), (61, 0.14))),
    ("cuadrado", (1, 38), CUADRADO, pista((28, 0), (32, 360), (34, 360), (36, 0)),
     golpes((28, 0.07), (32, 0.08), (36, 0.14))),
    ("estrella", (39, 76), ESTRELLA_1, pista((67, 0), (72, 360)), golpes((67, 0.07), (72, 0.15), (74, 0.08))),
    ("estrella", (77, 114), ESTRELLA_2,
     pista((77, 0), (78, -10), (80, 0), (82, 0), (83, -24), (84, 10), (85, 0), (87, 0), (91, 360), (92, 360), (93, 336),
           (94, 370), (95, 360), (97, 360), (101, 720), (102, 720), (103, 696), (104, 730), (105, 720), (106, 720),
           (110, 1080)),
     golpes((81, 0.07), (85, 0.06), (91, 0.07), (95, 0.06), (101, 0.07), (105, 0.06), (110, 0.15), (112, 0.08))),
    ("muesca", (115, 176), MUESCA_1,
     pista((115, 0), (116, -14), (117, 12), (118, 0), (137, 0), (141, -360), (142, -372), (144, -360)),
     golpes((120, 0.1), (122, 0.05), (141, 0.15), (144, 0.08), (174, 0.06))),
    ("muesca", (177, FIN), MUESCA_2, pista((205, 0), (208, 360)), golpes((202, 0.09), (208, 0.15))),
)
CAIDAS = (4, 15, 27, 42, 66, 79, 118, 200)  # la trampilla, abierta
ABRE = pista(*[c for s in CAIDAS for c in ((s - 1, 0.0), (s, 1.0), (s + 2, 1.0), (s + 4, 0.0))])
CERROJO = pista((56, 0.96), (57, 0.985), (60, 0.03), (61, 0.11), (62, 0.08), (64, 0.08), (67, 0.985), (68, 0.96))

# La manta: doblada sobre el marco y, al final de `segunda`, encima de la compuerta. Origen en su borde de arriba.
DOBLADA, TAPA = (1.0, -0.14, ALTO + 0.032), (-0.06, -0.275, VB + 0.452)
MANTA_S = camino((167, DOBLADA), (168, (0.96, -0.32, 3.02)), (169, (0.76, -0.75, 2.86)), (170, (0.46, -0.9, 2.5)),
                 (171, (0.16, -0.66, 2.05)), (172, TAPA), (176, TAPA), (177, DOBLADA))
MANTA_K = camino((167, (0.5, 1, 0.4)), (168, (0.56, 1, 0.46)), (170, (0.86, 1, 0.8)), (172, (1.05, 1, 1.08)),
                 (173, (0.98, 1, 0.94)), (174, (1.01, 1, 1.03)), (175, (1, 1, 1)), (176, (1, 1, 1)),
                 (177, (0.5, 1, 0.4)))
MANTA_G = pista((167, 0.0), (170, -34.0), (172, -24.0), (176, -24.0), (177, 0.0))


# La persona de Informática y su pértiga --------------------------------------------------------------

K, HOMBRO, BRAZO, CADERA = 0.82, (0.26, -0.02, 0.86), 0.5, 0.48
LARGO = 1.5
GARFIO = (0.52, FRENTE - 0.045, 0.0)  # la anilla de la compuerta de la muesca
CASA, CERCA, TIRA = (1.9, -0.3), (1.62, -0.1), (1.86, -0.22)


def anilla(f):
    u, y, v = GARFIO
    a = deg(GB.giro(f))
    return en_escena(suma(GB.sitio(f), (u * cos(a), y, -u * sin(a))))


PUNTA_0, MANO_0 = (1.54, -0.72, S + LARGO + 0.01), (1.54, -0.72, 1.08)
PUNTA = camino((1, PUNTA_0), (177, PUNTA_0), (178, suma(PUNTA_0, (0.04, 0, 0.05))), (181, anilla), (188, anilla),
               (189, anilla), (190, (0.86, -0.02, 1.98)), (191, (0.98, -0.16, 2.14)), (192, (1.08, -0.3, 2.1)),
               (195, suma(PUNTA_0, (0, 0, 0.1))), (196, PUNTA_0))
PUNO = pista((1, MANO_0), (177, MANO_0), (178, suma(MANO_0, (0.03, 0, 0.06))), (181, (1.22, -0.34, 1.3)),
             (182, (1.22, -0.34, 1.3)), (185, (1.54, -0.56, 1.25)), (186, (1.57, -0.58, 1.2)),
             (188, (1.54, -0.56, 1.22)), (191, (1.57, -0.56, 1.28)), (196, MANO_0))


def que_mira(f):
    """Lo que sigue con la vista: la ficha que se mueve, la compuerta o la manta."""
    for hasta, punto in ((13, DISCO), (25, TRI_1), (38, CUADRADO), (63, TRI_2), (76, ESTRELLA_1), (114, ESTRELLA_2),
                         (146, MUESCA_1), (166, GB.sitio), (176, MANTA_S), (198, GB.sitio), (FIN, MUESCA_2)):
        if f <= hasta:
            return en_escena(punto(f))


CUERPO = pista((177, CASA), (181, CERCA), (182, CERCA), (186, TIRA), (191, TIRA), (195, CASA))
RUMBO = pista((1, -62.0), (177, -62.0), (181, -80.0), (186, -66.0), (196, -62.0))
SALTO = pista(*[c for s, h in ((11, 0.05), (23, 0.05), (35, 0.07), (71, 0.06), (110, 0.1), (141, 0.05), (194, 0.08),
                               (207, 0.1)) for c in ((s - 1, 0.0), (s + 1, h), (s + 3, 0.0))])
# Tronco: adelante y de lado, en grados.
TRONCO = pista((1, (0, 0)), (4, (7, 0)), (9, (-3, 0)), (13, (0, 0)), (17, (6, 0)), (22, (-3, 0)), (26, (0, 0)),
               (30, (7, 0)), (36, (-4, 0)), (39, (0, 0)), (44, (9, 0)), (48, (0, 0)), (56, (6, 0)), (61, (-4, 0)),
               (64, (0, 0)), (68, (-5, 0)), (72, (8, 0)), (76, (0, 0)), (77, (0, 0)), (82, (8, 0)), (85, (0, 0)),
               (92, (8, 0)), (95, (0, 0)), (102, (8, 0)), (105, (0, 0)), (110, (-6, 0)), (114, (0, 0)), (119, (7, 0)),
               (124, (0, 0)), (129, (8, 0)), (134, (3, 0)), (141, (-6, 0)), (146, (0, 0)), (151, (8, 0)), (156, (2, 0)),
               (159, (3, 7)), (161, (2, 0)), (163, (3, 7)), (166, (0, 0)), (168, (-7, 0)), (172, (6, 0)), (176, (0, 0)),
               (177, (0, 0)), (178, (-5, 0)), (181, (14, 0)), (182, (14, 0)), (185, (-13, 0)), (187, (-7, 0)),
               (189, (-10, 0)), (191, (4, 0)), (195, (-5, 0)), (198, (0, 0)), (203, (8, 0)), (208, (-5, 0)),
               (210, (0, 0)))
ANDA = ((177, 181), (182, 186), (191, 195))
# La mano libre: colgando, en alto cuando algo sale bien, abierta mientras nadie llega, o de contrapeso.
CUELGA, ALZA, ENCOGE = (-0.33, -0.08, 0.4), (-0.42, -0.34, 1.16), (-0.5, -0.36, 0.82)
LIBRE = ((1, CUELGA), (33, CUELGA), (36, ALZA), (38, ALZA), (39, CUELGA), (43, CUELGA), (45, ENCOGE), (49, CUELGA),
         (77, CUELGA), (82, CUELGA), (84, ENCOGE), (88, CUELGA), (92, CUELGA), (94, ENCOGE), (98, CUELGA),
         (102, CUELGA), (104, ENCOGE), (107, CUELGA), (109, CUELGA), (112, ALZA), (114, ALZA), (115, CUELGA),
         (157, CUELGA), (159, ENCOGE), (165, ENCOGE), (169, CUELGA), (177, CUELGA), (181, ENCOGE), (188, ENCOGE),
         (191, ALZA), (196, CUELGA), (204, CUELGA), (207, ALZA), (210, ALZA))


def suelo(f):
    return S + SALTO(f)


def al_cuerpo(p, f):
    """De la escena al tronco, sin escalar."""
    x, y = CUERPO(f)
    a, b = TRONCO(f)
    x, y = gira((p[0] - x, p[1] - y), -RUMBO(f))
    x, y, z = x / K, y / K, (p[2] - suelo(f)) / K - CADERA
    z, x = gira((z, x), -b)
    y, z = gira((y, z), -a)
    return x, y, z + CADERA


def mano(lado, f):
    """Dónde está la mano, medido en el tronco. La derecha no suelta nunca la pértiga."""
    if lado > 0:
        return al_cuerpo(PUNO(f), f)
    for (f0, a), (f1, b) in zip(LIBRE, LIBRE[1:]):
        if f0 <= f <= f1:
            return mezcla(a, b, suave((f - f0) / (f1 - f0)))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = resta(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
    return apunta(d), (1, 1, max(0.72, min(1.3, hypot(*d) / BRAZO)))


def cabeza(f):
    """Cabeceo y giro para seguir lo que mira, con un par de poses de retraso."""
    inicio = max(a for a, _ in ACCIONES.values() if a <= f)
    vistos = [que_mira(max(inicio, f - i)) for i in range(4)]
    x, y, z = (sum(c) / 4 for c in zip(*vistos))
    cx, cy = CUERPO(f)
    dx, dy, dz = x - cx, y - cy, z - suelo(f) - 1.13 * K
    giro = (degrees(atan2(dx, -dy)) - RUMBO(f) + 180) % 360 - 180
    return -0.75 * degrees(atan2(dz, hypot(dx, dy))), max(-34.0, min(20.0, giro * 0.8))


def marcha(f):
    for a, b in ANDA:
        if a < f < b:
            return 22 * sin(2 * pi * (f - a) / (b - a))
    return 0.0


# Anclas ----------------------------------------------------------------------------------------------


def puntos():
    """Anclas en coordenadas del mundo, a escala 1."""
    locales = dict(
        regla1=(0, -0.3, V1), regla2=(0, -0.3, V2), regla3=(0, -0.3, V3), directo=(-0.76, -0.5, 0.36),
        proxy=(0.76, -0.5, 0.36), reglas=(-0.56, -0.25, V1), resto=(-0.5, -0.25, V2), ninguna=(0.3, -0.5, V3 + 0.02),
        primera=(-0.36, -0.35, _ANCHA), segunda=(0.1, -0.35, VB), cambia=(0.3, -0.35, VA), foco=(0.0, -0.3, 1.86))
    salida = {}
    for nombre, p in locales.items():
        x, y, z = en_escena(p)
        salida[nombre] = (*(round(v, 4) for v in gira((x, y), ESC)), round(z, 4))
    return salida


def anclas(cfg):
    k = cfg.get("scale", 1)
    return {n: tuple(round(v * k, 4) for v in p) for n, p in ANCHORS.items()}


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


def chapa(par, contornos, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.012):
    """Placa de un solo contorno (x, z), de pie si no se dice otra cosa; los demás son huecos. Medidas con el canto."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for i, contorno in enumerate(contornos):
        recorrido = crece(contorno, canto if i else -canto)
        sp = datos.splines.new("POLY")
        sp.points.add(len(recorrido) - 1)
        for p, (x, y) in zip(sp.points, recorrido):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def filo(par, contorno, y, r, color):
    """Cordón que recorre un contorno (x, z) cerrado."""
    return line(par, [(x, y, z) for x, z in contorno], r, color, "Filo", True)


def hacer_suelo(e):
    cyl(e, (0, 0, S - 0.006), 2.66, 0.012, SUELO, 0.004, n=112)
    ring(e, (0, 0, S), 2.44, 0.014, SUELO_2)
    alfombra = group("Alfombra", e, (-0.1, -0.1, S), Z, (1, 0.74, 1))
    cyl(alfombra, (0, 0, 0.006), 2.02, 0.016, CREMA, 0.005, n=96)
    cyl(alfombra, (0, 0, 0.012), 1.84, 0.014, TINTA, 0.004, n=96)
    cyl(alfombra, (0, 0, 0.016), 1.76, 0.014, CREMA, 0.004, n=96)


def hacer_marco(e):
    """El tablero inclinado: patines, marco cereza, panel oscuro, canales de latón y cola. Devuelve el grupo."""
    pie = group("Patines", e, (*SITIO[:2], 0), (0, 0, deg(VUELTA)))
    for s in (-1, 1):
        x = s * (MEDIO + 0.07)
        box(pie, (x, 0.2, S + 0.052), (0.18, 1.7, 0.076), CEREZA_2, 0.022)
        for y in (-0.5, 0.9):
            cyl(pie, (x, y, S + 0.093), 0.035, 0.014, brass(), 0.004, n=20)
        line(pie, [(x, 0.84, S + 0.09), (x, 0.47, 2.3)], 0.045, CEREZA_2, "Puntal")
    line(pie, [(-MEDIO - 0.07, 0.66, 1.2), (MEDIO + 0.07, 0.66, 1.2)], 0.03, brass(rims), "Travesaño")
    t = group("Tablero", e, SITIO, (deg(-CAE_ATRAS), 0, deg(VUELTA)))
    box(t, (0, 0.03, ALTO / 2), (2 * MEDIO + 0.06, 0.06, ALTO - 0.1), CEREZA_2, 0.01)
    for s in (-1, 1):
        box(t, (s * (MEDIO + 0.07), 0, ALTO / 2), (0.14, 0.2, ALTO), CEREZA, 0.03)
        box(t, (s * (MEDIO + 0.07), -0.1, ALTO / 2), (0.024, 0.014, ALTO - 0.3), CEREZA_3, 0.004)
        ball(t, (s * (MEDIO + 0.07), 0, ALTO + 0.025), 0.056, brass(), n=24)
        for v in (0.1, 1.05, 2.0, 2.97):
            cyl(t, (s * (MEDIO + 0.07), -0.104, v), 0.036, 0.018, brass(), 0.005, FRONT, n=20)
    for v, alto in ((0.065, 0.13), (ALTO - 0.07, 0.14)):
        box(t, (0, 0.002, v), (2 * MEDIO + 0.02, 0.19, alto), CEREZA, 0.028)
    box(t, (0, -0.094, ALTO - 0.07), (2 * MEDIO - 0.2, 0.014, 0.022), brass(), 0.004)
    # Canales: un fondo de latón claro a cada lado, con sus dos varillas.
    for u, ancho in ((CANAL_I, 0.6), (CANAL_D, 0.53)):
        box(t, (u, 0.0, 1.46), (ancho, 0.018, 2.06), brass("#c8a064"), 0.005)
        for s in (-1, 1):
            cyl(t, (u + s * ancho / 2, -0.022, 1.46), 0.017, 2.08, brass(), 0.004, n=16)
    # La cola: una balda con dos palomillas.
    box(t, (-1.02, -0.258, BALDA - 0.0175), (0.88, 0.5, 0.035), brass(), 0.01)
    for u in (-1.3, -0.74):
        line(t, [(u, -0.01, BALDA - 0.17), (u, -0.3, BALDA - 0.04)], 0.016, brass(rims), "Palomilla")
    return t


def hacer_trampilla(t):
    """Dos hojas de latón que se apartan para soltar la ficha."""
    for s in (-1, 1):
        h = group("Hoja", t)
        box(h, (0, -0.258, BALDA - 0.0175), (0.265, 0.5, 0.035), brass(), 0.01)
        box(h, (0, -0.512, BALDA - 0.0175), (0.1, 0.02, 0.05), TURQUESA_2, 0.006)
        graba(h, "location", lambda f, s=s: (s * (0.136 + 0.285 * ABRE(f)), 0, 0))


def hacer_topes(t):
    """Setas de goma en el canal derecho: devuelven la ficha al centro y se encogen con el golpe."""
    for (u, v), toques in zip(TOPES, (((18, 1), (29, 0.6), (47, 1), (68, 0.6), (89, 1)), ((30, 0.6), (99, 1)))):
        cyl(t, (u, -0.24, v), 0.045, 0.5, brass(), 0.01, FRONT, n=24)
        g = group("Tope", t, (u, -0.43, v))
        cyl(g, Z, 0.118, 0.15, PLACA, 0.04, FRONT, n=40)
        cyl(g, (0, -0.07, 0), 0.07, 0.03, brass(), 0.01, FRONT, n=32)
        fuerza = golpes(*toques)
        graba(g, "scale", lambda f, h=fuerza: (1 - 0.3 * h(f), 1, 1 + 0.2 * h(f)))


def hacer_compuerta(t, c, tramo):
    """Placa con su hueco, acabada en punta hacia donde manda, repisa de latón, tornillos y las luces del hueco."""
    ve = group("Compuerta a la vista", t)
    g = group("Compuerta " + c.forma, ve)
    m, h = c.medio, c.alto
    hueco = crece(FORMAS[c.forma], 0.014)
    ancho = max(x for x, _ in hueco) + 0.045
    cuerpo = [(-m, -h), (m, -h), (m + 0.17, 0), (m, h), (-m, h)]
    punta = [(ancho, -0.21), (m + 0.02, -0.21), (m + 0.135, 0), (m + 0.02, 0.21), (ancho, 0.21)]
    if c.lado < 0:
        cuerpo, punta = ([(-x, z) for x, z in reversed(p)] for p in (cuerpo, punta))
    chapa(g, [cuerpo, hueco], 0.12, PLACA, (0, FRENTE + 0.06, 0), nombre="Placa", canto=0.014)
    chapa(g, [crece(hueco, 0.022)], 0.012, HONDO, (0, FRENTE + 0.126, 0), nombre="Fondo", canto=0.003)
    filo(g, crece(hueco, 0.016), FRENTE - 0.002, 0.012, brass())
    chapa(g, [punta], 0.016, TURQUESA if c.lado > 0 else OCRE, (0, FRENTE - 0.004, 0), nombre="Punta", canto=0.004)
    for x in (-1, 1):
        for z in (-1, 1):
            cyl(g, (x * (m - 0.04), FRENTE - 0.004, z * (h - 0.04)), 0.02, 0.016, brass(rims), 0.004, FRONT, n=16)
    abajo = -R_ANCHA if c.forma == "ancha" else -PIE - 0.003
    box(g, (0, FRENTE - 0.152, abajo - 0.0165), (0.34, 0.31, 0.033), brass(), 0.01)
    if c is GB:
        ring(g, GARFIO, 0.048, 0.013, brass())
        cyl(g, (GARFIO[0], FRENTE - 0.012, 0), 0.03, 0.03, brass(rims), 0.006, FRONT, n=20)
    for color in dict.fromkeys(k for k, _, _ in c.luces):
        luz = group("Luz", g)
        chapa(luz, [crece(hueco, 0.02)], 0.012, lit(color, 1.1), (0, FRENTE + 0.121, 0), nombre="Brillo", canto=0.003)
        filo(luz, crece(hueco, 0.016), FRENTE - 0.006, 0.023, lit(color, 1.3))
        visible(luz, *[(a, b) for k, a, b in c.luces if k == color])
    graba(g, "location", c.sitio)
    graba(g, GIRO, lambda f: (0, deg(c.giro(f)), 0))
    graba(g, "scale", lambda f: (c.talla(f),) * 3)
    visible(ve, tramo)


def hacer_cerrojo(t):
    """Barra gruesa que se cruza delante de la tercera compuerta cuando ya no hace falta mirarla."""
    ve = group("Cerrojo a la vista", t)
    for u in (0.64, 1.26):
        for v in (-0.115, 0.115):
            cyl(ve, (u, -0.16, V3 + v), 0.022, 0.32, brass(rims), 0.006, FRONT, n=16)
        box(ve, (u, -0.326, V3), (0.07, 0.022, 0.3), brass(rims), 0.008)
    b = group("Cerrojo", ve)
    box(b, Z, (0.94, 0.07, 0.17), CARA, 0.024)
    box(b, (0, -0.034, 0), (0.86, 0.014, 0.05), brass(), 0.005)
    for s in (-1, 1):
        cyl(b, (s * 0.44, 0, 0), 0.06, 0.184, brass(), 0.014, n=28)
    graba(b, "location", lambda f: (CERROJO(f), -0.25, V3))
    visible(ve, TRES)


def hacer_bandeja(t, u, color, oscuro, toques, bota):
    """Cajón abierto que cuelga del travesaño; recibe el golpe, cabecea y bota."""
    g = group("Bandeja", t, (u, -0.1, 0.12))
    w = 1.38
    box(g, (0, -0.27, -0.012), (w, 0.54, 0.04), oscuro, 0.012)
    box(g, (0, -0.545, 0.05), (w + 0.02, 0.05, 0.2), color, 0.02)
    box(g, (0, -0.573, 0.05), (w - 0.5, 0.012, 0.07), CREMA, 0.005)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.02), -0.27, 0.07), (0.045, 0.53, 0.19), color, 0.018)
        cyl(g, (s * (w / 2 - 0.1), -0.574, 0.05), 0.028, 0.016, brass(), 0.005, FRONT, n=20)
    line(g, [(-w / 2, -0.545, 0.152), (w / 2, -0.545, 0.152)], 0.012, brass(), "Canto")
    fuerza = golpes(*toques)
    graba(g, GIRO, lambda f: (deg(6 * fuerza(f)), 0, 0))
    graba(g, "location", lambda f: (u, -0.1, 0.12 - bota * fuerza(f)))


def hacer_ficha(t, forma, tramo, sitio, giro, golpe):
    """La petición: cuerpo marfil con el canto cian y dos renglones."""
    ve = group("Ficha a la vista", t)
    g = group("Ficha " + forma, ve)
    contorno, estrella = FORMAS[forma], forma == "estrella"
    chapa(g, [contorno], FICHA_F - 0.03, lit(CIAN, 0.35), nombre="Canto", canto=0.01)
    chapa(g, [crece(contorno, -0.024)], FICHA_F, MARFIL, nombre="Cuerpo", canto=0.012)
    alto = 0.03 if forma in ("disco", "cuadrado") else -0.05
    for i, w in enumerate((0.15, 0.09) if estrella else (0.2, 0.13)):
        box(g, (0 if estrella else (w - 0.2) / 2, -FICHA_F / 2 - 0.002, alto - 0.075 * i), (w, 0.01, 0.03),
            TINTA, 0.004)
    graba(g, "location", lambda f: suma(sitio(f), (0, 0, -PIE * golpe(f))))
    graba(g, GIRO, lambda f: (0, deg(giro(f)), 0))
    graba(g, "scale", lambda f: (1 + golpe(f) / 2, 1, 1 - golpe(f)))
    visible(ve, tramo)


def hacer_manta(t):
    """Manta gris con pliegues, dos franjas y un vuelto por arriba. Doblada, es la misma más pequeña."""
    ve = group("Manta a la vista", t)
    g = group("Manta", ve)
    alto, n = 0.98, 48

    def pliegue(x):
        return 0.026 * cos(2 * pi * x / 0.2)
    for w, fondo, z, h, color in ((0.61, 0.03, -alto / 2, alto, MANTA), (0.614, 0.046, 0.12 - alto, 0.05, CREMA),
                                  (0.614, 0.046, 0.21 - alto, 0.05, MANTA_2)):
        xs = [-w + 2 * w * i / n for i in range(n + 1)]
        contorno = [(x, pliegue(x) - fondo / 2) for x in xs] + [(x, pliegue(x) + fondo / 2) for x in reversed(xs)]
        chapa(g, [contorno], h, color, (0, 0, z), Z, "Tela", 0.006)
    cyl(g, Z, 0.04, 1.23, MANTA_2, 0.014, EJE_X, n=28)
    vuelto = group("Vuelto", g)
    box(vuelto, (0, 0.11, 0.0), (1.21, 0.22, 0.026), MANTA, 0.01)
    graba(vuelto, GIRO, lambda f: (deg(-MANTA_G(f)), 0, 0))
    graba(g, "location", MANTA_S)
    graba(g, GIRO, lambda f: (deg(MANTA_G(f)), 0, 0))
    graba(g, "scale", MANTA_K)
    visible(ve, DOS)


def hacer_acierto(t, mira):
    """Disco menta con su visto, que salta de la bandeja turquesa."""
    g = group("Acierto", t, (1.22, -0.68, 0.24), (deg(CAE_ATRAS), 0, 0))
    cyl(g, (0, 0, 0.24), 0.022, 0.5, brass(), 0.006, n=16)
    d = group("Disco", g, (0, 0, 0.76), (0, 0, deg(mira - VUELTA)))
    cyl(d, Z, 0.31, 0.08, lit(mint, 0.8), 0.022, FRONT, n=64)
    ring(d, (0, -0.038, 0), 0.262, 0.013, PORCELANA, rot=FRONT)
    line(d, [(-0.13, -0.05, 0.0), (-0.035, -0.05, -0.105), (0.15, -0.05, 0.115)], 0.03, PORCELANA)
    talla = pista((109, HIDE), (110, 0.35), (112, 1.14), (113, 1.0), (114, 1.0), (115, HIDE), (206, HIDE), (207, 0.45),
                  (208, 1.14), (209, 1.0))
    graba(g, "scale", lambda f: (talla(f),) * 3)


def hacer_persona(e):
    """La persona de Informática: chaleco ocre, camisa clara y moño. Sigue las fichas con la vista."""
    raiz = group("Persona de Informática", e)
    c = group("Cuerpo", raiz, Z, Z, K)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.1)
        box(p, (0, -0.04, -0.435), (0.15, 0.26, 0.09), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * marcha(f)), 0, 0))
    t = group("Tronco", c, (0, 0, CADERA))
    cyl(t, (0, 0, 0.2), 0.22, 0.48, OCRE, 0.08, top=0.19)
    cyl(t, (0, 0, -0.01), 0.226, 0.06, CARA, 0.014)
    box(t, (0, -0.215, 0.2), (0.024, 0.026, 0.32), brass(rims), 0.006, (deg(4), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.1, -0.2, 0.12), (0.1, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(26 * s)))
    cyl(t, (0, 0, 0.425), 0.115, 0.06, CREMA, 0.02)
    cyl(t, (0, 0, 0.47), 0.078, 0.1, PIEL)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.09, CREMA)
        cyl(b, (0, 0, -0.21), 0.064, 0.42, CREMA, 0.02, top=0.086)
        cyl(b, (0, 0, -0.41), 0.07, 0.04, NIEBLA, 0.01)
        ball(b, (0, 0, -BRAZO), 0.072, PIEL)
        graba(b, GIRO, lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.205), PIEL)
    ball(n, (0, 0.05, 0.2), (0.212, 0.178, 0.19), PELO)
    ball(n, (0, 0.15, 0.37), (0.105, 0.105, 0.095), PELO, n=20)
    ring(n, (0, 0.12, 0.315), 0.07, 0.017, OCRE, rot=(deg(-30), 0, 0))
    ball(n, (0, -0.193, 0.115), (0.026, 0.026, 0.028), PIEL, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.155), (0.021, 0.013, 0.029), ink, n=14)
        ball(n, (s * 0.198, 0.0, 0.14), (0.03, 0.04, 0.05), PIEL, n=14)
    graba(raiz, "location", lambda f: (*CUERPO(f), suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(t, GIRO, lambda f: (deg(TRONCO(f)[0]), deg(TRONCO(f)[1]), 0))
    graba(n, GIRO, lambda f: (deg(cabeza(f)[0]), 0, deg(cabeza(f)[1])))


def hacer_pertiga(e):
    """Pértiga con gancho de latón. Origen en la punta; cuelga hacia -z."""
    g = group("Pértiga", e)
    cyl(g, (0, 0, -LARGO / 2), 0.024, LARGO - 0.08, MADERA, 0.008, n=20)
    cyl(g, (0, 0, -LARGO + 0.03), 0.032, 0.06, brass(), 0.01, n=20)
    cyl(g, (0, 0, -0.1), 0.032, 0.12, brass(), 0.01, n=20)
    ring(g, Z, 0.045, 0.014, brass(), "Gancho", -0.5 * pi, pi, FRONT)
    graba(g, "location", PUNTA)
    graba(g, GIRO, lambda f: apunta(resta(PUNO(f), PUNTA(f))))


def hacer_taburete(e):
    """Taburete con la caja de fichas de repuesto, que saltan con los golpes."""
    g = group("Taburete", e, (-2.28, -0.72, S), (0, 0, deg(14)))
    cyl(g, (0, 0, 0.6), 0.33, 0.07, CEREZA, 0.022, n=56)
    cyl(g, (0, 0, 0.56), 0.27, 0.05, CEREZA_2, 0.012, n=48)
    for i in range(3):
        a = pi / 2 + 2 * pi * i / 3
        line(g, [(0.17 * cos(a), 0.17 * sin(a), 0.56), (0.3 * cos(a), 0.3 * sin(a), 0.02)], 0.032, CEREZA_2, "Pata")
    ring(g, (0, 0, 0.24), 0.232, 0.014, brass())
    c = group("Caja", g, (0, 0, 0.637))
    box(c, (0, 0, 0.02), (0.52, 0.4, 0.035), MADERA, 0.01)
    for d in (-1, 1):
        box(c, (0, d * 0.19, 0.13), (0.54, 0.03, 0.24), "#c99b66", 0.01)
        box(c, (d * 0.255, 0, 0.13), (0.03, 0.352, 0.236), "#b98a55", 0.01)
        cyl(c, (d * 0.2, -0.207, 0.13), 0.022, 0.014, brass(), 0.004, FRONT, n=16)
    box(c, (0, -0.208, 0.13), (0.2, 0.012, 0.09), CREMA, 0.004)
    toques = (12, 24, 36, 47, 61, 72, 85, 95, 110, 120, 141, 153, 161, 172, 185, 195, 208)
    for i, forma in enumerate(("cuadrado", "triangulo", "disco")):
        reposo = (0.07 * (i - 1), 0.11 - 0.11 * i, 0.3)
        h = group("Repuesto", c, reposo, (deg(-4), 0, deg(4 * (i - 1))))
        chapa(h, [crece(FORMAS[forma], -0.01)], 0.05, lit(CIAN, 0.35), nombre="Canto", canto=0.008)
        chapa(h, [crece(FORMAS[forma], -0.034)], 0.07, MARFIL, nombre="Cuerpo", canto=0.01)

        def salta(f, i=i, reposo=reposo):
            pasa = [f - q - i % 2 for q in toques]
            return suma(reposo, (0, 0, sum((0.08, 0.15, 0.07)[n] for n in pasa if 0 <= n < 3)))
        graba(h, "location", salta)


def hacer_planta(e):
    """Planta alta detrás de la persona; se cimbrea con cada golpe."""
    m = group("Planta", e, (2.16, 0.92, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, TURQUESA_2, 0.03, top=0.23)
    ring(m, (0, 0, 0.36), 0.225, 0.022, brass())
    cyl(m, (0, 0, 0.362), 0.2, 0.02, MADERA, 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.45), (75, 17, 1.1), (150, 15, 1.2), (225, 16, 0.95),
                                            (290, 20, 1.05), (30, 27, 0.66), (190, 29, 0.64))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.13, 0.25), HOJA if i % 2 else HOJA_2, n=16)
    viento = temblor((3, 12), (12, 20), (24, 32), (35, 38), (44, 51), (55, 62), (68, 76), (80, 86), (90, 96),
                     (100, 105),
                     (109, 114), (118, 125), (128, 135), (140, 146), (149, 156), (158, 166), (170, 176), (179, 187),
                     (189, 198), (201, 210))
    graba(mata, GIRO, lambda f: (0, deg(8 * viento(f)), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(e)
    t = hacer_marco(e)
    hacer_trampilla(t)
    hacer_topes(t)
    for c in (G1, G2, G3):
        hacer_compuerta(t, c, TRES)
    for c in (GA, GB):
        hacer_compuerta(t, c, DOS)
    hacer_cerrojo(t)
    hacer_bandeja(t, -0.755, OCRE, OCRE_2, ((12, 1), (24, 1), (36, 1), (61, 1), (141, 1), (144, 0.5)), 0.03)
    hacer_bandeja(t, 0.755, TURQUESA, TURQUESA_2, ((72, 1), (74, 0.6), (110, 1), (112, 0.6), (208, 1)), 0.05)
    for ficha in FICHAS:
        hacer_ficha(t, *ficha)
    hacer_manta(t)
    hacer_acierto(t, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_persona(e)
    hacer_pertiga(e)
    hacer_taburete(e)
    hacer_planta(e)
    return dict(ACCIONES)
