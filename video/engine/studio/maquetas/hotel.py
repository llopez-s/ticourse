"""La VPN desde un hotel: el primer mensaje sale por UDP, la red del hotel lo corta y no contesta nadie.

A la izquierda, un hotel vino abierto en corte: arriba, la habitación con la cama, la mesita y el portátil grande;
abajo, el vestíbulo y su salida, una puerta ancha con toldo a rayas. A la derecha, la pasarela: la torre violeta, con
una boca ámbar abierta. Entre los dos, una calle en curva con un reloj de poste. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  llama      1 una carta de banda ámbar salta del portátil y cae al vestíbulo por el hueco del suelo    reposo 12-13
            14 brinca a la derecha y se mete tras la puerta interior; la puerta de la calle tiembla     reposo 22-23
            24 el reloj de la calle da media vuelta; ella se asoma y se encoge de hombros               reposo 32-34
  movil     35 crece un móvil enorme junto al portátil y salen tres ondas en cadena                     reposo 46-47
            48 la carta salta por arriba, en arco alto, hasta el embudo; la torre bota                  reposo 59-60
            61 la torre devuelve una carta con disco menta, que cae ante el portátil; ella lo celebra   reposo 69-70
  guarda    71 ella alza la llave y la deja de pie en la mesita                                         reposo 81-82
            83 baja la campana de cristal y la cubre                                                    reposo 89-90
            91 una lupa gigante recorre la calle y se planta ante la salida del hotel                   reposo 99-100
  bloquea  101 la barrera cae sobre el carril ámbar y bota                                              reposo 110-111
           112 salen tres cartas ámbar en cadena, chocan y se amontonan en el suelo                     reposo 125-126
           127 sube un disco coral sobre la barrera; ella se lleva las manos a la cabeza                reposo 133-136
  cerrado  137 una carta de banda celeste sale por su carril, junto a la barrera, y baja a la curva     reposo 146-147
           148 sigue hasta la portezuela celeste de la torre y choca; el candado se balancea            reposo 157-158
           159 lo intenta otra vez, choca y se queda delante; ella niega con la cabeza                  reposo 165-166
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, sacude, valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, material, mint, ring

CAMERA = (7.6, 1.6, -12, 19)
ACCIONES = dict(llama=[1, 34], movil=[35, 70], guarda=[71, 100], bloquea=[101, 136], cerrado=[137, 166])
# La carta sobre la habitación, ella con los brazos abiertos, el móvil pasado, las cartas en lo alto de sus arcos, la
# llave y la campana en alto, la lupa al salir, la barrera en alto, el disco pasado y la carta celeste en la curva.
EXTREMOS = [7, 28, 40, 52, 64, 75, 84, 93, 103, 114, 130, 142, 152]
LATE_ANCHORS = {"movil1": 43, "movil": 49, "llave": 80, "guarda": 88, "bloquea": 108, "candado": 137, "cerrado": 154}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "hotel": (-1.1715, 1.3992, 3.02),  # el medallón (siempre)
    "portatil": (-0.9919, 0.6642, 2.395),  # la pantalla (siempre)
    "salida": (-0.366, -0.051, 0.98),  # la puerta de la calle (siempre); abierta en 101-166
    "pasarela": (1.9756, 0.1561, 2.95),  # el farol (siempre)
    "movil1": (-0.416, 0.3399, 2.235),  # la pantalla del móvil (43-70)
    "llave": (-1.7999, 0.8269, 2.235),  # la llave, en la mesita (80-100)
    "candado": (1.7413, -0.5077, 1.02),  # el candado (137-166)
    "llama": (-1.4843, 0.3418, 0.66),  # la carta, en el vestíbulo (12-15)
    "movil": (-0.0704, 0.1447, 3.135),  # junto a las ondas, donde arranca el arco de la carta (45-52)
    "guarda": (-1.7999, 0.8269, 2.655),  # lo alto de la campana, ya puesta (88-100)
    "bloquea": (0.3534, -0.49, 1.06),  # el larguero de la barrera (108-166)
    "cerrado": (1.6989, -0.7789, 0.58),  # la carta celeste, ante la portezuela (153-166)
    "foco": (-0.1956, 0.0416, 1.55),  # entre el hotel y la calle, a media altura
}

S = 0.36  # suelo de la calle
FIN = ACCIONES["cerrado"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

VINO, VINO_2, VINO_3, CREMA = "#8c3b52", "#a9546b", "#6b2a3e", "#f3e6cc"
PERLA, PERLA_2, PERLA_3 = "#c3c9d1", "#a4acb8", "#dfe3e8"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
MARFIL, MADERA, MADERA_2, MADERA_3 = "#f6eedb", "#c99b66", "#94683f", "#6e4a2c"
GRAFITO, SOMBRA, GRIS, VERDE, VERDE_2, AMBAR = "#4a4f5c", "#1c1f26", "#7b8494", "#3f8f6c", "#5fae88", "#f0a73c"
PIEL, PELO, LILA, LILA_2, COLCHA, AZUL, VIDRIO, AMARILLA = (
    "#be7556", "#2b2330", "#b3a3d8", "#8673b5", "#8fa6c4", "#56709a", "#a9d4e8", "#d7b26a")

# El hotel: centro, giro, ancho, fondo y alturas (medidas desde la calle).
HOTEL, HG, W, D = (-1.4, 0.55), -35.0, 2.4, 1.3
SUELO, PISO, ALTO_H = 0.1, 1.275, 2.6
TABIQUE = 0.55  # a su derecha, la salida
ESCRITORIO, MESITA, ALTO_MESA, ALTO_MESITA = (0.3, 0.08), (-0.37, -0.4), PISO + 0.34, PISO + 0.3
HUECO, HUECO_W, HUECO_F = (0.2, -0.46), 0.62, 0.22
MOVIL = (0.93, 0.33)
# La torre: las dos bocas de abajo están a los lados del centro de la cara.
TORRE, TORRE_G, LADO, ALTO = (1.95, 0.65), -30.0, 1.1, 2.4
CARRIL = 0.27  # del eje de la calle al de cada carril


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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
            if f < f1:
                return mezcla(a, b, (1 - cos(pi * (f - f0) / (f1 - f0))) / 2)
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def pose_a_pose(*tramos):
    """Une listas de [(pose, valor)]; entre ellas y después, se queda el último valor."""
    v = dict(par for tramo in tramos for par in tramo)
    primera = min(v)
    return lambda f: v[max((p for p in v if p <= f), default=primera)]


def recibe(g, fuerza=1.0):
    """Lo que se aplasta y se estira una pieza que recibe un golpe en la pose `g`."""
    return ((g, 1.0), (g + 1, 1 - 0.08 * fuerza), (g + 2, 1 + 0.05 * fuerza), (g + 3, 1.0))


def en_hotel(p):
    return (*suma(gira(p[:2], HG), HOTEL), *(S + z for z in p[2:]))


def en_torre(p):
    return (*suma(gira(p[:2], TORRE_G), TORRE), *(S + z for z in p[2:]))


def _curva():
    """La calle, de la puerta del hotel a la cara de la torre: baja recta, dobla en arco y sube a la torre."""
    ini, fin = en_hotel((W / 2 + 0.03, 0.0))[:2], en_torre((0.0, -LADO / 2 - 0.02))[:2]
    baja, sube = -50.0, TORRE_G + 90

    def tramo(largo, de, a):
        """Pasos de un tramo cuyo rumbo pasa de `de` a `a`."""
        n = max(1, round(largo * 80))
        return [gira((largo / n, 0.0), de + (a - de) * (k + 0.5) / n) for k in range(n)]
    entra, dobla = tramo(0.3, HG, baja), tramo(0.72 * deg(sube - baja), baja, sube)
    # Los dos tramos rectos miden lo que falta para llegar justo a la torre.
    fx, fy = (fin[j] - ini[j] - sum(p[j] for p in entra + dobla) for j in (0, 1))
    (ax, ay), (bx, by) = gira((1, 0), baja), gira((1, 0), sube)
    d = ax * by - ay * bx
    pasos = entra + tramo((fx * by - fy * bx) / d, baja, baja) + dobla + tramo((ax * fy - ay * fx) / d, sube, sube)
    puntos_, largo = [ini], [0.0]
    for p in pasos:
        puntos_.append(suma(puntos_[-1], p))
        largo.append(largo[-1] + hypot(*p))
    return puntos_, largo


VIA, METROS = _curva()
CALLE = METROS[-1]


def rumbo(s):
    """Dirección de la calle, en grados, a `s` unidades de la puerta."""
    i = max(1, next((i for i, m in enumerate(METROS) if m >= s), len(METROS) - 1))
    (x0, y0), (x1, y1) = VIA[i - 1], VIA[i]
    return atan2(y1 - y0, x1 - x0) * 180 / pi


def en_calle(s, lado, z):
    """Punto de la calle a `s` unidades de la puerta y `lado` del eje (positivo, a la izquierda de quien sale)."""
    t = min(CALLE, max(0.0, s))
    i = max(1, next((i for i, m in enumerate(METROS) if m >= t), len(METROS) - 1))
    x, y = mezcla(VIA[i - 1], VIA[i], (t - METROS[i - 1]) / (METROS[i] - METROS[i - 1]))
    dx, dy = gira((s - t, lado), rumbo(t))
    return x + dx, y + dy, S + z


EMBUDO = en_torre((0.0, -LADO / 2 - 0.12, 1.87))

# `llama`, en coordenadas del hotel: portátil, hueco, vestíbulo y puerta interior.
PANTALLA_ = (ESCRITORIO[0], ESCRITORIO[1] - 0.12, ALTO_MESA + 0.34)
SOBRE_HUECO, VESTIBULO = (*HUECO, PISO + 0.3), (*HUECO, SUELO + 0.21)
TRAS_PUERTA = (0.82, HUECO[1], SUELO + 0.21)
LLAMA = pose_a_pose(
    [(1, PANTALLA_)], valores_lanza(4, 9, PANTALLA_, SOBRE_HUECO, 0.5),
    [(9 + i, mezcla(SOBRE_HUECO, VESTIBULO, (i / 2) ** 2)) for i in (1, 2)],
    [(12, suma(VESTIBULO, (0, 0, 0.05))), (13, VESTIBULO), (15, suma(VESTIBULO, (-0.12, 0, 0)))],
    valores_lanza(16, 20, suma(VESTIBULO, (-0.12, 0, 0)), TRAS_PUERTA, 0.2))
LLAMA_K = pista((2, HIDE), (4, 0.9), (6, 1.0), (20, 1.0), (21, HIDE))
LLAMA_G = pista((4, 22.0), (9, 0.0))
LLAMA_L = pista((13, 0.0), (15, -14.0), (18, 12.0), (20, 0.0))

# `movil`: del móvil a la torre y vuelta, en coordenadas de la escena.
SOBRE_MOVIL = suma(en_hotel((*MOVIL, PISO + 1.0)), (0, -0.16, 0))
RESPUESTA_EN = en_hotel((ESCRITORIO[0] - 0.02, ESCRITORIO[1] - 0.2, ALTO_MESA + 0.3))
MOVIL_C = pose_a_pose([(35, SOBRE_MOVIL), (49, SOBRE_MOVIL), (50, suma(SOBRE_MOVIL, (-0.03, 0, -0.05)))],
                      valores_lanza(51, 57, SOBRE_MOVIL, EMBUDO, 0.91))
MOVIL_CK = pista((47, HIDE), (49, 1.1), (50, 1.0), (56, 0.9), (58, HIDE))
MOVIL_CG = pista((50, -10.0), (54, 12.0), (57, 30.0))
RESPUESTA = pose_a_pose([(35, EMBUDO), (61, EMBUDO)], valores_lanza(62, 67, EMBUDO, RESPUESTA_EN, 0.62))
RESPUESTA_K = pista((60, HIDE), (62, 0.9), (66, 1.0), (67, 0.88), (68, 1.1), (69, 1.0))
RESPUESTA_G = pista((61, 14.0), (64, -12.0), (67, 0.0))

# `guarda`: la campana y la lupa.
CAMPANA_Z = dict(alta=ALTO_MESITA + 0.72, baja=ALTO_MESITA + 0.004)
CAMPANA, CAMPANA_F = (pose_a_pose(v) for v in valores_cae(
    83, 89, (*MESITA, CAMPANA_Z["alta"]), (*MESITA, CAMPANA_Z["baja"])))
CAMPANA_K = pista((82, HIDE), (83, 1.0), (100, 1.0), (101, HIDE))
R_LUPA, MANGO, LUPA_INCL = 0.5, 0.56, -42.0
LUPA_Z = S + 0.045 + (R_LUPA + 0.1 + MANGO) * cos(deg(LUPA_INCL))
LUPA_DE, LUPA_A = (1.7, -1.15), (-0.5, -1.2)
LUPA = pose_a_pose(valores_gesto(91, 99, LUPA_DE, LUPA_A, 0.03, 0.05))
LUPA_K = pista((90, HIDE), (92, 1.0))
LUPA_L = pista((91, 0.0), (94, -13.0), (97, 9.0), (99, 0.0))

# `bloquea`: la barrera cruza el carril ámbar; las cartas chocan con ella y caen a la izquierda, en la calle.
BARRERA_S, BARRERA_L = 0.8, 0.44
_sitio = en_calle(BARRERA_S, BARRERA_L, 0.02)
BARRERA, BARRERA_F = (pose_a_pose(v) for v in valores_cae(102, 110, suma(_sitio, (0, 0, 1.75)), _sitio))
GOLPE_B = golpe(102, 110)
BARRERA_K = pista((101, HIDE), (102, 1.0), (136, 1.0))
SALEN = (112, 115, 118)
CHOQUES = tuple(f + 3 for f in SALEN)
# Cada carta del montón: sitio (s, lado, z), giros y tamaño.
MONTON = (((0.62, -0.2, 0.065), (-90, 0, 12)), ((0.76, -0.3, 0.135), (-86, 0, 58)), ((0.5, -0.36, 0.23), (-38, 0, 24)))


def sale_y_choca(i, f):
    """(posición, giro) de la carta ámbar `i`: sale de la puerta, choca con la barrera y cae en el montón."""
    a, b, c = SALEN[i], CHOQUES[i], CHOQUES[i] + 4
    dentro, choca = (-0.32, 0.19, 0.36), (BARRERA_S - 0.13, CARRIL, 0.66)
    (s, lado, z), reposo = MONTON[i]
    if f <= b:
        t = max(0.0, (f - a) / (b - a))
        p = mezcla(dentro, choca, t)
        return en_calle(p[0], p[1], p[2] + 0.3 * t * (1 - t)), (0.0, 0.0, rumbo(max(0, p[0])) + 90)
    t = min(1.0, (f - b) / (c - b))
    p = mezcla(choca, (s, lado, z), t)
    de = (0.0, 0.0, rumbo(choca[0]) + 90)
    return en_calle(p[0], p[1], p[2] + 4 * 0.22 * t * (1 - t)), mezcla(de, tuple(map(float, reposo)), t)


# `cerrado`: la carta celeste por su carril. Distancia a la puerta, y altura de los brincos.
TOPE = CALLE - 0.31
CELESTE_S = pista((137, -0.34), (138, -0.34), (145, 1.62), (148, 1.62), (149, 1.54), (153, TOPE), (155, TOPE - 0.34),
                  (157, TOPE - 0.3), (158, TOPE - 0.3), (159, TOPE - 0.46), (161, TOPE), (163, TOPE - 0.1))
CELESTE_Z = pista((138, 0.2), (140, 0.42), (142, 0.2), (144, 0.5), (145, 0.2), (146, 0.26), (147, 0.2), (149, 0.2),
                  (151, 0.55), (153, 0.27), (154, 0.4), (155, 0.2), (159, 0.2), (160, 0.4), (161, 0.27),
                  (163, 0.2))
CELESTE_L = pista((153, 0.0), (154, 14.0), (156, 0.0), (161, 0.0), (162, 13.0), (164, 7.0))
CANDADO = pista((153, 0.0), (154, 30.0), (156, -20.0), (157, 9.0), (158, 0.0), (161, 0.0), (162, 26.0), (164, -14.0),
                (165, 0.0))


# Ella, en la habitación --------------------------------------------------------------------------------

TALLA, HOMBRO, BRAZO = 0.78, (0.24, -0.02, 0.86), 0.43
SITIO = (-0.85, -0.36)
QUIETA = {-1: (-0.31, -0.08, 0.45), 1: (0.3, -0.14, 0.58)}  # las manos, junto al cuerpo; la derecha libra la mesita
# Alto, giro e inclinación del cuerpo.
ELLA = pista(
    (1, (0.0, 30.0, 0.0)), (3, (0.0, 62.0, 0.0)), (8, (0.0, 62.0, 0.0)), (12, (0.0, 40.0, 16.0)),
    (22, (0.0, 56.0, 14.0)), (24, (0.0, 56.0, 14.0)), (26, (-0.04, 34.0, 4.0)), (28, (0.07, 34.0, -4.0)),
    (30, (0.0, 34.0, 0.0)), (34, (0.0, 34.0, 0.0)), (35, (0.0, 34.0, 0.0)), (38, (-0.03, 60.0, 0.0)),
    (41, (0.0, 66.0, -4.0)), (47, (0.0, 66.0, -4.0)), (51, (0.0, 60.0, -10.0)), (57, (0.0, 60.0, 4.0)),
    (64, (-0.04, 50.0, 0.0)), (66, (0.13, 36.0, 0.0)), (68, (0.0, 36.0, 0.0)), (70, (0.0, 36.0, 0.0)),
    (71, (0.0, 34.0, 0.0)), (72, (-0.03, 34.0, 4.0)), (75, (0.03, 34.0, -5.0)), (79, (0.0, 52.0, 10.0)),
    (81, (0.0, 46.0, 0.0)), (86, (0.0, 46.0, -4.0)), (87, (0.08, 40.0, -8.0)), (89, (0.0, 40.0, 0.0)),
    (91, (0.0, 40.0, 0.0)), (96, (0.0, 48.0, 6.0)), (100, (0.0, 48.0, 6.0)), (101, (0.0, 56.0, 0.0)),
    (106, (0.0, 56.0, 8.0)), (108, (0.1, 50.0, -8.0)), (110, (0.0, 50.0, 6.0)), (126, (0.0, 50.0, 6.0)),
    (128, (-0.05, 36.0, 8.0)), (131, (0.0, 36.0, -6.0)), (136, (0.0, 36.0, -6.0)), (137, (0.0, 50.0, 4.0)),
    (144, (0.0, 58.0, 12.0)), (152, (0.0, 66.0, 8.0)), (154, (0.05, 60.0, -6.0)), (157, (0.0, 54.0, 6.0)),
    (162, (0.0, 44.0, 4.0)), (166, (0.0, 44.0, 4.0)))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = pista(
    (1, (0.0, 0.0, 0.0)), (3, (6.0, 0.0, 16.0)), (8, (-8.0, 0.0, 10.0)), (12, (26.0, 0.0, 14.0)),
    (24, (22.0, 0.0, 16.0)), (28, (-6.0, 16.0, 0.0)), (31, (-2.0, 12.0, 0.0)), (34, (-2.0, 12.0, 0.0)),
    (35, (0.0, 0.0, 0.0)), (40, (-12.0, 0.0, 14.0)), (47, (-12.0, 0.0, 14.0)), (52, (-26.0, 0.0, 6.0)),
    (57, (-4.0, 0.0, 24.0)), (61, (-4.0, 0.0, 24.0)), (65, (-20.0, 0.0, 10.0)), (68, (-6.0, 0.0, 6.0)),
    (70, (-6.0, 0.0, 6.0)),
    (71, (4.0, 0.0, 0.0)), (75, (-18.0, 0.0, 14.0)), (80, (14.0, 0.0, 14.0)), (83, (-22.0, 0.0, 12.0)),
    (87, (12.0, 0.0, 14.0)), (91, (12.0, 0.0, 14.0)), (95, (14.0, 0.0, 26.0)), (100, (14.0, 0.0, 10.0)),
    (101, (0.0, 0.0, 10.0)), (104, (-14.0, 0.0, 10.0)), (107, (16.0, 0.0, 10.0)), (115, (20.0, -10.0, 14.0)),
    (118, (14.0, 10.0, 6.0)), (121, (20.0, -10.0, 14.0)), (124, (16.0, 0.0, 10.0)), (131, (4.0, 0.0, 0.0)),
    (136, (4.0, 0.0, 0.0)),
    (137, (10.0, 0.0, 6.0)), (145, (18.0, 0.0, 8.0)), (153, (8.0, 0.0, 16.0)), (157, (14.0, 0.0, 10.0)),
    (160, (10.0, 0.0, -26.0)), (162, (10.0, 0.0, 30.0)), (164, (10.0, 0.0, -18.0)), (166, (14.0, 0.0, 0.0)))
MANOS = {
    -1: pista(
        (1, QUIETA[-1]), (24, QUIETA[-1]), (26, (-0.36, -0.2, 0.5)), (28, (-0.48, -0.38, 1.04)),
        (30, (-0.5, -0.36, 0.95)), (34, (-0.5, -0.36, 0.95)), (35, QUIETA[-1]), (62, QUIETA[-1]),
        (66, (-0.36, -0.14, 1.3)), (68, (-0.36, -0.16, 1.24)), (70, (-0.36, -0.16, 1.24)), (71, QUIETA[-1]),
        (85, QUIETA[-1]), (87, (-0.4, -0.34, 0.9)), (90, QUIETA[-1]), (91, QUIETA[-1]), (96, (-0.26, -0.5, 0.92)),
        (100, (-0.26, -0.5, 0.92)), (101, QUIETA[-1]), (106, QUIETA[-1]),
        (108, (-0.42, -0.34, 0.98)), (111, (-0.4, -0.3, 0.7)), (127, (-0.4, -0.3, 0.7)), (131, (-0.25, -0.1, 1.24)),
        (136, (-0.25, -0.1, 1.24)), (137, QUIETA[-1]), (158, QUIETA[-1]), (161, (-0.38, -0.12, 0.58)),
        (166, (-0.38, -0.12, 0.58))),
    1: pista(
        (1, QUIETA[1]), (3, (0.36, -0.36, 0.8)), (6, (0.36, -0.36, 0.8)), (10, QUIETA[1]), (24, QUIETA[1]),
        (26, (0.36, -0.2, 0.5)), (28, (0.64, -0.26, 1.02)), (30, (0.6, -0.28, 0.92)), (34, (0.6, -0.28, 0.92)),
        (35, QUIETA[1]), (37, (0.3, -0.3, 0.5)), (41, (0.46, -0.3, 1.16)), (47, (0.46, -0.3, 1.1)),
        (52, (0.5, -0.2, 1.2)), (57, QUIETA[1]), (62, QUIETA[1]), (66, (0.42, -0.1, 1.27)), (68, (0.4, -0.12, 1.22)),
        (70, (0.4, -0.12, 1.22)), (71, (0.3, -0.34, 0.84)), (72, (0.29, -0.32, 0.79)), (75, (0.36, -0.26, 1.22)),
        (76, (0.36, -0.26, 1.18)), (79, (0.38, -0.36, 0.78)), (82, QUIETA[1]), (85, QUIETA[1]),
        (87, (0.26, -0.12, 1.2)), (90, (0.24, -0.02, 0.56)), (100, (0.24, -0.02, 0.56)),
        (101, QUIETA[1]), (106, QUIETA[1]), (108, (0.56, -0.2, 0.98)),
        (111, (0.4, -0.3, 0.7)), (127, (0.4, -0.3, 0.7)), (131, (0.25, -0.1, 1.24)), (136, (0.25, -0.1, 1.24)),
        (137, QUIETA[1]), (144, (0.36, -0.44, 0.84)), (152, (0.36, -0.44, 0.84)), (157, QUIETA[1]),
        (161, (0.38, -0.12, 0.58)), (166, (0.38, -0.12, 0.58))),
}


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_ella(p, f):
    """Un punto de su cuerpo, en coordenadas del hotel."""
    (x, y), (z, giro, incl) = SITIO, ELLA(f)
    py, pz = gira((p[1] * TALLA, p[2] * TALLA), incl)
    dx, dy = gira((p[0] * TALLA, py), giro)
    return x + dx, y + dy, PISO + 0.006 + z + pz


# La llave: en su mano hasta que la suelta sobre la mesita.
AGARRE = 0.26
LLAVE_EN = (*MESITA, ALTO_MESITA + 0.03)


def llave(f):
    en_mano = suma(en_ella(MANOS[1](min(f, 77)), min(f, 77)), (0, 0, -AGARRE))
    if f <= 77:
        return en_mano
    return dict(valores_lanza(77, 80, en_mano, LLAVE_EN, 0.16)).get(f, LLAVE_EN)


def celeste_lado(s):
    """El lado de la carta celeste: entra en su carril y, al llegar, se abre hacia la portezuela."""
    return mezcla(-0.19, -CARRIL, 3 * s) - 0.15 * min(1.0, max(0.0, (s - 1.2) / 0.4))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        hotel=en_hotel((-0.36, D / 2 - 0.2, 2.66)),
        portatil=en_hotel((ESCRITORIO[0], ESCRITORIO[1], ALTO_MESA + 0.42)),
        salida=en_hotel((W / 2 + 0.05, 0.05, 0.62)),
        pasarela=en_torre((0.0, -0.1, ALTO + 0.19)),
        movil1=en_hotel((MOVIL[0], MOVIL[1] - 0.05, PISO + 0.6)),
        llave=(*en_hotel(MESITA), S + ALTO_MESITA + 0.3),
        candado=en_torre((CARRIL, -LADO / 2 - 0.2, 0.66)),
        llama=en_hotel((HUECO[0], HUECO[1] - 0.04, SUELO + 0.2)),
        movil=suma(SOBRE_MOVIL, (0.35, 0, 0.5)),
        guarda=(*en_hotel(MESITA), S + ALTO_MESITA + 0.72),
        bloquea=suma(_sitio, (0, 0, 0.68)),
        cerrado=en_calle(TOPE - 0.1, celeste_lado(TOPE - 0.1), 0.22),
        foco=(-0.2, 0.0, 1.55),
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


def talla(ob, k, forma=None):
    """Escala uniforme `k(f)`, por la deformación `forma(f)` si la hay."""
    graba(ob, "scale", lambda f: tuple(k(f) * q for q in (forma(f) if forma else (1, 1, 1))))


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def bota(ob, k):
    graba(ob, "scale", lambda f: (1.5 - 0.5 * k(f), 1.5 - 0.5 * k(f), k(f)))


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def losas(par, x0, x1, y0, y1, z, alto, color):
    """Suelo de la habitación en cuatro losas, alrededor del hueco."""
    hx, hy = HUECO_W / 2, HUECO_F / 2
    a, b, c, d = HUECO[0] - hx, HUECO[0] + hx, HUECO[1] - hy, HUECO[1] + hy
    for p, q, r, s in ((x0, x1, d, y1), (x0, x1, y0, c), (x0, a, c, d), (b, x1, c, d)):
        box(par, ((p + q) / 2, (r + s) / 2, z), (q - p, s - r, alto), color, 0.003)


def hacer_hotel(h):
    """Muros en corte, forjado, salida con su toldo a rayas y medallón de luna y estrellas. Devuelve las dos hojas."""
    w, d = W / 2, D / 2
    box(h, (0, 0, 0.03), (W + 0.1, D + 0.08, 0.06), PERLA_2, 0.015)
    box(h, (-0.03, 0, 0.08), (W - 0.1, D - 0.04, 0.04), "#d9b99a", 0.006)
    # Planta baja: pared del fondo y de la izquierda, tabique y muro de la salida.
    box(h, (-0.05, d - 0.05, 0.6), (W - 0.1, 0.1, 1.08), VINO, 0.008)
    box(h, (-0.32, d - 0.106, 0.62), (1.55, 0.012, 1.02), CREMA, 0.003)
    box(h, (-w + 0.05, -0.05, 0.6), (0.1, D - 0.1, 1.08), VINO, 0.008)
    box(h, (-w + 0.106, -0.04, 0.62), (0.012, 1.14, 1.02), CREMA, 0.003)
    box(h, (-w + 0.116, -0.04, 0.24), (0.014, 1.12, 0.26), VINO_2, 0.003)
    box(h, (TABIQUE - 0.03, 0.31, 0.6), (0.06, 0.46, 1.04), CREMA, 0.008)
    box(h, ((TABIQUE + w) / 2 + 0.01, -d + 0.05, 0.6), (w - TABIQUE - 0.02, 0.1, 1.08), VINO, 0.008)
    box(h, (TABIQUE - 0.012, -d + 0.05, 0.59), (0.06, 0.13, 1.06), MADERA, 0.014)  # jamba de la puerta interior
    cyl(h, (TABIQUE - 0.012, -d - 0.03, 0.56), 0.026, 0.05, brass(), 0.006, FRONT, n=16)
    for y, f in ((-0.525, 0.05), (0.575, 0.15)):
        box(h, (w - 0.05, y, 0.6), (0.1, f, 1.08), VINO, 0.004)
    box(h, (w - 0.05, 0, 1.055), (0.1, 1.0, 0.16), VINO, 0.004)
    box(h, (0.84, 0.0, 0.12), (0.5, 1.0, 0.05), CARA, 0.006)
    # Marco de porcelana de la puerta de la calle, umbral y dos hojas que abren hacia dentro.
    for y in (-0.53, 0.53):
        box(h, (w + 0.012, y, 0.53), (0.05, 0.08, 0.94), PORCELANA, 0.014)
    box(h, (w + 0.012, 0, 1.03), (0.056, 1.16, 0.08), PORCELANA, 0.014)
    box(h, (w + 0.03, 0, 0.075), (0.1, 0.98, 0.05), brass(), 0.012)
    hojas = []
    for s in (-1, 1):
        g = group("Hoja de la salida", h, (w - 0.03, s * 0.488, 0.15))
        box(g, (0, -s * 0.24, 0.41), (0.034, 0.47, 0.82), MADERA_3, 0.01)
        for z in (0.25, 0.6):
            box(g, (0.0, -s * 0.24, z), (0.046, 0.34, 0.28), VIDRIO, 0.006)
        cyl(g, (0.036, -s * 0.42, 0.42), 0.016, 0.3, brass(), 0.004, n=12)
        hojas.append((g, s))
    # Toldo de la salida: ocho franjas en pendiente con su festón.
    for k in range(8):
        y, color = -0.5775 + 0.165 * k, CREMA if k % 2 else VINO_2
        box(h, (w + 0.165, y, 1.255), (0.37, 0.158, 0.03), color, 0.008, (0, deg(35), 0))
        cyl(h, (w + 0.315, y, 1.125), 0.077, 0.026, color, 0.006, (0, pi / 2, 0), n=28)
    # Fachada de la salida: flecha ámbar hacia la calle y farolillo.
    box(h, (0.88, -d - 0.012, 0.66), (0.44, 0.03, 0.24), CARA, 0.012)
    box(h, (0.83, -d - 0.034, 0.66), (0.2, 0.02, 0.07), lit(AMBAR, 0.8), 0.006)
    cyl(h, (0.965, -d - 0.034, 0.66), 0.1, 0.02, lit(AMBAR, 0.8), 0.004, (pi / 2, pi / 2, 0), n=3)
    box(h, (0.88, -d - 0.008, 0.22), (0.5, 0.024, 0.2), VINO_3, 0.01)
    # Forjado y, colgando de él, la bambalina a rayas de toda la fachada.
    losas(h, -w, w, -d, d, 1.2, 0.12, PORCELANA)
    losas(h, -w + 0.1, w - 0.1, -d + 0.02, d - 0.1, PISO - 0.0075, 0.015, MADERA)
    for k in range(9):
        x, color = -w + 0.1333 + 0.2667 * k, VINO_2 if k % 2 else CREMA
        box(h, (x, -d - 0.02, 1.175), (0.259, 0.034, 0.16), color, 0.008)
        cyl(h, (x, -d - 0.02, 1.1), 0.126, 0.03, color, 0.006, FRONT, n=28)
    # Habitación: pared de papel a rayas finas, zócalo claro, muro izquierdo y antepecho derecho.
    box(h, (-w + 0.05, -0.05, (1.26 + ALTO_H) / 2), (0.1, D - 0.1, ALTO_H - 1.26), VINO, 0.008)
    box(h, (-w + 0.106, -0.04, PISO + 0.16), (0.014, 1.12, 0.3), CREMA, 0.004)
    box(h, (0, d - 0.05, (1.26 + ALTO_H) / 2), (W, 0.1, ALTO_H - 1.26), VINO, 0.008)
    box(h, (0.05, d - 0.107, PISO + 0.16), (W - 0.24, 0.014, 0.3), CREMA, 0.004)
    for k in range(5):
        box(h, (-1.0 + 0.5 * k, d - 0.103, 2.08), (0.022, 0.008, 0.94), VINO_2, 0.002)
    box(h, (w - 0.05, -0.02, 1.38), (0.1, D - 0.16, 0.24), VINO, 0.008)
    box(h, (w - 0.05, -0.02, 1.52), (0.15, D - 0.14, 0.05), PORCELANA, 0.014)
    # Cornisa, remates de latón y medallón.
    box(h, (0, d - 0.05, ALTO_H + 0.035), (W + 0.1, 0.2, 0.09), PORCELANA, 0.02)
    box(h, (-w + 0.05, -0.1, ALTO_H + 0.03), (0.2, D - 0.12, 0.08), PORCELANA, 0.02)
    for x, y in ((-w + 0.05, -d + 0.1), (w - 0.06, d - 0.05), (-w + 0.05, d - 0.05)):
        cyl(h, (x, y, ALTO_H + 0.1), 0.05, 0.06, brass(), 0.012, n=20)
        ball(h, (x, y, ALTO_H + 0.17), 0.06, brass(), n=18)
    m = group("Medallón", h, (-0.36, d - 0.14, ALTO_H + 0.02))
    cyl(m, Z, 0.4, 0.14, VINO_3, 0.03, FRONT, n=64)
    ring(m, (0, -0.07, 0), 0.36, 0.03, brass(), rot=FRONT)
    cyl(m, (-0.07, -0.074, 0.03), 0.2, 0.03, CREMA, 0.008, FRONT, n=44)
    cyl(m, (0.02, -0.087, 0.07), 0.17, 0.03, VINO_3, 0.006, FRONT, n=44)
    for x, z in ((0.17, 0.1), (0.05, 0.12), (0.13, -0.06)):
        for g, y in ((0, -0.086), (180, -0.092)):
            cyl(m, (x, y - 0.014, z), 0.055, 0.022, brass(), 0.003, (pi / 2, deg(g), 0), n=3)
    return hojas


def hacer_vestibulo(h):
    """Mostrador con timbre, butaca, alfombra y el carril ámbar que ya lleva a la puerta interior."""
    box(h, (0.14, HUECO[1], SUELO + 0.008), (0.78, 0.3, 0.02), AMBAR, 0.006)
    for x in (-0.1, 0.1, 0.3):
        cyl(h, (x, HUECO[1], SUELO + 0.022), 0.07, 0.012, CREMA, 0.003, (0, 0, -pi / 2), n=3)
    r = group("Recepción", h, (-0.72, 0.02, SUELO), (0, 0, deg(16)))
    box(r, (0, 0, 0.2), (0.6, 0.24, 0.4), MADERA_2, 0.02)
    box(r, (0, -0.128, 0.2), (0.5, 0.02, 0.26), VINO_2, 0.01)
    box(r, (0, 0, 0.42), (0.68, 0.32, 0.045), PORCELANA, 0.016)
    cyl(r, (0.18, -0.04, 0.455), 0.07, 0.024, MADERA_3, 0.006, n=24)
    ball(r, (0.18, -0.04, 0.468), (0.06, 0.06, 0.05), brass(), n=20)
    ball(r, (0.18, -0.04, 0.522), 0.014, brass(), n=10)
    box(r, (-0.14, -0.02, 0.452), (0.24, 0.17, 0.018), CREMA, 0.005)
    b = group("Butaca", h, (-0.12, 0.14, SUELO), (0, 0, deg(20)))
    box(b, (0, 0, 0.11), (0.38, 0.34, 0.2), COLCHA, 0.04)
    box(b, (0, 0.15, 0.28), (0.37, 0.09, 0.34), COLCHA, 0.04)
    for s in (-1, 1):
        box(b, (s * 0.2, -0.01, 0.2), (0.08, 0.34, 0.2), COLCHA, 0.034)


def hacer_habitacion(h):
    """Cama, mesita, ventana con cortinas, barandilla y marco del hueco."""
    c = group("Cama", h, (-0.76, 0.18, PISO))
    box(c, (0, 0.31, 0.33), (0.7, 0.06, 0.62), AZUL, 0.03)
    box(c, (0, -0.05, 0.12), (0.64, 0.66, 0.12), MADERA, 0.02)
    box(c, (0, -0.04, 0.22), (0.6, 0.62, 0.12), MARFIL, 0.04)
    box(c, (0, -0.13, 0.26), (0.63, 0.46, 0.09), COLCHA, 0.036)
    box(c, (0, 0.17, 0.32), (0.44, 0.2, 0.1), PORCELANA, 0.045)
    m = group("Mesita", h, (*MESITA, PISO))
    cyl(m, (0, 0, 0.02), 0.13, 0.03, MADERA_3, 0.01, n=28)
    cyl(m, (0, 0, 0.14), 0.04, 0.24, MADERA_2, 0.01, n=20)
    cyl(m, (0, 0, 0.275), 0.2, 0.05, MADERA, 0.014, n=44)
    ring(m, (0, 0, 0.275), 0.2, 0.012, brass())
    v = group("Ventana", h, (0.42, D / 2 - 0.1, 2.12))
    box(v, (0, -0.02, 0), (0.54, 0.04, 0.54), MADERA_2, 0.012)
    for s in (-1, 1):
        box(v, (s * 0.115, -0.045, 0), (0.2, 0.02, 0.46), lit("#ffdf9a", 0.7), 0.006)
        box(v, (s * 0.29, -0.056, -0.02), (0.15, 0.05, 0.62), CREMA, 0.022)
    cyl(v, (0, -0.06, 0.31), 0.018, 0.84, brass(), 0.004, (0, pi / 2, 0), n=12)
    # Barandilla ante ella y borde de latón del hueco.
    for z in (0.05, 0.3):
        cyl(h, (-0.78, -D / 2 + 0.05, PISO + z), 0.018 + 0.006 * (z > 0.1), 0.64, brass(), 0.004, (0, pi / 2, 0), n=14)
    for k in range(5):
        cyl(h, (-1.09 + 0.155 * k, -D / 2 + 0.05, PISO + 0.16), 0.012, 0.3, brass(), 0.003, n=10)
    x, y, a, b = *HUECO, HUECO_W / 2 + 0.012, HUECO_F / 2 + 0.012
    for s in (-1, 1):
        box(h, (x, y + s * b, PISO + 0.008), (2 * a + 0.03, 0.03, 0.024), brass(), 0.007)
        box(h, (x + s * a, y, PISO + 0.008), (0.03, 2 * b - 0.032, 0.024), brass(), 0.007)


def hacer_portatil(h):
    """Escritorio y portátil grande. Devuelve el conjunto que bota y la tapa."""
    m = group("Escritorio", h, (*ESCRITORIO, PISO))
    box(m, (0, 0, 0.315), (0.76, 0.5, 0.05), MADERA, 0.016)
    for x in (-0.32, 0.32):
        for y in (-0.19, 0.19):
            box(m, (x, y, 0.147), (0.055, 0.055, 0.29), MADERA_2, 0.012)
    p = group("Portátil", m, (0, -0.02, 0.343), (0, 0, deg(16)))
    box(p, (0, 0, 0.025), (0.7, 0.42, 0.045), GRAFITO, 0.016)
    for j in range(3):
        box(p, (0, 0.03 + j * 0.065, 0.051), (0.6, 0.048, 0.012), NIEBLA, 0.004)
    box(p, (0, -0.12, 0.05), (0.2, 0.1, 0.008), GRIS, 0.003)
    t = group("Tapa", p, (0, 0.2, 0.05))
    box(t, (0, 0, 0.26), (0.7, 0.032, 0.5), GRAFITO, 0.016)
    box(t, (0, -0.018, 0.265), (0.63, 0.012, 0.42), lit(CELESTE, 0.55), 0.004)
    box(t, (-0.13, -0.027, 0.4), (0.28, 0.01, 0.045), MARFIL, 0.004)
    box(t, (-0.17, -0.027, 0.32), (0.2, 0.01, 0.035), CARA, 0.004)
    box(t, (0.15, -0.027, 0.2), (0.2, 0.012, 0.14), MARFIL, 0.006)
    box(t, (0.15, -0.036, 0.2), (0.21, 0.012, 0.04), AMBAR, 0.004)
    return p, t


def hacer_carta(par, nombre, banda, disco=False):
    """Carta grande de pie, con el origen en su centro: solapa por delante y banda de color a los dos lados."""
    raiz = group(nombre, par)
    g = group("Sobre", raiz, Z, Z, 1.15)
    box(g, Z, (0.48, 0.05, 0.35), MARFIL, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.11, -0.029, 0.095), (0.26, 0.012, 0.02), GRIS, 0.004, (0, s * deg(32), 0))
    box(g, (0, 0, -0.075), (0.492, 0.066, 0.1), lit(banda, 0.45), 0.01)
    if disco:
        hacer_disco(group("Disco menta", g, (0, -0.07, 0.03)), 0.23, True)
    return raiz


def hacer_disco(g, r, bien):
    """Disco de sí (menta, con un visto) o de no (coral, con un aspa)."""
    cyl(g, Z, r, 0.06, lit(mint if bien else coral, 0.75), 0.016, FRONT, n=56)
    ring(g, (0, -0.03, 0), r * 0.9, 0.014, PORCELANA, rot=FRONT)
    if bien:
        line(g, [(-0.42 * r, -0.04, 0), (-0.1 * r, -0.04, -0.34 * r), (0.46 * r, -0.04, 0.36 * r)], 0.15 * r, PORCELANA)
    else:
        for i, a in enumerate((45, -45)):
            box(g, (0, -0.042 - 0.004 * i, 0), (1.15 * r, 0.03, 0.26 * r), PORCELANA, 0.01, (0, deg(a), 0))


def hacer_movil(h):
    """Móvil enorme, con pantalla ámbar, y tres ondas sobre su esquina. Devuelve el móvil y las ondas."""
    g = group("Móvil", h, (*MOVIL, PISO + 0.004), (0, 0, deg(-HG - 6)))
    box(g, (0, 0, 0.45), (0.46, 0.08, 0.9), GRAFITO, 0.034)
    box(g, (0, -0.036, 0.46), (0.39, 0.016, 0.74), lit(AMBAR, 0.8), 0.006)
    box(g, (0, -0.043, 0.865), (0.12, 0.01, 0.022), SOMBRA, 0.004)
    cyl(g, (0, -0.043, 0.05), 0.024, 0.012, NIEBLA, 0.003, FRONT, n=20)
    for k in range(4):  # barras de cobertura
        alto = 0.09 + 0.085 * k
        box(g, (-0.12 + 0.08 * k, -0.048, 0.24 + alto / 2), (0.055, 0.014, alto), MARFIL, 0.005)
    box(g, (0, -0.048, 0.7), (0.24, 0.014, 0.06), CARA, 0.006)
    ondas = []
    for r in (0.2, 0.36, 0.52):
        o = group("Onda", h, (*MOVIL, PISO + 0.88), (0, 0, deg(-HG)))
        ring(o, Z, r, 0.032, lit(AMBAR, 1.0), a0=deg(28), a1=deg(118), rot=FRONT)
        ondas.append(o)
    return g, ondas


def hacer_llave(h):
    """Llave de latón, de pie: la punta abajo, en el origen, y el ojo arriba."""
    g = group("Llave", h, Z, (0, 0, deg(-HG)))
    cyl(g, (0, 0, 0.22), 0.032, 0.42, brass(), 0.008, n=20)
    for z, w in ((0.05, 0.15), (0.13, 0.11)):
        box(g, (w / 2 + 0.015, 0, z), (w, 0.045, 0.05), brass(), 0.01)
    for z in (0.36, 0.43):
        cyl(g, (0, 0, z), 0.052, 0.03, brass("#b5792f"), 0.008, n=20)
    ring(g, (0, 0, 0.555), 0.105, 0.034, brass(), rot=FRONT)
    return g


def hacer_campana(h):
    """Campana de cristal casi transparente, con aro, cuatro nervios y pomo de latón. El origen, en la base."""
    g = group("Campana", h, Z)
    vidrio = material("#d9f1f7", 0.0, 0.12)
    vidrio.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.08
    tramos = ((0.03, 0.185), (0.5, 0.185), (0.64, 0.13), (0.72, 0.045))  # (altura, radio)
    for (z0, r0), (z1, r1) in zip(tramos, tramos[1:]):
        cyl(g, (0, 0, (z0 + z1) / 2), r0, z1 - z0 - 0.004, vidrio, 0.002, name="Cristal", n=44, top=r1)
    for k in range(4):
        c, s = cos(pi / 4 + k * pi / 2), sin(pi / 4 + k * pi / 2)
        line(g, [((r + 0.004) * c, (r + 0.004) * s, z) for z, r in tramos], 0.012, brass())
    cyl(g, (0, 0, 0.018), 0.205, 0.036, brass(), 0.01, n=48)
    ring(g, (0, 0, 0.5), 0.189, 0.011, brass())
    for a, z0, z1 in ((-20, 0.12, 0.42), (-12, 0.24, 0.46)):  # brillos, a un lado: de frente taparían la llave
        c, s = 0.187 * cos(deg(a)), 0.187 * sin(deg(a))
        line(g, [(c, s, z0), (c, s, z1)], 0.011, lit("#e6f8fd", 0.9))
    cyl(g, (0, 0, 0.73), 0.055, 0.03, brass(), 0.008, n=20)
    ball(g, (0, 0, 0.782), 0.045, brass(), n=18)
    return g


def hacer_torre(e):
    """La pasarela: torre violeta con embudo, volante y farol; abajo, la boca ámbar y la portezuela celeste."""
    t, m = group("Pasarela", e, (*TORRE, S), (0, 0, deg(TORRE_G))), LADO / 2
    box(t, (0, 0, 0.05), (LADO + 0.1, LADO + 0.06, 0.1), VIOLETA_3, 0.025)
    box(t, (0, 0, ALTO / 2 + 0.02), (LADO, LADO, ALTO - 0.04), VIOLETA, 0.05)
    for z in (1.09, ALTO - 0.15):
        box(t, (0, 0, z), (LADO + 0.05, LADO + 0.05, 0.065), VIOLETA_2, 0.018)
    box(t, (0, 0, ALTO + 0.03), (LADO + 0.16, LADO + 0.16, 0.12), PORCELANA, 0.03)
    for x in (-0.46, 0.46):
        for z in (1.2, 1.56, 2.14):
            cyl(t, (x, -m - 0.006, z), 0.032, 0.02, brass(), 0.006, FRONT, n=14)
    # Embudo, donde caen los mensajes que llegan por el aire.
    cyl(t, (0, -m - 0.05, 1.87), 0.19, 0.11, brass(), 0.012, FRONT, n=48, top=0.25)
    ring(t, (0, -m - 0.11, 1.87), 0.24, 0.028, brass(), rot=FRONT)
    cyl(t, (0, -m - 0.107, 1.87), 0.2, 0.012, SOMBRA, 0.003, FRONT, n=40)
    cyl(t, (0, -m - 0.03, 1.38), 0.075, 0.08, VIOLETA_3, 0.012, FRONT, n=24)
    v = group("Volante", t, (0, -m - 0.095, 1.38))
    ring(v, Z, 0.2, 0.03, brass(), rot=FRONT)
    for k in range(3):
        box(v, (0, 0.002 * k, 0), (0.38, 0.026, 0.034), brass(), 0.009, (0, k * pi / 3, 0))
    cyl(v, (0, -0.026, 0), 0.058, 0.05, brass("#b5792f"), 0.012, FRONT, n=24)
    # Boca ámbar, siempre abierta, y chapa ciega donde irá la portezuela.
    x, color = -CARRIL, lit(AMBAR, 0.35)
    box(t, (x, -m - 0.008, 0.52), (0.36, 0.024, 0.78), SOMBRA, 0.006)
    for s in (-1, 1):
        box(t, (x + s * 0.205, -m - 0.02, 0.52), (0.07, 0.07, 0.84), color, 0.014)
    box(t, (x, -m - 0.021, 0.97), (0.49, 0.082, 0.075), color, 0.014)
    for k in range(3):
        box(t, (x, -m - 0.03, 0.78 - 0.1 * k), (0.33, 0.016, 0.034), VIOLETA_2, 0.005)
    box(t, (CARRIL, -m - 0.006, 0.55), (0.44, 0.024, 0.84), VIOLETA_3, 0.01)
    for x in (-0.18, 0.18):
        for z in (0.2, 0.9):
            cyl(t, (CARRIL + x, -m - 0.02, z), 0.024, 0.02, brass(), 0.005, FRONT, n=12)
    # Farol: apagado, y encendido en menta cuando contesta.
    cyl(t, (0, 0, ALTO + 0.13), 0.2, 0.09, brass(), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.29), 0.14, 0.24, NIEBLA, 0.02, n=36)
    luz = group("Luz del farol", t, (0, 0, ALTO + 0.29))
    cyl(luz, Z, 0.158, 0.236, lit(mint, 1.7), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.47), 0.21, 0.13, brass(), 0.012, n=36, top=0.05)
    ball(t, (0, 0, ALTO + 0.555), 0.045, brass(), n=16)
    # Portezuela celeste con su candado grande, que cuelga de un cáncamo.
    p = group("Portezuela", t, (CARRIL, -m, 0))
    box(p, (0, -0.03, 0.54), (0.37, 0.05, 0.8), CELESTE, 0.014)
    for s in (-1, 1):
        box(p, (s * 0.215, -0.036, 0.54), (0.065, 0.07, 0.88), PORCELANA, 0.014)
        box(p, (s * 0.12, -0.062, 0.24), (0.09, 0.02, 0.16), "#4b8fd0", 0.006)
    box(p, (0, -0.037, 0.98), (0.506, 0.082, 0.07), PORCELANA, 0.014)
    box(p, (0, -0.075, 0.9), (0.12, 0.07, 0.05), brass(), 0.012)
    c = group("Candado", p, (0, -0.15, 0.9))
    ring(c, (0, 0, -0.13), 0.115, 0.03, brass("#c9d2da"), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(c, (s * 0.115, 0, -0.17), 0.03, 0.1, brass("#c9d2da"), 0.004, n=16)
    box(c, (0, 0, -0.34), (0.38, 0.13, 0.29), brass(), 0.04)
    box(c, (0, -0.066, -0.34), (0.3, 0.016, 0.21), brass("#b5792f"), 0.007)
    cyl(c, (0, -0.076, -0.31), 0.042, 0.018, SOMBRA, 0.004, FRONT, n=20)
    box(c, (0, -0.077, -0.375), (0.032, 0.018, 0.09), SOMBRA, 0.004)
    return t, v, luz, p, c


def hacer_carril(par, lado, color, z, flechas=()):
    """Banda lisa a lo largo de la calle: un tubo aplastado. Las flechas marcan el sentido, a esas distancias."""
    g = group("Banda", par, (0, 0, S + z), Z, (1, 1, 0.08))
    n = 40
    line(g, [(*en_calle(0.3 + (CALLE - 0.55) * k / n, lado, 0)[:2], 0) for k in range(n + 1)], 0.245, color)
    for s in flechas:
        f = group("Flecha", par, en_calle(s, lado, z + 0.026), (0, 0, deg(rumbo(s))))
        box(f, (-0.1, 0, 0), (0.2, 0.07, 0.014), PORCELANA, 0.004)
        cyl(f, (0.05, 0, 0.001), 0.11, 0.016, PORCELANA, 0.004, (0, 0, -pi / 2), n=3)


def hacer_barrera(par):
    """Barrera gruesa a rayas coral, de dos largueros, con pies y una luz. Origen en el suelo; su frente mira a -y."""
    for z, alto, y in ((0.7, 0.28, -0.03), (0.31, 0.2, -0.026)):
        for k in range(6):
            box(par, (-0.335 + 0.134 * k, y, z), (0.133, 0.14, alto), PORCELANA if k % 2 else lit(coral, 0.35), 0.012)
    for s in (-1, 1):
        box(par, (s * 0.33, 0.075, 0.47), (0.08, 0.06, 0.86), GRAFITO, 0.014)
        box(par, (s * 0.33, 0.02, 0.03), (0.12, 0.46, 0.055), GRAFITO, 0.018)
        cyl(par, (s * 0.33, 0.075, 0.93), 0.05, 0.05, brass(), 0.01, n=20)
        ball(par, (s * 0.33, 0.075, 0.975), (0.05, 0.05, 0.045), lit(coral, 1.2), n=16)


def hacer_lupa(par):
    """Lupa gigante sin cristal: deja ver lo que hay detrás. El centro de la lente, en el origen."""
    ring(par, Z, R_LUPA, 0.052, brass(), rot=FRONT)
    ring(par, (0, -0.03, 0), R_LUPA - 0.055, 0.016, "#dff5fb", rot=FRONT)
    ring(par, (0, -0.012, 0), R_LUPA - 0.13, 0.013, lit("#e6f8fd", 0.8), a0=deg(112), a1=deg(165), rot=FRONT)
    cyl(par, (0, 0, -R_LUPA - 0.07), 0.045, 0.14, brass(), 0.01, n=20)
    cyl(par, (0, 0, -R_LUPA - 0.1 - MANGO / 2), 0.062, MANGO, MADERA_3, 0.02, n=24, top=0.05)
    cyl(par, (0, 0, -R_LUPA - 0.1 - MANGO + 0.03), 0.07, 0.05, brass(), 0.012, n=24)


def hacer_reloj(e):
    """Reloj de poste en la rotonda de césped, con doce marcas. Devuelve la esfera que tiembla y las agujas."""
    g = group("Reloj", e, (0.56, 0.62, S))
    cyl(g, (0, 0, 0.03), 0.4, 0.06, PERLA_3, 0.018, n=56)
    cyl(g, (0, 0, 0.065), 0.345, 0.03, VERDE_2, 0.012, n=56)
    cyl(g, (0, 0, 0.13), 0.12, 0.12, GRAFITO, 0.02, n=28, top=0.09)
    cyl(g, (0, 0, 0.72), 0.045, 1.2, GRAFITO, 0.008, n=20)
    for z in (0.24, 1.2):
        cyl(g, (0, 0, z), 0.07, 0.05, brass(), 0.012, n=24)
    esfera = group("Esfera del reloj", g, (0, 0, 1.3))
    cyl(esfera, (0, 0, 0.02), 0.09, 0.08, brass(), 0.012, n=24, top=0.05)
    c = group("Caja", esfera, (0, 0, 0.46))
    cyl(c, Z, 0.42, 0.16, GRAFITO, 0.04, FRONT, n=64)
    cyl(c, (0, -0.075, 0), 0.355, 0.03, MARFIL, 0.006, FRONT, n=56)
    ring(c, (0, -0.085, 0), 0.375, 0.026, brass(), rot=FRONT)
    for k in range(12):
        a, gordo = k * pi / 6, not k % 3
        box(c, (0.3 * sin(a), -0.094, 0.3 * cos(a)), (0.034 if gordo else 0.018, 0.012, 0.075 if gordo else 0.045),
            VINO if gordo else GRIS, 0.004, (0, a, 0))
    agujas = []
    for largo, ancho, y, color in ((0.17, 0.05, -0.1, VINO), (0.27, 0.036, -0.116, CARA)):
        a = group("Aguja", c, (0, y, 0))
        box(a, (0, 0, largo / 2 - 0.03), (ancho, 0.013, largo), color, 0.005)
        agujas.append(a)
    cyl(c, (0, -0.125, 0), 0.034, 0.03, brass(), 0.006, FRONT, n=20)
    ball(c, (0, 0, 0.455), 0.05, brass(), n=16)
    return esfera, agujas


def hacer_calle(e):
    """Suelo gris perla, bordillos, arbolillos, carro de maletas y banco. Devuelve lo que se mece."""
    cyl(e, (0, 0, S - 0.006), 2.86, 0.012, PERLA, 0.004, n=112)
    hacer_carril(e, CARRIL, AMBAR, 0.006, (0.45, 1.25, 1.85, 2.4))
    hacer_carril(e, -CARRIL, PERLA_2, 0.002)
    for lado in (-2 * CARRIL - 0.02, 2 * CARRIL + 0.02):
        tramo = [en_calle(0.14 + (CALLE - 0.3) * k / 24, lado, 0.02) for k in range(25)]
        line(e, tramo, 0.032, PORCELANA)
    copas = []
    for x, y, k in ((-1.02, -1.66, 0.82), (0.08, 1.2, 1.15), (2.55, -0.72, 0.95)):
        g = group("Arbolillo", e, (x, y, S), Z, k)
        box(g, (0, 0, 0.12), (0.28, 0.28, 0.24), VINO_3, 0.02)
        box(g, (0, 0, 0.235), (0.32, 0.32, 0.04), PORCELANA, 0.012)
        mata = group("Copa", g, (0, 0, 0.25))
        cyl(mata, (0, 0, 0.08), 0.025, 0.2, MADERA_3, 0.004, n=12)
        ball(mata, (0, 0, 0.28), 0.17, VERDE, n=24)
        ball(mata, (0, 0, 0.5), 0.115, VERDE_2, n=20)
        copas.append(mata)
    # Carro de maletas de latón, a la puerta.
    c = group("Carro de maletas", e, (-2.12, -1.22, S), (0, 0, deg(-26)))
    box(c, (0, 0, 0.12), (0.72, 0.4, 0.05), VINO_2, 0.018)
    for x in (-0.28, 0.28):
        for y in (-0.15, 0.15):
            cyl(c, (x, y, 0.05), 0.05, 0.035, SOMBRA, 0.01, FRONT, n=20)
        cyl(c, (x, 0.17, 0.42), 0.018, 0.58, brass(), 0.004, n=12)
    cyl(c, (0, 0.17, 0.71), 0.018, 0.6, brass(), 0.004, (0, pi / 2, 0), n=12)
    maletas = group("Maletas", c, (0, 0, 0.147))
    for x, z, w, alto, color in ((-0.14, 0.12, 0.34, 0.24, AMARILLA), (0.2, 0.17, 0.24, 0.34, COLCHA),
                                 (-0.15, 0.325, 0.28, 0.16, MARFIL)):
        box(maletas, (x, -0.02, z), (w, 0.24, alto), color, 0.034)
        box(maletas, (x, -0.022, z), (w * 0.4, 0.252, alto + 0.008), MADERA_3, 0.006)
        ring(maletas, (x, -0.02, z + alto / 2), 0.04, 0.011, MADERA_3, a0=0, a1=pi, rot=FRONT)
    copas.append(maletas)
    b = group("Banco", e, (0.55, -2.25, S), (0, 0, deg(6)))
    for y in (-0.09, 0.03):
        box(b, (0, y, 0.2), (0.8, 0.1, 0.035), MADERA, 0.012)
    for x in (-0.31, 0.31):
        box(b, (x, -0.03, 0.09), (0.05, 0.22, 0.18), GRAFITO, 0.012)
    return copas


def hacer_persona(par, talla_, torso, pelo, piel, piernas, manos, cabeza, rizos=False):
    """Persona articulada con el origen en los pies. `manos` y `cabeza` son funciones de la pose."""
    c = group("Cuerpo", par, Z, Z, talla_)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, piernas, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, torso, n=18)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, torso, 0.02, top=0.072, n=24)
        ball(b, (0, 0, -BRAZO), 0.07, piel, n=18)

        def hacia(f, s=s):
            return tuple(q - h for q, h in zip(manos[s](f), (s * HOMBRO[0], *HOMBRO[1:])))
        graba(b, GIRO, lambda f, hacia=hacia: apunta(hacia(f)))
        graba(b, "scale", lambda f, hacia=hacia: (1, 1, hypot(*hacia(f)) / BRAZO))
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel, n=24)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    if rizos:
        for k in range(7):
            a = pi * (k / 6) * 1.1 - 0.15
            ball(n, (0.2 * cos(a), 0.03, 0.2 + 0.18 * sin(a)), 0.085, pelo, n=14)
        for s in (-1, 1):
            ball(n, (s * 0.18, 0.1, 0.06), 0.095, pelo, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    graba(n, GIRO, lambda f: tuple(deg(v) for v in cabeza(f)))
    return c


# Montaje ---------------------------------------------------------------------------------------------


def anima_hotel(e):
    h = group("Hotel", e, (*HOTEL, S), (0, 0, deg(HG)))
    hojas = hacer_hotel(h)
    hacer_vestibulo(h)
    hacer_habitacion(h)
    # Las hojas de la calle: cerradas y temblando en `llama`; abiertas desde que se ve el corte.
    abre = pista((19, 0.0), (20, 20.0), (22, -4.0), (23, 0.0), (100, 0.0), (101, 88.0))
    for g, s in hojas:
        graba(g, GIRO, lambda f, s=s: (0, 0, deg(-s * abre(f))))
    p, tapa = hacer_portatil(h)
    bota(p, pista((3, 1.0), (4, 0.9), (6, 1.0), (40, 1.0), (41, 0.94), (43, 1.0), *recibe(67), (163, 1.0)))
    vuelca = pista((1, -9.0), (2, -9.0), (3, 6.0), (5, -15.0), (8, -9.0), (66, -9.0), (68, -15.0), (70, -9.0))
    graba(tapa, GIRO, lambda f: (deg(vuelca(f)), 0, 0))
    ella = group("Quien teletrabaja", h)
    hacer_persona(ella, TALLA, VERDE, PELO, PIEL, CARA, MANOS, CABEZA, rizos=True)
    graba(ella, "location", lambda f: (*SITIO, PISO + 0.006 + ELLA(f)[0]))
    graba(ella, GIRO, lambda f: (deg(ELLA(f)[2]), 0, deg(ELLA(f)[1])))
    carta = hacer_carta(h, "Carta que no llega", AMBAR)
    graba(carta, "location", LLAMA)
    talla(carta, LLAMA_K)
    graba(carta, GIRO, lambda f: (0, deg(LLAMA_L(f)), deg(LLAMA_G(f))))
    anima_movil(h)
    ll = hacer_llave(h)
    graba(ll, "location", llave)
    visible(ll, ACCIONES["guarda"])
    c = hacer_campana(h)
    graba(c, "location", CAMPANA)
    talla(c, CAMPANA_K, CAMPANA_F)


def anima_movil(h):
    g, ondas = hacer_movil(h)
    crece = pista((35, HIDE), (36, 0.25), (37, 0.2), (40, 1.1), (42, 0.96), (43, 1.0), (50, 1.0), (51, 0.94), (53, 1.0),
                  (70, 1.0), (71, HIDE))
    ladea = pista((36, 0.0), (38, 12.0), (41, -7.0), (43, 0.0), (50, 0.0), (52, -6.0), (54, 0.0))
    graba(g, "scale", lambda f: (1.08 * crece(f),) * 3)
    graba(g, GIRO, lambda f: (0, deg(ladea(f)), deg(-HG - 6)))
    for i, o in enumerate(ondas):
        a = 41 + 2 * i
        k = pista((a - 1, HIDE), (a + 1, 1.16), (a + 2, 1.0), (50 + i, 1.0), (52 + i, 1.2), (54 + i, 1.0), (70, 1.0),
                  (71, HIDE))
        graba(o, "scale", lambda f, k=k: (k(f),) * 3)


def anima_calle(e):
    copas = hacer_calle(e)
    golpes = ((11, 17, 3), (20, 26, 4), (40, 46, 3), (57, 63, 4), (67, 70, 0), (87, 90, 0), (94, 99, 5),
              (GOLPE_B, GOLPE_B + 6, 6), (115, 125, 4), (153, 158, 4))
    for i, c in enumerate(copas):
        tiembla(c, *((a, b, (g * 0.5, g * (1 if i < 3 else 0.5), 0)) for a, b, g in golpes if g))
    esfera, (hora, minuto) = hacer_reloj(e)
    vuelta = pista((23, 0.0), *valores_gesto(24, 31, 0.0, 180.0, 0.1, 0.08), (34, 180.0), (35, 40.0))
    graba(minuto, GIRO, lambda f: (0, deg(-60 + vuelta(f)), 0))
    graba(hora, GIRO, lambda f: (0, deg(50 + vuelta(f) / 2), 0))
    tiembla(esfera, (24, 32, 9), (54, 59, 5), (GOLPE_B, GOLPE_B + 6, 5))
    # Quien espera en la acera, al fondo, con su maleta: sigue con la cabeza lo que pasa.
    v = group("Viajero", e, (1.02, 1.42, S))
    mira = pista((1, (0.0, 0.0, -20.0)), (16, (0.0, 0.0, -20.0)), (21, (8.0, 0.0, -40.0)), (24, (8.0, 0.0, -40.0)),
                 (28, (-20.0, 0.0, -20.0)), (34, (-20.0, 0.0, -20.0)), (35, (0.0, 0.0, -30.0)),
                 (48, (-10.0, 0.0, -40.0)),
                 (53, (-30.0, 0.0, 0.0)), (57, (-14.0, 0.0, 44.0)), (62, (-14.0, 0.0, 44.0)), (67, (-14.0, 0.0, -40.0)),
                 (70, (-14.0, 0.0, -40.0)), (71, (0.0, 0.0, -30.0)), (91, (0.0, 0.0, 30.0)), (99, (10.0, 0.0, -34.0)),
                 (100, (10.0, 0.0, -34.0)), (101, (0.0, 0.0, -20.0)), (107, (16.0, 0.0, -26.0)),
                 (136, (16.0, 0.0, -26.0)), (137, (10.0, 0.0, -34.0)), (147, (14.0, 0.0, -10.0)),
                 (153, (10.0, 0.0, 34.0)), (166, (10.0, 0.0, 34.0)))
    hacer_persona(v, 0.74, LILA, "#6b4a35", "#d9a07a", LILA_2, {s: (lambda f, s=s: QUIETA[s]) for s in (-1, 1)}, mira)
    salta = {28: 0.03, 58: 0.05, GOLPE_B + 1: 0.09, 154: 0.05}
    graba(v, "location", lambda f: (1.02, 1.42, S + salta.get(f, 0.6 * (salta.get(f - 1, 0) + salta.get(f + 1, 0)))))
    m = group("Maleta del viajero", e, (0.72, 1.34, S))
    box(m, (0, 0, 0.23), (0.26, 0.16, 0.36), AMARILLA, 0.04)
    for z in (0.14, 0.3):
        box(m, (0, 0, z), (0.268, 0.168, 0.028), MADERA_3, 0.007)
    ring(m, (0, 0, 0.41), 0.05, 0.013, SOMBRA, a0=0, a1=pi, rot=FRONT)
    box(m, (0, 0, 0.026), (0.2, 0.1, 0.05), SOMBRA, 0.01)


def anima_torre(e):
    torre, volante, luz, portezuela, candado = hacer_torre(e)
    bota(torre, pista(*recibe(57, 1.3), *recibe(61, 0.8), *recibe(153, 0.5), *recibe(161, 0.4)))
    gira_ = pista(*valores_gesto(56, 60, 0.0, 120.0, 0, 0.08), (61, 120.0),
                  *valores_gesto(62, 66, 120.0, 240.0, 0, 0.08),
                  (70, 240.0), (71, 0.0))
    graba(volante, GIRO, lambda f: (0, deg(gira_(f)), 0))
    visible(luz, (58, 70))
    visible(portezuela, ACCIONES["cerrado"])
    graba(candado, GIRO, lambda f: (0, deg(CANDADO(f)), 0))


def anima_mensajes(e):
    """Las cartas que cruzan la calle o el aire, la barrera, su disco y la lupa."""
    c = hacer_carta(e, "Carta por el móvil", AMBAR)
    graba(c, "location", MOVIL_C)
    talla(c, MOVIL_CK)
    graba(c, GIRO, lambda f: (0, deg(MOVIL_CG(f)), 0))
    r = hacer_carta(e, "Respuesta", AMBAR, True)
    graba(r, "location", RESPUESTA)
    graba(r, "scale", lambda f: (RESPUESTA_K(f) if f <= 70 else HIDE,) * 3)
    graba(r, GIRO, lambda f: (0, deg(RESPUESTA_G(f)), 0))

    b = group("Barrera", e, Z, (0, 0, deg(rumbo(BARRERA_S) + 90)))
    graba(b, "location", BARRERA)
    talla(b, BARRERA_K, BARRERA_F)
    empuje = [(f, g) for c_ in CHOQUES for f, g in ((c_, 0.0), (c_ + 1, 9.0), (c_ + 2, -3.0))]
    cede = pista((101, 0.0), *empuje, (125, 0.0))
    graba(b, GIRO, lambda f: (deg(cede(f)), 0, deg(rumbo(BARRERA_S) + 90)))
    hacer_barrera(b)
    d = group("Disco coral", b, (0, 0.13, 0))
    cyl(d, (0, 0, -0.42), 0.026, 0.5, brass(), 0.006, n=14)
    hacer_disco(group("Cara", d, (0, -0.02, 0), (0, 0, deg(-rumbo(BARRERA_S) - 90))), 0.36, False)
    alza = pose_a_pose([(1, 0.9)], valores_gesto(127, 133, 0.9, 1.46, 0.06, 0.14), [(137, 0.9)])
    graba(d, "location", lambda f: (0, 0.13, alza(f)))
    asoma = pista((127, HIDE), (131, 1.14), (133, 1.0), (136, 1.0), (137, HIDE))
    graba(d, "scale", lambda f: (asoma(f),) * 3)

    for i in range(3):
        c = hacer_carta(e, "Carta bloqueada", AMBAR)
        graba(c, "location", lambda f, i=i: sale_y_choca(i, f)[0])
        graba(c, GIRO, lambda f, i=i: tuple(deg(v) for v in sale_y_choca(i, f)[1]))
        visible(c, (SALEN[i], 136))

    ll = group("Lupa gigante", e)
    hacer_lupa(ll)
    graba(ll, "location", lambda f: (*LUPA(f), LUPA_Z + 0.12 * abs(sin(pi * (f - 91) / 4)) * (91 < f < 99)))
    graba(ll, GIRO, lambda f: (0, deg(LUPA_INCL + LUPA_L(f)), 0))
    graba(ll, "scale", lambda f: (LUPA_K(f) if f <= 100 else HIDE,) * 3)

    carril = group("Carril celeste", e)
    hacer_carril(carril, -CARRIL, CELESTE, 0.01, (0.55, 1.3, 1.95, 2.45))
    visible(carril, ACCIONES["cerrado"])
    c = hacer_carta(e, "Carta celeste", CELESTE)
    graba(c, "location", lambda f: en_calle(CELESTE_S(f), celeste_lado(CELESTE_S(f)),
                                               CELESTE_Z(f) + 0.06))
    # Sale de frente a la calle y acaba de espaldas a la torre: su solapa se ve todo el camino.
    de_cara = pista((0, 48.0), (60, 40.0), (200, TORRE_G))
    graba(c, GIRO, lambda f: (deg(CELESTE_L(f)), 0, deg(de_cara(100 * CELESTE_S(f)))))
    visible(c, ACCIONES["cerrado"])


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(cfg.get("angle", ESC))))
    anima_calle(e)
    anima_hotel(e)
    anima_torre(e)
    anima_mensajes(e)
    return dict(ACCIONES)
