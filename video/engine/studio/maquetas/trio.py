"""El trío: quién decide, quién pasa el encargo y quién lo cumple.

Tres puestos en fila sobre una tarima de nogal claro. A la izquierda, el atril con el libro de normas, de tapas ciruela,
y quien mira las normas (azul marino); delante, un pupitre con su cuaderno, la papeleta y el tampón. En el centro, una
mesa con palanca y la boca de un tubo neumático de latón, y quien pasa el encargo (chaleco verde botella). A la derecha,
el mostrador con su barrera, la archivera (burdeos) y un visitante. El tubo va del centro al mostrador por arriba, con
tres ventanas. No hay letras ni cifras.

- `presenta`: cada uno da un paso al frente y hace su gesto: abrir el libro, levantar la cápsula ámbar (la lanza y la
  recoge), subir y bajar la barrera.
- `decide`: pasa dos hojas, baja el dedo por la página con la regla de latón, estampa un disco menta en la papeleta y
  anota en el cuaderno: sale un renglón y cae una cuenta de latón.
- `ordena`: él recoge la papeleta, la mete en la cápsula, tira de la palanca y la cápsula viaja por el tubo hasta el
  mostrador; junto a ella cae una llave pequeña.
- `cumple`: la archivera lee la cápsula y sube la barrera; un legajo cruza al lado del visitante; ella vigila con
  prismáticos; llega una cápsula coral y baja la barrera de golpe.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  presenta   1 ella da un paso, empuja la tapa y el libro se abre (cae en 9, rebota)               reposo 11-12
            13 él da un paso, alza la cápsula ámbar, la lanza (arriba en 18-19), la recoge (20)
               y la deja en la mesa (22)                                                           reposo 23-24
            25 la archivera da un paso; la barrera sube (28) y baja de golpe (33); él recula       reposo 35-36
  decide    37 ella se vuelve al libro y pasa dos hojas (38-42 y 41-45)                            reposo 45-46
            47 se estira, coge el pomo de la regla y la baja por la página (48-53)                 reposo 54-55
            56 coge el tampón, estampa (61) el disco menta; anota: renglón (63-66) y cuenta (65)   reposo 67-70
  ordena    71 él rodea la mesa, recoge la papeleta del pupitre (73) y vuelve con ella (77)        reposo 77-78
            79 la mete en la cápsula (80), salta la tapa (81-83) y la lleva a la boca (85)         reposo 85-86
            87 toma impulso y tira de la palanca (89-91); la cápsula pasa por las tres ventanas
               (92, 94 y 96), sale en el mostrador (golpe en 98) y cae la llave (100)              reposo 101-104
  cumple   105 la archivera coge la cápsula, la lee (109-110), la aparta y sube la barrera (114)   reposo 115-116
           117 coge un legajo y lo lanza al lado del visitante (cae en 123); prismáticos (124)     reposo 126-127
           128 llega la cápsula coral por las ventanas (128, 130 y 132), cae (134) y ella baja
               la barrera de golpe (135); el visitante recula con las manos en alto                reposo 137-140
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.75, 1.45, -8, 18)
ACCIONES = dict(presenta=[1, 36], decide=[37, 70], ordena=[71, 104], cumple=[105, 140])
# La tapa del libro en vertical, la cápsula en alto, la barrera pasada, una hoja en vertical, la regla pasada, el tampón
# en alto, la tapa de la cápsula en su arco, la palanca pasada, la cápsula en la ventana de arriba y en su bote, la
# cápsula leída, la barrera pasada, el legajo en lo alto, la cápsula coral arriba y su bote.
EXTREMOS = [7, 18, 28, 40, 52, 59, 82, 91, 94, 99, 109, 114, 121, 130, 135]
LATE_ANCHORS = {}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "motor": (-1.0, 0.56, 1.3684),  # la cara de quien mira las normas, en su sitio (4-140)
    "administrador": (0.55, 1.15, 1.3684),  # la cara de quien pasa el encargo, tras la mesa (15-71 y 105-140)
    "pep": (1.9, 0.2, 0.78),  # el frente del mostrador (siempre)
    "libro": (-1.9, 0.6297, 1.1429),  # el lomo del libro, en el centro (siempre; abierto desde la 9)
    "cuaderno": (-1.01, 0.1484, 1.0319),  # el cuaderno, en el pupitre (siempre)
    "tubo": (0.725, 0.78, 3.3),  # la ventana de arriba del tubo (siempre; con cápsula en 94 y 130)
    "barrera": (1.95, 0.46, 1.14),  # el centro del brazo, bajado (1-27, 33-113 y 135-140)
    "presenta": (0.35, 0.8, 1.21),  # la cápsula ámbar, sobre la mesa (1-15 y 22-83)
    "decide": (-0.66, 0.1907, 1.0325),  # la papeleta, en el pupitre (1-73); con el disco menta, 61-73
    "ordena": (0.0, 0.78, 1.26),  # la boca del tubo (siempre); con la cápsula dentro, 85-91
    "cumple": (1.3, 0.78, 1.23),  # donde salen las cápsulas en el mostrador: ámbar 98-107 y coral 134-140
    "foco": (-0.3, 0.4, 1.75),  # entre los tres puestos
}

S = 0.45  # suelo: la tarima
FIN = ACCIONES["cumple"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (12, 24, 36, 46, 55, 70, 78, 86, 104, 116, 127, 140)  # última pose de cada etapa
ESCALA = 0.82  # las personas miden 1,1
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43

NOGAL, NOGAL_2, NOGAL_3 = "#b98a5a", "#9a6f45", "#77532f"
CIRUELA, CIRUELA_2 = "#6d3b5e", "#8a5278"
MARFIL, CREMA = "#f7efdc", "#e9dcc0"
AMBAR, GRIS, HOJA, HOJA_2, BARRO = "#f0a73c", "#6d7f8d", "#3f8f6c", "#63b184", "#c9775a"

# Atril y libro: plano inclinado TL grados con el origen en el pie del lomo. Pupitre: plano inclinado TP grados.
LB, TL = (-1.9, 0.33, 0.8), 40
PU, TP = (-0.8, 0.16, 1.0), 20
MESA, MOSTRADOR = 1.0, 1.02  # altura de las dos tapas
TY = 0.78  # el tubo, la boca y la salida están en este fondo
P0 = (0.35, 0.8, MESA + 0.21)  # la cápsula (su centro) en la mesa
BOCA = (0.0, TY, 1.26)  # en el platillo de la boca
SALE = (1.3, TY, MOSTRADOR + 0.21)  # donde cae en el mostrador
APARTE = (1.62, 0.8, MOSTRADOR + 0.21)
W1, E1, W2, E2, W3 = (0.0, TY, 2.42), (0.0, TY, 3.3), (0.725, TY, 3.3), (1.3, TY, 3.3), (1.3, TY, 2.47)
PIVOTE, LARGO = (0.7, TY, MESA + 0.06), 0.36  # la palanca
EJE = (2.72, 0.46, 1.14)  # el giro de la barrera
PILA, FRENTE = (2.45, 0.78, MOSTRADOR + 0.25), (2.05, 0.31, MOSTRADOR + 0.05)  # el legajo: en su pila y ya cruzado
B0, OJOS = (1.85, 0.8, MOSTRADOR + 0.045), (2.05, 0.93, 1.39)  # los prismáticos
LLAVE = (1.42, 0.62, MOSTRADOR + 0.012)
ESPIGA = (-1.16, 0.3, 1.21)  # donde se asienta la cuenta nueva
MH, M0, MB, MR1, MR2, MP = (-1.0, 0.74), (-1.0, 0.56), (-1.0, 0.62), (-1.0, 0.74), (-1.0, 0.5), (-1.0, 0.54)
AH, A0, AP, AM, AL = (0.55, 1.3), (0.55, 1.15), (-0.5, 0.56), (0.5, 1.15), (0.45, 1.15)
RH, R0, RC = (2.05, 1.32), (2.05, 1.15), (1.5, 1.15)
V0, V1, VB = (1.55, -0.55), (1.55, -0.08), (1.55, -0.7)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def pista(*puntos_):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= puntos_[0][0]:
            return puntos_[0][1]
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return puntos_[-1][1]
    return valor


def plano(origen, grados, p):
    """Un punto de un plano inclinado en x (el atril o el pupitre), en la escena."""
    y, z = gira(p[1:], grados)
    return origen[0] + p[0], origen[1] + y, origen[2] + z


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def temblor(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)]: grados en cada pose, cero fuera."""
    tabla = {}
    for a, b, g in tramos:
        tabla.update(valores_sacude(a, b, g))
    return lambda f: tabla.get(f, 0.0)


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.035 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / ESCALA, dy / ESCALA, (p[2] - self.suelo(f)) / ESCALA

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + p[2] * ESCALA

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            _, tipo, p = punto
            return self.al_cuerpo(p(f), f) if tipo == "e" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.5) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)

    def toca(self, lado, f):
        return self.a_la_escena(self.mano(lado, f), f)


