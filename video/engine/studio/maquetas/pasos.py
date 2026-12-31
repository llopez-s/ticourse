"""Tres comprobaciones en orden: un camino turquesa que cruza tres arcos, cada uno con su mecanismo encima.

El primero, calabaza, lleva una garita con una campana: ¿responde alguien? El segundo, frambuesa, un espejo de retrato y
un tótem con dos huecos, llave y móvil: ¿sabe quién es? El tercero, añil, una verja y un cartel de fichas: ¿la deja
llegar? La persona de Informática los recorre y un compañero lo sigue desde un lado. En la clave de cada arco, una, dos
o tres cuentas de latón dicen el orden. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  recorre    1 tira de la cuerda, la campana se balancea, una mano saluda desde la garita, sube la primera bandera
               y ella cruza hasta el tótem                                                       reposo 21-23
            23 encaja la llave (28) y el móvil (33); el espejo gira y enseña su retrato; segunda bandera; cruza
                                                                                                 reposo 43-45
            45 una ficha del cartel da la vuelta a menta (51), la verja se abre, tercera bandera; cruza y alza el
               brazo                                                                             reposo 65-66
  atasca    67 (corte: dos banderas, verja cerrada) empuja la verja (73), no cede y rebota       reposo 78-79
            79 una lupa enorme baja hasta el cartel, donde falta una ficha                       reposo 88-90
            90 señala el hueco; la lupa se acerca y un marco coral lo rodea                      reposo 98-100

La escena está girada `ESC` grados: en sus coordenadas, la cámara mira de frente y el camino va a 45 grados.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, sacude, valores_gesto
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (7.0, 1.4, 6, 17)
ACCIONES = dict(recorre=[1, 66], atasca=[67, 100])
# La cuerda abajo y la campana a cada lado, el saludo, llave y móvil en el aire, el espejo y la verja pasados de largo,
# el brazo en alto, el empujón y el rebote, la lupa al bajar y la lupa pasada de grande.
EXTREMOS = [8, 11, 16, 26, 31, 38, 40, 48, 54, 58, 63, 70, 73, 75, 82, 85, 94, 95]
LATE_ANCHORS = {"persona": 43, "atasca": 67}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "arco1": (-1.396, -1.6677, 1.855),  # la clave del primer arco (siempre)
    "arco2": (-0.1945, -0.184, 1.855),  # la clave del segundo (siempre)
    "arco3": (1.007, 1.2997, 1.855),  # la clave del tercero (siempre)
    "cartel": (1.5223, 1.3968, 2.335),  # la ficha de abajo a la derecha del cartel (siempre)
    "persona": (0.6861, 0.9034, 1.458),  # su cabeza, ante el tercer arco (43-54 y 78-100)
    "recorre": (-0.0435, -0.0649, 2.655),  # el espejo de retrato (siempre; con el retrato, desde 41)
    "atasca": (1.1643, 1.3591, 2.695),  # el hueco del cartel (67-100); en `recorre`, la ficha que da la vuelta
    "foco": (0.0, 0.0, 1.55),
}

S = 0.36  # suelo crema, sobre la tapa de la peana
P = S + 0.034  # el camino
FIN = ACCIONES["atasca"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"
RUMBO = 45.0

CREMA, CREMA_2, MARFIL = "#efe3cb", "#dccba6", "#f7efdc"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#2a9d95", "#5cc0b6", "#1d766f"
CALABAZA, CALABAZA_2, CALABAZA_3 = "#e08a3c", "#eda662", "#b0632a"
FRAMBUESA, FRAMBUESA_2, FRAMBUESA_3 = "#b8476b", "#d06f8d", "#8a2f4d"
ANIL, ANIL_2, ANIL_3 = "#3d4f9f", "#6475c0", "#2a3878"
OCRE, OCRE_2, CAMISA, CASTANO, PIEL = "#c98f3a", "#a8722a", "#f3ead6", "#5a3425", "#e0a67c"
GRAFITO, AMBAR, HOJA, HOJA_2, TRONCO, ROBLE = "#4a4f5c", "#f0a73c", "#5f9c7b", "#83b596", "#8a5c3a", "#b98654"
AZUL_GRIS, LUZ = "#7d90ab", "#ffdf9a"

A1, A2, A3 = (-1.4, -1.35), (-0.05, 0.0), (1.3, 1.35)
LUZ_ARCO, PILAR, FONDO, IMPOSTA = 0.385, 0.25, 0.36, 1.3  # media anchura del hueco, ancho, grueso y arranque del arco
CIMA = IMPOSTA + LUZ_ARCO + PILAR + 0.06


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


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
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def trayecto(*filas):
    """Como `pista`, para andar: cada fila es (pose, punto, *pasos previos) y el paso es casi constante."""
    def valor(f):
        if f <= filas[0][0]:
            return filas[0][1]
        for a, b in zip(filas, filas[1:]):
            if a[0] < f < b[0]:
                pts = [a[1], *b[2:], b[1]]
                tramos = [hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(pts, pts[1:])]
                t = (f - a[0]) / (b[0] - a[0])
                falta = sum(tramos) * (0.45 * t + 0.55 * suave(t))
                for p, q, largo in zip(pts, pts[1:], tramos):
                    if falta <= largo:
                        return mezcla(p, q, falta / largo) if largo else q
                    falta -= largo
                return b[1]
            if f == b[0]:
                return b[1]
        return filas[-1][1]
    return valor


def en_arco(a, u, v=0.0):
    """Punto a `u` del arco siguiendo el camino y a `v` hacia su izquierda."""
    return suma(a, gira((u, v), RUMBO))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Campana, cuerda y garita del primer arco.
CAMPANA, PALANCA = (A1[0] - 0.8, A1[1] - 0.12, 2.42), 0.3
CUERDA = 1.02
BADAJO = pista((1, 0.0), (4, 0.0), (5, -6.0), (8, 32.0), (11, -28.0), (14, 21.0), (17, -13.0), (19, 6.0), (21, 0.0))


def punta(f):
    """El extremo de la palanca, de donde cuelga la cuerda."""
    a = deg(BADAJO(f))
    return CAMPANA[0] + PALANCA * cos(a), CAMPANA[1], CAMPANA[2] - PALANCA * sin(a)


def _tirador(f):
    return suma(punta(f), (0, -0.05, -CUERDA))


POSTIGO = pista((9, 0.0), *valores_gesto(9, 14, 0.0, 122.0, 0.04, 0.1))
MANO_K = pista((10, HIDE), (11, 0.35), (14, 1.12), (15, 1.0))
MANO_Y = pista((10, 0.0), (14, -0.17))
SALUDO = pista((13, 0.0), (14, -26.0), (16, 26.0), (18, -24.0), (20, 12.0), (21, 8.0), (37, 8.0), (39, -22.0),
               (41, 24.0), (43, 8.0), (57, 8.0), (59, -24.0), (61, 24.0), (63, -16.0), (65, 8.0), (73, 8.0),
               (75, -14.0), (77, 8.0), (91, 8.0), (93, -20.0), (96, 8.0))

# Tótem, llave, móvil y espejo del segundo arco. La persona saca los dos del chaleco y los encaja con la mano derecha.
TOTEM, TOTEM_G = (A2[0] + 0.42, A2[1] - 0.68), -14.0
S0, S2, S3 = (A1[0] - 0.17, A1[1] - 0.6), (A2[0] - 0.17, A2[1] - 0.93), en_arco(A3, -0.74)
S4 = (A3[0] + 0.86, A3[1] + 0.12)


def en_totem(x, y, z):
    return (*suma(TOTEM, gira((x, y), TOTEM_G)), z)


HUECO_L, HUECO_M = en_totem(0, -0.095, 1.4), en_totem(0, -0.095, 0.93)
SACA_L, SACA_M = (S2[0] + 0.24, S2[1] - 0.26, 1.02), (S2[0] + 0.3, S2[1] + 0.03, 1.0)
LLAVE = pista((23, SACA_L), (25, SACA_L), (27, suma(HUECO_L, (-0.05, -0.17, 0.04))), (28, HUECO_L))
MOVIL = pista((23, SACA_M), (30, SACA_M), (32, suma(HUECO_M, (-0.05, -0.17, 0.03))), (33, HUECO_M))
SALE_K = pista((23, HIDE), (24, 0.5), (25, 1.0))
AGARRA_L, AGARRA_M = (-0.06, -0.045, -0.12), (-0.125, -0.05, -0.03)
ESPEJO = pista((33, 0.0), *valores_gesto(33, 41, 0.0, 180.0, 0.1, 0.12), (44, 180.0))

# Verja y cartel del tercero.
VERJA = pista((50, 0.0), *valores_gesto(50, 58, 0.0, 104.0, 0.05, 0.08), (66, 104.0), (67, 0.0), (72, 0.0), (73, 8.0),
              (74, -4.0), (75, 5.0), (76, -2.5), (77, 1.2), (78, 0.0))
CARTEL = (A3[0], A3[1] - 0.02, CIMA + 0.52)
FICHAS = [(x * 0.355, z * 0.18) for z in (1, -1) for x in (-1, 0, 1)]
BUENA = 1  # la de arriba en el centro: la que da la vuelta, y la que falta en `atasca`
VUELTA = pista((46, 0.0), *valores_gesto(46, 53, 0.0, 180.0, 0.1, 0.12), (66, 180.0))
HUECO = (CARTEL[0] + FICHAS[BUENA][0], CARTEL[1] - 0.1, CARTEL[2] + FICHAS[BUENA][1])
LUPA_ANTE = (HUECO[0], HUECO[1] - 0.17, HUECO[2])
LUPA = pista((79, suma(LUPA_ANTE, (0.95, -0.1, 0.33))), (81, suma(LUPA_ANTE, (0.98, -0.1, 0.36))),
             (85, suma(LUPA_ANTE, (-0.08, 0, -0.07))), (87, LUPA_ANTE))
LUPA_K = pista((78, HIDE), (80, 0.45), (85, 1.0), (91, 1.0), (92, 0.92), (95, 1.24), (97, 1.14))
LUPA_G = pista((79, 40.0), (85, -8.0), (87, 0.0), (91, 0.0), (95, 9.0), (97, 5.0))
MARCO_K = pista((91, HIDE), (94, 1.35), (96, 0.94), (97, 1.0))

# Banderas: (altura final, pose de salida, pose de llegada).
BANDERAS = ((2.74, 11, 18), (2.74, 34, 41), (3.0, 53, 60))


# Personas --------------------------------------------------------------------------------------------

E = 0.95
HOMBRO, BRAZO = (0.235, -0.02, 0.86), 0.43
CAIDA = {s: (s * 0.3, -0.07, 0.45) for s in (-1, 1)}


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Una mano va a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose)."""

    def __init__(self, piso, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.piso, self.cuerpo, self.anda, self.manos = piso, cuerpo, anda, manos
        self.rumbo, self.sube, self.cabeza = pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 30 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return self.piso + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / E, dy / E, (p[2] - self.suelo(f)) / E

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        filas = self.manos[lado]
        a = b = filas[0] if f < filas[0][0] else filas[-1]
        for p, q in zip(filas, filas[1:]):
            if p[0] <= f < q[0]:
                a, b = p, q
                break

        def sitio(fila):
            return self.al_cuerpo(fila[2](f), f) if fila[1] == "e" else fila[2]
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.62 * BRAZO / hypot(*d))  # entre dos gestos, el brazo no se encoge
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def _llave(f):
    return suma(LLAVE(f), AGARRA_L)


