"""Las dos entradas: una puerta normal con el candado dentro del marco y una puerta acorazada.

Una fachada marfil con dos puertas enormes. A la izquierda, una de madera roja teja con un candado cian colgado dentro
del marco (se entra y se pide cifrar). A la derecha, una acorazada redonda, gris, con volante de latón (cifrada desde el
principio). Encima de la primera hay un libro sobre una repisa; encima de la segunda, un tablón plegado como una
marquesina. Una persona mira, junto a una planta. No hay letras ni cifras.

- `blindada`: el volante da dos vueltas, la puerta acorazada se abre de par en par, se encienden en cadena cuatro arcos
  de acero y una cápsula ya cerrada entra rodando.
- `registro`: el libro de normas se abre por una página en blanco, con un contorno de trazos ámbar. Al otro lado cae el
  tablón con cuatro renglones; uno se adelanta, se enciende en cian y suelta una cinta hasta la puerta acorazada.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  blindada  1 el volante coge impulso y da dos vueltas; la persona se vuelve a mirar            reposo 12-13
           14 la acorazada se abre de par en par (golpea en 19), saltan el candado y la planta y
              se encienden los cuatro arcos (19-22); la persona se echa atrás                    reposo 24-25
           26 la cápsula entra rodando y frena bajo los arcos (31); la persona la señala         reposo 31-34
  registro 35 (corte: acorazada cerrada, sin cápsula) el libro se centra y abre la tapa (40), y
              el contorno ámbar se dibuja trazo a trazo (41-44)                                  reposo 44-45
           46 el tablón cae de golpe y rebota (49); la persona da un brinco y se vuelve           reposo 54-55
           56 un renglón se adelanta y se enciende (57), baja la cinta (57-61) y el volante responde  reposo 65-68

La escena está girada `ESC` grados: la cámara la ve desde la izquierda, y la puerta abierta enseña su cara interior.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, sacude, valores_gesto, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, candado
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (7.2, 1.45, -12, 11)
ACCIONES = dict(blindada=[1, 34], registro=[35, 68])
# La puerta a medio abrir y pasada de abierta, la cápsula en marcha, la tapa del libro de canto, el tablón a media
# caída, el brinco y el renglón pasado de adelantado.
EXTREMOS = [17, 21, 29, 39, 47, 50, 59]
# Los arcos, encendidos; el libro, abierto; el tablón, colgado y quieto; la cinta, pegada a la puerta.
LATE_ANCHORS = {"blindada": 22, "libro": 44, "tablon": 54, "registro": 61}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "puerta1": (-1.8959, 0.4488, 1.55),
    "puerta2": (0.35, 0.5858, 2.09),
    "libro": (-1.2092, 0.3766, 3.0),
    "tablon": (0.4945, 0.5258, 3.09),
    "blindada": (1.0635, 1.2773, 1.08),
    "registro": (1.127, 0.3695, 1.85),
    "foco": (-0.1486, 0.6913, 1.8),
}

S = 0.36  # suelo, sobre la tapa de la peana
FIN = ACCIONES["registro"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 4  # giro de la escena en el mundo; la cámara queda 16 grados a su izquierda

MARFIL, MARFIL_2, PIEDRA = "#f3ead6", "#ddd0b4", "#b9ab92"
TEJA, TEJA_2, TEJA_3 = "#b5533c", "#8f3d2b", "#cf7355"
ACERO, ACERO_2, ACERO_3, ACERO_4 = "#a3afba", "#7b8995", "#56636f", "#343f4a"
HONDO = "#1b2633"
CIAN = "#27bfd2"
AZUL_GRIS, AZUL_GRIS_2 = "#5b7690", "#3f566c"
PAPEL, TINTA = "#fbf5e6", "#8da0ae"
SALVIA, PIEL, PELO = "#7fa58c", "#d59a74", "#5b4a3f"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

MURO = 0.7  # cara de delante de la fachada
X0, X1, ALTO = -2.74, 2.6, 3.5
# Puerta acorazada: centro, radio de la hoja, medio lado del hueco y bisagra (a su derecha).
VX, VZ, VR, HUECO = 1.15, 1.33, 0.9, 0.87
BISAGRA = (VX + VR + 0.05, MURO - 0.2)
ABIERTA = 105.0
# Puerta de madera, y lo que hay encima de cada una.
DX, DW, DH = -1.56, 1.36, 1.96
LIBRO_Z, PAGINA = 3.0, (0.74, 0.78)
TABLON = (VX, MURO - 0.15, 3.42)
TABLON_W, TABLON_H = 2.06, 0.8
FILAS = (0.15, 0.33, 0.51, 0.69)  # renglones, medidos hacia abajo desde la bisagra del tablón
ELEGIDO = 2
# Cápsula: radio, medio largo y altura con la que pasa el umbral.
CR, CL = 0.26, 0.42
UMBRAL = S + 0.115
ESCALA, HUESO = 1.12, 0.25


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b, k=1):
    return tuple(p + k * q for p, q in zip(a, b))


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f == f1:
                return b
            if f < f1:
                t = suave((f - f0) / (f1 - f0))
                return suma(a, suma(b, a, -1), t) if isinstance(a, tuple) else a + (b - a) * t
        return hitos[-1][1]
    return valor


def paso(inicio, fin, desde, hasta, previo=0.08, pasa=0.06):
    """Un gesto con peso (`maquetas.gestos`) como función de la pose."""
    tabla = dict(valores_gesto(inicio, fin, desde, hasta, previo, pasa))
    return lambda f: tabla[min(fin, max(inicio, f))]


def en_accion(primera, segunda):
    """Una función de la pose para cada acción: el corte está entre las dos."""
    return lambda f: (primera if f <= ACCIONES["blindada"][1] else segunda)(f)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Volante: dos vueltas; con la cinta, un respingo.
_VUELTAS = paso(1, 12, 0.0, 720.0, 0.045, 0.025)
_TOQUE = dict(valores_sacude(60, 65, 24))
VOLANTE = en_accion(_VUELTAS, lambda f: _TOQUE.get(f, 0.0))
# La hoja acorazada solo puede abrirse hacia fuera: sin retroceso, y un rebote al final.
HOJA_G = en_accion(paso(14, 24, 0.0, ABIERTA, 0, 0.06), lambda f: 0.0)

# Cápsula: espera delante, coge impulso, sube el umbral y frena bajo los arcos.
_CAPSULA_Y = pista((1, -2.18), (25, -2.18), (27, -2.28), (30, 1.3), (31, 1.24))


def capsula(f):
    y = _CAPSULA_Y(f)
    sube = min(1.0, max(0.0, (y + 0.1) / 0.6))
    return VX, y, S + CR + (UMBRAL - S) * sube


def rueda(f):
    """Giro de la cápsula sobre su eje, según lo que ha avanzado (radianes)."""
    return -(_CAPSULA_Y(f) + 2.18) / CR


# Tablón: 0 colgado, -90 plegado hacia delante. Cae acelerando, rebota y se asienta.
_CAE = {46: -90.0, 47: -84.0, 48: -52.0, 49: 0.0, 50: -17.0, 51: -21.0, 52: -13.0, 53: 0.0}
TABLON_G = en_accion(lambda f: -90.0, lambda f: _CAE.get(f, -90.0 if f < 46 else 0.0))
SALIENTE = paso(56, 60, 0.0, 0.2, 0, 0.2)  # cuánto se adelanta el renglón elegido

# La cinta: de debajo del renglón a la cara de la puerta, por encima del volante.
CINTA_A = (VX, TABLON[1] - 0.27, TABLON[2] - FILAS[ELEGIDO] - 0.05)
CINTA_B = (VX, BISAGRA[1] - 0.16, VZ + 0.52)
CINTA_L = hypot(*suma(CINTA_B, CINTA_A, -1))
LARGO = paso(57, 61, HIDE, 1.0, 0, 0)


class Mirona:
    """La persona de la acera: dónde está, hacia dónde mira y a dónde van sus manos (medidas en su cuerpo)."""

    sitio = staticmethod(en_accion(
        pista((1, (-0.4, -0.6)), (14, (-0.4, -0.6)), (18, (-0.62, -0.68)), (34, (-0.62, -0.68))),
        lambda f: (-0.4, -0.6)))
    bote = staticmethod(pista((1, 0.0), (14, 0.0), (16, 0.07), (18, 0.0), (48, 0.0), (51, 0.13), (53, 0.0)))
    rumbo = staticmethod(en_accion(
        pista((1, 10.0), (2, 10.0), (6, 74.0), (25, 74.0), (31, 112.0), (34, 112.0)),
        pista((35, 10.0), (37, -84.0), (39, -78.0), (48, -78.0), (52, 82.0), (54, 78.0), (68, 78.0))))
    inclina = staticmethod(en_accion(
        pista((1, 0.0), (3, 0.0), (7, 9.0), (13, 9.0), (18, -15.0), (22, -8.0), (25, -8.0), (30, 8.0), (31, 6.0)),
        pista((35, 0.0), (39, -7.0), (48, -7.0), (51, -14.0), (54, -4.0), (56, -4.0), (61, 3.0), (68, 3.0))))
    cabeza = staticmethod(en_accion(
        pista((1, (0, 0, 0)), (6, (0, 0, -14)), (13, (0, 0, -14)), (18, (-8, 0, -14)), (22, (-6, 0, -14)),
              (25, (-6, 0, -14)), (31, (4, 0, -30)), (34, (4, 0, -30))),
        pista((35, (0, 0, 0)), (39, (-20, 0, 10)), (48, (-20, 0, 10)), (53, (-20, 0, -14)), (57, (-20, 0, -14)),
              (62, (2, 0, -14)), (68, (2, 0, -14)))))
    CAIDA = {s: (s * 0.33, -0.08, 0.46) for s in (-1, 1)}
    manos = {
        -1: en_accion(
            pista((1, CAIDA[-1]), (14, CAIDA[-1]), (18, (-0.42, -0.34, 1.02)), (20, (-0.38, -0.34, 0.92)),
                  (25, (-0.38, -0.34, 0.92)), (30, (-0.26, -0.47, 1.0)), (31, (-0.26, -0.46, 0.96))),
            pista((35, CAIDA[-1]), (48, CAIDA[-1]), (51, (-0.5, -0.24, 0.98)), (54, CAIDA[-1]), (56, CAIDA[-1]),
                  (60, (-0.26, -0.46, 1.06)), (62, (-0.26, -0.46, 1.0)))),
        1: en_accion(
            pista((1, CAIDA[1]), (14, CAIDA[1]), (18, (0.42, -0.34, 1.02)), (20, (0.38, -0.34, 0.92)),
                  (25, (0.38, -0.34, 0.92)), (30, CAIDA[1]), (34, CAIDA[1])),
            pista((35, CAIDA[1]), (37, CAIDA[1]), (41, (0.24, -0.4, 1.1)), (43, (0.24, -0.4, 1.04)),
                  (47, (0.24, -0.4, 1.04)), (51, (0.5, -0.24, 0.98)), (54, CAIDA[1]))),
    }

    @classmethod
    def brazo(cls, lado, f):
        """(codo, giro del brazo, giro del antebrazo, estirón) para que la mano llegue a su punto."""
        a, b = (lado * 0.24, -0.02, 0.86), cls.manos[lado](f)
        d = suma(b, a, -1)
        largo = hypot(*d)
        k = max(1.0, largo / (1.995 * HUESO))
        fuera = (lado * 0.6, 0.35, -0.65)
        fuera = suma(fuera, d, -sum(p * q for p, q in zip(fuera, d)) / largo ** 2)
        saca = max(0.0, (k * HUESO) ** 2 - largo ** 2 / 4) ** 0.5 / hypot(*fuera)
        codo = suma(suma(a, d, 0.5), fuera, saca)
        return codo, apunta(suma(codo, a, -1)), apunta(suma(b, codo, -1)), k


def contactos():
    """Avisos: brazos demasiado estirados, y la cápsula contra la hoja que se abre."""
    salida = [f"pose {f} lado {s}: brazo x{Mirona.brazo(s, f)[3]:.2f}"
              for s in (-1, 1) for f in range(1, FIN + 1) if Mirona.brazo(s, f)[3] > 1.2]
    for f in range(1, 35):
        x, y, _ = capsula(f)
        for r in (0.3, 1.0, 1.4, 1.9):
            px, py = suma(BISAGRA, gira((-r, 0), HOJA_G(f)))
            if y < MURO and abs(px - x) < CL + 0.1 and abs(py - y) < CR + 0.1:
                salida.append(f"pose {f}: la hoja toca la cápsula")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        puerta1=(DX - 0.3, MURO - 0.12, 1.55),  # hoja de madera, junto al candado (siempre)
        puerta2=(VX - 0.76, MURO - 0.14, VZ + 0.76),  # el marco de acero, arriba a la izquierda (siempre)
        libro=(DX + 0.38, MURO - 0.24, LIBRO_Z),  # la página en blanco (44-68)
        tablon=(VX - 0.62, TABLON[1] - 0.06, TABLON[2] - FILAS[1]),  # el tablón colgado (53-68)
        blindada=(VX, 1.2, 1.08),  # dentro del hueco, bajo los arcos (22-34)
        registro=(VX, CINTA_B[1] - 0.05, CINTA_B[2]),  # el final de la cinta, en la puerta (61-68)
        foco=(-0.1, MURO, 1.8),  # entre las dos puertas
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
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def temblor(ob, *tramos):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro de reposo, con clave en los bordes de cada acción."""
    reposo = tuple(ob.rotation_euler)
    for tramo in tramos:
        sacude(ob, *tramo)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_fachada(escena):
    """Acera y fachada marfil: hueco para la acorazada, zócalo, pilastras, cornisa con dentículos y farol."""
    cyl(escena, (0, 0, S - 0.006), 2.78, 0.012, PIEDRA, 0.004, n=112)
    for i in range(5):
        y = -2.2 + i * 0.62
        box(escena, (0, y, S + 0.001), (2 * (2.72 ** 2 - y ** 2) ** 0.5, 0.018, 0.004), MARFIL_2, 0.001)
    izq, der, y = VX - HUECO, VX + HUECO, MURO + 0.15
    for a, b, z0, z1 in ((X0, izq, S, ALTO), (der, X1, S, ALTO), (izq, der, VZ + HUECO, ALTO),
                         (izq, der, S, VZ - HUECO)):
        box(escena, ((a + b) / 2, y, (z0 + z1) / 2), (b - a, 0.3, z1 - z0), MARFIL, 0.004)
    for x in (izq + 0.008, der - 0.008):  # forro de acero del hueco
        box(escena, (x, y, VZ), (0.03, 0.31, 2 * HUECO), ACERO_4, 0.004)
    # Llagas de sillería.
    for z in (0.98, 1.6, 2.22):
        box(escena, ((X0 + VX - 1.2) / 2, MURO - 0.002, z), (VX - 1.2 - X0, 0.012, 0.022), MARFIL_2, 0.003)
    for a, b in ((X0, -0.1), (2.36, X1)):
        box(escena, ((a + b) / 2, MURO - 0.02, S + 0.13), (b - a, 0.08, 0.26), PIEDRA, 0.015)
    for x, w in ((X0 + 0.13, 0.26), (-0.47, 0.32), (X1 - 0.11, 0.22)):
        box(escena, (x, MURO - 0.04, 1.9), (w, 0.1, 3.0), MARFIL, 0.018)
        box(escena, (x, MURO - 0.05, 3.33), (w + 0.08, 0.14, 0.12), MARFIL_2, 0.02)
        box(escena, (x, MURO - 0.05, S + 0.16), (w + 0.08, 0.14, 0.32), PIEDRA, 0.02)
    box(escena, ((X0 + X1) / 2, MURO + 0.06, 3.53), (X1 - X0 + 0.12, 0.5, 0.09), MARFIL, 0.025)
    for i in range(10):
        box(escena, (X0 + 0.3 + i * 0.527, MURO - 0.09, 3.455), (0.13, 0.12, 0.07), MARFIL_2, 0.012)
    f = group("Farol", escena, (-0.47, MURO - 0.1, 2.5))
    line(f, [(0, 0, 0.22), (0, -0.16, 0.27), (0, -0.2, 0.16)], 0.018, brass())
    cyl(f, (0, -0.2, 0.13), 0.11, 0.06, ACERO_4, 0.015, n=6, top=0.04)
    cyl(f, (0, -0.2, 0.0), 0.06, 0.2, lit("#fff0cf", 0.9), 0.012, n=6, top=0.09)
    cyl(f, (0, -0.2, -0.11), 0.065, 0.03, ACERO_4, 0.008, n=6)


