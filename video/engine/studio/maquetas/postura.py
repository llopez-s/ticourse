"""El control de postura: antes de pasar se comprueba quién eres y cómo está tu equipo.

Un arco de control blanco con franja violeta, a caballo de una cinta transportadora gris, sobre un suelo de arena.
Encima gira hacia la cámara un panel de dos mitades: la izquierda lleva una persona en relieve y la derecha, un
portátil. A la salida, una barrera. La técnica (chaqueta mostaza) trae su portátil, que lleva en la tapa el escudo
del cortafuegos: de pie y cian si está encendido, tumbado y gris si no. Una planta y unas bandejas completan el
sitio. No hay letras.

- `quien`: enseña la acreditación y la ficha violeta; la mitad de la persona da la vuelta a menta. La otra sigue gris.
- `equipo`: deja el portátil en la cinta; el aro de luz lo barre, la mitad del equipo pasa a menta y la barrera sube.
- `falla`: con el escudo tumbado, el aro se para; la mitad del equipo pasa a coral con aspa y la barrera cae de golpe.
- `arregla`: ella pone de pie el escudo, el portátil vuelve a entrar, la mitad pasa a menta y la barrera sube.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  quien     1 llega con el portátil en alto y levanta la acreditación (9); el lector y la mitad se asoman  reposo 10-11
           12 la guarda, saca la ficha violeta y la levanta (18); la mitad izquierda da la vuelta a menta  reposo 21-22
           23 la mitad derecha titubea y sigue gris; ella se vuelve y mira hacia arriba                    reposo 28-32
  equipo   33 baja el portátil a la cinta (golpea en 36), lo suelta y la cinta lo lleva bajo el arco (41)  reposo 45-46
           47 el aro de luz baja del dintel (52) y barre el escudo, que late                               reposo 53-56
           57 la mitad derecha da la vuelta a menta, la barrera sube, el portátil sale; ella da un saltito reposo 64-66
  falla    67 ella da paso; la cinta lleva el portátil bajo el arco (73) y la barrera empieza a subir      reposo 76-77
           78 el aro baja y se para en seco (82), ya coral; la mitad derecha da la vuelta a coral con aspa reposo 87-88
           89 la barrera cae de golpe (91) y rebota; la cinta devuelve el portátil; manos a la cabeza reposo 96-100
  arregla 101 se acerca, se inclina y levanta el escudo (104-106), que acaba de ponerse de pie, ya cian   reposo 110-111
          112 la cinta lo lleva bajo el arco (116) y el aro lo barre (120)                                reposo 120-121
          122 la mitad derecha da la vuelta a menta, la barrera sube y el portátil sale; alza el brazo reposo 129-132

La escena está girada `ESC` grados: la cámara ve la cinta en tres cuartos, 34 grados a la derecha de su frente.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.0, 1.6, 24, 11)
ACCIONES = dict(quien=[1, 32], equipo=[33, 66], falla=[67, 100], arregla=[101, 132])
# Ella a medio paso, la acreditación y la ficha en alto, la mitad pasada de vuelta, el escudo cimbreado, el aro al
# tomar impulso y en lo más bajo, la barrera y la mitad pasadas, el saltito, la barrera esperanzada, el respingo del
# aro, la mitad pasada, el rebote, las manos a la cabeza, el escudo a medio levantar y pasado, y el brazo arriba.
EXTREMOS = [3, 9, 18, 20, 42, 48, 51, 61, 62, 75, 83, 86, 92, 94, 106, 109, 119, 126, 127]
# La ficha, en alto; el portátil, en la cinta; bajo el arco con el escudo de pie; con el escudo tumbado; ya arreglado.
LATE_ANCHORS = {"quien": 18, "portatil1": 36, "equipo": 41, "falla": 73, "arregla": 109}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "arco": (0.0892, 0.3905, 2.42),  # el dintel, por la cara de la salida (siempre)
    "panel1": (-0.6171, -0.2509, 3.08),  # la mitad de la persona (siempre; menta desde 21)
    "panel2": (0.2964, 0.1559, 3.08),  # la mitad del equipo (siempre; menta 62-66 y 127-132, coral 87-121)
    "portatil1": (-1.7778, 0.1104, 0.945),  # la esquina del portátil, al principio de la cinta (36-37, 67-68 y 94-112)
    "barrera": (1.1719, -0.2066, 1.07),  # el brazo, bajado sobre la cinta (levantado en 59-66 y 124-132)
    "tecnica": (-1.8061, -0.4533, 1.2336),  # la cara de la técnica, junto a la cinta (5-91 y 110-132)
    "quien": (-1.746, -0.8483, 1.5456),  # la ficha violeta, en alto (18-32)
    "equipo": (-0.1495, 0.1888, 1.295),  # el escudo de pie, bajo el arco (41-60 y 116-125)
    "falla": (-0.1894, -0.0377, 1.035),  # el escudo tumbado, bajo el arco (73-90)
    "arregla": (-1.4691, 0.4215, 1.295),  # el escudo, ya de pie, al principio de la cinta (109-112)
    "foco": (-0.197, 0.0347, 1.91),  # el hueco del arco, sobre la cinta
}

S = 0.36  # suelo de arena, sobre la tapa de la peana
RADIO = 2.75  # la peana: con esta cámara, una mayor se saldría del cuadro
FIN = ACCIONES["arregla"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -10  # giro de la escena en el mundo
GIRO = CAMERA[2] - ESC  # lo que hay que girar una pieza de la escena para que mire a la cámara

ARENA, ARENA_2 = "#d8bd8c", "#bfa272"
VIOLETA, VIOLETA_2 = "#7a62c9", "#5c47a3"
GRIS, GRIS_2, GRIS_3, BANDA = "#9aa4b2", "#525a66", "#c3cad3", "#3d4450"
GRAFITO, GRAFITO_2 = "#4a4f5c", "#343943"
MOSTAZA, PELO, PIEL = "#d9a441", "#2b2330", "#c98d6b"
CIAN, MARFIL, CORAL_2 = "#27bfd2", "#f7efdc", "#c93f47"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

T = S + 0.5  # cara de arriba de la cinta
X0, X1, ANCHO = -2.15, 2.2, 0.8  # la cinta, a lo largo de x
PASO = (X1 - X0 - 0.1) / 12  # entre listones
XA, PATA, ALTO = -0.2, 0.95, 2.16  # el arco: sitio, y de las patas y alto
ZP = S + ALTO + 0.56  # centro de las dos mitades del panel
XB, YB, ZB, LARGO = 1.36, -0.62, 1.0, 1.3  # la barrera: poste, eje y largo del brazo, que cruza en x = XB - 0.17
X_INI, X_ARCO, X_FIN = -1.52, -0.18, 1.68  # el portátil: al principio de la cinta, bajo el arco y a la salida
PA, PF, PH = 0.84, 0.56, 0.085  # ancho, fondo y grueso del portátil cerrado
BISAGRA, ESCUDO = (0.0, 0.2, PH + 0.05), (0.5, 0.54)  # la bisagra del escudo en la tapa; ancho y alto del escudo
ARO_R, ARO_ALTO, ARO_BAJO, ARO_MEDIO = 0.72, S + 1.84, T + 0.24, 1.62
ESCALA = 0.78
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
A0, A1, A3, A4 = (-2.07, -0.8), (-1.7, -0.76), (-1.62, -0.68), (-1.82, -0.92)  # donde se planta la técnica
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
PECHO, BOLSILLO = (-0.06, -0.265, 0.6), (-0.27, -0.12, 0.5)  # la mano derecha en la acreditación y en el bolsillo
ALTO_A, ALTO_F = (-0.3, -0.32, 1.36), (-0.4, -0.3, 1.32)  # la mano con la acreditación y con la ficha en alto
CARGA = (0.82, -0.14, 1.15)  # el portátil, en alto a su izquierda, sobre la palma
EN_MANO = dict(acreditacion=(0, 0.06, 0.13), ficha=(0, -0.02, 0.2))  # de la mano al centro de lo que lleva


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def sigue(*tramos):
    """Función de la pose: une listas [(pose, valor)] y, entre una y otra, se queda en el último valor."""
    d = {f: v for tramo in tramos for f, v in tramo}
    claves = sorted(d)
    return lambda f: d[max((k for k in claves if k <= f), default=claves[0])]


def va(a, b, desde, hasta, forma=suave):
    """[(pose, valor)] de `desde` a `hasta`, sin pasarse."""
    return [(f, mezcla(desde, hasta, forma((f - a) / (b - a)))) for f in range(a, b + 1)]


def vuelta(a, b, desde):
    """Media vuelta con peso: toma impulso, se pasa y se asienta."""
    return valores_gesto(a, b, desde, desde + 180.0, 0.05, 0.06)


def entre(*tramos):
    return lambda f: any(a <= f <= b for a, b in tramos)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Las dos mitades del panel (grados en z), la barrera (grados), el aro (altura) y el viaje del portátil en la cinta.
MITAD_1 = sigue([(1, 0.0), (7, 18.0), (8, 32.0), (9, 14.0), (10, 0.0)], vuelta(16, 21, 0.0))
MITAD_2 = sigue([(1, 0.0)], valores_sacude(23, 28, 24.0), vuelta(57, 62, 0.0), [(67, 0.0)], vuelta(82, 87, 0.0),
                [(101, 180.0)], vuelta(122, 127, 180.0))
BARRERA = sigue([(1, 0.0)], valores_gesto(58, 62, 0.0, 84.0, 0, 0.07), [(67, 0.0)],
                valores_gesto(72, 76, 0.0, 48.0, 0, 0.1), [(89, 38.0), (90, 18.0), (91, 0.0), (92, 9.0), (93, 0.0),
                                                            (94, 3.0), (95, 0.0)],
                [(101, 0.0)], valores_gesto(123, 127, 0.0, 84.0, 0, 0.07))
ARO = sigue([(1, ARO_ALTO)], valores_gesto(47, 52, ARO_ALTO, ARO_BAJO, 0.06, 0.05), va(57, 60, ARO_BAJO, ARO_ALTO),
            [(67, ARO_ALTO)], va(78, 82, ARO_ALTO, ARO_MEDIO, float),
            [(83, ARO_MEDIO + 0.07), (84, ARO_MEDIO - 0.03), (85, ARO_MEDIO + 0.02), (86, ARO_MEDIO)],
            va(89, 92, ARO_MEDIO, ARO_ALTO), [(101, ARO_ALTO)],
            valores_gesto(115, 120, ARO_ALTO, ARO_BAJO, 0.06, 0.05), va(122, 124, ARO_BAJO, ARO_ALTO))
VIAJE = sigue([(1, X_INI)], va(37, 41, X_INI, X_ARCO), va(60, 63, X_ARCO, X_FIN), [(67, X_INI)],
              va(68, 73, X_INI, X_ARCO), va(90, 94, X_ARCO, X_INI), [(101, X_INI)], va(112, 116, X_INI, X_ARCO),
              va(125, 128, X_ARCO, X_FIN))
# El escudo, en grados desde la vertical (90 = tumbado hacia delante): se cimbrea al frenar y ella lo levanta.
ESCUDO_G = sigue([(1, 0.0)], valores_sacude(41, 45, 10.0), [(67, 90.0)], va(104, 106, 90.0, 56.0),
                 valores_gesto(106, 110, 56.0, 0.0, 0, 0.1), valores_sacude(116, 120, 10.0))
LATE = sigue([(1, 1.0), (50, 1.12), (51, 1.2), (52, 1.08), (53, 1.0), (118, 1.14), (119, 1.2), (120, 1.0)])
LECTOR = sigue([(1, 0.0)], valores_gesto(6, 10, 0.0, -26.0), [(18, -36.0), (19, -26.0), (20, -34.0), (21, -26.0)],
               va(23, 26, -26.0, 0.0))
PLANTA = sigue([(1, 0.0)], *(valores_sacude(*fila) for fila in ((16, 21, 6.0), (58, 63, 7.0), (83, 87, 6.0),
                                                                (91, 96, 10.0), (123, 128, 7.0))))


class Guion:
    """El papel de la técnica: dónde está, hacia dónde mira, cuánto se inclina y a dónde van sus manos.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, inclina, sube, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.inclina = pista(*cuerpo), pista(*rumbo), pista(*inclina)
        self.sube, self.cabeza = pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        dy, dz = gira((dy, p[2] - self.suelo(f)), -self.inclina(f))
        return dx / ESCALA, dy / ESCALA, dz / ESCALA

    def a_la_escena(self, p, f):
        y, z = gira((p[1] * ESCALA, p[2] * ESCALA), self.inclina(f))
        dx, dy = gira((p[0] * ESCALA, y), self.rumbo(f))
        x, y = self.cuerpo(f)
        return x + dx, y + dy, self.suelo(f) + z

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            _, tipo, p = punto
            return self.al_cuerpo(p(f), f) if tipo == "e" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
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

    def lleva(self, que, f):
        """Centro, en la escena, de lo que lleva en la mano derecha; la acreditación descansa en el pecho."""
        en_mano = que == "ficha" or 6 <= f <= 14
        return self.a_la_escena(suma(self.mano(-1, f) if en_mano else PECHO, EN_MANO[que]), f)


