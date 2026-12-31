"""El doble factor no es opcional: una puerta maciza con dos cerraduras, una para la llave y otra para el móvil.

En un muro marfil, la puerta azul marino con herrajes de latón. Arriba, un ojo de llave; abajo, un hueco con la forma de
un móvil; cada uno mueve su propio pasador. Con la llave sola no se abre. A la izquierda, un banco con el portátil, un
farol y una planta; a la derecha, la persona que teletrabaja y su banqueta. En `bajo`, tres escalones con una puertecita
cada uno: a todos, también al más bajo, les caen encima una llave y un móvil. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  una     1 subida a la banqueta, la persona mete la llave (6), la gira y se retira el pasador de arriba   reposo 11-12
         13 salta al suelo y aparta la banqueta (15), embiste con el hombro (18) y sale rebotada           reposo 22-23
         24 el hueco del móvil late dos veces, con un marco ámbar; la persona lo señala                    reposo 31-32
  dos    33 toma impulso y encaja el móvil en su hueco (40)                                                reposo 42-43
         44 el pasador de abajo tiembla y se retira de golpe (49); la persona se aparta                    reposo 52-53
         54 la puerta se abre de par en par (61) y la luz corre por los adoquines hasta la persona         reposo 64-66
  bajo   67 el escalón más bajo se adelanta hacia la cámara                                                reposo 76-77
         78 caen sobre su puertecita la llave (81) y el móvil (84)                                         reposo 86-87
         88 caen a la vez sobre las otras dos (91) y los tres escalones dan un bote (92-96)                reposo 98-100
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, valores_cae, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (6.0, 1.55, 22, 12)
ACCIONES = dict(una=[1, 32], dos=[33, 66], bajo=[67, 100])
# La persona en el aire al bajar y al rebotar, el hueco más grande, el impulso del móvil, el pasador pasado, la puerta
# pasada, el escalón pasado de largo, las piezas en caída y los tres escalones en lo alto del bote.
EXTREMOS = [13, 19, 25, 36, 49, 61, 73, 79, 89, 94]
LATE_ANCHORS = {"persona": 22, "podio": 67, "dos": 62, "bajo": 86}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "puerta": (-0.3584, 0.0351, 1.82),  # la aldaba, en medio de la hoja cerrada (1-56)
    "cerradura1": (0.3394, -0.1641, 1.9),  # ojo de la llave (1-56)
    "cerradura2": (0.3394, -0.1641, 1.14),  # hueco del móvil (1-56)
    "persona": (1.3626, -1.1579, 1.2736),  # la cara, tras el rebote (22-32); en `dos`, a un paso (50-66)
    "podio": (-0.0767, -1.0973, 0.7),  # frente del escalón de en medio (67-100)
    "una": (-0.007, -0.0998, 2.42),  # el pasador de arriba, ya retirado desde 11
    "dos": (0.426, 0.0705, 1.53),  # el vano, con la luz (62-66)
    "bajo": (-1.2926, -1.283, 1.91),  # la llave y el móvil sobre el escalón más bajo (86-91 y 98-100)
    "foco": (0.0, 0.0, 1.55),  # centro del encuadre
}

RADIO = 2.72  # con 6.0 de encuadre, una peana de 3.1 se saldría por los lados
S = 0.4  # suelo: la cara de arriba de los adoquines
FIN = ACCIONES["bajo"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
PUERTA_A = (1, 66)  # poses con la puerta; después, el podio
ESC = -4  # giro de la escena; la cámara queda 26 grados a su derecha
GIRO = "rotation_euler"

MARINO, MARINO_2, MARINO_3 = "#26345c", "#314273", "#1a2442"
MARFIL, MARFIL_2, SILLAR, SILLAR_2 = "#f1e7d0", "#e2d3b2", "#d8c7a4", "#c9b58d"
ADOQUINES, MORTERO, PIEDRA, PIEDRA_2 = ("#8b939f", "#9fa7b3", "#79818e"), "#5f6672", "#aebccd", "#8a9bb0"
LUZ, LATON_2 = "#ffe7a6", "#b5792f"
GRAFITO, GRIS, SOMBRA, TINTA = "#4a4f5c", "#7b8494", "#1c1f26", "#2f4f8f"
VERDE, VERDE_2, PELO, PIEL, AMBAR = "#3f8f6c", "#2f7356", "#2b2330", "#be7556", "#f0a73c"
MADERA, MADERA_2, BARRO, HOJA, HOJA_2 = "#c99b66", "#94683f", "#b9603f", "#4f8a5b", "#6fa873"

# Puerta. La hoja gira sobre su canto de atrás, a la izquierda, y se abre hacia dentro.
HOJA_L, HOJA_H, EJE = 1.58, 2.58, (-0.79, 0.19)
FRENTE = 0.01  # cara de las tablas de la hoja; la del muro está en 0.04 y la de los sillares, en 0
CX, C1, C2 = 0.35, 1.5, 0.74  # las dos cerraduras: x común y alturas sobre el suelo
P1, P2, CORRE = 2.02, 0.2, -0.42  # alturas de los pasadores y lo que se retiran
# Llave: del centro del ojo a la punta hay OJO + 0.47.
OJO = 0.17
LL_DENTRO = (CX, -0.6, S + C1)
MV_DENTRO = (CX, -0.115, S + C2)
# Persona y banqueta.
ESCALA, HOMBRO, BRAZO = 0.78, (0.24, -0.02, 0.86), 0.43
BANQUETA, APARTADA, ALTA = (0.9, -0.58), (1.8, -0.42), 0.5
SUELO, CHOQUE, QUIETA = (1.42, -1.12), (0.74, -0.52), (1.44, -1.06)
ENCAJA, MIRA = (0.88, -0.55), (1.32, -0.92)
# Podio: (x, alto) de cada escalón; el bajo avanza hacia la cámara.
ESCALONES, PODIO_Y, AVANZA = ((-1.2, 0.22), (0.0, 0.55), (1.2, 0.88)), -0.62, -0.7
ANCHO_E, FONDO_E, REPISA = 1.1, 0.96, 0.99  # la repisa, sobre la tapa del escalón
TALLA_P = (0.9, 1.25)  # llave y móvil del podio, respecto a los de la puerta
ARRIBA = 2.46  # altura sobre el suelo desde la que caen las piezas


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def temblores(*golpes):
    """Grados de una pieza que acusa varios golpes: [(inicio, fin, grados)]."""
    tabla = {}
    for a, b, g in golpes:
        for f, v in valores_sacude(a, b, g):
            tabla[f] = tabla.get(f, 0.0) + v
    return lambda f: tabla.get(f, 0.0)


def recibe(toca, hunde=0.9):
    """Un bloque que se aplasta al recibir un golpe y se recompone en dos poses."""
    return (toca - 1, 1.0), (toca, hunde), (toca + 1, 1.05), (toca + 2, 1.0)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# La llave: entra en 6 y gira de 7 a 10. `LLAVE_A` son los grados que le faltan para quedar de canto vertical.
LLAVE = pista((1, suma(LL_DENTRO, (0.0, -0.3, 0))), (3, suma(LL_DENTRO, (0.03, -0.37, 0.02))), (6, LL_DENTRO))
LLAVE_A = pista((1, -98.0), (6, -98.0), (7, -106.0), (10, 9.0), (11, 0.0))
PASADOR_1 = pista((8, 0.0), (10, CORRE - 0.03), (11, CORRE))
PASADOR_2 = pista((44, 0.0), (45, 0.03), (46, -0.04), (47, 0.02), (49, CORRE - 0.04), (50, CORRE))
HOJA_A = pista((17, 0.0), (18, 2.0), (19, -1.2), (20, 1.2), (21, -0.5), (22, 0.0), (48, 0.0), (49, 1.6), (50, -0.8),
               (51, 0.0), (54, 0.0), (56, -2.5), (61, 108.0), (63, 98.0), (64, 100.0))
LATIDO = pista((23, 1.0), (25, 1.28), (27, 0.95), (29, 1.22), (30, 0.98), (31, 1.0), (39, 1.0), (40, 0.93), (41, 1.05),
               (42, 1.0))
MOVIL = pista((33, (0.44, -0.76, S + 0.68)), (36, (0.52, -0.98, S + 0.74)), (40, MV_DENTRO))
MOVIL_G = pista((33, 26.0), (36, 34.0), (40, 0.0))
BANQ = pista((12, BANQUETA), (15, (1.84, -0.42)), (16, APARTADA))
BANQ_T = temblores((13, 22, 13))
AVANCE = pista((67, 0.0), (69, 0.07), (73, AVANZA - 0.07), (75, AVANZA))


def en_llave(f):
    """El punto del ojo por el que la coge la mano: pasa de la derecha a abajo mientras gira."""
    a = deg(LLAVE_A(f))
    return suma(LLAVE(f), (-0.18 * sin(a), -0.05, -0.18 * cos(a)))


def en_movil(f):
    return suma(MOVIL(f), (*gira((0.15, -0.08), MOVIL_G(f)), -0.12))


class Guion:
    """El papel de la persona: sitio, rumbo, alto del suelo, inclinación, encogimiento, cabeza, pasos y manos.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, lean, talla, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.lean, self.talla, self.cabeza = pista(*lean), pista(*talla), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 28 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        """Altura de los pies; al inclinarse, la persona se apoya en el canto del zapato y no lo clava."""
        return S + self.sube(f) + self.marcha(f)[1] + 0.13 * sin(deg(hypot(*self.lean(f))))

    def vuelco(self, f):
        """Giro que inclina el cuerpo hacia (x, y) de la escena."""
        x, y = self.lean(f)
        return deg(-y), deg(x), 0

    def a_la_escena(self, p, f):
        x, y = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f))
        z, (a, b, _) = p[2] * ESCALA * self.talla(f), self.vuelco(f)
        y, z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
        x, z = x * cos(b) + z * sin(b), -x * sin(b) + z * cos(b)
        return suma((x, y, z), (*self.cuerpo(f), self.suelo(f)))

    def al_cuerpo(self, p, f):
        x, y, z = suma(p, tuple(-v for v in (*self.cuerpo(f), self.suelo(f))))
        a, b, _ = self.vuelco(f)
        x, z = x * cos(b) - z * sin(b), x * sin(b) + z * cos(b)
        y, z = y * cos(a) + z * sin(a), -y * sin(a) + z * cos(a)
        x, y = gira((x, y), -self.rumbo(f))
        return x / ESCALA, y / ESCALA, z / ESCALA / self.talla(f)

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


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ALZADA = {s: (s * 0.47, -0.12, 1.22) for s in (-1, 1)}
SUSTO = {s: (s * 0.5, -0.3, 0.98) for s in (-1, 1)}


