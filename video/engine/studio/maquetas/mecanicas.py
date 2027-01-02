"""Dos escaleras mecánicas, una de ida y otra de vuelta: sin las dos en marcha, nadie se entiende.

Un vestíbulo lila con su altillo. A la izquierda, la escalera de subida; a la derecha, la de bajada, con laterales
turquesa y pasamanos gruesos. En lo alto de cada una, un portal con una flecha enorme en relieve. En marcha: arco menta
y barrera abierta. Parada: arco coral y barrera cerrada. Los peldaños son piezas rígidas que dan la vuelta escondidas
bajo las dos placas de embarque. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  vuelta     1 la persona de crema llega por el altillo hasta el borde de la de bajada            reposo 10-11
            12 señala la de bajada: se abre la barrera, arco menta y corren los peldaños             reposo 20-21
            22 monta, baja hasta medio camino y saluda                                            reposo 29-32
  dos       33 arranca la de subida; la persona de Informática pasa la barrera y monta            reposo 43-44
            45 sube hasta arriba con su peldaño                                                   reposo 55-56
            57 arranca la de bajada y otra persona baja con un disco menta en alto                reposo 65-68
  alterna   69 las dos en marcha, con una persona en cada una                                     reposo 79-80
            81 se para la de subida: arco coral, se cierra la barrera y quien subía se tambalea         reposo 91-92
            93 esa vuelve a andar y se para la de bajada, con los mismos signos                   reposo 101-104

La escena está girada `ESC` grados: la cámara ve las escaleras casi de frente y un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, link, lit, material, mint, ring

CAMERA = (6.9, 1.6, -30, 16)
ACCIONES = dict(vuelta=[1, 32], dos=[33, 68], alterna=[69, 104])
# Las barreras abiertas de más, los saltos al montar, los brazos y el disco en lo alto y los dos tambaleos.
EXTREMOS = [18, 23, 28, 38, 42, 54, 60, 72, 83, 85, 95, 97]
# Quien baja, a medio camino; el disco, en alto y abajo; la barrera de subida, cerrada.
LATE_ANCHORS = {"vuelta": 29, "dos": 65, "alterna": 88}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "ida": (-0.3029, 2.0931, 2.76),  # flecha de la de subida (siempre)
    "retorno": (1.1491, 1.9405, 2.76),  # flecha de la de bajada (siempre)
    "vuelta": (0.8522, -0.4063, 1.8926),  # quien baja, a medio camino (29-32)
    "dos": (1.084, -0.9722, 2.157),  # el disco menta, en alto y abajo (65-68)
    "alterna": (-0.7116, -1.7955, 0.78),  # la barrera de la de subida, cerrada (1-34, 85-93)
    "foco": (0.1989, -0.0209, 1.5),  # entre las dos escaleras
}

S = 0.36  # suelo del vestíbulo, sobre la tapa de la peana
A = S + 1.7  # suelo del altillo
FIN = ACCIONES["alterna"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = ((10, 11), (20, 21), (29, 32), (43, 44), (55, 56), (65, 68), (79, 80), (91, 92), (101, 104))
ESC = -6  # giro de la escena en el mundo
GIRO = "rotation_euler"

LILA, LILA_2, LILA_3, LILA_4 = "#cfc3e6", "#b9a9d8", "#e6def3", "#8d7bb3"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f8f8a", "#5cb8b1", "#12605f"
GOMA = "#1d3440"
PIZARRA, MELOCOTON = "#6f8598", "#fbdcc0"
CREMA, MARFIL, OCRE, AZULGRIS = "#efe3cb", "#f7efdc", "#c98f3a", "#7f95ad"
HOJA, HOJA_2, BARRO, MADERA, TIERRA = "#3f8f6c", "#63b184", "#c9775a", "#c99b66", "#5a4336"

# Escaleras: `XA`, la de subida; `XB`, la de bajada. El recorrido va en `y`, de la calle (-) al altillo (+).
XA, XB = -0.52, 0.94
PIE, PLACA_0 = -1.45, -1.2  # placa de embarque de abajo
PLACA_1, BORDE = 0.93, 1.2  # placa de arriba y frente del altillo
QUIEBRO_0, QUIEBRO_1 = -1.02, 0.78  # donde empieza y acaba la pendiente
HUELLA_0, HUELLA_1 = S + 0.18, A - 0.03  # altura de los peldaños en los dos llanos
PENDIENTE = (HUELLA_1 - HUELLA_0) / (QUIEBRO_1 - QUIEBRO_0)
N, OCULTO, VUELTA = 12, -1.325, 2.39  # peldaños, sitio bajo la placa donde dan la vuelta y lo que mide el recorrido
PASO = VUELTA / N
ARRIBA = A + 0.012  # sobre la placa de arriba
MURO = 2.17  # cara del fondo del altillo
VALLA = -1.83
ESCALA = 0.76  # personas de 1.02 de alto
HOMBRO, BRAZO, CADERA = (0.24, -0.02, 0.4), 0.43, 0.46


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    if t <= 0 or t >= 1 or a == b:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def avance(f, a, b):
    """De 0 a 1 entre dos poses: arranca, va a velocidad constante y frena."""
    if f <= a or f >= b:
        return float(f >= b)
    n, t = b - a, f - a
    r = min(2.0, n / 3)  # poses que tarda en arrancar y en frenar
    v = 1 / (n - r)
    if t < r:
        return v * t * t / (2 * r)
    if t > n - r:
        return 1 - v * (n - t) ** 2 / (2 * r)
    return v * (t - r / 2)


# Cuánto corren los peldaños en cada tramo de poses (hacia arriba, +). Al cambiar de acción empiezan en su punto.
CORRE = {
    XA: ((36, 43, 0.24), (45, 54, 1.65), (69, 78, 0.62), (81, 83, 0.1), (94, 101, 0.5)),
    XB: ((16, 20, -0.3), (22, 29, -0.95), (57, 65, -1.45), (69, 78, -0.62), (81, 90, -0.5), (93, 95, -0.1)),
}
SALIDA = {XA: {1: 0.03, 33: 0.02, 69: 0.0}, XB: {1: 0.05, 33: -0.05, 69: 0.0}}


def recorrido(x, f):
    inicio = max(a for a, _ in ACCIONES.values() if a <= f)
    return SALIDA[x][inicio] + sum(d * avance(f, a, b) for a, b, d in CORRE[x] if a >= inicio)


def centro(x, i, f):
    """Dónde está el centro del peldaño `i` a lo largo de la escalera."""
    return OCULTO + (i * PASO + recorrido(x, f)) % VUELTA


def huella(y):
    """Altura del peldaño: llano, pendiente y llano, con los dos quiebros redondeados."""
    def rampa(d, w=0.1):
        return 0.0 if d <= -w else d if d >= w else (d + w) ** 2 / (4 * w)
    return HUELLA_0 + PENDIENTE * (rampa(y - QUIEBRO_0) - rampa(y - QUIEBRO_1))


def monta(x, y, desde):
    """Punto de apoyo (función de la pose) en el peldaño que en la pose `desde` está más cerca de `y`."""
    i = min(range(N), key=lambda k: abs(centro(x, k, desde) - y))
    return lambda f: (x, centro(x, i, f), huella(centro(x, i, f)))


def abre(a):
    """Las dos hojas de la barrera se abren hacia la calle y se pasan un poco."""
    return (a, 0.0), (a + 1, -3.0), (a + 4, 98.0), (a + 6, 86.0)


def cierra(a):
    """Las hojas se cierran de golpe y rebotan hacia fuera."""
    return (a, 86.0), (a + 1, 92.0), (a + 4, 0.0), (a + 5, 16.0), (a + 6, 0.0), (a + 7, 5.0), (a + 8, 0.0)


BARRERA = {
    XA: pista((1, 0.0), *abre(34), (68, 86.0), *cierra(81), *abre(93), (FIN, 86.0)),
    XB: pista((1, 0.0), *abre(14), (32, 86.0), (33, 0.0), *abre(57), *cierra(93), (FIN, 0.0)),
}
MARCHA = {XA: ((36, 82), (95, FIN)), XB: ((16, 32), (58, 94))}  # poses con el arco menta


def pulso(*golpes):
    """El portal da un latido cada vez que cambia su arco."""
    return pista(*(p for a in golpes for p in ((a - 1, 1.0), (a + 1, 1.045), (a + 3, 0.99), (a + 4, 1.0))))


LATIDO = {XA: pulso(36, 83, 95), XB: pulso(16, 58, 95)}
BRINCOS = {
    XA: ((36, 40), (40, 44), (45, 49), (49, 53), (69, 73), (73, 77), (95, 98), (98, 101)),
    XB: ((16, 20), (22, 26), (26, 30), (57, 61), (61, 65), (69, 73), (73, 77), (81, 85), (85, 89)),
}


def brinco(x, f):
    """Empujón de la flecha en su sentido, mientras la escalera anda."""
    return next((0.1 * sin(pi * (f - a) / (b - a)) for a, b in BRINCOS[x] if a < f < b), 0.0) * (1 if x == XA else -1)


class Papel:
    """Lo que hace una persona. `pies` son claves (pose, punto o función de la pose, modo): modo «s», sale y llega
    parada; «l», paso constante; un número, salto de esa altura. Las manos, en medidas del tronco."""

    def __init__(self, tramos, pies, rumbo, tronco, cabeza, manos, anda=()):
        self.tramos, self.pies, self.anda = tramos, pies, anda
        self.rumbo, self.tronco, self.cabeza = pista(*rumbo), pista(*tronco), pista(*cabeza)
        self.manos = {lado: pista(*claves) for lado, claves in manos.items()}

    def paso(self, f):
        """Apertura de las piernas en grados. Empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                return 25 * sin(pi * (f - a) / 3 + 0.5) * min(1, (f - a) / 2, (b - f) / 2)
        return 0.0

    def sitio(self, f):
        def punto(clave):
            return clave[1](f) if callable(clave[1]) else clave[1]
        if f <= self.pies[0][0]:
            return punto(self.pies[0])
        for a, b in zip(self.pies, self.pies[1:]):
            if a[0] <= f <= b[0]:
                t = (f - a[0]) / (b[0] - a[0])
                salto = b[2] if isinstance(b[2], float) else 0.0
                x, y, z = mezcla(punto(a), punto(b), suave(t) if b[2] == "s" else t)
                return x, y, z + salto * 4 * t * (1 - t) + 0.02 * abs(sin(deg(self.paso(f)) * 3))
        return punto(self.pies[-1])

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.manos[lado](f), (lado * HOMBRO[0], *HOMBRO[1:])))
        n = hypot(*d)
        return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, max(0.9, min(1.12, n / BRAZO)))

    def mano(self, lado, f):
        """La mano en la escena, con el tronco inclinado."""
        h = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - p for q, p in zip(self.manos[lado](f), h))
        k = self.brazo(lado, f)[1][2] * BRAZO / hypot(*d)
        x, y, z = (p + q * k for p, q in zip(h, d))
        rx, ry = self.tronco(f)
        y, z = gira((y, z), rx)
        z, x = gira((z, x), ry)
        x, y = gira((x * ESCALA, y * ESCALA), self.rumbo(f))
        return suma(self.sitio(f), (x, y, (CADERA + z) * ESCALA))


