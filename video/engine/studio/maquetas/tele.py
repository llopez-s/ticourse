"""La tele de casa: un perfil cada vez.

Un televisor de madera enorme con cuatro perfiles (caras redondas en relieve). Solo uno está encendido, y lo rodea un
marco claro. Delante, un sofá azul bajo en forma de U: Ana (rosa) a la izquierda, con el mando, y el probador (chaleco
cian) a la derecha, con un cuenco de palomitas. Pared mostaza, planta y lámpara. No hay letras ni cifras.

- `cambia`: con el perfil cian encendido, Ana apunta con el mando y pulsa. El marco salta en arco al perfil rosa, que
  crece y se enciende; el cian se encoge y queda gris. El probador abre los brazos y las palomitas saltan.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cambia   1 Ana encoge el brazo, apunta a la tele (8) y pulsa (11); él come palomitas            reposo 13-14
          15 el cian se encoge y se apaga (18); el marco salta y llega al rosa (22), que se
             enciende y crece; la tele, la antena, la planta y la lámpara tiemblan                reposo 27-28
          29 el probador da un respingo y abre los brazos (33); saltan las palomitas; Ana alza
             la otra mano                                                                         reposo 36-40

La escena está girada `ESC` grados y la cámara queda otros cuatro a su izquierda: la tele se ve casi de frente.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (6.4, 1.25, -8, 12)
ACCIONES = dict(cambia=[1, 40])
# El brazo de Ana encogido y pasado de largo, el marco en lo alto del arco, el rosa pasado de talla, los brazos del
# probador abiertos de más y las palomitas arriba.
EXTREMOS = [4, 9, 19, 25, 32, 34]
# El mando, apuntando; el marco, ya en el perfil rosa.
LATE_ANCHORS = {"mando": 10, "cambia": 22}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "perfil1": (-0.4894, 0.8863, 2.12),  # la cara cian: encendida hasta 17, gris y pequeña desde 18
    "perfil2": (0.608, 0.8096, 2.12),  # la cara rosa: gris y pequeña hasta 21, encendida desde 22
    "mando": (-1.3089, -0.781, 1.52),  # el mando, apuntando (10-40)
    "sofa": (-0.1395, -1.9951, 0.8),  # el respaldo del centro, por fuera (siempre)
    "cambia": (0.9813, 0.7734, 2.495),  # la esquina del marco, en el perfil rosa (22-40)
    "foco": (0.0586, 0.838, 1.8),  # el centro de la pantalla
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["cambia"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -4

MOSTAZA, MOSTAZA_2 = "#d6a03a", "#b98424"
AZUL, AZUL_2, AZUL_3 = "#2f62a8", "#3f78c2", "#234c86"
MADERA, MADERA_2, MADERA_3 = "#8f5a33", "#6d4123", "#c39058"
CREMA, MARFIL = "#efe3cb", "#f7efdc"
CIAN, ROSA, SALVIA = "#27bfd2", "#e79ab0", "#7fa893"
GRIS, GRIS_2, GRIS_3 = "#6f7c8b", "#a3aeba", "#525e6c"
GRAFITO = "#343943"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Televisor: el origen, en el suelo de sus patas; la pantalla, con su centro en `PANTALLA_C`.
TELE = (0.0, 1.15, S + 0.42)
ANCHO, ALTO, FONDO = 2.6, 1.7, 0.5
PANTALLA_C = (0.0, -FONDO / 2, 1.02)
CARAS = {"cian": (-0.55, 0.32), "rosa": (0.55, 0.32), "salvia": (-0.55, -0.35), "crema": (0.55, -0.35)}
BORDE = dict(cian=CIAN, rosa=ROSA, salvia=SALVIA, crema=CREMA)
RADIO, APAGADO, MARCO = 0.29, 0.75, 0.375
VIVO = 1.12
SALTO = (16, 22)  # el marco, de un perfil a otro
ENCIENDE = (19, 27)
ENCOGE = (15, 21)
APAGA = 18

ASIENTO = S + 0.395
ESCALA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
ANA, PROBADOR = (-1.86, -0.88), (1.86, -0.88)
APUNTA = (-1.3, -0.98, 1.44)  # la mano de Ana cuando apunta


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


def tramo(filas):
    """Función de la pose a partir de las filas de un gesto: quieta antes de la primera y después de la última."""
    d = dict(filas)
    a, b = min(d), max(d)
    return lambda f: d[max(a, min(b, f))]


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Sentado:
    """El papel de una persona sentada: rumbo fijo, bote, cabeza y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e»); el brazo se estira lo justo."""

    def __init__(self, sitio, rumbo, sube, cabeza, manos):
        self.sitio, self.rumbo, self.manos = sitio, rumbo, manos
        self.sube, self.cabeza = pista(*sube), pista(*cabeza)

    def suelo(self, f):
        return ASIENTO + 0.1 - 0.5 * ESCALA + self.sube(f)

    def al_cuerpo(self, p, f):
        dx, dy = gira((p[0] - self.sitio[0], p[1] - self.sitio[1]), -self.rumbo)
        return dx / ESCALA, dy / ESCALA, (p[2] - self.suelo(f)) / ESCALA

    def a_la_escena(self, p, f):
        dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo)
        return self.sitio[0] + dx, self.sitio[1] + dy, self.suelo(f) + p[2] * ESCALA

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        filas = self.manos[lado]
        a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)

        def sitio(punto):
            return self.al_cuerpo(punto[2], f) if punto[1] == "e" else punto[2]
        if a[1:] == b[1:]:
            return sitio(a)
        p = mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])  # entre dos gestos el brazo no se encoge: la mano da un rodeo
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.7 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


REGAZO = (-0.3, -0.36, 0.66)
PAPEL_ANA = Sentado(
    ANA, 74,
    sube=((1, 0.0), (29, 0.0), (30, -0.025), (32, 0.09), (35, 0.0), (40, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda, que es la tele).
    cabeza=((1, (6, 0, -20)), (4, (10, -6, -4)), (8, (-8, 6, 40)), (10, (-6, 4, 36)), (15, (-6, 4, 36)),
            (19, (-14, 4, 36)), (23, (-10, 0, 26)), (28, (-10, 0, 26)), (32, (-8, 12, -26)), (35, (-2, 8, -22)),
            (40, (-2, 8, -22))),
    manos={
        -1: ((1, "c", REGAZO), (2, "c", REGAZO), (4, "c", (-0.38, -0.22, 0.6)),
             (8, "e", suma(APUNTA, (0.05, 0.04, 0.05))), (10, "e", APUNTA),
             (11, "e", suma(APUNTA, (0.06, 0.02, -0.03))), (13, "e", APUNTA), (40, "e", APUNTA)),
        1: ((1, "c", (0.26, -0.38, 0.6)), (29, "c", (0.26, -0.38, 0.6)), (33, "c", (0.42, -0.26, 1.3)),
            (35, "c", (0.4, -0.28, 1.22)), (40, "c", (0.4, -0.28, 1.22))),
    },
)
CUENCO = (0.0, -0.33, 0.6)
ASA = {s: (s * 0.18, -0.34, 0.7) for s in (-1, 1)}
ABRE = {s: (s * 0.62, -0.2, 1.0) for s in (-1, 1)}
PAPEL_PROBADOR = Sentado(
    PROBADOR, -74,
    sube=((1, 0.0), (29, 0.0), (30, -0.03), (32, 0.12), (35, 0.0), (40, 0.0)),
    cabeza=((1, (-4, 0, -36)), (3, (-4, 0, -36)), (6, (14, 0, -8)), (9, (14, 0, -8)), (12, (-6, 0, -36)),
            (15, (-6, 0, -36)), (18, (-2, -8, -40)), (22, (-2, -8, -40)), (25, (-14, 8, -36)), (28, (-14, 8, -36)),
            (32, (-6, 14, 30)), (35, (0, 10, 24)), (40, (0, 10, 24))),
    manos={
        -1: ((1, "c", ASA[-1]), (29, "c", ASA[-1]), (30, "c", (-0.26, -0.36, 0.64)),
             (34, "c", suma(ABRE[-1], (0, 0, 0.12))), (36, "c", ABRE[-1]), (40, "c", ABRE[-1])),
        1: ((1, "c", ASA[1]), (3, "c", ASA[1]), (6, "c", (0.1, -0.4, 1.0)), (8, "c", (0.1, -0.4, 1.0)),
            (11, "c", ASA[1]), (29, "c", ASA[1]), (30, "c", (0.26, -0.36, 0.64)),
            (34, "c", suma(ABRE[1], (0, 0, 0.12))), (36, "c", ABRE[1]), (40, "c", ABRE[1])),
    },
)

_MARCO = tramo(valores_lanza(*SALTO, (CARAS["cian"][0], -0.06, CARAS["cian"][1]),
                             (CARAS["rosa"][0], -0.06, CARAS["rosa"][1]), 0.42))


def marco(f):
    """Centro del marco, medido desde el centro de la pantalla: salta hacia arriba y hacia quien mira."""
    x, y, z = _MARCO(f)
    t = max(0, min(1, (f - SALTO[0]) / (SALTO[1] - SALTO[0])))
    return x, y - 0.45 * sin(pi * t), z


TALLA_CIAN = tramo(valores_gesto(*ENCOGE, VIVO, APAGADO))
TALLA_ROSA = tramo(valores_gesto(*ENCIENDE, APAGADO, VIVO, 0.1, 0.2))


def mando(f):
    """(sitio, giro) del mando: en la mano de Ana, mirando al perfil rosa cuando apunta."""
    mano = PAPEL_ANA.a_la_escena(PAPEL_ANA.mano(-1, f), f)
    k = pista((1, 0.0), (4, 0.0), (8, 1.0), (40, 1.0))(f)
    yaw, sube = mezcla(-70.0, -24.0, k), mezcla(12.0, 24.0, k)
    return suma(mano, (0, 0, 0.05)), (deg(sube), 0, deg(yaw))


def en_pantalla(x, y, z):
    return suma(suma(TELE, PANTALLA_C), (x, y, z))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    m, (_, _, yaw) = mando(FIN)
    dx, dy = gira((0, 0.12), yaw * 180 / pi)
    escena = dict(
        perfil1=en_pantalla(CARAS["cian"][0], -0.05, CARAS["cian"][1]),
        perfil2=en_pantalla(CARAS["rosa"][0], -0.05, CARAS["rosa"][1]),
        mando=suma(m, (dx, dy, 0.03)),
        sofa=(0.0, -2.0, 0.8),
        cambia=en_pantalla(CARAS["rosa"][0] + MARCO, -0.06, CARAS["rosa"][1] + MARCO),
        foco=en_pantalla(0.0, -0.06, 0.0),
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


def tiembla(ob, inicio, fin, grados):
    """Sacudida que vuelve al reposo, con sus claves en los extremos de la acción."""
    limites(ob, "rotation_euler", Z)
    sacude(ob, inicio, fin, grados)


# Televisor -------------------------------------------------------------------------------------------


def hacer_cara(par, nombre, fondo, piel, pelo, rasgo):
    """Retrato en relieve sobre un disco: hombros, cara, pelo y sonrisa. `rasgo` cambia la silueta de la cabeza."""
    g = group("Cara " + nombre, par)
    cyl(g, (0, -0.02, 0), RADIO, 0.04, fondo, 0.012, FRONT, n=64)
    ball(g, (0, -0.045, -0.2), (0.15, 0.035, 0.075), pelo if nombre.endswith("apagada") else PORCELANA, n=28)
    if rasgo == "melena":
        ball(g, (0, -0.045, 0.01), (0.175, 0.03, 0.2), pelo, n=32)
    elif rasgo == "moño":
        ball(g, (0, -0.05, 0.215), (0.07, 0.04, 0.06), pelo, n=24)
    elif rasgo == "gorra":
        box(g, (0.07, -0.11, 0.105), (0.24, 0.07, 0.03), pelo, 0.012)
    ball(g, (0, -0.06, 0.0), (0.135, 0.06, 0.15), piel, n=32)
    ball(g, (0, -0.058, 0.085), (0.142, 0.06, 0.092), pelo, n=32)
    for s in (-1, 1):
        ball(g, (s * 0.05, -0.117, 0.0), (0.016, 0.01, 0.022), ink, n=14)
    ring(g, (0, -0.112, -0.045), 0.05, 0.009, ink, a0=pi * 1.18, a1=pi * 1.82, rot=FRONT)
    return g


def hacer_perfiles(pantalla):
    """Las cuatro caras. Cian y rosa tienen gemela encendida; las otras dos siguen grises."""
    vivas = {
        "cian": (lit(CIAN, 0.8), "#be7556", "#332435", "corto", (1, APAGA - 1)),
        "rosa": (lit(ROSA, 0.8), "#e0a67c", "#5a3425", "melena", (SALTO[1], FIN)),
    }
    for nombre, (x, z) in CARAS.items():
        g = group("Perfil " + nombre, pantalla, (x, 0, z))
        rasgo = {"salvia": "moño", "crema": "gorra"}.get(nombre) or vivas[nombre][3]
        gris = group("Apagado", g)
        hacer_cara(gris, nombre + " apagada", GRIS, GRIS_2, GRIS_3, rasgo)
        ring(gris, (0, -0.035, 0), RADIO - 0.012, 0.014, BORDE[nombre], rot=FRONT)
        if nombre not in vivas:
            g.scale = (APAGADO,) * 3
            continue
        fondo, piel, pelo, _, tramo_ = vivas[nombre]
        luz = group("Encendido", g)
        hacer_cara(luz, nombre + " encendida", fondo, piel, pelo, rasgo)
        visible(luz, tramo_)
        visible(gris, (tramo_[1] + 1, FIN) if tramo_[0] == 1 else (1, tramo_[0] - 1))
        talla = TALLA_CIAN if nombre == "cian" else TALLA_ROSA
        graba(g, "scale", lambda f, talla=talla: (talla(f),) * 3)


def hacer_marco(pantalla):
    """El marco que dice cuál está puesto: cuatro listones claros con esquinas redondas y dos estelas cortas."""
    g = group("Marco", pantalla)
    for s in (-1, 1):
        box(g, (s * MARCO, 0, 0), (0.05, 0.05, 2 * MARCO), lit(PORCELANA, 1.1), 0.02)
        box(g, (0, 0, s * MARCO), (2 * MARCO, 0.05, 0.05), lit(PORCELANA, 1.1), 0.02)
        for t in (-1, 1):
            cyl(g, (s * MARCO, 0, t * MARCO), 0.042, 0.06, lit(PORCELANA, 1.1), 0.012, FRONT, n=24)
    graba(g, "location", marco)
    for i in (1, 2):  # estela: dos puntos de luz que siguen al marco
        ve = group("Estela", pantalla)
        ball(ve, Z, 0.075 - 0.02 * i, lit(co, 1.5), n=18)
        graba(ve, "location", lambda f, i=i: marco(max(1, f - i)))
        visible(ve, (SALTO[0] + i + 1, SALTO[1] - 1 + i))


def hacer_tele(escena):
    """Mueble bajo y televisor de madera con patas, rejilla, dos mandos de latón y antena de cuernos."""
    x, y, z = TELE
    box(escena, (x, y + 0.02, S + 0.225), (2.86, 0.62, 0.33), MADERA_3, 0.03)
    box(escena, (x, y + 0.02, S + 0.4), (2.96, 0.68, 0.04), MADERA_2, 0.014)
    for s in (-1, 1):
        box(escena, (s * 0.71, y - 0.3, S + 0.225), (1.34, 0.025, 0.25), MADERA, 0.012)
        ball(escena, (s * 0.12, y - 0.33, S + 0.225), 0.032, brass(), n=16)
        for d in (-0.2, 0.24):
            cyl(escena, (s * 1.25, y + d, S + 0.035), 0.04, 0.07, MADERA_2, 0.01, n=16)
    t = group("Televisor", escena, TELE)
    for s in (-1, 1):
        for d in (-0.15, 0.15):
            cyl(t, (s * 1.02, d, 0.065), 0.035, 0.13, MADERA_2, 0.008, n=16, top=0.055)
    cz = 0.12 + ALTO / 2
    box(t, (0, 0, cz), (ANCHO, FONDO, ALTO), MADERA, 0.09)
    for s in (-1, 1):  # canto claro alrededor del frente
        box(t, (s * (ANCHO / 2 - 0.05), -FONDO / 2 - 0.005, cz), (0.045, 0.04, ALTO - 0.14), MADERA_3, 0.014)
        box(t, (0, -FONDO / 2 - 0.005, cz + s * (ALTO / 2 - 0.05)), (ANCHO - 0.14, 0.04, 0.045), MADERA_3, 0.014)
    box(t, (0, -FONDO / 2 + 0.002, PANTALLA_C[2]), (2.34, 0.03, 1.46), ink, 0.012)
    p = group("Pantalla", t, PANTALLA_C)
    box(p, (0, -0.012, 0), (2.24, 0.03, 1.36), PANTALLA, 0.012)
    for i in range(6):  # rejilla del altavoz
        box(t, (-0.72 + i * 0.075, -FONDO / 2 - 0.012, 0.225), (0.035, 0.02, 0.09), MADERA_2, 0.008)
    for i, r in enumerate((0.05, 0.05, 0.03)):
        cyl(t, (0.66 + i * 0.15, -FONDO / 2 - 0.02, 0.225), r, 0.05, brass(), 0.01, FRONT, n=28)
        box(t, (0.66 + i * 0.15, -FONDO / 2 - 0.05, 0.225), (0.012, 0.012, r * 1.5), MADERA_2, 0.003)
    a = group("Antena", t, (0, 0.05, 0.12 + ALTO))
    ball(a, (0, 0, 0.0), (0.16, 0.12, 0.09), GRAFITO, n=28)
    for s in (-1, 1):
        line(a, [(s * 0.05, 0, 0.05), (s * 0.46, 0, 0.62)], 0.014, brass(rims))
        ball(a, (s * 0.46, 0, 0.62), 0.034, brass(), n=16)
    hacer_perfiles(p)
    hacer_marco(p)
    tiembla(t, SALTO[1], 27, (0, 2.6, 0))
    tiembla(a, SALTO[1], 27, (0, 11, 0))


# Sofá y personas -------------------------------------------------------------------------------------


def cojin(par, pos, dims, color, rot=Z):
    box(par, pos, dims, color, min(dims) * 0.45, rot, seg=4)


def hacer_sofa(escena):
    """Sofá bajo en U: respaldo central hacia la cámara, dos módulos a los lados y cojines mostaza."""
    box(escena, (0, -1.62, S + 0.15), (3.1, 0.6, 0.22), AZUL_3, 0.05)
    box(escena, (0, -1.9, S + 0.3), (3.1, 0.2, 0.5), AZUL, 0.08)
    for i in (-1, 0, 1):
        cojin(escena, (i * 0.98, -1.55, S + 0.31), (0.95, 0.5, 0.15), AZUL_2)
        cojin(escena, (i * 0.98, -1.89, S + 0.5), (0.96, 0.23, 0.22), AZUL_2)
        box(escena, (i * 0.98, -2.004, S + 0.27), (0.9, 0.016, 0.3), AZUL_2, 0.007)
    for s in (-1, 1):
        box(escena, (s * 1.9, -1.1, S + 0.15), (0.84, 1.2, 0.22), AZUL_3, 0.05)
        cojin(escena, (s * 1.86, -0.86, S + 0.32), (0.78, 0.74, 0.15), AZUL_2)
        cojin(escena, (s * 1.86, -1.47, S + 0.32), (0.78, 0.44, 0.15), AZUL_2)
        box(escena, (s * 2.32, -1.08, S + 0.36), (0.18, 1.2, 0.62), AZUL, 0.08)
        for y in (-1.62, -0.6):
            cyl(escena, (s * 2.22, y, S + 0.03), 0.04, 0.06, MADERA_2, 0.01, n=14)
        cyl(escena, (s * 1.4, -1.9, S + 0.03), 0.04, 0.06, MADERA_2, 0.01, n=14)
        cojin(escena, (s * 1.2, -1.66, S + 0.54), (0.42, 0.16, 0.36), MOSTAZA if s < 0 else CREMA,
              (deg(-14), deg(8 * s), deg(-10 * s)))


def hacer_persona(escena, papel, nombre, torso, manga, pelo, piel):
    """Persona sentada que sigue su papel: muslos al frente y pies en la alfombra. Devuelve (cuerpo, cabeza)."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, (0, 0, deg(papel.rumbo)), ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.11, -0.22, 0.5), 0.088, 0.5, CARA, 0.035, FRONT, top=0.095)
        cyl(c, (s * 0.11, -0.46, 0.3), 0.075, 0.42, CARA, 0.03)
        ball(c, (s * 0.11, -0.46, 0.5), 0.09, CARA)
        box(c, (s * 0.11, -0.5, 0.125), (0.15, 0.25, 0.08), ink, 0.035)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(rims), 0.008)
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
    graba(raiz, "location", lambda f: (*papel.sitio, papel.suelo(f)))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    return c, n


