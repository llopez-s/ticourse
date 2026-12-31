"""Primero se presenta la pasarela: enseña su diploma, y solo después recoge la llave y el móvil de la persona.

A la derecha, la torre violeta con ventanilla de toldo, mostrador de latón, bandeja de cajón y dos brazos. A la
izquierda, la mesa con un portátil grande, un flexo que lleva una lupa y la persona que teletrabaja. Al fondo, sobre su
pedestal, el servidor azul tinta, unido a la torre por un raíl alto con una campana. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  presenta    1 la ventanilla se abre como un toldo y asoma el diploma; la torre lo coge            reposo 11-12
             13 lo lleva en arco y lo planta ante el portátil (golpe en 20); la lupa se echa atrás   reposo 22-23
             24 la lupa se inclina sobre el sello (28), salta el disco menta y la persona asiente   reposo 33-34
  entrega    35 sale la bandeja y la persona sube al peldaño con la llave y el móvil                 reposo 43
             44 lanza la llave, que cae en la bandeja (51) y rebota                                  reposo 53-54
             55 lanza el móvil (61); la bandeja se cierra (66) y la torre da un bote                 reposo 69-70
  contesta   71 la llave y el móvil salen de la torre por el raíl hasta el servidor (82)             reposo 83
             84 el servidor se inclina a mirarlos, se los traga (90) y da un bote                    reposo 93
             94 vuelve un disco menta por el raíl y la torre lo levanta con el brazo                 reposo 103-104
  direccion 105 la torre lanza la chapa, que encaja en la tapa del portátil (114)                    reposo 117
            118 saca el listín de la bandeja y lo planta en la mesa (124); la bandeja se cierra      reposo 126-127
            128 crece el tubo cian y encaja en el embudo (133); gira el volante y luce el farol      reposo 137-138
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (6.6, 1.5, -24, 14)
ACCIONES = dict(presenta=[1, 34], entrega=[35, 70], contesta=[71, 104], direccion=[105, 138])
# El toldo y el diploma pasados, la lupa echada atrás y encima, la llave y el móvil en lo alto, la torre en el aire, los
# objetos a medio raíl, el servidor ladeado, el disco alzado de más, la chapa y el listín en vuelo y el último salto.
EXTREMOS = [7, 16, 18, 26, 31, 46, 49, 59, 67, 78, 87, 97, 101, 107, 111, 121, 131, 135]
LATE_ANCHORS = {"diploma": 21, "presenta": 21, "entrega": 43, "contesta": 103, "chapa": 115, "direccion": 133}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "torre": (1.4747, -0.8046, 2.6),  # cornisa de la torre (siempre)
    "portatil": (-1.4784, 1.018, 1.4172),  # pantalla (siempre)
    "diploma": (-0.1242, -0.4264, 1.36),  # el pliego, plantado en la mesa (21-34)
    "bandeja": (1.4151, -0.7835, 1.0),  # frente del cajón, cerrado (1-35 y 66-104)
    "servidor": (-0.3848, 1.5943, 1.9),  # frente del servidor (siempre)
    "chapa": (-1.4038, 1.1349, 1.9485),  # la chapa, encajada en la tapa (114-138)
    "presenta": (-0.6885, -0.2189, 1.06),  # el sello, bajo la lupa (28-34)
    "entrega": (0.842, -0.9322, 1.28),  # el lecho de la bandeja, fuera (43-62)
    "contesta": (-0.1006, -0.1522, 2.56),  # el disco menta, en alto (103-104)
    "direccion": (-0.2126, 0.1735, 2.135),  # lo alto del tubo (133-138)
    "foco": (0.0914, -0.0407, 1.7),  # centro, entre el portátil y la torre
}

S = 0.36  # suelo: la moqueta, sobre la tapa de la peana
FIN = ACCIONES["direccion"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen, y el fondo
GIRO = "rotation_euler"

ROSA, ROSA_2, ROSA_3 = "#e3c3bd", "#cfa49d", "#ecd5cf"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
MARFIL, MARFIL_2, MADERA, MADERA_2 = "#f1e7d0", "#dccdaa", "#c99b66", "#94683f"
GRAFITO, GRAFITO_2, GRIS, SOMBRA = "#4a4f5c", "#353a46", "#7b8494", "#1c1f26"
TINTA, AZUL, AZUL_2, BURDEOS, BURDEOS_2 = "#2f4f8f", "#2f6fb5", "#22528a", "#7a2f3a", "#9c4350"
VERDE, VERDE_2, PELO, PIEL, AMBAR = "#3f8f6c", "#2f7356", "#2b2330", "#be7556", "#f0a73c"

# Torre. Sus piezas se colocan en coordenadas propias: x de lado, -y al frente, z desde el suelo.
TORRE, TORRE_G, ANCHO, FONDO, ALTO = (1.4, 0.5), -14.0, 1.4, 1.0, 2.4
CARA_T = -FONDO / 2
HOMBRO_T, HUESO = (0.8, -0.31, 1.85), 0.72
BANDEJA_Z, SALIDA, CAMA = 0.62, 0.74, 37.0  # altura del cajón, lo que sale y la inclinación de su lecho
COLGADO = (0.0, CARA_T - 0.235, 1.28)
# Mesa y portátil.
MESA, MESA_L, MESA_F, TABLERO = (-1.02, -0.05), 2.26, 1.12, 0.5
PORTATIL, PORTATIL_G, PA, PF, PH, TAPA_G = (-1.42, -0.08), 6.0, 1.3, 0.8, 0.84, -14.0
# Diploma, disco y listín.
DW, DH = 1.0, 0.78
PLANTA = (-0.24, -0.4, S + TABLERO)
R_DISCO = 0.34
LW, LF, LH = 0.46, 0.24, 0.62
# Servidor, y la taza sobre su taburete.
SERVIDOR, PEDESTAL, SERVIDOR_H = (-1.0, 1.6), 0.74, 1.08
TAZA = (0, 0, 0.368)
# Persona.
EP, HOMBRO, BRAZO = 0.82, (0.24, -0.02, 0.86), 0.43
EN_MESA, LLEGA, PELDANO, ALTO_PELDANO = (-2.47, 0.16), (-0.14, -1.05), (0.5, -0.52), 0.16


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * max(0, min(1, t)))) / 2


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def desde_hasta(f, f0, f1, a, b):
    return mezcla(a, b, suave((f - f0) / (f1 - f0)))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def codo(a, b, hueso, polo):
    """La articulación entre `a` y `b` con dos huesos iguales, doblada hacia `polo`."""
    d = resta(b, a)
    n = hypot(*d)
    u = tuple(c / n for c in d)
    p = sum(q * c for q, c in zip(polo, u))
    w = tuple(q - p * c for q, c in zip(polo, u))
    alto = sqrt(max(0.0, hueso ** 2 - n * n / 4)) / hypot(*w)
    return tuple(p0 + c * n / 2 + q * alto for p0, c, q in zip(a, u, w))


def cae_y_bota(golpe, alto=0.07):
    """Claves de altura: un brinco justo después del golpe."""
    return (golpe, 0.0), (golpe + 1, alto), (golpe + 3, 0.0)


# La torre se agacha, salta y se asienta: `TORRE_K` es su altura y `TORRE_H`, lo que se despega del suelo.
TORRE_K = pista((1, 1.0), (3, 0.965), (6, 1.02), (8, 1.0), (19, 1.0), (20, 0.975), (22, 1.0),
                (65, 1.0), (66, 0.955), (67, 1.02), (68, 0.96), (69, 1.0),
                (71, 1.0), (73, 0.955), (75, 1.03), (77, 1.0), (100, 1.0), (101, 1.03), (102, 0.97), (103, 1.0),
                (132, 1.0), (133, 0.955), (135, 1.02), (136, 0.975), (137, 1.0))
TORRE_H = pista((66, 0.0), (67, 0.13), (68, 0.0), (133, 0.0), (134, 0.02), (135, 0.1), (136, 0.0))


def en_torre(p, f=None):
    """Un punto de la torre, en la escena; con pose, sigue sus botes."""
    k, h = (TORRE_K(f), TORRE_H(f)) if f else (1.0, 0.0)
    x, y = gira(p[:2], TORRE_G)
    ancho = 1.5 - 0.5 * k
    return (TORRE[0] + x * ancho, TORRE[1] + y * ancho, *(S + h + z * k for z in p[2:]))


def a_torre(p, f):
    k, h = TORRE_K(f), TORRE_H(f)
    ancho = 1.5 - 0.5 * k
    x, y = gira((p[0] - TORRE[0], p[1] - TORRE[1]), -TORRE_G)
    return x / ancho, y / ancho, (p[2] - S - h) / k


def en_portatil(p):
    x, y = gira(p[:2], PORTATIL_G)
    return PORTATIL[0] + x, PORTATIL[1] + y, S + TABLERO + p[2]


def en_tapa(x, z, y=0.0):
    """Un punto de la tapa abierta: `z` desde la bisagra, `y` hacia atrás."""
    dy, dz = gira((y, z), TAPA_G)
    return en_portatil((x, PF / 2 - 0.03 + dy, 0.06 + dz))


# El diploma: del hueco de la ventanilla a la mesa y, desde `entrega`, colgado en la fachada.
DENTRO, ASOMA = en_torre((0.0, CARA_T - 0.07, 1.335)), en_torre((0.0, CARA_T - 0.52, 1.335))
VIAJE = dict(valores_lanza(13, 20, ASOMA, PLANTA, 0.17))
_SACA = pista((8, DENTRO), (12, ASOMA))
DIPLOMA_E = pista((12, 0.8), (18, 1.0))
DIPLOMA_K = pista((19, 1.0), (20, 0.86), (21, 1.06), (22, 1.0))
DIPLOMA_G = pista((12, (0, 0, TORRE_G)), (15, (0, 10, -8)), (20, (0, 0, 0)))
TOLDO = pista((1, 0.0), *valores_gesto(3, 9, 0.0, -118.0, 0.0, 0.1), (34, -118.0), (35, 0.0))
BALANCEO = pista((66, 0.0), (67, 7.0), (68, -5.0), (69, 0.0))  # el diploma colgado, con el bote


def diploma(f):
    if f >= 35:
        return en_torre(COLGADO, f)
    return VIAJE.get(f) or (_SACA(f) if f < 13 else PLANTA)


def giro_diploma(f):
    return DIPLOMA_G(f) if f < 35 else (0, BALANCEO(f), TORRE_G)


# Bandeja de cajón: cuánto está fuera, y la trampilla que la tapa.
BANDEJA = pista((35, 0.0), *valores_gesto(36, 43, 0.0, SALIDA, 0.0, 0.08), (50, SALIDA), (51, SALIDA + 0.07),
                (53, SALIDA), (60, SALIDA), (61, SALIDA + 0.07), (62, SALIDA + 0.03), (66, 0.0), (104, 0.0),
                (105, SALIDA), (119, SALIDA), (120, SALIDA + 0.05), (124, 0.0))
TRAMPILLA = pista((36, 0.0), (39, -106.0), (40, -98.0), (64, -98.0), (66, 0.0), (67, -26.0), (69, 0.0),
                  (104, 0.0), (105, -98.0), (122, -98.0), (124, 0.0), (125, -20.0), (126, 0.0))


def en_cama(x, sube, separa, f):
    """Un punto del lecho inclinado: `sube` por él desde su borde bajo y `separa` hacia fuera."""
    c, s = cos(deg(CAMA)), sin(deg(CAMA))
    y, z = 0.05 + sube * c - separa * s, BANDEJA_Z + 0.075 + sube * s + separa * c
    return en_torre((x, CARA_T - BANDEJA(f) + y, z), f)


# La persona: dónde está, hacia dónde mira y a dónde van sus manos (medidas en su cuerpo).
CUERPO = pista((34, EN_MESA), (35, LLEGA), (36, LLEGA), (42, PELDANO), (70, PELDANO), (71, EN_MESA))
RUMBO = pista((34, 42.0), (35, 62.0), (42, 92.0), (70, 92.0), (71, 52.0), (104, 52.0), (105, 46.0))
SUBE = pista((19, 0.0), (20, -0.02), (21, 0.09), (23, 0.0), (28, 0.0), (30, -0.05), (31, 0.03), (32, -0.04),
             (33, 0.0), (38, 0.0), (41, ALTO_PELDANO + 0.05), (42, ALTO_PELDANO), (66, ALTO_PELDANO),
             (67, ALTO_PELDANO + 0.09), (69, ALTO_PELDANO), (70, ALTO_PELDANO), (71, 0.0), (100, 0.0), (101, -0.04),
             (102, 0.12), (103, 0.0), (113, 0.0), (114, -0.03), (115, 0.09), (117, 0.0), (132, 0.0), (133, -0.05),
             (135, 0.14), (137, 0.0))
# Cabeza: cabeceo (+ abajo) y giro (+ hacia su izquierda).
MIRA = pista((1, (6, -28)), (3, (6, -28)), (7, (-8, 16)), (13, (-8, 16)), (20, (6, 8)), (23, (6, 8)), (27, (-8, 0)),
             (29, (-18, 0)), (30, (26, 0)), (31, (-14, 0)), (32, (22, 0)), (33, (0, 0)), (34, (0, 0)),
             (35, (0, -26)), (39, (12, -26)), (43, (4, -30)), (46, (-14, -20)), (51, (20, -24)), (54, (2, -34)),
             (57, (-14, -20)), (61, (20, -24)), (66, (4, -34)), (68, (-12, -44)), (70, (-6, -44)),
             (71, (0, 10)), (76, (-16, 40)), (82, (-18, 72)), (92, (-18, 72)), (95, (-20, 60)), (101, (-20, 6)),
             (104, (-14, 4)), (105, (-14, 4)), (109, (-24, 6)), (114, (-4, 26)), (118, (0, 10)), (124, (10, 4)),
             (128, (0, 8)), (133, (-16, 8)), (137, (-10, -12)))
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
LLEVA = {-1: (-0.24, -0.4, 0.88), 1: (0.26, -0.4, 1.12)}
SUELTA = {-1: (-0.2, -0.44, 1.12), 1: (0.2, -0.44, 1.12)}
ARMA = {-1: (-0.4, 0.12, 1.06), 1: (0.4, 0.12, 1.06)}
ALTAS = {s: (s * 0.5, -0.14, 1.22) for s in (-1, 1)}
DE_PERFIL = {-1: (-0.48, 0.18, 1.22), 1: (0.4, -0.38, 1.2)}  # de perfil, sin taparse la cara
MEDIAS = {s: (s * 0.42, -0.34, 0.9) for s in (-1, 1)}
OK, SENALA = (0.22, -0.42, 1.06), (0.44, -0.3, 1.2)
MANOS = {
    -1: pista((19, CAIDA[-1]), (21, MEDIAS[-1]), (23, MEDIAS[-1]), (27, CAIDA[-1]), (34, CAIDA[-1]),
              (35, LLEVA[-1]), (43, LLEVA[-1]), (45, ARMA[-1]), (47, SUELTA[-1]), (51, CAIDA[-1]), (65, CAIDA[-1]),
              (68, DE_PERFIL[-1]), (70, DE_PERFIL[-1]), (71, CAIDA[-1]), (99, CAIDA[-1]), (102, ALTAS[-1]),
              (104, ALTAS[-1]),
              (105, CAIDA[-1]), (112, CAIDA[-1]), (115, ALTAS[-1]), (117, ALTAS[-1]), (121, CAIDA[-1]),
              (131, CAIDA[-1]), (135, ALTAS[-1])),
    1: pista((19, CAIDA[1]), (21, MEDIAS[1]), (23, MEDIAS[1]), (27, CAIDA[1]), (30, OK), (34, OK),
             (35, LLEVA[1]), (54, LLEVA[1]), (55, ARMA[1]), (57, SUELTA[1]), (61, CAIDA[1]), (65, CAIDA[1]),
             (68, DE_PERFIL[1]), (70, DE_PERFIL[1]), (71, CAIDA[1]), (75, CAIDA[1]), (79, SENALA), (92, SENALA),
             (96, CAIDA[1]), (99, CAIDA[1]), (102, ALTAS[1]), (104, ALTAS[1]), (105, CAIDA[1]), (112, CAIDA[1]),
             (115, ALTAS[1]), (117, ALTAS[1]), (121, CAIDA[1]), (131, CAIDA[1]), (135, ALTAS[1])),
}


def paso(f):
    """(apertura de piernas en grados, bote) mientras va al peldaño."""
    if not 36 < f < 42:
        return 0.0, 0.0
    junta = min(1, (f - 36) / 2, (42 - f) / 2)
    return 28 * sin(pi * (f - 36) / 3) * junta, 0.03 * junta


def mano(lado, f):
    """La mano, en el cuerpo. El brazo no se encoge entre dos gestos: da un rodeo."""
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = resta(MANOS[lado](f), hombro)
    falta = max(1, 0.8 * BRAZO / hypot(*d))
    return tuple(h + q * falta for h, q in zip(hombro, d))


def en_persona(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] * EP, p[1] * EP), RUMBO(f))
    return x + dx, y + dy, S + SUBE(f) + paso(f)[1] + p[2] * EP


# El raíl, de dentro de la torre a encima del servidor, y lo que viaja por él.
RIEL_A, RIEL_B = en_torre((0.0, 0.2, 2.1)), (*SERVIDOR, S + 2.76)
RIEL_L = hypot(RIEL_B[0] - RIEL_A[0], RIEL_B[1] - RIEL_A[1])
CUELGA = 0.45


def en_riel(u, baja=0.0):
    p = tuple(a + (b - a) * u / RIEL_L for a, b in zip(RIEL_A, RIEL_B))
    return p[0], p[1], p[2] - baja


CARRO = {
    "llave": pista((74, 0.42), (82, RIEL_L + 0.2), (104, RIEL_L + 0.2), (105, 0.42)),
    "movil": pista((74, 0.0), (82, RIEL_L - 0.2), (94, RIEL_L - 0.2), (99, 1.3), (104, 1.3), (105, 0.0)),
}
VAIVEN = pista((74, 0.0), (77, 16.0), (81, 10.0), (83, -20.0), (85, 13.0), (87, -7.0), (89, 0.0))
JUNTA = pista((87, 0.0), (89, 0.13))
TRAGA = pista((89, 0.0), (91, 0.95))
SITIO = {"llave": (-0.15, 0.28), "movil": (0.25, 0.26)}  # en el lecho de la bandeja: x y cuánto sube
GROSOR = {"llave": 0.045, "movil": 0.035}
LANZA = {"llave": (-1, 47, 51), "movil": (1, 57, 61)}


def objeto(nombre, f):
    """(sitio, giro en grados) de la llave o del móvil: en la mano, por el aire, en la bandeja o en el raíl."""
    lado, sale, llega = LANZA[nombre]
    if f >= 71:  # al caer en el servidor se juntan sobre su ranura, una delante de la otra
        p = en_riel(CARRO[nombre](f) + lado * JUNTA(f), CUELGA + TRAGA(f))
        return suma(p, (0, 0.35 * lado * JUNTA(f), 0)), (0, VAIVEN(f), 0)
    x, sube = SITIO[nombre]
    fin, echado = en_cama(x, sube, GROSOR[nombre], f), (CAMA - 90, 0, TORRE_G)
    if f == llega + 1:  # el rebote
        return suma(fin, (0, 0, 0.17)), (CAMA - 90, 14 * lado, TORRE_G)
    if f >= llega:
        return fin, echado
    cuando = min(f, sale)
    en_mano = suma(en_persona(mano(lado, cuando), cuando), (0.02, -0.07, 0.15))
    if f <= sale:
        return en_mano, (0, 0, 0)
    t = (f - sale) / (llega - sale)
    x, y, z = mezcla(en_mano, fin, t)
    return (x, y, z + 4 * 0.34 * t * (1 - t)), (echado[0] * t, 360 * t, TORRE_G * t)


# El disco menta: sale del servidor, vuelve por el raíl y la torre lo alza. En `direccion`, en la otra mano.
ALZADO = (-0.03, -0.12, S + 2.2)
DISCO_SALE = pista((93, 0.95), (95, 0.0))
_LLEVA_DISCO = pista((99, en_riel(1.3, CUELGA)), (101, suma(ALZADO, (-0.04, -0.02, 0.17))), (103, ALZADO))
DISCO_G = pista((94, 0), (96, -16), (98, 14), (101, -8), (103, 0))
EN_ALTO = pista((128, (1.05, -0.38, 2.5)), (131, (0.98, -0.38, 2.3)), (135, (1.02, -0.38, 2.66)),
                (137, (1.05, -0.38, 2.58)))


def disco_menta(f):
    if f >= 105:
        return en_torre(EN_ALTO(f), f)
    return en_riel(CARRO["movil"](f), CUELGA + DISCO_SALE(f)) if f < 99 else _LLEVA_DISCO(f)


# La chapa: en la mano, por el aire y encajada en el borde de la tapa. El portátil brinca con cada golpe cercano.
BRINCO = pista(*cae_y_bota(20, 0.05), (113, 0.0), (114, -0.012), (115, 0.1), (117, 0.0), *cae_y_bota(124, 0.05))
CHAPA_X = -0.26
ENCAJE = en_tapa(CHAPA_X, PH + 0.012)
TIENE_CHAPA = pista((105, (-0.06, -0.2, S + 1.98)), (107, (0.2, -0.02, S + 1.78)), (109, (-0.26, -0.3, S + 2.16)))
VUELO = dict(valores_lanza(109, 114, suma(TIENE_CHAPA(109), (0, 0, 0.08)), ENCAJE, 0.42))
CHAPA_G = pista((105, (0, 0, 0)), (107, (0, 16, 0)), (109, (0, -10, 0)), (111, (0, -24, 0)),
                (114, (TAPA_G, 0, PORTATIL_G)))


def chapa(f):
    if f <= 109:
        return suma(TIENE_CHAPA(f), (0, 0, 0.08))
    return VUELO[f] if f < 114 else suma(ENCAJE, (0, 0, BRINCO(f)))


# El listín: echado en la bandeja y, desde 118, a la mesa.
LISTIN_SITIO = (-0.2, -0.32, S + TABLERO)
LISTIN_G = pista((118, CAMA - 90), (122, 6.0), (124, 0.0))
LISTIN_Z = pista((118, TORRE_G), (124, 4.0))
LISTIN_K = pista((123, 1.0), (124, 0.86), (125, 1.06), (126, 1.0))


def en_bandeja_listin(f):
    return en_cama(0.0, 0.0, LF / 2 + 0.004, f)


LISTIN_V = dict(valores_lanza(118, 124, en_bandeja_listin(118), LISTIN_SITIO, 0.34))


def listin(f):
    return en_bandeja_listin(f) if f < 118 else LISTIN_V.get(f, LISTIN_SITIO)


def punta_listin(f):
    """Donde la mano lo coge: el canto de arriba."""
    y, z = gira((0.0, LH * LISTIN_K(f) + 0.06), LISTIN_G(f))
    return suma(listin(f), (*gira((0, y), LISTIN_Z(f)), z))


# Las manos de la torre, en la escena.
REPOSO = {-1: (-0.96, -0.36, 0.76), 1: (0.96, -0.36, 0.76)}
SALUDO = {-1: (-0.98, -0.42, 2.42), 1: (1.02, -0.42, 2.2)}
VIVA = (-0.7, -0.75, 2.4)  # delante del tubo
_IZQUIERDA = pista((62, REPOSO[-1]), (67, (-0.98, -0.42, 2.5)), (69, SALUDO[-1]))
_DERECHA = pista((12, REPOSO[1]), (19, (1.06, -0.36, 1.3)), (22, REPOSO[1]), (28, REPOSO[1]), (32, SALUDO[1]),
                 (34, SALUDO[1]), (35, REPOSO[1]), (60, REPOSO[1]), (63, (1.05, -0.75, 1.9)),
                 (66, (0.66, -0.74, 1.3)), (68, SALUDO[1]), (70, SALUDO[1]), (71, (1.05, -0.7, 1.9)),
                 (72, (1.05, -0.7, 2.0)), (75, (0.98, -0.44, 0.86)), (80, REPOSO[1]), (98, REPOSO[1]),
                 (102, SALUDO[1]))
BAJO_DISCO = (0, -0.02, -R_DISCO - 0.05)


def punta_diploma(f):
    return suma(diploma(f), (0, 0, DH * DIPLOMA_E(f) * DIPLOMA_K(f) + 0.06))


def mano_izquierda(f):
    quieta = en_torre(REPOSO[-1], f)
    if f < 12:
        return desde_hasta(f, 6, 12, quieta, punta_diploma(12))
    if f <= 34:
        return punta_diploma(f) if f <= 24 else desde_hasta(f, 24, 30, punta_diploma(24), quieta)
    if f <= 70:
        return en_torre(_IZQUIERDA(f), f)
    if f < 99:
        return desde_hasta(f, 93, 99, quieta, suma(disco_menta(99), BAJO_DISCO))
    if f <= 104:
        return suma(disco_menta(f), BAJO_DISCO)
    if f <= 117:
        return TIENE_CHAPA(f) if f <= 110 else desde_hasta(f, 110, 117, TIENE_CHAPA(110), punta_listin(117))
    return punta_listin(f) if f <= 126 else desde_hasta(f, 126, 132, punta_listin(126), en_torre(VIVA, f))


def mano_derecha(f):
    return en_torre(_DERECHA(f), f) if f < 105 else suma(disco_menta(f), BAJO_DISCO)


# El flexo: pie en la mesa, dos huesos y un cuello rígido del que cuelga la lupa.
PIE, HUESO_F, CUELLO, R_LUPA = (-0.58, 0.4, S + TABLERO + 0.09), 0.92, 0.72, 0.27
SELLO = (-0.3, 0.2)
SOBRE = (PLANTA[0] + SELLO[0], PLANTA[1] - 0.2, S + TABLERO + SELLO[1] + 0.02)
BAJA, FUERA, DETRAS = (-0.3, -0.16, S + 1.02), (-0.62, 0.16, S + 1.42), (-0.2, 0.8, S + 1.06)
ATENTA, SALTA, MIRON = suma(BAJA, (0.12, 0, 0.12)), suma(BAJA, (0.14, 0, 0.22)), suma(BAJA, (-0.08, 0.1, 0.36))
LENTE = pista((4, BAJA), (8, ATENTA), (12, ATENTA), (16, FUERA), (18, suma(FUERA, (-0.04, 0.04, 0.05))), (22, FUERA),
              (24, FUERA), (26, (SOBRE[0], SOBRE[1], S + 1.22)), (28, suma(SOBRE, (0, 0, -0.05))), (30, SOBRE),
              (34, SOBRE), (35, BAJA), (46, BAJA), (50, SALTA), (53, BAJA), (56, BAJA), (60, SALTA), (63, BAJA),
              (66, BAJA), (68, suma(BAJA, (-0.16, 0.1, 0.18))), (70, BAJA), (74, BAJA), (79, MIRON), (84, MIRON),
              (87, suma(BAJA, (-0.02, 0.08, 0.56))), (91, suma(BAJA, (-0.08, 0.1, 0.32))), (100, BAJA), (109, BAJA),
              (116, DETRAS), (124, DETRAS), (125, suma(DETRAS, (0, 0, 0.09))), (127, DETRAS))
LENTE_G = pista((4, (0, 0)), (8, (0, -20)), (12, (0, -20)), (16, (-10, 18)), (22, (-6, 12)), (24, (-6, 12)),
                (28, (-6, 0)), (34, (-6, 0)), (35, (0, 0)), (46, (0, 0)), (50, (0, -22)), (53, (0, -6)), (56, (0, -6)),
                (60, (0, -22)), (63, (0, -6)), (66, (0, -6)), (68, (0, 16)), (70, (0, 0)), (74, (0, 0)), (79, (0, 18)),
                (84, (0, 18)), (87, (0, 26)), (91, (0, 14)), (100, (0, -10)), (109, (0, -10)), (116, (0, 0)),
                (124, (0, 0)), (125, (0, 8)), (127, (0, 0)))


def munequilla(f):
    """De dónde cuelga el cuello de la lupa."""
    rx, ry = (deg(v) for v in LENTE_G(f))
    y, z = -CUELLO * sin(rx), CUELLO * cos(rx)
    return suma(LENTE(f), (z * sin(ry), y, z * cos(ry)))


# El tubo cian de `direccion`.
ANILLOS = 9
BOCA = en_portatil((PA / 2 - 0.02, 0.16, 0.1))
EMBUDO = en_torre((-ANCHO / 2 - 0.27, 0.05, 1.0))
CONTROL = (-0.36, -0.02, S + 2.75)


def en_tubo(t):
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(BOCA, CONTROL, EMBUDO))


def anillo(i, f):
    """Tamaño del anillo `i` del tubo mientras crece."""
    a = 127.4 + i * 0.5
    return pista((a, 0.0), (a + 1.4, 1.25), (a + 2.6, 1.0))(f)


SERVIDOR_G = pista((83, (0, 0)), (85, (-13, 13)), (87, (-11, -13)), (89, (0, 0)))
SERVIDOR_K = pista((89, 1.0), (91, 0.86), (92, 1.08), (93, 1.0), (94, 0.95), (95, 1.03), (96, 1.0))
SERVIDOR_S = pista((91, 0.0), (92, 0.12), (93, 0.0))
VOLANTE = pista((3, 0.0), (10, 110.0), (61, 110.0), (66, 230.0), (128, 230.0), (137, 590.0))
FAROL = (134, FIN)
PANTALLA_K = pista((27, HIDE), (28, 0.4), (30, 1.25), (32, 0.95), (33, 1.0), (34, 1.0), (35, HIDE))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        torre=en_torre((0.42, CARA_T - 0.05, 2.24)),
        portatil=en_tapa(-0.3, 0.5, -0.05),
        diploma=(PLANTA[0] + 0.3, PLANTA[1] - 0.04, S + TABLERO + 0.5),
        bandeja=en_torre((0.36, CARA_T - 0.07, BANDEJA_Z + 0.02)),
        servidor=(SERVIDOR[0], SERVIDOR[1] - 0.3, S + PEDESTAL + 0.8),
        chapa=suma(en_tapa(CHAPA_X, PH + 0.22), (0, -0.05, 0)),
        presenta=(PLANTA[0] + SELLO[0], PLANTA[1] - 0.08, S + TABLERO + SELLO[1]),
        entrega=en_torre((0.0, CARA_T - SALIDA + 0.2, 0.92)),
        contesta=suma(ALZADO, (0, -0.06, 0)),
        direccion=suma(en_tubo(0.5), (0, -0.15, 0)),
        foco=(0.1, 0.0, 1.7),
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


def graba_giro(ob, grados):
    graba(ob, GIRO, lambda f: tuple(deg(v) for v in grados(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(inicio, fin, grados en cada eje)] alrededor del reposo."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


def tramo_vivo(ob, a, b, largo):
    """Orienta y estira un hueso que cuelga hacia -z para que vaya de `a(f)` a `b(f)`."""
    graba(ob, "location", a)
    graba(ob, GIRO, lambda f: apunta(resta(b(f), a(f))))
    graba(ob, "scale", lambda f: (1, 1, round(hypot(*resta(b(f), a(f))) / largo, 5)))


# Piezas ----------------------------------------------------------------------------------------------


def visto(par, sitio, r, color=PORCELANA):
    """Visto en relieve sobre algo que mira a -y."""
    v = line(par, [(-0.46 * r, 0, 0.0), (-0.12 * r, 0, -0.34 * r), (0.5 * r, 0, 0.36 * r)], 0.105 * r, color)
    v.location = sitio


def hacer_disco(par, r):
    cyl(par, Z, r, 0.07, lit(mint, 0.75), 0.02, FRONT, n=64)
    ring(par, (0, -0.036, 0), r * 0.86, 0.013, PORCELANA, rot=FRONT)
    visto(par, (0, -0.045, 0), r)


def hacer_suelo(e):
    """Moqueta rosa palo con cenefa y bandas, cordón de espera y taburete con la taza."""
    cyl(e, (0, 0, S - 0.006), 2.73, 0.012, ROSA, 0.004, n=112)
    ring(e, (0, 0, S - 0.005), 2.672, 0.02, ROSA_2)  # tapa el aro de la peana
    ring(e, (0, 0, S + 0.001), 2.52, 0.007, ROSA_2)
    for y in (-1.7, -1.4, -1.1):  # bandas tejidas
        largo = 2 * sqrt(2.44 ** 2 - y ** 2)
        box(e, (0, y, S + 0.002), (largo, 0.12, 0.008), ROSA_3, 0.003)
    postes = ((-0.62, -1.95), (0.42, -2.15), (1.42, -1.82))
    for x, y in postes:
        p = group("Poste", e, (x, y, S))
        cyl(p, (0, 0, 0.025), 0.13, 0.045, brass(), 0.014, n=32)
        cyl(p, (0, 0, 0.27), 0.026, 0.46, brass(), 0.006, n=18)
        ball(p, (0, 0, 0.53), 0.055, brass(), n=18)
        ring(p, (0, 0, 0.45), 0.034, 0.014, brass("#b5792f"))
    for (x0, y0), (x1, y1) in zip(postes, postes[1:]):
        curva = [(*mezcla((x0, y0), (x1, y1), t), S + 0.45 - 0.68 * t * (1 - t)) for t in (0.03, 0.25, 0.5, 0.75, 0.97)]
        line(e, curva, 0.028, VIOLETA_2, soft=True)
    t = group("Taburete", e, (-1.95, -1.36, S))
    for k in range(3):
        a = k * 2.094 + 0.5
        cyl(t, (0.12 * cos(a), 0.12 * sin(a), 0.16), 0.022, 0.32, MADERA_2, 0.006, n=14)
    cyl(t, (0, 0, 0.34), 0.21, 0.05, MADERA, 0.016, n=40)
    taza = group("Taza", t, TAZA)
    cyl(taza, (0, 0, 0.008), 0.12, 0.016, MARFIL, 0.005, n=32)
    cyl(taza, (0, 0, 0.095), 0.066, 0.155, VERDE, 0.018, n=32, top=0.08)
    cyl(taza, (0, 0, 0.169), 0.066, 0.014, "#5a3524", 0.004, n=28)
    ring(taza, (0.098, 0, 0.095), 0.042, 0.014, VERDE, rot=FRONT)
    return taza


def hacer_planta(e):
    m = group("Planta", e, (2.36, -1.12, S))
    cyl(m, (0, 0, 0.14), 0.14, 0.28, MARFIL, 0.025, n=36, top=0.19)
    ring(m, (0, 0, 0.275), 0.186, 0.018, brass())
    cyl(m, (0, 0, 0.277), 0.165, 0.016, MADERA_2, 0.004, n=32)
    mata = group("Mata", m, (0, 0, 0.27))
    ramas = (10, 5, 0.74), (80, 20, 0.54), (155, 17, 0.62), (230, 22, 0.5), (300, 18, 0.58)
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.4), 0.012, alto * 0.8, VERDE_2, 0.003, n=10)
        ball(r, (0, 0, alto * 0.86), (0.03, 0.095, 0.2), (VERDE, "#63b184")[i % 2], n=16)
    return mata


def hacer_mesa(e):
    """Mesa de madera clara con cajonera, y el peldaño que lleva a la bandeja."""
    m = group("Mesa", e, (*MESA, S))
    box(m, (0, 0, TABLERO - 0.03), (MESA_L, MESA_F, 0.06), MADERA, 0.022)
    box(m, (0, 0, TABLERO - 0.085), (MESA_L - 0.14, MESA_F - 0.14, 0.06), MADERA_2, 0.012)
    for x in (-1.0, 0.98):
        for y in (-0.44, 0.44):
            cyl(m, (x, y, 0.21), 0.034, 0.42, MADERA_2, 0.01, n=18, top=0.05)
    box(m, (-0.42, -0.02, 0.24), (0.72, 0.86, 0.36), MARFIL, 0.025)
    for z in (0.155, 0.325):
        box(m, (-0.42, -0.458, z), (0.64, 0.024, 0.145), MARFIL_2, 0.01)
        cyl(m, (-0.42, -0.485, z), 0.026, 0.04, brass(), 0.008, FRONT, n=18)
    p = group("Peldaño", e, (*PELDANO, S))
    box(p, (0, 0, ALTO_PELDANO / 2 - 0.012), (0.5, 0.5, ALTO_PELDANO - 0.024), MADERA_2, 0.02)
    box(p, (0, 0, ALTO_PELDANO - 0.014), (0.56, 0.56, 0.028), VIOLETA_2, 0.01)
    box(p, (0, -0.283, ALTO_PELDANO - 0.016), (0.54, 0.012, 0.03), brass(), 0.004)


def hacer_portatil(e):
    """El portátil abierto. Devuelve el conjunto y el disco de la pantalla."""
    p = group("Portátil", e, en_portatil(Z), (0, 0, deg(PORTATIL_G)))
    box(p, (0, 0, 0.032), (PA, PF, 0.056), GRAFITO, 0.022)
    box(p, (0, 0.1, 0.061), (PA - 0.14, 0.4, 0.008), SOMBRA, 0.003)
    for j in range(4):  # filas de teclas; la de abajo, con la barra
        for x, w in (((-0.37, 0.3), (0.0, 0.4), (0.37, 0.3)) if j == 0 else ((-0.42, 0.2), (-0.03, 0.54), (0.41, 0.3))):
            box(p, (x, -0.045 + j * 0.095, 0.07), (w, 0.077, 0.018), GRIS, 0.007)
    box(p, (0, -0.25, 0.061), (0.36, 0.19, 0.008), GRAFITO_2, 0.003)
    for s in (-1, 1):
        cyl(p, (s * 0.42, PF / 2 - 0.03, 0.07), 0.026, 0.18, GRAFITO_2, 0.006, (0, pi / 2, 0), n=18)
    cyl(p, (PA / 2 + 0.004, 0.16, 0.034), 0.02, 0.02, brass(), 0.004, (0, pi / 2, 0), n=16)
    t = group("Tapa", p, (0, PF / 2 - 0.03, 0.06), (deg(TAPA_G), 0, 0))
    box(t, (0, 0, PH / 2), (PA, 0.045, PH), GRAFITO, 0.02)
    box(t, (0, -0.024, PH / 2 + 0.01), (PA - 0.1, 0.012, PH - 0.12), lit("#4fa9cf", 0.45), 0.004)
    # Barra de la ventana, renglones y el hueco donde salta el visto.
    box(t, (0, -0.034, PH - 0.115), (PA - 0.16, 0.01, 0.075), lit(NIEBLA, 0.3), 0.004)
    for k in range(3):
        cyl(t, (-0.52 + k * 0.06, -0.042, PH - 0.115), 0.018, 0.01, (VIOLETA_2, AMBAR, GRIS)[k], 0.003, FRONT, n=14)
    for k, w in enumerate((0.42, 0.32, 0.38, 0.24)):
        box(t, (-0.54 + w / 2, -0.034, PH - 0.25 - k * 0.095), (w, 0.01, 0.04), NIEBLA, 0.004)
    ring(t, (0.26, -0.034, 0.37), 0.225, 0.012, NIEBLA, rot=FRONT)
    d = group("Visto en la pantalla", t, (0.26, -0.07, 0.37))
    hacer_disco(d, 0.27)
    return p, d


def hacer_flexo(e):
    """Flexo de latón con una lupa. La lente va abierta, salvo con el sello ampliado."""
    g = group("Pie del flexo", e, PIE)
    cyl(g, (0, 0, -0.066), 0.13, 0.045, VIOLETA_3, 0.016, n=40)
    cyl(g, (0, 0, -0.03), 0.05, 0.05, brass(), 0.01, n=24)
    ball(g, Z, 0.055, brass(), n=20)
    huesos = []
    for nombre in ("Brazo del flexo", "Antebrazo del flexo"):
        h = group(nombre, e)
        for x in (-0.028, 0.028):
            cyl(h, (x, 0, -HUESO_F / 2), 0.015, HUESO_F, brass(), 0.003, n=12)
        cyl(h, Z, 0.052, 0.1, VIOLETA_3, 0.012, (0, pi / 2, 0), n=24)
        huesos.append(h)
    ll = group("Lupa", e)
    cyl(ll, (0, 0, (R_LUPA + CUELLO) / 2), 0.022, CUELLO - R_LUPA, brass(), 0.005, n=14)
    ball(ll, (0, 0, CUELLO), 0.055, VIOLETA_3, n=20)
    cyl(ll, (0, 0, R_LUPA + 0.05), 0.045, 0.08, VIOLETA_3, 0.012, n=20)
    ring(ll, Z, R_LUPA, 0.036, brass(), rot=FRONT)
    grande = group("Sello ampliado", ll)
    cyl(grande, Z, R_LUPA - 0.02, 0.014, MARFIL, 0.003, FRONT, n=48)
    hacer_sello(grande, (0, -0.02, 0), 0.19)
    return huesos, ll, grande


def hacer_sello(par, sitio, r):
    """Sello de lacre burdeos con su orla y una marca en relieve; mira a -y."""
    g = group("Sello", par, sitio)
    cyl(g, Z, r, 0.026, BURDEOS, 0.009, FRONT, n=40)
    for k in range(6):
        a = k * pi / 3
        ball(g, (0.93 * r * cos(a), 0.002, 0.93 * r * sin(a)), (0.26 * r, 0.011, 0.26 * r), BURDEOS, n=12)
    ring(g, (0, -0.014, 0), r * 0.7, 0.07 * r, BURDEOS_2, rot=FRONT)
    visto(g, (0, -0.015, 0), r * 0.72, MARFIL)


def hacer_diploma(e):
    """Diploma marfil, con el origen en su base: orla, renglones, sello con cinta, pies de latón y cordón."""
    d = group("Diploma", e)
    box(d, (0, 0, DH / 2), (DW, 0.034, DH), MARFIL, 0.012)
    for z in (0.055, DH - 0.055):
        box(d, (0, -0.02, z), (DW - 0.075, 0.012, 0.018), brass(), 0.004)
    for s in (-1, 1):
        box(d, (s * (DW / 2 - 0.047), -0.021, DH / 2), (0.018, 0.012, DH - 0.13), brass(), 0.004)
        box(d, (s * 0.3, 0.0, 0.012), (0.1, 0.13, 0.024), brass("#b5792f"), 0.008)
    box(d, (0, -0.02, DH - 0.15), (0.6, 0.012, 0.07), VIOLETA, 0.005)
    for z, w in ((DH - 0.265, 0.72), (DH - 0.345, 0.64)):
        box(d, (0, -0.02, z), (w, 0.012, 0.032), GRIS, 0.004)
    for z, w in ((0.31, 0.4), (0.23, 0.46), (0.15, 0.3)):
        box(d, (0.4 - w / 2, -0.02, z), (w, 0.012, 0.03), GRIS, 0.004)
    for s in (-1, 1):
        sitio = (SELLO[0] + s * 0.05, -0.022 - 0.002 * s, SELLO[1] - 0.105)
        box(d, sitio, (0.062, 0.01, 0.13), BURDEOS_2, 0.003, (0, deg(-16 * s), 0))
    hacer_sello(d, (SELLO[0], -0.038, SELLO[1]), 0.115)
    cordon = group("Cordón", d)
    line(cordon, [(-0.32, 0, DH - 0.01), (0, 0.03, DH + 0.12), (0.32, 0, DH - 0.01)], 0.012, VIOLETA_3)
    return d, cordon


def hacer_torre(e):
    """La pasarela. Devuelve sus partes móviles."""
    t = group("Pasarela", e, (*TORRE, S), (0, 0, deg(TORRE_G)))
    box(t, (0, 0, 0.07), (ANCHO + 0.16, FONDO + 0.16, 0.14), VIOLETA_3, 0.03)
    box(t, (0, 0, ALTO / 2), (ANCHO, FONDO, ALTO), VIOLETA, 0.06)
    box(t, (0, 0, ALTO - 0.1), (ANCHO + 0.05, FONDO + 0.05, 0.07), VIOLETA_2, 0.018)
    box(t, (0, 0, ALTO + 0.03), (ANCHO + 0.16, FONDO + 0.16, 0.12), PORCELANA, 0.03)
    box(t, (0, 0, ALTO + 0.105), (ANCHO - 0.1, FONDO - 0.1, 0.05), VIOLETA_3, 0.014)
    y = CARA_T
    for x in (-0.6, 0.6):
        for z in (0.24, 2.15):
            cyl(t, (x, y - 0.006, z), 0.032, 0.02, brass(), 0.006, FRONT, n=14)
    for k in range(5):  # rejilla del costado que se ve
        box(t, (ANCHO / 2 + 0.004, 0.02, 0.62 + k * 0.1), (0.018, 0.5, 0.04), VIOLETA_3, 0.005)
    # Mostrador de latón con dos ménsulas.
    box(t, (0, y - 0.11, 1.16), (1.3, 0.28, 0.06), brass(), 0.02)
    box(t, (0, y - 0.13, 1.194), (1.14, 0.2, 0.018), brass("#e8b36a"), 0.006)
    for x in (-0.595, 0.595):
        box(t, (x, y - 0.07, 1.077), (0.06, 0.16, 0.12), brass("#b5792f"), 0.016)
    # Ventanilla: fondo oscuro, marco y persiana de toldo.
    box(t, (0, y - 0.002, 1.65), (0.96, 0.012, 0.7), SOMBRA, 0.003)
    for x in (-0.511, 0.511):
        box(t, (x, y - 0.075, 1.65), (0.07, 0.17, 0.82), PORCELANA, 0.018)
    for z in (1.262, 2.035):
        box(t, (0, y - 0.073, z), (0.956, 0.158, 0.074), PORCELANA, 0.018)
    toldo = group("Toldo", t, (0, y - 0.15, 1.985))
    box(toldo, (0, 0, -0.335), (0.93, 0.026, 0.67), VIOLETA_2, 0.01)
    for k in range(4):
        box(toldo, (0, -0.015, -0.12 - k * 0.15), (0.82, 0.014, 0.05), VIOLETA_3, 0.005)
        box(toldo, (0, 0.015, -0.12 - k * 0.15), (0.86, 0.012, 0.075), MARFIL, 0.004)
    box(toldo, (0, -0.028, -0.645), (0.3, 0.032, 0.035), brass(), 0.01)
    # Gancho del diploma.
    cyl(t, (0, y - 0.1, 2.19), 0.022, 0.22, brass(), 0.006, FRONT, n=16)
    ball(t, (0, y - 0.21, 2.19), 0.036, brass(), n=16)
    # Hueco de la bandeja con su marco, la bandeja y la trampilla.
    z = BANDEJA_Z
    box(t, (0, y - 0.003, z + 0.21), (1.0, 0.012, 0.44), SOMBRA, 0.003)
    for x in (-0.527, 0.527):
        box(t, (x, y - 0.012, z + 0.2), (0.05, 0.05, 0.5), brass("#b5792f"), 0.012)
    b = group("Bandeja", t, (0, y, 0))
    box(b, (0, -0.045, z + 0.1), (0.98, 0.045, 0.2), VIOLETA_2, 0.016)
    box(b, (0, -0.072, z + 0.175), (0.9, 0.014, 0.022), brass(), 0.005)
    ring(b, (0, -0.074, z + 0.08), 0.07, 0.016, brass(), a0=pi, a1=2 * pi, rot=FRONT)
    box(b, (0, 0.36, z + 0.03), (0.93, 0.76, 0.035), VIOLETA_3, 0.012)
    for x in (-0.467, 0.467):
        box(b, (x, 0.36, z + 0.09), (0.032, 0.77, 0.16), brass(), 0.012)
    c, s = cos(deg(CAMA)), sin(deg(CAMA))
    lecho = (0, 0.05 + 0.3 * c + 0.017 * s, z + 0.075 + 0.3 * s - 0.017 * c)
    box(b, lecho, (0.88, 0.6, 0.034), ROSA_3, 0.012, (deg(CAMA), 0, 0))
    h = group("Trampilla", t, (0, y - 0.045, z + 0.425))
    box(h, (0, 0, -0.105), (0.97, 0.026, 0.21), VIOLETA_2, 0.01)
    box(h, (0, -0.017, -0.105), (0.8, 0.014, 0.1), VIOLETA_3, 0.005)
    cyl(h, Z, 0.022, 0.98, brass(), 0.005, (0, pi / 2, 0), n=18)
    # Volante.
    cyl(t, (0, y - 0.03, 0.35), 0.08, 0.08, VIOLETA_3, 0.012, FRONT, n=24)
    v = group("Volante", t, (0, y - 0.09, 0.35))
    ring(v, Z, 0.19, 0.028, brass(), rot=FRONT)
    for k in range(3):
        box(v, (0, 0.002 * k, 0), (0.36, 0.026, 0.034), brass(), 0.008, (0, k * pi / 3, 0))
    cyl(v, (0, -0.02, 0), 0.055, 0.046, brass("#b5792f"), 0.012, FRONT, n=24)
    # Embudo del costado izquierdo, por donde entra el tubo.
    lado = group("Embudo", t, (-ANCHO / 2, 0.05, 1.0), (0, deg(-90), 0))
    cyl(lado, (0, 0, 0.03), 0.17, 0.08, VIOLETA_3, 0.012, n=40)
    cyl(lado, (0, 0, 0.16), 0.14, 0.22, brass(), 0.012, n=48, top=0.26)
    ring(lado, (0, 0, 0.27), 0.255, 0.028, brass("#b5792f"))
    # Farol: apagado, y encendido en menta.
    z = ALTO + 0.13
    cyl(t, (0, 0, z + 0.04), 0.21, 0.08, brass(), 0.02, n=40)
    cyl(t, (0, 0, z + 0.2), 0.145, 0.24, NIEBLA, 0.02, n=40)
    luz = group("Luz del farol", t, (0, 0, z + 0.2))
    cyl(luz, Z, 0.165, 0.232, lit(mint, 1.7), 0.02, n=40)
    ring(luz, Z, 0.21, 0.02, lit(mint, 1.4))
    for k in range(4):
        a = pi / 4 + k * pi / 2
        cyl(t, (0.18 * cos(a), 0.18 * sin(a), z + 0.2), 0.013, 0.26, brass(), 0.003, n=10)
    cyl(t, (0, 0, z + 0.385), 0.22, 0.13, brass(), 0.012, n=40, top=0.05)
    ball(t, (0, 0, z + 0.47), 0.045, brass(), n=16)
    return t, toldo, b, h, v, luz


def hacer_brazo(t, lado, mano_f):
    """Brazo de la torre: hombro, dos huesos y una manopla, que siguen a `mano_f` (en la escena)."""
    hombro = (lado * HOMBRO_T[0], *HOMBRO_T[1:])
    ball(t, hombro, 0.15, VIOLETA_3)
    ring(t, (lado * (ANCHO / 2 + 0.012), hombro[1], hombro[2]), 0.15, 0.025, brass(), rot=(0, pi / 2, 0))
    codos, manos = {}, {}
    for f in range(1, FIN + 1):
        manos[f] = a_torre(mano_f(f), f)
        n = hypot(*resta(manos[f], hombro))
        # El codo sale por el costado: no se mete en la torre.
        codos[f] = codo(hombro, manos[f], max(HUESO, n / 1.98), (lado * 0.9, -1.1, -0.6))
    a = group("Brazo", t)
    cyl(a, (0, 0, -HUESO / 2), 0.074, HUESO, VIOLETA_2, 0.02, n=28, top=0.09)
    b = group("Antebrazo", t)
    ball(b, Z, 0.1, brass(), n=24)
    cyl(b, (0, 0, -HUESO / 2 + 0.03), 0.068, HUESO - 0.1, VIOLETA_2, 0.02, n=28, top=0.074)
    cyl(b, (0, 0, -HUESO + 0.15), 0.092, 0.07, brass(), 0.014, n=28)
    ball(b, (0, 0, -HUESO), (0.098, 0.088, 0.115), PORCELANA, n=24)
    ball(b, (-lado * 0.085, -0.03, -HUESO + 0.02), (0.045, 0.045, 0.07), PORCELANA, n=16)
    tramo_vivo(a, lambda f: hombro, codos.get, HUESO)
    tramo_vivo(b, codos.get, manos.get, HUESO)


def hacer_servidor(e):
    """Pedestal y servidor azul tinta, con el origen en su base. Devuelve la parte que se mueve."""
    p = group("Pedestal", e, (*SERVIDOR, S), (0, 0, deg(8)))
    box(p, (0, 0, PEDESTAL / 2 - 0.004), (0.78, 0.62, PEDESTAL - 0.012), MARFIL, 0.03)
    box(p, (0, 0, PEDESTAL - 0.025), (0.86, 0.7, 0.05), MARFIL_2, 0.014)
    g = group("Servidor", e, (*SERVIDOR, S + PEDESTAL), (0, 0, deg(8)))
    box(g, (0, 0, 0.025), (0.58, 0.46, 0.05), CARA, 0.012)
    box(g, (0, 0, SERVIDOR_H / 2 + 0.02), (0.66, 0.54, SERVIDOR_H - 0.04), PORCELANA, 0.05)
    box(g, (0, -0.27, SERVIDOR_H / 2), (0.54, 0.03, SERVIDOR_H - 0.2), TINTA, 0.012)
    for k in range(3):
        box(g, (-0.05, -0.288, 0.27 + 0.19 * k), (0.36, 0.014, 0.095), SOMBRA, 0.005)
        box(g, (-0.05, -0.297, 0.245 + 0.19 * k), (0.32, 0.01, 0.02), NIEBLA, 0.003)
        cyl(g, (0.19, -0.288, 0.27 + 0.19 * k), 0.028, 0.02, lit((mint, co)[k % 2], 1.4), 0.006, FRONT, n=18)
    cyl(g, (0, -0.292, 0.86), 0.075, 0.03, brass(), 0.008, FRONT, n=32)
    ball(g, (0, -0.31, 0.86), (0.052, 0.024, 0.052), lit(co, 1.2), n=20)
    box(g, (0, 0, SERVIDOR_H + 0.012), (0.6, 0.36, 0.03), brass(), 0.01)
    box(g, (0, 0, SERVIDOR_H + 0.026), (0.5, 0.24, 0.012), SOMBRA, 0.003)
    return g


def hacer_riel(e):
    """Raíl de dos varas con travesaños, poste al fondo y campana. Devuelve los dos carritos y la campana."""
    a, b = en_riel(0.64), en_riel(RIEL_L + 0.44)
    for alto, r in ((0.0, 0.024), (0.1, 0.016)):
        line(e, [suma(a, (0, 0, alto)), suma(b, (0, 0, alto))], r, brass())
    for k in range(6):
        x, y, z = en_riel(0.75 + k * (RIEL_L - 0.4) / 5)
        cyl(e, (x, y, z + 0.05), 0.011, 0.1, brass("#b5792f"), 0.002, n=10)
    p = group("Poste del raíl", e, (b[0], b[1], S))
    alto = b[2] - S
    cyl(p, (0, 0, 0.04), 0.15, 0.08, VIOLETA_3, 0.02, n=32)
    cyl(p, (0, 0, (alto + 0.29) / 2), 0.038, alto + 0.29, VIOLETA, 0.008, n=20)
    ball(p, (0, 0, alto), 0.075, brass(), n=20)
    ball(p, (0, 0, alto + 0.3), 0.055, brass(), n=20)
    box(p, (0.17, -0.02, alto + 0.22), (0.34, 0.035, 0.035), brass(), 0.01)
    c = group("Campana", p, (0.3, -0.02, alto + 0.205))
    cyl(c, (0, 0, -0.1), 0.115, 0.15, brass(), 0.012, n=36, top=0.05)
    ring(c, (0, 0, -0.17), 0.115, 0.016, brass("#b5792f"))
    ball(c, (0, 0, -0.195), 0.032, VIOLETA_3, n=16)
    carros = {}
    for nombre in CARRO:
        g = group("Carrito", e)
        for x in (-0.045, 0.045):
            cyl(g, (x, -0.034, 0.03), 0.035, 0.022, VIOLETA_2, 0.006, FRONT, n=22)
        box(g, (0, -0.05, -0.005), (0.15, 0.014, 0.05), CARA, 0.005)
        ring(g, (0, -0.03, -0.075), 0.035, 0.011, brass(), rot=FRONT)
        carros[nombre] = g
    return carros, c


def hacer_llave(e):
    """Llave grande de latón: el ojo arriba, las guardas abajo; mira a -y."""
    g = group("Llave", e)
    ring(g, (0, 0, 0.18), 0.125, 0.036, brass(), rot=FRONT)
    cyl(g, (0, 0, 0.035), 0.055, 0.05, brass("#b5792f"), 0.012, n=22)
    cyl(g, (0, 0, -0.15), 0.034, 0.34, brass(), 0.01, n=22)
    for z, w in ((-0.27, 0.17), (-0.19, 0.12)):
        box(g, (w / 2, 0, z), (w, 0.05, 0.05), brass(), 0.012)
    return g


def hacer_movil(e):
    """Móvil grafito con la pantalla ámbar y un visto."""
    g = group("Móvil", e)
    box(g, Z, (0.33, 0.056, 0.58), GRAFITO, 0.024)
    box(g, (0, -0.027, 0.0), (0.275, 0.014, 0.47), lit(AMBAR, 0.9), 0.005)
    visto(g, (0, -0.036, 0.04), 0.12, MARFIL)
    box(g, (0, -0.036, -0.15), (0.17, 0.008, 0.035), MARFIL, 0.003)
    box(g, (0, -0.029, 0.262), (0.07, 0.008, 0.013), SOMBRA, 0.002)
    box(g, (0.168, 0, 0.1), (0.014, 0.026, 0.09), GRIS, 0.004)
    return g


def hacer_chapa(e):
    """Chapa de portal marfil con muescas; el origen, en el borde que encaja en la tapa."""
    g = group("Chapa", e)
    box(g, (0, 0, 0.23), (0.64, 0.05, 0.42), VIOLETA_3, 0.024)
    box(g, (0, -0.022, 0.23), (0.585, 0.024, 0.365), MARFIL, 0.01)
    for i, n in enumerate((2, 1, 3)):  # tres grupos de muescas
        for k in range(n):
            x = -0.17 + i * 0.17 + (k - (n - 1) / 2) * 0.046
            box(g, (x, -0.035, 0.23), (0.026, 0.014, 0.19), TINTA, 0.005)
    for x in (-0.255, 0.255):
        cyl(g, (x, -0.036, 0.23), 0.02, 0.014, brass(), 0.004, FRONT, n=16)
    for x in (-0.19, 0.19):
        for y in (-0.04, 0.04):
            box(g, (x, y, -0.02), (0.09, 0.022, 0.13), brass(), 0.007)
    return g


def hacer_listin(e):
    """Listín gordo azul con uñeros en el canto; el origen, en la base."""
    g = group("Listín", e)
    for y in (-LF / 2 + 0.014, LF / 2 - 0.014):
        box(g, (0, y, LH / 2), (LW, 0.028, LH), AZUL, 0.01)
    box(g, (-LW / 2 + 0.018, 0, LH / 2), (0.045, LF - 0.012, LH - 0.008), AZUL_2, 0.012)
    box(g, (0.004, 0, LH / 2), (LW - 0.05, LF - 0.052, LH - 0.03), MARFIL, 0.006)
    for z in (0.12, 0.5):
        box(g, (-LW / 2 - 0.001, 0, z), (0.018, LF - 0.05, 0.03), brass(), 0.004)
    for k in range(5):
        canto = (LW / 2 - 0.006, -0.06 + k * 0.03, LH - 0.1 - k * 0.1)
        box(g, canto, (0.05, 0.026, 0.075), (AMBAR, NIEBLA)[k % 2], 0.006)
    y = -LF / 2 - 0.003
    box(g, (0.01, y, LH - 0.17), (0.34, 0.014, 0.19), MARFIL, 0.005)
    for k in range(3):  # tres nombres, cada uno con su punto
        z = LH - 0.115 - k * 0.055
        box(g, (-0.045, y - 0.01, z), (0.17, 0.01, 0.024), AZUL_2, 0.003)
        ball(g, (0.115, y - 0.008, z), (0.02, 0.009, 0.02), AMBAR, n=12)
    ring(g, (0.01, y, 0.19), 0.095, 0.014, NIEBLA, rot=FRONT)
    ball(g, (0.01, y, 0.19), (0.04, 0.012, 0.04), NIEBLA, n=16)
    return g


def hacer_tubo(e):
    """Anillos cian con collarines, del portátil al embudo."""
    anillos, nudos = [], [en_tubo(i / ANILLOS) for i in range(ANILLOS + 1)]
    for i, (a, b) in enumerate(zip(nudos, nudos[1:])):
        d = resta(a, b)
        n = hypot(*d)
        g = group("Anillo del tubo", e, mezcla(a, b, 0.5), apunta(d))
        cyl(g, Z, 0.145, round(n + 0.05, 3), "#12a9c4", 0.02, n=36)
        cyl(g, (0, 0, -n / 2), 0.172, 0.046, brass() if i % 2 == 0 else PORCELANA, 0.014, n=36)
        anillos.append(g)
    return anillos


def hacer_persona(e):
    """Quien teletrabaja: jersey verde hoja, pelo negro rizado y zapatillas de casa."""
    raiz = group("Persona", e)
    c = group("Cuerpo", raiz, Z, Z, EP)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.44, CARA, 0.03, top=0.095)
        box(p, (0, -0.045, -0.435), (0.16, 0.26, 0.085), MARFIL_2, 0.036)
        box(p, (0, -0.06, -0.4), (0.13, 0.16, 0.05), VIOLETA_2, 0.02)
        graba(p, GIRO, lambda f, s=s: (deg(s * paso(f)[0]), 0, 0))
        hombro = (s * HOMBRO[0], *HOMBRO[1:])
        b = group("Brazo", c, hombro)
        ball(b, Z, 0.08, VERDE)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, VERDE, 0.02, top=0.074)
        cyl(b, (0, 0, -0.345), 0.069, 0.045, VERDE_2, 0.012)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        tramo_vivo(b, lambda f, h=hombro: h, lambda f, s=s: mano(s, f), BRAZO)
    cyl(c, (0, 0, 0.68), 0.225, 0.46, VERDE, 0.08, top=0.18)
    cyl(c, (0, 0, 0.475), 0.232, 0.055, VERDE_2, 0.016)
    ring(c, (0, 0, 0.905), 0.095, 0.03, VERDE_2)
    cyl(c, (0, 0, 0.95), 0.078, 0.12, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.2), (0.215, 0.18, 0.2), PELO)
    for x, y, z, r in ((-0.17, -0.04, 0.27, 0.085), (-0.06, -0.09, 0.335, 0.09), (0.07, -0.09, 0.34, 0.09),
                       (0.17, -0.03, 0.27, 0.085), (-0.2, 0.07, 0.15, 0.09), (0.2, 0.07, 0.15, 0.09),
                       (0.0, 0.06, 0.38, 0.1), (-0.12, 0.17, 0.08, 0.09), (0.12, 0.17, 0.08, 0.09)):
        ball(n, (x, y, z), r, PELO, n=16)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    line(n, [(-0.045, -0.186, 0.075), (0, -0.192, 0.06), (0.045, -0.186, 0.075)], 0.009, "#7a3f35", soft=True)
    graba(raiz, "location", lambda f: en_persona(Z, f))
    graba_giro(c, lambda f: (0, 0, RUMBO(f)))
    graba_giro(n, lambda f: (MIRA(f)[0], 0, MIRA(f)[1]))


# Montaje ---------------------------------------------------------------------------------------------


def anima_mesa(e):
    hacer_mesa(e)
    p, listo = hacer_portatil(e)
    x, y, z = en_portatil(Z)
    graba(p, "location", lambda f: (x, y, z + BRINCO(f)))
    graba(listo, "scale", lambda f: (PANTALLA_K(f),) * 3)
    (brazo, antebrazo), lupa, grande = hacer_flexo(e)
    dobla = {f: codo(PIE, munequilla(f), HUESO_F, (-0.75, 0.55, 0.75)) for f in range(1, FIN + 1)}
    tramo_vivo(brazo, lambda f: PIE, dobla.get, HUESO_F)
    tramo_vivo(antebrazo, dobla.get, munequilla, HUESO_F)
    graba(lupa, "location", LENTE)
    graba_giro(lupa, lambda f: (*LENTE_G(f), 0))
    visible(grande, (27, 34))
    hacer_persona(e)


def anima_torre(e):
    t, toldo, bandeja, trampilla, volante, luz = hacer_torre(e)
    graba(t, "scale", lambda f: (1.5 - 0.5 * TORRE_K(f), 1.5 - 0.5 * TORRE_K(f), TORRE_K(f)))
    graba(t, "location", lambda f: (*TORRE, S + TORRE_H(f)))
    graba_giro(toldo, lambda f: (TOLDO(f), 0, 0))
    graba(bandeja, "location", lambda f: (0, CARA_T - BANDEJA(f), 0))
    graba_giro(trampilla, lambda f: (TRAMPILLA(f), 0, 0))
    graba_giro(volante, lambda f: (0, VOLANTE(f), 0))
    visible(luz, FAROL)
    hacer_brazo(t, -1, mano_izquierda)
    hacer_brazo(t, 1, mano_derecha)
    d, cordon = hacer_diploma(e)
    graba(d, "location", diploma)
    graba_giro(d, giro_diploma)
    graba(d, "scale", lambda f: tuple(DIPLOMA_E(f) * k for k in (*(1.5 - DIPLOMA_K(f) / 2,) * 2, DIPLOMA_K(f))))
    visible(cordon, (35, FIN))


def anima_objetos(e):
    for nombre, hacer in (("llave", hacer_llave), ("movil", hacer_movil)):
        g = hacer(e)
        graba(g, "location", lambda f, n=nombre: objeto(n, f)[0])
        graba_giro(g, lambda f, n=nombre: objeto(n, f)[1])
        visible(g, (35, 90))
    d = group("Disco", e)
    hacer_disco(d, R_DISCO)
    graba(d, "location", disco_menta)
    graba_giro(d, lambda f: (0, DISCO_G(f), 0))
    visible(d, (93, FIN))
    c = hacer_chapa(e)
    graba(c, "location", chapa)
    graba_giro(c, CHAPA_G)
    visible(c, ACCIONES["direccion"])
    listado = group("Listín a la vista", e)
    g = hacer_listin(listado)
    graba(g, "location", listin)
    graba_giro(g, lambda f: (LISTIN_G(f), 0, LISTIN_Z(f)))
    graba(g, "scale", lambda f: (*(1.5 - LISTIN_K(f) / 2,) * 2, LISTIN_K(f)))
    visible(listado, ACCIONES["direccion"])
    for i, a in enumerate(hacer_tubo(e)):
        def tamano(f, i=i):
            k = anillo(i, f)
            return (k, k, min(1.0, k)) if k > 0.02 else (HIDE,) * 3
        graba(a, "scale", tamano)


def anima_fondo(e):
    s = hacer_servidor(e)
    graba_giro(s, lambda f: (*SERVIDOR_G(f), 8))
    graba(s, "scale", lambda f: (1.5 - 0.5 * SERVIDOR_K(f), 1.5 - 0.5 * SERVIDOR_K(f), SERVIDOR_K(f)))
    graba(s, "location", lambda f: (*SERVIDOR, S + PEDESTAL + SERVIDOR_S(f)))
    carros, campana = hacer_riel(e)
    for nombre, g in carros.items():
        graba(g, "location", lambda f, n=nombre: en_riel(CARRO[n](f)))
    tiembla(campana, (3, 10, (0, 16, 0)), (20, 27, (0, 14, 0)), (65, 70, (0, 18, 0)), (82, 91, (0, 38, 0)),
            (94, 102, (0, 24, 0)), (114, 121, (0, 16, 0)), (133, 138, (0, 34, 0)))


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    taza = hacer_suelo(e)
    mata = hacer_planta(e)
    anima_mesa(e)
    anima_torre(e)
    anima_objetos(e)
    anima_fondo(e)
    # Reacciones: la planta y la taza, con cada golpe.
    tiembla(mata, (4, 11, (4, 6, 0)), (20, 26, (5, 8, 0)), (40, 46, (4, 6, 0)), (51, 56, (4, 6, 0)),
            (65, 70, (7, 10, 0)), (74, 81, (4, 6, 0)), (91, 97, (4, 6, 0)), (98, 104, (5, 8, 0)), (114, 119, (4, 6, 0)),
            (124, 129, (4, 7, 0)), (133, 138, (7, 10, 0)))
    saltos = pista(*(clave for g in (20, 66, 114, 124, 133) for clave in cae_y_bota(g, 0.07)))
    graba(taza, "location", lambda f: (*TAZA[:2], TAZA[2] + saltos(f)))
    return dict(ACCIONES)
