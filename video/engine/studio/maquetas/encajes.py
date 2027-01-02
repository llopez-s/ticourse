"""La marca de cada ruta: una ficha con un pico recortado que solo encaja en el hueco de su misma forma.

Un banco de taller verde botella. A la izquierda, una prensa de cuello abierto con volante de latón, pinzas que sujetan
la ficha y un molde intercambiable. A la derecha, una bandeja vertical enorme: arriba, la fila de recortes que admite
(un cuadrado gris azulado y un pico ocre), abiertos por arriba; debajo, una ventana y el cajón. La ficha es una placa
marfil de pie, con renglones; su forma sobresale por el borde de abajo: pico ocre o media luna lila. El molde de la
prensa y el hueco de la bandeja tienen la forma complementaria, y todo se ve de frente. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  marca      1 la ficha lisa salta del banco al molde de pico, bajo la prensa                    reposo 10-11
            12 la prensa baja de golpe (16) y al subir saca la ficha con el pico ocre             reposo 21-23
            24 la ficha sale a la derecha, cae en el carro (29) y rueda por el carril             reposo 32-34
  acepta    35 la fila de recortes sube, se adelanta y se ilumina; se abre el cajón               reposo 44-46
            47 el pico prueba el cuadrado (52), no entra, y se queda asomado a su hueco           reposo 57-58
            59 encaja (61-64), pasa atrás y cae al cajón (67); sube el disco menta                reposo 69-70
  rebota    71 otra ficha, con media luna lila, sale de la prensa al carro (76)                   reposo 79-81
            82 se levanta hacia la cámara y enseña su borde, enorme                               reposo 90-93
            94 choca con el pico (96) y con el cuadrado (99), rebota al carro; disco coral        reposo 103-104
  corrige  105 la técnica saca el molde de media luna y empuja el de pico hasta su sitio (112)    reposo 115-116
           117 la prensa baja con la ficha lisa (121) y la sube con el pico ocre                  reposo 125-127
           128 la ficha vuela a su hueco, encaja (134) y sale el disco menta                      reposo 136-138

La escena está girada `ESC` grados: la cámara ve las formas casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import sacude
from maquetas.piezas import FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, link, lit, material
from props import mint, rims, ring

CAMERA = (6.9, 1.5, 26, 20)
ACCIONES = dict(marca=[1, 34], acepta=[35, 70], rebota=[71, 104], corrige=[105, 138])
# La ficha al saltar al molde, la maza en lo alto, la ficha sobre el cuadrado y en sus arcos, la fila pasada de alto,
# la ficha enorme al frente, sus dos rebotes, la técnica en el banco y el vuelo final.
EXTREMOS = [5, 14, 27, 41, 51, 55, 60, 87, 95, 98, 101, 110, 119, 132, 133]
LATE_ANCHORS = {"muesca": 32, "acepta": 43, "rebota": 99, "corrige": 134}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "muesca": (0.114, 0.0387, 1.184),  # la forma de la ficha, en el carro (32-47, 79-82 y 102-104)
    "bandeja": (0.6576, 0.5041, 1.75),  # montante izquierdo de la bandeja (siempre)
    "molde": (-1.6156, -0.5059, 1.22),  # frente del molde que está en la prensa (siempre)
    "marca": (-1.2638, -0.3048, 1.324),  # donde la ficha entra en el molde (9-24)
    "acepta": (2.0546, 0.5226, 2.31),  # el hueco en pico (43-104); con la ficha encajada, 61-64
    "rebota": (1.2396, 0.3194, 2.31),  # el hueco cuadrado, donde choca la media luna (99-104)
    "corrige": (2.0546, 0.5226, 2.77),  # la ficha encajada en su hueco (134-138)
    "foco": (0.2426, 0.0605, 1.75),  # entre la prensa y la bandeja
}

S = 0.36  # suelo del taller
FIN = ACCIONES["corrige"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 14  # giro de la escena en el mundo; la cámara queda 12 grados a su derecha
GIRO = CAMERA[2] - ESC

BOTELLA, BOTELLA_2, BOTELLA_3, BOTELLA_4 = "#2f5d4a", "#264c3c", "#1b372c", "#4a836c"
OCRE, OCRE_2, OCRE_LUZ = "#c98f3a", "#a87328", "#f0ad45"
LILA, LILA_2 = "#9a86d6", "#7461b0"
PIZARRA, PIZARRA_2 = "#8b98a8", "#6b7787"
MARFIL, MARFIL_2, RENGLON = "#f1e7d0", "#d9c8a2", "#a8997c"
TINTA, TINTA_2, PIEL = "#2f4f8f", "#223b6e", "#be7556"
SUELO, SUELO_2, MADERA, MADERA_2 = "#d8ccb4", "#bfb196", "#c99b66", "#94683f"
HOJA, HOJA_2, BARRO, GRIS = "#3f8f6c", "#63b184", "#b9603f", "#7b8494"

# La ficha: origen en el centro de su borde de abajo, donde apoya los hombros. La forma cuelga por debajo.
ANCHO, ALTO, GRUESO = 0.9, 0.6, 0.14
PICO, PICO_H = 0.28, 0.32  # media anchura y alto del pico
LUNA = 0.33  # radio de la media luna
HOLGURA = 0.015
CUADRO, CUADRO_H = 0.17, 0.27  # media anchura y fondo del hueco cuadrado

TY = 0.1  # plano en el que viajan la ficha, los moldes y la fila de recortes
BANCO = 0.78
PX, CAMA, MOLDE_H = -1.3, BANCO + 0.08, 0.44  # prensa
MOLDE = CAMA + MOLDE_H
SUBE = 0.37
LADO = -2.26  # apartadero del banco, a la izquierda de la prensa
PEANA = (-1.2, -0.95, S + 0.124)  # donde espera el otro molde
CARRO = (-0.25, 0.12)
BX, FILA, FILA_H = 1.7, 2.43, 0.48  # bandeja: centro, borde de arriba de la fila y su alto
HUECO = 0.42  # los dos recortes, a cada lado del centro
QX, VX = BX - HUECO, BX + HUECO
DETRAS, CAJON = 0.2, 1.27  # la ficha, detrás de la fila y en el cajón
FRENTE = (0.0, -1.0, 1.66)
AIRE = 0.004  # lo que separa dos caras apoyadas


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(q, angulo):
    c, s = cos(deg(angulo)), sin(deg(angulo))
    return q[0] * c - q[1] * s, q[0] * s + q[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def cae(t):
    return t * t


def frena(t):
    return 1 - (1 - t) ** 2


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(m + (n - m) * t for m, n in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(m + n for m, n in zip(a, b))


def curva(ps, t):
    """Punto de la curva de Bézier que definen los puntos `ps`."""
    while len(ps) > 1:
        ps = [mezcla(a, b, t) for a, b in zip(ps, ps[1:])]
    return ps[0]


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)] o [(pose, valor, ritmo)]; entre valores iguales, quieta."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for a, b in zip(claves, claves[1:]):
            if f <= b[0]:
                return mezcla(a[1], b[1], (b[2] if len(b) > 2 else suave)((f - a[0]) / (b[0] - a[0])))
        return claves[-1][1]
    return valor


def golpes(f, tabla):
    """Suma de respingos (pose del golpe, tamaño): entero en el golpe y apagado cuatro poses después."""
    return sum(k * (1.0, 0.35, -0.3, 0.12)[f - a] for a, k in tabla if a <= f < a + 4)


def en(x, z, y=TY):
    return x, y, z


# Cuánto queda la ficha por encima de la fila cuando prueba un hueco que no es el suyo.
PICO_EN_CUADRO = PICO_H * (1 - CUADRO / PICO) + AIRE
LUNA_EN_PICO = (PICO_H + HOLGURA) * (LUNA * hypot(1 / (PICO + HOLGURA), 1 / (PICO_H + HOLGURA)) - 1) + AIRE
LUNA_EN_CUADRO = sqrt(LUNA ** 2 - CUADRO ** 2) + AIRE

# Lo que sube la maza sobre la ficha apoyada en el molde.
MAZA = pista((12, SUBE), (14, SUBE + 0.05), (16, 0.0, cae), (18, 0.0), (21, SUBE), (24, SUBE), (26, SUBE + 0.05),
             (34, SUBE + 0.05), (35, SUBE), (71, SUBE), (73, SUBE + 0.05), (104, SUBE + 0.05), (105, SUBE),
             (117, SUBE), (119, SUBE + 0.05), (121, 0.0, cae), (122, 0.0), (125, SUBE), (128, SUBE),
             (130, SUBE + 0.05))
VOLANTE = pista((12, 0.0), (14, -50.0), (18, 330.0), (22, 270.0), (34, 270.0), (35, 0.0), (71, 0.0), (74, -70.0),
                (76, -60.0), (104, -60.0), (105, 0.0), (117, 0.0), (119, -50.0), (123, 330.0), (126, 270.0))
CARRO_X = pista((29, CARRO[0]), (31, CARRO[1] + 0.03), (32, CARRO[1]), (70, CARRO[1]), (71, CARRO[0]), (76, CARRO[0]),
                (78, CARRO[1] + 0.03), (79, CARRO[1]))
FILA_P = pista((35, (0.15, -0.5)), (37, (0.15, -0.55)), (41, (-0.03, 0.05)), (43, (0.0, 0.0)))
CAJON_Y = pista((38, 0.0), (42, -0.39), (44, -0.35), (70, -0.35), (71, 0.0))


def fila_z(f):
    """Lo que cede la fila de recortes con cada golpe de la ficha."""
    return -golpes(f, ((52, 0.03), (61, 0.05), (96, 0.05), (99, 0.05), (134, 0.05)))


EN_MOLDE, EN_FILA = MOLDE + AIRE, FILA + AIRE
ALTA = EN_MOLDE + SUBE


def vuelos(*tramos):
    """Función de la pose hecha con tramos (inicio, fin, puntos de la curva, ritmo); entre ellos se queda quieta."""
    def valor(f):
        queda = tramos[0][2][0]
        for a, b, ps, ritmo in tramos:
            if f < a:
                break
            if f <= b:
                return curva(list(ps), ritmo((f - a) / (b - a)))
            queda = ps[-1]
        return queda
    return valor


VUELO = vuelos(
    # marca: del banco al molde, y de la prensa al carro
    (3, 5, (en(LADO, CAMA + AIRE), en(LADO, EN_MOLDE + 0.14)), frena),
    (5, 8, (en(LADO, EN_MOLDE + 0.14), en(PX, EN_MOLDE + 0.14)), suave),
    (8, 9, (en(PX, EN_MOLDE + 0.14), en(PX, EN_MOLDE)), cae),
    (24, 25, (en(PX, ALTA), en(PX - 0.07, ALTA)), suave),
    (25, 28, (en(PX - 0.07, ALTA), en(CARRO[0], ALTA + 0.04)), suave),
    (28, 29, (en(CARRO[0], ALTA + 0.04), en(CARRO[0], EN_MOLDE)), cae),
    # acepta: al cuadrado, a su hueco, dentro y al cajón
    (48, 51, (en(CARRO[1], EN_MOLDE), en(0.15, 2.3, -0.8), en(0.7, 3.15, -0.8), en(QX, FILA + 0.42)), suave),
    (51, 52, (en(QX, FILA + 0.42), en(QX, FILA + PICO_EN_CUADRO)), cae),
    (53, 56, (en(QX, FILA + PICO_EN_CUADRO), en(QX, 3.0), en(VX, 3.0), en(VX, FILA + 0.2)), suave),
    (59, 60, (en(VX, FILA + 0.2), en(VX, FILA + 0.34)), frena),
    (60, 61, (en(VX, FILA + 0.34), en(VX, EN_FILA)), cae),
    (64, 65, (en(VX, EN_FILA), en(VX, EN_FILA, TY + DETRAS)), suave),
    (65, 67, (en(VX, EN_FILA, TY + DETRAS), en(VX, CAJON + AIRE, TY + DETRAS)), cae),
    # rebota: de la prensa al carro, al frente, contra los dos huecos y de vuelta
    (71, 72, (en(PX, ALTA), en(PX - 0.07, ALTA)), suave),
    (72, 75, (en(PX - 0.07, ALTA), en(CARRO[0], ALTA + 0.04)), suave),
    (75, 76, (en(CARRO[0], ALTA + 0.04), en(CARRO[0], EN_MOLDE)), cae),
    (83, 87, (en(CARRO[1], EN_MOLDE), en(CARRO[1], 2.1), (0.0, -1.05, 1.95), suma(FRENTE, (0, 0, 0.07))), suave),
    (87, 89, (suma(FRENTE, (0, 0, 0.07)), FRENTE), suave),
    (94, 96, (FRENTE, (1.2, -1.2, 3.2), en(VX, FILA + LUNA_EN_PICO)), cae),
    (97, 99, (en(VX, FILA + LUNA_EN_PICO), en(BX, 3.1), en(QX, FILA + LUNA_EN_CUADRO)), suave),
    (99, 102, (en(QX, FILA + LUNA_EN_CUADRO), en(0.75, 3.25, -0.7), en(CARRO[1], 2.9, -0.5), en(CARRO[1], EN_MOLDE)),
     cae),
    # corrige: de la prensa a su hueco
    (128, 129, (en(PX, ALTA), en(PX - 0.07, ALTA)), suave),
    (129, 130, (en(PX - 0.07, ALTA), en(-0.6, ALTA + 0.03)), cae),
    (130, 133, (en(-0.6, ALTA + 0.03), en(0.2, 1.9, -0.9), en(1.2, 3.2, -1.0), en(VX, FILA + 0.36)), frena),
    (133, 134, (en(VX, FILA + 0.36), en(VX, EN_FILA)), cae),
)


def ficha(f):
    """Dónde está la ficha en cada pose."""
    if 16 <= f <= 24 or f == 71 or 105 <= f <= 128:  # sujeta por la maza
        return en(PX, EN_MOLDE + MAZA(f))
    if 29 <= f <= 47 or 76 <= f <= 82 or 102 <= f <= 104:  # en el carro
        return en(CARRO_X(f), EN_MOLDE)
    if f == 70:
        return en(VX, CAJON + AIRE, TY + DETRAS)
    x, y, z = VUELO(f)
    if f in (52, 53, 96, 97, 99) or 61 <= f <= 64 or f >= 134:
        z += fila_z(f)
    return x, y, z


def aplasta(*tabla):
    """Escala con respingos: (pose, cuánto se aplasta). El apoyo no se mueve."""
    def valor(f):
        k = golpes(f, tabla)
        return 1 + k / 6, 1, 1 - k
    return valor


FICHA_APLASTA = aplasta((2, 0.09), (9, 0.1), (29, 0.1), (42, 0.07), (47, 0.1), (67, 0.12), (76, 0.1), (82, 0.1),
                        (102, 0.1))
FICHA_K = pista((83, 1.0), (87, 1.58), (89, 1.5), (94, 1.5), (96, 1.0))
# Giros (x, y, z) en grados: se inclina hacia donde va; al frente, mira a la cámara; atascada, cojea.
FICHA_G = pista((25, (0, 0, 0)), (27, (0, 3, 0)), (28, (0, 0, 0)), (48, (0, 0, 0)), (49, (0, 9, 0)), (51, (0, 0, 0)),
                (53, (0, 0, 0)), (54, (0, 9, 0)), (56, (0, 0, 0)), (72, (0, 0, 0)), (74, (0, 3, 0)), (75, (0, 0, 0)),
                (83, (0, 0, 0)), (87, (-12, -13, GIRO)), (89, (-12, 6, GIRO)), (90, (-12, 0, GIRO)),
                (94, (-12, 0, GIRO)), (95, (-6, 12, 5)), (96, (0, 0, 0)), (97, (0, 0, 0)), (98, (0, -14, 0)),
                (99, (0, 0, 0)), (100, (-10, -24, 0)), (101, (-6, -12, 0)), (102, (0, 0, 0)), (130, (0, 0, 0)),
                (131, (-6, 12, 8)), (133, (0, 0, 0)))

# Los moldes: de pico (ocre) y de media luna (lila). Origen en el centro de la base.
_CAMA = CAMA + AIRE
MOLDE_LUNA = pista((70, PEANA), (71, en(PX, _CAMA)), (107, en(PX, _CAMA)), (109, (PX, -0.62, _CAMA + 0.03)),
                   (110, PEANA, cae))
MOLDE_PICO = pista((70, en(PX, _CAMA)), (71, en(LADO, _CAMA)), (109, en(LADO, _CAMA)), (112, en(PX, _CAMA), cae))
ASA = (-0.4, -0.27, 0.2)  # el tirador de cada molde, donde pone la mano la técnica


def arco(r):
    return [(-r * cos(pi * i / 28), -r * sin(pi * i / 28)) for i in range(29)]


# Contornos (x, z), de izquierda a derecha: lo que sobresale de la ficha y el hueco complementario, con su holgura.
SALE = dict(liso=[], pico=[(-PICO, 0), (0, -PICO_H), (PICO, 0)], luna=arco(LUNA))
ENTRA = dict(pico=[(-PICO - HOLGURA, 0), (0, -PICO_H - HOLGURA), (PICO + HOLGURA, 0)], luna=arco(LUNA + HOLGURA),
             cuadro=[(-CUADRO, 0), (-CUADRO, -CUADRO_H), (CUADRO, -CUADRO_H), (CUADRO, 0)])


# La técnica del operador -----------------------------------------------------------------------------

ESCALA = 0.8
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
ESPERA, TIRA, EMPUJA = (-2.05, -1.5), (-2.1, -0.36), (-1.8, -0.36)
TEC = pista((105, ESPERA), (107, TIRA), (109, (-2.12, -0.52)), (112, EMPUJA), (113, (-2.16, -0.66)),
            (115, ESPERA))
TEC_G = pista((24, 122.0), (28, 88.0), (34, 88.0), (35, 100.0), (64, 100.0), (68, 62.0), (70, 62.0), (71, 122.0),
              (76, 100.0), (94, 100.0), (99, 58.0), (104, 58.0), (105, 122.0), (107, 160.0), (111, 175.0),
              (114, 122.0), (128, 122.0), (134, 62.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
TEC_C = pista((1, (0, 0, 24)), (5, (-6, 0, 24)), (9, (4, 0, 6)), (12, (4, 0, 6)), (14, (-14, 0, 6)), (16, (16, 0, 6)),
              (19, (-6, 0, 6)), (24, (-6, 0, 6)), (29, (0, 0, 0)), (35, (0, 0, 0)), (41, (-18, 0, 0)),
              (46, (-12, 0, 0)), (52, (-20, 0, 8)), (61, (-12, 0, 0)), (67, (4, 0, 14)), (70, (-6, 8, 14)),
              (71, (0, 0, 10)), (82, (0, 0, 10)), (87, (-14, 10, 0)), (93, (-14, 10, 0)), (96, (-18, 0, 0)),
              (100, (12, -14, 0)), (102, (6, 12, 0)), (104, (6, 12, 0)), (105, (0, 0, 10)), (107, (12, 0, 0)),
              (112, (12, 0, 0)), (115, (-4, 0, 6)), (117, (-4, 0, 6)), (119, (-16, 0, 6)), (121, (14, 0, 6)),
              (125, (-6, 0, 6)), (128, (-6, 0, 6)), (133, (-16, 0, 10)), (136, (-8, 8, 10)))
BOTES = ((16, 0.1), (67, 0.12), (121, 0.1), (135, 0.12))
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ALZA = {s: (s * 0.42, -0.14, 1.26) for s in (-1, 1)}
ABRE = {s: (s * 0.6, -0.26, 0.96) for s in (-1, 1)}


def marcha(f):
    """(apertura de piernas en grados, bote): pasos en `corrige`, con los pies juntos al parar."""
    for a, b in ((105, 107), (109, 112), (112, 115)):
        if a < f < b:
            t = pi * (f - a) / (b - a)
            return 26 * sin(2 * t if b - a > 2 else t), 0.03 * abs(cos(t))
    return 0.0, 0.0


def tec_z(f):
    return S + marcha(f)[1] + sum(k * (0.6, 1.0, 0.5)[f - a] for a, k in BOTES if a <= f < a + 3)


def asa(molde):
    """El tirador del molde, medido en el cuerpo de la técnica."""
    def sitio(f):
        q, (x, y) = suma(molde(f), ASA), TEC(f)
        dx, dy = gira((q[0] - x, q[1] - y), -TEC_G(f))
        return dx / ESCALA, dy / ESCALA, (q[2] - tec_z(f)) / ESCALA
    return sitio


# Dónde va cada mano: (pose, sitio en el cuerpo o función). La -1 tira del molde de media luna; la +1 empuja el de pico.
MANOS = {
    -1: ((13, CAIDA[-1]), (16, ABRE[-1]), (20, CAIDA[-1]), (64, CAIDA[-1]), (67, ALZA[-1]), (70, ALZA[-1]),
         (71, CAIDA[-1]), (96, CAIDA[-1]), (100, ABRE[-1]), (104, ABRE[-1]), (105, CAIDA[-1]), (107, asa(MOLDE_LUNA)),
         (109, asa(MOLDE_LUNA)), (111, CAIDA[-1]), (133, CAIDA[-1]), (136, ALZA[-1])),
    1: ((13, CAIDA[1]), (16, ABRE[1]), (20, CAIDA[1]), (24, CAIDA[1]), (28, (0.34, -0.42, 0.98)),
        (34, (0.34, -0.42, 0.98)), (35, CAIDA[1]), (37, CAIDA[1]), (41, (0.3, -0.36, 1.2)), (46, (0.3, -0.36, 1.2)),
        (50, CAIDA[1]), (64, CAIDA[1]), (67, ALZA[1]), (70, ALZA[1]), (71, CAIDA[1]), (96, CAIDA[1]), (100, ABRE[1]),
        (104, ABRE[1]), (105, CAIDA[1]), (107, CAIDA[1]), (109, asa(MOLDE_PICO)), (112, asa(MOLDE_PICO)),
        (114, CAIDA[1]), (133, CAIDA[1]), (136, ALZA[1])),
}


def mano(lado, f):
    filas = MANOS[lado]
    f = min(max(f, filas[0][0]), filas[-1][0])

    def sitio(q):
        return q(f) if callable(q) else q
    for (f0, a), (f1, b) in zip(filas, filas[1:]):
        if f <= f1:
            return mezcla(sitio(a), sitio(b), suave((f - f0) / (f1 - f0)))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su sitio."""
    d = tuple(q - h for q, h in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    n = hypot(*d)
    return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, max(0.8, n / BRAZO))