# Piezas que se mueven: cada pista vale para las 140 poses; entre el final de una acción y el principio de otra, salta.
ABRE = pista((1, 180.0), (5, 180.0), (6, 160.0), (9, 0.0), (10, 9.0), (11, 0.0))  # la tapa: 180, cerrada
HOJAS = (pista((37, 180.0), (38, 180.0), (42, 0.0)), pista((37, 180.0), (41, 180.0), (45, 0.0)))
REGLA = pista((1, 0.97), (47, 0.97), *valores_gesto(48, 53, 0.97, 0.38, 0, 0.08), (70, 0.38), (71, 0.97))
PP = plano(PU, TP, (0.14, 0.04, 0.006))  # la papeleta en el pupitre
TR = plano(PU, TP, (0.36, 0.13, 0.0))  # el tampón en su sitio
TAMPON = pista((1, TR), (58, TR), (59, suma(PP, (0, 0.05, 0.2))), (61, plano(PU, TP, (0.19, 0.02, 0.014))),
               (62, plano(PU, TP, (0.19, 0.02, 0.014))), (64, TR))
RENGLON = pista((1, HIDE), (63, HIDE), (66, 1.0))
PALANCA = pista((1, -25.0), (87, -25.0), (88, -33.0), (91, 62.0), (92, 55.0), (104, 55.0), (105, -25.0))
BARRERA = pista((1, 0.0), (26, 0.0), (28, 86.0), (29, 80.0), (30, 80.0), (31, 84.0), (33, 0.0), (34, 5.0), (35, 0.0),
                (98, 0.0), (99, 4.0), (100, 0.0), (101, 2.0), (102, 0.0), (111, 0.0), (114, 86.0), (115, 80.0),
                (132, 80.0), (133, 85.0), (135, 0.0), (136, 6.0), (137, 0.0))
ALTO, CIMA, LEE, ASOMA = (0.38, 0.84, 1.56), (0.38, 0.84, 1.94), (1.34, 0.92, 1.5), (1.3, TY, 1.76)
CAPSULA = pista((1, P0), (15, P0), (17, ALTO), (18, CIMA), (19, CIMA), (20, ALTO), (22, P0), (81, P0),
                (82, suma(P0, (0, 0, 0.05))), (83, P0), (84, (0.17, TY, 1.32)), (85, BOCA), (91, BOCA), (92, W1),
                (93, E1), (94, W2), (95, E2), (96, W3), (97, ASOMA), (98, SALE), (99, suma(SALE, (0, 0, 0.12))),
                (100, SALE), (107, SALE), (109, LEE), (110, LEE), (112, APARTE))
CAPSULA_G = pista((1, (0.0, 0.0)), (15, (0.0, 0.0)), (18, (0.0, -22.0)), (20, (0.0, -14.0)), (22, (0.0, 0.0)),
                  (92, (0.0, 0.0)), (93, (0.0, 45.0)), (94, (0.0, 90.0)), (95, (0.0, 45.0)), (96, (0.0, 0.0)),
                  (107, (0.0, 0.0)), (109, (-40.0, 0.0)), (110, (-34.0, 0.0)), (112, (0.0, 0.0)))
PUESTA, QUITADA = (0.0, 0.0, 0.18), (0.23, 0.0, -0.18)  # la tapa de la cápsula, medida en ella
TAPA_C = pista((1, PUESTA), (70, PUESTA), (71, QUITADA), *valores_lanza(81, 83, QUITADA, PUESTA, 0.2))
CORAL = pista((105, (0.0, TY, 1.96)), (127, (0.0, TY, 1.96)), (128, W1), (129, E1), (130, W2), (131, E2), (132, W3),
              (133, ASOMA), (134, SALE), (135, suma(SALE, (0, 0, 0.1))), (136, SALE))
