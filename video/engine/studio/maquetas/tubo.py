"""La VPN de quien teletrabaja: un tubo cian que sale del portátil de casa y se acaba en la pasarela de la sede.

A la izquierda, la casa marfil con tejado de barro, su mesa y un portátil grande. En el centro, al fondo, la pasarela:
una torre violeta con embudo de latón, volante y farol. A la derecha, el servidor, unido a ella por una pasarela de
tablas al aire. Delante, la calle empedrada y el velador de una cafetería. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  sale       1 el portátil se abre y asoma una carta                                             reposo 11-12
            13 la carta salta a la calle y tiembla sola en medio                                  reposo 23-24
            25 vuelve de un salto al portátil, que bota                                            reposo 33-34
  tubo      35 el tubo crece por anillos desde el portátil                                         reposo 51-52
            53 encaja en el embudo: la torre bota, gira el volante y se enciende el farol          reposo 63-64
            65 un bulto recorre el tubo entero y la torre lo recibe                                reposo 75-76
  espia     77 una figura encapuchada llega andando desde la cafetería                             reposo 87-88
            89 alza una lupa enorme hasta el tubo                                                  reposo 95-96
            97 pasa un bulto ante la lupa; niega con la cabeza y baja los hombros                  reposo 109-110
  acaba    111 el bulto llega a la torre                                                           reposo 119-120
           121 se abre la trampilla y la carta sale a las tablas, abierta                          reposo 133-134
  lee      135 baja una lupa coral sobre la carta, que se agranda                                  reposo 145-146
           147 la carta sigue hasta el servidor, que bota; la lupa se queda                         reposo 157-158
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA, persona
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, key, lit, mint, ring

CAMERA = (7.0, 1.5, -18, 29)
ACCIONES = dict(sale=[1, 34], tubo=[35, 76], espia=[77, 110], acaba=[111, 134], lee=[135, 158])
# La carta en lo alto de sus saltos, el tubo pasado de largo, la lupa pasada de alto, la carta al salir y al agrandarse.
EXTREMOS = [8, 18, 29, 50, 56, 70, 93, 103, 116, 127, 143, 152]
LATE_ANCHORS = {"tubo": 52, "espia": 90, "carta": 128, "lee": 145}

ANCHORS = {
    "portatil": (-1.9701, 0.4088, 1.45),
    "calle": (-1.1174, -0.6884, 0.7),
    "tubo": (-1.0959, -0.0407, 2.321),
    "pasarela": (0.2433, 0.5869, 2.95),
    "embudo": (-0.1506, 0.2323, 2.1),
    "espia": (-1.6638, -0.7842, 1.5),
    "carta": (1.1898, -0.3966, 1.0),
    "servidor": (1.8544, -1.4122, 1.7),
    "sale": (-1.9701, 0.4088, 1.45),
    "acaba": (0.7589, 0.1631, 1.0),
    "lee": (1.1898, -0.3966, 1.35),
    "foco": (-0.1, 0.0, 1.5),
}

S = 0.36
FIN = ACCIONES["lee"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

ARENA, ARENA_2, EMPEDRADO = "#c8ab72", "#a98c56", "#9fb4c4"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
MARFIL, BARRO, BARRO_2, MADERA, MADERA_2 = "#f1e7d0", "#b9603f", "#9a4d32", "#c99b66", "#94683f"
TINTA, SOMBRA, CARBON, GRIS, VERDE, AMBAR = "#2f4f8f", "#1c1f26", "#3a3f4a", "#7b8494", "#3f8f6c", "#f0a73c"

CASA, MESA, ALTO_MESA = (-2.0, 0.72), (-2.0, -0.12), 0.56
TORRE, TORRE_G, LADO, ALTO = (0.1, 0.72), -30.0, 0.98, 2.4
SERVIDOR = (2.2, -0.5)
BOCA, CONTROL = (-1.5, -0.3, S + 0.8), (-1.0, -0.22, S + 2.85)
ANILLOS = 11


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def por_puntos(valores):
    """Función de la pose que toma los valores que ya vienen pose a pose."""
    return lambda f, v=dict(valores): v.get(f)


def en_torre(p):
    x, y = gira(p[:2], TORRE_G)
    return (TORRE[0] + x, TORRE[1] + y, *(S + z for z in p[2:]))


EMBUDO = en_torre((0.0, -LADO / 2 - 0.14, 1.72))


def en_tubo(t):
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(BOCA, CONTROL, EMBUDO))


# Las tablas: del costado derecho de la torre al frente del servidor.
INICIO = en_torre((LADO / 2 + 0.05, 0.0))
_d = hypot(SERVIDOR[0] - INICIO[0], SERVIDOR[1] - INICIO[1])
RUMBO = atan2(SERVIDOR[1] - INICIO[1], SERVIDOR[0] - INICIO[0])
LARGO = _d - 0.3


def en_tablas(x, z=0.36):
    return INICIO[0] + x * cos(RUMBO), INICIO[1] + x * sin(RUMBO), S + z


# La carta de `sale`: del portátil a la calle y vuelta.
DENTRO, CALLE = (MESA[0], MESA[1] + 0.02, S + ALTO_MESA + 0.36), (-0.85, -1.0, S + 0.3)
IDA = valores_lanza(13, 21, DENTRO, CALLE, 0.75)
VUELTA = valores_lanza(25, 31, CALLE, DENTRO, 0.85)
CARTA = {**{f: DENTRO for f in range(1, 14)}, **dict(IDA), **{f: CALLE for f in range(21, 26)}, **dict(VUELTA),
         **{f: DENTRO for f in range(31, 35)}}
CARTA_K = pista((7, HIDE), (10, 1.0), (30, 1.0), (32, HIDE))
CARTA_G = pista((13, 0.0), (17, 14.0), (21, 0.0), (22, -11.0), (23, 0.0), (25, 0.0), (28, -14.0), (31, 0.0))

TAPA = pista((1, 88.0), (2, 90.0), (7, -24.0), (9, -16.0), (10, -18.0))
BOTE = pista((31, 1.0), (32, 0.86), (33, 1.0))
FAROL = (57, FIN)
VOLANTE = pista(*valores_gesto(54, 62, 0.0, 200.0, 0.06, 0.05), (111, 200.0), *valores_gesto(116, 124, 200.0, 380.0, 0.05, 0.05))


def anillo(i, f):
    """Tamaño del anillo `i` del tubo mientras crece."""
    a = 36 + i * 1.3
    return pista((a, 0.0), (a + 2, 1.22), (a + 3.4, 1.0))(f)


def bulto(i, f):
    """Lo que engorda el anillo `i`: un bulto que recorre el tubo tres veces."""
    total = 0.0
    for sale, dura in ((65, 8), (97, 9), (110, 7)):
        frente = (f - sale) / dura * (ANILLOS + 1) - 0.5
        total = max(total, 1 - abs(frente - i) / 1.7)
    return max(0.0, total)


def recibe(golpe):
    return ((golpe, 1.0), (golpe + 1, 0.93), (golpe + 2, 1.05), (golpe + 3, 1.0))


TORRE_K = pista(*recibe(52), *recibe(73), *recibe(117), *recibe(122))
SERVIDOR_K = pista(*recibe(153))
TRAMPILLA = pista((121, 0.0), (123, -112.0), (124, -104.0), (134, -104.0), (135, -104.0))
# La carta abierta: sale tumbada por la trampilla, se pone en pie en las tablas y se agranda bajo la lupa.
MITAD = LARGO * 0.5
ABIERTA = pista((122, -0.3), (128, MITAD), (147, MITAD), (153, LARGO + 0.02))
ABIERTA_K = pista((121, HIDE), (123, 0.75), (128, 1.0), (130, 1.12), (131, 1.0), (138, 1.0), (142, 1.42), (144, 1.3),
                  (147, 1.3), (152, 0.8), (154, HIDE))
ABIERTA_Z = pista((122, 0.3), (125, 0.5), (128, 0.36), (138, 0.36), (142, 0.56), (147, 0.56), (152, 0.4))
LUPA2 = pista((135, 2.3), (141, 0.6), (143, 0.76), (144, 0.7), (153, 0.7), (155, 1.0), (156, 0.94))
LUPA2_K = pista((134, HIDE), (137, 1.0))

# Quien espía. Llega desde la cafetería y mira al tubo.
VENIR, PUESTO_ESPIA = (0.6, -2.0), (-1.16, -1.2)
ESPIA = pista((77, VENIR), (86, PUESTO_ESPIA))
ESPIA_G = pista((77, -57.0), (85, -57.0), (87, 205.0 - 360))
LUPA = pista((88, 28.0), (89, 34.0), (93, -14.0), (95, -8.0), (103, -8.0), (106, 22.0))
CABEZA = pista((88, (0, 0)), (93, (-22, 0)), (101, (-22, 0)), (103, (-6, 34)), (105, (-6, -34)), (107, (4, 20)),
               (109, (6, 0)))
HOMBROS = pista((101, 1.0), (103, 1.05), (107, 0.94), (109, 0.96))


def pasos(f):
    return 26 * sin(pi * (f - 77) / 3) * min(1, (f - 77) / 2, (86 - f) / 2) if 77 < f < 86 else 0.0


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    sitio = en_tablas(MITAD)
    escena = dict(
        portatil=(MESA[0], MESA[1] - 0.1, S + ALTO_MESA + 0.53),
        calle=(CALLE[0], CALLE[1], S + 0.34),
        tubo=(en_tubo(0.42)[0], en_tubo(0.42)[1] - 0.2, en_tubo(0.42)[2]),
        pasarela=en_torre((0.0, -0.1, ALTO + 0.19)),
        embudo=(EMBUDO[0], EMBUDO[1], S + 1.74),
        espia=(PUESTO_ESPIA[0] - 0.18, PUESTO_ESPIA[1] - 0.06, 1.5),
        carta=(sitio[0], sitio[1] - 0.06, 1.0),
        servidor=(SERVIDOR[0], SERVIDOR[1] - 0.27, 1.7),
        sale=(MESA[0], MESA[1] - 0.1, S + ALTO_MESA + 0.53),
        acaba=(*en_tablas(0.12)[:2], 1.0),
        lee=(sitio[0], sitio[1] - 0.06, 1.35),
        foco=(-0.1, 0.0, 1.5),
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


def eje(d):
    """Giro que lleva el eje z a la dirección `d`."""
    n = hypot(*d)
    return -asin(max(-1, min(1, d[1] / n))), atan2(d[0], d[2]), 0


# Piezas ----------------------------------------------------------------------------------------------


def hacer_casa(e):
    """La casa abierta: pared con ventana, tejado a dos aguas, alfombra, estante y planta."""
    c = group("Casa", e, (*CASA, S))
    box(c, (0, -0.55, 0.012), (1.62, 1.35, 0.024), MADERA, 0.008)
    for k in range(-3, 4):
        box(c, (k * 0.22, -0.55, 0.026), (0.012, 1.31, 0.006), MADERA_2, 0.002)
    box(c, (0, 0.1, 0.86), (1.56, 0.12, 1.7), MARFIL, 0.03)
    box(c, (0, 0.034, 0.1), (1.5, 0.03, 0.14), BARRO_2, 0.01)
    box(c, (0, 0.1, 1.72), (1.02, 0.112, 1.02), MARFIL, 0.02, (0, deg(45), 0))
    for s in (-1, 1):
        box(c, (s * 0.44, 0.02, 2.05), (1.3, 0.5, 0.1), BARRO, 0.03, (0, s * deg(45), 0))
        for k in range(4):  # filas de tejas
            x = s * (0.13 + 0.215 * k)
            box(c, (x + s * 0.045, -0.25, 2.36 - 0.215 * k - 0.005), (0.18, 0.06, 0.13), BARRO_2, 0.02, (0, s * deg(45), 0))
    # Ventana de dos hojas con contraventana, a la derecha; cuadro a la izquierda.
    box(c, (0.36, 0.036, 1.42), (0.5, 0.03, 0.5), MADERA_2, 0.012)
    for s in (-1, 1):
        box(c, (0.36 + s * 0.112, 0.016, 1.42), (0.19, 0.02, 0.42), lit("#ffdf9a", 0.7), 0.006)
    box(c, (0.36, -0.005, 1.155), (0.58, 0.1, 0.045), MADERA, 0.012)
    box(c, (-0.42, 0.03, 1.5), (0.34, 0.03, 0.42), brass(), 0.012)
    box(c, (-0.42, 0.01, 1.5), (0.27, 0.02, 0.35), VERDE, 0.006)
    ball(c, (-0.42, 0.0, 1.54), (0.07, 0.012, 0.07), MARFIL, n=20)
    m = group("Maceta", c, (0.68, -0.32, 0.03))
    cyl(m, (0, 0, 0.11), 0.09, 0.22, BARRO, 0.02, n=24, top=0.13)
    hojas = group("Hojas", m, (0, 0, 0.2))
    for k in range(5):
        a = k * 1.257
        ball(hojas, (0.07 * cos(a), 0.07 * sin(a), 0.17), (0.055, 0.055, 0.2), VERDE, n=14)
    return hojas


def hacer_portatil(e):
    """Mesa y portátil grande. Devuelve el conjunto que bota, la tapa y el candado cian de la pantalla."""
    m = group("Mesa", e, (*MESA, S))
    box(m, (0, 0, ALTO_MESA - 0.03), (1.36, 0.74, 0.06), MADERA, 0.02)
    for x in (-0.6, 0.6):
        for y in (-0.3, 0.3):
            box(m, (x, y, ALTO_MESA / 2 - 0.02), (0.07, 0.07, ALTO_MESA - 0.08), MADERA_2, 0.015)
    cyl(m, (-0.54, -0.2, ALTO_MESA + 0.07), 0.06, 0.13, AMBAR, 0.015, n=24)
    ring(m, (-0.615, -0.2, ALTO_MESA + 0.075), 0.035, 0.012, AMBAR, rot=FRONT)
    p = group("Portátil", m, (0.03, -0.02, ALTO_MESA + 0.004))
    box(p, (0, 0, 0.03), (0.9, 0.58, 0.05), GRIS, 0.018)
    box(p, (0, 0.05, 0.057), (0.8, 0.3, 0.008), SOMBRA, 0.003)
    for j in range(3):
        for k in range(9):
            box(p, (-0.34 + k * 0.085, -0.04 + j * 0.09, 0.066), (0.066, 0.066, 0.014), NIEBLA, 0.005)
    box(p, (0, -0.2, 0.058), (0.24, 0.12, 0.008), CARBON, 0.003)
    t = group("Tapa", p, (0, 0.27, 0.06))
    box(t, (0, 0, 0.31), (0.9, 0.035, 0.6), GRIS, 0.018)
    box(t, (0, -0.02, 0.315), (0.82, 0.012, 0.5), lit(TINTA, 0.5), 0.004)
    box(t, (-0.17, -0.03, 0.47), (0.38, 0.01, 0.045), NIEBLA, 0.004)
    box(t, (-0.23, -0.03, 0.385), (0.26, 0.01, 0.035), CELESTE, 0.004)
    c = group("Candado", t, (0.17, -0.036, 0.25))
    box(c, (0, 0, 0), (0.2, 0.02, 0.16), lit("#2fd0dc", 0.6), 0.008)
    ring(c, (0, 0, 0.075), 0.065, 0.017, lit("#2fd0dc", 0.6), a0=0, a1=pi, rot=FRONT)
    box(c, (0, -0.014, -0.005), (0.028, 0.01, 0.06), CARA, 0.003)
    return p, t, c


def hacer_carta(e, nombre, abierta=False):
    """Una carta de pie. Abierta, enseña sus renglones; cerrada, un sobre con lacre."""
    g = group(nombre, e)
    if abierta:
        box(g, (0, 0, 0), (0.5, 0.025, 0.6), PORCELANA, 0.01)
        box(g, (0, -0.017, 0.22), (0.38, 0.01, 0.06), lit(coral, 0.7), 0.003)
        for k, w in enumerate((0.38, 0.3, 0.38, 0.22)):
            box(g, (-0.19 + w / 2, -0.017, 0.11 - k * 0.1), (w, 0.01, 0.038), CARA, 0.003)
    else:
        box(g, (0, 0, 0), (0.46, 0.05, 0.32), PORCELANA, 0.012)
        for s in (-1, 1):
            box(g, (s * 0.105, -0.03, 0.055), (0.27, 0.012, 0.022), GRIS, 0.004, (0, s * deg(-36), 0))
        cyl(g, (0, -0.036, -0.02), 0.055, 0.02, coral, 0.006, FRONT, n=24)
    return g


def hacer_tubo(e):
    """Anillos cian con collarines de latón, del portátil al embudo."""
    anillos, nudos = [], [en_tubo(i / ANILLOS) for i in range(ANILLOS + 1)]
    for i, (a, b) in enumerate(zip(nudos, nudos[1:])):
        d = tuple(q - p for p, q in zip(a, b))
        g = group("Anillo del tubo", e, tuple((p + q) / 2 for p, q in zip(a, b)), eje(d))
        cyl(g, Z, 0.17, round(hypot(*d) + 0.045, 3), "#12a9c4", 0.02, n=36)
        cyl(g, (0, 0, -hypot(*d) / 2), 0.198, 0.05, brass() if i % 2 == 0 else PORCELANA, 0.014, n=36)
        anillos.append(g)
    return anillos


def hacer_torre(e):
    """La pasarela: torre violeta con cornisa, embudo, volante, farol y trampilla."""
    t, m = group("Pasarela", e, (*TORRE, S), (0, 0, deg(TORRE_G))), LADO / 2
    box(t, (0, 0, 0.07), (LADO + 0.16, LADO + 0.16, 0.14), VIOLETA_3, 0.03)
    box(t, (0, 0, ALTO / 2), (LADO, LADO, ALTO), VIOLETA, 0.06)
    for z in (1.05, ALTO - 0.17):
        box(t, (0, 0, z), (LADO + 0.05, LADO + 0.05, 0.07), VIOLETA_2, 0.018)
    box(t, (0, 0, ALTO + 0.03), (LADO + 0.16, LADO + 0.16, 0.12), PORCELANA, 0.03)
    for x in (-0.4, 0.4):
        for z in (0.24, 0.9, 1.22, 2.08):
            cyl(t, (x, -m - 0.006, z), 0.032, 0.02, brass(), 0.006, FRONT, n=14)
    # Embudo por donde entra el tubo.
    cyl(t, (0, -m - 0.05, 1.72), 0.21, 0.11, brass(), 0.012, FRONT, n=48, top=0.27)
    ring(t, (0, -m - 0.11, 1.72), 0.265, 0.03, brass(), rot=FRONT)
    # Volante de latón.
    cyl(t, (0, -m - 0.03, 0.53), 0.09, 0.08, VIOLETA_3, 0.012, FRONT, n=24)
    v = group("Volante", t, (0, -m - 0.1, 0.53))
    ring(v, Z, 0.25, 0.034, brass(), rot=FRONT)
    for k in range(3):
        box(v, Z, (0.48, 0.03, 0.04), brass(), 0.01, (0, k * pi / 3, 0))
    cyl(v, (0, -0.03, 0), 0.07, 0.05, brass("#b5792f"), 0.012, FRONT, n=24)
    # Farol: apagado, y encendido en menta desde que el tubo encaja.
    cyl(t, (0, 0, ALTO + 0.13), 0.2, 0.09, brass(), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.29), 0.14, 0.24, NIEBLA, 0.02, n=36)
    luz = group("Luz del farol", t, (0, 0, ALTO + 0.29))
    cyl(luz, Z, 0.158, 0.236, lit(mint, 1.7), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.47), 0.21, 0.13, brass(), 0.012, n=36, top=0.05)
    ball(t, (0, 0, ALTO + 0.555), 0.045, brass(), n=16)
    # Salida a las tablas, en el costado derecho.
    box(t, (m + 0.003, 0, 0.44), (0.014, 0.62, 0.7), CARA, 0.004)
    for s in (-1, 1):
        box(t, (m + 0.02, s * 0.345, 0.44), (0.06, 0.07, 0.78), PORCELANA, 0.015)
    box(t, (m + 0.02, 0, 0.84), (0.062, 0.76, 0.07), PORCELANA, 0.015)
    h = group("Trampilla", t, (m + 0.03, 0, 0.79))
    box(h, (0.005, 0, -0.34), (0.035, 0.6, 0.67), VIOLETA_2, 0.012)
    box(h, (0.03, 0, -0.55), (0.03, 0.2, 0.05), brass(), 0.01)
    return t, v, luz, h


def hacer_tablas(e):
    p = group("Tablas", e, (INICIO[0], INICIO[1], S), (0, 0, RUMBO))
    n = 9
    for k in range(n):
        box(p, (LARGO * (k + 0.5) / n, 0, 0.09), (LARGO / n - 0.025, 0.62, 0.05), MADERA if k % 2 else "#d8ad78", 0.012)
    for y in (-0.24, 0.24):
        box(p, (LARGO / 2, y, 0.035), (LARGO, 0.07, 0.06), MADERA_2, 0.012)


def hacer_servidor(e):
    g = group("Servidor", e, (*SERVIDOR, S), (0, 0, deg(-6)))
    box(g, (0, 0, 0.03), (0.6, 0.5, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.8), (0.66, 0.56, 1.5), PORCELANA, 0.05)
    box(g, (0, -0.28, 0.72), (0.54, 0.03, 1.12), TINTA, 0.012)
    for k in range(4):
        box(g, (-0.05, -0.3, 0.3 + 0.24 * k), (0.36, 0.014, 0.12), SOMBRA, 0.005)
        cyl(g, (0.2, -0.3, 0.3 + 0.24 * k), 0.032, 0.02, lit((mint, co)[k % 2], 1.5), 0.006, FRONT, n=18)
    box(g, (0, 0, 1.44), (0.68, 0.58, 0.13), AMBAR, 0.02)
    box(g, (0, 0, 1.57), (0.56, 0.46, 0.05), NIEBLA, 0.012)
    return g


def hacer_lupa(par, r, color, mango=0.5, cristal=True):
    """Lupa con el centro de la lente en el origen y el mango hacia abajo. Sin cristal deja ver lo que hay detrás."""
    ring(par, Z, r, 0.04, color, rot=FRONT)
    if cristal:
        cyl(par, Z, r - 0.02, 0.014, lit("#bfeaf5", 0.25), 0.003, FRONT, n=40)
    cyl(par, (0, 0, -r - 0.05), 0.032, 0.12, brass(), 0.008, n=16)
    cyl(par, (0, 0, -r - 0.08 - mango / 2), 0.045, mango, MADERA_2, 0.015, n=16)


def hacer_espia(e):
    """Figura encapuchada de gris carbón, sin cara, con una lupa enorme."""
    raiz = group("Quien espía", e)
    c = group("Cuerpo", raiz, Z, Z)
    k = group("Cuerpo a escala", c, Z, Z, 0.8)
    for s in (-1, 1):
        p = group("Pierna", k, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, SOMBRA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), "#12151b", 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * pasos(f)), 0, 0))
    torso = group("Torso", k, (0, 0, 0.46))
    cyl(torso, (0, 0, 0.24), 0.24, 0.5, CARBON, 0.08, top=0.18)
    cyl(torso, (0.24, -0.04, 0.24), 0.065, 0.38, CARBON, 0.03, (deg(-14), deg(-8), 0))
    ball(torso, (0.25, -0.1, 0.04), 0.07, GRIS, n=16)
    n = group("Cabeza", torso, (0, 0, 0.52))
    ball(n, (0, 0.02, 0.16), (0.235, 0.235, 0.245), CARBON)
    ball(n, (0, -0.1, 0.14), (0.155, 0.135, 0.17), SOMBRA)
    ring(n, (0, -0.175, 0.14), 0.165, 0.022, GRIS, rot=FRONT)
    b = group("Brazo de la lupa", torso, (-0.22, -0.06, 0.4))
    cyl(b, (0, -0.07, 0.17), 0.065, 0.4, CARBON, 0.03, (deg(20), 0, 0))
    ball(b, (0, -0.14, 0.38), 0.075, GRIS, n=16)
    ll = group("Lupa", b, (0, -0.1, 1.5), (deg(-8), 0, 0))
    hacer_lupa(ll, 0.3, brass(), 0.8)
    return raiz, c, torso, n, b


def hacer_calle(e):
    """Suelo de arena, empedrado de la calle, velador de cafetería con su taza y dos setos."""
    cyl(e, (0, 0, S - 0.006), 2.82, 0.012, ARENA, 0.004, n=112)
    ring(e, (0, 0, S + 0.001), 2.45, 0.008, ARENA_2)
    for j in range(2):
        for k in range(9):
            x = -1.62 + k * 0.27 + (0.13 if j else 0)
            box(e, (x, -1.12 + j * 0.24 - 0.03 * abs(k - 4), S + 0.012), (0.23, 0.2, 0.036), EMPEDRADO if (j + k) % 3 else NIEBLA, 0.014)
    v = group("Velador", e, (0.95, -2.15, S))
    cyl(v, (0, 0, 0.03), 0.2, 0.05, CARBON, 0.015, n=32)
    cyl(v, (0, 0, 0.27), 0.03, 0.46, CARBON, 0.008, n=16)
    cyl(v, (0, 0, 0.52), 0.32, 0.05, PORCELANA, 0.016, n=48)
    ring(v, (0, 0, 0.52), 0.322, 0.014, brass())
    cyl(v, (0.02, 0.02, 0.553), 0.11, 0.014, NIEBLA, 0.004, n=28)
    cyl(v, (0.02, 0.02, 0.61), 0.05, 0.1, AMBAR, 0.012, n=24, top=0.07)
    s = group("Silla", e, (1.5, -1.95, S), (0, 0, deg(-50)))
    cyl(s, (0, 0, 0.3), 0.19, 0.045, VERDE, 0.014, n=32)
    for a in range(4):
        cyl(s, (0.12 * cos(a * pi / 2 + 0.8), 0.12 * sin(a * pi / 2 + 0.8), 0.14), 0.016, 0.28, CARBON, 0.004, n=10)
    ring(s, (0, 0.17, 0.52), 0.17, 0.022, CARBON, rot=FRONT)
    for x, y, r in ((1.35, 1.75, 0.3), (1.85, 1.35, 0.24), (-0.95, 1.95, 0.26)):
        cyl(e, (x, y, S + 0.08), 0.12, 0.16, BARRO, 0.02, n=24, top=0.16)
        ball(e, (x, y, S + 0.16 + r * 0.8), (r, r, r * 1.05), VERDE, n=24)


# Montaje ---------------------------------------------------------------------------------------------


def anima_casa(e):
    hojas = hacer_casa(e)
    tiembla(hojas, (5, 10, (2, 4, 0)), (27, 33, (2, 4, 0)), (40, 46, (2, 3, 0)), (66, 72, (2, 3, 0)), (98, 104, (2, 3, 0)))
    dueno = persona(e, (-2.5, -0.95, S), 38, 0.78, "#e08a3c", "#3a2a22", "#d9a07a").grupo
    graba(dueno, "location", lambda f: (-2.5, -0.95, S + max(0.0, *(0.07 * (1 - abs(f - g) / 1.5) for g in (8, 32, 56)))))
    p, tapa, candado = hacer_portatil(e)
    graba(p, "scale", lambda f: (1, 1, BOTE(f)))
    graba(tapa, GIRO, lambda f: (deg(TAPA(f)), 0, 0))
    visible(candado, (52, FIN))
    carta = hacer_carta(e, "Carta")
    graba(carta, "location", lambda f: CARTA.get(f, DENTRO))
    graba(carta, "scale", lambda f: (CARTA_K(f),) * 3)
    graba(carta, GIRO, lambda f: (0, deg(CARTA_G(f)), 0))


def anima_red(e):
    for i, a in enumerate(hacer_tubo(e)):
        def tamano(f, i=i):
            k = anillo(i, f)
            return (k * (1 + 0.42 * bulto(i, f)),) * 2 + (min(1.0, k),) if k > 0.02 else (HIDE,) * 3
        graba(a, "scale", tamano)
    torre, volante, luz, trampilla = hacer_torre(e)
    graba(torre, "scale", lambda f: (1.5 - 0.5 * TORRE_K(f), 1.5 - 0.5 * TORRE_K(f), TORRE_K(f)))
    graba(volante, GIRO, lambda f: (0, deg(VOLANTE(f)), 0))
    visible(luz, FAROL)
    graba(trampilla, GIRO, lambda f: (0, deg(TRAMPILLA(f)), 0))
    hacer_tablas(e)
    s = hacer_servidor(e)
    graba(s, "scale", lambda f: (1.5 - 0.5 * SERVIDOR_K(f), 1.5 - 0.5 * SERVIDOR_K(f), SERVIDOR_K(f)))
    c = hacer_carta(e, "Carta abierta", True)
    graba(c, "location", lambda f: en_tablas(ABIERTA(f), ABIERTA_Z(f) + 0.1))
    graba(c, "scale", lambda f: (ABIERTA_K(f),) * 3)
    ll = group("Lupa coral", e)
    hacer_lupa(ll, 0.52, lit(coral, 0.6), 0.45, cristal=False)
    ll.rotation_euler = (0, deg(150), 0)
    graba(ll, "location", lambda f: tuple(p + q for p, q in zip(en_tablas(MITAD, LUPA2(f)), (0, -0.2, 0))))
    graba(ll, "scale", lambda f: (LUPA2_K(f),) * 3)


def anima_espia(e):
    raiz, c, torso, cabeza, brazo = hacer_espia(e)
    graba(raiz, "location", lambda f: (*ESPIA(f), S + 0.04 * abs(sin(deg(pasos(f)) * 3))))
    visible(raiz, ACCIONES["espia"])
    graba(c, GIRO, lambda f: (0, 0, deg(ESPIA_G(f))))
    graba(torso, "scale", lambda f: (1, 1, HOMBROS(f)))
    graba(cabeza, GIRO, lambda f: (deg(CABEZA(f)[0]), 0, deg(CABEZA(f)[1])))
    graba(brazo, GIRO, lambda f: (deg(LUPA(f)), 0, 0))


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_calle(e)
    anima_casa(e)
    anima_red(e)
    anima_espia(e)
    return dict(ACCIONES)