def _senal(f):
    return 1.07, -0.76, S + 0.73  # delante del hombro, hacia el hueco del móvil


PERSONA = Guion(
    cuerpo=((1, BANQUETA), (12, BANQUETA), (15, SUELO), (16, SUELO), (17, (1.14, -0.88)), (18, CHOQUE),
            (19, (1.0, -0.72)), (20, (1.28, -0.94)), (21, QUIETA), (32, QUIETA),
            (33, (0.96, -0.7)), (36, (1.0, -0.76)), (40, ENCAJA), (44, ENCAJA), (50, MIRA), (66, MIRA)),
    rumbo=((1, 238), (12, 238), (15, 262), (16, 262), (18, 278), (21, 268), (24, 300), (32, 300),
           (33, 238), (44, 238), (50, 292), (57, 292), (61, 346), (66, 346)),
    sube=((1, ALTA), (12, ALTA), (13, ALTA + 0.16), (14, 0.4), (15, 0.0), (16, 0.0), (17, 0.1), (18, 0.08), (19, 0.2),
          (20, 0.15), (21, 0.0), (58, 0.0), (60, 0.17), (62, 0.0), (66, 0.0)),
    # Inclinación del cuerpo hacia x e y de la escena, en grados.
    lean=((1, (-11, -2)), (3, (-7, -5)), (6, (-12, 2)), (11, (-9, 0)), (12, (-4, -4)), (13, (6, -6)), (15, (8, -6)),
          (16, (13, -10)), (17, (-16, 8)), (18, (-4, 12)), (19, (12, -14)), (21, (12, -8)), (22, (0, 0)), (32, (0, 0)),
          (33, (-6, 2)), (36, (3, -5)), (40, (-9, 8)), (44, (-9, 8)), (48, (9, -6)), (51, (0, 0)), (66, (0, 0))),
    talla=((1, 1.0), (11, 1.0), (12, 0.88), (13, 1.05), (14, 1.0), (15, 0.84), (16, 0.82), (17, 1.06), (18, 0.92),
           (19, 1.04), (20, 1.0), (21, 0.8), (22, 1.0), (57, 1.0), (58, 0.86), (59, 1.05), (61, 1.0), (62, 0.86),
           (63, 1.0), (66, 1.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (-6, 0, 6)), (6, (4, 0, 6)), (10, (-14, 0, 10)), (12, (-10, 0, 10)), (15, (8, 0, -10)),
            (18, (14, 0, 0)), (20, (-16, 0, 0)),
            (22, (0, 0, -30)), (25, (8, 0, -42)), (28, (14, 12, -42)), (30, (10, -8, -42)),
            (31, (12, 0, -42)), (32, (12, 0, -42)),
            (33, (12, 0, 4)), (36, (4, 0, 4)), (40, (18, 0, 4)), (44, (14, 0, 4)), (48, (-14, 0, -20)),
            (52, (0, 0, -34)), (54, (0, 0, -34)), (57, (6, 0, -34)), (61, (-14, 0, -56)), (64, (-10, 0, -50)),
            (66, (-10, 0, -50))),
    anda=((44, 50),),
    manos={
        -1: ((1, "c", CAIDA[-1]), (12, "c", CAIDA[-1]), (13, "c", SUSTO[-1]), (15, "c", (-0.34, -0.24, 0.6)),
             (18, "c", (-0.3, -0.26, 0.62)), (19, "c", SUSTO[-1]), (21, "c", (-0.56, -0.1, 0.72)),
             (23, "c", CAIDA[-1]), (26, "e", _senal), (32, "e", _senal),
             (33, "c", CAIDA[-1]), (44, "c", CAIDA[-1]), (48, "c", SUSTO[-1]), (52, "c", CAIDA[-1]),
             (57, "c", CAIDA[-1]), (60, "c", ALZADA[-1]), (66, "c", ALZADA[-1])),
        1: ((1, "e", en_llave), (11, "e", en_llave), (13, "c", SUSTO[1]), (15, "c", (0.36, 0.1, 0.52)),
            (18, "c", (0.4, -0.2, 0.6)), (19, "c", SUSTO[1]), (21, "c", (0.56, -0.1, 0.72)), (23, "c", CAIDA[1]),
            (25, "c", CAIDA[1]), (28, "c", (0.27, -0.24, 1.14)), (32, "c", (0.27, -0.24, 1.14)),
            (33, "e", en_movil), (43, "e", en_movil), (47, "c", SUSTO[1]), (52, "c", CAIDA[1]), (57, "c", CAIDA[1]),
            (60, "c", ALZADA[1]), (66, "c", ALZADA[1])),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for lado in (-1, 1):
        for f in range(1, PUERTA_A[1] + 1):
            a, b = PERSONA.tramo_mano(lado, f)
            if a[1:] == b[1:] and a[1] == "e":
                falta = hypot(*(p - q for p, q in zip(PERSONA.a_la_escena(PERSONA.mano(lado, f), f), a[2](f))))
                estira = PERSONA.brazo(lado, f)[1][2]
                if falta > 0.02 or not 0.6 < estira < 1.5:
                    salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


# Podio: cuándo cae cada pieza (llave, móvil) sobre cada escalón y cuándo saltan los tres.
CAIDAS = (((78, 83), (81, 86)), ((88, 93), (88, 93)), ((88, 93), (88, 93)))
BOTE = (92, 96)


def golpes_de(i):
    return sorted({golpe(a, b) for a, b in CAIDAS[i]})


def caida(i, k):
    """Altura, forma y primera pose visible de la pieza `k` del escalón `i`, medidas desde el pie del escalón."""
    a, b = CAIDAS[i][k]
    llega = ESCALONES[i][1] + REPISA
    sitios, formas = (dict(v) for v in valores_cae(a, b, ARRIBA, llega, 0.13))
    return (lambda f: ARRIBA if f < a else sitios.get(f, llega)), (lambda f: formas.get(f, (1, 1, 1))), a


def bote(f):
    a, b = BOTE
    t = (f - a) / (b - a)
    return 0.24 * 4 * t * (1 - t) if a < f < b else 0.0


def aplasta(i):
    """Alto del escalón `i`: acusa cada golpe, se encoge antes de saltar y otra vez al caer."""
    antes = [k for g in golpes_de(i) if g < 90 for k in recibe(g)]
    return pista(*antes, (90, 1.0), (91, 0.94 if i == 0 else 0.88), (92, 0.94), (94, 1.03), (96, 0.9), (97, 1.03),
                 (98, 1.0))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        puerta=(-0.36, FRENTE, S + 1.42),
        cerradura1=(CX, -0.14, S + C1),
        cerradura2=(CX, -0.14, S + C2),
        persona=(*QUIETA, S + 1.12 * ESCALA),
        podio=(0.0, PODIO_Y - FONDO_E / 2, S + 0.3),
        una=(0.0, -0.1, S + P1),
        dos=(0.42, 0.1, S + 1.13),
        bajo=(ESCALONES[0][0], PODIO_Y + AVANZA - 0.05, S + ESCALONES[0][1] + REPISA + 0.3),
    )
    salida = {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}
    return {**salida, "foco": (0.0, 0.0, 1.55)}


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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no lleva otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(e):
    """Adoquines grises sobre mortero. Devuelve las hiladas encendidas, de la puerta hacia fuera."""
    cyl(e, (0, 0, S - 0.045), 2.56, 0.04, MORTERO, 0.006, n=112)
    luces = [group("Hilada con luz", e) for _ in range(5)]
    for j in range(7):
        y = -0.33 - 0.36 * j
        for i in range(-5, 6):
            x = i * 0.5 + (0.25 if j % 2 else 0)
            if hypot(abs(x) + 0.235, abs(y) + 0.165) > 2.52:
                continue
            box(e, (x, y, S - 0.02), (0.475, 0.335, 0.04), ADOQUINES[(i * 2 + j * 5) % 3], 0.014)
            if j < 5 and -0.7 + 0.12 * j < x < 0.8 + 0.3 * j:
                box(luces[j], (x, y, S - 0.014), (0.481, 0.341, 0.04), lit(LUZ, 0.75), 0.014)
    return luces


def hacer_muro(e):
    """Muro marfil con cornisa y ladrillos vistos, y una ventana con reja."""
    for x, w in ((-1.51, 1.38), (1.46, 1.28)):
        box(e, (x, 0.2, S + 1.5), (w, 0.32, 3.02), MARFIL, 0.03)
        box(e, (x, 0.02, S + 0.13), (w - 0.02, 0.06, 0.26), SILLAR_2, 0.015)
    box(e, (-0.05, 0.196, S + 2.82), (2.0, 0.3, 0.37), MARFIL, 0.02)
    box(e, (-0.05, 0.18, S + 3.05), (4.4, 0.42, 0.09), SILLAR, 0.02)
    box(e, (-0.05, 0.17, S + 3.13), (4.52, 0.5, 0.08), PORCELANA, 0.02)
    for x, z in ((-1.98, 2.7), (-1.76, 2.59), (-1.95, 1.05), (1.86, 1.1), (1.63, 0.99), (1.3, 2.72), (1.52, 2.83)):
        box(e, (x, 0.04, S + z), (0.2, 0.035, 0.09), SILLAR_2, 0.01)
    v = group("Ventana", e, (1.6, 0.04, S + 2.02))
    box(v, Z, (0.6, 0.05, 0.76), SILLAR, 0.018)
    box(v, (0, -0.022, 0), (0.46, 0.02, 0.62), CARA, 0.005)
    for x in (-0.14, 0.0, 0.14):
        cyl(v, (x, -0.065, 0), 0.018, 0.64, brass(), 0.004, n=14)
    box(v, (0, -0.065, 0.06), (0.5, 0.026, 0.03), brass(), 0.006)
    box(v, (0, -0.05, -0.41), (0.72, 0.15, 0.06), PORCELANA, 0.016)


def hacer_farol(e):
    """Farol que cuelga de una ménsula de latón. Devuelve el grupo que se balancea, con el origen en el gancho."""
    x, z = -1.5, S + 2.6
    cyl(e, (x, 0.02, z - 0.02), 0.085, 0.05, brass(LATON_2), 0.012, FRONT, n=28)
    line(e, [(x, 0.02, z - 0.02), (x, -0.16, z + 0.06), (x, -0.32, z)], 0.022, brass(), soft=True)
    g = group("Farol", e, (x, -0.32, z))
    ring(g, (0, 0, -0.045), 0.04, 0.011, brass(), rot=FRONT)
    cyl(g, (0, 0, -0.13), 0.16, 0.12, brass(), 0.012, n=6, top=0.04)
    cyl(g, (0, 0, -0.33), 0.1, 0.28, lit("#ffdf9a", 0.9), 0.01, n=6, top=0.135)
    for k in range(6):
        a = k * pi / 3
        line(g, [(0.137 * cos(a), 0.137 * sin(a), -0.19), (0.102 * cos(a), 0.102 * sin(a), -0.47)], 0.01, brass())
    cyl(g, (0, 0, -0.49), 0.115, 0.04, brass(), 0.01, n=6)
    ball(g, (0, 0, -0.53), 0.03, brass(), n=14)
    return g


def hacer_planta(e):
    """Maceta de barro con una mata alta. Devuelve la mata, que se mece."""
    m = group("Planta", e, (-1.98, -0.42, S))
    cyl(m, (0, 0, 0.16), 0.13, 0.32, BARRO, 0.025, top=0.185)
    ring(m, (0, 0, 0.31), 0.18, 0.022, BARRO)
    cyl(m, (0, 0, 0.314), 0.165, 0.02, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.31))
    for i, (giro, incl, alto) in enumerate(((10, 4, 1.0), (75, 15, 0.8), (150, 13, 0.86), (225, 15, 0.7),
                                            (290, 17, 0.76), (30, 27, 0.46), (190, 29, 0.44))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.095, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_portada(par):
    """Sillares de las jambas, dintel con clave, umbral y los dos cerraderos donde entran los pasadores."""
    for s in (-1, 1):
        for k in range(6):
            w = 0.3 if k % 2 else 0.38
            box(par, (s * (0.8 + w / 2), 0.13, S + 0.218 + k * 0.434), (w, 0.26, 0.42), SILLAR if k % 2 else MARFIL_2,
                0.022)
    for k in (-2, -1, 1, 2):
        box(par, (k * 0.45 + (0.035 if k > 0 else -0.035), 0.13, S + 2.76), (0.44, 0.27, 0.3), SILLAR, 0.022)
    box(par, (0, 0.11, S + 2.79), (0.44, 0.3, 0.42), MARFIL_2, 0.024)
    cyl(par, (0, -0.05, S + 2.8), 0.12, 0.04, brass(), 0.012, FRONT, n=36)
    ball(par, (0, -0.07, S + 2.8), (0.06, 0.03, 0.06), brass(LATON_2), n=20)
    box(par, (0, 0.1, S + 0.004), (1.59, 0.5, 0.02), PIEDRA_2, 0.006)
    for z in (P1, P2):
        box(par, (0.96, -0.09, S + z), (0.22, 0.2, 0.24), brass(), 0.03)
        box(par, (0.848, -0.1, S + z), (0.014, 0.135, 0.135), ink, 0.004)
        for dz in (-0.08, 0.08):
            cyl(par, (1.0, -0.194, S + z + dz), 0.022, 0.016, brass(LATON_2), 0.005, FRONT, n=14)


def hacer_pasador(par, z):
    """Pasador de latón que corre por dos grapas. Devuelve el grupo que se desliza."""
    for x in (0.04, 0.47):
        box(par, (x, -0.065, z), (0.09, 0.17, 0.2), brass(LATON_2), 0.02)
        for dz in (-0.125, 0.125):
            box(par, (x, -0.008, z + dz), (0.1, 0.05, 0.07), brass(LATON_2), 0.012)
    g = group("Pasador", par, (0, 0, z))
    cyl(g, (0.36, -0.1, 0), 0.056, 1.28, brass(), 0.014, (0, pi / 2, 0), n=28)
    cyl(g, (-0.28, -0.1, 0), 0.075, 0.06, brass(), 0.014, (0, pi / 2, 0), n=28)
    box(g, (-0.16, -0.165, 0), (0.07, 0.1, 0.1), brass(), 0.02)
    ball(g, (-0.16, -0.235, 0), 0.055, brass(), n=20)
    return g


def piloto(par, x, z, y):
    """Piloto gris y, encima, el mismo en menta. Devuelve el encendido."""
    cyl(par, (x, y, z), 0.046, 0.03, brass(LATON_2), 0.008, FRONT, n=24)
    ball(par, (x, y - 0.014, z), (0.032, 0.016, 0.032), GRIS, n=16)
    luz = group("Piloto en menta", par, (x, y - 0.018, z))
    ball(luz, Z, (0.041, 0.024, 0.041), lit(mint, 1.7), n=18)
    return luz


def hacer_hoja(par):
    """La hoja, con el origen en su eje. Dentro, las piezas usan las coordenadas de la escena, desde el suelo."""
    h = group("Hoja", par, (*EJE, S))
    g = group("Herrajes", h, (-EJE[0], -EJE[1], 0))
    box(g, (0, 0.11, HOJA_H / 2 + 0.02), (HOJA_L, 0.16, HOJA_H - 0.02), MARINO_3, 0.02)
    paso = (HOJA_L - 0.03) / 5
    for k in range(5):  # tablas con su clavo
        x = (k - 2) * paso
        box(g, (x, 0.03, HOJA_H / 2 + 0.02), (paso - 0.022, 0.04, HOJA_H - 0.06), MARINO if k % 2 else MARINO_2, 0.012)
        cyl(g, (x, 0.0, 2.5), 0.036, 0.034, brass(), 0.012, FRONT, n=18)
    for z in (0.45, 2.27):  # bisagras de lanza
        box(g, (-0.5, -0.006, z), (0.54, 0.036, 0.11), brass(), 0.012)
        box(g, (-0.21, -0.002, z), (0.13, 0.034, 0.13), brass(), 0.012, (0, pi / 4, 0))
        for x in (-0.68, -0.5, -0.33):
            cyl(g, (x, -0.026, z), 0.026, 0.02, brass(LATON_2), 0.006, FRONT, n=14)
    cyl(g, (-0.36, -0.004, 1.6), 0.1, 0.036, brass(LATON_2), 0.012, FRONT, n=32)
    ball(g, (-0.36, -0.04, 1.6), 0.045, brass(), n=18)
    cyl(g, (-0.36, -0.002, 1.3), 0.045, 0.03, brass(LATON_2), 0.008, FRONT, n=20)
    aldaba = group("Aldaba", g, (-0.36, -0.06, 1.59))
    ring(aldaba, (0, 0, -0.14), 0.14, 0.024, brass(), rot=FRONT)
    ball(aldaba, (0, 0, -0.28), 0.042, brass(), n=18)
    # Cerradura de arriba: caja de latón con el ojo de la llave.
    c1 = group("Cerradura de la llave", g, (CX, FRENTE, C1))
    box(c1, (0, -0.06, 0), (0.5, 0.13, 0.5), brass(LATON_2), 0.035)
    cyl(c1, (0, -0.13, 0), 0.2, 0.03, brass(), 0.01, FRONT, n=48)
    ring(c1, (0, -0.146, 0), 0.165, 0.012, brass(LATON_2), rot=FRONT)
    cyl(c1, (0, -0.148, 0.035), 0.052, 0.01, ink, 0.002, FRONT, n=28)
    box(c1, (0, -0.152, -0.045), (0.054, 0.01, 0.13), ink, 0.002)
    for x, z in ((-0.2, -0.2), (-0.2, 0.2), (0.2, -0.2)):
        cyl(c1, (x, -0.128, z), 0.026, 0.014, brass(), 0.005, FRONT, n=14)
    m1 = piloto(c1, 0.198, 0.198, -0.13)
    for a, b in ((C1 + 0.24, P1), (P2, C2 - 0.35)):  # varillas de cada cerradura a su pasador
        box(g, (CX, -0.013, (a + b) / 2), (0.06, 0.05, b - a), brass(LATON_2), 0.012)
    # Cerradura de abajo: marco de latón con un hueco de la forma del móvil. Late desde el plano de la hoja.
    c2 = group("Cerradura del móvil", g, (CX, FRENTE, C2))
    box(c2, (0, -0.02, 0), (0.44, 0.045, 0.7), SOMBRA, 0.008)
    for s in (-1, 1):
        box(c2, (s * 0.205, -0.066, 0), (0.07, 0.142, 0.728), brass(), 0.024)
        box(c2, (0, -0.062, s * 0.323), (0.4, 0.142, 0.074), brass(), 0.022)
    for k in range(3):  # contactos del fondo
        box(c2, (-0.06 + 0.06 * k, -0.046, -0.2), (0.032, 0.012, 0.07), brass(), 0.003)
    ring(c2, (0, -0.044, 0.05), 0.075, 0.009, lit(co, 0.7), rot=FRONT)
    m2 = piloto(c2, 0, 0.323, -0.14)
    marco = group("Marco ámbar", c2)
    for s in (-1, 1):
        box(marco, (s * 0.262, -0.05, 0), (0.036, 0.07, 0.83), lit(AMBAR, 1.3), 0.012)
        box(marco, (0, -0.046, s * 0.392), (0.5, 0.062, 0.036), lit(AMBAR, 1.3), 0.012)
    return h, g, aldaba, c2, marco, (m1, m2), (hacer_pasador(g, P1), hacer_pasador(g, P2))


def hacer_llave(par, k=1.0):
    """Llave grande de latón, de pie: el centro del ojo en el origen y la punta hacia abajo, a OJO + 0.47."""
    g = group("Llave de pie", par, Z, Z, k)
    ring(g, Z, OJO, 0.038, brass(), rot=FRONT)
    ring(g, Z, OJO - 0.055, 0.012, brass(LATON_2), rot=FRONT)
    cyl(g, (0, 0, -OJO - 0.045), 0.066, 0.05, brass(LATON_2), 0.014, n=24)
    cyl(g, (0, 0, -OJO - 0.1), 0.052, 0.03, brass(LATON_2), 0.01, n=24)
    cyl(g, (0, 0, -OJO - 0.255), 0.037, 0.43, brass(), 0.01, n=24)
    for z, w in ((-0.41, 0.15), (-0.32, 0.105)):
        box(g, (w / 2 + 0.01, 0, -OJO + z), (w, 0.05, 0.056), brass(), 0.012)
    return g


def hacer_movil(par, pos=Z):
    """Móvil grafito con la pantalla ámbar y un visto; el origen, en su centro."""
    g = group("Móvil de cara", par, pos)
    box(g, Z, (0.3, 0.06, 0.53), GRAFITO, 0.024)
    box(g, (0, -0.028, 0.0), (0.25, 0.016, 0.44), lit(AMBAR, 0.9), 0.006)
    line(g, [(-0.07, -0.042, 0.05), (-0.018, -0.042, -0.01), (0.08, -0.042, 0.11)], 0.017, MARFIL)
    box(g, (0, -0.038, -0.13), (0.15, 0.01, 0.034), MARFIL, 0.003)
    box(g, (0, -0.031, 0.241), (0.065, 0.008, 0.012), SOMBRA, 0.002)
    box(g, (0.152, 0, 0.1), (0.014, 0.028, 0.08), GRIS, 0.004)
    return g


def hacer_sala(par):
    """Lo que hay detrás: suelo y pared de luz, y el servidor de la sede. Devuelve el servidor, que da un bote."""
    box(par, (-0.4, 1.33, S - 0.012), (1.9, 1.96, 0.03), lit(LUZ, 0.6), 0.006)
    box(par, (-0.55, 2.3, S + 1.36), (1.8, 0.05, 2.72), lit("#fff1cc", 1.1), 0.01)
    g = group("Servidor", par, (-0.42, 2.06, S + 0.005))
    box(g, (0, 0, 0.03), (0.42, 0.32, 0.06), CARA, 0.012)
    box(g, (0, 0, 0.72), (0.48, 0.36, 1.32), PORCELANA, 0.04)
    box(g, (0, -0.18, 0.7), (0.38, 0.03, 1.08), TINTA, 0.01)
    for k in range(3):
        box(g, (-0.035, -0.2, 0.42 + 0.27 * k), (0.25, 0.014, 0.09), SOMBRA, 0.004)
    cyl(g, (0.13, -0.2, 0.42), 0.028, 0.02, lit(mint, 1.5), 0.005, FRONT, n=16)
    return g


def hacer_banco(par):
    """Banco de madera con el portátil de quien teletrabaja. Devuelve el portátil y sus dos pantallas."""
    b = group("Banco", par, (-1.36, -0.92, S), (0, 0, deg(8)))
    for y in (-0.13, 0.0, 0.13):
        box(b, (0, y, 0.33), (0.92, 0.115, 0.045), MADERA, 0.014)
    for x in (-0.36, 0.36):
        box(b, (x, 0, 0.285), (0.06, 0.36, 0.05), MADERA_2, 0.012)
        for y in (-0.13, 0.13):
            cyl(b, (x, y, 0.135), 0.024, 0.27, MADERA_2, 0.006, n=14)
    p = group("Portátil", b, (0, 0, 0.355))
    box(p, (0, 0, 0.018), (0.6, 0.36, 0.034), GRAFITO, 0.014)
    box(p, (0, 0.04, 0.036), (0.52, 0.18, 0.008), SOMBRA, 0.003)
    for j in range(2):
        box(p, (0, 0.0 + j * 0.075, 0.042), (0.48, 0.05, 0.01), NIEBLA, 0.004)
    t = group("Tapa", p, (0, 0.17, 0.036), (deg(-14), 0, 0))
    box(t, (0, 0, 0.2), (0.6, 0.026, 0.4), GRAFITO, 0.012)
    pantallas = []
    for nombre, color in (("celeste", "#62a6e6"), ("menta", mint)):
        q = group("Pantalla " + nombre, t, (0, -0.016, 0.205))
        box(q, Z, (0.54, 0.014, 0.33), lit(color, 0.7), 0.005)
        if nombre == "menta":
            line(q, [(-0.09, -0.012, 0.0), (-0.025, -0.012, -0.07), (0.11, -0.012, 0.08)], 0.02, PORCELANA)
        else:
            for k, w in enumerate((0.36, 0.26, 0.32)):
                box(q, (-0.2 + w / 2, -0.01, 0.09 - 0.08 * k), (w, 0.01, 0.032), PORCELANA, 0.003)
        pantallas.append(q)
    return p, pantallas


def hacer_banqueta(par):
    """Banqueta de madera; el asiento queda a la altura ALTA."""
    g = group("Banqueta", par)
    box(g, (0, 0, ALTA - 0.025), (0.44, 0.36, 0.05), MADERA, 0.018)
    for x in (-0.17, 0.17):
        for y in (-0.13, 0.13):
            cyl(g, (x, y, ALTA / 2 - 0.025), 0.026, ALTA - 0.05, MADERA_2, 0.006, n=14)
        box(g, (x, 0, 0.16), (0.03, 0.26, 0.04), MADERA_2, 0.008)
    box(g, (0, -0.13, 0.2), (0.34, 0.034, 0.05), MADERA, 0.01)
    return g


def hacer_persona(par):
    """La persona que teletrabaja: jersey verde hoja y pelo negro rizado. Sigue su guion."""
    ve = group("Teletrabajo", par)
    raiz = group("Sitio", ve)
    inclina = group("Inclina", raiz)
    c = group("Cuerpo", inclina, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), PORCELANA, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * PERSONA.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, VERDE)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, VERDE, 0.02, top=0.074)
        cyl(b, (0, 0, -0.35), 0.067, 0.045, VERDE_2, 0.012)
        ball(b, (0, 0, -BRAZO), 0.072, PIEL)
        graba(b, GIRO, lambda f, s=s: PERSONA.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: PERSONA.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, VERDE, 0.08, top=0.18)
    cyl(c, (0, 0, 0.475), 0.226, 0.06, VERDE_2, 0.018)
    ring(c, (0, 0, 0.905), 0.1, 0.03, VERDE_2)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.215, 0.18, 0.2), PELO)
    for k in range(7):  # rizos de sien a sien
        a = pi * k / 6
        ball(n, (0.185 * cos(a), -0.05 + 0.03 * sin(a), 0.21 + 0.155 * sin(a)), 0.085, PELO, n=16)
    for x, y, z in ((-0.15, 0.15, 0.1), (0.15, 0.15, 0.1), (0, 0.21, 0.2), (0, 0.19, 0.06), (-0.1, 0.14, 0.32),
                    (0.1, 0.14, 0.32)):
        ball(n, (x, y, z), 0.095, PELO, n=16)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    ball(n, (0, -0.195, 0.1), (0.026, 0.024, 0.022), PIEL, n=14)
    graba(raiz, "location", lambda f: (*PERSONA.cuerpo(f), PERSONA.suelo(f)))
    graba(inclina, GIRO, PERSONA.vuelco)
    graba(inclina, "scale", lambda f: (1, 1, PERSONA.talla(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(PERSONA.rumbo(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in PERSONA.cabeza(f)))
    visible(ve, PUERTA_A)


def hacer_escalon(par, i):
    """Escalón con sus muescas de latón (una, dos o tres), su puertecita marino y la repisa de las piezas."""
    x, alto = ESCALONES[i]
    g = group("Escalón", par, (x, PODIO_Y, S))
    box(g, (0, 0, (alto - 0.06) / 2), (ANCHO_E - 0.06, FONDO_E - 0.06, alto - 0.06), PIEDRA, 0.03)
    box(g, (0, 0, alto - 0.04), (ANCHO_E, FONDO_E, 0.08), PORCELANA, 0.024)
    for k in range(i + 1):
        ball(g, ((k - i / 2) * 0.2, -FONDO_E / 2 + 0.03, (alto - 0.08) / 2), (0.05, 0.034, 0.05), brass(), n=22)
    p = group("Puertecita", g, (0, 0.06, alto))
    for s in (-1, 1):
        box(p, (s * 0.37, 0, 0.45), (0.1, 0.2, 0.9), SILLAR, 0.018)
    box(p, (0, 0.05, 0.45), (0.66, 0.05, 0.9), MARINO_3, 0.01)
    h = group("Hoja pequeña", p, (-0.31, -0.03, 0))
    for k in range(3):
        box(h, (0.103 + 0.207 * k, 0, 0.45), (0.198, 0.07, 0.87), MARINO if k % 2 else MARINO_2, 0.014)
    for z in (0.16, 0.76):
        box(h, (0.14, -0.034, z), (0.26, 0.022, 0.06), brass(), 0.008)
    cyl(h, (0.45, -0.045, 0.6), 0.075, 0.03, brass(), 0.008, FRONT, n=30)
    cyl(h, (0.45, -0.061, 0.61), 0.02, 0.008, ink, 0.002, FRONT, n=16)
    box(h, (0.45, -0.065, 0.585), (0.018, 0.008, 0.05), ink, 0.002)
    box(h, (0.45, -0.042, 0.33), (0.15, 0.03, 0.25), brass(), 0.012)
    box(h, (0.45, -0.056, 0.33), (0.1, 0.012, 0.19), SOMBRA, 0.003)
    box(p, (0, -0.01, 0.94), (0.98, 0.34, 0.08), PORCELANA, 0.022)
    box(p, (0, -0.178, 0.94), (0.92, 0.018, 0.03), brass(), 0.006)
    cyl(p, (-0.27, -0.02, REPISA - 0.012), 0.11, 0.024, brass(LATON_2), 0.006, n=30)
    box(p, (0.24, -0.02, REPISA - 0.012), (0.44, 0.17, 0.024), brass(LATON_2), 0.006)
    return g, h


# Montaje ---------------------------------------------------------------------------------------------


def anima_puerta(e):
    par = group("Con puerta", e)
    visible(par, PUERTA_A)
    hacer_portada(par)
    hoja, herrajes, aldaba, hueco, marco, pilotos, pasadores = hacer_hoja(par)
    graba(hoja, GIRO, lambda f: (0, 0, deg(HOJA_A(f))))
    golpea = temblores((18, 23, 30), (40, 45, 10), (49, 54, 16), (61, 66, 20))
    graba(aldaba, GIRO, lambda f: (-deg(abs(golpea(f))), 0, 0))
    graba(hueco, "scale", lambda f: (LATIDO(f),) * 3)
    visible(marco, (24, 26), (28, 32))
    visible(pilotos[0], (10, FIN))
    visible(pilotos[1], (41, FIN))
    for ob, corre, z in zip(pasadores, (PASADOR_1, PASADOR_2), (P1, P2)):
        graba(ob, "location", lambda f, corre=corre, z=z: (corre(f), 0, z))
    # La llave y el móvil cuelgan de la hoja: se van con ella cuando se abre.
    ll = group("Llave", herrajes)
    graba(ll, "location", lambda f: suma(LLAVE(f), (0, 0, -S)))
    graba(ll, GIRO, lambda f: (0, deg(LLAVE_A(f)), 0))
    hacer_llave(group("Llave de canto", group("Llave tumbada", ll, Z, (pi / 2, 0, 0)), Z, (0, 0, pi / 2)))
    mv = group("Móvil", herrajes)
    hacer_movil(mv)
    graba(mv, "location", lambda f: suma(MOVIL(f), (0, 0, -S)))
    graba(mv, GIRO, lambda f: (0, 0, deg(MOVIL_G(f))))
    visible(mv, ACCIONES["dos"])
    sala = group("Sala", par)
    visible(sala, (55, 66))
    servidor = hacer_sala(sala)
    k = pista((60, 1.0), (61, 0.88), (62, 1.1), (63, 0.96), (64, 1.0))
    graba(servidor, "scale", lambda f: (1.5 - 0.5 * k(f), 1.5 - 0.5 * k(f), k(f)))
    portatil, pantallas = hacer_banco(par)
    salta = pista((18, 0.0), (19, 0.13), (21, 0.0), (61, 0.0), (62, 0.12), (64, 0.0))
    graba(portatil, "location", lambda f: (0, 0, 0.355 + salta(f)))
    visible(pantallas[0], (1, 61))
    visible(pantallas[1], (62, FIN))
    banqueta = hacer_banqueta(par)
    # Al ladearse se apoya en dos patas: el centro sube lo que baja el lado.
    graba(banqueta, "location", lambda f: (*BANQ(f), S + 0.196 * abs(sin(deg(BANQ_T(f))))))
    graba(banqueta, GIRO, lambda f: (0, deg(BANQ_T(f)), 0))


def anima_podio(e):
    """El paño liso que ocupa el sitio de la puerta y los tres escalones."""
    par = group("Con podio", e)
    visible(par, ACCIONES["bajo"])
    box(par, (0, 0.17, S + 1.364), (2.3, 0.32, 2.72), MARFIL, 0.02)
    for w, h, b, y, color in ((2.12, 2.5, 0.05, -0.006, SILLAR), (1.88, 2.26, 0.03, -0.011, brass())):
        for s in (-1, 1):
            box(par, (s * w / 2, y, S + 1.38), (b, 0.03, h + b), color, 0.01)
            box(par, (0, y + 0.004, S + 1.38 + s * h / 2), (w - b, 0.03, b), color, 0.01)
    cede = pista((67, 0.0), (71, 0.06), (73, 0.02), (75, 0.0))  # los otros dos se echan un poco atrás
    for i in range(3):
        g, hoja = hacer_escalon(par, i)
        x, k = ESCALONES[i][0], aplasta(i)
        graba(g, "location", lambda f, i=i, x=x: (x, PODIO_Y + (cede(f) if i else AVANCE(f)), S + bote(f)))
        graba(g, "scale", lambda f, k=k: (1.4 - 0.4 * k(f), 1.4 - 0.4 * k(f), k(f)))
        antes = [(71, 77, 14), *((t, t + 5, 10) for t in golpes_de(0))] if i == 0 else [(72, 77, 6)]
        rebota = temblores(*antes, (92, 98, 12))
        graba(hoja, GIRO, lambda f, rebota=rebota: (0, 0, -deg(abs(rebota(f)))))
        for j, dx in enumerate((-0.27, 0.24)):
            z, forma, desde = caida(i, j)
            pieza = group("Llave que cae" if j == 0 else "Móvil que cae", g)
            if j == 0:
                hacer_llave(group("Alza", pieza, (0, 0, (OJO + 0.47) * TALLA_P[0])), TALLA_P[0])
            else:
                hacer_movil(group("Alza", pieza, Z, Z, TALLA_P[1]), (0, 0, 0.265))
            graba(pieza, "location", lambda f, z=z, dx=dx: (dx, 0.04, z(f)))
            graba(pieza, "scale", lambda f, forma=forma, desde=desde: forma(f) if f >= desde else (HIDE,) * 3)


def build(parent, cfg):
    base(parent, RADIO, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    for j, hilada in enumerate(hacer_suelo(e)):
        visible(hilada, (58 + j, 66))
    hacer_muro(e)
    farol, mata = hacer_farol(e), hacer_planta(e)
    mece = temblores((18, 27, 17), (49, 54, 9), (58, 66, 19), (70, 77, 12), (81, 87, 10), (91, 98, 18))
    graba(farol, GIRO, lambda f: (0, deg(mece(f)), 0))
    cimbra = temblores((5, 11, 4), (19, 28, 9), (41, 47, 5), (59, 66, 12), (71, 77, 9), (82, 87, 6), (92, 98, 10))
    graba(mata, GIRO, lambda f: (deg(cimbra(f) * 0.5), deg(cimbra(f)), 0))
    anima_puerta(e)
    hacer_persona(e)
    anima_podio(e)
    return dict(ACCIONES)
