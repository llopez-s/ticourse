"""La estantería de las copias: de no hacerlas, a hacerlas de memoria, a tenerlas escritas y probarlas.

Una estantería enorme de madera clara, con tres baldas y nueve huecos para las cajas azules de copia. A la derecha, una
mesa con el equipo que las graba y, detrás, un atril. La técnica lleva chaleco ocre; el compañero, jersey verde.

- `suelta`: el compañero se rasca la cabeza, se acuerda, corre a la mesa y tira una caja, que cae torcida.
- `memoria`: la técnica lanza seis cajas por encima del hombro, sin mirar; se hincha un bocadillo con cinco cuentas.
- `escrito`: el bocadillo se encoge y cae en el atril hecho tablilla; ella se aparta, él la lee y coloca dos más.
- `prueba`: una caja baja a la mesa y se abre; su disco encaja en el equipo, la pantalla se enciende y sube un visto.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  suelta    1 se rasca la cabeza y mira la estantería vacía                                    reposo 9-10
           11 da un salto al acordarse (arriba en 14) y corre a la mesa                        reposo 20-21
           22 coge una caja y la tira (golpea en 26); la estantería se cimbrea                 reposo 29-32
  memoria  33 tres cajas en cadena, a la balda de arriba (golpean en 39, 42 y 45)              reposo 45-46
           46 otras tres, a la del medio (50, 53 y 56)                                         reposo 57
           57 se vuelve, se lleva la mano a la barbilla y se hincha el bocadillo               reposo 64-66
  escrito  67 el bocadillo se encoge y cae hecho tablilla (golpea en 77); ella se va           reposo 80-81
           81 el compañero corre hasta la mesa y la lee                                        reposo 88
           89 coloca dos cajas más en la balda de abajo (golpean en 93 y 96)                   reposo 98-100
  prueba  101 una caja sale de su hueco y baja en arco a la mesa (109); el compañero se acerca reposo 112-113
          114 él la abre, el disco sale, gira y encaja en el equipo (121)                         reposo 122-123
          123 se enciende la pantalla (124), sube el visto y los dos lo celebran               reposo 129-132

La escena está girada `ESC` grados: la cámara ve la estantería desde 12 grados a su derecha.
"""

from bisect import bisect_right
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.4, 28, 16)
ACCIONES = dict(suelta=[1, 32], memoria=[33, 66], escrito=[67, 100], prueba=[101, 132])
# El salto; las cajas en lo alto; el bocadillo pasado de tamaño, encogiéndose y la tablilla arriba; el visto pasado.
EXTREMOS = [14, 24, 37, 51, 62, 69, 73, 106, 118, 128]
# El bocadillo, hinchado; la tablilla, en el atril; cada caja, en su hueco; el disco, en el equipo.
LATE_ANCHORS = {"bocadillo": 64, "tablilla": 80, "suelta": 29, "memoria": 40, "escrito": 94, "prueba": 122}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "estante": (-1.4603, 0.195, 2.91),  # la cornisa, a la izquierda (siempre)
    "mesa": (2.1063, -0.634, 0.93),  # el canto del tablero (siempre)
    "bocadillo": (1.6258, 0.5702, 3.04),  # el bocadillo hinchado, por encima de las cuentas (64-67)
    "tablilla": (1.3451, 1.1139, 1.96),  # la hoja, en el atril (80-132)
    "suelta": (-0.9084, 0.4469, 1.584),  # la caja torcida, en el hueco del centro (29-32)
    "memoria": (-1.7543, 0.2044, 2.27),  # la primera caja, arriba a la izquierda (40-132)
    "escrito": (-1.7543, 0.2044, 0.75),  # la primera de las dos nuevas, abajo a la izquierda (94-132)
    "prueba": (2.4894, -0.4097, 1.28),  # el muelle del equipo (siempre); con el disco dentro, 122-132
    "foco": (0.5133, 0.4593, 1.55),  # entre la estantería y la mesa
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["prueba"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 16  # giro de la escena en el mundo; la cámara queda 12 grados a su derecha

MADERA, MADERA_2, MADERA_3 = "#e8cb9a", "#d3aa70", "#a97c49"
AZUL, AZUL_2, AZUL_3 = "#3f6fb5", "#5f8fd0", "#2b4f88"
MARFIL, CREMA = "#f7efdc", "#efe3cb"
OCRE, OCRE_2 = "#d09a35", "#a87620"
BOTELLA, BOTELLA_2 = "#1f5e49", "#2f7a60"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"
TELA = "#c3ccd6"

# Estantería: centro, ancho, fondo y nueve huecos (columna 0-2, balda 0-2 de abajo arriba).
EX, EY, EA, EF = -0.8, 0.95, 2.6, 0.62
PASO, BALDA0 = 0.76, S + 0.22
CIMA = BALDA0 + 3 * PASO
# Caja de copia: ancho, fondo y alto. Mesa, con el tablero en TABLERO.
CA, CF, CH = 0.56, 0.42, 0.32
MX, MY, MA, MF, TABLERO = 1.97, -0.72, 1.32, 0.94, S + 0.62
MONTON = 1.63
EQUIPO = (2.28, -0.72, TABLERO)
MUELLE = (0.0, -0.3, 0.3)  # donde encaja el disco, en el equipo
ATRIL, REPISA = (1.6, 0.8), S + 0.98
NUBE_ = (1.72, 0.3, 2.84)
VISTO = (1.86, -0.45, 3.02)
TALLA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
T, C0, L0 = (0.98, -0.35), (-0.35, -1.62), (-2.2, -0.85)  # junto a la mesa; delante; a la izquierda


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def serie(inicial, *tramos):
    """Función de la pose: el último valor que han escrito los gestos, cada uno una lista [(pose, valor)]."""
    claves = {f: v for tramo in tramos for f, v in tramo}
    poses = sorted(claves)

    def valor(f):
        i = bisect_right(poses, f)
        return claves[poses[i - 1]] if i else inicial
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Papel:
    """Lo que hace una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo. `inclina` echa el cuerpo adelante (+) o atrás (-) desde los pies."""

    def __init__(self, nombre, tramos, cuerpo, rumbo, cabeza, manos, anda=(), sube=((1, 0.0),), inclina=((1, 0.0),)):
        self.nombre, self.tramos, self.anda, self.manos = nombre, tramos, anda, manos
        self.cuerpo, self.rumbo, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*cabeza)
        self.sube, self.inclina = pista(*sube), pista(*inclina)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 30 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        dy, dz = gira((dy, p[2] - self.suelo(f)), -self.inclina(f))
        return dx / TALLA, dy / TALLA, dz / TALLA

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dy, dz = gira((p[1] * TALLA, p[2] * TALLA), self.inclina(f))
        dx, dy = gira((p[0] * TALLA, dy), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + dz

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f < b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] or f == a[0] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.62 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)