def hacer_ana(escena):
    c, n = hacer_persona(escena, PAPEL_ANA, "Ana", ROSA, ROSA, "#5a3425", "#e0a67c")
    ball(n, (0, 0.12, 0.03), (0.19, 0.11, 0.24), "#5a3425", n=28)
    for s in (-1, 1):
        ball(n, (s * 0.175, 0.02, 0.04), (0.055, 0.09, 0.19), "#5a3425", n=20)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    ring(c, (0, 0, 0.5), 0.215, 0.024, "#cf7c95")


def hacer_probador(escena):
    c, _ = hacer_persona(escena, PAPEL_PROBADOR, "Probador", CIAN, MARFIL, "#332435", "#be7556")
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), PORCELANA, 0.006, (deg(5), 0, 0))
    # Cuenco de palomitas en el regazo, que da un bote con él; las palomitas saltan y vuelven a caer dentro.
    cuenco = group("Cuenco", c, CUENCO)
    cyl(cuenco, (0, 0, 0.07), 0.09, 0.13, PORCELANA, 0.02, n=36, top=0.17)
    ring(cuenco, (0, 0, 0.135), 0.168, 0.014, AZUL_2)
    cyl(cuenco, (0, 0, 0.13), 0.15, 0.02, MARFIL, 0.006, n=32)
    for i in range(7):
        a, r = i * 2.4, 0.03 + 0.016 * i
        sitio = (r * cos(a), r * sin(a), 0.16)
        p = group("Palomita", cuenco, sitio)
        ball(p, Z, (0.042, 0.038, 0.034), MARFIL if i % 2 else "#f3dda0", n=12)
        salto = tramo(valores_lanza(30 + i % 2, 35 + i % 2, sitio, sitio, 0.2 + 0.05 * (i % 4)))
        graba(p, "location", salto)


