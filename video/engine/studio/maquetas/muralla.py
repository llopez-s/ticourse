"""La muralla: el bloque que tocaba no entra en el hueco, y otro de otra forma protege igual.

Una muralla baja y gruesa de piedra arena, en arco, con dos torreones y un hueco en el centro. Detrás, en un altozano,
la casita que protege, con la carpeta ciruela apoyada en la puerta; a su lado, una grúa de latón. Delante, en el césped,
tres bichos coral que esperan. La técnica del chaleco ocre vigila desde el torreón de la izquierda. Sin letras.

- `falla`: la grúa trae un bloque marfil de canto celeste. No cabe en el hueco: golpea los bordes, rebota dos veces y
  cae al césped. Los bichos dan un paso hacia el hueco.
- `encaja`: la grúa trae un bloque ámbar, redondo por fuera y con la espiga justa. Entra y la muralla tiembla. Los
  bichos cargan contra él y salen rodando.
- `resiste`: los bichos prueban por tres sitios y rebotan. En la casita sube un banderín menta y ellos se retiran.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  falla    1 la grúa gira y deja el bloque marfil encima del hueco, balanceándose               reposo 12-13
          13 lo suelta: golpea (17), rebota, golpea (20), rebota (22) y cae al césped (27)      reposo 29-30
          30 los tres bichos avanzan a saltos hacia el hueco, en cadena                         reposo 35-36
  encaja  37 la grúa gira y trae el bloque ámbar                                                reposo 49-50
          50 toma impulso y baja; encaja en 57 y la muralla tiembla; el gancho se va            reposo 62-63
          63 los bichos cargan (golpes en 66, 68 y 70) y salen rodando                          reposo 75-76
  resiste 77 saltan contra el torreón (82), el bloque (84) y el muro (85), y rebotan            reposo 90-91
          91 sube el banderín menta en la casita y la técnica levanta los brazos                reposo 97-98
          98 los bichos se dan la vuelta y se retiran a saltos                                  reposo 102-104
"""

from math import atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.35, 12, 18)
ACCIONES = dict(falla=[1, 36], encaja=[37, 76], resiste=[77, 104])
# La grúa pasada de giro, el bloque en lo alto de sus botes, los bichos rodando y el banderín en lo más alto.
EXTREMOS = [3, 10, 18, 24, 32, 47, 52, 65, 70, 73, 84, 88, 95, 100]
# El bloque marfil, ya en el césped; el ámbar, encajado; el banderín, arriba.
LATE_ANCHORS = {"bloque1": 29, "bloque2": 57, "encaja": 57, "resiste": 97}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "hueco": (0.0, -0.27, 0.93),  # el centro del hueco (siempre; desde 57 lo llena el bloque ámbar)
    "bloque1": (-1.2, -1.55, 1.07),  # encima del bloque marfil, tumbado en el césped (29-104)
    "bloque2": (0.42, -0.97, 1.13),  # la cara del bloque ámbar, arriba a la derecha (57-104)
    "casa": (-0.76, 1.06, 1.94),  # la fachada de la casita, bajo el alero (siempre)
    "bichos": (0.84, -1.5, 0.66),  # el bicho de en medio, tras el paso (35-57)
    "falla": (0.0, -0.27, 1.55),  # donde golpea el bloque marfil: los bordes de arriba del hueco (17-22)
    "encaja": (-0.48, -0.95, 0.8),  # la cara del bloque ámbar, abajo a la izquierda (57-104)
    "resiste": (-0.76, 1.7, 3.08),  # el banderín menta, ya arriba (97-104)
    "foco": (0.35, 0.0, 1.15),  # el centro del encuadre, en la jamba derecha
}

