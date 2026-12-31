"""La aplicación nueva: en la sede abre bien, pero por la VPN no llega porque falta su ficha en el tablero de filtros.

A la derecha, un quiosco frambuesa con toldo, lazo dorado y pantalla. A la izquierda, el tablero violeta con cuatro
huecos: tres llevan ficha azul y el de abajo a la derecha está vacío. Al pie, el tubo cian que sale de un portátil y
acaba en una compuerta. Al fondo, sobre una tarima, el servidor con su palanca. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  sede       1 el empleado toma impulso con las tijeras y corta la cinta (8), que cae a los lados     reposo 12-13
            14 alza las tijeras; la pantalla sube del mostrador (19) y se encienden las bombillas     reposo 22-23
            24 se acerca y la toca (28): sale el disco menta y el quiosco da un bote                  reposo 33-34
  hueco     35 la carta corre por el tubo, choca con la compuerta (43) y vuelve atrás                 reposo 47-48
            49 las tres fichas azules dan una vuelta en cadena                                        reposo 60
            61 un marco coral cae sobre el hueco vacío (64) y late dos veces; ella lo señala          reposo 69-70
  reinicia  71 el empleado salta a la palanca (75) y tira de ella hasta abajo (79)                    reposo 81-82
            83 el servidor se apaga y se agacha (86), y se yergue de un salto (90)                    reposo 93-94
            95 la carta vuelve a chocar con la compuerta cerrada (100); los dos se encogen de hombros reposo 103-104
  permite  105 ella levanta la ficha azul gigante por encima de la cabeza (112)                       reposo 115-116
           117 la lanza en arco y encaja en el hueco (124); se va el coral y se enciende el farol     reposo 126-127
           128 la compuerta sube; la carta cruza (132) y llega al quiosco (136): bote y disco menta   reposo 139-140
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.5, -34, 20)
ACCIONES = dict(sede=[1, 34], hueco=[35, 70], reinicia=[71, 104], permite=[105, 140])
# Las tijeras atrás y al corte, la pantalla pasada, el disco pasado, el choque, las fichas a media vuelta, el marco
# grande, el salto a la palanca, el servidor agachado y estirado, la ficha en alto y en vuelo, y la carta en el arco.
EXTREMOS = [4, 8, 10, 17, 19, 31, 43, 52, 56, 62, 66, 75, 87, 90, 100, 112, 119, 121, 130, 134, 138]
LATE_ANCHORS = {"sede": 31, "permite": 124}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "quiosco": (1.1525, -1.7552, 2.08),  # el toldo, por delante (siempre)
    "tablero": (-1.4632, 1.471, 2.76),  # la primera ficha, arriba a la izquierda (siempre; quieta salvo en 49-55)
    "hueco1": (-0.7766, 1.2363, 1.68),  # el centro del cuarto hueco (vacío en 1-123; con la ficha, desde 124)
    "compuerta": (-1.0129, 0.0048, 0.98),  # la hoja cerrada (1-128)
    "servidor": (0.9783, 0.3775, 2.26),  # el piloto grande del servidor (siempre)
    "sede": (1.0063, -0.8121, 3.1),  # el disco menta sobre el tejado (31-34 y 138-140)
    "hueco": (-0.838, 1.1105, 2.08),  # el borde de arriba del hueco vacío (con el marco coral, 62-123)
    "reinicia": (0.639, 0.7149, 1.38),  # el eje de la palanca (siempre)
    "permite": (-0.8117, 1.1644, 1.48),  # la ficha del quiosco, encajada (124-140)
    "foco": (0.0, 0.0, 1.5),  # el centro de la escena
}

S = 0.36  # suelo: la losa azul hielo, sobre la tapa de la peana
FIN = ACCIONES["permite"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen, y el fondo
GIRO = "rotation_euler"

HIELO, HIELO_2, HIELO_3 = "#cfe6f2", "#a9cde0", "#e4f2f8"
FRAMB, FRAMB_2, FRAMB_3 = "#a03a5e", "#bd5478", "#742643"
CREMA, MARFIL, MARFIL_2 = "#f6ead2", "#f1e7d0", "#dccdaa"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
ORO, ORO_2, AMBAR = "#e3ad3f", "#c48a2a", "#f0a73c"
AZUL, AZUL_2, TINTA, NOCHE = "#2f6fb5", "#22528a", "#2f4f8f", "#232a45"
GRAFITO, GRIS, SOMBRA = "#4a4f5c", "#7b8494", "#1c1f26"
MADERA, MADERA_2, HOJA, HOJA_2 = "#c99b66", "#94683f", "#3f8f6c", "#63b184"

# Quiosco. Sus piezas van en coordenadas propias: x de lado, -y al frente, z desde el suelo.
QUIOSCO, QUIOSCO_G, QW, QF, QH = (1.72, -0.1), -12.0, 1.4, 0.9, 2.2
MOSTRADOR, CINTA_Z, CINTA_Y, BALDA_Z = 0.86, 0.75, -0.6, 0.27
PANTALLA_Y, PANTALLA_H, BAJADA, BOTON = -0.34, 0.72, 0.8, (-0.36, 0.22)
# Tablero, compuerta y tubo.
TABLERO, TABLERO_G, TW, TH, TABLERO_Z = (-1.7, 0.6), 8.0, 1.5, 1.9, 0.8
FW, FH = 0.56, 0.7  # ficha
HUECOS = ((-0.36, 1.38), (0.36, 1.38), (-0.36, 0.52), (0.36, 0.52))  # el último, vacío
COMPUERTA, COMPUERTA_G, SUBIDA = (-0.8, -0.52), -45.0, 0.71
TUBO, TUBO_R, TUBO_Z = ((-2.18, -1.2), (-1.55, -1.4), (-0.86, -0.58)), 0.39, S + 0.5
CW, CH = 0.56, 0.4  # carta
PORTATIL = (-2.4, -0.42)
# Tarima, servidor y palanca.
TARIMA_H, SERVIDOR, SERVIDOR_H = 0.4, (0.6, 1.2), 1.85
PIVOTE, PALANCA_L = (0.13, 1.02, S + TARIMA_H + 0.62), 0.5
# Personas.
EP, HOMBRO, BRAZO = 0.8, (0.24, -0.02, 0.86), 0.43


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def ancho(k):
    """Lo que se ensancha una pieza cuando su altura se multiplica por `k`."""
    return 1.5 - 0.5 * k


# El quiosco se agacha, salta y se asienta: `QK` es su altura y `QS`, lo que se despega del suelo.
QK = pista((7, 1.0), (8, 0.975), (10, 1.0), (14, 1.0), (15, 0.95), (19, 1.03), (21, 0.99), (22, 1.0), (27, 1.0),
           (28, 0.92), (30, 1.05), (31, 0.95), (33, 1.0), (135, 1.0), (136, 0.92), (137, 1.04), (138, 0.95), (139, 1.0))
QS = pista((28, 0.0), (30, 0.13), (31, 0.0), (136, 0.0), (137, 0.13), (138, 0.0))


def en_quiosco(p, f=None):
    k, h = (QK(f), QS(f)) if f else (1.0, 0.0)
    x, y = gira(p[:2], QUIOSCO_G)
    return QUIOSCO[0] + x * ancho(k), QUIOSCO[1] + y * ancho(k), S + h + p[2] * k


def en_tablero(p):
    x, y = gira(p[:2], TABLERO_G)
    return TABLERO[0] + x, TABLERO[1] + y, S + TABLERO_Z + p[2]


def en_compuerta(p):
    x, y = gira(p[:2], COMPUERTA_G)
    return COMPUERTA[0] + x, COMPUERTA[1] + y, S + p[2]


def en_tubo(t):
    a, b, c = TUBO
    return tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in zip(a, b, c)) + (TUBO_Z,)


def rumbo_tubo(t):
    dx, dy = ((1 - t) * (q - p) + t * (r - q) for p, q, r in zip(*TUBO))
    return atan2(dy, dx) * 180 / pi


def _hasta_la_puerta(t):
    """Distancia del centro de la carta a la hoja de la compuerta."""
    x, y, _ = en_tubo(t)
    return gira((COMPUERTA[0] - x, COMPUERTA[1] - y), -COMPUERTA_G)[1]


TOPE = next(i / 200 for i in range(200) if _hasta_la_puerta(i / 200) < 0.235)  # la carta toca la hoja con la esquina

# La carta: dos choques contra la compuerta y, en `permite`, la salida.
CHOQUES = ((36, 43, 0.06, 0.14), (95, 100, 0.3, 0.3))  # sale, choca, desde dónde y adónde vuelve
ESPERA = 0.3
CRUZA, LLEGA = 132, 136
FUERA = en_compuerta((0.0, 0.2, TUBO_Z - S))
BALDA = (0.0, CINTA_Y, BALDA_Z + 0.03 + CH / 2)
SALTO = dict(valores_lanza(CRUZA, LLEGA, FUERA, en_quiosco(BALDA), 0.42))
_ARRANCA = pista((128, ESPERA), (129, ESPERA - 0.05), (130, 0.45))


def _recorrido(f):
    """Por dónde va la carta dentro del tubo, de 0 a 1."""
    for sale, choca, u0, u1 in CHOQUES:
        if sale <= f <= choca:
            return u0 + (TOPE - u0) * ((f - sale) / (choca - sale)) ** 1.7
        if choca < f <= choca + 4:
            return u1 + (TOPE - u1) * (1 - (f - choca) / 4) ** 2
    return CHOQUES[0][2 if f < 43 else 3] if f < 71 else _ARRANCA(f)


CARTA_Z = pista((43, 0.0), (45, 0.07), (47, 0.0), (52, 0.0), (54, 0.05), (56, 0.0), (64, 0.0), (65, 0.06), (67, 0.0),
                (100, 0.0), (102, 0.07), (103, 0.0), (124, 0.0), (125, 0.08), (126, 0.0))
CARTA_G = pista((36, 0.0), (41, 12.0), (43, -4.0), (45, -20.0), (47, -9.0), (70, -9.0), (71, 0.0), (95, 0.0),
                (99, 12.0),
                (100, -4.0), (102, -22.0), (103, -9.0), (104, -9.0), (105, 0.0), (128, 0.0), (129, -9.0), (131, 12.0),
                (134, 6.0), (136, 0.0))
CARTA_X = pista((42, 1.0), (43, 0.7), (45, 1.08), (46, 1.0), (99, 1.0), (100, 0.7), (102, 1.08), (103, 1.0), (135, 1.0),
                (136, 1.12), (137, 0.95), (138, 1.0))
CARTA_R = pista((131, 0.0), (136, QUIOSCO_G))


def carta(f):
    if f >= LLEGA:
        return en_quiosco(BALDA, f)
    if f >= CRUZA:
        return SALTO[f]
    if f == CRUZA - 1:
        return en_tubo(0.97)
    return suma(en_tubo(_recorrido(f)), (0, 0, CARTA_Z(f)))


# Compuerta: lo que sube la hoja, y el volante.
HOJA_Z = pista((128, 0.0), *valores_gesto(128, 133, 0.0, SUBIDA, 0.0, 0.09))
VOLANTE = pista((127, 0.0), (128, -14.0), (133, 300.0))

# Las fichas: cada una sale, da la vuelta y vuelve a su hueco.
VUELTAS = ((49, 55), (51, 57), (53, 59))
FICHA_Y = -0.105
MARCO = pista((61, HIDE), (62, 1.75), (64, 0.94), (65, 1.0), (66, 1.24), (67, 1.0), (68, 1.17), (69, 1.0), (98, 1.0),
              (100, 1.22), (102, 1.0), (108, 1.0), (110, 1.18), (112, 1.0), (118, 1.0), (120, 1.18), (122, 1.0),
              (123, 1.0), (124, HIDE))


def vuelta(i, f):
    """(cuánto se separa del tablero, giro) de la ficha `i`."""
    a, b = VUELTAS[i]
    if not a < f < b:
        return 0.0, 0.0
    t = (f - a) / (b - a)
    return 0.5 * sin(pi * t) ** 0.6, -360 * suave(t)


# El servidor: altura, cuándo está apagado y la palanca.
SK = pista((79, 1.0), (80, 0.96), (81, 1.0), (83, 1.0), (84, 1.03), (86, 0.66), (87, 0.63), (88, 0.61), (90, 1.1),
           (91, 0.95), (93, 1.0))
APAGADO = (84, 89)
PALANCA = pista((74, -32.0), (75, -24.0), (76, -30.0), (79, -122.0), (80, -112.0), (87, -112.0), (89, -26.0),
                (91, -32.0))


def pomo(f):
    a = deg(PALANCA(f))
    return suma(PIVOTE, (PALANCA_L * sin(a), -0.07, PALANCA_L * cos(a)))


# La cinta de estreno: dos mitades de dos tramos que caen a los lados.
CORTE = 8
CAE_1 = pista((CORTE, 0.0), (11, 104.0), (12, 84.0), (13, 90.0), (19, 90.0), (20, 97.0), (22, 90.0), (28, 90.0),
              (30, 112.0), (31, 80.0), (33, 90.0))
CAE_2 = pista((CORTE, 0.0), (9, -26.0), (11, 24.0), (12, -14.0), (13, 0.0), (28, 0.0), (30, 18.0), (31, -14.0),
              (33, 0.0))


# Personas --------------------------------------------------------------------------------------------


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote) mientras anda."""
        for a, b in self.anda:
            if a < f < b:
                junta = min(1, (f - a) / 2, (b - f) / 2)
                return 26 * sin(pi * (f - a) / 3) * junta, 0.03 * junta
        return 0.0, 0.0

    def _alto(self, f):
        """(piso que pisa, lo que se despega de él; negativo si se agacha)."""
        piso = TARIMA_H if self.cuerpo(f)[1] > 0.5 else 0.0
        return piso, self.sube(f) - piso

    def suelo(self, f):
        piso, sube = self._alto(f)
        return S + piso + max(0.0, sube) + self.marcha(f)[1]

    def talla(self, f):
        """La altura del cuerpo: al agacharse se encoge y los pies siguen en el suelo."""
        return 1 + 1.5 * min(0.0, self._alto(f)[1])

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] * EP, p[1] * EP), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + p[2] * EP * self.talla(f)

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / EP, dy / EP, (p[2] - self.suelo(f)) / EP / self.talla(f)

    def tramo(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f < b[0]:
                return a, b
        return (filas[-1],) * 2 if f >= filas[-1][0] else (filas[0],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo. Entre dos gestos el brazo no se encoge: da un rodeo."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.62 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
ALTAS = {s: (s * 0.46, -0.16, 1.24) for s in (-1, 1)}
ABIERTAS = {s: (s * 0.6, -0.26, 0.86) for s in (-1, 1)}
PECHO = {s: (s * 0.1, -0.34, 0.8) for s in (-1, 1)}

# Tijeras. `TIJERA_G` es el giro de las hojas hacia la derecha; el mango va a la mano y el corte, a la cinta.
TIJERA_G = pista((1, 52.0), (4, 40.0), (7, 62.0), (10, 62.0), (15, -16.0), (17, -8.0), (23, -8.0), (27, -44.0),
                 (29, -44.0), (31, -14.0), (33, -20.0))
ABRE = pista((1, 16.0), (4, 32.0), (6, 32.0), (CORTE, 3.0), (10, 6.0), (13, 6.0), (16, 22.0), (18, 5.0), (28, 5.0),
             (30, 24.0), (32, 5.0))
LARGO_MANGO, LARGO_HOJA = 0.3, 0.3  # del eje al ojo y del eje al sitio donde corta
DONDE_CORTA = en_quiosco((0.05, CINTA_Y - 0.05, CINTA_Z))
ATRAS = pista((1, (-0.2, -0.1, 0.0)), (4, (-0.36, -0.16, -0.06)), (7, (0.0, 0.0, 0.0)))


def eje_tijera(f):
    a = deg(TIJERA_G(f))
    return sin(a), 0.0, cos(a)


def mango(f):
    """El centro de los dos ojos de las tijeras."""
    u = eje_tijera(min(f, 10))
    corta = tuple(p - q * (LARGO_HOJA + LARGO_MANGO) + a for p, q, a in zip(DONDE_CORTA, u, ATRAS(f)))
    return mezcla(corta, EMPLEADO.a_la_escena((-0.4, -0.14, 0.78), f), suave((f - 10) / 5))


def eje_de_tijeras(f):
    return suma(mango(f), tuple(LARGO_MANGO * c for c in eje_tijera(f)))


def ojo(lado):
    """El ojo de cada hoja, donde van los dedos."""
    def punto(f):
        a = deg(TIJERA_G(f) + lado * ABRE(f) / 2)
        x, y, z = eje_de_tijeras(f)
        return x - LARGO_MANGO * sin(a), y + 0.02 * lado, z - LARGO_MANGO * cos(a)
    return punto


def boton(f):
    """El botón grande de la pantalla, que toca el empleado."""
    return en_quiosco((BOTON[0], PANTALLA_Y - 0.09, MOSTRADOR + 0.03 + BOTON[1]), f)


JUNTO, EN_TARIMA, AL_BORDE = (0.6, -1.02), (-0.62, 0.92), (-0.5, 0.75)
EMPLEADO = Guion(
    cuerpo=((1, (0.55, -1.02)), (4, (0.46, -1.06)), (7, (0.68, -0.98)), (10, (0.68, -0.98)), (14, JUNTO), (23, JUNTO),
            (27, (0.98, -0.73)), (29, (0.98, -0.73)), (32, (0.7, -0.9)), (34, (0.7, -0.9)), (35, EN_TARIMA),
            (104, EN_TARIMA), (105, AL_BORDE)),
    rumbo=((1, 82), (10, 82), (14, 58), (20, 58), (24, 74), (27, 92), (29, 92), (32, 36), (34, 36), (35, 12),
           (42, -20), (48, -20), (62, -44), (70, -44), (71, 78), (86, 78), (93, 30), (96, -14), (104, -14),
           (105, 0), (118, -40), (127, -40), (132, 20)),
    sube=((7, 0.0), (8, -0.03), (10, 0.0), (26, 0.0), (28, 0.05), (29, 0.0), (30, 0.12), (32, 0.0), (34, 0.0),
          (35, TARIMA_H), (42, TARIMA_H),
          (43, TARIMA_H - 0.04), (44, TARIMA_H + 0.08), (46, TARIMA_H), (71, TARIMA_H), (73, TARIMA_H - 0.06),
          (75, TARIMA_H + 0.17), (76, TARIMA_H + 0.15), (79, TARIMA_H - 0.05), (81, TARIMA_H), (85, TARIMA_H),
          (86, TARIMA_H - 0.05), (89, TARIMA_H - 0.05), (91, TARIMA_H + 0.09), (93, TARIMA_H), (100, TARIMA_H),
          (102, TARIMA_H + 0.05), (103, TARIMA_H), (123, TARIMA_H), (124, TARIMA_H - 0.04), (125, TARIMA_H + 0.06),
          (126, TARIMA_H), (135, TARIMA_H), (136, TARIMA_H - 0.05), (138, TARIMA_H + 0.13), (139, TARIMA_H)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (6, 0, -20)), (4, (10, 0, -12)), (8, (12, 0, 0)), (13, (10, 0, 0)), (15, (-6, 0, 10)),
            (20, (-14, 0, 20)),
            (24, (0, 0, 0)), (28, (-6, 0, 0)), (31, (-10, 0, 0)), (34, (-4, 0, -14)), (35, (10, 0, -10)),
            (42, (16, 0, -14)), (45, (-10, 0, -10)), (48, (6, 0, -14)), (55, (-8, 0, -40)), (62, (-12, 0, -40)),
            (66, (0, 14, -30)), (70, (-6, 10, -24)), (71, (-6, 0, -14)), (75, (-18, 0, 0)), (79, (14, 0, 0)),
            (82, (-4, 0, -10)), (86, (16, 0, 0)), (90, (-22, 0, 0)), (94, (-4, 0, -14)), (100, (18, 0, -14)),
            (103, (4, 12, -8)), (104, (4, 12, -8)), (105, (12, 0, 10)), (118, (6, 0, -10)), (123, (-6, 0, -24)),
            (127, (-6, 0, -20)), (131, (14, 0, -20)), (136, (8, 0, 30)), (139, (-4, 0, 6))),
    anda=((10, 14), (23, 27), (29, 32)),
    manos={
        -1: ((1, "e", ojo(-1)), (34, "e", ojo(-1)), (35, "c", CAIDA[-1]), (42, "c", CAIDA[-1]),
             (45, "c", ABIERTAS[-1]), (48, "c", CAIDA[-1]), (71, "c", CAIDA[-1]), (74, "e", pomo), (80, "e", pomo),
             (83, "c", CAIDA[-1]), (86, "c", PECHO[-1]), (91, "c", ALTAS[-1]), (94, "c", CAIDA[-1]),
             (99, "c", CAIDA[-1]), (102, "c", ABIERTAS[-1]), (104, "c", ABIERTAS[-1]), (105, "c", CAIDA[-1]),
             (134, "c", CAIDA[-1]), (138, "c", ALTAS[-1])),
        1: ((1, "e", ojo(1)), (10, "e", ojo(1)), (13, "c", CAIDA[1]), (17, "c", (0.4, -0.3, 1.0)), (22, "c", CAIDA[1]),
            (24, "c", (0.34, -0.2, 0.9)), (27, "e", boton), (29, "e", boton), (32, "c", ALTAS[1]), (34, "c", ALTAS[1]),
            (35, "c", CAIDA[1]), (42, "c", CAIDA[1]), (45, "c", ABIERTAS[1]), (48, "c", CAIDA[1]), (62, "c", CAIDA[1]),
            (66, "c", (0.12, -0.27, 0.96)), (70, "c", (0.12, -0.27, 0.96)), (71, "c", CAIDA[1]), (74, "e", pomo),
            (80, "e", pomo), (83, "c", CAIDA[1]), (86, "c", PECHO[1]), (91, "c", ALTAS[1]), (94, "c", CAIDA[1]),
            (99, "c", CAIDA[1]), (102, "c", ABIERTAS[1]), (104, "c", ABIERTAS[1]), (105, "c", CAIDA[1]),
            (134, "c", CAIDA[1]), (138, "c", ALTAS[1])),
    },
)

# La ficha gigante: en el suelo delante de ella, por encima de la cabeza, por el aire y en su hueco.
SITIO_ELLA = (0.02, -1.98)
EN_SUELO, EN_ALTO = (0.02, -2.28, S + FH / 2 + 0.01), (0.02, -2.0, S + 1.54)
ENCAJA = en_tablero((HUECOS[3][0], FICHA_Y, HUECOS[3][1]))
LANZA, GOLPE = 119, 124
_SUBE_FICHA = pista((107, EN_SUELO), (110, suma(EN_SUELO, (0, -0.1, 0.42))), (112, suma(EN_ALTO, (0, 0, 0.09))),
                    (114, EN_ALTO), (116, EN_ALTO), (118, suma(EN_ALTO, (0.12, -0.14, -0.05))),
                    (LANZA, suma(EN_ALTO, (-0.03, 0.05, 0.1))))
VUELO = dict(valores_lanza(LANZA, GOLPE, _SUBE_FICHA(LANZA), ENCAJA, 0.62))
FICHA_G = pista((107, (0, 0, 0)), (110, (0, 9, 0)), (112, (0, -7, 0)), (114, (0, 0, 0)), (116, (0, 0, 0)),
                (118, (0, 13, 0)), (LANZA, (0, 0, 0)), (121, (14, -16, 4)), (GOLPE, (0, 0, TABLERO_G)))
_AGARRE = pista((107, -0.02), (111, -FH / 2 + 0.02))


def ficha(f):
    return _SUBE_FICHA(f) if f <= LANZA else VUELO.get(f, ENCAJA)


def borde_ficha(lado):
    """Donde la coge: los cantos y, cuando la levanta, las esquinas de abajo."""
    def punto(f):
        x, z = gira((lado * (FW / 2 + 0.02), _AGARRE(f)), -FICHA_G(f)[1])
        return suma(ficha(f), (x, 0, z))
    return punto


SENALA = {-1: (-0.62, 0.12, 1.22), 1: (0.38, -0.1, 0.62)}
HOMBROS = {s: (s * 0.56, -0.28, 0.95) for s in (-1, 1)}
ELLA = Guion(
    cuerpo=((34, (-0.14, -1.98)), (35, (-0.06, -2.0)), (43, (-0.06, -2.0)), (45, (0.12, -1.98)), (70, (0.12, -1.98)),
            (71, (0.06, -1.98)), (99, (0.06, -1.98)), (102, (0.16, -1.98)), (104, (0.16, -1.98)), (105, SITIO_ELLA)),
    rumbo=((1, 48), (8, 48), (12, 24), (15, 24), (20, 52), (34, 52), (35, -46), (48, -46), (51, -70), (58, -70),
           (62, -40), (70, -40), (71, 44), (93, 44), (97, -40), (104, -26), (105, 0), (116, 0), (118, 14),
           (120, -62), (126, -62), (129, -44), (136, 40), (140, 24)),
    sube=((8, 0.0), (10, 0.09), (12, 0.0), (28, 0.0), (29, -0.05), (31, 0.15), (33, 0.0), (42, 0.0), (43, -0.04),
          (45, 0.08), (46, 0.0), (91, 0.0), (92, 0.06), (93, 0.0), (99, 0.0), (100, -0.04), (102, 0.03), (103, 0.0),
          (105, 0.0), (107, -0.05), (109, -0.05), (112, 0.05), (114, 0.0), (117, 0.0), (118, -0.06), (119, 0.05),
          (120, 0.12), (122, 0.0), (135, 0.0), (136, -0.05), (138, 0.16), (139, 0.0)),
    cabeza=((1, (-8, 0, 20)), (8, (-4, 0, 20)), (13, (-6, 0, 24)), (15, (-10, 0, 30)), (20, (-20, 0, 30)),
            (28, (-12, 0, 30)), (31, (-18, 0, 16)), (34, (-8, 0, 10)), (35, (4, 0, -14)), (39, (4, 0, -4)),
            (43, (4, 0, 14)), (45, (-10, 0, 6)), (48, (4, 0, 0)), (52, (-18, 0, -28)), (56, (-18, 0, -12)),
            (60, (-14, 0, -28)), (64, (-22, 0, -34)), (67, (-12, -10, -24)), (70, (-12, -10, -24)), (71, (-10, 0, 40)),
            (79, (-6, 0, 40)), (86, (4, 0, 40)), (90, (-20, 0, 40)), (94, (-8, 0, 20)), (100, (8, 0, 0)),
            (102, (6, 14, 14)), (104, (6, 14, 14)), (105, (16, 0, 0)), (108, (20, 0, 0)), (112, (-20, 0, 0)),
            (116, (-10, 0, 0)), (121, (-16, 0, -24)), (124, (-14, 0, -40)), (127, (-10, 0, -40)), (131, (6, 0, -20)),
            (136, (-8, 0, 16)), (139, (-10, 0, 4))),
    anda=(),
    manos={
        s: ((8, "c", PECHO[s]), (10, "c", ABIERTAS[s]), (12, "c", PECHO[s]), (19, "c", PECHO[s]),
            (21, "c", (s * 0.36, -0.36, 0.98)), (23, "c", PECHO[s]), (28, "c", PECHO[s]), (31, "c", ALTAS[s]),
            (34, "c", ALTAS[s]), (35, "c", CAIDA[s]), (42, "c", CAIDA[s]), (45, "c", ABIERTAS[s]), (48, "c", CAIDA[s]),
            (61, "c", CAIDA[s]), (65, "c", SENALA[s]), (70, "c", SENALA[s]), (71, "c", CAIDA[s]), (89, "c", CAIDA[s]),
            (91, "c", ABIERTAS[s]), (94, "c", CAIDA[s]), (99, "c", CAIDA[s]), (102, "c", HOMBROS[s]),
            (104, "c", HOMBROS[s]), (105, "e", borde_ficha(s)), (LANZA, "e", borde_ficha(s)),
            (120, "c", (s * 0.26, -0.4, 1.26)), (126, "c", CAIDA[s]), (134, "c", CAIDA[s]), (138, "c", ALTAS[s]))
        for s in (-1, 1)
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, z = HUECOS[3]
    escena = dict(
        quiosco=en_quiosco((0.36, -QF / 2 - 0.2, 1.72)),
        tablero=en_tablero((-0.36, -0.15, 1.6)),
        hueco1=en_tablero((x, -0.06, z)),
        compuerta=en_compuerta((0.0, -0.06, 0.62)),
        servidor=(SERVIDOR[0], SERVIDOR[1] - 0.34, S + TARIMA_H + 1.5),
        sede=en_quiosco((-0.42, -0.1, QH + 0.54)),
        hueco=en_tablero((x, -0.2, z + 0.4)),
        reinicia=(PIVOTE[0], PIVOTE[1] - 0.07, PIVOTE[2]),
        permite=en_tablero((x, -0.14, z - 0.2)),
        foco=(0.0, 0.0, 1.5),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) if k != "foco" else p for k, p in escena.items()}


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
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def visto(par, pos, r, grueso=0.028, color=PORCELANA):
    """Un visto en relieve, de cara al frente."""
    x, y, z = pos
    line(par, [(x - 0.46 * r, y, z), (x - 0.12 * r, y, z - 0.36 * r), (x + 0.5 * r, y, z + 0.38 * r)], grueso, color)


def lazo(par, color, r):
    """Lazo de dos bucles, dos puntas y nudo, de cara al frente, con el nudo en el origen."""
    for s in (-1, 1):
        b = group("Bucle", par, (s * r, 0, r * 0.36), (0, deg(-s * 24), 0), (1.25, 1, 0.86))
        ring(b, Z, r * 0.72, r * 0.24, color, rot=FRONT)
        box(par, (s * r * 0.5, 0.01, -r * 0.5), (r * 0.42, r * 0.14, r * 1.0), color, r * 0.08, (0, deg(-s * 32), 0))
    ball(par, (0, -r * 0.14, 0), (r * 0.42, r * 0.36, r * 0.42), ORO_2)


def hacer_suelo(e):
    """Losa azul hielo con juntas, y las losetas que van de la compuerta al quiosco."""
    cyl(e, (0, 0, S - 0.006), 2.84, 0.012, HIELO, 0.004, n=112)
    for r in (2.62, 2.5):
        ring(e, (0, 0, S + 0.001), r, 0.009, HIELO_2)
    for k in range(6):
        t = k / 5
        x, y = -0.42 + 1.42 * t, -0.42 - 0.62 * sin(pi * (0.12 + 0.62 * t))
        cyl(e, (x, y, S + 0.004), 0.15, 0.012, (CELESTE, HIELO_3)[k % 2], 0.004, n=36)


def hacer_quiosco(e):
    """El quiosco. Devuelve el grupo que bota, la pantalla, el botón, las bombillas encendidas, el lazo y el disco."""
    raiz = group("Quiosco", e, (*QUIOSCO, S), (0, 0, deg(QUIOSCO_G)))
    q = group("Cuerpo del quiosco", raiz)
    box(q, (0, 0, 0.05), (QW + 0.1, QF + 0.1, 0.1), FRAMB_3, 0.025)
    box(q, (0, 0, 0.45), (QW, QF, 0.74), FRAMB, 0.04)
    for s in (-1, 1):  # cuarterones con pomo
        box(q, (s * 0.34, -QF / 2 - 0.006, 0.46), (0.6, 0.03, 0.56), FRAMB_2, 0.012)
        box(q, (s * 0.34, -QF / 2 - 0.016, 0.46), (0.5, 0.026, 0.46), FRAMB, 0.01)
        box(q, (s * (QW / 2 + 0.006), 0, 0.46), (0.03, 0.66, 0.54), FRAMB_2, 0.012)
        cyl(q, (s * 0.6, -QF / 2 - 0.035, 0.16), 0.026, 0.03, brass(), 0.008, FRONT, n=16)
    # Balda de latón donde se recibe la carta, con dos escuadras.
    box(q, (0, CINTA_Y - 0.015, BALDA_Z), (0.82, 0.24, 0.04), brass(), 0.012)
    box(q, (0, CINTA_Y - 0.131, BALDA_Z + 0.03), (0.84, 0.022, 0.07), brass(ORO_2), 0.008)
    for s in (-1, 1):
        box(q, (s * 0.3, CINTA_Y + 0.03, BALDA_Z - 0.08), (0.045, 0.16, 0.12), brass(ORO_2), 0.01)
    # Mostrador, con la ranura por donde sube la pantalla.
    box(q, (0, -0.02, MOSTRADOR), (QW + 0.12, QF + 0.1, 0.08), CREMA, 0.025)
    box(q, (0, -QF / 2 - 0.072, MOSTRADOR - 0.002), (QW + 0.06, 0.012, 0.026), brass(), 0.004)
    box(q, (0, PANTALLA_Y, MOSTRADOR + 0.042), (1.14, 0.12, 0.012), NOCHE, 0.004)
    # Paredes, fondo con estante y dintel.
    alto = QH - MOSTRADOR - 0.2
    box(q, (0, 0.39, MOSTRADOR + 0.03 + alto / 2), (QW - 0.02, 0.1, alto), FRAMB_3, 0.02)
    for s in (-1, 1):
        box(q, (s * (QW / 2 - 0.05), 0.08, MOSTRADOR + 0.03 + alto / 2), (0.1, 0.7, alto), FRAMB, 0.02)
        cyl(q, (s * (QW / 2 - 0.05), -0.34, MOSTRADOR + 0.03 + alto / 2), 0.034, alto, brass(), 0.008, n=20)
    box(q, (0, 0.26, 1.38), (1.18, 0.18, 0.04), MADERA, 0.01)
    for x, w, h, color in ((-0.4, 0.16, 0.2, CREMA), (-0.18, 0.12, 0.28, AZUL), (0.12, 0.2, 0.16, AMBAR),
                           (0.4, 0.14, 0.24, NIEBLA)):
        box(q, (x, 0.25, 1.401 + h / 2), (w, 0.12, h), color, 0.02)
    box(q, (0, 0.0, QH - 0.1), (QW + 0.1, QF + 0.04, 0.24), FRAMB, 0.035)
    box(q, (0, 0.0, QH + 0.03), (QW + 0.18, QF + 0.12, 0.06), CREMA, 0.02)
    # Toldo a rayas con vuelta festoneada.
    n = 7
    for k in range(n):
        x, color = (k - (n - 1) / 2) * (QW + 0.12) / n, (FRAMB_2, CREMA)[k % 2]
        box(q, (x, -QF / 2 - 0.16, QH - 0.26), ((QW + 0.12) / n - 0.004, 0.36, 0.035), color, 0.01, (deg(31), 0, 0))
        cyl(q, (x, -QF / 2 - 0.315, QH - 0.37), (QW + 0.12) / n / 2 - 0.003, 0.032, color, 0.008, FRONT, n=28)
    luces = group("Bombillas encendidas", q)
    for k in range(6):
        x = -0.6 + k * 0.24
        ball(q, (x, -QF / 2 - 0.036, QH - 0.07), 0.034, NIEBLA, n=16)
        ball(luces, (x, -QF / 2 - 0.04, QH - 0.07), 0.042, lit("#ffd980", 1.6), n=16)
    # Pantalla que sube del mostrador.
    p = group("Pantalla", q, (0, PANTALLA_Y, MOSTRADOR + 0.03))
    m = PANTALLA_H / 2
    box(p, (0, 0, m), (1.06, 0.06, PANTALLA_H), GRAFITO, 0.024)
    box(p, (0, -0.031, m), (0.97, 0.014, PANTALLA_H - 0.09), lit("#3f9bd0", 0.45), 0.005)
    box(p, (0, -0.042, PANTALLA_H - 0.11), (0.9, 0.012, 0.075), PORCELANA, 0.004)
    for k, w in enumerate((0.46, 0.34, 0.42)):
        box(p, (-0.02 + w / 2, -0.042, 0.47 - k * 0.12), (w, 0.012, 0.062), (PORCELANA, NIEBLA, NIEBLA)[k], 0.004)
    b = group("Botón", p, (BOTON[0], -0.05, BOTON[1]))
    cyl(b, Z, 0.115, 0.04, ORO, 0.012, FRONT, n=36)
    cyl(b, (0, -0.022, 0), 0.08, 0.02, CREMA, 0.006, FRONT, n=32)
    nudo = group("Lazo", q, (0.3, -0.575, QH + 0.1))
    lazo(nudo, ORO, 0.26)
    # Disco menta sobre un vástago que sale del tejado.
    d = group("Disco menta", q, (-0.4, 0.02, QH + 0.05))
    cyl(d, (0, 0, 0.1), 0.028, 0.22, brass(), 0.006, n=16)
    cyl(d, (0, 0, 0.54), 0.34, 0.07, lit(mint, 0.5), 0.02, FRONT, n=64)
    ring(d, (0, -0.036, 0.54), 0.28, 0.014, PORCELANA, rot=FRONT)
    visto(d, (0, -0.05, 0.54), 0.3, 0.032)
    return q, p, b, luces, nudo, d


def hacer_cinta(q):
    """Las dos mitades de la cinta de estreno. Devuelve el conjunto y [(primer tramo, segundo tramo, lado)]."""
    todo, mitades, largo = group("Cinta de estreno", q), [], 0.36
    for s in (-1, 1):
        x = s * (QW / 2 + 0.04)
        box(q, (x, CINTA_Y + 0.075, CINTA_Z), (0.07, 0.15, 0.07), brass(), 0.015)
        a = group("Tramo", todo, (x, CINTA_Y, CINTA_Z))
        cyl(a, (0, -0.016, 0), 0.05, 0.07, brass(ORO_2), 0.012, FRONT, n=24)
        box(a, (-s * largo / 2, 0, 0), (largo + 0.02, 0.022, 0.17), ORO, 0.008)
        box(a, (-s * largo / 2, -0.013, 0), (largo - 0.03, 0.012, 0.05), CREMA, 0.004)
        b = group("Tramo suelto", a, (-s * largo, 0, 0))
        box(b, (-s * 0.175, 0.003, 0), (0.35, 0.022, 0.165), ORO, 0.008)
        box(b, (-s * 0.175, -0.01, 0), (0.344, 0.012, 0.05), CREMA, 0.004)
        if s < 0:
            escarapela = group("Escarapela", b, (0.19, -0.03, 0))
            cyl(escarapela, Z, 0.15, 0.036, ORO_2, 0.012, FRONT, n=12)
            cyl(escarapela, (0, -0.024, 0), 0.1, 0.03, ORO, 0.01, FRONT, n=32)
            cyl(escarapela, (0, -0.042, 0), 0.05, 0.022, FRAMB_2, 0.006, FRONT, n=24)
        mitades.append((a, b, s))
    return todo, mitades


def hacer_ficha(par, icono):
    """Ficha azul con un dibujo en relieve: sobre, carpeta, calendario o el quiosco nuevo."""
    g = group("Ficha", par)
    box(g, Z, (FW, 0.07, FH), AZUL, 0.022)
    for s in (-1, 1):
        box(g, (0, s * 0.034, 0), (FW - 0.09, 0.016, FH - 0.09), AZUL_2, 0.006)
    y = -0.05
    if icono == "sobre":
        box(g, (0, y, 0), (0.34, 0.024, 0.24), PORCELANA, 0.01)
        for s in (-1, 1):
            box(g, (s * 0.078, y - 0.014 - s * 0.002, 0.035), (0.2, 0.012, 0.02), AZUL, 0.004, (0, s * deg(33), 0))
    elif icono == "carpeta":
        box(g, (-0.08, y, 0.11), (0.17, 0.02, 0.09), AMBAR, 0.008)
        box(g, (0, y - 0.003, -0.02), (0.36, 0.024, 0.24), AMBAR, 0.012)
        box(g, (0, y - 0.017, 0.045), (0.3, 0.01, 0.025), CREMA, 0.004)
    elif icono == "calendario":
        box(g, (0, y, -0.02), (0.32, 0.024, 0.3), PORCELANA, 0.012)
        box(g, (0, y - 0.004, 0.115), (0.325, 0.026, 0.075), CELESTE, 0.01)
        for i in range(3):
            for j in range(2):
                box(g, (-0.095 + 0.095 * i, y - 0.014, 0.01 - 0.1 * j), (0.06, 0.012, 0.06), GRIS, 0.004)
    else:
        box(g, (0, y, -0.1), (0.3, 0.024, 0.14), FRAMB_2, 0.008)
        for s in (-1, 1):
            box(g, (s * 0.13, y + 0.001, 0.03), (0.035, 0.022, 0.14), FRAMB_2, 0.005)
        for k in range(3):
            box(g, ((k - 1) * 0.127, y - 0.006, 0.13), (0.124, 0.03, 0.1), (CREMA, FRAMB_2)[k % 2], 0.008)
        ball(g, (0, y - 0.006, 0.215), (0.05, 0.02, 0.05), ORO, n=18)
    return g


def hacer_tablero(e):
    """Tablero violeta sobre dos postes. Devuelve el panel que tiembla, tres fichas, el marco y el farol encendido."""
    raiz = group("Tablero", e, (*TABLERO, S), (0, 0, deg(TABLERO_G)))
    for s in (-1, 1):
        box(raiz, (s * 0.58, 0.04, 0.03), (0.3, 0.46, 0.06), VIOLETA_3, 0.018)
        box(raiz, (s * 0.58, 0.05, 0.45), (0.14, 0.14, 0.82), VIOLETA, 0.02)
        ring(raiz, (s * 0.58, 0.05, 0.12), 0.1, 0.02, brass())
    box(raiz, (0, 0.05, 0.5), (1.1, 0.06, 0.09), VIOLETA_3, 0.015)
    t = group("Panel", raiz, (0, 0, TABLERO_Z))
    box(t, (0, 0.05, TH / 2), (TW, 0.12, TH), MARFIL, 0.03)
    for s in (-1, 1):
        box(t, (s * (TW / 2 + 0.01), 0.02, TH / 2), (0.1, 0.22, TH + 0.12), VIOLETA, 0.025)
        for z in (0.24, TH / 2, TH - 0.24):
            cyl(t, (s * (TW / 2 + 0.01), -0.096, z), 0.026, 0.024, brass(), 0.007, FRONT, n=16)
    box(t, (0, 0.024, 0.0), (TW - 0.08, 0.2, 0.1), VIOLETA_2, 0.025)
    box(t, (0, 0.03, TH + 0.05), (TW + 0.2, 0.3, 0.13), VIOLETA_3, 0.03)
    box(t, (0, 0.03, TH + 0.14), (TW - 0.1, 0.22, 0.06), PORCELANA, 0.02)
    for x, z in HUECOS:
        box(t, (x, -0.016, z), (FW + 0.07, 0.03, FH + 0.07), brass(ORO_2), 0.01)
        box(t, (x, -0.028, z), (FW + 0.02, 0.022, FH + 0.02), NOCHE, 0.006)
    for dz in (-0.2, 0.2):  # los dos pernos del hueco vacío
        cyl(t, (HUECOS[3][0], -0.046, HUECOS[3][1] + dz), 0.035, 0.03, brass(), 0.008, FRONT, n=18)
    # Farol: apagado, y encendido en menta desde que encaja la ficha.
    pie = TH + 0.17
    cyl(t, (0, 0.03, pie + 0.02), 0.17, 0.05, brass(), 0.014, n=32)
    cyl(t, (0, 0.03, pie + 0.13), 0.115, 0.19, NIEBLA, 0.015, n=32)
    luz = group("Luz del farol", t, (0, 0.03, pie + 0.13))
    cyl(luz, Z, 0.132, 0.184, lit(mint, 1.6), 0.015, n=32)
    cyl(t, (0, 0.03, pie + 0.265), 0.175, 0.09, brass(), 0.01, n=32, top=0.045)
    ball(t, (0, 0.03, pie + 0.325), 0.036, brass(), n=14)
    fichas = [hacer_ficha(t, icono) for icono in ("sobre", "carpeta", "calendario")]
    marco, rojo = group("Marco coral", t, (HUECOS[3][0], -0.185, HUECOS[3][1])), lit(coral, 0.7)
    for s in (-1, 1):
        box(marco, (s * (FW / 2 + 0.06), 0, 0), (0.09, 0.07, FH + 0.23), rojo, 0.02)
        box(marco, (0, 0, s * (FH / 2 + 0.06)), (FW + 0.06, 0.062, 0.09), rojo, 0.02)
    return t, fichas, marco, luz


def hacer_compuerta(e):
    """Compuerta de guillotina. Devuelve el bastidor, la hoja, el volante y las luces coral y menta."""
    raiz = group("Compuerta", e, (*COMPUERTA, S), (0, 0, deg(COMPUERTA_G)))
    c = group("Bastidor", raiz)
    box(c, (0, 0, 0.025), (1.22, 0.38, 0.05), VIOLETA_3, 0.015)
    for s in (-1, 1):
        for y in (-0.095, 0.095):  # dos perfiles y, entre ellos, la guía de la hoja
            box(c, (s * 0.5, y, 0.68), (0.13, 0.09, 1.3), VIOLETA, 0.02)
        box(c, (s * 0.538, 0, 0.68), (0.05, 0.12, 1.28), VIOLETA_3, 0.01)
        box(c, (s * 0.5, 0, 1.345), (0.17, 0.3, 0.05), brass(), 0.014)
        for z in (0.2, 0.62):
            cyl(c, (s * 0.5, -0.145, z), 0.028, 0.022, brass(), 0.007, FRONT, n=16)
    for y in (-0.1, 0.1):
        box(c, (0, y, 1.14), (0.9, 0.08, 0.2), VIOLETA_2, 0.02)
    h = group("Hoja", c)
    box(h, (0, 0, 0.51), (0.96, 0.06, 0.9), GRIS, 0.016)
    for z in (0.2, 0.5, 0.8):
        box(h, (0, -0.036, z), (0.84, 0.024, 0.09), GRAFITO, 0.01)
        for x in (-0.34, 0.34):
            cyl(h, (x, -0.052, z), 0.024, 0.02, brass(), 0.006, FRONT, n=14)
    box(h, (0, 0, 0.965), (0.5, 0.05, 0.05), brass(), 0.015)
    v = group("Volante", c, (0, -0.19, 1.14))
    cyl(c, (0, -0.155, 1.14), 0.05, 0.05, VIOLETA_3, 0.012, FRONT, n=20)
    ring(v, Z, 0.17, 0.026, brass(), rot=FRONT)
    for k in range(3):
        box(v, (0, k * 0.004, 0), (0.33, 0.024, 0.03), brass(), 0.008, (0, k * pi / 3, 0))
    cyl(v, (0, -0.02, 0), 0.05, 0.04, brass(ORO_2), 0.01, FRONT, n=20)
    luces = []
    for color in (coral, mint):
        g = group("Luz de la compuerta", c, (0.5, 0, 1.43))
        ball(g, Z, 0.075, lit(color, 1.3), n=20)
        luces.append(g)
    return c, h, v, luces


def hacer_tubo(e):
    """Tubo cian de anillos y varillas, abierto por delante como un corte. Devuelve los anillos."""
    anillos, n = [], 8
    for i in range(n):
        t = i / (n - 1) * 0.97
        g = group("Anillo del tubo", e, en_tubo(t), (0, 0, deg(rumbo_tubo(t))))
        if i in (0, n - 1):
            ring(g, Z, TUBO_R, 0.04, brass(), rot=(0, pi / 2, 0))
        else:  # abiertos por delante: se ve pasar la carta
            ring(g, Z, TUBO_R, 0.036, lit(co, 0.5), a0=deg(-62), a1=deg(188), rot=(0, pi / 2, 0))
        pie = group("Pie del tubo", e, en_tubo(t), (0, 0, deg(rumbo_tubo(t))))
        box(pie, (0, 0, -TUBO_R - 0.05), (0.07, 0.26, 0.114), CARA, 0.015)
        anillos.append(g)
    for a in (-150, -112, -74, -36, 2, 40, 70, 97):
        varilla = []
        for i in range(13):
            t = i / 12 * 0.97
            x, y, z = en_tubo(t)
            dx, dy = gira((0, TUBO_R * cos(deg(a))), rumbo_tubo(t))
            varilla.append((x + dx, y + dy, z + TUBO_R * sin(deg(a))))
        line(e, varilla, 0.046, lit("#23b4d0", 0.35))
    return anillos


def hacer_carta(e):
    g = group("Carta", e)
    box(g, Z, (CW, 0.05, CH), CREMA, 0.014)
    for s in (-1, 1):
        box(g, (s * CW * 0.235, -0.03 - s * 0.002, CH * 0.15),
        (CW * 0.57, 0.014, 0.026), GRIS, 0.005, (0, s * deg(33), 0))
    cyl(g, (0, -0.038, -0.03), 0.06, 0.024, FRAMB, 0.007, FRONT, n=24)
    return g


def hacer_portatil(e):
    """El portátil de quien teletrabaja, sobre un taburete, con el cable que entra en el tubo."""
    g = group("Taburete", e, (*PORTATIL, S), (0, 0, deg(14)))
    cyl(g, (0, 0, 0.34), 0.34, 0.05, MADERA, 0.016, n=40)
    for k in range(3):
        a = k * 2 * pi / 3 + 0.5
        cyl(g, (0.22 * cos(a), 0.22 * sin(a), 0.16), 0.03, 0.32, MADERA_2, 0.008, n=14)
    box(g, (0, -0.03, 0.387), (0.6, 0.4, 0.04), GRAFITO, 0.014)
    for j in range(3):
        box(g, (0, -0.1 + j * 0.075, 0.411), (0.5, 0.055, 0.014), GRIS, 0.005)
    t = group("Tapa", g, (0, 0.16, 0.405), (deg(-14), 0, 0))
    box(t, (0, 0, 0.21), (0.6, 0.03, 0.42), GRAFITO, 0.014)
    box(t, (0, -0.017, 0.215), (0.53, 0.012, 0.34), lit("#3f9bd0", 0.5), 0.004)
    box(t, (0, -0.026, 0.33), (0.46, 0.01, 0.05), PORCELANA, 0.004)
    box(t, (-0.1, -0.026, 0.2), (0.24, 0.01, 0.12), CREMA, 0.004)
    x, y, _ = en_tubo(0.0)
    line(e, [(PORTATIL[0] + 0.12, PORTATIL[1] - 0.24, S + 0.39), (PORTATIL[0] + 0.14, PORTATIL[1] - 0.42, S + 0.28),
             (x - 0.12, y + 0.2, S + 0.05), (x, y + 0.02, S + 0.04)], 0.02, lit(co, 0.6), soft=True)


def hacer_servidor(e):
    """Servidor sobre la tarima, con palanca. Devuelve el servidor, su cara encendida y la palanca."""
    box(e, (0.18, 1.08, S + TARIMA_H / 2 - 0.02), (1.94, 0.98, TARIMA_H - 0.04), MARFIL_2, 0.03)
    box(e, (0.18, 1.08, S + TARIMA_H - 0.02), (2.0, 1.04, 0.04), HIELO_3, 0.012)
    for k in range(5):
        box(e, (-0.6 + k * 0.4, 0.586, S + 0.19), (0.32, 0.02, 0.22), MARFIL, 0.008)
    g, h = group("Servidor", e, (*SERVIDOR, S + TARIMA_H)), SERVIDOR_H
    box(g, (0, 0, 0.04), (0.7, 0.54, 0.08), CARA, 0.02)
    box(g, (0, 0, h / 2 + 0.05), (0.78, 0.6, h - 0.06), PORCELANA, 0.05)
    box(g, (0, -0.302, h / 2 + 0.04), (0.64, 0.03, h - 0.3), TINTA, 0.012)
    box(g, (0, 0, h + 0.03), (0.84, 0.66, 0.09), CELESTE, 0.025)
    for k in range(4):
        box(g, (-0.24 + k * 0.16, 0, h + 0.082), (0.07, 0.44, 0.03), CARA, 0.008)
    luz = group("Servidor encendido", g)
    for k in range(3):
        z = 0.42 + 0.34 * k
        box(g, (0, -0.32, z), (0.52, 0.022, 0.2), SOMBRA, 0.008)
        box(g, (-0.06, -0.333, z), (0.34, 0.012, 0.035), GRAFITO, 0.004)
        box(luz, (-0.06, -0.342, z), (0.35, 0.014, 0.045), lit(co, 0.9), 0.005)
        cyl(luz, (0.19, -0.337, z), 0.032, 0.024, lit(mint, 1.4), 0.007, FRONT, n=18)
    cyl(g, (0, -0.322, 1.47), 0.13, 0.03, SOMBRA, 0.008, FRONT, n=32)
    ring(g, (0, -0.336, 1.47), 0.135, 0.016, brass(), rot=FRONT)
    cyl(luz, (0, -0.342, 1.47), 0.1, 0.03, lit(mint, 0.9), 0.01, FRONT, n=32)
    # Palanca al costado, sobre su propio soporte.
    px, py, pz = PIVOTE
    box(e, (px, py + 0.06, S + TARIMA_H + 0.33), (0.13, 0.12, 0.66), GRAFITO, 0.02)
    cyl(e, (px, py - 0.02, pz), 0.1, 0.06, brass(), 0.016, FRONT, n=32)
    p = group("Palanca", e, (px, py - 0.07, pz))
    cyl(p, (0, 0, PALANCA_L / 2), 0.032, PALANCA_L, brass(rims), 0.01, n=20)
    cyl(p, Z, 0.055, 0.06, GRAFITO, 0.012, FRONT, n=24)
    ball(p, (0, 0, PALANCA_L), 0.085, CELESTE, n=24)
    return g, luz, p


def hacer_tijeras(e):
    """Tijeras enormes con el eje en el origen y las hojas hacia arriba. Devuelve el conjunto y sus dos mitades."""
    g, mitades = group("Tijeras", e), []
    for s in (-1, 1):
        m = group("Media tijera", g, (0, s * 0.02, 0))
        box(m, (-s * 0.028, 0, 0.2), (0.085, 0.026, 0.42), brass(rims), 0.01)
        box(m, (-s * 0.018, 0, 0.45), (0.05, 0.018, 0.16), brass(rims), 0.01, (0, deg(s * 7), 0))
        box(m, (0, 0, -0.1), (0.06, 0.036, 0.22), FRAMB_2, 0.014)
        ring(m, (0, 0, -LARGO_MANGO), 0.092, 0.03, FRAMB_2, rot=FRONT)
        mitades.append((m, s))
    cyl(g, (0, -0.042, 0), 0.05, 0.03, brass(), 0.01, FRONT, n=24)
    return g, mitades


def hacer_persona(e, guion, nombre, torso, manga, piel, extra):
    """Persona articulada que sigue su guion."""
    raiz = group(nombre, e)
    c = group("Cuerpo", raiz, Z, Z, EP)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(c, "scale", lambda f: (EP, EP, EP * guion.talla(f)))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def aire_ella(c, n):
    """Informática: moño castaño, chaleco ocre abierto sobre la camisa clara y cinturón."""
    pelo = "#5a3425"
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, 0.1, 0.42), (0.11, 0.1, 0.1), pelo, n=18)
    ring(n, (0, 0.09, 0.36), 0.07, 0.02, AMBAR)
    ring(c, (0, 0, 0.9), 0.1, 0.026, CREMA)
    box(c, (0, -0.198, 0.71), (0.09, 0.03, 0.36), CREMA, 0.01, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.12, -0.19, 0.58), (0.1, 0.03, 0.1), "#a87328", 0.012, (0, 0, deg(28 * s)))
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)
    box(c, (0, -0.222, 0.465), (0.07, 0.02, 0.05), brass(), 0.008)


