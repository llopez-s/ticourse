"""La escalera de la madurez: seis peldaños, de L0 a L5, y los tres mínimos clavados en ella.

Una escalera ancha que cruza toda la peana, del celeste pálido al azul intenso. Cada peldaño es un bloque hasta el
suelo y lleva en el frente tantas muescas claras como su nivel, de cero a cinco. Detrás, una barandilla de latón. Sube
la técnica del chaleco ocre. Delante, una planta, la caja de herramientas y unos planos enrollados. No hay letras.

- `recorre`: los seis bloques brotan del suelo y se despliega la barandilla; ella mira hacia arriba.
- `minimos`: tres banderines dan la vuelta en el aire, se clavan y se despliegan: en el 2 (blanco), el 3 (ámbar) y
  el 4 (violeta).
- `sube`: desde el 3, ella salta al 4, donde está el banderín violeta; el peldaño se enciende y levanta los brazos.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  recorre  1 brotan los peldaños 0, 1 y 2                                                     reposo 13-14
          15 brotan el 3, el 4 y el 5, el más alto; la planta se mece                         reposo 27
          28 salen los postes y se estira la barandilla; ella se asoma y mira arriba          reposo 39-40
  minimos 41 el banderín blanco se clava en el 2 (47), que se hunde y se recupera             reposo 52
          53 el ámbar, en el 3 (58)                                                           reposo 62
          63 el violeta, en el 4 (68)                                                         reposo 73-76
  sube    77 ella mira el banderín violeta y se agacha para saltar; la tela ondea             reposo 85
          86 salta al 4 (92), que se hunde y se enciende (93); el banderín se cimbrea         reposo 96
          97 levanta los brazos y da un bote                                                  reposo 102-104
"""

from math import cos, hypot, pi, radians as deg, sin, atan2

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, ring