S = 0.37  # suelo: el césped, sobre la tapa de la peana
FIN = ACCIONES["resiste"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

ARENA, ARENA_2, ARENA_3, JUNTA = "#d8bd8c", "#e6d0a6", "#c4a570", "#9c8054"
CESPED, CESPED_2, HOJA, HOJA_2 = "#2c7a5e", "#24664f", "#2f8a63", "#4fa67c"
MARFIL, MARFIL_2 = "#f6eedb", "#e4d8bd"
AMBAR, AMBAR_2 = "#f0a73c", "#ffc566"
CORAL_2 = "#b23a47"
CIRUELA, OCRE, PIZARRA = "#6d3b5e", "#c78a45", "#5a7391"
MADERA, MADERA_2 = "#a87a47", "#7d5732"

# El arco de la muralla: centro, radio medio, grueso y alto. Los ángulos se miden desde el frente (-y).
ARCO, RADIO, GRUESO, ALTO = (0.0, 2.0), 2.3, 0.62, 1.12
TOPE = S + ALTO + 0.05  # canto de arriba de las jambas
HY = -0.27  # el hueco está en x = 0
TORRE, TORRE_R, TORRE_H = 54, 0.48, 1.74
# Grúa: mástil, largo de la pluma, altura del carro, giro sobre el hueco y giro de espera.
MASTIL, PLUMA, CARRO = (1.0, 2.1), hypot(1.0, 2.1 - HY), 3.2
SOBRE, ESPERA = degrees(atan2(-1.0, 2.1 - HY)), 17.0
ARRIBA = 2.98  # altura del gancho en alto
BLOQUE = (1.2, 0.7, 0.9)
CASA, LOMA = (-0.76, 1.5), 1.08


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


def vuelo(*tramos):
    """Función de la pose: `tramos` son (pose, pose, valor, altura). Avance constante y parábola en la tercera cifra;
    con altura None, cae acelerando. Un tramo de una sola pose es un corte."""
    def valor(f):
        antes = tramos[0][2]
        for a, b, hasta, altura in tramos:
            if f < a:
                return antes
            if f < b:
                t = (f - a) / (b - a)
                v = mezcla(antes, hasta, t * t if altura is None else t)
                return (*v[:2], v[2] + 4 * (altura or 0) * t * (1 - t), *v[3:])
            antes = hasta
        return antes
    return valor


def golpes(grados, *poses, dura=5):
    """Temblor que suma una sacudida por golpe."""
    ondas = [dict(valores_sacude(f, f + dura, grados)) for f in poses]
    return lambda f: sum(o.get(f, 0.0) for o in ondas)


def en_arco(angulo, radio=RADIO):
    return ARCO[0] + radio * sin(deg(angulo)), ARCO[1] - radio * cos(deg(angulo))


# La grúa: giro de la pluma, altura del gancho y balanceo de la carga (en grados, de lado).
GIRO_PLUMA = pista((1, ESPERA), (3, ESPERA + 4), (9, SOBRE - 3), (11, SOBRE), (20, SOBRE), (22, SOBRE - 2),
                   (28, ESPERA), (36, ESPERA), (37, ESPERA), (39, ESPERA + 4), (46, SOBRE - 3), (48, SOBRE),
                   (63, SOBRE), (69, ESPERA), (104, ESPERA))
GANCHO = pista((1, ARRIBA), (13, ARRIBA), (15, ARRIBA + 0.06), (17, ARRIBA), (50, ARRIBA), (52, ARRIBA + 0.06),
               (57, S + 1.1), (58, S + 1.1), (62, ARRIBA))
BALANCEO = pista((1, 0.0), (4, 7.0), (7, 3.0), (10, -7.0), (12, 0.0), (15, 0.0), (18, 6.0), (21, -5.0), (25, 6.0),
                 (28, 0.0), (37, 0.0), (40, 7.0), (43, 3.0), (47, -6.0), (49, 0.0), (63, 0.0), (66, 6.0), (70, -5.0),
                 (74, 0.0))


def carro(f):
    x, y = gira((0, -PLUMA), GIRO_PLUMA(f))
    return MASTIL[0] + x, MASTIL[1] + y, CARRO


def colgado(f, largo):
    """(x, y, z, balanceo, giro) del punto que cuelga `largo` por debajo del gancho."""
    d, s = CARRO - GANCHO(f) + largo, deg(BALANCEO(f))
    x, y = gira((-d * sin(s), 0), GIRO_PLUMA(f))
    cx, cy, cz = carro(f)
    return cx + x, cy + y, cz - d * cos(s), BALANCEO(f), GIRO_PLUMA(f) - SOBRE


_MEDIO = BLOQUE[2] / 2
_ENCIMA = (0.0, HY, TOPE + _MEDIO)
# Centro del bloque marfil y giros (vuelco hacia delante, ladeo, giro en planta), desde que se suelta.
_SUELTO = vuelo((15, 15, (0.0, HY, ARRIBA + 0.06 - 1.0 + _MEDIO, 0.0, 0.0, 0.0), 0),
                (15, 17, (*_ENCIMA, 0.0, 0.0, 0.0), None),
                (17, 20, (*_ENCIMA, 0.0, -7.0, 0.0), 0.34),
                (20, 22, (*_ENCIMA, 8.0, 5.0, -4.0), 0.16),
                (22, 27, (-1.2, -1.55, S + BLOQUE[1] / 2 + 0.06, 97.0, 0.0, -14.0), 0.5),
                (27, 29, (-1.2, -1.55, S + BLOQUE[1] / 2, 90.0, 0.0, -14.0), 0.03))


def marfil(f):
    if f < 15:
        x, y, z, s, g = colgado(f, 0.1 + _MEDIO)
        return x, y, z, 0.0, s, g
    return _SUELTO(f)


def ambar(f):
    """Base del bloque ámbar: colgado hasta que encaja."""
    if f >= 57:
        return 0.0, HY, S, 0.0, 0.0
    return colgado(max(f, 37), 1.1)


# Los bichos: (x, y, alto, giro, vuelco). Con giro 180 miran al muro; el vuelco negativo los echa a rodar hacia atrás.
def _salto(a, b, x, y, giro, alto=0.0, vuelco=0.0, altura=0.22):
    return a, b, (x, y, alto, giro, vuelco), altura


BICHOS = (
    vuelo(_salto(1, 1, -0.2, -2.42, 188), _salto(30, 32, -0.06, -2.05, 184), _salto(32, 34, 0.03, -1.68, 180),
          _salto(37, 37, 0.03, -1.68, 180), _salto(57, 60, 0.02, -1.78, 180, altura=0.3),
          _salto(64, 66, -0.12, -1.95, 180, altura=0.0), _salto(66, 68, -0.24, -1.3, 180, 0.12),
          _salto(68, 73, -0.3, -2.45, 200, 0.0, -540, 0.22),
          _salto(77, 77, -2.28, -1.15, 196), _salto(78, 79, -2.3, -1.2, 196, altura=0.0),
          _salto(79, 82, -2.06, -0.16, 196, 0.3, altura=0.35), _salto(82, 86, -2.3, -1.15, 196, altura=0.3),
          _salto(98, 100, -2.36, -1.15, 60), _salto(100, 102, -2.12, -1.6, 20)),
    vuelo(_salto(1, 1, 0.95, -2.15, 160), _salto(31, 33, 0.9, -1.82, 170), _salto(33, 35, 0.84, -1.5, 176),
          _salto(37, 37, 0.84, -1.5, 176), _salto(58, 61, 0.86, -1.6, 176, altura=0.3),
          _salto(63, 64, 0.76, -1.68, 160, altura=0.0), _salto(64, 66, 0.28, -1.3, 150, 0.12),
          _salto(66, 71, 0.88, -2.3, 170, 0.0, -540, 0.22),
          _salto(77, 77, 0.1, -2.1, 180), _salto(80, 81, 0.1, -2.17, 180, altura=0.0),
          _salto(81, 84, 0.08, -1.3, 180, 0.3, altura=0.35), _salto(84, 88, 0.1, -2.05, 180, altura=0.3),
          _salto(98, 100, 0.1, -2.1, 60), _salto(100, 102, 0.0, -2.5, 0)),
    vuelo(_salto(1, 1, 1.95, -1.55, 128), _salto(31, 33, 1.72, -1.34, 134), _salto(33, 35, 1.58, -1.12, 140),
          _salto(37, 37, 1.58, -1.12, 140), _salto(58, 61, 1.62, -1.2, 140, altura=0.3),
          _salto(66, 68, 1.56, -1.24, 124, altura=0.0), _salto(68, 70, 0.72, -1.22, 110, 0.12),
          _salto(70, 74, 1.92, -1.62, 110, 0.0, -540, 0.22),
          _salto(77, 77, 1.72, -1.55, 168), _salto(81, 82, 1.74, -1.62, 168, altura=0.0),
          _salto(82, 85, 1.5, -0.58, 168, 0.3, altura=0.35), _salto(85, 89, 1.72, -1.5, 168, altura=0.3),
          _salto(98, 100, 1.76, -1.55, 90), _salto(100, 102, 1.92, -1.9, 30)),
)
TIEMBLA = golpes(1.3, 17, 20, 57, 66, 68, 70, 82, 84, 85)
REBOTA = golpes(3.0, 66, 68, 70, 84)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        hueco=(0, HY, S + ALTO / 2),
        bloque1=(-1.2, -1.55, S + BLOQUE[1]),
        bloque2=(0.42, HY - 0.7, S + 0.76),
        casa=(CASA[0], CASA[1] - 0.44, LOMA + 0.86),
        bichos=(*BICHOS[1](36)[:2], S + 0.29),
        falla=(0, HY, TOPE + 0.01),
        encaja=(-0.48, HY - 0.68, S + 0.43),
        resiste=(CASA[0], CASA[1] + 0.2, LOMA + 2.0),
        foco=(0.35, 0, 1.15),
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


def limites(ob, campo, **valores):
    """El valor en reposo en los dos extremos de cada acción: `falla=(antes, después)`."""
    for accion, (a, b) in ACCIONES.items():
        antes, despues = valores[accion]
        key(ob, a, campo, antes)
        key(ob, b, campo, despues)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_terreno(parent):
    cyl(parent, (0, 0, S - 0.012), 2.9, 0.024, CESPED, 0.008, n=112)
    for x, y, r in ((0.02, -1.02, 0.34), (-0.06, -1.62, 0.3), (0.08, -2.2, 0.33), (-0.04, -2.72, 0.24)):
        cyl(parent, (x, y, S + 0.004), r, 0.02, ARENA_3, 0.008, n=40)
    for x, y, r in ((-1.42, -2.36, 0.19), (-1.14, -2.44, 0.13), (2.42, -0.9, 0.17), (2.58, -0.68, 0.12)):
        ball(parent, (x, y, S + r * 0.55), (r, r * 0.9, r * 0.8), HOJA_2 if r < 0.15 else HOJA, n=20)


def hacer_torre(par, lado):
    """Torreón: cuerpo de sillares, saetera, cornisa y almenas."""
    x, y = en_arco(lado * TORRE)
    g = group("Torreón", par, (x, y, S))
    cyl(g, (0, 0, TORRE_H / 2), TORRE_R + 0.02, TORRE_H, ARENA, 0.03, n=64, top=TORRE_R - 0.03)
    cyl(g, (0, 0, 0.09), TORRE_R + 0.06, 0.18, ARENA_3, 0.03, n=64)
    for fila in range(5):  # sillares salientes por la cara que se ve
        for i in range(3 - fila % 2):
            a = -50 + i * 50 + (25 if fila % 2 else 0) + CAMERA[2]
            r = TORRE_R - 0.012 - 0.008 * fila
            box(g, (r * sin(deg(a)), -r * cos(deg(a)), 0.33 + fila * 0.28), (0.3, 0.05, 0.2),
                (ARENA_2, ARENA_3, ARENA)[(fila + i) % 3], 0.02, (0, 0, deg(a)))
    a = deg(CAMERA[2] - lado * 8)
    box(g, (0.475 * sin(a), -0.475 * cos(a), 1.2), (0.11, 0.06, 0.4), CARA, 0.015, (0, 0, a))
    cyl(g, (0, 0, TORRE_H + 0.03), TORRE_R + 0.07, 0.13, ARENA_3, 0.03, n=64)
    cyl(g, (0, 0, TORRE_H + 0.09), TORRE_R - 0.03, 0.03, JUNTA, 0.006, n=48)
    for i in range(8):
        a = i * pi / 4 + deg(22.5)
        box(g, (0.46 * sin(a), -0.46 * cos(a), TORRE_H + 0.2), (0.21, 0.13, 0.24), ARENA_2, 0.025, (0, 0, a))
    return g


def hacer_muralla(parent, giro):
    """Los dos lienzos con sus sillares, las jambas del hueco, las almenas y los torreones. Devuelve el grupo."""
    g = group("Muralla", parent)
    tonos = (ARENA, ARENA_2, ARENA_3)
    fila_h = ALTO / 4
    for lado in (-1, 1):
        for a in (26, 38, 48):  # alma oscura: las juntas
            x, y = en_arco(lado * a)
            box(g, (x, y, S + ALTO / 2), (0.62, GRUESO - 0.05, ALTO - 0.05), JUNTA, 0.01, (0, 0, deg(lado * a)))
        for fila in range(4):
            z = S + fila_h * (fila + 0.5)
            cortes = ((20.5, 35), (35, 49)) if fila % 2 else ((20.5, 28), (28, 41), (41, 50))
            for i, (a0, a1) in enumerate(cortes):
                a = lado * (a0 + a1) / 2
                x, y = en_arco(a)
                ancho = 2 * (RADIO + GRUESO / 2) * sin(deg(a1 - a0) / 2) - 0.02
                box(g, (x, y, z), (ancho, GRUESO, fila_h - 0.02), tonos[(fila + i + (lado > 0)) % 3], 0.035,
                    (0, 0, deg(a)))
            box(g, (lado * (0.62 + 0.03 * (fila % 2)), HY, z), (0.34 + 0.06 * (fila % 2), GRUESO, fila_h - 0.02),
                tonos[(fila + 1) % 3], 0.035)
        for a in (27, 41):  # adarve y almenas
            x, y = en_arco(lado * a)
            baja = 0.004 * (a > 30)  # sin enrasar con la losa vecina
            box(g, (x, y, S + ALTO + 0.02 - baja), (0.66, GRUESO + 0.08 - baja, 0.06), ARENA_2, 0.02,
                (0, 0, deg(lado * a)))
            x, y = en_arco(lado * (a + 1), RADIO + 0.19)
            box(g, (x, y, S + ALTO + 0.17), (0.34, 0.24, 0.26), ARENA, 0.035, (0, 0, deg(lado * a)))
        box(g, (lado * 0.65, HY, S + ALTO + 0.012), (0.4, GRUESO + 0.06, 0.06), ARENA_2, 0.02)
        hacer_torre(g, lado)
    cyl(g, (*en_arco(TORRE), S + TORRE_H + 0.6), 0.022, 1.0, brass(), 0.006, n=16)
    ball(g, (*en_arco(TORRE), S + TORRE_H + 1.12), 0.04, brass(), n=16)
    gallardete = group("Gallardete", g, (*en_arco(TORRE), S + TORRE_H + 0.93), (0, 0, deg(giro)))
    box(gallardete, (0.2, 0, 0), (0.36, 0.025, 0.22), NIEBLA, 0.01)
    box(gallardete, (0.2, -0.002, 0), (0.36, 0.03, 0.06), CELESTE, 0.01)
    return g, gallardete


def hacer_casa(parent):
    """Altozano y casita: zócalo, puerta de madera, ventana, tejado a dos aguas y la carpeta firmada en la puerta."""
    x, y = CASA
    cyl(parent, (x, y, (S + LOMA) / 2 - 0.01), 1.0, LOMA - S + 0.02, CESPED_2, 0.06, n=72, top=0.8)
    g = group("Casita", parent, (x, y, LOMA - 0.03))
    box(g, (0, 0, 0.04), (1.14, 0.86, 0.1), ARENA_3, 0.025)
    box(g, (0, 0, 0.42), (1.0, 0.72, 0.7), MARFIL, 0.03)
    for s in (-1, 1):  # el hastial, a los lados: el tejado mira a la cámara
        box(g, (0, s * 0.235, 0.94), (1.2, 0.64, 0.07), PIZARRA, 0.025, (deg(s * -38), 0, 0))
        box(g, (s * 0.481, 0, 0.8), (0.03, 0.42, 0.42), MARFIL, 0.01, (deg(45), 0, 0))
    for i in range(3):
        box(g, (0, -0.14 - i * 0.15, 1.055 - i * 0.117), (1.21, 0.025, 0.03), "#46607d", 0.008, (deg(38), 0, 0))
    box(g, (0, 0, 1.13), (1.22, 0.1, 0.07), "#46607d", 0.025)
    box(g, (0.2, -0.365, 0.33), (0.4, 0.03, 0.52), MADERA_2, 0.015)
    box(g, (0.2, -0.378, 0.33), (0.33, 0.03, 0.46), MADERA, 0.012)
    ball(g, (0.32, -0.4, 0.34), 0.024, brass(), n=14)
    box(g, (-0.25, -0.365, 0.45), (0.34, 0.03, 0.32), MADERA_2, 0.015)
    box(g, (-0.25, -0.376, 0.45), (0.27, 0.03, 0.25), lit("#ffd58a", 0.8), 0.01)
    for dims in ((0.02, 0.04, 0.26), (0.28, 0.04, 0.02)):
        box(g, (-0.25, -0.38, 0.45), dims, MADERA_2, 0.005)
    c = group("Carpeta", g, (0.37, -0.5, 0.09), (deg(-14), 0, deg(6)))
    box(c, (0, 0, 0.21), (0.36, 0.07, 0.42), CIRUELA, 0.02)
    box(c, (0.015, 0, 0.215), (0.35, 0.045, 0.39), MARFIL, 0.006)
    box(c, (0, -0.036, 0.29), (0.2, 0.012, 0.1), MARFIL, 0.004)
    cyl(c, (0.08, -0.04, 0.13), 0.055, 0.014, lit(mint, 0.7), 0.004, FRONT, n=28)
    box(c, (0.175, -0.01, 0.22), (0.04, 0.085, 0.09), brass(), 0.012)
    cyl(g, (-0.3, 0.2, 0.98), 0.06, 0.3, brass(), 0.015, n=24)  # el tubo por donde sale el banderín
    return g


def hacer_banderin(casa, giro):
    """El asta y tres paños que ondean. En reposo, todo dentro de la casa."""
    m = group("Banderín", casa, (-0.3, 0.2, 0))
    cyl(m, (0, 0, 0.56), 0.028, 1.06, brass(rims), 0.008, n=16)
    ball(m, (0, 0, 1.11), 0.05, brass(), n=16)
    pliegues, donde = [], m
    for i in range(3):
        p = group("Paño", donde, (0.02, 0, 0.88) if i == 0 else (0.19, 0, 0), (0, 0, deg(giro) if i == 0 else 0))
        box(p, (0.1, 0, 0), (0.215, 0.03, 0.38 - 0.05 * i), lit(mint, 0.55), 0.01)
        pliegues.append(p)
        donde = p
    return m, pliegues


def hacer_grua(parent):
    """Grúa de latón: basa, mástil de celosía, cabina, pluma y contrapeso; el carro lleva el cable y el gancho."""
    x, y = MASTIL
    cyl(parent, (x, y, S + 0.07), 0.36, 0.14, ARENA_3, 0.03, n=48)
    m = group("Mástil", parent, (x, y, S))
    a, alto = 0.12, CARRO - S - 0.14
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(m, (sx * a, sy * a, 0.1 + alto / 2), (0.045, 0.045, alto), brass(), 0.01)
    n = 9
    for cara in range(4):
        zig = [(a * (1 if i % 2 else -1), -a, 0.16 + (alto - 0.1) * i / n) for i in range(n + 1)]
        line(m, [(*gira(p[:2], 90 * cara), p[2]) for p in zig], 0.014, brass())
    g = group("Pluma", parent, (x, y, CARRO))
    cyl(g, (0, 0, -0.06), 0.19, 0.08, brass(rims), 0.02, n=40)
    for s in (-1, 1):
        box(g, (s * 0.08, (0.55 - PLUMA - 0.12) / 2, 0.03), (0.04, PLUMA + 0.67, 0.04), brass(), 0.01)
    box(g, (0, (0.1 - PLUMA) / 2, 0.19), (0.04, PLUMA - 0.1, 0.04), brass(), 0.01)
    n = 14
    for s in (-1, 1):
        line(g, [(0 if i % 2 else s * 0.08, -PLUMA + PLUMA * i / n, 0.18 if i % 2 else 0.04) for i in range(n + 1)],
             0.012, brass())
    box(g, (0, 0.5, -0.06), (0.32, 0.2, 0.26), CARA, 0.03)
    box(g, (0, 0.395, -0.06), (0.24, 0.02, 0.06), brass(), 0.006)
    line(g, [(0, -PLUMA * 0.72, 0.2), (0, 0, 0.36), (0, 0.5, 0.06)], 0.014, brass(rims))
    box(g, (0, 0, 0.18), (0.06, 0.06, 0.36), brass(), 0.012)
    c = group("Cabina", g, (0.26, -0.16, -0.12))
    box(c, Z, (0.26, 0.3, 0.3), OCRE, 0.04)
    box(c, (0.0, -0.145, 0.03), (0.2, 0.03, 0.17), NIEBLA, 0.012)
    box(c, (0.125, -0.02, 0.03), (0.03, 0.2, 0.17), NIEBLA, 0.012)
    box(g, (0, -PLUMA, -0.02), (0.24, 0.2, 0.07), CARA, 0.02)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(GIRO_PLUMA(f))))

    cuelga = group("Cable", parent)
    graba(cuelga, "location", carro)
    graba(cuelga, "rotation_euler", lambda f: (0, deg(BALANCEO(f)), deg(GIRO_PLUMA(f))))
    cabo = group("Cabo", cuelga)
    for s in (-1, 1):
        cyl(cabo, (s * 0.045, 0, -0.5), 0.012, 1.0, ink, 0.002, n=10)
    graba(cabo, "scale", lambda f: (1, 1, CARRO - GANCHO(f) - 0.12))
    h = group("Gancho", cuelga)
    box(h, (0, 0, 0.12), (0.2, 0.11, 0.13), brass(), 0.03)
    cyl(h, (0, -0.06, 0.12), 0.035, 0.02, CARA, 0.005, FRONT, n=20)
    ring(h, (0, 0, 0.005), 0.05, 0.02, brass(rims), a0=deg(-200), a1=deg(60), rot=FRONT)
    graba(h, "location", lambda f: (0, 0, GANCHO(f) - CARRO))