# Papeles. En el tronco y la cabeza, el primer giro positivo es hacia delante -------------------------

FIRME, QUIETA = (0.0, 0.0), (0, 0, 0)


def cuelga(lado):
    """La mano libre, junto al cuerpo."""
    return lado * 0.31, -0.07, 0.0


def tambaleo(a, s):
    """Inercia al pararse de golpe: el tronco se va, vuelve y se recoloca."""
    return ((a, FIRME), (a + 2, (26.0, s * 6.0)), (a + 4, (-20.0, -s * 9.0)), (a + 6, (11.0, s * 5.0)), (a + 8, FIRME))


def bracea(a, lado):
    """Los brazos suben por delante, sin rozar los pasamanos, y buscan el equilibrio."""
    x, y, z = lado * 0.5, -0.1, 0.8
    return ((a, cuelga(lado)), (a + 1, (lado * 0.34, -0.36, 0.34)), (a + 2, (x, y, z + 0.16 * lado)),
            (a + 4, (x, y, z - 0.16 * lado)), (a + 5, (x, y, z)), (a + 7, (lado * 0.36, -0.3, 0.3)),
            (a + 8, cuelga(lado)))


ANTES_B = (XB, 1.09, ARRIBA)
BAJA_A = monta(XB, 0.8, 22)
CRUZA_B = monta(XB, 0.62, 69)
DE_CREMA = Papel(
    (ACCIONES["vuelta"], ACCIONES["alterna"]),
    pies=((1, (-0.06, 1.78, A), "s"), (2, (-0.06, 1.78, A), "s"), (8, (0.86, 1.62, A), "l"), (10, ANTES_B, "s"),
          (16, ANTES_B, "s"), (18, ANTES_B, 0.09), (22, ANTES_B, "s"), (24, BAJA_A, 0.1), (32, BAJA_A, "s"),
          (69, CRUZA_B, "s"), (FIN, CRUZA_B, "s")),
    rumbo=((1, 68), (7, 66), (10, -12), (32, -12), (69, -8), (FIN, -8)),
    tronco=((1, FIRME), (8, FIRME), (10, (12.0, 0.0)), (12, (12.0, 0.0)), (13, (-6.0, 0.0)), (15, (18.0, 4.0)),
            (17, (8.0, 0.0)), (22, (8.0, 0.0)), (24, (-6.0, 0.0)), (27, FIRME), (69, FIRME), (73, (0.0, 7.0)),
            (77, FIRME), *tambaleo(93, -1)),
    cabeza=((1, QUIETA), (3, (4, 0, -30)), (6, (4, 0, -30)), (10, (18, 0, 0)), (12, (18, 0, 0)), (15, (14, 0, -14)),
            (20, (6, 0, 0)), (24, (12, 0, 0)), (28, (0, 10, -18)), (32, (0, 10, -18)), (69, QUIETA), (73, (4, 0, -44)),
            (81, (4, 0, -44)), (84, (-8, 0, -60)), (90, (-8, 0, -60)), (93, QUIETA), (95, (20, 0, 0)), (98, (0, 14, 0)),
            (101, (4, 0, 0))),
    manos={
        -1: ((1, cuelga(-1)), (69, cuelga(-1)), (72, (-0.5, -0.2, 0.78)), (77, cuelga(-1)), *bracea(93, -1)),
        1: ((1, cuelga(1)), (12, cuelga(1)), (13, (0.52, -0.06, 0.74)), (15, (0.5, -0.36, 0.2)),
            (17, (0.52, -0.34, 0.32)), (20, (0.52, -0.35, 0.26)), (22, (0.52, -0.35, 0.26)), (24, cuelga(1)),
            (26, (0.42, -0.1, 0.84)), (27, (0.6, -0.1, 0.72)), (28, (0.28, -0.1, 0.86)),
            (29, (0.46, -0.1, 0.82)), (68, (0.46, -0.1, 0.82)), (69, cuelga(1)), *bracea(93, 1)),
    },
    anda=((2, 10),),
)

