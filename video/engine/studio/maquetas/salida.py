"""La salida: un camino corto a los expedientes, uno largo hacia fuera que pasa por el proxy, y una sola puerta.

Isla de césped salvia. Delante a la izquierda, el puesto: un portátil enorme sobre un podio. Detrás, el archivador ocre
de expedientes. En el centro, la torre turquesa del proxy. El muro teja cruza la isla con una sola puerta, alineada con
la torre, y detrás está la web de fuera: un puesto de toldo violeta con un globo. Las peticiones son cartas marfil.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  caminos    1 la carta sale del portátil y salta al cruce (8)                                     reposo 9-10
            11 se ilumina losa a losa el camino corto; la carta lo mira y el archivador bota       reposo 19-20
            21 se ilumina el largo: torre (24) y puerta (26); la carta se vuelve hacia él          reposo 29-30
  dentro    31 el archivador bota (cae en 37) y entreabre el cajón de arriba                       reposo 39-40
            41 la carta va a saltos por el camino corto (46 y 49)                                  reposo 49-50
            51 entra en el cajón (53), que se cierra (55); la lámina vuelve (58) con disco menta   reposo 59-60
  parada    61 el toldo violeta se despliega (68) y el globo gira                                  reposo 70-71
            72 la carta salta del portátil a la ventanilla de la torre (79)                        reposo 81-82
            83 la torre se estira, mueve el brazo y lanza la carta: puerta (88), web (91)          reposo 91-92
  muro      93 el muro crece: tanda de abajo (97-100), tanda de arriba (98-101) y puerta (101)     reposo 103-104
           105 la torre lanza la carta, la puerta se abre (110), y llega a la web (115)            reposo 117
           118 otra carta sale recta del portátil, choca (123), rebota y cae (127); disco coral    reposo 129-130
  choca    131 la carta coge impulso y choca con el muro (138), que tiembla y suelta polvo         reposo 142
           143 cae al césped (147) y sale el disco coral (149)                                     reposo 150-154
  orden    155 la primera torre se apaga (158), se ladea (161) y humea                             reposo 164-165
           166 la carta llega a la primera (171), espera y rebota (175)                            reposo 175-176
           177 pasa a la segunda, que se yergue (180), y cruza (183) hasta la web (186); menta     reposo 187-188
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims, ring

CAMERA = (7.8, 1.35, 24, 30)
ACCIONES = dict(caminos=[1, 30], dentro=[31, 60], parada=[61, 92], muro=[93, 130], choca=[131, 154], orden=[155, 188])
# La carta en lo alto de sus arcos, el archivador en el aire, la lámina de vuelta, la torre estirada, la carta en la
# puerta, la segunda tanda del muro cayendo, los dos choques y la primera torre pasada de ladeo.
EXTREMOS = [6, 14, 26, 35, 52, 56, 68, 76, 87, 97, 109, 123, 125, 134, 138, 145, 161, 169, 174, 179, 182]
# El muro, ya crecido; la carta en el cruce; la primera torre, que solo está en `orden`.
LATE_ANCHORS = {"caminos": 8, "muro": 102, "orden": 155}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "proxy": (0.0418, -0.2971, 1.767),  # el tejadillo de la torre (siempre)
    "puerta": (0.2719, 0.8369, 1.572),  # el dintel del pórtico (siempre; en `muro`, desde la 101)
    "expedientes": (-2.0859, 0.5684, 1.732),  # lo alto del archivador (siempre)
    "puesto": (-1.2001, -1.9407, 1.072),  # la pantalla del portátil (siempre)
    "web": (0.7778, 1.8619, 2.092),  # el toldo (siempre; en `parada`, desde la 68)
    "caminos": (-0.5761, -0.8695, 0.628),  # la carta en el cruce (8-43)
    "dentro": (-1.9699, 0.3524, 1.432),  # el cajón de arriba (siempre)
    "parada": (0.0696, -0.4951, 0.967),  # la carta en la ventanilla de la torre (79-85 y 93-107)
    "muro": (1.4256, 0.5042, 1.392),  # el muro crecido, entre la puerta y el golpe (102-188)
    "choca": (2.1327, 0.2534, 0.872),  # donde la carta pega en el muro (123-124 y 138-142)
    "orden": (-0.8226, -1.2071, 1.8492),  # el tejado de la primera torre (155-188)
    "foco": (0.2741, 0.122, 1.0),  # entre la torre y la puerta
}

S = 0.372  # césped, sobre la tapa de la peana y su aro
FIN = ACCIONES["orden"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen e y, el fondo
GIRO = "rotation_euler"

SALVIA, SALVIA_2, SALVIA_3, FUERA = "#a9bfa0", "#8aa681", "#5f8a63", "#c6d3b4"
CREMA, MARFIL, TEJA, TEJA_2, TEJA_3, JUNTA = "#f4ead2", "#f1e7d0", "#b5583c", "#c56a4b", "#9f4a31", "#dcc3a2"
TURQUESA, TURQUESA_2, TURQUESA_3, LUZ_T = "#1f9a94", "#157570", "#54bdb4", "#2cc4ba"
OCRE, OCRE_2, OCRE_3, LUZ_O = "#c98f3a", "#dfae5e", "#97662a", "#f2b650"
VIOLETA, VIOLETA_2, LILA = "#7a5cc0", "#5b41a0", "#cfc4ec"
CIAN, CORAL, TINTA, TINTA_2 = "#27bfd2", "#e5604d", "#2f4f8f", "#203765"
CALIDA, GRIS, GRIS_2, MADERA, MADERA_2 = "#ffe3a6", "#8a929d", "#a9b0b9", "#c99b66", "#94683f"

# La línea del muro: pasa por la puerta con giro LINDE. Su eje x va a la derecha y hacia delante; su eje y, hacia fuera.
LINDE = -42.0
AFUERA = (-sin(deg(LINDE)), cos(deg(LINDE)))
LEJOS = 1.1
PUERTA = (AFUERA[0] * LEJOS, AFUERA[1] * LEJOS)
VANO, LADO, LARGO, FILA = 0.45, 0.62, 0.47, 0.165  # medio vano; donde empieza el ladrillo; ladrillo; hilada

PUESTO, PODIO, PUESTO_G = (-1.84, -1.5), 0.3, 12.0
CRUCE = (-0.88, -0.56)
ARCHIVO, ARCHIVO_G, CAJON_Z = (-1.75, 1.45), 16.0, 0.89
TORRE, TORRE_G = (0.0, 0.0), -16.0
WEB, WEB_G = (1.52, 1.68), -10.0
CORTO = [(-1.05, -0.07), (-1.26, 0.38), (-1.49, 0.82)]
RAMAL = [(-0.42, -1.0), (0.12, -1.02), (0.6, -0.74), (0.88, -0.24), (0.88, 0.3)]
LOSA = S + 0.056  # donde se apoya una carta en el camino
CARTA_L, CARTA_H = 0.56, 0.38


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def bote(*golpes):
    """Lo que se añade a la altura: en cada golpe (pose, fuerza) la pieza se aplasta, se estira y vuelve."""
    def valor(f):
        return sum({g: -0.6 * n, g + 1: -n, g + 2: 0.6 * n, g + 3: -0.2 * n}.get(f, 0.0) for g, n in golpes)
    return valor


def temblor(*golpes):
    """Vaivén que se apaga: suma de golpes (pose, duración, amplitud)."""
    def valor(f):
        total = 0.0
        for a, dura, amplitud in golpes:
            if a < f < a + dura:
                t = (f - a) / dura
                total += amplitud * sin(3 * pi * t) * (1 - t)
        return total
    return valor


def coloca(p, sitio, rx=0.0, ry=0.0, rz=0.0, talla=(1, 1, 1)):
    """Un punto de una pieza en la escena, con los giros en el orden de Blender."""
    x, y, z = (a * b for a, b in zip(p, talla))
    y, z = gira((y, z), rx)
    z, x = gira((z, x), ry)
    x, y = gira((x, y), rz)
    return x + sitio[0], y + sitio[1], z + sitio[2]


def anchos(k, talla=1.0):
    """Escala de una pieza que se aplasta o se estira conservando el volumen a ojo."""
    return talla * (1.5 - 0.5 * k), talla * (1.5 - 0.5 * k), talla * k


def en_puesto(x, y, z):
    return coloca((x, y, z), (*PUESTO, S + PODIO), rz=PUESTO_G)


def en_muro(x, y, z=0.0):
    return coloca((x, y, z), (*PUERTA, S), rz=LINDE)


def en_web(x, y, z):
    return coloca((x, y, z), (*WEB, S), rz=WEB_G)


def curva(d, *claves):
    """Rellena `d` con una curva que pasa por [(pose, punto)] sin pararse en ninguno."""
    poses, sitios = [c[0] for c in claves], [c[1] for c in claves]
    sitios = [sitios[0], *sitios, sitios[-1]]
    for i, (a, b) in enumerate(zip(poses, poses[1:])):
        p0, p1, p2, p3 = sitios[i:i + 4]
        for f in range(a, b + 1):
            t = (f - a) / (b - a)
            d[f] = tuple(0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t
                                + (3 * q - p - 3 * r + s) * t ** 3) for p, q, r, s in zip(p0, p1, p2, p3))


def salto(d, a, b, desde, hasta, altura):
    d.update(valores_lanza(a, b, desde, hasta, altura))


def relleno(d):
    """Función de la pose que, donde `d` no dice nada, se queda en lo último que dijo."""
    lleno, ultimo = {}, d[min(d)]
    for f in range(1, FIN + 1):
        ultimo = lleno[f] = d.get(f, ultimo)
    return lleno.__getitem__


# Las torres: altura (1 en reposo), ladeo y brazo. La primera solo sale en `orden`.
TORRE_K = pista((22, 1.0), (23, 0.93), (25, 1.12), (27, 0.97), (28, 1.0), (78, 1.0), (79, 0.95), (80, 0.9), (81, 1.0),
                (83, 1.0), (84, 0.84), (86, 1.15), (88, 0.96), (90, 1.0), (97, 1.0), (98, 0.94), (100, 1.05),
                (102, 1.0),
                (104, 1.0), (106, 0.84), (108, 1.15), (110, 0.96), (112, 1.0), (154, 1.0), (155, 0.8), (176, 0.8),
                (177, 0.75), (180, 1.0), (181, 1.13), (183, 0.97), (185, 1.0))
TORRE_B = pista((22, 9.0), (23, 0.0), (26, 138.0), (28, 128.0), (30, 128.0), (31, 9.0), (83, 9.0), (84, 4.0),
                (87, 168.0), (89, 150.0), (92, 150.0), (93, 9.0), (105, 9.0), (106, 4.0), (109, 168.0), (111, 150.0),
                (113, 150.0), (117, 9.0), (154, 9.0), (155, 6.0), (179, 0.0), (180, 155.0), (182, 168.0), (184, 150.0))
PRIMERA_K = pista((155, 1.0), (157, 1.1), (159, 0.9), (161, 0.97), (163, 0.95), (170, 0.95), (172, 0.9), (174, 0.95))
PRIMERA_R = pista((157, 0.0), (161, -16.0), (163, -11.0), (164, -12.0), (170, -12.0), (172, -17.0), (174, -11.0),
                  (175, -12.0))
PRIMERA_B = pista((156, 128.0), (157, 140.0), (161, -14.0), (163, 8.0), (164, 2.0), (171, 2.0), (173, 20.0), (175, 2.0))


def torre(f):
    """(sitio, ladeo, giro, talla) de la torre del proxy."""
    return (*TORRE, S + 0.035), 0.0, TORRE_G, anchos(TORRE_K(f))


def primera(f):
    r = PRIMERA_R(f)  # se ladea sobre el canto de su zócalo
    return (*CRUCE, S + 0.035 + 0.35 * sin(deg(abs(r)))), r, TORRE_G, anchos(PRIMERA_K(f))


REPISA = (0.0, -0.49, 0.425)


def en_repisa(cual, f):
    sitio, r, g, talla = cual(f)
    return coloca(REPISA, sitio, 0.0, r, g, talla)


# El archivador y su cajón de arriba.
ARCHIVO_Z = pista((15, 0.0), (17, 0.13), (18, 0.0), (32, 0.0), (35, 0.27), (37, 0.0), (38, 0.05), (39, 0.0))
ARCHIVO_K = bote((18, 0.07), (32, 0.1), (37, 0.1), (55, 0.1))
CAJON = pista((32, 0.0), (37, 0.44), (39, 0.38), (51, 0.38), (53, 0.43), (55, 0.0))


def en_archivo(p, f):
    return coloca(p, (*ARCHIVO, S + ARCHIVO_Z(f)), 0.0, 0.0, ARCHIVO_G, anchos(1 + ARCHIVO_K(f)))


def en_cajon(f):
    return en_archivo((0.0, -0.25 - CAJON(f), CAJON_Z + 0.09), f)


# Las cartas: (sitio de su canto de abajo, giros, talla). La primera va bien; la segunda es la que choca.
TECLADO = en_puesto(0.0, -0.1, 0.076)
PANTALLA_C = en_puesto(0.0, 0.2, 0.2)
EN_CRUCE = (*CRUCE, LOSA)
REBOTE = (-0.36, -1.02, S + 0.04)
GIRADA = (0.78, -0.42, S + 0.72)
MOSTRADOR = en_web(-0.02, -0.16, 0.905)


def _por_la_puerta(d, sale, *poses):
    """De la repisa de la torre, rodeándola por la derecha, a la puerta y al mostrador de la web."""
    if poses[0] == sale + 2:
        poses = (sale + 1, *poses)
        rodeo = (0.44, -0.74, S + 0.66), GIRADA
    else:
        rodeo = (GIRADA,)
    curva(d, (sale, en_repisa(torre, sale)), *zip(poses, (*rodeo, en_muro(0, -0.3, 0.3), en_muro(0, 0.34, 0.42),
                                                          en_web(-0.24, -0.5, 1.06), MOSTRADOR)))


def _carta_buena():
    d = {1: PANTALLA_C, 2: mezcla(PANTALLA_C, TECLADO, 0.6), 3: TECLADO, 4: TECLADO}
    salto(d, 4, 8, TECLADO, EN_CRUCE, 1.0)
    for a, b, h in ((12, 15, 0.3), (16, 18, 0.14), (22, 25, 0.3), (26, 28, 0.14), (36, 39, 0.24)):
        salto(d, a, b, EN_CRUCE, EN_CRUCE, h)
    uno, dos = ((*p, LOSA) for p in CORTO[:2])
    salto(d, 42, 46, EN_CRUCE, uno, 0.42)
    salto(d, 46, 49, uno, dos, 0.36)
    salto(d, 50, 53, dos, en_cajon(53), 0.8)
    d.update({f: en_cajon(f) for f in range(53, 61)})
    d.update({61: TECLADO})
    salto(d, 73, 79, TECLADO, en_repisa(torre, 79), 1.0)
    d.update({f: en_repisa(torre, f) for f in (*range(79, 86), *range(93, 108))})
    _por_la_puerta(d, 85, 87, 88, 89, 90, 91)
    _por_la_puerta(d, 107, 109, 110, 112, 113, 115)
    d.update({155: TECLADO})
    salto(d, 167, 171, TECLADO, en_repisa(primera, 171), 0.9)
    d.update({f: en_repisa(primera, f) for f in (171, 172)})
    salto(d, 172, 175, en_repisa(primera, 172), REBOTE, 0.55)
    salto(d, 177, 180, REBOTE, en_repisa(torre, 180), 0.6)
    _por_la_puerta(d, 181, 182, 183, 184, 185, 186)
    return relleno(d)


RESPALDO = -13.0  # las cartas de pie se recuestan un poco hacia el fondo, de cara a la cámara
CARTA_P = _carta_buena()
CARTA_X = pista((1, RESPALDO), (4, RESPALDO), (6, 14.0), (8, RESPALDO), (50, RESPALDO), (53, -78.0), (60, -78.0),
                (61, RESPALDO))
CARTA_Y = pista((11, 0.0), (13, -14.0), (16, -7.0), (20, -7.0), (23, 14.0), (26, 7.0), (30, 7.0), (31, 0.0), (42, 0.0),
                (44, -13.0), (46, 0.0), (48, -11.0), (49, 0.0), (73, 0.0), (76, 15.0), (79, 0.0), (85, 0.0), (87, 14.0),
                (89, 0.0), (107, 0.0), (109, 14.0), (111, 0.0), (167, 0.0), (169, 15.0), (171, -12.0), (172, -17.0),
                (174, 20.0), (175, 0.0), (177, 0.0), (179, 13.0), (181, 0.0), (182, 14.0), (183, 0.0))
CARTA_Z = pista((1, PUESTO_G), (4, PUESTO_G), (8, 0.0), (11, 0.0), (14, -46.0), (20, -46.0), (21, -46.0), (25, 48.0),
                (30, 48.0), (31, -30.0), (49, -20.0), (53, ARCHIVO_G), (60, ARCHIVO_G), (61, PUESTO_G), (73, PUESTO_G),
                (79, TORRE_G), (85, TORRE_G), (88, LINDE), (89, LINDE), (91, WEB_G), (92, WEB_G), (93, TORRE_G),
                (107, TORRE_G), (110, LINDE), (112, LINDE), (115, WEB_G), (154, WEB_G), (155, PUESTO_G),
                (167, PUESTO_G),
                (171, TORRE_G), (172, TORRE_G), (175, 14.0), (177, 14.0), (180, TORRE_G), (181, TORRE_G), (183, LINDE),
                (184, LINDE), (186, WEB_G))
CARTA_T = pista((1, 0.3), (3, 1.0))
CARTA_K = bote((3, 0.16), (8, 0.2), (15, 0.12), (25, 0.12), (41, 0.16), (46, 0.14), (49, 0.12), (72, 0.18), (79, 0.16),
               (91, 0.1), (115, 0.14), (166, 0.18), (176, 0.16))


def ladeada(p, grados, sube=0.0):
    """Al ladearse, la carta gira sobre una esquina: el centro de su canto sube para no clavarla."""
    return p[0], p[1], p[2] + sube + CARTA_L / 2 * sin(deg(abs(grados)))


WEB_K = bote((67, 0.07), (90, 0.06), (114, 0.07), (185, 0.07))


def carta(f):
    p, lado = CARTA_P(f), CARTA_Y(f)
    if f <= 60 or 173 <= f <= 180:
        p = ladeada(p, lado)
    elif f in (91, 92) or 115 <= f <= 154 or f >= 186:  # en el mostrador, que bota con ella
        p = ladeada(p, 0, 0.905 * WEB_K(f))
    return p, CARTA_X(f), lado, CARTA_Z(f), anchos(1 + CARTA_K(f), CARTA_T(f))


GOLPE_X = 1.95
TOPE = en_muro(GOLPE_X, -0.2, 0.34)  # donde pega de plano, lejos de la puerta
CAIDA = en_muro(1.97, -0.8, 0.04)


def _carta_mala():
    d = {1: TECLADO, 116: PANTALLA_C, 117: mezcla(PANTALLA_C, TECLADO, 0.6), 118: TECLADO}
    salto(d, 119, 123, TECLADO, TOPE, 0.08)
    d[124] = TOPE
    salto(d, 124, 127, TOPE, CAIDA, 0.35)
    salto(d, 127, 129, CAIDA, CAIDA, 0.1)
    atras = en_puesto(-0.24, -0.1, 0.076)
    d.update({131: TECLADO, 132: mezcla(TECLADO, atras, 0.35), 133: mezcla(TECLADO, atras, 0.85), 134: atras})
    salto(d, 134, 138, atras, TOPE, 0.08)
    baja = (TOPE[0], TOPE[1], TOPE[2] - 0.13)
    d.update({139: TOPE, 140: mezcla(TOPE, baja, 0.4), 141: mezcla(TOPE, baja, 0.85), 142: baja, 143: baja})
    salto(d, 143, 147, baja, CAIDA, 0.45)
    salto(d, 147, 149, CAIDA, CAIDA, 0.12)
    return relleno(d)


MALA_P = _carta_mala()
MALA_X = pista((119, RESPALDO), (123, 0.0), (124, 0.0), (127, -84.0), (130, -84.0), (131, RESPALDO), (134, RESPALDO),
               (138, 0.0), (143, 0.0), (147, -84.0))
MALA_Y = pista((119, 0.0), (121, 12.0), (123, 0.0), (131, 0.0), (134, -20.0), (136, 14.0), (138, 0.0), (139, 7.0),
               (141, -6.0), (142, 0.0))
MALA_Z = pista((119, PUESTO_G), (123, LINDE), (124, LINDE), (127, -24.0), (130, -24.0), (131, PUESTO_G),
               (134, PUESTO_G), (138, LINDE), (143, LINDE), (147, -24.0))
MALA_T = pista((116, 0.3), (118, 1.0))
MALA_K = bote((118, 0.16), (123, 0.2), (132, 0.14), (138, 0.22))


def carta_mala(f):
    p = ladeada(MALA_P(f), MALA_Y(f) if f <= 137 else 0)
    return p, MALA_X(f), MALA_Y(f), MALA_Z(f), anchos(1 + MALA_K(f), MALA_T(f))


# La lámina de expedientes: sale del archivador y se apoya en la pantalla.
LAMINA = {}
curva(LAMINA, (55, en_archivo((0, -0.46, 1.0), 60)), (56, (-1.8, 0.1, 2.05)), (57, (-1.84, -1.1, 1.75)),
      (58, en_puesto(0.0, 0.17, 0.08)))
LAMINA_P = relleno(LAMINA)
LAMINA_X = pista((55, 0.0), (56, 24.0), (58, -16.0))


# El muro: cada lado tiene dos paños, y cada paño, una tanda que crece del suelo y otra que cae encima.
def crece(a):
    """Talla de la tanda de abajo: nada en la 93, y desde `a` sube, se pasa y se asienta en cuatro poses."""
    sube = pista((a, 0.1), (a + 3, 1.14), (a + 4, 1.0))
    return lambda f: (HIDE,) * 3 if f == 93 or 93 < f < a else (1, 1, sube(f) if f >= a else 1)


def cae_encima(a):
    """Altura sobre su sitio de la tanda de arriba: aparece en `a` y golpea en `a + 3`."""
    def valor(f):
        return 1.15 * (1 - ((f - a) / 3) ** 2) if a <= f < a + 3 else 0.05 if f == a + 4 else 0.0
    return valor


PANOS = [(-1, 0), (1, 0), (-1, 1), (1, 1)]  # (lado, paño), de la puerta hacia fuera
PORTAL_K = pista((95, 0.1), (99, 1.12), (100, 0.97), (101, 1.0))
HOJAS = pista((25, 0.0), (27, 20.0), (28, 6.0), (29, 0.0), (84, 0.0), (87, 110.0), (89, 102.0), (92, 102.0), (93, 0.0),
              (106, 0.0), (109, 110.0), (111, 102.0), (114, 102.0), (116, 0.0), (179, 0.0), (182, 110.0), (184, 102.0))
TIEMBLA = temblor((122, 7, 8.0), (137, 8, 11.0))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        proxy=coloca((0.0, -0.3, 1.36), *torre(1)[:1], rz=TORRE_G),
        puerta=en_muro(0.0, -0.22, 1.2),
        expedientes=en_archivo((0.05, -0.1, 1.36), 1),
        puesto=en_puesto(0.0, 0.22, 0.4),
        web=en_web(0.0, -0.3, 1.72),
        caminos=(CRUCE[0], CRUCE[1], LOSA + 0.2),
        dentro=en_archivo((0.0, -0.34, CAJON_Z + 0.17), 1),
        parada=coloca((0.0, -0.5, 0.56), *torre(1)[:1], rz=TORRE_G),
        muro=en_muro(1.2, -0.18, 1.02),
        choca=en_muro(GOLPE_X, -0.2, 0.5),
        orden=coloca((0.0, -0.3, 1.4), primera(188)[0], ry=-12.0, rz=TORRE_G),
        foco=(0.3, 0.0, 1.0),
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
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def brota(ob, *tramos):
    """Sale de golpe en `a` y se queda hasta `b`, [(a, b)]: se pasa de talla y se asienta en tres poses."""
    def talla(f):
        for a, b in tramos:
            if a <= f <= b:
                return {0: 0.45, 1: 1.0, 2: 1.16}.get(f - a, 1.0)
        return HIDE
    graba(ob, "scale", lambda f: (talla(f),) * 3)


def gira_z(ob, valor, rx=0.0):
    graba(ob, GIRO, lambda f: (rx, 0, deg(valor(f))))


# Piezas ----------------------------------------------------------------------------------------------

EJE_X = (0, pi / 2, 0)


def chapa(par, contorno, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.008):
    """Pieza plana de un solo contorno (x, y). El canto redondeado crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def hacer_suelo(e):
    """Césped de dos tonos, caminos de losas crema y sus gemelas encendidas, que brotan en cadena."""
    cyl(e, (0, 0, S - 0.02), 2.88, 0.04, SALVIA, 0.012, n=112)
    medio = pi / 2 + deg(LINDE)
    abre = pi / 2 - 0.398
    chapa(e, [(2.84 * cos(medio - abre + 2 * abre * i / 60), 2.84 * sin(medio - abre + 2 * abre * i / 60))
              for i in range(61)], 0.02, FUERA, (0, 0, S - 0.003), nombre="Césped de fuera")

    def losa(par, sitio, giro, dims, color, alto):
        box(par, (*sitio, S + alto / 2), (*dims, alto), color, 0.016, (0, 0, deg(giro)), "Losa")

    def encendida(sitio, giro, dims, color, *tramos):
        g = group("Losa encendida", e, (*sitio, S), (0, 0, deg(giro)))
        box(g, (0, 0, 0.026), (dims[0] + 0.03, dims[1] + 0.03, 0.052), lit(color, 0.75), 0.018)
        brota(g, *tramos)

    losa(e, (-1.35, -0.93), -41, (0.5, 0.3), CREMA, 0.03)
    losa(e, CRUCE, -12, (0.5, 0.42), CREMA, 0.042)
    for i, p in enumerate(CORTO):
        losa(e, p, 28, (0.54, 0.34), CREMA, 0.034)
        encendida(p, 28, (0.54, 0.34), LUZ_O, (11 + 2 * i, 60))
    camino, tras = gira((1, 0), 26), (TORRE[0] + 0.69 * AFUERA[0], TORRE[1] + 0.69 * AFUERA[1])
    cerca = CRUCE[0] + 0.38 * camino[0], CRUCE[1] + 0.38 * camino[1]
    largo = [(cerca, 26 - 90, (0.5, 0.25)), (tras, LINDE, (0.5, 0.26)), (PUERTA, LINDE, (0.84, 0.44))]
    for i, (p, g, dims) in enumerate(largo):
        losa(e, p, g, dims, CREMA, 0.034)
        encendida(p, g, dims, LUZ_T, ((21, 25, 26)[i], 30), (73 + i, 92), (105 + i, 130), (179 + i, FIN))
    cyl(e, (*TORRE, S + 0.0165), 0.5, 0.033, CREMA, 0.012, n=64)
    plaza = group("Plaza encendida", e, (*TORRE, S))
    cyl(plaza, (0, 0, 0.025), 0.52, 0.05, lit(LUZ_T, 0.75), 0.014, n=64)
    brota(plaza, (23, 30), (74, 92), (106, 130), (180, FIN))
    ramal = group("Ramal de la primera torre", e)
    for (x, y), g in zip(RAMAL, (-90, -80, -48, -20, 8)):
        losa(ramal, (x, y), g, (0.44, 0.34), CREMA, 0.038)
    visible(ramal, (155, FIN))
    for x, y, k in ((-2.5, -0.35, 1.0), (-2.45, 0.35, 0.9), (-0.8, 1.35, 1.1), (0.62, -2.45, 1.0)):
        for a, incl, alto in ((20, 0, 0.19), (140, 22, 0.15), (260, 24, 0.14)):
            cyl(e, (x + 0.045 * cos(deg(a)), y + 0.045 * sin(deg(a)), S + alto * k * 0.46), 0.034, alto * k, SALVIA_3,
                0.002, (0, deg(incl), deg(a)), "Brizna", 10, 0.004)