def hacer_madera(escena):
    """Puerta de madera con cuarterones, bisagras, pomo y felpudo, y el candado que cuelga dentro del marco.
    Devuelve el candado, que se balancea de su gancho."""
    y, z0 = MURO, S + 0.05
    box(escena, (DX, y - 0.14, S + 0.03), (DW + 0.5, 0.42, 0.06), PIEDRA, 0.018)
    for s in (-1, 1):
        box(escena, (DX + s * (DW / 2 + 0.07), y - 0.07, z0 + DH / 2), (0.15, 0.22, DH), TEJA_2, 0.022)
    box(escena, (DX, y - 0.07, z0 + DH + 0.07), (DW + 0.29, 0.22, 0.15), TEJA_2, 0.022)
    box(escena, (DX, y - 0.02, z0 + DH / 2), (DW - 0.02, 0.1, DH - 0.01), TEJA, 0.015)
    for x, z, w, h in ((-0.31, 1.44, 0.5, 0.78), (0.31, 1.44, 0.5, 0.78), (-0.31, 0.5, 0.5, 0.72),
                       (0.31, 0.5, 0.5, 0.72)):
        box(escena, (DX + x, y - 0.075, z0 + z), (w, 0.03, h), TEJA_2, 0.012)
        box(escena, (DX + x, y - 0.09, z0 + z), (w - 0.12, 0.035, h - 0.12), TEJA_3, 0.014)
    for z in (0.3, 1.0, 1.7):
        box(escena, (DX - DW / 2 + 0.08, y - 0.085, z0 + z), (0.2, 0.03, 0.07), brass(), 0.008)
    cyl(escena, (DX + 0.6, y - 0.1, z0 + 0.95), 0.05, 0.07, brass(), 0.012, FRONT, n=24)
    ball(escena, (DX + 0.6, y - 0.16, z0 + 0.95), 0.062, brass(), n=24)
    box(escena, (DX, -0.0, S + 0.015), (1.0, 0.46, 0.03), AZUL_GRIS_2, 0.01)
    # El candado: gancho en el dintel, cadena corta y candado cian.
    line(escena, [(DX, y - 0.12, z0 + DH + 0.0), (DX, y - 0.17, z0 + DH - 0.04)], 0.026, brass())
    g = group("Candado colgado", escena, (DX, y - 0.185, z0 + DH - 0.04))
    for i in range(4):
        ring(g, (0, 0, -0.05 - i * 0.09), 0.045, 0.015, brass(rims), rot=(pi / 2, 0, deg(90 * (i % 2))))
    candado(g, (0, 0, -0.98), 0, 0.6, cuerpo=CIAN)
    return g