CORAL_G = pista((105, 0.0), (128, 0.0), (129, 45.0), (130, 90.0), (131, 45.0), (132, 0.0))
EN_MANO = (2.25, 0.92, 1.38)
LEGAJO = pista((1, PILA), (117, PILA), (119, EN_MANO), *valores_lanza(119, 123, EN_MANO, FRENTE, 0.22)[1:],
               (124, suma(FRENTE, (0, 0, 0.05))), (125, FRENTE))
LEGAJO_G = pista((1, 0.0), (119, 0.0), (123, 24.0))
PRISMA = pista((1, B0), (122, B0), (124, OJOS), (130, OJOS), (132, B0))
PRISMA_G = pista((1, 0.0), (122, 0.0), (124, 14.0), (130, 14.0), (132, 0.0))
LLAVE_P = pista((98, (1.34, TY, 1.7)), (99, (1.36, 0.7, 1.45)), (100, LLAVE), (101, suma(LLAVE, (0, 0, 0.06))),
                (102, LLAVE))


def _borde(f):
    """El canto de la tapa del libro mientras ella la empuja."""
    a = deg(max(ABRE(f), 160.0))
    return plano(LB, TL, (-0.62 * cos(a) - 0.03 * sin(a), 0.47, 0.07 + 0.62 * sin(a) - 0.03 * cos(a)))


def _pomo(f):
    return plano(LB, TL, (0.6, REGLA(f), 0.23))


def _escribe(f):
    return plano(PU, TP, (-0.34 + 0.12 * min(1, max(0, (f - 63) / 3)), -0.04, 0.05))


def _tapa(f):
    return suma(suma(CAPSULA(f), TAPA_C(f)), (0.03, 0.06, 0.03))


def _palanca(f):
    a = deg(PALANCA(f))
    return PIVOTE[0] + 0.34 * sin(a), PIVOTE[1] + 0.04, PIVOTE[2] + 0.34 * cos(a)


def junto(cosa, d):
    """Punto de agarre: lo que da `cosa` (una pista o un punto fijo), desplazado."""
    return lambda f: suma(cosa(f) if callable(cosa) else cosa, d)


_tampon, _coge = junto(TAMPON, (0, -0.068, 0.188)), junto(CAPSULA, (0.02, 0.1, -0.05))
_papel0, _sobre, _dentro = junto(PP, (0, 0, 0.02)), junto(P0, (0, 0.02, 0.34)), junto(P0, (0, 0.02, 0.2))
_legajo, _bino = junto(LEGAJO, (-0.1, 0.08, 0.0)), junto(PRISMA, (-0.03, 0.06, -0.05))
_toma = junto(FRENTE, (-0.15, -0.09, 0.07))
C = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
PA, PB = (-0.1, -0.42, 0.8), (-0.02, -0.5, 1.15)  # la mano en el canto de la hoja y en lo alto al pasarla
LLEVA, SUELTA = (-0.28, -0.3, 0.8), (-0.14, -0.3, 1.32)  # él: con la papeleta y al soltar la cápsula
ARRIBA, ABAJO = (0.42, -0.2, 1.2), (0.36, -0.34, 0.62)

# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
MOTOR = Guion(
    cuerpo=((1, MH), (4, M0), (37, M0), (39, MB), (46, MB), (48, MR1), (53, MR2), (55, MR2), (57, MP), (70, MP),
            (71, M0)),
    rumbo=((1, -8), (3, -8), (5, -90), (9, -90), (11, -30), (37, -30), (39, -90), (55, -90), (57, 0), (62, 0),
           (65, -12), (70, -12), (71, -30)),
    sube=((1, 0.0), (46, 0.0), (48, 0.05), (53, -0.03), (54, 0.0), (60, 0.0), (61, -0.04), (62, 0.0)),
    cabeza=((1, (0, 0, 0)), (4, (10, 0, 0)), (6, (-8, 0, 0)), (9, (-12, 0, 0)), (11, (0, 0, 10)), (13, (0, 0, 10)),
            (16, (-6, 0, 55)), (22, (-6, 0, 55)), (24, (0, 0, 30)), (26, (0, 0, 62)), (29, (-10, 0, 66)),
            (33, (-4, 0, 66)), (36, (0, 0, 60)), (37, (0, 0, 0)), (39, (8, 0, 0)), (42, (-6, 0, 0)), (45, (6, 0, 0)),
            (46, (6, 0, 0)), (48, (-14, 0, 0)), (53, (16, 0, 0)), (55, (10, 0, 0)), (57, (14, 0, 20)),
            (59, (4, 0, 24)), (61, (20, 0, 24)), (63, (14, 0, -20)), (66, (16, 0, -14)), (68, (-4, 0, 0)),
            (70, (-4, 0, 0)), (71, (0, 0, 20)), (74, (4, 0, 48)), (78, (0, 0, 60)), (81, (4, 0, 62)),
            (86, (0, 0, 62)), (89, (-4, 0, 66)), (92, (-22, 0, 60)), (94, (-30, 0, 70)), (98, (-4, 0, 74)),
            (101, (0, 0, 72)), (104, (0, 0, 72)), (105, (0, 0, 70)), (109, (-4, 0, 74)), (114, (-12, 0, 76)),
            (116, (-8, 0, 74)), (120, (-4, 0, 74)), (123, (0, 0, 76)), (127, (0, 0, 74)), (129, (-28, 0, 58)),
            (131, (-30, 0, 70)), (134, (-4, 0, 76)), (136, (4, 0, 74)), (140, (0, 0, 74))),
    anda=((1, 4), (37, 39), (46, 48), (55, 57)),
    manos={
        -1: ((1, "c", C[-1]), (4, "c", C[-1]), (5, "e", _borde), (6, "e", _borde), (8, "c", (-0.45, -0.3, 1.05)),
             (10, "c", (-0.4, -0.28, 0.95)), (11, "c", C[-1]), (37, "c", C[-1]), (38, "c", PA), (40, "c", PB),
             (41, "c", PA), (43, "c", PB), (45, "c", PA), (46, "c", PA), (48, "e", _pomo), (55, "e", _pomo),
             (57, "c", C[-1]), (61, "c", C[-1]), (63, "e", _escribe), (66, "e", _escribe), (68, "c", C[-1])),
        1: ((1, "c", C[1]), (56, "c", C[1]), (58, "e", _tampon), (64, "e", _tampon), (66, "c", C[1])),
    },
)