def _movil(f):
    return suma(MOVIL(f), AGARRA_M)


def _movil_izq(f):
    return suma(MOVIL(f), (-0.06, 0.09, -0.08))


def _reja(lado):
    return lambda f: (*en_arco(A3, -0.05 + 0.3 * sin(deg(VERJA(f))), -lado * 0.17), 1.16)


EMPUJA = en_arco(A3, -0.43, 0.03)
INFORMATICA = Guion(
    P,
    cuerpo=trayecto(
        (1, S0), (12, S0), (20, S2, en_arco(A1, -0.3, -0.07), en_arco(A1, 0.35, -0.05)), (35, S2),
        (42, S3, en_arco(A2, -0.42, 0.0), en_arco(A2, 0.3, 0.0)), (55, S3),
        (62, S4, en_arco(A3, -0.3), en_arco(A3, 0.62)), (66, S4),
        (67, S3), (68, S3), (70, en_arco(A3, -0.96)), (73, EMPUJA), (74, EMPUJA), (76, en_arco(A3, -1.0)), (78, S3)),
    # 135 es de cara al arco; 0, de cara a la cámara.
    rumbo=((1, 215), (4, 186), (9, 186), (12, 135), (17, 135), (20, 62), (23, 62), (25, 112), (33, 112), (36, 150),
           (38, 135), (40, 135), (42, 62), (45, 62), (47, 112), (52, 112), (55, 135), (59, 135), (62, -6), (66, -6),
           (67, 135), (76, 135), (79, 135), (82, 82), (100, 82)),
    sube=((1, 0.0), (4, 0.0), (5, 0.05), (8, -0.06), (10, 0.0), (45, 0.0), (47, -0.04), (49, 0.03), (51, 0.0),
          (61, 0.0), (62, -0.05), (63, 0.12), (65, 0.0), (72, 0.0), (73, -0.04), (75, 0.09), (77, 0.0), (90, 0.0),
          (91, -0.05), (94, 0.05), (96, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (-6, 0, 40)), (4, (-26, 0, 0)), (8, (10, 0, 0)), (11, (-24, 0, -10)), (15, (0, 0, 0)),
            (20, (-4, 6, -34)), (23, (-4, 6, -34)), (25, (10, 0, 0)), (28, (-6, 0, 0)), (30, (12, 0, 0)),
            (33, (4, 0, 0)), (35, (-24, 0, 24)), (38, (0, 0, 0)), (42, (-4, 6, -34)), (45, (-4, 6, -34)),
            (48, (-28, 0, 30)), (52, (-28, 0, 30)), (56, (0, 0, 0)), (62, (-8, 0, 0)), (66, (-8, -7, 0)),
            (67, (0, 0, 0)), (70, (-10, 0, 0)), (73, (16, 0, 0)), (75, (-18, 0, 0)), (78, (4, 0, -40)),
            (79, (4, 0, -40)), (84, (-28, 0, 24)), (91, (-28, 0, 24)), (95, (-20, 10, -14)), (100, (-20, 10, -14))),
    anda=((12, 20), (35, 42), (55, 62), (74, 78)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (4, "c", (-0.4, -0.1, 0.56)), (10, "c", CAIDA[-1]), (23, "c", CAIDA[-1]),
             (25, "e", _llave), (28, "e", _llave), (30, "e", _movil), (33, "e", _movil), (36, "c", CAIDA[-1]),
             (60, "c", CAIDA[-1]), (62, "c", (-0.42, -0.2, 0.55)), (66, "c", (-0.34, -0.2, 0.55)),
             (67, "c", CAIDA[-1]), (70, "c", (-0.3, -0.24, 0.92)), (73, "e", _reja(-1)),
             (75, "c", (-0.6, -0.22, 1.12)), (78, "c", CAIDA[-1]), (90, "c", CAIDA[-1]), (91, "c", (-0.34, 0.08, 0.5)),
             (94, "c", (-0.36, -0.32, 1.3)), (96, "c", (-0.32, -0.32, 1.24)), (100, "c", (-0.32, -0.32, 1.24))),
        1: ((1, "c", CAIDA[1]), (4, "e", _tirador), (9, "e", _tirador), (12, "c", CAIDA[1]), (23, "c", CAIDA[1]),
            (25, "e", _movil_izq), (30, "e", _movil_izq), (32, "c", CAIDA[1]), (60, "c", CAIDA[1]),
            (61, "c", (0.36, -0.05, 0.5)), (63, "c", (0.42, -0.14, 1.42)), (65, "c", (0.36, -0.14, 1.36)),
            (66, "c", (0.36, -0.14, 1.36)), (67, "c", CAIDA[1]), (70, "c", (0.3, -0.24, 0.92)), (73, "e", _reja(1)),
            (75, "c", (0.6, -0.22, 1.12)), (78, "c", CAIDA[1]), (91, "c", CAIDA[1]), (95, "c", (0.4, -0.16, 0.6)),
            (100, "c", (0.4, -0.16, 0.6))),
    },
)

