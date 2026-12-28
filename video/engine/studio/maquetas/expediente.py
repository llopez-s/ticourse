"""El expediente: la lista de medidas se firma y se guarda, pero un día alguien la abre y pide lo que hay detrás.

Una carpeta ciruela enorme, con tapa de bisagra y cierre de latón, sobre un atril en un escritorio de nogal. A la
izquierda, un flexo marfil y una taza; a la derecha, una pila de carpetas menores con una lupa de latón encima; delante,
la pluma. No hay letras: los papeles llevan renglones y trazos.

- `firma`: la pluma escribe un trazo en la última hoja, cae el sello menta y la tapa se cierra con un bote.
- `abre`: carpeta cerrada, con polvo y una telaraña. Baja la lupa, barre el polvo (tres motas salen rodando), la tapa
  se abre y las hojas suben en abanico.
- `saca`: de la carpeta salen en arco la tablilla de instrucciones y una hoja con pieza ámbar y sello menta, y se
  plantan de pie delante; el flexo gira para iluminarlas.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  firma  1 la pluma baja y escribe el trazo (3-10)                                            reposo 11-12
        13 la pluma se tumba en la mesa (17) y cae el sello (golpea en 18)                    reposo 20
        21 la tapa cae (25), bota y el cierre salta a su sitio (29)                           reposo 30-32
  abre  33 baja la lupa y se para sobre la tapa polvorienta                                   reposo 41-42
        43 barre de izquierda a derecha: el polvo se va y las tres motas ruedan a la mesa     reposo 52
        53 salta el cierre, se abre la tapa y las hojas suben en abanico; la lupa descansa    reposo 61-62
  saca  63 sale la tablilla y se planta a la izquierda (71)                                   reposo 74
        75 sale la hoja y se planta a la derecha (82)                                         reposo 85
        86 el flexo gira, se encienden los dos focos (89) y las piezas dan un bote            reposo 92-94
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.45, -16, 20)
ACCIONES = dict(firma=[1, 32], abre=[33, 62], saca=[63, 94])
# La pluma en el aire, el sello al caer, el bote de la tapa, la lupa y las motas de camino, la tapa pasada, las dos
# piezas en lo alto del arco y el flexo pasado de giro.
EXTREMOS = [6, 15, 22, 27, 36, 47, 58, 60, 70, 81, 89]
# El sello de la firma, puesto; la tapa, abierta; la tablilla y la hoja, plantadas y quietas.
LATE_ANCHORS = {"firma": 18, "abre": 60, "tablilla": 74, "hoja": 85, "sello1": 85, "saca": 85}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "carpeta": (-0.57, -0.7985, 1.0157),  # el frente de la carpeta, junto al cierre (siempre)
    "tablilla": (-1.7338, -1.0681, 1.5192),  # la hoja de la tablilla (74-94)
    "hoja": (1.5462, -1.0681, 2.0296),  # los renglones de la hoja, arriba (85-94)
    "sello1": (1.7692, -1.132, 1.1712),  # el sello menta de la hoja que sale en `saca` (85-94)
    "firma": (0.71, -0.1542, 1.2549),  # el sello de la lista firmada (18-22); después lo tapa la carpeta cerrada
    "abre": (0.05, 1.6211, 3.4009),  # el borde de la tapa abierta (1-20 y 60-94)
    "saca": (1.4347, -1.0361, 1.6352),  # la pieza ámbar de la hoja (85-94)
    "foco": (0.05, 0.0182, 1.5983),  # el centro de la carpeta
}

S = 0.35
T = 0.8  # tablero del escritorio
RADIO = 2.93  # la peana, para dejar aire a los lados con esta cámara
FIN = ACCIONES["saca"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
CAM = CAMERA[2]

CIRUELA, CIRUELA_2, CIRUELA_3 = "#6d3b5e", "#8a5478", "#4d2742"
MARFIL, MARFIL_2, RENGLON = "#f7efdc", "#e8dcc0", "#a9a08f"
NOGAL, NOGAL_2, NOGAL_3 = "#7a5138", "#93654a", "#573725"
MADERA = "#a87a47"
AMBAR = "#f0a73c"
TINTA, TINTA_2 = "#2c4470", "#4a68a0"
POLVO, POLVO_2 = "#b9b3ad", "#d0cbc5"
CAFE = "#5a3524"

# El atril y la carpeta comparten el grupo inclinado; dentro, la carpeta va de y = -1 (delante) a y = 1 (bisagra).
INCLINA = 12.0
ATRIL = (0.05, 0.22, T + 0.33)
LARGO, HONDO = 2.6, 2.0
PAGINA = 0.2  # altura de la última hoja
BISAGRA = (0.0, 0.96, 0.27)
ABIERTA = 118.0
HOJAS = 5
ABANICO = (44.0, 60.0, 76.0, 90.0, 102.0)
SELLO = (0.66, -0.34, PAGINA)
TABLILLA, HOJA = (-1.72, -1.02, T), (1.56, -1.02, T)
FLEXO = (-1.98, 0.86, T)
PILA = (1.88, 0.76)
LUPA_FIN = (1.86, 0.8, T + 0.6)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mundo(p):
    """Un punto de la carpeta, en la maqueta."""
    y, z = gira(p[1:], INCLINA)
    return suma((p[0], y, z), ATRIL)


def en_tapa(x, lejos, fuera, grados):
    """Un punto de la tapa abierta `grados`: a `lejos` de la bisagra y separado `fuera` de su cara interior."""
    c, s = cos(deg(grados)), sin(deg(grados))
    return x, BISAGRA[1] - lejos * c - fuera * s, BISAGRA[2] + lejos * s - fuera * c


def eje(d):
    """Giro que lleva el eje +z a la dirección `d`."""
    n = hypot(*d)
    return -asin(d[1] / n), atan2(d[0], d[2]), 0


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return eje(tuple(-v for v in d))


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


# La tapa: grados de apertura. Cae acelerando, bota dos veces y se queda.
TAPA = sigue([(1, ABIERTA), (20, ABIERTA), (21, ABIERTA + 4), (22, 108.0), (23, 82.0), (24, 44.0), (25, 0.0),
              (26, 11.0), (27, 14.0), (28, 9.0), (29, 0.0)],
             valores_gesto(54, 61, 0.0, ABIERTA, 0, 0.05), [(63, ABIERTA)],
             *([(f, ABIERTA + v) for f, v in valores_sacude(a, a + 7, 3)] for a in (65, 76)))
# El cierre: 0 abrochado, 105 suelto hacia delante.
CIERRE = sigue([(1, 105.0)], valores_gesto(25, 29, 105.0, 0.0, 0.1, 0.0), [(33, 0.0)],
               valores_gesto(53, 57, 0.0, 105.0, 0.1, 0.12), [(63, 105.0)])
# Las hojas vueltas: en `firma`, contra la tapa; después, en abanico.
SUELTAS = [sigue([(1, ABIERTA - 4 - 3 * (HOJAS - 1 - k)), (32, 0.0), (33, 0.0)],
                 valores_gesto(55 + k // 2, 61, 0.0, ABANICO[k], 0, 0.14)) for k in range(HOJAS)]
# En `saca` se apartan hacia atrás para dejar paso a cada pieza.
APARTA = pista((63, 0.0), (66, 26.0), (69, 22.0), (72, -4.0), (74, 0.0), (75, 0.0), (77, 26.0), (80, 22.0), (83, -4.0),
               (85, 0.0))


def hoja_suelta(k, f):
    """Grados de la hoja `k`: nunca más abierta que la tapa."""
    return max(0.0, min(SUELTAS[k](f) + APARTA(f) * (1 - 0.15 * k), TAPA(f) - 3 - 2 * (HOJAS - 1 - k)))


# El golpe de la tapa y los saltos de las piezas sacuden el atril, la taza y la pila.
BOTE = {18: (0.4, 2), 25: (1.0, 4), 71: (0.7, 3), 82: (0.7, 3), 87: (0.4, 4)}  # pose: (fuerza, poses que dura)


def bote(f, retraso=0):
    """Salto de lo que hay en la mesa (0 a 1) tras cada golpe."""
    for golpe_, (fuerza, dura) in BOTE.items():
        n = f - golpe_ - (retraso if dura > 3 else 0)
        if 0 < n < dura:
            return fuerza * sin(pi * n / dura)
    return 0.0


# La pluma: el origen es la punta. Escribe en la página y se tumba delante de la carpeta.
TRAZO = [(-1.0, -0.42), (-0.82, -0.08), (-0.72, -0.62), (-0.52, -0.16), (-0.42, -0.6), (-0.22, -0.24), (-0.1, -0.56),
         (0.12, -0.36), (0.3, -0.46)]
ESCRIBE = 2  # pose en que la punta toca el papel; después, un punto por pose
EJE_ESCRIBE, EJE_MESA = (0.42, 0.3, 0.86), (1.0, 0.02, 0.0)
TUMBADA = (-0.82, -1.27, T + 0.085)


def pluma(f):
    """(punta, dirección) de la pluma."""
    papel = [mundo((x, y, PAGINA + 0.02)) for x, y in TRAZO]
    if f > 32:
        return TUMBADA, EJE_MESA
    if f < ESCRIBE:
        return suma(papel[0], (0, 0, 0.32)), EJE_ESCRIBE
    n = f - ESCRIBE
    if n < len(papel):
        baile = 0.1 * (-1) ** n
        return papel[n], suma(EJE_ESCRIBE, (baile, baile / 2, 0))
    alta = suma(papel[-1], (-0.1, -0.1, 0.3))
    sube = pista((ESCRIBE + len(papel) - 1, papel[-1]), (11, alta), (12, alta))
    if f <= 12:
        return sube(f), EJE_ESCRIBE
    camino = dict(valores_lanza(12, 17, alta, TUMBADA, 0.3))
    p = camino[min(f, 17)]
    return suma(p, (0, 0, 0.1 * bote(f) if f > 18 else 0)), mezcla(EJE_ESCRIBE, EJE_MESA, suave(min(1, (f - 12) / 5)))


# La lupa: el origen es el centro del aro; el mango sale hacia +x.
LUPA = pista((1, LUPA_FIN), (32, LUPA_FIN), (33, (0.7, -0.5, 3.0)), (34, (0.74, -0.5, 3.04)),
             (39, (-0.82, -0.62, 1.82)),
             (41, (-0.8, -0.6, 1.9)), (42, (-0.8, -0.6, 1.9)), (44, (-0.92, -0.62, 1.86)), (49, (1.02, -0.62, 1.86)),
             (51, (1.3, -0.3, 2.0)), (52, (1.3, -0.3, 2.0)), (56, LUPA_FIN), (FIN, LUPA_FIN))
TUMBO, ENMANO = (0.0, 0.0, -52.0), (48.0, 0.0, -24.0)
LUPA_G = pista((1, TUMBO), (32, TUMBO), (33, (62.0, 0.0, 14.0)), (39, ENMANO), (42, ENMANO), (44, (40.0, -12.0, -12.0)),
               (49, (52.0, 14.0, -34.0)), (52, (44.0, 0.0, -40.0)), (56, TUMBO), (FIN, TUMBO))


def barrido(x):
    """Pose en que la lupa pasa por la x dada mientras barre."""
    return next((f for f in range(44, 50) if LUPA(f)[0] >= x - 0.1), 49)


# Motas: ruedan por la tapa hasta su borde derecho y caen a la mesa.
MOTAS = ((-0.5, -0.05, 0.17, (1.86, -0.98)), (0.12, -0.5, 0.2, (2.12, -0.52)), (0.62, 0.05, 0.16, (1.72, -0.5)))


def mota(i, f):
    """(sitio, vueltas en grados) de la mota `i`."""
    x, y, r, (fx, fy) = MOTAS[i]
    sobre = BISAGRA[2] + 0.03 + r * 0.9
    sale, borde = 45 + i, LARGO / 2 + 0.12
    if f <= sale:
        return mundo((x, y, sobre)), 0.0
    if f <= sale + 3:
        q = x + (borde - x) * ((f - sale) / 3) ** 1.3
        return mundo((q, y, sobre + 0.07 * sin(pi * (f - sale) / 3))), (q - x) / r * 57.3
    a, b = mundo((borde, y, sobre)), (fx, fy, T + r * 0.9)
    t = min(1, (f - sale - 3) / 3)
    return (*mezcla(a[:2], b[:2], t), a[2] + (b[2] - a[2]) * t * t), (borde - x) / r * 57.3 + 150 * t


# Las piezas que salen de la carpeta: arco, giro y asiento.
TALLA = 1.16  # de las dos piezas
SALIDAS = ((64, 71, TABLILLA, -0.35), (75, 82, HOJA, 0.4))


def pieza(i, f):
    """(sitio, vuelco, forma) de la tablilla (0) o de la hoja (1)."""
    a, b, fin, x = SALIDAS[i]
    if f >= b:
        k = dict((g, v[2]) for g, v in valores_cae(b - 5, b + 3, fin, fin)[1]).get(f, 1)
        alto = 0.14 * bote(f) if f > 86 else 0
        return suma(fin, (0, 0, alto)), 0.0, tuple(TALLA * q for q in ((2 - k if k < 1 else 1), 1, k))
    camino = dict(valores_lanza(a, b, mundo((x, -0.72, PAGINA + 0.12)), fin, 0.62))
    n = max(0, f - a)
    crece = min(1, 0.4 + 0.15 * n)
    return camino[max(f, a)], -78 * (1 - suave(min(1, n / (b - a)))), (crece * TALLA,) * 3


BALANCEO = [sigue([(1, 0.0)], valores_sacude(b, b + 3 + 1, 5), valores_sacude(86, 91, 4)) for _, b, _, _ in SALIDAS]

# El flexo: giro de todo el brazo y hacia dónde mira la pantalla.
FLEXO_G = sigue([(1, 0.0)], valores_gesto(33, 40, 0.0, 14.0, 0.1, 0.1),
                valores_gesto(53, 60, 14.0, 0.0, 0.1, 0.1), [(63, 0.0)], valores_gesto(86, 91, 0.0, 44.0, 0.16, 0.12))
MIRA = pista((1, (0.55, -0.3, -0.8)), (63, (0.55, -0.3, -0.8)), (85, (0.55, -0.3, -0.8)), (87, (0.75, -0.1, -0.65)),
             (89, (0.0, -0.5, -0.8)), (91, (0.1, -0.42, -0.85)), (FIN, (0.1, -0.42, -0.85)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    def plantada(p, sitio):  # punto de la cara de una pieza de pie: (x, alto)
        dx, dy = gira((p[0] * TALLA, -0.05), CAM)
        return sitio[0] + dx, sitio[1] + dy, sitio[2] + p[1] * TALLA
    p = dict(
        carpeta=mundo((-0.62, -1.02, 0.1)),
        tablilla=plantada((0.0, 0.62), TABLILLA),
        hoja=plantada((0.0, 1.06), HOJA),
        sello1=plantada((0.2, 0.32), HOJA),
        firma=mundo(SELLO),
        abre=mundo(en_tapa(0.0, 1.88, 0.0, ABIERTA)),
        saca=plantada((-0.1, 0.72), HOJA),
        foco=mundo((0, -0.1, 0.5)),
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


def visto(par, sitio, r, giro=Z):
    """Sello redondo menta con canto claro y un visto en relieve. Mira a +z."""
    g = group("Sello", par, sitio, giro)
    cyl(g, (0, 0, 0.018), r, 0.036, lit(mint, 0.45), 0.01, n=56)
    ring(g, (0, 0, 0.036), r * 0.84, 0.012, PORCELANA)
    line(g, [(x * r, y * r, 0.042) for x, y in ((-0.42, 0.02), (-0.1, -0.32), (0.46, 0.36))], 0.1 * r, PORCELANA)
    return g


def hacer_mesa(parent):
    """Escritorio de nogal con tres cajones de tirador redondo, vade y canto claro."""
    box(parent, (0, 0, T - 0.05), (4.7, 2.8, 0.1), NOGAL, 0.035)
    box(parent, (0, 0, T - 0.115), (4.6, 2.7, 0.04), brass(), 0.012)
    box(parent, (0, 0.02, S + 0.18), (4.36, 2.46, 0.32), NOGAL_3, 0.03)
    for i in range(3):
        x = (i - 1) * 1.44
        box(parent, (x, -1.215, S + 0.185), (1.36, 0.04, 0.24), NOGAL_2, 0.018)
        box(parent, (x, -1.237, S + 0.185), (1.2, 0.012, 0.13), NOGAL, 0.005)
        cyl(parent, (x, -1.265, S + 0.185), 0.045, 0.06, brass(), 0.012, FRONT, n=24)
    for y in (-0.7, 0.0, 0.7):  # cajoneras del lado que se ve
        box(parent, (-2.185, y, S + 0.18), (0.02, 0.6, 0.2), NOGAL, 0.008)
    for y in (-0.95, 0.95):  # vetas
        box(parent, (0, y, T + 0.0005), (4.5, 0.012, 0.003), NOGAL_3, 0.001)
    box(parent, (0.05, -0.36, T + 0.006), (3.0, 1.96, 0.012), CARA, 0.005)


def hacer_atril(parent):
    """Atril inclinado de madera con labio y dos patas de latón. Devuelve el grupo de la carpeta, que bota."""
    g = group("Atril", parent, ATRIL, (deg(INCLINA), 0, 0))
    box(g, (0, 0, -0.045), (2.84, 2.14, 0.07), MADERA, 0.025)
    box(g, (0, -1.05, 0.0), (2.84, 0.06, 0.12), NOGAL_2, 0.02)
    for x in (-1.2, 1.2):
        alto = mundo((x, 0.94, -0.08))[2] - T
        cyl(parent, (ATRIL[0] + x, ATRIL[1] + 0.94, T + alto / 2), 0.05, alto, brass(), 0.01, n=24)
        cyl(parent, (ATRIL[0] + x, ATRIL[1] + 0.94, T + 0.02), 0.1, 0.04, brass(), 0.01, n=28)
        box(parent, (ATRIL[0] + x, ATRIL[1] - 0.05, T + 0.03), (0.08, 1.9, 0.06), NOGAL_3, 0.015)
    c = group("Carpeta", g)
    graba(c, "location", lambda f: (0, 0, 0.05 * bote(f) if f < 32 else 0))
    return c


def hacer_carpeta(c):
    """Base, taco de hojas, última hoja con su trazo y su sello, hojas vueltas, tapa y cierre."""
    box(c, (0, 0, 0.035), (LARGO, HONDO, 0.07), CIRUELA, 0.025)
    box(c, (0, 0.985, 0.15), (LARGO, 0.05, 0.26), CIRUELA_3, 0.02)  # lomo
    cyl(c, (0, BISAGRA[1] + 0.03, BISAGRA[2]), 0.036, LARGO - 0.3, brass(), 0.008, (0, pi / 2, 0), n=20)
    for i in range(4):  # taco de hojas, con cantos desiguales
        ancho = 2.36 - 0.03 * (i % 2)
        box(c, (0.01 * (-1) ** i, -0.02, 0.085 + i * 0.03), (ancho, 1.76, 0.026), (MARFIL, MARFIL_2)[i % 2], 0.006)
    box(c, (0, -0.02, PAGINA - 0.006), (2.34, 1.74, 0.012), MARFIL, 0.004)
    for k in range(4):  # renglones, cada uno con su marca
        y = 0.68 - 0.17 * k
        box(c, (-0.98, y, PAGINA + 0.004), (0.08, 0.08, 0.008), CIRUELA_2, 0.003)
        box(c, (0.02 - 0.09 * (k % 2), y, PAGINA + 0.003), (1.72 - 0.18 * (k % 2), 0.05, 0.007), RENGLON, 0.003)
    box(c, (-0.35, -0.72, PAGINA + 0.003), (1.5, 0.018, 0.006), CIRUELA_2, 0.002)
    for i, (a, b) in enumerate(zip(TRAZO, TRAZO[1:])):  # el trazo de la pluma
        t = group("Trazo", c)
        line(t, [(*a, PAGINA + 0.014), (*b, PAGINA + 0.014)], 0.03, TINTA)
        ball(t, (*b, PAGINA + 0.014), 0.031, TINTA, n=12)
        visible(t, (ESCRIBE + 1 + i, FIN))
    ve = group("Sello a la vista", c)
    s = visto(ve, SELLO, 0.33, (0, 0, deg(-12)))
    sitios, formas = (sigue(v) for v in valores_cae(14, 20, suma(SELLO, (0.1, 0, 1.7)), SELLO))
    graba(s, "location", sitios)
    graba(s, "scale", formas)
    graba(s, "rotation_euler", lambda f: (deg(-70 * (1 - min(1, max(0, f - 14) / 4))), 0, deg(-12)))
    visible(ve, (15, FIN))

    for k in range(HOJAS):
        h = group("Hoja suelta", c, (0, 0.85, PAGINA + 0.004 + 0.005 * k))
        ancho, largo = 2.3 - 0.05 * k, 1.72 - 0.04 * k
        box(h, (0, -largo / 2, 0), (ancho, largo, 0.01), (MARFIL, MARFIL_2)[k % 2], 0.004)
        for j in range(3):  # renglones del dorso, junto al borde que asoma
            box(h, (-0.1 * j, -largo + 0.12 + 0.13 * j, -0.007), (ancho - 0.5 - 0.2 * j, 0.04, 0.006), RENGLON, 0.002)
        graba(h, "rotation_euler", lambda f, k=k: (deg(-hoja_suelta(k, f)), 0, 0))

    t = group("Tapa", c, BISAGRA)
    box(t, (0, -0.98, 0.0), (LARGO, 1.98, 0.06), CIRUELA, 0.025)
    box(t, (0, -0.98, -0.031), (LARGO - 0.14, 1.84, 0.012), CIRUELA_2, 0.005)
    box(t, (0, -0.52, -0.045), (LARGO - 0.24, 0.86, 0.018), CIRUELA_3, 0.006)  # bolsillo interior
    box(t, (0, -0.95, -0.055), (LARGO - 0.24, 0.03, 0.02), brass(), 0.006)
    box(t, (0.0, -0.95, 0.036), (1.36, 0.62, 0.022), brass(), 0.012)  # tarjetero de fuera
    box(t, (0.0, -0.95, 0.046), (1.24, 0.5, 0.016), MARFIL, 0.006)
    for y, w in ((-0.86, 0.9), (-1.02, 0.62)):
        box(t, (0, y, 0.056), (w, 0.05, 0.008), RENGLON, 0.003)
    for x in (-1, 1):  # cantoneras y nervios
        box(t, (x * 1.19, -1.86, 0.002), (0.24, 0.24, 0.074), brass(), 0.02)
        box(t, (x * 1.19, -0.12, 0.002), (0.24, 0.24, 0.074), brass(), 0.02)
        box(t, (x * 0.95, -0.98, 0.033), (0.03, 1.5, 0.014), CIRUELA_3, 0.005)
    graba(t, "rotation_euler", lambda f: (deg(-TAPA(f)), 0, 0))

    z = group("Cierre", c, (0, -1.04, 0.09))
    cyl(z, Z, 0.042, 0.62, brass(), 0.01, (0, pi / 2, 0), n=20)
    box(z, (0, -0.03, 0.12), (0.5, 0.045, 0.26), brass(), 0.016)
    box(z, (0, 0.1, 0.236), (0.5, 0.3, 0.045), brass(), 0.016)
    cyl(z, (0, 0.13, 0.27), 0.075, 0.05, brass(rims), 0.015, n=28)
    box(z, (0, -0.056, 0.12), (0.3, 0.012, 0.12), brass("#f0c27a"), 0.005)
    graba(z, "rotation_euler", lambda f: (deg(CIERRE(f)), 0, 0))
    return t


def hacer_suciedad(c):
    """Capa de polvo y telaraña, solo en `abre`: el polvo se va al paso de la lupa."""
    arriba = BISAGRA[2] + 0.035
    ve = group("Polvo", c)
    for i, (x, y, a, b) in enumerate(((-0.95, 0.4, 0.34, 0.4), (-0.7, -0.5, 0.42, 0.34), (-0.2, 0.3, 0.46, 0.42),
                                      (0.1, -0.35, 0.4, 0.4), (0.5, 0.42, 0.4, 0.34), (0.75, -0.3, 0.36, 0.38),
                                      (1.0, 0.25, 0.26, 0.44))):
        g = group("Mancha", ve, (x, y, arriba))
        ball(g, (0, 0, 0.0), (a, b, 0.05), (POLVO, POLVO_2)[i % 2], n=28)
        ball(g, (a * 0.5, -b * 0.4, 0.01), (a * 0.5, b * 0.5, 0.055), (POLVO_2, POLVO)[i % 2], n=20)
        fin = barrido(x)
        va = pista((1, 1.0), (33, 1.0), (fin, 1.0), (fin + 3, HIDE), (FIN, HIDE))
        graba(g, "scale", lambda f, va=va: (va(f),) * 3)
        graba(g, "location", lambda f, va=va, x=x, y=y: (x + 0.3 * (1 - va(f)), y, arriba))
    visible(ve, (33, 53))

    ve = group("Telaraña a la vista", c)
    w = group("Telaraña", ve, (LARGO / 2 - 0.02, -0.98, arriba + 0.03))
    rayos = (92, 118, 143, 176)
    for a in rayos:
        line(w, [Z, (0.86 * cos(deg(a)), 0.86 * sin(deg(a)), 0.03)], 0.012, PORCELANA)
    for r in (0.26, 0.48, 0.7):
        line(w, [(r * cos(deg(a)), r * sin(deg(a)), 0.03) for a in rayos], 0.01, NIEBLA)
    graba(w, "scale", lambda f, va=pista((1, 1.0), (48, 1.0), (49, 1.12), (52, HIDE)): (va(f),) * 3)
    visible(ve, (33, 52))


def hacer_motas(parent):
    for i, (_, _, r, _) in enumerate(MOTAS):
        ve = group("Mota a la vista", parent)
        g = group("Mota", ve)
        ball(g, Z, r, POLVO_2, n=20)
        for a, b in ((0.6, 0.3), (-0.5, 0.5), (0.1, -0.7), (-0.4, -0.4)):  # borlas
            ball(g, (a * r, 0.35 * r * (-1) ** i, b * r), 0.62 * r, POLVO, n=16)
        graba(g, "location", lambda f, i=i: mota(i, f)[0])
        graba(g, "rotation_euler", lambda f, i=i: (0, deg(mota(i, f)[1]), 0))
        visible(ve, (33, 62))


def hacer_lupa(parent):
    """Lupa de mano: aro doble de latón, destello y mango de nogal con virola. El hueco queda abierto."""
    g = group("Lupa", parent)
    ring(g, Z, 0.4, 0.05, brass())
    ring(g, (0, 0, 0.012), 0.345, 0.018, brass(rims))
    ring(g, (0, 0, 0.02), 0.25, 0.014, PORCELANA, a0=deg(105), a1=deg(165))
    ring(g, (0, 0, 0.02), 0.17, 0.01, PORCELANA, a0=deg(115), a1=deg(155))
    cyl(g, (0.5, 0, 0), 0.05, 0.14, brass(), 0.01, (0, pi / 2, 0), n=24)
    cyl(g, (0.8, 0, 0), 0.062, 0.5, NOGAL, 0.02, (0, pi / 2, 0), n=28, top=0.08)
    cyl(g, (1.05, 0, 0), 0.082, 0.05, brass(), 0.014, (0, pi / 2, 0), n=28)
    graba(g, "location", LUPA)
    graba(g, "rotation_euler", lambda f: tuple(deg(v) for v in LUPA_G(f)))
    # El soplo: tres rayas curvas por delante de la lupa mientras barre.
    s = group("Soplo", parent)
    for y, z, largo in ((-0.2, 0.05, 0.5), (0.0, -0.1, 0.66), (0.2, 0.06, 0.46)):
        curva = [(0.5, y, z), (0.5 + largo * 0.5, y, z + 0.06), (0.5 + largo, y, z - 0.02)]
        line(s, curva, 0.022, lit(PORCELANA, 0.5), soft=True)
    graba(s, "location", lambda f: suma(LUPA(f), (0, 0, -0.12)))
    visible(s, (45, 48))


def hacer_pluma(parent):
    """Pluma gigante: plumín de latón con ranura, boquilla, cuerpo azul con dos anillos y remate."""
    g = group("Pluma", parent)
    cyl(g, (0, 0, 0.13), 0.008, 0.26, brass(), 0.002, n=24, top=0.07)
    box(g, (0, -0.045, 0.15), (0.01, 0.03, 0.16), CARA, 0.002)
    cyl(g, (0, 0, 0.34), 0.074, 0.18, CARA, 0.012, n=32, top=0.084)
    cyl(g, (0, 0, 0.44), 0.09, 0.035, brass(), 0.008, n=32)
    cyl(g, (0, 0, 0.98), 0.086, 1.06, TINTA, 0.02, n=36, top=0.078)
    cyl(g, (0, 0, 1.02), 0.09, 0.05, brass(), 0.01, n=32)
    cyl(g, (0, 0, 1.53), 0.07, 0.08, brass(), 0.02, n=32, top=0.05)
    box(g, (0, -0.092, 1.26), (0.034, 0.024, 0.44), brass(), 0.008)
    box(g, (0.03, -0.074, 0.74), (0.02, 0.02, 0.4), TINTA_2, 0.006)
    graba(g, "location", lambda f: pluma(f)[0])
    graba(g, "rotation_euler", lambda f: eje(pluma(f)[1]))


def pie(g, ancho):
    """Peana de nogal y tentemozo de una pieza que está de pie."""
    box(g, (0, 0.02, 0.03), (ancho, 0.26, 0.06), NOGAL_2, 0.018)
    box(g, (0, -0.075, 0.075), (ancho - 0.06, 0.03, 0.05), brass(), 0.01)
    line(g, [(0, 0.14, 0.8), (0, 0.32, 0.02)], 0.022, brass())
    box(g, (0, 0.18, 0.02), (0.07, 0.3, 0.04), NOGAL_2, 0.01)


def hacer_tablilla(g):
    """Instrucciones: tablilla con pinza de latón y cinco renglones, cada uno con su cuenta delante."""
    pie(g, 0.7)
    t = group("Tablero", g, (0, -0.02, 0.06), (deg(-6), 0, 0))
    box(t, (0, 0, 0.6), (0.9, 0.05, 1.2), MADERA, 0.022)
    box(t, (0, -0.032, 0.56), (0.78, 0.016, 1.02), MARFIL, 0.006)
    for i in range(5):
        z = 0.94 - i * 0.18
        ball(t, (-0.29, -0.045, z), (0.046, 0.024, 0.046), CIRUELA_2, n=18)
        box(t, (0.05 - 0.05 * (i % 2), -0.043, z), (0.5 - 0.1 * (i % 2), 0.01, 0.05), RENGLON, 0.004)
    box(t, (0, -0.05, 1.14), (0.42, 0.06, 0.13), brass(), 0.02)
    cyl(t, (0, -0.075, 1.17), 0.045, 0.04, brass(rims), 0.01, FRONT, n=24)
    ring(t, (0, -0.02, 1.23), 0.07, 0.018, brass(), rot=FRONT)


def hacer_hoja(g):
    """Hoja con la medida que se cambia: pieza ámbar de seis lados y sello menta, sobre un respaldo ciruela."""
    pie(g, 0.7)
    t = group("Respaldo", g, (0, -0.02, 0.06), (deg(-6), 0, 0))
    box(t, (0, 0.005, 0.6), (0.94, 0.04, 1.2), CIRUELA_2, 0.02)
    box(t, (0, -0.024, 0.6), (0.86, 0.018, 1.12), MARFIL, 0.006)
    for z, w in ((1.06, 0.62), (0.95, 0.46)):
        box(t, (-0.31 + w / 2, -0.036, z), (w, 0.01, 0.05), RENGLON, 0.004)
    cyl(t, (-0.1, -0.07, 0.64), 0.24, 0.09, AMBAR, 0.03, (pi / 2, deg(30), 0), n=6)
    cyl(t, (-0.1, -0.12, 0.64), 0.15, 0.02, "#ffd08a", 0.008, (pi / 2, deg(30), 0), n=6)
    box(t, (-0.12, -0.036, 0.16), (0.36, 0.01, 0.045), RENGLON, 0.004)
    visto(t, (0.2, -0.034, 0.27), 0.2, (pi / 2, 0, 0))


def anima_piezas(parent, angulo):
    """La tablilla y la hoja salen de la carpeta y se plantan; cada una con su foco de luz en la mesa."""
    for i, (nombre, hacer) in enumerate((("Tablilla", hacer_tablilla), ("Hoja", hacer_hoja))):
        a, _, fin, _ = SALIDAS[i]
        ve = group(nombre + " a la vista", parent)
        g = group(nombre, ve)
        m = group("Balanceo", g)
        hacer(m)
        graba(g, "location", lambda f, i=i: pieza(i, f)[0])
        graba(g, "scale", lambda f, i=i: pieza(i, f)[2])
        graba(g, "rotation_euler", lambda f, i=i: (deg(pieza(i, f)[1]), 0, deg(angulo)))
        graba(m, "rotation_euler", lambda f, i=i: (0, deg(BALANCEO[i](f)), 0))
        visible(ve, (a + 1, FIN))
        luz = group("Foco en la mesa", parent, (fin[0], fin[1] - 0.02, T + 0.014))
        cyl(luz, Z, 0.62, 0.012, lit("#ffe0a0", 0.75), 0.004, n=64)
        cyl(luz, (0, 0, 0.007), 0.5, 0.008, lit("#fff0cc", 0.9), 0.003, n=64)
        sale = sigue([(1, HIDE)], valores_gesto(86 + i, 90, HIDE, 1.0, 0, 0.1))
        graba(luz, "scale", lambda f, sale=sale: (sale(f), 0.55 * sale(f), 1) if sale(f) > 0.01 else (HIDE,) * 3)


def hacer_flexo(parent):
    """Flexo marfil: pie pesado, dos brazos dobles con muelle, rótula de latón y pantalla con su bombilla."""
    cyl(parent, suma(FLEXO, (0, 0, 0.035)), 0.27, 0.07, MARFIL_2, 0.025, n=48)
    cyl(parent, suma(FLEXO, (0, 0, 0.075)), 0.2, 0.03, brass(), 0.008, n=48)
    g = group("Flexo", parent, FLEXO)
    codo, rotula = (-0.24, 0.12, 1.2), (0.2, -0.42, 1.98)
    cyl(g, (0, 0, 0.13), 0.075, 0.12, MARFIL, 0.02, n=28)
    for d in (-0.035, 0.035):
        line(g, [(d, 0, 0.14), suma(codo, (d, 0, 0))], 0.02, MARFIL)
        line(g, [suma(codo, (d, 0, 0)), suma(rotula, (d, 0, 0))], 0.02, MARFIL)
    line(g, [mezcla((0, 0, 0.14), codo, 0.25), mezcla((0, 0, 0.14), codo, 0.62)], 0.034, brass())
    for p in (codo, rotula):
        ball(g, p, 0.072, brass(), n=20)
    h = group("Pantalla", g, rotula)
    cyl(h, (0, 0, -0.06), 0.09, 0.14, MARFIL, 0.02, n=32, top=0.07)
    cyl(h, (0, 0, -0.26), 0.36, 0.32, MARFIL, 0.012, n=56, top=0.11)
    ring(h, (0, 0, -0.42), 0.355, 0.02, brass())
    cyl(h, (0, 0, -0.418), 0.32, 0.012, lit("#ffe9b8", 0.8), 0.004, n=48)
    ball(h, (0, 0, -0.42), 0.14, lit("#ffdf98", 1.5), n=24)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(FLEXO_G(f))))
    graba(h, "rotation_euler", lambda f: apunta(MIRA(f)))


def hacer_contexto(parent):
    """Taza a la izquierda y pila de carpetas menores a la derecha; saltan con los golpes."""
    t = group("Taza", parent)
    cyl(t, (0, 0, 0.014), 0.19, 0.028, MARFIL, 0.01, n=40)
    cyl(t, (0, 0, 0.15), 0.1, 0.24, PORCELANA, 0.025, n=36, top=0.13)
    cyl(t, (0, 0, 0.2), 0.119, 0.05, CIRUELA_2, 0.008, n=36, top=0.124)
    cyl(t, (0, 0, 0.268), 0.108, 0.016, CAFE, 0.004, n=32)
    ring(t, (-0.15, 0, 0.15), 0.07, 0.022, PORCELANA, rot=FRONT)
    graba(t, "location", lambda f: (-2.2, -0.26, T + 0.13 * bote(f, 1)))
    p = group("Pila", parent, (*PILA, T))
    menores = (("#6f8aa3", -4, 0.98), ("#8c3a46", 5, 0.94), ("#efe3cb", -8, 0.96), ("#7c9a90", 3, 0.9))
    for i, (color, giro, w) in enumerate(menores):
        g = group("Carpeta menor", p, Z, (0, 0, deg(giro)))
        box(g, (0, 0, 0.018), (w, 0.78, 0.024), color, 0.01)
        box(g, (0.01, -0.01, 0.062), (w - 0.07, 0.73, 0.07), MARFIL, 0.012)
        box(g, (0, 0, 0.108), (w, 0.78, 0.024), color, 0.01)
        box(g, (0, 0.385, 0.063), (w, 0.02, 0.1), color, 0.008)
        box(g, (-0.16 + 0.14 * i, -0.4, 0.062), (0.2, 0.03, 0.06), brass(), 0.01)
        graba(g, "location", lambda f, i=i: (0, 0, 0.125 * i + 0.012 * (i + 1) * bote(f, 1)))


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    hacer_mesa(parent)
    carpeta = hacer_atril(parent)
    hacer_carpeta(carpeta)
    hacer_suciedad(carpeta)
    hacer_motas(parent)
    hacer_lupa(parent)
    hacer_pluma(parent)
    anima_piezas(parent, cfg.get("angle", CAM))
    hacer_flexo(parent)
    hacer_contexto(parent)
    return dict(ACCIONES)