def hacer_mando(escena):
    """Mando grande: caja oscura, botones claros y uno cian; al pulsar salen dos ondas."""
    g = group("Mando", escena)
    box(g, (0, 0.1, 0), (0.15, 0.44, 0.075), GRAFITO, 0.03)
    box(g, (0, 0.325, 0), (0.1, 0.02, 0.05), ink, 0.008)
    cyl(g, (0, 0.23, 0.04), 0.042, 0.02, lit(co, 1.2), 0.006, n=24)
    for i in range(6):
        cyl(g, (-0.03 + 0.06 * (i % 2), 0.13 - 0.06 * (i // 2), 0.04), 0.02, 0.018, NIEBLA, 0.005, n=14)
    graba(g, "location", lambda f: mando(f)[0])
    graba(g, "rotation_euler", lambda f: mando(f)[1])
    for i in range(2):
        o = group("Onda", g, (0, 0.42 + 0.13 * i, 0))
        ring(o, Z, 0.09 + 0.05 * i, 0.016, lit(co, 1.5), rot=FRONT)
        visible(o, (11 + i, 12 + i))


# Salón -----------------------------------------------------------------------------------------------


def hacer_salon(escena):
    """Pared mostaza con listones, tarima, alfombra, un cuadro abstracto, la planta y la lámpara de pie."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, MADERA_3, 0.004, n=112)
    for i in range(7):
        y = -2.1 + i * 0.7
        box(escena, (0, y, S + 0.001), (2 * (2.58 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), MADERA, 0.001)
    cyl(escena, (0, -0.55, S + 0.006), 1.42, 0.012, CREMA, 0.004, n=96)
    ring(escena, (0, -0.55, S + 0.013), 1.28, 0.012, AZUL_2)
    box(escena, (0, 1.79, 1.78), (4.7, 0.2, 2.84), MOSTAZA, 0.03)
    for i in range(9):
        box(escena, (-2.2 + i * 0.55, 1.684, 1.84), (0.03, 0.025, 2.6), MOSTAZA_2, 0.008)
    box(escena, (0, 1.67, S + 0.09), (4.74, 0.06, 0.18), MARFIL, 0.018)
    box(escena, (0, 1.78, 3.22), (4.8, 0.28, 0.08), MADERA, 0.025)
    for x, color in ((-1.78, AZUL_2), (1.83, SALVIA)):
        box(escena, (x, 1.66, 2.72), (0.62, 0.05, 0.5), MADERA_2, 0.018)
        box(escena, (x, 1.63, 2.72), (0.52, 0.02, 0.4), MARFIL, 0.006)
        cyl(escena, (x - 0.06, 1.615, 2.7), 0.11, 0.014, color, 0.004, FRONT, n=36)
        box(escena, (x + 0.12, 1.613, 2.66), (0.14, 0.012, 0.2), MOSTAZA_2, 0.004)

    m = group("Planta", escena, (-1.86, 1.12, S))
    cyl(m, (0, 0, 0.2), 0.17, 0.4, MARFIL, 0.03, top=0.23)
    ring(m, (0, 0, 0.3), 0.212, 0.018, AZUL_2)
    cyl(m, (0, 0, 0.395), 0.2, 0.02, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.4))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.25), (75, 17, 1.0), (150, 14, 1.1), (225, 16, 0.86),
                                            (290, 20, 0.95), (30, 28, 0.6), (190, 30, 0.58))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.13, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    tiembla(mata, 22, 27, (3, 5, 0))

    p = group("Lámpara", escena, (1.86, 1.12, S))
    cyl(p, (0, 0, 0.025), 0.2, 0.05, brass(), 0.012, n=40)
    cyl(p, (0, 0, 0.8), 0.022, 1.55, brass(), 0.004, n=16)
    g = group("Pantalla de tela", p, (0, 0, 1.55))
    cyl(g, (0, 0, 0.1), 0.3, 0.42, lit(MARFIL, 0.5), 0.02, n=48, top=0.19)
    ring(g, (0, 0, -0.1), 0.298, 0.014, brass())
    line(g, [(0.1, -0.12, -0.1), (0.1, -0.12, -0.34)], 0.008, brass())
    ball(g, (0.1, -0.12, -0.36), 0.026, lit(amber, 0.8), n=14)
    tiembla(g, 22, 27, (0, 6, 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_salon(escena)
    hacer_tele(escena)
    hacer_sofa(escena)
    hacer_ana(escena)
    hacer_probador(escena)
    hacer_mando(escena)
    return dict(ACCIONES)