_GOLPE = dict(valores_cae(33, 38, (0.0,), (1.0,))[0])  # cuánto ha bajado el portátil, de 0 a 1
_AGARRE = pista((1, (0.0, -0.17, -0.055)), (33, (0.0, -0.17, -0.055)), (35, (0.0, -0.335, 0.03)))
_FORMA = sigue([(1, (1.0, 1.0, 1.0))], valores_cae(33, 38, (0.0,), (1.0,))[1])


def portatil(f):
    """(sitio, giro en z) del portátil: en la palma de la técnica hasta 33, baja a la cinta (36) y viaja con ella."""
    if f > 36:
        return (VIAJE(f), 0.0, T), 0.0
    g = min(f, 33)
    en_alto = TECNICA.a_la_escena(CARGA, g)
    return mezcla(en_alto, (X_INI, 0.0, T), _GOLPE.get(f, (0.0,))[0]), TECNICA.rumbo(g) - 90


def _asa(f):
    """Donde la mano izquierda sujeta el portátil: debajo mientras lo lleva y por el canto al posarlo."""
    p, g = portatil(f)
    x, y, z = _AGARRE(f)
    return suma(p, (*gira((x, y), g), z))


def _punta(f):
    """El extremo del escudo, por donde ella lo levanta."""
    a = deg(ESCUDO_G(f))
    return VIAJE(f), BISAGRA[1] - 0.5 * sin(a), T + BISAGRA[2] + 0.5 * cos(a) + 0.02


