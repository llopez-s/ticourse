"""Un armario de rutas por cliente: el cable que se enchufa decide en qué armario se busca.

Pared de ladrillo pálido con un panel azul tinta y tres armarios grandes: ocre, ciruela y petróleo. Cada uno tiene
puerta de bisagra, asa y ranura de latón, un piloto en el tejadillo y, debajo, un enchufe redondo con abrazadera.
Dentro, una tabla marfil con tres filas. De una arqueta de la calle sale el cable ocre, grueso como un brazo. A la
derecha mira la técnica del operador; a la izquierda, una planta. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  ata      1 los tres armarios botan en cadena y encienden su piloto (5, 7 y 9)                  reposo 11
          12 el cable sale de la arqueta y llega serpenteando ante el enchufe ocre               reposo 22-23
          24 la clavija entra (29) y la abrazadera se cierra de golpe (31)                       reposo 33-34
  busca   35 una carta sale de la arqueta, sube por el cable y entra por la ranura del ocre      reposo 46
          47 la puerta ocre se abre de par en par; la segunda fila sale, iluminada               reposo 57-58
          59 los otros dos se encogen de hombros; la carta asoma por arriba del ocre             reposo 67-70
  yerra   71 la clavija, suelta, duda ante el enchufe ocre (75) y ante el ciruela (79)           reposo 80-81
          82 se mete en el ciruela (89), la abrazadera se cierra y el piloto pasa a coral        reposo 92-93
          94 la puerta ciruela se abre, la carta cae dentro (100) y sale un disco coral          reposo 103-104
  hueco  105 la puerta ocre se abre                                                              reposo 113-116
         117 el marco de latón baja a la primera fila (121) y a la segunda (126)                 reposo 126-127
         128 baja a la tercera, que está vacía (131); tiembla y sale un disco coral              reposo 136-138

La escena está girada `ESC` grados: la cámara ve la pared casi de frente, un poco desde la izquierda. Por eso las
puertas llevan la bisagra a la izquierda: abiertas, quedan de canto y no tapan ni la tabla ni el armario de al lado.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.55, -22, 11)
ACCIONES = dict(ata=[1, 34], busca=[35, 70], yerra=[71, 104], hueco=[105, 138])
# Los botes en lo alto, el culebreo, la clavija atrás, la carta en sus saltos, las puertas y la fila pasadas de largo,
# la clavija ante cada enchufe, la carta en lo alto de su arco, los discos pasados y el marco al llegar.
EXTREMOS = [3, 5, 7, 14, 18, 26, 32, 37, 42, 52, 55, 64, 75, 79, 85, 97, 101, 110, 119, 131, 134]
LATE_ANCHORS = {"cable": 15, "fila": 57, "ata": 29, "busca": 66, "yerra": 89, "hueco": 111}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "armario1": (-1.8884, 1.2304, 2.87),  # cornisa del ocre, arriba a la izquierda (siempre)
    "armario2": (-0.2874, 0.8312, 2.87),  # cornisa del ciruela, arriba a la izquierda (siempre)
    "cable": (-1.0465, -1.924, 0.6),  # el cuello del cable, al salir de la arqueta (15-34 y desde 35)
    "fila": (-1.786, 0.6494, 2.04),  # la fila que sale hacia delante (57-70)
    "ata": (-1.4619, 0.9571, 0.9),  # la clavija en el enchufe ocre (29-70 y 105-138)
    "busca": (-1.3494, 1.4083, 3.12),  # la carta, encima del ocre (66-70)
    "yerra": (0.1391, 0.5579, 0.9),  # la clavija ocre en el enchufe ciruela (89-104)
    "hueco": (-1.3881, 1.253, 1.6),  # el sitio de la tercera fila, vacío (111-138)
    "foco": (-0.2, 0.5497, 1.75),  # entre el armario ocre y el ciruela
}

S = 0.36  # suelo: la calle, sobre la tapa de la peana
FIN = ACCIONES["hueco"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -14  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda
GIRO = "rotation_euler"

LADRILLO, LADRILLO_2, JUNTA = "#d8b9a6", "#cda893", "#bd9681"
ACERA, ACERA_2, CALLE, CALLE_2 = "#e6dac6", "#c9baa2", "#8b96a6", "#73808f"
TINTA, TINTA_2, TINTA_3 = "#2f4f8f", "#4366aa", "#223b6d"
MARFIL, MARFIL_2, GRIS = "#f1e7d0", "#dccfb2", "#7b8a98"
OCRE = ("#c98f3a", "#dba858", "#8d6123")  # cuerpo, relieve y sombra
CIRUELA = ("#7a3b68", "#965482", "#4e2443")
PETROLEO = ("#1f6f7a", "#388f9a", "#134a53")
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#b9603f"
PIEL, PELO = "#be7556", "#1f1a22"
CALIDO = "#ffdf9a"

# Pared y armarios. Las medidas de un armario van desde el centro de su base, contra el panel; -y es hacia la calle.
MURO, PANEL = 1.25, 1.19
ARMARIOS = (-1.65, 0.0, 1.65)
XO, XC = ARMARIOS[:2]
ANCHO, ALTO, FONDO = 1.35, 1.64, 0.38
AY, AZ = PANEL - 0.01, 1.2
HOJA_X, HOJA_Y = -ANCHO / 2 + 0.02, -0.415
FILAS = (1.28, 0.84, 0.40)
FILA_Y = -0.277
RANURA_Z = 0.3
# Enchufes, clavija y cable. La clavija mide `LARGO_C` desde donde le entra el cable hasta la cara que toca el enchufe.
EZ, FONDO_E, LARGO_C = 0.86, 0.935, 0.36
METIDA, ANTE = FONDO_E - LARGO_C, 0.17
HOYO = (-0.55, -2.12)
R_CABLE, ESLABON, ESLABONES = 0.105, 0.165, 25
EN_SUELO = S + 0.135
# La carta y los discos.
CARTA_A, CARTA_H = 0.54, 0.38
CARTA_Y = AY - 0.14
DISCO_Z = 3.12
TECNICA = (2.2, -1.0)
ESCALA = 0.78


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * min(1, max(0, t)))) / 2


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


def temblor(*golpes):
    """Función de la pose: grados de una sacudida que se apaga en cada tramo (primera, última, grados)."""
    v = {}
    for a, b, g in golpes:
        v.update(valores_sacude(a, b, g))
    return lambda f: v.get(f, 0.0)


def eje(d):
    """Giro que lleva el eje z a la dirección `d`."""
    n = hypot(*d)
    return -asin(max(-1, min(1, d[1] / n))), atan2(d[0], d[2]), 0


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# El cable. Sale de la arqueta, hace una ese por la calle y sube hasta donde esté la clavija.
def _ante(x, y=ANTE, z=EZ):
    """Dónde entra el cable en la clavija."""
    return x, y, z


CLAVIJA = pista((1, _ante(XO)), (24, _ante(XO)), (26, _ante(XO, 0.0, EZ + 0.03)), (29, _ante(XO, METIDA)),
                (70, _ante(XO, METIDA)), (71, _ante(-0.84, 0.05, 0.8)), (72, _ante(-0.8, 0.0, 0.78)),
                (75, _ante(XO + 0.06, 0.22, 0.92)), (76, _ante(XO + 0.06, 0.2, 0.9)),
                (79, _ante(XC - 0.02, 0.22, 0.93)), (80, _ante(XC - 0.06, 0.2, 0.9)),
                (82, _ante(XC - 0.06, 0.2, 0.9)), (85, _ante(XC, -0.06, 0.93)),
                (89, _ante(XC, METIDA)), (104, _ante(XC, METIDA)), (105, _ante(XO, METIDA)))
SALE = pista((12, 0.0), (15, 0.3), (22, 1.0))
CULEBREO = pista((12, 0.24), (19, 0.2), (22, 0.0))
LATIGO = pista((28, 0.0), (30, 0.3), (32, -0.14), (34, 0.0), (88, 0.0), (90, 0.32), (92, -0.1), (93, 0.0))
MIRA = pista((71, 0.0), (72, 0.2), (75, -0.14), (77, 0.2), (79, 0.1), (82, 0.0))


def _hitos(f):
    x, y, z = CLAVIJA(f)
    hx, hy = HOYO
    lado = max(-1.0, min(1.0, (hx - 0.28 - x) / 0.8))  # hacia dónde se abre la ese: al lado contrario de la clavija
    b = lado * (1 + LATIGO(f))
    rumbo = MIRA(f), 1.0, 0.0
    atras = tuple(-0.26 * v / hypot(*rumbo) for v in rumbo)
    dx = x - hx
    return [(hx, hy, -0.08), (hx, hy, 0.36), (hx + dx * 0.05, hy + 0.17, 0.66),
            (hx + dx * 0.16 + 0.06 * b, hy + 0.62, EN_SUELO), (hx + dx * 0.42 + 0.16 * b, hy + 1.2, EN_SUELO + 0.015),
            (x + 0.2 * b, -0.3, 0.6), suma((x, y, z), atras), (x, y, z)]


def _curva(p, n=10):
    """Curva que pasa por todos los hitos, en puntos seguidos."""
    p = [suma(p[0], (0, 0, -0.2)), *p, suma(p[-1], tuple(b - a for a, b in zip(p[-2], p[-1])))]
    salida = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            salida.append(tuple(0.5 * (2 * q + (r - o) * t + (2 * o - 5 * q + 4 * r - s) * t * t
                                       + (3 * q - o - 3 * r + s) * t ** 3) for o, q, r, s in zip(a, b, c, d)))
    return salida + [p[-2]]


_CABLES = {}


def cable(f):
    """(puntos, distancias) del cable desde la arqueta, y hasta dónde ha salido la clavija."""
    if f not in _CABLES:
        pts = _curva(_hitos(f))
        largo = [0.0]
        for a, b in zip(pts, pts[1:]):
            largo.append(largo[-1] + hypot(*(q - p for p, q in zip(a, b))))
        if CULEBREO(f) and f >= 12:
            total = largo[-1]
            pts = [(x + CULEBREO(f) * sin(4.4 * s - 0.9 * f) * suave((s - 0.75) / 0.6) * suave((total - s) / 0.5), y, z)
                   for (x, y, z), s in zip(pts, largo)]
        _CABLES[f] = pts, largo, largo[-1] * SALE(f)
    return _CABLES[f]


def en_cable(s, f):
    """Punto del cable a `s` de la arqueta."""
    pts, largo, _ = cable(f)
    s = max(0.0, min(largo[-1], s))
    for a, b, s0, s1 in zip(pts, pts[1:], largo, largo[1:]):
        if s <= s1:
            return mezcla(a, b, (s - s0) / (s1 - s0))
    return pts[-1]


def rumbo_clavija(f):
    pts, largo, s = cable(f)
    if s >= largo[-1]:
        return MIRA(f), 1.0, 0.0
    return tuple(q - p for p, q in zip(en_cable(s - 0.02, f), en_cable(s + 0.12, f)))


def eslabon(i, f):
    """Extremos del eslabón `i`, contado desde la clavija. Los que sobran esperan bajo la calle."""
    s = max(cable(f)[2] - i * ESLABON, 0.13 + ESLABON)
    return en_cable(s - ESLABON, f), en_cable(s, f)


# Los armarios: botes (altura), aplastamiento y sacudidas de cada uno.
BOTAN = cadena(3, 1, 2)
OTROS_BOTES = (((29, 0.05), (44, 0.05), (74, 0.05)), ((59, 0.08), (78, 0.05), (89, 0.06), (105, 0.05)),
               ((61, 0.08), (91, 0.04), (107, 0.05)))


def _brinco(a, alto):
    return (a, 0.0), (a + 2, alto), (a + 4, 0.0)


def _golpe(a, k):
    return (a, 1.0), (a + 1, 1 - k / 2), (a + 2, 1 + k / 2), (a + 4, 1 - k), (a + 5, 1 + k / 3), (a + 6, 1.0)


SALTO = [pista(*_brinco(BOTAN[i], 0.16), *(p for a, h in OTROS_BOTES[i] for p in _brinco(a, h))) for i in range(3)]
APLASTA = [pista(*_golpe(BOTAN[i], 0.06), *(p for a, h in OTROS_BOTES[i] for p in _golpe(a, h * 0.4)))
           for i in range(3)]
SACUDE = (temblor((29, 34, 1.4), (131, 136, 1.2)), temblor((59, 67, 4.5), (89, 93, 2.4), (131, 136, 1.4)),
          temblor((61, 69, 4.5), (89, 93, 1.4), (131, 136, 1.4)))
PILOTO = [a + 4 for a in BOTAN]


def _abre(inicio, fin, grados):
    return dict(valores_gesto(inicio, fin, 0.0, grados, 0, 0.035))


PUERTAS = ({**_abre(47, 55, 118.0), **{f: 118.0 for f in range(55, 71)}, **_abre(105, 113, 118.0),
            **{f: 118.0 for f in range(113, 139)}},
           {**_abre(94, 100, 107.0), **{f: 107.0 for f in range(100, 105)}}, {})
# La fila que sale: avance hacia la calle y tamaño.
FILA_SALE = pista((50, 0.0), (55, 0.72), (57, 0.66), (70, 0.66), (71, 0.0))
FILA_K = pista((52, 1.0), (55, 1.27), (57, 1.2), (70, 1.2), (71, 1.0))

# Abrazaderas: grados que abre cada mitad.
ABRAZA = (pista((1, 58.0), (24, 58.0), (27, 74.0), (31, -5.0), (32, 6.0), (33, 0.0), (70, 0.0), (71, 58.0), (73, 58.0),
                (75, 74.0), (78, 58.0), (104, 58.0), (105, 0.0)),
          pista((1, 58.0), (77, 58.0), (79, 74.0), (81, 58.0), (84, 58.0), (87, 74.0), (91, -5.0), (92, 6.0), (93, 0.0),
                (104, 0.0), (105, 58.0)),
          pista((1, 58.0)))

# La carta. En `busca` va de la arqueta al cable, entra por la ranura y sale por el tejadillo; en `yerra` cae dentro.
SUBE_CARTA = 41
FONDO_HOYO = (HOYO[0], HOYO[1] - 0.15, 0.1)
EN_CIRUELA = (XC + 0.03, AY - 0.35, AZ + 0.06 + CARTA_H / 2 + 0.03)
CAE = dict(valores_lanza(94, 100, FONDO_HOYO, EN_CIRUELA, 1.05))
ASOMA = dict(valores_gesto(59, 67, 2.3, 3.07, 0, 0.16))


def _sobre_cable(f):
    """La carta de pie sobre el cable: del primer tramo de calle hasta encima de la clavija."""
    total = cable(f)[1][-1]
    s = mezcla(1.25, total - 0.05, suave((f - 38) / (SUBE_CARTA - 38)))
    return suma(en_cable(s, f), (0, 0, R_CABLE + 0.02 + CARTA_H / 2))


ENTRA = pista((SUBE_CARTA, (XO, 0.5, EZ + R_CABLE + 0.02 + CARTA_H / 2)), (42, (XO, 0.3, 1.44)),
              (43, (XO, 0.4, AZ + RANURA_Z)), (45, (XO, 1.0, AZ + RANURA_Z)))
SALTA = pista((35, FONDO_HOYO), (36, (HOYO[0], HOYO[1] - 0.13, 0.62)), (37, (HOYO[0] + 0.1, HOYO[1] + 0.0, 1.12)),
              (38, suma(_sobre_cable(38), (0, 0, 0.02))))
VUELCO = pista((35, 0.0), (36, 8.0), (38, -8.0), (40, 6.0), (41, 0.0), (43, 0.0), (94, 0.0), (97, -14.0), (100, 9.0),
               (101, 3.0), (102, 6.0), (104, 6.0))
TUMBA = pista((41, 0.0), (43, -90.0), (45, -90.0), (59, 0.0))


def carta(f):
    if f <= 38:
        return SALTA(f)
    if f < SUBE_CARTA:
        return _sobre_cable(f)
    if f <= 46:
        return ENTRA(f)
    if f < 71:
        return XO, CARTA_Y, ASOMA.get(f, 2.3 if f < 59 else 3.07)
    if f <= 94:
        return FONDO_HOYO
    return CAE.get(f, suma(EN_CIRUELA, (0, 0, 0.05 if f == 101 else 0)))


def bulto(i, f):
    """Lo que engorda el eslabón `i` cuando la carta pasa por encima."""
    if not 36 <= f <= SUBE_CARTA + 1:
        return 0.0
    frente = (f - 36) / (SUBE_CARTA - 36) * cable(f)[1][-1]
    return max(0.0, 1 - abs(cable(f)[2] - i * ESLABON - frente) / 0.42)


# El marco que recorre las filas, y los discos coral.
MARCO = pista((117, FILAS[0] + 0.5), (120, FILAS[0] - 0.03), (121, FILAS[0]), (122, FILAS[0]), (125, FILAS[1] - 0.03),
              (126, FILAS[1]), (128, FILAS[1]), (129, FILAS[1] + 0.05), (131, FILAS[2] - 0.03), (132, FILAS[2]))
MARCO_Y = pista((117, -0.85), (119, -0.62), (121, -0.345))
MARCO_K = pista((117, HIDE), (120, 1.08), (121, 1.0), (128, 1.0), (131, 1.1), (133, 1.0))
MARCO_G = temblor((131, 136, 7))


def disco(inicio):
    """(altura, tamaño) del disco que sale en `inicio` del interior del armario y se para encima."""
    return (pista((inicio, AZ + 0.4), (inicio + 3, DISCO_Z + 0.09), (inicio + 5, DISCO_Z)),
            pista((inicio - 1, HIDE), (inicio + 1, 0.62), (inicio + 3, 1.14), (inicio + 5, 1.0)))


# La técnica: hacia dónde se vuelve, cabeza (cabeceo, ladeo, giro), bote y dirección de cada brazo en su cuerpo.
CUERPO_G = pista((1, -38.0), (3, -52.0), (12, -52.0), (15, -28.0), (22, -48.0), (34, -44.0), (35, -36.0), (38, -30.0),
                 (44, -54.0), (58, -54.0), (60, -40.0), (66, -48.0), (70, -48.0), (71, -44.0), (75, -56.0), (79, -40.0),
                 (90, -40.0), (92, -28.0), (104, -28.0), (105, -40.0), (109, -54.0), (128, -54.0), (132, -26.0))
CABEZA = pista((1, (0, 0, 0)), (4, (-10, 0, -24)), (11, (-10, 0, -10)), (15, (10, 0, -14)), (22, (6, 0, -22)),
               (24, (6, 0, -22)), (27, (2, 10, -22)), (31, (-12, 0, -10)), (34, (-8, 0, -10)), (35, (6, 0, -6)),
               (37, (-4, 0, -10)), (43, (4, 0, -26)), (47, (4, 0, -26)), (52, (-14, 0, -24)), (58, (-10, 0, -24)),
               (62, (-4, 14, -6)), (66, (-20, 0, -22)), (70, (-18, 0, -22)), (71, (4, 0, -18)), (75, (4, 0, -34)),
               (79, (4, 0, -6)), (85, (0, -10, -8)), (89, (6, 0, -10)), (92, (-6, 0, -8)), (94, (-6, 0, -8)),
               (96, (6, 0, 26)), (98, (6, 0, -26)), (100, (6, 0, 18)), (102, (8, 0, -8)), (105, (-4, 0, -14)),
               (109, (-14, 0, -24)), (117, (-14, 0, -24)), (121, (-10, 0, -24)), (126, (-2, 0, -24)),
               (131, (6, 0, -24)), (134, (8, 16, 4)), (136, (6, 12, 2)))
BOTE_T = pista((1, 0.0), (7, 0.0), (9, 0.07), (11, 0.0), (29, 0.0), (31, 0.12), (33, 0.0), (48, 0.0), (50, 0.06),
               (52, 0.0), (89, 0.0), (91, 0.08), (93, 0.0), (131, 0.0), (133, 0.05), (135, 0.0))
CAIDO, ARRIBA, ABIERTO = ({s: (s * x, y, z) for s in (-1, 1)} for x, y, z in ((0.2, -0.12, -1.0), (0.45, -0.3, 0.9),
                                                                                (1.0, -0.35, -0.05)))
SENALA, A_LA_CALLE = (-1.0, -0.35, 0.42), (-0.4, -1.0, -0.12)
BRAZOS = {
    -1: pista((1, CAIDO[-1]), (12, CAIDO[-1]), (15, A_LA_CALLE), (22, SENALA), (28, SENALA), (31, ARRIBA[-1]),
              (34, ARRIBA[-1]), (35, CAIDO[-1]), (38, A_LA_CALLE), (44, CAIDO[-1]), (48, CAIDO[-1]), (52, SENALA),
              (59, SENALA), (62, ABIERTO[-1]), (66, ARRIBA[-1]), (70, ARRIBA[-1]), (71, CAIDO[-1]), (75, SENALA),
              (79, A_LA_CALLE), (86, A_LA_CALLE), (91, ARRIBA[-1]), (104, ARRIBA[-1]), (105, CAIDO[-1]),
              (109, SENALA), (117, SENALA), (121, (-1.0, -0.35, 0.6)), (126, (-1.0, -0.35, 0.2)),
              (131, (-1.0, -0.35, -0.2)), (134, ABIERTO[-1])),
    1: pista((1, CAIDO[1]), (28, CAIDO[1]), (31, ARRIBA[1]), (34, ARRIBA[1]), (35, CAIDO[1]), (59, CAIDO[1]),
             (62, ABIERTO[1]), (66, CAIDO[1]), (71, CAIDO[1]), (88, CAIDO[1]), (91, ARRIBA[1]), (104, ARRIBA[1]),
             (105, CAIDO[1]), (130, CAIDO[1]), (134, ABIERTO[1])),
}


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        armario1=(XO - 0.48, AY - 0.443, AZ + ALTO + 0.03),
        armario2=(XC - 0.48, AY - 0.443, AZ + ALTO + 0.03),
        cable=(*HOYO, 0.6),
        fila=(XO - 0.24, AY + FILA_Y - 0.705, AZ + FILAS[1]),
        ata=(XO, METIDA, 0.9),
        busca=(XO, CARTA_Y, 3.12),
        yerra=(XC, METIDA, 0.9),
        hueco=(XO, AY - 0.3, AZ + FILAS[2]),
        foco=(-0.327, 0.485, 1.75),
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


def hacer_pared(e):
    """Muro de ladrillo con albardilla, y el panel azul tinta con su marco."""
    box(e, (0, MURO + 0.11, (S + 3.5) / 2), (5.2, 0.22, 3.5 - S), JUNTA, 0.02)
    for fila, z in enumerate((0.525, 0.73, 0.935, 3.405)):
        x0 = -2.55 + (0.32 if fila % 2 else 0)
        for i in range(8 if fila % 2 == 0 else 7):
            tono = LADRILLO_2 if (i * 3 + fila) % 5 == 0 else LADRILLO
            box(e, (x0 + 0.319 + i * 0.6375, MURO - 0.005, z), (0.612, 0.05, 0.18 if z < 3 else 0.13), tono, 0.014)
    box(e, (0, MURO + 0.105, 3.535), (5.3, 0.31, 0.08), ACERA, 0.022)
    box(e, (0, PANEL + 0.04, 2.2), (4.98, 0.08, 2.2), TINTA, 0.03)
    for z in (1.125, 3.275):
        box(e, (0, PANEL - 0.004, z), (4.9, 0.03, 0.04), brass(), 0.01)
    for x in (-2.43, 2.43):
        box(e, (x, PANEL - 0.007, 2.2), (0.04, 0.03, 2.1), brass(), 0.01)
        for z in (1.21, 3.19):
            cyl(e, (x - 0.012 * x, PANEL - 0.028, z), 0.03, 0.02, brass(rims), 0.006, FRONT, n=16)


def hacer_calle(e):
    """Calzada con sus juntas, acera con bordillo y la arqueta abierta, con la tapa al lado."""
    cyl(e, (0, 0, S - 0.006), 2.82, 0.012, CALLE, 0.004, n=112)
    for y in (-0.95, -1.5):
        largo = 2 * (2.74 ** 2 - y ** 2) ** 0.5
        box(e, (0, y, S + 0.001), (largo, 0.022, 0.006), CALLE_2, 0.001)
    for x, y, h in ((-1.6, -0.7, 0.46), (0.9, -0.7, 0.46), (-1.9, -1.22, 0.5), (0.55, -1.22, 0.5), (-1.35, -1.9, 0.72)):
        box(e, (x, y, S + 0.0005), (0.022, h, 0.006), CALLE_2, 0.001)
    box(e, (0, 0.47, S + 0.022), (5.06, 1.5, 0.048), ACERA, 0.014)
    box(e, (0, -0.31, S + 0.018), (5.1, 0.12, 0.052), ACERA_2, 0.016)
    for x in (-1.25, 0.0, 1.25):
        box(e, (x, 0.44, S + 0.0465), (0.018, 1.36, 0.006), ACERA_2, 0.001)
    x, y = HOYO
    cyl(e, (x, y, S + 0.006), 0.33, 0.014, ink, 0.003, n=48)
    ring(e, (x, y, S + 0.012), 0.35, 0.026, brass(rims))
    t = group("Tapa de la arqueta", e, (0.42, -2.2, S))
    cyl(t, (0, 0, 0.022), 0.33, 0.042, CALLE_2, 0.012, n=48)
    ring(t, (0, 0, 0.043), 0.26, 0.012, brass(rims))
    for k in range(3):
        box(t, (0, -0.12 + 0.12 * k, 0.045), (0.3, 0.035, 0.012), TINTA_3, 0.004)


def hacer_tabla(a, ruta):
    """Tabla marfil con tres huecos de verdad y una fila en cada uno. Devuelve las filas y la gemela iluminada."""
    t = group("Tabla", a, (0, -0.25, 0))
    box(t, (0, 0.015, 0.84), (1.0, 0.02, 1.34), CARA, 0.004)
    for x in (-0.49, 0.49):
        box(t, (x, 0, 0.84), (0.12, 0.05, 1.41), MARFIL, 0.012)
    for z in (1.5, 1.06, 0.62, 0.18):
        box(t, (0, 0.001, z), (0.88, 0.046, 0.08), MARFIL, 0.01)
    if ruta:  # dos topes de latón al fondo del tercer hueco, que se quedará vacío
        for x in (-0.3, 0.3):
            cyl(t, (x, 0.0, FILAS[2]), 0.028, 0.016, brass(), 0.004, FRONT, n=16)
    filas, luz = [], None
    for i, (z, w) in enumerate(zip(FILAS, (0.42, 0.34, 0.46))):
        g = group("Fila", a, (0, FILA_Y, z))
        cuerpo = group("Fila sin luz", g)
        box(cuerpo, Z, (0.82, 0.07, 0.32), PORCELANA, 0.02)
        if ruta and i == 1:
            luz = group("Fila con luz", g)
            box(luz, Z, (0.822, 0.072, 0.322), lit(CALIDO, 0.75), 0.02)
            visible(cuerpo, (1, 50), (71, FIN))
            visible(luz, (51, 70))
        cyl(g, (-0.27, -0.038, 0), 0.085, 0.02, CELESTE, 0.006, FRONT, n=28)
        box(g, (-0.12 + w / 2, -0.038, 0.06), (w, 0.018, 0.055), CARA, 0.006)
        box(g, (-0.12 + w * 0.36, -0.038, -0.06), (w * 0.72, 0.018, 0.045), GRIS, 0.006)
        filas.append(g)
    return filas


def hacer_puerta(a, tonos, abre):
    """Puerta con la bisagra en su origen: cuarterón, rejilla, ranura de latón, asa y forro claro por dentro."""
    cuerpo, claro, oscuro = tonos
    p = group("Puerta", a, (HOJA_X, HOJA_Y, 0))
    box(p, (0.655, 0, 0.82), (1.31, 0.05, 1.58), cuerpo, 0.02)
    box(p, (0.62, -0.026, 1.03), (0.98, 0.03, 0.98), claro, 0.012)
    box(p, (0.62, -0.036, 0.94), (0.82, 0.03, 0.62), cuerpo, 0.012)
    for k in range(3):
        box(p, (0.62, -0.042, 1.335 + 0.06 * k), (0.6, 0.016, 0.026), oscuro, 0.006)
    box(p, (0.655, -0.03, RANURA_Z), (0.76, 0.03, 0.17), brass(), 0.012)
    box(p, (0.655, -0.04, RANURA_Z), (0.64, 0.024, 0.085), ink, 0.006)
    for z in (0.66, 1.0):  # asa
        cyl(p, (1.215, -0.055, z), 0.026, 0.08, brass(), 0.006, FRONT, n=16)
    cyl(p, (1.215, -0.1, 0.83), 0.032, 0.44, brass(), 0.014, n=20)
    for z in (0.26, 1.38):
        cyl(p, (0.0, -0.012, z), 0.034, 0.2, brass(), 0.008, n=18)
        box(p, (0.075, -0.028, z), (0.11, 0.014, 0.12), brass(), 0.004)
    if abre:
        box(p, (0.655, 0.025, 0.82), (1.14, 0.014, 1.4), NIEBLA, 0.005)
        for z in (0.42, 1.22):
            box(p, (0.655, 0.03, z), (1.0, 0.014, 0.05), claro, 0.005)
    return p


def hacer_armario(e, x, tonos, abre, ruta):
    """Armario hueco con cornisa, ranura en el tejadillo y piloto. Devuelve su grupo, la puerta y las filas."""
    cuerpo, claro, oscuro = tonos
    a = group("Armario", e, (x, AY, AZ))
    for s in (-1, 1):
        box(a, (s * (ANCHO / 2 - 0.025), -FONDO / 2, ALTO / 2), (0.05, FONDO, ALTO), cuerpo, 0.014)
    box(a, (0, -0.02, ALTO / 2), (ANCHO - 0.07, 0.03, ALTO - 0.05), oscuro, 0.005)
    box(a, (0, -0.188, 0.033), (ANCHO - 0.09, 0.366, 0.054), cuerpo, 0.01)
    for y, h in ((-0.29, 0.17), (-0.056, 0.05)):
        box(a, (0, y, ALTO - 0.033), (ANCHO - 0.08, h, 0.054), cuerpo, 0.01)
    # Cornisa por delante y por los lados; el centro queda libre para la carta.
    box(a, (0, -0.41, ALTO + 0.03), (ANCHO + 0.09, 0.1, 0.07), claro, 0.02)
    for s in (-1, 1):
        box(a, (s * (ANCHO / 2 - 0.002), -0.19, ALTO + 0.028), (0.09, 0.355, 0.066), claro, 0.018)
    box(a, (0, -0.415, ALTO - 0.006), (ANCHO + 0.02, 0.07, 0.016), brass(), 0.005)
    # Piloto: zócalo de latón y cúpula, encima del tejadillo.
    p = group("Piloto", a, (0.5, -0.2, ALTO - 0.012))
    cyl(p, (0, 0, 0.045), 0.1, 0.08, brass(), 0.014, n=32)
    ball(p, (0, 0, 0.09), (0.078, 0.078, 0.1), GRIS, n=24)
    # Tubo que baja a la caja del enchufe; entra en ella lo bastante para no salirse con los botes.
    cyl(a, (0, -0.075, -0.13), 0.075, 0.3, brass(rims), 0.012, n=28)
    filas = []
    if abre:
        box(a, (0, -0.335, ALTO - 0.078), (0.92, 0.04, 0.034), lit(CALIDO, 1.3), 0.01)
        filas = hacer_tabla(a, ruta)
    return a, hacer_puerta(a, tonos, abre), p, filas


def hacer_enchufe(e, x, tonos):
    """Caja con enchufe redondo del color del armario y abrazadera de dos mitades, con el giro abajo."""
    cuerpo, claro, oscuro = tonos
    g = group("Enchufe", e, (x, 0, EZ))
    box(g, (0, 1.123, 0), (0.64, 0.264, 0.46), cuerpo, 0.035)
    cyl(g, (0, 0.972, 0), 0.222, 0.05, claro, 0.014, FRONT, n=48)
    ring(g, (0, 0.95, 0), 0.202, 0.02, brass(), rot=FRONT)
    cyl(g, (0, FONDO_E + 0.018, 0), 0.186, 0.036, ink, 0.004, FRONT, n=48)
    cyl(g, (0, FONDO_E - 0.001, 0), 0.062, 0.012, brass("#8a6a35"), 0.003, FRONT, n=24)
    for sx in (-0.265, 0.265):
        cyl(g, (sx, 0.988, 0.17), 0.028, 0.018, brass(), 0.005, FRONT, n=14)
    box(g, (0, 0.93, -0.212), (0.1, 0.16, 0.05), brass(), 0.012)
    mitades = []
    for s in (-1, 1):
        m = group("Media abrazadera", g, (0, 0.855, -0.19))
        ring(m, (0, 0, 0.19), 0.172, 0.034, brass(), a0=-s * pi / 2, a1=pi - s * pi / 2,
             rot=FRONT)
        box(m, (s * 0.036, -0.004 * s, 0.4), (0.055, 0.075, 0.09), brass(), 0.012)
        mitades.append((s, m))
    return mitades


def hacer_clavija(e):
    """Clavija redonda: el cable entra por su origen y el eje z mira al enchufe."""
    g = group("Clavija", e)
    cyl(g, (0, 0, 0.055), 0.118, 0.13, OCRE[2], 0.014, n=36, top=0.134)
    cyl(g, (0, 0, 0.215), 0.134, 0.2, OCRE[0], 0.016, n=40)
    for z in (0.15, 0.2):
        ring(g, (0, 0, z), 0.133, 0.011, OCRE[2])
    cyl(g, (0, 0, 0.335), 0.12, 0.05, brass(), 0.01, n=40)
    cyl(g, (0, 0, 0.38), 0.045, 0.07, brass(), 0.012, n=20)
    return g


def hacer_cable(e):
    """Cable ocre de eslabones rígidos, con una costilla en cada junta."""
    piezas = []
    for i in range(ESLABONES):
        g = cyl(e, Z, R_CABLE, ESLABON + 0.02, OCRE[0], 0.004, name="Eslabón", n=28)
        cyl(g, (0, 0, -ESLABON / 2), R_CABLE + 0.012, 0.055, OCRE[1] if i % 2 else OCRE[0], 0.014, n=28)
        piezas.append(g)
    return piezas


def hacer_carta(e):
    """Sobre marfil con cantoneras de latón, solapa y lacre ocre."""
    g = group("Carta", e)
    box(g, Z, (CARTA_A - 0.05, 0.036, CARTA_H), MARFIL, 0.01)
    for s in (-1, 1):
        box(g, (s * (CARTA_A / 2 - 0.02), 0, 0), (0.05, 0.046, CARTA_H - 0.008), brass(), 0.01)
    line(g, [(-0.21, -0.019, 0.165), (0, -0.019, -0.01), (0.21, -0.019, 0.165)], 0.011, MARFIL_2)
    cyl(g, (0, -0.024, 0.0), 0.062, 0.022, OCRE[0], 0.007, FRONT, n=28)
    for k, w in enumerate((0.3, 0.2)):
        box(g, (0, -0.0185, -0.1 - 0.05 * k), (w, 0.008, 0.022), GRIS, 0.002)
    return g


def hacer_marco(a):
    """Marco de latón que encuadra una fila, con una pestaña a cada lado."""
    m = group("Marco", a)
    for z in (-0.205, 0.205):
        box(m, (0, 0, z), (0.95, 0.045, 0.055), brass("#e0a848"), 0.014)
    for x in (-0.448, 0.448):
        box(m, (x, -0.002, 0), (0.056, 0.047, 0.44), brass("#e0a848"), 0.014)
        cyl(m, (x * 1.09, -0.012, 0), 0.058, 0.05, brass("#b5792f"), 0.01, FRONT, n=24)
    return m


def hacer_disco(e, nombre):
    g = group(nombre, e)
    cyl(g, Z, 0.27, 0.06, lit(coral, 0.7), 0.018, FRONT, n=56)
    ring(g, (0, -0.03, 0), 0.235, 0.014, PORCELANA, rot=FRONT)
    for k, a in enumerate((45, -45)):
        box(g, (0, -0.036 - 0.004 * k, 0), (0.3, 0.02, 0.062), PORCELANA, 0.008, (0, deg(a), 0))
    return g


def hacer_planta(e):
    m = group("Planta", e, (-2.42, -0.78, S))
    cyl(m, (0, 0, 0.14), 0.14, 0.28, BARRO, 0.025, n=32, top=0.19)
    ring(m, (0, 0, 0.27), 0.186, 0.022, BARRO)
    cyl(m, (0, 0, 0.268), 0.165, 0.02, "#6b4630", 0.004, n=28)
    mata = group("Mata", m, (0, 0, 0.27))
    for i, (giro, incl, alto) in enumerate(((10, 5, 0.42), (80, 26, 0.34), (150, 30, 0.33), (215, 24, 0.36),
                                            (285, 30, 0.31), (340, 27, 0.35))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.4), 0.014, alto * 0.8, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto * 0.86), (0.035, 0.085, 0.16), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_herramientas(e):
    """Caja de herramientas de la técnica, con asa y cierres."""
    g = group("Caja de herramientas", e, (1.35, -1.85, S), (0, 0, deg(12)))
    box(g, (0, 0, 0.115), (0.56, 0.28, 0.22), TINTA, 0.03)
    box(g, (0, 0, 0.246), (0.58, 0.3, 0.05), TINTA_2, 0.018)
    for x in (-0.16, 0.16):
        box(g, (x, -0.148, 0.205), (0.07, 0.02, 0.09), brass(), 0.006)
        cyl(g, (x, 0, 0.3), 0.018, 0.08, brass(rims), 0.004, n=14)
    cyl(g, (0, 0, 0.345), 0.026, 0.4, MARFIL, 0.01, (0, pi / 2, 0), n=18)


def hacer_tecnica(e):
    """La técnica del operador: mono azul tinta, casco marfil y cinturón de latón."""
    raiz = group("Técnica", e)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.27), 0.086, 0.44, TINTA, 0.03, n=28, top=0.1)
        cyl(c, (s * 0.1, 0, 0.17), 0.095, 0.04, brass(rims), 0.008, n=28)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.09), ink, 0.035)
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.08, TINTA_2)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, TINTA, 0.02, n=28, top=0.074)
        cyl(b, (0, 0, -0.35), 0.068, 0.035, brass(rims), 0.008, n=28)
        ball(b, (0, 0, -0.43), 0.07, PIEL)
        graba(b, GIRO, lambda f, s=s: apunta(BRAZOS[s](f)))
    cyl(c, (0, 0, 0.68), 0.22, 0.46, TINTA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.485), 0.226, 0.05, CARA, 0.012)
    box(c, (0, -0.226, 0.485), (0.08, 0.02, 0.055), brass(), 0.008)
    for s in (-1, 1):
        box(c, (s * 0.09, -0.194, 0.72), (0.045, 0.03, 0.34), TINTA_2, 0.01, (deg(5), 0, 0))
    ring(c, (0, 0, 0.9), 0.1, 0.026, MARFIL)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.13), (0.207, 0.17, 0.2), PELO)
    ball(n, (0, 0.2, 0.0), (0.085, 0.07, 0.12), PELO, n=18)
    ball(n, (0, 0.015, 0.235), (0.232, 0.226, 0.17), MARFIL, n=32)
    cyl(n, (0, -0.02, 0.228), 0.252, 0.026, MARFIL, 0.01, n=48)
    box(n, (0, 0.015, 0.395), (0.06, 0.3, 0.035), MARFIL_2, 0.014)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.13), (0.021, 0.013, 0.029), ink, n=14)
    graba(raiz, "location", lambda f: (*TECNICA, S + BOTE_T(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(CUERPO_G(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in CABEZA(f)))


# Montaje ---------------------------------------------------------------------------------------------


def anima_armarios(e):
    grupos = []
    for i, (x, tonos) in enumerate(zip(ARMARIOS, (OCRE, CIRUELA, PETROLEO))):
        a, puerta, piloto, filas = hacer_armario(e, x, tonos, i < 2, i == 0)
        graba(a, "location", lambda f, i=i, x=x: (x, AY, AZ + SALTO[i](f)))
        graba(a, "scale", lambda f, i=i: (1.4 - 0.4 * APLASTA[i](f), 1, APLASTA[i](f)))
        graba(a, GIRO, lambda f, i=i: (0, deg(SACUDE[i](f)), 0))
        graba(puerta, GIRO, lambda f, i=i: (0, 0, -deg(PUERTAS[i].get(f, 0.0))))
        mal = {0: [(131, 138)], 1: [(90, 104)]}.get(i, [])
        bien = {0: [(PILOTO[0], 130)], 1: [(PILOTO[1], 89), (105, FIN)]}.get(i, [(PILOTO[i], FIN)])
        for nombre, color, tramos in (("Piloto encendido", mint, bien), ("Piloto de fallo", coral, mal)):
            if tramos:
                luz = group(nombre, piloto, (0, 0, 0.092))
                ball(luz, Z, (0.09, 0.09, 0.112), lit(color, 1.7), n=24)
                visible(luz, *tramos)
        for s, mitad in hacer_enchufe(e, x, tonos):
            graba(mitad, GIRO, lambda f, i=i, s=s: (0, deg(s * ABRAZA[i](f)), 0))
        grupos.append((a, filas))
    return grupos


def anima_filas(a, filas):
    """La segunda fila del ocre sale sobre dos varillas; en `hueco` falta la tercera y las otras saltan con el marco."""
    primera, segunda, tercera = filas
    respingo = [pista((g - 1, 0.0), (g + 1, 0.07), (g + 4, 0.0)) for g in (120, 125)]
    graba(primera, "location", lambda f: (0, FILA_Y, FILAS[0] + respingo[0](f) * 0.3))
    graba(segunda, "location", lambda f: (0, FILA_Y - FILA_SALE(f), FILAS[1] + respingo[1](f) * 0.3))
    graba(segunda, "scale", lambda f: (FILA_K(f),) * 3)
    visible(tercera, (1, 104))
    for x in (-0.3, 0.3):
        v = group("Varilla", a, (x, FILA_Y + 0.02, FILAS[1]))
        cyl(v, (0, -0.5, 0), 0.022, 1.0, brass(), 0.004, FRONT, n=14)
        graba(v, "scale", lambda f: (1, max(0.02, FILA_SALE(f)), 1))
    ve = group("Marco a la vista", a)
    m = hacer_marco(ve)
    graba(m, "location", lambda f: (0, MARCO_Y(f), MARCO(f)))
    graba(m, "scale", lambda f: (MARCO_K(f),) * 3)
    graba(m, GIRO, lambda f: (0, deg(MARCO_G(f)), 0))


def anima_cable(e):
    for i, g in enumerate(hacer_cable(e)):
        graba(g, "location", lambda f, i=i: mezcla(*eslabon(i, f), 0.5))
        graba(g, GIRO, lambda f, i=i: eje(tuple(q - p for p, q in zip(*eslabon(i, f)))))
        graba(g, "scale", lambda f, i=i: (1 + 0.32 * bulto(i, f),) * 2 + (1,))
    c = hacer_clavija(e)
    graba(c, "location", lambda f: en_cable(cable(f)[2], f))
    graba(c, GIRO, lambda f: eje(rumbo_clavija(f)))
    # Rayitas alrededor del enchufe con cada golpe de la abrazadera.
    for x, tramo in ((XO, (31, 32)), (XC, (91, 92))):
        g = group("Golpe", e, (x, 0.9, EZ))
        for a in (28, 58, 122, 152, 212, 328):
            q, r = cos(deg(a)), sin(deg(a))
            box(g, (0.5 * q, 0, 0.44 * r), (0.17, 0.03, 0.045), lit(CALIDO, 1.0), 0.012, (0, -deg(a), 0))
        visible(g, tramo)


def anima_carta(e):
    ve = group("Carta a la vista", e)
    g = hacer_carta(ve)
    graba(g, "location", carta)
    graba(g, GIRO, lambda f: (deg(TUMBA(f)), deg(VUELCO(f)) if f < 46 or f > 93 else 0, 0))
    visible(ve, (35, 45), (59, 70), (94, 104))


def anima_discos(e, giro):
    for nombre, x, inicio, ultima in (("Disco del ciruela", XC, 98, 104), ("Disco del hueco", XO, 131, 138)):
        g = hacer_disco(e, nombre)
        g.rotation_euler = (0, 0, deg(giro))
        alto, talla = disco(inicio)
        graba(g, "location", lambda f, x=x, alto=alto: (x, 0.58, alto(f)))
        graba(g, "scale", lambda f, k=talla, a=inicio, b=ultima: (k(f) if a <= f <= b else HIDE,) * 3)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_calle(e)
    hacer_pared(e)
    grupos = anima_armarios(e)
    anima_filas(*grupos[0])
    anima_cable(e)
    anima_carta(e)
    anima_discos(e, cfg.get("angle", CAMERA[2]) - ESC)
    mata = hacer_planta(e)
    mece = temblor((3, 11, 7), (13, 21, 6), (29, 34, 8), (36, 44, 6), (48, 57, 10), (59, 67, 7), (74, 80, 7),
                   (89, 93, 8), (96, 102, 7), (106, 115, 10), (120, 127, 6), (131, 136, 8))
    graba(mata, GIRO, lambda f: (deg(0.5 * mece(f)), deg(mece(f)), 0))
    hacer_herramientas(e)
    hacer_tecnica(e)
    return dict(ACCIONES)