def hueco(c, b):
    """Punto de apoyo de una caja en su hueco."""
    return EX + (c - 1) * 0.83, EY - 0.06, BALDA0 + b * PASO


# Lo que tiembla: la estantería, con cada caja que llega o sale.
GOLPES = (26, 39, 42, 45, 50, 53, 56, 93, 96, 104)
TEMBLOR = serie(0.0, *([(f + i, g) for i, g in enumerate((1.3, -0.9, 0.5, 0.0))] for f in GOLPES))


def con_estante(p, f):
    """Un punto de la estantería, que se cimbrea desde su base."""
    a = deg(TEMBLOR(f))
    x, z = p[0] - EX, p[2] - S
    return EX + x * cos(a) + z * sin(a), p[1], S - x * sin(a) + z * cos(a)


# Los lanzamientos: por encima del hombro, desde el montón de la mesa hasta su hueco.
def monton(i, n):
    """Sitio de la caja `i` de un montón de `n`, de arriba abajo."""
    if n < 3:
        return MONTON, -0.7, TABLERO + (n - 1 - i) * (CH + 0.045)
    return MONTON, (-0.95, -0.49)[i % 2], TABLERO + (n // 2 - 1 - i // 2) * (CH + 0.045)


def tiro(f, origen, destino, lado):
    """[(pose, sitio)]: del montón (f) a lo alto, junto a la cabeza (f+2), y al hueco (f+4)."""
    alto = T[0] - 0.14, T[1] + lado * 0.46, S + 1.84
    ante = destino[0], EY - 0.72, destino[2] + 0.2
    return [(f, origen), (f + 1, (1.3, (origen[1] + alto[1]) / 2, S + 1.72)), (f + 2, alto), (f + 3, ante),
            (f + 4, destino)]


# Caja: (montón de salida, pose en que aparece, pose en que se coge, hueco, mano).
MEMORIA = [(35 + 3 * i if i < 3 else 46 + 3 * (i - 3), (i % 3, 2 - i // 3), (-1, 1)[i % 2]) for i in range(6)]
ESCRITO = [(89, (0, 0), -1), (92, (2, 0), 1)]
TORCIDA = suma(hueco(1, 1), (0.05, 0.0, 0.074))
BAJA = valores_lanza(104, 109, suma(hueco(2, 1), (0, -0.62, 0.02)), (MONTON, -0.7, TABLERO), 0.62)


def camino(i):
    """Dónde está la caja `i` en cada pose. La 5 es la que se prueba."""
    if i < 6:
        f, h, lado = MEMORIA[i]
        tramos = [[(33, monton(i, 6))], tiro(f, monton(i, 6), hueco(*h), lado)]
    else:
        f, h, lado = ESCRITO[i - 6]
        tramos = [[(33, monton(i - 6, 2))], tiro(f, monton(i - 6, 2), hueco(*h), lado)]
    if i == 0:
        tramos.append(tiro(22, monton(0, 1), TORCIDA, -1))
    if i == 5:
        casa = hueco(*h)
        tramos.append([(101, casa), (102, suma(casa, (0, 0.05, 0))), (103, suma(casa, (0, -0.3, 0.02))), *BAJA])
    ruta = serie(monton(0, 1), *tramos)

    def valor(p):
        q = ruta(p)
        return con_estante(q, p) if q[1] > EY - 0.2 else q
    return valor


CAMINOS = [camino(i) for i in range(8)]
_MANO = pista((0, (-CA / 2 - 0.03, 0.0, 0.16)), (1, (-0.2, 0.0, -0.05)), (2, (0.02, 0.0, -0.07)))


def coge(i, f):
    """La mano que lleva la caja `i`, cogida en la pose `f` y suelta en `f + 2`."""
    return lambda p: suma(CAMINOS[i](min(p, f + 2)), _MANO(p - f))


ABRE = pista((114, 0.0), (118, -118.0), (120, -108.0))


def _tapa(p):
    """La mano que abre la caja de la mesa, en el canto de la tapa."""
    y, z = gira((-CF - 0.05, 0.05), ABRE(min(p, 117)))
    return MONTON - 0.16, -0.7 + CF / 2 + y, TABLERO + 0.235 + z


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
LISTA = {s: (s * 0.27, -0.34, 0.8) for s in (-1, 1)}  # la mano, delante, a punto


def manos_de_tiro(lado, tiros):
    """Filas de una mano que encadena tiros [(pose, caja)]."""
    filas = []
    for f, i in tiros:
        m = coge(i, f)
        filas += [(f, "e", m), (f + 2, "e", m), (f + 4, "c", (lado * 0.3, -0.24, 0.98))]
    return filas


def tira(lado, tramo):
    return [(f, i) for i, (f, _, s) in enumerate(MEMORIA + ESCRITO) if s == lado and tramo[0] <= f <= tramo[1]]


TECNICA = Papel(
    "Técnica", ((33, 132),),
    cuerpo=((33, T), (68, T), (72, (0.1, -0.72)), (79, L0), (132, L0)),
    rumbo=((33, 60), (35, 78), (37, 100), (38, 80), (40, 104), (41, 80), (43, 100), (45, 74), (46, 78), (48, 104),
           (49, 80), (51, 100), (52, 80), (54, 104), (56, 74), (57, 74), (61, 24), (68, 24), (70, -66), (77, -78),
           (80, 32), (100, 32), (101, 40), (132, 40)),
    cabeza=((33, (0, 0, -20)), (35, (12, 0, 0)), (37, (-8, 0, 0)), (38, (12, 0, 0)), (40, (-8, 0, 0)),
            (41, (12, 0, 0)), (43, (-8, 0, 0)), (45, (4, 0, -24)), (46, (12, 0, 0)), (48, (-8, 0, 0)),
            (49, (12, 0, 0)), (51, (-8, 0, 0)), (52, (12, 0, 0)), (54, (-8, 0, 0)), (56, (0, 0, -10)),
            (59, (6, 0, 0)), (63, (-20, 10, 16)), (69, (-20, 10, 16)), (72, (0, 0, 0)), (80, (-4, 0, 22)),
            (88, (-4, 0, 22)), (93, (4, 0, 34)), (100, (0, 0, 14)), (101, (0, 0, 0)), (105, (-14, 0, 26)),
            (110, (4, 0, 34)), (123, (0, 0, 34)), (127, (-16, 0, 26)), (132, (-16, 0, 26))),
    anda=((69, 79),),
    sube=((33, 0.0), (35, -0.03), (37, 0.05), (38, -0.03), (40, 0.05), (41, -0.03), (43, 0.05), (45, 0.0), (46, -0.03),
          (48, 0.05), (49, -0.03), (51, 0.05), (52, -0.03), (54, 0.05), (56, 0.0), (123, 0.0), (124, -0.06), (126, 0.2),
          (128, 0.0)),
    manos={
        -1: [(33, "c", LISTA[-1]), *manos_de_tiro(-1, tira(-1, (33, 66))), (59, "c", CAIDA[-1]), (123, "c", CAIDA[-1]),
             (126, "c", (-0.42, -0.1, 1.28)), (132, "c", (-0.4, -0.12, 1.2))],
        1: [(33, "c", LISTA[1]), *manos_de_tiro(1, tira(1, (33, 66))), (59, "c", (0.26, -0.3, 0.8)),
            (62, "c", (0.09, -0.24, 0.98)), (68, "c", (0.09, -0.24, 0.98)), (71, "c", CAIDA[1]), (101, "c", CAIDA[1]),
            (104, "c", (0.5, -0.36, 1.05)), (109, "c", (0.5, -0.36, 0.86)), (112, "c", CAIDA[1]), (123, "c", CAIDA[1]),
            (126, "c", (0.42, -0.1, 1.28)), (132, "c", (0.4, -0.12, 1.2))],
    },
)

COMPANERO = Papel(
    "Compañero", ((1, 32), (67, 132)),
    cuerpo=((1, C0), (15, C0), (20, T), (32, T), (67, C0), (81, C0), (86, T), (100, T), (101, C0), (106, C0), (112, T),
            (122, T), (124, (0.86, -0.4)), (132, (0.86, -0.4))),
    rumbo=((1, 14), (3, 14), (8, -138), (11, -138), (14, 20), (18, 60), (22, 78), (24, 100), (28, 30), (32, 30),
           (67, 24), (81, 40), (84, 60), (87, 128), (88, 128), (89, 78), (91, 100), (92, 78), (94, 104), (97, 34),
           (100, 34),
           (101, 20), (105, 40), (108, 60), (112, 76), (122, 76), (125, 24), (132, 24)),
    cabeza=((1, (6, 12, 0)), (4, (8, -14, 0)), (8, (-8, 8, -10)), (11, (-8, 8, -10)), (14, (-14, 0, 0)),
            (17, (4, 0, 0)), (22, (12, 0, 0)), (24, (-8, 0, 0)), (28, (4, 0, -34)), (32, (4, 0, -34)),
            (67, (-14, 0, 24)),
            (71, (-16, 0, 26)), (77, (-2, 0, 22)), (81, (0, 0, 10)), (86, (-12, 0, 6)), (88, (0, 0, 10)),
            (89, (12, 0, 0)), (91, (-8, 0, 0)), (92, (12, 0, 0)), (94, (-8, 0, 0)), (97, (4, 0, -14)),
            (100, (4, 0, -14)),
            (101, (0, 0, 10)), (105, (-14, 0, 20)), (109, (-4, 0, 0)), (112, (12, 0, 0)), (117, (-6, 0, -6)),
            (121, (6, 0, -8)), (124, (0, 0, 10)), (127, (-16, 0, 14)), (132, (-16, 0, 14))),
    anda=((15, 20), (81, 86), (106, 112)),
    sube=((1, 0.0), (11, 0.0), (12, -0.08), (14, 0.36), (16, 0.0), (22, -0.03), (24, 0.05), (26, 0.0), (77, 0.0),
          (78, 0.09), (80, 0.0), (89, -0.03), (91, 0.05), (92, -0.03), (94, 0.05), (96, 0.0), (125, 0.0), (126, -0.06),
          (128, 0.16), (130, 0.0)),
    manos={
        -1: [(1, "c", CAIDA[-1]), (12, "c", CAIDA[-1]), (14, "c", (-0.46, -0.14, 1.2)), (17, "c", CAIDA[-1]),
             (20, "c", LISTA[-1]), *manos_de_tiro(-1, [(22, 0)]), (28, "c", (-0.5, -0.3, 0.86)),
             (32, "c", (-0.5, -0.3, 0.86)), (67, "c", CAIDA[-1]), (86, "c", CAIDA[-1]), (88, "c", LISTA[-1]),
             *manos_de_tiro(-1, tira(-1, (67, 100))), (97, "c", CAIDA[-1]), (100, "c", CAIDA[-1]),
             (101, "c", CAIDA[-1]), (111, "c", LISTA[-1]), (114, "e", _tapa), (117, "e", _tapa),
             (120, "c", LISTA[-1]), (124, "c", CAIDA[-1]), (128, "c", (-0.36, -0.12, 0.5)),
             (132, "c", (-0.36, -0.12, 0.5))],
        1: [(1, "c", (0.3, -0.06, 1.2)), (2, "c", (0.25, -0.1, 1.3)), (3, "c", (0.31, -0.06, 1.18)),
            (4, "c", (0.25, -0.1, 1.3)), (5, "c", (0.31, -0.06, 1.18)), (6, "c", (0.25, -0.1, 1.3)),
            (7, "c", (0.31, -0.06, 1.18)), (8, "c", (0.27, -0.08, 1.26)), (11, "c", (0.27, -0.08, 1.26)),
            (12, "c", CAIDA[1]), (14, "c", (0.4, -0.14, 1.32)), (17, "c", CAIDA[1]), (25, "c", CAIDA[1]),
            (28, "c", (0.5, -0.3, 0.86)), (32, "c", (0.5, -0.3, 0.86)), (67, "c", CAIDA[1]), (86, "c", CAIDA[1]),
            (87, "c", (0.2, -0.4, 1.0)), (90, "c", LISTA[1]), *manos_de_tiro(1, tira(1, (67, 100))),
            (98, "c", CAIDA[1]), (100, "c", CAIDA[1]), (101, "c", CAIDA[1]), (125, "c", CAIDA[1]),
            (128, "c", (0.4, -0.36, 1.16)), (132, "c", (0.4, -0.36, 1.1))],
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    def frente(c, b):
        return suma(hueco(c, b), (0, -CF / 2, 0.17))
    escena = dict(
        estante=(EX - 0.55, EY - EF / 2 - 0.05, CIMA + 0.05),
        mesa=(MX - 0.12, MY - MF / 2, TABLERO - 0.05),
        bocadillo=(NUBE_[0], NUBE_[1] - 0.2, NUBE_[2] + 0.2),
        tablilla=(ATRIL[0], ATRIL[1] - 0.1, REPISA + 0.62),
        suelta=suma(TORCIDA, (0, -CF / 2, 0.17)),
        memoria=frente(0, 2),
        escrito=frente(0, 0),
        prueba=suma(EQUIPO, suma(MUELLE, (0, -0.06, 0))),
        foco=(0.62, 0.3, 1.55),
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


# Personas --------------------------------------------------------------------------------------------


def hacer_persona(escena, papel, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su papel. `extra(cuerpo, cabeza)` le pone la ropa y el peinado."""
    ve = group(papel.nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, TALLA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * papel.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, torso, 0.01)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.198, 0.0, 0.14), (0.028, 0.04, 0.05), piel)
    extra(c, n)
    graba(raiz, "location", lambda f: (*papel.cuerpo(f), papel.suelo(f)))
    graba(c, "rotation_euler", lambda f: (deg(papel.inclina(f)), 0, deg(papel.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    visible(ve, *papel.tramos)

def vestir_tecnica(c, n):
    """Cuello de la camisa, chaleco con cremallera y bolsillos, y moño."""
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), MARFIL, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.1, -0.2, 0.58), (0.11, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.465), 0.225, 0.05, OCRE_2, 0.012)
    ball(n, (0, 0.1, 0.42), (0.11, 0.11, 0.1), "#5a3425", n=20)
    ring(n, (0, 0.09, 0.35), 0.075, 0.018, OCRE)


def vestir_companero(c, n):
    """Jersey con cuello y cintura de punto."""
    ring(c, (0, 0, 0.905), 0.1, 0.03, BOTELLA_2)
    cyl(c, (0, 0, 0.47), 0.226, 0.07, BOTELLA_2, 0.02)
    for z in (0.6, 0.68):
        ring(c, (0, 0, z), 0.217 - (z - 0.6) * 0.09, 0.011, BOTELLA_2)
    ball(n, (0, -0.05, 0.33), (0.15, 0.13, 0.07), "#332435", n=18)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_estante(escena):
    """Estantería con zócalo, trasera de lamas, baldas de canto claro, dos montantes y cornisa. Origen en su base."""
    g = group("Estantería", escena, (EX, EY, S))
    alto = CIMA - S
    box(g, (0, 0, 0.09), (EA + 0.06, EF + 0.04, 0.18), MADERA_2, 0.025)
    for i in range(8):
        box(g, (-EA / 2 + 0.17 + i * 0.323, EF / 2 - 0.03, alto / 2 + 0.05), (0.315, 0.04, alto - 0.1),
            MADERA_2 if i % 2 else "#cba268", 0.01)
    for x in (-1.265, 1.265):
        box(g, (x, 0, alto / 2 + 0.04), (0.075, EF, alto - 0.02), MADERA, 0.02)
    for x in (-0.415, 0.415):
        box(g, (x, 0.02, alto / 2 + 0.06), (0.05, EF - 0.06, alto - 0.12), MADERA, 0.014)
    for b in range(4):
        z = BALDA0 - S + b * PASO - 0.03
        box(g, (0, 0, z), (EA - 0.05, EF - 0.02, 0.06), MADERA, 0.014)
        box(g, (0, -EF / 2 - 0.004, z), (EA - 0.1, 0.022, 0.034), CREMA, 0.008)
        for x in (-1.265, 1.265):  # tacos de latón
            cyl(g, (x, -EF / 2 - 0.006, z), 0.022, 0.016, brass(), 0.004, FRONT, n=16)
    box(g, (0, -0.02, alto + 0.05), (EA + 0.16, EF + 0.12, 0.1), MADERA, 0.03)
    box(g, (0, -0.02, alto + 0.11), (EA + 0.04, EF, 0.03), MADERA_2, 0.01)
    # Encima: una cesta, dos cajones de cartón y una hiedra que cuelga.
    z = alto + 0.125
    cyl(g, (-0.78, 0, z + 0.14), 0.24, 0.28, MADERA_2, 0.04, top=0.3)
    for i in range(3):
        ring(g, (-0.78, 0, z + 0.07 + i * 0.08), 0.265 + i * 0.016, 0.017, MADERA_3)
    for x, dz, h, r in ((-0.86, 0.36, 0.3, 14), (-0.7, 0.34, 0.24, -12)):
        cyl(g, (x, 0, z + dz), 0.05, h, CREMA if r > 0 else CELESTE, 0.012, (0, deg(-r), 0), n=20)
    box(g, (0.0, 0.02, z + 0.13), (0.58, 0.42, 0.26), CREMA, 0.025, (0, 0, deg(6)))
    box(g, (0.0, 0.02, z + 0.29), (0.42, 0.36, 0.06), AZUL_3, 0.015, (0, 0, deg(-7)))
    mata = group("Hiedra", g, (0.86, -0.04, z))
    cyl(mata, (0, 0, 0.12), 0.14, 0.24, BARRO, 0.025, top=0.19)
    ring(mata, (0, 0, 0.23), 0.185, 0.022, BARRO)
    for i, (x, y, dz, r) in enumerate(((0, 0, 0.36, 0.17), (-0.15, -0.05, 0.3, 0.13), (0.16, -0.02, 0.31, 0.14),
                                       (0.05, -0.17, 0.26, 0.11), (0.24, -0.16, 0.14, 0.09), (0.28, -0.2, 0.0, 0.08),
                                       (0.3, -0.21, -0.14, 0.065))):
        ball(mata, (x, y, dz), (r, r * 0.9, r * 0.8), HOJA_2 if i % 2 else HOJA, n=16)
    return g, mata


def hacer_telarana(g):
    """Telaraña grande en la esquina de arriba a la izquierda, con su araña colgada de un hilo."""
    t = group("Telaraña", g, (-1.225, -EF / 2 + 0.02, CIMA - S - 0.065))
    radios = [(cos(deg(a)), -sin(deg(a))) for a in (3, 24, 45, 66, 87)]
    largos = (0.76, 0.66, 0.62, 0.62, 0.62)
    for (x, z), r in zip(radios, largos):
        line(t, [(0, 0, 0), (x * r, 0, z * r)], 0.0085, TELA)
    for k in (0.32, 0.56, 0.8):
        line(t, [(x * r * k, 0, z * r * k) for (x, z), r in zip(radios, largos)], 0.0075, TELA)
    a = group("Araña", t, (0.44, -0.03, -0.27))
    line(a, [Z, (0, 0, -0.44)], 0.007, TELA)
    ball(a, (0, 0, -0.5), (0.075, 0.07, 0.085), ink, n=18)
    ball(a, (0, -0.02, -0.4), 0.045, ink, n=16)
    for s in (-1, 1):
        for i in range(3):
            line(a, [(0, 0, -0.47), (s * 0.1, -0.02, -0.4 - i * 0.05), (s * 0.14, -0.02, -0.5 - i * 0.05)], 0.009, ink)
    return t, a


def hacer_caja(escena, i):
    """Caja de copia: cuerpo azul, ventana con su disco de latón, cierre, tapa con bisagra y asa clara."""
    g = group("Caja", escena)
    box(g, (0, 0, 0.115), (CA, CF, 0.23), AZUL, 0.03)
    box(g, (0, 0, 0.225), (CA - 0.05, CF - 0.05, 0.02), AZUL_3, 0.005)
    box(g, (0, -CF / 2 - 0.002, 0.11), (0.27, 0.02, 0.17), PORCELANA, 0.008)
    cyl(g, (0, -CF / 2 - 0.013, 0.11), 0.068, 0.016, brass(), 0.004, FRONT, n=32)
    cyl(g, (0, -CF / 2 - 0.022, 0.11), 0.02, 0.01, AZUL_3, 0.003, FRONT, n=16)
    t = group("Tapa", g, (0, CF / 2, 0.235))
    box(t, (0, -CF / 2, 0.042), (CA + 0.02, CF + 0.02, 0.085), AZUL_2, 0.03)
    line(t, [(-0.13, -CF / 2, 0.075), (-0.12, -CF / 2, 0.14), (0.12, -CF / 2, 0.14), (0.13, -CF / 2, 0.075)], 0.02,
         PORCELANA)
    for x in (-0.2, 0.2):
        box(t, (x, -CF - 0.012, 0.012), (0.05, 0.018, 0.075), brass(), 0.006)
    return g, t


def hacer_disco(par):
    """Disco de latón con surcos y centro celeste, de cara a -y."""
    cyl(par, Z, 0.19, 0.035, brass(), 0.01, FRONT, n=56)
    for r in (0.1, 0.145):
        ring(par, (0, -0.018, 0), r, 0.006, "#a8712c", rot=FRONT)
    cyl(par, (0, -0.016, 0), 0.062, 0.012, CELESTE, 0.004, FRONT, n=32)
    cyl(par, (0, -0.02, 0), 0.02, 0.014, ink, 0.003, FRONT, n=16)
    box(par, (0.0, -0.019, 0.125), (0.035, 0.008, 0.05), MARFIL, 0.003)


def hacer_mesa(escena):
    """Mesa de madera clara con cajón. Devuelve el grupo, con el origen en el centro del tablero."""
    g = group("Mesa", escena, (MX, MY, TABLERO))
    box(g, (0, 0, -0.035), (MA, MF, 0.07), MADERA, 0.025)
    box(g, (0, 0, -0.12), (MA - 0.16, MF - 0.16, 0.12), MADERA_2, 0.02)
    box(g, (-0.05, -MF / 2 + 0.075, -0.12), (0.5, 0.03, 0.09), CREMA, 0.01)
    cyl(g, (-0.05, -MF / 2 + 0.05, -0.12), 0.024, 0.04, brass(), 0.006, FRONT, n=16)
    alto = TABLERO - S
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * (MA / 2 - 0.12), sy * (MF / 2 - 0.12), -alto / 2 - 0.02), 0.035, alto - 0.05, MADERA_3, 0.01,
                n=20, top=0.05)
    return g


def hacer_equipo(escena):
    """Equipo de copias: mueble de porcelana con el muelle del disco delante y la pantalla encima.
    Devuelve el grupo y las pantallas apagada y encendida."""
    g = group("Equipo", escena, EQUIPO)
    box(g, (0, 0, 0.3), (0.64, 0.54, 0.58), PORCELANA, 0.05)
    box(g, (0, 0, 0.03), (0.66, 0.56, 0.05), CELESTE, 0.015)
    cyl(g, suma(MUELLE, (0, 0.028, 0)), 0.262, 0.03, CELESTE, 0.01, FRONT, n=56)
    cyl(g, suma(MUELLE, (0, 0.014, 0)), 0.23, 0.03, CARA, 0.006, FRONT, n=56)
    cyl(g, suma(MUELLE, (0, -0.005, 0)), 0.035, 0.05, brass(rims), 0.01, FRONT, n=20)
    for x in (-0.25, 0.25):
        for z in (0.08, 0.53):
            cyl(g, (x, -0.272, z), 0.018, 0.012, brass(), 0.004, FRONT, n=14)
    t = group("Monitor", g, (0, 0.04, 0.6), (deg(-8), 0, 0))
    cyl(t, (0, 0, 0.02), 0.09, 0.06, CARA, 0.012, n=24)
    box(t, (0, 0, 0.225), (0.6, 0.1, 0.37), PORCELANA, 0.035)
    apagada = group("Pantalla apagada", t, (0, -0.05, 0.225))
    box(apagada, Z, (0.51, 0.02, 0.28), CARA, 0.008)
    box(apagada, (0, -0.012, 0), (0.12, 0.008, 0.02), CELESTE, 0.003)
    encendida = group("Pantalla encendida", t, (0, -0.05, 0.225))
    box(encendida, Z, (0.51, 0.022, 0.28), lit(mint, 0.9), 0.008)
    for i, w in enumerate((0.36, 0.26, 0.32)):
        box(encendida, (-0.2 + w / 2, -0.014, 0.075 - i * 0.075), (w, 0.008, 0.035), PORCELANA, 0.003)
    return g, apagada, encendida


def hacer_atril(escena, giro):
    """Atril de madera con pie de tres patas, repisa y respaldo. La tablilla se apoya en el origen del grupo."""
    g = group("Atril", escena, (*ATRIL, REPISA), (0, 0, deg(giro)))
    alto = REPISA - S
    cyl(g, (0, 0.12, -alto / 2), 0.04, alto, MADERA_3, 0.01, n=24)
    for a in (90, 210, 330):
        x, y = 0.3 * cos(deg(a)), 0.3 * sin(deg(a))
        line(g, [(0, 0.12, -alto + 0.16), (x * 0.6, 0.12 + y * 0.6, -alto + 0.1), (x, 0.12 + y, -alto + 0.03)], 0.03,
             MADERA_3)
    cyl(g, (0, 0.12, -alto + 0.3), 0.055, 0.05, brass(), 0.012, n=24)
    r = group("Respaldo", g, Z, (deg(-13), 0, 0))
    box(r, (0, 0.075, 0.33), (0.62, 0.035, 0.6), MADERA_2, 0.012)
    box(r, (0, 0.0, -0.03), (0.74, 0.2, 0.05), MADERA_3, 0.016)
    box(r, (0, -0.095, 0.01), (0.74, 0.025, 0.07), brass(), 0.008)
    return g


def hacer_tablilla(par):
    """Tablilla de instrucciones: madera, pinza de latón y hoja con cinco renglones y sus cuentas. Origen abajo."""
    box(par, (0, 0, 0.48), (0.78, 0.045, 0.96), MADERA_3, 0.02)
    box(par, (0, -0.026, 0.45), (0.68, 0.016, 0.84), MARFIL, 0.006)
    for i, w in enumerate((0.42, 0.34, 0.4, 0.28, 0.36)):
        z = 0.76 - i * 0.145
        ball(par, (-0.25, -0.04, z), (0.045, 0.028, 0.045), AZUL, n=20)
        box(par, (-0.15 + w / 2, -0.037, z), (w, 0.01, 0.042), "#8a94a3", 0.004)
    box(par, (0, -0.035, 0.915), (0.34, 0.06, 0.1), brass(), 0.018)
    cyl(par, (0, -0.035, 0.98), 0.055, 0.05, brass(), 0.012, FRONT, n=28)


def hacer_bocadillo(par):
    """Nube de pensamiento, con el origen en el centro. Devuelve las cinco cuentas."""
    for x, y, z, r in ((0, 0.05, 0, 0.42), (-0.4, 0.05, -0.04, 0.33), (0.4, 0.05, -0.03, 0.34),
                       (-0.2, 0.06, 0.18, 0.32), (0.22, 0.06, 0.19, 0.31), (-0.18, 0.05, -0.18, 0.28),
                       (0.22, 0.05, -0.17, 0.28)):
        ball(par, (x, y, z), (r, 0.17, r), PORCELANA, n=36)
    cuentas = []
    for i in range(5):
        c = group("Cuenta", par, ((i - 2) * 0.245, -0.17, 0.0))
        ball(c, Z, (0.098, 0.07, 0.098), AZUL, n=24)
        cuentas.append(c)
    line(par, [(-0.58, -0.14, 0), (0.58, -0.14, 0)], 0.014, brass())
    return cuentas


def hacer_visto(par):
    """Disco de veredicto: menta, con el visto claro."""
    cyl(par, (0, 0.02, 0), 0.43, 0.06, PORCELANA, 0.02, FRONT, n=64)
    cyl(par, (0, -0.01, 0), 0.38, 0.06, lit(mint, 0.8), 0.015, FRONT, n=64)
    line(par, [(-0.18, -0.055, 0.0), (-0.05, -0.055, -0.14), (0.2, -0.055, 0.15)], 0.046, PORCELANA)


def hacer_planta(escena):
    """Planta alta tras la mesa. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (2.5, 0.5, S))
    cyl(m, (0, 0, 0.21), 0.18, 0.42, PORCELANA, 0.035, top=0.24)
    ring(m, (0, 0, 0.3), 0.222, 0.02, CELESTE)
    cyl(m, (0, 0, 0.405), 0.21, 0.02, MADERA_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.4))
    for i, (giro, incl, alto) in enumerate(((10, 5, 1.62), (75, 15, 1.3), (150, 12, 1.42), (225, 14, 1.12),
                                            (290, 17, 1.24), (40, 24, 0.8), (190, 26, 0.8))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.015, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.25), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_banqueta(escena):
    """Banqueta baja delante de la mesa, con una bayeta."""
    g = group("Banqueta", escena, (1.72, -1.95, S), (0, 0, deg(24)))
    for s in (-1, 1):
        box(g, (s * 0.21, 0, 0.13), (0.045, 0.3, 0.26), CELESTE, 0.015)
    box(g, (0, 0, 0.28), (0.54, 0.36, 0.05), MADERA, 0.016)
    box(g, (0.05, 0.0, 0.325), (0.28, 0.22, 0.04), AZUL_2, 0.018, (0, 0, deg(14)))


def hacer_lampara(escena):
    """Lámpara de pie a la izquierda. Devuelve la parte que se cimbrea."""
    g = group("Lámpara", escena, (-2.52, 0.72, S))
    cyl(g, (0, 0, 0.03), 0.2, 0.06, brass(), 0.02)
    cyl(g, (0, 0, 1.05), 0.024, 2.05, brass(), 0.006, n=20)
    cyl(g, (0, 0, 2.2), 0.28, 0.4, CREMA, 0.02, top=0.18)
    for z, r in ((2.01, 0.284), (2.39, 0.188)):
        ring(g, (0, 0, z), r, 0.013, OCRE)
    ball(g, (0, 0, 2.06), 0.09, lit("#ffe6b0", 1.2), n=20)
    line(g, [(0.1, -0.05, 2.02), (0.1, -0.05, 1.82)], 0.007, brass())
    ball(g, (0.1, -0.05, 1.8), 0.026, brass(), n=14)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def anima_estante(escena):
    g, mata = hacer_estante(escena)
    graba(g, "rotation_euler", lambda f: (0, deg(TEMBLOR(f)), 0))
    # La hiedra y la araña siguen el golpe con dos poses de retraso.
    graba(mata, "rotation_euler", lambda f: (0, deg(-4.5 * TEMBLOR(max(1, f - 1))), 0))
    tela, arana = hacer_telarana(g)
    mece = serie(0.0, valores_sacude(3, 10, 24), valores_sacude(15, 21, 16), valores_sacude(26, 31, 30))
    graba(arana, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    visible(tela, (1, 32))


def anima_cajas(escena):
    vistas = [((1, 32), (33, 132))] + [((33, 132),)] * 5 + [((67, 132),)] * 2
    torcida = serie(0.0, [(24, -30.0), (25, -50.0), (26, 26.0), (27, 11.0), (28, 19.0), (29, 16.0), (33, 0.0)])
    for i in range(8):
        ve = group("Caja a la vista", escena)
        g, tapa = hacer_caja(ve, i)
        graba(g, "location", CAMINOS[i])
        f0 = (MEMORIA + ESCRITO)[i][0]
        vuelco = serie(0.0, [(f0 + 1 + k, v) for k, v in enumerate((-10.0, -22.0, 14.0, 7.0, -4.0, 0.0))])
        extra = torcida if i == 0 else (lambda f: 0.0)
        graba(g, "rotation_euler", lambda f, v=vuelco, e=extra: (0, deg(v(f) + e(f) + (
            TEMBLOR(f) if CAMINOS[i](f)[1] > EY - 0.2 else 0)), deg(0.8 * e(f))))
        visible(ve, *vistas[i])
        if i == 5:
            # Se aplasta al llegar a la mesa y se abre.
            llega = serie((1, 1, 1), [(109, (1.08, 1.08, 0.82)), (110, (0.97, 0.97, 1.07)), (111, (1, 1, 1))])
            graba(g, "scale", llega)
            graba(tapa, "rotation_euler", lambda f: (deg(ABRE(f)), 0, 0))


def anima_disco(escena):
    """El disco sale tumbado de la caja, crece al acercarse, da vuelta y media y encaja en el muelle."""
    nido = (MONTON, -0.7, TABLERO + 0.2)
    arriba = suma(nido, (0.1, -0.12, 0.72))
    muelle = suma(EQUIPO, MUELLE)
    ante = suma(muelle, (0, -0.24, 0.02))
    sitio = serie(nido, [(116, suma(nido, (0.03, -0.04, 0.46))), (117, arriba)],
                  valores_lanza(118, 120, suma(arriba, (0.12, -0.06, 0.05)), ante, 0.12), [(121, muelle)])
    vuelta = serie((-90.0, 0.0), [(116, (-90.0, 0.0)), (117, (-50.0, 40.0)), (118, (-10.0, 120.0)), (119, (0.0, 210.0)),
                                 (120, (0.0, 300.0)), (121, (0.0, 380.0)), (122, (0.0, 360.0)), (124, (0.0, 390.0)),
                                 (125, (0.0, 440.0)), (126, (0.0, 510.0)), (127, (0.0, 590.0)), (128, (0.0, 660.0)),
                                 (129, (0.0, 705.0)), (130, (0.0, 720.0))])
    talla = pista((116, 1.0), (119, 1.24), (132, 1.24))
    ve = group("Disco a la vista", escena)
    g = group("Disco", ve)
    hacer_disco(g)
    graba(g, "location", sitio)
    graba(g, "rotation_euler", lambda f: (deg(vuelta(f)[0]), deg(vuelta(f)[1]), 0))
    graba(g, "scale", lambda f: (talla(f),) * 3)
    visible(ve, (115, 132))


def anima_atril(escena, giro):
    """El bocadillo se encoge y, ya hecho tablilla, cae en el atril."""
    atril = hacer_atril(escena, giro)
    cae = valores_cae(73, 80, (*NUBE_[:2], NUBE_[2] - 0.45), (*ATRIL, REPISA))
    toca = golpe(73, 80)
    tiembla = serie(0.0, valores_sacude(toca, toca + 5, 5.0))
    graba(atril, "rotation_euler", lambda f: (0, deg(tiembla(f)), deg(giro)))
    ve = group("Tablilla a la vista", escena)
    g = group("Tablilla", ve)
    hacer_tablilla(g)
    graba(g, "location", serie(cae[0][0][1], cae[0]))
    talla = serie((0.62,) * 3, cae[1], [(73, (0.62,) * 3), (74, (0.86,) * 3)])
    graba(g, "scale", talla)
    gira_ = serie(-13.0, [(73, 30.0), (74, 16.0), (75, 2.0), (76, -8.0), (77, -13.0)])
    graba(g, "rotation_euler", lambda f: (deg(gira_(f)), deg(tiembla(f)), deg(giro)))
    visible(ve, (73, 132))

    ve = group("Bocadillo a la vista", escena)
    g = group("Bocadillo", ve, Z, (0, 0, deg(giro)))
    cuentas = hacer_bocadillo(g)
    talla = serie((HIDE,) * 3, valores_gesto(58, 63, (0.12,) * 3, (1.0,) * 3, 0, 0.1),
                  valores_gesto(67, 72, (1.0,) * 3, (0.42,) * 3, 0.1, 0))
    graba(g, "scale", talla)
    graba(g, "location", serie(NUBE_, valores_gesto(58, 63, (1.3, 0.0, 2.3), NUBE_, 0, 0.04),
                               valores_gesto(67, 72, NUBE_, suma(NUBE_, (0, 0, 0.12)), 0, 0)))
    for i, c in enumerate(cuentas):
        salta = serie((HIDE,) * 3, [(60 + i, (1.35,) * 3), (61 + i, (0.92,) * 3), (62 + i, (1.0,) * 3)])
        graba(c, "scale", salta)
    visible(ve, (58, 72))
    # Las dos bolitas que suben de la cabeza.
    for i, (sitio, r) in enumerate((((1.12, -0.26, 2.12), 0.075), ((1.3, -0.1, 2.32), 0.115))):
        b = group("Burbuja", escena, sitio)
        ball(b, Z, r, PORCELANA, n=24)
        graba(b, "scale", serie((HIDE,) * 3, [(57 + i, (1.3,) * 3), (58 + i, (1.0,) * 3), (68 + i, (0.6,) * 3),
                                              (69 + i, (HIDE,) * 3)]))


def anima_mesa(escena, giro):
    mesa = hacer_mesa(escena)
    equipo, apagada, encendida = hacer_equipo(escena)
    bote = serie(0.0, [(109, -0.035), (110, 0.02), (111, 0.0)])
    graba(mesa, "location", lambda f: (MX, MY, TABLERO + bote(f)))
    salto = serie(0.0, [(109, -0.035), (110, 0.05), (111, 0.0), (124, 0.07), (125, 0.02), (126, 0.0)])
    ladeo = serie(0.0, valores_sacude(121, 127, 5.0))
    graba(equipo, "location", lambda f: suma(EQUIPO, (0, 0, salto(f))))
    graba(equipo, "rotation_euler", lambda f: (0, deg(ladeo(f)), 0))
    visible(apagada, (1, 123))
    visible(encendida, (124, 132))
    # El visto sale de detrás de la pantalla y sube.
    v = group("Visto", escena, VISTO, (0, 0, deg(giro)))
    hacer_visto(v)
    graba(v, "location", serie(VISTO, valores_gesto(124, 129, (2.2, -0.5, TABLERO + 0.9), VISTO, 0, 0.05)))
    graba(v, "scale", serie((HIDE,) * 3, valores_gesto(124, 129, (0.2,) * 3, (1.0,) * 3, 0, 0.12)))


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, PORCELANA, 0.004, n=112)
    cyl(escena, (-0.35, -0.3, S - 0.001), 1.75, 0.014, NIEBLA, 0.005, n=96)
    ring(escena, (-0.35, -0.3, S + 0.005), 1.62, 0.012, CELESTE)
    giro = cfg.get("angle", CAMERA[2]) - ESC
    anima_estante(escena)
    anima_mesa(escena, giro)
    anima_atril(escena, giro)
    anima_cajas(escena)
    anima_disco(escena)
    hacer_banqueta(escena)
    lampara = hacer_lampara(escena)
    mata = hacer_planta(escena)
    mece = serie(0.0, valores_sacude(16, 21, 5), valores_sacude(26, 31, 6), valores_sacude(39, 46, 5),
                 valores_sacude(50, 57, 5), valores_sacude(77, 83, 7), valores_sacude(93, 98, 5),
                 valores_sacude(109, 115, 7), valores_sacude(121, 128, 6))
    graba(mata, "rotation_euler", lambda f: (deg(mece(f) / 2), deg(mece(f)), 0))
    graba(lampara, "rotation_euler", lambda f: (0, deg(mece(f) / 3), 0))
    hacer_persona(escena, TECNICA, OCRE, MARFIL, "#5a3425", "#e0a67c", vestir_tecnica)
    hacer_persona(escena, COMPANERO, BOTELLA, BOTELLA, "#332435", "#8f573c", vestir_companero)
    return dict(ACCIONES)
