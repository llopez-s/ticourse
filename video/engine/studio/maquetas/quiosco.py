"""El quiosco de la aplicación de reservas: dónde se teclea el usuario y la contraseña, y la puerta que abre o no.

Un quiosco enorme de porcelana con techo verde petróleo, emblema de calendario, pantalla inclinada, dos casillas (arriba
el usuario, abajo la contraseña) y un botón gordo de latón. A su derecha, en la pared arena, la puerta de cristal de la
sala, con una mesa y una silla detrás. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  demo      1 el probador teclea y la ficha cian cae en la casilla de arriba (golpea en 4)         reposo 8
            8 cada tecla suelta una cuenta ámbar; caen cinco en cadena (la última golpea en 19)    reposo 21
           22 pulsa (24), salta el visto menta y se abre la puerta; él levanta los brazos          reposo 31-34
  vacia    35 (ficha rosa y cinco huecos) el probador se encara y enseña las palmas vacías         reposo 41-44
           45 se acerca y pulsa (49); salta el visto menta                                         reposo 54-55
           56 una mano rosa saluda desde la pantalla y la puerta se abre; él se echa atrás         reposo 63-66
  para     67 (igual que 35) pulsa (72); la barra coral golpea la casilla vacía (76) y todo tiembla  reposo 82
           83 sale el aspa coral; la puerta da un respingo y sigue cerrada                         reposo 89
           90 el probador asiente dos veces                                                        reposo 95-98
  primera  99 (Ana y, detrás, el probador) ella pulsa (102), visto menta y puerta abierta          reposo 109-110
          111 Ana cruza por delante, entra en la sala (122), se vuelve y saluda                    reposo 126
          123 el probador avanza un paso y ocupa el sitio de Ana                                   reposo 127-130
  segunda 131 (solo el probador) pulsa (135) y se dibuja, trazo a trazo, una silueta coral         reposo 142-143
          144 mira la puerta, que da un respingo y no se abre                                      reposo 151-152
          153 el probador se aparta, se vuelve hacia la cámara y abre los brazos                   reposo 159-162
  lista   163 cae la tablilla gigante (golpea en 167); el quiosco, la planta y el probador botan   reposo 171
          172 tres vistos menta en cadena en sus tres casillas                                     reposo 180
          180 el tampón de latón salta del suelo, baja sobre la hoja (186), deja el sello y vuelve reposo 193-196
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, suave, valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, group, ice, ink, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.45, -16, 13)
ACCIONES = dict(demo=[1, 34], vacia=[35, 66], para=[67, 98], primera=[99, 130], segunda=[131, 162], lista=[163, 196])
# Brazos arriba y puerta que se pasa; las palmas; la mano rosa y la puerta; la barra en lo alto; la puerta de más; Ana a
# medio camino ante el quiosco y al entrar; los brazos abiertos; la tablilla en el aire; el tampón arriba y apretando.
EXTREMOS = [2, 29, 41, 60, 73, 107, 116, 120, 157, 164, 184, 186]
LATE_ANCHORS = {"demo": 29, "vacia": 60, "para": 78, "primera": 122, "segunda": 143, "tablilla": 169, "lista": 189}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "usuario": (-0.21, -0.11, 1.56),  # la ficha en la casilla de arriba (7-98)
    "clave": (-0.21, -0.1, 1.1),  # la tira de la casilla de abajo (1-98)
    "boton": (-0.97, -0.12, 1.36),  # el botón de latón (siempre)
    "pantalla": (-1.05, -0.2017, 1.9186),  # esquina de abajo a la izquierda de la pantalla (siempre)
    "puerta": (0.97, 0.66, 1.36),  # la hoja, junto al tirador, si está cerrada (1-25, 35-56, 67-103 y 131-196)
    "persona": (-1.62, -0.46, 1.716),  # la cara de quien pulsa (23-25, 48-51, 71-74, 99-111 y 127-153)
    "tablilla": (-0.8891, -1.0498, 0.7258),  # la hoja, abajo a la izquierda (169-196)
    "demo": (-0.65, -0.1923, 2.3285),  # borde del disco con el visto (29-34)
    "vacia": (-0.07, -0.1875, 2.3479),  # la mano rosa, en la pantalla (60-66)
    "para": (0.26, -0.24, 1.02),  # extremo de la barra coral (78-98)
    "primera": (1.3, 1.2, 1.716),  # la cara de Ana, ya en la sala (122-130)
    "segunda": (-0.25, -0.1824, 1.9963),  # hombro de la silueta de trazos (143-162)
    "lista": (0.1204, -1.3387, 0.7866),  # el sello, ya sin el tampón encima (189-196)
    "foco": (0.35, -0.05, 1.9),  # entre la pantalla y la puerta (siempre)
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["lista"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

PETROLEO, PETROLEO_2 = "#0f6b6b", "#1c8a86"
ARENA, ARENA_2, ARENA_3 = "#e3cda4", "#cdb083", "#f0e0c0"
ROBLE, ROBLE_2 = "#c99f68", "#a87a47"
MARFIL = "#f7efdc"
CRISTAL, CRISTAL_2 = "#8fc8ee", "#b9e0f7"
CIAN, ROSA, ROSA_2, CASTANO = "#27bfd2", "#e79ab0", "#c9708b", "#5a3425"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# Quiosco: centro en x, el frente en y = 0. Las alturas `H_*` se miden desde el suelo y las `U_*`, desde su centro.
KX, ANCHO, FONDO = -0.45, 1.7, 0.7
H_PANT, VUELCO = 1.76, -14.0
U_CAS, H_USU, H_CLA, W_CAS, A_CAS = 0.24, 1.2, 0.74, 1.08, 0.36
U_BOT, H_BOT, H_TEC, H_BAR = -0.52, 1.0, 0.62, 0.66
PASO = 0.19  # entre cuentas
CLICS = (24, 49, 72, 102, 135)
# La barra (`H_BAR`) se apoya en el labio de la casilla y deja ver los huecos.
# Pared y puerta: gira en `GOZNE` hacia fuera.
MURO, HUECO, ALTO_P = 0.78, (0.85, 1.85), 2.12
GOZNE, ABIERTA = (HUECO[1], MURO - 0.05, S), 112.0
# Tablilla: apoyada en el suelo, un poco echada hacia atrás y mirando a la cámara.
TB, TB_ANCHO, TB_ALTO, ECHADA = (-0.36, -1.2, S), 1.8, 2.2, 10.0
FILAS = (1.56, 1.18, 0.8)
SELLO = (0.5, -0.075, 0.42)
TAMPON = (1.3, -1.4, S)
# Personas.
ESCALA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
T, P, P2 = (-1.48, -0.42), (-1.62, -0.46), (-1.9, -0.5)  # tecleando, pulsando y apartado
MEDIO, ATRAS = (-1.7, -0.48), (-1.96, -0.52)
Q, PL, DENTRO = (-2.6, -0.75), (-1.98, -0.6), (1.3, 1.2)  # detrás en la fila, junto a la tablilla, en la sala


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def coloca(p, donde, vuelco, rumbo):
    """Un punto de una pieza volcada en x y girada en z, en la escena."""
    y, z = gira(p[1:], vuelco)
    return suma((*gira((p[0], y), rumbo), z), donde)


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


def serie(reposo, *partes):
    """Función de la pose: cada parte es ([(pose, valor)], última pose en que dura su valor final)."""
    tabla = {}
    for valores, hasta in partes:
        tabla.update(valores)
        tabla.update({f: valores[-1][1] for f in range(valores[-1][0] + 1, hasta + 1)})
    return lambda f: tabla.get(f, reposo)


def temblores(*partes):
    """Giros en grados que se apagan: [(inicio, fin, (x, y, z))]."""
    return serie(Z, *((valores_sacude(a, b, g), b) for a, b, g in partes))


def salta(inicio, fin, hasta, pasa=0.2):
    """Una pieza que brota: crece, se pasa y se asienta. Parte para `serie`."""
    return [(f, (v,) * 3) for f, v in valores_gesto(inicio, fin, 0.15, 1.0, 0, pasa)], hasta


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_quiosco(u, y, h):
    return KX + u, y, S + h


def en_pantalla(u, y, v):
    return coloca((u, y, v), en_quiosco(0, -0.1, H_PANT), VUELCO, 0)


def en_tablilla(p, angulo=CAMERA[2]):
    return coloca(p, TB, -ECHADA, angulo)


# Botón, puerta y personas ----------------------------------------------------------------------------

PULSADO = serie(0.0, *(([(c - 1, 0.0), (c, 0.075), (c + 1, 0.075), (c + 2, 0.02), (c + 3, 0.0)], c + 3) for c in CLICS))
APERTURAS = ((25, 31, 34), (56, 62, 66), (103, 109, 130))
RESPINGOS = ((84, 89), (145, 151))
PUERTA = serie(0.0, *((valores_gesto(a, b, 0.0, ABIERTA, 0, 0.07), c) for a, b, c in APERTURAS),
               *(([(f, abs(v)) for f, v in valores_sacude(a, b, 3.2)], b) for a, b in RESPINGOS))

TECLAS = {-1: -0.5, 1: -0.64}
GOLPES = (2, 5, 9, 11, 13, 15, 17)  # teclas pulsadas, con una mano y con la otra


def _boton(f):
    return en_quiosco(U_BOT, -0.2 + PULSADO(f), H_BOT)


def _ante_boton(f):
    return en_quiosco(U_BOT - 0.08, -0.4, H_BOT + 0.06)


def _tecla(lado):
    def sitio(f):
        baja = any(f == g and (i % 2 == 0) == (lado > 0) for i, g in enumerate(GOLPES))
        return en_quiosco(TECLAS[lado], -0.2, H_TEC + (0.11 if baja else 0.21))
    return sitio


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo. `camino`: (primera, última, función del avance) de un paseo en curva."""

    def __init__(self, tramos, cuerpo, rumbo, sube, cabeza, anda, manos, camino=None):
        self.tramos, self.anda, self.manos, self.camino = tramos, anda, manos, camino
        self._cuerpo, self._rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def avance(self, f):
        a, b, curva = self.camino or (0, 0, None)
        return curva((f - a) / (b - a)) if a < f < b else None

    def cuerpo(self, f):
        paso = self.avance(f)
        return paso[0] if paso else self._cuerpo(f)

    def rumbo(self, f):
        paso = self.avance(f)
        return paso[1] if paso else self._rumbo(f)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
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
            if a[0] < f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f <= filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            _, tipo, p = punto
            return self.al_cuerpo(p(f), f) if tipo == "e" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(b) if a[1:] == b[1:] or f == b[0] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def entrada(t):
    """(sitio, rumbo) de Ana en la curva que va del quiosco a la sala, por delante y sin tocar la puerta."""
    def sitio(k):
        return cubica(P, (-0.7, -1.75), (1.15, -1.25), DENTRO, k)
    t = mezcla(t, suave(t), 0.5)
    (x0, y0), (x1, y1) = sitio(max(0, t - 0.03)), sitio(min(1, t + 0.03))
    return sitio(t), degrees(atan2(x1 - x0, y0 - y1))


