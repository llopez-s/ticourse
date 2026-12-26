"""El traslado: un servidor se muda en furgoneta del centro de datos viejo al nuevo, con o sin su dirección de siempre.

Una furgoneta de mudanzas ámbar, enorme, entre el centro viejo (ladrillo teja, a la izquierda) y el nuevo (blanco, con
placas solares, a la derecha). Los dos tienen la planta baja abierta en corte: suelo turquesa (la red de siempre) en el
viejo y violeta (otra red) en el nuevo. El servidor es una torre de cuatro bandejas con una placa de cinco cuentas.
Un mozo empuja, la técnica del ayuntamiento dirige. Fuera, farola, cajas de cartón y una carretilla.

- `carga`: el servidor sale del centro viejo en la carretilla, sube a la furgoneta, que se hunde, cierra y avanza.
- `cambia`: el servidor entra de golpe en el centro nuevo; la placa ámbar se cae y llega otra violeta.
- `conserva`: la moqueta turquesa llega hasta el centro nuevo; el servidor rueda por ella y no pierde su placa.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  carga     1 la rampa cae al suelo (5) y el mozo saca el servidor hasta el pie                reposo 10-12
           13 toma impulso y sube; la furgoneta se hunde al recibirlo (18)                     reposo 21-22
           23 se levanta la rampa, baja el portón (27) y la furgoneta avanza un palmo          reposo 31-32
  cambia   33 el mozo empuja el servidor, que entra de golpe (40) en el hueco nuevo            reposo 43
           44 la placa ámbar se descuelga de una esquina, cae (52) y queda en el suelo         reposo 53-54
           55 cae la placa violeta en su sitio (60); los dos se sobresaltan                    reposo 63-64
  conserva 65 la moqueta se desenrolla de un centro a otro; el servidor la salta (68-73)       reposo 75-76
           77 el servidor rueda y encaja (83); su placa ámbar da un bote y vuelve a su sitio   reposo 87
           88 cae el visto menta (92) y los dos levantan los brazos                            reposo 94-96
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.35, -18, 14)
ACCIONES = dict(carga=[1, 32], cambia=[33, 64], conserva=[65, 96])
# La rampa en alto, el portón abierto con la furgoneta hundida, la rampa subiendo, el servidor lanzado, la placa violeta
# en lo alto, el servidor en el aire, la placa ámbar en su bote y los brazos arriba.
EXTREMOS = [2, 18, 25, 30, 38, 55, 70, 85, 91]
# El servidor y su placa están en el centro nuevo desde 40; la placa violeta, desde 60; el visto, desde 92.
LATE_ANCHORS = {"servidor": 43, "placa": 43, "carga": 21, "cambia": 60, "conserva": 92}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "servidor": (2.32, -0.05, 1.605),  # lo alto de la torre, en el centro nuevo (43-64 y 87-96)
    "placa": (2.48, -0.36, 1.215),  # mitad derecha de la placa: ámbar (43 y 87-96), violeta (60-64)
    "viejo": (-2.3, -0.3, 2.4),  # planta de arriba del centro viejo (siempre)
    "nuevo": (2.7, -0.3, 2.26),  # planta de arriba del centro nuevo (siempre)
    "furgoneta": (0.95, -0.5, 1.575),  # ventanilla de la cabina en `carga` (1-27); 0.26 más a la derecha en 31-32
    "carga": (-0.1, -0.36, 1.215),  # la placa, vista por la ventana de la caja (21-27)
    "cambia": (2.02, -0.39, 1.34),  # esquina izquierda de la placa violeta (60-64)
    "conserva": (1.98, -0.75, 2.76),  # el visto menta (92-96)
    "foco": (0.3, -0.2, 1.3),  # el centro de la furgoneta y del recorrido
}

S = 0.375  # suelo: la acera, sobre la tapa de la peana
FIN = ACCIONES["conserva"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

TEJA, TEJA_2, TEJA_3 = "#b5533c", "#c96f57", "#8a3d2c"
CREMA, MARFIL, ACERA = "#efe3cb", "#f7efdc", "#d9dcd6"
AMBAR, AMBAR_2, AMBAR_3 = "#f0a43a", "#d9882a", "#ffc870"
TURQUESA, TURQUESA_2 = "#2fa7a0", "#23857f"
VIOLETA, VIOLETA_2 = "#7a62c9", "#5f49a8"
CIAN = "#27bfd2"
MADERA, MADERA_2 = "#a8703f", "#7d4f2b"
CARTON, CARTON_2 = "#c99a62", "#a87a47"
SOLAR = "#1f3a6b"
GOMA = "#2a2f3a"
OCRE, BURDEOS = "#d9a648", "#7d2f3f"

VX, NX = -2.3, 2.32  # centro del hueco viejo y del nuevo
ALTO = 1.52  # altura de la planta baja
# Furgoneta: el origen, en el suelo, bajo el borde trasero de la caja.
CAJA, CABINA, PISO, TECHO = 1.45, 0.7, 0.34, 1.72
TRASERA, AVANCE, DENTRO = -0.8, 0.26, 0.7
APARCADA = (-0.45, 1.3)
RAMPA = 0.7
CAE_RAMPA = -asin(PISO / RAMPA) * 180 / pi
PIE = TRASERA - RAMPA * cos(asin(PISO / RAMPA))
CUBIERTA = (0.0, 0.15, ALTO + 0.98)
CARRO = 0.13  # alto de la carretilla
FUERA = 0.75  # el servidor, ante el centro nuevo
PLACA = (0.0, -0.31, 0.84)  # la placa, medida desde la base del servidor
TECNICA, LEJOS = (2.4, -1.42), (-1.0, -1.55)  # su sitio en `carga` y en las otras dos
E = 0.9
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*filas):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= filas[0][0]:
            return filas[0][1]
        for (f0, a), (f1, b) in zip(filas, filas[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return filas[-1][1]
    return valor


def salto(f, a, b, alto):
    """Altura de un bote entre dos poses."""
    t = (f - a) / (b - a)
    return 4 * alto * t * (1 - t) if a < f < b else 0.0


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def vuelca(p, grados):
    """Un punto (x, y, z) girado alrededor del eje y."""
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c + p[2] * s, p[1], p[2] * c - p[0] * s


FURGO_X = pista((1, TRASERA), (26, TRASERA), (27, TRASERA - 0.06), (30, TRASERA + AVANCE + 0.05),
                (31, TRASERA + AVANCE), (32, TRASERA + AVANCE))
HUNDE = pista((1, 0.0), (16, 0.0), (18, -0.12), (20, 0.03), (21, 0.0), (26, 0.0), (27, -0.05), (29, 0.02), (31, 0.0))
CABECEA = pista((1, 0.0), (16, 0.0), (18, -4.5), (20, 1.8), (21, 0.0), (27, 0.0), (28, -3.0), (30, 2.4), (31, 0.0))


def furgo(f):
    return (FURGO_X(f), 0.0, S) if f <= 32 else (APARCADA[0], APARCADA[1], S + salto(f, 88, 93, 0.16))


SERVIDOR_X = pista((1, VX), (3, VX - 0.07), (9, PIE - 0.26), (10, PIE - 0.3), (13, PIE - 0.3), (14, PIE - 0.38),
                   (18, TRASERA + DENTRO + 0.05), (20, TRASERA + DENTRO - 0.03), (21, TRASERA + DENTRO),
                   (32, TRASERA + DENTRO), (33, FUERA), (35, FUERA - 0.1), (40, NX + 0.03), (42, NX - 0.03), (43, NX),
                   (64, NX), (65, FUERA), (77, FUERA), (79, FUERA - 0.12), (83, NX + 0.03), (85, NX - 0.03), (87, NX))


def cuesta(x):
    """Altura del suelo en `x` mientras la rampa está puesta."""
    return PISO * min(1, max(0, (x - PIE) / (TRASERA - PIE)))


def servidor(f):
    """(posición de la base, vuelco) del servidor; en `carga` va sobre la carretilla y después, dentro de la caja."""
    x = SERVIDOR_X(f)
    if f <= 32:
        if x > TRASERA + 0.3:  # ya dentro: sigue a la caja
            px, _, pz = vuelca((x - TRASERA - 1.1, 0, PISO), CABECEA(f))
            return (furgo(f)[0] + 1.1 + px, 0.0, S + HUNDE(f) + pz), CABECEA(f)
        a, b = cuesta(x - 0.28), cuesta(x + 0.28)
        return (x, 0.0, S + (a + b) / 2), -atan2(b - a, 0.56) * 180 / pi
    z = salto(f, 40, 43, 0.06) + salto(f, 60, 63, 0.09) + salto(f, 68, 73, 0.86) + salto(f, 88, 93, 0.14)
    if f >= 71:
        z += 0.045
    vuelco = pista((33, 0.0), (35, -5.0), (38, 5.0), (40, 7.0), (42, -3.0), (43, 0.0), (77, 0.0), (79, -6.0),
                   (81, 5.0), (83, 7.0), (85, -3.0), (87, 0.0))(f)
    return (x, 0.0, S + z), vuelco


def en_servidor(p, f):
    sitio, vuelco = servidor(f)
    return suma(sitio, vuelca((p[0], p[1], p[2] + (CARRO if f <= 32 else 0)), vuelco))


# La placa ámbar: puesta, colgada de su esquina derecha, en el suelo, o en pleno bote.
CUELGA_G = pista((44, 0.0), (46, 40.0), (47, 24.0), (48, 34.0), (52, 6.0), (53, 9.0))
CAIDA = (1.9, -0.4, S + 0.18)


def placa_ambar(f):
    """(posición, giro en grados)."""
    vuelco = servidor(f)[1]
    if f <= 43 or f >= 65:
        t = max(0, min(1, (f - 82) / 5))
        p = en_servidor(PLACA, f)
        alza = 4 * t * (1 - t)
        return suma(p, (0, -0.34 * alza, 0.62 * alza)), (-38 * sin(2 * pi * t), vuelco, 0.0)
    x, y, z = en_servidor(PLACA, 43)
    g = CUELGA_G(f)
    esquina = vuelca((-0.33, 0, -0.13), g)
    cuelga = (x + 0.33 + esquina[0], y - 0.03 * min(1, (f - 43) / 3), z + 0.13 + esquina[2])
    t = max(0, min(1, (f - 48) / 4))
    p = (cuelga[0] + (CAIDA[0] - cuelga[0]) * t, cuelga[1] + (CAIDA[1] - cuelga[1]) * t - 1.3 * t * (1 - t),
         cuelga[2] + (CAIDA[2] - cuelga[2]) * t * t)
    bote = salto(f, 52, 54, 0.05) + salto(f, 60, 63, 0.1)
    return suma(p, (0, 0, bote)), (-22 * t - 200 * t * (1 - t), g, 0.0)


# La moqueta y su rollo.
ROLLO_X = pista((65, VX + 0.35), (67, VX + 0.27), (74, NX + 0.42), (76, NX + 0.42))
EMPIEZA, ACABA = VX - 0.5, NX + 0.42


def rollo(f):
    """(posición, radio, giro en grados)."""
    x = ROLLO_X(f)
    r = (0.09 ** 2 + (0.4 ** 2 - 0.09 ** 2) * max(0, (ACABA - x) / (ACABA - VX - 0.27))) ** 0.5
    return (x, 0.0, S + 0.045 + r), r, 150 * (x - VX)


class Papel:
    """Una persona: dónde está, hacia dónde mira, cuánto se levanta y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose)."""

    def __init__(self, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = (pista(*p) for p in (cuerpo, rumbo, sube, cabeza))

    def marcha(self, f):
        """(apertura de piernas en grados, bote)."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        c, s = cos(deg(self.rumbo(f))), sin(deg(self.rumbo(f)))
        dx, dy = p[0] - x, p[1] - y
        return (dx * c + dy * s) / E, (dy * c - dx * s) / E, (p[2] - self.suelo(f)) / E

    def mano(self, lado, f):
        filas = self.manos[lado]
        a, b = (filas[-1],) * 2
        for p, q in zip(filas, filas[1:]):
            if p[0] <= f <= q[0]:
                a, b = p, q
                break
        A, B = (self.al_cuerpo(p[2](f), f) if p[1] == "e" else p[2] for p in (a, b))
        t = 0 if a is b else suave((f - a[0]) / (b[0] - a[0]))
        return mezcla(A, B, t)

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        largo = min(0.62, max(0.3, hypot(*d)))
        return (asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def _asa(lado):
    """La mano del mozo en el asa de la carretilla o, sin ella, en la espalda del servidor."""
    return lambda f: en_servidor((-0.45 if f <= 32 else -0.36, -lado * 0.17, 0.62), f)


def _rollo(lado):
    return lambda f: suma(rollo(f)[0], (-0.3, -lado * 0.2, 0.22))


BAJA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
ALTA = {s: (s * 0.42, -0.16, 1.27) for s in (-1, 1)}
SUSTO = {s: (s * 0.62, -0.2, 0.98) for s in (-1, 1)}
DETRAS = 0.86  # distancia del mozo al centro del servidor mientras empuja
X0, X1 = PIE - 0.3 - DETRAS, FUERA - DETRAS

MOZO = Papel(
    cuerpo=((1, (VX - 0.42, 0.02)), (3, (VX - 0.44, 0.02)), (9, (X0, 0.0)), (13, (X0, 0.0)), (14, (X0 - 0.08, 0.0)),
            (16, (X0 + 0.42, 0.0)), (19, (X0 + 0.3, 0.0)), (32, (X0 + 0.3, 0.0)), (33, (X1, 0.0)),
            (35, (X1 - 0.1, 0.0)),
            (38, (X1 + 0.78, 0.0)), (41, (X1 + 0.62, 0.0)), (59, (X1 + 0.62, 0.0)), (62, (X1 + 0.3, 0.0)),
            (64, (X1 + 0.3, 0.0)), (65, (VX - 0.38, 0.0)), (67, (VX - 0.4, 0.0)), (70, (VX + 0.2, 0.0)),
            (76, (VX + 0.2, 0.0)), (96, (VX + 0.2, 0.0))),
    rumbo=((1, 90), (18, 90), (21, 20), (32, 20), (33, 90), (42, 90), (45, 62), (64, 62), (65, 90), (75, 90),
           (78, 48), (96, 48)),
    sube=((1, 0.0), (26, 0.0), (27, 0.0), (29, 0.17), (31, 0.0), (59, 0.0), (61, 0.24), (63, 0.0), (88, 0.0),
          (89, -0.05), (91, 0.26), (93, 0.0), (96, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (8, 0, 0)), (10, (0, 0, 0)), (13, (12, 0, 0)), (18, (-6, 0, 0)), (23, (-8, 0, 30)), (32, (-4, 0, 20)),
            (33, (8, 0, 0)), (43, (0, 0, 0)), (50, (18, 0, 12)), (56, (-16, 0, 14)), (61, (8, 0, 14)),
            (64, (8, 0, 14)), (65, (10, 0, 0)), (74, (-4, 0, 0)), (96, (-8, 0, 14))),
    anda=((3, 9), (14, 19), (35, 41), (67, 71)),
    manos={s: ((1, "e", _asa(s)), (15, "e", _asa(s)), (18, "c", BAJA[s]), (25, "c", BAJA[s]),
               (28, "c", ALTA[s] if s < 0 else BAJA[s]), (32, "c", ALTA[s] if s < 0 else BAJA[s]),
               (33, "e", _asa(s)), (37, "e", _asa(s)), (41, "c", BAJA[s]), (58, "c", BAJA[s]), (61, "c", SUSTO[s]),
               (64, "c", SUSTO[s]), (65, "e", _rollo(s)), (67, "e", _rollo(s)), (70, "c", (s * 0.2, -0.42, 0.9)),
               (74, "c", BAJA[s]),
               (88, "c", BAJA[s]), (91, "c", ALTA[s]), (96, "c", ALTA[s])) for s in (-1, 1)},
)

LLAMA = (-0.44, -0.3, 1.2)
TECNICA_P = Papel(
    cuerpo=((1, TECNICA), (32, TECNICA), (33, LEJOS), (96, LEJOS)),
    rumbo=((1, -72), (32, -72), (33, 82), (59, 82), (62, 58), (64, 58), (65, 60), (69, 96), (87, 96),
           (91, 12), (96, 12)),
    sube=((1, 0.0), (3, -0.03), (6, 0.1), (9, 0.0), (17, 0.0), (20, 0.14), (22, 0.0), (27, 0.0), (29, 0.16), (31, 0.0),
          (59, 0.0), (61, 0.22), (63, 0.0), (69, 0.0), (71, 0.12), (73, 0.0), (88, 0.0), (89, -0.05), (91, 0.26),
          (93, 0.0), (96, 0.0)),
    cabeza=((1, (0, 0, 0)), (4, (10, 0, 0)), (7, (-6, 0, 0)), (10, (0, 0, 0)), (18, (12, 0, 0)), (22, (0, 0, 0)),
            (33, (0, 0, 0)), (44, (0, 0, 0)), (50, (20, 0, 10)), (56, (-16, 0, 8)), (61, (6, 0, 8)), (64, (6, 0, 8)),
            (65, (0, 0, 0)), (87, (0, 0, 0)), (91, (-10, 0, 0)), (96, (-10, 0, 0))),
    anda=(),
    manos={
        -1: ((1, "c", LLAMA), (3, "c", (-0.5, -0.34, 0.9)), (5, "c", (-0.3, -0.24, 1.3)), (7, "c", (-0.5, -0.34, 0.9)),
             (10, "c", LLAMA), (18, "c", LLAMA), (21, "c", BAJA[-1]), (32, "c", BAJA[-1]), (44, "c", BAJA[-1]),
             (58, "c", BAJA[-1]), (61, "c", SUSTO[-1]), (64, "c", SUSTO[-1]), (65, "c", BAJA[-1]), (88, "c", BAJA[-1]),
             (91, "c", ALTA[-1]), (96, "c", ALTA[-1])),
        1: ((1, "c", BAJA[1]), (58, "c", BAJA[1]), (61, "c", SUSTO[1]), (64, "c", SUSTO[1]), (65, "c", BAJA[1]),
            (88, "c", BAJA[1]), (91, "c", ALTA[1]), (96, "c", ALTA[1])),
    },
)

VISTO = (NX - 0.34, -0.75, 2.76)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, z = en_servidor(PLACA, 43)
    dentro = en_servidor(PLACA, 21)
    crudo = dict(
        servidor=(NX, -0.05, S + 1.23),
        placa=(x + 0.16, y - 0.05, z),
        viejo=(VX, -0.3, 2.4),
        nuevo=(NX + 0.38, -0.3, 2.26),
        furgoneta=(TRASERA + CAJA + 0.3, -0.5, S + 1.2),
        carga=(dentro[0], dentro[1] - 0.05, z),
        cambia=(x - 0.3, y - 0.08, z + 0.125),
        conserva=VISTO,
        foco=(0.3, -0.2, 1.3),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in crudo.items()}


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


def gira(ob, valor):
    """`valor(f)` en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(inicio, fin, grados)] y reposo en los extremos de cada acción."""
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, "rotation_euler", Z)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_calle(parent):
    """Acera clara, calzada entre los dos centros, farola, cajas de cartón y un cono."""
    cyl(parent, (0, 0, S - 0.02), 2.97, 0.04, ACERA, 0.012, n=112)
    box(parent, (0.0, 0.12, S + 0.001), (3.3, 1.5, 0.008), "#8d98a3", 0.003)
    for i in range(5):
        box(parent, (-1.3 + i * 0.65, -0.82, S + 0.004), (0.36, 0.06, 0.008), MARFIL, 0.003)
    f = group("Farola", parent, (-1.22, 1.36, S))
    cyl(f, (0, 0, 0.06), 0.13, 0.12, CARA, 0.03, n=28, top=0.09)
    cyl(f, (0, 0, 1.2), 0.035, 2.3, CARA, 0.01, n=20)
    line(f, [(0, 0, 2.3), (0.05, 0, 2.5), (0.22, 0, 2.58), (0.36, 0, 2.52)], 0.03, CARA, soft=True)
    cyl(f, (0.36, 0, 2.45), 0.15, 0.12, CARA, 0.02, n=28, top=0.06)
    ball(f, (0.36, 0, 2.38), (0.1, 0.1, 0.07), lit("#ffe2a0", 1.4), n=20)
    ring(f, (0, 0, 0.9), 0.04, 0.012, brass())
    c = group("Cajas", parent, (-2.1, -1.8, S))
    for x, y, z, w, h, g in ((0, 0, 0, 0.52, 0.36, 8), (0.56, 0.16, 0, 0.42, 0.3, -14),
                             (0.06, 0.02, 0.36, 0.36, 0.25, -10)):
        k = group("Caja", c, (x, y, z), (0, 0, deg(g)))
        box(k, (0, 0, h / 2), (w, w * 0.8, h), CARTON, 0.018)
        box(k, (0, 0, h + 0.002), (w * 0.16, w * 0.81, 0.01), MARFIL, 0.003)
        box(k, (0, -w * 0.4 - 0.002, h * 0.82), (w * 0.16, 0.01, h * 0.34), MARFIL, 0.003)
        box(k, (w * 0.2, -w * 0.4 - 0.003, h * 0.3), (w * 0.3, 0.008, h * 0.26), CARTON_2, 0.003)
    return c


