"""Dos direcciones repetidas: dos portales con la misma placa y un cartero que no sabe a cuál de los dos va su carta.

Dos casas amarillo limón idénticas, con la puerta verde y la misma placa de tres cuentas ámbar encima, ante un telón de
cielo lila. Delante, un cartero con su carrito y una carta grande que lleva las mismas tres cuentas. Hay un buzón, un
árbol y un gato que lo sigue todo con la mirada. No hay letras ni cifras.

- `confunde`: el cartero va a la primera puerta, que se abre; se abre también la segunda y las dos personas alargan la
  mano. Va, vuelve, la carta se le cae y salta un aspa coral.
- `numera`: se despliega un plano en lo alto; la placa de la segunda casa se cae y sube otra con cinco cuentas violeta;
  el cartero compara y entrega la carta en la primera. Visto menta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  confunde  1 mira la carta, cruza hasta la primera puerta y sale su vecina con la mano tendida      reposo 11-12
           13 se abre la segunda puerta, sale el otro vecino igual y el cartero corre hacia él       reposo 20-21
           22 vuelve al centro, la carta se le cae (golpe en 29) y salta el aspa coral               reposo 32-34
  numera   35 el plano, enrollado en lo alto, se despliega con las dos casas y sus cuentas           reposo 42-43
           44 la placa de la segunda casa se descuelga y cae (50); sube la de cuentas violeta        reposo 53-54
           55 el cartero cruza, se abre solo la primera puerta y entrega la carta; visto menta       reposo 63-66

La escena no está girada: la cámara la ve casi de frente, un poco desde la izquierda. La primera pose de `confunde` es
neutra: puertas cerradas, placas iguales y ninguna marca.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin
from props import Z, amber, ball, base, box, brass, coral, cyl, group, ink, key, line, lit, mint, rims, ring
from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PANTALLA

CAMERA = (7.2, 1.5, -6, 10)
ACCIONES = dict(confunde=[1, 34], numera=[35, 66])
# A media carrera hacia cada puerta, la carta en el aire, el aspa y el plano pasados, la placa violeta en lo alto y el
# cartero al entregar, con los brazos arriba.
EXTREMOS = [6, 16, 24, 28, 30, 40, 48, 52, 57, 61]
LATE_ANCHORS = {"confunde": 31, "numera": 42}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casa1": (-1.0, 0.49, 1.31),  # la puerta de la primera casa (siempre; cerrada en 1-6 y 35-55)
    "casa2": (1.0, 0.49, 1.31),  # la puerta de la segunda casa (siempre; cerrada en 1-13 y 35-66)
    "placa1": (-1.0, 0.47, 2.21),  # la placa de la primera casa, siempre ámbar
    "placa2": (1.0, 0.47, 2.21),  # la placa de la segunda casa: ámbar hasta 45, violeta desde 53
    "cartero": (-1.95, -1.55, 1.6595),  # la cara del cartero, junto al carrito (1-4 y 35-55)
    "confunde": (-0.06, -0.12, 2.25),  # el aspa coral, entre las dos placas (31-34)
    "numera": (0.55, 0.06, 3.02),  # la segunda casa en el plano, con sus cinco cuentas (42-66)
    "foco": (0.0, 0.3, 1.45),  # entre las dos puertas
}

S = 0.36  # suelo: la acera, sobre la tapa de la peana
FIN = ACCIONES["numera"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = CAMERA[2]

LIMON, LIMON_2 = "#f4dc4a", "#d8b92c"
VERDE, VERDE_2 = "#2f7d4f", "#46935f"
LILA, NUBE = "#c4b1ec", "#f4effb"
TEJADO, TEJADO_2 = "#6b6396", "#565080"
MARFIL = "#f7efdc"
ACERA, JUNTA = "#e4dcec", "#bfb3d0"
AMBAR, VIOLETA = "#ffb02e", "#7a62c9"
AZUL, AZUL_2 = "#6f8aa6", "#4d6580"
BURDEOS, BURDEOS_2 = "#7d2f3f", "#5e2230"
CREMA = "#e9d9b4"
GATO, GATO_2, CANAS = "#4d4560", "#6b6180", "#8a8794"
HOJA, HOJA_2 = "#5fa97a", "#4a8f66"

CASAS = (-1.0, 1.0)
FACHADA = 0.55
PLACA_Z = 1.68  # borde de abajo de la placa, sobre el suelo
PASO, UMBRAL = 0.1, 0.34  # alto del escalón; dónde sale el vecino
C0, P1, P2, M = (-1.95, -1.35), (-0.3, -0.85), (1.8, -0.8), (0.1, -1.25)
CAIDA = (0.08, -1.66, S + 0.02)
VEREDICTO = (-0.06, -0.12, S + 1.89)
PLANO = (0.0, 0.1, 3.44)
PLANO_ALTO = 0.74
GATO_XY = (0.9, -2.12)
TALLA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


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


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)] y llega parada a cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f <= f1:
                return b if f == f1 else a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return hitos[-1][1]
    return valor


def serie(*trozos):
    """Función de la pose a partir de listas [(pose, valor)] seguidas; entre una y otra, el valor se mantiene."""
    v = dict(p for t in trozos for p in t)
    primera = min(v)

    def valor(f):
        while f not in v and f > primera:
            f -= 1
        return v[max(f, primera)]
    return valor


def rota(p, g):
    """Un punto girado como en Blender: primero en x, después en y y después en z (grados)."""
    y, z = gira(p[1:], g[0])
    z, x = gira((z, p[0]), g[1])
    return (*gira((x, y), g[2]), z)


def desrota(p, g):
    x, y = gira(p[:2], -g[2])
    z, x = gira((p[2], x), -g[1])
    return (x, *gira((y, z), -g[0]))


class Papel:
    """Una persona: dónde está, cómo se inclina y mira, y a dónde van sus manos en cada pose.

    `giro` es (inclinado hacia delante, de lado, rumbo). Las manos van a un punto del cuerpo, medido sin escalar;
    con `agarra` = {lado: (peso, punto)}, van además a un punto de la escena según el peso (0 a 1)."""

    def __init__(self, sitio, giro, sube, cabeza, manos, anda=(), agarra=None, talla=TALLA):
        self.sitio, self.giro, self.sube, self.cabeza = pista(*sitio), pista(*giro), pista(*sube), pista(*cabeza)
        self.manos = {lado: pista(*hitos) for lado, hitos in manos.items()}
        self.anda, self.agarra, self.talla = anda, agarra or {}, talla

    def marcha(self, f):
        """(apertura de piernas en grados, bote)."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 28 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def pie(self, f):
        return (*self.sitio(f), S + self.sube(f) + self.marcha(f)[1])

    def a_la_escena(self, p, f):
        return suma(self.pie(f), rota(tuple(c * self.talla for c in p), self.giro(f)))

    def al_cuerpo(self, p, f):
        d = desrota(tuple(a - b for a, b in zip(p, self.pie(f))), self.giro(f))
        return tuple(c / self.talla for c in d)

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        m = self.manos[lado](f)
        m = (m[0], m[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), m[2])
        if lado in self.agarra:
            peso, punto = self.agarra[lado]
            if peso(f):
                m = mezcla(m, self.al_cuerpo(punto(f), f), peso(f))
        d = tuple(q - h for q, h in zip(m, (lado * HOMBRO[0], *HOMBRO[1:])))
        n = hypot(*d)
        return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, max(0.7, n / BRAZO))