ESPERA, ANTE_A = (-1.62, -1.55, S), (XA - 0.08, -2.5, S)
SUBE_A = monta(XA, -0.92, 43)
CRUZA_A = monta(XA, -0.72, 69)
RINCON = (XA - 0.62, 1.5, A)
INFORMATICA = Papel(
    ((1, FIN),),
    pies=((1, ESPERA, "s"), (17, ESPERA, "s"), (20, ESPERA, 0.12), (26, ESPERA, "s"), (29, ESPERA, 0.12),
          (32, ESPERA, "s"), (33, ANTE_A, "s"), (36, ANTE_A, "s"), (39, (XA, -1.86, S), "l"),
          (41, (XA, -1.34, S + 0.215), "l"), (43, SUBE_A, 0.12), (56, SUBE_A, "s"), (58, (XA, 1.09, ARRIBA), 0.08),
          (62, RINCON, "l"), (68, RINCON, "s"), (69, CRUZA_A, "s"), (FIN, CRUZA_A, "s")),
    rumbo=((1, 128), (32, 128), (33, 150), (35, 150), (38, 180), (56, 180), (58, 200), (62, 320),
           (68, 330), (69, 180), (FIN, 180)),
    tronco=((1, FIRME), (4, (-8.0, 0.0)), (10, (-8.0, 0.0)), (14, FIRME), (33, FIRME), (34, (-7.0, 0.0)),
            (36, (10.0, 0.0)), (40, (6.0, 0.0)), (42, (14.0, 0.0)), (44, FIRME), (46, (-9.0, 0.0)), (49, (3.0, 0.0)),
            (53, (3.0, 0.0)), (55, FIRME), (69, FIRME), (73, (0.0, -7.0)), (77, FIRME), *tambaleo(81, 1),
            (93, FIRME), (95, (-9.0, 0.0)), (99, FIRME)),
    cabeza=((1, (-14, 0, 0)), (5, (-22, 0, -14)), (11, (-22, 0, -14)), (15, (-14, 0, -30)), (32, (-14, 0, -30)),
            (33, (-10, 0, 0)), (38, (8, 0, 0)), (44, (-16, 0, 0)), (54, (0, 0, 0)), (58, (0, 0, 0)), (62, (10, 0, 14)),
            (68, (10, 0, 14)), (69, QUIETA), (73, (0, 0, -48)), (78, (0, 0, -48)), (81, QUIETA), (83, (22, 0, 0)),
            (86, (-6, 12, 0)), (89, (0, 0, -30)), (93, (0, 0, -30)), (97, (-10, 0, 0))),
    manos={
        -1: ((1, cuelga(-1)), (33, cuelga(-1)), (38, (-0.32, -0.24, 0.06)), (43, cuelga(-1)), (52, cuelga(-1)),
             (54, (-0.5, -0.1, 0.8)), (56, (-0.5, -0.1, 0.8)), (60, cuelga(-1)), (69, cuelga(-1)), *bracea(81, -1)),
        1: ((1, cuelga(1)), (3, (0.4, -0.2, 0.72)), (5, (0.34, -0.3, 0.7)), (11, (0.34, -0.3, 0.7)), (14, cuelga(1)),
            (25, cuelga(1)), (28, (0.5, -0.1, 0.82)), (30, (0.42, -0.1, 0.84)), (32, (0.42, -0.1, 0.84)),
            (33, cuelga(1)), (38, (0.32, 0.12, 0.02)), (43, cuelga(1)), (52, cuelga(1)), (54, (0.5, -0.1, 0.8)),
            (56, (0.5, -0.1, 0.8)), (60, cuelga(1)), (62, (0.5, -0.16, 0.76)), (64, (0.42, -0.16, 0.8)),
            (68, (0.42, -0.16, 0.8)), (69, cuelga(1)), (72, (0.5, -0.2, 0.78)), (77, cuelga(1)), *bracea(81, 1)),
    },
    anda=((36, 42), (57, 62)),
)