def aire_empleado(c, n):
    """Oficina: pelo corto gris, chaqueta azul gris con solapas y corbata lila."""
    ball(n, (0, 0.05, 0.205), (0.212, 0.18, 0.19), "#5b5d68")
    ball(n, (0.05, -0.08, 0.33), (0.13, 0.09, 0.055), "#5b5d68", n=16)
    box(c, (0, -0.196, 0.76), (0.13, 0.03, 0.26), PORCELANA, 0.01, (deg(5), 0, 0))
    box(c, (0, -0.215, 0.73), (0.05, 0.024, 0.24), "#9a86d6", 0.008, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.085, -0.2, 0.78), (0.05, 0.034, 0.22), "#6b81a3", 0.01, (deg(5), deg(-14 * s), 0))
    ball(c, (0.02, -0.225, 0.54), 0.018, brass(), n=12)


def hacer_globos(e):
    """Dos globos de estreno atados a una pesa. Devuelve el haz, que se mece."""
    x, y = 2.42, 0.72
    box(e, (x, y, S + 0.08), (0.2, 0.2, 0.16), FRAMB_3, 0.03)
    haz = group("Globos", e, (x, y, S + 0.16))
    for dx, z, r, color in ((-0.1, 2.28, 0.23, ORO), (0.15, 1.9, 0.2, CREMA)):
        line(haz, [(0, 0, 0), (dx * 0.3, 0, z * 0.5), (dx, 0, z - r * 1.16)], 0.008, GRIS, soft=True)
        ball(haz, (dx, 0, z), (r, r, r * 1.18), color, n=32)
        cyl(haz, (dx, 0, z - r * 1.2), 0.035, 0.05, color, 0.008, n=14, top=0.012)
    return haz