CAE = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ALTO = {s: (s * 0.46, -0.16, 1.3) for s in (-1, 1)}
DUDA = {s: (s * 0.56, -0.26, 0.92) for s in (-1, 1)}
CABEZA = {s: (s * 0.27, -0.16, 1.2) for s in (-1, 1)}
COGE = {s: (s * 0.07, -0.42, 0.42) for s in (-1, 1)}  # por el borde de abajo de la carta

# La carta: su borde de abajo, medido en el cuerpo del cartero.
EN_MANO = pista((1, (0.0, -0.42, 0.42)), (3, (0.0, -0.44, 0.56)), (5, (0.0, -0.42, 0.46)), (8, (0.0, -0.42, 0.46)),
                (11, (0.0, -0.56, 0.6)), (12, (0.0, -0.56, 0.6)), (14, (0.0, -0.42, 0.46)), (17, (0.0, -0.42, 0.46)),
                (20, (0.0, -0.56, 0.6)), (21, (0.0, -0.56, 0.6)), (23, (0.0, -0.42, 0.46)), (34, (0.0, -0.42, 0.46)),
                (35, (0.0, -0.42, 0.42)), (44, (0.0, -0.42, 0.42)), (47, (0.0, -0.48, 0.74)), (50, (0.0, -0.44, 0.44)),
                (55, (0.0, -0.42, 0.42)), (57, (0.0, -0.42, 0.5)), (59, (0.0, -0.56, 0.62)))
SUELTA, ENTREGA, TOMA = 26, 59, 61


def coge_carta(lado):
    def punto(f):
        g = SUELTA if SUELTA < f < 35 else min(f, ENTREGA)
        x, y, z = EN_MANO(g)
        return CARTERO.a_la_escena((x + lado * 0.07, y, z + 0.02), g)
    return punto