def hacer_centro(parent, x, lado):
    """Lo común: zócalo, pared de fondo, pared de fuera y suelo de color. `lado` es el de la pared (-1, izquierda)."""
    viejo = lado < 0
    g = group("Centro viejo" if viejo else "Centro nuevo", parent, (x, 0, S))
    muro, red = (TEJA, TURQUESA) if viejo else (PORCELANA, VIOLETA)
    box(g, (0, 0.24, 0.012), (1.3, 1.04, 0.024), TEJA_3 if viejo else NIEBLA, 0.006)
    box(g, (0, 0.7, ALTO / 2), (1.3, 0.09, ALTO), muro, 0.015)
    box(g, (lado * 0.605, 0.22, ALTO / 2), (0.09, 1.04, ALTO), muro, 0.015)
    box(g, (-lado * 0.04, 0.02, 0.016), (1.18, 0.96, 0.026), red, 0.008)
    for s in (-1, 1):  # orillo de la moqueta
        box(g, (-lado * 0.04, 0.02 + s * 0.44, 0.03), (1.18, 0.03, 0.006), TURQUESA_2 if viejo else VIOLETA_2, 0.002)
    # Interior: canaleta, regleta de bocas y una lámpara, a la vista por el corte.
    box(g, (0, 0.63, 1.32), (1.14, 0.06, 0.1), CELESTE, 0.015)
    box(g, (0, 0.635, 0.96), (0.7, 0.05, 0.15), CARA, 0.012)
    for i in range(4):
        box(g, (-0.24 + i * 0.16, 0.605, 0.96), (0.09, 0.02, 0.07), brass(), 0.006)
    for i in range(2):
        line(g, [(-0.2 + i * 0.2, 0.62, 1.28), (-0.24 + i * 0.2, 0.57, 1.14), (-0.26 + i * 0.26, 0.59, 1.02)], 0.014,
             (CIAN, MARFIL)[i], soft=True)
    cyl(g, (0, 0.1, ALTO - 0.05), 0.12, 0.05, MARFIL, 0.012, n=28)
    cyl(g, (0, 0.1, ALTO - 0.08), 0.09, 0.02, lit("#ffe2a0", 1.3), 0.005, n=28)
    return g


