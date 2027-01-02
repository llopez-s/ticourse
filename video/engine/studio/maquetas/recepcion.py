"""La recepción: la vecina escribe a la sede y cree que le contesta el edificio; detrás hay dos servidores.

A la izquierda, la casa de la vecina en corte, con su tableta y un teléfono antiguo. En el centro, la recepción de la
sede: mostrador turquesa enorme bajo un frontón de granito azulado, con su recepcionista. Detrás, a la derecha, dos
servidores altos que tapa un biombo, y una barandilla de latón. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  llama      1 el teléfono salta (3), se descuelga y el auricular cae en la mesita (9)             reposo 10-11
            12 la vecina se vuelve y toca la tableta (16), que se queda con un aro de espera (17)  reposo 21-22
            23 la carta sale de la casa (30) y se queda a medio camino, temblando; manos vacías    reposo 33-34
  reparte   35 el biombo se pliega (42) y se ven los servidores; la recepción bota (41)            reposo 45-46
            47 la carta llega a las manos del recepcionista (51), que la lleva a la derecha (56)   reposo 57-58
            59 la lanza al segundo servidor (63), que bota; la lámina vuela a la tableta (68)      reposo 69-70
  espera    71 el recepcionista lanza la carta al primer servidor (77), que se la traga (79)       reposo 81-82
            83 el servidor se apaga (86), se vence sobre la barandilla (89) y humea (92)           reposo 93-94
            95 el reloj de arena da media vuelta (100) y se vacía (104); paleta coral (102)        reposo 105-106
  revisa   107 la vecina va a pulsar el botón (110) y el cartel de la mano abierta la frena (112)  reposo 116-117
           118 la persona de Informática cruza por delante y deja la caja de herramientas (126)    reposo 126-127
           128 endereza el servidor (132), el piloto pasa a menta (133) y bota (135)               reposo 137-138

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, coral, cyl, group, ink, key, line, link, lit, material, mint
from props import rims, ring, shade

CAMERA = (7.8, 1.45, 28, 20)
ACCIONES = dict(llama=[1, 34], reparte=[35, 70], espera=[71, 106], revisa=[107, 138])
# El salto del teléfono y el auricular en el aire, la carta por delante de la casa, el biombo abierto de más, el bote,
# la carta y la lámina en vuelo, el servidor vencido, el reloj en diagonal, la paleta y el cartel pasados de alto, la
# persona a medio cruce, el servidor pasado de largo y su bote.
EXTREMOS = [3, 6, 16, 26, 38, 41, 49, 62, 66, 67, 76, 89, 98, 102, 112, 122, 132, 135]
# La carta, a medio camino; la lámina, en la tableta; la paleta, en alto; el piloto, en menta.
LATE_ANCHORS = {"llama": 30, "reparte": 68, "espera": 103, "revisa": 134}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "mostrador": (0.1681, -0.5136, 0.73),  # el frente del mostrador (siempre)
    "servidor1": (1.3618, 0.8378, 1.86),  # la banda del primero, de pie (1-83 y 134-138); se ve sobre el biombo
    "servidor2": (2.1501, 1.0638, 1.86),  # la banda del segundo (siempre, menos en el bote de 66-68)
    "casa": (-2.0946, -0.1325, 1.99),  # el hastial de la casa (siempre)
    "llama": (-0.6168, -1.4044, 1.6),  # la carta, a medio camino (30-47)
    "reparte": (-1.6677, -0.3516, 1.2166),  # la lámina, en la tableta (68-70)
    "espera": (0.0659, -0.0123, 1.87),  # la paleta coral, en alto (103-106)
    "revisa": (1.5992, 1.1347, 2.14),  # el piloto menta del servidor enderezado (134-138)
    "foco": (0.1019, -0.2829, 1.5),  # el hueco de la recepción, sobre el mostrador
}

S = 0.36  # suelo de la explanada, sobre la tapa de la peana
FIN = ACCIONES["revisa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2] - 12  # giro de la escena en el mundo
GIRO = "rotation_euler"
EJE_X = (0, pi / 2, 0)

GRANITO, GRANITO_2, GRANITO_3 = "#8fa3b8", "#6f859c", "#c3cfdb"
BURDEOS, BURDEOS_2 = "#8a3b4a", "#6d2b39"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f9a94", "#157570", "#43b8b1"
MARFIL, CREMA, LOSA, LOSA_2 = "#f1e7d0", "#f7efdc", "#dfe3e6", "#c6ccd3"
OLIVA, OLIVA_2, OCRE, OCRE_2, CIAN = "#7d8449", "#646b38", "#c98f3a", "#a87428", "#16c3dc"
MADERA, MADERA_2, AZUL, AZUL_2 = "#d9b98c", "#a87a47", "#2f5f9e", "#4a7dbf"
CIPRES, CIPRES_2, BARRO, HUMO, HUMO_2 = "#3f7a62", "#5a9a7c", "#c08a68", "#b4bdc8", "#98a3b0"
CANAS, NEGRO, CASTANO = "#9aa0a8", "#1d1a20", "#5a3425"

CASA_X, CASA_S = -2.05, 0.41  # eje de la casa y su suelo de madera
REC_X, TARIMA, MOSTRADOR = 0.02, S + 0.244, S + 0.704  # eje de la recepción, suelo de detrás y tapa del mostrador
S1, S2, FRENTE = 1.68, 2.36, 0.45  # los servidores y el plano de su frontal
RANURA = S + 1.02
TAB, VUELCO = (-1.7, 0.2, 1.2), -12.0  # centro de la tableta e inclinación hacia atrás
MESITA, MESITA_Z = (-1.66, -0.76), CASA_S + 0.47
BIOMBO_X, BIOMBO_Y, HOJA = 2.74, -0.05, 0.355  # la bisagra fija, a la derecha, y el ancho de cada hoja
RELOJ_X, RELOJ_Y, RELOJ_H, RELOJ_R = -0.46, -0.3, 0.8, 0.22
CARTEL = (-1.72, -0.2)
CADERA, HOMBRO, BRAZO = 0.48, (0.25, -0.02, 0.86), 0.5


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * max(0, min(1, t)))) / 2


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


def curva(p, c, q, t):
    """Arco de `p` a `q` que tira hacia `c`."""
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * m + t * t * b for a, m, b in zip(p, c, q))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Guion:
    """Papel de una persona: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Rumbo 0 mira a la cámara; positivo, hacia la derecha de la imagen. Las manos van a un punto del cuerpo («c», sin
    escalar) o de la escena («e», función de la pose); el brazo apunta a ese punto y se estira lo justo para tocarlo.
    """

    def __init__(self, k, piso, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.k, self.piso, self.anda, self.manos = k, piso, anda, manos
        self.cuerpo = cuerpo if callable(cuerpo) else pista(*cuerpo)
        self.sube = sube if callable(sube) else pista(*sube)
        self.rumbo, self.tronco, self.cabeza = pista(*rumbo), pista(*tronco), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 30 * sin(t) * junta, 0.03 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return self.piso + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / self.k, y / self.k, (p[2] - self.suelo(f)) / self.k - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, baja = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * self.k, y * self.k), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * self.k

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
        quieta = a[1:] == b[1:]
        p = sitio(a) if quieta else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if quieta and a[1] == "c" and p[2] < 0.5:  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.3 * sin(deg(self.marcha(f)[0])), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        largo = max(hypot(*d), 0.55 * BRAZO)  # entre dos gestos, el brazo no se encoge: la mano da un rodeo
        if not quieta:  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.25 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


# El servidor que se vence gira sobre el canto de delante; positivo, hacia la cámara.
VENCE = pista((84, 0.0), (86, -4.0), (89, 24.0), (91, 18.5), (93, 24.0), (129, 24.0), (132, -4.5), (134, 0.0))
SACUDE = temblor((77, 81), (83, 86))
BOTE_1 = pista((133, 0.0), (135, 0.17), (136, 0.0))
BOTE_2 = pista((65, 0.0), (67, 0.19), (69, 0.0))


def en_servidor(x, alto, fuera, f):
    """Punto de la escena pegado al frontal del primer servidor, a `alto` de su base y separado `fuera`."""
    a = deg(VENCE(f))
    return S1 + x, FRENTE - alto * sin(a) - fuera * cos(a), S + alto * cos(a) - fuera * sin(a)


BARANDA = en_servidor(0, 0.78, 0.067, 93)[1:]  # donde se apoya al vencerse
# La recepción entera bota y se chafa un poco; el recepcionista sube con ella.
BOTE = pista((39, 0.0), (41, 0.13), (43, 0.0))
CHAFA = pista((37, 0.0), (39, 0.05), (40, 0.0), (42, 0.0), (43, 0.045), (45, 0.0))
SALTO = pista((87, 0.0), (89, 0.12), (91, 0.0), (133, 0.0), (135, 0.1), (137, 0.0))


# Las personas ----------------------------------------------------------------------------------------

CAE_I, CAE_D = (-0.31, -0.06, 0.38), (0.31, -0.06, 0.38)
LLEVA_I, LLEVA_D = (-0.27, -0.43, 0.9), (0.27, -0.43, 0.9)
VACIA_I, VACIA_D = (-0.47, -0.4, 0.98), (0.47, -0.4, 0.98)
ALTA_I, ALTA_D = (-0.4, -0.2, 1.3), (0.4, -0.2, 1.3)
CARA_I, CARA_D = (-0.2, -0.24, 1.1), (0.2, -0.24, 1.1)
ASOMA_I, ASOMA_D = (-0.3, -0.47, 1.0), (0.3, -0.47, 1.0)
LANZA_I, LANZA_D = (-0.2, -0.5, 1.08), (0.2, -0.5, 1.08)
V = (-2.33, -0.02)


def _pantalla(f):
    return -1.93, 0.115, 1.21


def _casi(f):
    return -2.0, 0.06, 1.16


VECINA = Guion(
    0.77, CASA_S,
    cuerpo=((1, V), (2, V), (5, (-2.39, 0.06)), (9, V), (23, V), (28, (-2.3, -0.16)), (34, (-2.3, -0.16)), (35, V),
            (64, V), (67, (-2.36, -0.04)), (69, V), (87, V), (91, (-2.3, -0.1)), (106, (-2.3, -0.1)), (107, V)),
    rumbo=((1, 30), (2, 30), (5, 12), (9, 40), (12, 40), (16, 66), (23, 66), (28, 22), (34, 22), (35, 66),
           (37, 66), (41, 48), (47, 48), (51, 62), (60, 62), (64, 40), (66, 40), (69, 26), (70, 26), (71, 60),
           (83, 60), (88, 44), (97, 44), (103, 22), (106, 22), (107, 62), (113, 62), (116, 36), (119, 36),
           (125, 52), (133, 52), (136, 34)),
    sube=((1, 0.0), (2, 0.0), (4, 0.12), (6, 0.0), (41, 0.0), (43, 0.08), (45, 0.0), (64, 0.0), (66, 0.1), (68, 0.0),
          (88, 0.0), (90, 0.07), (92, 0.0), (133, 0.0), (135, 0.1), (137, 0.0)),
    # Tronco: adelante, de lado (+ hacia su izquierda) y lo que baja.
    tronco=((1, (0, 0, 0)), (2, (0, 0, 0)), (5, (-10, 0, 0)), (8, (13, 0, 0)), (10, (7, 0, 0)), (12, (7, 0, 0)),
            (14, (-3, 0, 0)), (16, (9, 0, 0)), (20, (0, 0, 0)), (23, (0, 0, 0)), (28, (-4, 7, 0)), (30, (2, -4, 0)),
            (32, (0, 0, 0)), (50, (0, 0, 0)), (54, (10, 0, 0)), (57, (4, 0, 0)), (60, (4, 0, 0)), (64, (-5, 0, 0)),
            (68, (0, 0, 0)), (74, (0, 0, 0)), (78, (9, 0, 0)), (81, (3, 0, 0)), (86, (3, 0, 0)), (90, (-7, 0, 0)),
            (93, (0, 0, 0)), (98, (0, 0, 0)), (102, (9, 0, 0.03)), (105, (3, 0, 0)), (106, (3, 0, 0)), (107, (0, 0, 0)),
            (110, (10, 0, 0)), (113, (-8, 0, 0)), (116, (0, 0, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen, de frente).
    cabeza=((1, (0, 0, 0)), (2, (0, 0, 0)), (5, (-10, 0, 20)), (8, (22, 0, 18)), (10, (16, 0, 14)), (12, (16, 0, 14)),
            (16, (10, 0, 24)), (20, (8, 0, 20)), (23, (8, 0, 20)), (28, (-6, 12, 10)), (31, (-4, -10, 10)),
            (33, (-2, 0, 8)), (34, (-2, 0, 8)), (35, (4, 0, 10)), (41, (-8, 0, 12)), (45, (-4, 0, 12)),
            (47, (-4, 0, 12)), (51, (2, 0, 6)), (59, (2, 0, 6)), (64, (-12, 0, 20)), (68, (10, 0, 26)),
            (70, (10, 0, 26)), (71, (0, 0, 10)), (83, (0, 0, 10)), (90, (-10, 0, 18)), (93, (-4, 0, 18)),
            (99, (-4, 0, 18)), (103, (8, 0, 14)), (106, (8, 0, 14)), (107, (6, 0, 16)), (113, (-6, 0, 6)),
            (115, (10, 0, 12)), (116, (4, 0, 12)), (118, (4, 0, 12)), (125, (0, 0, 14)), (134, (0, 0, 14)),
            (136, (-8, 0, 16))),
    anda=((24, 28), (87, 91)),
    manos={
        -1: ((1, "c", CAE_I), (2, "c", CAE_I), (5, "c", VACIA_I), (9, "c", CAE_I), (23, "c", CAE_I),
             (28, "c", VACIA_I), (30, "c", (-0.5, -0.4, 1.12)), (32, "c", VACIA_I), (34, "c", VACIA_I),
             (35, "c", CAE_I), (64, "c", CAE_I), (67, "c", ALTA_I), (70, "c", ALTA_I), (71, "c", CAE_I),
             (87, "c", CAE_I), (90, "c", CARA_I), (98, "c", CARA_I), (103, "c", VACIA_I), (106, "c", VACIA_I),
             (107, "c", CAE_I), (110, "c", CAE_I), (113, "c", VACIA_I), (116, "c", CAE_I), (133, "c", CAE_I),
             (136, "c", ALTA_I)),
        1: ((1, "c", CAE_D), (2, "c", CAE_D), (5, "c", VACIA_D), (9, "c", CAE_D), (12, "c", CAE_D),
            (14, "c", (0.28, -0.3, 1.0)), (16, "e", _pantalla), (17, "e", _pantalla), (20, "c", CAE_D),
            (23, "c", CAE_D), (28, "c", VACIA_D), (30, "c", (0.5, -0.4, 1.12)), (32, "c", VACIA_D), (34, "c", VACIA_D),
            (35, "c", CAE_D), (64, "c", CAE_D), (67, "c", ALTA_D), (70, "c", ALTA_D), (71, "c", CAE_D),
            (87, "c", CAE_D), (90, "c", CARA_D), (98, "c", CARA_D), (103, "c", VACIA_D), (106, "c", VACIA_D),
            (107, "c", CAE_D), (110, "e", _casi), (111, "e", _casi), (113, "c", VACIA_D), (116, "c", CAE_D),
            (133, "c", CAE_D), (136, "c", ALTA_D)),
    },
)

PALETA = pista((98, (0.14, 0.0, 0.62)), (102, (0.14, 0.0, 1.5)), (103, (0.14, 0.0, 1.44)))

RECEPCIONISTA = Guion(
    0.79, TARIMA,
    cuerpo=((1, (0.0, 0.2)), (24, (0.0, 0.2)), (29, (-0.24, 0.2)), (34, (-0.24, 0.2)), (35, (0.0, 0.2)),
            (47, (0.0, 0.2)), (50, (-0.22, 0.2)), (52, (-0.22, 0.2)), (56, (0.42, 0.2)), (59, (0.42, 0.2)),
            (60, (0.34, 0.2)), (63, (0.5, 0.2)), (70, (0.5, 0.2)), (71, (0.42, 0.2)), (73, (0.32, 0.2)),
            (76, (0.5, 0.2)), (79, (0.42, 0.2)), (86, (0.42, 0.2)), (90, (0.2, 0.2)), (95, (0.2, 0.2)),
            (96, (0.08, 0.2)), (98, (0.08, 0.2)), (102, (0.5, 0.2)), (106, (0.5, 0.2)), (107, (0.1, 0.2)),
            (119, (0.1, 0.2)), (124, (0.35, 0.2))),
    rumbo=((1, -8), (24, -8), (29, -30), (34, -30), (35, 0), (37, 0), (41, 30), (46, 30), (47, 0), (50, -14), (52, -14),
           (56, 36), (59, 36), (60, 20), (63, 52), (66, 30), (68, -12), (70, -12), (71, 36), (73, 18), (76, 54),
           (80, 46), (86, 46), (90, 56), (95, 56), (97, -30), (98, -30), (102, -22), (106, -22), (107, -16),
           (119, -16), (125, 38)),
    sube=lambda f: BOTE(f) + SALTO(f),
    tronco=((1, (0, 0, 0)), (4, (0, 0, 0)), (7, (4, -6, 0)), (10, (0, 0, 0)), (13, (0, 0, 0)), (17, (6, 5, 0)),
            (21, (0, 0, 0)), (24, (0, 0, 0)), (29, (16, 0, 0)), (31, (11, 0, 0)), (34, (11, 0, 0)), (35, (0, 0, 0)),
            (47, (0, 0, 0)), (49, (12, 0, 0)), (51, (3, 0, 0.04)), (54, (0, 0, 0)), (59, (0, 0, 0)), (60, (-9, 0, 0)),
            (62, (13, 0, 0)), (66, (0, 0, 0)), (71, (0, 0, 0)), (73, (-10, 0, 0)), (75, (14, 0, 0)), (79, (0, 0, 0)),
            (86, (0, 0, 0)), (89, (-9, 0, 0)), (93, (0, 0, 0)), (95, (0, 0, 0)), (97, (9, 0, 0)), (100, (0, 0, 0)),
            (102, (-5, 0, 0)), (104, (0, 0, 0))),
    cabeza=((1, (4, 0, 0)), (6, (-2, 0, -26)), (10, (2, 0, -20)), (23, (2, 0, -20)), (29, (-4, 0, -8)),
            (31, (-4, 12, -8)), (34, (-4, 12, -8)), (35, (0, 0, 0)), (41, (-6, 0, 26)), (45, (0, 0, 20)),
            (46, (0, 0, 20)), (47, (0, 0, -16)), (51, (16, 0, 0)), (54, (8, 0, 0)), (57, (2, 0, 12)), (59, (2, 0, 12)),
            (62, (-4, 0, 18)), (67, (-6, 0, -22)), (69, (0, 0, -22)), (70, (0, 0, -22)), (71, (4, 0, 8)),
            (76, (-4, 0, 16)), (81, (0, 0, 12)), (83, (0, 0, 12)), (89, (-12, 0, 14)), (93, (6, 0, 12)),
            (95, (6, 0, 12)), (97, (10, 0, -10)), (102, (-4, 0, -18)), (106, (-4, 0, -18)), (107, (0, 0, -18)),
            (118, (0, 0, -18)), (120, (8, 0, -24)), (126, (6, 0, 10)), (128, (6, 0, 10)), (132, (-8, 0, 16)),
            (136, (-2, 0, 14))),
    anda=((25, 29), (52, 56), (86, 90), (98, 102), (119, 124)),
    manos={
        -1: ((1, "c", CAE_I), (24, "c", CAE_I), (29, "c", ASOMA_I), (34, "c", ASOMA_I), (35, "c", CAE_I),
             (37, "c", CAE_I), (41, "c", VACIA_I), (45, "c", CAE_I), (47, "c", CAE_I), (49, "c", (-0.3, -0.45, 1.1)),
             (51, "c", LLEVA_I), (60, "c", LLEVA_I), (62, "c", LANZA_I), (66, "c", CAE_I), (70, "c", CAE_I),
             (71, "c", LLEVA_I), (74, "c", LLEVA_I), (76, "c", LANZA_I), (80, "c", CAE_I), (86, "c", CAE_I),
             (89, "c", ALTA_I), (93, "c", CAE_I), (95, "c", CAE_I), (96, "c", (-0.3, -0.42, 1.18)),
             (98, "c", (-0.36, -0.4, 1.12)), (99, "e", PALETA), (106, "e", PALETA), (107, "c", CAE_I),
             (132, "c", CAE_I), (136, "c", ALTA_I)),
        1: ((1, "c", CAE_D), (24, "c", CAE_D), (29, "c", ASOMA_D), (34, "c", ASOMA_D), (35, "c", CAE_D),
            (37, "c", CAE_D), (41, "c", VACIA_D), (45, "c", CAE_D), (47, "c", CAE_D), (49, "c", (0.3, -0.45, 1.1)),
            (51, "c", LLEVA_D), (60, "c", LLEVA_D), (62, "c", LANZA_D), (66, "c", CAE_D), (70, "c", CAE_D),
            (71, "c", LLEVA_D), (74, "c", LLEVA_D), (76, "c", LANZA_D), (80, "c", CAE_D), (86, "c", CAE_D),
            (89, "c", ALTA_D), (93, "c", CAE_D), (132, "c", CAE_D), (136, "c", ALTA_D)),
    },
)

CRUCE = (118, 126)
P0, P1, P2 = (-0.85, -2.0), (1.35, -2.0), (1.58, -0.36)
EMPUJA = pista((126, P2), (129, P2), (132, (1.58, -0.23)), (133, (1.58, -0.23)), (136, (1.35, -0.8)))


def _cruza(f):
    return EMPUJA(f) if f >= CRUCE[1] else curva(P0, P1, P2, suave((f - CRUCE[0]) / (CRUCE[1] - CRUCE[0])))


def _empuja_i(f):
    return en_servidor(0.1, 0.98, 0.1, f)


def _empuja_d(f):
    return en_servidor(-0.18, 0.98, 0.1, f)


TECNICA = Guion(
    0.79, S + 0.014,
    cuerpo=_cruza,
    rumbo=((107, 42), (109, 42), (113, 28), (116, 40), (118, 40), (120, 86), (123, 98), (126, 172), (129, 172),
           (132, 176), (133, 176), (136, 60)),
    sube=((107, 0.0), (109, 0.0), (111, 0.06), (113, 0.0), (133, 0.0), (135, 0.11), (136, 0.0)),
    tronco=((107, (0, 0, 0)), (118, (0, 0, 0)), (120, (10, 0, 0)), (123, (10, 0, 0)), (125, (18, 0, 0.1)),
            (126, (6, 0, 0)), (128, (6, 0, 0)), (129, (-3, 0, 0.05)), (131, (13, 0, 0)), (133, (8, 0, 0)),
            (136, (0, 0, 0))),
    cabeza=((107, (0, 0, 10)), (111, (-6, 0, -30)), (116, (0, 0, 12)), (118, (0, 0, 12)), (121, (0, 0, -14)),
            (124, (10, 0, 0)), (126, (-8, 0, 0)), (128, (-8, 0, 0)), (131, (8, 0, 0)), (136, (-4, 0, 16))),
    anda=((118, 126), (129, 132), (133, 136)),
    manos={
        -1: ((107, "c", CAE_I), (124, "c", CAE_I), (125, "c", (-0.34, -0.2, 0.36)), (126, "e", _empuja_i),
             (130, "e", _empuja_i), (133, "c", (-0.3, -0.4, 1.0)), (136, "c", ALTA_I)),
        1: ((107, "c", CAE_D), (109, "c", CAE_D), (112, "c", (0.42, -0.3, 1.12)), (116, "c", CAE_D), (124, "c", CAE_D),
            (126, "e", _empuja_d), (130, "e", _empuja_d), (133, "c", (0.3, -0.4, 1.0)), (136, "c", ALTA_D)),
    },
)
GENTE = (("vecina", VECINA, 1), ("recepcionista", RECEPCIONISTA, 1), ("técnica", TECNICA, 107))


def contactos():
    """Avisos de las poses en que una mano no llega a lo que toca."""
    salida = []
    for quien, guion, desde in GENTE:
        for lado in (-1, 1):
            for f in range(desde, FIN + 1):
                a, b = guion.tramo_mano(lado, f)
                estira, falta = guion.brazo(lado, f)[1][2], 0
                if a[1:] == b[1:] and a[1] == "e":
                    falta = hypot(*resta(guion.a_la_escena(guion.mano(lado, f), f), a[2](f)))
                if falta > 0.02 or estira > 1.35:
                    salida.append(f"{quien}, pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


# Lo que viaja ----------------------------------------------------------------------------------------

EN_TABLETA, A_MEDIAS = (-1.7, 0.06, 1.25), (-0.98, -1.15, 1.6)
TIEMBLA, CEDE = temblor((29, 33)), temblor((41, 45))


def _en_manos(f):
    return RECEPCIONISTA.a_la_escena((0, -0.5, 0.93), f)


def _entrega(f, sale, x):
    """De las manos a la boca de la ranura en tres poses, tumbándose, y dentro en otras dos."""
    boca, dentro = (x, 0.17, RANURA), (x, FRENTE + 0.25, RANURA)
    if f > sale + 3:
        return mezcla(boca, dentro, (f - sale - 3) / 2), (-90.0, 0, 0)
    t, p = (f - sale) / 3, _en_manos(sale)
    medio = ((p[0] + x) / 2, 0.16, max(p[2], RANURA) + 0.5)
    return curva(p, medio, boca, t), (-90 * suave(t), 0, mezcla(RECEPCIONISTA.rumbo(sale), 0.0, suave(t)))


def carta(f):
    """(centro, giro en grados) de la carta. Se ve en 23-64 y 71-78."""
    if f <= 30:
        t = suave((f - 23) / 7)
        return curva(EN_TABLETA, (-1.6, -1.35, 2.1), A_MEDIAS, t), (0, 14 * sin(pi * t), 0)
    if f <= 47:
        t, c = TIEMBLA(f), CEDE(f)
        return suma(A_MEDIAS, (0.1 * t, 0, 0.09 * c)), (0, 16 * t + 9 * c, 0)
    if f <= 51:
        t, q = suave((f - 47) / 4), _en_manos(f)
        medio = ((A_MEDIAS[0] + q[0]) / 2, -0.85, 2.15)
        return curva(A_MEDIAS, medio, q, t), (0, -12 * sin(pi * t), RECEPCIONISTA.rumbo(f) * t)
    if f <= 60 or 71 <= f <= 74:
        return _en_manos(f), (0, 0, RECEPCIONISTA.rumbo(f))
    return _entrega(min(f, 65), 60, S2) if f <= 70 else _entrega(min(f, 79), 74, S1)


TAB_MUEVE = temblor((4, 10), (16, 21), (67, 69), (110, 115))


def vuelco(f):
    return VUELCO + 7 * TAB_MUEVE(f)


def en_tableta(x, fuera, z, f):
    a = deg(vuelco(f))
    return TAB[0] + x, TAB[1] - fuera * cos(a) - z * sin(a), TAB[2] - fuera * sin(a) + z * cos(a)


def lamina(f):
    """La página: sale tumbada de la ranura del segundo servidor y vuela por delante hasta la tableta (65-68)."""
    t, g = suave((f - 65) / 3), max(f, 68)
    p = curva((S2, 0.18, RANURA), (0.3, -2.7, 2.5), en_tableta(0, 0.068, 0, g), t)
    return p, (mezcla(-90.0, vuelco(g), min(1, 2.2 * t)), 16 * sin(pi * t), 0)


# El auricular: salta en la horquilla, sale por los aires y acaba tumbado en la mesita.
COLGADO = (MESITA[0] - 0.02, MESITA[1] + 0.1, MESITA_Z + 0.345)
TUMBADO = (MESITA[0] + 0.04, MESITA[1] - 0.27, MESITA_Z + 0.062)


def auricular(f):
    if f <= 4 or f > 34:
        return suma(COLGADO, (0, 0, {2: 0.12, 3: 0.2, 4: 0.03}.get(f, 0))), 12 if f == 3 else 0
    t = min(1, (f - 4) / 5)
    return curva(COLGADO, suma(COLGADO, (0.16, -0.4, 1.0)), TUMBADO, t), 200 * sin(pi * t) * (1 - t)


VUELTA = pista((95, 0.0), (97, -13.0), (100, 190.0), (101, 180.0))


def reloj(f):
    """(altura que sube, giro) del reloj de arena: rueda sobre su canto sin despegarse del mostrador."""
    g = VUELTA(f)
    return RELOJ_H / 2 * (abs(cos(deg(g))) - 1) + RELOJ_R * abs(sin(deg(g))), g


BIOMBO = pista((35, 12.0), (36, 12.0), (38, 6.0), (42, 85.0), (44, 79.0), (45, 82.0))


def bisagras(f):
    """Las cinco bisagras del biombo; la primera, fija, es la de la derecha."""
    a = deg(BIOMBO(f))
    return [(BIOMBO_X - i * HOJA * cos(a), BIOMBO_Y - (i % 2) * HOJA * sin(a)) for i in range(5)]


def caja(f):
    """Asa de la caja de herramientas: en la mano hasta que la deja en el suelo, en 125-126."""
    if f <= 124:
        return suma(TECNICA.a_la_escena(TECNICA.mano(-1, f), f), (0, 0, -0.03))
    return mezcla(caja(124), (1.6, -1.1, S + 0.286), (f - 124) / 2)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        mostrador=(REC_X, -0.54, S + 0.37),
        servidor1=(S1 - 0.14, FRENTE - 0.02, S + 1.5),
        servidor2=(S2, FRENTE - 0.02, S + 1.5),
        casa=(CASA_X, 0.45, CASA_S + 1.58),
        llama=suma(A_MEDIAS, (0, -0.03, 0)),
        reparte=en_tableta(0, 0.08, 0, 70),
        espera=suma(PALETA(106), (-0.08, -0.03, 0.43)),
        revisa=(S1 + 0.17, FRENTE + 0.2, S + 1.78),
        foco=(REC_X, -0.3, 1.5),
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


def talla(ob, valor):
    graba(ob, "scale", lambda f: (max(HIDE, valor(f)),) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def chapa(par, contorno, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.012):
    """Pieza plana de un solo contorno (x, y). El canto redondeado crece hacia fuera."""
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


def hacer_suelo(escena):
    """Explanada clara con juntas, y la alfombra burdeos que lleva al mostrador."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, LOSA, 0.004, n=112)
    for y in (-1.95, -1.35):
        for s in (-1, 1):
            largo = (2.5 ** 2 - y ** 2) ** 0.5 - 0.95
            box(escena, (s * (0.95 + largo / 2), y, S + 0.001), (largo, 0.022, 0.008), LOSA_2, 0.002)
    box(escena, (REC_X, -1.49, S + 0.006), (1.62, 1.66, 0.016), BURDEOS, 0.005)
    for s in (-1, 1):
        box(escena, (REC_X + s * 0.74, -1.49, S + 0.015), (0.035, 1.6, 0.006), brass(), 0.002)