ADMIN = Guion(
    cuerpo=((1, AH), (13, AH), (15, A0), (71, A0), (72, (-0.2, 1.15)), (73, AP), (74, AP), (75, (-0.3, 1.0)),
            (76, (0.08, 1.2)), (77, AM), (86, AM), (88, AL), (89, (0.4, 1.15)), (91, (0.92, 1.15)),
            (92, (0.86, 1.15)), (104, (0.86, 1.15)), (105, A0)),
    rumbo=((1, 0), (71, 0), (72, -40), (73, -21), (74, -21), (75, 40), (76, 25), (77, 0), (92, 0),
           (94, 25), (104, 25), (105, 0)),
    sube=((1, 0.0), (15, 0.0), (16, -0.04), (18, 0.04), (20, 0.03), (22, 0.0), (78, 0.0), (79, 0.04), (81, 0.0),
          (88, 0.0), (89, 0.02), (91, -0.08), (93, 0.0), (128, 0.0), (130, 0.04), (132, 0.0)),
    cabeza=((1, (0, 0, -30)), (11, (0, 0, -30)), (13, (0, 0, 0)), (15, (12, 0, 0)), (18, (-14, 0, 0)),
            (20, (-10, 0, 0)), (23, (8, 0, 0)), (24, (0, 0, 0)), (26, (0, 0, 40)), (29, (-8, 0, 48)),
            (33, (-2, 0, 48)), (36, (0, 0, 45)), (37, (0, 0, -35)), (42, (2, 0, -48)), (46, (0, 0, -45)),
            (50, (-4, 0, -52)), (55, (0, 0, -50)), (59, (4, 0, -56)), (61, (8, 0, -58)), (64, (0, 0, -50)),
            (68, (0, 0, -30)), (70, (0, 0, -30)), (71, (0, 0, -20)), (74, (14, 0, 0)), (75, (14, 0, 0)),
            (78, (8, 0, 0)), (80, (14, 0, -8)), (84, (12, 0, -14)), (86, (6, 0, -20)), (88, (4, 0, 20)),
            (91, (8, 0, 10)), (93, (-26, 0, -20)), (95, (-30, 0, 30)), (98, (-4, 0, 50)), (100, (0, 0, 48)),
            (104, (0, 0, 48)), (105, (0, 0, 40)), (110, (0, 0, 48)), (114, (-8, 0, 52)), (118, (0, 0, 50)),
            (123, (0, 0, 54)), (127, (0, 0, 50)), (128, (-28, 0, -10)), (130, (-34, 0, 20)), (133, (-10, 0, 50)),
            (136, (0, 0, 54)), (140, (0, 0, 54))),
    anda=((13, 15), (71, 73), (74, 77), (86, 88)),
    manos={
        -1: ((1, "c", C[-1]), (14, "c", C[-1]), (15, "e", _coge), (17, "e", _coge), (18, "c", SUELTA),
             (19, "c", SUELTA), (20, "e", _coge), (22, "e", _coge), (23, "c", C[-1]), (72, "c", C[-1]),
             (73, "e", _papel0), (74, "c", LLEVA), (78, "c", LLEVA), (79, "e", _sobre), (80, "e", _dentro),
             (83, "e", _coge), (86, "e", _coge), (88, "c", C[-1]), (127, "c", C[-1]),
             (130, "c", (-0.5, -0.2, 1.1)), (134, "c", C[-1])),
        1: ((1, "c", C[1]), (15, "c", C[1]), (18, "c", (0.5, -0.25, 1.2)), (20, "c", (0.5, -0.25, 1.15)),
            (22, "c", C[1]), (80, "c", C[1]), (81, "e", _tapa), (82, "e", _tapa), (84, "c", C[1]), (86, "c", C[1]),
            (88, "e", _palanca), (93, "e", _palanca), (96, "c", (0.5, -0.2, 1.15)), (99, "c", (0.45, -0.25, 1.0)),
            (104, "c", (0.45, -0.25, 1.0)), (105, "c", C[1]), (127, "c", C[1]), (130, "c", (0.5, -0.2, 1.1)),
            (134, "c", C[1])),
    },
)

ARCHIVERA = Guion(
    cuerpo=((1, RH), (25, RH), (27, R0), (105, R0), (107, RC), (111, RC), (113, R0)),
    rumbo=((1, 0), (105, 0), (107, -10), (111, -10), (113, 0), (117, 0), (118, 40), (119, 10), (121, 0)),
    sube=((1, 0.0), (97, 0.0), (98, 0.05), (100, 0.0), (133, 0.0), (134, 0.04), (135, -0.03), (137, 0.0)),
    cabeza=((1, (0, 0, -50)), (11, (0, 0, -50)), (13, (0, 0, -40)), (18, (-6, 0, -44)), (24, (0, 0, -40)),
            (26, (0, 0, 10)), (28, (-16, 0, 26)), (30, (-12, 0, 26)), (32, (4, 0, 20)), (34, (8, 0, 10)),
            (36, (0, 0, 0)), (37, (0, 0, -45)), (46, (0, 0, -52)), (55, (0, 0, -48)), (61, (4, 0, -56)),
            (66, (0, 0, -52)), (70, (0, 0, -52)), (71, (0, 0, -45)), (78, (0, 0, -50)), (86, (0, 0, -52)),
            (91, (-4, 0, -56)), (94, (-28, 0, -40)), (96, (-24, 0, -28)), (98, (14, 0, -36)), (100, (10, 0, -34)),
            (104, (10, 0, -34)), (105, (10, 0, -30)), (107, (14, 0, -10)), (109, (6, 0, -8)), (110, (14, 0, -8)),
            (112, (8, 0, 10)), (114, (-14, 0, 24)), (116, (-10, 0, 24)), (118, (6, 0, 20)), (120, (4, 0, 0)),
            (123, (8, 0, -12)), (125, (10, 0, -14)), (127, (10, 0, -14)), (130, (-22, 0, -34)),
            (132, (-24, 0, -30)), (134, (10, 0, -20)), (136, (6, 0, -10)), (140, (6, 0, -10))),
    anda=((25, 27), (105, 107), (111, 113)),
    manos={
        1: ((1, "c", C[1]), (26, "c", C[1]), (28, "c", ARRIBA), (31, "c", ARRIBA), (33, "c", ABAJO), (36, "c", ABAJO),
            (37, "c", C[1]), (111, "c", C[1]), (113, "c", ARRIBA), (116, "c", ARRIBA), (118, "e", _legajo),
            (119, "e", _legajo), (121, "c", C[1]), (132, "c", C[1]), (133, "c", ARRIBA), (135, "c", ABAJO)),
        -1: ((1, "c", C[-1]), (105, "c", C[-1]), (107, "e", _coge), (112, "e", _coge), (114, "c", C[-1]),
             (121, "c", C[-1]), (122, "e", _bino), (132, "e", _bino), (134, "c", C[-1])),
    },
)