def hacer_planta(e):
    m = group("Maceta", e, (2.5, -0.82, S))
    cyl(m, (0, 0, 0.14), 0.13, 0.28, CREMA, 0.025, n=32, top=0.18)
    ring(m, (0, 0, 0.27), 0.175, 0.02, brass())
    cyl(m, (0, 0, 0.275), 0.155, 0.02, MADERA_2, 0.004, n=28)
    mata = group("Mata", m, (0, 0, 0.27))
    for i, (giro, incl, alto) in enumerate(((20, 8, 0.5), (95, 24, 0.4), (170, 22, 0.42), (245, 26, 0.36),
                                           (315, 24, 0.44))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.4), 0.013, alto * 0.8, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.085, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_quiosco(e):
    q, pantalla, boton_, luces, nudo, disco = hacer_quiosco(e)
    graba(q, "scale", lambda f: (ancho(QK(f)), ancho(QK(f)), QK(f)))
    graba(q, "location", lambda f: (0, 0, QS(f)))
    sube = pista((15, -BAJADA), (19, 0.07), (21, -0.015), (22, 0.0))
    graba(pantalla, "location", lambda f: (0, PANTALLA_Y, MOSTRADOR + 0.03 + sube(f)))
    tiembla(pantalla, (28, 33, (4, 0, 0)), (135, 140, (4, 0, 0)))
    hunde = pista((27, 0.0), (28, 0.028), (30, 0.0))
    graba(boton_, "location", lambda f: (BOTON[0], -0.05 + hunde(f), BOTON[1]))
    visible(luces, (20, 82), (91, FIN))
    tiembla(nudo, (8, 13, (4, 7, 0)), (18, 23, (6, 5, 0)), (28, 33, (0, 16, 0)), (135, 140, (0, 16, 0)))
    asoma = pista((28, HIDE), (30, 0.7), (31, 1.14), (32, 0.95), (33, 1.0), (34, 1.0), (35, HIDE), (136, HIDE),
                  (137, 0.7),
                  (138, 1.14), (139, 1.0))
    graba(disco, "scale", lambda f: (asoma(f),) * 3)
    todo, mitades = hacer_cinta(q)
    visible(todo, ACCIONES["sede"])
    for a, b, s in mitades:
        graba(a, GIRO, lambda f, s=s: (0, deg(-s * CAE_1(f)), 0))
        graba(b, GIRO, lambda f, s=s: (0, deg(-s * CAE_2(f)), 0))