def hacer_marfil(parent):
    """La medida exigida: bloque de porcelana marfil, con las aristas y las tapas ribeteadas en celeste."""
    w, d, h = BLOQUE
    g = group("Bloque marfil", parent)
    box(g, Z, (w - 0.05, d - 0.05, h - 0.05), MARFIL, 0.04)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * (w / 2 - 0.045), sy * (d / 2 - 0.045), 0), (0.09, 0.09, h), CELESTE, 0.03)
        for sz in (-1, 1):
            box(g, (sx * (w / 2 - 0.045), 0, sz * (h / 2 - 0.045)), (0.09, d - 0.1, 0.09), CELESTE, 0.03)
            box(g, (0, sx * (d / 2 - 0.045), sz * (h / 2 - 0.045)), (w - 0.1, 0.09, 0.09), CELESTE, 0.03)
    for s in (-1, 1):  # recuadros rehundidos en el frente y la tapa
        box(g, (s * 0.24, -d / 2 + 0.018, 0), (0.36, 0.02, 0.5), MARFIL_2, 0.008)
        box(g, (s * 0.3, 0, h / 2 - 0.018), (0.26, 0.36, 0.02), MARFIL_2, 0.008)
    cyl(g, (0, 0, h / 2 - 0.01), 0.1, 0.04, brass(), 0.01, n=28)
    ring(g, (0, 0, h / 2 + 0.05), 0.055, 0.02, brass(), rot=FRONT)
    graba(g, "location", lambda f: marfil(f)[:3])
    graba(g, "rotation_euler", lambda f: tuple(deg(v) for v in marfil(f)[3:]))