SUJETA = pista((1, 1.0), (SUELTA, 1.0), (SUELTA + 2, 0.0), (34, 0.0), (35, 1.0), (ENTREGA, 1.0), (TOMA, 0.0))
CARTERO = Papel(
    sitio=((1, C0), (3, suma(C0, (-0.08, 0.0))), (9, P1), (13, P1), (16, (0.75, -1.1)), (19, P2), (22, P2), (26, M),
           (34, M), (35, C0), (54, C0), (55, suma(C0, (-0.05, 0.0))), (59, P1), (60, P1), (62, (0.0, -0.95)),
           (66, (0.0, -0.95))),
    giro=((1, (0, 0, 8)), (3, (-5, 0, 30)), (5, (9, 0, 80)), (7, (9, 0, 80)), (10, (8, 0, -96)),
          (12, (8, 0, -96)), (14, (10, 0, 76)), (17, (10, 0, 80)), (20, (8, 0, -92)), (22, (8, 0, -92)),
          (25, (9, 0, -76)), (27, (0, 0, 0)), (29, (12, 0, 0)), (32, (-6, 0, 0)), (34, (-6, 0, 0)), (35, (0, 0, 14)),
          (38, (-10, 0, 30)), (43, (-10, 0, 30)), (46, (4, 0, 50)), (50, (4, 0, 50)), (52, (-6, 0, 40)),
          (54, (-6, 0, 40)), (56, (10, 0, 80)), (57, (10, 0, 80)), (59, (10, 0, -92)), (62, (-4, 0, -34)),
          (66, (-4, 0, -34))),
    sube=((1, 0.0), (29, 0.0), (30, 0.12), (32, 0.0), (36, 0.0), (38, 0.08), (40, 0.0), (49, 0.0),
          (51, 0.12), (53, 0.0), (60, 0.0), (61, 0.14), (63, 0.0)),
    cabeza=((1, (12, 0, -8)), (3, (16, 0, -8)), (6, (0, 0, 0)), (22, (0, 0, 0)), (26, (6, 0, -34)), (27, (0, 0, 34)),
            (29, (20, 0, 0)), (31, (4, 12, 0)), (34, (4, 12, 0)), (35, (12, 0, -8)), (38, (-22, 0, 20)),
            (43, (-22, 0, 20)), (47, (6, 0, 10)), (50, (-8, 0, 34)), (54, (-8, 0, 34)), (57, (0, 0, 0)),
            (62, (-10, -8, 0)), (66, (-10, -8, 0))),
    manos={s: ((1, COGE[s]), (SUELTA, COGE[s]), (29, DUDA[s]), (31, CABEZA[s]), (34, CABEZA[s]), (35, COGE[s]),
               (ENTREGA, COGE[s]), (62, ALTO[s]), (66, ALTO[s])) for s in (-1, 1)},
    anda=((3, 9), (13, 19), (22, 26), (55, 59)),
    agarra={s: (SUJETA, coge_carta(s)) for s in (-1, 1)},
)


def vecino(casa, sale, tiende, recibe=False):
    """Un vecino: sale del zaguán en la pose `sale`, tiende la mano a un lado en cada tramo de `tiende` y duda en 28."""
    x, duda = CASAS[casa], 28
    dentro, fuera = (x, FACHADA + 0.55), (x, UMBRAL)
    sitio = [(1, dentro), (sale, dentro), (sale + 3, fuera), (34, fuera), (35, dentro)]
    giro, cabeza = [(1, Z)], [(1, Z)]
    sube = [(1, PASO), (duda, PASO), (duda + 1, PASO + 0.08), (duda + 2, PASO)]
    manos = {s: [(1, CAE[s])] for s in (-1, 1)}
    for a, b, s in tiende:
        giro += [(a, giro[-1][1]), (a + 3, (10, 0, s * 26)), (b, (10, 0, s * 26))]
        cabeza += [(a, cabeza[-1][1]), (a + 3, (-6, 0, s * 16)), (b, (-6, 0, s * 16))]
        for lado in (-1, 1):
            va = (s * 0.42, -0.5, 0.94) if lado == s else (lado * 0.36, -0.1, 0.56)
            manos[lado] += [(a, manos[lado][-1][1]), (a + 3, va), (b, va)]
    giro += [(duda + 3, (-5, 0, 0)), (34, (-5, 0, 0)), (35, Z)]
    cabeza += [(duda + 3, (6, -12, 0)), (34, (6, -12, 0)), (35, Z)]
    for lado in (-1, 1):
        manos[lado] += [(duda + 3, DUDA[lado]), (34, DUDA[lado]), (35, CAE[lado])]
    agarra = {}
    if recibe:
        sitio += [(56, dentro), (59, fuera)]
        giro += [(56, Z), (59, (8, 0, 24)), (60, (8, 0, 24)), (63, (0, 0, 6))]
        cabeza += [(56, Z), (59, (0, 0, 14)), (63, (-8, 8, -6))]
        sube += [(60, PASO), (61, PASO + 0.09), (62, PASO)]
        for lado in (-1, 1):
            manos[lado] += [(56, CAE[lado]), (59, (0.2 + lado * 0.1, -0.5, 0.8)), (63, (lado * 0.07, -0.42, 0.44))]
        agarra = {s: (pista((1, 0.0), (TOMA - 1, 0.0), (TOMA, 1.0)), lambda f, s=s: recibida(s * 0.07, f))
                  for s in (-1, 1)}
    return Papel(sitio, giro, sube, cabeza, manos, agarra=agarra, talla=1.04)


RECIBE = pista((1, (0.0, -0.44, 0.5)), (TOMA, (0.0, -0.44, 0.5)), (63, (0.0, -0.42, 0.44)))