def corona(par, y, radio, medida, n, color, desfase=0.0):
    """`n` piezas iguales en círculo, de pie en el plano x-z."""
    for i in range(n):
        a = 2 * pi * i / n + desfase
        if len(medida) == 2:
            cyl(par, (radio * cos(a), y, radio * sin(a)), *medida, color, 0.008, FRONT, n=16)
        else:
            box(par, (radio * cos(a), y, radio * sin(a)), medida, color, 0.014, (0, -a, 0))


def hacer_acorazada(escena):
    """Marco de acero, hoja redonda con cerrojos y volante de latón. La hoja gira en su bisagra, a la derecha."""
    marco = group("Marco de acero", escena, (VX, MURO - 0.05, VZ))
    corona(marco, 0, 1.06, (0.38, 0.14, 0.505), 16, ACERO_2)
    ring(marco, (0, -0.06, 0), 0.93, 0.045, ACERO_3, rot=FRONT)
    corona(marco, -0.075, 1.12, (0.036, 0.03), 12, brass(rims), pi / 12)
    for dz in (-0.42, 0.42):
        cyl(escena, (*BISAGRA, VZ + dz), 0.085, 0.4, ACERO_3, 0.02, n=28)
        cyl(escena, (*BISAGRA, VZ + dz + 0.22), 0.055, 0.05, brass(), 0.012, n=24)
    # Rampa del umbral, por debajo de la hoja.
    box(escena, (VX, MURO - 0.38, S + 0.02), (1.1, 0.66, 0.03), ACERO_3, 0.008, (deg(4.0), 0, 0))

    h = group("Hoja acorazada", escena, (*BISAGRA, VZ))
    graba(h, "rotation_euler", lambda f: (0, 0, deg(HOJA_G(f))))
    g = group("Centro de la hoja", h, (VX - BISAGRA[0], 0, 0))
    cyl(g, Z, VR, 0.18, ACERO, 0.03, FRONT, n=96)
    box(g, (VR - 0.02, 0, 0), (0.16, 0.12, 0.5), ACERO_3, 0.02)
    # Cara de fuera.
    ring(g, (0, -0.09, 0), 0.78, 0.028, ACERO_3, rot=FRONT)
    cyl(g, (0, -0.1, 0), 0.56, 0.05, ACERO_2, 0.018, FRONT, n=72)
    ring(g, (0, -0.125, 0), 0.52, 0.014, brass(), rot=FRONT)
    corona(g, -0.095, 0.67, (0.042, 0.04), 10, brass(rims))
    # Cara de dentro: tapa, cerrojos en estrella y engranaje de latón.
    cyl(g, (0, 0.1, 0), 0.74, 0.06, ACERO_2, 0.018, FRONT, n=72)
    corona(g, 0.15, 0.52, (0.5, 0.075, 0.1), 8, ACERO, pi / 8)
    cyl(g, (0, 0.17, 0), 0.24, 0.07, brass(), 0.02, FRONT, n=40)
    cyl(g, (0, 0.21, 0), 0.09, 0.05, ACERO_4, 0.012, FRONT, n=24)
    # Volante.
    cyl(g, (0, -0.19, 0), 0.075, 0.16, ACERO_4, 0.012, FRONT, n=24)
    v = group("Volante", g, (0, -0.27, 0))
    ring(v, Z, 0.38, 0.042, brass(), rot=FRONT)
    cyl(v, Z, 0.11, 0.09, brass(), 0.02, FRONT, n=32)
    for i in range(3):
        a = pi / 2 + i * 2 * pi / 3
        line(v, [(0.08 * cos(a), 0, 0.08 * sin(a)), (0.38 * cos(a), 0, 0.38 * sin(a))], 0.032, brass())
        ball(v, (0.38 * cos(a), -0.02, 0.38 * sin(a)), 0.07, PAPEL if i == 0 else brass(), n=20)
    graba(v, "rotation_euler", lambda f: (0, deg(VOLANTE(f)), 0))