def hacer_puesto(e):
    """El portátil enorme, sobre un podio con canto de latón. Bota cada vez que suelta o recibe algo."""
    cyl(e, (*PUESTO, S + 0.06), 0.64, 0.12, CARA, 0.025, n=72)
    cyl(e, (*PUESTO, S + PODIO / 2 + 0.05), 0.59, PODIO - 0.1, PORCELANA, 0.035, n=72)
    ring(e, (*PUESTO, S + 0.13), 0.598, 0.014, brass())
    g = group("Portátil", e, (*PUESTO, S + PODIO), (0, 0, deg(PUESTO_G)))
    box(g, (0, -0.02, 0.036), (1.02, 0.66, 0.064), PORCELANA, 0.026)
    box(g, (0, 0.06, 0.068), (0.88, 0.3, 0.012), TINTA_2, 0.005)
    for fila in range(3):
        for i in range(3):
            box(g, (-0.285 + i * 0.285, -0.03 + fila * 0.09, 0.073), (0.265, 0.07, 0.014), NIEBLA, 0.005, name="Tecla")
    box(g, (0, -0.22, 0.069), (0.3, 0.16, 0.01), NIEBLA, 0.004)
    cyl(g, (0, 0.3, 0.075), 0.026, 0.8, CARA, 0.008, EJE_X, n=20)
    t = group("Tapa", g, (0, 0.3, 0.075), (deg(-16), 0, 0))
    box(t, (0, 0.0, 0.335), (1.02, 0.05, 0.64), PORCELANA, 0.022)
    box(t, (0, -0.023, 0.345), (0.92, 0.014, 0.54), PANTALLA, 0.006)
    box(t, (0, -0.031, 0.56), (0.84, 0.01, 0.07), lit(CIAN, 0.9), 0.004)
    for x, z, ancho, alto in ((-0.22, 0.34, 0.38, 0.26), (0.21, 0.42, 0.4, 0.1), (0.15, 0.28, 0.28, 0.1)):
        box(t, (x, -0.031, z), (ancho, 0.01, alto), NIEBLA, 0.004)
    k = bote((4, 0.16), (58, 0.14), (73, 0.14), (118, 0.16), (133, 0.16), (167, 0.14))
    graba(g, "scale", lambda f: anchos(1 + k(f)))