def recibida(dx, f):
    """Un punto del borde de abajo de la carta cuando ya la tiene la vecina."""
    return VECINA.a_la_escena(suma(RECIBE(f), (dx, 0, 0.02 if dx else 0)), f)


VECINA = vecino(0, 8, ((9, 13, 1), (22, 28, 1)), recibe=True)
VECINO = vecino(1, 14, ((15, 22, 1), (23, 28, -1)))

CARTA = serie([(f, CARTERO.a_la_escena(EN_MANO(f), f)) for f in range(1, SUELTA)],
              valores_cae(SUELTA, 31, CARTERO.a_la_escena(EN_MANO(SUELTA), SUELTA), CAIDA)[0],
              [(f, CARTERO.a_la_escena(EN_MANO(f), f)) for f in range(35, ENTREGA)],
              valores_lanza(ENTREGA, TOMA, CARTERO.a_la_escena(EN_MANO(ENTREGA), ENTREGA), recibida(0, TOMA), 0.08),
              [(f, recibida(0, f)) for f in range(TOMA + 1, FIN + 1)])


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        casa1=(CASAS[0], FACHADA - 0.06, S + 0.95),
        casa2=(CASAS[1], FACHADA - 0.06, S + 0.95),
        placa1=(CASAS[0], FACHADA - 0.08, S + PLACA_Z + 0.17),
        placa2=(CASAS[1], FACHADA - 0.08, S + PLACA_Z + 0.17),
        cartero=(C0[0], C0[1] - 0.2, S + 1.13 * TALLA),
        confunde=VEREDICTO,
        numera=suma(PLANO, (0.55, -0.04, -0.42)),
        foco=(0.0, 0.3, 1.45),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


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


def graba_giro(ob, valor):
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_calle(parent):
    """Acera, telón de cielo en arco y tres nubes."""
    cyl(parent, (0, 0, S - 0.006), 2.64, 0.012, ACERA, 0.004, n=112)
    for i in range(-3, 4):
        largo = 2 * (2.6 ** 2 - (i * 0.7) ** 2) ** 0.5
        box(parent, (0, i * 0.7, S + 0.001), (largo, 0.018, 0.004), JUNTA, 0.001)
        box(parent, (i * 0.7, 0, S + 0.001), (0.018, largo, 0.004), JUNTA, 0.001)
    for i in range(9):
        a = deg(28 + i * 15.5)
        box(parent, (2.76 * cos(a), 2.76 * sin(a), S + 1.54), (0.78, 0.05, 3.08), LILA, 0.012, (0, 0, a - pi / 2))
    for x, z, k in ((-2.02, 2.72, 1.0), (0.02, 3.02, 0.8), (2.06, 2.4, 0.9)):
        n = group("Nube", parent, (x, (2.62 ** 2 - x * x) ** 0.5 - 0.06, z), (0, 0, -x * 0.42), k)
        for dx, dz, r in ((-0.24, 0, 0.17), (0, 0.07, 0.24), (0.25, 0, 0.18)):
            ball(n, (dx, 0, dz), (r * 1.15, 0.07, r * 0.8), NUBE, n=24)


def hacer_casa(parent, x):
    """Un portal con su zaguán, ventanas estrechas, jardineras y tejado. Devuelve la hoja de la puerta."""
    g = group("Casa", parent, (x, FACHADA, S))
    for s in (-1, 1):
        box(g, (s * 0.64, 0.6, 1.07), (0.42, 1.2, 2.14), LIMON, 0.02)
        box(g, (s * 0.655, -0.012, 1.12), (0.3, 0.04, 0.66), MARFIL, 0.012)
        box(g, (s * 0.655, -0.03, 1.12), (0.21, 0.03, 0.56), PANTALLA, 0.006)
        box(g, (s * 0.655, -0.045, 1.12), (0.21, 0.016, 0.03), MARFIL, 0.004)
        box(g, (s * 0.655, -0.08, 0.74), (0.32, 0.15, 0.13), TEJADO, 0.02)
        for i in range(3):
            ball(g, (s * 0.655 - 0.1 + i * 0.1, -0.1, 0.84), 0.062, NUBE if i % 2 else HOJA, n=14)
        box(g, (s * 0.64, -0.015, 0.14), (0.43, 0.05, 0.28), LIMON_2, 0.012)
        box(g, (s * 0.465, -0.03, 0.86), (0.08, 0.09, 1.54), MARFIL, 0.014)
    box(g, (0, 0.6, 1.88), (0.88, 1.2, 0.52), LIMON, 0.01)
    box(g, (0, -0.03, 1.64), (1.01, 0.1, 0.08), MARFIL, 0.014)
    box(g, (0, 1.12, 0.86), (0.9, 0.06, 1.54), lit("#e9a860", 0.35), 0.004)
    box(g, (0, 0.5, 0.05), (0.86, 1.2, 0.1), TEJADO_2, 0.01)
    box(g, (0, -0.2, 0.05), (1.06, 0.36, 0.1), MARFIL, 0.018)
    # Tejado a dos aguas con la cumbrera de lado a lado.
    box(g, (0, 0.6, 2.17), (1.82, 1.32, 0.08), MARFIL, 0.02)
    hastial = group("Hastial", g, (0, 0.6, 2.18), Z, (1, 1, 0.92))
    box(hastial, Z, (1.66, 0.86, 0.86), LIMON, 0.02, (pi / 4, 0, 0))
    for s in (-1, 1):
        box(g, (0, 0.6 + s * 0.36, 2.52), (1.86, 1.0, 0.07), TEJADO, 0.02, (-s * deg(42), 0, 0))
    for i in range(5):
        box(g, (-0.72 + i * 0.36, 0.205, 2.54), (0.05, 0.96, 0.05), TEJADO_2, 0.012, (deg(42), 0, 0))
    box(g, (0, 0.6, 2.87), (1.88, 0.14, 0.08), TEJADO_2, 0.03)
    box(g, (0.52, 0.78, 2.84), (0.24, 0.24, 0.42), LIMON_2, 0.016)
    box(g, (0.52, 0.78, 3.05), (0.3, 0.3, 0.05), MARFIL, 0.014)
    h = group("Puerta", g, (-0.42, -0.03, PASO))
    box(h, (0.42, 0, 0.75), (0.83, 0.05, 1.49), VERDE, 0.014)
    for z, alto in ((1.05, 0.62), (0.38, 0.5)):
        for d in (-0.19, 0.19):
            box(h, (0.42 + d, 0, z), (0.28, 0.07, alto), VERDE_2, 0.008)
    for y in (-0.05, 0.05):
        ball(h, (0.75, y, 0.72), 0.04, brass(), n=16)
    box(h, (0.42, -0.04, 0.72), (0.26, 0.02, 0.05), brass(), 0.008)
    return h