def par(x, y, z):
    """El mismo punto para las dos manos, en espejo."""
    return {s: (s * x, y, z) for s in (-1, 1)}


CAIDA = par(0.31, -0.08, 0.45)  # la mano, junto al cuerpo
PALMA, PALMA_1 = par(0.42, -0.34, 0.84), par(0.44, -0.36, 0.92)  # palmas a la vista; `_1`, pasadas
ARRIBA, ARRIBA_1 = par(0.4, -0.16, 1.24), par(0.42, -0.14, 1.32)
ABRE, ABRE_1 = par(0.58, -0.28, 0.92), par(0.62, -0.26, 1.02)
SUSTO = par(0.3, -0.4, 0.98)


def libre(lado, *filas):
    """Puntos del cuerpo por los que pasa una mano que no toca nada."""
    return tuple((f, "c", donde[lado]) for f, donde in filas)


PROBADOR = Guion(
    tuple(map(tuple, ACCIONES.values())),
    cuerpo=((1, T), (20, T), (23, P), (25, P), (28, P2), (34, P2),
            (35, P2), (44, P2), (48, P), (51, P), (54, MEDIO), (56, MEDIO), (60, ATRAS), (62, P2), (66, P2),
            (67, P2), (68, ATRAS), (71, P), (74, P), (79, ATRAS), (82, P2), (98, P2),
            (99, Q), (123, Q), (127, P), (130, P),
            (131, P), (153, P), (157, ATRAS), (159, P2), (162, P2), (163, PL), (196, PL)),
    rumbo=((1, 114), (20, 114), (23, 100), (25, 100), (28, 14), (34, 14),
           (35, 12), (44, 12), (48, 100), (51, 100), (54, 88), (56, 88), (61, 48), (66, 48),
           (67, 12), (68, 12), (71, 100), (74, 100), (79, 52), (98, 52),
           (99, 88), (111, 88), (116, 60), (120, 88), (123, 88), (127, 100), (130, 100),
           (131, 100), (143, 100), (147, 78), (153, 78), (157, 6), (159, 10), (162, 10), (163, 38), (196, 38)),
    sube=((1, 0.0), (26, 0.0), (27, -0.04), (29, 0.12), (31, 0.0), (76, 0.0), (77, 0.09), (79, 0.0),
          (104, 0.0), (106, 0.1), (108, 0.0), (166, 0.0), (168, 0.14), (170, 0.0), (187, 0.0), (188, -0.04),
          (190, 0.1), (192, 0.0), (196, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (16, 0, 0)), (3, (18, 0, 4)), (5, (2, 0, 22)), (7, (18, 0, 6)), (20, (18, 0, 6)), (21, (18, 0, 6)),
            (23, (4, 0, 10)), (28, (-10, 0, 20)), (31, (-8, 8, 2)), (34, (-8, 8, 2)),
            (35, (0, 0, 0)), (36, (6, 0, 8)), (39, (0, 12, 0)), (41, (0, 10, 0)), (44, (0, 10, 0)), (48, (6, 0, 6)),
            (52, (-6, 0, 20)), (56, (-6, 0, 20)), (60, (-10, -8, 30)), (63, (-4, 8, 8)), (66, (-4, 8, 8)),
            (67, (0, 0, 0)), (68, (-6, 0, 0)), (71, (6, 0, 6)), (75, (6, 0, 14)), (78, (-12, 0, 26)), (81, (6, 0, 30)),
            (83, (6, 0, 30)), (85, (-8, 0, 30)), (88, (-4, 0, 16)), (89, (-4, 0, 16)), (91, (24, 0, -14)),
            (92, (-8, 0, -14)), (94, (22, 0, -14)), (95, (0, 0, -14)), (98, (0, 0, -14)),
            (99, (0, 0, 0)), (101, (0, -10, -12)), (104, (-4, 0, 6)), (108, (0, 0, 6)), (110, (0, 0, 6)),
            (113, (0, 0, -10)), (120, (-4, 0, 12)), (123, (-4, 0, 12)), (127, (4, 0, 6)), (131, (4, 0, 6)),
            (135, (8, 0, 6)), (139, (-8, 0, 16)), (142, (-10, 0, 16)), (143, (-10, 0, 16)), (147, (0, 0, 14)),
            (149, (0, -12, 14)), (151, (0, 0, 14)), (153, (0, 0, 14)), (157, (4, -14, 0)), (159, (0, 12, 0)),
            (162, (0, 12, 0)),
            (163, (0, 0, 0)), (164, (-14, 0, 10)), (167, (8, 0, 14)), (170, (-4, 0, 16)), (171, (-4, 0, 16)),
            (174, (-2, 0, 18)), (177, (8, 0, 18)), (179, (6, 0, 16)), (180, (6, 0, 16)), (184, (-10, 0, 18)),
            (187, (12, 0, 14)), (191, (-6, 8, 6)), (196, (-6, 8, 6))),
    anda=((44, 48), (56, 61), (68, 71), (75, 80), (123, 127), (153, 158)),
    manos={
        -1: ((1, "e", _tecla(-1)), (19, "e", _tecla(-1)),
             *libre(-1, (21, SUSTO), (23, CAIDA), (26, CAIDA), (29, ARRIBA_1), (31, ARRIBA), (34, ARRIBA),
                    (35, CAIDA), (36, CAIDA), (40, PALMA_1), (41, PALMA), (44, PALMA), (47, CAIDA), (56, CAIDA),
                    (60, PALMA_1), (62, PALMA), (66, PALMA), (67, CAIDA), (75, CAIDA), (78, SUSTO), (79, SUSTO),
                    (82, CAIDA), (153, CAIDA), (157, ABRE_1), (159, ABRE), (162, ABRE), (163, CAIDA), (165, CAIDA),
                    (168, SUSTO), (171, CAIDA), (196, CAIDA))),
        1: ((1, "e", _tecla(1)), (20, "e", _tecla(1)), (21, "e", _ante_boton), (22, "e", _ante_boton),
            (23, "e", _boton), (25, "e", _boton),
            *libre(1, (29, ARRIBA_1), (31, ARRIBA), (34, ARRIBA), (35, CAIDA), (36, CAIDA), (40, PALMA_1), (41, PALMA),
                   (44, PALMA)),
            (47, "e", _ante_boton), (48, "e", _boton), (51, "e", _boton),
            *libre(1, (54, CAIDA), (56, CAIDA), (60, PALMA_1), (62, PALMA), (66, PALMA), (67, CAIDA), (68, CAIDA)),
            (70, "e", _ante_boton), (71, "e", _boton), (74, "e", _boton),
            *libre(1, (78, SUSTO), (79, SUSTO), (82, CAIDA), (131, CAIDA)),
            (133, "e", _ante_boton), (134, "e", _boton), (137, "e", _boton),
            *libre(1, (141, CAIDA), (153, CAIDA), (157, ABRE_1), (159, ABRE), (162, ABRE), (163, CAIDA), (165, CAIDA),
                   (168, SUSTO), (171, CAIDA), (187, CAIDA), (190, ARRIBA_1), (192, ARRIBA), (196, ARRIBA))),
    },
)