def hacer_ambar(parent):
    """La medida compensatoria: disco ámbar ancho por fuera y una espiga del tamaño del hueco."""
    ve = group("Bloque ámbar a la vista", parent)
    g = group("Bloque ámbar", ve)
    box(g, (0, 0.02, 0.5), (0.84, 0.58, 0.98), AMBAR, 0.05)
    for z in (0.3, 0.7):
        box(g, (0, 0.02, z), (0.856, 0.5, 0.05), brass(), 0.012)
    cara = group("Cara", g, (0, 0, 0.5), Z, (1, 1, 0.75))  # el disco se achata: 1.36 × 1.0
    cyl(cara, (0, -0.46, 0), 0.68, 0.28, AMBAR, 0.07, FRONT, n=72)
    cyl(cara, (0, -0.6, 0), 0.54, 0.05, AMBAR_2, 0.02, FRONT, n=72)
    ring(cara, (0, -0.605, 0), 0.6, 0.03, brass(), rot=FRONT)
    ball(cara, (0, -0.61, 0), (0.3, 0.1, 0.3), AMBAR, n=36)
    ring(cara, (0, -0.625, 0), 0.31, 0.022, brass(), rot=FRONT)
    for i in range(8):
        a = i * pi / 4 + deg(22.5)
        ball(cara, (0.43 * cos(a), -0.625, 0.43 * sin(a)), (0.04, 0.03, 0.04), brass(), n=14)
    cyl(g, (0, 0, 1.0), 0.09, 0.04, brass(), 0.01, n=28)
    ring(g, (0, 0, 1.05), 0.055, 0.02, brass(), rot=FRONT)
    graba(g, "location", lambda f: ambar(f)[:3])
    graba(g, "rotation_euler", lambda f: (deg(REBOTA(f)), deg(ambar(f)[3]), deg(ambar(f)[4])))
    visible(ve, (37, FIN))