def hacer_tunel(escena):
    """Cámara oscura tras la puerta, con cuatro arcos de acero. Devuelve los pares (apagado, encendido)."""
    fondo, techo = 2.02, 2.32
    y, largo = (MURO + 0.28 + fondo) / 2, fondo - MURO - 0.28
    box(escena, (VX, fondo, (S + techo) / 2), (1.76, 0.05, techo - S), HONDO, 0.01)
    for s in (-1, 1):
        box(escena, (VX + s * 0.89, y, (S + techo) / 2), (0.05, largo, techo - S), HONDO, 0.01)
    box(escena, (VX, y, techo), (1.8, largo, 0.05), HONDO, 0.01)
    box(escena, (VX, (MURO + fondo) / 2, UMBRAL - 0.03), (1.72, fondo - MURO, 0.06), ACERO_4, 0.01)
    pares = []
    for i in range(4):
        # Cada arco se corre un poco a la derecha: así, desde la cámara, se ven concéntricos.
        r, yy = 0.79 - i * 0.12, MURO + 0.42 + i * 0.25
        recorrido = [(-r, yy, UMBRAL), *((-r * cos(pi * k / 16), yy, VZ + r * sin(pi * k / 16)) for k in range(17)),
                     (r, yy, UMBRAL)]
        par = []
        for nombre, grueso, color in (("Arco apagado", 0.025, ACERO_3), ("Arco encendido", 0.031, lit("#c4ecf6", 1.3))):
            a = group(nombre, escena, (VX + i * 0.072, 0, 0))
            line(a, recorrido, grueso, color)
            par.append(a)
        pares.append(par)
    return pares


