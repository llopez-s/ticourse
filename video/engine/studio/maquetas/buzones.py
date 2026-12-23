"""Los buzones del portal: «no hay buzón» no es lo mismo que «hay buzón, pero esa bandeja está vacía».

Un mueble enorme verde botella y latón, encastrado en una pared de azulejo marfil. Tiene cinco puertas; en la sexta
posición, abajo a la derecha, no hay nada: el mismo azulejo del resto de la pared, a ras, sin marco ni sombra. La
puerta central de arriba esconde dos bandejas: una con un sobre celeste y otra vacía, de fieltro oscuro con borde de
latón. Un cartero de azul lo recorre. Alrededor, un felpudo, un paragüero y una planta. No hay letras.

- `nadie`: con una carta en alto, el cartero recorre las placas, que se encienden una a una. En el sitio que falta
  llama con los nudillos a la pared; se encoge de hombros y aparece un contorno coral de trazos.
- `vacio`: subido a una caja, abre la puerta central, saca la bandeja vacía y la inclina hacia la cámara. Encima cae
  una tarjeta marfil con lomo de latón y se enciende un piloto menta en la puerta.
- `igual`: dos atriles, uno con el contorno y otro con la bandeja vacía. Sobre los dos caen a la vez dos relojes de
  arena idénticos, que dan la vuelta y sueltan la arena al mismo tiempo.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  nadie   1 anda hasta el centro; se encienden las placas de la izquierda y la central de arriba   reposo 13-15
         16 se encienden las otras dos; pasa ante el hueco y se vuelve hacia él                    reposo 27-28
         28 llama a la pared (golpes en 31 y 34) y el azulejo tiembla                              reposo 37-38
         38 se encoge de hombros; el contorno se dibuja entre 38 y 43                              reposo 43-46
  vacio  47 alarga el brazo y abre la puerta de par en par (tope en 57)                            reposo 60-62
         63 coge la bandeja vacía, la saca y la inclina                                            reposo 74-75
         75 cae la tarjeta (golpea en 80); la bandeja y el sobre tiemblan                          reposo 85-86
         86 se enciende el piloto menta; el cartero se vuelve y alza la mano                        reposo 92-96
  igual  97 mira arriba; caen los dos relojes (golpean en 105)                                     reposo 110-112
        112 suben un poco y dan la vuelta                                                          reposo 125-126
        126 la arena baja en tres pasos                                                            reposo 134-138

La escena está girada `ESC` grados: la cámara ve el mueble desde su izquierda, y sacar la bandeja se nota de lado.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, cae, gesto, golpe, sacude, valores_gesto
from maquetas.piezas import CELESTE, FRONT, HIDE, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.6, -28, 10)
ACCIONES = dict(nadie=[1, 46], vacio=[47, 96], igual=[97, 138])
# La carta en marcha, los hombros arriba, la puerta pasada de largo, la tarjeta y los relojes en lo alto, la vuelta.
EXTREMOS = [8, 20, 41, 57, 75, 100, 117]
# El contorno, entero; la puerta, abierta; la bandeja, fuera e inclinada; la tarjeta, asentada; los relojes, posados.
LATE_ANCHORS = {"nadie": 43, "puerta": 60, "bandeja": 74, "vacio": 74, "tarjeta": 85, "reloj1": 110, "reloj2": 110,
                "igual": 110}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "puerta": (0.7764, 0.4954, 2.16),  # cara interior de la hoja, ya abierta (60-96)
    "bandeja": (-0.134, 0.4835, 1.4071),  # tirador de la bandeja vacía, fuera (74-96)
    "tarjeta": (0.2157, 0.6722, 1.5788),  # la tarjeta posada (85-96)
    "hueco": (1.1267, 0.8313, 1.01),  # la pared lisa (siempre)
    "reloj1": (-1.7196, -0.7845, 2.12),  # el de la izquierda, sobre el contorno (110-138)
    "reloj2": (-0.1568, -1.6155, 2.12),  # el de la derecha, sobre la bandeja (110-138)
    "nadie": (1.3615, 0.7781, 1.51),  # canto de arriba del contorno (43-46)
    "vacio": (-0.1667, 0.8978, 1.7186),  # fondo vacío de la bandeja, junto a la tarjeta (74-96)
    "igual": (-0.8443, -1.0234, 2.12),  # entre los dos relojes (110-138)
    "foco": (-0.3699, 0.9608, 1.85),  # centro del mueble
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["igual"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -8  # giro de la escena en el mundo; la cámara queda 20 grados a su izquierda

VERDE, VERDE_2, VERDE_3 = "#14573f", "#1f7355", "#0d3a2b"
FIELTRO = "#0b2b22"
AZULEJO, JUNTA = "#f1ead6", "#c9bfa4"
MARFIL, CREMA = "#f6ecd2", "#e8dcc0"
PLACA_LUZ = "#ffe3a1"
MENTA = "#18c79c"
AZUL, AZUL_2 = "#2f5fa8", "#24497f"
CUERO, CUERO_2, MADERA = "#8a5230", "#5f3519", "#a8683f"
PIEL, PELO = "#d99a6c", "#3a2a22"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"
TINTA = "#8fb3c9"

# Mueble: plano del azulejo, paso de las celdas, centro de cada columna y de cada fila, y medidas de una puerta.
MURO, HONDO = 1.0, 0.62
PASO_X, PASO_Z = 1.0, 1.22
ARRIBA, ABAJO = 2.28, 1.06
PUERTAS = ((-1.0, ARRIBA), (-1.0, ABAJO), (0.0, ARRIBA), (0.0, ABAJO), (1.0, ARRIBA))  # en el orden en que se leen
ENCENDIDAS = (4, 8, 12, 18, 22)  # pose en que se enciende cada placa
HUECO = (1.0, ABAJO)
CENTRAL = 2
ANCHO, ALTO, CANTO = 0.88, 1.1, 0.05
BISAGRA = (0.44, 0.955)  # de la puerta central (x, y): a la derecha, para que la hoja abierta enseñe su cara interior
POMO = (-0.79, -0.08, -0.4)  # desde la bisagra, a media altura de la hoja
ABRE = 130.0
# Bandeja vacía: ancho, fondo, labio; borde de atrás guardada y fuera; altura y vuelco.
BW, BD, BH = 0.8, 0.62, 0.11
DENTRO, FUERA, BZ, VUELCA = 1.59, 0.99, 1.79, 42.0
ASA = (-0.37, -BD - 0.03, 0.07)  # por donde la coge el cartero
TARJETA = (0.12, -0.36)
CONTORNO = (0.68, 0.9)
# Atriles, en el plano de la pantalla (x a la derecha, y hacia el fondo).
ATRILES = ((-1.15, -1.3), (0.62, -1.3))
REPISA, CAE_DESDE, RELOJ_H = 1.52, 2.37, 1.2
CAJA = 0.3
ESCALA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose, para que una mano pueda seguirlo."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


# La puerta y la bandeja, que el cartero lleva de la mano.
PUERTA, SACA, INCLINA = (51, 60), (65, 70), (68, 74)
FASES_PUERTA = dict(previo=0, pasa=0.07)
FASES_SACA = dict(previo=0, pasa=0.05)
FASES_INCLINA = dict(previo=0, pasa=0.1)
abre = curva(*PUERTA, 0.0, ABRE, **FASES_PUERTA)
saca = curva(*SACA, DENTRO, FUERA, **FASES_SACA)
inclina = curva(*INCLINA, 0.0, VUELCA, **FASES_INCLINA)


def en_puerta(p, f):
    """Un punto de la hoja central (desde la bisagra, a media altura) en la escena."""
    x, y = gira(p, abre(f))
    return BISAGRA[0] + x, BISAGRA[1] + y, ARRIBA + p[2]


def en_bandeja(p, f):
    """Un punto de la bandeja vacía (desde el centro de su borde de atrás) en la escena."""
    y, z = gira(p[1:], inclina(f))
    return p[0], saca(f) + y, BZ + z


def frente(p, giro=CAMERA[2] - ESC):
    """Del plano de la pantalla a la escena."""
    return (*gira(p, giro), *p[2:])


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    medio = REPISA + RELOJ_H / 2
    escena = dict(
        puerta=en_puerta((-0.44, 0.03, -0.12), 60),
        bandeja=en_bandeja((-0.2, -BD - 0.03, 0.07), 74),
        tarjeta=en_bandeja((*TARJETA, 0.04), 85),
        hueco=(HUECO[0], MURO - 0.02, HUECO[1] - 0.05),
        reloj1=frente((ATRILES[0][0], ATRILES[0][1] - 0.2, medio)),
        reloj2=frente((ATRILES[1][0], ATRILES[1][1] - 0.2, medio)),
        nadie=(HUECO[0] + 0.24, MURO - 0.04, HUECO[1] + CONTORNO[1] / 2),
        vacio=en_bandeja((-0.29, -0.14, 0.03), 74),
        igual=frente((sum(x for x, _ in ATRILES) / 2, ATRILES[0][1], medio)),
        foco=(-0.5, MURO - 0.1, 1.85),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# El cartero ------------------------------------------------------------------------------------------
# Todo se calcula pose a pose. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e»), que puede
# ser una función de la pose; el brazo apunta hacia él y se estira lo justo para tocarlo.

LADO = frente((2.12, -0.1))  # su sitio en `igual`
CUERPO = pista((1, (-1.75, 0.1)), (4, (-1.78, 0.1)), (13, (-0.4, 0.15)), (16, (-0.42, 0.15)), (26, (1.84, 0.5)),
               (38, (1.84, 0.5)), (41, (2.12, 0.4)), (46, (2.12, 0.4)), (47, (-0.8, 0.44)),
               (70, (-0.8, 0.44)), (74, (-0.95, 0.44)),
               (96, (-0.95, 0.44)),
               (97, LADO))
RUMBO = pista((1, 55), (4, 75), (24, 75), (27, -75), (38, -75), (41, -22), (46, -22), (47, 100), (86, 100), (91, 38),
              (96, 38), (97, -52))
SUBE = pista((1, 0.0), (38, 0.0), (39, -0.05), (41, 0.05), (43, 0.0), (46, 0.0), (47, CAJA), (49, CAJA - 0.03),
             (52, CAJA), (79, CAJA), (81, CAJA + 0.05), (83, CAJA), (96, CAJA), (97, 0.0), (104, 0.0), (106, 0.13),
             (108, 0.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = pista((1, (0, 0, 0)), (4, (-10, 0, 25)), (8, (8, 0, 25)), (12, (-12, 0, 25)), (15, (-12, 0, 25)),
               (18, (6, 0, 25)), (22, (-12, 0, 20)), (27, (6, 0, -25)), (31, (12, 0, -25)), (34, (6, 0, -25)),
               (38, (6, 0, -25)), (41, (-4, 16, 0)), (46, (-4, 16, 0)), (47, (0, 0, 0)), (51, (-6, 0, -10)),
               (60, (-14, 0, -14)), (62, (-14, 0, -14)), (65, (8, 0, -10)), (74, (14, 0, -20)), (77, (-16, 0, -14)),
               (81, (16, 0, -14)), (85, (12, 0, -14)), (86, (12, 0, -14)), (91, (-4, 0, 0)), (96, (-4, 0, 0)),
               (97, (0, 0, 0)), (100, (-22, 0, 0)), (105, (6, 0, -8)), (110, (0, 0, -8)), (112, (0, 0, -8)),
               (117, (-6, 18, -8)), (124, (0, 0, -8)), (126, (0, 0, -8)), (129, (10, 0, -8)), (134, (0, 8, -8)))
ANDA = ((4, 13), (16, 26), (38, 41))
NUDILLOS = MURO - 0.095  # con la mano ahí, toca el azulejo


def _pomo(f):
    return en_puerta((POMO[0], POMO[1] - 0.05, POMO[2]), f)


def _asa(f):
    return en_bandeja(ASA, f)


# Su mano derecha (-1, hacia -x del cuerpo) y la izquierda (1).
MANOS = {
    -1: ((1, "c", (-0.3, -0.12, 0.47)), (26, "c", (-0.3, -0.12, 0.47)), (29, "e", (1.36, 0.76, 1.32)),
         (31, "e", (1.33, NUDILLOS, 1.3)), (32, "e", (1.36, 0.78, 1.32)), (34, "e", (1.33, NUDILLOS, 1.3)),
         (37, "c", (-0.3, -0.12, 0.47)), (38, "c", (-0.3, -0.12, 0.47)), (39, "c", (-0.3, -0.1, 0.45)),
         (41, "c", (-0.56, -0.24, 0.93)), (43, "c", (-0.56, -0.24, 0.87)), (46, "c", (-0.56, -0.24, 0.87)),
         (47, "c", (-0.3, -0.12, 0.47)), (77, "c", (-0.3, -0.12, 0.47)), (81, "c", (-0.44, -0.3, 0.72)),
         (85, "c", (-0.3, -0.12, 0.47)), (86, "c", (-0.3, -0.12, 0.47)),
         (90, "c", (-0.6, -0.06, 1.18)), (92, "c", (-0.6, -0.06, 1.12)), (96, "c", (-0.6, -0.06, 1.12)),
         (97, "c", (-0.3, -0.12, 0.47)), (112, "c", (-0.3, -0.12, 0.47)),
         (117, "c", (-0.42, -0.3, 1.02)), (124, "c", (-0.42, -0.3, 0.8)), (138, "c", (-0.42, -0.3, 0.8))),
    1: ((1, "c", (0.28, -0.3, 1.1)), (4, "c", (0.28, -0.34, 1.0)), (7, "c", (0.28, -0.24, 1.22)),
        (25, "c", (0.28, -0.24, 1.22)), (28, "c", (0.34, -0.36, 0.66)), (38, "c", (0.34, -0.36, 0.66)),
        (41, "c", (0.56, -0.24, 0.93)), (43, "c", (0.56, -0.24, 0.87)), (46, "c", (0.56, -0.24, 0.87)),
        (47, "c", (0.3, -0.14, 0.55)), (50, "e", _pomo), (52, "e", _pomo), (53, "c", (0.28, -0.46, 1.05)),
        (60, "c", (0.3, -0.28, 0.58)), (62, "c", (0.3, -0.28, 0.58)), (65, "e", _asa), (69, "e", _asa),
        (74, "c", (0.3, -0.3, 0.6)), (77, "c", (0.3, -0.3, 0.6)), (81, "c", (0.44, -0.34, 0.8)),
        (85, "c", (0.3, -0.3, 0.6)), (86, "c", (0.3, -0.3, 0.6)), (91, "c", (0.3, -0.12, 0.47)),
        (97, "c", (0.3, -0.12, 0.47)), (112, "c", (0.3, -0.12, 0.47)),
        (117, "c", (0.42, -0.3, 1.02)), (124, "c", (0.42, -0.3, 0.8)), (138, "c", (0.42, -0.3, 0.8))),
}


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
    return 0.0, 0.0


def al_cuerpo(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] - x, p[1] - y), -RUMBO(f))
    return dx / ESCALA, dy / ESCALA, (p[2] - S - SUBE(f) - marcha(f)[1]) / ESCALA


def a_la_escena(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), RUMBO(f))
    return x + dx, y + dy, S + SUBE(f) + marcha(f)[1] + p[2] * ESCALA


def mano(lado, f):
    """Dónde está la mano, medido en el cuerpo."""
    def sitio(punto):
        _, tipo, p = punto
        p = p(f) if callable(p) else p
        return al_cuerpo(p, f) if tipo == "e" else p
    filas = MANOS[lado]
    p = sitio(filas[-1])
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
            break
    if lado < 0:  # el brazo libre se balancea al andar
        p = (p[0], p[1] - 0.2 * sin(deg(marcha(f)[0]) * 1.6), p[2])
    # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(a - b for a, b in zip(p, hombro))
    falta = max(1, 0.8 * BRAZO / hypot(*d))
    return tuple(a + b * falta for a, b in zip(hombro, d))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = tuple(a - b for a, b in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    largo = hypot(*d)
    return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def limites(ob, campo, reposo, vacio=None):
    """Reposo en los extremos de cada acción; `vacio` es el valor con que acaba esa acción, si es otro."""
    for f in BORDES:
        key(ob, f, campo, vacio if vacio is not None and f == ACCIONES["vacio"][1] else reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def trazos(par, ancho, alto, y, nx, nz, grueso=0.05):
    """Contorno rectangular de trazos coral, en orden desde arriba a la izquierda. Devuelve los trazos."""
    color, salida = lit(coral, 1.25), []
    for lado in range(4):
        n, largo = (nx, ancho) if lado % 2 == 0 else (nz, alto)
        paso = largo / n
        for i in range(n):
            t = (i + 0.5) * paso
            x, z, giro = ((t - ancho / 2, alto / 2, 0), (ancho / 2, alto / 2 - t, 90), (ancho / 2 - t, -alto / 2, 0),
                          (-ancho / 2, t - alto / 2, 90))[lado]
            salida.append(box(par, (x, y, z), (paso * 0.6, 0.03, grueso), color, 0.012, (0, deg(giro), 0), "Trazo"))
    return salida


def hacer_bandeja(par):
    """Bandeja vacía: fondo de fieltro oscuro, labios verdes con canto de latón y tirador. Origen: borde de atrás."""
    g = group("Bandeja", par)
    box(g, (0, -BD / 2, 0.012), (BW, BD, 0.024), VERDE_2, 0.008)
    box(g, (0, -BD / 2, 0.028), (BW - 0.06, BD - 0.06, 0.012), FIELTRO, 0.004)
    for s in (-1, 1):
        box(g, (s * (BW / 2 - 0.015), -BD / 2, BH / 2), (0.03, BD, BH), VERDE_2, 0.01)
        box(g, (s * (BW / 2 - 0.015), -BD / 2, BH), (0.045, BD + 0.02, 0.024), brass(), 0.008)
    for y in (-0.015, -BD + 0.015):
        box(g, (0, y, BH / 2), (BW, 0.03, BH), VERDE_2, 0.01)
        box(g, (0, y, BH), (BW + 0.015, 0.045, 0.024), brass(), 0.008)
    box(g, (0, -BD - 0.03, 0.055), (0.34, 0.04, 0.04), brass(), 0.014)
    return g


def hacer_sobre(par, color, solapa, ancho=0.56, alto=0.36):
    """Sobre de pie, de cara a -y, con el origen en el centro de su base."""
    box(par, (0, 0, alto / 2), (ancho, 0.035, alto), color, 0.012)
    line(par, [(-ancho / 2 + 0.02, -0.022, alto - 0.02), (0, -0.026, alto * 0.45),
               (ancho / 2 - 0.02, -0.022, alto - 0.02)], 0.011, solapa)
    cyl(par, (0, -0.03, alto * 0.45), 0.045, 0.02, brass(), 0.006, FRONT, n=24)


def hacer_puerta(par, centro):
    """Hoja con plafón, placa, mirilla, ranura, cerradura, pomo y bisagras. Devuelve la hoja y la luz de la placa."""
    h = group("Puerta", par, (centro[0] + BISAGRA[0], BISAGRA[1], centro[1]))
    m = -ANCHO / 2
    box(h, (m, 0, 0), (ANCHO, CANTO, ALTO), VERDE_2, 0.018)
    box(h, (m, -0.028, -0.17), (0.7, 0.02, 0.62), VERDE, 0.014)
    box(h, (m, -0.036, -0.17), (0.6, 0.02, 0.52), VERDE_2, 0.014)
    box(h, (m, -0.034, 0.345), (0.66, 0.035, 0.25), brass(), 0.014)
    box(h, (m, -0.05, 0.345), (0.58, 0.02, 0.17), MARFIL, 0.008)
    luz = group("Placa encendida", h, (m, -0.058, 0.345))
    box(luz, Z, (0.6, 0.02, 0.19), lit(PLACA_LUZ, 1.5), 0.008)
    for z, w in ((0.375, 0.4), (0.315, 0.27)):  # renglones, sin letras
        box(h, (m - (0.4 - w) / 2, -0.07, z), (w, 0.012, 0.03), VERDE_3, 0.005)
    ring(h, (m, -0.05, 0.02), 0.068, 0.018, brass(), rot=FRONT)
    ball(h, (m, -0.042, 0.02), (0.062, 0.022, 0.062), ink, n=20)
    box(h, (m, -0.05, -0.17), (0.46, 0.025, 0.1), brass(), 0.012)
    box(h, (m, -0.064, -0.17), (0.38, 0.012, 0.03), ink, 0.004)
    cyl(h, (POMO[0], -0.045, POMO[2]), 0.05, 0.03, brass(), 0.008, FRONT, n=28)
    ball(h, POMO, 0.045, brass(), n=20)
    cyl(h, (POMO[0], -0.04, POMO[2] + 0.14), 0.034, 0.03, brass(rims), 0.006, FRONT, n=24)
    for z in (-0.38, 0.38):
        cyl(h, (0.012, -0.03, z), 0.026, 0.17, brass(), 0.008, n=18)
    return h, luz


def hacer_muro(escena):
    """Pared de azulejo con el mueble encastrado. El azulejo del hueco es el mismo que el de alrededor y va a ras.
    Devuelve el grupo de azulejos del hueco."""
    fondo, medio = MURO + HONDO, MURO + HONDO / 2
    box(escena, (0, fondo + 0.05, 1.77), (4.0, 0.1, 2.84), JUNTA, 0.02)
    for s in (-1, 1):
        box(escena, (s * 1.75, medio, 1.77), (0.5, HONDO, 2.84), JUNTA, 0.01)
    box(escena, (HUECO[0], medio, 1.0), (PASO_X, HONDO, 1.3), JUNTA, 0.01)
    box(escena, (0, MURO + 0.28, S + 0.05), (4.06, 0.68, 0.1), VERDE_3, 0.02)  # rodapié
    box(escena, (0, medio + 0.02, 3.17), (4.08, HONDO + 0.16, 0.07), CREMA, 0.025)
    fijos = group("Azulejos", escena)
    hueco = group("Azulejos del hueco", escena, (HUECO[0], MURO, HUECO[1]))
    paso = PASO_Z / 5
    for fila in range(11):
        z = 0.45 + (fila + 0.5) * paso
        for x in (-1.75, 0.75, 1.25, 1.75):
            dentro = 0 < x < 1.5
            if dentro and fila > 4:
                continue
            sitio = (x - HUECO[0], -0.005, z - HUECO[1]) if dentro else (x, MURO - 0.005, z)
            box(hueco if dentro else fijos, sitio, (0.493, 0.02, 0.237), AZULEJO, 0.007)
    return hueco


def hacer_mueble(escena):
    """El mueble: cuerpo, bastidor en L, cornisa y las cinco puertas. Devuelve las hojas y las luces."""
    medio = MURO + HONDO / 2
    for i, (x, z) in enumerate(PUERTAS):
        if i != CENTRAL:
            box(escena, (x, medio, z), (PASO_X, HONDO - 0.02, PASO_Z), VERDE_3, 0.01)
    # Interior de la puerta central: forro claro, para que se recorten las dos bandejas.
    box(escena, (0, MURO + HONDO - 0.02, ARRIBA), (0.94, 0.03, 1.14), CREMA, 0.006)
    for s in (-1, 1):
        box(escena, (s * 0.47, medio, ARRIBA), (0.04, HONDO, 1.14), CREMA, 0.006)
        box(escena, (0, medio, ARRIBA + s * 0.58), (0.94, HONDO, 0.04), CREMA, 0.006)
    box(escena, (0, medio, 2.262), (0.92, HONDO - 0.02, 0.03), brass(), 0.008)
    # Bastidor: montantes y travesaños. En el hueco no hay ninguno por la derecha ni por abajo.
    y, d = MURO - 0.03, 0.09
    for x in (-1.5, -0.5):
        box(escena, (x, y, 1.67), (0.1, d, 2.52), VERDE, 0.02)
    box(escena, (0.5, y, ABAJO), (0.1, d, PASO_Z + 0.06), VERDE, 0.02)
    for x in (0.5, 1.5):
        box(escena, (x, y, ARRIBA), (0.1, d, PASO_Z + 0.08), VERDE, 0.02)
    box(escena, (-0.5, y - 0.004, 0.46), (2.1, d, 0.1), VERDE, 0.02)
    for z in (1.67, 2.89):
        box(escena, (0, y - 0.004, z), (3.1, d, 0.1), VERDE, 0.02)
    for x, z in ((-1.5, 1.67), (-0.5, 1.67), (0.5, 1.67), (1.5, 1.67), (-1.5, 0.46), (-0.5, 0.46), (0.5, 0.46)):
        cyl(escena, (x, y - 0.052, z), 0.03, 0.02, brass(), 0.006, FRONT, n=18)
    # Cornisa con filete de latón y un sobre en relieve.
    box(escena, (0, MURO - 0.05, 2.98), (3.22, 0.18, 0.1), VERDE_2, 0.03)
    box(escena, (0, MURO - 0.08, 3.045), (3.3, 0.24, 0.04), brass(), 0.014)
    remate = group("Remate", escena, (0, MURO - 0.12, 3.06))
    box(remate, (0, 0, 0.15), (0.62, 0.1, 0.3), VERDE_2, 0.045)
    box(remate, (0, -0.055, 0.15), (0.42, 0.02, 0.21), brass(), 0.008)
    line(remate, [(-0.18, -0.07, 0.23), (0, -0.07, 0.13), (0.18, -0.07, 0.23)], 0.01, VERDE_3)
    return [hacer_puerta(escena, c) for c in PUERTAS]


def hacer_cartero(escena):
    """El cartero articulado: gorra con visera, insignia y bolsa cruzada."""
    raiz = group("Cartero", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    piernas, brazos = [], {}
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, AZUL_2, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        piernas.append(p)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, AZUL, 0.08, top=0.18)
    cyl(c, (0, 0, 0.5), 0.226, 0.05, ink, 0.012)
    box(c, (0, -0.222, 0.5), (0.07, 0.02, 0.05), brass(), 0.008)
    for z in (0.62, 0.74):
        ball(c, (0, -0.205 + (z - 0.62) * 0.1, z), 0.018, brass(), n=10)
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, AZUL)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, AZUL, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(), 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        brazos[s] = b
    # Bolsa de cuero en la cadera, con correa cruzada y un sobre que asoma.
    line(c, [(0.17, -0.1, 0.9), (0.02, -0.23, 0.74), (-0.2, -0.17, 0.52)], 0.022, CUERO_2, soft=True)
    bolsa = group("Bolsa", c, (-0.27, 0.02, 0.4), (0, 0, deg(-90)))
    box(bolsa, Z, (0.34, 0.13, 0.26), CUERO, 0.035)
    box(bolsa, (0, -0.07, 0.05), (0.35, 0.025, 0.17), CUERO_2, 0.02)
    box(bolsa, (0, -0.088, -0.02), (0.05, 0.02, 0.05), brass(), 0.008)
    box(bolsa, (0.05, 0.01, 0.15), (0.2, 0.02, 0.12), MARFIL, 0.006, (0, deg(8), 0))
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.17), (0.207, 0.17, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink)
    box(n, (0, -0.192, 0.075), (0.13, 0.03, 0.035), PELO, 0.014)
    cyl(n, (0, 0.01, 0.27), 0.205, 0.07, AZUL_2, 0.015)
    cyl(n, (0, 0.01, 0.335), 0.2, 0.09, AZUL, 0.03, top=0.235)
    cyl(n, (0, -0.13, 0.243), 0.17, 0.02, ink, 0.008, (deg(8), 0, 0))
    cyl(n, (0, -0.203, 0.315), 0.04, 0.02, brass(), 0.006, FRONT, n=20)
    return raiz, c, piernas, brazos, n


def hacer_atril(par, x, y):
    """Atril de latón con tablero inclinado y repisa arriba. Devuelve el que tiembla y su tablero."""
    g = group("Atril", par, (x, y, S))
    alto = REPISA - S
    cyl(g, (0, 0, 0.04), 0.4, 0.08, VERDE_3, 0.025, n=56)
    ring(g, (0, 0, 0.082), 0.35, 0.012, brass())
    cyl(g, (0, 0.14, alto / 2), 0.05, alto - 0.1, brass(), 0.012, n=28)
    cyl(g, (0, 0, alto - 0.035), 0.5, 0.07, VERDE, 0.022, n=64)
    cyl(g, (0, 0, alto - 0.075), 0.46, 0.03, brass(), 0.008, n=64)
    t = group("Tablero", g, (0, -0.1, 0.59), (deg(-14), 0, 0))
    box(t, Z, (1.06, 0.06, 0.88), brass(), 0.028)
    return g, t


def hacer_reloj(par):
    """Reloj de arena con el origen en la base. Sin vidrio: cantos claros que dibujan las dos ampollas.
    Devuelve el que gira y la arena: abajo, colgada del cuello, montón nuevo e hilo."""
    r = group("Vuelta", par, (0, 0, RELOJ_H / 2))
    for s in (-1, 1):
        cyl(r, (0, 0, s * (RELOJ_H / 2 - 0.035)), 0.42, 0.07, brass(), 0.022, n=56)
        cyl(r, (0, 0, s * (RELOJ_H / 2 - 0.082)), 0.36, 0.03, VERDE_2, 0.008, n=56)
        perfil = [(0.3, 0.5), (0.31, 0.38), (0.25, 0.22), (0.11, 0.08), (0.035, 0.0)]
        for a in (0, 180):
            c, d = cos(deg(a)), sin(deg(a))
            line(r, [(q * c, q * d, s * z) for q, z in perfil], 0.013, PORCELANA, soft=True)
        ring(r, (0, 0, s * 0.38), 0.31, 0.01, PORCELANA)
    ring(r, Z, 0.05, 0.022, brass())
    for a in (45, 135, 225, 315):
        cyl(r, (0.36 * cos(deg(a)), 0.36 * sin(deg(a)), 0), 0.024, RELOJ_H - 0.12, brass(), 0.006, n=16)
    color = lit(amber, 0.35)
    posada = group("Arena posada", r, (0, 0, -0.5))
    cyl(posada, (0, 0, 0.15), 0.275, 0.3, color, 0.02, top=0.17)
    colgada = group("Arena colgada", r)
    cyl(colgada, (0, 0, -0.2), 0.255, 0.33, color, 0.01, top=0.03)
    monton = group("Montón nuevo", r, (0, 0, 0.5))
    cyl(monton, (0, 0, -0.13), 0.06, 0.26, color, 0.01, top=0.27)
    hilo = group("Hilo", r)
    cyl(hilo, (0, 0, 0.23), 0.014, 0.5, color, 0.002, n=12)
    return r, posada, colgada, monton, hilo


def hacer_contexto(escena):
    """Felpudo, paragüero y planta. Devuelve los paraguas y la mata, que se mecen."""
    box(escena, (0.1, -0.42, S + 0.012), (1.7, 0.7, 0.024), CUERO, 0.01)
    box(escena, (0.1, -0.42, S + 0.026), (1.54, 0.56, 0.012), CUERO_2, 0.005)
    for x in (-0.55, 0.75):
        box(escena, (x, -0.42, S + 0.034), (0.03, 0.56, 0.008), brass(), 0.003)
    p = group("Paragüero", escena, (-2.32, 0.72, S))
    cyl(p, (0, 0, 0.29), 0.17, 0.58, VERDE_2, 0.02, top=0.22)
    for z, r in ((0.08, 0.18), (0.5, 0.216)):
        ring(p, (0, 0, z), r, 0.014, brass())
    cyl(p, (0, 0, 0.575), 0.19, 0.02, ink, 0.005)
    mece = group("Paraguas", p, (0, 0, 0.3))
    for color, giro, incl in ((AZUL, 20, 9), (MARFIL, 160, 11)):
        u = group("Un paraguas", mece, (0.06 * cos(deg(giro)), 0.06 * sin(deg(giro)), 0), (0, deg(incl), deg(giro)))
        cyl(u, (0, 0, 0.42), 0.03, 0.7, color, 0.01, n=8, top=0.085)
        cyl(u, (0, 0, 0.86), 0.016, 0.24, brass(rims), 0.004, n=12)
        ring(u, (0.06, 0, 0.98), 0.06, 0.02, CUERO, a0=0, a1=pi, rot=FRONT)
    m = group("Planta", escena, (2.42, 1.02, S))
    cyl(m, (0, 0, 0.2), 0.17, 0.4, PORCELANA, 0.03, top=0.24)
    ring(m, (0, 0, 0.3), 0.225, 0.014, brass())
    cyl(m, (0, 0, 0.395), 0.2, 0.02, CUERO_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.4))
    for i, (giro, incl, alto) in enumerate(((10, 14, 0.9), (75, 30, 0.72), (150, 20, 0.8), (225, 26, 0.62),
                                            (290, 28, 0.7), (30, 44, 0.42))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    return mece, mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_cartero(escena, giro):
    raiz, cuerpo, piernas, brazos, cabeza = hacer_cartero(escena)
    graba(raiz, "location", lambda f: (*CUERPO(f), S + SUBE(f) + marcha(f)[1]))
    graba(cuerpo, "rotation_euler", lambda f: (0, 0, deg(RUMBO(f))))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
    for s, b in brazos.items():
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))
    # La carta va cogida por abajo y mira siempre a la cámara.
    fin = ACCIONES["nadie"][1]
    ve = group("Carta en la mano", escena)
    carta = group("Carta", ve, Z, (0, deg(-6), deg(giro)))
    hacer_sobre(carta, MARFIL, TINTA)
    for x in (-0.2, 0.2):
        box(carta, (x, -0.02, 0.045), (0.1, 0.012, 0.03), CELESTE, 0.004)

    def en_mano(f):
        x, y, z = a_la_escena(mano(1, min(f, fin)), min(f, fin))
        return x, y, z + 0.02
    graba(carta, "location", en_mano)
    visible(ve, (1, fin))


def anima_nadie(escena, luces, hueco):
    fin = ACCIONES["nadie"][1]
    for i, (luz, f) in enumerate(zip(luces, ENCENDIDAS)):
        visible(luz, (f, ACCIONES["vacio"][1] if i == CENTRAL else fin))
    sacude(hueco, 31, 37, 1.6)
    limites(hueco, "rotation_euler", Z)
    # Rayitas junto a los nudillos en cada golpe.
    toque = group("Toque", escena, (1.33, MURO - 0.05, 1.3))
    for a in (125, 160, 195, 235):
        c, d = cos(deg(a)), sin(deg(a))
        box(toque, (0.2 * c, 0, 0.2 * d), (0.13, 0.025, 0.032), lit(amber, 1.0), 0.01, (0, -deg(a), 0))
    visible(toque, (31, 32), (34, 35))
    contorno = group("Contorno", escena, (HUECO[0], MURO - 0.035, HUECO[1]))
    marcas = trazos(contorno, *CONTORNO, 0, 5, 7)
    for i, t in enumerate(marcas):
        visible(t, (38 + i * 6 // len(marcas), fin))


def anima_vacio(escena, hoja):
    fin = ACCIONES["vacio"][1]
    # Puerta: por dentro, un marco claro y el piloto.
    m = -ANCHO / 2
    box(hoja, (m, 0.03, 0), (0.74, 0.02, 0.96), CREMA, 0.009)
    cyl(hoja, (m, 0.045, 0.24), 0.13, 0.03, brass(), 0.01, FRONT, n=40)
    ball(hoja, (m, 0.055, 0.24), (0.092, 0.04, 0.092), VERDE_3, n=28)
    piloto = group("Piloto encendido", hoja, (m, 0.06, 0.24))
    ball(piloto, Z, (0.102, 0.05, 0.102), lit(MENTA, 1.5), n=28)
    ring(piloto, Z, 0.17, 0.014, lit(mint, 1.2), rot=FRONT)
    visible(piloto, (86, fin))
    gesto(hoja, "rotation_euler", *PUERTA, Z, (0, 0, deg(ABRE)), **FASES_PUERTA)
    limites(hoja, "rotation_euler", Z, (0, 0, deg(ABRE)))
    toca = golpe(75, 83)

    # Bandeja de arriba, con su sobre, que da un respingo con el golpe.
    alta = hacer_bandeja(group("Bandeja de arriba", escena, (0, DENTRO, 2.29)))
    apoyo = (deg(-12), 0, 0)
    sobre = group("Sobre", alta, (0.02, -0.4, 0.035), apoyo)
    hacer_sobre(sobre, CELESTE, PORCELANA, 0.6, 0.38)
    sacude(sobre, toca, 85, 5)
    limites(sobre, "rotation_euler", apoyo)

    # Bandeja vacía: sale, se inclina y recibe la tarjeta.
    baja = group("Bandeja de abajo", escena, (0, DENTRO, BZ))
    gesto(baja, "location", *SACA, (0, DENTRO, BZ), (0, FUERA, BZ), **FASES_SACA)
    limites(baja, "location", (0, DENTRO, BZ), (0, FUERA, BZ))
    gesto(baja, "rotation_euler", *INCLINA, Z, (deg(VUELCA), 0, 0), **FASES_INCLINA)
    limites(baja, "rotation_euler", Z, (deg(VUELCA), 0, 0))
    rebote = group("Rebote", baja)
    hacer_bandeja(rebote)
    sacude(rebote, toca, 85, (6, 0, 0))
    limites(rebote, "rotation_euler", Z)
    ve = group("Tarjeta a la vista", rebote)
    t = group("Tarjeta", ve)
    box(t, (0.02, 0, 0.012), (0.48, 0.36, 0.024), MARFIL, 0.01)
    box(t, (-0.225, 0, 0.014), (0.075, 0.37, 0.036), brass(), 0.01)
    for y, w in ((0.09, 0.28), (0.02, 0.32), (-0.05, 0.22)):
        box(t, (0.03 - (0.32 - w) / 2, y, 0.027), (w, 0.028, 0.006), CELESTE, 0.002)
    # Cae a plomo en la escena: visto desde la bandeja, inclinada, es bajar y retroceder a la vez.
    a, h = deg(VUELCA), 1.55
    reposo = (*TARJETA, 0.036)
    aire = (TARJETA[0], TARJETA[1] + h * sin(a), 0.036 + h * cos(a))
    cae(t, 75, 83, aire, reposo)
    limites(t, "location", aire, reposo)
    limites(t, "scale", (1, 1, 1))
    llano = (-a, deg(12), 0)
    gesto(t, "rotation_euler", 75, toca, llano, Z, previo=0, pasa=0)
    limites(t, "rotation_euler", llano, Z)
    visible(ve, (75, fin))

    # La caja en la que se sube.
    caja = group("Caja", escena, (-0.87, 0.44, S))
    box(caja, (0, 0, CAJA / 2 - 0.01), (0.6, 0.5, CAJA - 0.02), CUERO, 0.02)
    for z in (0.05, 0.14, 0.23):
        box(caja, (0, -0.255, z), (0.62, 0.02, 0.075), MADERA, 0.008)
    box(caja, (0, 0, CAJA - 0.012), (0.64, 0.54, 0.024), MADERA, 0.008)
    visible(caja, tuple(ACCIONES["vacio"]))


def anima_igual(escena, giro):
    ve = group("Atriles a la vista", escena, Z, (0, 0, deg(giro)))
    visible(ve, tuple(ACCIONES["igual"]))
    toca, pasos = golpe(99, 109), cadena(3, 126, 3)

    def queda(f, desde, hasta):
        """Los tres pasos de la arena, de dos poses cada uno."""
        return desde + (hasta - desde) * sum(suave(min(1, max(0, (f - p) / 2))) for p in pasos) / 3

    for i, (x, y) in enumerate(ATRILES):
        atril, tablero = hacer_atril(ve, x, y)
        if i:
            box(tablero, (0, -0.032, 0), (0.98, 0.02, 0.8), VERDE, 0.009)
            b = hacer_bandeja(tablero)
            b.location, b.rotation_euler = (0, -0.04, 0.29), (deg(64), 0, 0)
        else:
            for fx in (-0.5, 0.5):
                for fz in (-1, 0, 1):
                    box(tablero, (fx * 0.49, -0.032, fz * 0.267), (0.484, 0.02, 0.261), AZULEJO, 0.007)
            trazos(tablero, 0.64, 0.6, -0.055, 4, 4)
        # Los dos relojes son la misma pieza con las mismas claves.
        sitio, alto, aire = ((x, y, z) for z in (REPISA, CAE_DESDE, REPISA + 0.22))
        fuera = group("Reloj a la vista", ve)
        reloj = group("Reloj", fuera, alto)
        vuelta, posada, colgada, monton, hilo = hacer_reloj(reloj)
        visible(fuera, (99, FIN))
        cae(reloj, 99, 109, alto, sitio)
        limites(reloj, "scale", (1, 1, 1))
        gesto(reloj, "location", 112, 116, sitio, aire, previo=0, pasa=0.1)
        gesto(reloj, "location", 120, 125, aire, sitio, previo=0, pasa=0)
        limites(reloj, "location", alto)
        key(reloj, FIN, "location", sitio)
        gesto(vuelta, "rotation_euler", 113, 123, Z, (0, pi, 0), previo=0.04, pasa=0.05)
        limites(vuelta, "rotation_euler", Z)
        key(vuelta, FIN, "rotation_euler", (0, pi, 0))
        sacude(atril, toca, 109, 2.5)
        limites(atril, "rotation_euler", Z)
        visible(posada, (1, 117))
        graba(colgada, "scale", lambda f: (queda(f, 1, 0.5),) * 3 if f >= 118 else (HIDE,) * 3)
        graba(monton, "scale", lambda f: (queda(f, 0.35, 0.95),) * 3 if f >= 124 else (HIDE,) * 3)
        visible(hilo, (124, FIN))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hueco = hacer_muro(escena)
    puertas = hacer_mueble(escena)
    vecinos = hacer_contexto(escena)
    anima_cartero(escena, giro)
    anima_nadie(escena, [luz for _, luz in puertas], hueco)
    anima_vacio(escena, puertas[CENTRAL][0])
    anima_igual(escena, giro)
    # Paraguas y planta: los mueve el aire al pasar, la puerta, la tarjeta y el golpe de los relojes.
    for ob, sacudidas in zip(vecinos, (((5, 12), (57, 64), (105, 111)), ((24, 32), (80, 85), (105, 111)))):
        for tramo in sacudidas:
            sacude(ob, *tramo, (3, 5, 0))
        limites(ob, "rotation_euler", Z)
    return dict(ACCIONES)