VISITANTE = Guion(
    cuerpo=((1, V0), (33, V0), (35, VB), (36, VB), (37, V0), (119, V0), (122, V1), (134, V1), (137, VB)),
    rumbo=((1, 172), (119, 172), (122, 160), (134, 160), (137, 178)),
    sube=((1, 0.0), (33, 0.0), (34, 0.05), (35, 0.0), (134, 0.0), (135, 0.07), (137, 0.0)),
    cabeza=((1, (0, 0, 60)), (11, (0, 0, 60)), (13, (0, 0, 40)), (18, (-8, 0, 44)), (24, (0, 0, 40)),
            (26, (0, 0, -10)), (28, (-24, 0, -24)), (30, (-20, 0, -24)), (33, (-4, 0, -12)), (35, (6, 0, -8)),
            (36, (6, 0, -8)), (37, (0, 0, 55)), (46, (0, 0, 62)), (55, (0, 0, 58)), (61, (0, 0, 64)),
            (70, (0, 0, 60)), (71, (0, 0, 50)), (86, (0, 0, 54)), (91, (0, 0, 50)), (94, (-26, 0, 36)),
            (96, (-28, 0, 14)), (98, (4, 0, 12)), (104, (4, 0, 12)), (105, (4, 0, 10)), (109, (-4, 0, 6)),
            (114, (-22, 0, -22)), (116, (-18, 0, -22)), (119, (-6, 0, -14)), (123, (6, 0, -16)),
            (127, (6, 0, -16)), (130, (-14, 0, -8)), (132, (-24, 0, 10)), (134, (-6, 0, 8)), (136, (-10, 0, -10)),
            (140, (-6, 0, -6))),
    anda=((33, 35), (119, 122), (134, 137)),
    manos={
        -1: ((1, "c", C[-1]), (122, "c", C[-1]), (124, "e", _toma), (133, "e", _toma), (136, "c", (-0.5, -0.2, 1.1)),
             (138, "c", (-0.46, -0.22, 1.0))),
        1: ((1, "c", C[1]), (133, "c", C[1]), (136, "c", (0.5, -0.2, 1.1)), (138, "c", (0.46, -0.22, 1.0))),
    },
)
GUIONES = dict(motor=MOTOR, administrador=ADMIN, archivera=ARCHIVERA, visitante=VISITANTE)


def papel(f):
    """La papeleta: en el pupitre, en la mano de él (74-80) y dentro de la cápsula."""
    return PP if f < 74 else ADMIN.toca(-1, f) if f <= 80 else CAPSULA(f)