def hacer_capsula(escena):
    """Cápsula de acero lisa y cerrada, con dos aros cian; el origen, en su eje."""
    ve = group("Cápsula", escena)
    g = group("Rodando", ve)
    acostada = (0, pi / 2, 0)
    cyl(g, Z, CR, 2 * CL - 0.3, ACERO, 0.01, acostada, n=48)
    for s in (-1, 1):
        cyl(g, (s * (CL - 0.13), 0, 0), CR * 0.98, 0.16, ACERO, 0.05, acostada, n=48)
        cyl(g, (s * (CL - 0.03), 0, 0), CR * 0.6, 0.06, ACERO_3, 0.015, acostada, n=32)
        cyl(g, (s * 0.17, 0, 0), CR + 0.012, 0.05, lit(CIAN, 0.3), 0.008, acostada, n=48)
        box(g, (0, 0, s * (CR + 0.002)), (0.2, 0.09, 0.03), ACERO_4, 0.01)  # cierres: dejan ver que rueda
    graba(g, "location", capsula)
    graba(g, "rotation_euler", lambda f: (rueda(f), 0, 0))
    visible(ve, ACCIONES["blindada"])


def hacer_libro(escena):
    """Repisa y libro de normas. La tapa gira en el lomo; al abrirse, el libro se centra sobre la puerta."""
    w, h = PAGINA
    y = MURO - 0.12
    box(escena, (DX, y - 0.04, LIBRO_Z - h / 2 - 0.055), (1.72, 0.3, 0.05), TEJA_2, 0.014)
    for s in (-1, 1):
        box(escena, (DX + s * 0.62, y + 0.02, LIBRO_Z - h / 2 - 0.12), (0.06, 0.18, 0.1), brass(), 0.012)
    g = group("Libro", escena)
    corre = paso(36, 42, DX - w / 2, float(DX), 0.0, 0.0)
    corre = en_accion(lambda f: DX - w / 2, corre)
    graba(g, "location", lambda f: (corre(f), y, LIBRO_Z))
    # Mitad derecha: contratapa y taco de hojas, con la página en blanco delante.
    box(g, (w / 2, 0.02, 0), (w + 0.02, 0.035, h + 0.05), AZUL_GRIS, 0.014)
    box(g, (w / 2 - 0.01, -0.035, 0), (w - 0.05, 0.08, h - 0.03), MARFIL_2, 0.012)
    box(g, (w / 2 - 0.01, -0.08, 0), (w - 0.06, 0.014, h - 0.05), PAPEL, 0.004)
    cyl(g, (0, -0.02, 0), 0.045, h + 0.05, AZUL_GRIS_2, 0.012, n=24)
    # Tapa: por fuera, un marco de latón; por dentro, una página con renglones.
    t = group("Tapa", g, (0, -0.055, 0))
    box(t, (w / 2, -0.055, 0), (w + 0.02, 0.035, h + 0.05), AZUL_GRIS, 0.014)
    ring(t, (w / 2, -0.078, 0.06), 0.13, 0.022, brass(), rot=FRONT)
    for dz in (-0.31, 0.31):
        box(t, (w / 2, -0.076, dz), (w - 0.16, 0.012, 0.03), brass(), 0.004)
    box(t, (w / 2 - 0.01, -0.03, 0), (w - 0.05, 0.02, h - 0.03), PAPEL, 0.005)
    for i, largo in enumerate((0.5, 0.42, 0.5, 0.34, 0.48)):
        box(t, (w / 2 - 0.02, -0.016, 0.26 - i * 0.13), (largo, 0.012, 0.045), TINTA, 0.005)
    abre = en_accion(lambda f: 0.0, paso(36, 43, 0.0, -180.0, 0, 0))
    graba(t, "rotation_euler", lambda f: (0, 0, deg(abre(f))))
    # Contorno de trazos ámbar: lo que no está. Se dibuja en cuatro tandas.
    a, b = w / 2 - 0.13, h / 2 - 0.13
    lados = (((-a, b), (a, b), 4), ((a, b), (a, -b), 4), ((a, -b), (-a, -b), 4), ((-a, -b), (-a, b), 4))
    for (p, q, n), inicio in zip(lados, cadena(4, 41, 1)):
        trazo = group("Trazos", g, (w / 2 - 0.01, -0.095, 0))
        for i in range(n):
            x, z = suma(p, suma(q, p, -1), (i + 0.5) / n)
            medida = (0.1, 0.02, 0.034) if p[1] == q[1] else (0.034, 0.02, 0.1)
            box(trazo, (x, 0, z), medida, lit(amber, 0.6), 0.008)
        visible(trazo, (inicio, FIN))