def hacer_archivador(e):
    """El archivador ocre: tres cajones con tirador y tarjetero; el de arriba se abre de verdad."""
    a = group("Archivador", e)
    for x in (-0.33, 0.33):
        for y in (-0.22, 0.22):
            box(a, (x, y, 0.035), (0.1, 0.1, 0.07), CARA, 0.015)
    box(a, (0, 0, 0.66), (0.84, 0.6, 1.2), OCRE, 0.03)
    box(a, (0, 0, 1.28), (0.9, 0.66, 0.06), OCRE_2, 0.02)
    box(a, (0, -0.299, CAJON_Z + 0.165), (0.7, 0.012, 0.3), CARA, 0.004)
    for z in (0.3, 0.685):  # refuerzos del costado que se ve
        box(a, (-0.421, 0, z), (0.014, 0.44, 0.28), OCRE_3, 0.005)
    for x, alto, color in ((-0.24, 0.2, TINTA), (-0.15, 0.24, MARFIL), (-0.06, 0.18, SALVIA_3)):  # carpetas encima
        box(a, (x, 0.08, 1.305 + alto / 2), (0.075, 0.34, alto), color, 0.012)

    def frente(par, y):
        box(par, (0, y, 0.17), (0.76, 0.05, 0.34), OCRE_2, 0.02)
        box(par, (0, y - 0.027, 0.17), (0.66, 0.012, 0.25), OCRE, 0.005)
        box(par, (0, y - 0.036, 0.235), (0.26, 0.014, 0.075), brass(), 0.005)
        box(par, (0, y - 0.042, 0.235), (0.21, 0.01, 0.045), MARFIL, 0.003)
        cyl(par, (0, y - 0.075, 0.115), 0.022, 0.3, brass(), 0.008, EJE_X, n=20)
        for s in (-1, 1):
            cyl(par, (s * 0.12, y - 0.052, 0.115), 0.016, 0.05, brass(), 0.004, FRONT, n=14)

    for z in (0.11, 0.5):
        frente(group("Cajón cerrado", a, (0, 0, z)), -0.322)
    c = group("Cajón", a, (0, 0, CAJON_Z))
    frente(c, -0.322)
    box(c, (0, -0.1, 0.05), (0.64, 0.385, 0.03), MADERA, 0.006)
    for s in (-1, 1):
        box(c, (s * 0.315, -0.1, 0.15), (0.03, 0.375, 0.2), OCRE_3, 0.006)
    graba(c, "location", lambda f: (0, -CAJON(f), CAJON_Z))
    graba(a, "location", lambda f: (*ARCHIVO, S + ARCHIVO_Z(f)))
    graba(a, "scale", lambda f: anchos(1 + ARCHIVO_K(f)))
    meneo = temblor((15, 4, 5), (32, 8, 8), (54, 6, 7))
    graba(a, GIRO, lambda f: (0, deg(meneo(f)), deg(ARCHIVO_G)))