# Anclas ----------------------------------------------------------------------------------------------


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara = TY - 0.09
    escena = dict(
        muesca=(CARRO[1], cara, EN_MOLDE - 0.12),
        bandeja=(BX - 0.94, TY + 0.23, 1.75),
        molde=(PX - 0.39, TY - 0.2, CAMA + 0.36),
        marca=(PX, cara, EN_MOLDE + 0.02),
        acepta=(VX, cara, FILA - 0.12),
        rebota=(QX, cara, FILA - 0.12),
        corrige=(VX, cara, FILA + 0.34),
        foco=(0.25, 0.0, 1.75),
    )
    return {k: tuple(round(v, 4) for v in (*gira(q, ESC), q[2])) for k, q in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in q) for k, q in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` es un grupo sin otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, cuanto, *tramos):
    reposo = tuple(ob.rotation_euler)
    for a, b in tramos:
        sacude(ob, a, b, cuanto)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


def grados(g):
    return tuple(deg(v) for v in g)


# Piezas ----------------------------------------------------------------------------------------------


def prisma(par, pos, contorno, fondo, color, canto=0.012, nombre="Recorte"):
    """Placa de pie recortada: `contorno` son puntos (x, z) en sentido contrario a las agujas, vistos de frente."""
    n = len(contorno)
    vertices = [(x, y, z) for y in (fondo / 2, -fondo / 2) for x, z in contorno]
    caras = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    caras += [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    malla = D.meshes.new(nombre)
    malla.from_pydata(vertices, [], caras)
    malla.update()
    malla.materials.append(material(color))
    ob = link(nombre, malla, par, pos)
    bisel = ob.modifiers.new("Canto", "BEVEL")
    bisel.width = canto
    bisel.segments = 2
    return ob


def bloque(ancho, alto, *huecos):
    """Contorno de un bloque con el borde de arriba en z = 0 y huecos (centro, forma) abiertos en ese borde."""
    arriba = [(x + c, z) for c, forma in reversed(huecos) for x, z in reversed(ENTRA[forma])]
    return [(-ancho / 2, -alto), (ancho / 2, -alto), (ancho / 2, 0), *arriba, (-ancho / 2, 0)]


def hacer_suelo(e):
    cyl(e, (0, 0, S - 0.006), 2.86, 0.012, SUELO, 0.004, n=112)
    for i in range(6):
        y = -2.3 + i * 0.42
        box(e, (0, y, S + 0.001), (2 * sqrt(2.8 ** 2 - y * y), 0.016, 0.004), SUELO_2, 0.001)


def hacer_pared(e):
    """Panel de herramientas verde: cuarterones, agujeros, martillo, llave, escuadra y destornilladores."""
    box(e, (0, 1.2, 1.9), (4.86, 0.16, 3.08), BOTELLA_4, 0.04)
    box(e, (0, 1.19, 3.47), (4.98, 0.26, 0.09), MADERA, 0.025)
    for x, w in ((-1.45, 1.6), (0.12, 1.34), (1.68, 1.5)):
        for s in (-1, 1):
            box(e, (x + s * w / 2, 1.112, 2.1), (0.035, 0.03, 2.4), BOTELLA, 0.01)
        box(e, (x, 1.112, 3.3), (w + 0.03, 0.026, 0.035), BOTELLA, 0.01)
    for i in range(18):
        cyl(e, (-0.38 + 0.2 * (i % 6), 1.116, 1.62 + 0.62 * (i // 6)), 0.02, 0.012, BOTELLA_3, 0.002, FRONT, n=12)
    y = 1.07
    box(e, (-0.3, y, 2.42), (0.055, 0.05, 0.62), MADERA, 0.02)  # martillo
    box(e, (-0.3, y - 0.01, 2.72), (0.3, 0.09, 0.12), rims, 0.03)
    box(e, (0.05, y, 2.4), (0.07, 0.035, 0.5), rims, 0.015)  # llave, con sus dos bocas abiertas
    ring(e, (0.05, y, 2.7), 0.075, 0.03, rims, a0=2.2, a1=7.2, rot=FRONT)
    ring(e, (0.05, y, 2.1), 0.075, 0.03, rims, a0=5.35, a1=10.35, rot=FRONT)
    prisma(e, (0.24, y, 2.2), [(0, 0), (0.42, 0), (0.42, 0.07), (0.07, 0.07), (0.07, 0.55), (0, 0.55)], 0.03, gold,
           0.006, "Escuadra")
    for i, color in enumerate((OCRE, MARFIL, TINTA)):
        cyl(e, (0.42 + 0.11 * i, y, 2.68), 0.034, 0.17, color, 0.012, n=16)
        cyl(e, (0.42 + 0.11 * i, y, 2.5), 0.012, 0.2, rims, 0.003, n=10)
    box(e, (0.53, y, 2.58), (0.36, 0.076, 0.035), MADERA_2, 0.01)


def hacer_lampara(e):
    """Lámpara de taller que cuelga del remate, entre la prensa y la bandeja. Se balancea con cada golpe."""
    box(e, (-0.62, 0.9, 3.43), (0.06, 0.4, 0.05), brass(), 0.012)
    g = group("Lámpara", e, (-0.62, 0.76, 3.41))
    cyl(g, (0, 0, -0.09), 0.012, 0.18, ink, 0.002, n=10)
    cyl(g, (0, 0, -0.26), 0.21, 0.18, PORCELANA, 0.012, n=40, top=0.07)
    ring(g, (0, 0, -0.35), 0.208, 0.014, brass())
    ball(g, (0, 0, -0.34), (0.1, 0.1, 0.07), lit("#ffdf9a", 1.6), n=20)
    tiembla(g, (4, 11, 0), (16, 23), (61, 69), (96, 103), (121, 127), (134, 138))


def hacer_banco(e):
    """El banco: tablero, canto de latón, cajones con tirador y patas."""
    y, fondo = 0.465, 1.17
    box(e, (0, y, BANCO - 0.045), (5.5, fondo, 0.09), BOTELLA, 0.025)
    box(e, (0, y - fondo / 2 - 0.004, BANCO - 0.045), (5.36, 0.022, 0.03), brass(), 0.006)
    box(e, (0, y + 0.02, BANCO - 0.2), (5.2, fondo - 0.16, 0.24), BOTELLA_2, 0.02)
    for i in range(5):
        x = -2.04 + 1.02 * i
        box(e, (x, y - fondo / 2 + 0.092, BANCO - 0.2), (0.92, 0.03, 0.17), BOTELLA, 0.012)
        box(e, (x, y - fondo / 2 + 0.062, BANCO - 0.19), (0.24, 0.04, 0.035), brass(), 0.012)
    for x in (-2.5, -0.85, 0.85, 2.5):
        for dy in (-0.42, 0.42):
            box(e, (x, y + dy, S + 0.05), (0.14, 0.14, 0.1), BOTELLA_3, 0.02)


def hacer_prensa(e):
    """Prensa de cuello abierto: cama larga, columna con fondo oscuro, cabeza y volante. Aparte, la maza."""
    box(e, ((LADO + PX) / 2 + 0.02, TY + 0.13, BANCO + 0.04), (1.96, 0.64, 0.08), NIEBLA, 0.018)
    box(e, ((LADO + PX) / 2 + 0.02, TY - 0.196, BANCO + 0.04), (1.8, 0.016, 0.03), brass(), 0.005)
    g = group("Prensa", e, (PX, 0, 0))
    box(g, (0, 0.72, 1.86), (1.06, 0.42, 2.0), PORCELANA, 0.05)
    box(g, (0, 0.5, 1.68), (0.94, 0.03, 1.56), BOTELLA_3, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.5, 0.6, 1.68), (0.09, 0.3, 1.6), PORCELANA, 0.025)  # orejas de la columna
        for z in (1.02, 1.62, 2.22):
            cyl(g, (s * 0.5, 0.444, z), 0.028, 0.02, brass(), 0.005, FRONT, n=16)
    box(g, (0, 0.36, 2.69), (1.12, 1.06, 0.4), PORCELANA, 0.07)
    box(g, (0, -0.178, 2.56), (1.0, 0.02, 0.05), brass(), 0.006)
    box(g, (0, 0.3, 2.912), (0.86, 0.7, 0.05), NIEBLA, 0.02)
    cyl(g, (0.47, -0.18, 2.8), 0.045, 0.03, lit(amber, 0.9), 0.01, FRONT, n=20)
    # Volante de latón con manivela.
    v = group("Volante", g, (0, -0.25, 2.75))
    cyl(g, (0, -0.2, 2.75), 0.07, 0.1, rims, 0.012, FRONT, n=28)
    ring(v, Z, 0.33, 0.042, brass(), rot=FRONT)
    for i in range(3):
        box(v, (0, 0.004 * i, 0), (0.64, 0.035, 0.05), brass(), 0.012, (0, pi * i / 3, 0))
    cyl(v, (0, -0.02, 0), 0.09, 0.09, brass(rims), 0.02, FRONT, n=28)
    cyl(v, (0, -0.09, 0.33), 0.045, 0.14, OCRE_2, 0.018, FRONT, n=20)
    graba(v, "rotation_euler", lambda f: (0, deg(VOLANTE(f)), 0))
    # La maza: baja con dos guías y sujeta la ficha con pinzas por delante y por detrás.
    m = group("Maza", e)
    box(m, (0, 0, 0.07), (0.84, 0.32, 0.13), GRIS, 0.025)
    box(m, (0, -0.158, 0.07), (0.74, 0.02, 0.035), brass(), 0.006)
    for s in (-1, 1):
        cyl(m, (s * 0.28, 0.02, 0.4), 0.048, 0.56, brass(rims), 0.01, n=24)
        cyl(m, (s * 0.28, 0.02, 0.69), 0.07, 0.05, brass(), 0.014, n=24)
        for d in (-1, 1):
            box(m, (s * 0.3, d * (GRUESO / 2 + 0.024), -0.02), (0.11, 0.03, 0.14), brass(), 0.01)
    graba(m, "location", lambda f: en(PX, EN_MOLDE + ALTO + 2 * AIRE + MAZA(f)))


def hacer_molde(e, forma, color, oscuro, donde):
    """Bloque con el hueco de su forma, zócalo, tirador de latón y tornillo. Origen en el centro de la base."""
    g = group("Molde " + forma, e)
    prisma(g, (0, 0, MOLDE_H), bloque(0.92, MOLDE_H - 0.05, (0, forma)), 0.36, color, 0.016)
    box(g, (0, 0, 0.034), (0.88, 0.39, 0.068), oscuro, 0.014)
    x, y, z = ASA
    cyl(g, (x, y, z), 0.036, 0.1, brass(), 0.014, n=20)
    cyl(g, (x, y + 0.05, z), 0.018, 0.09, brass(), 0.004, FRONT, n=14)
    cyl(g, (-x, -0.184, z), 0.03, 0.02, brass(), 0.006, FRONT, n=18)
    graba(g, "location", donde)


def hacer_cuna(par, alto, ruedas):
    """Dos montantes que sostienen los hombros de la ficha y dejan ver su forma. Origen, en el suelo de la cuna."""
    z, x, w = (0.12, 0.397, 0.085) if ruedas else (0.02, 0.363, 0.055)
    box(par, (0, 0, z), (2 * x + 0.08, 0.24, 0.05), NIEBLA if ruedas else OCRE_2, 0.015)
    for s in (-1, 1):
        box(par, (s * x, 0, (z + alto) / 2), (w, 0.2, alto - z - 0.02), PORCELANA, 0.018)
        box(par, (s * x, 0, alto - 0.015), (w + 0.006, 0.22, 0.03), brass(), 0.008)
        if ruedas:
            for d in (-0.1, 0.1):
                cyl(par, (s * 0.3, d, 0.067), 0.042, 0.035, ink, 0.008, FRONT, n=20)
                cyl(par, (s * 0.3, d - 0.02, 0.067), 0.02, 0.012, brass(), 0.003, FRONT, n=12)


def hacer_carril(e):
    """Dos carriles de latón con traviesas y el carro que lleva la ficha a la bandeja."""
    for k in range(5):
        box(e, (-0.62 + 0.31 * k, TY, BANCO + 0.006), (0.08, 0.32, 0.012), BOTELLA_3, 0.004)
    for d in (-0.1, 0.1):
        box(e, (0.0, TY + d, BANCO + 0.017), (1.36, 0.03, 0.014), brass(), 0.004)
    g = group("Carro", e)
    hacer_cuna(g, MOLDE - BANCO, True)
    graba(g, "location", lambda f: en(CARRO_X(f), BANCO))


def hacer_ficha(e):
    """La ficha y sus tres bordes, que se alternan: liso, pico ocre y media luna lila."""
    g = group("Ficha", e)
    medio = ANCHO / 2
    prisma(g, Z, [(-medio, 0.006), (medio, 0.006), (medio, ALTO), (-medio, ALTO)], GRUESO - 0.016, MARFIL, 0.018,
           "Cuerpo")
    cara = -GRUESO / 2 + 0.004
    for z, w in ((0.49, 0.5), (0.375, 0.62), (0.26, 0.42)):
        box(g, (-0.33 + w / 2, cara, z), (w, 0.016, 0.052), RENGLON, 0.007)
    cyl(g, (0.32, cara, 0.49), 0.052, 0.02, brass(), 0.006, FRONT, n=28)
    for forma, color, oscuro, tramos in (("liso", MARFIL_2, MARFIL_2, ((1, 15), (105, 120))),
                                         ("pico", OCRE, OCRE_2, ((16, 70), (121, FIN))),
                                         ("luna", LILA, LILA_2, ((71, 104),))):
        b = group("Borde " + forma, g)
        x, abajo = medio + 0.004, SALE[forma]
        prisma(b, Z, [(-x, 0), *abajo, (x, 0), (x, 0.15), (-x, 0.15)], GRUESO, color, 0.014, "Borde")
        if abajo:  # el centro de la forma, más oscuro
            k = 0.52
            prisma(b, (0, -GRUESO / 2 - 0.002, -0.03), [(m * k, n * k) for m, n in abajo], 0.014, oscuro, 0.004,
                   "Centro")
        visible(b, *tramos)
    graba(g, "location", ficha)
    graba(g, "rotation_euler", lambda f: grados(FICHA_G(f)))
    graba(g, "scale", lambda f: tuple(k * FICHA_K(f) for k in FICHA_APLASTA(f)))


def hacer_bandeja(e):
    """La bandeja: fondo oscuro, dos montantes, la fila de recortes, que sube y se enciende, y el cajón con su cuna."""
    g = group("Bandeja", e, (BX, 0, 0))
    y0, y1 = TY + 0.24, 1.04
    for s in (-1, 1):
        box(g, (s * 0.94, (y0 + y1) / 2, (BANCO + FILA) / 2), (0.12, y1 - y0, FILA - BANCO - 0.02), PORCELANA, 0.03)
        cyl(g, (s * 0.94, y0 - 0.012, 1.86), 0.018, 0.96, brass(), 0.004, n=14)  # guía de la fila
        for z in (1.2, 1.32):
            cyl(g, (s * 0.94, y0 - 0.002, z), 0.024, 0.02, brass(), 0.005, FRONT, n=14)
    box(g, (0, 0.88, (BANCO + FILA) / 2 + 0.02), (1.78, 0.1, FILA - BANCO), BOTELLA_3, 0.02)
    box(g, (0, 0.88, FILA + 0.035), (1.84, 0.14, 0.05), PORCELANA, 0.016)
    box(g, (0, (y0 + y1) / 2, BANCO + 0.025), (1.76, y1 - y0 - 0.02, 0.05), NIEBLA, 0.012)
    # La fila de recortes, de una sola pieza.
    fila = group("Fila", g)
    prisma(fila, Z, bloque(1.88, FILA_H, (-HUECO, "cuadro"), (HUECO, "pico")), GRUESO, PORCELANA, 0.012, "Fila")
    box(fila, (0, -GRUESO / 2 - 0.002, -FILA_H + 0.05), (1.76, 0.016, 0.035), brass(), 0.005)
    for s in (-1, 1):
        cyl(fila, (s * 0.86, -GRUESO / 2 - 0.004, -0.09), 0.032, 0.022, brass(), 0.006, FRONT, n=18)
        box(fila, (s * 0.94, 0.1, -0.36), (0.07, 0.12, 0.09), brass(), 0.014)
    y, c, h = -GRUESO / 2 - 0.004, CUADRO + 0.032, -CUADRO_H - 0.032
    marcos = (([(-c, y, -0.02), (-c, y, h), (c, y, h), (c, y, -0.02)], -HUECO, PIZARRA, PIZARRA_2),
              ([(-PICO - 0.033, y, -0.028), (0, y, -PICO_H - 0.062), (PICO + 0.033, y, -0.028)], HUECO,
               OCRE_LUZ, OCRE_2))
    for nombre, tramos in (("apagado", ((1, 39),)), ("encendido", ((40, FIN),))):
        luz = group("Marco " + nombre, fila)
        for coords, x, claro, oscuro in marcos:
            line(luz, [(x + q[0], *q[1:]) for q in coords], 0.027, lit(claro, 1.0) if nombre == "encendido" else oscuro)
        visible(luz, *tramos)
    graba(fila, "location", lambda f: (0, TY + FILA_P(f)[0], FILA + FILA_P(f)[1] + fila_z(f)))
    # El cajón, con la cuna que recoge la ficha.
    c = group("Cajón", g)
    w, atras = 1.7, 0.5
    box(c, (0, atras / 2, 0.02), (w, atras, 0.03), MADERA_2, 0.008)
    box(c, (0, -0.02, 0.09), (w + 0.04, 0.06, 0.2), NIEBLA, 0.022)
    box(c, (0, -0.066, 0.1), (0.5, 0.05, 0.045), brass(), 0.016)
    for s in (-1, 1):
        box(c, (s * (w / 2 - 0.012), atras / 2 + 0.01, 0.08), (0.022, atras - 0.03, 0.12), MADERA, 0.008)
    hacer_cuna(group("Cuna", c, (HUECO, 0.35, 0.036)), CAJON - BANCO - 0.092, False)
    graba(c, "location", lambda f: (0, TY + 0.2 + CAJON_Y(f), BANCO + 0.056))


def hacer_disco(e, color, bien, mira, *tramos):
    """Disco de señal que sube por detrás de la bandeja en su varilla: visto o aspa."""
    ve = group("Señal", e)
    sube = pista(*(q for a, b in tramos for q in ((a, 0.0), (a + 2, 1.12), (a + 3, 1.0), (b, 1.0))))
    g = group("Disco", ve)
    cyl(g, (0, 0, -0.42), 0.022, 0.44, brass(), 0.004, n=14)
    d = group("Cara", g, Z, (0, 0, deg(mira)))
    cyl(d, Z, 0.31, 0.07, lit(color, 0.9), 0.02, FRONT, n=56)
    ring(d, (0, -0.03, 0), 0.275, 0.018, PORCELANA, rot=FRONT)
    if bien:
        line(d, [(-0.14, -0.045, 0.0), (-0.04, -0.045, -0.1), (0.15, -0.045, 0.12)], 0.036, PORCELANA)
    else:
        for s in (-1, 1):
            line(d, [(-0.11, -0.045 - 0.004 * s, -0.11 * s), (0.11, -0.045 - 0.004 * s, 0.11 * s)], 0.036, PORCELANA)
    graba(g, "location", lambda f: (QX, 0.74, 2.62 + 0.42 * sube(f)))
    visible(ve, *tramos)


def hacer_chispas(e, sitio, color, rayas, *tramos):
    """Rayas (grados, distancia) alrededor de un golpe."""
    g = group("Golpe", e, sitio)
    for a, r in rayas:
        box(g, (r * cos(deg(a)), 0, r * sin(deg(a))), (0.17, 0.03, 0.045), lit(color, 1.0), 0.012, (0, -deg(a), 0))
    visible(g, *tramos)


def hacer_tecnica(e):
    """Mono azul tinta con peto, cinturón de herramientas y casco marfil."""
    raiz = group("Técnica", e)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        q = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(q, (0, 0, -0.22), 0.088, 0.46, TINTA, 0.04, top=0.098)
        box(q, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(q, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, TINTA)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, TINTA, 0.02, top=0.074)
        cyl(b, (0, 0, -0.35), 0.068, 0.035, brass(), 0.008)
        ball(b, (0, 0, -BRAZO), 0.074, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, TINTA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.196, 0.7), (0.2, 0.05, 0.2), TINTA_2, 0.02, (deg(5), 0, 0))
    cyl(c, (0, 0, 0.5), 0.228, 0.06, MADERA_2, 0.014)
    box(c, (0, -0.226, 0.5), (0.07, 0.02, 0.055), brass(), 0.008)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.13), (0.208, 0.17, 0.2), "#1d1a1f")
    ball(n, (0, 0.24, 0.05), (0.07, 0.07, 0.13), "#1d1a1f", n=18)
    ball(n, (0, 0.01, 0.23), (0.235, 0.235, 0.175), MARFIL, n=32)
    cyl(n, (0, -0.03, 0.225), 0.265, 0.026, MARFIL, 0.01, n=40)
    box(n, (0, 0.01, 0.395), (0.05, 0.3, 0.03), brass(), 0.012)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.13), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (*TEC(f), tec_z(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(TEC_G(f))))
    graba(n, "rotation_euler", lambda f: grados(TEC_C(f)))


def hacer_entorno(e):
    """La peana del otro molde, una caja con fichas en blanco, que saltan con los golpes, y una planta."""
    x, y, z = PEANA
    box(e, (x, y, z - 0.034), (1.06, 0.5, 0.06), MADERA, 0.018)
    for s in (-1, 1):
        box(e, (x + s * 0.4, y, S + 0.032), (0.09, 0.42, 0.064), MADERA_2, 0.012)
    c = group("Caja de fichas", e, (1.3, -1.3, S), (0, 0, deg(6)))
    box(c, (0, 0, 0.03), (1.08, 0.5, 0.05), MADERA_2, 0.012)
    for d in (-0.24, 0.24):
        box(c, (0, d, 0.2), (1.1, 0.04, 0.34), MADERA, 0.014)
        box(c, (0, d - 0.024, 0.2), (0.96, 0.012, 0.05), MADERA_2, 0.004)
    for s in (-1, 1):
        box(c, (s * 0.53, 0, 0.2), (0.032, 0.45, 0.33), MADERA, 0.014)
        box(c, (s * 0.46, -0.266, 0.2), (0.05, 0.014, 0.3), brass(), 0.005)
    saltos = ((16, 0.12), (41, 0.08), (61, 0.09), (96, 0.09), (121, 0.12), (133, 0.09))
    for i in range(3):
        reposo = (0.02 * (i - 1), 0.13 - 0.13 * i, 0.06)
        h = group("Ficha en blanco", c, reposo, (deg(-4), 0, 0))
        box(h, (0, 0, 0.3), (0.88, 0.085, 0.58), MARFIL if i else MARFIL_2, 0.018)
        if i == 2:
            for alto, w in ((0.51, 0.44), (0.42, 0.56)):
                box(h, (-0.32 + w / 2, -0.044, alto), (w, 0.014, 0.04), RENGLON, 0.006)

        def salta(f, i=i, reposo=reposo):
            k = sum(a * (0.5, 1.0, 0.4)[f - g - i] for g, a in saltos if 0 <= f - g - i < 3)
            return suma(reposo, (0, 0, k))
        graba(h, "location", salta)
    m = group("Planta", e, (2.42, -1.02, S))
    cyl(m, (0, 0, 0.12), 0.12, 0.24, BARRO, 0.025, top=0.16)
    ring(m, (0, 0, 0.225), 0.155, 0.02, BARRO)
    cyl(m, (0, 0, 0.23), 0.14, 0.014, MADERA_2, 0.003)
    mata = group("Mata", m, (0, 0, 0.23))
    for i, (g, incl, alto) in enumerate(((10, 5, 0.5), (75, 24, 0.4), (150, 20, 0.44), (225, 24, 0.36),
                                            (300, 26, 0.4))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.45), 0.011, alto * 0.9, HOJA, 0.002, n=10)
        ball(r, (0, 0, alto), (0.03, 0.085, 0.16), HOJA if i % 2 else HOJA_2, n=16)
    tiembla(mata, (6, 9, 0), (16, 23), (39, 45), (62, 69), (96, 103), (121, 127), (134, 138))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    mira = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(e)
    hacer_pared(e)
    hacer_lampara(e)
    hacer_banco(e)
    hacer_prensa(e)
    hacer_molde(e, "pico", OCRE, OCRE_2, MOLDE_PICO)
    hacer_molde(e, "luna", LILA, LILA_2, MOLDE_LUNA)
    hacer_carril(e)
    hacer_bandeja(e)
    hacer_ficha(e)
    hacer_disco(e, mint, True, mira, (65, 70), (134, FIN))
    hacer_disco(e, coral, False, mira, (99, 104))
    hacer_chispas(e, (PX, TY - 0.24, MOLDE - 0.04), amber, [(a, 0.66) for a in (-28, 0, 28, 152, 180, 208)],
                  (16, 17), (121, 122))
    hacer_chispas(e, (VX, TY - 0.1, FILA + 0.3), mint, ((35, 0.66), (62, 0.52), (118, 0.52), (145, 0.66)),
                  (61, 63), (134, 135))
    hacer_tecnica(e)
    hacer_entorno(e)
    return dict(ACCIONES)