def hacer_casa(escena):
    """La casa en corte: suelo de madera, pared del fondo con su hastial, pared izquierda, tejado oliva y chimenea."""
    suelo = [(-0.75, 0.55), (-0.75, -0.7), (-0.4, -1.28), (0.75, -1.28), (0.75, 0.55)]
    chapa(escena, suelo, 0.07, MADERA, (CASA_X, 0, CASA_S - 0.035), nombre="Suelo de la casa", canto=0.01)
    for y in (-0.95, -0.55, -0.15, 0.25):
        corte = -0.72 if y > -0.7 else -0.55
        box(escena, (CASA_X + (corte + 0.72) / 2, y, CASA_S + 0.0005), (0.72 - corte, 0.016, 0.006), MADERA_2, 0.002)
    cyl(escena, (V[0] + 0.02, V[1] - 0.03, CASA_S + 0.006), 0.36, 0.014, OLIVA, 0.004, n=56)
    ring(escena, (V[0] + 0.02, V[1] - 0.03, CASA_S + 0.013), 0.31, 0.007, CREMA)
    g = group("Casa", escena, (CASA_X, 0, CASA_S - 0.02))
    chapa(g, [(-0.74, 0), (0.74, 0), (0.74, 1.42), (0, 1.975), (-0.74, 1.42)], 0.08, MARFIL, (0, 0.51, 0), FRONT,
          "Pared del fondo")
    box(g, (-0.72, 0.055, 0.71), (0.06, 0.82, 1.42), CREMA, 0.014)
    box(g, (0.72, 0.4, 0.71), (0.06, 0.135, 1.42), CREMA, 0.014)
    box(g, (0, 0.462, 0.07), (1.36, 0.02, 0.1), MADERA_2, 0.006)
    box(g, (0.33, 0.465, 1.27), (0.44, 0.03, 0.3), MADERA_2, 0.01)  # ventana, sobre la tableta
    box(g, (0.33, 0.455, 1.27), (0.37, 0.03, 0.23), lit(NIEBLA, 0.5), 0.006)
    box(g, (0.33, 0.436, 1.27), (0.022, 0.014, 0.23), MADERA_2, 0.004)
    cyl(g, (0, 0.462, 1.6), 0.1, 0.03, brass(), 0.008, FRONT, n=40)
    cyl(g, (0, 0.445, 1.6), 0.072, 0.03, OLIVA_2, 0.006, FRONT, n=40)
    incl, largo = atan2(0.555, 0.74), 1.09
    for s in (-1, 1):
        f = group("Faldón", g, (s * 0.435, 0.27 + 0.002 * s, 2.045 - 0.435 * 0.75), (0, s * incl, 0))
        box(f, Z, (largo, 0.7, 0.07), OLIVA, 0.018)
        for i in range(3):
            box(f, (s * (-0.34 + i * 0.34), -0.004, 0.04), (0.03, 0.68, 0.022), OLIVA_2, 0.007)
        box(f, (0, -0.352, 0), (largo - 0.05, 0.02, 0.045), CREMA, 0.006)
    cyl(g, (0, 0.27, 2.075), 0.055, 0.74, OLIVA_2, 0.014, FRONT, n=24)
    box(g, (-0.42, 0.3, 2.03), (0.2, 0.2, 0.52), MARFIL, 0.014)
    box(g, (-0.42, 0.3, 2.3), (0.26, 0.26, 0.05), OLIVA_2, 0.012)
    cyl(g, (-0.42, 0.3, 2.35), 0.06, 0.07, BARRO, 0.012, n=24)