def hacer_bicho(parent, camino):
    """Bicho redondo coral: caparazón con surco y motas, cabeza ceñuda, seis patas y dos antenas."""
    g = group("Bicho", parent)
    v = group("Vuelco", g, (0, 0, 0.26))
    ball(v, Z, (0.25, 0.27, 0.19), coral, n=32)
    ring(v, (0, 0, -0.02), 0.255, 0.02, CORAL_2)
    line(v, [(0, 0.268 * sin(deg(a)), 0.192 * cos(deg(a))) for a in range(-40, 81, 15)], 0.014, CORAL_2)
    for x, y in ((-0.12, 0.09), (0.12, 0.09)):
        z = 0.19 * (1 - (x / 0.25) ** 2 - (y / 0.27) ** 2) ** 0.5
        ball(v, (x, y, z), (0.05, 0.05, 0.02), CORAL_2, n=14)
    ball(v, (0, -0.24, 0.02), (0.15, 0.11, 0.13), CORAL_2, n=24)
    for s in (-1, 1):
        ball(v, (s * 0.07, -0.325, 0.05), (0.045, 0.03, 0.05), MARFIL, n=18)
        ball(v, (s * 0.062, -0.352, 0.045), 0.02, ink, n=12)
        box(v, (s * 0.07, -0.345, 0.105), (0.09, 0.025, 0.022), ink, 0.006, (0, deg(s * -24), 0))
        line(v, [(s * 0.06, -0.26, 0.12), (s * 0.1, -0.33, 0.24), (s * 0.17, -0.38, 0.28)], 0.013, CORAL_2, soft=True)
        ball(v, (s * 0.17, -0.38, 0.285), 0.032, coral, n=14)
        for i, y in enumerate((-0.13, 0.02, 0.16)):
            line(v, [(s * 0.2, y, -0.04), (s * 0.31, y * 1.25, 0.03), (s * 0.35, y * 1.5, -0.235)], 0.024, CORAL_2)

    def sitio(f):
        x, y, z = camino(f)[:3]
        return x, y, S + z - 0.03 * (1 - cos(deg(camino(f)[4])))

    graba(g, "location", sitio)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(camino(f)[3])))
    graba(v, "rotation_euler", lambda f: (deg(camino(f)[4]), 0, 0))