_ARRIBA = {s: ((s * 0.42, -0.2, 1.2), (s * 0.4, -0.22, 1.1)) for s in (-1, 1)}  # el saltito, con los puños en alto
_CABEZA = {s: (s * 0.3, -0.16, 1.28) for s in (-1, 1)}  # las manos a la cabeza

TECNICA = Guion(
    cuerpo=((1, A0), (5, A1), (91, A1), (94, A4), (100, A4), (101, A1), (103, A3), (107, A3), (110, A1)),
    rumbo=((1, 82), (5, 82), (9, 70), (23, 70), (26, 90), (38, 90), (41, 74), (66, 74), (67, 78), (82, 78), (85, 92),
           (100, 92), (101, 80), (103, 160), (107, 160), (110, 76), (132, 76)),
    inclina=((1, 0), (4, 0), (8, 5), (11, 5), (13, 0), (23, 0), (26, -3), (33, -3), (35, 9), (37, 9), (40, 0),
             (82, 0), (85, -10), (91, -10), (95, 6), (100, 6), (101, 0), (103, 15), (106, 15), (109, 0), (124, 0),
             (126, -5), (132, -5)),
    sube=((1, 0.0), (60, 0.0), (61, -0.04), (62, 0.1), (64, 0.0), (124, 0.0), (125, -0.05), (127, 0.14), (129, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda, que es la cinta).
    cabeza=((1, (0, 0, 0)), (5, (0, 0, 0)), (8, (-10, 0, 8)), (11, (-10, 0, 8)), (14, (8, 0, 0)), (18, (-12, 0, 10)),
            (22, (-12, 0, 10)), (26, (-30, 0, 24)), (32, (-30, 0, 24)), (33, (8, 0, 20)), (36, (14, 0, 30)),
            (41, (0, 0, 12)), (46, (0, 0, 12)), (50, (-8, 0, 14)), (53, (-4, 0, 14)), (56, (-4, 0, 14)),
            (59, (-26, 0, 22)), (63, (-10, 0, 8)), (66, (-10, 0, 8)), (67, (4, 0, 26)), (68, (4, 0, 26)),
            (73, (0, 0, 10)), (77, (0, 0, 10)), (81, (-10, 0, 12)), (84, (-28, 0, 22)), (88, (-28, 0, 22)),
            (91, (-6, 0, 4)), (95, (14, 0, 0)), (100, (14, 0, 0)), (101, (8, 0, 20)), (103, (22, 0, -10)),
            (106, (16, 0, -10)), (110, (0, 0, 14)), (111, (0, 0, 14)), (116, (-4, 0, 10)), (121, (-4, 0, 10)),
            (124, (-26, 0, 20)), (127, (-14, 0, 0)), (132, (-14, 0, 0))),
    anda=((1, 5), (91, 94), (101, 104), (107, 110)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (4, "c", CAIDA[-1]), (6, "c", PECHO), (9, "c", ALTO_A), (12, "c", ALTO_A),
             (14, "c", PECHO), (15, "c", BOLSILLO), (18, "c", ALTO_F), (32, "c", ALTO_F), (33, "c", CAIDA[-1]),
             (60, "c", CAIDA[-1]), (62, "c", _ARRIBA[-1][0]), (64, "c", _ARRIBA[-1][1]), (66, "c", _ARRIBA[-1][1]),
             (67, "c", (-0.3, -0.36, 0.78)), (69, "c", (-0.3, -0.5, 0.96)), (72, "c", CAIDA[-1]),
             (91, "c", CAIDA[-1]), (94, "c", _CABEZA[-1]), (100, "c", _CABEZA[-1]), (101, "c", CAIDA[-1]),
             (103, "e", _punta), (106, "e", _punta), (109, "c", CAIDA[-1]), (124, "c", CAIDA[-1]),
             (127, "c", (-0.42, -0.16, 1.38)), (129, "c", (-0.4, -0.18, 1.3)), (132, "c", (-0.4, -0.18, 1.3))),
        1: ((1, "e", _asa), (37, "e", _asa), (40, "c", CAIDA[1]), (60, "c", CAIDA[1]), (62, "c", _ARRIBA[1][0]),
            (64, "c", _ARRIBA[1][1]), (66, "c", _ARRIBA[1][1]), (67, "c", CAIDA[1]), (91, "c", CAIDA[1]),
            (94, "c", _CABEZA[1]), (100, "c", _CABEZA[1]), (101, "c", CAIDA[1]), (132, "c", CAIDA[1])),
    },
)


