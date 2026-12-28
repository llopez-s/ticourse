"""El tablero de las llaves: quitar los accesos a quien se va, con instrucciones escritas o sin ellas.

Un tablero granate enorme, con ocho ganchos y siete llaves de latón, y al lado una puerta blanca entornada, con la llave
que falta puesta en la cerradura. Tras la puerta se ve un armario de servidores. A la derecha, un atril.

- `manual`: cae la tablilla de instrucciones en el atril; el compañero (jersey verde botella) la lee, saca la llave de
  la puerta y la cuelga en su gancho; la puerta se cierra.
- `vacaciones`: la compañera que siempre lo hace (jersey burdeos) se pone un sombrero de paja y se va con su maleta
  amarilla; la puerta se abre sola del todo, la llave se balancea y salta un aspa sobre el atril vacío.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  manual      1 la tablilla cae en el atril (golpea en 7) y los dos se vuelven a mirarla       reposo 11-12
             12 el compañero se acerca y la lee                                               reposo 20-21
             21 va a la puerta, saca la llave (28) y la cuelga (35); la puerta se cierra (33)  reposo 38-40
  vacaciones 41 la compañera se pone el sombrero (47) y da un saltito                         reposo 51-52
             52 agarra la maleta (54) y se va rodando hasta el borde                          reposo 62-63
             63 la puerta se abre del todo, la llave se balancea y salta el aspa (67)         reposo 72-74

La escena está girada `ESC` grados: la cámara ve la pared desde 14 grados a su derecha.
"""

