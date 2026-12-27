"""El ordenador antiguo que lleva la dirección atornillada por dentro: no se le cambia, se le jubila.

Un ordenador beis amarillento de los noventa, enorme, sobre una mesa de nogal: monitor de tubo encima de una caja con
dos disqueteras, rejillas y una tapa con bisagra. Dentro, engranajes de latón y una placa con cinco cuentas ámbar sujeta
con cuatro tornillos. Al lado, la técnica del chaleco ocre con su destornillador. Pared azul gris, una planta seca en la
repisa y un montón de disquetes. No hay letras ni cifras.

- `grabada`: la tapa cae y se ve la placa; la técnica mete el destornillador y hace palanca, resbala y sale rebotada. La
  placa ni se mueve; el monitor se tambalea.
- `jubila`: el antiguo se inclina, resbala por la mesa y cae en una caja de cartón. Un equipo moderno, menta y blanco,
  salta a su sitio y enciende la pantalla; la técnica aplaude.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  grabada  1 la tapa se abre y golpea la mesa (6); saltan los disquetes y giran los engranajes     reposo 10-11
          12 la técnica se acerca, mete el destornillador (16) y hace palanca                      reposo 21-22
          23 tira más, resbala (25) y sale rebotada (cae en 29); el monitor se tambalea            reposo 31-32
  jubila  33 el antiguo se inclina a un lado, resbala y se queda asomado al borde de la mesa       reposo 42-43
          44 vuelca y cae en la caja de cartón (50), que se hunde; el moderno da un respingo       reposo 53
          54 el moderno salta a la mesa (59) y enciende la pantalla (61); la técnica aplaude       reposo 63-64

La escena está girada `ESC` grados: la cámara ve el ordenador casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.2, 1.5, 24, 12)
ACCIONES = dict(grabada=[1, 32], jubila=[33, 64])
# La tapa a medio caer, la técnica en el aire y con los brazos arriba, el antiguo inclinado, asomado y volcando, y el
# moderno en lo alto del salto.
EXTREMOS = [5, 27, 29, 36, 42, 47, 57]
# La placa y la tapa, abierta; la punta, metida; la cara, tras el rebote; el antiguo, en su caja; el moderno, posado.
LATE_ANCHORS = {"placa": 7, "tapa": 9, "grabada": 16, "persona": 30, "jubila": 52, "moderno": 61}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "placa": (0.292, -0.4956, 1.58),  # las cuentas de la placa, con la tapa abierta (7-32)
    "monitor": (0.1298, -0.6795, 2.87),  # la pantalla del antiguo, sobre la mesa (1-33)
    "tapa": (0.6365, -0.4808, 0.92),  # la tapa abierta, colgando delante de la mesa (9-32)
    "persona": (2.3066, 0.1206, 1.755),  # la cara de la técnica, tras el rebote (30-32)
    "moderno": (0.1537, -0.0573, 2.15),  # la pantalla del moderno, ya en la mesa (61-64)
    "grabada": (0.9344, -0.0706, 1.68),  # la punta del destornillador, en el tornillo (16-24)
    "jubila": (-1.3124, -1.4097, 1.45),  # el antiguo, dentro de la caja de cartón (52-64)
    "foco": (0.5432, -0.3976, 1.8),  # el centro del ordenador, encima de la placa
}

S = 0.355  # suelo
FIN = ACCIONES["jubila"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 32  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda

BEIS, BEIS_2, BEIS_3 = "#dccb98", "#c5b27c", "#9c8751"
HUECO = "#3a3426"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4d30", "#935f3c", "#4f301d"
PARED, PARED_2, PARED_3 = "#7f94aa", "#93a7bb", "#5d7389"
CARTON, CARTON_2, CARTON_3 = "#c99a62", "#dcb27c", "#a4763f"
MENTA, MENTA_2 = "#8fdcc4", "#5fbfa3"
OCRE, OCRE_2 = "#d9a648", "#b8862f"
CAMISA, MARFIL = "#efe3cb", "#f7efdc"
AMBAR = "#f0a73c"
PELO, PIEL = "#5a3425", "#e0a67c"
SECO, SECO_2, BARRO = "#a98a4c", "#8a6a38", "#b8694c"
FOSFORO, TUBO = "#a9d79a", "#22352f"

# Mesa y ordenador antiguo, con el origen en el centro de su base.
T = 1.25  # tablero
MESA_X, MESA_L = 0.08, 2.3
CX, CY = 0.1, -0.05
CASO, CASO_H, CASO_F = 1.9, 0.95, 1.15
VANO_X, VANO_L, VANO_Z, VANO_H = 0.185, 1.37, 0.475, 0.8  # la abertura que cierra la tapa
FRENTE = -CASO_F / 2
PLACA = (VANO_X, FRENTE + 0.13, 0.33)
ABIERTA = 172.0
CARTON_X, CARTON_L, CARTON_F, CARTON_H = -1.86, 1.6, 1.1, 0.74
CARRO, CARRO_H = (1.96, 0.0), 0.62
MODERNO = (CX, -0.05, T)
ESPERA = (*CARRO, S + CARRO_H)
ESCALA = 1.25
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*puntos_, curva=suave):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= puntos_[0][0]:
            return puntos_[0][1]
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, curva((f - f0) / (f1 - f0)))
        return puntos_[-1][1]
    return valor


def seguida(*puntos_):
    """Como `pista`, pero a velocidad constante entre puntos."""
    return pista(*puntos_, curva=lambda t: t)


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# La técnica: dónde está, hacia dónde mira (0 = al frente), cuánto se inclina hacia delante y cuánto salta.
P0, P1, P2, P3 = (1.72, -1.2), (1.5, -1.24), (2.02, -1.12), (0.98, -1.38)
CUERPO = pista((1, P0), (5, P0), (7, (1.8, -1.2)), (10, P0), (12, P0), (15, P1), (22, P1), (24, (1.46, -1.23)),
               (29, P2), (32, P2), (33, P3), (64, P3))
RUMBO = pista((1, -72.0), (12, -72.0), (15, -112.0), (24, -112.0), (29, -20.0), (32, -20.0), (33, -40.0), (43, -40.0),
              (47, -62.0), (53, -62.0), (56, -14.0), (64, -14.0))
INCLINA = pista((1, 0.0), (4, 5.0), (7, -9.0), (10, 0.0), (12, 0.0), (15, 5.0), (17, 5.0), (18, -8.0), (19, 6.0),
                (20, -9.0), (21, -8.0), (22, -8.0), (24, -12.0), (27, -20.0), (29, 14.0), (31, 0.0), (32, 0.0),
                (33, 0.0), (47, 0.0), (49, 10.0), (52, 0.0), (64, 0.0))
SUBE = pista((1, 0.0), (5, 0.0), (7, 0.14), (9, 0.0), (24, 0.0), (27, 0.32), (29, 0.0), (49, 0.0), (51, 0.12),
             (53, 0.0), (59, 0.0), (60, 0.16), (61, 0.0), (62, 0.1), (63, 0.0), (64, 0.0))
CABEZA = pista((1, (4, 0, -10)), (5, (4, 0, -10)), (7, (-8, 0, 0)), (10, (6, 0, 0)), (12, (6, 0, 0)), (15, (12, 0, 14)),
               (22, (12, 0, 14)), (24, (-6, 0, 20)), (27, (-16, 0, 0)), (29, (16, 0, -10)), (31, (0, 12, -28)),
               (32, (0, 12, -28)), (33, (-10, 0, -20)), (43, (-10, 0, -20)), (47, (8, 0, -20)), (53, (8, 0, -20)),
               (57, (-14, 0, 10)), (60, (-8, 0, 0)), (64, (-8, 0, 0)))
PIERNAS = pista((1, 0.0), (12, 0.0), (13, 24.0), (14, -18.0), (15, 14.0), (24, 14.0), (26, -30.0), (28, 24.0),
                (30, 0.0), (64, 0.0))


def al_cuerpo(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] - x, p[1] - y), -RUMBO(f))
    dy, dz = gira((dy, p[2] - S - SUBE(f)), -INCLINA(f))
    return dx / ESCALA, dy / ESCALA, dz / ESCALA


def a_la_escena(p, f):
    x, y = CUERPO(f)
    dy, dz = gira((p[1] * ESCALA, p[2] * ESCALA), INCLINA(f))
    dx, dy = gira((p[0] * ESCALA, dy), RUMBO(f))
    return x + dx, y + dy, S + SUBE(f) + dz


# El destornillador: `PUNTA` es donde muerde, junto al borde derecho de la placa.
LARGO = 0.66
PUNTA = (CX + VANO_X + 0.47, CY + PLACA[1] - 0.06, T + PLACA[2] + 0.1)
_EN_MANO = pista((1, 1.0), (13, 1.0), (16, 0.0), (24, 0.0), (26, 1.0), (32, 1.0))
_ENTRA = pista((14, 0.18), (15, 0.22), (16, 0.0), (24, 0.0), (25, 0.12), (26, 0.3))
_PALANCA = pista((16, 0.0), (18, 0.1), (19, -0.05), (20, 0.08), (21, 0.07), (22, 0.07), (24, 0.08), (32, 0.08))


def destornillador(f):
    """(centro del mango, dirección hacia la punta) en la escena."""
    libre = a_la_escena((0.27, -0.36, 0.74), f)
    lx, ly, lz = a_la_escena((0.2, -0.62, 1.12), f)
    d1 = lx - libre[0], ly - libre[1], lz - libre[2]
    p = _PALANCA(f)
    d2 = (-0.42 - p, 0.8 - p, -0.24)
    n1, n2 = hypot(*d1), hypot(*d2)
    d2 = tuple(v / n2 for v in d2)
    metido = tuple(q - v * (LARGO + _ENTRA(f)) for q, v in zip(PUNTA, d2))
    k = _EN_MANO(f)
    d = mezcla(d2, tuple(v / n1 for v in d1), k)
    n = hypot(*d)
    return mezcla(metido, libre, k), tuple(v / n for v in d)


def _mango(f):
    return destornillador(f)[0]


def _pomo(f):
    g, d = destornillador(f)
    return tuple(q - 0.15 * v for q, v in zip(g, d))


CADERA = {s: (s * 0.33, -0.1, 0.46) for s in (-1, 1)}
JUNTAS = {s: (s * 0.05, -0.4, 0.86) for s in (-1, 1)}
SEPARA = {s: (s * 0.32, -0.32, 0.92) for s in (-1, 1)}
# Manos: puntos del cuerpo («c») o de la escena («e»).
MANOS = {
    1: ((1, "e", _mango), (32, "e", _mango), (33, "c", CADERA[1]), (55, "c", CADERA[1]), (57, "c", SEPARA[1]),
        (58, "c", JUNTAS[1]), (59, "c", SEPARA[1]), (60, "c", JUNTAS[1]), (61, "c", SEPARA[1]), (62, "c", JUNTAS[1]),
        (64, "c", JUNTAS[1])),
    -1: ((1, "c", CADERA[-1]), (4, "c", CADERA[-1]), (7, "c", (-0.5, -0.24, 1.1)), (10, "c", CADERA[-1]),
         (12, "c", CADERA[-1]), (15, "e", _pomo), (24, "e", _pomo), (26, "c", (-0.42, -0.1, 1.28)),
         (29, "c", (-0.44, -0.22, 1.18)), (31, "c", (-0.34, -0.16, 1.3)), (32, "c", (-0.34, -0.16, 1.3)),
         (33, "c", CADERA[-1]), (34, "c", CADERA[-1]), (36, "c", (-0.36, -0.2, 1.3)), (38, "c", (-0.56, -0.18, 1.16)),
         (40, "c", (-0.36, -0.2, 1.3)), (42, "c", (-0.52, -0.18, 1.18)), (43, "c", (-0.52, -0.18, 1.18)),
         (46, "c", CADERA[-1]), (55, "c", CADERA[-1]), (57, "c", SEPARA[-1]), (58, "c", JUNTAS[-1]),
         (59, "c", SEPARA[-1]), (60, "c", JUNTAS[-1]), (61, "c", SEPARA[-1]), (62, "c", JUNTAS[-1]),
         (64, "c", JUNTAS[-1])),
}


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    filas = MANOS[lado]
    a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)

    def sitio(punto):
        return al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
    p = mezcla(sitio(a), sitio(b), suave((f - a[0]) / max(1, b[0] - a[0])))
    d = tuple(q - h for q, h in zip(p, (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, max(0.8, hypot(*d) / BRAZO))


def contactos():
    """Poses en que un brazo se estira demasiado para llegar a lo que lleva. Debe salir vacío."""
    return [(f, s, round(brazo(s, f)[1][2], 2)) for s in (-1, 1) for f in range(1, FIN + 1) if brazo(s, f)[1][2] > 1.5]


# Tapa, monitor y engranajes.
TAPA = seguida((1, 0.0), (2, 4.0), (3, 0.0), (4, 40.0), (5, 105.0), (6, ABIERTA), (7, 146.0), (8, 152.0),
               (9, ABIERTA), (32, ABIERTA), (33, 0.0), (64, 0.0))
RUEDA = pista((1, 0.0), (4, 0.0), (10, 130.0), (16, 130.0), (18, 152.0), (19, 122.0), (20, 150.0), (21, 146.0),
              (24, 160.0), (30, 40.0), (32, 40.0), (33, 0.0))
# Antiguo: (x, z) del centro de su base, vuelco (+ a la derecha) y talla.
ANTIGUO = seguida((1, (CX, T)), (33, (CX, T)), (34, (CX + 0.01, T + 0.03)), (36, (CX + 0.02, T + 0.13)),
                  (37, (CX + 0.02, T + 0.13)), (38, (CX - 0.08, T + 0.02)), (39, (CX - 0.34, T)), (40, (CX - 0.7, T)),
                  (41, (-0.86, T)), (42, (-0.9, T + 0.015)), (44, (-0.9, T + 0.015)), (46, (-1.06, T + 0.1)),
                  (47, (-1.32, T + 0.14)), (48, (-1.6, T - 0.06)), (49, (CARTON_X + 0.04, 0.9)), (50, (CARTON_X, 0.42)),
                  (51, (CARTON_X, 0.56)), (52, (CARTON_X, 0.44)), (53, (CARTON_X, 0.44)), (64, (CARTON_X, 0.44)))
VUELCO = pista((1, 0.0), (33, 0.0), (36, 7.5), (37, 7.5), (39, 0.0), (40, 0.0), (42, -5.0), (44, -5.0), (47, -19.0),
               (50, -4.0), (51, -8.0), (53, -6.0), (64, -6.0))
TALLA = pista((1, 1.0), (45, 1.0), (50, 0.78), (64, 0.78))
# Moderno: salto del carro a la mesa y achatado (alto) al agacharse y al caer.
SALTO = (55, 59)
ACHATA = pista((33, 1.0), (54, 1.0), (55, 0.8), (57, 1.12), (58, 1.06), (59, 0.8), (61, 1.07), (63, 1.0), (64, 1.0))
RESPINGO = pista((33, 0.0), (37, 0.0), (39, 0.16), (41, 0.0), (49, 0.0), (51, 0.24), (53, 0.0), (64, 0.0))
MESA_S = pista((1, 0.0), (6, 0.0), (7, -0.03), (9, 0.0), (59, 0.0), (60, -0.05), (62, 0.0), (64, 0.0))
HUNDE = pista((33, 1.0), (49, 1.0), (50, 0.82), (52, 1.05), (53, 1.0), (64, 1.0))
CARRO_X = pista((33, 0.0), (54, 0.0), (55, -0.04), (58, 0.2), (61, 0.14), (64, 0.14))


def moderno(f):
    a, b = SALTO
    if f <= a:
        return suma(ESPERA, (0, 0, RESPINGO(f)))
    if f >= b:
        return MODERNO
    t = (f - a) / (b - a)
    x, y, z = mezcla(ESPERA, MODERNO, t)
    return x, y, z + 4 * 0.62 * t * (1 - t)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    delante = CY + FRENTE
    escena = dict(
        placa=(CX + VANO_X - 0.3, delante + 0.05, T + PLACA[2]),
        monitor=(CX - 0.35, delante - 0.02, T + 1.62),
        tapa=(CX + VANO_X, delante - 0.12, T - 0.33),
        persona=(*P2, S + 1.12 * ESCALA),
        moderno=(CX, MODERNO[1] - 0.08, T + 0.9),
        grabada=PUNTA,
        jubila=(CARTON_X, -0.5, 1.45),
        foco=(CX + 0.15, delante, T + 0.55),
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


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pared(escena):
    """Trozo de pared azul gris con friso, rodapié, un cartel con trazos y la repisa de la planta seca."""
    y = 1.12
    box(escena, (0, y + 0.08, 1.8), (4.7, 0.16, 2.9), PARED, 0.03)
    box(escena, (0, y - 0.01, 0.86), (4.7, 0.04, 1.0), PARED_3, 0.012)
    box(escena, (0, y - 0.035, 1.38), (4.72, 0.07, 0.07), PARED_2, 0.018)
    box(escena, (0, y - 0.03, S + 0.08), (4.72, 0.08, 0.16), PARED_2, 0.018)
    box(escena, (0, y + 0.06, 3.26), (4.78, 0.24, 0.08), PARED_2, 0.022)
    for i in range(6):  # listones del friso
        box(escena, (-2.05 + i * 0.82, y - 0.035, 0.9), (0.04, 0.03, 0.86), PARED_2, 0.01)
    c = group("Cartel", escena, (1.75, y - 0.02, 2.42))
    box(c, Z, (0.92, 0.04, 1.06), NOGAL_3, 0.014)
    box(c, (0, -0.02, 0), (0.83, 0.02, 0.97), CAMISA, 0.006)
    for x, z, color in ((-0.2, 0.25, CELESTE), (0.2, 0.25, OCRE), (0, -0.05, MENTA_2)):
        box(c, (x, -0.036, z), (0.24, 0.014, 0.18), color, 0.006)
        box(c, (x / 2, -0.034, (z - 0.05) / 2 + 0.02), (0.02, 0.01, 0.16), PARED_3, 0.003,
            (0, deg(40 if x > 0 else -40 if x else 0), 0))
    for z, w in ((-0.25, 0.56), (-0.35, 0.42)):
        box(c, (0, -0.034, z), (w, 0.01, 0.035), PARED_2, 0.004)
    # Repisa
    r = group("Repisa", escena, (-1.72, y - 0.2, 2.42))
    box(r, Z, (1.05, 0.4, 0.06), NOGAL_2, 0.018)
    for s in (-1, 1):
        box(r, (s * 0.38, 0.1, -0.12), (0.05, 0.2, 0.2), brass(), 0.012)
    for x, alto, color in ((0.3, 0.36, OCRE_2), (0.4, 0.42, PARED_3), (0.2, 0.31, CAMISA)):
        box(r, (x, 0.02, 0.03 + alto / 2), (0.085, 0.27, alto), color, 0.012)
    m = group("Maceta", r, (-0.2, 0, 0.03))
    cyl(m, (0, 0, 0.12), 0.11, 0.24, BARRO, 0.02, top=0.16)
    ring(m, (0, 0, 0.23), 0.158, 0.02, BARRO)
    mata = group("Mata seca", m, (0, 0, 0.23))
    for giro, caida in ((10, 0.32), (120, 0.28), (215, 0.35), (290, 0.22)):
        g = group("Rama", mata, Z, (0, 0, deg(giro)))
        line(g, [(0, 0, 0), (0.05, 0, 0.24), (0.17, 0, 0.27), (0.25, 0, 0.27 - caida * 0.5)], 0.012, SECO_2, soft=True)
        ball(group("Hoja", g, (0.26, 0, 0.23 - caida * 0.6), (0, deg(24), 0)), Z, (0.035, 0.06, 0.11), SECO, n=14)
        ball(group("Hoja", g, (0.13, 0, 0.21), (0, deg(50), 0)), Z, (0.03, 0.05, 0.09), SECO_2, n=14)
    return mata


def hacer_mesa(escena):
    """Mesa de nogal con faldón, cajón a la izquierda y cuatro patas torneadas."""
    g = group("Mesa", escena)
    x, y, fondo = MESA_X, 0.1, 1.38
    box(g, (x, y, T - 0.045), (MESA_L, fondo, 0.09), NOGAL_2, 0.028)
    box(g, (x, y - fondo / 2 - 0.002, T - 0.045), (MESA_L - 0.06, 0.02, 0.03), brass(), 0.006)
    box(g, (x, y, T - 0.19), (MESA_L - 0.16, fondo - 0.16, 0.22), NOGAL, 0.02)
    box(g, (x - 0.78, y - fondo / 2 + 0.075, T - 0.19), (0.46, 0.03, 0.15), NOGAL_2, 0.012)
    ball(g, (x - 0.78, y - fondo / 2 + 0.045, T - 0.19), 0.03, brass(), n=16)
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = x + sx * (MESA_L / 2 - 0.16), y + sy * (fondo / 2 - 0.16)
            cyl(g, (px, py, (T + S) / 2 - 0.08), 0.055, T - S - 0.16, NOGAL_3, 0.012, n=24, top=0.085)
            ball(g, (px, py, S + 0.05), (0.075, 0.075, 0.05), brass(), n=16)
    graba(g, "location", lambda f: (0, 0, 0.5 * MESA_S(f)))
    return g


def engranaje(par, sitio, r, color):
    g = group("Engranaje", par, sitio)
    cyl(g, Z, r, 0.06, brass(color), 0.01, FRONT, n=32)
    for i in range(8):
        a = i * 45
        x, z = gira((r + 0.015, 0), a)
        box(g, (x, 0, z), (0.07, 0.055, 0.055), brass(color), 0.01, (0, -deg(a), 0))
    cyl(g, (0, -0.035, 0), r * 0.45, 0.03, NOGAL_3, 0.006, FRONT, n=24)
    box(g, (0, -0.052, 0), (r * 1.3, 0.014, 0.035), MARFIL, 0.005)
    return g


def hacer_antiguo(escena):
    """Caja hueca con tapa abatible y monitor de tubo. Devuelve el conjunto, el monitor y la tapa."""
    g = group("Antiguo", escena, (CX, CY, T))
    a, h, f = CASO / 2, CASO_H, CASO_F
    # Caja: columna de las disqueteras a la izquierda, laterales, techo, suelo y fondo del hueco.
    izq = VANO_X - VANO_L / 2
    box(g, ((-a + izq) / 2, 0, h / 2), (izq + a, f, h), BEIS, 0.03)
    box(g, ((a + VANO_X + VANO_L / 2) / 2, 0, h / 2), (a - VANO_X - VANO_L / 2, f, h), BEIS, 0.018)
    box(g, (0, 0, h - 0.04), (CASO, f, 0.08), BEIS, 0.022)
    box(g, (0, 0, 0.04), (CASO, f, 0.08), BEIS_2, 0.022)
    box(g, (VANO_X, FRENTE + 0.35, h / 2), (VANO_L + 0.02, 0.04, VANO_H + 0.02), HUECO, 0.006)
    col = (-a + izq) / 2
    for z in (0.76, 0.6):  # disqueteras
        box(g, (col, FRENTE - 0.008, z), (0.38, 0.03, 0.12), BEIS_2, 0.01)
        box(g, (col, FRENTE - 0.026, z + 0.015), (0.32, 0.012, 0.024), ink, 0.004)
        box(g, (col + 0.1, FRENTE - 0.036, z - 0.028), (0.07, 0.03, 0.03), BEIS_3, 0.008)
    for i in range(5):  # rejilla
        box(g, (col, FRENTE - 0.004, 0.17 + i * 0.045), (0.34, 0.014, 0.018), BEIS_3, 0.005)
    box(g, (col - 0.09, FRENTE - 0.015, 0.46), (0.11, 0.04, 0.08), BEIS_3, 0.014)
    ball(g, (col + 0.08, FRENTE - 0.005, 0.46), 0.024, lit(AMBAR, 1.2), n=14)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * 0.8, sy * 0.42, 0.0), 0.05, 0.03, ink, 0.006, n=16)
    # Dentro: engranajes y la placa, con sus cuatro tornillos.
    for i, (x, z, r, color) in enumerate(((-0.4, 0.68, 0.15, gold), (0.0, 0.7, 0.185, rims), (0.39, 0.67, 0.15, gold))):
        e = engranaje(g, (VANO_X + x, FRENTE + 0.2, z), r, color)
        graba(e, "rotation_euler", lambda f, i=i: (0, deg(RUEDA(f) * (-1) ** i), 0))
    p = group("Placa", g, PLACA)
    box(p, Z, (1.24, 0.06, 0.4), brass(), 0.024)
    box(p, (0, -0.026, 0), (1.17, 0.04, 0.33), MARFIL, 0.018)
    for i in range(5):
        ball(p, (-0.33 + i * 0.165, -0.06, 0), 0.071, lit(AMBAR, 0.6), n=24)
    for sx in (-1, 1):
        for sz in (-1, 1):
            t = group("Tornillo", p, (sx * 0.5, -0.05, sz * 0.105), (0, deg(35 * sx * sz), 0))
            cyl(t, Z, 0.056, 0.05, brass(rims), 0.012, FRONT, n=24)
            box(t, (0, -0.028, 0), (0.085, 0.012, 0.018), ink, 0.003)
    # Tapa: gira sobre su canto de abajo; por fuera lleva las rejillas y por dentro, nervios.
    tapa = group("Tapa", g, (VANO_X, FRENTE - 0.03, VANO_Z - VANO_H / 2))
    box(tapa, (0, 0, VANO_H / 2), (VANO_L, 0.05, VANO_H), BEIS_2, 0.02)
    box(tapa, (0, -0.02, VANO_H / 2), (VANO_L - 0.1, 0.03, VANO_H - 0.1), BEIS, 0.014)
    for i in range(6):
        box(tapa, (-0.12, -0.036, 0.2 + i * 0.075), (0.86, 0.014, 0.03), BEIS_3, 0.006)
    box(tapa, (0.5, -0.036, 0.62), (0.18, 0.014, 0.12), PARED_3, 0.006)
    for i, color in enumerate((CELESTE, OCRE, MARFIL)):
        box(tapa, (0.5, -0.044, 0.655 - i * 0.035), (0.13, 0.008, 0.018), color, 0.003)
    box(tapa, (0.5, -0.045, 0.3), (0.05, 0.03, 0.16), brass(), 0.01)
    box(tapa, (0, 0.028, VANO_H / 2), (VANO_L - 0.12, 0.012, VANO_H - 0.12), MARFIL, 0.005)
    for x in (-0.4, 0, 0.4):
        box(tapa, (x, 0.036, VANO_H / 2), (0.05, 0.02, VANO_H - 0.2), BEIS_3, 0.006)
    for x in (-0.48, 0.48):
        cyl(tapa, (x, 0, 0), 0.035, 0.2, brass(), 0.008, (0, pi / 2, 0), n=20)
    graba(tapa, "rotation_euler", lambda f: (deg(TAPA(f)), 0, 0))
    # Monitor de tubo.
    m = group("Monitor", g, (0, 0, h))
    cyl(m, (0, 0, 0.03), 0.42, 0.07, BEIS_3, 0.02, n=48)
    box(m, (0, -0.2, 0.56), (1.5, 0.6, 1.0), BEIS, 0.06)
    box(m, (0, 0.2, 0.54), (1.22, 0.36, 0.82), BEIS_2, 0.08)  # el tubo, que se estrecha hacia atrás
    box(m, (0, 0.44, 0.5), (0.8, 0.26, 0.56), BEIS_3, 0.07)
    for i in range(5):
        box(m, (-0.36 + i * 0.18, -0.12, 1.062), (0.1, 0.36, 0.012), BEIS_3, 0.005)
    y = -0.5
    box(m, (0, y - 0.005, 0.6), (1.32, 0.04, 0.8), BEIS_2, 0.03)
    box(m, (0, y - 0.022, 0.6), (1.18, 0.03, 0.68), BEIS_3, 0.03)
    ball(m, (0, y - 0.02, 0.6), (0.58, 0.075, 0.33), TUBO, n=40)
    for z, w in ((0.74, 0.5), (0.64, 0.66), (0.54, 0.38)):
        box(m, (-0.36 + w / 2, y - 0.092, z), (w, 0.02, 0.035), lit(FOSFORO, 0.7), 0.006)
    box(m, (0.12, y - 0.092, 0.54), (0.06, 0.02, 0.06), lit(FOSFORO, 1.0), 0.006)
    for i in range(3):
        cyl(m, (0.34 + i * 0.12, y - 0.02, 0.13), 0.035, 0.05, BEIS_3, 0.01, FRONT, n=20)
    ball(m, (-0.56, y - 0.01, 0.13), 0.025, lit(mint, 1.2), n=14)
    graba(g, "location", lambda f: (ANTIGUO(f)[0], CY, ANTIGUO(f)[1] + (MESA_S(f) * 0.5 if f <= 32 else 0)))
    graba(g, "rotation_euler", lambda f: (0, deg(VUELCO(f)), 0))
    graba(g, "scale", lambda f: (TALLA(f),) * 3)
    return m


def hacer_moderno(escena):
    """Equipo moderno: pantalla fina blanca con canto menta, peana y dos pantallas que se alternan."""
    ve = group("Moderno a la vista", escena)
    g = group("Moderno", ve, ESPERA)
    box(g, (0, 0.02, 0.025), (0.7, 0.44, 0.05), PORCELANA, 0.02)
    box(g, (0, 0.02, 0.055), (0.56, 0.32, 0.02), MENTA, 0.008)
    box(g, (0, 0.1, 0.26), (0.17, 0.07, 0.44), MENTA_2, 0.022)
    box(g, (0, 0.02, 0.87), (1.36, 0.09, 0.92), PORCELANA, 0.04)
    box(g, (0, 0.055, 0.87), (1.4, 0.05, 0.96), MENTA, 0.024)
    box(g, (0, -0.03, 0.9), (1.24, 0.02, 0.76), CARA, 0.01)
    ball(g, (0, -0.03, 0.455), 0.022, lit(mint, 1.4), n=14)
    apagada = group("Pantalla apagada", g, (0, -0.045, 0.9))
    box(apagada, Z, (1.16, 0.012, 0.68), "#24405f", 0.006)
    box(apagada, (0.3, -0.007, 0.12), (0.05, 0.006, 0.5), "#3b5a7c", 0.002, (0, deg(28), 0))
    visible(apagada, (1, 60))
    viva = group("Pantalla encendida", g, (0, -0.045, 0.9))
    box(viva, Z, (1.16, 0.012, 0.68), lit(MENTA, 0.9), 0.006)
    box(viva, (0, -0.01, 0.27), (1.16, 0.012, 0.13), PORCELANA, 0.004)
    for i, color in enumerate((MENTA_2, AMBAR, CELESTE)):
        ball(viva, (-0.5 + i * 0.09, -0.018, 0.27), (0.028, 0.01, 0.028), color, n=14)
    box(viva, (-0.32, -0.01, -0.07), (0.38, 0.012, 0.42), PORCELANA, 0.012)
    line(viva, [(-0.44, -0.03, -0.07), (-0.35, -0.03, -0.16), (-0.19, -0.03, 0.05)], 0.034, MENTA_2)
    for z, w in ((0.09, 0.56), (-0.02, 0.44), (-0.13, 0.56), (-0.24, 0.3)):
        box(viva, (w / 2 - 0.05, -0.01, z), (w, 0.012, 0.055), PORCELANA, 0.006)
    visible(viva, (61, 64))
    graba(g, "location", moderno)
    graba(g, "scale", lambda f: (1 + (1 - ACHATA(f)) * 0.4, 1, ACHATA(f)))
    visible(ve, (33, 64))
    # Carro en el que espera.
    c = group("Carro", escena)
    k = group("Bandejas", c)
    x, y = CARRO
    for z, color in ((CARRO_H - 0.03, PORCELANA), (0.2, NIEBLA)):
        box(k, (x, y, S + z), (0.94, 0.62, 0.06), color, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(k, (x + sx * 0.41, y + sy * 0.25, S + 0.34), 0.026, 0.54, brass(rims), 0.006, n=16)
            cyl(k, (x + sx * 0.41, y + sy * 0.25, S + 0.055), 0.055, 0.05, ink, 0.012, FRONT, n=20)
    box(k, (x - 0.1, y, S + 0.3), (0.5, 0.4, 0.14), MENTA_2, 0.02)
    graba(k, "location", lambda f: (CARRO_X(f), 0, 0))
    visible(c, (33, 64))


def hacer_carton(escena):
    """Caja de cartón abierta, con solapas y precinto, que se hunde con el golpe."""
    ve = group("Cartón a la vista", escena)
    g = group("Cartón", ve, (CARTON_X, 0, S))
    a, f, h, e = CARTON_L, CARTON_F, CARTON_H, 0.045
    box(g, (0, 0, 0.03), (a, f, 0.05), CARTON_3, 0.01)
    for s in (-1, 1):
        box(g, (0, s * (f - e) / 2, h / 2), (a, e, h), CARTON, 0.012)
        box(g, (s * (a - e) / 2, 0, h / 2), (e, f, h), CARTON, 0.012)
    y = -f / 2
    box(g, (0, y - 0.004, h * 0.5), (0.16, 0.012, h - 0.02), CARTON_2, 0.004)
    box(g, (-0.5, y - 0.006, 0.24), (0.3, 0.014, 0.2), MARFIL, 0.006)
    for i in range(3):
        box(g, (-0.5, y - 0.015, 0.3 - i * 0.055), (0.22, 0.008, 0.018), CARTON_3, 0.003)
    for x in (0.42, 0.58):  # flechas hacia arriba
        box(g, (x, y - 0.006, 0.24), (0.03, 0.014, 0.16), CARTON_3, 0.004)
        cyl(g, (x, y - 0.006, 0.35), 0.06, 0.014, CARTON_3, 0.003, FRONT, n=3)
    abre = pista((33, 0.0), (49, 0.0), (50, 26.0), (52, -12.0), (53, 0.0), (64, 0.0))
    for nombre, sitio, dims, centro, eje, reposo in (
        ("Solapa delantera", (0, y, h), (a - 0.03, 0.03, 0.32), (0, 0, 0.16), 0, 142),
        ("Solapa izquierda", (-a / 2, 0, h), (0.03, f - 0.05, 0.22), (0, 0, 0.11), 1, -150),
    ):
        s = group(nombre, g, sitio)
        box(s, centro, dims, CARTON_2, 0.01)
        lado = 1 if reposo > 0 else -0.1
        graba(s, "rotation_euler", lambda f, eje=eje, r=reposo, k=lado: tuple(
            deg(r - k * abre(f)) if i == eje else 0 for i in range(3)))
    graba(g, "scale", lambda f: (1 + (1 - HUNDE(f)) * 0.04, 1, HUNDE(f)))
    visible(ve, (33, 64))


def hacer_disquetes(escena):
    """Taburete con un montón de disquetes, que saltan en cadena. Solo está antes de la jubilación."""
    ve = group("Disquetes a la vista", escena)
    t = group("Taburete", ve, (-1.72, -0.28, S))
    box(t, (0, 0, 0.5), (0.86, 0.74, 0.07), NOGAL_2, 0.024)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(t, (sx * 0.34, sy * 0.28, 0.24), 0.04, 0.48, NOGAL_3, 0.01, n=18, top=0.05)
    colores = (CARA, OCRE_2, PARED_3, CARA, MENTA_2, CARA, PARED_3)
    for i, color in enumerate(colores):
        d = group("Disquete", t, Z, (0, 0, deg((-14, 9, -5, 16, -9, 6, -18)[i])))
        box(d, Z, (0.54, 0.54, 0.055), color, 0.012)
        box(d, (0.02, -0.17, 0.004), (0.26, 0.2, 0.056), rims, 0.008)
        box(d, (0, 0.13, 0.004), (0.4, 0.2, 0.056), MARFIL, 0.006)
        z = 0.565 + i * 0.066
        salta = pista((5 + i // 3, 0.0), (8, 0.05 + 0.075 * i), (10, 0.0), (28, 0.0), (30, 0.03 + 0.05 * i), (31, 0.0))
        graba(d, "location", lambda f, i=i, z=z, s=salta: (0.02 * (-1) ** i, 0, z + (s(f) if f <= 32 else 0)))
    visible(ve, (1, 32))


def hacer_herramientas(escena):
    """Caja de herramientas abierta delante de la mesa, con una llave y un alicate asomando."""
    g = group("Herramientas", escena, (-0.42, -1.7, S), (0, 0, deg(14)))
    box(g, (0, 0, 0.13), (0.62, 0.32, 0.26), PARED_3, 0.03)
    box(g, (0, -0.165, 0.16), (0.56, 0.015, 0.035), brass(), 0.006)
    box(g, (0, 0, 0.262), (0.54, 0.25, 0.01), ink, 0.004)
    for s in (-1, 1):
        box(g, (s * 0.29, 0, 0.34), (0.03, 0.06, 0.2), brass(rims), 0.008)
    cyl(g, (0, 0, 0.44), 0.028, 0.6, NOGAL_2, 0.008, (0, pi / 2, 0), n=18)
    for x, color, giro in ((-0.14, OCRE, 14), (0.12, MENTA_2, -18)):
        cyl(g, (x, 0.05, 0.36), 0.032, 0.24, color, 0.012, (0, deg(giro), 0), n=18)
    return g


def hacer_tecnica(escena):
    """La técnica del ayuntamiento: chaleco ocre, camisa clara y moño castaño."""
    raiz = group("Técnica", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * PIERNAS(f)), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, CAMISA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CAMISA, 0.02, top=0.074)
        cyl(b, (0, 0, -0.35), 0.067, 0.035, brass(), 0.008)
        ball(b, (0, 0, -BRAZO), 0.072, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.225, 0.46, OCRE, 0.08, top=0.185)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, NOGAL_3, 0.012)
    box(c, (0, -0.205, 0.7), (0.08, 0.03, 0.36), CAMISA, 0.008, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.12, -0.198, 0.58), (0.1, 0.03, 0.09), OCRE_2, 0.012, (0, 0, deg(26 * s)))
    ring(c, (0, 0, 0.905), 0.1, 0.026, CAMISA)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    ball(n, (0, 0.12, 0.41), (0.105, 0.1, 0.09), PELO, n=20)
    ring(n, (0, 0.11, 0.36), 0.06, 0.016, OCRE)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (*CUERPO(f), S + SUBE(f)))
    graba(c, "rotation_euler", lambda f: (deg(INCLINA(f)), 0, deg(RUMBO(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))
    # Destornillador, con la punta hacia -z.
    ve = group("Destornillador a la vista", escena)
    d = group("Destornillador", ve)
    cyl(d, Z, 0.062, 0.3, AMBAR, 0.024, n=24)
    for z in (-0.06, 0.06):
        cyl(d, (0, 0, z), 0.067, 0.03, NOGAL_3, 0.008, n=24)
    cyl(d, (0, 0, -0.18), 0.045, 0.07, brass(), 0.01, n=20)
    cyl(d, (0, 0, -0.41), 0.028, 0.42, brass(rims), 0.004, n=16)
    box(d, (0, 0, -LARGO + 0.03), (0.085, 0.024, 0.08), brass(rims), 0.005)
    graba(d, "location", _mango)
    graba(d, "rotation_euler", lambda f: apunta(destornillador(f)[1]))
    visible(ve, (1, 32))


# Montaje ---------------------------------------------------------------------------------------------


def chispas(escena):
    """Rayitas ámbar en la placa cuando el destornillador resbala."""
    g = group("Resbalón", escena, suma(PUNTA, (0, -0.08, 0)))
    for a in (-60, -20, 20, 60, 100):
        x, z = gira((0.24, 0), a)
        box(g, (x, 0, z), (0.2, 0.03, 0.045), lit(AMBAR, 0.9), 0.012, (0, -deg(a), 0))
    visible(g, (25, 26))


def build(parent, cfg):
    # La cámara abarca 6,2: una peana de 3,1 de radio tocaría los dos bordes del cuadro.
    base(parent, 2.9, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.66, 0.012, PARED_2, 0.004, n=112)
    cyl(escena, (0.1, -0.35, S + 0.002), 1.9, 0.01, NIEBLA, 0.004, n=96)
    ring(escena, (0.1, -0.35, S + 0.008), 1.78, 0.02, CELESTE)
    mata = hacer_pared(escena)
    hacer_mesa(escena)
    monitor = hacer_antiguo(escena)
    hacer_moderno(escena)
    hacer_carton(escena)
    hacer_disquetes(escena)
    caja = hacer_herramientas(escena)
    hacer_tecnica(escena)
    chispas(escena)
    # Reacciones: el monitor se tambalea; la planta seca y las herramientas tiemblan con los golpes.
    for tramo, grados in (((6, 10), 3), ((17, 21), 3), ((24, 31), 11), ((49, 53), 4)):
        sacude(monitor, *tramo, grados)
    limites(monitor, "rotation_euler", Z)
    for tramo in ((6, 10), (25, 31), (49, 53), (59, 63)):
        sacude(mata, *tramo, (6, 12, 0))
        sacude(caja, *tramo, (0, 5, 0))
    limites(mata, "rotation_euler", Z)
    limites(caja, "rotation_euler", (0, 0, deg(14)))
    return dict(ACCIONES)