CAMERA = (7.4, 1.6, -24, 15)
ACCIONES = dict(recorre=[1, 40], minimos=[41, 76], sube=[77, 104])
# El 2 y el 5 pasados de alto, los banderines a media vuelta, ella en lo alto del salto y con los brazos arriba.
EXTREMOS = [11, 24, 37, 44, 55, 67, 72, 90, 96, 99]
# Cada peldaño, desde que se asienta; la barandilla, entera; el banderín violeta, clavado; ella, ya en el 4.
LATE_ANCHORS = {"n0": 10, "n1": 11, "n2": 13, "n3": 23, "n4": 25, "n5": 27, "recorre": 39, "minimos": 73, "sube": 96}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "n0": (-2.25, -0.65, 0.47),  # la tapa de cada peldaño, por delante (desde que brota; el 0, bajo los pies de ella)
    "n1": (-1.35, -0.65, 0.95),
    "n2": (-0.45, -0.65, 1.43),
    "n3": (0.45, -0.65, 1.91),
    "n4": (1.35, -0.65, 2.39),
    "n5": (2.25, -0.65, 2.87),
    "persona": (-2.25, -0.25, 1.1905),  # la cara, en el peldaño 0 (1-76); en `sube` ella está en el 3 y en el 4
    "recorre": (2.25, 1.0, 3.46),  # el remate de la barandilla, en lo alto (39-104)
    "minimos": (1.83, 0.42, 3.16),  # la tela del banderín violeta, en el 4 (73-104)
    "sube": (1.2, -0.25, 3.1105),  # la cara de ella, ya en el 4 (96-104)
    "foco": (0.45, -0.9, 1.05),  # el centro de la escalera
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["sube"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
CAM = CAMERA[2]

ANCHO, FONDO, CENTRO = 0.9, 2.0, 0.1  # de cada peldaño; `CENTRO` es su y
BAJO, SUBE = 0.12, 0.48  # alto del peldaño 0 y cuánto sube cada uno
POSTE = 0.57
TRAS = CENTRO + FONDO / 2 - 0.1  # y de la barandilla
PASEO = -0.25  # y por donde anda ella
ESCALA = 0.655  # con el moño, mide 0,9

OCRE, OCRE_2 = "#d29a3a", "#b07c28"
CAMISA = "#f3ead6"
PELO, PIEL = "#5a3425", "#e0a67c"
AMBAR, VIOLETA = "#f0a73c", "#7a62c9"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"
PLANO, SOMBRA = "#efe3cb", "#1d3a5c"
NIVELES = 6
BANDERINES = ((2, 41, PORCELANA, "#62a6e6"), (3, 52, AMBAR, PORCELANA), (4, 62, VIOLETA, PORCELANA))
MASTIL = 1.07
SALTO = (86, 92)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def tinte(a, b, t):
    """Color entre dos, en hexadecimal."""
    pares = [(int(a[i:i + 2], 16), int(b[i:i + 2], 16)) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in pares)


AZULES = [tinte("#d3e8f7", "#2f6fd0", i / (NIVELES - 1)) for i in range(NIVELES)]


def equis(i):
    return (i - (NIVELES - 1) / 2) * ANCHO


def alto(i):
    return BAJO + SUBE * i


# Brotes: 0, 1 y 2 en la primera etapa; 3, 4 y 5 en la segunda. Ocho poses cada uno.
BROTA = (2, 3, 5, 15, 17, 19)
CRECE = [sigue([(1, HIDE)], valores_gesto(f, f + 8, HIDE, 1.0, 0, 0.13)) for f in BROTA]
CARGA = pista((1, 0.0), (80, 0.0), (84, 1.0), (86, 1.0), (87, 0.0), (104, 0.0))  # ella, al agacharse en el 3
GOLPES = [(47, 2), (58, 3), (68, 4), (SALTO[1], 4)]  # (pose, peldaño) de cada golpe


def hunde(i, f):
    """Cuánto baja el peldaño `i`: el que recibe el golpe, casi un sexto; los vecinos, menos y una pose después."""
    z = -0.08 * CARGA(f) if i == 3 else 0.0
    for golpe_, donde in GOLPES:
        lejos = abs(i - donde)
        if lejos < 3:
            t = f - golpe_ - min(lejos, 1)
            fuerza = (0.17, 0.06, 0.03)[lejos]
            z += fuerza * {0: -0.6, 1: -1.0, 2: -0.35, 3: 0.12}.get(t, 0)
    # Una ola recorre los peldaños cuando el pasamanos se estira.
    return z + 0.07 * {0: -0.6, 1: -1.0, 2: -0.3, 3: 0.3}.get(f - 30 - i, 0)


def suelo(i, f):
    """Altura de la tapa del peldaño `i` en la pose `f`."""
    return S + alto(i) * CRECE[i](f) + hunde(i, f)


def respingo(f):
    """Bote de lo que está en el suelo con cada golpe (0 a 1)."""
    for golpe_, _ in GOLPES:
        if 0 < f - golpe_ < 4:
            return sin(pi * (f - golpe_) / 4)
    return 0.0


# Ella: dónde está, hacia dónde mira, cuánto se agacha y qué hacen la cabeza y los brazos.
ARCO = dict(valores_lanza(*SALTO, (equis(3) - 0.05, PASEO, S + alto(3) - 0.08),
                         (equis(4) - 0.15, PASEO, S + alto(4)), 0.4))
RUMBO = pista((1, 6), (15, 6), (20, 32), (27, 32), (33, 44), (40, 44), (41, 34), (76, 34), (77, -10), (81, 36),
              (92, 36), (97, 36), (100, CAM + 14), (104, CAM + 14))
AGACHA = pista((1, 0.0), (28, 0.0), (30, 0.07), (34, 0.0), (77, 0.0), (80, 0.0), (84, 0.24), (86, 0.26), (87, 0.0),
               (91, 0.0), (92, 0.1), (93, 0.2), (96, 0.0), (97, 0.12), (99, 0.0), (101, 0.05), (102, 0.0), (104, 0.0))
SUBIDA = pista((1, 0.0), (97, 0.0), (99, 0.15), (101, 0.0), (104, 0.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro.
CABEZA = pista((1, (16, 0, 0)), (4, (22, 0, 0)), (12, (0, 0, 12)), (15, (0, 0, 12)), (26, (-22, 0, 0)),
               (28, (-22, 0, 0)), (34, (-34, 0, 0)), (40, (-34, 0, 0)), (41, (-8, 0, 0)), (46, (-24, 0, 0)),
               (49, (0, -8, 0)), (52, (-8, 0, 0)), (57, (-30, 0, 0)), (60, (-6, 8, 0)), (62, (-14, 0, 0)),
               (67, (-36, 0, 0)), (70, (-10, -8, 0)), (73, (-20, 0, 0)), (76, (-20, 0, 0)),
               (77, (0, 0, 0)), (81, (-34, 0, 20)), (85, (-26, 0, 10)),
               (89, (6, 0, 0)), (93, (16, 0, 0)), (96, (0, 0, 0)), (100, (-14, 8, 0)), (104, (-14, 8, 0)))
# Brazos: giro en x (- adelante y arriba) y en y (separación, simétrica).
CAIDO, VISERA = (4, 8), (-142, -8)
CLAVADAS = ((41, CAIDO), (46, CAIDO), (48, (-20, 60)), (52, CAIDO), (57, CAIDO), (59, (-20, 60)), (62, CAIDO),
            (67, CAIDO), (69, (-30, 74)), (73, CAIDO), (76, CAIDO))
SALTA = ((77, CAIDO), (80, CAIDO), (84, (62, 16)), (86, (68, 16)), (89, (-128, 14)), (93, (-60, 40)), (96, CAIDO),
         (97, (30, 14)), (99, (0, 164)), (101, (0, 146)), (102, (0, 150)), (104, (0, 150)))
BRAZO_I = pista((1, CAIDO), (4, (-20, 26)), (12, CAIDO), (28, CAIDO), (31, (20, 22)), (36, (0, 34)), (40, (0, 34)),
                *CLAVADAS, *SALTA)
BRAZO_D = pista((1, CAIDO), (4, (-20, 26)), (12, CAIDO), (28, CAIDO), (31, (20, 22)), (36, VISERA), (40, VISERA),
                *CLAVADAS, *SALTA)
PIERNAS = pista((1, (0, 0)), (86, (0, 0)), (88, (34, -30)), (90, (-46, -26)), (92, (0, 0)), (104, (0, 0)))
CADERA = 0.48


def ella(f):
    """Los pies de la técnica en cada pose."""
    if f < 77:
        p = (equis(0), PASEO, suelo(0, f) + 0.06 * respingo(f))
    elif f <= SALTO[0]:
        p = (*ARCO[SALTO[0]][:2], suelo(3, f))
    elif f < SALTO[1]:
        p = ARCO[f]
    else:
        p = (*ARCO[SALTO[1]][:2], suelo(4, f))
    return suma(p, (0, 0, SUBIDA(f)))


# Banderines: entran tumbados, dan un cuarto de vuelta y se clavan.
def sitio_banderin(i):
    return equis(i) + 0.14, 0.42


def banderin(i, inicio, f):
    """(sitio, vuelco en grados, forma) del banderín del peldaño `i`."""
    x, y = sitio_banderin(i)
    if f >= ACCIONES["sube"][0]:
        return (x, y, suelo(i, f)), 0.0, (1, 1, 1)
    f = max(f, inicio + 1)
    sitios, formas = valores_cae(inicio + 1, inicio + 10, (x - 0.9, y, S + alto(i) + (1.02 if i == 4 else 1.3)),
                                  (x, y, S + alto(i)))
    if f > inicio + 10:
        return (x, y, suelo(i, f)), 0.0, (1, 1, 1)
    n = f - inicio - 1
    crece = min(1, 0.4 + 0.3 * n)
    p, forma = sitios[n][1], formas[n][1]
    if f >= inicio + 6:
        p = (x, y, suelo(i, f))
    return p, 90 * (1 - min(1, n / 5) ** 3), tuple(crece * k for k in forma)


CIMBREA = {i: sigue([(1, 0.0)], valores_sacude(ini + 6, ini + 10, -11), [(77, 0.0)],
                    valores_sacude(*((92, 101) if i == 4 else (92, 97)), -15)) for i, ini, _, _ in BANDERINES}


def tela(f):
    """Vuelo de la tela, en grados: ondea al clavarse, mientras ella mira y tras el salto."""
    for a, b, fuerza in ((47, 52, 26), (58, 62, 26), (68, 73, 26), (78, 85, 34), (92, 101, 34)):
        if a < f < b:
            t = (f - a) / (b - a)
            return fuerza * sin(2 * pi * t * 1.5) * (1 - t)
    return 0.0


PLANTA = sigue([(1, 0.0)], valores_sacude(19, 27, 9), valores_sacude(47, 52, 8), valores_sacude(58, 62, 8),
               valores_sacude(68, 73, 10), [(77, 0.0)], valores_sacude(92, 98, 9))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara = 1.1 * ESCALA
    p = {f"n{i}": (equis(i), CENTRO - FONDO / 2 + 0.25, S + alto(i)) for i in range(NIVELES)}
    x, y = sitio_banderin(4)
    p.update(
        persona=(equis(0), PASEO, S + alto(0) + cara),
        recorre=(equis(5), TRAS, S + alto(5) + POSTE + 0.02),
        minimos=(x + 0.34, y, S + alto(4) + MASTIL - 0.3),
        sube=(*ARCO[SALTO[1]][:2], S + alto(4) + cara),
        foco=(equis(3), CENTRO - FONDO / 2, 1.05),
    )
    return {k: tuple(round(v, 4) for v in q) for k, q in p.items()}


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


# Piezas ----------------------------------------------------------------------------------------------


def hacer_peldano(parent, i):
    """Bloque hasta el suelo con tapa clara, canto de latón, junta y sus muescas. Brota y se hunde."""
    color, h = AZULES[i], alto(i)
    claro = tinte(color, "#ffffff", 0.5)
    g = group(f"Peldaño {i}", parent)
    c = group("Crece", g)
    cuerpo = h - 0.06
    box(c, (0, 0, cuerpo / 2), (ANCHO - 0.02, FONDO, cuerpo), color, 0.03)
    box(c, (0, -0.01, h - 0.035), (ANCHO, FONDO + 0.06, 0.07), claro, 0.022)
    delante = -FONDO / 2
    box(c, (0, delante - 0.045, h - 0.035), (ANCHO - 0.08, 0.022, 0.03), brass(), 0.008)
    if i:
        # Tablero rehundido del frente, con marco del mismo tono, y las muescas arriba.
        oscuro = tinte(color, CARA, 0.24)
        box(c, (0, delante - 0.004, h - 0.3), (0.76, 0.02, 0.32), oscuro, 0.008)
        paso = 0.135
        for k in range(i):
            box(c, ((k - (i - 1) / 2) * paso, delante - 0.02, h - 0.3), (0.075, 0.035, 0.24), PORCELANA, 0.014)
        for z in [0.16] + [0.16 + SUBE * k for k in range(1, i)]:  # juntas de las hiladas
            if z < h - 0.5:
                box(c, (0, delante - 0.002, z + 0.2), (ANCHO - 0.03, 0.012, 0.018), oscuro, 0.004)
        # Contrahuella, la cara que mira a quien sube: listón de sombra bajo la tapa.
        box(c, (-ANCHO / 2 + 0.008, -0.01, h - 0.085), (0.02, FONDO - 0.06, 0.03), oscuro, 0.006)
    graba(c, "scale", lambda f: (1, 1, max(HIDE, CRECE[i](f))) if CRECE[i](f) > 0.01 else (HIDE,) * 3)
    graba(g, "location", lambda f: (equis(i), CENTRO, S + hunde(i, f)))


def hacer_brillo(parent):
    """El peldaño 4 encendido: el mismo bloque, un poco mayor y más claro, que se alterna con el normal."""
    h = alto(4)
    ve = group("Peldaño 4 encendido", parent)
    g = group("Luz", ve)
    box(g, (0, 0, (h - 0.07) / 2), (ANCHO, FONDO + 0.03, h - 0.07), lit("#8fd0ff", 0.55), 0.03)
    box(g, (0, -0.01, h - 0.033), (ANCHO + 0.02, FONDO + 0.09, 0.078), lit("#e4f5ff", 0.7), 0.022)
    for k in range(4):
        box(g, ((k - 1.5) * 0.135, -FONDO / 2 - 0.03, h - 0.3), (0.085, 0.035, 0.26), CARA, 0.014)
    graba(g, "location", lambda f: (equis(4), CENTRO, S + hunde(4, f)))
    visible(ve, (93, 94), (96, 104))


def hacer_barandilla(parent):
    """Seis postes de latón con su bola y el pasamanos en cinco tramos, con una guía fina a media altura."""
    largo = hypot(ANCHO, SUBE)
    for i in range(NIVELES):
        p = group("Poste", parent)
        cyl(p, (0, 0, POSTE / 2), 0.032, POSTE, brass(), 0.008, n=20)
        cyl(p, (0, 0, 0.02), 0.075, 0.04, brass(), 0.01, n=28)
        ball(p, (0, 0, POSTE), 0.062, brass(), n=20)
        sale = sigue([(1, HIDE)], valores_gesto(28 + i, 33 + i, HIDE, 1.0, 0, 0.1))
        graba(p, "scale", lambda f, sale=sale: (1, 1, sale(f)) if sale(f) > 0.01 else (HIDE,) * 3)
        graba(p, "location", lambda f, i=i: (equis(i), TRAS, suelo(i, f)))
        if i == NIVELES - 1:
            continue
        for z, r in ((POSTE, 0.036), (POSTE * 0.52, 0.018)):
            t = group("Pasamanos", parent)
            cyl(t, (largo / 2, 0, 0), r, largo, brass(), 0.004, (0, pi / 2, 0), n=20)
            estira = sigue([(1, HIDE)], valores_gesto(31 + i, 35 + i, HIDE, 1.0, 0, 0))

            def desnivel(f, i=i):  # lo que sube hasta el poste siguiente: el pasamanos no se suelta cuando uno se hunde
                return suelo(i + 1, f) - suelo(i, f)
            graba(t, "scale", lambda f, e=estira, d=desnivel: (e(f) * hypot(ANCHO, d(f)) / largo, 1, 1)
                  if e(f) > 0.01 else (HIDE,) * 3)
            graba(t, "rotation_euler", lambda f, d=desnivel: (0, -atan2(d(f), ANCHO), 0))
            graba(t, "location", lambda f, i=i, z=z: (equis(i), TRAS, suelo(i, f) + z))


def hacer_banderin(parent, i, inicio, color, detalle):
    """Mástil con peana de latón y tela en dos hojas, con tantas cuentas como su nivel."""
    ve = group(f"Banderín {i}", parent)
    g = group("Sitio", ve)
    m = group("Mástil", g)
    cyl(m, (0, 0, 0.018), 0.15, 0.036, brass(), 0.012, n=36)
    cyl(m, (0, 0, 0.06), 0.06, 0.06, brass(), 0.012, n=24, top=0.04)
    cyl(m, (0, 0, MASTIL / 2), 0.03, MASTIL, brass("#c9ccd2"), 0.006, n=18)
    ball(m, (0, 0, MASTIL), 0.062, brass(), n=20)
    a = group("Tela", m, (0.02, 0, MASTIL - 0.3))
    box(a, (0.16, 0, 0), (0.34, 0.032, 0.48), color, 0.012)
    b = group("Punta", a, (0.32, 0, 0))
    box(b, (0.13, 0, 0), (0.28, 0.032, 0.48), color, 0.012)
    for s in (-1, 1):  # las dos colas
        box(b, (0.29, 0, s * 0.16), (0.13, 0.03, 0.16), color, 0.012)
    for z in (-0.23, 0.23):  # vivos de arriba y de abajo
        box(a, (0.16, 0, z), (0.35, 0.042, 0.028), detalle, 0.006)
        box(b, (0.13, 0, z), (0.28, 0.042, 0.028), detalle, 0.006)
    for z in (-0.18, 0.18):
        ring(m, (0, 0, MASTIL - 0.3 + z), 0.04, 0.012, brass(), rot=Z)
    for k in range(i):
        donde, x = (a, 0.11 + 0.13 * k) if k < 2 else (b, 0.05 + 0.13 * (k - 2))
        ball(donde, (x, -0.018, 0), (0.046, 0.024, 0.046), detalle, n=18)
    graba(g, "location", lambda f: banderin(i, inicio, f)[0])
    graba(g, "rotation_euler", lambda f: (0, deg(banderin(i, inicio, f)[1]), 0))
    graba(g, "scale", lambda f: banderin(i, inicio, f)[2])
    graba(m, "rotation_euler", lambda f: (0, deg(CIMBREA[i](f)), 0))
    graba(a, "rotation_euler", lambda f: (0, 0, deg(tela(f))))
    # La tela viaja recogida contra el mástil y se despliega al clavarse.
    abre = sigue([(1, 0.16), (inicio, 0.16)], valores_gesto(inicio + 7, inicio + 10, 0.16, 1.0, 0, 0.12))
    graba(a, "scale", lambda f: (abre(f), 1, 1))
    graba(b, "rotation_euler", lambda f: (0, 0, deg(-1.6 * tela(f - 1) if f > 1 else 0)))
    visible(ve, (inicio + 1, 76), *([(77, FIN)] if i == 4 else []))


def hacer_tecnica(parent):
    """La técnica: chaleco ocre con bolsillos sobre camisa clara, cinturón y moño castaño."""
    raiz = group("Técnica", parent)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    tronco = group("Tronco", c)
    for s in (-1, 1):
        p = group("Pierna", c)
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "location", lambda f, s=s: (s * 0.1, 0, CADERA - AGACHA(f)))
        graba(p, "scale", lambda f: (1, 1, 1 - AGACHA(f) / CADERA))
        graba(p, "rotation_euler", lambda f, s=s: (deg(PIERNAS(f)[s > 0]), 0, 0))
        b = group("Brazo", tronco, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.08, CAMISA, n=18)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CAMISA, 0.02, top=0.074)
        cyl(b, (0, 0, -0.35), 0.067, 0.035, OCRE_2, 0.008)
        ball(b, (0, 0, -0.43), 0.072, PIEL, n=18)
        giro = BRAZO_D if s > 0 else BRAZO_I
        graba(b, "rotation_euler", lambda f, s=s, g=giro: (deg(g(f)[0]), deg(-s * g(f)[1]), 0))
    cyl(tronco, (0, 0, 0.68), 0.205, 0.46, CAMISA, 0.08, top=0.165)
    cyl(tronco, (0, 0, 0.69), 0.222, 0.4, OCRE, 0.06, top=0.185)
    box(tronco, (0, -0.206, 0.69), (0.05, 0.03, 0.36), CAMISA, 0.01, (deg(5), 0, 0))
    for s in (-1, 1):
        box(tronco, (s * 0.105, -0.198, 0.6), (0.1, 0.034, 0.1), OCRE_2, 0.012, (0, 0, deg(24 * s)))
    cyl(tronco, (0, 0, 0.475), 0.225, 0.05, ink, 0.012)
    box(tronco, (0, -0.222, 0.475), (0.07, 0.02, 0.05), brass(), 0.008)
    cyl(tronco, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", tronco, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    ball(n, (0, 0.13, 0.41), 0.1, PELO, n=20)
    ring(n, (0, 0.11, 0.345), 0.075, 0.018, OCRE, rot=(deg(-20), 0, 0))
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=14)
    graba(raiz, "location", ella)
    graba(c, "rotation_euler", lambda f: (0, 0, deg(RUMBO(f))))
    graba(tronco, "location", lambda f: (0, 0, -AGACHA(f)))
    graba(tronco, "rotation_euler", lambda f: (deg(AGACHA(f) * 95), 0, 0))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))