ANA = Guion(
    ((99, 130),),
    cuerpo=((99, P), (111, P), (122, DENTRO), (130, DENTRO)),
    rumbo=((99, 100), (104, 100), (108, 62), (111, 62), (122, 178), (126, 340), (130, 340)),
    sube=((99, 0.0), (130, 0.0)),
    cabeza=((99, (4, 0, 6)), (102, (6, 0, 6)), (106, (-8, 0, 16)), (108, (-4, 0, 10)), (111, (-4, 0, 10)),
            (122, (0, 0, 0)), (126, (-4, 8, 0)), (130, (-4, 8, 0))),
    anda=((111, 122),),
    manos={
        -1: libre(-1, (99, CAIDA), (130, CAIDA)),
        1: (*libre(1, (99, CAIDA)), (101, "e", _boton), (104, "e", _boton),
            *libre(1, (107, CAIDA), (122, CAIDA), (125, ARRIBA_1), (126, ARRIBA), (130, ARRIBA))),
    },
    camino=(111, 122, entrada),
)


# Lo que cae y lo que brota ----------------------------------------------------------------------------


def en_casilla(inicio, fin, desde, hasta):
    """(sitio, forma) de una pieza que cae por delante de la pantalla y se mete en su casilla al final."""
    sitios, formas = valores_cae(inicio, fin, desde, hasta)
    recorre = desde[2] - hasta[2]
    return [(f, (x, mezcla(desde[1], hasta[1], ((desde[2] - z) / recorre) ** 6), z)) for f, (x, _, z) in sitios], formas