def hacer_viejo(parent):
    """Ladrillo teja, dos ventanas con marco crema, cubierta plana con máquina de aire y antena, y puerta de madera."""
    g = hacer_centro(parent, VX, -1)
    box(g, (0, 0.22, ALTO + 0.45), (1.3, 1.04, 0.9), TEJA, 0.02)
    for i in range(6):  # hiladas de ladrillo
        z = ALTO + 0.1 + i * 0.145
        box(g, (0, -0.302, z), (1.29, 0.012, 0.016), TEJA_2, 0.003)
        box(g, (-0.652, 0.22, z), (0.012, 1.03, 0.016), TEJA_2, 0.003)
    for i in range(5):
        box(g, (-0.652, 0.22, 0.3 + i * 0.24), (0.012, 1.03, 0.016), TEJA_2, 0.003)
    box(g, (0, -0.31, ALTO + 0.02), (1.32, 0.06, 0.09), CREMA, 0.015)
    for s in (-1, 1):
        box(g, (s * 0.31, -0.31, ALTO + 0.5), (0.42, 0.04, 0.52), CREMA, 0.015)
        box(g, (s * 0.31, -0.325, ALTO + 0.5), (0.33, 0.03, 0.43), "#3a5470", 0.01)
        box(g, (s * 0.31, -0.342, ALTO + 0.5), (0.03, 0.015, 0.43), CREMA, 0.005)
        box(g, (s * 0.31, -0.35, ALTO + 0.225), (0.48, 0.1, 0.05), CREMA, 0.014)
    box(g, (0, 0.22, ALTO + 0.94), (1.36, 1.1, 0.09), CREMA, 0.022)
    box(g, (0, 0.22, ALTO + 1.0), (1.22, 0.96, 0.05), TEJA_3, 0.012)
    box(g, (-0.26, 0.2, ALTO + 1.13), (0.46, 0.4, 0.24), NIEBLA, 0.03)  # máquina de aire
    cyl(g, (-0.26, -0.005, ALTO + 1.13), 0.09, 0.02, CARA, 0.005, FRONT, n=28)
    antena = group("Antena", g, (0.36, 0.3, ALTO + 1.02))
    cyl(antena, (0, 0, 0.24), 0.018, 0.48, rims, 0.004, n=14)
    for i, w in enumerate((0.36, 0.26, 0.16)):
        box(antena, (0, 0, 0.26 + i * 0.09), (w, 0.02, 0.02), rims, 0.005)
    p = group("Puerta", g, (-0.62, -0.3, 0.03), (0, 0, deg(-92)))  # abierta hacia fuera
    box(p, (0.24, 0, 0.6), (0.48, 0.05, 1.16), MADERA, 0.015)
    for z in (0.32, 0.86):
        box(p, (0.24, -0.026, z), (0.34, 0.014, 0.4), MADERA_2, 0.01)
    ball(p, (0.42, -0.05, 0.6), 0.032, brass(), n=16)
    return g, antena