def hacer_torre(e, nombre, estado, brazo, apagada):
    """La torre turquesa: zócalo, ventanilla abierta con su repisa, tejadillo, farol y brazo de señales."""
    ve = group(nombre + " a la vista", e)
    t = group(nombre, ve)
    box(t, (0, 0, 0.034), (0.72, 0.72, 0.132), CARA, 0.022)
    box(t, (0, 0, 0.38), (0.62, 0.62, 0.58), TURQUESA, 0.03)
    box(t, (0, -0.308, 0.27), (0.44, 0.022, 0.25), TURQUESA_2, 0.008)
    box(t, (0, -0.005, 0.13), (0.645, 0.645, 0.035), brass(), 0.01)
    box(t, (0, -0.005, 0.655), (0.66, 0.66, 0.045), brass(), 0.012)
    for x in (-1, 1):
        for y in (-1, 1):
            box(t, (x * 0.265, y * 0.265, 0.9), (0.09, 0.09, 0.46), TURQUESA, 0.016)
    fondo = group("Luz de dentro", t)
    box(fondo, (0, 0.268, 0.9), (0.44, 0.03, 0.44), lit(CALIDA, 0.9), 0.006)
    box(t, (0.268, 0, 0.9), (0.03, 0.44, 0.44), TURQUESA_2, 0.006)
    box(t, (0, 0, 1.19), (0.64, 0.64, 0.14), TURQUESA, 0.026)
    box(t, (0, -0.318, 1.19), (0.46, 0.016, 0.045), brass(), 0.005)
    cyl(t, (0, 0, 1.28), 0.58, 0.05, TURQUESA_2, 0.014, (0, 0, pi / 4), n=4)
    cyl(t, (0, 0, 1.44), 0.545, 0.28, TURQUESA_3, 0.016, (0, 0, pi / 4), n=4, top=0.13)
    cyl(t, (0, 0, 1.6), 0.1, 0.06, brass(), 0.012, n=28)
    bombilla = group("Farol encendido", t)
    ball(bombilla, (0, 0, 1.7), 0.1, lit(CALIDA, 1.5), n=24)
    # Repisa de la ventanilla, con dos ménsulas: ahí se posan las cartas.
    box(t, (0, -0.435, 0.4), (0.6, 0.27, 0.045), MARFIL, 0.014)
    for s in (-1, 1):
        box(t, (s * 0.2, -0.38, 0.33), (0.045, 0.14, 0.1), brass(), 0.01)
    # Brazo de señales, en el costado izquierdo.
    box(t, (-0.4, 0, 1.19), (0.2, 0.09, 0.09), brass(), 0.014)
    cyl(t, (-0.5, -0.01, 1.19), 0.075, 0.13, CARA, 0.014, FRONT, n=28)
    b = group("Brazo", t, (-0.5, -0.09, 1.19))
    box(b, (0, 0, -0.27), (0.1, 0.05, 0.54), MARFIL, 0.016)
    box(b, (0, -0.005, -0.32), (0.108, 0.05, 0.09), TURQUESA, 0.01)
    cyl(b, (0, 0, -0.6), 0.15, 0.055, TURQUESA_3, 0.016, FRONT, n=40)
    cyl(b, (0, -0.02, -0.6), 0.095, 0.03, PORCELANA, 0.008, FRONT, n=36)
    cyl(b, (0, -0.03, 0), 0.05, 0.03, brass(), 0.008, FRONT, n=24)
    graba(b, GIRO, lambda f: (0, deg(brazo(f)), 0))
    graba(t, "location", lambda f: estado(f)[0])
    graba(t, GIRO, lambda f: (0, deg(estado(f)[1]), deg(estado(f)[2])))
    graba(t, "scale", lambda f: estado(f)[3])
    if not apagada:
        p = group("Quien atiende", t, (0, -0.1, 0.5))
        cyl(p, (0, 0, 0.1), 0.17, 0.24, TURQUESA_3, 0.05, n=32, top=0.11)
        cyl(p, (0, 0, 0.23), 0.05, 0.06, "#8f5b3e", n=20)
        n = group("Cabeza", p, (0, 0, 0.24))
        ball(n, (0, 0, 0.1), (0.125, 0.12, 0.13), "#8f5b3e")
        ball(n, (0, 0.04, 0.125), (0.132, 0.11, 0.122), "#231f26")
        for s in (-1, 1):
            ball(n, (s * 0.046, -0.112, 0.105), (0.014, 0.009, 0.019), ink, n=12)
        mira = pista((1, -30.0), (11, -30.0), (14, -36.0), (20, -36.0), (23, 10.0), (26, 34.0), (30, 34.0), (31, -36.0),
                     (60, -36.0), (61, 40.0), (71, 40.0), (74, -36.0), (79, 0.0), (84, 0.0), (88, 46.0), (92, 46.0),
                     (93, 0.0), (97, 44.0), (103, 30.0), (106, 0.0), (110, 46.0), (116, 46.0), (120, -20.0),
                     (123, 46.0), (130, 46.0), (131, -40.0), (134, -40.0), (138, 46.0), (154, 46.0), (155, -40.0),
                     (176, -40.0), (180, 0.0), (184, 46.0))
        gira_z(n, mira)
        return
    visible(ve, (155, FIN))
    visible(bombilla, (1, 157))
    visible(fondo, (1, 157))
    sin_luz = group("Farol apagado", t)
    ball(sin_luz, (0, 0, 1.7), 0.1, GRIS, n=24)
    visible(sin_luz, (158, FIN))
    persiana = group("Persiana", t, (0, -0.3, 1.12))
    for i in range(5):
        box(persiana, (0, 0, -0.045 - i * 0.088), (0.43, 0.03, 0.082), GRIS if i % 2 else GRIS_2, 0.009, name="Lama")
    baja = pista((157, 0.04), (160, 1.06), (161, 0.95), (162, 1.0))
    graba(persiana, "scale", lambda f: (1, 1, baja(f)))