FICHA_Y, FICHA_H = -0.11, H_USU - 0.145  # la ficha se apoya en el labio de la casilla
FICHA = (1, 6)
CUENTAS = [(f, f + 5) for f in cadena(5, 8, 2)]
BARRA = (72, 78)
VISTOS = ((24, 29, 34), (49, 54, 66), (102, 107, 130))
ASPA = (83, 88, 98)
SALUDO = (56, 63)
TRAZOS = cadena(7, 136, 1)
CAE_TB = (163, 169)
MARCAS = cadena(3, 172, 2)
TEMBLOR_Q = temblores((4, 8, (0.8, 0, 0)), (24, 30, (0, 0.9, 0)), (49, 54, (0, 0.9, 0)), (76, 82, (0, 2.6, 0)),
                      (83, 89, (0, 1.4, 0)), (102, 108, (0, 0.9, 0)), (135, 141, (0, 1.2, 0)), (167, 171, (0, 1.8, 0)))
TEMBLOR_P = temblores((4, 8, (2, 3, 0)), (25, 31, (4, 5, 0)), (56, 63, (4, 5, 0)), (76, 82, (4, 7, 0)),
                      (103, 109, (4, 5, 0)), (114, 121, (3, 4, 0)), (145, 151, (3, 4, 0)), (167, 171, (4, 8, 0)),
                      (186, 192, (2, 4, 0)))