def hacer_tableta(escena):
    """Mesa de la tableta y la tableta en su soporte: página, aro de espera y botón."""
    x, y = TAB[0], 0.21
    box(escena, (x, y, CASA_S + 0.505), (0.64, 0.4, 0.04), MADERA, 0.012)
    box(escena, (x, y, CASA_S + 0.465), (0.56, 0.33, 0.045), MADERA_2, 0.008)
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(escena, (x + s * 0.25, y + d * 0.14, CASA_S + 0.225), 0.02, 0.45, MADERA_2, 0.005, n=16, top=0.028)
    box(escena, (x, TAB[1] - 0.02, CASA_S + 0.535), (0.34, 0.16, 0.022), brass(), 0.006)
    g = group("Tableta", escena, TAB)
    box(g, Z, (0.66, 0.045, 0.49), CARA, 0.02)
    box(g, (0, -0.019, 0), (0.64, 0.02, 0.47), PORCELANA, 0.008)
    box(g, (0, -0.026, 0), (0.58, 0.016, 0.41), lit(CREMA, 0.35), 0.005)
    pagina = group("Portada", g)
    box(pagina, (0, -0.036, 0.145), (0.52, 0.012, 0.07), CELESTE, 0.004)
    box(pagina, (-0.13, -0.036, 0.03), (0.24, 0.012, 0.1), NIEBLA, 0.004)
    box(pagina, (0.15, -0.036, 0.03), (0.2, 0.012, 0.1), NIEBLA, 0.004)
    visible(pagina, (1, 16))
    cyl(g, (-0.2, -0.034, -0.135), 0.052, 0.028, TURQUESA, 0.008, FRONT, n=36)
    aro = group("Aro de espera", g, (0.03, -0.045, 0.02))
    ring(aro, Z, 0.14, 0.022, lit(amber, 1.2), a0=0.5, a1=2 * pi - 0.5, rot=FRONT)
    ball(aro, (0.14 * cos(0.5), 0, 0.14 * sin(0.5)), 0.036, lit(amber, 1.5), n=18)
    visible(aro, (17, 67), (71, FIN))
    vueltas = ((17, 20), (23, 32), (35, 44), (47, 56), (59, 67), (71, 80), (83, 92), (95, 104), (107, 115), (118, 125),
               (128, 136))
    rueda = pista(*(p for i, (a, b) in enumerate(vueltas) for p in ((a, 720.0 * i), (b, 720.0 * (i + 1)))))
    graba(aro, GIRO, lambda f: (0, deg(rueda(f)), 0))
    graba(g, GIRO, lambda f: (deg(vuelco(f)), 0, 0))