def hacer_placa(par, n, color, ancho):
    """Placa marfil con canto de latón y `n` cuentas. Origen en el centro de su borde de abajo."""
    paso = 0.25 if n == 3 else 0.2
    box(par, (0, 0.0, 0.17), (ancho + 0.07, 0.04, 0.36), brass(), 0.02)
    box(par, (0, -0.018, 0.17), (ancho, 0.045, 0.29), MARFIL, 0.018)
    for i in range(n):
        ball(par, ((i - (n - 1) / 2) * paso, -0.045, 0.17), (0.09, 0.05, 0.09), lit(color, 0.7), n=24)


def hacer_carta(par):
    """Carta grande de cara a -y, con sello y las tres cuentas ámbar. Origen en el centro de su borde de abajo."""
    box(par, (0, 0, 0.3), (0.92, 0.035, 0.6), AZUL_2, 0.012)
    box(par, (0, -0.012, 0.3), (0.84, 0.03, 0.52), MARFIL, 0.01)
    for i in range(3):
        ball(par, ((i - 1) * 0.24, -0.035, 0.24), (0.09, 0.045, 0.09), lit(AMBAR, 0.7), n=24)
    box(par, (0.32, -0.03, 0.45), (0.13, 0.014, 0.15), BURDEOS, 0.006)
    box(par, (-0.2, -0.03, 0.46), (0.34, 0.012, 0.035), AZUL, 0.004)


def persona(parent, nombre, papel, torso, pantalon, pelo, piel, extra):
    """Persona articulada que sigue su papel."""
    raiz = group(nombre, parent)
    c = group("Cuerpo", raiz, Z, Z, papel.talla)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pantalon, 0.04, top=0.095, n=28)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * papel.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, torso)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, torso, 0.02, top=0.072, n=24)
        ball(b, (0, 0, -BRAZO), 0.072, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel, n=24)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    extra(c, n)
    graba(raiz, "location", papel.pie)
    graba_giro(c, papel.giro)
    graba_giro(n, papel.cabeza)


def aire_cartero(c, n):
    """Gorra con visera, correa y cartera."""
    cyl(n, (0, 0.02, 0.33), 0.225, 0.17, AZUL_2, 0.04, n=36, top=0.25)
    cyl(n, (0, 0.0, 0.255), 0.225, 0.04, BURDEOS, 0.008, n=36)
    box(n, (0, -0.24, 0.255), (0.28, 0.2, 0.03), AZUL_2, 0.013, (deg(8), 0, 0))
    ball(n, (0, -0.225, 0.34), (0.045, 0.02, 0.045), brass(), n=16)
    box(c, (0.02, -0.205, 0.7), (0.06, 0.03, 0.5), BURDEOS_2, 0.01, (deg(5), deg(34), 0))
    box(c, (0.27, 0.06, 0.46), (0.14, 0.32, 0.26), BURDEOS, 0.04)
    box(c, (0.345, 0.06, 0.5), (0.02, 0.33, 0.14), BURDEOS_2, 0.008)


def aire_vecina(c, n):
    """Moño alto, flequillo y delantal."""
    ball(n, (0, 0.06, 0.42), 0.11, CANAS, n=20)
    ball(n, (0, -0.045, 0.29), (0.19, 0.15, 0.09), CANAS)
    box(c, (0, -0.2, 0.62), (0.26, 0.04, 0.32), MARFIL, 0.014, (deg(5), 0, 0))