def hacer_tablon(escena):
    """Tablón de corcho con marco, plegado hacia delante; cuatro renglones, uno de ellos móvil y con dos luces."""
    x, y, z = TABLON
    for s in (-1, 1):
        cyl(escena, (x + s * 0.7, y, z), 0.036, 0.26, brass(), 0.01, (0, pi / 2, 0), n=20)
        box(escena, (x + s * 0.7, y + 0.09, z), (0.1, 0.14, 0.08), ACERO_3, 0.012)
    g = group("Tablón", escena, TABLON)
    graba(g, "rotation_euler", lambda f: (deg(TABLON_G(f)), 0, 0))
    m = -TABLON_H / 2
    box(g, (0, 0, m), (TABLON_W, 0.06, TABLON_H), AZUL_GRIS_2, 0.022)
    box(g, (0, -0.03, m), (TABLON_W - 0.1, 0.02, TABLON_H - 0.1), PAPEL, 0.006)
    for i, dz in enumerate(FILAS):
        r = group("Renglón", g, (0, -0.045, -dz))
        colores = (AZUL_GRIS,) if i != ELEGIDO else (AZUL_GRIS, lit(CIAN, 0.8))
        partes = []
        for color in colores:
            p = group("Luz", r)
            box(p, (0.1, -0.015, 0), (1.5, 0.05, 0.12), color, 0.02)
            cyl(p, (-0.82, -0.015, 0), 0.062, 0.05, color, 0.012, FRONT, n=28)
            partes.append(p)
        if i == ELEGIDO:
            graba(r, "location", lambda f, dz=dz: (0, -0.045 - SALIENTE(f), -dz))
            visible(partes[0], (1, 56))
            visible(partes[1], (57, FIN))


