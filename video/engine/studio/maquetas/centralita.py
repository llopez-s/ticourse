"""El teléfono de Informática el primer día de teletrabajo: no para de sonar.

Un teléfono de disco enorme, esmeralda, con auricular, horquilla de latón y cable rizado, sobre una mesa de nogal en
ele. A la izquierda, en el hueco de la mesa, la persona de Informática en una silla alta giratoria, con su taza delante.
A la derecha, una lámpara y una carpeta; en el suelo, una planta y una papelera. Lo que cuentan quienes llaman sale
encima del teléfono, en bocadillos marfil. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  suena      1 colgado, ella mira a otro lado; primer timbrazo: salta el auricular y vibran las campanas   reposo 11-12
            13 segundo timbrazo, más fuerte: el auricular sube el doble y la taza bota                     reposo 23-24
            25 ella coge impulso y se gira de golpe hacia el teléfono, con las manos en alto               reposo 32-34
  hotel     35 colgado; ella se desliza hasta el auricular, lo levanta y se lo lleva a la cara              reposo 47-48
            49 crece el bocadillo y dentro se levanta el hotelito                                          reposo 56-57
            58 una carta sale por la ventana y cae a la acera; ella se lleva la mano a la barbilla         reposo 65-66
  muchas    67 colgado, sin bocadillos; salen tres casitas en cadena y el teléfono da un bote              reposo 79-80
            81 salen otras tres y da un bote mayor                                                         reposo 91-92
            93 salen las dos últimas; las ocho se inclinan y ella levanta las dos manos                  reposo 100-102
  calla    103 descolgado, dos bocadillos: se hinchan un poco y se desinflan haciendo eses               reposo 112-113
           114 suelta el auricular, que cae en la horquilla (golpe en 122) y rebota                      reposo 127-128
           129 se recuesta en la silla y alza la taza                                                    reposo 133-134
  lenta    135 descolgado, sin bocadillo; crece uno muy ancho; el caracol avanza y sale el primer bloque reposo 146-147
           148 el caracol sigue y sale el segundo bloque; ella tamborilea                                reposo 156-157
           158 el caracol llega al final y sale el tercero; ella deja caer la cabeza                     reposo 166-168
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, ink, key, line, link, lit, ring

CAMERA = (6.4, 1.5, -20, 17)
ACCIONES = dict(suena=[1, 34], hotel=[35, 66], muchas=[67, 102], calla=[103, 134], lenta=[135, 168])
# Lo alto de los saltos, el giro pasado, el auricular en el aire, los bocadillos hinchados, los botes y las manos.
EXTREMOS = [6, 17, 19, 30, 39, 42, 45, 53, 60, 75, 87, 98, 105, 108, 118, 124, 131, 139, 145, 165]
LATE_ANCHORS = {"bocadillo": 55, "hotel": 56, "muchas": 87, "lenta": 155}

ANCHORS = {
    "telefono": (0.3407, -0.6721, 1.44),
    "auricular": (0.5032, -0.2257, 2.13),
    "persona": (-1.3993, 0.3071, 1.72),
    "bocadillo": (1.5412, -0.0927, 3.2),
    "suena": (1.3267, -0.5361, 1.85),
    "hotel": (0.5007, 0.1477, 2.84),
    "muchas": (0.9888, 0.1403, 3.2134),
    "calla": (-0.3443, 0.0189, 1.86),
    "lenta": (1.0662, -0.2284, 2.63),
    "foco": (0.05, 0.0, 1.55),
}

S = 0.36
FIN = ACCIONES["lenta"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

ESMERALDA, ESMERALDA_2, ESMERALDA_3 = "#1f7a5c", "#2f9a77", "#145040"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4f33", "#94653f", "#4f3120"
MARFIL, FILO, MOQUETA, MOQUETA_2 = "#f1e7d0", "#8fb5a8", "#b3c2cc", "#94a7b4"
BURDEOS, BURDEOS_2, BARRO, BARRO_2, ARENISCA = "#7a2f3a", "#9c4553", "#b9603f", "#9a4d32", "#dcc9a4"
OCRE, OCRE_2, PELO, PIEL, CAMISA = "#c98f3a", "#a97428", "#5a3425", "#e0a67c", "#eef0ea"
TINTA, PIZARRA, GRIS, HOJA, AMBAR, LUZ = "#2f4f8f", "#56607a", "#9aa5b1", "#3f8f6c", "#f0a73c", "#ffdf9a"
CARACOL, CONCHA = "#d0a67d", "#b8674a"

MESA = 0.95  # tablero
T = MESA + 0.004
TEL = (0.55, 0.05)
ALTO_CUERPO, ESTRECHA = 0.85, 0.55  # el cuerpo del teléfono y lo que pierde de ancho hasta arriba
VUELCO = 21.9  # inclinación del frente
CUELGA = (*TEL, T + 1.105)
PEGADO = (-0.75, -0.15, 2.2)  # el auricular junto a la cara
E, CADERA = 0.95, 1.06
HOMBRO, TRAMO_BRAZO = (0.24, -0.02, 0.41), 0.28
TAZA = (-1.8, -0.68, T)
TAPEO = (-1.46, -0.57, MESA + 0.075)
NUBE_Y = 0.5


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(*ps):
    return tuple(sum(v) for v in zip(*ps))


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * min(1, max(0, t)))) / 2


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


def curva(*claves):
    """Como `pista`, pero solo se para en los extremos: pasa por los puntos de en medio sin frenar."""
    def ritmo(i):
        if i in (0, len(claves) - 1):
            return (0.0,) * len(claves[0][1])
        (f0, a), (f1, b) = claves[i - 1], claves[i + 1]
        return tuple((q - p) / (f1 - f0) for p, q in zip(a, b))

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for i, ((f0, a), (f1, b)) in enumerate(zip(claves, claves[1:])):
            if f == f1:
                return b
            if f < f1:
                d, t = f1 - f0, (f - f0) / (f1 - f0)
                return tuple((2 * t**3 - 3 * t * t + 1) * p + (t**3 - 2 * t * t + t) * d * u
                             + (3 * t * t - 2 * t**3) * q + (t**3 - t * t) * d * v
                             for p, q, u, v in zip(a, b, ritmo(i), ritmo(i + 1)))
        return claves[-1][1]
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def saltos(f, *tramos):
    """(altura, avance del salto) con parábolas [(sale, cae, altura)]."""
    for a, b, alto in tramos:
        if a < f < b:
            t = (f - a) / (b - a)
            return 4 * t * (1 - t) * alto, t
    return 0.0, 0.0


# El teléfono: se agacha antes de cada bote y al caer; mientras suena, tiembla girando sobre la mesa.
BOTES = ((73, 77, 0.3), (86, 90, 0.38))
AGACHA = pista((12, 0.0), (13, 0.06), (15, 0.0), (71, 0.0), (73, 0.09), (75, -0.04), (77, 0.1), (79, 0.0), (84, 0.0),
               (86, 0.1), (88, -0.05), (90, 0.12), (92, 0.0), (121, 0.0), (122, 0.08), (124, -0.02), (126, 0.0))
TIMBRES = ((3, 11, 4.0), (14, 23, 7.0), (27, 32, 2.5))


def tiembla_tel(f):
    for a, b, g in TIMBRES:
        if a < f < b:
            return g * sin(pi * (f - a) * 0.72) * (1 - (f - a) / (b - a)) ** 0.7
    return 0.0


def bota_tel(f):
    return saltos(f, *BOTES)[0]


# El auricular: sus saltos (con lo que se vuelca en cada uno), y el camino de la horquilla a la cara y vuelta.
SALTOS = ((3, 9, 0.42), (9, 11, 0.07), (14, 21, 0.72), (21, 23, 0.1), (27, 31, 0.14), (74, 79, 0.2), (87, 91, 0.22),
          (95, 98, 0.16), (122, 125, 0.24), (125, 127, 0.06))
VUELCOS = {3: 11.0, 14: -17.0, 27: 3.0, 74: 6.0, 87: -7.0, 95: 3.0, 122: -7.0}
IDA = curva((39, CUELGA), (41, (0.42, -0.02, 2.32)), (43, (-0.24, -0.2, 2.46)), (45, (-0.72, -0.19, 2.3)), (47, PEGADO))
IDA_G = pista((39, 0.0), (45, -97.0), (47, -90.0))
IDA_R = pista((40, 0.0), (46, -180.0))
VUELTA = curva((114, PEGADO), (116, (-0.74, -0.19, 2.3)), (118, (-0.2, -0.2, 2.62)), (120, (0.5, 0.0, 2.56)),
               (122, CUELGA))
VUELTA_G = pista((114, -90.0), (116, -97.0), (120, 7.0), (122, 0.0))
VUELTA_R = pista((115, -180.0), (120, 0.0))


def auricular(f):
    """(centro, alabeo, vuelco, giro) del auricular, en grados."""
    if 39 < f <= 66:
        return IDA(f), IDA_R(f), IDA_G(f), 0.0
    if 103 <= f < 122:
        return VUELTA(f), VUELTA_R(f), VUELTA_G(f), 0.0
    if f >= 135:
        return PEGADO, -180.0, -90.0, 0.0
    alto, t = saltos(f, *SALTOS)
    vuelco = next((VUELCOS.get(a, 0.0) for a, b, _ in SALTOS if a < f < b), 0.0)
    z = CUELGA[2] - 1.105 * AGACHA(f) + bota_tel(f) + alto
    return (*TEL, z), 0.0, vuelco * sin(2 * pi * t), tiembla_tel(f)


def en_auricular(p, f):
    """Un punto del auricular, en la escena."""
    c, r, v, g = auricular(f)
    y, z = gira(p[1:], r)
    z, x = gira((z, p[0]), v)
    return suma((*gira((x, y), g), z), c)


PUESTO = pista((39, 0.0), (46, 1.0), (66, 1.0), (67, 0.0), (102, 0.0), (103, 1.0), (115, 1.0), (121, 0.0), (134, 0.0),
               (135, 1.0))


def en_cable(t, f):
    """El cable rizado, de la punta del auricular al pie del teléfono."""
    a, w, b = en_auricular((-1.02, 0.1, -0.18), f), PUESTO(f), bota_tel(f)
    p = mezcla(suma(a, (-0.34, 0.0, -0.32)), (-0.98, -0.42, MESA + 0.07), w)
    q = mezcla((-0.78, -0.86, MESA + 0.075), (-0.76, -0.88, MESA + 0.07), w)
    d = (-0.34, TEL[1] - 0.68, T + 0.065 + b)
    u = 1 - t
    return tuple(u**3 * i + 3 * u * u * t * j + 3 * u * t * t * k + t**3 * m for i, j, k, m in zip(a, p, q, d))


# La persona de Informática, en una silla alta que se desliza, en el hueco de la mesa.
SITIO_X = pista((1, -1.52), (25, -1.52), (27, -1.58), (30, -1.4), (32, -1.43), (34, -1.43), (35, -1.5), (36, -1.54),
                (39, -1.25), (43, -1.25), (47, -1.37), (66, -1.37), (67, -1.42), (73, -1.42), (78, -1.5), (93, -1.5),
                (98, -1.6), (102, -1.6), (103, -1.37), (116, -1.35), (122, -1.46), (128, -1.46), (132, -1.52),
                (134, -1.52), (135, -1.37), (157, -1.37), (165, -1.42))
RUMBO = pista((1, -54.0), (25, -54.0), (27, -66.0), (30, 52.0), (32, 40.0), (34, 40.0), (35, 28.0), (39, 42.0),
              (41, 42.0), (46, 28.0), (57, 28.0), (63, 14.0), (66, 14.0), (67, 28.0), (73, 30.0), (78, 20.0),
              (93, 20.0), (98, 6.0), (102, 6.0), (103, 28.0), (116, 34.0), (122, 4.0), (128, 4.0), (132, 18.0),
              (134, 16.0), (135, 26.0), (157, 26.0), (165, 16.0))
SUBE = pista((25, 0.0), (28, 0.12), (31, 0.0), (35, 0.0), (36, -0.04), (39, 0.14), (41, 0.14), (46, 0.0), (72, 0.0),
             (75, 0.07), (78, 0.0), (85, 0.0), (88, 0.08), (91, 0.0), (93, 0.0), (97, 0.12), (100, 0.08), (102, 0.08),
             (103, 0.0))
# Tronco: cuánto se inclina hacia delante y hacia su izquierda.
TRONCO = pista((1, (6.0, 0.0)), (9, (6.0, 0.0)), (13, (2.0, -5.0)), (17, (9.0, 5.0)), (22, (6.0, 0.0)),
               (25, (6.0, 0.0)),
               (28, (-8.0, 0.0)), (31, (-4.0, 0.0)), (34, (-4.0, 0.0)), (35, (0.0, 0.0)), (36, (-5.0, -5.0)),
               (39, (15.0, 19.0)), (43, (10.0, 16.0)), (47, (0.0, 0.0)), (49, (0.0, 0.0)), (53, (-7.0, 0.0)),
               (56, (-3.0, 0.0)), (57, (-3.0, 0.0)), (63, (8.0, 0.0)), (66, (6.0, 0.0)), (67, (3.0, 0.0)),
               (73, (3.0, 0.0)), (76, (-8.0, 0.0)), (79, (-5.0, 0.0)), (85, (-5.0, 0.0)), (89, (-11.0, 0.0)),
               (92, (-7.0, 0.0)), (94, (4.0, 0.0)), (98, (-13.0, 0.0)), (100, (-10.0, 0.0)), (102, (-10.0, 0.0)),
               (103, (0.0, 0.0)), (107, (-6.0, 0.0)), (112, (0.0, 0.0)), (114, (0.0, 0.0)), (117, (7.0, 7.0)),
               (123, (23.0, 0.0)), (129, (23.0, 0.0)), (132, (-20.0, 0.0)), (133, (-17.0, 0.0)), (134, (-17.0, 0.0)),
               (135, (13.0, 0.0)), (157, (13.0, 0.0)), (165, (18.0, 0.0)))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia el teléfono).
CABEZA = pista((1, (4, 0, -8)), (4, (4, 0, -8)), (8, (-8, 6, 6)), (11, (0, 0, -8)), (14, (0, 0, -8)),
               (19, (-10, -8, 24)),
               (23, (0, 0, 0)), (27, (6, 0, -10)), (30, (-8, 0, 16)), (34, (-4, 0, 10)), (35, (0, 0, 14)),
               (39, (-14, -8, 10)), (46, (0, 10, 6)), (49, (0, 10, 6)), (54, (-20, 0, 26)), (59, (-20, 0, 26)),
               (64, (6, -13, 30)), (66, (6, -13, 30)), (67, (-6, 0, 14)), (71, (-22, 0, 4)), (76, (-16, 0, 30)),
               (80, (-22, 0, 24)), (86, (-26, 0, 42)), (92, (-16, 0, 34)), (96, (6, 0, 30)), (100, (-16, -9, 26)),
               (102, (-16, -9, 26)), (103, (-16, 0, 24)), (108, (-22, 0, 34)), (113, (0, 0, 16)), (117, (-6, 0, 14)),
               (123, (10, 0, -10)), (128, (10, 0, -10)), (132, (-4, 9, -12)), (134, (-2, 8, -12)), (135, (-8, 6, 20)),
               (140, (-22, 6, 34)), (147, (-16, 6, 34)), (152, (-16, -8, 40)), (157, (-16, -8, 40)),
               (165, (14, -16, 24)), (168, (14, -16, 24)))


def en_cuerpo(p, f):
    """Un punto del tronco (origen en la cadera, sin escalar), en la escena."""
    delante, lado = TRONCO(f)
    y, z = gira(p[1:], delante)
    z, x = gira((z, p[0]), lado)
    return suma((*gira((x * E, y * E), RUMBO(f)), z * E), (SITIO_X(f), -0.02, CADERA + SUBE(f)))


# Donde la mano coge el auricular: la punta mientras cuelga, el mango cuando lo tiene junto a la cara.
PUNTA, MANGO = ((-1.08, 0.0, -0.2), (-0.06, -0.03, -0.03)), ((-0.6, 0.0, 0.01), (-0.1, -0.09, 0.0))
AGARRE = pista((41, 0.0), (46, 1.0), (114, 1.0), (118, 0.0), (134, 0.0), (135, 1.0))


def asa(f):
    eje, fuera = (mezcla(a, b, AGARRE(f)) for a, b in zip(PUNTA, MANGO))
    return suma(en_auricular(eje, f), fuera)


def suelta(f):
    """El sitio donde lo suelta."""
    return asa(117)


ALZADA = (-1.93, -0.36, 1.82)
SALTO_TAZA = ((16, 22, 0.44), (22, 24, 0.07), (75, 79, 0.16), (88, 92, 0.2))
BRINDIS = curva((129, TAZA), (130, suma(TAZA, (-0.03, 0.02, 0.14))), (132, suma(ALZADA, (0.03, 0.0, 0.05))),
                (133, ALZADA), (134, ALZADA))


def golpecitos(f):
    """Altura de la mano que tamborilea."""
    for a, b in ((137, 145), (148, 155), (158, 163)):
        if a < f < b:
            return 0.15 * abs(sin(pi * (f - a) / 2.5)) * min(1, (b - f) / 2)
    return 0.0


def taza(f):
    if 129 <= f <= 134:
        return BRINDIS(f)
    return suma(TAZA, (0, 0, saltos(f, *SALTO_TAZA)[0] + 0.3 * max(0.0, golpecitos(f - 1) - 0.05)))


def coge_taza(f):
    return suma(taza(f), (0.1, 0.15, 0.13))


def tamborilea(f):
    return suma(TAPEO, (0, 0, golpecitos(f)))


MUSLO = {s: (s * 0.17, -0.27, 0.19) for s in (-1, 1)}
SUSTO = {s: (s * 0.44, -0.3, 0.62) for s in (-1, 1)}
ARRIBA = {s: (s * 0.5, -0.14, 0.86) for s in (-1, 1)}
BARBILLA = (-0.05, -0.3, 0.5)
# (pose, «c» punto del cuerpo o «e» función de la pose en la escena, sitio)
MANOS = {
    -1: ((1, "c", MUSLO[-1]), (25, "c", MUSLO[-1]), (30, "c", SUSTO[-1]), (34, "c", SUSTO[-1]), (35, "c", MUSLO[-1]),
         (58, "c", MUSLO[-1]), (63, "c", BARBILLA), (66, "c", BARBILLA), (67, "c", MUSLO[-1]), (93, "c", MUSLO[-1]),
         (98, "c", ARRIBA[-1]), (102, "c", ARRIBA[-1]), (103, "c", MUSLO[-1]), (118, "c", MUSLO[-1]),
         (123, "e", coge_taza), (134, "e", coge_taza), (135, "e", tamborilea), (168, "e", tamborilea)),
    1: ((1, "c", MUSLO[1]), (25, "c", MUSLO[1]), (30, "c", SUSTO[1]), (34, "c", SUSTO[1]), (35, "c", MUSLO[1]),
        (39, "e", asa), (66, "e", asa), (67, "c", MUSLO[1]), (93, "c", MUSLO[1]), (98, "c", ARRIBA[1]),
        (102, "c", ARRIBA[1]), (103, "e", asa), (117, "e", asa), (118, "e", suelta), (124, "c", MUSLO[1]),
        (134, "c", MUSLO[1]), (135, "e", asa), (168, "e", asa)),
}


def mano(lado, f):
    """Dónde está la mano, en la escena. Entre dos sitios da un rodeo hacia delante."""
    def sitio(punto):
        return punto[2](f) if punto[1] == "e" else en_cuerpo(punto[2], f)
    filas = MANOS[lado]
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            if a[1:] == b[1:] or f == a[0]:
                return sitio(a)
            t = suave((f - a[0]) / (b[0] - a[0]))
            p, q = en_cuerpo((lado * 0.24, -1.0, 0.4), f), en_cuerpo((lado * 0.24, 0, 0.4), f)
            return suma(mezcla(sitio(a), sitio(b), t), tuple(0.13 * sin(pi * t) * (u - v) for u, v in zip(p, q)))
    return sitio(filas[-1])


def brazo(lado, f):
    """(hombro, codo, mano): dos tramos iguales con el codo hacia fuera y abajo. Si no llega, se estira un poco."""
    a, m = en_cuerpo((lado * HOMBRO[0], *HOMBRO[1:]), f), mano(lado, f)
    d = tuple(q - p for p, q in zip(a, m))
    n, largo = hypot(*d), TRAMO_BRAZO * E
    fuera = tuple(q - p for p, q in zip(en_cuerpo((0, 0, 0.4), f), en_cuerpo((lado * 0.5, 0.35, 0.05), f)))
    k = sum(p * q for p, q in zip(d, fuera)) / n**2
    normal = tuple(q - k * p for p, q in zip(d, fuera))
    alto = max(0.0, largo**2 - (n / 2) ** 2) ** 0.5 / hypot(*normal)
    return a, tuple((p + q) / 2 + alto * v for p, q, v in zip(a, m, normal)), m


# Los bocadillos ---------------------------------------------------------------------------------------

HOTEL_B, WEB_B = (0.74, NUBE_Y, 2.88), (0.88, NUBE_Y, 2.88)
ACERA = -0.47
RADIO = 0.29


def crece(a, tope=1.16, dura=5):
    return pista((a, HIDE), (a + dura - 2, tope), (a + dura, 1.0))


def reparte(n, centro, rx, rz, a0, a1):
    """`n` puntos a la misma distancia sobre un arco de elipse."""
    angulos = [deg(a0 + (a1 - a0) * i / 400) for i in range(401)]
    arco = [(centro[0] + rx * cos(a), centro[1] + rz * sin(a)) for a in angulos]
    largo = [0.0]
    for p, q in zip(arco, arco[1:]):
        largo.append(largo[-1] + hypot(q[0] - p[0], q[1] - p[1]))
    return [arco[min(range(401), key=lambda i, k=k: abs(largo[i] - largo[-1] * k / (n - 1)))] for k in range(n)]


CASITAS = reparte(8, (0.42, 1.78), 2.08, 1.47, 156, 14)
NACEN = (68, 70, 72, 81, 83, 85, 93, 95)
INCLINA = pista((95, 0.0), (96, -0.25), (99, 1.15), (100, 1.0), (102, 1.0))
VAIVEN = pista((71, 0.0), (74, 7.0), (77, -5.0), (79, 0.0), (84, 0.0), (87, -8.0), (90, 6.0), (92, 0.0))


CRECEN = [crece(a, 1.2, 4) for a in NACEN]


def casita(i, f):
    """(sitio, giro, tamaño) del bocadillo `i` de `muchas`: al final se inclina hacia el teléfono."""
    if i in QUEDAN and 103 <= f <= 134:
        return desinfla(i, f)
    x, z = CASITAS[i]
    k, dx, dz = INCLINA(f), TEL[0] - x, 1.9 - z
    n = hypot(dx, dz)
    y = NUBE_Y + (-0.06 if i % 2 else 0.06)
    return (x + 0.1 * k * dx / n, y - 0.12 * k, z + 0.1 * k * dz / n), (
        deg(9 * k), deg(21 * k * max(-1.4, min(1.4, dx)) + VAIVEN(f) * (1 if i % 2 else -1)), 0), (
        (CRECEN[i](f) if NACEN[i] < f <= 102 else HIDE),) * 3


QUEDAN = {2: ((0.18, NUBE_Y, 2.84), 103, 1), 5: ((1.6, NUBE_Y + 0.1, 2.76), 105, -1)}


def desinfla(i, f):
    """(sitio, giro, tamaño) de los dos bocadillos de `calla`: se hinchan y se van hacia el teléfono haciendo eses."""
    (x, y, z), a, s = QUEDAN[i]
    sitio = curva((a + 1, (x, y, z)), (a + 3, (x - 0.1 * s, y, z + 0.08)), (a + 5, (x + 0.3 * s, y, z - 0.1)),
                  (a + 7, (mezcla(x, 0.55, 0.8), y - 0.2, 2.3)))(f)
    giro = pista((a, 0.0), (a + 2, -10.0 * s), (a + 4, 30.0 * s), (a + 6, -34.0 * s), (a + 7, 0.0))(f)
    k = pista((a, 1.0), (a + 2, 1.17), (a + 4, 0.72), (a + 6, 0.36), (a + 7, HIDE))(f)
    return sitio, (0, deg(giro), 0), (k * 1.85 if k > HIDE else HIDE,) * 3


CARTA_0, CARTA_1 = (-0.32, -0.3, 0.02), (0.66, -0.25, ACERA + 0.166)
VUELO = dict(valores_lanza(59, 63, CARTA_0, CARTA_1, 0.56))
CARTA_G = pista((58, 0.0), (61, 24.0), (63, -8.0), (64, 5.0), (65, 0.0))
CARTA_K = pista((57, HIDE), (59, 0.8), (61, 1.1), (63, 1.0))


def carta(f):
    if f in VUELO:
        return VUELO[f]
    return CARTA_0 if f < 59 else suma(CARTA_1, (0, 0, 0.09 if f == 64 else 0.0))


CARACOL_X = pista((138, -0.98), (145, -0.36), (148, -0.36), (155, 0.25), (158, 0.25), (165, 0.85))
SALEN = (141, 151, 161)


def repta(f):
    """Lo que se alarga el caracol al avanzar."""
    return 1 + (0.13 * sin(pi * f / 1.7) if any(a < f < b for a, b in ((138, 145), (148, 155), (158, 165))) else 0)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    arriba = CASITAS[4]
    escena = dict(
        telefono=(TEL[0], TEL[1] - 0.565, T + 0.486),  # el disco
        auricular=(TEL[0], TEL[1] - 0.09, 2.13),  # colgado: suena, muchas y final de calla
        persona=(SITIO_X(1) + 0.1, -0.19, 1.72),
        bocadillo=(HOTEL_B[0] + 0.74, NUBE_Y - 0.06, 3.2),  # desde 55
        suena=(TEL[0] + 0.88, TEL[1] - 0.1, 1.85),  # la punta que salta
        hotel=(HOTEL_B[0] - 0.32, NUBE_Y - 0.19, 2.84),  # la fachada, desde 56
        muchas=(arriba[0], NUBE_Y - 0.03, arriba[1]),  # lo alto del arco, desde 87
        calla=(TEL[0] - 0.88, TEL[1] - 0.15, 1.86),  # la otra punta, que cae en 122
        lenta=(WEB_B[0] + CARACOL_X(155) - 0.05, NUBE_Y - 0.35, 2.63),  # el caracol bajo el segundo bloque, en 155
        foco=(0.05, 0.0, 1.55),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) if k != "foco" else p for k, p in escena.items()}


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


def talla(ob, valor, *tramos):
    """Tamaño `valor(f)` dentro de los tramos; fuera, escondido."""
    graba(ob, "scale", lambda f: (max(HIDE, valor(f)),) * 3 if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def visible(ob, *tramos):
    talla(ob, lambda f: 1.0, *tramos)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_mesa(e):
    """Mesa de nogal en ele: el cuerpo de cajones lleva el teléfono y el ala pasa por delante de la silla."""
    m = group("Mesa", e)
    for x0, x1, y0, y1 in ((-0.86, 2.32, -0.95, 0.8), (-2.26, -0.866, -0.95, -0.5)):
        medio, ancho, fondo = (x0 + x1) / 2, x1 - x0, y1 - y0
        box(m, (medio, (y0 + y1) / 2, MESA - 0.045), (ancho, fondo, 0.09), NOGAL_2, 0.022)
        box(m, (medio, y0 + 0.035, MESA - 0.105), (ancho - 0.06, 0.05, 0.034), brass(), 0.008)
    box(m, (0.73, -0.06, 0.635), (3.02, 1.54, 0.46), NOGAL, 0.025)
    box(m, (0.73, -0.06, S + 0.03), (2.9, 1.42, 0.07), NOGAL_3, 0.012)
    for x in (-0.255, 0.73, 1.715):
        box(m, (x, -0.835, 0.615), (0.93, 0.03, 0.35), NOGAL_2, 0.012)
        box(m, (x, -0.856, 0.615), (0.81, 0.016, 0.24), NOGAL, 0.007)
        box(m, (x, -0.876, 0.63), (0.36, 0.05, 0.045), brass(), 0.014)
    # El ala: faldón delantero con cuarterón y costado que baja al suelo.
    box(m, (-1.485, -0.81, 0.63), (1.45, 0.05, 0.46), NOGAL, 0.016)
    box(m, (-1.49, -0.838, 0.635), (1.16, 0.02, 0.28), NOGAL_2, 0.008)
    box(m, (-2.16, -0.7, 0.609), (0.07, 0.34, 0.5), NOGAL_3, 0.016)


def tronco(par, z, alto, ancho, fondo, queda, color, b=0.03):
    """Tronco de pirámide de base rectangular."""
    g = group("Tronco", par, (0, 0, z + alto / 2), Z, (ancho, fondo, 1))
    return cyl(g, Z, 0.7071, alto, color, b, (0, 0, pi / 4), n=4, top=0.7071 * queda)


def hacer_telefono(e):
    """Cuerpo esmeralda, disco de latón, dos campanas y horquilla. Devuelve lo que se mueve."""
    t = group("Teléfono", e, (*TEL, T))
    for x in (-0.9, 0.9):
        for y in (-0.5, 0.5):
            cyl(t, (x, y, 0.017), 0.075, 0.034, ink, 0.008, n=24)
    box(t, (0, 0, 0.056), (2.2, 1.28, 0.06), ESMERALDA_3, 0.026)
    tronco(t, 0.08, ALTO_CUERPO, 2.16, 1.24, 1 - ESTRECHA, ESMERALDA)
    tronco(t, 0.084, 0.045, 2.19, 1.266, 0.975, brass(), 0.01)
    box(t, (0, 0, 0.943), (1.02, 0.6, 0.05), ESMERALDA_3, 0.02)
    # Frente inclinado: las piezas miran a -y.
    fr = group("Frente", t, (0, -0.62 * (1 - ESTRECHA * 0.41 / ALTO_CUERPO), 0.49), (deg(-VUELCO), 0, 0))
    cyl(fr, (0, -0.012, 0), 0.405, 0.05, ESMERALDA_3, 0.016, FRONT, n=64)
    cyl(fr, (0, -0.042, 0), 0.375, 0.04, PORCELANA, 0.012, FRONT, n=64)
    disco = group("Disco", fr, (0, -0.074, 0))
    cyl(disco, Z, 0.352, 0.032, brass(), 0.01, FRONT, n=64)
    for i in range(10):
        a = deg(-38 + i * 30)
        cyl(disco, (0.262 * cos(a), -0.012, 0.262 * sin(a)), 0.047, 0.016, MARFIL, 0.004, FRONT, n=24)
    cyl(disco, (0, -0.022, 0), 0.165, 0.03, ESMERALDA, 0.01, FRONT, n=48)
    cyl(disco, (0, -0.04, 0), 0.12, 0.018, MARFIL, 0.006, FRONT, n=40)
    for z, w in ((0.03, 0.13), (-0.02, 0.09)):
        box(disco, (0, -0.052, z), (w, 0.01, 0.022), ESMERALDA_3, 0.003)
    box(fr, (0.27, -0.1, -0.245), (0.17, 0.03, 0.036), brass(), 0.012, (0, deg(42), 0))  # tope
    campanas = []
    for s in (-1, 1):
        cyl(fr, (s * 0.665, -0.008, -0.2), 0.215, 0.034, ESMERALDA_3, 0.012, FRONT, n=48)
        g = group("Campana", fr, (s * 0.665, -0.03, -0.2))
        ball(g, Z, (0.185, 0.115, 0.185), brass(), n=40)
        ring(g, (0, -0.006, 0), 0.188, 0.016, brass(), rot=FRONT)
        cyl(g, (0, -0.118, 0), 0.036, 0.03, ESMERALDA_3, 0.008, FRONT, n=20)
        campanas.append(g)
        for k in range(2):  # rejilla sobre cada campana
            box(fr, (s * (0.56 - 0.045 * k), -0.006, 0.11 + 0.085 * k), (0.17, 0.02, 0.024), ESMERALDA_3, 0.006)
    # Horquilla: dos cunas unidas por una pletina; sube un poco cuando no tiene peso.
    h = group("Horquilla", t, (0, 0, 0.968))
    box(h, (0, 0, 0.02), (0.94, 0.13, 0.036), brass(), 0.012)
    for x in (-0.4, 0.4):
        box(h, (x, 0, 0.062), (0.1, 0.32, 0.04), brass(), 0.012)
        for y in (-0.135, 0.135):
            cyl(h, (x, y, 0.12), 0.029, 0.14, brass(), 0.008, n=20)
            ball(h, (x, y, 0.2), 0.041, brass(), n=20)
    cyl(t, (-0.89, -0.655, 0.065), 0.05, 0.07, brass(), 0.012, FRONT, n=24)  # entrada del cable
    return t, disco, campanas, h


def hacer_auricular(e):
    """Mango arqueado con una cápsula en cada punta. El origen está en el centro del mango."""
    a = group("Auricular", e)
    line(a, [(-0.88, 0, -0.07), (-0.5, 0, 0.035), (0, 0, 0.065), (0.5, 0, 0.035), (0.88, 0, -0.07)], 0.085, ESMERALDA,
         soft=True)
    for s in (-1, 1):
        ball(a, (s * 0.88, 0, -0.07), (0.125, 0.12, 0.1), ESMERALDA, n=32)
        cyl(a, (s * 0.88, 0, -0.145), 0.18, 0.12, ESMERALDA, 0.024, n=48, top=0.105)
        cyl(a, (s * 0.88, 0, -0.208), 0.206, 0.024, brass(), 0.008, n=48)
        cyl(a, (s * 0.88, 0, -0.255), 0.21, 0.08, ESMERALDA_2, 0.026, n=48)
        cyl(a, (s * 0.88, 0, -0.297), 0.15, 0.014, ESMERALDA_3, 0.004, n=40)
        ring(a, (s * 0.88, 0, -0.304), 0.085, 0.012, brass())
        cyl(a, (s * 0.4, 0, 0.044), 0.093, 0.04, brass(), 0.01, (0, pi / 2 + s * 0.18, 0), n=36)
    cyl(a, (-1.03, 0.1, -0.18), 0.04, 0.1, ink, 0.012, (0, pi / 2, 0), n=20)  # salida del cable
    return a


def hacer_cable(e):
    """Cable rizado: nueve muelles seguidos que se estiran."""
    n, largo, k = 9, 0.17, 36
    malla = None
    for i in range(n):
        g = group("Muelle", e)
        if malla is None:
            malla = line(g, [(0.05 * cos(pi * j / 6), 0.05 * sin(pi * j / 6), -largo * j / k) for j in range(k + 1)],
                         0.0165, ESMERALDA_2)
        else:
            link("Rizo", malla.data, g)

        def tramo(f, i=i):
            return en_cable(i / n, f), en_cable((i + 1) / n, f)

        def estira(f, tramo=tramo):
            return 1, 1, hypot(*(q - p for p, q in zip(*tramo(f)))) / largo
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, GIRO, lambda f, tramo=tramo: apunta(tuple(q - p for p, q in zip(*tramo(f)))))
        graba(g, "scale", estira)


def hacer_ondas(e):
    """Arcos ámbar a los dos lados del teléfono, en dos tamaños que se alternan."""
    ondas = []
    for r in (0.0, 0.17):
        o = group("Ondas", e, (TEL[0], -0.3, 1.72))
        for medio in (0, pi):
            for q in (1.27, 1.42):
                ring(o, Z, q + r * 0.8, 0.028, lit(AMBAR, 0.9), a0=medio - 0.36 - r, a1=medio + 0.36 + r, rot=FRONT)
        ondas.append(o)
    return ondas


def hacer_silla(e):
    """Silla alta de pie redondo. Devuelve el pie, el asiento que gira y sube, y el respaldo."""
    pie = group("Pie de la silla", e)
    cyl(pie, (0, 0, S + 0.035), 0.27, 0.07, PIZARRA, 0.02, n=48, top=0.2)
    cyl(pie, (0, 0, S + 0.24), 0.05, 0.32, PIZARRA, 0.012, n=24)
    a = group("Asiento", e)
    cyl(a, (0, 0, -0.27), 0.032, 0.42, brass("#c9d3da"), 0.006, n=20)
    cyl(a, (0, 0, -0.058), 0.25, 0.085, CELESTE, 0.036, n=48)
    cyl(a, (0, 0, -0.108), 0.2, 0.03, PIZARRA, 0.008, n=40)
    ring(a, (0, -0.13, -0.44), 0.24, 0.018, brass())  # reposapiés
    r = group("Respaldo", a, (0, 0.21, -0.07))
    box(r, (0, 0.045, 0.16), (0.07, 0.035, 0.36), PIZARRA, 0.012)
    box(r, (0, 0.045, 0.42), (0.46, 0.075, 0.34), CELESTE, 0.036)
    box(r, (0, 0.092, 0.42), (0.36, 0.025, 0.24), PIZARRA, 0.01)
    return pie, a, r


def hacer_persona(e):
    """La persona de Informática, sentada: camisa clara, chaleco ocre y moño. Los brazos van aparte, en la escena."""
    sitio = group("Informática", e)
    piernas = group("Piernas", sitio, Z, Z, E)
    for s in (-1, 1):
        cyl(piernas, (s * 0.1, -0.17, 0.055), 0.088, 0.38, CARA, 0.035, FRONT, n=28, top=0.095)
        cyl(piernas, (s * 0.1, -0.33, -0.17), 0.07, 0.44, CARA, 0.03, n=28, top=0.082)
        box(piernas, (s * 0.1, -0.37, -0.405), (0.13, 0.24, 0.075), ink, 0.032)
    t = group("Tronco", sitio, Z, Z, E)
    cyl(t, (0, 0, 0.23), 0.215, 0.46, CAMISA, 0.07, top=0.17)
    cyl(t, (0, 0, 0.215), 0.232, 0.4, OCRE, 0.05, top=0.19)
    cyl(t, (0, 0, 0.03), 0.238, 0.045, OCRE_2, 0.014)
    box(t, (0, -0.196, 0.33), (0.085, 0.04, 0.15), CAMISA, 0.014, (deg(-6), 0, 0))  # abertura de la camisa
    for s in (-1, 1):
        box(t, (s * 0.058, -0.206, 0.335), (0.034, 0.036, 0.19), OCRE_2, 0.01, (deg(-6), deg(-14 * s), 0))
        box(t, (s * 0.115, -0.2, 0.12), (0.1, 0.034, 0.09), OCRE_2, 0.012, (0, 0, deg(28 * s)))
    for z in (0.1, 0.18):
        ball(t, (0, -0.226, z), (0.016, 0.012, 0.016), brass(), n=14)
    ring(t, (0, 0, 0.452), 0.09, 0.024, CAMISA)
    cyl(t, (0, 0, 0.49), 0.075, 0.11, PIEL, 0.014, n=28)
    n = group("Cabeza", t, (0, 0, 0.53))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL, n=36)
    ball(n, (0, 0.055, 0.2), (0.213, 0.176, 0.2), PELO, n=36)
    ball(n, (0, -0.085, 0.31), (0.15, 0.085, 0.055), PELO, n=28)  # flequillo
    ball(n, (0, 0.1, 0.425), (0.105, 0.1, 0.09), PELO, n=28)  # moño
    ring(n, (0, 0.09, 0.36), 0.07, 0.018, OCRE, rot=(deg(14), 0, 0))
    ball(n, (0, -0.192, 0.125), (0.02, 0.02, 0.018), "#d08f68", n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.179, 0.155), (0.022, 0.014, 0.03), ink, n=16)
        ball(n, (s * 0.196, 0.0, 0.14), (0.026, 0.04, 0.05), PIEL, n=16)
    graba(sitio, "location", lambda f: (SITIO_X(f), -0.02, CADERA + SUBE(f)))
    graba(sitio, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(t, GIRO, lambda f: (deg(TRONCO(f)[0]), deg(TRONCO(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in CABEZA(f)))
    largo = TRAMO_BRAZO * E
    for lado in (-1, 1):
        for i, (r0, r1) in enumerate(((0.066, 0.058), (0.058, 0.05))):
            g = group(("Brazo", "Antebrazo")[i], e)
            ball(g, Z, r0 + 0.004, CAMISA, n=24)
            cyl(g, (0, 0, -largo / 2), r1, largo, CAMISA, 0.008, n=28, top=r0)
            if i:
                cyl(g, (0, 0, -largo + 0.045), r1 + 0.01, 0.035, OCRE, 0.008, n=28)

            def tramo(f, lado=lado, i=i):
                p = brazo(lado, f)
                return p[i], tuple(b - a for a, b in zip(p[i], p[i + 1]))
            graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
            graba(g, GIRO, lambda f, tramo=tramo: apunta(tramo(f)[1]))
            graba(g, "scale", lambda f, tramo=tramo: (1, 1, hypot(*tramo(f)[1]) / largo))
        m = group("Mano", e)
        ball(m, (0, 0, -0.012), (0.062, 0.052, 0.07), PIEL, n=24)
        ball(m, (-lado * 0.048, -0.02, -0.01), (0.024, 0.024, 0.042), PIEL, n=16)
        graba(m, "location", lambda f, lado=lado: brazo(lado, f)[2])
        graba(m, GIRO, lambda f, lado=lado: apunta(tuple(b - a for a, b in zip(*brazo(lado, f)[1:]))))


def hacer_taza(e):
    g = group("Taza", e, TAZA, Z, 1.22)
    cyl(g, (0, 0, 0.115), 0.09, 0.225, PORCELANA, 0.018, n=40, top=0.112)
    cyl(g, (0, 0, 0.223), 0.092, 0.014, "#5b3a26", 0.004, n=36)
    ring(g, (0, 0, 0.228), 0.104, 0.013, PORCELANA)
    cyl(g, (0, 0, 0.12), 0.106, 0.05, ESMERALDA_2, 0.008, n=40, top=0.109)
    ring(g, (-0.125, 0, 0.12), 0.055, 0.018, PORCELANA, rot=FRONT)
    return g


def hacer_lampara(e):
    """Lámpara de mesa: pie de latón, brazo curvo y pantalla marfil encendida."""
    g = group("Lámpara", e, (2.0, 0.3, T))
    cyl(g, (0, 0, 0.024), 0.19, 0.046, brass(), 0.014, n=48)
    cyl(g, (0, 0, 0.06), 0.09, 0.03, ESMERALDA_3, 0.01, n=36)
    p = group("Brazo de la lámpara", g, (0, 0, 0.06))
    line(p, [(0, 0, 0), (0.03, 0, 0.3), (0.0, 0, 0.55), (-0.04, 0, 0.62)], 0.02, brass(), soft=True)
    cyl(p, (-0.04, 0, 0.56), 0.25, 0.24, MARFIL, 0.012, n=48, top=0.13)
    cyl(p, (-0.04, 0, 0.436), 0.225, 0.01, lit(LUZ, 1.2), 0.002, n=48)
    ring(p, (-0.04, 0, 0.445), 0.25, 0.012, brass())
    ball(p, (-0.04, 0, 0.7), 0.032, brass(), n=18)
    return p


def hacer_oficina(e):
    """Moqueta, planta alta a la izquierda, papelera con bolas de papel, carpeta y lápiz."""
    cyl(e, (0, 0, S - 0.006), 2.48, 0.012, MOQUETA, 0.004, n=112)
    ring(e, (0, 0, S + 0.001), 2.2, 0.009, MOQUETA_2)
    m = group("Maceta", e, (-2.02, 1.02, S))
    cyl(m, (0, 0, 0.21), 0.19, 0.42, PORCELANA, 0.03, n=40, top=0.26)
    cyl(m, (0, 0, 0.405), 0.265, 0.05, BARRO, 0.014, n=40)
    cyl(m, (0, 0, 0.435), 0.22, 0.012, NOGAL_3, 0.003, n=36)
    hojas = group("Hojas", m, (0, 0, 0.42))
    ramas = ((0, 0.95, 5), (70, 0.78, 20), (145, 0.86, 17), (215, 0.72, 23), (290, 0.84, 18))
    for k, (a, alto, abre) in enumerate(ramas):
        h = group("Hoja", hojas, Z, (0, deg(abre), deg(a)))
        cyl(h, (0, 0, alto * 0.3), 0.017, alto * 0.62, HOJA, 0.004, n=12)
        ball(h, (0, 0, alto * 0.76), (0.13, 0.03, alto * 0.34), (HOJA, "#55a57f")[k % 2], n=24)
    c = group("Papelera", e, (1.55, -1.72, S))
    cyl(c, (0, 0, 0.19), 0.17, 0.38, PIZARRA, 0.014, n=40, top=0.225)
    ring(c, (0, 0, 0.38), 0.225, 0.018, brass())
    ring(c, (0, 0, 0.1), 0.187, 0.01, brass())
    papeles = group("Papeles", c, (0, 0, 0.37))
    for x, y, r in ((-0.09, -0.03, 0.095), (0.08, 0.02, 0.105), (0.0, -0.1, 0.075)):
        ball(papeles, (x, y, 0.02), (r, r * 0.9, r * 0.85), MARFIL, n=9)
    ball(e, (1.05, -1.62, S + 0.062), (0.08, 0.07, 0.066), MARFIL, n=9)
    k = group("Carpeta", e, (1.98, -0.52, T), (0, 0, deg(-9)))
    box(k, (0, 0, 0.022), (0.5, 0.42, 0.042), TINTA, 0.012)
    box(k, (0, 0, 0.052), (0.44, 0.37, 0.02), PORCELANA, 0.005)
    for j in range(3):
        box(k, (-0.04 - 0.03 * (j % 2), 0.11 - 0.1 * j, 0.0645), (0.3 - 0.06 * (j % 2), 0.02, 0.006), GRIS, 0.002)
    cyl(k, (0.16, -0.02, 0.084), 0.018, 0.36, OCRE, 0.004, (pi / 2, 0, deg(24)), n=12)
    return hojas, papeles


# Bocadillos ------------------------------------------------------------------------------------------


def hacer_nube(par, w, h):
    """Bocadillo grande de borde ondulado y ribeteado. Centro en el origen y frente en y = -0.04."""
    x1, z1 = w / 2 - 0.12, h / 2 - 0.12
    lobulos = [(sx * x1, sz * z1, 0.3) for sx in (-1, 1) for sz in (-1, 1)]
    n = max(2, round((2 * x1 - 0.3) / 0.45))
    for i in range(n):
        x, r = -x1 + 2 * x1 * (i + 1) / (n + 1), 0.31 if i % 2 else 0.28
        lobulos += [(x, z1 + 0.29 - r, r), (x + 0.03, -z1 - 0.29 + r, r)]
    lobulos += [(sx * (x1 + 0.04), 0.0, 0.27) for sx in (-1, 1)]
    box(par, Z, (w, 0.08, h), MARFIL, 0.012)
    for i, (x, z, r) in enumerate(lobulos):
        cyl(par, (x, 0.006 + 0.0025 * i, z), r, 0.08, MARFIL, 0.02, FRONT, n=48)
    borde = []
    for k in range(180):  # el contorno: lo más lejos que llega alguna pieza en cada dirección
        c, d = cos(pi * k / 90), sin(pi * k / 90)
        lejos = min(w / 2 / max(abs(c), 1e-6), h / 2 / max(abs(d), 1e-6))
        for x, z, r in lobulos:
            a, q = x * c + z * d, r * r - (x * d - z * c) ** 2
            lejos = max(lejos, a + q**0.5 if q > 0 else 0)
        borde.append((lejos * c, 0.012, lejos * d))
    line(par, borde, 0.032, FILO, closed=True)
    for x, z, r in ((-0.2, -h / 2 - 0.255, 0.085), (-0.24, -h / 2 - 0.385, 0.055)):  # el rabillo
        cyl(par, (x, -0.2, z), r, 0.07, FILO, 0.018, FRONT, n=32)


def hacer_casita(par, x):
    """Bocadillo redondo con una casita. `x`: hacia dónde queda el teléfono, para el rabillo."""
    cyl(par, (0, 0.045, 0), RADIO + 0.026, 0.05, FILO, 0.014, FRONT, n=56)
    cyl(par, Z, RADIO, 0.07, MARFIL, 0.02, FRONT, n=56)
    a = atan2(-1.0, max(-1.0, min(1.0, x)))
    cyl(par, (0.35 * cos(a), 0.03, 0.35 * sin(a)), 0.058, 0.06, FILO, 0.014, FRONT, n=28)
    box(par, (0, -0.095, -0.06), (0.28, 0.13, 0.2), "#e6d3ab", 0.012)
    tejado = cyl(par, (0, -0.1, 0.108), 0.25, 0.19, BARRO, 0.014, FRONT, n=3)
    tejado.scale = (1, 0.62, 1)
    box(par, (0.105, -0.08, 0.16), (0.05, 0.05, 0.12), BARRO_2, 0.008)
    box(par, (-0.06, -0.164, -0.092), (0.08, 0.02, 0.135), HOJA, 0.006)
    box(par, (0.07, -0.164, -0.05), (0.09, 0.018, 0.085), lit(LUZ, 1.0), 0.005)
    box(par, (0, -0.09, -0.172), (0.38, 0.17, 0.028), FILO, 0.01)


def hacer_hotelito(par):
    """Hotel burdeos de dos plantas con cornisa, ventanas encendidas, puerta y toldo a rayas. Origen en la acera."""
    box(par, (0, 0, 0.36), (0.8, 0.2, 0.72), BURDEOS, 0.018)
    box(par, (0, -0.004, 0.035), (0.84, 0.226, 0.07), MARFIL, 0.012)
    box(par, (0, -0.004, 0.375), (0.83, 0.22, 0.035), ARENISCA, 0.01)
    box(par, (0, -0.004, 0.735), (0.88, 0.26, 0.06), ARENISCA, 0.016)
    box(par, (0, 0, 0.8), (0.44, 0.17, 0.1), BURDEOS_2, 0.018)
    ball(par, (0, -0.02, 0.885), 0.05, brass(), n=20)
    for x in (-0.27, 0, 0.27):
        box(par, (x, -0.106, 0.555), (0.17, 0.026, 0.22), ARENISCA, 0.008)
        box(par, (x, -0.121, 0.558), (0.12, 0.018, 0.165), lit(LUZ, 1.0), 0.005)
    for x in (-0.285, 0.285):
        box(par, (x, -0.106, 0.2), (0.15, 0.024, 0.18), lit(LUZ, 1.0), 0.006)
        cyl(par, (x, -0.17, 0.045), 0.04, 0.09, BARRO, 0.01, n=20, top=0.05)
        ball(par, (x, -0.17, 0.13), 0.066, HOJA, n=20)
    box(par, (0, -0.106, 0.165), (0.22, 0.028, 0.24), CARA, 0.008)
    ball(par, (0.07, -0.125, 0.16), 0.014, brass(), n=12)
    for i in range(6):  # toldo a rayas, con su volante redondeado
        color = PORCELANA if i % 2 else BURDEOS_2
        box(par, (-0.2 + i * 0.08, -0.17, 0.318), (0.079, 0.17, 0.028), color, 0.006, (deg(24), 0, 0))
        cyl(par, (-0.2 + i * 0.08, -0.247, 0.272), 0.038, 0.02, color, 0.005, FRONT, n=20)


def hacer_carta(par):
    g = group("Carta", par)
    box(g, (0, 0.012, 0), (0.48, 0.03, 0.33), PIZARRA, 0.012)
    box(g, (0, -0.006, 0), (0.45, 0.036, 0.3), PORCELANA, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.105, -0.026 - 0.002 * s, 0.058), (0.265, 0.012, 0.022), PIZARRA, 0.004, (0, s * deg(-36), 0))
    cyl(g, (0, -0.034, -0.022), 0.05, 0.022, BURDEOS, 0.007, FRONT, n=28)
    return g


def hacer_pagina(par):
    """La página web a medio cargar: barra celeste y tres huecos. Devuelve los tres bloques que los llenan."""
    box(par, (0, -0.052, 0.235), (2.06, 0.05, 0.68), PIZARRA, 0.016)
    box(par, (0, -0.066, 0.235), (2.0, 0.05, 0.62), PORCELANA, 0.012)
    box(par, (0, -0.074, 0.482), (1.99, 0.052, 0.12), CELESTE, 0.012)
    for k in range(3):
        ball(par, (-0.91 + k * 0.08, -0.102, 0.482), (0.026, 0.012, 0.026), MARFIL, n=16)
    box(par, (0.16, -0.102, 0.482), (1.42, 0.012, 0.054), PORCELANA, 0.005)
    bloques = []
    for i, x in enumerate((-0.65, 0.0, 0.65)):
        box(par, (x, -0.094, 0.165), (0.55, 0.014, 0.37), "#ccd5dc", 0.006)
        b = group("Bloque", par, (x, -0.115, 0.165))
        box(b, (0, -0.018, 0), (0.58, 0.075, 0.4), (TINTA, CELESTE, OCRE)[i], 0.02)
        if i == 0:  # un retrato
            cyl(b, (0, -0.062, 0.065), 0.07, 0.022, MARFIL, 0.006, FRONT, n=28)
            box(b, (0, -0.062, -0.085), (0.27, 0.022, 0.12), MARFIL, 0.01)
        elif i == 1:  # renglones
            for k, w in enumerate((0.42, 0.3, 0.42)):
                box(b, (-0.21 + w / 2, -0.062, 0.1 - 0.1 * k), (w, 0.022, 0.045), PORCELANA, 0.008)
        else:  # un paisaje
            cyl(b, (0.14, -0.062, 0.075), 0.05, 0.022, MARFIL, 0.006, FRONT, n=24)
            for dx, r in ((-0.1, 0.15), (0.09, 0.105)):
                cyl(b, (dx, -0.062 - 0.004 * (dx > 0), -0.155 + r / 2), r, 0.022, NOGAL, 0.006, FRONT, n=3)
        bloques.append(b)
    return bloques


def hacer_caracol(par):
    """Caracol grande que avanza hacia +x: pie carnoso, cuello alzado, dos cuernos y concha en espiral."""
    g = group("Caracol", par)
    line(g, [(-0.38, 0, 0.03), (-0.2, 0, 0.049), (0.12, 0, 0.052), (0.25, 0, 0.09), (0.31, 0, 0.21)], 0.048, CARACOL,
         soft=True)
    ball(g, (-0.06, 0, 0.042), (0.27, 0.075, 0.04), CARACOL, n=28)
    ball(g, (0.325, 0, 0.235), (0.075, 0.065, 0.068), CARACOL, n=28)
    for y in (-0.032, 0.032):
        line(g, [(0.34, y, 0.28), (0.365, y * 1.3, 0.34), (0.4 + y, y * 1.6, 0.39)], 0.012, CARACOL, soft=True)
        ball(g, (0.4 + y, y * 1.6, 0.4), 0.024, ink, n=14)
    c = group("Concha", g, (-0.05, 0, 0.215))
    ball(c, Z, (0.185, 0.105, 0.18), CONCHA, n=40)
    vueltas = []
    for k in range(39):
        r, a = 0.155 - 0.0036 * k, 0.33 * k - 0.6
        vueltas.append((r * cos(a), -0.105 * max(0.0, 1 - (r / 0.182) ** 2) ** 0.5, r * sin(a)))
    line(c, vueltas, 0.013, MARFIL, soft=True)
    return g, c


# Montaje ---------------------------------------------------------------------------------------------


def anima_telefono(e):
    t, disco, campanas, horquilla = hacer_telefono(e)
    graba(t, "location", lambda f: (*TEL, T + bota_tel(f)))
    graba(t, "scale", lambda f: (1 + AGACHA(f) / 3, 1 + AGACHA(f) / 3, 1 - AGACHA(f)))
    graba(t, GIRO, lambda f: (0, 0, deg(tiembla_tel(f))))
    vuelta = pista((3, 0.0), (6, 34.0), (9, -16.0), (11, 0.0), (14, 0.0), (17, -62.0), (21, 24.0), (23, 0.0), (72, 0.0),
                   (75, 48.0), (79, 0.0), (85, 0.0), (88, -58.0), (92, 0.0), (120, 0.0), (123, 40.0), (127, 0.0))
    graba(disco, GIRO, lambda f: (0, deg(vuelta(f)), 0))

    def repica(f, i):
        return next((g / 7 * (1 if (f + i) % 2 else -1) for a, b, g in TIMBRES if a < f < b), 0.0)
    for i, c in enumerate(campanas):
        x = 0.665 if i else -0.665
        graba(c, "location", lambda f, x=x, i=i: (x + 0.045 * repica(f, i), -0.03 - 0.03 * abs(repica(f, i)), -0.2))
        graba(c, "scale", lambda f, i=i: (1 + 0.16 * max(0.0, repica(f, i)),) * 3)
    sin_peso = pista((39, 0.0), (41, 0.03), (66, 0.03), (67, 0.0), (102, 0.0), (103, 0.03), (120, 0.03), (122, 0.0),
                     (134, 0.0), (135, 0.03))
    graba(horquilla, "location", lambda f: (0, 0, 0.968 + sin_peso(f)))
    a = hacer_auricular(e)
    graba(a, "location", lambda f: auricular(f)[0])
    graba(a, GIRO, lambda f: tuple(deg(v) for v in auricular(f)[1:]))
    hacer_cable(e)
    for i, o in enumerate(hacer_ondas(e)):
        visible(o, *((k, k + 1) for a, b in ((3, 10), (14, 22)) for k in range(a + 2 * i, b, 4)))


def anima_persona(e):
    pie, asiento, respaldo = hacer_silla(e)
    graba(pie, "location", lambda f: (SITIO_X(f), -0.02, 0))
    graba(asiento, "location", lambda f: (SITIO_X(f), -0.02, CADERA + SUBE(f)))
    graba(asiento, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(respaldo, GIRO, lambda f: (deg(min(0.0, TRONCO(f)[0] + 3)), 0, 0))
    hacer_persona(e)
    t = hacer_taza(e)
    graba(t, "location", taza)
    ladea = pista((16, 0.0), (18, 20.0), (20, -14.0), (22, 0.0), (75, 0.0), (77, -10.0), (79, 0.0), (88, 0.0),
                  (90, 12.0), (92, 0.0), (129, 0.0), (132, 9.0), (133, 6.0), (134, 6.0), (135, 0.0))
    graba(t, GIRO, lambda f: (0, deg(ladea(f)), 0))


def anima_oficina(e):
    hojas, papeles = hacer_oficina(e)
    p = hacer_lampara(e)
    golpes = ((5, 1.0), (16, 1.8), (28, 1.2), (43, 1.0), (52, 1.0), (62, 0.8), (77, 1.5), (90, 1.8), (98, 1.0),
              (108, 1.0), (122, 1.7), (131, 0.8), (139, 1.0), (151, 0.8), (161, 0.8))

    def mece(f, retraso):
        fin = next(b for a, b in ACCIONES.values() if a <= f <= b)
        for g, k in golpes:
            d = f - g - retraso
            if 0 < d < 7:
                return k * sin(pi * d / 2.6) * (1 - d / 7) ** 1.3 * min(1, (fin - f) / 3)
        return 0.0
    graba(hojas, GIRO, lambda f: (deg(2.5 * mece(f, 1)), deg(5.5 * mece(f, 1)), 0))
    graba(p, GIRO, lambda f: (0, deg(7 * mece(f, 0)), 0))
    brincos = ((17, 22, 0.2), (77, 81, 0.12), (90, 92, 0.1), (122, 126, 0.12))
    graba(papeles, "location", lambda f: (0, 0, 0.37 + saltos(f, *brincos)[0]))


def anima_hotel(e):
    b = group("Bocadillo del hotel", e, HOTEL_B)
    hacer_nube(b, 1.62, 0.95)
    talla(b, crece(49, 1.05, 6), (50, 66))
    box(b, (0.02, -0.19, ACERA - 0.02), (1.56, 0.32, 0.04), FILO, 0.014)
    h = group("Hotelito", b, (-0.32, -0.16, ACERA + 0.001))
    hacer_hotelito(h)
    brota = pista((50, 0.02), (54, 1.1), (55, 0.96), (56, 1.0), (66, 1.0), (67, 0.02))
    graba(h, "scale", lambda f: (1, 1, brota(f)))
    c = hacer_carta(b)
    graba(c, "location", carta)
    recuesta = pista((63, 0.0), (65, -7.0), (66, -7.0), (67, 0.0))
    graba(c, GIRO, lambda f: (deg(recuesta(f)), deg(CARTA_G(f)), 0))
    talla(c, CARTA_K, (58, 66))


def anima_casitas(e):
    """Ocho bocadillos con casita; dos de ellos, más grandes, son los que se desinflan en `calla`."""
    for i, (x, _) in enumerate(CASITAS):
        g = group("Bocadillo con casita", e)
        hacer_casita(g, TEL[0] - x)
        for n, campo in enumerate(("location", GIRO, "scale")):
            graba(g, campo, lambda f, i=i, n=n: casita(i, f)[n])


def anima_web(e):
    b = group("Bocadillo de la web", e, WEB_B)
    hacer_nube(b, 2.54, 0.95)
    talla(b, crece(135, 1.05, 6), (136, FIN))
    box(b, (0, -0.2, ACERA - 0.02), (2.62, 0.3, 0.04), FILO, 0.014)
    for k, a in zip(hacer_pagina(b), SALEN):
        graba(k, "scale", lambda f, v=pista((a, HIDE), (a + 2, 1.22), (a + 3, 0.94), (a + 4, 1.0)): (v(f),) * 3)
    c, concha = hacer_caracol(b)
    graba(c, "location", lambda f: (CARACOL_X(f), -0.235, ACERA + 0.002))
    graba(c, "scale", lambda f: (repta(f), 1, 1.5 - repta(f) / 2))
    graba(concha, GIRO, lambda f: (0, deg(-60 * (repta(f) - 1)), 0))


def build(parent, cfg):
    base(parent, 2.9, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    anima_oficina(e)
    hacer_mesa(e)
    anima_telefono(e)
    anima_persona(e)
    anima_hotel(e)
    anima_casitas(e)
    anima_web(e)
    return dict(ACCIONES)