SITIO_C = (1.9, -1.95)
_ARRIBA, _ALTA, _LIBRE = (0.43, 0.06, 1.44), (0.42, 0.05, 1.36), (0.3, -0.12, 0.46)
COMPANERO = Guion(
    S + 0.006,
    cuerpo=lambda f: SITIO_C,
    rumbo=((1, -36), (33, -36), (38, -46), (50, -46), (55, -64), (66, -64), (67, -100), (89, -100), (94, -44),
           (100, -44)),
    sube=((1, 0.0), (15, 0.0), (17, 0.13), (19, 0.0), (39, 0.0), (41, 0.13), (43, 0.0), (58, 0.0), (60, 0.14),
          (62, 0.0), (73, 0.0), (75, 0.06), (77, 0.0)),
    cabeza=((1, (0, 0, -18)), (5, (-6, 0, -18)), (12, (-10, 0, -24)), (20, (-4, 0, -14)), (23, (-4, 0, -14)),
            (26, (4, 0, -30)), (34, (-14, 0, -36)), (43, (-6, 0, -30)), (45, (-6, 0, -30)), (48, (-16, 0, -34)),
            (64, (-10, 0, -20)), (66, (-10, 0, -20)), (67, (-6, 0, -24)), (74, (6, 0, -24)), (77, (0, 0, -24)),
            (84, (-20, 0, -34)), (90, (-20, 0, -34)), (95, (4, -12, 26)), (100, (4, -12, 26))),
    anda=(),
    manos={
        1: ((1, "c", _LIBRE), (14, "c", _LIBRE), (18, "c", _ARRIBA), (21, "c", _ALTA), (23, "c", _ALTA),
            (27, "c", _LIBRE), (38, "c", _LIBRE), (41, "c", _ARRIBA), (43, "c", _ALTA), (45, "c", _ALTA),
            (49, "c", _LIBRE), (57, "c", _LIBRE), (61, "c", _ARRIBA), (64, "c", _ALTA), (66, "c", _ALTA),
            (67, "c", _LIBRE), (91, "c", _LIBRE), (95, "c", (0.27, 0.02, 1.34)), (97, "c", (0.265, 0.02, 1.29)),
            (100, "c", (0.265, 0.02, 1.29))),
        -1: ((1, "c", (-0.2, -0.33, 0.62)), (100, "c", (-0.2, -0.33, 0.62))),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        arco1=(*en_arco(A1, -FONDO / 2 - 0.05), CIMA - 0.14),
        arco2=(*en_arco(A2, -FONDO / 2 - 0.05), CIMA - 0.14),
        arco3=(*en_arco(A3, -FONDO / 2 - 0.05), CIMA - 0.14),
        cartel=(CARTEL[0] + 0.36, CARTEL[1] - 0.1, CARTEL[2] - 0.18),
        persona=(*S3, P + 1.12 * E),
        recorre=(A2[0], A2[1] - 0.06, CIMA + 0.66),
        atasca=HUECO,
        foco=(0.0, 0.0, 1.55),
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


def crece(ob, talla):
    graba(ob, "scale", lambda f: (talla(f),) * 3)


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_camino(e):
    """Suelo crema con dos cercos y el camino turquesa: losas, bordillos y flechas en relieve."""
    cyl(e, (0, 0, S - 0.006), 2.84, 0.012, CREMA, 0.004, n=112)
    ring(e, (0, 0, S + 0.001), 2.62, 0.009, CREMA_2)
    c = group("Camino", e, (A2[0], A2[1], S), (0, 0, deg(RUMBO)))
    box(c, (0, 0, 0.01), (5.36, 1.3, 0.04), TURQUESA_3, 0.012)
    for i in range(9):
        box(c, (-2.36 + i * 0.59, 0, 0.018), (0.57, 1.12, 0.032), TURQUESA if i % 2 else "#33a89f", 0.01)
    for s in (-1, 1):
        box(c, (0, s * 0.615, 0.03), (5.3, 0.075, 0.06), TURQUESA_2, 0.018)
    for x in (-0.98, 0.93):  # flechas del suelo
        for d in (0.0, 0.17):
            for s in (-1, 1):
                box(c, (x + d, s * 0.085, 0.036), (0.24, 0.065, 0.014 + 0.002 * s), TURQUESA_2, 0.004,
                    (0, 0, deg(-45 * s)))


def hacer_arco(e, sitio, color, claro, oscuro, cuentas):
    """Arco de dovelas a través del camino, con zócalos, impostas y clave. En la clave, tantas cuentas como su orden."""
    g = group("Arco", e, (*sitio, 0), (0, 0, deg(RUMBO)))
    eje, r = LUZ_ARCO + PILAR / 2, LUZ_ARCO + PILAR / 2
    for s in (-1, 1):
        box(g, (0, s * eje, S + 0.09), (FONDO + 0.1, PILAR + 0.08, 0.2), oscuro, 0.025)
        box(g, (0, s * eje, (S + IMPOSTA) / 2), (FONDO, PILAR, IMPOSTA - S), color, 0.022)
        box(g, (0, s * eje, IMPOSTA - 0.03), (FONDO + 0.07, PILAR + 0.06, 0.085), claro, 0.02)
        for z in (0.68, 0.98):  # juntas de sillería
            box(g, (0, s * eje, z), (FONDO + 0.012, PILAR + 0.012, 0.018), oscuro, 0.004)
    n = 9
    for i in range(n):
        if i == n // 2:
            continue
        a = pi * (i + 0.5) / n
        box(g, (0, r * cos(a), IMPOSTA + 0.012 + r * sin(a)), (FONDO - 0.012 * (i % 2), pi * r / n + 0.05, PILAR),
            (color, claro)[i % 2], 0.018, (a - pi / 2, 0, 0))
    box(g, (0, 0, CIMA - 0.15), (FONDO + 0.08, 0.26, 0.34), oscuro, 0.028)
    for i in range(cuentas):
        ball(g, (-FONDO / 2 - 0.045, (i - (cuentas - 1) / 2) * 0.076, CIMA - 0.15), 0.036, brass(), n=18)
    cyl(g, (0, 0, CIMA + 0.03), 0.15, 0.1, brass(), 0.018, n=36)
    return g


def hacer_garita(e):
    """Garita con ventanita y postigo, sobre el primer arco. Devuelve el postigo y la mano que saluda."""
    g = group("Garita", e, (*A1, CIMA + 0.06))
    box(g, (0, 0, 0.03), (0.92, 0.56, 0.07), CALABAZA_3, 0.018)
    box(g, (0, 0, 0.37), (0.8, 0.46, 0.64), MARFIL, 0.03)
    for s in (-1, 1):
        box(g, (s * 0.385, -0.215, 0.37), (0.07, 0.07, 0.625), CALABAZA, 0.014)
        box(g, (s * 0.235, 0, 0.8), (0.64, 0.6 + 0.004 * s, 0.065), CALABAZA_3, 0.018, (0, deg(s * 34), 0))
        for k in range(3):  # tejas
            box(g, (s * (0.1 + 0.155 * k), -0.29, 0.918 - 0.105 * k), (0.13, 0.05, 0.095), CALABAZA_2, 0.014,
                (0, deg(s * 34), 0))
    for w, alto in ((0.46, 0.77), (0.24, 0.85)):  # hastial, por debajo del tejado
        box(g, (0, 0, alto - 0.12), (w, 0.44 - w / 50, 0.24), MARFIL, 0.012)
    box(g, (0, 0, 0.985), (0.1, 0.63, 0.07), brass(), 0.018)
    # Ventana: marco, luz de dentro y repisa.
    box(g, (0, -0.236, 0.37), (0.56, 0.03, 0.5), CALABAZA_3, 0.01)
    box(g, (0, -0.25, 0.37), (0.47, 0.016, 0.41), lit(LUZ, 0.8), 0.005)
    box(g, (0, -0.29, 0.105), (0.62, 0.13, 0.045), ROBLE, 0.012)
    h = group("Postigo", g, (0.275, -0.275, 0.37))
    box(h, (-0.27, 0, 0), (0.54, 0.035, 0.48), CALABAZA, 0.012)
    for z in (-0.13, 0.0, 0.13):
        box(h, (-0.27, -0.022, z), (0.42, 0.016, 0.07), CALABAZA_2, 0.006)
    box(h, (-0.27, 0.021, 0), (0.42, 0.012, 0.36), CREMA_2, 0.004)
    ball(h, (-0.49, -0.035, 0), 0.03, brass(), n=16)
    for z in (-0.16, 0.16):
        cyl(h, (0, 0, z), 0.022, 0.09, brass(), 0.005, n=14)
    m = group("Mano que saluda", g, (0, -0.25, 0.14))
    cyl(m, (0, 0, 0.1), 0.066, 0.2, CELESTE, 0.018, n=24)
    cyl(m, (0, 0, 0.205), 0.078, 0.05, PORCELANA, 0.012, n=24)
    ball(m, (0, 0, 0.32), (0.105, 0.05, 0.115), "#a8694a", n=24)
    for k in range(4):
        x = -0.072 + k * 0.048
        cyl(m, (x * 1.12, 0, 0.45 - 0.35 * abs(x + 0.01)), 0.025, 0.15, "#a8694a", 0.011, (0, x * 1.6, 0), n=14)
    cyl(m, (0.115, 0, 0.35), 0.027, 0.13, "#a8694a", 0.012, (0, deg(42), 0), n=14)
    return h, m


def hacer_campana(e):
    """Campana de latón colgada de un brazo de la garita, con palanca y cuerda. Devuelve la campana y la cuerda."""
    x, y, z = CAMPANA
    box(e, (x + 0.18, y, z + 0.1), (0.72, 0.085, 0.075), ROBLE, 0.016)
    box(e, (x + 0.285, y, z + 0.215), (0.34, 0.06, 0.05), ROBLE, 0.012, (0, deg(-38), 0))
    ball(e, (x - 0.19, y, z + 0.1), 0.055, brass(), n=18)
    for s in (-1, 1):
        box(e, (x, y + s * 0.062, z + 0.03), (0.07, 0.022, 0.17), brass("#b5792f"), 0.006)
    c = group("Campana", e, CAMPANA)
    cyl(c, Z, 0.032, 0.17, brass("#b5792f"), 0.006, FRONT, n=18)
    box(c, (0.14, 0, 0), (0.34, 0.05, 0.045), ROBLE, 0.012)
    cyl(c, (0, 0, -0.055), 0.06, 0.07, brass("#b5792f"), 0.012, n=24)
    cyl(c, (0, 0, -0.12), 0.145, 0.09, brass(), 0.02, n=48, top=0.075)
    cyl(c, (0, 0, -0.275), 0.195, 0.24, brass(), 0.006, n=48, top=0.142)
    cyl(c, (0, 0, -0.42), 0.255, 0.07, brass(), 0.014, n=48, top=0.196)
    ring(c, (0, 0, -0.45), 0.243, 0.022, brass("#b5792f"))
    ring(c, (0, 0, -0.23), 0.178, 0.012, brass("#b5792f"))
    ball(c, (0, 0, -0.49), 0.06, CARA, n=20)
    r = group("Cuerda", e)
    cyl(r, (0, 0, -CUERDA / 2 + 0.05), 0.014, CUERDA - 0.12, MARFIL, 0.003, n=12)
    cyl(r, (0, 0, -CUERDA), 0.036, 0.17, CALABAZA_3, 0.014, n=20)
    ball(r, (0, 0, -CUERDA + 0.1), 0.034, brass(), n=16)
    cyl(r, (0, 0, -CUERDA - 0.15), 0.05, 0.13, MARFIL, 0.01, n=20, top=0.022)
    return c, r


def hacer_espejo(e):
    """Espejo de retrato que gira sobre el segundo arco: luna por delante y, detrás, el retrato en relieve."""
    g = group("Espejo", e, (*A2, CIMA + 0.07))
    cyl(g, (0, 0, 0.045), 0.2, 0.05, brass("#b5792f"), 0.014, n=40, top=0.14)
    o = group("Óvalo", g, (0, 0, 0.6), Z, (0.84, 1, 1))
    cyl(o, Z, 0.52, 0.1, FRAMBUESA_3, 0.02, FRONT, n=72)
    for y in (-0.05, 0.05):
        ring(o, (0, y, 0), 0.5, 0.04, brass(), rot=FRONT)
    cyl(o, (0, -0.058, 0), 0.462, 0.016, lit("#b9e2ee", 0.35), 0.004, FRONT, n=64)
    for x, w, h in ((-0.12, 0.085, 0.62), (0.03, 0.04, 0.56)):
        box(o, (x, -0.069, 0.03), (w, 0.012, h), PORCELANA, 0.004, (0, deg(28), 0))
    cyl(o, (0, 0.058, 0), 0.462, 0.016, "#f3cfd3", 0.004, FRONT, n=64)
    ball(g, (0, 0, 1.17), 0.055, brass(), n=20)
    for s in (-1, 1):
        ball(g, (s * 0.465, 0, 0.6), 0.045, brass(), n=18)
    r = group("Retrato", g, (0, 0.066, 0.56), (0, 0, pi))
    ball(r, (0, 0.0, -0.27), (0.24, 0.07, 0.17), OCRE, n=32)
    ball(r, (0, -0.045, -0.17), (0.075, 0.05, 0.08), CAMISA, n=20)
    ball(r, (0, -0.01, 0.32), (0.09, 0.06, 0.08), CASTANO, n=24)
    ball(r, (0, -0.012, 0.1), (0.212, 0.075, 0.2), CASTANO, n=32)
    ball(r, (0, -0.045, 0.05), (0.176, 0.08, 0.182), PIEL, n=32)
    ball(r, (0, -0.075, 0.175), (0.14, 0.055, 0.05), CASTANO, n=24)
    for s in (-1, 1):
        ball(r, (s * 0.066, -0.121, 0.06), (0.02, 0.014, 0.027), ink, n=14)
    ring(r, (0, -0.119, -0.005), 0.05, 0.011, "#a8503f", a0=pi * 1.15, a1=pi * 1.85, rot=FRONT)
    return g


def silueta_llave(par, y, color, d=0.0):
    """Llave de pie, con el ojo abajo. `d` engorda la silueta para el hueco."""
    ring(par, (0, y, -0.12), 0.066, 0.024 + d, color, rot=FRONT)
    box(par, (0, y, 0.065), (0.044 + 2 * d, 0.044, 0.25 + d), color, 0.012)
    for z, w in ((0.165, 0.09), (0.095, 0.07)):
        box(par, (0.02 + w / 2, y, z), (w + 2 * d, 0.036, 0.042 + d), color, 0.008)


def hacer_totem(e):
    """Tótem junto al pilar, con un hueco para la llave y otro para el móvil. Devuelve el tótem, llave y móvil."""
    t = group("Tótem", e, (*TOTEM, 0), (0, 0, deg(TOTEM_G)))
    box(t, (0, 0, S + 0.05), (0.52, 0.26, 0.1), FRAMBUESA_3, 0.02)
    box(t, (0, 0, 1.02), (0.42, 0.13, 1.22), PORCELANA, 0.03)
    box(t, (0, 0, 1.66), (0.47, 0.17, 0.07), brass(), 0.018)
    for z in (0.93, 1.4):
        box(t, (0, -0.069, z), (0.34, 0.016, 0.42), FRAMBUESA_2, 0.005)
    h = group("Hueco de la llave", t, (0, 0, 1.4))
    silueta_llave(h, -0.066, CARA, 0.014)
    box(t, (0, -0.08, 0.93), (0.215, 0.012, 0.36), CARA, 0.004)
    llave = group("Llave", e, Z, (0, 0, deg(TOTEM_G)))
    silueta_llave(llave, 0, brass())
    movil = group("Móvil", e, Z, (0, 0, deg(TOTEM_G)))
    box(movil, Z, (0.19, 0.045, 0.335), GRAFITO, 0.018)
    box(movil, (0, -0.023, 0.012), (0.16, 0.012, 0.265), lit(AMBAR, 0.7), 0.005)
    cyl(movil, (0, -0.031, 0.025), 0.045, 0.01, MARFIL, 0.003, FRONT, n=24)
    box(movil, (0, -0.026, -0.143), (0.05, 0.01, 0.014), NIEBLA, 0.003)
    return t, llave, movil


def hacer_verja(arco):
    """Las dos hojas de la verja, en el hueco del tercer arco. Cada una gira en su quicio."""
    hojas = []
    for s in (-1, 1):
        g = group("Hoja", arco, (0.02, s * (LUZ_ARCO - 0.012), P))
        for y in (0.02, 0.345):
            box(g, (0, -s * y, 0.46), (0.05, 0.04, 0.88), ANIL_3, 0.01)
        for z in (0.07, 0.42, 0.86):
            box(g, (0.001, -s * 0.182, z), (0.044, 0.36, 0.05), ANIL_3, 0.01)
        for k, y in enumerate((0.1, 0.182, 0.265)):
            alto = (LUZ_ARCO ** 2 - (LUZ_ARCO - y) ** 2) ** 0.5 + IMPOSTA - P - 0.13
            cyl(g, (0, -s * y, alto / 2 + 0.05), 0.017, alto - 0.05, ANIL_2, 0.004, n=14)
            cyl(g, (0, -s * y, alto + 0.05), 0.032, 0.09, brass(), 0.004, n=16, top=0.004)
        cyl(g, (-0.03, -s * 0.315, 0.52), 0.055, 0.03, brass(), 0.008, (0, pi / 2, 0), n=24)
        hojas.append(g)
    return hojas


def ficha(par, sitio, nombre="Ficha"):
    g = group(nombre, par, sitio)
    box(g, Z, (0.3, 0.045, 0.29), MARFIL, 0.014)
    box(g, (0, -0.024, 0.055), (0.2, 0.012, 0.09), CELESTE, 0.004)
    box(g, (-0.025, -0.024, -0.055), (0.15, 0.012, 0.028), ANIL_2, 0.004)
    return g


def hacer_cartel(e):
    """Cartel de seis fichas sobre el tercer arco. Devuelve el cartel, las fichas y el marco coral del hueco."""
    c = group("Cartel", e, CARTEL)
    box(c, (0, 0, -0.44), (0.5, 0.16, 0.08), brass("#b5792f"), 0.018)
    box(c, Z, (1.2, 0.09, 0.82), ANIL_3, 0.03)
    box(c, (0, -0.043, 0), (1.12, 0.012, 0.74), ANIL_2, 0.004)
    box(c, (0, 0, 0.425), (1.28, 0.17, 0.065), ROBLE, 0.018)
    for s in (-1, 1):
        ball(c, (s * 0.62, 0, 0.475), 0.045, brass(), n=18)
    for x, z in FICHAS:  # el hueco de cada ficha
        box(c, (x, -0.05, z), (0.33, 0.012, 0.325), CARA, 0.004)
    fichas = [ficha(c, (x, -0.082, z)) for x, z in FICHAS]
    b = fichas[BUENA]
    box(b, (0, 0.024, 0), (0.275, 0.014, 0.265), lit(mint, 0.8), 0.005)
    line(b, [(0.085, 0.036, 0.0), (0.025, 0.036, -0.06), (-0.09, 0.036, 0.075)], 0.02, PORCELANA)
    m = group("Marco del hueco", c, (FICHAS[BUENA][0], -0.1, FICHAS[BUENA][1]))
    for s in (-1, 1):
        box(m, (s * 0.162, 0, 0), (0.05, 0.042, 0.3), lit(coral, 0.8), 0.008)
        box(m, (0, 0, s * 0.165), (0.38, 0.05, 0.05), lit(coral, 0.8), 0.014)
    return c, fichas, m


def hacer_lupa(e):
    """Lupa enorme sin cristal, para ver el hueco. El mango cae hacia la derecha."""
    g = group("Lupa", e)
    ring(g, Z, 0.36, 0.05, brass(), rot=FRONT)
    ring(g, (0, -0.03, 0), 0.325, 0.014, PORCELANA, rot=FRONT)
    m = group("Mango", g, Z, (0, deg(-38), 0))
    cyl(m, (0, 0, -0.45), 0.04, 0.12, brass("#b5792f"), 0.01, n=24)
    cyl(m, (0, 0, -0.68), 0.062, 0.36, FRAMBUESA_3, 0.022, n=28)
    ball(m, (0, 0, -0.87), 0.058, brass(), n=20)
    return g


def hacer_bandera(e, arco, alto, a, b):
    """Mástil junto al arco y bandera menta de tres paños, con su visto. Sube entre `a` y `b` y ondea."""
    x, y = en_arco(arco, 0.0, 0.73)
    cyl(e, (x, y, S + 0.04), 0.1, 0.08, brass("#b5792f"), 0.016, n=28)
    cyl(e, (x, y, (S + alto + 0.52) / 2), 0.022, alto + 0.52 - S, PORCELANA, 0.004, n=18)
    ball(e, (x, y, alto + 0.53), 0.045, brass(), n=20)
    g = group("Bandera", e)
    dentro = (b, 66) if arco is A3 else (b, FIN)
    ruta = pista((a, 1.35), *valores_gesto(a, b, 1.35, alto, 0.03, 0.03))
    talla = pista((a, HIDE), (a + 2, 0.8), (b - 1, 1.08), (b + 1, 1.0))
    graba(g, "location", lambda f: (x, y, ruta(f) if f <= dentro[1] else 1.35))
    crece(g, lambda f: talla(f) if f <= dentro[1] else HIDE)
    padre, menta = g, lit(mint, 0.45)
    for i, (w, reposo) in enumerate(((0.17, 12.0), (0.36, -20.0), (0.17, 22.0))):
        p = group("Paño", padre, ((-0.02, -0.165, -0.35)[i], 0, 0))
        box(p, (-w / 2, 0, 0.225), (w + 0.014, 0.028, 0.45 - 0.006 * i), menta, 0.008)
        if i == 1:
            line(p, [(-0.28, -0.022, 0.23), (-0.2, -0.022, 0.14), (-0.06, -0.022, 0.33)], 0.027, PORCELANA)

        def onda(f, i=i, reposo=reposo):
            fuerza = max(0.0, 1 - max(0, f - b) / 2) if a < f <= dentro[1] else 0.0
            return 0, 0, deg(reposo + 26 * fuerza * sin((f - a) * 1.5 - i * 1.1))
        graba(p, GIRO, onda)
        padre = p


def hacer_persona(e, guion, nombre, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su guion."""
    raiz = group(nombre, e)
    c = group("Cuerpo", raiz, Z, Z, E)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, "#3f5672", 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.072, piel, n=20)
        if guion is INFORMATICA and s < 0:  # el índice, para señalar el hueco
            dedo = group("Índice", b, (0, 0, -BRAZO))
            cyl(dedo, (0, 0, -0.095), 0.025, 0.12, piel, 0.011, n=14)
            visible(dedo, (92, FIN))
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.218, 0.46, torso, 0.08, top=0.178)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel, n=32)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo, n=32)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=14)
        ball(n, (s * 0.197, 0.0, 0.14), (0.026, 0.04, 0.05), piel, n=14)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def aire_informatica(c, n):
    """Moño, flequillo, cuello de la camisa y solapas y bolsillos del chaleco."""
    ball(n, (0, 0.1, 0.42), (0.105, 0.1, 0.09), CASTANO, n=24)
    ring(n, (0, 0.09, 0.355), 0.066, 0.018, AMBAR)
    ball(n, (0, -0.09, 0.305), (0.15, 0.085, 0.055), CASTANO, n=24)
    ring(c, (0, 0, 0.9), 0.1, 0.027, CAMISA)
    box(c, (0, -0.2, 0.72), (0.06, 0.035, 0.34), CAMISA, 0.01, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.105, -0.196, 0.6), (0.1, 0.03, 0.09), OCRE_2, 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.472), 0.222, 0.05, CASTANO, 0.012)


def aire_companero(c, n):
    """Jersey con cuello y una tabla con renglones y tres casillas menta en la mano derecha."""
    ring(c, (0, 0, 0.9), 0.098, 0.028, MARFIL)
    cyl(c, (0, 0, 0.475), 0.222, 0.045, "#5b6c87", 0.012)
    ball(n, (0, -0.1, 0.32), (0.13, 0.075, 0.05), "#2b2330", n=20)
    t = group("Tabla", c, (-0.03, -0.36, 0.72), (deg(-24), 0, 0))
    box(t, Z, (0.32, 0.03, 0.4), ROBLE, 0.012)
    box(t, (0, -0.017, -0.012), (0.27, 0.012, 0.33), PORCELANA, 0.004)
    box(t, (0, -0.024, 0.18), (0.12, 0.03, 0.05), brass(), 0.01)
    for z in (0.09, 0.0, -0.09):
        box(t, (-0.09, -0.024, z), (0.045, 0.01, 0.045), mint, 0.003)
        box(t, (0.03, -0.024, z), (0.14, 0.01, 0.022), CARA, 0.003)


def hacer_arbol(e, x, y, alto, r, *golpes):
    g = group("Árbol", e, (x, y, S))
    cyl(g, (0, 0, 0.09), r * 0.55, 0.18, CREMA_2, 0.02, n=36, top=r * 0.62)
    cyl(g, (0, 0, 0.181), r * 0.54, 0.014, TRONCO, 0.004, n=32)
    cyl(g, (0, 0, alto / 2 + 0.1), 0.045, alto, TRONCO, 0.012, n=18, top=0.034)
    copa = group("Copa", g, (0, 0, alto))
    ball(copa, (0, 0, r * 0.8), (r, r, r * 1.05), HOJA, n=32)
    ball(copa, (r * 0.45, -r * 0.35, r * 1.3), r * 0.6, HOJA_2, n=24)
    ball(copa, (-r * 0.5, -r * 0.4, r * 0.6), r * 0.58, HOJA_2, n=24)
    tiembla(copa, *golpes)


def hacer_banco(e):
    """Banco de roble con una caja de herramientas y una taza."""
    b = group("Banco", e, (0.98, -2.02, S), (0, 0, deg(14)))
    for s in (-1, 1):
        box(b, (s * 0.38, 0, 0.12), (0.09, 0.28, 0.24), CREMA_2, 0.02)
    for d in (-0.1, 0.1):
        box(b, (0, d, 0.265), (1.0, 0.17, 0.055), ROBLE, 0.016)
    c = group("Caja de herramientas", b, (-0.17, 0.0, 0.295))
    box(c, (0, 0, 0.095), (0.42, 0.22, 0.18), CELESTE, 0.022)
    box(c, (0, 0, 0.19), (0.44, 0.24, 0.045), PORCELANA, 0.014)
    ring(c, (0, 0, 0.21), 0.09, 0.02, GRAFITO, a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        box(c, (s * 0.12, -0.117, 0.16), (0.05, 0.02, 0.07), brass(), 0.005)
    cyl(b, (0.27, 0.0, 0.365), 0.058, 0.14, CALABAZA, 0.014, n=28, top=0.068)
    ring(b, (0.35, 0.0, 0.365), 0.04, 0.013, CALABAZA, rot=FRONT)


# Montaje ---------------------------------------------------------------------------------------------


def anima_primero(e):
    hacer_arco(e, A1, CALABAZA, CALABAZA_2, CALABAZA_3, 1)
    postigo, mano = hacer_garita(e)
    graba(postigo, GIRO, lambda f: (0, 0, deg(POSTIGO(f))))
    z = mano.location[2]
    graba(mano, "location", lambda f: (0, -0.25 + MANO_Y(f), z))
    graba(mano, GIRO, lambda f: (0, deg(SALUDO(f)), 0))
    crece(mano, MANO_K)
    campana, cuerda = hacer_campana(e)
    graba(campana, GIRO, lambda f: (0, deg(BADAJO(f)), 0))
    graba(cuerda, "location", punta)


def anima_segundo(e):
    hacer_arco(e, A2, FRAMBUESA, FRAMBUESA_2, FRAMBUESA_3, 2)
    espejo = hacer_espejo(e)
    graba(espejo, GIRO, lambda f: (0, 0, deg(ESPEJO(f))))
    totem, llave, movil = hacer_totem(e)
    tiembla(totem, (28, 33, (0, 3.5, 0)), (33, 39, (0, 4, 0)))
    for ob, sitio in ((llave, LLAVE), (movil, MOVIL)):
        graba(ob, "location", sitio)
        crece(ob, SALE_K)


def anima_tercero(e):
    arco = hacer_arco(e, A3, ANIL, ANIL_2, ANIL_3, 3)
    for s, hoja in zip((-1, 1), hacer_verja(arco)):
        graba(hoja, GIRO, lambda f, s=s: (0, 0, deg(s * VERJA(f))))
    cartel, fichas, marco = hacer_cartel(e)
    tiembla(cartel, (51, 57, (0, 2.5, 0)), (73, 78, (0, 3, 0)), (83, 88, (0, 2, 0)))
    for i, (g, a, b) in enumerate(zip(fichas, cadena(6, 45, 1), cadena(6, 79, 1))):
        if i == BUENA:
            graba(g, GIRO, lambda f: (0, 0, deg(VUELTA(f) if f <= 66 else 0)))
            talla = pista((46, 1.0), (49, 1.35), (53, 1.0))
            graba(g, "scale", lambda f: (talla(f),) * 3 if f <= 66 else (HIDE,) * 3)
            graba(g, "location", lambda f: (FICHAS[BUENA][0], -0.082 - 0.42 * (talla(f) - 1), FICHAS[BUENA][1]))
        else:
            vaiven = pista((a, 0.0), (a + 2, 26.0), (a + 4, -14.0), (a + 6, 0.0), (b, 0.0), (b + 1, 18.0),
                           (b + 2, -10.0), (b + 4, 0.0))
            graba(g, GIRO, lambda f, v=vaiven: (deg(v(f)), 0, 0))
    crece(marco, MARCO_K)
    lupa = hacer_lupa(e)
    graba(lupa, "location", LUPA)
    graba(lupa, GIRO, lambda f: (0, deg(LUPA_G(f)), 0))
    crece(lupa, LUPA_K)


def build(parent, cfg):
    base(parent, 3.1, accent=TURQUESA_2)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_camino(e)
    anima_primero(e)
    anima_segundo(e)
    anima_tercero(e)
    for arco, bandera in zip((A1, A2, A3), BANDERAS):
        hacer_bandera(e, arco, *bandera)
    hacer_persona(e, INFORMATICA, "Informática", OCRE, CAMISA, CASTANO, PIEL, aire_informatica)
    hacer_persona(e, COMPANERO, "Compañero", AZUL_GRIS, AZUL_GRIS, "#2b2330", "#be7556", aire_companero)
    brisa = ((8, 14, (4, 6, 0)), (16, 21, (3, 5, 0)), (28, 34, (3, 5, 0)), (38, 43, (4, 6, 0)), (52, 58, (4, 6, 0)),
             (60, 65, (3, 5, 0)), (73, 78, (4, 6, 0)), (82, 87, (3, 5, 0)), (92, 97, (3, 5, 0)))
    hacer_arbol(e, -1.72, 1.42, 0.72, 0.4, *brisa)
    hacer_arbol(e, -0.92, 2.1, 0.6, 0.34, *brisa)
    hacer_arbol(e, -2.56, -0.2, 0.42, 0.25, *brisa)
    hacer_banco(e)
    return dict(ACCIONES)