def hacer_humo(e):
    """Bolas grises que salen del tejado de la primera torre, suben, crecen y se deshacen."""
    for i in range(6):
        g = group("Humo", e)
        ball(g, Z, 1, GRIS if i % 2 else GRIS_2, n=24)

        def avance(f, i=i):
            t = (min(f, 186) - 158 - 2.5 * i) / 15
            return t % 1 if t > 0 else 0.0

        def sitio(f, i=i, a=avance):
            t = a(f)
            x, y, z = coloca((0, 0, 1.66), *primera(f)[:1], ry=PRIMERA_R(f), rz=TORRE_G)
            return x - 0.18 * t + 0.1 * sin(5 * t + 2 * i), y + 0.12, z + 0.08 + 0.92 * t

        graba(g, "location", sitio)
        graba(g, "scale", lambda f, a=avance: (max(HIDE, 0.21 * sin(pi * a(f)) ** 0.6 if a(f) else 0),) * 3)


def hacer_muro(e):
    """El muro teja, a los dos lados de un pórtico crema con dos hojas azules."""
    m = group("Muro", e, (*PUERTA, S), (0, 0, deg(LINDE)))
    for s in (-1, 1):
        box(m, (s * (LADO + 2 * LARGO), 0, 0.02), (4 * LARGO + 0.02, 0.38, 0.05), JUNTA, 0.012, name="Zarpa")
    lados = {}
    for s in (-1, 1):
        lados[s] = group("Lado", m)
        if s > 0:
            graba(lados[s], GIRO, lambda f: (deg(-max(TIEMBLA(f), 0.3 * TIEMBLA(f))), 0, 0))
    tonos = (TEJA, TEJA_2, TEJA, TEJA_3)
    for j, (s, p) in enumerate(PANOS):
        centro = s * (LADO + LARGO + 2 * LARGO * p)
        abajo, arriba = group("Tanda de abajo", lados[s]), group("Tanda de arriba", lados[s])
        for g, z in ((abajo, 0.0), (arriba, 0.0)):
            box(g, (centro, 0, z + 1.5 * FILA), (2 * LARGO - 0.006, 0.26, 3 * FILA - 0.006), JUNTA, 0.004,
                name="Argamasa")
            for fila in range(3):
                impar = (fila + (3 if g is arriba else 0)) % 2
                medias = [0.25, 1, 2, 3, 3.75] if impar else [0.5, 1.5, 2.5, 3.5]
                for i, c in enumerate(medias):
                    if (c > 2) != bool(p):
                        continue
                    largo = LARGO / 2 if c in (0.25, 3.75) else LARGO
                    box(g, (s * (LADO + c * LARGO), 0, (fila + 0.5) * FILA), (largo - 0.018, 0.3, FILA - 0.018),
                        tonos[(i * 3 + fila * 2 + j) % 4], 0.016, name="Ladrillo")
        for d in (-1, 1):
            box(arriba, (centro + d * LARGO / 2, 0, 3 * FILA + 0.048), (LARGO - 0.012, 0.4, 0.1), CREMA, 0.022,
                name="Albardilla")
        graba(abajo, "scale", crece(93 + j))
        brinco = bote((137, 0.35), (122, 0.25)) if s > 0 else bote()
        caida = cae_encima(95 + j)
        graba(arriba, "location", lambda f, c=caida, b=brinco: (0, 0, 3 * FILA + c(f) + max(0.0, b(f))))
        visible(arriba, (1, 92), (95 + j, FIN))
    q = group("Pórtico", m)
    for s in (-1, 1):
        box(q, (s * 0.53, 0, 0.58), (0.16, 0.42, 1.16), CREMA, 0.024)
        box(q, (s * 0.53, 0, 0.06), (0.2, 0.46, 0.12), JUNTA, 0.02)
        box(q, (s * 0.53, -0.212, 0.66), (0.06, 0.016, 0.7), brass(), 0.005)
    box(q, (0, 0, 1.22), (1.34, 0.48, 0.15), CREMA, 0.03)
    box(q, (0, 0, 1.325), (1.16, 0.4, 0.08), TINTA, 0.022)
    ball(q, (0, 0, 1.43), 0.085, brass(), n=24)
    graba(q, "scale", lambda f: (HIDE,) * 3 if f in (93, 94) else (1, 1, PORTAL_K(f) if f > 94 else 1))
    for s in (-1, 1):
        h = group("Hoja", q, (s * (VANO - 0.005), 0.06, 0))
        box(h, (-s * 0.215, 0, 0.57), (0.42, 0.06, 1.04), TINTA, 0.016)
        for z in (0.3, 0.8):
            box(h, (-s * 0.215, -0.03, z), (0.3, 0.018, 0.36), "#4f74b8", 0.006)
            cyl(h, (-s * 0.008, -0.03, z), 0.022, 0.12, brass(), 0.006, n=16)
        ball(h, (-s * 0.375, -0.055, 0.56), 0.036, brass(), n=18)
        gira_z(h, lambda f, s=s: -s * HOJAS(f))