def hacer_nuevo(parent):
    """Blanco, con cristal celeste arriba, marquesina y cubierta inclinada con placas solares."""
    g = hacer_centro(parent, NX, 1)
    box(g, (0, 0.22, ALTO + 0.4), (1.3, 1.04, 0.8), PORCELANA, 0.03)
    for i in range(3):
        box(g, (-0.4 + i * 0.4, -0.305, ALTO + 0.4), (0.35, 0.03, 0.56), CELESTE, 0.015)
        box(g, (-0.46 + i * 0.4, -0.323, ALTO + 0.48), (0.05, 0.012, 0.32), NIEBLA, 0.005, (0, deg(16), 0))
    for z in (0.09, 0.71):
        box(g, (0, -0.32, ALTO + z), (1.24, 0.04, 0.04), PORCELANA, 0.01)
    box(g, (-0.652, 0.22, ALTO + 0.4), (0.03, 0.7, 0.5), CELESTE, 0.015)
    box(g, (0, -0.33, ALTO + 0.02), (1.32, 0.1, 0.07), CELESTE, 0.02)
    box(g, (0, 0.44, ALTO + 0.9), (1.24, 0.56, 0.3), PORCELANA, 0.02)
    t = group("Cubierta", g, CUBIERTA, (deg(17), 0, 0))
    box(t, Z, (1.28, 1.08, 0.07), PORCELANA, 0.022)
    for i in range(3):
        for k in range(2):
            box(t, (-0.42 + i * 0.42, -0.27 + k * 0.52, 0.05), (0.38, 0.47, 0.035), SOLAR, 0.01)
        box(t, (-0.42 + i * 0.42, 0, 0.07), (0.012, 0.98, 0.006), CELESTE, 0.002)
    for y in (-0.27, 0.25):
        box(t, (0, y, 0.07), (1.2, 0.012, 0.006), CELESTE, 0.002)
    return g, t