def hacer_cinta(escena):
    """Cinta cian que baja del renglón a la puerta, con muescas y un sello redondo en la punta."""
    cae = suma(CINTA_B, CINTA_A, -1)
    ve = group("Cinta", escena, CINTA_A, apunta(cae))
    tira = group("Tira", ve)
    box(tira, (0, 0, -0.5), (0.3, 0.02, 1.0), lit(CIAN, 0.5), 0.006)
    for s in (-1, 1):
        box(tira, (s * 0.13, -0.012, -0.5), (0.025, 0.012, 1.0), PAPEL, 0.003)
    graba(tira, "scale", lambda f: (1, 1, CINTA_L * LARGO(f)) if f > 57 else (HIDE,) * 3)
    sello = group("Punta", ve)
    luz = group("Sello", sello)
    cyl(luz, (0, -0.02, 0), 0.19, 0.06, lit(CIAN, 0.7), 0.016, FRONT, n=48)
    ring(luz, (0, -0.052, 0), 0.14, 0.018, PAPEL, rot=FRONT)
    ball(luz, (0, -0.052, 0), (0.055, 0.02, 0.055), PAPEL, n=20)
    graba(sello, "location", lambda f: (0, 0, -CINTA_L * LARGO(f)))
    visible(luz, (58, FIN))