def hacer_web(e):
    """La web de fuera: mostrador violeta, toldo a rayas que se recoge en su tubo y un globo que gira en lo alto."""
    w = group("Web de fuera", e, (*WEB, S), (0, 0, deg(WEB_G)))
    box(w, (0, 0.0, 0.05), (1.08, 0.84, 0.1), CARA, 0.022)
    box(w, (0, -0.1, 0.47), (0.94, 0.44, 0.76), VIOLETA, 0.035)
    for x in (-0.3, 0.0, 0.3):
        box(w, (x, -0.321, 0.47), (0.24, 0.018, 0.56), LILA, 0.006)
    box(w, (0, -0.12, 0.875), (1.04, 0.56, 0.055), MARFIL, 0.018)
    for s in (-1, 1):
        cyl(w, (s * 0.46, 0.28, 0.98), 0.035, 1.78, brass(rims), 0.008, n=24)
    box(w, (0, 0.3, 1.34), (0.88, 0.03, 0.84), LILA, 0.01)
    cyl(w, (0, 0.24, 1.9), 0.075, 1.1, VIOLETA_2, 0.014, EJE_X, n=36)
    for s in (-1, 1):
        cyl(w, (s * 0.56, 0.24, 1.9), 0.09, 0.04, brass(), 0.01, EJE_X, n=32)
    toldo = group("Toldo", w, (0, 0.2, 1.93), (deg(20), 0, 0))
    for i in range(5):
        color = LILA if i % 2 else VIOLETA
        box(toldo, (-0.42 + i * 0.21, -0.33, 0), (0.206, 0.66, 0.035), color, 0.01, name="Raya")
        cyl(toldo, (-0.42 + i * 0.21, -0.66, -0.022), 0.1, 0.03, color, 0.008, n=28, name="Festón")
    abre = pista((60, 1.0), (61, 0.12), (62, 0.08), (67, 1.12), (69, 0.96), (70, 1.0))
    graba(toldo, "scale", lambda f: (1, abre(f), 1))
    cyl(w, (0, 0.24, 2.06), 0.04, 0.26, brass(), 0.01, n=24)
    cyl(w, (0, 0.24, 2.19), 0.1, 0.04, brass(), 0.012, n=32)
    eje = group("Eje del globo", w, (0, 0.24, 2.63), (0, deg(20), 0))
    ring(eje, Z, 0.455, 0.02, brass(), a0=-pi / 2, a1=pi / 2, rot=FRONT)
    for s in (-1, 1):
        ball(eje, (0, 0, s * 0.45), 0.036, brass(), n=16)
    g = group("Globo", eje)
    ball(g, Z, 0.4, LILA, n=40)
    for a in (0, 60, 120):
        ring(g, Z, 0.402, 0.008, VIOLETA, rot=(pi / 2, 0, deg(a)))
    ring(g, Z, 0.402, 0.008, VIOLETA)
    # Manchas de tierra, sin mapa real.
    for lon, lat, talla in ((0, 20, 0.2), (28, -12, 0.15), (115, 30, 0.18), (140, -5, 0.2), (215, 12, 0.21),
                            (290, 24, 0.17)):
        x, y, z = (0.335 * v for v in (cos(deg(lat)) * sin(deg(lon)), -cos(deg(lat)) * cos(deg(lon)), sin(deg(lat))))
        ball(g, (x, y, z), (talla * 0.55, talla * 0.55, talla * 0.5), VIOLETA, n=20)
    vuelta = pista((22, 0.0), (29, 130.0), (30, 130.0), (31, 0.0), (61, 0.0), (62, -20.0), (69, 300.0), (70, 290.0),
                   (71, 290.0), (72, 290.0), (89, 290.0), (91, 350.0), (92, 350.0), (93, 0.0), (112, 0.0), (116, 110.0),
                   (154, 110.0), (155, 0.0), (184, 0.0), (187, 120.0))
    gira_z(g, vuelta)
    graba(w, "scale", lambda f: anchos(1 + WEB_K(f)))