def hacer_furgo(parent):
    """Furgoneta ámbar. Devuelve el conjunto, la caja con suspensión, la rampa, el portón y las ruedas."""
    g = group("Furgoneta", parent)
    ruedas = []
    for x in (0.38, 1.7):
        cyl(g, (x, 0, 0.26), 0.04, 0.9, CARA, 0.008, FRONT, n=16)
        for y in (-0.47, 0.47):
            r = group("Rueda", g, (x, y, 0.26))
            cyl(r, Z, 0.26, 0.17, GOMA, 0.04, FRONT)
            s = 1 if y > 0 else -1
            cyl(r, (0, s * 0.08, 0), 0.15, 0.03, PORCELANA, 0.01, FRONT, n=32)
            cyl(r, (0, s * 0.1, 0), 0.05, 0.03, brass(), 0.01, FRONT, n=20)
            for a in range(4 if s < 0 else 0):
                t = a * pi / 2 + 0.4
                box(r, (0.1 * cos(t), s * 0.098, 0.1 * sin(t)), (0.045, 0.012, 0.045), CARA, 0.01)
            ruedas.append(r)
    b = group("Suspensión", g, (1.1, 0, 0))
    k = group("Carrocería", b, (-1.1, 0, 0))
    m = CAJA / 2
    # Caja abierta por la ventana del costado y por detrás.
    box(k, (m, 0, PISO - 0.04), (CAJA, 0.98, 0.08), CARA, 0.012)
    box(k, (m, 0.47, (PISO + TECHO) / 2), (CAJA, 0.06, TECHO - PISO), MARFIL, 0.012)
    box(k, (m, 0.505, (PISO + TECHO) / 2), (CAJA, 0.03, TECHO - PISO), AMBAR, 0.012)
    box(k, (m, 0, TECHO + 0.03), (CAJA + 0.02, 1.04, 0.09), AMBAR, 0.035)
    box(k, (m, -0.485, PISO + 0.13), (CAJA, 0.07, 0.3), AMBAR, 0.02)
    box(k, (m, -0.485, TECHO - 0.08), (CAJA, 0.07, 0.18), AMBAR, 0.02)
    for x, w in ((0.09, 0.18), (CAJA - 0.12, 0.24)):
        box(k, (x, -0.485, (PISO + TECHO) / 2), (w, 0.07, TECHO - PISO), AMBAR, 0.02)
    box(k, (m, -0.525, PISO + 0.17), (CAJA - 0.02, 0.02, 0.09), MARFIL, 0.006)
    x0, x1, z0, z1 = 0.18, CAJA - 0.24, PISO + 0.28, TECHO - 0.17
    for x, z, w, h in (((x0 + x1) / 2, z0, x1 - x0 + 0.05, 0.035), ((x0 + x1) / 2, z1, x1 - x0 + 0.05, 0.035),
                       (x0, (z0 + z1) / 2, 0.035, z1 - z0), (x1, (z0 + z1) / 2, 0.035, z1 - z0)):
        box(k, (x, -0.525, z), (w, 0.03, h), brass(), 0.01)
    for z in (0.75, 1.2):  # listones del interior
        box(k, (m, 0.43, z), (CAJA - 0.1, 0.03, 0.05), MADERA, 0.01)
    box(k, (m, 0, TECHO + 0.1), (CAJA - 0.3, 0.7, 0.04), AMBAR_2, 0.015)
    for z, c in ((PISO + 0.13, "#8d2b2b"), (PISO + 0.26, amber)):  # pilotos traseros
        for y in (-0.45, 0.45):
            box(k, (-0.012, y, z), (0.03, 0.08, 0.1), c, 0.01)
    # Cabina, con parabrisas inclinado, puerta, retrovisor, faro y parachoques.
    c = CAJA + CABINA / 2
    box(k, (c, 0, 0.55), (CABINA, 1.0, 0.66), AMBAR, 0.07)
    box(k, (c - 0.09, 0, 1.13), (CABINA - 0.2, 0.94, 0.62), AMBAR, 0.09)
    box(k, (CAJA + 0.5, 0, 1.12), (0.06, 0.82, 0.52), "#3f6f96", 0.02, (0, deg(-13), 0))
    box(k, (CAJA + 0.27, -0.475, 1.19), (0.38, 0.03, 0.36), "#3f6f96", 0.03)
    box(k, (CAJA + 0.2, -0.494, 1.23), (0.05, 0.012, 0.26), NIEBLA, 0.005, (0, deg(20), 0))
    box(k, (CAJA + 0.29, -0.505, 0.74), (0.46, 0.015, 0.46), AMBAR_3, 0.03)
    box(k, (CAJA + 0.14, -0.52, 0.86), (0.12, 0.03, 0.035), brass(rims), 0.01)
    box(k, (CAJA + 0.53, -0.57, 1.1), (0.05, 0.12, 0.2), CARA, 0.02)
    box(k, (CAJA + CABINA + 0.01, 0, 0.32), (0.08, 0.98, 0.14), PORCELANA, 0.03)
    for y in (-0.36, 0.36):
        cyl(k, (CAJA + CABINA + 0.005, y, 0.62), 0.1, 0.04, brass(rims), 0.01, (0, pi / 2, 0), n=28)
        ball(k, (CAJA + CABINA + 0.02, y, 0.62), (0.03, 0.08, 0.08), lit("#fff0c4", 1.2), n=18)
    for x in (0.38, 1.7):  # aletas
        ring(k, (x, -0.5, 0.26), 0.31, 0.035, AMBAR_2, a0=0.1, a1=pi - 0.1, rot=FRONT)
    rampa = group("Rampa", g, (0, 0, PISO))
    box(rampa, (-RAMPA / 2, 0, -0.03), (RAMPA, 0.86, 0.05), AMBAR_2, 0.012)
    for i in range(4):
        box(rampa, (-0.12 - i * 0.16, 0, -0.002), (0.03, 0.78, 0.012), CARA, 0.004)
    porton = group("Portón", k, (0, 0, TECHO))
    alto = TECHO - PISO - RAMPA
    box(porton, (-alto / 2, 0, 0.03), (alto, 0.98, 0.05), AMBAR, 0.015)
    box(porton, (-alto / 2, 0, 0.06), (alto * 0.55, 0.62, 0.02), MARFIL, 0.006)
    box(porton, (-alto + 0.07, 0, 0.075), (0.05, 0.3, 0.05), brass(rims), 0.012)
    return g, b, rampa, porton, ruedas