def anima_tablero(e):
    t, fichas, marco, luz = hacer_tablero(e)
    vibra = pista((43, 0.0), (44, -2.0), (45, 1.2), (46, 0.0), (55, 0.0), (56, -1.5), (57, 0.0), (59, -1.5), (60, 0.0),
                  (63, 0.0), (64, -3.2), (65, 1.6), (66, 0.0), (100, 0.0), (101, -2.2), (102, 1.2), (103, 0.0),
                  (123, 0.0), (124, -5.5), (125, 2.5), (126, 0.0))
    graba(t, GIRO, lambda f: (deg(vibra(f)), 0, 0))
    for i, g in enumerate(fichas):
        x, z = HUECOS[i]
        graba(g, "location", lambda f, i=i, x=x, z=z: (x, FICHA_Y - vuelta(i, f)[0], z))
        graba(g, GIRO, lambda f, i=i: (deg(vuelta(i, f)[1]), 0, 0))
    graba(marco, "scale", lambda f: (MARCO(f),) * 3)
    visible(luz, (125, FIN))
    ve = group("Ficha gigante", e)
    g = group("Llevada", ve)
    hacer_ficha(g, "quiosco")
    graba(g, "location", ficha)
    graba(g, GIRO, lambda f: tuple(deg(v) for v in FICHA_G(f)))
    visible(ve, ACCIONES["permite"])