def hacer_carta(e, nombre, estado, *tramos):
    """Carta marfil de canto cian, con su solapa y un lacre. El origen está en el canto de abajo."""
    ve = group(nombre + " a la vista", e)
    g = group(nombre, ve)
    box(g, (0, 0, CARTA_H / 2), (CARTA_L + 0.03, 0.036, CARTA_H + 0.03), lit(CIAN, 0.7), 0.015)
    box(g, (0, 0, CARTA_H / 2), (CARTA_L - 0.02, 0.062, CARTA_H - 0.02), MARFIL, 0.012)
    for s in (-1, 1):
        y, x0, alto = s * 0.032, CARTA_L / 2 - 0.03, CARTA_H
        line(g, [(-x0, y, alto - 0.035), (0, y, alto * 0.42), (x0, y, alto - 0.035)], 0.009, OCRE_3, "Solapa")
        cyl(g, (0, s * 0.036, alto * 0.42), 0.045, 0.022, CIAN, 0.007, FRONT, n=28)
    graba(g, "location", lambda f: estado(f)[0])
    graba(g, GIRO, lambda f: tuple(deg(v) for v in estado(f)[1:4]))
    graba(g, "scale", lambda f: estado(f)[4])
    visible(ve, *tramos)


def hacer_lamina(e):
    """La página de expedientes: lámina marfil con banda ocre y dos bloques."""
    g = group("Lámina", e)
    box(g, (0, 0, 0.27), (0.78, 0.03, 0.52), OCRE, 0.012)
    box(g, (0, -0.005, 0.27), (0.74, 0.032, 0.48), MARFIL, 0.01)
    box(g, (0, -0.016, 0.455), (0.7, 0.02, 0.085), OCRE, 0.006)
    for x, color in ((-0.18, OCRE_2), (0.18, JUNTA)):
        box(g, (x, -0.016, 0.24), (0.27, 0.018, 0.2), color, 0.006)
    graba(g, "location", LAMINA_P)
    graba(g, GIRO, lambda f: (deg(LAMINA_X(f)), 0, deg(PUESTO_G)))
    talla = {55: 0.45, 56: 0.8, 57: 1.1}
    graba(g, "scale", lambda f: (talla.get(f, 1.0) if 55 <= f <= 60 else HIDE,) * 3)


def hacer_disco(e, sitio, pie, radio, color, giro, bien, *tramos):
    """Señal redonda que sale de golpe sobre su pie, con un visto o un aspa."""
    g = group("Disco", e, sitio, (0, 0, deg(giro)))
    cyl(g, (0, 0, 0.015), 0.13, 0.03, brass(), 0.01, n=32)
    cyl(g, (0, 0.03, pie / 2 + 0.05), 0.026, pie + 0.1, brass(), 0.006, n=18)
    d = group("Cara", g, (0, 0, pie + radio))
    cyl(d, Z, radio, 0.08, lit(color, 0.8), 0.022, FRONT, n=72)
    ring(d, (0, -0.038, 0), radio * 0.86, 0.015, PORCELANA, rot=FRONT)
    r = radio * 0.42
    visto, aspa = [[(-r, 0.0), (-0.25 * r, -0.8 * r), (1.1 * r, 0.8 * r)]], [[(-r, -r), (r, r)], [(-r, r), (r, -r)]]
    for i, trazo in enumerate(visto if bien else aspa):
        line(d, [(x, -0.05 - 0.003 * i, z) for x, z in trazo], radio * 0.1, PORCELANA, "Trazo")
    brota(g, *tramos)


def hacer_polvo(e):
    """Bolas claras que saltan del muro donde pega la carta."""
    for i, (x, z, r) in enumerate(((-0.34, 0.1, 0.1), (-0.24, 0.3, 0.12), (0.04, 0.36, 0.1), (0.28, 0.28, 0.12),
                                   (0.36, 0.04, 0.1))):
        g = group("Polvo", e)
        ball(g, Z, r, CREMA if i % 2 else JUNTA, n=20)

        def t(f):
            return (f - 122) / 5 if 123 <= f <= 126 else (f - 137) / 6 if 138 <= f <= 142 else 0.0

        def sitio(f, x=x, z=z):
            k = 1.0 + 0.8 * t(f)
            return en_muro(GOLPE_X + x * k, -0.24 - 0.2 * t(f), 0.52 + z * k - 0.25 * t(f) ** 2)

        graba(g, "location", sitio)
        graba(g, "scale", lambda f: (max(HIDE, 1.15 * sin(pi * t(f)) ** 0.6 if t(f) else 0),) * 3)