def aire_vecino(c, n):
    """Flequillo, bigote y tirantes."""
    ball(n, (0, -0.045, 0.29), (0.19, 0.15, 0.09), "#332435")
    box(n, (0, -0.195, 0.09), (0.15, 0.03, 0.035), "#332435", 0.012)
    for s in (-1, 1):
        box(c, (s * 0.09, -0.195, 0.72), (0.04, 0.03, 0.4), BURDEOS_2, 0.008, (deg(6), 0, 0))


def hacer_carrito(parent):
    """Carrito de reparto con cartas asomadas. Devuelve la caja, que se balancea."""
    g = group("Carrito", parent, (-2.5, -0.5, S), (0, 0, deg(-12)))
    c = group("Caja", g, (0, 0, 0.14))
    box(c, (0, 0, 0.34), (0.52, 0.42, 0.56), BURDEOS, 0.05)
    box(c, (0, -0.215, 0.36), (0.4, 0.02, 0.32), BURDEOS_2, 0.012)
    box(c, (0, -0.23, 0.42), (0.1, 0.02, 0.06), brass(), 0.008)
    box(c, (0, 0, 0.62), (0.56, 0.46, 0.05), AZUL_2, 0.016)
    for x, y, a, color in ((-0.14, 0.0, -8, MARFIL), (0.02, 0.08, 5, NUBE), (0.13, -0.06, 11, CREMA)):
        box(c, (x, y, 0.72), (0.26, 0.03, 0.26), color, 0.008, (0, deg(a), 0))
    line(c, [(-0.22, 0.2, 0.3), (-0.24, 0.27, 0.9), (0.24, 0.27, 0.9), (0.22, 0.2, 0.3)], 0.022, brass(rims))
    for x in (-0.2, 0.2):
        cyl(g, (x, 0, 0.12), 0.12, 0.48, ink, 0.02, FRONT, n=32)
        cyl(g, (x, -0.245, 0.12), 0.055, 0.02, brass(rims), 0.006, FRONT, n=20)
    return c


def hacer_arbol(parent):
    """Árbol de la acera, en su alcorque. Devuelve la copa."""
    g = group("Árbol", parent, (2.36, 0.12, S))
    cyl(g, (0, 0, 0.02), 0.28, 0.04, TEJADO_2, 0.01, n=36)
    cyl(g, (0, 0, 0.55), 0.07, 1.1, "#8a6248", 0.02, top=0.05, n=20)
    copa = group("Copa", g, (0, 0, 1.0))
    for x, y, z, r, color in ((0, 0, 0.42, 0.34, HOJA), (-0.14, -0.08, 0.16, 0.25, HOJA_2),
                              (0.13, -0.05, 0.2, 0.25, HOJA), (0.02, 0.02, 0.72, 0.22, HOJA_2)):
        ball(copa, (x, y, z), r, color, n=28)
    return copa


def hacer_buzon(parent):
    g = group("Buzón", parent, (-2.3, 0.42, S))
    cyl(g, (0, 0, 0.05), 0.24, 0.1, ink, 0.02, n=36)
    cyl(g, (0, 0, 0.5), 0.2, 0.84, BURDEOS, 0.03, n=40)
    ball(g, (0, 0, 0.92), (0.22, 0.22, 0.14), BURDEOS, n=32)
    cyl(g, (0, 0, 0.9), 0.225, 0.05, BURDEOS_2, 0.014, n=40)
    box(g, (0, -0.19, 0.74), (0.24, 0.05, 0.05), ink, 0.01)
    box(g, (0, -0.19, 0.5), (0.2, 0.05, 0.16), MARFIL, 0.012)


def hacer_gato(parent):
    """Gato sentado de cara a la cámara. Devuelve el grupo, la cabeza y el rabo."""
    g = group("Gato", parent, (*GATO_XY, S), Z, 1.15)
    ball(g, (0, 0.03, 0.17), (0.15, 0.17, 0.19), GATO, n=24)
    ball(g, (0, -0.09, 0.19), (0.08, 0.07, 0.12), NUBE, n=18)
    for s in (-1, 1):
        ball(g, (s * 0.07, -0.14, 0.035), (0.045, 0.07, 0.035), NUBE, n=14)
    c = group("Cabeza", g, (0, -0.03, 0.34))
    ball(c, (0, 0, 0.09), (0.15, 0.13, 0.13), GATO, n=24)
    for s in (-1, 1):
        cyl(c, (s * 0.09, 0, 0.215), 0.055, 0.12, GATO, 0.004, (0, deg(s * 12), 0), n=4, top=0.006)
        ball(c, (s * 0.055, -0.118, 0.11), (0.024, 0.014, 0.03), CELESTE, n=12)
    ball(c, (0, -0.125, 0.06), (0.05, 0.03, 0.035), NUBE, n=14)
    r = group("Rabo", g, (-0.1, 0.14, 0.05))
    line(r, [Z, (-0.16, 0.02, 0.02), (-0.26, 0.0, 0.16), (-0.24, -0.02, 0.36)], 0.035, GATO_2, soft=True)
    return g, c, r