def hacer_servidor(parent):
    """Torre de cuatro bandejas con cantos cian y ruedas. El origen, en el suelo y en su centro."""
    g = group("Torre", parent)
    for x in (-0.24, 0.24):
        for y in (-0.18, 0.18):
            cyl(g, (x, y, 0.05), 0.05, 0.05, GOMA, 0.012, FRONT, n=20)
    box(g, (0, 0, 0.12), (0.66, 0.52, 0.05), CARA, 0.015)
    for i in range(4):
        z = 0.27 + i * 0.255
        box(g, (0, 0, z), (0.64, 0.5, 0.235), PORCELANA, 0.03)
        box(g, (0, -0.252, z), (0.58, 0.012, 0.17), CARA, 0.006)
        box(g, (0, -0.002, z + 0.122), (0.655, 0.515, 0.024), lit(CIAN, 0.5), 0.008)
        box(g, (-0.1, -0.262, z), (0.28, 0.012, 0.03), rims, 0.004)
        box(g, (-0.1, -0.262, z - 0.05), (0.28, 0.012, 0.03), rims, 0.004)
        cyl(g, (0.2, -0.262, z), 0.03, 0.02, lit(mint, 1.4), 0.005, FRONT, n=16)
    box(g, (0, 0, 1.19), (0.68, 0.54, 0.05), PORCELANA, 0.018)
    for i in range(3):
        box(g, (-0.16 + i * 0.16, 0, 1.218), (0.08, 0.36, 0.012), CARA, 0.004)
    return g