def hacer_huella(parent):
    """El hueco de la escalera en el suelo, a la vista antes de que brote: placa oscura con marco y seis losetas."""
    box(parent, (0, CENTRO, S + 0.006), (NIVELES * ANCHO + 0.12, FONDO + 0.14, 0.024), brass(), 0.008)
    for i in range(NIVELES):
        losa = tinte(SOMBRA, AZULES[i], 0.35)
        box(parent, (equis(i), CENTRO, S + 0.012), (ANCHO - 0.05, FONDO + 0.02, 0.024), losa, 0.006)


def hacer_contexto(parent):
    """Delante: planta en maceta, caja de herramientas de latón y nogal y dos planos enrollados. Acusan los golpes."""
    m = group("Planta", parent, (1.98, -1.62, S))
    cyl(m, (0, 0, 0.17), 0.17, 0.34, BARRO, 0.03, top=0.225)
    ring(m, (0, 0, 0.325), 0.22, 0.024, BARRO)
    cyl(m, (0, 0, 0.325), 0.195, 0.02, "#5a3a2a", 0.004)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, largo) in enumerate(((20, 5, 0.62), (100, 24, 0.5), (170, 22, 0.54), (250, 26, 0.46),
                                             (320, 24, 0.5), (60, 44, 0.36), (215, 46, 0.34))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, largo * 0.45), 0.013, largo * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, largo), (0.03, 0.095, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    graba(mata, "rotation_euler", lambda f: (deg(0.5 * PLANTA(f)), deg(PLANTA(f)), 0))

    t = group("Caja de herramientas", parent, Z, (0, 0, deg(CAM + 12)))
    box(t, (0, 0, 0.15), (0.66, 0.32, 0.26), OCRE, 0.035)
    box(t, (0, 0, 0.29), (0.69, 0.35, 0.05), OCRE_2, 0.018)
    for s in (-1, 1):
        box(t, (s * 0.2, -0.17, 0.25), (0.07, 0.03, 0.12), brass(), 0.01)
        box(t, (s * 0.16, 0, 0.36), (0.035, 0.05, 0.12), brass("#c9ccd2"), 0.01)
    cyl(t, (0, 0, 0.42), 0.032, 0.4, "#6b4630", 0.01, (0, pi / 2, 0), n=20)
    box(t, (0, -0.165, 0.11), (0.5, 0.012, 0.018), OCRE_2, 0.004)
    graba(t, "location", lambda f: (-0.35, -1.72, S + 0.1 * respingo(f)))

    p = group("Planos", parent, Z, (0, 0, deg(CAM + 30)))
    for y, z, largo, color in ((-0.08, 0.075, 0.86, PLANO), (0.09, 0.075, 0.74, NIEBLA), (0.0, 0.2, 0.66, PLANO)):
        cyl(p, (0, y, z), 0.075, largo, color, 0.012, (0, pi / 2, 0), n=28)
        cyl(p, (0, y, z), 0.05, largo + 0.012, CARA, 0.004, (0, pi / 2, 0), n=24)
        cyl(p, (0.1, y, z), 0.08, 0.05, brass(), 0.006, (0, pi / 2, 0), n=28)
    graba(p, "location", lambda f: (0.82, -1.86, S + 0.07 * respingo(f - 1 if f > 1 else f)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    hacer_huella(parent)
    for i in range(NIVELES):
        hacer_peldano(parent, i)
    hacer_brillo(parent)
    hacer_barandilla(parent)
    for fila in BANDERINES:
        hacer_banderin(parent, *fila)
    hacer_tecnica(parent)
    hacer_contexto(parent)
    return dict(ACCIONES)
