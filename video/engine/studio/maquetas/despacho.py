"""El despacho: Informática propone el cambio y la Unidad de Seguridad lo aprueba.

Dos mesas grandes en ángulo, ocre a la izquierda y azul marino a la derecha, cada una con su persona: la técnica del
chaleco ocre y la Unidad, de chaqueta marino y pañuelo menta. En el centro, un atril ancho con el libro abierto de la
Declaración (tapas ciruela). Una guía de latón une las dos mesas por detrás del atril. Al fondo, una pared crema con
ventana, corcho y estante, y una lámpara sobre cada mesa. No hay letras ni cifras.

- `apunta`: se pasa una hoja del libro y de la página izquierda salta una pieza marfil de canto celeste; de la derecha,
  una ámbar redonda. Un trazo de latón crece de una a otra, el libro da un bote y la técnica asiente.
- `propone`: la técnica alza una hoja grande con su pieza ámbar, la pone en la guía y la desliza hasta la otra mesa. La
  persona de la Unidad se inclina a mirarla.
- `aprueba`: la persona de la Unidad levanta un sello enorme y lo deja caer. La mesa da un bote, en la hoja queda un
  disco menta y la técnica levanta los brazos.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  apunta   1 se pasa la hoja (2-8) y salta la pieza marfil (cae en 12)                          reposo 13-14
          14 salta la pieza ámbar (cae en 21); la Unidad se vuelve a mirarla                    reposo 22-23
          23 el trazo de latón crece (24-31); el libro bota y la técnica asiente                reposo 35-36
  propone 37 la técnica coge la hoja y la alza                                                  reposo 47-48
          48 la pone en la guía (52) y la desliza hasta el tope (57)                            reposo 59-60
          60 la hoja cae en el vade de la otra mesa (64) y la Unidad se inclina                 reposo 67-68
  aprueba 69 la Unidad agarra el sello y lo levanta sobre la hoja                               reposo 79-80
          80 toma impulso y lo deja caer (golpe en 85); la mesa bota                            reposo 90-91
          91 el sello se aparta y deja el disco menta; la técnica levanta los brazos            reposo 98-100
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.6, 1.35, -6, 22)
ACCIONES = dict(apunta=[1, 36], propone=[37, 68], aprueba=[69, 100])
# La hoja del libro de canto, las piezas en lo alto, el bote, la hoja alzada y en el aire, el sello arriba y los brazos.
EXTREMOS = [5, 9, 18, 33, 45, 50, 62, 77, 82, 86, 93, 95]
# El trazo, entero; la hoja, en la mesa de la Unidad; el disco, a la vista cuando se aparta el sello.
LATE_ANCHORS = {"apunta": 31, "hoja": 64, "aprueba": 95}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "libro": (-0.42, -1.3574, 0.7969),  # la página izquierda, abajo (siempre)
    "mesa1": (-1.9423, -0.462, 0.82),  # el frente de la mesa de Informática (siempre)
    "mesa2": (1.9423, -0.462, 0.82),  # el frente de la mesa de la Unidad (siempre)
    "hoja": (1.4663, 0.4575, 1.4005),  # la esquina de arriba de la hoja, en la mesa de la Unidad (64-100)
    "apunta": (0.0, -0.9295, 1.6667),  # lo alto del trazo que une las dos piezas (31-100)
    "propone": (1.06, 0.22, 1.3),  # el tope de la guía, donde llega la hoja (siempre; con ella, 57-60)
    "aprueba": (1.5901, -0.0341, 1.2525),  # el disco menta de la hoja (95-100)
    "foco": (0.0, 0.3, 1.75),  # el centro del encuadre, entre las dos personas
}

S = 0.38  # suelo: la alfombra, sobre la tapa de la peana
FIN = ACCIONES["aprueba"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

CREMA, MARFIL, RENGLON = "#efe3cb", "#f8f1e0", "#b9ab90"
OCRE, OCRE_2, OCRE_3 = "#c78a45", "#e0b06a", "#99642c"
MARINO, MARINO_2, MARINO_3 = "#294879", "#5877a8", "#1b3157"
CIRUELA, CIRUELA_2 = "#6d3b5e", "#532a47"
AMBAR, AMBAR_2 = "#f0a73c", "#ffc566"
MADERA, MADERA_2, MADERA_3 = "#c99f68", "#a87a47", "#7d5732"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"
PIEL_T, PIEL_U = "#e0a67c", "#be7556"

# Mesas: -1, Informática; 1, la Unidad. Cada una mira al centro y a la cámara.
MESA_X, MESA_Y, MESA_G, TABLERO = 1.85, 0.05, 25, S + 0.68
MESA_L, MESA_F = 1.6, 0.85
VADE_X, VADE_Y, VADE_G = 0.28, -0.03, 22
HOJA_L, HOJA_A = 0.64, 0.74
# Atril y libro: centro del libro e inclinación hacia la cámara.
LIBRO, LIBRO_G = (0.0, -1.02, 1.02), 42
# Guía: extremos, fondo y altura de su carril.
GUIA_X, GUIA_Y, GUIA_Z = 1.04, 0.22, TABLERO + 0.12
SELLO_X, SELLO_Y = 0.36, -0.1  # donde descansa el sello, en la mesa de la Unidad
DISCO = (0.08, -0.14)  # la marca del sello, en la hoja
ESCALA, CADERA = 1.4, 0.46
HOMBRO, BRAZO = (0.24, -0.02, 0.40), 0.43  # medidos desde la cadera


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


def vuelo(*tramos):
    """Función de la pose: `tramos` son (pose, pose, valor, altura). Sale y llega suave, con una parábola en la tercera
    cifra; con altura None, cae acelerando. Un tramo de una sola pose es un corte."""
    def valor(f):
        antes = tramos[0][2]
        for a, b, hasta, altura in tramos:
            if f < a:
                return antes
            if f < b:
                t = (f - a) / (b - a)
                v = mezcla(antes, hasta, t * t if altura is None else suave(t))
                return (*v[:2], v[2] + 4 * (altura or 0) * t * (1 - t), *v[3:])
            antes = hasta
        return antes
    return valor


def golpes(grados, *poses, dura=5):
    """Temblor que suma una sacudida por golpe."""
    ondas = [dict(valores_sacude(f, f + dura, grados)) for f in poses]
    return lambda f: sum(o.get(f, 0.0) for o in ondas)


def apunta_a(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_mesa(lado, p):
    """Un punto de una mesa (la z, desde el tablero), en el mundo."""
    x, y = gira(p[:2], -lado * MESA_G)
    return lado * MESA_X + x, MESA_Y + y, TABLERO + p[2]


def volcado(p, donde, vuelco, rumbo):
    """Un punto de una pieza volcada en x y girada en z, en el mundo."""
    y, z = gira(p[1:], vuelco)
    return suma((*gira((p[0], y), rumbo), z), donde)


def en_libro(p):
    return volcado(p, LIBRO, LIBRO_G, 0)


def en_vade(lado, p=Z):
    """Un punto de la hoja apoyada en el vade de una mesa."""
    y, z = gira((p[1], p[2] + 0.05), VADE_G)
    return en_mesa(lado, (-lado * VADE_X + p[0], VADE_Y + y, 0.18 + z))


# El bote de la mesa de la Unidad con el sellazo: lo acusa todo lo que está encima.
_BOTE = {85: 0.0, 86: 0.07, 87: 0.045, 88: 0.0, 89: 0.018}


def bote(f):
    return _BOTE.get(f, 0.0)


# La hoja: centro, vuelco, ladeo y rumbo.
_VADE_1 = (*en_vade(-1), VADE_G, 0.0, MESA_G)
_VADE_2 = (*en_vade(1), VADE_G, 0.0, -MESA_G)
_CARRIL = GUIA_Z + 0.05 + HOJA_A / 2
_ALZADA = (-1.8, 0.28, 2.16, 84.0, 0.0, 4.0)
_HOJA = vuelo((1, 1, _VADE_1, 0), (40, 45, suma(_ALZADA, (0, 0, 0.06, 0, 4.0, 0)), 0.0), (45, 47, _ALZADA, 0.0),
              (48, 52, (-GUIA_X + 0.12, GUIA_Y, _CARRIL, 84.0, 0.0, 0.0), 0.1),
              (52, 57, (GUIA_X - 0.12, GUIA_Y, _CARRIL, 84.0, 0.0, 0.0), 0.0),
              (57, 58, (GUIA_X - 0.17, GUIA_Y, _CARRIL, 84.0, 0.0, 0.0), 0.0),
              (58, 59, (GUIA_X - 0.12, GUIA_Y, _CARRIL, 84.0, 0.0, 0.0), 0.0),
              (60, 64, _VADE_2, 0.34), (64, 66, _VADE_2, 0.03))


def hoja(f):
    x, y, z, *g = _HOJA(f)
    return (x, y, z + bote(f), *g)


def en_hoja(p, f):
    x, y, z, vuelco, _, rumbo = hoja(f)
    return volcado(p, (x, y, z), vuelco, rumbo)


# El sello: base, vuelco y rumbo.
_QUIETO = (*en_mesa(1, (SELLO_X, SELLO_Y, 0.0)), 0.0, -MESA_G)
_MARCA = (*en_vade(1, (*DISCO, 0.015)), float(VADE_G), -MESA_G)
_ARRIBA = (_MARCA[0] - 0.02, _MARCA[1] + 0.12, 1.66, 12.0, -MESA_G)
_SELLO = vuelo((1, 1, _QUIETO, 0), (72, 77, suma(_ARRIBA, (0, 0, 0.07, -5.0, 0)), 0.12), (77, 79, _ARRIBA, 0.0),
               (80, 82, suma(_ARRIBA, (0, 0, 0.12, -8.0, 0)), 0.0), (82, 85, _MARCA, None),
               (91, 96, _QUIETO, 0.55), (96, 98, _QUIETO, 0.02))


def sello(f):
    x, y, z, *g = _SELLO(f)
    return (x, y, z + (bote(f) if f < 91 else 0), *g)


def _mango(alto):
    def punto(f):
        x, y, z, vuelco, rumbo = sello(f)
        return volcado((0, -0.02, alto), (x, y, z), vuelco, rumbo)
    return punto


def _esquina(lado):
    """Donde la técnica sujeta la hoja: los dos cantos, por abajo."""
    return lambda f: en_hoja((lado * (HOJA_L / 2 + 0.01), -0.2, -0.01), f)


def _suelta(f):
    """El último punto donde empuja la hoja."""
    return _esquina(-1)(min(f, 53))


class Papel:
    """Una persona tras su mesa: paso lateral, salto, inclinación (+ hacia delante), cabeza y manos en cada pose.

    Las manos van a un punto del torso («c», desde la cadera y sin escalar) o del mundo («e», función de la pose)."""

    def __init__(self, lado, paso, salto, inclina, cabeza, manos):
        self.lado, self.manos = lado, manos
        self.paso, self.salto, self.inclina, self.cabeza = pista(*paso), pista(*salto), pista(*inclina), pista(*cabeza)

    def sitio(self, f):
        x, y, _ = en_mesa(self.lado, (self.lado * 0.17 - self.lado * self.paso(f), 0.74, 0))
        return x, y, S + self.salto(f)

    def al_torso(self, p, f):
        d = tuple(a - b for a, b in zip(p, self.sitio(f)))
        x, y = gira(d[:2], self.lado * MESA_G)
        y, z = gira((y / ESCALA, d[2] / ESCALA - CADERA), -self.inclina(f))
        return x / ESCALA, y, z

    def mano(self, s, f):
        filas = self.manos[s]
        a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)

        def en(fila):
            return self.al_torso(fila[2](f), f) if fila[1] == "e" else fila[2]
        p = en(a) if a[1:] == b[1:] else mezcla(en(a), en(b), suave((f - a[0]) / (b[0] - a[0])))
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (s * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.8 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, s, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(s, f), (s * HOMBRO[0], *HOMBRO[1:])))
        return apunta_a(d), (1, 1, hypot(*d) / BRAZO)


def _apoya(lado, x):
    """La mano, en el borde de su mesa."""
    return lambda f: suma(en_mesa(lado, (x, 0.3, 0.06)), (0, 0, bote(f) if lado > 0 else 0))


REPOSA = {s: (s * 0.33, -0.12, 0.02) for s in (-1, 1)}
EN_ALTO = {s: (s * 0.42, -0.1, 0.84) for s in (-1, 1)}
AL_LADO = {s: (s * 0.36, -0.16, 0.06) for s in (-1, 1)}

TECNICA = Papel(
    -1,
    paso=((1, 0.0), (37, 0.0), (39, 0.2), (47, 0.16), (48, 0.16), (52, 0.5), (55, 0.5), (59, 0.1), (68, 0.1),
          (69, 0.0), (100, 0.0)),
    salto=((1, 0.0), (91, 0.0), (92, -0.04), (94, 0.2), (96, 0.0), (100, 0.0)),
    inclina=((1, 4.0), (29, 4.0), (31, 14.0), (34, 4.0), (37, 4.0), (39, 24.0), (41, 20.0), (45, -2.0), (47, -3.0),
             (48, -3.0), (52, 20.0), (55, 20.0), (59, 2.0), (69, 2.0), (83, 2.0), (86, -9.0), (90, 2.0), (91, 2.0),
             (95, -6.0), (98, -4.0), (100, -4.0)),
    # Cabeza: cabeceo (+ abajo) y giro (+ hacia su izquierda).
    cabeza=((1, (8, 18)), (4, (0, 22)), (12, (14, 26)), (14, (14, 26)), (20, (10, 32)), (23, (10, 32)), (29, (6, 30)),
            (31, (32, 26)), (34, (2, 26)), (36, (2, 26)), (37, (16, 12)), (40, (20, 10)), (46, (-14, 6)),
            (48, (-14, 6)), (52, (10, 24)), (57, (4, 44)), (68, (4, 44)), (69, (2, 40)), (77, (-8, 38)),
            (80, (-8, 38)), (85, (8, 40)), (90, (8, 40)), (91, (8, 40)), (95, (-12, 0)), (100, (-12, 0))),
    manos={
        -1: ((1, "e", _apoya(-1, -0.5)), (29, "e", _apoya(-1, -0.5)), (36, "e", _apoya(-1, -0.5)),
             (37, "e", _apoya(-1, -0.5)), (40, "e", _esquina(-1)), (49, "e", _esquina(-1)), (53, "c", AL_LADO[-1]),
             (59, "e", _apoya(-1, -0.5)), (91, "e", _apoya(-1, -0.5)), (95, "c", EN_ALTO[-1]),
             (100, "c", EN_ALTO[-1])),
        1: ((1, "e", _apoya(-1, 0.02)), (36, "e", _apoya(-1, 0.02)), (37, "e", _apoya(-1, 0.02)),
            (40, "e", _esquina(1)), (49, "e", _esquina(1)), (51, "e", _esquina(-1)), (53, "e", _suelta),
            (56, "c", AL_LADO[1]), (59, "e", _apoya(-1, 0.02)), (91, "e", _apoya(-1, 0.02)), (95, "c", EN_ALTO[1]),
            (100, "c", EN_ALTO[1])),
    },
)

UNIDAD = Papel(
    1,
    paso=((1, 0.0), (60, 0.0), (65, 0.2), (68, 0.2), (69, 0.12), (72, 0.12), (77, 0.24), (91, 0.24), (96, 0.12),
          (100, 0.12)),
    salto=((1, 0.0), (80, 0.0), (82, 0.07), (85, 0.0), (100, 0.0)),
    inclina=((1, 3.0), (14, 3.0), (20, 9.0), (23, 9.0), (36, 9.0), (37, 3.0), (55, 3.0), (57, -5.0), (59, 0.0),
             (60, 0.0), (65, 27.0), (67, 24.0), (68, 24.0), (69, 8.0), (72, 16.0), (77, 5.0), (79, 7.0), (80, 7.0),
             (82, 1.0), (85, 24.0), (89, 20.0), (91, 20.0), (97, 14.0), (100, 14.0)),
    cabeza=((1, (6, -20)), (14, (6, -20)), (20, (14, -32)), (23, (14, -32)), (30, (8, -30)), (36, (8, -30)),
            (37, (4, -40)), (47, (-4, -44)), (48, (-4, -44)), (52, (0, -44)), (57, (8, -26)), (60, (8, -26)),
            (65, (22, -8)), (68, (22, -8)), (69, (18, 6)), (72, (22, 14)), (79, (-8, -10)), (80, (-8, -10)),
            (85, (18, -8)), (91, (18, -8)), (97, (4, -34)), (100, (4, -34))),
    manos={
        -1: ((1, "e", _apoya(1, -0.05)), (69, "e", _apoya(1, -0.05)), (72, "e", _mango(0.36)),
             (100, "e", _mango(0.36))),
        1: ((1, "e", _apoya(1, 0.55)), (100, "e", _apoya(1, 0.55))),
    },
)


def contactos():
    """Avisos de las poses en que un brazo se estira demasiado para llegar a lo que lleva."""
    salida = []
    for quien, papel in (("técnica", TECNICA), ("unidad", UNIDAD)):
        for s in (-1, 1):
            for f in range(1, FIN + 1):
                largo = papel.brazo(s, f)[1][2]
                if largo > 1.45:
                    salida.append(f"{quien} {s} pose {f}: brazo x{largo:.2f}")
    return salida


# El libro: piezas que saltan de la página (u, v, altura) y su talla.
PIEZA_V, PIEZA_G, PIEZA_W = 0.0, 26, 0.17
_SALTA = ((-1, 7, 12), (1, 15, 21))


def pieza(lado, f):
    """(sitio en el libro, vuelco, talla) de la pieza de una página."""
    _, a, b = _SALTA[0 if lado < 0 else 1]
    fin = (lado * 0.37, PIEZA_V, PIEZA_W)
    if f < a:
        return (lado * 0.37, PIEZA_V, -0.02), 0.0, HIDE
    if f >= b:
        return fin, float(PIEZA_G), 1.0
    t = (f - a + 1) / (b - a + 1)
    return (fin[0], fin[1] + 0.3 * sin(pi * t), fin[2] * t + 0.62 * sin(pi * t)), PIEZA_G * t - 40 * sin(pi * t), \
        min(1.0, 0.45 + t)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        libro=en_libro((-0.42, -0.4, 0.06)),
        mesa1=en_mesa(-1, (-0.3, -MESA_F / 2, -0.24)),
        mesa2=en_mesa(1, (0.3, -MESA_F / 2, -0.24)),
        hoja=en_vade(1, (-0.24, 0.28, 0.01)),
        apunta=en_libro((0.0, 0.5, 0.42)),
        propone=(GUIA_X + 0.02, GUIA_Y, GUIA_Z + 0.12),
        aprueba=en_vade(1, (*DISCO, 0.02)),
        foco=(0.0, 0.3, 1.75),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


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


def hacer_pared(parent):
    """Pared crema de fondo con zócalo de dos colores, ventana, corcho, estante de carpetas y un reloj sin cifras."""
    y = 1.98
    box(parent, (0, y, 1.84), (4.1, 0.16, 2.92), CREMA, 0.03)
    for lado, tono, canto in ((-1, "#e6c48e", OCRE), (1, "#a9bbd6", MARINO_2)):
        box(parent, (lado * 1.02, y - 0.09, S + 0.48), (2.0, 0.04, 0.96), tono, 0.012)
        box(parent, (lado * 1.02, y - 0.11, S + 0.98), (2.02, 0.07, 0.07), canto, 0.02)
        for i in range(3):
            box(parent, (lado * (0.4 + 0.62 * i), y - 0.115, S + 0.47), (0.03, 0.02, 0.9), canto, 0.006)
    box(parent, (0, y - 0.02, 3.3), (4.18, 0.26, 0.09), MADERA, 0.025)
    v = group("Ventana", parent, (0, y - 0.1, 2.2))
    box(v, Z, (1.14, 0.08, 1.3), MADERA_2, 0.025)
    box(v, (0, -0.03, 0), (1.0, 0.04, 1.16), lit("#bfe3f0", 0.55), 0.01)
    for dims, sitio in (((0.05, 0.06, 1.16), (0, -0.045, 0)), ((1.0, 0.06, 0.05), (0, -0.045, 0.14))):
        box(v, sitio, dims, MADERA_2, 0.012)
    box(v, (0, -0.08, -0.68), (1.28, 0.22, 0.06), MADERA, 0.02)
    c = group("Corcho", parent, (-1.28, y - 0.1, 2.12))
    box(c, Z, (1.0, 0.06, 0.8), MADERA_2, 0.02)
    box(c, (0, -0.02, 0), (0.9, 0.04, 0.7), "#d2a878", 0.01)
    for x, z, g, tono in ((-0.24, 0.12, 4, MARFIL), (0.2, 0.14, -5, NIEBLA), (-0.18, -0.2, -3, OCRE_2),
                          (0.2, -0.18, 3, MARFIL)):
        p = group("Papel", c, (x, -0.045, z), (0, deg(g), 0))
        box(p, Z, (0.32, 0.015, 0.25), tono, 0.004)
        for i in range(2):
            box(p, (-0.02, -0.01, 0.04 - i * 0.07), (0.22 - 0.05 * i, 0.008, 0.022), RENGLON, 0.003)
        ball(p, (0, -0.02, 0.1), 0.022, brass(), n=12)
    e = group("Estante", parent, (1.3, y - 0.2, 1.86))
    box(e, Z, (1.06, 0.3, 0.05), MADERA, 0.015)
    box(e, (0, 0, 0.6), (1.06, 0.3, 0.05), MADERA, 0.015)
    for x in (-0.5, 0.5):
        box(e, (x, 0, 0.3), (0.05, 0.3, 0.6), MADERA, 0.015)
    for i, (tono, alto) in enumerate(((MARINO, 0.44), (MARINO_2, 0.4), (CIRUELA, 0.46), (NIEBLA, 0.38), (MARINO, 0.44),
                                      (OCRE, 0.4))):
        box(e, (-0.4 + i * 0.145, -0.02, 0.03 + alto / 2), (0.12, 0.23, alto), tono, 0.018)
        box(e, (-0.4 + i * 0.145, -0.138, 0.06 + alto * 0.6), (0.07, 0.012, 0.1), MARFIL, 0.004)
    r = group("Reloj", parent, (0, y - 0.17, 3.27))
    cyl(r, Z, 0.27, 0.12, MADERA_2, 0.03, FRONT, n=56)
    cyl(r, (0, -0.06, 0), 0.22, 0.02, MARFIL, 0.006, FRONT, n=48)
    box(r, (0.05, -0.078, 0.05), (0.022, 0.012, 0.15), ink, 0.004, (0, deg(45), 0))
    box(r, (-0.03, -0.078, 0.03), (0.022, 0.012, 0.1), ink, 0.004, (0, deg(-45), 0))


def hacer_lampara(parent, lado, tono):
    """Lámpara colgada de un brazo de latón de la pared. Devuelve la parte que se mece."""
    x = lado * 1.32
    line(parent, [(x, 1.9, 3.12), (x, 1.1, 3.2), (x, 0.96, 3.16)], 0.022, brass(), soft=True)
    g = group("Lámpara", parent, (x, 0.96, 3.16))
    cyl(g, (0, 0, -0.1), 0.012, 0.2, ink, 0.002, n=10)
    cyl(g, (0, 0, -0.3), 0.3, 0.22, tono, 0.025, n=56, top=0.09)
    cyl(g, (0, 0, -0.18), 0.095, 0.05, brass(), 0.012, n=32)
    ring(g, (0, 0, -0.405), 0.298, 0.014, brass())
    ball(g, (0, 0, -0.41), (0.13, 0.13, 0.08), lit("#ffe6b0", 1.2), n=24)
    return g


def hacer_mesa(parent, lado):
    """Escritorio con cajonera, faldón, vade inclinado, taza y bandeja. Devuelve el mueble y las piezas sueltas."""
    cuerpo, tapa, oscuro = (OCRE, OCRE_2, OCRE_3) if lado < 0 else (MARINO, MARINO_2, MARINO_3)
    g = group("Mesa", parent, (lado * MESA_X, MESA_Y, TABLERO), (0, 0, deg(-lado * MESA_G)))
    box(g, (0, 0, -0.035), (MESA_L, MESA_F, 0.07), tapa, 0.028)
    box(g, (0, -MESA_F / 2 + 0.005, -0.035), (MESA_L - 0.1, 0.02, 0.02), brass(), 0.006)
    box(g, (0, -0.32, -0.33), (MESA_L - 0.16, 0.06, 0.52), cuerpo, 0.02)
    for x in (-0.36, 0.36):
        box(g, (x, -0.352, -0.33), (0.6, 0.02, 0.38), oscuro, 0.012)
        box(g, (x, -0.362, -0.33), (0.54, 0.02, 0.32), cuerpo, 0.012)
    for s in (-1, 1):
        box(g, (s * (MESA_L / 2 - 0.2), 0.02, -0.36), (0.32, 0.68, 0.58), cuerpo, 0.025)
        for d in (-0.26, 0.28):
            cyl(g, (s * (MESA_L / 2 - 0.2), d, -0.655), 0.05, 0.05, brass(), 0.012, n=20)
    v = group("Vade", g, (-lado * VADE_X, VADE_Y, 0.18), (deg(VADE_G), 0, 0))
    box(v, Z, (0.74, 0.8, 0.05), oscuro, 0.02)
    box(v, (0, 0, 0.02), (0.66, 0.74, 0.03), cuerpo, 0.01)
    box(v, (0, -0.385, 0.045), (0.74, 0.04, 0.06), brass(), 0.012)
    for s in (-1, 1):
        box(g, (-lado * VADE_X + s * 0.3, VADE_Y + 0.33, 0.14), (0.05, 0.05, 0.3), oscuro, 0.012)
    sueltas = []
    t = group("Taza", g, (lado * 0.62, 0.24, 0) if lado > 0 else (-0.6, -0.2, 0))
    cyl(t, (0, 0, 0.01), 0.12, 0.02, MARFIL, 0.006, n=32)
    cyl(t, (0, 0, 0.1), 0.06, 0.16, tapa if lado > 0 else MARFIL, 0.018, n=32, top=0.078)
    cyl(t, (0, 0, 0.175), 0.064, 0.012, "#5a3524", 0.004, n=28)
    ring(t, (lado * 0.09, 0, 0.1), 0.045, 0.014, tapa if lado > 0 else MARFIL, rot=FRONT)
    sueltas.append(t)
    if lado < 0:
        b = group("Bandeja", g, (-0.58, 0.2, 0))
        for i in range(3):
            box(b, (0, 0, 0.025 + i * 0.03), (0.34 - 0.02 * i, 0.26, 0.026), (OCRE_3, MARFIL, NIEBLA)[i], 0.006,
                (0, 0, deg(3 * i)))
        sueltas.append(b)
    return g, sueltas


def hacer_atril(parent):
    """Atril ancho: basa, columna, tablero inclinado con repisa y el libro abierto. Devuelve el libro y su hoja."""
    x, y, z = LIBRO
    cyl(parent, (x, y + 0.08, S + 0.045), 0.46, 0.09, MADERA_3, 0.03, n=64)
    cyl(parent, (x, y + 0.08, S + 0.1), 0.36, 0.05, brass(), 0.015, n=64)
    cyl(parent, (x, y + 0.08, S + 0.33), 0.13, 0.5, MADERA_2, 0.02, n=40, top=0.09)
    a = group("Atril", parent, LIBRO, (deg(LIBRO_G), 0, 0))
    box(a, (0, 0, -0.1), (1.66, 1.1, 0.07), MADERA_2, 0.025)
    box(a, (0, 0, -0.06), (1.56, 1.0, 0.03), MADERA, 0.01)
    box(a, (0, -0.56, -0.03), (1.66, 0.05, 0.16), brass(), 0.018)
    g = group("Libro", a)
    for s in (-1, 1):
        box(g, (s * 0.38, 0, -0.025), (0.74, 1.0, 0.03), CIRUELA, 0.012)
        for d in (-1, 1):
            box(g, (s * 0.71, d * 0.46, -0.022), (0.09, 0.09, 0.042), brass(), 0.012)
        for i in range(3):
            box(g, (s * (0.365 - 0.006 * i), 0, 0.0 + 0.016 * i), (0.7 - 0.012 * i, 0.94, 0.017),
                MARFIL if i % 2 == 0 else "#e6dac0", 0.005)
        for i, w in enumerate((0.52, 0.44, 0.0, 0.0, 0.5, 0.36)):
            if w:
                box(g, (s * 0.37 - (0.52 - w) / 2, 0.37 - i * 0.15 - (0.02 if i > 3 else 0), 0.043), (w, 0.034, 0.006),
                    RENGLON, 0.002)
    cyl(g, (0, 0, -0.03), 0.035, 1.0, CIRUELA_2, 0.01, FRONT, n=20)
    line(g, [(0.02, 0.46, 0.05), (0.03, -0.3, 0.055), (0.06, -0.62, 0.0), (0.05, -0.74, -0.1)], 0.016, mint, soft=True)
    # La hoja que se pasa, con el lomo de eje.
    suelta = group("Hoja del libro", g, (0, 0, 0.052))
    box(suelta, (0.35, 0, 0), (0.68, 0.92, 0.01), MARFIL, 0.003)
    for cara in (-1, 1):
        for i, w in enumerate((0.5, 0.42, 0.0, 0.0, 0.48, 0.34)):
            if w:
                box(suelta, (0.36, 0.37 - i * 0.15 - (0.02 if i > 3 else 0), cara * 0.007), (w, 0.034, 0.006), RENGLON,
                    0.002)
    return g, suelta


def pieza_exigida(par):
    """Medida exigida: losa marfil de canto celeste."""
    box(par, Z, (0.5, 0.46, 0.09), CELESTE, 0.03)
    box(par, (0, 0, 0.02), (0.4, 0.36, 0.09), MARFIL, 0.025)
    box(par, (0, 0, 0.068), (0.22, 0.05, 0.012), CELESTE, 0.005)


def pieza_compensa(par, r=0.26):
    """Medida compensatoria: disco ámbar con aro de latón."""
    cyl(par, Z, r, 0.36 * r, AMBAR, 0.12 * r, n=56)
    ring(par, (0, 0, 0.18 * r), 0.8 * r, 0.07 * r, brass())
    ball(par, (0, 0, 0.17 * r), (0.45 * r, 0.45 * r, 0.16 * r), AMBAR_2, n=28)


def anima_libro(parent):
    libro, suelta = hacer_atril(parent)
    pasa = pista((1, 0.0), (2, 0.0), (3, 6.0), (8, -180.0), (36, -180.0))
    graba(suelta, "rotation_euler", lambda f: (0, deg(pasa(f)), 0))
    for lado, forma in ((-1, pieza_exigida), (1, pieza_compensa)):
        g = group("Pieza de la página", libro)
        forma(g)
        graba(g, "location", lambda f, lado=lado: pieza(lado, f)[0])
        graba(g, "rotation_euler", lambda f, lado=lado: (deg(pieza(lado, f)[1]), 0, 0))
        graba(g, "scale", lambda f, lado=lado: (pieza(lado, f)[2],) * 3)
    # El trazo: un arco por encima de las dos piezas que crece tramo a tramo y acaba en punta.
    arco = group("Trazo", libro, (0, PIEZA_V, PIEZA_W), (deg(PIEZA_G), 0, 0))
    n = 8
    curva = [(-0.37 * cos(pi * i / n), 0.25 + 0.24 * sin(pi * i / n), 0.02) for i in range(n + 1)]
    for i in range(n):
        g = group("Tramo", arco)
        line(g, curva[i:i + 2], 0.042, brass())
        ball(g, curva[i + 1], 0.042, brass(), n=16)
        visible(g, (24 + i, FIN))
    punta = group("Punta", arco)
    cyl(punta, (0.37, 0.24, 0.02), 0.012, 0.15, brass(), 0.004, (deg(-90), 0, 0), n=28, top=0.1)
    visible(punta, (31, FIN))
    # El bote del libro cuando el trazo llega, y un temblor con cada pieza.
    alto = pista((1, 0.0), (30, 0.0), (31, -0.01), (33, 0.2), (35, 0.0))
    tiembla = golpes(2.5, 12 - 4, 17)
    graba(libro, "location", lambda f: (0, 0, max(0.0, alto(f))))
    graba(libro, "rotation_euler", lambda f: (deg(tiembla(f) - 25 * max(0.0, alto(f))), 0, 0))


def hacer_guia(parent):
    """Guía de latón entre las dos mesas: dos varillas, tres soportes y un tope con pomo en cada punta."""
    for d in (-0.05, 0.05):
        cyl(parent, (0, GUIA_Y + d, GUIA_Z), 0.022, 2 * GUIA_X + 0.1, brass(), 0.008, (0, pi / 2, 0), n=20)
    for x in (-GUIA_X, GUIA_X):
        box(parent, (x, GUIA_Y, GUIA_Z - 0.06), (0.07, 0.18, 0.14), MADERA_3, 0.02)
        box(parent, (x, GUIA_Y, GUIA_Z + 0.04), (0.05, 0.17, 0.12), brass(), 0.016)
        ball(parent, (x, GUIA_Y, GUIA_Z + 0.12), 0.045, brass(), n=20)
    cyl(parent, (0, GUIA_Y, (S + GUIA_Z) / 2), 0.04, GUIA_Z - S, MADERA_3, 0.01, n=24)
    cyl(parent, (0, GUIA_Y, S + 0.025), 0.17, 0.05, MADERA_3, 0.015, n=40)
    corre = group("Carro", parent)
    box(corre, (0, 0, 0.03), (0.42, 0.19, 0.05), CARA, 0.016)
    for d in (-0.05, 0.05):
        box(corre, (0, d, 0.065), (0.4, 0.03, 0.06), brass(rims), 0.01)
    lleva = pista((1, -GUIA_X + 0.26), (52, -GUIA_X + 0.26), (57, GUIA_X - 0.26), (68, GUIA_X - 0.26))
    graba(corre, "location", lambda f: (lleva(f) if f <= 68 else lleva(68), GUIA_Y, GUIA_Z))


def anima_hoja(parent):
    """La propuesta: hoja marfil con su pieza ámbar y, al final, el disco menta."""
    g = group("Hoja", parent)
    box(g, (0, 0, -0.012), (HOJA_L, HOJA_A, 0.02), OCRE_3, 0.008)
    box(g, Z, (HOJA_L - 0.05, HOJA_A - 0.05, 0.022), MARFIL, 0.006)
    box(g, (0, 0.33, 0.012), (HOJA_L - 0.05, 0.05, 0.012), OCRE, 0.004)
    p = group("Pieza de la hoja", g, (-0.13, 0.15, 0.03))
    pieza_compensa(p, 0.13)
    for x, y, w in ((0.15, 0.22, 0.22), (0.13, 0.14, 0.18), (0.15, 0.06, 0.22), (-0.19, -0.06, 0.16),
                    (-0.2, -0.14, 0.14), (-0.19, -0.22, 0.16)):
        box(g, (x, y, 0.013), (w, 0.03, 0.008), RENGLON, 0.002)
    d = group("Disco menta", g, (*DISCO, 0.016))
    cyl(d, Z, 0.185, 0.02, lit(mint, 0.7), 0.006, n=56)
    ring(d, (0, 0, 0.01), 0.15, 0.011, MARFIL)
    line(d, [(-0.075, 0.0, 0.018), (-0.02, -0.055, 0.018), (0.085, 0.06, 0.018)], 0.02, MARFIL)
    visible(d, (85, FIN))
    graba(g, "location", lambda f: hoja(f)[:3])
    graba(g, "rotation_euler", lambda f: tuple(deg(v) for v in hoja(f)[3:]))


def anima_sello(parent):
    """Sello enorme: goma menta, plato de latón, cuello y mango de madera torneada."""
    g = group("Sello", parent, Z, Z, 1.15)
    cyl(g, (0, 0, 0.03), 0.2, 0.06, "#2f9c89", 0.012, n=56)
    cyl(g, (0, 0, 0.1), 0.23, 0.1, brass(), 0.03, n=56)
    cyl(g, (0, 0, 0.19), 0.15, 0.1, MADERA_3, 0.03, n=48, top=0.09)
    cyl(g, (0, 0, 0.42), 0.075, 0.42, MADERA_2, 0.03, n=40, top=0.1)
    ring(g, (0, 0, 0.27), 0.085, 0.02, brass())
    ball(g, (0, 0, 0.68), (0.155, 0.155, 0.13), MADERA_2, n=36)
    ring(g, (0, 0, 0.6), 0.105, 0.018, brass())
    graba(g, "location", lambda f: sello(f)[:3])
    graba(g, "rotation_euler", lambda f: (deg(sello(f)[3]), 0, deg(sello(f)[4])))


def hacer_persona(parent, papel, nombre, torso, manga, pelo, piel, extra):
    """Persona de pie tras su mesa, articulada por la cadera, los hombros y el cuello."""
    raiz = group(nombre, parent, Z, (0, 0, deg(-papel.lado * MESA_G)), ESCALA)
    for s in (-1, 1):
        cyl(raiz, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.095)
        box(raiz, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    c = group("Torso", raiz, (0, 0, CADERA))
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(rims), 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.22), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.48), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.52))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", papel.sitio)
    graba(c, "rotation_euler", lambda f: (deg(papel.inclina(f)), 0, 0))
    graba(n, "rotation_euler", lambda f: (deg(papel.cabeza(f)[0]), 0, deg(papel.cabeza(f)[1])))


def aire_tecnica(c, n):
    """Moño, cuello de la camisa, cremallera y bolsillos del chaleco."""
    ball(n, (0, 0.13, 0.4), 0.095, "#5a3425", n=20)
    ring(n, (0, 0.12, 0.34), 0.06, 0.016, brass())
    ring(c, (0, 0, 0.445), 0.1, 0.026, "#f1e8d6")
    box(c, (0, -0.205, 0.24), (0.022, 0.03, 0.34), "#f1e8d6", 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.1, -0.198, 0.12), (0.1, 0.03, 0.1), OCRE_3, 0.012, (0, 0, deg(24 * s)))


def aire_unidad(c, n):
    """Pañuelo menta, solapas y botones de latón."""
    ring(c, (0, 0, 0.45), 0.1, 0.036, mint)
    box(c, (0.03, -0.185, 0.36), (0.09, 0.04, 0.16), mint, 0.016, (deg(8), deg(-10), 0))
    for s in (-1, 1):
        box(c, (s * 0.085, -0.19, 0.3), (0.05, 0.03, 0.22), "#33507f", 0.01, (deg(6), deg(s * 20), 0))
    for z in (0.2, 0.1):
        ball(c, (0, -0.222, z), 0.02, brass(), n=12)


def hacer_planta(parent):
    """Planta baja en maceta, delante a la izquierda. Devuelve la mata."""
    g = group("Planta", parent, (-2.38, -1.08, S))
    cyl(g, (0, 0, 0.13), 0.13, 0.26, BARRO, 0.025, n=40, top=0.18)
    ring(g, (0, 0, 0.25), 0.178, 0.02, BARRO)
    mata = group("Mata", g, (0, 0, 0.25))
    for i, (giro, incl, alto) in enumerate(((10, 5, 0.46), (80, 24, 0.36), (150, 20, 0.4), (225, 24, 0.34),
                                            (300, 26, 0.36))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.4), 0.012, alto * 0.8, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    cyl(parent, (0, 0, S - 0.015), 2.78, 0.03, CREMA, 0.01, n=112)
    ring(parent, (0, 0, S - 0.002), 2.56, 0.02, "#c9b48c")
    hacer_pared(parent)
    hacer_guia(parent)
    # Las lámparas acusan cada gesto grande de su lado; la planta, el bote del libro y el salto de la técnica.
    for lado, tono, poses in ((-1, OCRE, (8, 41, 93)), (1, MARINO, (16, 62, 85))):
        mece = golpes(13.0, *poses)
        graba(hacer_lampara(parent, lado, tono), "rotation_euler", lambda f, m=mece: (deg(m(f) * 0.5), deg(m(f)), 0))
    mata = hacer_planta(parent)
    mueve = golpes(9.0, 5, 30, 42, 85, 93)
    graba(mata, "rotation_euler", lambda f: (deg(mueve(f) * 0.6), deg(mueve(f)), 0))
    hacer_mesa(parent, -1)
    mesa, sueltas = hacer_mesa(parent, 1)
    graba(mesa, "location", lambda f: (MESA_X, MESA_Y, TABLERO + bote(f)))
    for ob in sueltas:
        x, y, _ = ob.location
        graba(ob, "location", lambda f, x=x, y=y: (x, y, 1.6 * bote(f)))
    anima_libro(parent)
    anima_hoja(parent)
    anima_sello(parent)
    hacer_persona(parent, TECNICA, "Técnica", OCRE, "#f1e8d6", "#5a3425", PIEL_T, aire_tecnica)
    hacer_persona(parent, UNIDAD, "Unidad", "#1d2f55", "#1d2f55", "#c9ccd2", PIEL_U, aire_unidad)
    return dict(ACCIONES)