from bisect import bisect_right
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (6.6, 1.45, 32, 14)
ACCIONES = dict(manual=[1, 40], vacaciones=[41, 74])
# La tablilla arriba; la llave fuera de la puerta y en alto; el sombrero en alto; la maleta en marcha; puerta y aspa.
EXTREMOS = [2, 29, 34, 45, 57, 67, 70]
# La compañera, donde coge la maleta; la llave ya colgada; el aspa, sobre el atril.
LATE_ANCHORS = {"persona": 41, "manual": 36, "vacaciones": 70}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "tablero": (-2.0694, 0.2529, 3.13),  # la esquina de arriba a la izquierda (siempre)
    "puerta": (0.9471, 1.1312, 2.08),  # la hoja entornada, arriba (1-28 y 41-63)
    "llave": (0.8345, 0.4847, 1.8749),  # la llave puesta en la cerradura (1-27 y 41-63)
    "atril": (2.2236, 0.4701, 1.26),  # el canto de la repisa (siempre)
    "persona": (0.5753, -1.2851, 1.704),  # la compañera, con la maleta al lado (41-54)
    "manual": (-0.8404, 0.5155, 1.98),  # la llave, en el gancho que estaba vacío (36-40); antes, su silueta
    "vacaciones": (2.2297, 0.4511, 2.62),  # el aspa, sobre el atril vacío (70-74)
    "foco": (-0.2329, 0.9758, 1.75),  # la pared, entre el tablero y la puerta (siempre)
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["vacaciones"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 18  # giro de la escena en el mundo; la cámara queda 14 grados a su derecha

GRANATE, GRANATE_2, GRANATE_3 = "#7a2f3a", "#93424d", "#561f29"
PARED_, PARED_2 = "#ccd9d3", "#b2c5bd"
MADERA, MADERA_2, MADERA_3 = "#d9b27c", "#b98a55", "#8a5f38"
BLANCO, MARFIL, CREMA = "#f4f3ee", "#f7efdc", "#efe3cb"
AMARILLO, AMARILLO_2 = "#f2c230", "#c9981a"
PAJA, PAJA_2 = "#ecd08a", "#c9a45a"
BOTELLA, BOTELLA_2 = "#1f5e49", "#2f7a60"
BURDEOS, BURDEOS_2 = "#8e2f4a", "#ab4a64"
PELO, PIEL = "#6b3f2a", "#e0a67c"
AMBAR, AZUL = "#f0a73c", "#3f6fb5"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

MURO = 1.0  # plano de delante de la pared
TX, TZ, LADO = -1.27, 2.27, 1.8  # tablero
GANCHO_Y = MURO - 0.22
GANCHOS = [(TX - 0.63 + 0.42 * (i % 4), GANCHO_Y, 3.0 - 0.86 * (i // 4)) for i in range(8)]
VACIO = GANCHOS[7]
# Puerta: bisagra a la derecha; se abre hacia la cámara. Cerradura, medida desde la bisagra.
BISAGRA, HOJA_A, HOJA_H = (1.5, MURO - 0.04), 0.94, 2.16
CERRO_X, CERRO_Z = -0.8, S + 1.14
ENTORNADA, ABIERTA = 24.0, 82.0
ATRIL, REPISA = (2.26, -0.12), S + 0.92
ASPA = (2.26, -0.2, 2.62)
TALLA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
C0, C1, C2, C3 = (0.42, -1.85), (1.62, -0.92), (0.24, -0.02), (-0.24, 0.42)  # llegada, atril, puerta y tablero
B0, B1, B2 = (-1.5, -1.35), (0.15, -1.4), (-2.12, -1.52)  # compañera: en `manual`, al irse y en el borde
MALETA0 = (1.0, -1.5)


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

PUERTA = serie(ENTORNADA, [(f, v[0]) for f, v in valores_gesto(28, 33, (ENTORNADA,), (0.0,), 0.16, 0)],
               [(34, 3.5), (35, 0.0), (41, ENTORNADA)],
               [(f, v[0]) for f, v in valores_gesto(63, 71, (ENTORNADA,), (ABIERTA,), 0.1, 0.1)])


def en_puerta(p, f):
    """Un punto de la hoja, medido desde la bisagra, en la escena."""
    return suma((*gira(p[:2], PUERTA(f)), p[2]), (*BISAGRA, 0))


# La llave que falta: metida en la cerradura (tumbada `METIDA` grados) o colgada (0). Origen en la anilla.
METIDA, VASTAGO = 40.0, 0.62
MECE_LLAVE = serie(0.0, valores_sacude(8, 13, 9), valores_sacude(48, 53, 8), valores_sacude(65, 73, 34))
CUELGA = serie(0.0, valores_sacude(35, 39, 15))


def en_cerradura(f):
    """Sitio de la anilla de la llave metida, que se balancea sobre su punta."""
    a, b = deg(METIDA), deg(MECE_LLAVE(f))
    punta = (-VASTAGO * cos(a) * sin(b), VASTAGO * sin(a), -VASTAGO * cos(a) * cos(b))
    boca = (CERRO_X, -0.03, CERRO_Z)
    return en_puerta(tuple(p - q for p, q in zip(boca, punta)), f)


_VIAJE = pista((27, en_cerradura(27)), (28, suma(en_cerradura(27), (-0.08, -0.16, 0.1))), (30, (0.2, 0.56, 2.2)),
               (32, (-0.3, 0.68, 2.26)), (34, suma(VACIO, (0.02, -0.12, 0.12))), (35, VACIO))


def llave(f):
    """(sitio, vuelco en x, balanceo en y, giro en z) de la llave de la puerta."""
    if f <= 27 or f >= 41:
        return en_cerradura(f), METIDA, MECE_LLAVE(f), PUERTA(f)
    t = suave(min(1, (f - 27) / 4))
    return _VIAJE(f), METIDA * (1 - t), CUELGA(f), ENTORNADA * (1 - t)


def _llave(f):
    """La mano, en la anilla."""
    return suma(llave(min(f, 35))[0], (0.0, -0.05, -0.12))


# La maleta: rueda tras la compañera, inclinada hacia ella.
INCLINA_M = pista((1, 0.0), (52, 0.0), (55, -24.0), (60, -24.0), (62, 0.0), (74, 0.0))
SITIO_M = pista((1, MALETA0), (54, MALETA0), (61, (B2[0] + 0.72, B2[1] - 0.02)), (74, (B2[0] + 0.72, B2[1] - 0.02)))
TIRADOR = 1.0


def _tirador(f):
    a = deg(INCLINA_M(f))
    x, y = SITIO_M(f)
    return x + TIRADOR * sin(a), y, S + 0.06 + TIRADOR * cos(a)


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
SOMBRERO = (0.0, 0.02, 1.27)  # el ala, puesto; en el cuerpo
ALA = (-0.24, -0.08, 0.0)  # por dónde lo coge
_SOMBRERO = pista((41, (-0.32, -0.26, 0.66)), (43, (-0.38, -0.32, 0.6)), (45, (-0.12, -0.12, 1.52)), (47, SOMBRERO))

COMPANERO = Papel(
    "Compañero", ((1, 40),),
    cuerpo=((1, C0), (12, C0), (17, C1), (21, C1), (25, C2), (28, C2), (33, C3), (37, C3), (39, (-0.06, 0.3)),
            (40, (-0.06, 0.3))),
    rumbo=((1, 12), (4, 12), (8, 66), (11, 66), (13, 100), (16, 128), (18, 146), (21, 146), (23, 236), (25, 95),
           (28, 95),
           (30, 160), (33, 212), (36, 212), (39, 18), (40, 18)),
    cabeza=((1, (0, 0, 0)), (4, (-10, 0, 10)), (8, (6, 0, 14)), (11, (0, 0, 14)), (16, (0, 0, 0)), (18, (-6, 6, 10)),
            (19, (2, 6, -8)), (20, (0, 0, 0)), (25, (10, 0, 0)), (28, (6, 0, 0)), (33, (-20, 0, 0)), (36, (-14, 0, 0)),
            (39, (-6, 0, 6)), (40, (-6, 0, 6))),
    anda=((12, 17), (21, 25), (28, 33)),
    sube=((1, 0.0), (7, 0.0), (8, 0.06), (10, 0.0), (32, 0.0), (33, -0.04), (35, 0.12), (37, 0.0)),
    manos={
        -1: [(1, "c", CAIDA[-1]), (17, "c", CAIDA[-1]), (19, "c", (-0.2, -0.42, 1.0)), (21, "c", (-0.2, -0.42, 0.94)),
             (23, "c", CAIDA[-1]), (37, "c", CAIDA[-1]), (39, "c", (-0.36, -0.12, 0.5)),
             (40, "c", (-0.36, -0.12, 0.5))],
        1: [(1, "c", CAIDA[1]), (24, "c", CAIDA[1]), (26, "e", _llave), (35, "e", _llave),
            (38, "c", (0.36, -0.12, 0.5)),
            (40, "c", (0.36, -0.12, 0.5))],
    },
)

COMPANERA = Papel(
    "Compañera", ((1, 74),),
    cuerpo=((1, B0), (40, B0), (41, B1), (54, B1), (61, B2), (74, B2)),
    rumbo=((1, 22), (4, 22), (8, 64), (12, 64), (16, 74), (20, 74), (26, 104), (31, 128), (36, 134), (40, 134),
           (41, 14),
           (48, 14), (52, 14), (54, -22), (56, -80), (61, -80), (63, -80), (74, -80)),
    cabeza=((1, (0, 0, 0)), (4, (-10, 0, 10)), (8, (-4, 0, 16)), (12, (-4, 0, 16)), (26, (-8, 0, 0)), (35, (-14, 0, 0)),
            (37, (4, 0, 0)), (39, (-8, 0, 0)), (40, (-8, 0, 0)), (41, (6, 0, -20)), (44, (-6, 0, -4)), (47, (0, 0, 0)),
            (51, (-6, 6, 8)), (54, (10, 0, 34)), (56, (0, 0, 0)), (62, (-6, 0, 20)), (67, (-6, 0, 20)),
            (74, (-6, 0, 20))),
    anda=((54, 61),),
    sube=((1, 0.0), (7, 0.0), (8, 0.06), (10, 0.0), (46, 0.0), (47, -0.05), (49, 0.13), (51, 0.0), (74, 0.0)),
    manos={
        -1: [(1, "c", CAIDA[-1]), (40, "c", CAIDA[-1]), (41, "e", lambda f: _ala(f)), (47, "e", lambda f: _ala(f)),
             (50, "c", (-0.3, -0.1, 1.24)), (52, "c", (-0.3, -0.1, 1.24)), (55, "c", CAIDA[-1]), (74, "c", CAIDA[-1])],
        1: [(1, "c", CAIDA[1]), (47, "c", CAIDA[1]), (49, "c", (0.42, -0.14, 1.2)), (51, "c", CAIDA[1]),
            (54, "e", _tirador),
            (74, "e", _tirador)],
    },
)


def _ala(f):
    f = min(47, max(41, f))
    return COMPANERA.a_la_escena(suma(_SOMBRERO(f), ALA), f)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        tablero=(TX - 0.62, MURO - 0.12, TZ + 0.86),
        puerta=en_puerta((-0.3, -0.06, S + 1.72), 1),
        llave=suma(en_cerradura(1), (0, -0.04, -0.1)),
        atril=(ATRIL[0], ATRIL[1] - 0.12, REPISA - 0.02),
        persona=(*B1, S + 1.12 * TALLA),
        manual=suma(VACIO, (0, -0.03, -0.16)),
        vacaciones=(ASPA[0], ASPA[1] - 0.06, ASPA[2]),
        foco=(0.08, MURO, 1.75),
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

def vestir_companero(c, n):
    """Jersey con cuello y cintura de punto, y flequillo."""
    ring(c, (0, 0, 0.905), 0.1, 0.03, BOTELLA_2)
    cyl(c, (0, 0, 0.47), 0.226, 0.07, BOTELLA_2, 0.02)
    for z in (0.6, 0.68):
        ring(c, (0, 0, z), 0.217 - (z - 0.6) * 0.09, 0.011, BOTELLA_2)
    ball(n, (0, -0.05, 0.33), (0.15, 0.13, 0.07), "#332435", n=18)


def vestir_companera(c, n):
    """Jersey con cenefa, collar claro y coleta."""
    ring(c, (0, 0, 0.905), 0.1, 0.03, BURDEOS_2)
    cyl(c, (0, 0, 0.47), 0.226, 0.07, BURDEOS_2, 0.02)
    for i in range(10):
        a = i * 36
        ball(c, (0.213 * sin(deg(a)), -0.213 * cos(deg(a)), 0.66), 0.02, MARFIL, n=12)
    for i in range(5):
        a = (i - 2) * 24
        ball(c, (0.15 * sin(deg(a)), -0.17 * cos(deg(a)), 0.87 - 0.02 * (2 - abs(i - 2))), 0.018, PORCELANA, n=12)
    ball(n, (0, 0.23, 0.2), 0.085, PELO, n=18)
    ball(n, (0, 0.28, 0.05), (0.07, 0.06, 0.16), PELO, n=18)
    ring(n, (0, 0.21, 0.2), 0.055, 0.018, AMBAR, rot=FRONT)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pared(escena):
    """Pared salvia con zócalo y cornisa, hueco de la puerta con su marco, y el cuarto de servidores detrás."""
    alto, izq, der, vano = 3.4, -2.5, 1.94, BISAGRA[0] - HOJA_A - 0.02
    dintel = S + HOJA_H + 0.03
    y = MURO + 0.09
    for x0, x1, z0, z1 in ((izq, vano, S, alto), (BISAGRA[0] + 0.02, der, S, alto),
                           (vano, BISAGRA[0] + 0.02, dintel, alto)):
        box(escena, ((x0 + x1) / 2, y, (z0 + z1) / 2), (x1 - x0, 0.18, z1 - z0), PARED_, 0.012)
    for x0, x1 in ((izq, vano - 0.1), (BISAGRA[0] + 0.12, der)):
        box(escena, ((x0 + x1) / 2, MURO - 0.015, S + 0.09), (x1 - x0, 0.05, 0.18), MADERA_2, 0.014)
        box(escena, ((x0 + x1) / 2, MURO - 0.012, S + 0.78), (x1 - x0, 0.04, 0.05), MADERA_2, 0.012)
        n = max(1, round((x1 - x0) / 0.62))
        for i in range(n):
            w = (x1 - x0) / n
            box(escena, (x0 + (i + 0.5) * w, MURO - 0.004, S + 0.47), (w - 0.1, 0.022, 0.46), PARED_2, 0.01)
    box(escena, ((izq + der) / 2, y - 0.02, alto + 0.04), (der - izq + 0.08, 0.28, 0.1), MADERA, 0.025)
    # Marco de la puerta.
    for x in (vano - 0.045, BISAGRA[0] + 0.065):
        box(escena, (x, MURO - 0.01, (S + dintel) / 2 + 0.03), (0.1, 0.12, dintel - S + 0.06), MADERA, 0.02)
    box(escena, ((vano + BISAGRA[0]) / 2 + 0.01, MURO - 0.01, dintel + 0.06), (HOJA_A + 0.26, 0.13, 0.12), MADERA, 0.02)
    # Cuarto de servidores.
    x = (vano + BISAGRA[0] + 0.02) / 2
    box(escena, (x, MURO + 0.62, (S + dintel) / 2), (1.06, 0.05, dintel - S), "#12304f", 0.01)
    for s in (-1, 1):
        box(escena, (x + s * 0.51, MURO + 0.4, (S + dintel) / 2), (0.05, 0.44, dintel - S), "#1a3d61", 0.01)
    box(escena, (x, MURO + 0.4, S + 0.86), (0.76, 0.34, 1.7), PORCELANA, 0.03)
    for i in range(6):
        z = S + 0.24 + i * 0.25
        box(escena, (x, MURO + 0.225, z), (0.64, 0.02, 0.19), CARA, 0.012)
        box(escena, (x - 0.1, MURO + 0.21, z), (0.3, 0.014, 0.05), lit(co, 1.0), 0.005)
        cyl(escena, (x + 0.2, MURO + 0.21, z), 0.03, 0.02, lit(co, 1.2), 0.005, FRONT, n=14)


def hacer_llave(par, color):
    """Llave grande de latón, colgada por la anilla: origen en lo alto del ojo."""
    ring(par, (0, 0, -0.14), 0.125, 0.036, brass(), rot=FRONT)
    cyl(par, (0, 0, -0.14), 0.082, 0.03, color, 0.008, FRONT, n=32)
    cyl(par, (0, 0, -0.29), 0.05, 0.05, brass(), 0.014, n=24)
    cyl(par, (0, 0, -0.46), 0.032, 0.38, brass(), 0.008, n=20)
    for z, w in ((-0.52, 0.12), (-0.61, 0.15)):
        box(par, (w / 2, 0, z), (w, 0.045, 0.055), brass(), 0.01)


def hacer_tablero(escena):
    """Tablero granate con marco de latón, fieltro, ocho placas con gancho y siete llaves.
    Devuelve el grupo, con el origen arriba, y las llaves."""
    g = group("Tablero", escena, (TX, MURO, TZ + LADO / 2))
    m = -LADO / 2
    box(g, (0, -0.045, m), (LADO, 0.09, LADO), GRANATE, 0.03)
    box(g, (0, -0.092, m), (LADO - 0.16, 0.014, LADO - 0.16), GRANATE_3, 0.005)
    for s in (-1, 1):
        box(g, (s * (LADO / 2 - 0.045), -0.095, m), (0.05, 0.04, LADO - 0.04), brass(), 0.014)
        box(g, (0, -0.095, m + s * (LADO / 2 - 0.045)), (LADO - 0.04, 0.04, 0.05), brass(), 0.014)
        for t in (-1, 1):
            cyl(g, (s * (LADO / 2 - 0.045), -0.122, m + t * (LADO / 2 - 0.045)), 0.05, 0.03, brass(rims),
                0.01, FRONT, n=24)
    llaves = []
    for i, (x, y, z) in enumerate(GANCHOS):
        x, z = x - TX, z - TZ - LADO / 2
        box(g, (x, -0.105, z + 0.02), (0.3, 0.02, 0.17), GRANATE_2, 0.008)
        cyl(g, (x, -0.17, z - 0.01), 0.022, 0.15, brass(rims), 0.006, FRONT, n=16)
        ball(g, (x, -0.25, z), 0.034, brass(rims), n=16)
        if i < 7:
            k = group("Llave", g, (x, y - MURO, z))
            hacer_llave(k, (CREMA, CELESTE, AMBAR, CREMA, CELESTE, CREMA, AMBAR)[i])
            llaves.append(k)
        else:  # la silueta de la que falta
            ring(g, (x, -0.1, z - 0.14), 0.12, 0.02, GRANATE_2, rot=FRONT)
            box(g, (x, -0.1, z - 0.46), (0.05, 0.012, 0.4), GRANATE_2, 0.004)
    return g, llaves


def hacer_puerta(escena):
    """Hoja blanca con dos cuarterones, bisagras, manilla y bocallave. Devuelve la hoja, con el eje en la bisagra."""
    g = group("Puerta", escena, (*BISAGRA, 0))
    x, z = -HOJA_A / 2, S + HOJA_H / 2 + 0.01
    box(g, (x, 0, z), (HOJA_A - 0.02, 0.07, HOJA_H - 0.02), BLANCO, 0.018)
    for lado in (-1, 1):
        for zc, h in ((S + 0.55, 0.72), (S + 1.62, 0.82)):
            box(g, (x + 0.04, lado * 0.036, zc), (0.6, 0.014, h), "#d8dcd8", 0.006)
            box(g, (x + 0.04, lado * 0.043, zc), (0.5, 0.016, h - 0.1), BLANCO, 0.007)
        box(g, (CERRO_X, lado * 0.042, CERRO_Z - 0.1), (0.15, 0.022, 0.44), brass(), 0.01)
        cyl(g, (CERRO_X, lado * 0.075, CERRO_Z - 0.22), 0.034, 0.07, brass(), 0.01, FRONT, n=20)
        box(g, (CERRO_X + 0.11, lado * 0.11, CERRO_Z - 0.22), (0.27, 0.035, 0.05), brass(), 0.014)
        cyl(g, (CERRO_X, lado * 0.056, CERRO_Z), 0.045, 0.02, ink, 0.005, FRONT, n=20)
    for h in (0.3, 1.08, 1.86):
        cyl(g, (0, -0.035, S + h), 0.032, 0.16, brass(), 0.008, n=16)
    return g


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


def hacer_maleta(par):
    """Maleta amarilla con costillas, cantoneras, asa extensible y ruedas. Origen en el eje de las ruedas."""
    box(par, (0, 0, 0.36), (0.3, 0.5, 0.66), AMARILLO, 0.07)
    for y in (-0.15, -0.05, 0.05, 0.15):
        for s in (-1, 1):
            box(par, (s * 0.152, y, 0.36), (0.024, 0.05, 0.54), AMARILLO_2, 0.01)
    box(par, (0, 0, 0.36), (0.026, 0.512, 0.67), CARA, 0.01)
    for s in (-1, 1):
        cyl(par, (0, s * 0.11, 0.82), 0.016, 0.34, brass(rims), 0.004, n=14)
        for x in (-0.09, 0.09):
            cyl(par, (x, s * 0.19, 0.0), 0.06, 0.05, ink, 0.014, FRONT, n=22)
    box(par, (0, 0, TIRADOR), (0.05, 0.27, 0.05), CARA, 0.018)
    box(par, (-0.02, -0.257, 0.44), (0.1, 0.012, 0.16), CREMA, 0.005)


def hacer_sombrero(par):
    """Sombrero de paja con cinta granate. Origen en el ala."""
    cyl(par, (0, 0, 0.012), 0.36, 0.026, PAJA, 0.008, n=48)
    ring(par, (0, 0, 0.012), 0.35, 0.017, PAJA_2)
    ring(par, (0, 0, 0.027), 0.28, 0.008, PAJA_2)
    cyl(par, (0, 0, 0.1), 0.215, 0.18, PAJA, 0.05, n=44, top=0.17)
    cyl(par, (0, 0, 0.05), 0.217, 0.06, GRANATE_2, 0.012, n=44, top=0.206)


def hacer_aspa(par):
    """Disco de veredicto: coral, con el aspa clara."""
    cyl(par, (0, 0.02, 0), 0.43, 0.06, PORCELANA, 0.02, FRONT, n=64)
    cyl(par, (0, -0.01, 0), 0.38, 0.06, lit(coral, 0.8), 0.015, FRONT, n=64)
    for a in (45, -45):
        box(par, (0, -0.05, 0), (0.46, 0.04, 0.095), PORCELANA, 0.018, (0, deg(a), 0))


def hacer_contexto(escena):
    """Banco con cojín bajo el tablero, aplique y planta en la esquina. Devuelve la mata."""
    b = group("Banco", escena, (-1.56, 0.68, S))
    box(b, (0, 0, 0.36), (1.2, 0.44, 0.06), MADERA, 0.02)
    box(b, (0, 0, 0.43), (1.12, 0.4, 0.1), GRANATE_2, 0.04)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(b, (sx * 0.52, sy * 0.15, 0.17), 0.03, 0.34, MADERA_3, 0.008, n=16)
    x = 0.07
    box(escena, (x, MURO - 0.02, 2.3), (0.13, 0.05, 0.26), brass(), 0.016)
    line(escena, [(x, MURO - 0.05, 2.26), (x, MURO - 0.18, 2.24), (x, MURO - 0.2, 2.36)], 0.018, brass(), soft=True)
    cyl(escena, (x, MURO - 0.2, 2.5), 0.14, 0.27, CREMA, 0.016, n=36, top=0.095)
    ball(escena, (x, MURO - 0.2, 2.4), 0.06, lit("#ffe6b0", 1.2), n=18)
    m = group("Planta", escena, (-2.42, 0.16, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, PORCELANA, 0.03, top=0.23)
    ring(m, (0, 0, 0.27), 0.206, 0.02, CELESTE)
    cyl(m, (0, 0, 0.365), 0.2, 0.02, MADERA_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 5, 1.2), (75, 14, 0.95), (150, 12, 1.05), (225, 15, 0.85),
                                            (290, 14, 0.95),
                                            (190, 28, 0.6))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_tablero(escena):
    """Las llaves tintinean en cadena con cada golpe; el tablero, solo cuando se cuelga la que falta."""
    tablero, llaves = hacer_tablero(escena)
    tiembla = serie(0.0, valores_sacude(33, 39, 1.8), valores_sacude(68, 73, 1.4))
    graba(tablero, "rotation_euler", lambda f: (0, deg(tiembla(f)), 0))
    for i, k in enumerate(llaves):
        r = (6 - i) % 3  # empiezan las más cercanas a la puerta
        mece = serie(0.0, valores_sacude(8 + r, 13 + r // 2, 9), valores_sacude(33, 39, 16 - 2 * r),
                     valores_sacude(49, 54, 7), valores_sacude(65 + r, 73, 20))
        graba(k, "rotation_euler", lambda f, m=mece: (0, deg(m(f)), 0))


def anima_puerta(escena):
    g = hacer_puerta(escena)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(PUERTA(f))))
    k = group("Llave de la puerta", escena)
    hacer_llave(k, CREMA)
    # Llavero de cuero, que siempre cuelga a plomo.
    c = group("Llavero", k, (0, -0.02, -0.25))
    ring(c, (0, 0, -0.03), 0.045, 0.012, brass(rims), rot=FRONT)
    box(c, (0, 0, -0.18), (0.13, 0.035, 0.22), AZUL, 0.03)
    cyl(c, (0, -0.02, -0.11), 0.022, 0.012, brass(), 0.004, FRONT, n=14)
    graba(k, "location", lambda f: llave(f)[0])
    graba(k, "rotation_euler", lambda f: tuple(deg(v) for v in llave(f)[1:]))
    graba(c, "rotation_euler", lambda f: (deg(-llave(f)[1]), deg(-1.5 * llave(max(1, f - 1))[2]), 0))


def anima_atril(escena, giro):
    atril = hacer_atril(escena, giro)
    cae = valores_cae(1, 11, (*ATRIL, REPISA + 1.1), (*ATRIL, REPISA))
    toca = golpe(1, 11)
    tiembla = serie(0.0, valores_sacude(toca, toca + 5, 5.0), valores_sacude(68, 73, 4.0))
    graba(atril, "rotation_euler", lambda f: (0, deg(tiembla(f)), deg(giro)))
    ve = group("Tablilla a la vista", escena)
    g = group("Tablilla", ve)
    hacer_tablilla(g)
    graba(g, "location", serie(cae[0][0][1], cae[0]))
    graba(g, "scale", serie((1.0,) * 3, cae[1]))
    vuelco = serie(-13.0, [(1, 0.0), (2, 0.0), (3, 6.0), (4, 5.0), (5, 0.0), (6, -7.0), (7, -13.0)])
    graba(g, "rotation_euler", lambda f: (deg(vuelco(f)), deg(tiembla(f)), deg(giro)))
    visible(ve, (2, 40))
    a = group("Aspa", escena, ASPA, (0, 0, deg(giro)))
    hacer_aspa(a)
    graba(a, "location", serie(ASPA, valores_gesto(66, 71, (*ATRIL, REPISA + 0.45), ASPA, 0, 0.08)))
    graba(a, "scale", serie((HIDE,) * 3, valores_gesto(66, 71, (0.2,) * 3, (1.0,) * 3, 0, 0.14)))


def anima_viaje(escena, cabeza):
    """El sombrero, en la mano y puesto, y la maleta."""
    ve = group("Sombrero en la mano", escena)
    g = group("Sombrero", ve, Z, Z, TALLA)
    hacer_sombrero(g)

    def tramo(f):
        return min(47, max(41, f))
    graba(g, "location", lambda f: COMPANERA.a_la_escena(_SOMBRERO(tramo(f)), tramo(f)))
    ladeo = pista((41, 62.0), (43, 70.0), (45, -20.0), (47, 0.0))
    graba(g, "rotation_euler", lambda f: (0, deg(ladeo(tramo(f))), deg(COMPANERA.rumbo(tramo(f)))))
    visible(ve, (41, 46))
    p = group("Sombrero puesto", cabeza, suma(SOMBRERO, (0, 0, -0.98)))
    hacer_sombrero(p)
    visible(p, (47, 74))

    ve = group("Maleta a la vista", escena)
    g = group("Maleta", ve)
    hacer_maleta(g)
    graba(g, "location", lambda f: (*SITIO_M(f), S + 0.06 + (0.03 if f in (56, 58, 60) else 0)))
    graba(g, "rotation_euler", lambda f: (0, deg(INCLINA_M(f)), 0))
    visible(ve, (41, 74))


def build(parent, cfg):
    base(parent, 3.0, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    cyl(escena, (0, 0, S - 0.006), 2.54, 0.012, CREMA, 0.004, n=112)
    cyl(escena, (-0.1, -0.75, S - 0.001), 1.6, 0.014, "#c98f8a", 0.005, n=96)
    ring(escena, (-0.1, -0.75, S + 0.005), 1.48, 0.014, CREMA)
    hacer_pared(escena)
    anima_tablero(escena)
    anima_puerta(escena)
    anima_atril(escena, giro)
    mata = hacer_contexto(escena)
    mece = serie(0.0, valores_sacude(8, 13, 7), valores_sacude(14, 20, 5), valores_sacude(33, 39, 7),
                 valores_sacude(47, 52, 6),
                 valores_sacude(59, 63, 10), valores_sacude(66, 73, 8))
    graba(mata, "rotation_euler", lambda f: (deg(mece(f) / 2), deg(mece(f)), 0))
    hacer_persona(escena, COMPANERO, BOTELLA, BOTELLA, "#332435", "#8f573c", vestir_companero)
    cabezas = []

    def viste(c, n):
        vestir_companera(c, n)
        cabezas.append(n)
    hacer_persona(escena, COMPANERA, BURDEOS, BURDEOS, PELO, PIEL, viste)
    anima_viaje(escena, cabezas[0])
    return dict(ACCIONES)