def hacer_vigia(muralla):
    """La técnica del chaleco ocre, tras las almenas del torreón: sigue la obra con la cabeza y celebra al final."""
    x, y = en_arco(-TORRE)
    raiz = group("Técnica", muralla, (x, y, S + TORRE_H + 0.1))
    c = group("Cuerpo", raiz, Z, (0, 0, deg(CAMERA[2] + 14)), 0.82)
    piel, camisa = "#e0a67c", "#f1e8d6"
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.23), 0.085, 0.46, CARA, 0.04, top=0.095)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, OCRE, 0.08, top=0.18)
    box(c, (0, -0.2, 0.7), (0.022, 0.03, 0.34), camisa, 0.006, (deg(5), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.026, camisa)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    alza = pista((1, 14.0), (15, 14.0), (18, 70.0), (22, 40.0), (27, 80.0), (29, 14.0), (56, 14.0), (59, 150.0),
                 (62, 140.0), (63, 140.0), (66, 60.0), (70, 14.0), (91, 14.0), (95, 160.0), (97, 150.0), (104, 150.0))
    for s in (-1, 1):
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.078, camisa)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, camisa, 0.02, top=0.072)
        ball(b, (0, 0, -0.42), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: (0, deg(-s * alza(f)), 0))
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), "#5a3425")
    ball(n, (0, 0.12, 0.42), 0.09, "#5a3425", n=20)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    # Cabeceo (+ abajo) y giro (+ hacia el hueco). Sigue la carga, mira a los bichos y vuelve al frente.
    mira = pista((1, (0.0, 34.0)), (12, (6.0, 22.0)), (13, (6.0, 22.0)), (17, (14.0, 22.0)), (27, (28.0, -8.0)),
                 (30, (28.0, -8.0)), (35, (24.0, 14.0)), (36, (24.0, 14.0)), (37, (0.0, 34.0)), (49, (6.0, 22.0)),
                 (50, (6.0, 22.0)), (57, (20.0, 20.0)), (63, (20.0, 20.0)), (71, (24.0, 8.0)), (76, (24.0, 8.0)),
                 (77, (28.0, -14.0)), (82, (34.0, -14.0)), (88, (22.0, 16.0)), (91, (22.0, 16.0)), (96, (-6.0, 6.0)),
                 (104, (-6.0, 6.0)))
    graba(n, "rotation_euler", lambda f: (deg(mira(f)[0]), 0, deg(mira(f)[1])))
    salta = pista((1, 0.0), (91, 0.0), (92, -0.03), (94, 0.14), (96, 0.0))
    graba(raiz, "location", lambda f: (x, y, S + TORRE_H + 0.1 + salta(f)))