PAPEL_G = pista((1, (float(TP), 0.0, 0.0)), (73, (float(TP), 0.0, 0.0)), (74, (70.0, 0.0, 20.0)),
                (78, (70.0, 0.0, 20.0)), (79, (90.0, 0.0, 90.0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara = S + 1.12 * ESCALA
    escena = dict(
        motor=(*M0, cara), administrador=(*A0, cara), pep=(1.9, 0.2, 0.78), libro=plano(LB, TL, (0, 0.45, 0.07)),
        cuaderno=plano(PU, TP, (-0.21, 0.0, 0.034)), tubo=W2, barrera=(1.95, EJE[1], EJE[2]), presenta=P0,
        decide=plano(PU, TP, (0.14, 0.04, 0.02)), ordena=BOCA, cumple=SALE, foco=(-0.3, 0.4, 1.75),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(0, FIN + 2)}
    for f in range(1, FIN + 1):
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def grados(*v):
    return tuple(deg(x) for x in v)


# Piezas ----------------------------------------------------------------------------------------------


def renglones(par, x, z, ancho, n=4, y0=0.74, paso=0.17):
    for i in range(n):
        box(par, (x, y0 - i * paso, z), (ancho - 0.06 * (i % 2), 0.028, 0.012), GRIS, 0.004)


def hacer_atril(escena):
    """Atril de nogal con el libro de normas, dos hojas sueltas y la regla de latón en sus guías.
    Devuelve la tapa del libro, las hojas y la regla."""
    box(escena, (LB[0], 0.85, S + 0.04), (0.9, 0.6, 0.08), NOGAL_3, 0.025)
    box(escena, (LB[0], 0.85, (S + 1.0) / 2), (0.44, 0.3, 1.0 - S), NOGAL_2, 0.04)
    a = group("Atril", escena, LB, (deg(TL), 0, 0))
    box(a, (0, 0.6, -0.13), (0.44, 0.5, 0.16), NOGAL_2, 0.03)
    box(a, (0, 0.5, -0.028), (1.4, 1.12, 0.06), NOGAL, 0.02)
    box(a, (0, -0.035, 0.03), (1.4, 0.06, 0.1), NOGAL_3, 0.015)
    box(a, (0.31, 0.47, 0.012), (0.62, 0.94, 0.024), CIRUELA, 0.01)  # tapa de atrás y hojas de la derecha
    box(a, (0.29, 0.47, 0.046), (0.56, 0.86, 0.048), MARFIL, 0.008)
    renglones(a, 0.3, 0.07, 0.42)
    cyl(a, (0, 0.47, 0.04), 0.04, 0.94, CIRUELA_2, 0.012, FRONT, n=20)  # lomo
    for y in (0.14, 0.8):
        cyl(a, (0, y, 0.04), 0.046, 0.05, brass(), 0.008, FRONT, n=20)
    t = group("Tapa", a, (0, 0, 0.07))  # gira en el lomo: 0, abierta; 180, cerrada sobre la mitad derecha
    box(t, (-0.31, 0.47, -0.058), (0.62, 0.94, 0.024), CIRUELA, 0.01)
    box(t, (-0.29, 0.47, -0.024), (0.56, 0.86, 0.048), MARFIL, 0.008)
    renglones(t, -0.3, 0.0, 0.4)
    box(t, (-0.31, 0.47, -0.072), (0.34, 0.5, 0.012), brass(), 0.004)  # adorno, a la vista con el libro cerrado
    box(t, (-0.31, 0.47, -0.078), (0.2, 0.34, 0.012), CIRUELA_2, 0.004)
    hojas = []
    for i, (ancho, dz) in enumerate(((0.54, 0.0), (0.52, 0.009))):
        h = group("Hoja", a, (0, 0, 0.085))
        box(h, (-ancho / 2 - 0.01, 0.47, dz), (ancho, 0.84 - 0.02 * i, 0.006), MARFIL, 0.002)
        renglones(h, -0.3, dz, 0.36 - 0.04 * i, 2, 0.66 - 0.03 * i, 0.36)
        hojas.append(h)
    for s in (-1, 1):  # guías de la regla
        cyl(a, (s * 0.665, 0.5, 0.14), 0.012, 1.02, brass(), 0.004, FRONT, n=12)
        for y in (0.02, 1.0):
            cyl(a, (s * 0.665, y, 0.07), 0.016, 0.15, brass(), 0.004, n=12)
    r = group("Regla", a, (0, 0.97, 0.17))
    box(r, Z, (1.39, 0.05, 0.03), brass(), 0.01)
    ball(r, (0.6, 0, 0.045), 0.045, brass(rims))
    for s in (-1, 1):
        box(r, (s * 0.665, 0, -0.02), (0.06, 0.09, 0.07), brass(rims), 0.012)
    return t, hojas, r


def hacer_pupitre(escena):
    """Pupitre con el cuaderno, la espiga de las cuentas y el sitio del tampón. Devuelve el renglón nuevo."""
    box(escena, (PU[0], PU[1] + 0.02, S + 0.03), (0.66, 0.3, 0.06), NOGAL_3, 0.02)
    box(escena, (PU[0], PU[1] + 0.02, (S + 0.96) / 2), (0.56, 0.22, 0.96 - S), NOGAL_2, 0.03)
    p = group("Pupitre", escena, PU, (deg(TP), 0, 0))
    box(p, (0, 0, -0.022), (0.8, 0.36, 0.044), NOGAL, 0.015)
    box(p, (0, -0.19, 0.0), (0.8, 0.03, 0.05), NOGAL_3, 0.01)
    box(p, (-0.21, 0.0, 0.008), (0.36, 0.28, 0.02), CELESTE, 0.008)  # el cuaderno
    box(p, (-0.21, 0.0, 0.022), (0.33, 0.25, 0.02), MARFIL, 0.005)
    for y, w in ((0.07, 0.24), (0.015, 0.2)):
        box(p, (-0.23, y, 0.032), (w, 0.024, 0.012), GRIS, 0.004)
    n = group("Renglón", p, (-0.35, -0.04, 0.032))
    box(n, (0.1, 0, 0), (0.2, 0.028, 0.014), CARA, 0.004)
    ring(p, (0.36, 0.13, 0.004), 0.065, 0.008, brass())
    cyl(escena, (ESPIGA[0], ESPIGA[1], 1.25), 0.012, 0.46, brass(), 0.004, n=12)
    for z in (1.09, 1.17):
        ball(escena, (ESPIGA[0], ESPIGA[1], z), (0.055, 0.055, 0.04), brass(), n=20)
    return n


def hacer_papeles(escena):
    """La papeleta con su disco menta, el tampón y la cuenta de latón que cae en la espiga."""
    g = group("Papeleta", escena, PP, (deg(TP), 0, 0))
    box(g, Z, (0.28, 0.2, 0.012), MARFIL, 0.004)
    for y, w in ((0.055, 0.2), (0.015, 0.16)):
        box(g, (-0.02, y, 0.004), (w, 0.02, 0.012), GRIS, 0.003)
    d = group("Disco menta", g, (0.05, -0.02, 0.006))
    cyl(d, (0, 0, 0.008), 0.07, 0.022, lit(mint, 0.5), 0.006, n=32)
    line(d, [(-0.035, 0.0, 0.024), (-0.008, -0.026, 0.024), (0.036, 0.03, 0.024)], 0.011, PORCELANA)
    graba(g, "location", papel)
    graba(g, "rotation_euler", lambda f: grados(*PAPEL_G(f)))
    graba(g, "scale", lambda f: (1, 1, 1) if f <= 79 else (0.4,) * 3 if f == 80 else (HIDE,) * 3)
    visible(d, (61, FIN))
    t = group("Tampón", escena, TR, (deg(TP), 0, 0))
    cyl(t, (0, 0, 0.015), 0.055, 0.03, lit(mint, 0.4), 0.008, n=28)
    cyl(t, (0, 0, 0.075), 0.04, 0.1, PORCELANA, 0.012, n=24)
    ball(t, (0, 0, 0.17), 0.055, brass())
    graba(t, "location", TAMPON)
    arriba = suma(ESPIGA, (0, 0, 0.5))
    sitios, formas = (dict(v) for v in valores_cae(62, 67, arriba, ESPIGA))
    ve = group("Cuenta a la vista", escena)
    c = group("Cuenta", ve, arriba)
    ball(c, (0, 0, 0.04), (0.055, 0.055, 0.04), brass(), n=20)
    graba(c, "location", lambda f: sitios.get(f, ESPIGA if f > 67 else arriba))
    graba(c, "scale", lambda f: formas.get(f, (1, 1, 1)))
    visible(ve, (62, FIN))


def hacer_mesa(escena):
    """Mesa del centro: platillo de la boca, palanca y taza."""
    box(escena, (0.35, 0.7, MESA - 0.025), (1.1, 0.5, 0.05), NIEBLA, 0.02)
    box(escena, (0.35, 0.7, (S + MESA - 0.04) / 2), (0.98, 0.4, MESA - 0.04 - S), PORCELANA, 0.04)
    box(escena, (0.35, 0.493, 0.78), (0.5, 0.02, 0.16), CELESTE, 0.01)
    cyl(escena, (0.35, 0.475, 0.78), 0.03, 0.03, brass(), 0.008, FRONT, n=16)
    cyl(escena, (BOCA[0], TY, MESA + 0.025), 0.14, 0.05, brass(), 0.015, n=32)
    box(escena, (PIVOTE[0], TY, MESA + 0.03), (0.2, 0.16, 0.06), CARA, 0.015)
    p = group("Palanca", escena, PIVOTE)
    cyl(p, (0, 0, LARGO / 2), 0.022, LARGO, brass(), 0.006, n=16)
    ball(p, (0, 0, LARGO), 0.06, CARA)
    cyl(p, Z, 0.045, 0.18, brass(rims), 0.01, FRONT, n=20)
    t = group("Taza", escena, (0.74, 0.58, MESA))
    cyl(t, (0, 0, 0.008), 0.085, 0.016, MARFIL, 0.005, n=24)
    cyl(t, (0, 0, 0.07), 0.05, 0.11, CELESTE, 0.012, n=24, top=0.06)
    graba(p, "rotation_euler", lambda f: (0, deg(PALANCA(f)), 0))


def ventana(par, centro, tumbada):
    """Tramo de jaula: tres varillas y dos aros, para ver pasar la cápsula."""
    g = group("Ventana", par, centro, (0, pi / 2, 0) if tumbada else Z)
    for i in range(3):
        a = -pi / 2 + i * 2 * pi / 3
        cyl(g, (0.16 * cos(a), 0.16 * sin(a), 0), 0.012, 0.47, brass(), 0.003, n=10)
    for z in (-0.225, 0.225):
        ring(g, (0, 0, z), 0.165, 0.022, brass(rims))


def hacer_tubo(escena):
    """El tubo neumático: campana sobre el platillo, tres ventanas, dos codos y la salida sobre el mostrador."""
    r, laton = 0.17, brass()
    for x, z in ((0.0, 1.67), (1.3, 1.83)):  # campanas de la boca y de la salida
        cyl(escena, (x, TY, z), 0.25, 0.1, laton, 0.015, n=40, top=r)
        ring(escena, (x, TY, z - 0.05), 0.25, 0.022, brass(rims))
    for x, z0, z1 in ((0.0, 1.72, 2.2), (0.0, 2.65, 3.3), (1.3, 2.7, 3.3), (1.3, 1.88, 2.25)):
        cyl(escena, (x, TY, (z0 + z1) / 2), r, z1 - z0, laton, 0.012, n=40)
    for x0, x1 in ((0.0, 0.5), (0.95, 1.3)):
        cyl(escena, ((x0 + x1) / 2, TY, 3.3), r, x1 - x0, laton, 0.012, (0, pi / 2, 0), n=40)
    for p in (E1, E2):
        ball(escena, p, 0.25, laton, n=32)
    for centro in ((0.0, TY, 2.425), W2, (1.3, TY, 2.475)):
        ventana(escena, centro, centro == W2)
    # Varillas que sostienen las campanas: dos en la mesa, por detrás, y dos en el suelo, junto al mostrador.
    for x, y, z0, z1 in ((-0.2, 0.93, MESA, 1.66), (0.2, 0.93, MESA, 1.66), (1.1, 0.66, S, 1.82), (1.1, 0.9, S, 1.82)):
        cyl(escena, (x, y, (z0 + z1) / 2), 0.014, z1 - z0, laton, 0.004, n=12)


def hacer_capsula(par, color):
    """Cápsula con el origen en su centro. Devuelve el grupo y su tapa."""
    g = group("Cápsula", par)
    cyl(g, Z, 0.1, 0.3, color, 0.02, n=32)
    cyl(g, (0, 0, -0.18), 0.105, 0.06, brass(), 0.015, n=32)
    cyl(g, (0, 0, 0.146), 0.08, 0.012, CARA, 0.003, n=24)
    ring(g, Z, 0.1, 0.012, brass(rims))
    t = group("Tapa de la cápsula", g, PUESTA)
    cyl(t, Z, 0.105, 0.06, brass(), 0.015, n=32)
    return g, t


def legajo(par, sitio, giro=0):
    g = group("Legajo", par, sitio, (0, 0, deg(giro)))
    box(g, Z, (0.34, 0.2, 0.1), CREMA, 0.02)
    box(g, (-0.13, 0, 0), (0.07, 0.206, 0.106), "#7a2f3a", 0.02)
    box(g, (0.06, 0, 0), (0.025, 0.208, 0.108), NOGAL_3, 0.01)
    return g


def hacer_mostrador(escena):
    """Mostrador marfil con la barrera, su horquilla y la pila de legajos. Devuelve el brazo y la pila."""
    box(escena, (1.9, 0.56, MOSTRADOR - 0.025), (1.5, 0.72, 0.05), MARFIL, 0.02)
    box(escena, (1.9, 0.56, (S + MOSTRADOR - 0.04) / 2), (1.4, 0.62, MOSTRADOR - 0.04 - S), CREMA, 0.04)
    for x in (1.55, 2.25):
        box(escena, (x, 0.243, 0.74), (0.5, 0.02, 0.34), MARFIL, 0.012)
    box(escena, (1.9, 0.21, MOSTRADOR - 0.06), (1.44, 0.03, 0.03), brass(), 0.01)
    cyl(escena, (EJE[0], 0.58, (S + 1.24) / 2), 0.06, 1.24 - S, CELESTE, 0.02, n=24)
    cyl(escena, (EJE[0], 0.55, EJE[2]), 0.09, 0.25, brass(), 0.012, FRONT, n=24)
    box(escena, (1.27, EJE[1], MOSTRADOR + 0.04), (0.05, 0.12, 0.08), brass(rims), 0.01)
    b = group("Barrera", escena, EJE)
    box(b, (-0.72, 0, 0), (1.5, 0.06, 0.08), PORCELANA, 0.02)
    for x in (-0.3, -0.75, -1.2):
        box(b, (x, 0, 0), (0.14, 0.068, 0.088), AMBAR, 0.02)
    box(b, (0.2, 0, 0), (0.2, 0.1, 0.15), CARA, 0.03)
    pila = group("Pila", escena, (PILA[0], PILA[1], MOSTRADOR))
    for i in range(2):
        legajo(pila, (0, 0, 0.05 + 0.1 * i), 6 - 14 * i)
    graba(b, "rotation_euler", lambda f: (0, deg(BARRERA(f)), 0))
    return pila


def hacer_sueltos(escena):
    """Lo que cruza el mostrador: el legajo, los prismáticos y la llave pequeña."""
    g = legajo(escena, PILA)
    graba(g, "location", LEGAJO)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(LEGAJO_G(f))))
    p = group("Prismáticos", escena, B0)
    for s in (-1, 1):
        cyl(p, (s * 0.05, 0, 0), 0.042, 0.16, brass(), 0.01, FRONT, n=20)
        cyl(p, (s * 0.05, -0.085, 0), 0.048, 0.03, CARA, 0.008, FRONT, n=20)
    box(p, (0, 0.01, 0), (0.06, 0.05, 0.03), brass(rims), 0.008)
    graba(p, "location", PRISMA)
    graba(p, "rotation_euler", lambda f: (deg(PRISMA_G(f)), 0, 0))
    ve = group("Llave a la vista", escena)
    k = group("Llave", ve, LLAVE)
    ring(k, (-0.07, 0, 0), 0.04, 0.014, brass())
    box(k, (0.03, 0, 0), (0.14, 0.024, 0.024), brass(), 0.006)
    box(k, (0.08, -0.025, 0), (0.03, 0.04, 0.02), brass(), 0.004)
    graba(k, "location", LLAVE_P)
    graba(k, "rotation_euler", lambda f: (0, deg(110 * max(0, min(2, 100 - f))), deg(30)))
    visible(ve, (98, FIN))


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su guion: cuello, manos y pies en el suelo."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(guion.rumbo(f))))
    # La cabeza llega una pose antes del final de cada etapa, para que el reposo dure dos.
    graba(n, "rotation_euler", lambda f: grados(*guion.cabeza(f + (f + 1 in REPOSOS))))


def aire_motor(c, n):  # moño negro, cuello claro y solapas
    ball(n, (0, 0.2, 0.3), 0.085, "#1d1a22", n=18)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    line(c, [(-0.1, -0.16, 0.9), (0, -0.215, 0.7), (0.1, -0.16, 0.9)], 0.012, MARFIL)


def aire_admin(c, n):  # chaleco sobre camisa clara: pechera, botones de latón y cinturón
    box(c, (0, -0.2, 0.74), (0.12, 0.04, 0.3), MARFIL, 0.012, (deg(5), 0, 0))
    for z in (0.66, 0.82):
        ball(c, (0, -0.226 + (z - 0.64) * 0.09, z), 0.016, brass(), n=10)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)