def anima_paso(e):
    bastidor, hoja, volante, luces = hacer_compuerta(e)
    tiembla(bastidor, (42, 47, (4, 0, 0)), (99, 104, (4, 0, 0)), (132, 137, (2.5, 0, 0)))
    empuje = pista((42, 0.0), (43, 0.03), (45, -0.02), (46, 0.0), (99, 0.0), (100, 0.03), (102, -0.02), (103, 0.0))
    graba(hoja, "location", lambda f: (0, empuje(f), HOJA_Z(f)))
    # Arriba se recoge: entera taparía la ficha nueva.
    graba(hoja, "scale", lambda f: (1, 1, 1 - 0.45 * min(1.0, max(0.0, HOJA_Z(f) / SUBIDA))))
    graba(volante, GIRO, lambda f: (0, deg(VOLANTE(f)), 0))
    visible(luces[0], (1, 124))
    visible(luces[1], (125, FIN))
    for i, a in enumerate(hacer_tubo(e)):  # el golpe recorre los anillos hacia atrás
        def hincha(f, i=i):
            return (1 + 0.16 * max(0.0, *(1 - abs(f - g - (7 - i) * 0.45) / 1.6 for g in (43, 100))),) * 3
        graba(a, "scale", hincha)
    c = hacer_carta(e)
    graba(c, "location", carta)
    graba(c, GIRO, lambda f: (0, deg(CARTA_G(f)), deg(CARTA_R(f))))
    graba(c, "scale", lambda f: (CARTA_X(f), 1, 2 - CARTA_X(f)) if f >= 35 else (HIDE,) * 3)
    x, y, z = en_compuerta((0.0, -0.1, TUBO_Z - S))
    chispas = group("Choque", e, (x - 0.06, y - 0.34, z))
    for a in (0, 40, 90, 140, 180, 220, 320):
        sitio = (0.46 * cos(deg(a)), 0, 0.46 * sin(deg(a)))
        box(chispas, sitio, (0.24, 0.035, 0.065), lit(coral, 0.9), 0.014, (0, -deg(a), 0))
    visible(chispas, (43, 45), (100, 102))