def hacer_placa(parent, nombre, cuentas):
    """Placa de dirección: marfil, canto de latón y cinco cuentas. Mira a -y, con el origen en su centro."""
    g = group(nombre, parent)
    box(g, Z, (0.78, 0.045, 0.32), brass(), 0.018)
    box(g, (0, -0.02, 0), (0.73, 0.03, 0.27), MARFIL, 0.012)
    for i in range(5):
        ball(g, (-0.27 + i * 0.135, -0.045, 0), (0.056, 0.035, 0.056), lit(cuentas, 0.6), n=20)
    for s in (-1, 1):
        cyl(g, (s * 0.35, -0.037, 0.11), 0.014, 0.012, brass(rims), 0.003, FRONT, n=12)
    return g


def hacer_carretilla(parent):
    """Plataforma con ruedas y asa alta en el lado -x."""
    g = group("Carretilla", parent)
    box(g, (0, 0, 0.105), (0.84, 0.6, 0.045), BURDEOS, 0.014)
    for x in (-0.3, 0.3):
        for y in (-0.24, 0.24):
            cyl(g, (x, y, 0.045), 0.045, 0.05, GOMA, 0.01, FRONT, n=20)
    line(g, [(-0.4, -0.22, 0.12), (-0.45, -0.22, 0.75), (-0.45, 0.22, 0.75), (-0.4, 0.22, 0.12)], 0.022, brass(rims))
    return g