def hacer_telefono(escena):
    """Teléfono antiguo burdeos en su mesita redonda: disco con huecos, horquilla, auricular y cordón."""
    x, y = MESITA
    cyl(escena, (x, y, CASA_S + 0.022), 0.2, 0.04, MADERA_2, 0.014, n=40)
    cyl(escena, (x, y, CASA_S + 0.22), 0.04, 0.4, MADERA_2, 0.01, n=24, top=0.055)
    cyl(escena, (x, y, MESITA_Z - 0.025), 0.43, 0.05, MADERA, 0.016, n=64)
    ring(escena, (x, y, MESITA_Z - 0.025), 0.431, 0.01, brass())
    cyl(escena, (x, y + 0.03, MESITA_Z + 0.004), 0.33, 0.01, CREMA, 0.003, n=56)
    t = group("Teléfono", escena, (x - 0.02, y + 0.08, MESITA_Z + 0.009))
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(t, (s * 0.17, d * 0.1, 0.012), 0.028, 0.026, ink, 0.006, n=16)
    box(t, (0, 0, 0.06), (0.46, 0.32, 0.08), BURDEOS, 0.03)
    frente = group("Frente", t, (0, -0.02, 0.15), (deg(38), 0, 0))
    box(frente, Z, (0.38, 0.26, 0.12), BURDEOS, 0.04)
    cyl(frente, (0, -0.01, 0.063), 0.115, 0.02, brass(), 0.006, n=48)
    cyl(frente, (0, -0.01, 0.076), 0.1, 0.02, CREMA, 0.006, n=48)
    for i in range(6):
        a = deg(20 + i * 50)
        cyl(frente, (0.07 * cos(a), -0.01 + 0.07 * sin(a), 0.084), 0.016, 0.012, BURDEOS_2, 0.003, n=16)
    cyl(frente, (0, -0.01, 0.09), 0.035, 0.016, brass(), 0.005, n=28)
    box(t, (0, 0.05, 0.2), (0.2, 0.14, 0.14), BURDEOS, 0.03)
    for s in (-1, 1):
        box(t, (s * 0.12, 0.02, 0.27), (0.04, 0.13, 0.07), brass(), 0.012)
    campana = temblor((1, 9), (23, 28))
    graba(t, GIRO, lambda f: (0, deg(11 * campana(f)), 0))
    a = group("Auricular", escena)
    box(a, Z, (0.44, 0.07, 0.055), BURDEOS_2, 0.024)
    for s in (-1, 1):
        cyl(a, (s * 0.22, 0, -0.014), 0.07, 0.07, BURDEOS_2, 0.02, n=32)
        cyl(a, (s * 0.22, 0, 0.024), 0.045, 0.014, brass(), 0.004, n=28)
    graba(a, "location", lambda f: auricular(f)[0])
    graba(a, GIRO, lambda f: (0, deg(auricular(f)[1]), 0))

    def hilo(u, f):
        p, q = suma(auricular(f)[0], (-0.27, 0, -0.02)), (x - 0.25, y + 0.08, MESITA_Z + 0.05)
        return curva(p, ((p[0] + q[0]) / 2 - 0.1, (p[1] + q[1]) / 2 - 0.04, MESITA_Z + 0.06), q, u)
    for i in range(7):
        cuenta = group("Cuenta del cordón", escena)
        ball(cuenta, Z, 0.021, BURDEOS_2, n=12)
        graba(cuenta, "location", lambda f, u=i / 6: hilo(u, f))