def tampon(angulo):
    """(sitio, giro, forma) del tampón: salta del suelo, se vuelca hacia la hoja, aprieta y vuelve."""
    alto, toca = en_tablilla((SELLO[0], -0.7, 1.25), angulo), en_tablilla(SELLO, angulo)
    sitio = pista((163, TAMPON), (181, TAMPON), (184, alto), (186, toca), (187, toca),
                  (189, suma(mezcla(toca, TAMPON, 0.5), (0.1, -0.25, 0.55))), (191, TAMPON))
    volcado = (90 - ECHADA, 0.0, float(angulo))
    giro = pista((163, Z), (181, Z), (184, volcado), (187, volcado), (191, Z))
    forma = pista(*((f, (a, a, h)) for f, a, h in (
        (163, 1.0, 1.0), (179, 1.0, 1.0), (181, 1.08, 0.82), (183, 0.96, 1.08), (185, 1.0, 1.0), (186, 1.05, 0.9),
        (188, 1.0, 1.0), (190, 1.0, 1.0), (191, 1.07, 0.86), (193, 1.0, 1.0))))
    return sitio, giro, forma


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    crudos = dict(
        usuario=en_quiosco(U_CAS, FICHA_Y, H_USU),
        clave=en_quiosco(U_CAS, -0.1, H_CLA),
        boton=en_quiosco(U_BOT, -0.12, H_BOT),
        pantalla=en_pantalla(-0.6, -0.05, -0.22),
        puerta=(HUECO[0] + 0.12, MURO - 0.12, S + 1.0),
        persona=(*P, S + 1.13 * ESCALA),
        tablilla=en_tablilla((-0.55, -0.065, 0.36)),
        demo=en_pantalla(-0.2, -0.14, 0.18),
        vacia=en_pantalla(0.38, -0.14, 0.2),
        para=en_quiosco(U_CAS + 0.47, -0.24, H_BAR),
        primera=(*DENTRO, S + 1.13 * ESCALA),
        segunda=en_pantalla(0.2, -0.05, -0.14),
        lista=en_tablilla(SELLO),
        foco=(0.35, -0.05, 1.9),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in crudos.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------

OCULTO = (HIDE,) * 3


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def graba_giro(ob, grados):
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in grados(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else OCULTO)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_ficha(q, nombre, color):
    """Ficha de usuario, con el origen en la base: placa de color, busto y renglones. Devuelve sus dos grupos."""
    ve = group(nombre, q)
    g = group("Placa", ve, (U_CAS, FICHA_Y, FICHA_H))
    box(g, (0, 0, 0.145), (0.62, 0.06, 0.29), lit(color, 0.35), 0.025)
    box(g, (0, -0.032, 0.145), (0.56, 0.012, 0.235), color, 0.005)
    ball(g, (-0.16, -0.045, 0.2), (0.05, 0.016, 0.052), PORCELANA, n=24)
    ball(g, (-0.16, -0.045, 0.085), (0.095, 0.016, 0.055), PORCELANA, n=24)
    for z, w in ((0.19, 0.24), (0.115, 0.17)):
        box(g, (w / 2, -0.042, z), (w, 0.012, 0.035), PORCELANA, 0.004)
    return ve, g


def hacer_mano(g, piel):
    """Mano abierta, con la muñeca en el origen y los dedos hacia arriba."""
    ball(g, (0, 0, 0.09), (0.085, 0.036, 0.095), piel, n=20)
    for x, largo in ((-0.06, 0.1), (-0.02, 0.125), (0.022, 0.12), (0.062, 0.095)):
        cyl(g, (x * 1.1, 0, 0.16 + largo / 2), 0.02, largo, piel, 0.009, (0, deg(x * 160), 0), n=14)
    cyl(g, (-0.1, 0, 0.1), 0.022, 0.11, piel, 0.01, (0, deg(-52), 0), n=14)


def hacer_respuesta(p, bien):
    """Disco grande con visto o aspa, de frente y con el origen en su centro."""
    g = group("Visto" if bien else "Aspa", p)
    cyl(g, Z, 0.32, 0.07, PORCELANA, 0.02, FRONT, n=56)
    cyl(g, (0, -0.032, 0), 0.275, 0.03, lit(mint if bien else coral, 0.9), 0.01, FRONT, n=52)
    if bien:
        line(g, [(-0.14, -0.06, -0.01), (-0.04, -0.06, -0.11), (0.15, -0.06, 0.11)], 0.034, PORCELANA)
    else:
        for a in (45, -45):
            box(g, (0, -0.06, 0), (0.36, 0.03, 0.075), PORCELANA, 0.012, (0, deg(a), 0))
    return g


def hacer_casilla(q, h):
    """Casilla: canto de latón, hueco oscuro, marco claro y labio celeste donde se apoya lo que cae."""
    g = group("Casilla", q, (U_CAS, 0, h))
    box(g, (0, 0.0, 0), (W_CAS + 0.05, 0.045, A_CAS + 0.05), brass(), 0.014)
    box(g, (0, -0.02, 0), (W_CAS - 0.04, 0.03, A_CAS - 0.04), CARA, 0.008)
    for s in (-1, 1):
        box(g, (s * (W_CAS / 2 - 0.02), -0.06, 0), (0.05, 0.11, A_CAS), PORCELANA, 0.018)
    box(g, (0, -0.06, A_CAS / 2 - 0.018), (W_CAS, 0.11, 0.045), PORCELANA, 0.018)
    box(g, (0, -0.085, -A_CAS / 2 + 0.01), (W_CAS, 0.16, 0.05), CELESTE, 0.02)


def hacer_quiosco(escena):
    """El mueble entero. Devuelve el grupo que tiembla y el de la pantalla inclinada."""
    q = group("Quiosco", escena, (KX, 0, S))
    m, vuelo = FONDO / 2, ANCHO + 0.34
    box(q, (0, m, 0.06), (ANCHO + 0.1, FONDO + 0.06, 0.12), PETROLEO, 0.03)
    box(q, (0, m, 1.26), (ANCHO, FONDO, 2.32), PORCELANA, 0.06)
    for s in (-1, 1):  # cantos y costados
        box(q, (s * (ANCHO / 2 - 0.05), -0.004, 1.2), (0.03, 0.02, 2.0), NIEBLA, 0.006)
        box(q, (s * (ANCHO / 2 + 0.004), m, 1.3), (0.02, 0.44, 1.5), NIEBLA, 0.008)
    for i in range(4):  # rejilla y portezuela
        box(q, (U_CAS, -0.008, 0.2 + i * 0.075), (0.9, 0.02, 0.028), CARA, 0.006)
    box(q, (U_BOT, -0.006, 0.32), (0.42, 0.02, 0.36), NIEBLA, 0.008)
    cyl(q, (U_BOT + 0.15, -0.024, 0.32), 0.026, 0.03, brass(), 0.006, FRONT, n=18)
    # Techo: losa, remate y visera de siete tablas.
    box(q, (0, m - 0.03, 2.47), (vuelo, FONDO + 0.2, 0.13), PETROLEO, 0.04)
    box(q, (0, m, 2.57), (ANCHO - 0.1, FONDO - 0.1, 0.12), PETROLEO_2, 0.04)
    for i in range(7):
        t = group("Tabla", q, (vuelo * ((i + 0.5) / 7 - 0.5), -0.1, 2.46), (deg(38), 0, 0))
        box(t, (0, -0.13, 0), (vuelo / 7 - 0.012, 0.3, 0.045), MARFIL if i % 2 else PETROLEO, 0.016)
    # Emblema: hoja de calendario con cuadrícula de latón.
    e = group("Emblema", q, (0, -0.02, 2.6))
    box(e, (0, 0, 0.23), (0.66, 0.1, 0.5), MARFIL, 0.04)
    box(e, (0, -0.01, 0.42), (0.67, 0.11, 0.13), PETROLEO, 0.03)
    for i in range(5):
        box(e, (-0.26 + i * 0.13, -0.056, 0.185), (0.018, 0.016, 0.31), brass(), 0.004)
    for i in range(4):
        box(e, (0, -0.056, 0.03 + i * 0.1033), (0.538, 0.016, 0.018), brass(), 0.004)
    box(e, (0.065, -0.054, 0.133), (0.1, 0.012, 0.078), CIAN, 0.004)
    for s in (-1, 1):
        ring(e, (s * 0.17, -0.02, 0.49), 0.045, 0.014, brass(rims), rot=(0, pi / 2, 0))
    p = group("Pantalla", q, (0, -0.1, H_PANT), (deg(VUELCO), 0, 0))
    box(p, (0, 0.03, 0), (1.5, 0.12, 0.74), CELESTE, 0.045)
    box(p, (0, -0.032, 0), (1.4, 0.03, 0.64), PANTALLA, 0.012)
    hacer_casilla(q, H_USU)
    hacer_casilla(q, H_CLA)
    r = group("Teclado", q, (U_BOT, 0, H_TEC), (deg(10), 0, 0))
    box(r, (0, -0.14, 0), (0.46, 0.3, 0.06), CELESTE, 0.022)
    for i in range(6):
        box(r, (-0.13 + (i % 3) * 0.13, -0.09 - (i // 3) * 0.105, 0.036), (0.105, 0.08, 0.025), MARFIL, 0.01)
    return q, p


def hacer_boton(q):
    """Botón gordo de latón en su aro, y las rayitas del clic."""
    a = group("Aro del botón", q, (U_BOT, 0, H_BOT))
    cyl(a, (0, -0.02, 0), 0.185, 0.05, PETROLEO, 0.014, FRONT, n=44)
    b = group("Botón", a)
    cyl(b, (0, -0.07, 0), 0.142, 0.13, brass(), 0.034, FRONT, n=44)
    ring(b, (0, -0.136, 0), 0.08, 0.008, brass(rims), rot=FRONT)
    graba(b, "location", lambda f: (0, PULSADO(f), 0))
    c = group("Clic", a, (0, -0.05, 0))
    for g in range(45, 360, 90):
        box(c, (0.25 * cos(deg(g)), 0, 0.25 * sin(deg(g))), (0.085, 0.02, 0.028), lit(ice, 1.2), 0.008, (0, -deg(g), 0))
    visible(c, *((f, f + 1) for f in CLICS))


def anima_pantalla(p):
    """Renglones en reposo, vistos, aspa, mano rosa y silueta de trazos."""
    r = group("Reposo de la pantalla", p, (0, -0.052, 0))
    for v, w, color in ((0.16, 0.9, NIEBLA), (0.02, 0.64, CELESTE), (-0.12, 0.76, CELESTE)):
        box(r, (-0.5 + w / 2, 0, v), (w, 0.012, 0.055), color, 0.004)
    visible(r, (1, 23), (35, 48), (67, 82), (99, 101), (131, 135), (163, 196))
    for bien, veces in ((True, VISTOS), (False, (ASPA,))):
        g = hacer_respuesta(p, bien)
        graba(g, "scale", serie(OCULTO, *(salta(*v) for v in veces)))
        graba_giro(g, serie(Z, *(([(f, (0, 0, x)) for f, x in valores_gesto(a, b, 170.0, 0.0, 0, 0.1)], b)
                                 for a, b, _ in veces)))
        # En `vacia` el disco deja sitio a la mano.
        graba(g, "location", lambda f: (-0.34 if 35 <= f <= 66 else 0.0, -0.12, 0.0))
    a, b = SALUDO
    m = group("Mano que saluda", p, (0.36, -0.1, -0.24))
    cyl(m, (0, 0, 0.02), 0.075, 0.12, ROSA_2, 0.02, n=28)
    cyl(m, (0, 0, 0.085), 0.08, 0.03, MARFIL, 0.01, n=28)
    hacer_mano(group("Mano rosa", m, (0, 0, 0.09), Z, 1.35), ROSA)
    graba(m, "scale", serie(OCULTO, salta(a, a + 4, 66, 0.15)))
    graba_giro(m, serie(Z, ([(a, Z), (57, (0, -30, 0)), (58, (0, -8, 0)), (59, (0, 26, 0)), (60, (0, 4, 0)),
                             (61, (0, -22, 0)), (62, (0, 6, 0)), (b, (0, 12, 0))], 66)))
    # Silueta vacía: cabeza y hombros, a trazos. (x, z, giro)
    trazos = [(0.115 * sin(deg(t)), 0.13 + 0.115 * cos(deg(t)), t) for t in range(0, 360, 60)]
    trazos += [(-0.26 * cos(deg(t)), -0.24 + 0.2 * sin(deg(t)), t - 90) for t in range(0, 181, 30)]
    for i, pose in enumerate(TRAZOS):
        g = group("Trazos", p, (0, -0.06, 0))
        for x, z, giro in trazos[i * 2:i * 2 + 2]:
            box(g, (x, 0, z), (0.085, 0.02, 0.032), lit(coral, 1.3), 0.008, (0, deg(giro), 0))
        visible(g, (pose, 162))


def anima_casillas(q):
    """Las fichas, la tira con sus cuentas o sus huecos y la barra coral."""
    def suelta(ve, g, sitios, formas, fin, desde, hasta):
        graba(g, "location", serie(fin, (sitios, hasta)))
        graba(g, "scale", serie((1, 1, 1), (formas, hasta)))
        visible(ve, (desde + 1, hasta))

    fin = (U_CAS, FICHA_Y, FICHA_H)
    ve, g = hacer_ficha(q, "Ficha cian", CIAN)
    suelta(ve, g, *en_casilla(*FICHA, (U_CAS, -0.4, 2.0), fin), fin, FICHA[0], 34)
    ve, g = hacer_ficha(q, "Ficha rosa", ROSA)
    visible(ve, (35, 98))

    alto = H_CLA + 0.01
    lisa, vacia = (group(n, q, (U_CAS, -0.05, alto)) for n in ("Tira", "Tira vacía"))
    for t in (lisa, vacia):
        box(t, Z, (W_CAS - 0.1, 0.045, 0.25), MARFIL, 0.018)
    for i, (a, b) in enumerate(CUENTAS):
        x = (i - 2) * PASO
        cyl(vacia, (x, -0.024, 0), 0.08, 0.012, ink, 0.003, FRONT, n=32)
        ring(vacia, (x, -0.028, 0), 0.083, 0.009, ARENA_2, rot=FRONT)
        fin = (U_CAS + x, -0.11, alto)
        ve = group("Cuenta a la vista", q)
        c = group("Cuenta", ve, fin)
        ball(c, Z, 0.083, lit(amber, 0.55), n=28)
        suelta(ve, c, *en_casilla(a, b, (U_CAS + x, -0.4, 2.02), fin), fin, a, 34)
    visible(lisa, (1, 34))
    visible(vacia, (35, 98))

    ve = group("Barra a la vista", q)
    b = group("Barra coral", ve)
    box(b, Z, (W_CAS + 0.08, 0.09, 0.17), lit(coral, 0.7), 0.03)
    for i in range(4):
        box(b, (-0.36 + i * 0.24, -0.045, 0), (0.06, 0.012, 0.16), PORCELANA, 0.004, (0, deg(28), 0))
    for s in (-1, 1):
        cyl(b, (s * (W_CAS / 2 + 0.03), -0.01, 0), 0.1, 0.13, brass(), 0.02, FRONT, n=28)
    fin = (U_CAS, -0.2, H_BAR)
    suelta(ve, b, *valores_cae(*BARRA, (U_CAS, -0.42, 2.06), fin), fin, BARRA[0], 98)


def hacer_pared(escena):
    """Pared arena con hueco de puerta, rodapié petróleo, un tablón de avisos sin letras y el piloto de la puerta."""
    x0, x1, y, alto = -2.7, 2.7, MURO + 0.08, 2.66
    for a, b in ((x0, HUECO[0]), (HUECO[1], x1)):
        box(escena, ((a + b) / 2, y, S + alto / 2), (b - a, 0.16, alto), ARENA, 0.02)
        box(escena, ((a + b) / 2, MURO - 0.015, S + 0.08), (b - a, 0.05, 0.16), PETROLEO, 0.015)
        box(escena, ((a + b) / 2, MURO - 0.008, S + 0.95), (b - a, 0.03, 0.04), ARENA_2, 0.01)
    medio, ancho = sum(HUECO) / 2, HUECO[1] - HUECO[0]
    box(escena, (medio, y, S + (alto + ALTO_P) / 2), (ancho + 0.04, 0.16, alto - ALTO_P), ARENA, 0.02)
    box(escena, (0, y, S + alto + 0.03), (x1 - x0 + 0.06, 0.24, 0.08), ARENA_2, 0.025)
    for x in HUECO:  # marco
        box(escena, (x, MURO, S + ALTO_P / 2), (0.08, 0.22, ALTO_P + 0.06), PORCELANA, 0.02)
    box(escena, (medio, MURO, S + ALTO_P + 0.03), (ancho + 0.16, 0.22, 0.09), PORCELANA, 0.02)
    p = group("Piloto de la puerta", escena, (medio, MURO - 0.05, S + ALTO_P + 0.25))
    box(p, Z, (0.46, 0.09, 0.17), PETROLEO, 0.04)
    box(p, (0, -0.042, 0), (0.36, 0.02, 0.085), CARA, 0.008)
    for color, tramos in ((mint, [(a, c) for a, _, c in APERTURAS]), (coral, [(84, 98)])):
        g = group("Encendido", p, (0, -0.055, 0))
        box(g, Z, (0.34, 0.02, 0.075), lit(color, 1.6), 0.008)
        visible(g, *tramos)
    t = group("Tablón de avisos", escena, (-2.05, MURO - 0.02, S + 1.96))
    box(t, Z, (0.86, 0.05, 0.62), ROBLE, 0.02)
    box(t, (0, -0.02, 0), (0.77, 0.03, 0.53), ARENA_3, 0.008)
    for x, z, w, h, color in ((-0.2, 0.04, 0.26, 0.32, MARFIL), (0.17, 0.1, 0.3, 0.2, CELESTE),
                              (0.12, -0.14, 0.2, 0.18, PETROLEO_2)):
        box(t, (x, -0.04, z), (w, 0.012, h), color, 0.004, (0, deg(x * 14), 0))


def hacer_puerta(escena):
    """Hoja de cristal celeste con marco claro, brillos y tirador largo por las dos caras; gira en su gozne."""
    d = group("Puerta", escena, GOZNE)
    ancho = HUECO[1] - HUECO[0] - 0.1
    c = group("Hoja", d, (-ancho / 2 - 0.04, 0, ALTO_P / 2))
    box(c, Z, (ancho - 0.1, 0.03, ALTO_P - 0.16), lit(CRISTAL, 0.18), 0.008)
    for s in (-1, 1):
        box(c, (s * (ancho / 2 - 0.045), 0, 0), (0.09, 0.075, ALTO_P - 0.06), PORCELANA, 0.022)
        box(c, (0, 0, s * (ALTO_P / 2 - 0.085)), (ancho, 0.075, 0.11), PORCELANA, 0.022)
        for x, z, largo in ((-0.1, 0.42, 0.72), (0.06, 0.32, 0.5)):
            box(c, (x, s * 0.018, z), (0.05, 0.008, largo), CRISTAL_2, 0.003, (0, deg(32), 0))
        box(c, (0, s * 0.02, -0.12), (ancho - 0.18, 0.01, 0.06), PETROLEO_2, 0.003)
        cyl(c, (-ancho / 2 + 0.12, s * 0.05, -0.02), 0.028, 0.52, brass(), 0.008, n=20)
        cyl(d, (0, 0, ALTO_P / 2 + s * 0.72), 0.035, 0.2, brass(rims), 0.008, n=20)
    graba_giro(d, lambda f: (0, 0, PUERTA(f)))


def hacer_sala(escena):
    """La sala de reuniones detrás de la puerta: fondo curvo, mesa con taza y silla."""
    for i in range(6):
        a = 34 + i * 11.5
        x, y = 2.84 * cos(deg(a)), 2.84 * sin(deg(a))
        box(escena, (x, y, S + 1.0), (0.6, 0.08, 2.0), ARENA_3, 0.02, (0, 0, deg(a - 90)))
    x, y, h = 1.42, 2.02, S + 0.68
    box(escena, (x, y, h), (0.8, 0.5, 0.06), ROBLE, 0.022)
    for s in (-1, 1):
        box(escena, (x + s * 0.33, y, S + 0.33), (0.05, 0.4, 0.66), ROBLE_2, 0.015)
    cyl(escena, (x + 0.05, y - 0.1, h + 0.095), 0.05, 0.13, PETROLEO_2, 0.014, n=24, top=0.062)
    box(escena, (x - 0.2, y - 0.08, h + 0.045), (0.22, 0.17, 0.03), MARFIL, 0.01, (0, 0, deg(12)))
    s = group("Silla", escena, (1.92, 1.5, S), (0, 0, deg(-52)))
    box(s, (0, 0, 0.42), (0.42, 0.4, 0.07), PETROLEO_2, 0.028)
    box(s, (0, 0.19, 0.78), (0.42, 0.05, 0.34), PETROLEO_2, 0.022)
    for sx in (-1, 1):
        cyl(s, (sx * 0.17, 0.18, 0.4), 0.022, 0.8, ROBLE_2, 0.006, n=12)
        cyl(s, (sx * 0.17, -0.16, 0.2), 0.022, 0.4, ROBLE_2, 0.006, n=12)


def hacer_planta(escena):
    """Planta baja delante de la puerta, a un lado. La mata se mece con cada golpe."""
    m = group("Planta", escena, (2.36, -1.1, S))
    cyl(m, (0, 0, 0.17), 0.16, 0.34, BARRO, 0.03, top=0.215)
    ring(m, (0, 0, 0.32), 0.212, 0.022, BARRO)
    cyl(m, (0, 0, 0.325), 0.19, 0.02, ROBLE_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, alto) in enumerate(((10, 5, 0.86), (80, 19, 0.7), (150, 16, 0.76), (225, 17, 0.6),
                                            (295, 20, 0.66))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.032, 0.1, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    graba_giro(mata, TEMBLOR_P)


# Personas --------------------------------------------------------------------------------------------


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel, extra, palmas, angulo):
    """Persona articulada que sigue su guion; `palmas`: intervalos en que enseña las manos abiertas a la cámara."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, MARFIL, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
        if palmas:
            a = group("Palma a la vista", ve)
            m = group("Palma", a, Z, (0, deg(s * 16), deg(angulo)), 1.25)
            hacer_mano(m, piel)
            graba(m, "location", lambda f, s=s: guion.a_la_escena(guion.mano(s, f), f))
            visible(a, *palmas)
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
    graba_giro(n, guion.cabeza)
    visible(ve, *guion.tramos)


def aire_probador(c, n):
    """Cuello de la camisa, cremallera y bolsillos del chaleco, cinturón."""
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), PORCELANA, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.1, -0.198, 0.58), (0.1, 0.03, 0.1), "#1e9fb0", 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)


def aire_ana(c, n):
    """Melena castaña, cuello vuelto y bajo del jersey."""
    ball(n, (0, 0.12, 0.04), (0.2, 0.12, 0.26), CASTANO, n=22)
    for s in (-1, 1):
        ball(n, (s * 0.175, 0.03, 0.06), (0.055, 0.1, 0.2), CASTANO, n=16)
    ring(c, (0, 0, 0.905), 0.1, 0.032, ROSA_2)
    cyl(c, (0, 0, 0.47), 0.226, 0.06, ROSA_2, 0.016)
    box(c, (0, -0.21, 0.72), (0.2, 0.02, 0.05), MARFIL, 0.008, (deg(5), 0, 0))


# Tablilla y tampón -----------------------------------------------------------------------------------


def anima_tablilla(escena, angulo):
    """La tablilla con sus tres renglones, los tres vistos y el sello."""
    ve = group("Tablilla a la vista", escena)
    g = group("Tablilla", ve, TB, (0, 0, deg(angulo)))
    t = group("Tablero", g, Z, (deg(-ECHADA), 0, 0))
    box(t, (0, 0, TB_ALTO / 2), (TB_ANCHO, 0.09, TB_ALTO), PETROLEO, 0.04)
    box(t, (0, -0.05, TB_ALTO / 2 - 0.05), (TB_ANCHO - 0.18, 0.03, TB_ALTO - 0.26), MARFIL, 0.012)
    box(t, (0, -0.075, TB_ALTO - 0.05), (0.72, 0.1, 0.17), brass(), 0.035)
    cyl(t, (0, -0.09, TB_ALTO + 0.05), 0.11, 0.07, brass(), 0.02, FRONT, n=36)
    for s in (-1, 1):
        cyl(t, (s * 0.27, -0.128, TB_ALTO - 0.05), 0.03, 0.02, brass(rims), 0.005, FRONT, n=18)
    box(g, (0, 0.42, 0.62), (0.16, 0.05, 1.28), PETROLEO_2, 0.018, (deg(16), 0, 0))  # pie de apoyo
    for h, w, a in zip(FILAS, (0.92, 0.72, 0.84), MARCAS):
        box(t, (-0.56, -0.07, h), (0.3, 0.03, 0.3), PETROLEO_2, 0.03)
        box(t, (-0.56, -0.08, h), (0.23, 0.03, 0.23), PORCELANA, 0.02)
        box(t, (-0.26 + w / 2, -0.07, h + 0.05), (w, 0.03, 0.085), ARENA_2, 0.02)
        box(t, (-0.26 + w * 0.3, -0.07, h - 0.08), (w * 0.6, 0.03, 0.05), NIEBLA, 0.014)
        m = group("Marca", t, (-0.54, -0.13, h + 0.02))
        line(m, [(-0.13, 0, 0.0), (-0.03, 0, -0.11), (0.19, 0, 0.17)], 0.042, lit(mint, 0.9))
        graba(m, "scale", serie(OCULTO, salta(a, a + 4, 196, 0.35)))
    k = group("Sello", t, SELLO)
    cyl(k, Z, 0.27, 0.014, lit(mint, 0.5), 0.004, FRONT, n=52)
    ring(k, (0, -0.012, 0), 0.215, 0.014, MARFIL, rot=FRONT)
    line(k, [(-0.11, -0.014, 0.0), (-0.03, -0.014, -0.08), (0.12, -0.014, 0.09)], 0.024, MARFIL)
    visible(k, (186, 196))
    # Cae creciendo, para no asomar por encima del encuadre.
    sitios, formas = valores_cae(*CAE_TB, suma(TB, (0, 0, 1.3)), TB)
    toca = next(f for f, p in sitios if p == TB) - CAE_TB[0]
    crece = [(f, tuple(v * mezcla(0.55, 1.0, min(1, (f - CAE_TB[0]) / toca)) for v in p)) for f, p in formas]
    graba(g, "location", serie(TB, (sitios, 196)))
    graba(g, "scale", serie((1, 1, 1), (crece, 196)))
    tiembla = temblores((186, 192, (1.6, 0, 0)))
    graba_giro(t, lambda f: suma((-ECHADA, 0, 0), tiembla(f)))
    visible(ve, (CAE_TB[0] + 1, 196))


def anima_tampon(escena, angulo):
    """Tampón de latón con mango de madera y goma menta; el origen, en la goma."""
    ve = group("Tampón a la vista", escena)
    g = group("Tampón", ve)
    cyl(g, (0, 0, 0.02), 0.265, 0.04, mint, 0.01, n=52)
    cyl(g, (0, 0, 0.1), 0.3, 0.12, brass(), 0.035, n=56)
    cyl(g, (0, 0, 0.22), 0.13, 0.16, brass(), 0.03, n=40, top=0.08)
    cyl(g, (0, 0, 0.42), 0.075, 0.3, ROBLE_2, 0.02, n=32, top=0.1)
    ring(g, (0, 0, 0.3), 0.082, 0.016, brass(rims))
    ball(g, (0, 0, 0.6), (0.155, 0.155, 0.125), ROBLE_2, n=32)
    sitio, giro, forma = tampon(angulo)
    graba(g, "location", sitio)
    graba_giro(g, giro)
    graba(g, "scale", forma)
    visible(ve, (163, 196))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=mint)
    escena = group("Escena", parent)
    cyl(escena, (0, 0, S - 0.006), 2.86, 0.012, ARENA_2, 0.004, n=112)
    for i in range(6):  # juntas del suelo
        y = -2.4 + i * 0.6
        box(escena, (0, y, S + 0.001), (2 * (2.8 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), ROBLE, 0.001)
    box(escena, (1.35, 0.24, S + 0.012), (0.92, 0.5, 0.024), PETROLEO, 0.01)  # felpudo
    angulo = cfg.get("angle", CAMERA[2])
    hacer_pared(escena)
    hacer_sala(escena)
    hacer_puerta(escena)
    hacer_planta(escena)
    q, pantalla = hacer_quiosco(escena)
    hacer_boton(q)
    anima_pantalla(pantalla)
    anima_casillas(q)
    graba_giro(q, TEMBLOR_Q)
    hacer_persona(escena, PROBADOR, "Probador", CIAN, MARFIL, "#332435", "#be7556", aire_probador,
                  ((38, 44), (60, 66), (156, 162)), angulo)
    hacer_persona(escena, ANA, "Ana", ROSA, ROSA, CASTANO, "#e0a67c", aire_ana, (), angulo)
    anima_tablilla(escena, angulo)
    anima_tampon(escena, angulo)
    return dict(ACCIONES)
