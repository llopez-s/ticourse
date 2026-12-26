"""El registro, línea a línea: un teletipo enorme con tres renglones y una fila que espera ante una barrera.

El teletipo, verde agua, está sobre una mesa de roble. Su hoja crema lleva tres renglones gruesos, cada uno con un
emblema: la placa violeta (cuenta de consulta), la lupa (búsqueda) y la ficha rosa (Ana). A la derecha esperan cuatro
personas; Ana es la segunda. No hay letras ni cifras.

- `tercero`: visto en el primer renglón, visto en el segundo y, con más fuerza, aspa en el tercero. La hoja tiembla;
  Ana baja los brazos y se aparta, y los demás pasan.
- `primero`: el aspa cae en el primer renglón. Los otros dos se desprenden de la hoja, la barrera baja y la fila entera
  se para en acordeón.

La primera pose de las dos acciones es la misma imagen: tres renglones sin marcas, la barrera levantada y los cuatro
con los brazos en alto.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  tercero  1 el carro se desliza y cae el primer visto (4); la fila da un saltito             reposo 8-9
           9 cae el segundo visto (12) y la fila da otro saltito                              reposo 16-17
          17 cae el aspa (21) y tiembla la hoja; Ana baja los brazos y los demás pasan        reposo 31-34
  primero 35 el carro se desliza y el aspa cae en el primer renglón (41)                      reposo 45-46
          47 el segundo renglón (52) y el tercero (54) caen de la hoja a la mesa              reposo 56-57
          58 la barrera golpea (61) y las cuatro personas se paran, una contra otra           reposo 65-68

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.4, -18, 20)
ACCIONES = dict(tercero=[1, 34], primero=[35, 68])
# El saltito, las marcas en el aire, la fila a medio paso, los renglones en el aire y el rebote de la barrera.
EXTREMOS = [5, 10, 18, 25, 27, 37, 50, 52, 59, 62]
# El aspa, ya posada en su renglón.
LATE_ANCHORS = {"tercero": 21, "primero": 41}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "linea1": (-1.5512, 0.9268, 2.9948),  # placa violeta del primer renglón (siempre)
    "linea2": (-1.5711, 0.8333, 2.5449),  # lupa del segundo renglón (1-48)
    "linea3": (-1.591, 0.7397, 2.095),  # ficha rosa del tercer renglón (1-50)
    "fila": (1.3621, -0.8554, 1.3996),  # cara de Ana, la segunda de la fila (1-21 y 35-57)
    "barrera": (-0.0231, -1.0046, 1.1),  # eje del brazo (siempre)
    "tercero": (-0.3157, 0.4386, 2.1012),  # aspa del tercer renglón (21-34)
    "primero": (-0.2759, 0.6257, 3.0011),  # aspa del primer renglón (41-68)
    "foco": (-0.8766, 0.6856, 2.5449),  # centro del segundo renglón (1-48)
}

S = 0.36  # suelo, sobre la tapa de la peana
FIN = ACCIONES["primero"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -12

AGUA, AGUA_2, AGUA_3 = "#7cc9b8", "#5aa899", "#3c8478"
ROBLE, ROBLE_2, ROBLE_3 = "#c99a5f", "#a97a44", "#855c31"
CREMA, MARFIL = "#f1e4c6", "#fbf5e6"
SUELO, SUELO_2 = "#d9cdb8", "#c2b396"
VIOLETA = "#7a62c9"
ROSA, ROSA_2 = "#e79ab0", "#cf7892"
CASTANA, PIEL = "#5a3425", "#e0a67c"
SALVIA, AZUL_GRIS, TRIGO = "#6fa58a", "#6f8799", "#dcc48e"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Mesa y máquina.
MX = -1.05
TABLERO = S + 0.59
FRENTE = -0.03  # cara de delante de la máquina
RODILLO = (MX, 0.42, TABLERO + 0.72)
# Hoja: origen en el rodillo, echada hacia atrás.
ECHADA = -12.0
HOJA_L, HOJA_H = 2.0, 1.6
RENGLON = (1.76, 0.07, 0.37)
RENGLONES = (1.33, 0.87, 0.41)  # altura del centro de cada renglón en la hoja
EMBLEMA_X, MARCA_X = -0.66, 0.65
# Fila: la barrera cruza el paso en `PASO` y la gente avanza en la dirección `RUMBO` (0 mira hacia la cámara).
PASO = (0.55, -1.4)
RUMBO = -48.6
AVANCE = (sin(deg(RUMBO)), -cos(deg(RUMBO)))
LADO = (cos(deg(RUMBO)), sin(deg(RUMBO)))
ESPERA = (0.7, 1.28, 1.86, 2.44)  # distancia de cada persona a la barrera
APRIETA = (0.36, 0.78, 1.2, 1.62)
ESCALA = 0.92
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
POSTE, PIVOTE = 0.55, S + 0.74


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def corta(t):
    return max(0.0, min(1.0, t))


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


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# La hoja tiembla con cada marca; los renglones pegados la siguen.
_TIEMBLA = {}
for _tramo, _giro in (((4, 8), (1.5, 1.0)), ((12, 16), (1.5, 1.0)), ((21, 27), (6.0, 3.0)), ((41, 45), (6.0, 3.0)),
                      ((52, 56), (-2.5, 1.5))):
    _TIEMBLA.update(valores_sacude(*_tramo, _giro))


def giro_hoja(f):
    a, b = _TIEMBLA.get(f, (0.0, 0.0))
    return ECHADA + a, b, 0.0


def en_hoja(p, f=1):
    """Un punto de la hoja, en la escena."""
    x, y, z = p
    a, b, _ = giro_hoja(f)
    y, z = gira((y, z), a)
    z, x = gira((z, x), b)
    return suma((x, y, z), RODILLO)


# Los renglones que se caen: (pose en que se sueltan, pose en que golpean, sitio en la mesa, giro).
CAEN = {1: (48, 52, (MX + 0.1, -0.31, TABLERO + 0.036), 3.0), 2: (50, 54, (MX - 0.16, -0.29, TABLERO + 0.137), -5.0)}


def renglon(i, f):
    """(sitio, giro en grados) del renglón `i`."""
    pegado = en_hoja((0, -0.05, RENGLONES[i]), f), giro_hoja(f)
    if i not in CAEN or f < CAEN[i][0] - 1:
        return pegado
    suelta, golpea, fin, vira = CAEN[i]
    desde = en_hoja((0, -0.05, RENGLONES[i]))
    if f <= suelta:  # se despega por arriba y se ladea
        return suma(desde, (0, -0.03, 0)), (ECHADA + 9.0, 4.0 if i == 1 else -4.0, 0.0)
    t = corta((f - suelta) / (golpea - suelta))
    sitio = cubica(desde, suma(desde, (0, -0.7, 0.05)), (fin[0], -0.75, fin[2] + 0.75), fin, t ** 1.3)
    rebote = {golpea + 1: 0.05}.get(f, 0.0)
    return suma(sitio, (0, 0, rebote)), (ECHADA + (-90 - ECHADA) * suave(t) + rebote * 90, 0.0, vira * t)


# Las marcas: acción, renglón, si es un visto, pose en que asoma, pose en que golpea y tamaño de salida.
MARCAS = (("tercero", 0, True, 2, 4, 1.7), ("tercero", 1, True, 10, 12, 1.7), ("tercero", 2, False, 18, 21, 2.3),
          ("primero", 0, False, 37, 41, 2.3))


def marca(f, i, asoma, golpea, talla):
    """(sitio en el renglón, escala): llega desde delante, golpea, se aplasta y se asienta."""
    fin = (MARCA_X, -0.062, 0.0)
    t = corta((f - asoma) / (golpea - asoma))
    k = {golpea: 1.16, golpea + 1: 0.94}.get(f, 1.0)
    alto = talla + (1 - talla) * t
    return mezcla((MARCA_X + 0.25, -1.25, 0.3 if i else -0.22), fin, t * t), (alto * k, alto * (2 - k), alto * k)


CARRO = pista((1, -0.82), (4, 0.7), (6, 0.62), (7, 0.62), (9, 0.62), (12, -0.5), (14, -0.44), (17, -0.44),
              (20, 0.74), (22, 0.62), (34, 0.62), (35, -0.82), (39, 0.7), (42, 0.62), (47, 0.62), (51, -0.88),
              (54, -0.82), (68, -0.82))
# Barrera: grados que le faltan para estar tumbada. Tiembla con el aspa del tercer renglón y cae en `primero`.
BARRERA = pista((1, 86.0), (21, 86.0), (23, 80.0), (25, 88.0), (27, 86.0), (57, 86.0), (58, 90.0), (61, 0.0),
                (62, 13.0), (63, 0.0), (64, 3.0), (65, 0.0), (68, 0.0))


def en_fila(d):
    """Sitio de la fila a la distancia `d` de la barrera."""
    return PASO[0] - AVANCE[0] * d, PASO[1] - AVANCE[1] * d


def recorre(inicio, fin, *sitios):
    """Función de la pose: recorre la línea quebrada sin pararse en los vértices."""
    largos = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(sitios, sitios[1:])]

    def valor(f):
        falta = sum(largos) * suave(corta((f - inicio) / (fin - inicio)))
        for a, b, largo in zip(sitios, sitios[1:], largos):
            if falta <= largo:
                return mezcla(a, b, falta / largo)
            falta -= largo
        return sitios[-1]
    return valor


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ALTA = {s: (s * 0.42, -0.1, 1.4) for s in (-1, 1)}  # los brazos en alto, a la espera


class Papel:
    """Lo que hace una persona de la fila en cada pose. `pasa`: (inicio, fin, rumbo final, sitios) en `tercero`."""

    def __init__(self, turno, pasa):
        self.turno, self.pasa = turno, pasa
        sitio, llega = en_fila(ESPERA[turno]), 61 + turno
        camina = recorre(pasa[0], pasa[1], sitio, *pasa[3])
        aprieta = recorre(57, llega, sitio, en_fila(APRIETA[turno]))
        self.cuerpo = lambda f: camina(f) if f <= 34 else aprieta(f)
        self.anda = (pasa[:2], (57, llega))
        self.rumbo = pista((1, RUMBO), (pasa[0], RUMBO), (pasa[1], pasa[2]), (34, pasa[2]), (35, RUMBO))
        d = turno % 2  # los saltitos van alternos
        self.sube = pista((1, 0.0), (3 + d, 0.0), (4 + d, 0.12), (7, 0.0), (11 + d, 0.0), (12 + d, 0.12), (15, 0.0),
                          (68, 0.0))
        # Inclinación del cuerpo (+ hacia delante): el susto del aspa y el frenazo en acordeón.
        self.inclina = pista((1, 0.0), (21, 0.0), (22, -7.0), (24, 0.0), (41, 0.0), (42, -7.0), (44, 0.0), (58, 0.0),
                             (59, 9.0), (llega, 15.0), (llega + 1, -8.0 if turno < 3 else 0.0), (65, 0.0), (68, 0.0))
        self.ana = turno == 1
        if self.ana:
            baja = pista((1, 0.0), (22, 0.0), (25, 1.08), (27, 1.0), (34, 1.0), (35, 0.0), (61, 0.0), (64, 1.0))
            self.cabeza = pista((1, (-8, 0, 0)), (22, (-8, 0, 0)), (26, (26, 0, 0)), (28, (20, 0, 0)), (34, (20, 0, 0)),
                                (35, (-8, 0, 0)), (61, (-8, 0, 0)), (64, (10, 0, 14)), (68, (10, 0, 14)))
        else:
            baja = pista((1, 0.0), (35, 0.0), (60 + turno, 0.0), (64, 1.0))
            self.cabeza = pista((1, (-8, 0, 0)), (35, (-8, 0, 0)), (61, (-8, 0, 0)), (64, (10, 0, -14)),
                                (68, (10, 0, -14)))
        self.baja = baja

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 30 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def raiz(self, f):
        return (*self.cuerpo(f), S + self.sube(f) + self.marcha(f)[1])

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        k = self.baja(f)
        x, y, z = mezcla(ALTA[lado], CAIDA[lado], k)
        x += lado * 0.25 * sin(pi * corta(k))  # al bajar, el brazo se abre
        z += 0.5 * self.sube(f)
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = (x - hombro[0], y - hombro[1] + lado * 0.07 * sin(deg(3 * self.marcha(f)[0])), z - hombro[2])
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


GENTE = (
    Papel(0, (21, 30, -20, (PASO, (0.0, -1.78), (-0.95, -1.84)))),
    Papel(1, (22, 26, -8, (suma(en_fila(ESPERA[1]), (LADO[0] * 0.55, LADO[1] * 0.55)),))),
    Papel(2, (21, 31, -20, (PASO, (0.1, -1.76), (-0.4, -1.92)))),
    Papel(3, (21, 31, -20, (PASO, (0.14, -1.74)))),
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    relieve = -0.05 - RENGLON[1] / 2 - 0.03
    escena = {f"linea{i + 1}": en_hoja((EMBLEMA_X, relieve, z)) for i, z in enumerate(RENGLONES)}
    escena.update(
        fila=(*en_fila(ESPERA[1]), S + 1.13 * ESCALA),
        barrera=(*suma(PASO, (-LADO[0] * POSTE, -LADO[1] * POSTE)), PIVOTE),
        tercero=en_hoja((MARCA_X, relieve - 0.03, RENGLONES[2])),
        primero=en_hoja((MARCA_X, relieve - 0.03, RENGLONES[0])),
        foco=en_hoja((0.05, relieve, RENGLONES[1])),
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


def limites(ob, campo, reposo):
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def en_grados(giro):
    return tuple(deg(v) for v in giro)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_mesa(escena):
    """Mesa de roble con faldón, un cajón y patas torneadas."""
    w, d, y = 3.3, 1.5, 0.2
    box(escena, (MX, y, TABLERO - 0.045), (w, d, 0.09), ROBLE, 0.03)
    box(escena, (MX, y, TABLERO - 0.15), (w - 0.2, d - 0.2, 0.13), ROBLE_2, 0.02)
    for i in range(3):  # vetas
        sitio = MX - 0.3 + i * 0.35, y - d / 2 + 0.07 + i * 0.12, TABLERO + 0.001
        box(escena, sitio, (w * 0.42, 0.012, 0.004), ROBLE_2, 0.001)
    box(escena, (MX - 0.2, y - d / 2 + 0.09, TABLERO - 0.15), (0.8, 0.03, 0.1), ROBLE, 0.01)
    cyl(escena, (MX - 0.2, y - d / 2 + 0.06, TABLERO - 0.15), 0.028, 0.05, brass(), 0.008, FRONT, n=18)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(escena, (MX + sx * (w / 2 - 0.17), y + sy * (d / 2 - 0.16), S + 0.23), 0.05, 0.46, ROBLE_3, 0.012, n=20,
                top=0.075)


def hacer_maquina(escena):
    """El teletipo: chasis, capó, carrillos, rodillo con pomos, teclas, rollo de papel y piloto."""
    g = group("Teletipo", escena, (MX, 0.4, TABLERO))
    y0 = FRENTE - 0.4  # cara de delante, medida en el grupo
    for x in (-1.2, 1.2):
        for y in (-0.28, 0.36):
            cyl(g, (x, y, 0.02), 0.07, 0.04, ink, 0.01, n=20)
    box(g, (0, 0.03, 0.2), (2.8, 0.9, 0.32), AGUA, 0.07)
    box(g, (0, 0.03, 0.055), (2.84, 0.94, 0.04), brass(), 0.012)
    box(g, (0, 0.14, 0.46), (2.7, 0.66, 0.3), AGUA, 0.08)
    # Frente inclinado con dos filas de teclas lisas.
    f = group("Teclado", g, (0, y0 + 0.02, 0.27), (deg(30), 0, 0))
    box(f, (0, 0.13, 0), (1.72, 0.36, 0.08), AGUA_3, 0.025)
    for i in range(9):
        for j in range(2):
            color = MARFIL if (i + j) % 4 else CELESTE
            cyl(f, (-0.68 + i * 0.17 + j * 0.05, 0.05 + j * 0.15, 0.06), 0.055, 0.06, color, 0.014, n=20)
    for s in (-1, 1):  # carrillos y pomos
        box(g, (s * 1.23, 0.06, 0.66), (0.22, 0.6, 0.36), AGUA_2, 0.07)
        cyl(g, (s * 1.4, 0.02, 0.72), 0.045, 0.16, brass(), 0.01, (0, pi / 2, 0), n=20)
        cyl(g, (s * 1.51, 0.02, 0.72), 0.16, 0.12, AGUA_3, 0.03, (0, pi / 2, 0), n=36)
        cyl(g, (s * 1.575, 0.02, 0.72), 0.09, 0.02, brass(), 0.006, (0, pi / 2, 0), n=28)
        # Rejilla y piloto, uno a cada lado del teclado.
        if s < 0:
            for i in range(3):
                box(g, (-1.14, y0 - 0.02, 0.14 + i * 0.065), (0.32, 0.02, 0.028), AGUA_3, 0.006)
        else:
            cyl(g, (1.14, y0 - 0.02, 0.2), 0.085, 0.04, brass(rims), 0.012, FRONT, n=32)
            ball(g, (1.14, y0 - 0.045, 0.2), (0.06, 0.035, 0.06), lit(CELESTE, 1.2), n=24)
    cyl(g, (0, 0.02, 0.72), 0.13, 2.24, ink, 0.02, (0, pi / 2, 0), n=40)
    cyl(g, (0, 0.38, 0.78), 0.2, 2.02, CREMA, 0.02, (0, pi / 2, 0), n=44)  # rollo de papel
    for s in (-1, 1):
        cyl(g, (s * 1.05, 0.38, 0.78), 0.1, 0.08, brass(), 0.012, (0, pi / 2, 0), n=28)
    # Carro de escritura sobre su guía.
    cyl(g, (0, -0.21, 0.66), 0.024, 2.3, brass(), 0.006, (0, pi / 2, 0), n=18)
    c = group("Carro", g)
    box(c, (0, -0.22, 0.68), (0.3, 0.13, 0.16), PORCELANA, 0.035)
    box(c, (0, -0.29, 0.68), (0.18, 0.02, 0.06), CARA, 0.006)
    cyl(c, (0, -0.2, 0.78), 0.035, 0.07, brass(), 0.01, n=20)
    graba(c, "location", lambda p: (CARRO(p), 0, 0))
    return g


def hacer_hoja(escena):
    """La hoja continua: papel crema, bordes taladrados y el canto de arriba enrollado."""
    g = group("Hoja", escena, RODILLO)
    h = HOJA_H
    box(g, (0, 0, h / 2), (HOJA_L, 0.025, h), CREMA, 0.008)
    cyl(g, (0, 0.045, h), 0.055, HOJA_L, CREMA, 0.01, (0, pi / 2, 0), n=28)
    for s in (-1, 1):
        box(g, (s * 0.945, -0.014, h / 2 + 0.05), (0.085, 0.006, h - 0.12), MARFIL, 0.002)
        for i in range(6):
            cyl(g, (s * 0.945, -0.018, 0.24 + i * 0.25), 0.022, 0.006, AGUA_3, 0.001, FRONT, n=14)
    graba(g, "rotation_euler", lambda f: en_grados(giro_hoja(f)))


def emblema(g, i):
    """Placa violeta, lupa o ficha rosa, en el extremo izquierdo del renglón."""
    x, y = EMBLEMA_X, -0.05
    if i == 0:
        box(g, (x, y, 0), (0.36, 0.05, 0.28), VIOLETA, 0.02)
        ring(g, (x - 0.03, y - 0.032, 0.025), 0.06, 0.014, brass(), rot=FRONT)
        box(g, (x + 0.055, y - 0.032, -0.06), (0.09, 0.022, 0.026), brass(), 0.008, (0, deg(45), 0))
        ring(g, (x, y, 0.15), 0.035, 0.012, brass(), rot=FRONT)
    elif i == 1:
        cyl(g, (x - 0.03, y, 0.03), 0.105, 0.02, CELESTE, 0.004, FRONT, n=36)
        ring(g, (x - 0.03, y - 0.012, 0.03), 0.112, 0.026, brass(), rot=FRONT)
        box(g, (x + 0.105, y - 0.012, -0.105), (0.15, 0.04, 0.05), brass(), 0.016, (0, deg(45), 0))
    else:
        cyl(g, (x, y, 0), 0.165, 0.05, ROSA, 0.016, FRONT, n=44)
        ball(g, (x, y - 0.03, 0.028), (0.088, 0.026, 0.098), CASTANA, n=24)
        ball(g, (x, y - 0.03, -0.1), (0.1, 0.03, 0.055), ROSA_2, n=24)
        ball(g, (x, y - 0.042, 0.018), (0.058, 0.03, 0.068), PIEL, n=24)


def hacer_renglon(escena, i):
    """Renglón grueso en relieve: listón, emblema, dos trazos y el hueco de la marca."""
    g = group("Renglón", escena)
    box(g, Z, RENGLON, PORCELANA, 0.03)
    box(g, (0.02, -0.032, -0.17), (1.6, 0.012, 0.018), NIEBLA, 0.004)
    for z, largo in ((0.065, 0.72), (-0.055, (0.5, 0.62, 0.42)[i])):
        box(g, (-0.37 + largo / 2, -0.045, z), (largo, 0.035, 0.065), AGUA_3, 0.014)
    cyl(g, (MARCA_X, -0.036, 0), 0.145, 0.012, NIEBLA, 0.003, FRONT, n=36)
    emblema(g, i)
    graba(g, "location", lambda f: renglon(i, f)[0])
    graba(g, "rotation_euler", lambda f: en_grados(renglon(i, f)[1]))
    return g


def hacer_marca(par, bien):
    """Disco grande: visto sobre menta o aspa sobre coral."""
    ve = group("Marca a la vista", par)
    g = group("Marca", ve)
    cyl(g, Z, 0.2, 0.05, lit(mint if bien else coral, 0.7), 0.016, FRONT, n=48)
    ring(g, (0, -0.02, 0), 0.198, 0.014, MARFIL, rot=FRONT)
    if bien:
        line(g, [(-0.1, -0.035, 0.0), (-0.03, -0.035, -0.075), (0.11, -0.035, 0.085)], 0.028, MARFIL)
    else:
        for a in (45, -45):
            box(g, (0, -0.035, 0), (0.27, 0.03, 0.06), MARFIL, 0.012, (0, deg(a), 0))
    return ve, g


def anima_marcas(renglones):
    for accion, i, bien, asoma, golpea, talla in MARCAS:
        ve, g = hacer_marca(renglones[i], bien)
        datos = (i, asoma, golpea, talla)
        graba(g, "location", lambda f, d=datos: marca(f, *d)[0])
        graba(g, "scale", lambda f, d=datos: marca(f, *d)[1])
        visible(ve, (asoma, ACCIONES[accion][1]))
        if not bien:  # rayitas del golpe
            r = group("Golpe", renglones[i], (MARCA_X, -0.1, 0))
            for a in (20, 90, 160, 200, 270, 340):
                c, s = cos(deg(a)), sin(deg(a))
                box(r, (0.31 * c, 0, 0.29 * s), (0.11, 0.025, 0.035), lit(amber, 0.9), 0.01, (0, -deg(a), 0))
            visible(r, (golpea, golpea + 1))


def hacer_barrera(escena):
    """Barrera de paso: poste con su tambor, brazo a franjas con contrapeso y horquilla de apoyo."""
    x, y = suma(PASO, (-LADO[0] * POSTE, -LADO[1] * POSTE))
    g = group("Barrera", escena, (x, y, S), (0, 0, deg(RUMBO)))
    alto = PIVOTE - S
    cyl(g, (0, 0, 0.03), 0.17, 0.06, AGUA_3, 0.018, n=36)
    box(g, (0, 0.03, alto / 2), (0.19, 0.17, alto), AGUA_2, 0.04)
    box(g, (0, 0.03, alto + 0.09), (0.23, 0.2, 0.05), brass(), 0.014)
    b = group("Brazo", g, (0, -0.1, alto))
    cyl(b, Z, 0.1, 0.09, brass(), 0.02, FRONT, n=36)
    cyl(b, (0, -0.05, 0), 0.045, 0.02, ink, 0.005, FRONT, n=20)
    n = 5
    for i in range(n):
        box(b, (0.19 + i * 0.21, 0, 0), (0.212, 0.07, 0.1), lit(amber, 0.25) if i % 2 == 0 else MARFIL, 0.012)
    ball(b, (0.19 + n * 0.21 - 0.08, 0, 0), 0.065, brass(), n=24)
    box(b, (-0.17, 0, 0), (0.16, 0.13, 0.17), AGUA_3, 0.03)
    # Apoyo del otro lado del paso, con el brazo tumbado encima.
    cyl(g, (1.12, -0.1, 0.02), 0.1, 0.04, AGUA_3, 0.012, n=28)
    cyl(g, (1.12, -0.1, (alto - 0.1) / 2), 0.032, alto - 0.1, brass(), 0.008, n=20)
    box(g, (1.12, -0.1, alto - 0.075), (0.09, 0.14, 0.05), AGUA_2, 0.014)
    graba(b, "rotation_euler", lambda f: (0, -deg(BARRERA(f)), 0))
    return g


def hacer_persona(escena, papel, nombre, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su papel."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * papel.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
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
    extra(c, n)
    graba(raiz, "location", papel.raiz)
    graba(c, "rotation_euler", lambda f: (deg(papel.inclina(f)), 0, deg(papel.rumbo(f))))
    graba(n, "rotation_euler", lambda f: en_grados(papel.cabeza(f)))


def aire_ana(c, n):
    """Melena castaña, cuello y puntilla del jersey rosa."""
    ball(n, (0, 0.11, 0.04), (0.215, 0.12, 0.24), CASTANA, n=28)
    for s in (-1, 1):
        ball(n, (s * 0.175, 0.0, 0.06), (0.05, 0.09, 0.19), CASTANA, n=20)
    ring(c, (0, 0, 0.9), 0.1, 0.026, "#f2bccb")
    ring(c, (0, 0, 0.5), 0.215, 0.02, ROSA_2)


def aire_salvia(c, n):
    """Cuello de camisa y botones."""
    ring(c, (0, 0, 0.9), 0.1, 0.026, MARFIL)
    for i in range(3):
        ball(c, (0, -0.2 - i * 0.008, 0.8 - i * 0.1), 0.016, brass(), n=12)


def aire_azul(c, n):
    """Moño y bufanda."""
    ball(n, (0, 0.13, 0.39), 0.085, "#2c2b33", n=20)
    ring(c, (0, 0, 0.91), 0.105, 0.04, TRIGO)


def aire_trigo(c, n):
    """Pelo blanco, gafas de latón y rebeca."""
    for s in (-1, 1):
        ring(n, (s * 0.075, -0.195, 0.15), 0.05, 0.009, brass(), rot=FRONT)
    box(c, (0, -0.205, 0.68), (0.03, 0.03, 0.4), MARFIL, 0.008, (deg(5), 0, 0))


def hacer_planta(escena):
    """Planta alta entre la máquina y la fila. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (1.35, 1.5, S))
    cyl(m, (0, 0, 0.2), 0.18, 0.4, "#c9775a", 0.03, top=0.24)
    ring(m, (0, 0, 0.38), 0.235, 0.024, "#c9775a")
    mata = group("Mata", m, (0, 0, 0.39))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.35), (75, 18, 1.05), (150, 15, 1.15), (225, 16, 0.9),
                                            (290, 20, 1.0))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.015, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.25), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_taza(escena):
    """Taza en la esquina de la mesa. Devuelve la taza, que tintinea."""
    t = group("Taza", escena, (MX - 1.4, -0.33, TABLERO))
    cyl(t, (0, 0, 0.012), 0.13, 0.024, MARFIL, 0.008, n=32)
    cyl(t, (0, 0, 0.11), 0.07, 0.17, VIOLETA, 0.02, n=32, top=0.088)
    cyl(t, (0, 0, 0.19), 0.072, 0.014, "#5a3524", 0.004, n=28)
    ring(t, (-0.1, 0, 0.11), 0.05, 0.016, VIOLETA, rot=FRONT)
    return t


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, SUELO, 0.004, n=112)
    ring(escena, (0, 0, S), 2.4, 0.012, SUELO_2)
    # Alfombra del paso: dice por dónde avanza la fila.
    x, y = en_fila(0.75)
    box(escena, (x, y, S + 0.006), (0.86, 3.3, 0.012), AGUA_3, 0.004, (0, 0, deg(RUMBO)))
    hacer_mesa(escena)
    maquina = hacer_maquina(escena)
    hacer_hoja(escena)
    anima_marcas([hacer_renglon(escena, i) for i in range(3)])
    barrera = hacer_barrera(escena)
    aspectos = (("Primera persona", SALVIA, SALVIA, "#332435", "#be7556", aire_salvia),
                ("Ana", ROSA, ROSA, CASTANA, PIEL, aire_ana),
                ("Tercera persona", AZUL_GRIS, AZUL_GRIS, "#2c2b33", "#c98d68", aire_azul),
                ("Cuarta persona", TRIGO, TRIGO, "#e9e4da", "#e8b893", aire_trigo))
    for papel, aspecto in zip(GENTE, aspectos):
        hacer_persona(escena, papel, *aspecto)
    # Reacciones: la máquina, la taza y la planta notan los golpes; la barrera, el suyo.
    mata, taza = hacer_planta(escena), hacer_taza(escena)
    for ob, tramos, giro in ((maquina, ((21, 25), (41, 45), (52, 56)), (0, 1.0, 0)),
                             (taza, ((21, 25), (41, 45), (52, 56)), (0, 8, 0)),
                             (mata, ((21, 27), (41, 45), (61, 65)), (3, 5, 0)),
                             (barrera, ((61, 65),), (0, 3, 0))):
        reposo = tuple(ob.rotation_euler)
        for tramo in tramos:
            sacude(ob, *tramo, giro)
        limites(ob, "rotation_euler", reposo)
    return dict(ACCIONES)
