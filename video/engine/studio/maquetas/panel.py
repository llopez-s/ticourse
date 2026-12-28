"""El tablero de fichas de la estación: qué filas de la tabla cambian cuando el sistema sube de categoría.

Un tablero enorme azul noche con marco de latón: cuatro filas (medidas) de tres casillas (categorías) con piezas marfil
que giran sobre su eje. Encima, tres pilotos en fila: blanco, ámbar y violeta. A la izquierda, una torre con cinco
palancas, una por dimensión. Delante, de espaldas, la técnica y la Unidad de Seguridad miran desde un banco.

- `sube`: una palanca sube de abajo arriba y golpea el dintel; se apaga el piloto ámbar y crece el violeta.
- `filas`: un marco de latón recorre las filas. La 1 y la 3 ganan una pieza menta a la derecha; la 2 y la 4 dan media
  vuelta y vuelven iguales.
- `igual`: las tres casillas de la fila 4 giran a la vez y vuelven idénticas; una chapa violeta baja del tablero y tapa
  el canto de esa fila.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  sube    1 la palanca coge impulso, sube y golpea el dintel (10), que salta                   reposo 16
         17 se apaga el ámbar (18), se enciende el violeta (19) y crece; ola en las casillas    reposo 25
         26 el tablero tiembla entero y los dos se sobresaltan en el banco                      reposo 33-34
  filas  35 el marco baja a la fila 1 (42) y su casilla derecha gana la pieza menta (46)        reposo 47
         48 baja a la fila 2 (53) y sus tres casillas vuelven iguales                           reposo 58
         59 fila 3 (63), que gana la menta (66), y fila 4 (70), que vuelve igual                reposo 73-74
  igual  75 las tres casillas de la fila 4 toman impulso y dan media vuelta a la vez (84)       reposo 86
         87 el piloto violeta late dos veces y crece; asoma la chapa violeta                    reposo 95
         96 la chapa cae hasta el canto de la fila 4 (100) y rebota                             reposo 103-104

La escena está girada `ESC` grados: la cámara ve el tablero un poco desde la izquierda.
"""

from bisect import bisect_right
from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import suave, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (7.2, 1.55, -20, 12)
ACCIONES = dict(sube=[1, 34], filas=[35, 74], igual=[75, 104])
# El dintel en lo alto, el piloto crecido de más, el tablero en plena sacudida, el marco pasado de largo en cada fila,
# las casillas de canto y el latido mayor.
EXTREMOS = [12, 22, 27, 37, 51, 61, 81, 91, 93]
# La palanca, arriba; el piloto violeta, encendido y grande; la pieza menta de la fila 1, a la vista; la chapa, puesta.
LATE_ANCHORS = {"palanca": 15, "piloto": 25, "filas": 47, "igual": 103}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "palanca": (-1.9423, -0.1031, 1.8),  # el puño de la palanca que sube, ya arriba (15-104)
    "piloto": (1.4696, 0.5024, 3.28),  # el piloto violeta, encendido y grande (25-104)
    "fila1": (-0.2353, 0.8538, 2.5425),  # la casilla izquierda de la fila 1 (siempre)
    "fila2": (-0.2353, 0.8538, 2.1075),  # la casilla izquierda de la fila 2 (siempre)
    "fila4": (-0.2353, 0.8538, 1.2375),  # la casilla izquierda de la fila 4 (siempre)
    "sube": (-1.8625, 0.2171, 2.36),  # la campana del dintel, donde golpea la palanca (siempre)
    "filas": (2.2244, 0.349, 2.5425),  # la pieza menta que gana la fila 1 (47-104)
    "igual": (-0.045, 0.6659, 0.92),  # la chapa violeta, en el canto de la fila 4 (103-104)
    "foco": (0.8677, 0.6593, 1.89),  # el centro del tablero
}