FONDO_B, BAJA_B = (1.68, 1.8, A), monta(XB, 0.8, 57)
VECINO = Papel(
    (ACCIONES["dos"],),
    pies=((33, FONDO_B, "s"), (44, FONDO_B, "s"), (49, (XB + 0.02, 1.62, A), "l"), (51, ANTES_B, "s"),
          (54, BAJA_B, 0.09), (68, BAJA_B, "s")),
    rumbo=((33, -20), (44, -20), (47, -72), (49, -60), (51, -14), (68, -14)),
    tronco=((33, FIRME), (35, (8.0, 0.0)), (42, (8.0, 0.0)), (44, FIRME), (56, FIRME), (57, (7.0, 0.0)),
            (60, (-8.0, 0.0)), (63, FIRME)),
    cabeza=((33, (6, 0, 0)), (37, (16, 0, -26)), (43, (16, 0, -26)), (46, QUIETA), (51, (10, 0, 0)), (57, (10, 0, 0)),
            (61, (-6, 8, 0)), (68, (-6, 8, 0))),
    manos={
        -1: ((33, cuelga(-1)), (58, cuelga(-1)), (61, (-0.54, -0.1, 0.72)), (65, (-0.5, -0.1, 0.66)),
             (68, (-0.5, -0.1, 0.66))),
        1: ((33, (0.26, -0.36, 0.14)), (57, (0.26, -0.36, 0.14)), (58, (0.3, -0.36, 0.06)), (61, (0.4, -0.12, 0.82)),
            (63, (0.36, -0.14, 0.8)), (68, (0.36, -0.14, 0.8))),
    },
    anda=((44, 51),),
)
# La paleta del disco: cruzada sobre el pecho hasta que la levanta; entonces mira a la cámara.
PALETA = pista((33, (-100.0, 0.0)), (57, (-100.0, 0.0)), (58, (-108.0, 0.0)), (61, (12.0, 1.0)), (63, (0.0, 1.0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        ida=(XA, MURO - 0.12, A + 0.7),
        retorno=(XB, MURO - 0.12, A + 0.7),
        vuelta=suma(DE_CREMA.sitio(29), (-0.05, -0.18, 0.62)),
        dos=suma(VECINO.mano(1, 65), (0, -0.05, 0.34)),
        alterna=(XA, VALLA - 0.03, S + 0.42),
        foco=(0.2, 0.0, 1.5),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción. En los reposos
    vale lo que en su primera pose: nada se mueve."""
    v = {f: valor(next((a for a, b in REPOSOS if a <= f <= b), f)) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def complemento(tramos):
    """Las poses que quedan fuera de unos intervalos."""
    fuera, desde = [], 1
    for a, b in tramos:
        if a > desde:
            fuera.append((desde, a - 1))
        desde = b + 1
    return fuera + ([(desde, FIN)] if desde <= FIN else [])


# Piezas ----------------------------------------------------------------------------------------------

LATERAL = (pi / 2, 0, pi / 2)  # para un contorno (y, z) visto de lado


def perfil(nombre, contornos, fondo, color, canto):
    """Datos de una o varias chapas sueltas con su contorno (a, b) y el canto redondeado, que crece `canto` hacia
    fuera. Varias piezas iguales de color van juntas en un solo objeto."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (a, b) in zip(sp.points, contorno):
            p.co = (a, b, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return datos


def chapa(par, contorno, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.01):
    return link(nombre, perfil(nombre, [contorno], fondo, color, canto), par, pos, rot)


def tablillas(par, rectangulos, fondo, color, pos=Z, rot=FRONT, nombre="Tablillas", canto=0.002):
    """Rectángulos (a, b, ancho, alto) de un mismo color, sin tocarse entre ellos, en un solo objeto."""
    contornos = []
    for a, b, w, h in rectangulos:
        w, h = w / 2 - canto, h / 2 - canto
        contornos.append([(a - w, b - h), (a + w, b - h), (a + w, b + h), (a - w, b + h)])
    return link(nombre, perfil(nombre, contornos, fondo, color, canto), par, pos, rot)


def redondea(esquinas, r, n=5):
    """Camino con las esquinas interiores redondeadas."""
    salida = [esquinas[0]]
    for a, b, c in zip(esquinas, esquinas[1:], esquinas[2:]):
        u, v = (tuple(q - p for p, q in zip(b, e)) for e in (a, c))
        m = min(r, hypot(*u) / 2.05, hypot(*v) / 2.05)
        p, q = (tuple(o + d * m / hypot(*w) for o, d in zip(b, w)) for w in (u, v))
        for t in (h / n for h in range(n + 1)):
            salida.append(tuple((1 - t) ** 2 * i + 2 * t * (1 - t) * j + t * t * k for i, j, k in zip(p, b, q)))
    return salida + [esquinas[-1]]


def hacer_suelo(e):
    """Suelo de losas lila con juntas y una alfombrilla ante cada escalera."""
    cyl(e, (0, 0, S - 0.007), 2.652, 0.014, LILA_3, 0.004, n=112)
    cuerda = [(v, 2 * (2.62 ** 2 - v ** 2) ** 0.5) for v in (-2.36 + i * 0.44 for i in range(9))]
    tablillas(e, [(0, y, w, 0.014) for y, w in cuerda], 0.006, LILA_2, (0, 0, S + 0.0005), Z, "Juntas", 0.001)
    cuerda = [(v, 2 * (2.6 ** 2 - v ** 2) ** 0.5) for v in (-2.2 + i * 1.1 for i in range(5))]
    tablillas(e, [(x, 0, 0.014, w) for x, w in cuerda], 0.006, LILA_2, (0, 0, S + 0.004), Z, "Juntas a lo largo", 0.001)
    for x in (XA, XB):
        box(e, (x, -2.12, S + 0.009), (0.86, 0.42, 0.014), TURQUESA_3, 0.005)
        box(e, (x, -2.12, S + 0.0175), (0.76, 0.32, 0.007), TURQUESA_2, 0.003)


def hacer_altillo(e):
    """Cuerpo del altillo, losa, fondo con cornisa y barandillas de latón."""
    ancho, cx = 3.7, 0.12
    box(e, (cx, 1.76, (S + A) / 2 - 0.045), (ancho - 0.08, 1.06, A - S - 0.07), LILA, 0.02)
    box(e, (cx, 1.745, A - 0.055), (ancho, 1.07, 0.11), MARFIL, 0.02)
    box(e, (cx, 1.755, S + 0.06), (ancho - 0.03, 1.08, 0.158), LILA_4, 0.015)
    box(e, (cx, MURO + 0.055, A + 0.73), (ancho - 0.06, 0.11, 1.5), LILA, 0.02)
    box(e, (cx, MURO + 0.04, A + 1.485), (ancho, 0.17, 0.09), MARFIL, 0.02)
    box(e, (cx, MURO - 0.012, A + 0.06), (ancho - 0.09, 0.03, 0.12), LILA_4, 0.008)
    # Paneles del frente y del costado.
    for x, w in ((-1.41, 0.46), (1.74, 0.3)):
        box(e, (x, 1.228, S + 0.86), (w, 0.03, 1.3), LILA_2, 0.012)
        box(e, (x, 1.216, S + 0.86), (w - 0.1, 0.03, 1.2), LILA_3, 0.012)
    box(e, (-1.692, 1.76, S + 0.86), (0.03, 0.8, 1.3), LILA_2, 0.012)
    box(e, (-1.704, 1.76, S + 0.86), (0.03, 0.7, 1.2), LILA_3, 0.012)
    # Barandillas: a la izquierda, entre las dos escaleras y a la derecha.
    for a, b in ((-1.68, -1.2), (0.13, 0.29), (1.62, 1.92)):
        n = 1 if b - a < 0.2 else 2
        for k in range(n + 1):
            x = a + (b - a) * k / n
            cyl(e, (x, 1.25, A + 0.2), 0.016, 0.42, brass(), 0.004, n=14)
            cyl(e, (x, 1.25, A + 0.008), 0.034, 0.02, brass(), 0.005, n=18)
        cyl(e, ((a + b) / 2, 1.25, A + 0.42), 0.034, b - a + 0.08, GOMA, 0.015, (0, pi / 2, 0), n=20)


def contorno_arco(r, alto):
    """Portal de medio punto: jambas hasta `alto` y semicírculo."""
    return [(r, 0.0)] + [(r * cos(pi * k / 24), alto + r * sin(pi * k / 24)) for k in range(25)] + [(-r, 0.0)]


def contorno_flecha(crece=0.0):
    """Flecha hacia arriba, centrada; `crece` la agranda por igual."""
    asta, punta, h = 0.15 + crece, 0.39 + crece * 2.2, 0.48
    return [(-asta, -h - crece), (asta, -h - crece), (asta, -crece), (punta, -crece), (0.0, h + crece * 1.5),
            (-punta, -crece), (-asta, -crece)]


def hacer_portal(e, x, arriba):
    """Portal del fondo, a eje con su escalera: marco, hornacina, los dos arcos de luz y la flecha."""
    p = group("Portal", e, (x, MURO, A + 0.004))
    chapa(p, contorno_arco(0.645, 0.78), 0.05, MARFIL, (0, -0.02, 0.012), nombre="Marco")
    chapa(p, contorno_arco(0.51, 0.78), 0.05, TURQUESA_3, (0, -0.032, 0.02), nombre="Hornacina")
    for lado in (-1, 1):
        cyl(p, (lado * 0.575, -0.09, 0.028), 0.088, 0.055, brass(), 0.012, n=28)
    luces = {}
    for nombre, color in (("menta", lit(mint, 1.5)), ("coral", lit(coral, 1.6))):
        g = group("Arco " + nombre, p)
        line(g, [(a, -0.09, b + 0.03) for a, b in contorno_arco(0.575, 0.78)], 0.066, color, "Arco")
        luces[nombre] = g
    f = group("Flecha", p, (0, -0.075, 0.655 if arriba else 0.7), (0, 0 if arriba else pi, 0))
    chapa(f, contorno_flecha(0.026), 0.03, brass(), nombre="Canto de la flecha")
    chapa(f, contorno_flecha(), 0.09, PORCELANA, (0, -0.035, 0), nombre="Relieve", canto=0.016)
    return p, luces, f


def hacer_escalera(e, x):
    """Una escalera mecánica: zancas, antepechos, pasamanos, placas con su peine y los doce peldaños."""
    g = group("Escalera", e, (x, 0, 0))
    zanca = [(PIE + 0.01, S + 0.012), (BORDE - 0.024, S + 0.012), (BORDE - 0.024, A + 0.09), (QUIEBRO_1, A + 0.09),
             (QUIEBRO_0, S + 0.29), (PIE + 0.01, S + 0.29)]
    antepecho = redondea([(-1.2, S + 0.25), (-1.4, S + 0.25), (-1.43, S + 0.63), (-1.04, S + 0.63), (0.76, A + 0.43),
                          (1.27, A + 0.43), (1.26, A + 0.13), (1.17, A + 0.05), (QUIEBRO_1, A + 0.05),
                          (QUIEBRO_0, S + 0.25)], 0.1)
    goma = redondea([(-1.3, S + 0.36), (-1.47, S + 0.36), (-1.47, S + 0.67), (-1.05, S + 0.67), (0.75, A + 0.47),
                     (1.31, A + 0.47), (1.31, A + 0.17), (1.2, A + 0.17)], 0.15, 7)
    filete = [(PIE + 0.02, S + 0.302), (QUIEBRO_0, S + 0.302), (QUIEBRO_1, A + 0.102), (BORDE - 0.03, A + 0.102)]
    for s in (-1, 1):
        chapa(g, zanca, 0.1, TURQUESA, (s * 0.51, 0, 0), LATERAL, "Zanca")
        chapa(g, antepecho, 0.05, TURQUESA_2, (s * 0.51, 0, 0), LATERAL, "Antepecho")
        line(g, [(s * 0.51, y, z) for y, z in goma], 0.055, GOMA, "Pasamanos")
    # Costado que ve la cámara: filete, juntas y, en la de delante, un registro atornillado con su rejilla.
    line(g, [(-0.542, y, z) for y, z in filete], 0.014, brass(), "Filete")
    juntas = [(y, huella(y) + 0.04 - S) for y in (-0.55, -0.05, 0.45, 0.9)]
    tablillas(g, [(y, S + 0.03 + h / 2, 0.018, h) for y, h in juntas], 0.01, TURQUESA_3, (-0.561, 0, 0), LATERAL)
    if x == XA:
        box(g, (-0.566, 0.68, S + 0.62), (0.022, 0.3, 0.52), TURQUESA_2, 0.008)
        for dy, dz in ((-0.11, -0.21), (0.11, -0.21), (-0.11, 0.21), (0.11, 0.21)):
            cyl(g, (-0.579, 0.68 + dy, S + 0.62 + dz), 0.018, 0.012, brass(), 0.003, (0, pi / 2, 0), n=12)
        tablillas(g, [(0.68, S + 0.52 + k * 0.065, 0.18, 0.026) for k in range(4)], 0.012, TURQUESA_3, (-0.579, 0, 0),
                  LATERAL, "Rejilla")
    # Embarques: frente, escalón de entrada, placas y peines.
    box(g, (0, PIE + 0.012, S + 0.095), (0.916, 0.02, 0.186), TURQUESA_3, 0.005)
    box(g, (0, -1.572, S + 0.056), (1.1, 0.22, 0.108), LILA_4, 0.02)
    box(g, (0, -1.572, S + 0.108), (0.96, 0.14, 0.012), NIEBLA, 0.004)
    for y0, y1, z in ((PIE + 0.004, PLACA_0, S + 0.202), (PLACA_1, BORDE - 0.006, ARRIBA - 0.012)):
        box(g, (0, (y0 + y1) / 2, z), (0.914, y1 - y0, 0.024), NIEBLA, 0.006)
        for dx in (-0.36, 0.36):
            cyl(g, (dx, (y0 + y1) / 2, z + 0.013), 0.02, 0.008, brass(), 0.002, n=14)
        box(g, (0, y1 - 0.03 if y1 < 0 else y0 + 0.03, z + 0.01), (0.88, 0.04, 0.014), brass(), 0.004)
    # Peldaños: un solo contorno con estrías, así ninguna cara coincide con otra.
    dientes = []
    for k in range(11):
        a = -0.44 + 0.08 * k
        dientes += [(a + 0.012, -0.022), (a + 0.012, -0.004), (a + 0.068, -0.004), (a + 0.068, -0.022)]
    contorno = [(-0.44, -0.172), (0.44, -0.172), (0.44, -0.022), *reversed(dientes), (-0.44, -0.022)]
    datos = [perfil("Peldaño", [contorno], PASO - 0.008, c, 0.004) for c in (MELOCOTON, PIZARRA)]
    for i in range(N):
        p = link("Peldaño", datos[min(1, i % 3)], g, Z, FRONT)
        graba(p, "location", lambda f, i=i: (0, centro(x, i, f), huella(centro(x, i, f))))


def hacer_barrera(e, x):
    """Barrera baja ante el pie: dos hojas con franjas que giran en sus postes. Cerradas, cruzan la entrada."""
    hojas, encendidas, apagadas = [], [], []
    for s in (-1, 1):
        px = x + s * 0.63
        cyl(e, (px, VALLA, S + 0.27), 0.045, 0.5, LILA_4, 0.01, n=28)
        cyl(e, (px, VALLA, S + 0.02), 0.085, 0.04, GOMA, 0.012, n=28)
        ball(e, (px, VALLA, S + 0.55), 0.06, brass(), n=18)
        h = group("Hoja", e, (px, VALLA, S))
        for z in (0.17, 0.4):
            cyl(h, (0, 0, z), 0.06, 0.07, brass(), 0.012, n=28)
        box(h, (-s * 0.335, 0, 0.4), (0.55, 0.036, 0.18), MARFIL, 0.014)
        box(h, (-s * 0.335, 0, 0.17), (0.55, 0.032, 0.07), MARFIL, 0.012)
        tablillas(h, [(-s * (0.15 + k * 0.18), 0.257, 0.05, 0.13) for k in range(3)], 0.022, MARFIL, nombre="Barrotes")
        for lista, color in ((encendidas, lit(coral, 0.7)), (apagadas, LILA_2)):
            lista.append(tablillas(h, [(-s * (0.17 + k * 0.26), 0.4, 0.15, 0.19) for k in range(2)], 0.046, color,
                                   nombre="Franjas", canto=0.01))
        hojas.append(h)
    return hojas, encendidas, apagadas


def hacer_persona(e, papel, nombre, torso, manga, pantalon, pelo, piel, extra):
    """Persona articulada: piernas, tronco que se inclina desde la cadera, cabeza y brazos."""
    ve = group(nombre, e)
    c = group("Sitio", ve, Z, Z, ESCALA)
    graba(c, "location", papel.sitio)
    graba(c, GIRO, lambda f: (0, 0, deg(papel.rumbo(f))))
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.2), 0.083, 0.46, pantalon, 0.04, top=0.095, n=28)
        box(p, (0, -0.03, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * papel.paso(f)), 0, 0))
    t = group("Tronco", c, (0, 0, CADERA))
    graba(t, GIRO, lambda f: tuple(deg(v) for v in (*papel.tronco(f), 0)))
    cyl(t, (0, 0, 0.22), 0.225, 0.47, torso, 0.08, top=0.18, n=40)
    cyl(t, (0, 0, 0.005), 0.212, 0.06, ink, 0.02, n=40)
    cyl(t, (0, 0, 0.48), 0.08, 0.12, piel, n=24)
    n = group("Cabeza", t, (0, 0, 0.52))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, -0.195, 0.125), (0.026, 0.03, 0.026), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.165), (0.021, 0.013, 0.029), ink, n=14)
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, manga)
        cyl(b, (0, 0, -0.18), 0.06, 0.36, manga, 0.02, top=0.074, n=28)
        cyl(b, (0, 0, -0.345), 0.067, 0.04, MARFIL if manga != MARFIL else torso, 0.01, n=28)
        ball(b, (0, 0, -BRAZO), 0.07, piel, n=18)
        ball(b, (-s * 0.05, -0.035, -0.4), (0.026, 0.026, 0.045), piel, n=12)
        graba(b, GIRO, lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    ring(t, (0, 0, 0.44), 0.105, 0.028, manga)
    extra(t, n)
    visible(ve, *papel.tramos)


def aire_crema(t, n):
    """Bufanda lila, botones y bolso al costado."""
    ring(t, (0, -0.005, 0.435), 0.125, 0.042, LILA_4)
    box(t, (0.09, -0.2, 0.32), (0.08, 0.035, 0.22), LILA_4, 0.014, (deg(-6), 0, 0))
    for z in (0.12, 0.22):
        cyl(t, (-0.03, -0.215, z), 0.017, 0.02, MADERA, 0.004, FRONT, n=14)
    box(t, (-0.25, 0.02, 0.0), (0.09, 0.2, 0.17), MADERA, 0.03)
    ball(n, (0.0, 0.05, 0.33), (0.13, 0.12, 0.09), "#8a8794", n=20)


def aire_informatica(t, n):
    """Moño, cremallera, bolsillos del chaleco y la banda clara de la espalda."""
    ball(n, (0, 0.1, 0.4), 0.085, "#5a3425", n=20)
    ring(n, (0, 0.085, 0.36), 0.055, 0.016, MARFIL)
    box(t, (0, -0.205, 0.22), (0.022, 0.03, 0.34), MARFIL, 0.006, (deg(-5), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.11, -0.187, 0.12), (0.1, 0.035, 0.1), "#a8742a", 0.012, (0, 0, deg(28 * s)))
    box(t, (0, 0.203, 0.3), (0.2, 0.022, 0.07), MARFIL, 0.01, (deg(5), 0, 0))


def aire_vecino(t, n):
    """Camisa clara, corbata y solapas."""
    box(t, (0, -0.196, 0.3), (0.1, 0.03, 0.22), MARFIL, 0.01, (deg(-6), 0, 0))
    box(t, (0, -0.216, 0.27), (0.04, 0.016, 0.24), LILA_4, 0.006, (deg(-6), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.075, -0.2, 0.3), (0.045, 0.03, 0.2), "#64798f", 0.01, (deg(-6), s * deg(-14), 0))


def hacer_paleta(e):
    """El disco menta con su visto bueno, sobre un mango; el origen está en la mano."""
    ve = group("Disco a la vista", e)
    g = group("Disco", ve)
    cyl(g, (0, 0, 0.05), 0.022, 0.26, MADERA, 0.006, n=16)
    cyl(g, (0, 0, 0.36), 0.225, 0.05, lit(mint, 1.0), 0.014, FRONT, n=56)
    ring(g, (0, 0, 0.36), 0.225, 0.02, brass(), rot=FRONT)
    line(g, [(-0.1, -0.034, 0.36), (-0.025, -0.034, 0.285), (0.115, -0.034, 0.45)], 0.026, PORCELANA)
    return ve, g


def hacer_planta(e, x, y, k):
    """Maceta con una mata alta. Devuelve la mata, que se mece."""
    m = group("Planta", e, (x, y, S), Z, k)
    cyl(m, (0, 0, 0.2), 0.17, 0.4, BARRO, 0.03, top=0.23, n=36)
    ring(m, (0, 0, 0.385), 0.225, 0.026, BARRO)
    cyl(m, (0, 0, 0.385), 0.2, 0.02, TIERRA, 0.004, n=28)
    mata = group("Mata", m, (0, 0, 0.39))
    for i, (giro, incl, alto) in enumerate(((10, 5, 1.12), (80, 17, 0.9), (155, 15, 0.98), (230, 16, 0.78),
                                            (300, 20, 0.86), (40, 28, 0.55), (195, 29, 0.52))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.12, 0.23), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_banco(e):
    """Banco de madera con una farola detrás y una maleta al lado."""
    cyl(e, (2.34, 0.5, S + 0.04), 0.17, 0.08, GOMA, 0.02, n=32)
    cyl(e, (2.34, 0.5, S + 0.86), 0.032, 1.62, brass(), 0.006, n=18)
    cyl(e, (2.34, 0.5, S + 1.68), 0.1, 0.05, GOMA, 0.012, n=28)
    ball(e, (2.34, 0.5, S + 1.86), 0.19, lit("#fff0cf", 0.8), n=32)
    g = group("Banco", e, (2.26, -0.42, S), (0, 0, deg(-72)))
    for k in range(3):
        box(g, (0, -0.12 + k * 0.12, 0.33), (0.96, 0.1, 0.05), MADERA, 0.016)
    for s in (-1, 1):
        box(g, (s * 0.36, 0, 0.154), (0.06, 0.32, 0.304), GOMA, 0.018)
    m = group("Maleta", e, (2.02, -1.24, S), (0, 0, deg(-32)))
    box(m, (0, 0, 0.29), (0.34, 0.2, 0.46), CELESTE, 0.045)
    for dx in (-0.09, 0.0, 0.09):
        box(m, (dx, 0, 0.29), (0.025, 0.215, 0.38), "#4f8fcb", 0.008)
    for dx in (-0.11, 0.11):
        cyl(m, (dx, 0, 0.035), 0.034, 0.05, GOMA, 0.008, (0, pi / 2, 0), n=18)
        cyl(m, (dx * 0.7, 0.04, 0.6), 0.011, 0.2, brass(), 0.003, n=10)
    cyl(m, (0, 0.04, 0.705), 0.02, 0.2, GOMA, 0.006, (0, pi / 2, 0), n=14)


# Montaje ---------------------------------------------------------------------------------------------


def anima_escalera(e, x):
    arriba = x == XA
    hacer_escalera(e, x)
    portal, luces, flecha = hacer_portal(e, x, arriba)
    graba(portal, "scale", lambda f: (LATIDO[x](f),) * 3)
    graba(flecha, "location", lambda f: (0, -0.075, (0.655 if arriba else 0.7) + brinco(x, f)))
    hojas, rojas, grises = hacer_barrera(e, x)
    for s, h in zip((-1, 1), hojas):
        graba(h, GIRO, lambda f, s=s: (0, 0, deg(s * BARRERA[x](f))))
    for g in (luces["menta"], *grises):
        visible(g, *MARCHA[x])
    for g in (luces["coral"], *rojas):
        visible(g, *complemento(MARCHA[x]))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(e)
    hacer_altillo(e)
    anima_escalera(e, XA)
    anima_escalera(e, XB)
    hacer_banco(e)
    mata = hacer_planta(e, -1.72, 0.45, 0.92)
    for a, b in ((16, 20), (36, 43), (57, 65), (83, 91), (94, 101)):  # cada arranque y cada parada
        sacude(mata, a, b, (4, 7, 0))
    for f in BORDES:
        key(mata, f, GIRO, Z)
    hacer_persona(e, DE_CREMA, "Persona de crema", CREMA, CREMA, "#8c7f9c", "#8a8794", "#d9a07a", aire_crema)
    hacer_persona(e, INFORMATICA, "Persona de Informática", OCRE, MARFIL, "#3c4a5e", "#5a3425", "#e0a67c",
                  aire_informatica)
    hacer_persona(e, VECINO, "Vecino", AZULGRIS, AZULGRIS, "#46566a", "#2b2530", "#c58a62", aire_vecino)
    ve, paleta = hacer_paleta(e)
    camara = cfg.get("angle", CAMERA[2]) - ESC

    def giro_paleta(f):
        vuelco, mira = PALETA(f)
        return 0, deg(vuelco), deg(mezcla(VECINO.rumbo(f), float(camara), mira))
    graba(paleta, GIRO, giro_paleta)
    graba(paleta, "location", lambda f: VECINO.mano(1, max(33, min(68, f))))
    visible(ve, ACCIONES["dos"])
    return dict(ACCIONES)