def hacer_recepcion(escena):
    """La entrada de la sede: zócalo, mostrador turquesa, casilleros, columnas y frontón. Bota entera."""
    g = group("Recepción", escena, (REC_X, 0, S))
    box(g, (0, -0.02, 0.042), (2.38, 1.25, 0.084), GRANITO_2, 0.016)
    box(g, (0, -0.02, 0.088), (1.88, 1.1, 0.016), BURDEOS, 0.005)
    box(g, (0, 0.23, 0.166), (1.76, 0.5, 0.155), BURDEOS_2, 0.014)
    # Mostrador
    box(g, (0, -0.3, 0.37), (1.84, 0.4, 0.556), TURQUESA, 0.03)
    box(g, (0, -0.3, 0.125), (1.87, 0.43, 0.06), TURQUESA_2, 0.012)
    box(g, (0, -0.3, 0.674), (1.92, 0.5, 0.06), MARFIL, 0.018)
    box(g, (0, -0.505, 0.625), (1.8, 0.02, 0.026), brass(), 0.006)
    for x in (-0.61, 0, 0.61):
        box(g, (x, -0.502, 0.385), (0.53, 0.024, 0.37), TURQUESA_2, 0.01)
        box(g, (x, -0.512, 0.385), (0.46, 0.024, 0.3), TURQUESA_3, 0.01)
    cyl(g, (0, -0.53, 0.385), 0.12, 0.03, brass(), 0.01, FRONT, n=48)
    cyl(g, (0, -0.548, 0.385), 0.09, 0.02, TURQUESA, 0.006, FRONT, n=48)
    for s in (-1, 1):
        ball(g, (s * 0.61, -0.525, 0.385), (0.03, 0.02, 0.03), brass(), n=18)
    # Fondo con casilleros
    box(g, (0, 0.56, 1.04), (2.0, 0.05, 1.9), GRANITO_3, 0.012)
    box(g, (0, 0.525, 1.16), (1.6, 0.03, 0.72), TURQUESA_2, 0.01)
    box(g, (0, 0.512, 1.16), (1.53, 0.02, 0.63), CARA, 0.006)
    box(g, (0, 0.5, 1.16), (1.53, 0.03, 0.04), TURQUESA_2, 0.008)
    for i in range(4):
        box(g, (-0.465 + i * 0.31, 0.498, 1.16), (0.04, 0.03, 0.62), TURQUESA_2, 0.008)
    for i in range(10):
        x, z = -0.62 + (i % 5) * 0.31, 1.0 + (i // 5) * 0.32
        if i % 3 != 1:
            box(g, (x, 0.494, z - 0.045), (0.19, 0.014, 0.13), MARFIL, 0.004, (0, deg(4 - 3 * (i % 4)), 0))
    # Columnas, pilastras y entablamento
    for s in (-1, 1):
        box(g, (s * 1.07, 0.5, 1.04), (0.14, 0.13, 1.92), GRANITO, 0.014)
        box(g, (s * 1.07, -0.3, 0.125), (0.24, 0.24, 0.086), GRANITO_3, 0.014)
        cyl(g, (s * 1.07, -0.3, 1.04), 0.096, 1.78, GRANITO, 0.01, n=40, top=0.086)
        for a in (-48, 0, 48):  # estrías
            dx, dy = gira((0, -0.09), a)
            box(g, (s * 1.07 + dx, -0.3 + dy, 1.04), (0.012, 0.014, 1.6), GRANITO_2, 0.003, (0, 0, deg(a)))
        cyl(g, (s * 1.07, -0.3, 1.9), 0.112, 0.045, brass(), 0.012, n=40)
        box(g, (s * 1.07, -0.3, 1.963), (0.25, 0.25, 0.08), GRANITO_3, 0.014)
    box(g, (0, 0.07, 2.12), (2.34, 1.06, 0.24), GRANITO, 0.016)
    for i in range(7):
        box(g, (-0.99 + i * 0.33, -0.466, 2.12), (0.13, 0.024, 0.17), GRANITO_3, 0.007)
    box(g, (0, 0.07, 2.27), (2.44, 1.14, 0.065), GRANITO_3, 0.016)
    chapa(g, [(-1.16, 0), (1.16, 0), (0, 0.66)], 0.94, GRANITO, (0, 0.07, 2.305), FRONT, "Frontón")
    chapa(g, [(-0.86, 0.06), (0.86, 0.06), (0, 0.55)], 0.04, GRANITO_2, (0, -0.405, 2.305), FRONT, "Tímpano", 0.008)
    incl = atan2(0.66, 1.16)
    for s in (-1, 1):
        box(g, (s * 0.6, 0.06 + 0.002 * s, 2.305 + 0.66 - 0.6 * 0.569 + 0.035), (1.42, 1.08, 0.06), GRANITO_3, 0.016,
            (0, s * incl, 0))
    cyl(g, (0, -0.43, 2.55), 0.15, 0.035, brass(), 0.01, FRONT, n=48)
    cyl(g, (0, -0.45, 2.55), 0.112, 0.03, lit(TURQUESA, 0.5), 0.008, FRONT, n=48)
    ball(g, (0, -0.4, 3.02), 0.066, brass(), n=24)
    # Timbre del mostrador, a la derecha
    t = group("Timbre", g, (0.78, -0.34, 0.704))
    cyl(t, (0, 0, 0.014), 0.08, 0.028, CARA, 0.008, n=32)
    ball(t, (0, 0, 0.03), (0.066, 0.066, 0.06), brass(), n=24)
    ball(t, (0, 0, 0.096), 0.016, brass(rims), n=12)
    tintin = temblor((50, 56), (76, 81), (133, 137))
    graba(t, GIRO, lambda f: (0, deg(13 * tintin(f)), 0))
    graba(g, "location", lambda f: (REC_X, 0, S + BOTE(f)))
    graba(g, "scale", lambda f: (1 + CHAFA(f) / 3, 1 + CHAFA(f) / 3, 1 - CHAFA(f)))


def hacer_servidor(escena, x, nombre):
    """Servidor alto de banda celeste, con el origen en el canto de delante."""
    g = group(nombre, escena, (x, FRENTE, S))
    box(g, (0, 0.28, 0.035), (0.54, 0.48, 0.07), CARA, 0.014)
    box(g, (0, 0.275, 0.86), (0.6, 0.55, 1.6), PORCELANA, 0.035)
    box(g, (0, 0.275, 1.5), (0.625, 0.575, 0.18), CELESTE, 0.02)
    box(g, (0, 0.275, 1.675), (0.5, 0.45, 0.05), NIEBLA, 0.014)
    box(g, (0, -0.002, 0.74), (0.52, 0.03, 1.28), CARA, 0.012)
    box(g, (0, -0.026, 1.02), (0.56, 0.03, 0.15), MARFIL, 0.01)
    box(g, (0, -0.04, 1.02), (0.5, 0.02, 0.07), ink, 0.006)
    for z in (0.24, 0.47, 0.7, 1.26):
        box(g, (0, -0.024, z), (0.46, 0.03, 0.18), shade, 0.012)
    for z in (0.5, 0.66, 0.82):
        box(g, (0.301, 0.3, z), (0.012, 0.3, 0.035), CARA, 0.004)
    cyl(g, (0.17, 0.2, 1.71), 0.085, 0.03, brass(), 0.008, n=32)
    return g


def hacer_luces(servidor, tira, piloto):
    """Las tiras de las bandejas y el piloto de la tapa, en un grupo que se puede alternar."""
    g = group("Luces", servidor)
    for z in (0.24, 0.47, 0.7, 1.26):
        box(g, (-0.03, -0.044, z + 0.02), (0.24, 0.018, 0.05), tira, 0.006)
    ball(g, (0.17, 0.2, 1.735), (0.07, 0.07, 0.085), piloto, n=24)
    return g


def hacer_servidores(escena):
    """El segundo bota al contestar; el primero se apaga, se vence, se endereza y vuelve."""
    g = hacer_servidor(escena, S2, "Segundo servidor")
    hacer_luces(g, lit(CELESTE, 1.3), lit(mint, 1.3))
    graba(g, "location", lambda f: (S2, FRENTE, S + BOTE_2(f)))
    g = hacer_servidor(escena, S1, "Primer servidor")
    visible(hacer_luces(g, lit(CELESTE, 1.3), lit(mint, 1.3)), (1, 83), (85, 85), (133, FIN))
    visible(hacer_luces(g, "#3a4656", "#5d6a79"), (84, 84), (86, 132))
    graba(g, "location", lambda f: (S1, FRENTE, S + BOTE_1(f)))
    graba(g, GIRO, lambda f: (deg(VENCE(f)), deg(3.5 * SACUDE(f)), 0))


def hacer_baranda(escena):
    """Barandilla de latón ante los servidores: en ella se apoya el que se vence."""
    y, z = BARANDA
    g = group("Barandilla", escena, (0, y, S))
    cyl(g, (2.025, 0, z - S), 0.024, 1.42, brass(), 0.008, EJE_X, n=24)
    for x in (1.33, 2.02, 2.7):
        cyl(g, (x, 0, (z - S) / 2), 0.02, z - S, brass(), 0.005, n=18)
        cyl(g, (x, 0, 0.014), 0.055, 0.026, brass(rims), 0.008, n=24)


def hacer_biombo(escena):
    """Biombo de cuatro hojas marfil con marco de madera: se pliega hacia la derecha."""
    alto = 1.5
    for i in range(4):
        h = group("Hoja del biombo", escena)
        box(h, (-HOJA / 2, 0, 0.06 + alto / 2), (HOJA - 0.03, 0.026, alto), MADERA_2, 0.008)
        box(h, (-HOJA / 2, 0, 0.06 + alto * 0.63), (HOJA - 0.09, 0.034, alto * 0.64), CREMA, 0.008)
        box(h, (-HOJA / 2, 0, 0.06 + alto * 0.155), (HOJA - 0.09, 0.034, alto * 0.22), GRANITO_3, 0.008)
        graba(h, "location", lambda f, i=i: (*bisagras(f)[i], S))
        graba(h, GIRO, lambda f, s=(-1) ** i: (0, 0, deg(s * BIOMBO(f))))
    for i in range(5):
        p = group("Bisagra", escena)
        cyl(p, (0, 0, 0.8), 0.02, 1.56, brass(), 0.006, n=18)
        ball(p, (0, 0, 1.6), 0.03, brass(), n=16)
        graba(p, "location", lambda f, i=i: (*bisagras(f)[i], S))


def hacer_carta(escena):
    """Carta marfil de canto cian, con solapa y sello."""
    ve = group("Carta a la vista", escena)
    g = group("Carta", ve)
    box(g, Z, (0.47, 0.022, 0.33), lit(CIAN, 0.5), 0.008)
    box(g, Z, (0.445, 0.032, 0.305), MARFIL, 0.008)
    line(g, [(-0.205, -0.018, 0.135), (0, -0.018, -0.03), (0.205, -0.018, 0.135)], 0.008, MADERA_2)
    cyl(g, (0, -0.02, -0.03), 0.04, 0.016, lit(CIAN, 0.5), 0.005, FRONT, n=28)
    graba(g, "location", lambda f: carta(f)[0])
    graba(g, GIRO, lambda f: tuple(deg(v) for v in carta(f)[1]))
    visible(ve, (23, 64), (71, 78))


def hacer_lamina(escena):
    """La página que contesta la sede, con banda celeste y dos bloques, y el disco menta que la da por buena."""
    ve = group("Lámina a la vista", escena)
    g = group("Lámina", ve)
    box(g, Z, (0.6, 0.022, 0.44), MARFIL, 0.008)
    box(g, (0, -0.011, 0.155), (0.54, 0.012, 0.085), CELESTE, 0.004)
    box(g, (-0.14, -0.011, -0.02), (0.25, 0.012, 0.2), NIEBLA, 0.004)
    box(g, (0.145, -0.011, 0.045), (0.23, 0.012, 0.07), GRANITO, 0.004)
    box(g, (0.145, -0.011, -0.07), (0.23, 0.012, 0.1), NIEBLA, 0.004)
    graba(g, "location", lambda f: lamina(f)[0])
    graba(g, GIRO, lambda f: tuple(deg(v) for v in lamina(f)[1]))
    visible(ve, (65, 70))
    d = group("Acierto", escena, (TAB[0] + 0.25, 0.128, TAB[2] + 0.25))
    cyl(d, Z, 0.2, 0.05, lit(mint, 0.8), 0.014, FRONT, n=56)
    ring(d, (0, -0.024, 0), 0.17, 0.009, PORCELANA, rot=FRONT)
    line(d, [(-0.085, -0.032, 0.0), (-0.022, -0.032, -0.068), (0.095, -0.032, 0.074)], 0.02, PORCELANA)
    talla(d, pista((66, HIDE), (68, 1.15), (69, 1.0), (70, 1.0), (71, HIDE)))


def hacer_reloj(escena):
    """Reloj de arena enorme sobre el mostrador. Sin vidrio: cantos claros que dibujan las dos ampollas."""
    ve = group("Reloj a la vista", escena)
    centro = MOSTRADOR + RELOJ_H / 2 + 0.002
    r = group("Reloj de arena", ve, (RELOJ_X, RELOJ_Y, centro))
    for s in (-1, 1):
        cyl(r, (0, 0, s * (RELOJ_H / 2 - 0.03)), RELOJ_R, 0.06, brass(), 0.016, n=48)
        cyl(r, (0, 0, s * (RELOJ_H / 2 - 0.068)), RELOJ_R - 0.03, 0.02, MADERA_2, 0.006, n=48)
        perfil = [(0.165, 0.325), (0.17, 0.25), (0.14, 0.14), (0.06, 0.05), (0.022, 0.0)]
        for a in (20, 200):
            c, d = cos(deg(a)), sin(deg(a))
            line(r, [(q * c, q * d, s * z) for q, z in perfil], 0.008, PORCELANA, soft=True)
        ring(r, (0, 0, s * 0.25), 0.17, 0.007, PORCELANA)
    ring(r, Z, 0.032, 0.014, brass())
    for a in (90, 210, 330):
        cyl(r, (0.19 * cos(deg(a)), 0.19 * sin(deg(a)), 0), 0.014, RELOJ_H - 0.1, brass(), 0.004, n=14)
    color = lit(amber, 0.35)
    posada = group("Arena posada", r, (0, 0, -0.32))
    cyl(posada, (0, 0, 0.1), 0.15, 0.2, color, 0.012, top=0.08)
    colgada = group("Arena colgada", r)
    cyl(colgada, (0, 0, -0.13), 0.145, 0.21, color, 0.008, top=0.02)
    monton = group("Montón nuevo", r, (0, 0, 0.32))
    cyl(monton, (0, 0, -0.085), 0.05, 0.17, color, 0.008, top=0.15)
    hilo = group("Hilo de arena", r)
    cyl(hilo, (0, 0, 0.16), 0.011, 0.32, color, 0.002, n=12)
    visible(posada, (1, 98))
    talla(colgada, pista((98, HIDE), (99, 1.0), (100, 1.0), (104, HIDE)))
    talla(monton, pista((100, HIDE), (104, 1.0)))
    visible(hilo, (101, 103))
    graba(r, "location", lambda f: (RELOJ_X, RELOJ_Y, centro + reloj(f)[0]))
    graba(r, GIRO, lambda f: (0, deg(reloj(f)[1]), 0))
    visible(ve, (71, FIN))


def hacer_paleta(escena):
    """Paleta coral con una barra clara: el recepcionista la saca de debajo del mostrador."""
    ve = group("Paleta a la vista", escena)
    g = group("Paleta", ve)
    cyl(g, (0, 0, 0.06), 0.022, 0.32, MADERA_2, 0.008, n=20)
    cyl(g, (0, 0, 0.43), 0.25, 0.045, lit(coral, 0.7), 0.014, FRONT, n=56)
    ring(g, (0, -0.022, 0.43), 0.212, 0.01, PORCELANA, rot=FRONT)
    box(g, (0, -0.026, 0.43), (0.27, 0.02, 0.07), PORCELANA, 0.008)
    graba(g, "location", PALETA)
    vaiven = pista((98, 8.0), (101, -18.0), (103, -11.0))
    graba(g, GIRO, lambda f: (0, deg(vaiven(f)), deg(-12)))
    visible(ve, (99, 106))


def hacer_cartel(escena):
    """Cartel redondo ámbar con una mano abierta: brota entre la vecina y su tableta."""
    g = group("Cartel", escena, (*CARTEL, CASA_S))
    cyl(g, (0, 0, 0.014), 0.1, 0.028, CARA, 0.008, n=32)
    cyl(g, (0, 0.012, 0.4), 0.022, 0.78, brass(), 0.006, n=20)
    d = group("Disco", g, (0, 0, 1.1))
    cyl(d, Z, 0.375, 0.05, CREMA, 0.014, FRONT, n=72)
    cyl(d, (0, -0.012, 0), 0.33, 0.05, lit(amber, 0.45), 0.012, FRONT, n=72)
    box(d, (0, -0.045, -0.08), (0.2, 0.04, 0.2), CREMA, 0.018)
    dedos = (-0.078, 0.07, 0.19, -7), (-0.026, 0.095, 0.24, -2), (0.026, 0.09, 0.23, 2), (0.078, 0.06, 0.17, 8)
    for i, (x, z, largo, giro) in enumerate(dedos):
        box(d, (x, -0.036 - 0.003 * i, z), (0.044, 0.036, largo), CREMA, 0.017, (0, deg(giro), 0))
    box(d, (-0.135, -0.033, -0.06), (0.046, 0.036, 0.17), CREMA, 0.017, (0, deg(-42), 0))
    talla(g, pista((109, HIDE), (112, 1.07), (114, 0.97), (115, 1.0)))
    ladea = pista((109, 24.0), (112, -6.0), (114, 2.0), (115, 0.0))
    graba(g, GIRO, lambda f: (0, deg(ladea(f)), 0))


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel, puno):
    """Persona articulada que sigue su guion. Devuelve el soporte, el tronco y la cabeza."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, guion.k)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.08, 0.46, CARA, 0.03, top=0.095)
        box(p, (0, -0.04, -0.435), (0.15, 0.25, 0.09), ink, 0.034)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.2), 0.205, 0.5, torso, 0.08, top=0.18)
    cyl(t, (0, 0, 0.455), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.085, manga)
        cyl(b, (0, 0, -0.21), 0.064, 0.42, manga, 0.02, top=0.08)
        cyl(b, (0, 0, -0.41), 0.07, 0.04, puno, 0.01)
        ball(b, (0, 0, -BRAZO), 0.072, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.195, 0.185, 0.205), piel)
    ball(n, (0, 0.052, 0.195), (0.207, 0.172, 0.195), pelo)
    ball(n, (0, -0.188, 0.118), (0.026, 0.024, 0.028), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.072, -0.174, 0.155), (0.02, 0.013, 0.028), ink, n=14)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return ve, t, n


def hacer_chaleco(t, color):
    """Cremallera, bolsillos, cinturón y cuello de la camisa."""
    ring(t, (0, 0, 0.425), 0.1, 0.026, CREMA)
    box(t, (0, -0.2, 0.19), (0.022, 0.026, 0.34), brass(rims), 0.006, (deg(-3), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.1, -0.182, 0.1), (0.1, 0.026, 0.09), color, 0.01, (0, 0, deg(27 * s)))
    cyl(t, (0, 0, -0.015), 0.209, 0.05, ink, 0.012)


def hacer_gente(escena):
    """La vecina, el recepcionista y la persona de Informática."""
    _, t, n = hacer_persona(escena, VECINA, "Vecina", OLIVA, OLIVA, CANAS, "#e8b894", OLIVA_2)
    box(t, (0, -0.188, 0.2), (0.1, 0.03, 0.36), CREMA, 0.012, (deg(-3), 0, 0))
    for z in (0.08, 0.2, 0.32):
        ball(t, (0.075, -0.19, z), 0.014, brass(), n=12)
    ball(n, (0, 0.07, 0.1), (0.222, 0.16, 0.2), CANAS)
    for s in (-1, 1):
        ball(n, (s * 0.175, -0.005, 0.1), (0.055, 0.1, 0.15), CANAS, n=18)
        ring(n, (s * 0.074, -0.196, 0.152), 0.05, 0.007, brass(), rot=FRONT)
    box(n, (0, -0.2, 0.158), (0.05, 0.012, 0.012), brass(), 0.004)
    _, t, n = hacer_persona(escena, RECEPCIONISTA, "Recepcionista", TURQUESA, CREMA, NEGRO, "#8f5b3e", brass(rims))
    hacer_chaleco(t, TURQUESA_2)
    box(t, (0.1, -0.186, 0.29), (0.08, 0.02, 0.035), brass(), 0.006, (0, 0, deg(27)))
    ve, t, n = hacer_persona(escena, TECNICA, "Persona de Informática", OCRE, CREMA, CASTANO, "#e0a67c", brass(rims))
    hacer_chaleco(t, OCRE_2)
    ball(n, (0, 0.17, 0.33), 0.095, CASTANO, n=20)
    ring(n, (0, 0.145, 0.295), 0.06, 0.016, OCRE, rot=(deg(-38), 0, 0))
    visible(ve, (107, FIN))


def hacer_caja(escena):
    """Caja de herramientas azul con asa y cierres de latón. Origen en el asa."""
    ve = group("Caja a la vista", escena)
    g = group("Caja de herramientas", ve)
    box(g, (0, 0, -0.2), (0.42, 0.2, 0.17), AZUL, 0.02)
    box(g, (0, 0, -0.105), (0.43, 0.21, 0.05), AZUL_2, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.11, -0.108, -0.135), (0.05, 0.018, 0.07), brass(), 0.006)
        cyl(g, (s * 0.09, 0, -0.045), 0.012, 0.09, CARA, 0.003, n=14)
    cyl(g, Z, 0.018, 0.2, CARA, 0.006, EJE_X, n=18)
    giro = pista((107, 12.0), (118, 12.0), (121, 0.0), (124, 20.0), (126, 8.0))
    meneo = temblor((109, 114), (118, 125))
    graba(g, "location", caja)
    graba(g, GIRO, lambda f: (0, deg(9 * meneo(f)), deg(giro(f))))
    visible(ve, (107, FIN))


def hacer_humo(escena):
    """Cuatro nubes que salen del servidor vencido y se quedan encima; al enderezarlo, se deshacen."""
    g = group("Humo", escena, en_servidor(0.02, 1.68, -0.2, 93))
    for i, (x, y, z, r) in enumerate(((0.0, 0.0, 0.12, 0.13), (0.13, 0.03, 0.34, 0.18), (-0.06, 0.06, 0.62, 0.21),
                                      (0.12, 0.08, 0.92, 0.16))):
        n = group("Nube de humo", g)
        ball(n, Z, (r, r, r * 0.85), HUMO if i % 2 else HUMO_2, n=28)
        ball(n, (r * 0.7, -0.02, -r * 0.2), r * 0.62, HUMO, n=24)
        ball(n, (-r * 0.72, 0.0, -r * 0.1), r * 0.55, HUMO_2 if i % 2 else HUMO, n=24)
        nace = 89 - i
        sube = pista((nace, 0.0), (92, 1.0), (128, 1.0), (132, 1.3))
        graba(n, "location", lambda f, p=(x, y, z), sube=sube: tuple(v * sube(f) for v in p))
        talla(n, pista((nace, HIDE), (91, 1.1), (92, 1.0), (128, 1.0), (132, HIDE)))
    mece = temblor((95, 104), (108, 115), (119, 125))
    graba(g, GIRO, lambda f: (0, deg(10 * mece(f)), 0))


def hacer_jardin(escena):
    """Cipreses detrás y dos jardineras delante; se cimbrean con cada golpe."""
    aire = temblor((4, 10), (14, 20), (26, 33), (38, 45), (50, 57), (62, 69), (76, 81), (88, 93), (98, 104), (110, 116),
                   (120, 126), (131, 137))
    for i, (x, y, alto) in enumerate(((-1.3, 1.95, 2.5), (-0.42, 2.25, 3.12), (0.62, 2.25, 2.95), (1.5, 1.95, 2.6))):
        g = group("Ciprés", escena, (x, y, S))
        cyl(g, (0, 0, 0.16), 0.055, 0.32, MADERA_2, 0.01, n=18)
        ball(g, (0, 0, 0.2 + (alto - 0.2) / 2), (0.25, 0.25, (alto - 0.2) / 2), CIPRES if i % 2 else CIPRES_2, n=32)
        ball(g, (0.06, -0.06, 0.2 + alto * 0.27), (0.235, 0.22, alto * 0.24), CIPRES_2 if i % 2 else CIPRES, n=28)
        graba(g, GIRO, lambda f, s=(-1) ** i: (0, deg(3.2 * s * aire(f)), 0))
    for x, y in ((2.27, -1.16), (-1.75, -1.76)):
        g = group("Jardinera", escena, (x, y, S))
        box(g, (0, 0, 0.1), (0.62, 0.3, 0.2), GRANITO_3, 0.024)
        box(g, (0, 0, 0.195), (0.54, 0.22, 0.022), MADERA_2, 0.005)
        m = group("Mata", g, (0, 0, 0.2))
        for i in range(3):
            px, h = -0.19 + i * 0.19, 0.1 + 0.035 * (i % 2)
            ball(m, (px, 0.01, h * 0.55), (0.11, 0.1, h * 0.7), CIPRES if i % 2 else CIPRES_2, n=18)
            ball(m, (px, -0.03, h * 1.2), 0.034, CREMA, n=14)
        graba(m, GIRO, lambda f: (0, deg(10 * aire(f)), 0))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    for hacer in (hacer_suelo, hacer_jardin, hacer_casa, hacer_tableta, hacer_telefono, hacer_recepcion, hacer_baranda,
                  hacer_biombo, hacer_servidores, hacer_humo, hacer_gente, hacer_caja, hacer_carta, hacer_lamina,
                  hacer_reloj, hacer_paleta, hacer_cartel):
        hacer(escena)
    return dict(ACCIONES)