S = 0.36  # suelo: el andén, sobre la tapa de la peana
FIN = ACCIONES["igual"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -10
CADERA, HOMBRO, BRAZO = 0.48, (0.24, -0.02, 0.38), 0.43

NOCHE, NOCHE_2, NOCHE_3 = "#26345c", "#344780", "#18213f"
MARFIL, CREMA = "#f8f1e0", "#e6dcc4"
VIOLETA, VIOLETA_2, LILA = "#8a63e0", "#6a45bd", "#b9a0f5"
ANDEN, ANDEN_2 = "#8fa3b5", "#74899c"
MADERA = "#d6a872"
AMARILLO, AMARILLO_2 = "#e8b93c", "#b98a1e"
TEJA, TEJA_2 = "#7f9d86", "#5f7c67"
OCRE, OCRE_2, CASTANO, MARINO = "#c98a2e", "#a86f1f", "#5a3425", "#22365c"

# Tablero: sitio, medio ancho y alturas medidas desde el suelo.
TX, TY, MEDIO = 0.74, 0.85, 1.8
ABAJO, CAJON, ARRIBA = 0.5, 2.4, 2.7
PASO, COLUMNA = 0.435, 1.12
FILAS = tuple(CAJON - PASO * (i + 0.5) for i in range(4))
CASILLA = (1.04, 0.05, 0.37)
MARCO_Y, CHAPA_Y = -0.31, -0.172
CHAPA_ALTA, CHAPA_ASOMA, CHAPA_BAJA = 2.55, 2.2, 0.56
PILOTO_X = (-0.62, 0.0, 0.62)
# Torre: sitio, giro, alto y alturas de los tres niveles de una palanca.
TORRE, TORRE_G, TORRE_H = (-1.86, 0.06), -4.0, 1.78
NIVELES = (0.4, 0.92, 1.44)
PUESTAS = (1, 0, None, 1, 0)  # la tercera es la que sube
BANCO, ASIENTO = (0.3, -2.12), 0.26
# Giro de la casilla derecha en las filas que ganan la menta, y de las tres casillas en las que vuelven iguales.
GANA = {0: (41, 46), 2: (62, 66)}
VUELVE = {1: (52, 57), 3: (68, 72)}


# Movimiento, sin Blender: cada valor es una función de la pose ----------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def curva(*trozos):
    """Función de la pose. Cada trozo es (pose, valor) o una lista; entre trozos se mantiene el último valor."""
    tabla = {}
    for t in trozos:
        tabla.update(t if isinstance(t, list) else [t])
    poses = sorted(tabla)
    return lambda f: tabla[poses[max(0, bisect_right(poses, f) - 1)]]


def pasos(*hitos):
    """Trozo suave que pasa por cada (pose, valor), parándose en él."""
    salida = [hitos[0]]
    for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
        salida += [(f, mezcla(a, b, suave((f - f0) / (f1 - f0)))) for f in range(f0 + 1, f1 + 1)]
    return salida


def coloca(p, donde, rot=Z, medida=1):
    """Un punto de una pieza (giros en grados, en el orden de Blender) visto desde su padre."""
    x, y, z = (v * medida for v in p)
    y, z = gira((y, z), rot[0])
    z, x = gira((z, x), rot[1])
    x, y = gira((x, y), rot[2])
    return x + donde[0], y + donde[1], z + donde[2]


def apunta(d):
    """Giro, en grados, que lleva el eje -z a la dirección `d`."""
    return degrees(asin(max(-1, min(1, d[1] / hypot(*d))))), degrees(atan2(-d[0], -d[2])), 0


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def orienta(ob, valor):
    """Como `graba`, con el giro en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(v) for v in valor(f)))


def talla(ob, valor):
    graba(ob, "scale", lambda f: valor(f) if isinstance(valor(f), tuple) else (max(HIDE, valor(f)),) * 3)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    talla(ob, lambda f: 1.0 if any(a <= f <= b for a, b in tramos) else HIDE)


class Persona:
    """Dónde está, hacia dónde mira, cuánto se inclina y a dónde van sus manos en cada pose.

    Una mano va a un punto del tronco («c», desde la cadera) o de la escena («e», función de la pose). El brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, sitio, rumbo, inclina, cabeza, manos, medida=1.1):
        self.sitio, self.rumbo, self.inclina, self.cabeza = sitio, rumbo, inclina, cabeza
        self.manos, self.medida = manos, medida

    def al_tronco(self, p, f):
        x, y, z = (q - o for q, o in zip(p, self.sitio(f)))
        x, y = gira((x, y), -self.rumbo(f))
        y, z = gira((y / self.medida, z / self.medida - CADERA), -self.inclina(f))
        return x / self.medida, y, z

    def mano(self, lado, f):
        def sitio(hito):
            return self.al_tronco(hito[2](f), f) if hito[1] == "e" else hito[2]
        filas = self.manos[lado]
        a = max((h for h in filas if h[0] <= f), key=lambda h: h[0], default=filas[0])
        b = min((h for h in filas if h[0] >= f), key=lambda h: h[0], default=filas[-1])
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        # Entre dos gestos el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.72 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def hacer_persona(par, per, nombre, torso, manga, pelo, piel, extra=None):
    """Persona sentada, de cabeza grande, con tronco, cabeza y brazos articulados. Devuelve el cuerpo."""
    c = group(nombre, par, Z, Z, per.medida)
    for s in (-1, 1):
        cyl(c, (s * 0.11, -0.17, CADERA), 0.09, 0.42, CARA, 0.035, FRONT, n=24)
        cyl(c, (s * 0.11, -0.36, 0.3), 0.08, 0.38, CARA, 0.035, n=24)
        box(c, (s * 0.11, -0.41, 0.09), (0.15, 0.26, 0.08), ink, 0.035)
    t = group("Tronco", c, (0, 0, CADERA))
    cyl(t, (0, 0, 0.2), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(t, (0, 0, 0.46), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        orienta(b, lambda f, s=s: per.brazo(s, f)[0])
        talla(b, lambda f, s=s: per.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    if extra:
        extra(t, n)
    graba(c, "location", per.sitio)
    orienta(c, lambda f: (0, 0, per.rumbo(f)))
    orienta(t, lambda f: (per.inclina(f), 0, 0))
    orienta(n, per.cabeza)
    return c

def salto(a, b, alto):
    """Trozo de altura: un bote de `alto` entre dos poses."""
    return [(f, p[2]) for f, p in valores_lanza(a, b, Z, Z, alto)]


# Trayectorias ----------------------------------------------------------------------------------------

_BAJO, _ALTO = NIVELES[0] - 0.12, NIVELES[2] + 0.1
PALANCA = curva(
    pasos((1, NIVELES[0]), (4, _BAJO)),
    [(f, mezcla(_BAJO, _ALTO, ((f - 4) / 6) ** 1.6)) for f in range(5, 11)],
    pasos((10, _ALTO), (13, NIVELES[2] - 0.05), (15, NIVELES[2])),
)
DINTEL = curva((1, 0.0), salto(10, 15, 0.26))
LADEO = curva((1, 0.0), valores_sacude(10, 16, 9))
TORRE_T = curva(pasos((1, 0.0), (4, 1.6), (8, -1.2), (10, 0.0)), valores_sacude(10, 16, 2.6))
TEMBLOR = curva(
    (1, 0.0), valores_sacude(10, 14, 0.7), valores_sacude(26, 33, 2.6), valores_sacude(41, 46, 0.8),
    valores_sacude(53, 58, 0.8), valores_sacude(66, 71, 0.9), valores_sacude(80, 86, 1.2), valores_sacude(99, 103, 1.6),
)
MARCO = curva(
    (1, CHAPA_ALTA),
    pasos((35, CHAPA_ALTA), (37, CHAPA_ALTA + 0.1), (40, FILAS[0] - 0.07), (42, FILAS[0])),
    valores_gesto(48, 53, FILAS[0], FILAS[1], 0.12, 0.14),
    valores_gesto(59, 63, FILAS[1], FILAS[2], 0.1, 0.12),
    valores_gesto(66, 70, FILAS[2], FILAS[3], 0.0, 0.12),
    pasos((75, FILAS[3]), (78, FILAS[3] + 0.13), (81, FILAS[3] - 0.03), (83, FILAS[3])),
    pasos((99, FILAS[3]), (101, FILAS[3] - 0.045), (103, FILAS[3])),
)
CHAPA = curva(
    (1, CHAPA_ALTA),
    pasos((87, CHAPA_ALTA), (91, CHAPA_ASOMA - 0.05), (93, CHAPA_ASOMA + 0.03), (95, CHAPA_ASOMA)),
    [(f, mezcla(CHAPA_ASOMA, CHAPA_BAJA, ((f - 95) / 5) ** 2)) for f in range(96, 101)],
    [(101, CHAPA_BAJA + 0.09), (102, CHAPA_BAJA + 0.03), (103, CHAPA_BAJA)],
)
GRANDE = 1.18
LATIDO = curva(
    (1, 1.0), pasos((19, 0.8), (22, 1.36), (25, GRANDE)),
    pasos((87, GRANDE), (89, 1.0), (91, 1.36), (92, 1.12), (93, 1.4), (95, 1.3)),
)


def vuelta(fila, col):
    """Giro de una casilla: media vuelta donde toca y un vaivén de ola cuando se enciende el violeta."""
    ola = 17 + (3 - fila) + col
    trozos = [(1, 0.0), pasos((ola, 0.0), (ola + 1, 20.0), (ola + 2, -16.0), (ola + 3, 0.0))]
    if fila in VUELVE:
        a, b = VUELVE[fila]
        trozos.append(valores_gesto(a + col - 1, b + col - 1, 0.0, 180.0, 0.06, 0.1))
    elif col == 2:
        trozos.append(valores_gesto(*GANA[fila], 0.0, 180.0, 0.08, 0.1))
    else:  # las otras dos de la fila solo se estremecen
        a = GANA[fila][0]
        trozos.append(pasos((a, 0.0), (a + 2, 14.0), (a + 3, -9.0), (a + 4, 0.0)))
    if fila == 3:
        trozos.append(pasos((75, 180.0), (78, 150.0), (82, 374.0), (84, 353.0), (86, 360.0)))
    return curva(*trozos)


def tablero(p):
    return suma(p, (TX, TY, S))


def torre(p):
    return coloca(p, (*TORRE, S), (0, 0, TORRE_G))


# Las dos personas del banco, de espaldas -------------------------------------------------------------

REGAZO = {s: (s * 0.17, -0.3, 0.05) for s in (-1, 1)}
ALTO = {s: (s * 0.46, -0.16, 0.62) for s in (-1, 1)}
MEDIDA = 0.78
ALTURA = S + ASIENTO + 0.07 - CADERA * MEDIDA


def sentada(x, giro, botes, inclina, cabeza, manos):
    sube = curva((1, 0.0), *[salto(*b) for b in botes])
    return Persona(lambda f: (x, BANCO[1], ALTURA + sube(f)), lambda f: giro, inclina, cabeza, manos, MEDIDA)


TECNICA = sentada(
    BANCO[0] - 0.46, 184.0, ((10, 14, 0.09), (27, 31, 0.14), (43, 47, 0.07), (81, 85, 0.07)),
    inclina=curva(
        (1, 4.0), pasos((8, 4.0), (12, -9.0), (16, 4.0)), pasos((26, 4.0), (28, -12.0), (33, 4.0)),
        pasos((64, 4.0), (67, 12.0), (72, 4.0)), pasos((96, 4.0), (101, -8.0), (103, 4.0)),
    ),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la torre).
    cabeza=curva(
        (1, (-6.0, 0, 38.0)), pasos((10, (-6.0, 0, 38.0)), (13, (-16.0, 0, 44.0)), (16, (-10.0, 0, 38.0))),
        pasos((17, (-10.0, 0, 38.0)), (21, (-22.0, 0, -16.0)), (25, (-20.0, 0, -14.0))),
        pasos((35, (-14.0, 0, 0)), (37, (-14.0, 0, 0)), (43, (-12.0, 0, -28.0))),
        pasos((48, (-12.0, 0, -28.0)), (52, (-8.0, 0, 20.0)), (57, (-8.0, 0, -20.0))),
        pasos((59, (-8.0, 0, -20.0)), (64, (-4.0, 0, -28.0)), (68, (0, 0, 14.0)), (73, (0, 0, -12.0))),
        pasos((75, (0, 0, 0)), (78, (0, 0, 0)), (81, (6.0, 0, 16.0)), (85, (0, 0, 0))),
        pasos((87, (0, 0, 0)), (91, (-20.0, 0, -18.0)), (95, (-18.0, 0, -18.0)), (100, (6.0, 0, 0)),
              (103, (2.0, 0, 0))),
    ),
    manos={s: (
        (1, "c", REGAZO[s]), (17, "c", REGAZO[s]), (21, "c", ALTO[s]), (24, "c", (s * 0.42, -0.2, 0.52)),
        (26, "c", (s * 0.42, -0.2, 0.52)), (28, "c", ALTO[s]), (32, "c", REGAZO[s]), (99, "c", REGAZO[s]),
        (101, "c", (s * 0.36, -0.3, 0.26)), (103, "c", (s * 0.34, -0.3, 0.2)),
    ) for s in (-1, 1)},
)
SENALA = (0.4, -0.38, 0.6)
UNIDAD = sentada(
    BANCO[0] + 0.46, 176.0, ((11, 15, 0.07), (28, 32, 0.12), (54, 58, 0.07), (83, 86, 0.07)),
    inclina=curva(
        (1, 2.0), pasos((26, 2.0), (29, -11.0), (33, 2.0)), pasos((41, 2.0), (45, 12.0), (47, 8.0)),
        pasos((48, 8.0), (52, 2.0)), pasos((96, 2.0), (100, 12.0), (103, 6.0)), (75, 2.0),
    ),
    cabeza=curva(
        (1, (-4.0, 0, 34.0)), pasos((10, (-4.0, 0, 34.0)), (14, (-14.0, 0, 46.0)), (16, (-8.0, 0, 40.0))),
        pasos((17, (-8.0, 0, 40.0)), (22, (-22.0, 0, 6.0)), (25, (-20.0, 0, 6.0))),
        pasos((35, (-14.0, 0, 6.0)), (38, (-14.0, 0, 6.0)), (44, (-12.0, 0, -14.0)), (47, (-12.0, 0, -14.0))),
        pasos((48, (-12.0, 0, -14.0)), (51, (-8.0, 0, 26.0)), (57, (-8.0, 0, -8.0))),
        pasos((60, (-8.0, 0, -8.0)), (65, (-4.0, 0, -14.0)), (69, (2.0, 0, 24.0)), (73, (0, 0, 8.0))),
        pasos((75, (0, 0, 8.0)), (78, (0, 0, 8.0)), (82, (8.0, 0, -8.0)), (86, (0, 0, 8.0))),
        pasos((87, (0, 0, 8.0)), (91, (-20.0, 0, 4.0)), (95, (-18.0, 0, 4.0)), (100, (8.0, 0, 12.0)),
              (103, (4.0, 0, 12.0))),
    ),
    manos={
        -1: ((1, "c", REGAZO[-1]),),
        1: ((1, "c", REGAZO[1]), (40, "c", REGAZO[1]), (44, "c", SENALA), (48, "c", SENALA), (52, "c", REGAZO[1]),
            (61, "c", REGAZO[1]), (65, "c", SENALA), (67, "c", SENALA), (72, "c", REGAZO[1]), (77, "c", REGAZO[1]),
            (82, "c", (0.4, -0.34, 0.4)), (86, "c", REGAZO[1]), (97, "c", REGAZO[1]), (101, "c", (0.4, -0.4, 0.44)),
            (103, "c", (0.4, -0.4, 0.38))),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        palanca=torre((0, -0.5, NIVELES[2])),
        piloto=tablero((PILOTO_X[2], -0.1, ARRIBA + 0.22)),
        fila1=tablero((-COLUMNA, -0.05, FILAS[0])),
        fila2=tablero((-COLUMNA, -0.05, FILAS[1])),
        fila4=tablero((-COLUMNA, -0.05, FILAS[3])),
        sube=torre((0, -0.17, TORRE_H + 0.22)),
        filas=tablero((COLUMNA + 0.27, -0.12, FILAS[0])),
        igual=tablero((-0.9, CHAPA_Y - 0.03, CHAPA_BAJA)),
        foco=tablero((0, -0.05, (FILAS[1] + FILAS[2]) / 2)),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_anden(escena):
    """Andén de losas con su franja de seguridad y el cable que va de la torre al tablero."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, ANDEN, 0.004, n=112)
    for i in range(5):
        q = -1.8 + i * 0.9
        largo = 2 * (2.58 ** 2 - q ** 2) ** 0.5
        box(escena, (0, q, S + 0.001), (largo, 0.02, 0.004), ANDEN_2, 0.001)
        box(escena, (q, 0, S + 0.001), (0.02, largo, 0.004), ANDEN_2, 0.001)
    box(escena, (0.3, -1.08, S + 0.004), (4.1, 0.13, 0.008), AMARILLO, 0.003)
    suelo = S + 0.034
    line(escena, [(-1.5, 0.26, suelo), (-1.3, 0.62, suelo), (-1.0, 0.8, suelo), (-0.72, 0.86, S + 0.1)], 0.032, CARA,
         soft=True)


def hacer_casilla(t, fila, col):
    """Pieza marfil que gira sobre su eje; las dos caras llevan los mismos renglones. La casilla derecha de las filas 1
    y 3 guarda detrás la pieza menta."""
    g = group("Casilla", t, ((col - 1) * COLUMNA, 0, FILAS[fila]))
    box(g, Z, CASILLA, MARFIL, 0.02)
    corto = (0.24, 0.32, 0.18, 0.28)[(fila + col) % 4]
    for cara in (1, -1):  # la de atrás, girada media vuelta sobre el eje
        y = -0.03 * cara
        cyl(g, (-0.41, y, 0.02 * cara), 0.05, 0.014, NOCHE_2, 0.004, FRONT, n=20)
        box(g, (-0.13, y, 0.08 * cara), (0.36, 0.014, 0.048), NOCHE_2, 0.005)
        box(g, (-0.31 + corto / 2, y, -0.045 * cara), (corto, 0.014, 0.042), ANDEN_2, 0.005)
    if fila in GANA and col == 2:
        box(g, (0.27, 0.06, 0), (0.42, 0.08, 0.31), lit(mint, 0.45), 0.03)
        box(g, (0.27, 0.105, 0), (0.18, 0.014, 0.05), MARFIL, 0.005)
        box(g, (0.27, 0.106, 0), (0.05, 0.014, 0.18), MARFIL, 0.005)
    v = vuelta(fila, col)
    orienta(g, lambda f: (v(f), 0, 0))


def hacer_pilotos(t):
    """Tres pilotos sobre el cajón, cada uno con su cúpula apagada; el ámbar y el violeta, con su gemela encendida."""
    colores = (("#a9b4c2", None), ("#7d6236", amber), ("#4b3f7c", VIOLETA))
    for i, (x, (apagado, color)) in enumerate(zip(PILOTO_X, colores)):
        cyl(t, (x, 0, ARRIBA + 0.03), 0.23, 0.08, brass(), 0.02, n=48)
        cyl(t, (x, 0, ARRIBA + 0.075), 0.195, 0.03, CARA, 0.008, n=40)
        g = group("Piloto", t, (x, 0, ARRIBA + 0.08))
        ball(g, (0, 0, 0.09), (0.17, 0.17, 0.19), apagado, n=32)
        if color is None:
            continue
        luz = group("Piloto encendido", g)
        ball(luz, (0, 0, 0.09), (0.18, 0.18, 0.2), lit(color, 1.3), n=32)
        ring(luz, (0, 0, 0.012), 0.21, 0.02, lit(color, 1.3))
        if color == amber:
            visible(luz, (1, 15), (17, 17))
            talla(g, curva((1, 1.0), pasos((14, 1.0), (16, 1.14), (18, 1.0))))
        else:
            visible(luz, (19, FIN))
            talla(g, LATIDO)


def hacer_tablero(escena):
    """El tablero: cajón de arriba, marco de latón, fondo hueco donde giran las casillas, patas y pilotos."""
    t = group("Tablero", escena)
    graba(t, "location", lambda f: (TX, TY, S + 1.63 * abs(sin(deg(TEMBLOR(f))))))  # se apoya en una pata
    orienta(t, lambda f: (0, TEMBLOR(f), 0))
    ancho, medio = 2 * MEDIO, (CAJON + ARRIBA) / 2
    for s in (-1, 1):
        box(t, (s * 1.42, 0.06, 0.26), (0.15, 0.2, 0.52), NOCHE_3, 0.03)
        box(t, (s * 1.42, 0.02, 0.035), (0.42, 0.86, 0.07), NOCHE, 0.025)
        box(t, (s * 1.42, 0.02, 0.075), (0.24, 0.6, 0.02), brass(), 0.008)
        box(t, (s * (MEDIO - 0.06), 0.03, (ABAJO + ARRIBA) / 2), (0.12, 0.36, ARRIBA - ABAJO), NOCHE, 0.03)
        box(t, (s * (MEDIO - 0.06), -0.155, (ABAJO + ARRIBA) / 2), (0.075, 0.02, ARRIBA - ABAJO - 0.1), brass(), 0.008)
        box(t, (s * COLUMNA / 2, 0.24, (ABAJO + CAJON) / 2), (0.05, 0.05, CAJON - ABAJO), NOCHE_2, 0.012)
    box(t, (0, 0.3, (ABAJO + CAJON) / 2), (ancho - 0.1, 0.06, CAJON - ABAJO + 0.1), NOCHE_3, 0.02)
    box(t, (0, 0.03, ABAJO + 0.076), (ancho - 0.01, 0.352, 0.16), NOCHE, 0.03)
    # Cajón hueco: frente, trasera y tapa; la chapa violeta espera dentro.
    box(t, (0, -0.225, medio), (ancho - 0.01, 0.05, ARRIBA - CAJON), NOCHE, 0.018)
    box(t, (0, 0.2, medio), (ancho - 0.01, 0.24, ARRIBA - CAJON), NOCHE, 0.03)
    box(t, (0, 0.03, ARRIBA - 0.02), (ancho + 0.06, 0.58, 0.05), NOCHE_2, 0.018)
    box(t, (0, -0.258, ARRIBA - 0.03), (ancho + 0.08, 0.02, 0.05), brass(), 0.008)
    for x in (-1.62, -0.54, 0.54, 1.62):
        cyl(t, (x, -0.255, medio - 0.02), 0.035, 0.02, brass(), 0.006, FRONT, n=20)
    for fila in range(4):
        cyl(t, (0, 0, FILAS[fila]), 0.02, ancho - 0.16, brass(), 0.005, (0, pi / 2, 0), n=16)
        for col in range(3):
            hacer_casilla(t, fila, col)
    hacer_pilotos(t)
    return t


def hacer_marco(t):
    """Marco de latón que recorre las filas, con dos patines que corren por los postes."""
    g = group("Marco", t)
    graba(g, "location", lambda f: (0, MARCO_Y, MARCO(f)))
    for s in (-1, 1):
        box(g, (0, 0, s * 0.215), (2 * MEDIO + 0.02, 0.055, 0.055), brass(), 0.018)
        box(g, (s * (MEDIO - 0.02), 0, 0), (0.06, 0.055, 0.46), brass(), 0.018)
        box(g, (s * (MEDIO + 0.045), 0.16, 0), (0.05, 0.36, 0.2), brass(), 0.016)
        cyl(g, (s * (MEDIO + 0.02), -0.03, 0), 0.085, 0.05, CREMA, 0.014, FRONT, n=28)
        cyl(g, (s * (MEDIO + 0.02), -0.06, 0), 0.032, 0.03, brass(), 0.008, FRONT, n=20)


def hacer_chapa(t):
    """Chapa violeta con canto claro y dos tornillos; sale del cajón y baja al canto de la fila 4."""
    g = group("Chapa", t)
    graba(g, "location", lambda f: (0, CHAPA_Y, CHAPA(f)))
    box(g, Z, (3.3, 0.036, 0.26), lit(VIOLETA, 0.35), 0.014)
    box(g, (0, -0.02, 0.09), (3.2, 0.012, 0.025), LILA, 0.004)
    for x in (-1.5, 1.5):
        cyl(g, (x, -0.022, -0.03), 0.045, 0.02, brass(), 0.006, FRONT, n=24)
        box(g, (x, -0.034, -0.03), (0.06, 0.008, 0.014), VIOLETA_2, 0.002, (0, deg(35), 0))


def hacer_torre(escena):
    """Torre de porcelana con cinco palancas en sus ranuras y un dintel suelto con campana, que salta con el golpe."""
    g = group("Torre", escena, (*TORRE, S))
    orienta(g, lambda f: (0, TORRE_T(f), TORRE_G))
    box(g, (0, 0, 0.05), (1.22, 0.62, 0.1), CARA, 0.03)
    box(g, (0, 0, TORRE_H / 2 + 0.04), (1.12, 0.5, TORRE_H - 0.08), PORCELANA, 0.05)
    box(g, (0, -0.25, 0.92), (1.0, 0.03, 1.36), NOCHE, 0.012)
    for z, tono in zip(NIVELES, (NIEBLA, amber, VIOLETA)):
        box(g, (0, -0.267, z), (0.98, 0.012, 0.024), tono, 0.004)
    for s in (-1, 1):
        for z in (0.17, 1.67):
            cyl(g, (s * 0.5, -0.255, z), 0.026, 0.02, brass(), 0.006, FRONT, n=16)
    for i, nivel in enumerate(PUESTAS):
        x = (i - 2) * 0.2
        box(g, (x, -0.27, 0.92), (0.06, 0.016, 1.24), ink, 0.006)
        p = group("Palanca", g, (x, -0.27, NIVELES[nivel or 0]))
        cyl(p, (0, -0.07, 0), 0.026, 0.16, brass(), 0.008, FRONT, n=20)
        if nivel is None:
            box(p, (0, -0.17, 0), (0.23, 0.14, 0.18), brass(), 0.04)
            box(p, (0, -0.243, 0), (0.15, 0.014, 0.05), MARFIL, 0.005)
            graba(p, "location", lambda f, x=x: (x, -0.27, PALANCA(f)))
        else:
            box(p, (0, -0.17, 0), (0.13, 0.1, 0.1), CELESTE, 0.03)
    d = group("Dintel", g)
    graba(d, "location", lambda f: (0, 0, TORRE_H + DINTEL(f)))
    orienta(d, lambda f: (0, LADEO(f), 0))
    box(d, (0, -0.06, 0.065), (1.26, 0.7, 0.13), NOCHE_2, 0.035)
    box(d, (0, -0.415, 0.065), (1.16, 0.02, 0.05), brass(), 0.008)
    cyl(d, (0, 0, 0.15), 0.21, 0.04, brass(), 0.012, n=36)
    ball(d, (0, 0, 0.17), (0.18, 0.18, 0.17), brass(), n=28)
    ball(d, (0, 0, 0.35), 0.04, brass(), n=16)


def hacer_banco(escena):
    """Banco de listones, visto por detrás, y dos maletas que botan con cada golpe."""
    b = group("Banco", escena, (*BANCO, S))
    for y in (-0.16, 0.0, 0.16):
        box(b, (0, y, ASIENTO), (1.7, 0.13, 0.05), MADERA, 0.018)
    for z in (0.44, 0.58):
        box(b, (0, -0.27, z), (1.7, 0.045, 0.11), MADERA, 0.018)
    for s in (-1, 1):
        box(b, (s * 0.7, 0, 0.14), (0.06, 0.4, 0.27), NOCHE_3, 0.02)
        box(b, (s * 0.7, -0.24, 0.42), (0.06, 0.05, 0.5), NOCHE_3, 0.016)
    for i, (x, y, w, h, giro, color, canto) in enumerate((
        (-1.42, -1.5, 0.62, 0.46, 14, AMARILLO, AMARILLO_2), (-0.98, -1.86, 0.44, 0.32, -10, TEJA, TEJA_2),
    )):
        m = group("Maleta", escena)
        bote = curva((1, 0.0), salto(10 + i, 15 + i, 0.14), salto(27, 32, 0.15), salto(53, 57, 0.06),
                     salto(81, 85, 0.08), salto(100, 103, 0.1))
        vaiven = curva((1, 0.0), valores_sacude(10 + i, 16 + i, 6), valores_sacude(27, 33, 6))
        graba(m, "location", lambda f, x=x, y=y, bote=bote: (x, y, S + bote(f)))
        orienta(m, lambda f, giro=giro, vaiven=vaiven: (vaiven(f), 0, giro))
        box(m, (0, 0, h / 2 + 0.03), (w, 0.2, h), color, 0.05)
        for s in (-1, 1):
            box(m, (s * w * 0.3, 0, h / 2 + 0.03), (0.055, 0.215, h + 0.01), canto, 0.012)
            cyl(m, (s * w * 0.4, 0, 0.03), 0.03, 0.16, CARA, 0.008, FRONT, n=16)
            box(m, (s * w * 0.12, -0.105, h * 0.72), (0.05, 0.02, 0.06), brass(), 0.006)
        ring(m, (0, 0, h + 0.03), w * 0.16, 0.018, canto, a0=0, a1=pi, rot=FRONT)


def aire_tecnica(t, n):
    """Moño con goma de latón, cuello de la camisa y costura del chaleco por la espalda."""
    ball(n, (0, 0.17, 0.36), 0.1, CASTANO, n=20)
    ring(n, (0, 0.14, 0.31), 0.07, 0.018, brass(), rot=(deg(-35), 0, 0))
    ring(t, (0, 0, 0.42), 0.1, 0.026, MARFIL)
    box(t, (0, 0.205, 0.2), (0.02, 0.02, 0.32), OCRE_2, 0.005, (deg(5), 0, 0))


def aire_unidad(t, n):
    """Pañuelo menta al cuello, con su pico en la espalda."""
    ring(t, (0, 0, 0.44), 0.105, 0.042, mint)
    box(t, (0, 0.175, 0.35), (0.13, 0.03, 0.13), mint, 0.012, (deg(5), deg(45), 0))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_anden(escena)
    t = hacer_tablero(escena)
    hacer_marco(t)
    hacer_chapa(t)
    hacer_torre(escena)
    hacer_banco(escena)
    hacer_persona(escena, TECNICA, "Técnica", OCRE, MARFIL, CASTANO, "#e0a67c", aire_tecnica)
    hacer_persona(escena, UNIDAD, "Unidad de Seguridad", MARINO, MARINO, "#c9ccd2", "#be7556", aire_unidad)
    return dict(ACCIONES)