def hacer_persona(escena):
    """La persona de la acera, de pie, con chaleco verde salvia y bandolera."""
    g = group("Persona", escena)
    graba(g, "location", lambda f: (*Mirona.sitio(f), S + Mirona.bote(f)))
    graba(g, "rotation_euler", lambda f: (0, 0, deg(Mirona.rumbo(f))))
    c = group("Cuerpo", g, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    t = group("Torso", c, (0, 0, 0.46))
    graba(t, "rotation_euler", lambda f: (deg(Mirona.inclina(f)), 0, 0))
    q = group("Medidas del cuerpo", t, (0, 0, -0.46))
    cyl(q, (0, 0, 0.68), 0.22, 0.46, SALVIA, 0.08, top=0.18)
    cyl(q, (0, 0, 0.94), 0.08, 0.1, PIEL)
    ring(q, (0, 0, 0.905), 0.1, 0.026, PAPEL)
    line(q, [(-0.17, -0.1, 0.88), (0.0, -0.215, 0.7), (0.2, -0.14, 0.5)], 0.02, TEJA_2)
    box(q, (0.24, -0.02, 0.44), (0.09, 0.24, 0.18), TEJA_2, 0.03)
    n = group("Cabeza", q, (0, 0, 0.98))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in Mirona.cabeza(f)))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        a = group("Brazo", q, (s * 0.24, -0.02, 0.86))
        ball(a, Z, 0.078, PAPEL)
        cyl(a, (0, 0, -HUESO / 2), 0.062, HUESO, PAPEL, 0.012, top=0.072)
        b = group("Antebrazo", q)
        ball(b, Z, 0.063, PAPEL)
        cyl(b, (0, 0, -0.1), 0.054, 0.2, PAPEL, 0.012, top=0.062)
        ball(b, (0, 0, -HUESO), 0.066, PIEL)
        graba(a, "rotation_euler", lambda f, s=s: Mirona.brazo(s, f)[1])
        graba(b, "location", lambda f, s=s: Mirona.brazo(s, f)[0])
        graba(b, "rotation_euler", lambda f, s=s: Mirona.brazo(s, f)[2])
        for hueso in (a, b):
            graba(hueso, "scale", lambda f, s=s: (1, 1, Mirona.brazo(s, f)[3]))


def hacer_planta(escena, x, y, talla):
    m = group("Planta", escena, (x, y, S), Z, talla)
    box(m, (0, 0, 0.2), (0.42, 0.42, 0.4), AZUL_GRIS_2, 0.03)
    box(m, (0, 0, 0.38), (0.48, 0.48, 0.06), AZUL_GRIS, 0.015)
    mata = group("Mata", m, (0, 0, 0.4))
    for i, (giro, incl, alto) in enumerate(((0, 4, 0.8), (70, 20, 0.62), (140, 17, 0.68), (215, 21, 0.58),
                                            (290, 18, 0.66))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.016, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.05, 0.13, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_fachada(escena)
    colgado = hacer_madera(escena)
    hacer_acorazada(escena)
    pares = hacer_tunel(escena)
    hacer_capsula(escena)
    hacer_libro(escena)
    hacer_tablon(escena)
    hacer_cinta(escena)
    hacer_persona(escena)
    mata = hacer_planta(escena, -2.42, -0.12, 0.95)

    # Los arcos se encienden de fuera a dentro, y se quedan así hasta el corte.
    ultima = ACCIONES["blindada"][1]
    for (apagado, encendido), f in zip(pares, cadena(4, 19, 1)):
        visible(apagado, (1, f - 1), (ultima + 1, FIN))
        visible(encendido, (f, ultima))
    # Reacciones: el candado y la planta con el golpe de la puerta y con la caída del tablón.
    temblor(colgado, (18, 24, (0, 16, 0)), (49, 54, (0, 16, 0)))
    temblor(mata, (18, 24, (4, 8, 0)), (49, 54, (4, 8, 0)))
    return dict(ACCIONES)