def en_panel(x, giro=GIRO):
    """Un punto de la cara del panel, que mira a la cámara, en la escena."""
    dx, dy = gira((x, -0.09), giro)
    return XA + dx, dy, ZP


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escudo = BISAGRA[1] - 0.04, T + BISAGRA[2] + 0.3
    escena = dict(
        arco=(XA + 0.22, 0.4, S + ALTO - 0.1),
        panel1=en_panel(-0.5),
        panel2=en_panel(0.5),
        portatil1=(X_INI - 0.25, -0.2, T + PH),
        barrera=(XB - 0.17, 0.0, ZB + 0.07),
        tecnica=(*A1, S + 1.12 * ESCALA),
        quien=TECNICA.lleva("ficha", 20),
        equipo=(X_ARCO, *escudo),
        falla=(X_ARCO, -0.07, T + BISAGRA[2] + 0.04),
        arregla=(X_INI, *escudo),
        foco=(XA, 0.0, S + 1.55),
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


def visible(ob, cuando):
    """Solo se ve en las poses en que `cuando(f)` es cierto. `ob` no tiene ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if cuando(f) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Solado de arena con juntas y la raya violeta de espera."""
    cyl(escena, (0, 0, S - 0.006), 2.33, 0.012, ARENA, 0.004, n=112)
    for i in range(5):
        y = -1.8 + i * 0.9
        box(escena, (0, y, S + 0.001), (2 * (2.3 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), ARENA_2, 0.001)
    box(escena, (-1.25, -0.98, S + 0.002), (0.09, 0.8, 0.006), VIOLETA, 0.002)


def hacer_planta(escena):
    """Planta al fondo, a la derecha. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (1.45, 1.45, S), Z, 0.85)
    cyl(m, (0, 0, 0.19), 0.17, 0.38, BARRO, 0.03, top=0.23)
    ring(m, (0, 0, 0.36), 0.225, 0.024, BARRO)
    cyl(m, (0, 0, 0.365), 0.2, 0.02, "#6b4a32", 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.35), (75, 17, 1.05), (150, 14, 1.15), (225, 15, 0.9),
                                            (290, 19, 1.0), (30, 26, 0.62), (190, 28, 0.6))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_bandejas(escena):
    """Mesita con tres bandejas apiladas, delante y a la derecha."""
    g = group("Bandejas", escena, (1.95, -0.72, S), (0, 0, deg(24)))
    box(g, (0, 0, 0.3), (0.44, 0.34, 0.04), GRIS, 0.014)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * 0.17, sy * 0.12, 0.145), 0.022, 0.29, GRIS_2, 0.006, n=14)
    for i, giro in enumerate((0, 7, -5)):
        box(g, (0, 0, 0.348 + i * 0.058), (0.4, 0.3, 0.06), NIEBLA if i % 2 else GRIS_3, 0.02, (0, 0, deg(giro)))
    box(g, (0, 0, 0.494), (0.32, 0.22, 0.012), GRIS_2, 0.004, (0, 0, deg(-5)))


def hacer_cinta(escena):
    """La cinta: bastidor con patas, banda oscura entre dos largueros, rodillos de latón y un tambor en cada punta.
    Devuelve los listones, que corren con la banda, y los tambores."""
    largo, medio = X1 - X0, (X0 + X1) / 2
    box(escena, (medio, 0, T - 0.1), (largo - 0.2, ANCHO - 0.06, 0.16), GRIS_2, 0.02)
    box(escena, (medio, 0, T - 0.018), (largo - 0.12, ANCHO - 0.08, 0.036), BANDA, 0.012)
    for s in (-1, 1):
        box(escena, (medio, s * (ANCHO / 2 + 0.035), T - 0.05), (largo, 0.07, 0.18), GRIS, 0.02)
        for x in (X0 + 0.35, medio + 0.35, X1 - 0.35):
            box(escena, (x, s * 0.31, S + 0.165), (0.09, 0.09, 0.33), GRIS_2, 0.02)
            cyl(escena, (x, s * 0.31, S + 0.015), 0.08, 0.03, GRIS, 0.008, n=20)
    for i in range(10):
        cyl(escena, (X0 + 0.3 + i * 0.43, -ANCHO / 2 - 0.078, T - 0.05), 0.04, 0.025, brass(), 0.008, FRONT, n=20)
    for x in (X0 + 0.35, medio + 0.35, X1 - 0.35):
        box(escena, (x, 0, S + 0.16), (0.05, 0.56, 0.05), GRIS, 0.012)
    box(escena, (0.7, -0.14, T - 0.295), (0.42, 0.3, 0.24), GRIS_3, 0.03)  # el motor
    cyl(escena, (0.62, -0.295, T - 0.27), 0.035, 0.03, lit(mint, 1.4), 0.006, FRONT, n=16)
    box(escena, (0.8, -0.295, T - 0.3), (0.14, 0.02, 0.1), brass(rims), 0.006)
    listones = group("Listones", escena, (X0 + 0.05, 0, T))
    for i in range(12):
        box(listones, (i * PASO, 0, 0.002), (0.05, ANCHO - 0.1, 0.012), GRIS, 0.004)
    tambores = []
    for x in (X0 + 0.06, X1 - 0.06):
        g = group("Tambor", escena, (x, 0, T - 0.1))
        cyl(g, Z, 0.1, ANCHO - 0.1, BANDA, 0.02, FRONT, n=32)
        cyl(g, (0, -ANCHO / 2 - 0.085, 0), 0.07, 0.03, brass(), 0.008, FRONT, n=24)
        box(g, (0, -ANCHO / 2 - 0.104, 0), (0.11, 0.012, 0.024), GRIS_2, 0.004)
        tambores.append(g)
    return listones, tambores


def hacer_arco(escena):
    """El arco de control: dos patas y un dintel blancos con franja violeta, el lector en la pata de delante y el aro
    de luz, que corre entre las patas. Devuelve el lector, su piloto encendido, el aro y su gemelo coral."""
    a = group("Arco", escena, (XA, 0, S))
    for s in (-1, 1):
        box(a, (0, s * PATA, 0.03), (0.52, 0.28, 0.06), GRIS_2, 0.02)
        box(a, (0, s * PATA, 1.01), (0.34, 0.16, 1.92), PORCELANA, 0.04)
        box(a, (0, s * PATA - 0.08, 1.0), (0.1, 0.02, 1.7), VIOLETA, 0.006)
        box(a, (0.17, s * PATA, 1.0), (0.02, 0.07, 1.7), VIOLETA, 0.006)
        cyl(a, (0.215, s * PATA, ALTO - 0.1), 0.035, 0.03, brass(), 0.008, (0, pi / 2, 0), n=20)
    box(a, (0, 0, ALTO - 0.1), (0.42, 2 * PATA + 0.32, 0.2), PORCELANA, 0.05)
    box(a, (0.21, 0, ALTO - 0.1), (0.02, 2 * PATA - 0.2, 0.07), VIOLETA, 0.006)
    box(a, (0, -PATA - 0.16, ALTO - 0.1), (0.2, 0.02, 0.07), VIOLETA, 0.006)
    # Lector: una cabeza oscura sobre una rótula de latón, que se inclina hacia quien llega.
    box(a, (0, -PATA - 0.11, 0.9), (0.12, 0.07, 0.08), brass(), 0.015)
    lector = group("Lector", a, (0, -PATA - 0.16, 0.95))
    box(lector, (0, 0, 0.2), (0.26, 0.1, 0.36), GRAFITO, 0.04)
    box(lector, (0, -0.05, 0.25), (0.19, 0.02, 0.18), CELESTE, 0.008)
    cyl(lector, (0, -0.05, 0.09), 0.04, 0.02, GRIS_2, 0.006, FRONT, n=20)
    piloto = group("Piloto", lector, (0, -0.06, 0.09))
    ball(piloto, Z, (0.045, 0.025, 0.045), lit(mint, 1.8), n=20)
    aro = group("Aro", a, (0, 0, ARO_ALTO - S))
    for s in (-1, 1):  # patines: el aro corre por las patas
        box(aro, (0, s * (ARO_R + 0.075), 0), (0.14, 0.11, 0.07), brass(), 0.015)
    ring(aro, Z, ARO_R, 0.035, lit(CELESTE, 1.6))
    parado = group("Aro parado", aro)
    ring(parado, Z, ARO_R, 0.042, lit(coral, 1.6))
    return lector, piloto, aro, parado


def cara(par, color, figura, tono, atras=False, marca=""):
    """Una cara de una mitad del panel: chapa de color con su figura en relieve. Mira a -y, o a +y con `atras`."""
    g = group("Cara", par, Z, (0, 0, pi if atras else 0))
    box(g, (0, -0.034, 0), (0.8, 0.02, 0.8), color, 0.008)
    if figura == "persona":
        ball(g, (0, -0.05, 0.15), (0.15, 0.03, 0.15), tono, n=32)
        box(g, (0, -0.05, -0.2), (0.46, 0.05, 0.26), tono, 0.11)
    else:
        box(g, (0, -0.05, 0.06), (0.46, 0.05, 0.3), tono, 0.03)
        box(g, (0, -0.062, 0.06), (0.37, 0.034, 0.21), color, 0.012)
        box(g, (0, -0.05, -0.17), (0.58, 0.05, 0.07), tono, 0.02)
    for i, giro in enumerate((45, -45) if marca == "aspa" else ()):
        box(g, (0, -0.095 - i * 0.004, 0), (0.7, 0.03, 0.1), PORCELANA, 0.012, (0, deg(giro), 0))
    if marca == "visto":
        line(g, [(0.2, -0.06, 0.3), (0.26, -0.06, 0.24), (0.35, -0.06, 0.36)], 0.022, PORCELANA)
    return g


def hacer_panel(escena, giro):
    """El panel, sobre una rótula en el dintel: dos mitades que giran sobre su eje. Devuelve mitades y caras."""
    p = group("Panel", escena, (XA, 0, 0), (0, 0, deg(giro)))
    cyl(p, (0, 0, S + ALTO + 0.012), 0.2, 0.03, brass(rims), 0.008, n=40)
    box(p, (0, 0, ZP - 0.505), (2.0, 0.12, 0.06), brass(), 0.02)
    menta, rojo = lit(mint, 0.45), lit(coral, 0.5)
    mitades, caras = [], {}
    for s, figura in ((-1, "persona"), (1, "equipo")):
        m = group("Mitad", p, (s * 0.5, 0, ZP))
        box(m, Z, (0.9, 0.05, 0.9), PORCELANA, 0.02)
        for z in (-0.4725, 0.47):
            cyl(m, (0, 0, z), 0.032, 0.05, brass(), 0.01, n=20)
        caras[s, "gris"] = cara(m, GRIS, figura, GRIS_3)
        caras[s, "menta"] = cara(m, menta, figura, PORCELANA, True, "visto")
        mitades.append(m)
    caras[1, "menta delante"] = cara(mitades[1], menta, "equipo", PORCELANA, False, "visto")
    caras[1, "coral"] = cara(mitades[1], rojo, "equipo", CORAL_2, True, "aspa")
    return mitades, caras


def hacer_barrera(escena):
    """La barrera de la salida: poste con banda violeta, brazo a franjas ámbar con contrapeso, horquilla al otro lado
    de la cinta y tres pilotos (ámbar, menta y coral). Devuelve el brazo y los pilotos."""
    g = group("Barrera", escena, (XB, YB, S))
    box(g, (0, 0, 0.03), (0.34, 0.34, 0.06), GRIS_2, 0.02)
    box(g, (0, 0, 0.36), (0.22, 0.22, 0.62), PORCELANA, 0.04)
    box(g, (0, 0, 0.3), (0.232, 0.232, 0.1), VIOLETA, 0.012)
    cyl(g, (-0.08, 0, ZB - S), 0.05, 0.2, brass(), 0.012, (0, pi / 2, 0), n=24)
    cyl(g, (0, 0, 0.685), 0.07, 0.03, GRIS_2, 0.008, n=24)
    pilotos = {}
    for nombre, color in (("ambar", amber), ("menta", mint), ("coral", coral)):
        pilotos[nombre] = group("Piloto " + nombre, g, (0, 0, 0.74))
        ball(pilotos[nombre], Z, 0.06, lit(color, 1.8), n=20)
    brazo = group("Brazo", g, (-0.17, 0, ZB - S))
    box(brazo, (0, LARGO / 2 - 0.1, 0), (0.1, LARGO + 0.2, 0.12), PORCELANA, 0.03)
    for i in range(4):
        box(brazo, (0, 0.22 + i * 0.3, 0), (0.112, 0.14, 0.132), amber, 0.012)
    box(brazo, (0, LARGO - 0.02, 0), (0.118, 0.05, 0.138), brass(), 0.012)
    box(brazo, (0, -0.15, -0.02), (0.11, 0.16, 0.2), GRIS_2, 0.03)
    cyl(brazo, Z, 0.085, 0.13, brass(rims), 0.012, (0, pi / 2, 0), n=28)
    h = group("Horquilla", escena, (XB - 0.17, YB + LARGO - 0.08, S))
    box(h, (0, 0, 0.03), (0.22, 0.22, 0.06), GRIS_2, 0.02)
    box(h, (0, 0, 0.3), (0.1, 0.1, 0.52), PORCELANA, 0.025)
    box(h, (0, 0, 0.57), (0.14, 0.12, 0.022), GRAFITO_2, 0.006)
    for s in (-1, 1):
        box(h, (s * 0.085, 0, 0.62), (0.03, 0.1, 0.16), brass(), 0.01)
    return brazo, pilotos


def escudo(par, color):
    """Escudo de pie en el plano x-z, con la punta abajo, en el origen. Cada pieza sobresale 4 mm de la anterior."""
    ancho, alto = ESCUDO
    g = group("Escudo", par)
    for w, grueso, c in ((ancho, 0.05, color), (ancho - 0.2, 0.066, PORCELANA)):
        box(g, (0, 0, 0.25 + (ancho - w) / 10), (w / 2 ** 0.5, grueso, w / 2 ** 0.5), c, 0.012, (0, deg(45), 0))
        box(g, (0, 0, alto - 0.15 - (ancho - w) / 10), (w, grueso + 0.008, 0.3 - (ancho - w) * 0.8), c, 0.014)
    return g


def hacer_portatil(escena):
    """Portátil cerrado, gris grafito, con la pantalla celeste asomando por la junta, y el escudo en su bisagra.
    Devuelve el soporte, el asiento (que se aplasta al posarse), la bisagra y los dos escudos."""
    ve = group("Portátil", escena)
    a = group("Asiento", ve)
    box(a, (0, 0, 0.0225), (PA, PF, 0.045), GRAFITO, 0.018)
    box(a, (0, 0, 0.0475), (PA - 0.03, PF - 0.03, 0.012), lit(CELESTE, 0.8), 0.003)
    box(a, (0, 0, 0.0675), (PA, PF, 0.035), GRAFITO, 0.015)
    box(a, (0, -0.06, PH + 0.001), (PA - 0.16, PF - 0.26, 0.008), GRAFITO_2, 0.003)
    box(a, (0, -PF / 2 - 0.004, 0.05), (0.16, 0.02, 0.022), brass(), 0.005)
    for s in (-1, 1):
        cyl(a, (s * 0.27, PF / 2, 0.05), 0.03, 0.16, brass(rims), 0.008, (0, pi / 2, 0), n=16)
    box(a, (0, BISAGRA[1], PH + 0.022), (0.14, 0.09, 0.05), brass(), 0.012)
    bisagra = group("Bisagra", a, BISAGRA)
    return ve, a, bisagra, escudo(bisagra, lit(CIAN, 0.6)), escudo(bisagra, GRIS)


def hacer_persona(escena, guion):
    """La técnica de la empresa: chaqueta mostaza y coleta negra. Articulada: sigue su guion."""
    raiz = group("Técnica", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, GRAFITO_2, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, MOSTAZA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, MOSTAZA, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, MARFIL, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, MOSTAZA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, GRAFITO, 0.012)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    for z in (0.56, 0.68):  # botones
        cyl(c, (0.05, -0.2 + (z - 0.56) * 0.06, z), 0.022, 0.02, brass(), 0.005, FRONT, n=14)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    ball(n, (0, 0.24, 0.2), 0.08, PELO, n=18)  # la coleta
    ball(n, (0, 0.29, 0.06), (0.06, 0.055, 0.15), PELO, n=18)
    ring(n, (0, 0.21, 0.2), 0.05, 0.016, MOSTAZA, rot=FRONT)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, "rotation_euler", lambda f: (deg(guion.inclina(f)), 0, deg(guion.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in guion.cabeza(f)))


# Montaje ---------------------------------------------------------------------------------------------


def anima_cinta(escena):
    listones, tambores = hacer_cinta(escena)
    graba(listones, "location", lambda f: (X0 + 0.05 + (VIAJE(f) - X_INI) % PASO, 0, T))
    for t in tambores:
        graba(t, "rotation_euler", lambda f: (0, (VIAJE(f) - X_INI) / 0.1, 0))


def anima_arco(escena):
    lector, piloto, aro, parado = hacer_arco(escena)
    graba(lector, "rotation_euler", lambda f: (0, deg(LECTOR(f)), 0))
    visible(piloto, entre((18, 32)))
    graba(aro, "location", lambda f: (0, 0, ARO(f) - S))
    visible(parado, entre((83, 100)))


def anima_panel(escena, giro):
    """La mitad de la persona enseña gris y, vuelta, menta. La del equipo cambia de caras en los cortes."""
    mitades, caras = hacer_panel(escena, giro)
    graba(mitades[0], "rotation_euler", lambda f: (0, 0, deg(MITAD_1(f))))
    graba(mitades[1], "rotation_euler", lambda f: (0, 0, deg(MITAD_2(f))))
    visible(caras[1, "gris"], entre((1, 100)))
    visible(caras[1, "menta delante"], entre((101, FIN)))
    visible(caras[1, "menta"], entre((1, 66)))
    visible(caras[1, "coral"], entre((67, FIN)))


def anima_barrera(escena):
    brazo, pilotos = hacer_barrera(escena)
    graba(brazo, "rotation_euler", lambda f: (deg(BARRERA(f)), 0, 0))
    visible(pilotos["menta"], lambda f: BARRERA(f) >= 60)
    visible(pilotos["coral"], entre((91, 100)))
    visible(pilotos["ambar"], lambda f: BARRERA(f) < 60 and not 91 <= f <= 100)


def anima_portatil(escena):
    ve, asiento, bisagra, cian, gris = hacer_portatil(escena)
    graba(ve, "location", lambda f: portatil(f)[0])
    graba(ve, "rotation_euler", lambda f: (0, 0, deg(portatil(f)[1])))
    graba(asiento, "scale", _FORMA)
    graba(bisagra, "rotation_euler", lambda f: (deg(ESCUDO_G(f)), 0, 0))
    graba(bisagra, "scale", lambda f: (LATE(f),) * 3)
    visible(cian, lambda f: ESCUDO_G(f) < 45)
    visible(gris, lambda f: ESCUDO_G(f) >= 45)


def anima_credenciales(escena, giro):
    """La acreditación, que descansa en el pecho y sube en la mano, y la ficha violeta del segundo factor."""
    a = group("Acreditación", escena)
    box(a, Z, (0.2, 0.016, 0.26), MARFIL, 0.006)
    box(a, (0, 0, 0.095), (0.208, 0.024, 0.05), VIOLETA, 0.006)
    box(a, (0, 0, 0.135), (0.07, 0.03, 0.03), brass(), 0.006)
    box(a, (-0.045, -0.006, -0.02), (0.075, 0.016, 0.09), GRIS, 0.004)
    for z in (0.0, -0.045):
        box(a, (0.045, -0.006, z), (0.07, 0.016, 0.016), GRIS_2, 0.004)
    hacia = pista((1, 0.0), (6, 0.0), (9, 1.0), (12, 1.0), (14, 0.0))  # de mirar con ella a mirar a la cámara
    graba(a, "location", lambda f: TECNICA.lleva("acreditacion", f))
    graba(a, "rotation_euler", lambda f: (deg(TECNICA.inclina(f)) * (1 - hacia(f)), 0,
                                          deg(mezcla(TECNICA.rumbo(f), giro, hacia(f)))))
    ve = group("Ficha a la vista", escena)
    g = group("Ficha", ve, Z, (0, 0, deg(giro)))
    cyl(g, Z, 0.17, 0.05, lit(VIOLETA, 0.5), 0.015, FRONT, n=48)
    ring(g, (0, -0.027, 0), 0.125, 0.012, PORCELANA, rot=FRONT)
    box(g, (0, 0, 0.14), (0.05, 0.06, 0.09), VIOLETA_2, 0.008)  # la muesca
    graba(g, "location", lambda f: TECNICA.lleva("ficha", min(f, 32)))
    visible(ve, entre((15, 32)))


def build(parent, cfg):
    base(parent, RADIO, accent=VIOLETA)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(escena)
    mata = hacer_planta(escena)
    hacer_bandejas(escena)
    anima_cinta(escena)
    anima_arco(escena)
    anima_panel(escena, giro)
    anima_barrera(escena)
    anima_portatil(escena)
    hacer_persona(escena, TECNICA)
    anima_credenciales(escena, giro)
    graba(mata, "rotation_euler", lambda f: (deg(0.6 * PLANTA(f)), deg(PLANTA(f)), 0))
    return dict(ACCIONES)