def anima_servidor(e):
    s, luz, palanca = hacer_servidor(e)
    graba(s, "scale", lambda f: (ancho(SK(f)), ancho(SK(f)), SK(f)))
    visible(luz, (1, APAGADO[0] - 1), (APAGADO[1] + 1, FIN))
    graba(palanca, GIRO, lambda f: (0, deg(PALANCA(f)), 0))


def anima_tijeras(e):
    tijeras, mitades = hacer_tijeras(e)
    graba(tijeras, "location", lambda f: eje_de_tijeras(min(f, 34)))
    graba(tijeras, GIRO, lambda f: (0, deg(TIJERA_G(f)), 0))
    visible(tijeras, ACCIONES["sede"])
    for m, s in mitades:
        graba(m, GIRO, lambda f, s=s: (0, deg(s * ABRE(f) / 2), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(e)
    hacer_portatil(e)
    anima_quiosco(e)
    anima_tablero(e)
    anima_paso(e)
    anima_servidor(e)
    anima_tijeras(e)
    hacer_persona(e, EMPLEADO, "Empleado", "#8fa3bf", "#8fa3bf", "#d9a07a", aire_empleado)
    hacer_persona(e, ELLA, "Informática", "#c98f3a", CREMA, "#e0a67c", aire_ella)
    suave_, medio, fuerte = (1, 2, 0), (1.5, 3, 0), (2, 4.5, 0)
    tiembla(hacer_globos(e), (7, 12, medio), (17, 22, suave_), (28, 33, fuerte), (43, 48, suave_), (54, 59, suave_),
            (63, 69, suave_), (76, 81, suave_), (86, 92, fuerte), (99, 103, medio), (109, 114, suave_),
            (120, 126, suave_),
            (134, 139, fuerte))
    tiembla(hacer_planta(e), (7, 12, (3, 5, 0)), (18, 22, (2, 4, 0)), (28, 33, (4, 7, 0)), (43, 47, (2, 4, 0)),
            (87, 92, (3, 5, 0)), (99, 103, (2, 4, 0)), (120, 126, (3, 5, 0)), (134, 139, (4, 7, 0)))
    return dict(ACCIONES)