def hacer_cipres(parent, x, y, alto):
    """Ciprés de tres conos; se cimbrea con los golpes."""
    g = group("Ciprés", parent, (x, y, S))
    cyl(g, (0, 0, 0.12), 0.05, 0.26, MADERA_2, 0.01, n=16)
    for i in range(3):
        h = alto * 0.5
        cyl(g, (0, 0, 0.2 + h / 2 + i * alto * 0.24), 0.24 - 0.05 * i, h, HOJA_2 if i % 2 else HOJA, 0.02, n=28,
            top=0.03)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    giro = cfg.get("angle", CAMERA[2])  # las banderas se ven de frente desde cualquier ángulo
    base(parent, 3.1, accent=gold)
    hacer_terreno(parent)
    muralla, gallardete = hacer_muralla(parent, giro)
    casa = hacer_casa(parent)
    hacer_grua(parent)
    hacer_marfil(parent)
    hacer_ambar(parent)
    for camino in BICHOS:
        hacer_bicho(parent, camino)
    hacer_vigia(muralla)
    graba(muralla, "rotation_euler", lambda f: (deg(TIEMBLA(f)), 0, 0))
    # Reacciones: los cipreses y el gallardete acusan los golpes con dos poses de retraso.
    arboles = golpes(6.0, 18, 23, 57, 68, 70, 83, 85)
    for x, y, alto in ((-2.34, 1.35, 1.7), (2.3, 1.5, 1.9), (0.1, 2.62, 1.5)):
        graba(hacer_cipres(parent, x, y, alto), "rotation_euler", lambda f: (deg(arboles(f) * 0.4), deg(arboles(f)), 0))
    ondea = golpes(16.0, 4, 18, 23, 30, 40, 57, 68, 84, 92)
    graba(gallardete, "rotation_euler", lambda f: (0, 0, deg(giro + ondea(f))))
    # El banderín menta sube del tejado y ondea hasta el final.
    banderin, pliegues = hacer_banderin(casa, giro)
    bajo, alto = (-0.3, 0.2, 0.0), (-0.3, 0.2, 1.15)
    gesto(banderin, "location", 91, 97, bajo, alto, previo=0.0, pasa=0.07)
    limites(banderin, "location", falla=(bajo, bajo), encaja=(bajo, bajo), resiste=(bajo, alto))
    onda = golpes(26.0, 91, dura=4)
    for i, p in enumerate(pliegues):
        inicial = giro if i == 0 else 0
        graba(p, "rotation_euler", lambda f, i=i, r=inicial: (0, 0, deg(r + onda(f - i) * (0.5 if i == 0 else 1))))
    return dict(ACCIONES)