def hacer_persona(parent, papel, nombre, torso, manga, pelo, piel):
    """Persona articulada que sigue su papel. Devuelve el cuerpo y la cabeza, para el acabado."""
    raiz = group(nombre, parent)
    c = group("Cuerpo", raiz, Z, Z, E)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        gira(p, lambda f, s=s: (s * papel.marcha(f)[0], 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.072, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (*papel.cuerpo(f), papel.suelo(f)))
    gira(c, lambda f: (0, 0, papel.rumbo(f)))
    gira(n, papel.cabeza)
    return c, n


# Montaje ---------------------------------------------------------------------------------------------


def anima_furgo(parent):
    g, b, rampa, porton, ruedas = hacer_furgo(parent)
    graba(g, "location", furgo)
    graba(b, "location", lambda f: (1.1, 0, HUNDE(f)))
    gira(b, lambda f: (0, CABECEA(f), 0))
    baja = pista((1, 26.0), (2, 32.0), (5, CAE_RAMPA), (6, CAE_RAMPA + 7), (7, CAE_RAMPA), (22, CAE_RAMPA),
                 (23, CAE_RAMPA), (26, 90.0), (32, 90.0))
    gira(rampa, lambda f: (0, baja(f), 0))
    cierra = pista((1, 14.0), (5, 14.0), (6, 24.0), (8, 14.0), (23, 14.0), (24, 22.0), (27, -90.0), (32, -90.0))
    gira(porton, lambda f: (0, cierra(f), 0))
    for r in ruedas:
        gira(r, lambda f: (0, (furgo(f)[0] - TRASERA) / 0.26 * 180 / pi if f <= 32 else 0.0, 0))


def anima_servidor(parent):
    g = hacer_servidor(parent)
    graba(g, "location", lambda f: en_servidor(Z, f))
    gira(g, lambda f: (0, servidor(f)[1], 0))
    k = hacer_carretilla(parent)  # después de la carga, aparcada delante
    graba(k, "location", lambda f: servidor(f)[0] if f <= 32 else (-0.15, -2.35, S))
    gira(k, lambda f: (0, servidor(f)[1], 0) if f <= 32 else (0, 0, -14))
    p = hacer_placa(parent, "Placa ámbar", AMBAR)
    graba(p, "location", lambda f: placa_ambar(f)[0])
    gira(p, lambda f: placa_ambar(f)[1])
    ve = group("Placa nueva", parent)
    v = hacer_placa(ve, "Placa violeta", VIOLETA)
    llega = en_servidor(PLACA, 43)
    sitios, formas = (dict(filas) for filas in valores_cae(55, 64, (NX, -1.05, 3.25), llega))
    graba(v, "location", lambda f: suma(sitios[min(64, max(55, f))], (0, 0, salto(f, 60, 63, 0.09))))
    graba(v, "scale", lambda f: formas[min(64, max(55, f))])
    visible(ve, (55, 64))


def anima_moqueta(parent):
    ve = group("Moqueta", parent)
    tira = group("Tira", ve, (EMPIEZA, 0, S + 0.03))
    box(tira, (0.5, 0, 0), (1, 1.02, 0.03), TURQUESA, 0.004)
    for s in (-1, 1):
        box(tira, (0.5, s * 0.46, 0.014), (1, 0.035, 0.008), TURQUESA_2, 0.002)
    graba(tira, "scale", lambda f: (rollo(f)[0][0] - EMPIEZA, 1, 1))
    r = group("Rollo", ve)
    cyl(r, Z, 1, 1.02, TURQUESA, 0.02, FRONT)
    for y in (-0.512, 0.512):  # vueltas a la vista en los cantos
        for q in (0.3, 0.55, 0.8):
            ring(r, (0, y, 0), q, 0.035, TURQUESA_2, rot=FRONT)
        box(r, (0.42, y, 0), (0.8, 0.012, 0.07), TURQUESA_2, 0.004)
    graba(r, "location", lambda f: rollo(f)[0])
    graba(r, "scale", lambda f: (rollo(f)[1], 1, rollo(f)[1]))
    gira(r, lambda f: (0, rollo(f)[2], 0))
    visible(ve, (65, 96))


def anima_visto(parent, giro):
    ve = group("Veredicto", parent)
    g = group("Visto", ve, VISTO, (0, 0, deg(giro)))
    cyl(g, Z, 0.47, 0.09, PORCELANA, 0.03, FRONT, n=64)
    cyl(g, (0, -0.035, 0), 0.41, 0.07, lit(mint, 0.8), 0.02, FRONT, n=64)
    line(g, [(-0.2, -0.085, 0.0), (-0.05, -0.085, -0.15), (0.22, -0.085, 0.17)], 0.05, PORCELANA)
    crece = pista((88, 0.15), (91, 1.2), (92, 0.94), (94, 1.0))
    graba(g, "scale", lambda f: (crece(f),) * 3)
    visible(ve, (88, 96))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    cajas = hacer_calle(parent)
    viejo, antena = hacer_viejo(parent)
    nuevo, cubierta = hacer_nuevo(parent)
    anima_furgo(parent)
    anima_moqueta(parent)
    anima_servidor(parent)
    c, n = hacer_persona(parent, MOZO, "Mozo", BURDEOS, BURDEOS, "#3b2a24", "#c98d68")
    cyl(n, (0, 0.03, 0.31), 0.19, 0.09, CREMA, 0.03, n=32, top=0.16)  # gorra
    box(n, (0, -0.19, 0.28), (0.24, 0.17, 0.03), CREMA, 0.012)
    box(c, (0, -0.205, 0.6), (0.26, 0.04, 0.24), "#5a6f86", 0.02)
    c, n = hacer_persona(parent, TECNICA_P, "Técnica", OCRE, MARFIL, "#5a3425", "#e0a67c")
    ball(n, (0, 0.2, 0.32), (0.11, 0.11, 0.1), "#5a3425", n=20)  # moño
    ring(n, (0, 0.16, 0.28), 0.075, 0.016, brass(), rot=(deg(50), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.05, 0.03, 0.34), MARFIL, 0.01, (deg(5), 0, 0))
    anima_visto(parent, cfg.get("angle", CAMERA[2]))
    # Reacciones: cada golpe mueve los edificios, la cubierta, la antena y las cajas.
    tiembla(viejo, (65, 70, 1.6))
    tiembla(nuevo, (40, 45, 1.1), (60, 64, 1.1), (74, 79, 1.2), (83, 88, 1.2))
    x, y, z = CUBIERTA
    graba(cubierta, "location", lambda f: (x, y, z + salto(f, 40, 44, 0.16) + salto(f, 60, 64, 0.1)
                                          + salto(f, 83, 87, 0.16)))
    tiembla(antena, (3, 11, 16), (26, 32, 12), (65, 74, 18))
    tiembla(cajas, (5, 10, 4), (18, 23, 6), (26, 32, 5), (40, 46, 5), (83, 89, 5))
    return dict(ACCIONES)