def hacer_plano(parent):
    """Barra de latón entre los dos tejados y plano colgado. Devuelve el conjunto, la hoja y el rollo."""
    ve = group("Plano", parent)
    g = group("Barra", ve, PLANO)
    cyl(g, Z, 0.035, 2.5, brass(), 0.01, (0, pi / 2, 0), n=20)
    for s in (-1, 1):
        ball(g, (s * 1.27, 0, 0), 0.06, brass(), n=18)
        line(g, [(s * 1.1, 0, 0), (s * 1.1, 0.88, 0), (s * 1.1, 0.88, -0.34)], 0.022, brass(rims))
    h = group("Hoja", g)
    box(h, (0, 0, -PLANO_ALTO / 2), (2.16, 0.02, PLANO_ALTO), CELESTE, 0.006)
    box(h, (0, -0.008, -PLANO_ALTO / 2), (2.06, 0.02, PLANO_ALTO - 0.08), MARFIL, 0.006)
    for x, n, color in ((-0.55, 3, AMBAR), (0.55, 5, VIOLETA)):
        box(h, (x, -0.022, -0.42), (0.86, 0.016, 0.26), LIMON, 0.006)
        for s in (-1, 1):
            box(h, (x + s * 0.235, -0.022, -0.21), (0.52, 0.016, 0.06), TEJADO, 0.006, (0, deg(s * 18), 0))
        for i in range(n):
            dx = (i - (n - 1) / 2) * (0.23 if n == 3 else 0.165)
            ball(h, (x + dx, -0.036, -0.42), (0.075, 0.03, 0.075), lit(color, 0.6), n=20)
    box(h, (0, -0.02, -0.63), (1.96, 0.014, 0.05), AZUL, 0.005)
    r = group("Rollo", g)
    cyl(r, Z, 0.085, 2.18, MARFIL, 0.012, (0, pi / 2, 0), n=32)
    for s in (-1, 1):
        cyl(r, (s * 1.11, 0, 0), 0.055, 0.08, brass(), 0.01, (0, pi / 2, 0), n=24)
    return ve, h, r


def veredicto(parent, nombre, color, giro):
    """Disco grande de cara a la cámara, con aspa o visto en marfil."""
    g = group(nombre, parent, VEREDICTO)
    d = group("Disco", g, Z, (0, 0, deg(giro)))
    cyl(d, Z, 0.4, 0.08, lit(color, 0.9), 0.025, FRONT, n=64)
    ring(d, (0, -0.045, 0), 0.345, 0.018, MARFIL, rot=FRONT)
    if color == coral:
        for a in (45, -45):
            box(d, (0, -0.06, 0), (0.5, 0.05, 0.12), MARFIL, 0.02, (0, deg(a), 0))
    else:
        line(d, [(-0.2, -0.06, 0.0), (-0.06, -0.06, -0.15), (0.21, -0.06, 0.15)], 0.055, MARFIL)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def anima_casas(parent):
    abierta = (0, 0, -112.0)
    primera = serie([(1, Z)], valores_gesto(6, 10, Z, abierta, 0, 0.1), [(35, Z)],
                    valores_gesto(55, 58, Z, abierta, 0, 0.1))
    segunda = serie([(1, Z)], valores_gesto(13, 17, Z, abierta, 0, 0.1), [(35, Z)])
    for x, abre in zip(CASAS, (primera, segunda)):
        graba_giro(hacer_casa(parent, x), abre)


def anima_placas(parent):
    fija = group("Placa primera", parent, (CASAS[0], FACHADA - 0.05, S + PLACA_Z))
    hacer_placa(fija, 3, AMBAR, 0.82)
    # La repetida se suelta de un lado, cae a la derecha de la puerta y se queda de pie contra la pared.
    x = CASAS[1]
    puesta, suelta = (x, FACHADA - 0.05, S + PLACA_Z), (x + 0.3, FACHADA - 0.2, S + PLACA_Z - 0.02)
    suelo = (x + 0.62, FACHADA - 0.62, S + 0.02)
    v = group("Placa repetida", parent, puesta)
    hacer_placa(v, 3, AMBAR, 0.82)
    sitios, formas = valores_cae(47, 52, suelta, suelo)
    graba(v, "location", serie([(1, puesta), (45, puesta), (46, mezcla(puesta, suelta, 0.5))], sitios))
    graba(v, "scale", serie([(1, (1, 1, 1))], formas))
    graba_giro(v, serie([(1, Z), (44, Z), (45, (0, 16.0, 0)), (46, (0, 27.0, 0)), (47, (0, 20.0, 0)),
                         (48, (0, -12.0, 0)), (49, (-8.0, -9.0, 0)), (50, (-14.0, 5.0, 0)), (51, (-14.0, -2.0, 0)),
                         (52, (-14.0, 0, 0))]))
    n = group("Placa nueva", parent)
    hacer_placa(n, 5, VIOLETA, 1.04)
    abajo = (x - 0.3, FACHADA - 0.6, S + 0.16)
    crece = serie([(1, (HIDE,) * 3), (47, (0.6,) * 3), (48, (0.85,) * 3), (49, (1, 1, 1))])
    graba(n, "location", serie([(1, abajo)], valores_gesto(47, 53, abajo, puesta, 0, 0.12)))
    graba(n, "scale", crece)
    graba_giro(n, serie([(1, Z)], valores_gesto(47, 53, (0, -24.0, 0), Z, 0, 0.2)))