def aire_archivera(c, n):  # gafas de latón y cuello claro
    for s in (-1, 1):
        ring(n, (s * 0.075, -0.195, 0.15), 0.045, 0.01, brass(), rot=FRONT)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)


def aire_visitante(c, n):  # bandolera lila
    box(c, (0.21, 0.06, 0.5), (0.1, 0.22, 0.2), "#a99bd0", 0.03)
    line(c, [(0.2, 0.06, 0.6), (0.0, -0.2, 0.8), (-0.17, 0.0, 0.9), (0.0, 0.2, 0.8), (0.2, 0.06, 0.6)], 0.012,
         "#a99bd0")


def hacer_planta(escena, giro):
    """Planta alta al fondo. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (-0.3, 1.85, S), (0, 0, deg(giro)))
    cyl(m, (0, 0, 0.17), 0.16, 0.34, BARRO, 0.03, top=0.21)
    ring(m, (0, 0, 0.33), 0.205, 0.022, BARRO)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (g, incl, alto) in enumerate(((10, 6, 1.5), (100, 16, 1.15), (190, 14, 1.3), (280, 18, 1.05))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    cyl(escena, (0, 0, S - 0.05), 2.95, 0.1, NOGAL, 0.02, n=112)  # la tarima y sus juntas
    for i in range(6):
        y = -2.25 + i * 0.9
        box(escena, (0, y, S), (2 * (2.9 ** 2 - y ** 2) ** 0.5, 0.016, 0.008), NOGAL_3, 0.001)
    tapa, hojas, regla = hacer_atril(escena)
    renglon = hacer_pupitre(escena)
    hacer_papeles(escena)
    hacer_mesa(escena)
    hacer_tubo(escena)
    pila = hacer_mostrador(escena)
    hacer_sueltos(escena)
    mata = hacer_planta(escena, cfg.get("angle", CAMERA[2]) - CAMERA[2])
    ambar, tapa_c = hacer_capsula(escena, AMBAR)
    graba(ambar, "location", CAPSULA)
    graba(ambar, "rotation_euler", lambda f: grados(*CAPSULA_G(f), 0))
    graba(tapa_c, "location", TAPA_C)
    ve = group("Cápsula coral a la vista", escena)
    roja, _ = hacer_capsula(ve, lit(coral, 0.6))
    graba(roja, "location", CORAL)
    graba(roja, "rotation_euler", lambda f: (0, deg(CORAL_G(f)), 0))
    visible(ve, tuple(ACCIONES["cumple"]))
    graba(tapa, "rotation_euler", lambda f: (0, deg(ABRE(f)), 0))
    for h, giro in zip(hojas, HOJAS):
        graba(h, "rotation_euler", lambda f, giro=giro: (0, deg(giro(f)), 0))
        visible(h, tuple(ACCIONES["decide"]))
    graba(regla, "location", lambda f: (0, REGLA(f), 0.17))
    graba(renglon, "scale", lambda f: (RENGLON(f), 1, 1))
    hacer_persona(escena, MOTOR, "Quien mira las normas", "#26345c", "#26345c", "#1d1a22", "#8f573c", aire_motor)
    hacer_persona(escena, ADMIN, "Quien pasa el encargo", "#2f5d4a", MARFIL, "#a5522e", "#e0a67c", aire_admin)
    hacer_persona(escena, ARCHIVERA, "Archivera", "#7a2f3a", "#7a2f3a", "#c9ccd2", "#be7556", aire_archivera)
    hacer_persona(escena, VISITANTE, "Visitante", CREMA, CREMA, "#5a3425", "#c98d6b", aire_visitante)
    # Reacciones con retraso: la planta se mece con cada gesto y la pila de legajos tiembla con cada golpe.
    mece = temblor((7, 11, 5), (19, 23, 3), (31, 35, 4), (41, 45, 3), (50, 54, 3), (61, 66, 5), (73, 77, 3),
                   (81, 85, 3), (91, 95, 5), (98, 102, 4), (111, 115, 3), (122, 126, 4), (134, 138, 5))
    graba(mata, "rotation_euler", lambda f: (deg(0.6 * mece(f)), deg(mece(f)), 0))
    golpes = temblor((31, 35, 3), (98, 102, 4), (122, 126, 2), (134, 138, 4))
    graba(pila, "rotation_euler", lambda f: (0, deg(golpes(f)), 0))
    return dict(ACCIONES)
