"""Túnel dividido: un desvío de tren de juguete que manda cada vagón por su vía.

Tablero de madera clara. A la izquierda, la casa de barro y, delante, el portátil y los dos vagones: el azul (lo de la
organización) y el marfil, con una página web (el resto). En primer término, la palanca de la aguja, turquesa. De
la aguja salen dos vías: una se mete en el tubo cian y acaba en la sede, la torre violeta del fondo; la otra va a cielo
abierto hasta el globo de Internet, delante a la derecha. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  divide    1 la palanca se vuelca con rebote, la aguja cambia y el semáforo baja                 reposo 11-12
           13 el vagón azul entra en el tubo, el bulto lo recorre y la torre bota (22)            reposo 24-25
           26 el vagón marfil sale por la vía abierta y llega al globo, que gira (31)             reposo 35-36
  alivia   37 (corte: torre aplastada por cinco cajas, ojo abierto) las cajas saltan en cadena    reposo 50-51
           52 la torre se encoge, se estira entera y se asienta                                   reposo 58-59
           60 el ojo se vuelve hacia la vía abierta, el vagón marfil pasa y el párpado cae (65)   reposo 67-68
  cuela    69 (corte: vagones parados) el intruso llega andando por la vía abierta                reposo 79-80
           81 salta encima del portátil (golpe en 87), que tiembla                                reposo 90-91
           92 se asoma a la boca del tubo y mete el brazo; el bulto corre hasta la torre, el farol
              se agita y se pone coral (99)                                                       reposo 102-104

La escena está girada `ESC` grados, los de la cámara: en ella, x va a la derecha de la imagen e y, hacia el fondo.
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.45, 34, 24)
ACCIONES = dict(divide=[1, 36], alivia=[37, 68], cuela=[69, 104])
# La palanca antes de caer y pasada; el tubo hinchado; las cajas en lo alto; la torre estirada; el salto.
EXTREMOS = [4, 8, 19, 31, 40, 44, 55, 63, 74, 85, 95, 100]
LATE_ANCHORS = {"ojo": 37, "intruso": 89, "cuela": 97}

ANCHORS = {
    "aguja": (1.173, -2.0072, 0.77),  # el frente de la caja de la palanca (siempre)
    "casa": (-1.8891, -0.454, 2.07),  # el hastial, bajo el tejado (siempre)
    "sede": (0.6688, 1.1872, 1.82),  # el volante de la torre (siempre)
    "globo": (2.542, -0.2636, 1.43),  # la cara del globo (siempre)
    "directa": (1.5618, -0.5629, 0.55),  # la vía abierta, antes del globo (siempre)
    "ojo": (0.3003, 1.249, 2.975),  # el iris, sobre el tejado (37-68)
    "intruso": (-0.6343, -0.6691, 1.42),  # la cintura, de pie sobre el portátil (89-91)
    "divide": (-0.3547, -1.0836, 0.55),  # el corazón de la aguja (siempre)
    "alivia": (1.0247, 1.2447, 2.31),  # el borde del tejado, bajo las cajas (siempre)
    "cuela": (-0.0146, -0.5685, 0.85),  # la boca del tubo (siempre); con la mano dentro, 96-104
    "foco": (0.0, 0.0, 1.5),  # entre la aguja y la sede
}

S = 0.36  # la peana
T = 0.45  # la tapa del tablero, donde se apoya todo
FIN = ACCIONES["cuela"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

PINO, PINO_2, PINO_3, NOGAL = "#d9b384", "#c49a68", "#e8cba2", "#7d5233"
TURQUESA, TURQUESA_2 = "#1f8f8a", "#166663"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
MARFIL, BARRO, BARRO_2 = "#f1e7d0", "#b9603f", "#9a4d32"
TINTA, TINTA_2, SOMBRA = "#2f4f8f", "#4668ad", "#1c1f26"
CARBON, CARBON_2 = "#3a3f4a", "#555c6a"
GRAFITO, PIZARRA, PIZARRA_2 = "#4a4f5c", "#56607a", "#6f7a96"
VERDE, VERDE_2, PELO, PIEL = "#3f8f6c", "#5fae86", "#2b2330", "#be7556"
CIAN = "#12a9c4"

CASA, CASA_G = (-1.82, 1.2), 7.0
MESA, ALTO_MESA = (-1.32, 0.06), 0.36
TORRE, TORRE_G, ANCHO, FONDO, ALTO = (1.5, 1.14), -28.0, 1.2, 1.0, 1.96
TEJADO = ALTO + 0.145
GLOBO, RADIO = (2.08, -1.22), 0.5
PALANCA, BRAZO_PALANCA, TALLA = (-0.15, -2.12), 1.0, 1.2
DUENO = (-0.5, 0.86)
ANILLOS, RT = 9, 0.38


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t == 0 or t == 1:
        return b if t else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f < f1:
                return mezcla(a, b, (1 - cos(pi * (f - f0) / (f1 - f0))) / 2)
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def temblores(*golpes):
    """Función de la pose: sacudidas [(primera, última, grados)] que se apagan; cero fuera de ellas."""
    tabla = {}
    for a, b, grados in golpes:
        tabla.update(valores_sacude(a, b, grados))
    return lambda f: tabla.get(f, 0.0)


def en_torre(p):
    x, y = gira(p[:2], TORRE_G)
    return (TORRE[0] + x, TORRE[1] + y, *(T + z for z in p[2:]))


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


class Via:
    """Una vía hecha de rectas (dos puntos) y curvas (cuatro), recorrida por su longitud."""

    def __init__(self, *tramos):
        self.p, self.s = [tramos[0][0]], [0.0]
        for tramo in tramos:
            for q in [cubica(*tramo, i / 40) for i in range(1, 41)] if len(tramo) == 4 else tramo[1:]:
                a = self.p[-1]
                self.s.append(self.s[-1] + hypot(q[0] - a[0], q[1] - a[1]))
                self.p.append(q)
        self.largo = self.s[-1]

    def en(self, s):
        """(x, y) a la distancia `s` del principio."""
        s = max(0.0, min(self.largo, s))
        for a, b, p, q in zip(self.s, self.s[1:], self.p, self.p[1:]):
            if s <= b:
                return mezcla(p, q, (s - a) / (b - a))
        return self.p[-1]

    def rumbo(self, s, paso=0.14):
        """Grados del eje x a la marcha, medidos entre los dos ejes de un vagón."""
        a, b = self.en(s - paso), self.en(s + paso)
        return degrees(atan2(b[1] - a[1], b[0] - a[0]))

    def cerca(self, x):
        """Distancia recorrida al pasar por esa x (las dos vías avanzan siempre hacia la derecha)."""
        for a, b, p, q in zip(self.s, self.s[1:], self.p, self.p[1:]):
            if q[0] >= x:
                return a + (b - a) * (x - p[0]) / (q[0] - p[0])
        return self.largo


# La aguja está en `P`. La vía del tubo sube hacia la torre; la abierta baja hacia el globo.
SALE, P = (-2.72, -0.7), (-1.0, -0.7)
ENTRADA = en_torre((-0.12, -FONDO / 2 - 0.1))
_n = gira((0, 1), TORRE_G)
TUNEL = Via((SALE, P), (P, (-0.5, -0.62), (ENTRADA[0] - 0.72 * _n[0], ENTRADA[1] - 0.72 * _n[1]), ENTRADA))
ABIERTA = Via((SALE, P), (P, (-0.6, -0.75), (-0.5, -1.36), (0.15, -1.36)), ((0.15, -1.36), (1.68, -1.3)))
S_BOCA = TUNEL.cerca(-0.33)
BOCA = TUNEL.en(S_BOCA)
S_AGUJA = TUNEL.cerca(P[0])
PASO = (TUNEL.largo - S_BOCA) / ANILLOS

# Los vagones, por la distancia de su centro al principio de la vía.
AZUL_0, MARFIL_0 = 1.3, 0.45
MARFIL_1 = ABIERTA.cerca(1.12)
DENTRO = S_BOCA + 0.5
AZUL = pista((13, AZUL_0), (14, AZUL_0 - 0.09), (15, AZUL_0 + 0.05), (19, DENTRO))
MARFIL_S = pista((26, MARFIL_0), (27, MARFIL_0 - 0.09), (28, MARFIL_0 + 0.12), (31, MARFIL_1 + 0.03),
                 (32, MARFIL_1 - 0.07), (33, MARFIL_1), (36, MARFIL_1), (37, MARFIL_0), (59, MARFIL_0),
                 (60, MARFIL_0 - 0.08), (64, MARFIL_1 + 0.03), (65, MARFIL_1), (68, MARFIL_1), (69, MARFIL_0))
VAIVEN = temblores((7, 11, 5.0), (86, 90, 6.0))

# La palanca y la aguja.
VUELCO = pista((1, -36.0), (4, -46.0), (8, 44.0), (10, 31.0), (11, 36.0), (26, 36.0), (28, 20.0), (30, 40.0),
               (31, 36.0))
R_TUBO, R_ABIERTA = 13.0, -13.0
LENGUA = pista((1, R_ABIERTA), (5, R_ABIERTA), (8, R_TUBO + 3), (10, R_TUBO), (26, R_TUBO), (28, R_ABIERTA - 2),
               (29, R_ABIERTA))


# El semáforo del fondo: baja cuando la aguja reparte y se levanta de golpe cuando alguien se cuela.
SEMAFORO = pista((1, 0.0), (5, 0.0), (6, -8.0), (9, 58.0), (10, 48.0), (11, 50.0), (26, 50.0), (28, 36.0),
                 (30, 54.0), (31, 50.0), (53, 50.0), (55, 30.0), (57, 53.0), (58, 50.0), (59, 50.0), (61, 38.0),
                 (63, 52.0), (64, 50.0), (86, 50.0), (88, 34.0), (89, 54.0), (90, 50.0), (98, 50.0), (100, -12.0),
                 (101, 4.0), (102, 0.0))


def bulto(i, f):
    """Lo que engorda el anillo `i` cuando algo pasa por dentro del tubo."""
    total = 0.0
    for sale, dura in ((17, 6), (95, 5)):
        frente = (f - sale) / dura * (ANILLOS + 1.5) - 0.5
        total = max(total, 1 - abs(frente - i) / 1.7)
    return max(0.0, total)


def recibe(a, fuerza=0.09):
    return ((a, 1.0), (a + 1, 1 - fuerza), (a + 2, 1 + fuerza * 0.7), (a + 3, 1.0))


# La torre: el golpe al llegar algo, el peso de las cajas y el estirón.
TORRE_K = pista(*recibe(21), (36, 1.0), (37, 0.86), (38, 0.84), (39, 0.88), (40, 0.855), (41, 0.88), (42, 0.87),
                (43, 0.9), (44, 0.885), (46, 0.92), (48, 0.91), (51, 0.91), (53, 0.8), (55, 1.075), (57, 0.97),
                (58, 1.0), *recibe(98))


def ensancha(k):
    return 1.4 - 0.4 * k, 1.4 - 0.4 * k, k


VOLANTE = pista((19, 0.0), (24, 200.0), (36, 200.0), (37, 0.0), (51, 0.0), (53, -14.0), (57, 130.0), (58, 120.0),
                (68, 120.0), (69, 0.0), (97, 0.0), (101, -170.0), (102, -160.0))
FAROL = temblores((20, 24, 7.0), (53, 58, 6.0), (98, 102, 26.0))

# Las cajas: dos abajo, dos encima y una arriba. Salta primero la de arriba y todas caen junto a la vía abierta.
CAJA, VUELO = 0.3, 5
PILA = ((0.17, 0, 5), (0.47, 0, -4), (0.18, 1, -7), (0.47, 1, 6), (0.32, 2, 12))
SUELTAS = (43, 42, 41, 40, 38)
_c = (0.8, -0.62)
MONTON = tuple((_c[0] + a * 0.35, _c[1] + a * 0.1, T + k * CAJA)
               for a, k in ((0.5, 1), (1.5, 1), (0, 0), (2, 0), (1, 0)))


def en_pila(i, f):
    x, piso, _ = PILA[i]
    return (*en_torre((x, -0.24)), T + TEJADO * TORRE_K(f) + 0.004 + piso * CAJA)


SALTOS = tuple(dict(valores_lanza(a, a + VUELO, en_pila(i, a), MONTON[i], 0.95)) for i, a in enumerate(SUELTAS))


def caja(i, f):
    """(sitio, giro, forma) de la caja `i`."""
    a, b = SUELTAS[i], SUELTAS[i] + VUELO
    t = max(0.0, min(1.0, (f - a) / VUELO))
    sitio = en_pila(i, f) if f <= a else SALTOS[i].get(f, MONTON[i])
    k = {b: 0.82, b + 1: 1.05}.get(f, 1.0)
    vuelta = mezcla(TORRE_G + PILA[i][2], 16.0 + 6 * (i - 2), t)
    return sitio, (0.0, deg(-34 * sin(pi * t)), deg(vuelta)), ensancha(k)


# El ojo: a dónde mira (giro sobre z en la escena, cabeceo) y cuánto baja el párpado.
MIRADA = pista((37, (22.0, -14.0)), (39, (30.0, -20.0)), (43, (14.0, 4.0)), (48, (10.0, 24.0)), (51, (10.0, 24.0)),
               (55, (24.0, -16.0)), (58, (30.0, 0.0)), (59, (30.0, 0.0)), (60, (35.0, -5.0)), (63, (-28.0, 24.0)),
               (66, (-18.0, -18.0)))
PARPADO = pista((37, 0.0), (44, 0.0), (45, 34.0), (47, 0.0), (61, 0.0), (62, -8.0), (65, 90.0), (66, 82.0))

# El intruso. Camina por la vía abierta, salta al portátil y se inclina hacia la boca del tubo.
ESCALA = 0.8
TECLADO = T + ALTO_MESA + 0.076
S_VIENE, S_LLEGA = ABIERTA.cerca(1.42), ABIERTA.cerca(-0.4)
PISA, POSADO = (*ABIERTA.en(S_LLEGA), T + 0.04), (-0.98, -0.08, TECLADO)
BRINCO = dict(valores_lanza(83, 87, PISA, POSADO, 0.42))
ANDA = pista((70, S_VIENE), (78, S_LLEGA))
HACIA_BOCA = 39.0  # mira a un punto delante de la boca, para que el brazo entre de frente
RUMBO = pista((69, -90.0), (74, -90.0), (76, -66.0), (77, -100.0), (79, -152.0), (81, -152.0), (87, -40.0),
              (89, 6.0), (91, 6.0), (94, HACIA_BOCA))
INCLINA = pista((69, 0.0), (70, -7.0), (72, 12.0), (77, 12.0), (78, -8.0), (79, 0.0), (81, 0.0), (82, 34.0), (84, -8.0),
                (87, 30.0), (89, 0.0), (91, 0.0), (92, -14.0), (95, 76.0), (97, 68.0))
AGACHA = pista((81, 1.0), (82, 0.82), (84, 1.08), (87, 0.82), (88, 1.05), (89, 1.0), (91, 1.0),
               (92, 1.04), (95, 0.82), (97, 0.86))
CABEZA = pista((69, (0, 0)), (77, (0, 0)), (79, (-10, 26)), (81, (-10, 26)), (83, (0, 0)), (87, (14, 0)),
               (90, (0, 32)), (91, (0, 32)), (93, (0, 0)), (96, (-46, 0)))
CADERA = 0.46
HOMBRO, BRAZO = (0.23, -0.02, 0.86 - CADERA), 0.43  # medidos desde la cadera


def pasos(f):
    return 28 * sin(pi * (f - 70) / 2) * min(1, (f - 70), (78 - f)) if 70 < f < 78 else 0.0


def sitio_intruso(f):
    if f <= 81:
        return (*ABIERTA.en(ANDA(f)), T + 0.04 + 0.05 * abs(sin(pi * (f - 70) / 2)) * (70 < f < 78))
    return BRINCO.get(f, POSADO if f > 87 else PISA)


def al_tronco(p, f):
    """Un punto de la escena, medido en el tronco del intruso (sin escalar)."""
    d = tuple((a - b) / ESCALA for a, b in zip(p, sitio_intruso(f)))
    x, y = gira(d[:2], -RUMBO(f))
    return (x, *gira((y, d[2] / AGACHA(f) - CADERA), -INCLINA(f)))


def a_la_escena(p, f):
    y, z = gira(p[1:], INCLINA(f))
    return suma((*(ESCALA * v for v in gira((p[0], y), RUMBO(f))), ESCALA * AGACHA(f) * (z + CADERA)), sitio_intruso(f))


METE = (*TUNEL.en(S_BOCA + 0.05), T + 0.48)
ESTIRA = pista((92, 0.0), (93, -0.25), (96, 1.0))
ABRE = pista((81, 0.0), (82, -0.3), (84, 1.0), (88, 0.75), (90, 0.0))


def mano(lado, f):
    """Dónde va la mano del intruso, medida en su tronco."""
    p = (lado * 0.32, -0.1 + lado * 0.2 * sin(deg(pasos(f)) * 1.8), 0.0)
    p = mezcla(p, (lado * 0.6, -0.12, 0.6), max(0.0, ABRE(f)))
    e = ESTIRA(f)
    if lado < 0:  # el otro brazo se echa atrás, para no caerse
        return mezcla(p, (-0.42, 0.34, 0.3), max(0.0, e))
    return mezcla(p, al_tronco(METE, f), e) if e > 0 else suma(p, (0, -0.8 * e, -0.6 * e))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def brazo(lado, f):
    d = tuple(q - h for q, h in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, hypot(*d) / BRAZO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        aguja=(PALANCA[0], PALANCA[1] - 0.2, T + 0.32),
        casa=(CASA[0], CASA[1] - 0.52, T + 1.62),
        sede=en_torre((0.0, -FONDO / 2 - 0.1, 1.37)),
        globo=(GLOBO[0] - 0.12, GLOBO[1] - 0.42, T + 0.98),
        directa=(0.98, -1.34, T + 0.1),
        ojo=en_torre((-0.36, -0.5, TEJADO + 0.42)),
        intruso=(POSADO[0] + 0.08, POSADO[1] - 0.12, 1.42),
        divide=(P[0] + 0.1, P[1], T + 0.1),
        alivia=en_torre((0.36, -FONDO / 2 - 0.08, ALTO - 0.1)),
        cuela=(BOCA[0], BOCA[1], T + 0.4),
        foco=(0.0, 0.0, 1.5),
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
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_tablero(e):
    """El tablero redondo de pino, con sus tablas, el canto turquesa y manchas de fieltro verde."""
    cyl(e, (0, 0, S + 0.043), 2.86, 0.086, PINO, 0.02, n=112)
    ring(e, (0, 0, S + 0.045), 2.868, 0.022, TURQUESA)
    for k in range(-5, 6):  # juntas entre tablas
        y = k * 0.5
        box(e, (0, y, T - 0.003), (2 * (2.8 ** 2 - y * y) ** 0.5, 0.014, 0.008), PINO_2, 0.002)
    for x, y, r in ((-1.75, 1.28, 0.98), (0.42, 1.62, 0.72), (1.35, -2.02, 0.42), (-1.55, -1.72, 0.5)):
        cyl(e, (x, y, T + 0.004), r, 0.016, VERDE_2, 0.005, n=64)


def hacer_via(e, via, a, b):
    """Traviesas de nogal y dos carriles de acero entre las distancias `a` y `b`."""
    n = max(2, round((b - a) / 0.19))
    alza = 0.003 if via is ABIERTA else 0  # donde las ramas se cruzan, las traviesas no quedan enrasadas
    for i in range(n):
        s = a + (b - a) * (i + 0.5) / n
        box(e, (*via.en(s), T + 0.02 + alza), (0.085, 0.5, 0.032), NOGAL, 0.01, (0, 0, deg(via.rumbo(s))))
    m = max(2, round((b - a) / 0.09))
    for lado in (-1, 1):
        carril = []
        for i in range(m + 1):
            s = a + (b - a) * i / m
            carril.append((*suma(via.en(s), gira((0, lado * 0.15), via.rumbo(s, 0.03))), T + 0.052))
        line(e, carril, 0.019, brass(rims))


def hacer_vias(e):
    """La salida, las dos ramas y el tope del final. Devuelve la lengua turquesa de la aguja."""
    hacer_via(e, TUNEL, 0.0, S_AGUJA)
    hacer_via(e, TUNEL, S_AGUJA + 0.3, S_BOCA + 0.04)
    hacer_via(e, ABIERTA, S_AGUJA + 0.3, ABIERTA.largo)
    cyl(e, (P[0] + 0.14, P[1], T + 0.016), 0.36, 0.034, TURQUESA_2, 0.01, n=48)
    ring(e, (P[0] + 0.14, P[1], T + 0.034), 0.33, 0.012, brass())
    lengua = group("Lengua", e, (P[0] - 0.12, P[1], T + 0.052))
    for s in (-1, 1):
        box(lengua, (0.27, s * 0.15, 0), (0.56, 0.05, 0.05), lit(TURQUESA, 0.35), 0.014)
    box(lengua, (0.3, 0, -0.004), (0.06, 0.34, 0.03), brass(), 0.01)
    x, y = SALE  # tope de la salida
    for s in (-1, 1):
        box(e, (x - 0.03, y + s * 0.15, T + 0.13), (0.07, 0.07, 0.26), NOGAL, 0.014)
    box(e, (x - 0.02, y, T + 0.26), (0.09, 0.46, 0.09), TURQUESA, 0.02)
    return lengua


def hacer_palanca(e):
    """La palanca de la aguja: caja turquesa, sector de latón con topes y un pomo enorme. Devuelve lo que se vuelca."""
    g = group("Palanca de la aguja", e, (*PALANCA, T), Z, TALLA)
    box(g, (0, 0, 0.03), (1.02, 0.52, 0.06), NOGAL, 0.02)
    box(g, (0, 0, 0.15), (0.78, 0.36, 0.2), TURQUESA, 0.04)
    box(g, (0, -0.184, 0.15), (0.62, 0.012, 0.1), TURQUESA_2, 0.004)
    for s in (-1, 1):
        cyl(g, (s * 0.445, -0.19, 0.066), 0.032, 0.02, brass(), 0.006, n=16)
        ring(g, (0, s * 0.1, 0.24), 0.44, 0.024, brass(), a0=deg(28), a1=deg(152), rot=FRONT)
        cyl(g, (s * 0.39, 0, 0.45), 0.034, 0.26, NOGAL, 0.01, FRONT, n=16)
    v = group("Vástago", g, (0, 0, 0.24))
    cyl(v, Z, 0.09, 0.3, brass(), 0.02, FRONT, n=28)
    cyl(v, (0, 0, 0.44), 0.075, 0.86, PORCELANA, 0.015, n=28, top=0.058)
    cyl(v, (0, 0, 0.34), 0.088, 0.06, TURQUESA, 0.012, n=24)
    cyl(v, (0, 0, BRAZO_PALANCA - 0.19), 0.095, 0.07, brass(), 0.016, n=28)
    ball(v, (0, 0, BRAZO_PALANCA), (0.19, 0.19, 0.19), lit(TURQUESA, 0.25), n=36)
    # La barra que tira de la aguja, por debajo de los carriles.
    a, b = (PALANCA[0] - 0.2, PALANCA[1] + 0.2), (P[0] + 0.2, P[1] - 0.3)
    d = (b[0] - a[0], b[1] - a[1])
    medio = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, T + 0.017)
    box(e, medio, (hypot(*d), 0.05, 0.03), brass(), 0.006, (0, 0, atan2(d[1], d[0])))
    return v


def hacer_vagon(e, nombre):
    """Bastidor común: dos ejes con ruedas grandes, topes y enganches. Devuelve el sitio y la caja que se mece."""
    v = group(nombre, e)
    for x in (-0.24, 0.24):
        cyl(v, (x, 0, 0.09), 0.02, 0.4, brass(rims), 0.004, FRONT, n=12)
        for s in (-1, 1):
            cyl(v, (x, s * 0.165, 0.09), 0.088, 0.045, SOMBRA, 0.012, FRONT, n=28)
            cyl(v, (x, s * 0.192, 0.09), 0.045, 0.016, brass(), 0.004, FRONT, n=18)
    c = group("Caja", v, (0, 0, 0.13))
    box(c, (0, 0, 0.03), (0.78, 0.36, 0.055), CARA, 0.016)
    for s in (-1, 1):
        cyl(c, (s * 0.4, 0, 0.03), 0.04, 0.05, brass(), 0.01, (0, pi / 2, 0), n=16)
    return v, c


def hacer_azul(e):
    """El vagón de la organización: cerrado, con techo curvo, flejes de latón y una carpeta en relieve."""
    v, c = hacer_vagon(e, "Vagón azul")
    box(c, (0, 0, 0.235), (0.74, 0.4, 0.35), TINTA, 0.035)
    box(c, (0, 0, 0.42), (0.78, 0.36, 0.055), TINTA_2, 0.024)
    for x in (-0.3, 0.3):
        box(c, (x, 0, 0.235), (0.035, 0.412, 0.356), brass(), 0.01)
    box(c, (0, -0.206, 0.22), (0.38, 0.02, 0.23), MARFIL, 0.008)
    box(c, (-0.11, -0.206, 0.345), (0.15, 0.018, 0.045), MARFIL, 0.008)
    box(c, (0, -0.219, 0.265), (0.28, 0.01, 0.03), TINTA_2, 0.003)
    box(c, (-0.05, -0.219, 0.2), (0.18, 0.01, 0.03), TINTA_2, 0.003)
    return v, c


def hacer_marfil(e):
    """El vagón del resto: plataforma que lleva de pie una página web."""
    v, c = hacer_vagon(e, "Vagón marfil")
    box(c, (0, 0, 0.085), (0.76, 0.42, 0.06), MARFIL, 0.018)
    for s in (-1, 1):
        box(c, (s * 0.35, 0, 0.17), (0.05, 0.3, 0.12), PINO_2, 0.014)
    p = group("Página", c, (0, 0, 0.115))
    box(p, (0, 0, 0.26), (0.64, 0.06, 0.52), MARFIL, 0.02)
    box(p, (0, -0.032, 0.465), (0.6, 0.016, 0.085), CELESTE, 0.006)
    for k in range(3):
        cyl(p, (-0.25 + k * 0.06, -0.042, 0.465), 0.018, 0.012, PORCELANA, 0.003, FRONT, n=14)
    box(p, (0.15, -0.032, 0.25), (0.25, 0.014, 0.27), "#9fd2c8", 0.006)
    for k, w in enumerate((0.26, 0.2, 0.24)):
        box(p, (-0.28 + w / 2, -0.032, 0.35 - k * 0.095), (w, 0.014, 0.05), PIZARRA, 0.005)
    return v, c


def hacer_casa(e):
    """La casa marfil con tejado de barro a dos aguas, puerta, ventana redonda, chimenea y ventana con luz."""
    c, alto, pico = group("Casa", e, (*CASA, T), (0, 0, deg(CASA_G))), 1.3, 1.94
    box(c, (0, 0, 0.05), (1.4, 1.04, 0.1), BARRO_2, 0.02)
    box(c, (0, 0, alto / 2 + 0.02), (1.28, 0.92, alto), MARFIL, 0.03)
    box(c, (0, 0, alto), (0.9, 0.91, 0.9), MARFIL, 0.02, (0, deg(45), 0))
    box(c, (0, -0.466, alto + 0.01), (1.3, 0.03, 0.07), NOGAL, 0.01)
    for s in (-1, 1):
        f = group("Faldón", c, (0, 0, pico + 0.075), (0, s * deg(45), 0))
        box(f, (s * 0.53, 0, -0.045), (1.08, 1.12, 0.08), BARRO_2, 0.02)
        for k in range(4):  # hiladas de tejas, cada una montada en la siguiente
            box(f, (s * (0.17 + 0.25 * k), 0, 0.012), (0.29, 1.16, 0.05), BARRO, 0.02, (0, s * deg(5), 0))
    cyl(c, (0, 0, pico + 0.1), 0.065, 1.18, BARRO_2, 0.02, FRONT, n=24)
    box(c, (0.36, 0.2, 1.95), (0.22, 0.22, 0.52), MARFIL, 0.02)
    box(c, (0.36, 0.2, 2.22), (0.28, 0.28, 0.07), BARRO, 0.018)
    cyl(c, (0, -0.468, 1.5), 0.17, 0.03, NOGAL, 0.008, FRONT, n=36)
    cyl(c, (0, -0.484, 1.5), 0.13, 0.02, lit("#ffdf9a", 0.8), 0.005, FRONT, n=32)
    for r in (0, pi / 2):
        box(c, (0, -0.497, 1.5), (0.26, 0.014, 0.022), NOGAL, 0.004, (0, r, 0))
    box(c, (-0.36, -0.468, 0.5), (0.4, 0.04, 0.8), NOGAL, 0.014)
    box(c, (-0.36, -0.49, 0.5), (0.31, 0.02, 0.7), TURQUESA, 0.01)
    ball(c, (-0.25, -0.51, 0.48), 0.026, brass(), n=14)
    box(c, (-0.36, -0.6, 0.05), (0.5, 0.2, 0.09), PINO_2, 0.02)
    box(c, (0.26, -0.468, 0.92), (0.46, 0.036, 0.42), NOGAL, 0.012)
    for s in (-1, 1):
        box(c, (0.26 + s * 0.1, -0.488, 0.92), (0.17, 0.016, 0.34), lit("#ffdf9a", 0.8), 0.006)
    return c


def hacer_portatil(e):
    """La mesa baja y el portátil grande. Devuelve lo que tiembla y la tapa."""
    m = group("Mesa", e, (*MESA, T))
    box(m, (0, 0, ALTO_MESA - 0.025), (1.04, 0.62, 0.05), PINO_3, 0.018)
    for x in (-0.45, 0.45):
        for y in (-0.24, 0.24):
            box(m, (x, y, ALTO_MESA / 2 - 0.024), (0.07, 0.07, ALTO_MESA - 0.05), NOGAL, 0.014)
    p = group("Portátil", m, (0.03, -0.02, ALTO_MESA + 0.002))
    box(p, (0, 0, 0.028), (0.92, 0.52, 0.05), GRAFITO, 0.018)
    box(p, (0, 0.05, 0.054), (0.82, 0.26, 0.008), SOMBRA, 0.003)
    for j in range(2):
        for k in range(5):
            box(p, (-0.32 + k * 0.16, -0.01 + j * 0.115, 0.063), (0.135, 0.09, 0.014), NIEBLA, 0.006)
    box(p, (0, -0.17, 0.055), (0.24, 0.1, 0.008), CARBON_2, 0.003)
    t = group("Tapa", p, (0, 0.24, 0.055))
    box(t, (0, 0, 0.3), (0.92, 0.035, 0.58), GRAFITO, 0.018)
    box(t, (0, -0.02, 0.305), (0.83, 0.012, 0.48), lit(CELESTE, 0.5), 0.004)
    box(t, (-0.12, -0.029, 0.46), (0.5, 0.01, 0.05), PORCELANA, 0.004)
    for k, w in enumerate((0.3, 0.22)):
        box(t, (-0.37 + w / 2, -0.029, 0.36 - k * 0.09), (w, 0.01, 0.04), PORCELANA, 0.004)
    return p, t


def hacer_tubo(e):
    """El tubo cian, de la boca a la torre, y su boca de latón. Devuelve [(anillo, sitio)]."""
    anillos = []
    for i in range(ANILLOS):
        a, b = TUNEL.en(S_BOCA + i * PASO), TUNEL.en(S_BOCA + (i + 1) * PASO)
        d = hypot(b[0] - a[0], b[1] - a[1])
        sitio = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, T + RT + 0.012)
        g = group("Anillo del tubo", e, sitio, (0, pi / 2, atan2(b[1] - a[1], b[0] - a[0])))
        cyl(g, Z, RT, round(d + 0.06, 3), CIAN, 0.03, n=48)
        cyl(g, (0, 0, -d / 2 + (0.05 if i == 0 else 0)), RT + 0.032, 0.07, PORCELANA if i % 3 else brass(), 0.02, n=48)
        anillos.append((g, sitio))
    g = group("Boca del tubo", e, (*BOCA, T + RT + 0.012), (0, pi / 2, deg(TUNEL.rumbo(S_BOCA, 0.06))))
    cyl(g, (0, 0, -0.044), RT - 0.03, 0.02, SOMBRA, 0.005, n=48)
    ring(g, (0, 0, -0.05), RT + 0.005, 0.045, brass())
    ring(g, (0, 0, -0.057), RT - 0.09, 0.012, lit(co, 0.9))
    return anillos


def hacer_torre(e):
    """La sede: la pasarela violeta, con embudo, volante, puerta y farol. Devuelve las piezas que se mueven."""
    t, y = group("Sede", e, (*TORRE, T), (0, 0, deg(TORRE_G))), -FONDO / 2
    box(t, (0, 0, 0.07), (ANCHO + 0.18, FONDO + 0.18, 0.14), VIOLETA_3, 0.03)
    box(t, (0, 0, ALTO / 2 + 0.01), (ANCHO, FONDO, ALTO), VIOLETA, 0.06)
    for z in (0.92, ALTO - 0.14):
        box(t, (0, 0, z), (ANCHO + 0.05, FONDO + 0.05, 0.065), VIOLETA_2, 0.018)
    box(t, (0, 0, ALTO + 0.065), (ANCHO + 0.2, FONDO + 0.2, 0.13), PORCELANA, 0.035)
    box(t, (0, 0, ALTO + 0.136), (ANCHO + 0.04, FONDO + 0.04, 0.018), VIOLETA_2, 0.006)
    for x in (-0.51, 0.51):
        for z in (0.22, 1.06):
            cyl(t, (x, y - 0.006, z), 0.03, 0.02, brass(), 0.006, FRONT, n=14)
    # Embudo del tubo y volante en la cara de delante.
    cyl(t, (-0.12, y - 0.034, RT + 0.012), RT + 0.05, 0.12, brass(), 0.014, FRONT, n=48, top=RT + 0.1)
    cyl(t, (0, y - 0.03, 1.37), 0.09, 0.08, VIOLETA_3, 0.012, FRONT, n=24)
    v = group("Volante", t, (0, y - 0.1, 1.37))
    ring(v, Z, 0.27, 0.038, brass(), rot=FRONT)
    for k in range(3):
        box(v, Z, (0.52, 0.03, 0.045), brass(), 0.01, (0, k * pi / 3, 0))
    cyl(v, (0, -0.03, 0), 0.065, 0.05, brass("#b5792f"), 0.012, FRONT, n=24)
    # Cara derecha: puerta con marquesina y dos ventanas.
    x = ANCHO / 2
    box(t, (x + 0.004, 0, 0.44), (0.03, 0.42, 0.62), PORCELANA, 0.01)
    box(t, (x + 0.018, 0, 0.43), (0.02, 0.32, 0.56), CARA, 0.006)
    box(t, (x + 0.1, 0, 0.81), (0.24, 0.52, 0.05), brass(), 0.014)
    for s in (-1, 1):
        box(t, (x + 0.004, s * 0.2, 1.38), (0.03, 0.22, 0.36), VIOLETA_3, 0.01)
        box(t, (x + 0.018, s * 0.2, 1.38), (0.02, 0.15, 0.29), lit("#ffdf9a", 0.7), 0.006)
    # Farol sobre un torreón, al fondo del tejado.
    cyl(t, (0.3, 0.2, TEJADO + 0.13), 0.17, 0.26, VIOLETA, 0.02, n=36)
    cyl(t, (0.3, 0.2, TEJADO + 0.27), 0.2, 0.05, brass(), 0.014, n=36)
    f = group("Farol", t, (0.3, 0.2, TEJADO + 0.29))
    cyl(f, (0, 0, 0.15), 0.13, 0.26, NIEBLA, 0.02, n=36)
    luces = []
    for nombre, color in (("menta", lit(mint, 1.7)), ("coral", lit(coral, 1.8))):
        g = group("Luz " + nombre, f, (0, 0, 0.15))
        cyl(g, Z, 0.15, 0.25, color, 0.02, n=36)
        luces.append(g)
    for k in range(4):
        cyl(f, (0.156 * cos(k * pi / 2 + 0.6), 0.156 * sin(k * pi / 2 + 0.6), 0.15), 0.014, 0.28, brass(), 0.003, n=10)
    cyl(f, (0, 0, 0.345), 0.21, 0.13, brass(), 0.012, n=36, top=0.05)
    ball(f, (0, 0, 0.43), 0.042, brass(), n=16)
    return t, v, f, luces


def hacer_ojo(t):
    """El ojo de la sede: globo marfil en una horquilla de latón y un párpado de costillas que gira. Mira a -y."""
    g = group("Ojo", t, (-0.36, -0.15, TEJADO))
    cyl(g, (0, 0, 0.04), 0.13, 0.08, brass(), 0.016, n=32)
    n = group("Mirada", g, (0, 0, 0.43))
    r = 0.29
    ball(n, Z, (r, r, r), PORCELANA, n=40)
    for y, a, c in ((-0.235, 0.17, TURQUESA), (-0.264, 0.12, lit(CIAN, 0.4)), (-0.281, 0.07, ink)):
        cyl(n, (0, y, 0), a, 0.05, c, 0.012, FRONT, n=36)
    ball(n, (0.045, -0.306, 0.05), (0.028, 0.014, 0.028), PORCELANA, n=14)
    for s in (-1, 1):
        cyl(n, (s * (r + 0.05), 0, 0), 0.06, 0.05, brass("#b5792f"), 0.012, (0, pi / 2, 0), n=20)
    p, r = group("Párpado", n), r + 0.036
    for padre, angulos, color in ((p, range(52, 218, 15), brass()), (n, (-47, -61, -75, -89), brass("#b5792f"))):
        for a in angulos:  # costillas de comisura a comisura
            arco = [(-r * cos(pi * j / 24), r * sin(pi * j / 24)) for j in range(25)]
            line(padre, [(x, -h * cos(deg(a)), h * sin(deg(a))) for x, h in arco], 0.056 if a == 52 else 0.05,
                 VIOLETA_3 if a == 52 else color)  # el borde del párpado, oscuro: cerrado, dibuja la pestaña
    return g, n, p


def hacer_caja(e):
    g = group("Caja marfil", e)
    box(g, (0, 0, CAJA / 2), (CAJA - 0.01, CAJA - 0.01, CAJA - 0.006), MARFIL, 0.022)
    box(g, (0, 0, CAJA / 2), (0.05, CAJA - 0.002, CAJA + 0.002), CELESTE, 0.004)
    box(g, (0.085, -CAJA / 2 + 0.002, 0.09), (0.08, 0.01, 0.06), PIZARRA, 0.003)
    return g


def hacer_globo(e):
    """Internet: globo pizarra con meridianos de latón, sobre un pie torneado. Devuelve la bola, que gira."""
    g = group("Globo", e, (*GLOBO, T))
    cyl(g, (0, 0, 0.035), 0.32, 0.07, NOGAL, 0.018, n=48)
    cyl(g, (0, 0, 0.1), 0.24, 0.07, brass(), 0.016, n=48, top=0.16)
    cyl(g, (0, 0, 0.22), 0.06, 0.2, brass(), 0.012, n=24)
    cyl(g, (0, 0, 0.32), 0.11, 0.05, brass("#b5792f"), 0.012, n=28, top=0.15)
    b = group("Bola", group("Eje", g, (0, 0, 0.84), (deg(8), deg(-14), 0)))
    ball(b, Z, (RADIO, RADIO, RADIO), PIZARRA, n=48)
    for k in range(2):
        ring(b, Z, RADIO + 0.003, 0.022, brass(), rot=(pi / 2, 0, k * pi / 2))
    for z in (-0.24, 0.0, 0.24):
        ring(b, (0, 0, z), (RADIO ** 2 - z * z) ** 0.5 + 0.002, 0.012, PIZARRA_2)
    for k in range(5):  # puntos de luz, para que se note el giro
        a, h = k * 2.4, 0.28 * sin(k * 1.9)
        q = (RADIO ** 2 - h * h) ** 0.5
        ball(b, (q * cos(a), q * sin(a), h), 0.045, lit(co, 0.9), n=14)
    for s in (-1, 1):
        cyl(b, (0, 0, s * (RADIO + 0.02)), 0.05, 0.06, brass(), 0.012, n=20)
    return b


def hacer_figura(e, nombre, escala, ropa, pierna, zapato, manos):
    """Cuerpo articulado de pie, mirando a -y. Devuelve soporte, cuerpo, piernas, tronco, brazos y cabeza."""
    raiz = group(nombre, e)
    c = group("Cuerpo", raiz, Z, Z, escala)
    t = group("Tronco", c, (0, 0, CADERA))
    piernas, brazos = [], []
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pierna, 0.04, n=28, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), zapato, 0.035)
        piernas.append(p)
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, ropa, n=18)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, ropa, 0.02, n=24, top=0.074)
        ball(b, (0, 0, -BRAZO), 0.07, manos, n=18)
        brazos.append(b)
    cyl(t, (0, 0, 0.21), 0.22, 0.5, ropa, 0.08, n=36, top=0.18)
    return raiz, c, piernas, t, brazos, group("Cabeza", t, (0, 0, 0.52))


def hacer_dueno(e):
    """Quien teletrabaja: jersey verde hoja y pelo negro rizado."""
    partes = hacer_figura(e, "Quien teletrabaja", 0.76, VERDE, CARA, ink, PIEL)
    t, n = partes[3], partes[5]
    cyl(t, (0, 0, 0.48), 0.08, 0.1, PIEL, n=24)
    ring(t, (0, 0, 0.455), 0.1, 0.03, VERDE_2)
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL, n=28)
    ball(n, (0, 0.06, 0.2), (0.215, 0.18, 0.2), PELO, n=24)
    for k in range(5):  # rizos
        a = pi * k / 4
        ball(n, (0.2 * cos(a), 0.02 + 0.03 * sin(a), 0.2 + 0.18 * sin(a)), 0.1, PELO, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.022, 0.013, 0.03), ink, n=12)
    return partes


def hacer_intruso(e):
    """Silueta gris carbón con capucha, sin cara."""
    partes = hacer_figura(e, "Intruso", ESCALA, CARBON, SOMBRA, "#12151b", CARBON_2)
    t, n = partes[3], partes[5]
    cyl(t, (0, 0, 0.0), 0.228, 0.05, SOMBRA, 0.014, n=32)
    for s, z in ((-1, 0.28), (1, 0.32)):  # cordones
        line(t, [(s * 0.05, -0.2, 0.44), (s * 0.06, -0.225, z)], 0.012, CARBON_2)
    ball(n, (0, 0.03, 0.14), (0.24, 0.24, 0.25), CARBON, n=30)
    ball(n, (0, 0.17, 0.25), (0.13, 0.15, 0.13), CARBON, n=20)
    ball(n, (0, -0.1, 0.12), (0.155, 0.135, 0.17), SOMBRA, n=24)
    ring(n, (0, -0.175, 0.12), 0.165, 0.024, CARBON_2, rot=FRONT)
    return partes


def hacer_arboles(e):
    """Pinos y setos de juguete. Devuelve los que se cimbrean."""
    copas = []
    for x, y, k in ((-0.42, 2.05, 1.3), (0.62, 2.1, 1.1)):
        g = group("Pino", e, (x, y, T + 0.01), Z, k)
        cyl(g, (0, 0, 0.1), 0.06, 0.22, NOGAL, 0.01, n=16)
        copa = group("Copa", g, (0, 0, 0.18))
        for j, (r, h, z) in enumerate(((0.34, 0.5, 0.25), (0.27, 0.46, 0.55), (0.19, 0.42, 0.84))):
            cyl(copa, (0, 0, z), r, h, (VERDE, VERDE_2, VERDE)[j], 0.02, n=32, top=0.03)
        copas.append(copa)
    for x, y, r in ((-1.72, -1.7, 0.2), (-1.42, -1.86, 0.15), (1.22, -2.08, 0.17), (1.5, -1.98, 0.13)):
        m = group("Seto", e, (x, y, T + 0.008))
        ball(m, (0, 0, r * 0.82), (r, r, r), VERDE, n=22)
        ball(m, (r * 0.5, -r * 0.6, r * 1.3), 0.035, amber if x < 0 else PORCELANA, n=12)
        copas.append(m)
    return copas


def hacer_semaforo(e):
    """Semáforo de brazo, alto, entre los pinos: repite lo que manda la palanca. Devuelve el brazo."""
    g = group("Semáforo", e, (0.02, 1.95, T + 0.01))
    box(g, (0, 0, 0.06), (0.34, 0.34, 0.12), NOGAL, 0.02)
    cyl(g, (0, 0, 1.5), 0.055, 2.8, PORCELANA, 0.012, n=24, top=0.042)
    for z in (0.62, 1.7):
        cyl(g, (0, 0, z), 0.075, 0.06, TURQUESA, 0.012, n=24)
    ball(g, (0, 0, 2.96), 0.075, brass(), n=20)
    b = group("Brazo del semáforo", g, (0, -0.09, 2.66))
    cyl(b, (0, 0.02, 0), 0.085, 0.09, brass(), 0.014, FRONT, n=28)
    box(b, (0.33, 0, 0), (0.62, 0.045, 0.2), TURQUESA, 0.016)
    box(b, (0.5, -0.004, 0), (0.09, 0.046, 0.206), PORCELANA, 0.012)
    box(b, (-0.17, 0, 0), (0.2, 0.05, 0.12), brass(), 0.014)
    return b


# Montaje ---------------------------------------------------------------------------------------------


def anima_vagon(e, hacer, via, avance, *tramos):
    """El vagón sigue su vía; la carga se queda atrás al arrancar y se va adelante al frenar."""
    soporte = group("Vagón", e)
    v, c = hacer(soporte)
    visible(soporte, *tramos)
    graba(v, "location", lambda f: (*via.en(avance(f)), T + 0.066))
    graba(v, GIRO, lambda f: (0, 0, deg(via.rumbo(avance(f), 0.24))))

    def cabeceo(f):
        tiron = 0.0 if {f, f - 1} & set(BORDES) else avance(f) - 2 * avance(f - 1) + avance(f - 2)
        return deg(VAIVEN(f)), deg(max(-6.0, min(6.0, -25 * tiron))), 0
    graba(c, GIRO, cabeceo)


def anima_desvio(e):
    """Vías, palanca, vagones, tubo y globo."""
    lengua = hacer_vias(e)
    graba(lengua, GIRO, lambda f: (0, 0, deg(LENGUA(f))))
    vastago = hacer_palanca(e)
    graba(vastago, GIRO, lambda f: (0, deg(VUELCO(f)), 0))
    anima_vagon(e, hacer_azul, TUNEL, lambda f: AZUL(f) if f <= 36 else AZUL_0, (1, 18), (69, FIN))
    anima_vagon(e, hacer_marfil, ABIERTA, MARFIL_S, (1, FIN))
    for i, (a, p) in enumerate(hacer_tubo(e)):
        graba(a, "scale", lambda f, i=i: (1 + 0.3 * bulto(i, f),) * 2 + (1,))
        graba(a, "location", lambda f, i=i, p=p: (*p[:2], p[2] + 0.3 * RT * bulto(i, f)))
    bola = hacer_globo(e)
    giro = pista((1, 20.0), (31, 20.0), (34, 150.0), (36, 150.0), (37, 20.0), (63, 20.0), (66, 130.0), (68, 130.0),
                 (69, 20.0), (72, -40.0))
    graba(bola, GIRO, lambda f: (0, 0, deg(giro(f))))


def anima_sede(e):
    t, volante, farol, (menta, roja) = hacer_torre(e)
    graba(t, "scale", lambda f: ensancha(TORRE_K(f)))
    graba(volante, GIRO, lambda f: (0, deg(VOLANTE(f)), 0))
    graba(farol, GIRO, lambda f: (deg(FAROL(f) * 0.4), deg(FAROL(f)), 0))
    visible(menta, (1, 98))
    visible(roja, (99, FIN))
    ojo, mirada, parpado = hacer_ojo(t)
    visible(ojo, ACCIONES["alivia"])
    graba(mirada, GIRO, lambda f: (deg(MIRADA(f)[1]), 0, deg(MIRADA(f)[0] - TORRE_G)))
    graba(parpado, GIRO, lambda f: (deg(PARPADO(f)), 0, 0))
    for i in range(5):
        soporte = group("Carga", e)
        visible(soporte, ACCIONES["alivia"])
        c = hacer_caja(soporte)
        for k, campo in enumerate(("location", GIRO, "scale")):
            graba(c, campo, lambda f, i=i, k=k: caja(i, f)[k])


def anima_casa(e):
    casa = hacer_casa(e)
    bota = pista(*recibe(14, 0.05), *recibe(27, 0.05), *recibe(59, 0.05), *recibe(87, 0.07))
    graba(casa, "scale", lambda f: ensancha(bota(f)))
    p, tapa = hacer_portatil(e)
    golpe = pista(*recibe(13, 0.12), *recibe(26, 0.12), (87, 1.0), (88, 0.8), (89, 1.08), (90, 1.0))
    graba(p, "scale", lambda f: (1, 1, golpe(f)))
    tiembla = temblores((86, 90, 7.0), (96, 101, 3.0))
    graba(p, GIRO, lambda f: (0, 0, deg(tiembla(f))))
    aleteo = temblores((13, 18, 8.0), (26, 31, 8.0), (86, 90, 16.0))
    graba(tapa, GIRO, lambda f: (deg(-14 - abs(aleteo(f))), 0, 0))


def anima_dueno(e):
    """Quien teletrabaja: señala, sigue los vagones, celebra y se asusta. Brazos: (adelante, afuera) en grados."""
    raiz, c, _, _, brazos, cabeza = hacer_dueno(e)
    cuerpo = pista((1, -24.0), (12, -24.0), (18, 30.0), (26, 30.0), (30, 24.0), (36, 24.0), (37, 40.0), (68, 40.0),
                   (69, 24.0), (81, 24.0), (86, -38.0), (90, -30.0), (92, -30.0), (100, 34.0))
    alza = pista((7, 0.0), (9, 0.1), (11, 0.0), (53, 0.0), (55, 0.12), (57, 0.0), (86, 0.0), (88, 0.13), (90, 0.0))
    atras = pista((68, 0.0), (86, 0.0), (89, 0.12))
    gesto = pista((1, (0, 0)), (4, (10, -10)), (8, (-16, 0)), (11, (0, 0)), (12, (0, 0)), (16, (6, 16)),
                  (22, (-10, 10)), (25, (-10, 10)), (28, (10, -24)), (33, (4, 20)), (36, (4, 20)), (37, (-14, 10)),
                  (44, (6, 14)), (49, (-4, 10)), (51, (-4, 10)), (55, (-20, 10)), (58, (-6, 6)), (59, (-6, 6)),
                  (62, (12, -40)), (66, (8, 0)), (68, (8, 0)), (69, (4, 26)), (78, (8, -14)), (81, (8, -14)),
                  (87, (-12, 0)), (90, (0, 0)), (92, (0, 0)), (100, (-12, 6)))
    dcho = pista((1, (0, -12)), (4, (12, -14)), (8, (-95, -20)), (11, (-80, -14)), (14, (-80, -14)),
                 (19, (-100, -60)), (23, (-90, -50)), (28, (-90, -50)), (33, (-70, -40)), (36, (-70, -40)),
                 (37, (0, -12)), (52, (0, -12)), (55, (-165, 18)), (58, (-155, 24)), (60, (-155, 24)),
                 (65, (0, -12)), (85, (0, -12)), (88, (-160, 28)), (90, (-150, 30)), (95, (-150, 30)),
                 (99, (-96, 0)), (101, (-88, 0)))
    izdo = pista((1, (0, 12)), (52, (0, 12)), (55, (-165, -18)), (58, (-155, -24)), (60, (-155, -24)), (65, (0, 12)),
                 (85, (0, 12)), (88, (-160, -28)), (90, (-150, -30)))
    graba(raiz, "location", lambda f: (DUENO[0] + atras(f), DUENO[1] + atras(f), T + 0.006 + alza(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(cuerpo(f))))
    graba(cabeza, GIRO, lambda f: (deg(gesto(f)[0]), 0, deg(gesto(f)[1])))
    for b, papel in zip(brazos, (izdo, dcho)):
        graba(b, GIRO, lambda f, papel=papel: (deg(papel(f)[0]), deg(papel(f)[1]), 0))


def anima_intruso(e):
    soporte = group("Quien se cuela", e)
    visible(soporte, ACCIONES["cuela"])
    raiz, c, piernas, tronco, brazos, cabeza = hacer_intruso(soporte)
    graba(raiz, "location", sitio_intruso)
    graba(c, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(c, "scale", lambda f: (ESCALA, ESCALA, ESCALA * AGACHA(f)))
    graba(tronco, GIRO, lambda f: (deg(INCLINA(f)), 0, 0))
    graba(cabeza, GIRO, lambda f: (deg(CABEZA(f)[0]), 0, deg(CABEZA(f)[1])))
    for s, p, b in zip((-1, 1), piernas, brazos):
        graba(p, GIRO, lambda f, s=s: (deg(s * pasos(f)), 0, 0))
        graba(b, GIRO, lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_tablero(e)
    anima_desvio(e)
    anima_sede(e)
    anima_casa(e)
    anima_dueno(e)
    anima_intruso(e)
    graba(hacer_semaforo(e), GIRO, lambda f: (0, deg(SEMAFORO(f)), 0))
    for i, copa in enumerate(hacer_arboles(e)):
        k = i % 3
        brisa = temblores((5 + k, 11, 5.0), (18 + k, 24, 5.0), (28 + k, 34, 4.0), (42 + k, 48, 5.0),
                          (52 + k, 58, 6.0), (60 + k, 66, 4.0), (72 + k, 79, 4.0), (85, 90, 5.0), (96 + k, 102, 6.0))
        graba(copa, GIRO, lambda f, brisa=brisa: (0, deg(brisa(f)), 0))
    return dict(ACCIONES)