def anima_carta(parent, giro):
    g = group("Carta", parent)
    hacer_carta(g)
    graba(g, "location", CARTA)
    graba_giro(g, serie([(1, (0, 0, giro)), (26, (0, 0, giro)), (27, (12.0, 14.0, giro)), (28, (-10.0, -18.0, giro)),
                         (29, (-30.0, 7.0, giro)), (30, (-24.0, -3.0, giro)), (31, (-26.0, 0, giro)),
                         (35, (0, 0, giro)), (60, (0, -10.0, giro)), (61, (0, 0, giro))]))


def anima_plano(parent):
    ve, h, r = hacer_plano(parent)
    visible(ve, (35, 66))
    baja = serie([(1, 0.1)], valores_gesto(36, 42, 0.1, 1.0, 0, 0.05))

    def grosor(f):
        return 1.5 - 0.5 * min(1, baja(f))
    graba(h, "scale", lambda f: (1, 1, baja(f)))
    graba(r, "location", lambda f: (0, -0.03, -PLANO_ALTO * baja(f)))
    graba(r, "scale", lambda f: (1, grosor(f), grosor(f)))


def salta(parent, nombre, color, giro, a, b):
    """El veredicto aparece en `a`, se pasa de tamaño y se asienta; se ve hasta `b`."""
    g = veredicto(parent, nombre, color, giro)
    talla = serie([(1, 0.5), (a, 0.5), (a + 1, 1.16), (a + 2, 0.94), (a + 3, 1.0)])
    graba(g, "scale", lambda f: (talla(f),) * 3 if a <= f <= b else (HIDE,) * 3)
    graba_giro(g, serie([(1, Z), (a, (0, -50.0, 0)), (a + 1, (0, 14.0, 0)), (a + 2, (0, -5.0, 0)), (a + 3, Z)]))


def anima_acera(parent):
    """Lo que reacciona: el carrito, la copa del árbol y el gato, que lo mira todo."""
    hacer_buzon(parent)
    graba_giro(hacer_carrito(parent), serie([(1, Z)], valores_sacude(3, 9, (0, 9.0, 0)), [(35, Z)],
                                            valores_sacude(54, 60, (0, 9.0, 0))))
    graba_giro(hacer_arbol(parent), serie([(1, Z)], valores_sacude(18, 24, (0, 6.0, 0)), [(35, Z)],
                                          valores_sacude(50, 54, (0, 7.0, 0))))
    g, cabeza, rabo = hacer_gato(parent)
    salto = pista((1, 0.0), (28, 0.0), (30, 0.26), (32, 0.0), (49, 0.0), (51, 0.24), (53, 0.0))
    graba(g, "location", lambda f: (*GATO_XY, S + salto(f)))
    graba_giro(cabeza, pista((1, (0, 0, -40)), (4, (0, 0, -40)), (9, (0, 0, -24)), (13, (0, 0, -24)), (19, (0, 0, 40)),
                             (22, (0, 0, 40)), (27, (0, 0, -34)), (34, (0, 0, -34)), (35, (0, 0, -30)),
                             (39, (-24, 0, 0)), (44, (-24, 0, 0)), (49, (-8, 0, 34)), (55, (-8, 0, 34)),
                             (60, (-8, 0, -34))))
    graba_giro(rabo, pista((1, Z), (6, (0, 0, -40)), (11, Z), (13, Z), (17, (0, 0, -40)), (20, Z), (28, Z),
                           (30, (0, 40, 0)), (32, Z), (35, Z), (38, (0, 0, -40)), (42, Z), (49, Z), (51, (0, 40, 0)),
                           (53, Z), (55, Z), (59, (0, 0, -40)), (62, Z)))


def build(parent, cfg):
    base(parent, 3.1, accent=amber)
    giro = cfg.get("angle", GIRO)
    hacer_calle(parent)
    anima_casas(parent)
    anima_placas(parent)
    anima_plano(parent)
    anima_acera(parent)
    persona(parent, "Vecina", VECINA, BURDEOS, CARA, CANAS, "#e0a67c", aire_vecina)
    persona(parent, "Vecino", VECINO, CREMA, AZUL_2, "#332435", "#be7556", aire_vecino)
    persona(parent, "Cartero", CARTERO, AZUL, AZUL_2, "#6b4a35", "#d9986e", aire_cartero)
    anima_carta(parent, giro)
    salta(parent, "Aspa", coral, giro, 29, 34)
    salta(parent, "Visto", mint, giro, 60, 66)
    return dict(ACCIONES)
