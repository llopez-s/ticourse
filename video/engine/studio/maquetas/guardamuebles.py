"""El guardamuebles: tres trasteros con las mismas placas dentro, y la pieza que se pone delante para distinguirlas.

Una nave calabaza de tres hastiales con tres trasteros, cada uno con su persiana, su rejilla y tres cajas de cartón.
Sobre las puertas, una marquesina que al bajar es un tablón. Los números son muescas.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  numera       1 sube la persiana del primer trastero                                             reposo 12
              13 a sus cajas se les plantan delante, en cadena, las placas de 1, 2 y 3 muescas    reposo 23-24
              25 suben las otras dos (30); las tres placas de una muesca botan a la vez           reposo 35-36
  inventaria  37 la marquesina se desploma (43) y queda como tablón delante de la parte alta      reposo 47
              48 de cada trastero salta una ficha de una muesca y se cuelga en el tablón          reposo 57-58
              59 las tres se juntan en el centro (63) y tiemblan sobre un fondo ámbar             reposo 67-68
  antepone    69 se separan; en el carro, tres piezas de color dan un respingo                    reposo 78-79
              80 a cada ficha se le engancha una pieza delante, a su izquierda (85, 87 y 89)      reposo 90
              91 las tres, ya distintas, dan un bote y sale un disco menta                        reposo 98-100
  rendija    101 las tres persianas caen en cadena (golpes en 105, 107 y 109)                     reposo 111
             112 el técnico del operador pasa por delante y se para ante la segunda              reposo 122-123
             124 el haz entra por la rejilla (127) y detrás se ve la caja con su placa            reposo 129-134

Fuera de `inventaria` y `antepone` el tablón está recogido: es la marquesina de encima de las puertas.
La escena está girada `ESC` grados: la cámara ve la nave casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, suave
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint
from props import rims, ring

CAMERA = (7.2, 1.5, 18, 14)
ACCIONES = dict(numera=[1, 36], inventaria=[37, 68], antepone=[69, 100], rendija=[101, 134])
# La marquesina a media caída, fichas y piezas en el aire, el disco pasado de tamaño, las persianas cayendo, el técnico.
EXTREMOS = [30, 41, 51, 53, 63, 83, 85, 87, 93, 95, 103, 107, 115, 127]
LATE_ANCHORS = {"caja1": 17, "numera": 23, "tablon": 43, "inventaria": 63, "prefijo": 85, "antepone": 95,
                "rejilla": 111, "rendija": 121}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "caja1": (-1.629, 0.0942, 1.282),  # la placa de una muesca del primer trastero (17-100)
    "numera": (-1.32, 0.1376, 0.68),  # su placa de tres muescas (23-100)
    "tablon": (1.5153, -0.0041, 2.8),  # esquina del tablón bajado (43-100)
    "inventaria": (0.0411, -0.2921, 2.56),  # las tres fichas juntas (63-69)
    "prefijo": (-1.2449, -0.483, 2.56),  # la pieza ocre, delante de su ficha (85-100)
    "antepone": (0.0696, -0.4951, 3.21),  # el disco menta (95-100)
    "rejilla": (-0.3082, 0.0375, 1.54),  # la rejilla de la segunda puerta, cerrada (111-134)
    "rendija": (0.7474, -0.3316, 1.2855),  # el cabezal de la linterna (121-134)
    "foco": (0.007, -0.0495, 1.75),  # centro de la nave
}

S = 0.36  # suelo de la calle
Q = 0.41  # suelo de los trasteros
FIN = ACCIONES["rendija"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 8
GIRO = "rotation_euler"

CALABAZA, CALABAZA_2, CALABAZA_3 = "#d9803a", "#bd6828", "#9c5220"
CREMA, CREMA_2, MARFIL = "#f0e2c4", "#dcc9a2", "#f6edd8"
CEMENTO, CEMENTO_2 = "#c9ccca", "#a9aeae"
CARTON, CARTON_2 = "#c8965c", "#a87843"
MADERA, MADERA_2 = "#94683f", "#6f4b2c"
PIZARRA = "#a7bccb"
OCRE, CIRUELA, PETROLEO = "#c98f3a", "#7a3b68", "#1f6f7a"
OCRE_2, CIRUELA_2, PETROLEO_2 = "#e0ad5c", "#9b5788", "#3a929e"
TINTA, TINTA_2 = "#2f4f8f", "#456ab3"
GRIS, GRIS_2, GRAFITO = "#8d949c", "#767d86", "#3d434d"
BARRO, HOJA, HOJA_2 = "#b9603f", "#3f8f6c", "#63b184"

# Nave: fachada entre y = -0.05 y 0.25; persiana en medio; cajas detrás.
PUERTAS = (-1.6, 0.0, 1.6)
ANCHO, ALTO = 1.35, 1.7
VALLE, CUMBRE = 3.0, 3.42
FONDO = 1.35
Y_PERSIANA, Y_CAJA, Y_PLACA = 0.13, 0.71, 0.35
CAJA = 0.6
CAJAS = ((0.0, CAJA + 0.002), (-0.312, 0.0), (0.312, 0.0))  # la primera, encima de las otras dos
PLACA_L, PLACA_H, PLACA_Z = 0.54, 0.46, 0.27
# Persiana: tres lamas, un paño con rejilla y tres lamas. Al subir se recogen dentro de la fachada.
PASO, SUBE = 0.17, 1.62
REJA = (0.8, 0.51, 1.19)  # ancho y alturas del hueco
# Tablón: cuelga de su canto de arriba; -80 grados, recogido como marquesina.
BISAGRA, TABLON = (0.0, -0.165, 2.98), (3.3, 0.07, 0.84)
RECOGIDO = -80.0
T, Y_FICHA = BISAGRA[2] - TABLON[2] / 2, -0.255
FICHA_L, FICHA_H = 0.46, 0.5
CENTROS = (-1.06, 0.0, 1.06)
DISCO = (0.0, -0.46, 3.21)
ENCARGADO, CARRO, TIESTO, PALE = (-2.25, -1.25), (-0.72, -1.74), (2.5, -0.42), (1.6, -1.62)
ESPERA, PARADA = (2.26, -1.12), (1.32, -0.47)
HOMBRO, BRAZO, TALLA = (0.24, -0.02, 0.86), 0.43, 0.8


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def arco(a, b, c, t):
    """Curva de `a` a `c` tirando hacia `b`."""
    return tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in zip(a, b, c))


def bote(f, inicio, fin, alto):
    """Un salto y un rebote pequeño entre `inicio` y `fin`."""
    if not inicio < f < fin:
        return 0.0
    t = (f - inicio) / (fin - inicio)
    return alto * (sin(pi * t / 0.7) if t < 0.7 else 0.25 * sin(pi * (t - 0.7) / 0.3))


def aplasta(f, golpe, k=0.1):
    """Escala de lo que recibe un golpe en la pose `golpe`."""
    alto = pista((golpe - 1, 1.0), (golpe, 1 - k), (golpe + 2, 1 + k / 2), (golpe + 3, 1.0))(f)
    return 1.5 - alto / 2, 1.5 - alto / 2, alto


def _persiana(abre, cierra):
    """Cuánto ha subido una persiana. Al caer acelera, golpea y rebota."""
    a, b = abre
    return pista((a, 0.0), (a + 1, 0.1 if b - a > 5 else 0.05), (b - 1, SUBE + 0.03), (b, SUBE), (cierra, SUBE),
                 (cierra + 1, SUBE + 0.03), (cierra + 2, 1.32), (cierra + 3, 0.72), (cierra + 4, 0.0),
                 (cierra + 5, 0.13), (cierra + 6, 0.0))


ALZA = (_persiana((1, 10), 101), _persiana((24, 29), 103), _persiana((25, 30), 105))
PLANTA_EN = (13, 16, 19)  # las tres placas del primer trastero; cada una tarda cuatro poses
JUNTAS = (29, 33)  # el bote a la vez de las tres placas de una muesca

TABLON_G = pista((36, RECOGIDO), (39, RECOGIDO - 9), (40, -72.0), (41, -50.0), (42, -24.0), (43, 0.0), (44, -9.0),
                 (46, 0.0), (100, 0.0), (101, RECOGIDO))
SALTA_EN, ENGANCHA_EN, TARDA = (48, 50, 52), (80, 82, 84), 5
AMBAR_K = pista((60, HIDE), (63, 1.06), (65, 1.0), (69, 1.0), (72, HIDE))


def sitio_placa(i, j):
    x, z = CAJAS[j]
    return PUERTAS[i] + x, Y_PLACA, Q + z + PLACA_Z


def placa_en(i, j, f):
    """Placa `j` del trastero `i`: llega desde la calle a la caja; la de una muesca bota con las demás."""
    fin = sitio_placa(i, j)
    if i == 0 and f < PLANTA_EN[j] + 4:
        t = max(0.0, (f - PLANTA_EN[j]) / 4)
        return arco(suma(fin, (0, -1.15, 0.1)), suma(fin, (0, -0.8, 0.45)), fin, t ** 1.4)
    return suma(fin, (0, 0, bote(f, *JUNTAS, 0.16))) if j == 0 else fin


def ficha_x(i, f):
    """Recorrido por el tablón: cuelga, se junta con las otras y se separa."""
    c = CENTROS[i]
    lado = (i > 1) - (i < 1)
    return pista((58, c), (60, c + 0.07 * lado), (63, 0.47 * lado), (69, 0.47 * lado), (71, 0.44 * lado),
                 (75, c + 0.31), (77, c + 0.26), (84 + 2 * i, c + 0.26), (85 + 2 * i, c + 0.31),
                 (86 + 2 * i, c + 0.26))(f)


def ficha_en(i, f):
    a = SALTA_EN[i]
    fin = (ficha_x(i, f), Y_FICHA, T + bote(f, 91, 97, 0.13))
    if f >= a + TARDA:
        return fin
    salida = suma(sitio_placa(i, 0), (0, -0.06, 0))
    return arco(salida, (salida[0], -1.75, 1.35), fin, max(0.0, (f - a) / TARDA) ** 1.15)


EN_CARRO = tuple((CARRO[0] - 0.3 + 0.16 * i, CARRO[1] + 0.13 - 0.13 * i, S + 0.596) for i in range(3))


def pieza_en(i, f):
    """La pieza de color salta del carro al tablón y se engancha a la izquierda de su ficha."""
    a = ENGANCHA_EN[i]
    fin = (CENTROS[i] - 0.24, Y_FICHA, T + bote(f, 91, 97, 0.13))
    if f >= a + TARDA:
        return fin
    salida = suma(EN_CARRO[i], (0, 0, bote(f, 72 + i, 76 + i, 0.16)))
    return arco(salida, ((salida[0] + fin[0]) / 2, -1.9, 3.0), fin, max(0.0, (f - a) / TARDA) ** 1.1)


class Papel:
    """Una persona: dónde está, hacia dónde mira y dónde tiene las manos (puntos del cuerpo, sin escalar)."""

    def __init__(self, cuerpo, rumbo, sube, cabeza, manos, anda=None):
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)
        self.manos, self.anda = {s: pista(*m) for s, m in manos.items()}, anda

    def paso(self, f):
        """Apertura de piernas en grados; empieza y acaba con los pies juntos."""
        if not self.anda or not self.anda[0] < f < self.anda[1]:
            return 0.0
        a, b = self.anda
        return 28 * sin(pi * (f - a) / 2.6) * min(1, (f - a) / 1.5, (b - f) / 1.5)

    def pies(self, f):
        # Con las piernas abiertas, la cadera baja lo justo para que los pies toquen el suelo.
        return (*self.cuerpo(f), S + self.sube(f) - 0.48 * TALLA * (1 - cos(deg(self.paso(f)))))

    def a_la_escena(self, p, f):
        x, y, z = self.pies(f)
        dx, dy = gira((p[0] * TALLA, p[1] * TALLA), self.rumbo(f))
        return x + dx, y + dy, z + p[2] * TALLA

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.manos[lado](f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
ARRIBA = {s: (s * 0.42, -0.2, 1.24) for s in (-1, 1)}
A_LA_CABEZA = {s: (s * 0.27, -0.12, 1.2) for s in (-1, 1)}
_PIDE = (0.36, -0.42, 0.9)  # la mano tendida hacia el carro

BATA = Papel(
    cuerpo=((1, ENCARGADO), (FIN, ENCARGADO)),
    rumbo=((1, 76.0), (12, 76.0), (14, 62.0), (24, 62.0), (27, 84.0), (36, 84.0), (37, 40.0), (40, 40.0),
           (44, 84.0), (58, 84.0), (62, 60.0), (68, 60.0), (69, 76.0), (79, 76.0), (82, 88.0), (90, 88.0),
           (94, 40.0), (100, 40.0), (104, 40.0), (108, 78.0), (134, 78.0)),
    sube=((1, 0.0), (6, 0.0), (7, 0.05), (9, 0.0), (29, 0.0), (31, 0.13), (33, 0.0), (42, 0.0), (44, 0.13), (46, 0.0),
          (91, 0.0), (94, 0.16), (97, 0.0), (104, 0.0), (106, 0.12), (107, 0.0), (109, 0.07), (110, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (4, (10, 0, 0)), (9, (-14, 0, 0)), (12, (-14, 0, 0)), (17, (6, 0, 18)), (20, (12, 0, 26)),
            (23, (8, 0, 34)), (25, (8, 0, 34)), (29, (-6, 0, 0)), (37, (-6, 0, 0)), (40, (0, 0, 30)), (44, (-20, 0, 0)),
            (58, (-20, 0, 0)), (62, (6, 14, 18)), (64, (6, -14, 18)), (66, (4, 0, 18)), (68, (4, 0, 18)),
            (69, (-16, 0, 0)), (79, (-16, 0, 0)), (84, (-22, 0, 0)), (90, (-22, 0, 0)), (94, (-6, 0, 0)),
            (100, (-6, 0, 0)), (101, (0, 0, 0)), (105, (-12, 0, 40)), (111, (0, 0, 0)), (114, (0, 0, 14)),
            (119, (0, 0, -6)), (125, (0, 0, -6)), (128, (-8, 0, -12)), (134, (-8, 0, -12))),
    manos={
        -1: ((1, CAIDA[-1]), (41, CAIDA[-1]), (44, (-0.5, -0.24, 0.96)), (47, CAIDA[-1]), (59, CAIDA[-1]),
             (62, A_LA_CABEZA[-1]), (68, A_LA_CABEZA[-1]), (69, CAIDA[-1]), (91, CAIDA[-1]), (94, ARRIBA[-1]),
             (100, ARRIBA[-1]), (101, CAIDA[-1]), (103, CAIDA[-1]), (105, A_LA_CABEZA[-1]), (111, A_LA_CABEZA[-1]),
             (115, CAIDA[-1]), (134, CAIDA[-1])),
        1: ((1, CAIDA[1]), (3, (0.3, -0.24, 0.5)), (8, ARRIBA[1]), (12, ARRIBA[1]), (15, (0.3, -0.42, 0.98)),
            (17, (0.3, -0.46, 0.8)), (18, (0.3, -0.42, 0.98)), (20, (0.32, -0.46, 0.76)), (21, (0.32, -0.42, 0.96)),
            (23, (0.36, -0.46, 0.76)), (25, (0.36, -0.46, 0.76)), (29, ARRIBA[1]), (33, (0.4, -0.3, 1.0)),
            (36, (0.4, -0.3, 1.0)), (37, CAIDA[1]), (41, CAIDA[1]), (44, (0.5, -0.24, 0.96)), (47, CAIDA[1]),
            (59, CAIDA[1]), (62, A_LA_CABEZA[1]), (68, A_LA_CABEZA[1]), (69, _PIDE), (79, _PIDE),
            (83, (0.32, -0.4, 1.1)), (91, (0.32, -0.4, 1.1)), (94, ARRIBA[1]), (100, ARRIBA[1]), (101, CAIDA[1]),
            (103, CAIDA[1]), (105, A_LA_CABEZA[1]), (111, A_LA_CABEZA[1]), (115, CAIDA[1]), (125, CAIDA[1]),
            (129, (0.32, -0.42, 0.94)), (134, (0.32, -0.42, 0.94))),
    },
)

LLEVA, ALUMBRA = (0.31, -0.3, 0.6), (0.24, -0.47, 1.0)
LEJOS, CERCA = suma(PARADA, (0.05, -0.02)), suma(PARADA, (-0.06, 0.02))
TECNICO = Papel(
    cuerpo=((112, ESPERA), (120, PARADA), (124, PARADA), (125, LEJOS), (128, CERCA), (134, CERCA)),
    rumbo=((101, -40.0), (111, -40.0), (113, -125.0), (118, -125.0), (120, -92.0), (134, -92.0)),
    sube=((104, 0.0), (106, 0.09), (107, 0.0), (109, 0.05), (110, 0.0)),
    cabeza=((101, (0, 0, 0)), (103, (0, 0, 0)), (105, (-10, 0, -40)), (111, (-6, 0, -34)), (114, (0, 0, 0)),
            (120, (0, 0, -6)), (124, (0, 0, -6)), (125, (-8, 0, -6)), (128, (8, 12, -10)), (134, (8, 12, -10))),
    manos={
        -1: ((101, CAIDA[-1]), (118, CAIDA[-1]), (121, (-0.34, -0.2, 0.62)), (124, (-0.34, -0.2, 0.62)),
             (128, (-0.3, -0.3, 0.8)), (134, (-0.3, -0.3, 0.8))),
        1: ((101, LLEVA), (117, LLEVA), (120, suma(ALUMBRA, (0, 0, 0.07))), (121, ALUMBRA), (134, ALUMBRA)),
    },
    anda=(112, 120),
)
BLANCO = (0.0, Y_PLACA - 0.04, Q + CAJAS[0][1] + PLACA_Z)  # la placa de la segunda puerta
CABEZAL = 0.27  # de la mano al cristal de la linterna
HAZ_K = pista((123, HIDE), (124, 0.12), (127, 1.05), (129, 1.0))


def linterna_en(f):
    return TECNICO.a_la_escena(TECNICO.manos[1](f), f)


def linterna_mira(f):
    """Dirección del haz: hacia el suelo mientras anda; hacia la placa desde que se para."""
    andando = (*gira((0, -1), TECNICO.rumbo(f)), -0.45)
    fija = resta(BLANCO, linterna_en(f))
    n = hypot(*fija)
    return mezcla(andando, tuple(v / n for v in fija), pista((117, 0.0), (121, 1.0))(f))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cristal = suma(linterna_en(FIN), tuple(v * CABEZAL for v in linterna_mira(FIN)))
    escena = dict(
        caja1=suma(sitio_placa(0, 0), (0, -0.03, 0)),  # placa de una muesca del primer trastero (17-100)
        numera=suma(sitio_placa(0, 2), (0, -0.03, 0)),  # placa de tres muescas (23-100)
        tablon=(1.5, BISAGRA[1] - 0.05, 2.8),  # esquina del tablón bajado (43-100)
        inventaria=(0.0, Y_FICHA - 0.04, T),  # las tres juntas (63-69)
        prefijo=(CENTROS[0] - 0.24, Y_FICHA - 0.05, T),  # la pieza ocre, delante de su ficha (85-100)
        antepone=(0.0, DISCO[1] - 0.04, DISCO[2]),  # el disco menta (95-100)
        rejilla=(-0.3, Y_PERSIANA - 0.05, Q + 1.13),  # la de la segunda puerta, cerrada (1-24 y 111-134)
        rendija=suma(cristal, (0, 0, 0.1)),  # el cabezal de la linterna (121-134)
        foco=(0.0, -0.05, 1.75),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(inicio, fin, grados)] y el giro de reposo en los extremos de cada acción."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


def chapa(contornos, fondo, color, canto=0.012):
    """Datos de una chapa de frente recortada: el primer contorno (x, z) es el borde; los demás son huecos."""
    datos = D.curves.new("Chapa", "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, z) in zip(sp.points, contorno):
            p.co = (x, z, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return datos


def cuelga(par, datos, pos=Z):
    link("Chapa", datos, par, pos, FRONT)


def peine(w, h, n, muesca, hueco, hondo):
    """Contorno de una placa con `n` muescas anchas en el canto de arriba. El canto redondeado engorda 0.012."""
    c = 0.012
    w, h, muesca, hueco = w / 2 - c, h / 2 - c, muesca + 2 * c, hueco - 2 * c
    borde = [(-w, -h), (w, -h), (w, h)]
    ancho = n * muesca + (n - 1) * hueco
    for k in reversed(range(n)):
        a = -ancho / 2 + k * (muesca + hueco)
        borde += [(a + muesca, h), (a + muesca, h - hondo), (a, h - hondo), (a, h)]
    return [*borde, (-w, h)]


# Muesca, separación y hondura para una, dos y tres.
MUESCAS = ((0.17, 0.0, 0.27), (0.13, 0.11, 0.27), (0.1, 0.066, 0.27))


def hacer_placas():
    return dict(
        placas=[chapa([peine(PLACA_L, PLACA_H, k + 1, *m)], 0.05, MARFIL) for k, m in enumerate(MUESCAS)],
        encendida=chapa([peine(PLACA_L, PLACA_H, 1, *MUESCAS[0])], 0.05, lit(MARFIL, 0.85)),
        ficha=chapa([peine(FICHA_L, FICHA_H, 1, 0.17, 0.0, 0.29)], 0.06, MARFIL),
        marco=chapa([peine(PLACA_L + d, PLACA_H + d, 0, 0, 0, 0) for d in (0.17, 0.09)], 0.05, lit(gold, 0.9)),
    )


def montar_placa(par, datos, w, h):
    """La chapa y su respaldo oscuro, que se ve por las muescas."""
    cuelga(par, datos)
    box(par, (0, 0.029, -0.008), (w - 0.05, 0.014, h - 0.05), ink, 0.004)


def hacer_nave(e):
    """Nave de tres hastiales: losa, fachada de una pieza con sus tres huecos, muros, tabiques y tejados."""
    n = group("Nave", e)
    box(n, (0, 0.63, 0.378), (5.16, 1.6, 0.064), CEMENTO_2, 0.015)
    # Fachada: un solo contorno con las tres puertas y los tres hastiales.
    c, m = 0.018, ANCHO / 2
    borde = [(-2.482, Q)]
    for x in PUERTAS:
        borde += [(x - m - c, Q), (x - m - c, Q + ALTO + c), (x + m + c, Q + ALTO + c), (x + m + c, Q)]
    borde += [(2.482, Q), (2.482, VALLE - c)]
    for x in reversed(PUERTAS):
        borde += [(x, CUMBRE - c), (x - 0.8 if x > PUERTAS[0] else -2.482, VALLE - c)]
    cuelga(n, chapa([borde], 0.3, CALABAZA, c), (0, 0.1, 0))
    # Muros, tabiques y fondo.
    for s in (-1, 1):
        box(n, (s * 2.43, 0.8, 1.7), (0.1, 1.12, 2.56), CALABAZA, 0.012)
        box(n, (s * 0.8, 0.79, 1.4), (0.12, 1.07, 1.97), CREMA_2, 0.012)
    box(n, (0, FONDO - 0.03, 1.7), (4.9, 0.08, 2.55), CREMA, 0.012)
    for k in range(4):  # nervios del costado que se ve
        box(n, (2.488, 0.4 + 0.26 * k, 1.7), (0.03, 0.07, 2.5), CALABAZA_2, 0.01)
    # Tejados crema, a dos aguas, con su caballete; los frentes van desfasados para que no coincidan.
    caida = atan2(CUMBRE - VALLE, 0.8)
    faldon = 0.8 / cos(caida) + 0.03
    for x in PUERTAS:
        for s in (-1, 1):
            medio = (x + s * 0.4 + s * 0.038 * sin(caida), 0.63 + 0.004 * s, (VALLE + CUMBRE) / 2 + 0.038 * cos(caida))
            box(n, medio, (faldon, 1.6, 0.07), CREMA, 0.018, (0, s * caida, 0))
        cyl(n, (x, 0.63, CUMBRE + 0.055), 0.05, 1.68, CALABAZA_3, 0.012, FRONT, n=20)
        # Respiradero del hastial, cajón de la persiana y guías.
        cyl(n, (x, -0.055, 3.17), 0.1, 0.04, brass(), 0.01, FRONT, n=32)
        cyl(n, (x, -0.075, 3.17), 0.072, 0.02, GRAFITO, 0.005, FRONT, n=28)
        box(n, (x, -0.065, 2.235), (ANCHO + 0.1, 0.07, 0.2), CREMA, 0.022)
        for s in (-1, 1):
            cyl(n, (x + s * 0.63, -0.102, 2.235), 0.026, 0.018, brass(), 0.005, FRONT, n=16)
            box(n, (x + s * 0.652, 0.055, Q + ALTO / 2), (0.05, 0.06, ALTO), GRIS, 0.012)
    for x, w in ((-2.385, 0.17), (-0.8, 0.2), (0.8, 0.2), (2.385, 0.17)):  # zócalo y nervio de cada pilar
        box(n, (x, -0.06, Q + 0.16), (w, 0.05, 0.32), CALABAZA_3, 0.014)
        box(n, (x, -0.058, 1.3), (0.05, 0.03, 1.5), CALABAZA_2, 0.01)


def hacer_persiana(e, i):
    """Persiana de lamas en cadena con un paño de rejilla. Devuelve lo oscuro de detrás de la reja."""
    p = group("Persiana", e, (PUERTAS[i], Y_PERSIANA, Q))
    alza, w = ALZA[i], ANCHO - 0.02
    for k in (0, 1, 2, 7, 8, 9):
        g = group("Lama", p, (0, 0, PASO * (k + 0.5)))
        box(g, Z, (w, 0.045, PASO - 0.012), CREMA, 0.018)
        if k == 0:  # tope de goma y tirador
            box(g, (0, 0, -0.068), (w - 0.01, 0.056, 0.024), GRAFITO, 0.008)
            box(g, (0, -0.036, 0.018), (0.34, 0.03, 0.045), brass(), 0.012)
        tope = SUBE + 0.4 if k == 0 else ALTO + 0.1
        rollo = (0.002 * k, 0.009 * k, tope + 0.004 * k)  # dentro de la fachada, una tras otra
        graba(g, "location", lambda f, z=PASO * (k + 0.5), tope=tope, rollo=rollo:
              (0, 0, z + alza(f)) if z + alza(f) <= tope else rollo)
    hueco, z0, z1 = REJA
    medio, lado = (z0 + z1) / 2, (w - hueco) / 2
    g = group("Paño de la rejilla", p, (0, 0, medio))
    for s in (-1, 1):
        for k in range(4):
            box(g, (s * (hueco + lado) / 2, 0, (k - 1.5) * PASO), (lado, 0.045, PASO - 0.012), CREMA, 0.018)
        box(g, (s * hueco / 2, -0.006, 0), (0.05, 0.06, z1 - z0 - 0.004), GRIS_2, 0.012)
        box(g, (0, -0.003, s * (z1 - z0 - 0.04) / 2), (hueco - 0.03, 0.05, 0.036), GRIS_2, 0.01)
    for x in (-0.27, -0.12, 0.12, 0.27):  # el centro queda libre para que se vea la muesca
        cyl(g, (x, -0.004, 0), 0.014, z1 - z0 - 0.05, brass(rims), 0.003, n=12)
    cyl(g, (0, 0.006, -0.17), 0.013, hueco - 0.02, brass(rims), 0.003, (0, pi / 2, 0), n=12)
    negro = group("Oscuridad", g)
    box(negro, (0, 0.034, 0), (hueco + 0.06, 0.014, z1 - z0 - 0.01), ink, 0.003)
    tope = ALTO + 0.03 + (z1 - z0) / 2
    graba(g, "location", lambda f: (0, 0, medio + alza(f)) if medio + alza(f) <= tope else (0.001, 0.04, tope))
    return negro


def hacer_cajas(e, i):
    """Tres cajas de cartón apiladas, con su precinto. La de arriba acusa el golpe de su placa."""
    golpes = (PLANTA_EN[0] + 4, 32) if i == 0 else (32,)

    def acusa(f):
        return next((aplasta(f, a, 0.07) for a in golpes if a - 1 <= f < a + 3), (1, 1, 1))

    for j, (x, z) in enumerate(CAJAS):
        g = group("Caja", e, (PUERTAS[i] + x, Y_CAJA, Q + z))
        box(g, (0, 0, CAJA / 2), (CAJA, CAJA, CAJA - 0.004), CARTON, 0.02)
        box(g, (0, 0, CAJA - 0.001), (0.1, CAJA - 0.03, 0.008), CARTON_2, 0.003)
        box(g, (0, -CAJA / 2 - 0.001, CAJA - 0.07), (0.1, 0.008, 0.12), CARTON_2, 0.003)
        if j == 0:
            graba(g, "scale", acusa)


def hacer_tablon(e):
    """El tablón: bisagras de latón, marco de madera, fondo pizarra y fondo ámbar. Recogido, la cara mira al cielo."""
    x, y, z = BISAGRA
    for s in (-1.3, 0, 1.3):
        box(e, (s, y + 0.06, z), (0.2, 0.12, 0.1), brass(), 0.015)
        cyl(e, (s, y, z), 0.036, 0.26, brass("#b5792f"), 0.008, (0, pi / 2, 0), n=20)
    t = group("Tablón", e, BISAGRA)
    w, g, h = TABLON
    box(t, (0, 0, -h / 2), (w, g, h - 0.01), MADERA, 0.022)
    box(t, (0, -g / 2 - 0.001, -h / 2), (w - 0.14, 0.012, h - 0.13), PIZARRA, 0.004)
    for sx in (-1, 1):
        for sz in (0.036, h - 0.036):
            cyl(t, (sx * (w / 2 - 0.036), -g / 2 - 0.004, -sz), 0.02, 0.016, brass(), 0.004, FRONT, n=16)
    aviso = group("Fondo ámbar", t, (0, -g / 2 - 0.012, -h / 2))
    box(aviso, Z, (2.0, 0.014, 0.69), lit(amber, 0.75), 0.005)
    graba(t, GIRO, lambda f: (deg(TABLON_G(f)), 0, 0))
    graba(aviso, "scale", lambda f: (AMBAR_K(f),) * 3)


def contorno_pieza(forma):
    """Borde de la pieza que va delante: pico, media luna o cuadrado, siempre hacia la izquierda."""
    a, b = 0.22, 0.335
    if forma == 0:
        izquierda = [(-0.03, b), (-0.29, 0.0), (-0.03, -b)]
    elif forma == 1:
        izquierda = [(0.05 - b * sin(pi * k / 18), b * cos(pi * k / 18)) for k in range(19)]
    else:
        izquierda = [(-0.26, b), (-0.26, -b)]
    return [(a, -b), (a, b), *izquierda]


def hacer_pieza(e, i):
    """Pieza grande de color con su relieve, dos remaches y la lengüeta de latón que muerde la ficha."""
    ve = group("Pieza a la vista", e)
    g = group("Pieza", ve)
    color, claro = ((OCRE, OCRE_2), (CIRUELA, CIRUELA_2), (PETROLEO, PETROLEO_2))[i]
    borde = contorno_pieza(i)
    cuelga(g, chapa([borde], 0.076, color, 0.015))
    cuelga(g, chapa([[(x * 0.62 - 0.01, z * 0.62) for x, z in borde]], 0.03, claro, 0.006), (0, -0.034, 0))
    for s in (-1, 1):
        cyl(g, (0.17, -0.042, s * 0.27), 0.028, 0.02, brass(), 0.006, FRONT, n=18)
    box(g, (0.255, -0.05, 0), (0.17, 0.028, 0.15), brass(), 0.01)
    graba(g, "location", lambda f: pieza_en(i, f))
    a = ENGANCHA_EN[i]
    vuelco = pista((a, 0.0), (a + 2, -26.0), (a + 4, 10.0), (a + 6, 0.0))
    graba(g, GIRO, lambda f: (0, deg(vuelco(f)), 0))
    visible(ve, ACCIONES["antepone"])


def hacer_carro(e):
    """Carro de plataforma con ruedas, asa de latón y su carga: una caja o, en `antepone`, las tres piezas."""
    g = group("Carro", e, (*CARRO, S))
    box(g, (0, 0, 0.2), (1.0, 0.6, 0.07), TINTA_2, 0.022)
    box(g, (0, 0, 0.238), (0.92, 0.52, 0.012), MADERA, 0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * 0.36, sy * 0.21, 0.075), 0.075, 0.06, GRAFITO, 0.016, FRONT, n=28)
            cyl(g, (sx * 0.36, sy * 0.21, 0.075), 0.032, 0.076, brass(), 0.006, FRONT, n=16)
            box(g, (sx * 0.36, sy * 0.21, 0.155), (0.07, 0.04, 0.05), GRIS, 0.008)
    for s in (-1, 1):
        cyl(g, (0.46, s * 0.22, 0.52), 0.022, 0.62, brass(), 0.006, n=16)
    cyl(g, (0.46, 0, 0.82), 0.026, 0.5, brass(), 0.008, FRONT, n=16)
    carga = group("Carga", g, (-0.08, 0, 0.246))
    box(carga, (0, 0, 0.17), (0.56, 0.42, 0.34), CARTON, 0.018)
    box(carga, (0, 0, 0.339), (0.54, 0.09, 0.008), CARTON_2, 0.003)
    box(carga, (0.0, -0.211, 0.17), (0.2, 0.008, 0.12), MARFIL, 0.003)
    visible(carga, (1, 68), (101, FIN))
    tiembla(g, (4, 9, (0, 2, 0)), (42, 47, (0, 2.5, 0)), (80, 88, (0, 2.5, 0)), (105, 111, (0, 2.5, 0)))


def hacer_tiesto(e):
    """Tiesto con una planta que se mece."""
    m = group("Tiesto", e, (*TIESTO, S))
    cyl(m, (0, 0, 0.15), 0.13, 0.3, BARRO, 0.025, top=0.175)
    ring(m, (0, 0, 0.29), 0.172, 0.02, BARRO)
    cyl(m, (0, 0, 0.297), 0.155, 0.016, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.29))
    ramas = ((10, 5, 0.8), (80, 15, 0.62), (155, 14, 0.7), (235, 16, 0.56), (300, 17, 0.62))
    for k, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.032, 0.095, 0.19), HOJA if k % 2 else HOJA_2, n=16)
    tiembla(mata, (5, 12, (3, 6, 0)), (28, 33, (3, 6, 0)), (42, 47, (4, 8, 0)), (62, 67, (2, 5, 0)),
            (92, 98, (3, 6, 0)), (105, 111, (5, 9, 0)), (116, 122, (3, 5, 0)))


def hacer_calle(e):
    """Suelo de cemento con juntas y raya de carga, y un palé con cartones plegados."""
    cyl(e, (0, 0, S - 0.006), 2.74, 0.012, CEMENTO, 0.004, n=112)
    for x in (-1.6, 0.0, 1.6):
        largo = (2.6 ** 2 - x * x) ** 0.5 - 0.17
        box(e, (x, -0.17 - largo / 2, S + 0.001), (0.016, largo, 0.005), CEMENTO_2, 0.001)
    box(e, (0, -1.28, S + 0.0015), (4.4, 0.016, 0.005), CEMENTO_2, 0.001)
    box(e, (0, -0.62, S + 0.002), (4.86, 0.06, 0.007), MARFIL, 0.002)
    p = group("Palé", e, (*PALE, S), (0, 0, deg(-7)))
    for y in (-0.2, 0, 0.2):
        box(p, (0, y, 0.04), (0.74, 0.08, 0.075), MADERA_2, 0.01)
    for k in range(5):
        box(p, (-0.3 + 0.15 * k, 0, 0.095), (0.115, 0.52, 0.035), MADERA, 0.008)
    for k in range(3):
        box(p, (0.015 * (k - 1), 0.01 * k, 0.135 + 0.043 * k), (0.62, 0.42, 0.04), CARTON if k % 2 else CARTON_2, 0.008,
            (0, 0, deg(4 * k - 4)))


def hacer_persona(e, papel, nombre, torso, pierna, piel, extra):
    """Persona articulada que sigue su papel. Devuelve el soporte."""
    raiz = group(nombre, e)
    c = group("Cuerpo", raiz, Z, Z, TALLA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pierna, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * papel.paso(f)), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, torso)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, torso, 0.02, top=0.072)
        cyl(b, (0, 0, -0.343), 0.066, 0.035, brass(rims), 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, GIRO, lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", papel.pies)
    graba(c, GIRO, lambda f: (0, 0, deg(papel.rumbo(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    return raiz


def aire_bata(c, n):
    """Bata larga con solapas, botones y bolsillos; bigote y pelo canos."""
    cyl(c, (0, 0, 0.42), 0.255, 0.36, GRIS, 0.03, top=0.222)
    box(c, (0, -0.236, 0.42), (0.018, 0.03, 0.32), GRIS_2, 0.005, (deg(-5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.055, -0.187, 0.82), (0.05, 0.03, 0.17), NIEBLA, 0.01, (deg(8), 0, deg(16 * s)))
        box(c, (s * 0.12, -0.216, 0.42), (0.11, 0.03, 0.12), GRIS_2, 0.012, (deg(-5), 0, deg(28 * s)))
        ball(n, (s * 0.045, -0.186, 0.085), (0.055, 0.025, 0.022), "#d9d5cd", n=14)
    for z in (0.56, 0.66):
        cyl(c, (0, -0.212, z), 0.017, 0.02, brass(), 0.004, FRONT, n=14)
    ball(n, (0, 0.06, 0.19), (0.21, 0.17, 0.19), "#d9d5cd")


def aire_operador(c, n):
    """Mono con cremallera, cinturón y bolsillo; pelo negro recogido y casco marfil con visera."""
    box(c, (0, -0.207, 0.7), (0.022, 0.03, 0.34), PORCELANA, 0.006, (deg(5), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.026, TINTA_2)
    cyl(c, (0, 0, 0.475), 0.228, 0.06, CARA, 0.012)
    box(c, (0, -0.226, 0.475), (0.08, 0.02, 0.055), brass(), 0.008)
    box(c, (0.11, -0.188, 0.77), (0.1, 0.03, 0.09), TINTA_2, 0.01, (deg(5), 0, deg(26)))
    ball(n, (0, 0.05, 0.14), (0.207, 0.175, 0.185), "#1d1a1f")
    ball(n, (0, 0.22, 0.05), (0.075, 0.07, 0.09), "#1d1a1f", n=16)
    ball(n, (0, 0.01, 0.235), (0.232, 0.232, 0.165), MARFIL, n=28)
    cyl(n, (0, -0.02, 0.215), 0.262, 0.026, MARFIL, 0.01, n=40)
    box(n, (0, 0.01, 0.395), (0.05, 0.3, 0.03), brass(), 0.012)


def hacer_linterna(e):
    """Linterna grande que alumbra hacia -z, con el origen en la mano. Devuelve el haz y el cristal encendido."""
    g = group("Linterna", e)
    cyl(g, Z, 0.044, 0.36, GRAFITO, 0.014, n=28)
    for z in (0.12, -0.1):
        cyl(g, (0, 0, z), 0.054, 0.034, brass(), 0.008, n=28)
    cyl(g, (0, 0, -0.205), 0.145, 0.13, OCRE, 0.018, n=40, top=0.07)
    ring(g, (0, 0, -CABEZAL + 0.004), 0.138, 0.02, brass())
    cyl(g, (0, 0, -CABEZAL), 0.125, 0.012, NIEBLA, 0.003, n=36)
    luz = group("Cristal encendido", g, (0, 0, -CABEZAL - 0.004))
    cyl(luz, Z, 0.122, 0.014, lit("#ffe9a8", 2.2), 0.003, n=36)
    largo = hypot(*resta(BLANCO, linterna_en(FIN))) - CABEZAL - 0.012
    rayo = material("#ffd978", 0.0, 0.4, 0.8)  # translúcido: deja ver la reja, la caja y la placa
    rayo.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.15
    haz = group("Haz", g, (0, 0, -CABEZAL - 0.01))
    cyl(haz, (0, 0, -largo / 2), 0.33, round(largo, 3), rayo, 0.002, n=56, top=0.115)
    return g, haz, luz


def anima_placa(e, datos, i, j):
    """Placa `j` del trastero `i`. La de la segunda puerta tiene una gemela encendida para cuando le da la luz."""
    ve = group("Placa a la vista", e)
    g = group("Placa", ve)
    if i == 1:
        apagada, viva = group("Apagada", g), group("Alumbrada", g)
        montar_placa(apagada, datos["placas"][0], PLACA_L, PLACA_H)
        montar_placa(viva, datos["encendida"], PLACA_L, PLACA_H)
        visible(apagada, (1, 126))
        visible(viva, (127, FIN))
    else:
        montar_placa(g, datos["placas"][j], PLACA_L, PLACA_H)
    graba(g, "location", lambda f: placa_en(i, j, f))
    if i == 0:
        visible(ve, (PLANTA_EN[j], FIN))
    if j == 0:
        marco = group("Resalte", g)
        cuelga(marco, datos["marco"], (0, 0.012, 0))
        visible(marco, (29, 36))


def anima_trasteros(e):
    datos = hacer_placas()
    for i in range(3):
        negro = hacer_persiana(e, i)
        hacer_cajas(e, i)
        if i == 1:
            visible(negro, (1, 125))
        for j in range(3 if i == 0 else 1):
            anima_placa(e, datos, i, j)
        ve = group("Ficha a la vista", e)
        g = group("Ficha", ve)
        montar_placa(g, datos["ficha"], FICHA_L, FICHA_H)
        cyl(g, (0, -0.036, -0.17), 0.026, 0.018, brass(), 0.005, FRONT, n=16)
        graba(g, "location", lambda f, i=i: ficha_en(i, f))
        tiembla(g, (62, 66, (0, 10 - 20 * (i % 2), 0)))
        visible(ve, (SALTA_EN[i], 100))


def anima_operador(e):
    ve = group("Técnico a la vista", e)
    hacer_persona(ve, TECNICO, "Técnico del operador", TINTA, TINTA, "#be7556", aire_operador)
    g, haz, luz = hacer_linterna(ve)
    graba(g, "location", linterna_en)
    graba(g, GIRO, lambda f: apunta(linterna_mira(f)))
    graba(haz, "scale", lambda f: (HAZ_K(f),) * 3)
    visible(luz, (124, FIN))
    visible(ve, ACCIONES["rendija"])


def anima_disco(e, giro):
    """Disco menta con su marca, de cara a la cámara."""
    g = group("Disco", e, DISCO, (0, 0, deg(giro)))
    cyl(g, Z, 0.31, 0.06, lit(mint, 0.8), 0.018, FRONT, n=56)
    ring(g, (0, -0.032, 0), 0.272, 0.015, PORCELANA, rot=FRONT)
    line(g, [(-0.12, -0.045, 0.0), (-0.035, -0.045, -0.09), (0.13, -0.045, 0.1)], 0.028, PORCELANA)
    crece = pista((91, HIDE), (92, 0.3), (95, 1.1), (97, 1.0), (100, 1.0), (101, HIDE))
    sale = pista((92, -0.45), (95, 0.0))
    graba(g, "scale", lambda f: (crece(f),) * 3)
    graba(g, "location", lambda f: suma(DISCO, (0, 0, sale(f))))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_calle(e)
    hacer_nave(e)
    anima_trasteros(e)
    hacer_tablon(e)
    for i in range(3):
        hacer_pieza(e, i)
    hacer_carro(e)
    hacer_tiesto(e)
    hacer_persona(e, BATA, "Encargado", GRIS, CARA, "#d9a07a", aire_bata)
    anima_operador(e)
    anima_disco(e, cfg.get("angle", CAMERA[2]) - ESC)
    return dict(ACCIONES)