def hacer_persona(e):
    """Quien usa el puesto, de rebeca azul gris: gira la cabeza, señala y se sobresalta."""
    k, piel, rebeca = 0.74, "#e8b894", "#7f95b5"
    raiz = group("Persona", e)
    c = group("Cuerpo", raiz, Z, Z, k)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.27), 0.085, 0.44, CARA, 0.03, top=0.1)
        box(c, (s * 0.1, -0.04, 0.045), (0.16, 0.27, 0.09), ink, 0.035)
    t = group("Tronco", c, (0, 0, 0.47))
    cyl(t, (0, 0, 0.22), 0.22, 0.5, rebeca, 0.08, top=0.19)
    cyl(t, (0, 0, 0.0), 0.23, 0.05, TINTA_2, 0.014)
    box(t, (0, -0.2, 0.25), (0.1, 0.035, 0.36), CREMA, 0.012, (deg(-4), 0, 0))
    cyl(t, (0, 0, 0.46), 0.11, 0.06, CREMA, 0.018)
    cyl(t, (0, 0, 0.51), 0.075, 0.1, piel)
    brazos = {}
    for s in (-1, 1):
        b = brazos[s] = group("Brazo", t, (s * 0.25, -0.01, 0.38))
        ball(b, Z, 0.092, rebeca)
        cyl(b, (0, 0, -0.18), 0.066, 0.36, rebeca, 0.02, top=0.085)
        cyl(b, (0, 0, -0.36), 0.072, 0.04, CREMA, 0.01)
        ball(b, (0, -0.005, -0.42), 0.07, piel, n=18)
    n = group("Cabeza", t, (0, 0, 0.53))
    ball(n, (0, 0, 0.17), (0.19, 0.18, 0.2), piel)
    ball(n, (0, 0.045, 0.21), (0.205, 0.175, 0.195), "#6b3e28")
    ball(n, (0, 0.17, 0.12), (0.12, 0.09, 0.15), "#6b3e28")
    ball(n, (0, -0.182, 0.15), (0.026, 0.024, 0.028), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.07, -0.168, 0.185), (0.02, 0.013, 0.027), ink, n=14)
    alto = pista((6, 0.0), (8, 0.1), (10, 0.0), (35, 0.0), (37, 0.12), (39, 0.0), (55, 0.0), (57, 0.15), (59, 0.0),
                 (87, 0.0), (89, 0.12), (91, 0.0), (94, 0.0), (97, 0.14), (99, 0.0), (122, 0.0), (124, 0.15),
                 (126, 0.0), (137, 0.0), (139, 0.17), (141, 0.0), (158, 0.0), (160, 0.12), (162, 0.0), (184, 0.0),
                 (186, 0.14), (187, 0.0))
    graba(raiz, "location", lambda f: (-0.06, -2.34, S + alto(f)))
    rumbo = pista((30, -70.0), (31, -84.0), (60, -84.0), (61, 78.0), (71, 78.0), (74, -50.0), (76, -50.0), (82, 70.0),
                  (92, 70.0), (93, 84.0), (116, 84.0), (118, 30.0), (123, 80.0), (130, 80.0), (131, -40.0),
                  (134, -40.0),
                  (138, 78.0), (154, 78.0), (155, -76.0), (176, -76.0), (183, 78.0))
    gira_z(c, rumbo)
    inclina = pista((31, 0.0), (33, 10.0), (37, -8.0), (40, 0.0), (61, 0.0), (64, -8.0), (70, 0.0), (93, 0.0),
                    (97, -12.0),
                    (102, 0.0), (122, 0.0), (124, -14.0), (128, 6.0), (130, 6.0), (131, 8.0), (134, 10.0), (139, -15.0),
                    (144, 8.0), (154, 8.0), (155, 0.0), (158, 0.0), (161, -12.0), (164, 4.0), (166, 4.0), (172, 9.0),
                    (175, -6.0), (177, 0.0))
    graba(t, GIRO, lambda f: (deg(inclina(f)), 0, 0))
    cabeza = pista((1, (0, -20)), (4, (4, -20)), (8, (-10, -44)), (11, (-10, -44)), (18, (-12, -58)), (21, (-12, -58)),
                   (27, (-4, 20)), (30, (-4, 20)), (31, (-8, -36)), (49, (-12, -44)), (54, (-12, -44)), (58, (6, 0)),
                   (60, (6, 0)), (61, (-14, 40)), (71, (-14, 40)), (74, (0, -26)), (79, (-6, 40)), (84, (-6, 40)),
                   (91, (-14, 46)), (92, (-14, 46)), (93, (0, 30)), (97, (-14, 40)), (115, (-12, 44)), (118, (4, -30)),
                   (123, (-4, 20)), (130, (10, 6)), (131, (2, -30)), (134, (2, -30)), (138, (-4, 16)), (143, (-4, 16)),
                   (147, (12, 4)), (154, (12, 4)), (155, (-10, -46)), (165, (-10, -46)), (171, (-6, -50)),
                   (176, (4, -50)),
                   (183, (-10, 40)), (188, (-14, 44)))
    graba(n, GIRO, lambda f: (deg(cabeza(f)[0]), 0, deg(cabeza(f)[1])))
    # Brazos: cuánto suben hacia delante y cuánto se abren.
    sube = {
        -1: pista((34, 8.0), (37, 60.0), (40, 8.0), (55, 8.0), (57, 150.0), (60, 130.0), (61, 8.0), (94, 8.0),
                  (97, 80.0),
                  (102, 8.0), (122, 8.0), (124, 140.0), (128, 20.0), (137, 20.0), (139, 150.0), (144, 150.0),
                  (148, 30.0),
                  (154, 30.0), (155, 8.0), (158, 8.0), (161, 100.0), (166, 20.0), (183, 20.0), (186, 155.0)),
        1: pista((11, 8.0), (15, 84.0), (19, 78.0), (22, 78.0), (27, 92.0), (30, 92.0), (31, 8.0), (55, 8.0),
                 (57, 150.0),
                 (60, 130.0), (61, 8.0), (64, 95.0), (70, 88.0), (72, 88.0), (77, 8.0), (86, 8.0), (89, 120.0),
                 (92, 110.0),
                 (93, 8.0), (97, 80.0), (102, 8.0), (122, 8.0), (124, 140.0), (128, 20.0), (137, 20.0), (139, 150.0),
                 (144, 150.0), (148, 30.0), (154, 30.0), (155, 8.0), (158, 8.0), (161, 100.0), (166, 20.0), (183, 20.0),
                 (186, 155.0)),
    }
    for s in (-1, 1):
        graba(brazos[s], GIRO, lambda f, s=s: (deg(-sube[s](f)), deg(-s * 10), 0))


def hacer_verde(e):
    """Un árbol redondo al otro lado del muro y una jardinera delante: el aire de cada golpe los cimbrea."""
    viento = temblor((6, 7, 1.0), (15, 6, 0.8), (24, 6, 1.0), (36, 8, 1.3), (54, 6, 1.0), (66, 6, 1.2), (78, 5, 0.8),
                     (87, 5, 1.2), (96, 8, 1.6), (109, 7, 1.2), (122, 7, 1.5), (137, 9, 1.8), (147, 5, 0.8),
                     (159, 7, 1.3),
                     (172, 5, 0.9), (182, 6, 1.3))
    a = group("Árbol", e, (0.1, 2.28, S))
    cyl(a, (0, 0, 0.5), 0.075, 1.0, MADERA_2, 0.014, n=24, top=0.055)
    for x, y, z, r, color in ((0, 0, 1.52, 0.46, SALVIA_3), (-0.34, -0.04, 1.28, 0.3, SALVIA_2),
                              (0.34, -0.02, 1.32, 0.3, SALVIA_3),
                              (0.08, -0.16, 1.84, 0.3, SALVIA_2)):
        ball(a, (x, y, z), r, color, n=28)
    graba(a, GIRO, lambda f: (0, deg(7 * viento(f)), 0))
    j = group("Jardinera", e, (1.62, -2.08, S), (0, 0, deg(36)))
    box(j, (0, 0, 0.1), (0.78, 0.34, 0.2), PORCELANA, 0.03)
    box(j, (0, 0, 0.03), (0.82, 0.38, 0.06), CARA, 0.014)
    box(j, (0, 0, 0.192), (0.68, 0.25, 0.03), MADERA_2, 0.006)
    flores = group("Flores", j, (0, 0, 0.2))
    for i in range(4):
        x, h = -0.255 + i * 0.17, 0.14 + 0.05 * (i % 2)
        ball(flores, (x, 0.02, h * 0.6), (0.105, 0.11, h * 0.75), SALVIA_3 if i % 2 else SALVIA_2, n=18)
        ball(flores, (x, -0.03, h * 1.28), 0.048, CREMA if i % 2 else OCRE_2, n=14)
    graba(flores, GIRO, lambda f: (0, deg(10 * viento(f)), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    frente = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(e)
    hacer_verde(e)
    hacer_puesto(e)
    hacer_archivador(e)
    hacer_web(e)
    hacer_muro(e)
    hacer_torre(e, "Torre del proxy", torre, TORRE_B, False)
    hacer_torre(e, "Primera torre", primera, PRIMERA_B, True)
    hacer_humo(e)
    hacer_persona(e)
    hacer_carta(e, "Carta", carta, (1, 54), (61, 130), (155, FIN))
    hacer_carta(e, "Carta que choca", carta_mala, (116, 154))
    hacer_lamina(e)
    hacer_polvo(e)
    hacer_disco(e, (-0.94, -2.02, S), 0.12, 0.36, mint, frente, True, (57, 60))
    hacer_disco(e, (2.32, 1.0, S), 1.25, 0.36, mint, frente, True, (185, FIN))
    hacer_disco(e, (0.84, -1.72, S), 0.08, 0.5, CORAL, frente, False, (126, 130), (147, 154))
    return dict(ACCIONES)
