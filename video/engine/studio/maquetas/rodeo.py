"""El túnel completo: todo lo del portátil de casa pasa por la sede, y las webs dan un rodeo por su única línea.

Una isla de césped salvia. A la izquierda, la casa marfil con su terraza y un portátil grande. A la derecha, la sede
azul acero con la torre violeta pegada. Al fondo, el globo de Internet. De la sede sale una sola carretera, elevada
sobre pilares, que en el centro se bifurca hacia la casa y hacia el globo; por encima va el tubo cian. Delante, en las
dos primeras acciones, un contador con dos banderolas; en `controla`, un arco y un puesto de oficina. No hay letras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  completo   1 del portátil salen en cadena la carpeta azul, la página web y la película              reposo 9-10
            11 la carpeta salta a la boca del tubo; el bulto llega a la sede, que bota                reposo 22
            23 la página y la película van detrás; la sede bota otras dos veces                       reposo 33-34
  viaje     35 el globo gira y suelta una página; va por la carretera a la sede: sube la primera      reposo 52
            53 gira el volante y el bulto vuelve por la misma carretera: sube la segunda              reposo 63-64
            65 la página sale del tubo y se planta en el portátil, que bota; la persona lo celebra    reposo 75-78
  controla  79 la página del globo se para bajo el arco; baja el aro cian y sale el disco menta       reposo 91
            92 la página entra en la sede y otra igual pasa por el mismo aro                          reposo 102
           103 una llega al puesto de oficina y la otra al portátil; las dos personas alzan el brazo  reposo 110-112
  corta    113 la carretera tiembla y se parte; caen los anillos del tubo y salta el disco coral      reposo 124
           125 la carpeta y la página del portátil se caen a la vez                                   reposo 133-134
           135 la farola de casa sigue encendida y late; la persona se vuelve hacia la sede           reposo 143-146
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (8.0, 1.5, -6, 30)
ACCIONES = dict(completo=[1, 34], viaje=[35, 78], controla=[79, 112], corta=[113, 146])
# Las piezas al salir de más, los saltos a la boca, la página sobre el tubo, las banderolas pasadas, el salto al
# puesto, los brazos en alto, los anillos en el aire, el disco pasado y la farola en lo alto de su latido.
EXTREMOS = [6, 14, 25, 42, 49, 60, 67, 72, 84, 97, 105, 109, 120, 122, 130, 138]
LATE_ANCHORS = {"arco": 79, "controla": 87, "corta": 122}

# Coordenadas del mundo a escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casa": (-1.6777, 0.7796, 2.25),  # tejado de la casa (siempre)
    "portatil": (-2.2884, 0.0394, 1.5),  # pantalla del portátil (siempre)
    "sede": (2.2748, 0.0223, 2.66),  # cornisa de la sede (siempre)
    "globo": (-0.0473, 1.463, 2.58),  # frente del globo (siempre)
    "linea": (0.533, -0.8604, 0.87),  # la carretera común a las dos vueltas (siempre; rota desde 118)
    "arco": (1.8818, -0.7508, 2.57),  # el ojo del arco (79-112)
    "completo": (-1.0897, -0.6094, 1.53),  # la boca del tubo (siempre)
    "viaje": (0.155, -0.4386, 1.2),  # el tubo sobre la carretera común (siempre)
    "controla": (1.8672, -0.699, 1.45),  # la página bajo el arco (87-92 y 99-103)
    "corta": (0.7413, -0.9829, 1.62),  # el disco coral, sobre la grieta (122-146)
    "foco": (0.0, 0.0, 1.5),  # centro de la isla
}

S, D = 0.4, 0.85  # tapa del césped y altura de la carretera y la terraza
FIN = ACCIONES["corta"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"
CONTROLA = tuple(ACCIONES["controla"])

SALVIA, SALVIA_2, CALZADA, CANTO = "#a9bfa0", "#8ea886", "#efe7d6", "#c4b79c"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
MARFIL, BARRO, BARRO_2, MADERA, MADERA_2 = "#f1e7d0", "#b9603f", "#9a4d32", "#c99b66", "#94683f"
ACERO, ACERO_2, PIZARRA, PIZARRA_2 = "#5d7fa3", "#466585", "#56607a", "#6f7a96"
AZUL, AZUL_2, GRAFITO, CARBON, GRIS = "#1c4796", "#2a5fc0", "#4a4f5c", "#23262e", "#7b8494"
VERDE, HOJA, CALIDA, TUBO = "#3f8f6c", "#5f9468", "#ffdf9a", "#12a9c4"

PORTATIL = (-1.98, -0.4)
CASA = (-1.75, 1.05)
SEDE = (1.6, 0.6)  # centro común de la torre y el edificio
TORRE, LADO, ALTO = (1.1, 0.43), 0.66, 2.3
PUERTA = 1.97
GLOBO = (-0.2, 2.05, 2.38)
ARCO = (1.93, -0.45)
CORTE = (0.35, 0.85, 1.35)  # el tramo que se parte: principio, grieta y final
CONTADOR = -2.05
MASTILES = (-0.35, 0.6)
MESA, ALTO_MESA = (1.2, -1.86), S + 0.52
DUENO, OFICINISTA = (-1.02, 0.36), (1.98, -1.74)
ANILLOS = 12
MEDIANA, GRANDE = 0.9, 1.2  # tamaño de la página en el portátil, y de la carpeta y la película


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(*sitios):
    return tuple(sum(c) for c in zip(*sitios))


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


def por_tramos(*tramos):
    """Une funciones de la pose: cada una manda desde su pose hasta la siguiente."""
    return lambda f: [g for a, g in tramos if a <= f][-1](f)


def salto(a, b, desde, hasta, altura):
    """Salto en arco entre dos poses; antes y después, quieto."""
    v = dict(valores_lanza(a, b, desde, hasta, altura))
    return lambda f: desde if f <= a else hasta if f >= b else v[f]


# El tubo: de la boca, junto al portátil, por encima de la carretera hasta el embudo de la torre.
EMBUDO = (TORRE[0], TORRE[1] - LADO / 2 - 0.12, 1.8)
GUIA = [(-1.02, -0.72, 1.43), (-0.82, -0.51, 1.22), (-0.45, -0.4, 1.12), (0.02, -0.36, 1.11), (0.45, -0.4, 1.2),
        (0.82, -0.46, 1.5), (1.04, -0.32, 1.74), EMBUDO]


def _curva():
    """La guía suavizada y la distancia recorrida en cada punto."""
    p = [suma(GUIA[0], GUIA[0], tuple(-c for c in GUIA[1]))] + GUIA + [suma(EMBUDO, (0, 0.2, 0.04))]
    sitios = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for k in range(23):
            t = k / 23
            sitios.append(tuple((2 * j + (m - i) * t + (2 * i - 5 * j + 4 * m - n) * t * t
                                 + (3 * j - i - 3 * m + n) * t ** 3) / 2 for i, j, m, n in zip(a, b, c, d)))
    sitios.append(EMBUDO)
    largo = [0.0]
    for a, b in zip(sitios, sitios[1:]):
        largo.append(largo[-1] + hypot(*(q - r for q, r in zip(a, b))))
    return sitios, largo


CURVA, RECORRIDO = _curva()


def en_tubo(t):
    d = t * RECORRIDO[-1]
    for i in range(1, len(CURVA)):
        if d <= RECORRIDO[i]:
            return mezcla(CURVA[i - 1], CURVA[i], (d - RECORRIDO[i - 1]) / (RECORRIDO[i] - RECORRIDO[i - 1]))
    return CURVA[-1]


NUDOS = [en_tubo(i / ANILLOS) for i in range(ANILLOS + 1)]
CENTROS = [tuple((p + q) / 2 for p, q in zip(a, b)) for a, b in zip(NUDOS, NUDOS[1:])]
RUMBOS = [tuple(q - p for p, q in zip(a, b)) for a, b in zip(NUDOS, NUDOS[1:])]
BOCA = NUDOS[0]
# Los anillos que caen con la carretera, dónde acaban y hacia dónde apuntan tumbados en el césped.
SUELTOS = [i for i, c in enumerate(CENTROS) if c[0] > CORTE[0] - 0.05 and i < ANILLOS - 1]
ROTOS = range(SUELTOS[0] - 1, ANILLOS)
CAIDOS = [((0.2, -1.42), 10), ((0.46, -1.93), 62), ((0.72, -1.44), -35), ((1.03, -1.9), -12), ((1.24, -1.4), 24)]
# (pose en que sale el bulto, poses que tarda, sentido): 1 hacia la sede, -1 hacia la casa.
BULTOS = ((15, 5, 1), (25, 4, 1), (27, 4, 1), (54, 9, -1), (95, 7, -1), (113, 5, -1))


def bulto(i, f):
    """Lo que engorda el anillo `i` al paso de lo que va por dentro."""
    total = 0.0
    for sale, dura, sentido in BULTOS:
        if sale <= f <= sale + dura:
            n = i if sentido > 0 else ANILLOS - 1 - i
            total = max(total, 1 - abs((f - sale) / dura * (ANILLOS + 2) - 1.5 - n) / 1.8)
    return total


def caida(k, f):
    """(posición, dirección) del anillo suelto `k`: cae con la carretera, rebota y se queda tumbado."""
    i, (sitio, rumbo) = SUELTOS[k], CAIDOS[k]
    sale, fin, largo = 117 + (k * 2) % 3, (*sitio, S + 0.236), hypot(*RUMBOS[i])
    t = (f - sale) / 4
    if t <= 0:
        return CENTROS[i], RUMBOS[i]
    x, y, _ = mezcla(CENTROS[i], fin, t)
    z = CENTROS[i][2] + (fin[2] - CENTROS[i][2]) * min(1, t) ** 2 + (0.13 if f == sale + 5 else 0.0)
    return (x, y, z), mezcla(RUMBOS[i], (cos(deg(rumbo)) * largo, sin(deg(rumbo)) * largo, 0.0), t)


# La página que viene de Internet: del globo, por la carretera, a la puerta de la sede. Cada nudo: (avance, sitio).
RUTA = [(0.0, (-0.2, 1.3, 1.95)), (0.14, (-0.2, 0.95, D)), (0.24, (-0.2, 0.52, D)), (0.48, (-0.2, -0.76, D)),
        (0.78, (1.2, -0.76, D)), (0.9, (*ARCO, D)), (1.0, (PUERTA, 0.68, D))]


def en_ruta(s):
    for n, ((s0, a), (s1, b)) in enumerate(zip(RUTA, RUTA[1:])):
        if s <= s1:
            t = (s - s0) / (s1 - s0)
            x, y, z = mezcla(a, b, t)
            brinco = {0: 0.25, 2: 0.86}.get(n, 0.0)  # sale del globo de un salto y pasa por encima del tubo
            return x, y, z + 4 * brinco * t * (1 - t) + 0.004
    return RUTA[-1][1]


def en_portatil(x, y=0.1):
    """Un sitio de pie sobre el teclado."""
    return PORTATIL[0] + x, PORTATIL[1] + y, D + 0.094


def brota(a, talla):
    """Sale de la pantalla: crece, se pasa y se asienta."""
    return pista((a, HIDE), (a + 2, 1.14 * talla), (a + 4, talla))


ANTE_BOCA = suma(BOCA, (-0.08, -0.08, -0.12))
PANTALLA = suma(en_portatil(0.0, 0.2), (0, 0, 0.2))

CARPETA = por_tramos((1, salto(2, 6, PANTALLA, en_portatil(-0.47, 0.17), 0.3)),
                     (11, salto(12, 16, en_portatil(-0.47, 0.17), ANTE_BOCA, 0.62)),
                     (35, lambda f: en_portatil(-0.32, 0.17)))
CARPETA_K = por_tramos((1, brota(2, GRANDE)), (11, pista((14, GRANDE), (15, 0.7), (16, HIDE))), (113, lambda f: GRANDE))
PELICULA = por_tramos((1, salto(5, 9, PANTALLA, en_portatil(0.42, 0.11), 0.3)),
                      (23, salto(25, 28, en_portatil(0.42, 0.11), ANTE_BOCA, 0.42)))
PELICULA_K = por_tramos((1, brota(5, GRANDE)), (23, pista((26, GRANDE), (27, 0.7), (28, HIDE))))

# La misma página web hace los papeles de las cuatro acciones; la segunda solo sale en `controla`.
VIENE = pista((37, 0.0), (40, 0.14), (47, 0.8), (50, 1.0))
PASA = pista((79, 0.0), (81, 0.14), (87, 0.9), (92, 0.9), (95, 1.0))
PASA_2 = pista((92, 0.0), (94, 0.14), (99, 0.9))
PAGINA = por_tramos((1, salto(3, 7, PANTALLA, en_portatil(-0.02, 0.0), 0.34)),
                    (23, salto(23, 26, en_portatil(-0.02, 0.0), ANTE_BOCA, 0.5)),
                    (35, lambda f: en_ruta(VIENE(f))),
                    (53, salto(65, 70, ANTE_BOCA, en_portatil(0.0, 0.04), 0.6)),
                    (79, lambda f: en_ruta(PASA(f))),
                    (97, salto(103, 107, ANTE_BOCA, en_portatil(0.0, 0.04), 0.55)),
                    (113, lambda f: en_portatil(0.31, 0.17)))
PAGINA_K = por_tramos((1, brota(3, MEDIANA)),
                      (23, pista((24, MEDIANA), (25, 0.6), (26, HIDE))),
                      (35, pista((36, HIDE), (39, 1.12), (41, 1.0), (47, 1.0), (49, 0.68), (50, HIDE))),
                      (53, pista((64, HIDE), (67, 0.8), (70, 1.1), (72, 1.0))),
                      (79, pista((79, HIDE), (81, 1.08), (83, 1.0), (92, 1.0), (94, 0.68), (95, HIDE))),
                      (97, pista((102, HIDE), (105, 0.8), (107, 1.1), (109, 1.0))),
                      (113, lambda f: MEDIANA))
SEGUNDA = por_tramos((1, lambda f: en_ruta(PASA_2(f))),
                     (103, salto(103, 107, en_ruta(0.9), (MESA[0] + 0.15, MESA[1] - 0.04, ALTO_MESA + 0.004), 0.42)))
SEGUNDA_K = por_tramos((1, pista((92, HIDE), (94, 1.08), (96, 1.0))),
                       (103, pista((103, 1.0), (107, 0.82), (108, 0.72), (109, 0.8))), (113, lambda f: HIDE))
# La página se inclina en marcha hacia donde va.
INCLINA = pista((40, 0.0), (43, 9.0), (46, 9.0), (48, 0.0), (81, 0.0), (84, 9.0), (87, -5.0), (89, 0.0))
INCLINA_2 = pista((94, 0.0), (97, 9.0), (99, -5.0), (101, 0.0), (103, 0.0), (105, 8.0), (107, 0.0))
VUELCO = pista((125, 0.0), (127, -9.0), (130, 96.0), (131, 84.0), (132, 90.0))

TAPA = pista((1, -16.0), (2, -24.0), (5, -10.0), (8, -18.0), (10, -16.0), (69, -16.0), (71, -28.0), (73, -11.0),
             (75, -16.0), (106, -16.0), (108, -26.0), (110, -16.0), (129, -16.0), (131, -30.0), (133, -16.0))


def recibe(golpe, hondo=0.9):
    return (golpe - 1, 1.0), (golpe, hondo), (golpe + 1, 1.06), (golpe + 2, 1.0)


BOTE = pista(*recibe(16, 0.8), *recibe(27, 0.8), *recibe(71, 0.7), *recibe(107, 0.75), *recibe(130, 0.7))
SEDE_K = pista(*recibe(20), (28, 1.0), (29, 0.9), (30, 1.05), (31, 0.9), (32, 1.06), (33, 1.0), *recibe(50, 0.88),
               *recibe(95), (117, 1.0), (118, 0.93), (119, 1.05), (121, 1.0))
VOLANTE = pista(*valores_gesto(17, 22, 0.0, 120.0), *valores_gesto(27, 33, 120.0, 330.0),
                *valores_gesto(52, 60, 330.0, 650.0, 0.05, 0.05), *valores_gesto(94, 101, 650.0, 840.0))
MUNDO = pista(*valores_gesto(35, 42, 0.0, 80.0), *valores_gesto(79, 84, 80.0, 140.0),
              *valores_gesto(92, 97, 140.0, 200.0))
FAROL = (1, 117)

BANDERA_1 = por_tramos((1, pista(*valores_gesto(43, 51, 86.0, 0.0, 0.08, 0.1))), (79, lambda f: 86.0))
BANDERA_2 = por_tramos((1, pista(*valores_gesto(55, 63, 86.0, 0.0, 0.08, 0.1))), (79, lambda f: 86.0))

ARO = pista((85, 1.06), (88, 0.1), (89, 0.14), (91, 1.06), (97, 1.06), (100, 0.1), (102, 1.06))
MENTA = pista((87, HIDE), (89, 1.18), (91, 1.0), (92, 1.0), (94, HIDE), (99, HIDE), (101, 1.18), (102, 1.0), (112, 1.0),
              (113, HIDE))
CORAL = pista((119, HIDE), (122, 1.22), (124, 1.0))
CORAL_G = pista((119, -90.0), (122, 12.0), (124, 0.0))
# Los dos medios tramos giran por su extremo de fuera: tiemblan, caen y rebotan.
GRIETA = pista((113, 0.0), (114, 3.0), (115, -2.0), (116, 4.0), (117, 0.0), (120, 46.0), (121, 36.0), (122, 44.0),
               (123, 42.0))
LATIDO = pista((134, 1.0), (136, 0.86), (138, 1.55), (140, 1.0), (142, 1.4), (143, 1.3))
HALO = pista((135, HIDE), (139, 1.25), (141, 1.0))

# Las personas: brazos en grados (hacia delante, hacia fuera), cabeza (abajo, a un lado) y cuerpo.
QUIETO = (-10, 8)
DUENO_G = por_tramos((1, lambda f: 14.0), (113, pista((117, 14.0), (120, 26.0), (125, 26.0), (128, -28.0), (134, -28.0),
                                                      (136, -34.0), (140, 72.0), (142, 66.0))))
DUENO_C = por_tramos(
    (1, pista((1, (6, -30)), (10, (6, -30)), (14, (2, 6)), (20, (-4, 40)), (24, (6, -18)), (30, (-4, 40)))),
    (35, pista((35, (0, -20)), (38, (-10, 45)), (54, (-6, 48)), (62, (8, -14)), (70, (8, -34)))),
    (79, pista((79, (-8, 40)), (96, (-6, 46)), (102, (8, -20)), (107, (4, -30)), (110, (-6, 20)))),
    (113, pista((117, (6, -30)), (120, (-8, 34)), (125, (-8, 34)), (128, (16, 0)), (134, (16, 0)), (140, (-8, 6)))))
SUSTO = ((117, QUIETO), (120, (-20, 78)), (122, (-16, 64)), (125, (-16, 64)), (129, (-66, 6)), (134, (-66, 6)))
CELEBRA = pista((69, QUIETO), (73, (0, 162)), (75, (0, 148)))
SALUDA = pista((104, QUIETO), (105, (6, 0)), (109, (0, 158)), (110, (0, 142)))
DUENO_B = {
    -1: por_tramos((1, pista((1, QUIETO), (3, (-60, 20)), (7, (-46, 14)), (22, (-46, 14)), (26, (-70, 20)),
                            (30, QUIETO))),
                   (35, CELEBRA), (79, lambda f: QUIETO), (113, pista(*SUSTO, (139, QUIETO)))),
    1: por_tramos((1, pista((10, QUIETO), (13, (-30, 60)), (16, (-24, 96)), (20, (-20, 84)), (24, (-24, 60)),
                            (28, (-24, 98)), (32, (-20, 84)))),
                  (35, CELEBRA), (79, SALUDA),
                  (113, pista(*SUSTO, (136, QUIETO), (140, (-152, -22)), (142, (-142, -22))))),
}
DUENO_Z = pista((69, 0.0), (71, 0.14), (73, 0.0), (106, 0.0), (108, 0.12), (110, 0.0), (117, 0.0), (118, 0.1),
                (120, 0.0))
OFICINA_B = {-1: pista((79, (-38, 4)), (99, (-38, 4)), (103, (-60, 10)), (107, (-40, 6))), 1: SALUDA}
OFICINA_C = pista((79, (8, -20)), (85, (-10, -26)), (99, (-8, -34)), (103, (-8, -34)), (107, (6, -10)))
OFICINA_Z = pista((106, 0.0), (108, 0.12), (110, 0.0))

DISCO_MENTA, DISCO_CORAL = (2.42, -0.62, 2.34), (0.84, -0.86, 1.62)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        casa=(CASA[0], CASA[1] - 0.45, 2.25),
        portatil=(PORTATIL[0] - 0.3, PORTATIL[1] + 0.2, 1.5),
        sede=(2.26, 0.26, 2.66),
        globo=(GLOBO[0], GLOBO[1] - 0.6, GLOBO[2] + 0.2),
        linea=(0.62, -0.8, D + 0.02),
        arco=(ARCO[0] + 0.02, ARCO[1] - 0.1, D + 1.72),
        completo=(BOCA[0], BOCA[1], BOCA[2] + 0.1),
        viaje=(0.2, -0.42, 1.2),
        controla=(ARCO[0], ARCO[1] - 0.05, D + 0.6),
        corta=(DISCO_CORAL[0], DISCO_CORAL[1] - 0.04, DISCO_CORAL[2]),
    )
    fijas = {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}
    return {**fijas, "foco": (0.0, 0.0, 1.5)}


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
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def escala(ob, valor):
    graba(ob, "scale", lambda f: (valor(f),) * 3)


def aplasta(ob, valor):
    graba(ob, "scale", lambda f: (1.5 - 0.5 * valor(f), 1.5 - 0.5 * valor(f), valor(f)))


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


def eje(d):
    """Giro que lleva el eje z a la dirección `d`."""
    return -asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(d[0], d[2]), 0


# Piezas ----------------------------------------------------------------------------------------------


def tramo_de_carretera(par, x0, x1, y0, y1, rayas=(), pilares=(), z=0.0):
    """Losa clara con su canto. La tapa queda en `z` respecto al padre."""
    x, y, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    box(par, (x, y, z - 0.05), (w, h, 0.1), CALZADA, 0.014)
    box(par, (x, y, z - 0.125), (w - 0.012, h - 0.1, 0.07), CANTO, 0.01)
    for rx, ry, rw, rh in rayas:
        box(par, (rx, ry, z + 0.001), (rw, rh, 0.01), GRIS, 0.002)
    for px, py in pilares:
        cyl(par, (px, py, (z - 0.15 + S) / 2), 0.075, z - 0.15 - S + 0.01, PORCELANA, 0.012, n=24)


def hacer_isla(e):
    """El césped, los tramos fijos de la carretera y las plantas, que se cimbrean."""
    cyl(e, (0, 0, S - 0.03), 2.885, 0.06, SALVIA, 0.02, n=112)
    for x, y, r in ((-1.5, -1.68, 0.55), (1.62, -1.78, 0.42), (0.05, -1.62, 0.3)):
        cyl(e, (x, y, S + 0.001), r, 0.01, SALVIA_2, 0.003, n=48)
    # Hacia la casa y común hasta la grieta; el ramal del globo; la plaza de la sede.
    tramo_de_carretera(e, -0.86, CORTE[0] - 0.006, -1.06, -0.12, [(x, -0.62, 0.2, 0.035) for x in (-0.62, 0.16)],
                       [(-0.6, -0.92), (0.2, -0.92), (0.2, -0.28)], D)
    tramo_de_carretera(e, -0.62, 0.22, -0.108, 1.56, [(-0.2, 0.12 + 0.4 * k, 0.035, 0.2) for k in range(4)],
                       [(-0.5, 0.5), (0.1, 0.5), (-0.5, 1.4), (0.1, 1.4)], D)
    tramo_de_carretera(e, CORTE[2] + 0.006, 2.64, -1.06, 0.294, [(1.56, -0.62, 0.2, 0.035)],
                       [(1.5, -0.92), (2.45, -0.92)], D)
    for x, y in ((-0.5, -0.39), (0.12, -0.37)):  # calzos que llevan el tubo
        box(e, (x, y, D + 0.035), (0.1, 0.36, 0.074), brass(), 0.012)
    m = group("Mata", e, (-1.55, -1.74, S))
    for x, y, r in ((0, 0, 0.3), (0.3, -0.08, 0.21), (-0.28, -0.1, 0.22)):
        ball(m, (x, y, r * 0.86), (r, r, r), HOJA if x else VERDE, n=28)
    for x, y, z in ((-0.04, -0.26, 0.4), (0.32, -0.26, 0.24), (-0.3, -0.3, 0.27)):
        ball(m, (x, y, z), 0.036, MARFIL, n=12)
    a = group("Arbolito", e, (-0.98, 1.98, S))
    cyl(a, (0, 0, 0.35), 0.06, 0.7, MADERA_2, 0.015, n=16)
    ball(a, (0, 0, 0.98), (0.34, 0.34, 0.42), HOJA, n=28)
    ball(a, (0.12, -0.1, 1.3), (0.23, 0.23, 0.26), VERDE, n=24)
    return m, a


def hacer_casa(e):
    """Terraza de tablas, casa marfil de tejado de barro y farola. Devuelve la cabeza de la farola y su halo."""
    box(e, (-1.78, -0.16, S + 0.2), (1.8, 1.6, 0.4), CANTO, 0.02)
    for k in range(6):
        box(e, (-1.78, -0.827 + 0.267 * k, D - 0.026), (1.84, 0.254, 0.052), MADERA if k % 2 else "#d8ad78", 0.01)
    for k in range(2):
        box(e, (-2.0, -1.06 - 0.17 * k, S + 0.15 - 0.075 * k), (0.62, 0.2, 0.3 - 0.15 * k), PORCELANA, 0.015)
    c = group("Casa", e, (*CASA, S))
    box(c, (0, 0, 0.23), (1.42, 0.86, 0.46), CANTO, 0.02)
    box(c, (0, 0, 0.98), (1.34, 0.78, 1.08), MARFIL, 0.025)
    box(c, (0, 0, 1.5), (0.934, 0.772, 0.934), MARFIL, 0.015, (0, deg(45), 0))
    for s in (-1, 1):
        box(c, (s * 0.395, -0.01, 1.83), (1.12, 0.94, 0.085), BARRO, 0.025, (0, s * deg(45), 0))
        for k in range(3):
            x = 0.13 + 0.265 * k
            box(c, (s * (x + 0.05), -0.465, 2.17 - 0.265 * k), (0.23, 0.07, 0.12), BARRO_2, 0.018, (0, s * deg(45), 0))
    cyl(c, (0, -0.012, 2.255), 0.07, 0.95, BARRO_2, 0.02, FRONT, n=20)
    box(c, (0.4, 0.16, 2.12), (0.2, 0.2, 0.5), MARFIL, 0.015)
    box(c, (0.4, 0.16, 2.39), (0.27, 0.27, 0.07), BARRO_2, 0.015)
    cyl(c, (0, -0.4, 1.72), 0.16, 0.05, MADERA_2, 0.012, FRONT, n=36)
    cyl(c, (0, -0.42, 1.72), 0.12, 0.03, lit(CALIDA, 0.7), 0.006, FRONT, n=36)
    for x in (-0.36, 0.36):
        box(c, (x, -0.4, 1.12), (0.42, 0.05, 0.46), MADERA_2, 0.012)
        for s in (-1, 1):
            box(c, (x + s * 0.09, -0.422, 1.12), (0.155, 0.03, 0.38), lit(CALIDA, 0.7), 0.006)
        box(c, (x, -0.44, 0.87), (0.5, 0.12, 0.05), MADERA, 0.012)
    f = group("Farola", e, (-2.6, 0.34, D))
    cyl(f, (0, 0, 0.03), 0.1, 0.06, CARBON, 0.015, n=24)
    cyl(f, (0, 0, 0.62), 0.032, 1.2, CARBON, 0.008, n=16)
    cyl(f, (0, 0, 1.23), 0.085, 0.05, brass(), 0.012, n=24)
    luz = group("Luz de la farola", f, (0, 0, 1.24))
    ball(luz, (0, 0, 0.15), 0.155, lit(mint, 1.5), n=28)
    cyl(luz, (0, 0, 0.315), 0.12, 0.06, brass(), 0.01, n=24, top=0.04)
    halo = group("Halo", f, (0, -0.05, 1.42))
    ring(halo, Z, 0.36, 0.028, lit(mint, 1.2), rot=FRONT)
    return luz, halo


def hacer_portatil(e):
    """El portátil grande de la terraza. Devuelve el conjunto que bota y la tapa."""
    p = group("Portátil", e, (*PORTATIL, D))
    box(p, (0, 0, 0.045), (1.32, 0.68, 0.066), GRAFITO, 0.02)
    for x in (-0.55, 0.55):
        for y in (-0.25, 0.25):
            box(p, (x, y, 0.008), (0.1, 0.06, 0.02), ink, 0.004)
    box(p, (0, 0.06, 0.079), (1.2, 0.36, 0.008), CARBON, 0.003)
    for j in range(3):
        for k in range(4):
            box(p, (-0.435 + k * 0.29, -0.05 + j * 0.11, 0.085), (0.268, 0.09, 0.012), NIEBLA, 0.004)
    box(p, (0, -0.225, 0.08), (0.32, 0.15, 0.008), GRIS, 0.003)
    t = group("Tapa", p, (0, 0.33, 0.075))
    cyl(t, Z, 0.03, 1.05, CARBON, 0.008, (0, pi / 2, 0), n=16)
    box(t, (0, 0.005, 0.43), (1.32, 0.045, 0.82), GRAFITO, 0.02)
    box(t, (0, -0.02, 0.435), (1.21, 0.014, 0.7), lit(CELESTE, 0.55), 0.005)
    box(t, (0, -0.029, 0.74), (1.21, 0.012, 0.085), PORCELANA, 0.004)
    box(t, (-0.46, -0.036, 0.74), (0.2, 0.012, 0.035), GRAFITO, 0.005)
    box(t, (-0.38, -0.03, 0.46), (0.32, 0.012, 0.32), AZUL_2, 0.004)
    for k, w in enumerate((0.62, 0.42, 0.54)):
        box(t, (-0.13 + w / 2, -0.03, 0.58 - k * 0.12), (w, 0.012, 0.05), PORCELANA, 0.004)
    # El latiguillo que une el portátil con la boca del tubo.
    line(e, [(PORTATIL[0] + 0.64, PORTATIL[1] + 0.1, D + 0.05), (-1.14, -0.3, D + 0.03), (-0.97, -0.46, D + 0.06)],
         0.024, lit(co, 0.7), soft=True)
    return p, t


def hacer_carpeta(e):
    """Carpeta azul con pestaña y papeles. El origen está en la base, como en las otras dos piezas."""
    g = group("Carpeta", e)
    box(g, (0, 0.016, 0.2), (0.5, 0.024, 0.4), AZUL, 0.01)
    box(g, (-0.13, 0.018, 0.41), (0.2, 0.018, 0.09), AZUL, 0.01)
    box(g, (0.02, -0.001, 0.215), (0.44, 0.012, 0.4), MARFIL, 0.004)
    box(g, (0, -0.017, 0.165), (0.5, 0.022, 0.33), AZUL_2, 0.01)
    box(g, (0, -0.031, 0.24), (0.3, 0.01, 0.05), MARFIL, 0.003)
    return g


def hacer_pelicula(e):
    """Trozo de película: marco oscuro, dos filas de perforaciones y un fotograma con su triángulo."""
    g = group("Película", e)
    box(g, (0, 0, 0.21), (0.56, 0.04, 0.42), CARBON, 0.01)
    for z in (0.045, 0.375):
        for k in range(4):
            box(g, (-0.21 + 0.14 * k, -0.021, z), (0.07, 0.01, 0.042), PORCELANA, 0.004)
    box(g, (0, -0.021, 0.21), (0.48, 0.012, 0.24), "#d58a9b", 0.004)
    cyl(g, (-0.012, -0.032, 0.21), 0.09, 0.016, PORCELANA, 0.004, (pi / 2, pi / 2, 0), n=3)
    return g


def hacer_pagina(e, nombre):
    """Página web: ventana marfil de barra celeste con tres bloques."""
    g = group(nombre, e)
    box(g, (0, 0, 0.37), (0.68, 0.05, 0.74), PORCELANA, 0.016)
    box(g, (0, -0.026, 0.665), (0.64, 0.014, 0.11), CELESTE, 0.005)
    box(g, (-0.2, -0.034, 0.665), (0.18, 0.012, 0.036), PORCELANA, 0.005)
    box(g, (0, -0.026, 0.465), (0.56, 0.014, 0.21), PIZARRA_2, 0.005)
    for s in (-1, 1):
        box(g, (s * 0.147, -0.026, 0.2), (0.266, 0.014, 0.2), "#a9cdf0" if s < 0 else CALIDA, 0.005)
    box(g, (0, -0.026, 0.055), (0.56, 0.014, 0.035), GRIS, 0.004)
    return g


def hacer_boca(e):
    """La boca del tubo, abierta hacia el portátil, y el pie que la sujeta en la terraza."""
    b = group("Boca", e, BOCA, eje(tuple(-c for c in RUMBOS[0])))
    cyl(b, (0, 0, 0.03), 0.21, 0.13, brass(), 0.012, n=48, top=0.28)
    cyl(b, (0, 0, 0.096), 0.2, 0.01, CARA, 0.003, n=40)
    ring(b, (0, 0, 0.096), 0.262, 0.03, brass())
    box(e, (-0.95, -0.62, (D + 1.2) / 2), (0.09, 0.09, 1.2 - D), GRAFITO, 0.015)
    cyl(e, (-0.95, -0.62, D + 0.02), 0.1, 0.04, GRAFITO, 0.012, n=28)


def hacer_tubo(e):
    """Anillos cian con collarines. Cada uno lleva un forro claro que solo se ve al paso del bulto."""
    anillos = []
    for i, d in enumerate(RUMBOS):
        g, largo = group("Anillo del tubo", e, CENTROS[i], eje(d)), hypot(*d)
        cyl(g, Z, 0.2, round(largo + 0.06, 3), TUBO, 0.02, n=40)
        cyl(g, (0, 0, -largo / 2), 0.232, 0.055, brass() if i % 2 == 0 else PORCELANA, 0.014, n=40)
        if i in ROTOS:  # el hueco oscuro, que solo se ve cuando el tubo se rompe
            hueco = group("Hueco", g, (0, 0, largo / 2 + 0.036 if i < SUELTOS[0] else -largo / 2 - 0.032))
            cyl(hueco, Z, 0.165, 0.014, CARA, 0.003, n=36)
            visible(hueco, (118, FIN))
        claro = group("Forro claro", g)
        cyl(claro, (0, 0, 0.012), 0.209, round(largo - 0.05, 3), lit(PORCELANA, 0.5), 0.008, n=40)
        anillos.append((g, claro))
    return anillos


def hacer_edificio(g):
    """El edificio de la sede: tres columnas de ventanas, cornisa y puerta a la altura de la carretera."""
    b = group("Edificio", g, (2.02 - SEDE[0], 0.7 - SEDE[1], 0))
    box(b, (0, 0, 1.1), (1.2, 0.8, 2.2), ACERO, 0.03)
    box(b, (0, 0, 0.24), (1.25, 0.83, 0.5), ACERO_2, 0.02)
    for z in (1.42, 1.86):
        box(b, (0, -0.4, z - 0.2), (1.22, 0.05, 0.045), MARFIL, 0.01)
        for x in (-0.36, 0.02, 0.4):
            box(b, (x, -0.402, z), (0.3, 0.03, 0.31), MARFIL, 0.01)
            box(b, (x, -0.417, z), (0.23, 0.02, 0.24), lit(CALIDA, 0.7), 0.006)
    box(b, (0, 0, 2.25), (1.34, 0.94, 0.12), MARFIL, 0.025)
    box(b, (0, 0, 2.33), (1.1, 0.7, 0.06), ACERO_2, 0.015)
    box(b, (0.18, 0.05, 2.45), (0.4, 0.34, 0.2), PORCELANA, 0.025)
    box(b, (0.18, -0.122, 2.45), (0.28, 0.02, 0.11), GRIS, 0.004)
    x, z = PUERTA - 2.02, D - S
    box(b, (x, -0.41, z + 0.4), (0.68, 0.07, 0.82), MARFIL, 0.015)
    box(b, (x, -0.44, z + 0.375), (0.54, 0.03, 0.74), CARA, 0.01)
    box(b, (x, -0.52, z + 0.83), (0.78, 0.26, 0.06), CELESTE, 0.018)


def hacer_torre(g):
    """La pasarela violeta: embudo, volante y farol. Devuelve el volante y la luz."""
    t, m = group("Torre", g, (TORRE[0] - SEDE[0], TORRE[1] - SEDE[1], 0)), LADO / 2
    box(t, (0, 0, 0.09), (LADO + 0.12, LADO + 0.12, 0.18), VIOLETA_3, 0.03)
    box(t, (0, 0, ALTO / 2), (LADO, LADO, ALTO), VIOLETA, 0.045)
    for h in (0.52, ALTO - 0.17):
        box(t, (0, 0, h), (LADO + 0.05, LADO + 0.05, 0.065), VIOLETA_2, 0.016)
    box(t, (0, 0, ALTO + 0.03), (LADO + 0.13, LADO + 0.13, 0.11), PORCELANA, 0.028)
    for x in (-0.27, 0.27):
        cyl(t, (x, -m - 0.006, 1.98), 0.028, 0.02, brass(), 0.006, FRONT, n=14)
    h = EMBUDO[2] - S
    cyl(t, (0, -m - 0.05, h), 0.22, 0.12, brass(), 0.012, FRONT, n=48, top=0.285)
    ring(t, (0, -m - 0.112, h), 0.275, 0.028, brass(), rot=FRONT)
    cyl(t, (0, -m - 0.03, 0.87), 0.07, 0.08, VIOLETA_3, 0.012, FRONT, n=24)
    v = group("Volante", t, (0, -m - 0.09, 0.87))
    ring(v, Z, 0.21, 0.03, brass(), rot=FRONT)
    for k in range(3):
        box(v, Z, (0.4, 0.026, 0.034), brass(), 0.008, (0, k * pi / 3, 0))
    cyl(v, (0, -0.026, 0), 0.058, 0.045, brass("#b5792f"), 0.01, FRONT, n=24)
    cyl(t, (0, 0, ALTO + 0.12), 0.19, 0.08, brass(), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.27), 0.135, 0.24, GRIS, 0.02, n=36)
    luz = group("Luz del farol", t, (0, 0, ALTO + 0.27))
    cyl(luz, Z, 0.153, 0.234, lit(mint, 1.7), 0.02, n=36)
    cyl(t, (0, 0, ALTO + 0.445), 0.2, 0.12, brass(), 0.012, n=36, top=0.05)
    ball(t, (0, 0, ALTO + 0.525), 0.042, brass(), n=16)
    return v, luz


def hacer_globo(e):
    """El globo de Internet: pizarra, dos meridianos de latón y su pie. Devuelve la esfera, que gira."""
    x, y, z = GLOBO
    cyl(e, (x, y, S + 0.06), 0.44, 0.12, GRAFITO, 0.03, n=56)
    cyl(e, (x, y, S + 0.13), 0.36, 0.05, brass(), 0.012, n=56)
    cyl(e, (x, y, (S + z - 0.8) / 2 + 0.06), 0.15, z - 0.8 - S, GRAFITO, 0.03, n=32, top=0.09)
    cyl(e, (x, y, z - 0.79), 0.2, 0.1, brass(), 0.02, n=36, top=0.27)
    g = group("Globo", e, GLOBO)
    ball(g, Z, 0.76, PIZARRA, n=56)
    for a in (28, 118):
        ring(g, Z, 0.768, 0.026, brass(), rot=(pi / 2, 0, deg(a)))
    ring(g, Z, 0.768, 0.018, PIZARRA_2)
    for h in (-0.4, 0.4):
        ring(g, (0, 0, h), (0.768 ** 2 - h * h) ** 0.5, 0.014, PIZARRA_2)
    for a, h in ((-75, 0.2), (-10, -0.24), (75, 0.3), (165, -0.15), (235, 0.25)):
        r = (0.768 ** 2 - h * h) ** 0.5
        ball(g, (r * cos(deg(a)), r * sin(deg(a)), h), 0.06, lit(co, 0.9), n=16)
    ball(g, (0, 0, 0.79), 0.05, brass(), n=16)
    return g


def hacer_contador(e):
    """Contador de pasos por la línea: una caja violeta con dos banderolas, de una y de dos cuentas."""
    x, c = sum(MASTILES) / 2, group("Contador", e)
    box(c, (x, CONTADOR - 0.135, S + 0.12), (1.16, 0.02, 0.05), brass(), 0.006)
    box(c, (x, CONTADOR + 0.02, S + 0.12), (1.42, 0.3, 0.24), VIOLETA_3, 0.03)
    box(c, (x, CONTADOR + 0.02, S + 0.255), (1.48, 0.35, 0.05), PORCELANA, 0.015)
    banderas = []
    for n, px in enumerate(MASTILES):
        for s in (-1, 1):
            box(c, (px, CONTADOR + s * 0.05, S + 0.35), (0.12, 0.03, 0.18), GRAFITO, 0.01)
        b = group("Banderola", c, (px, CONTADOR, S + 0.38))
        cyl(b, Z, 0.05, 0.15, brass(), 0.01, FRONT, n=24)
        cyl(b, (0, 0, 0.36), 0.024, 0.74, brass(), 0.006, n=16)
        ball(b, (0, 0, 0.75), 0.04, brass(), n=16)
        box(b, (-0.235, 0, 0.54), (0.44, 0.026, 0.32), VIOLETA_2, 0.01)
        box(b, (-0.235, 0, 0.405), (0.444, 0.034, 0.035), MARFIL, 0.006)
        for k in range(n + 1):
            cyl(b, (-0.235 + 0.17 * (k - n / 2), 0, 0.565), 0.062, 0.05, MARFIL, 0.01, FRONT, n=28)
        banderas.append(b)
    return c, banderas


def hacer_grieta(e):
    """Los dos medios tramos que se parten y tres cascotes. Cada mitad gira por su extremo de fuera."""
    ancho = CORTE[1] - CORTE[0] - 0.006
    mitades, cascotes = [], []
    for x, s in ((CORTE[0], 1), (CORTE[2], -1)):
        g = group("Medio tramo", e, (x, 0, D))
        tramo_de_carretera(g, *sorted((0.0, s * ancho)), -1.05, -0.13, [(s * 0.22, -0.62, 0.2, 0.035)])
        for k, y in enumerate((-0.86, -0.42)):  # el borde roto, que solo asoma al caer
            box(g, (s * (ancho - 0.004), y, -0.055 + 0.005 * s), (0.05, 0.16, 0.05), GRIS, 0.01, (0, 0, 0.35 - 0.4 * k))
        mitades.append(g)
    for k, r in enumerate((0.17, 0.13, 0.15)):
        g = group("Cascote", e)
        box(g, (0, 0, r / 2), (r * 1.2, r, r), CALZADA if k != 1 else CANTO, 0.02, (0, 0, deg(25 * k)))
        cascotes.append(g)
    return mitades, cascotes


def hacer_arco(e, mira):
    """Arco de control en diagonal ante la sede, con un ojo de latón y el aro que baja por dos guías."""
    g = group("Arco de control", e, (*ARCO, D + 0.002), (0, 0, deg(45)))
    for s in (-1, 1):
        box(g, (s * 0.6, 0, 0.05), (0.27, 0.29, 0.1), GRAFITO, 0.02)
        box(g, (s * 0.6, 0, 0.65), (0.18, 0.2, 1.17), PORCELANA, 0.03)
        box(g, (s * 0.6, 0, 0.42), (0.194, 0.214, 0.06), brass(), 0.012)
        box(g, (s * 0.6, -0.104, 0.8), (0.07, 0.016, 0.4), lit(co, 0.8), 0.005)
    box(g, (0, 0, 1.34), (1.46, 0.27, 0.24), PORCELANA, 0.045)
    box(g, (0, 0, 1.235), (1.36, 0.29, 0.05), brass(), 0.012)
    box(g, (0, 0, 1.475), (0.5, 0.24, 0.06), GRAFITO, 0.015)
    ojo = group("Ojo", g, (0, 0, 1.74), (0, 0, deg(mira - 45)))
    ball(ojo, Z, (0.3, 0.22, 0.26), brass(), n=36)
    cyl(ojo, (0, -0.19, 0), 0.19, 0.06, PORCELANA, 0.016, FRONT, n=40)
    pupila = group("Pupila", ojo, (0, -0.226, 0))
    cyl(pupila, Z, 0.105, 0.03, TUBO, 0.008, FRONT, n=32)
    cyl(pupila, (0, -0.014, 0), 0.055, 0.02, ink, 0.005, FRONT, n=24)
    aro = group("Aro cian", g)
    ring(aro, Z, 0.42, 0.04, lit(co, 1.1))
    for s in (-1, 1):
        cyl(aro, (s * 0.42, 0, 0.36), 0.016, 0.7, brass(), 0.004, n=12)
    return g, pupila, aro


def hacer_puesto(e):
    """Mesa de oficina con pantalla y taza, para la segunda página."""
    g, alto = group("Puesto de oficina", e, (*MESA, S)), ALTO_MESA - S
    box(g, (0, 0, alto - 0.025), (1.0, 0.5, 0.05), MADERA, 0.015)
    for s in (-1, 1):
        box(g, (s * 0.45, 0, (alto - 0.05) / 2), (0.05, 0.4, alto - 0.046), PORCELANA, 0.012)
    box(g, (0, 0.17, 0.3), (0.86, 0.03, 0.26), ACERO, 0.008)
    box(g, (-0.33, 0.08, alto + 0.012), (0.2, 0.14, 0.024), GRAFITO, 0.008)
    box(g, (-0.33, 0.1, alto + 0.07), (0.04, 0.03, 0.12), GRAFITO, 0.006)
    box(g, (-0.33, 0.08, alto + 0.25), (0.3, 0.035, 0.26), GRAFITO, 0.012)
    box(g, (-0.33, 0.06, alto + 0.25), (0.25, 0.012, 0.21), lit(CELESTE, 0.55), 0.004)
    cyl(g, (-0.36, -0.15, alto + 0.045), 0.04, 0.09, BARRO, 0.01, n=20)
    return g


def hacer_disco(e, sitio, bien, r, mira):
    """Disco con un visto o un aspa en relieve, de cara a la cámara."""
    g = group("Disco", e, sitio, (0, 0, deg(mira)))
    cyl(g, Z, r, 0.09, lit(mint if bien else coral, 0.6), 0.02, FRONT, n=56)
    ring(g, (0, -0.045, 0), r * 0.86, 0.018, PORCELANA, rot=FRONT)
    if bien:
        trazos = ((r * 0.13, 0.02, r, -48), (-r * 0.36, -r * 0.16, r * 0.52, 42))
    else:
        trazos = ((0, 0, r * 1.2, 45), (0, 0, r * 1.2, -45))
    for k, (x, z, largo, grados) in enumerate(trazos):
        box(g, (x, -0.062 + 0.004 * k, z), (largo, 0.05, r * 0.22), PORCELANA, 0.015, (0, deg(grados), 0))
    return g


def hacer_persona(e, sitio, rumbo, jersey, pelo, piel, rizos):
    """Persona articulada de pie. Devuelve la raíz, el cuerpo, la cabeza y los dos brazos."""
    raiz = group("Persona", e, sitio)
    c = group("Cuerpo", raiz, Z, (0, 0, deg(rumbo)), 0.74)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.7), 0.22, 0.48, jersey, 0.08, top=0.17)
    cyl(c, (0, 0, 0.96), 0.08, 0.12, piel, 0.01)
    ring(c, (0, 0, 0.93), 0.095, 0.026, MARFIL)
    n = group("Cabeza", c, (0, 0, 1.0))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    if rizos:
        for k in range(7):
            a = deg(-20 + 36.7 * k)
            ball(n, (0.2 * cos(a), 0.02 + 0.05 * sin(k * 2.1), 0.2 + 0.19 * sin(a)), 0.095, pelo, n=14)
        for s in (-1, 1):
            ball(n, (s * 0.17, 0.1, 0.06), 0.09, pelo, n=14)
    else:
        ball(n, (0, 0.24, 0.24), 0.09, pelo, n=16)
    brazos = {}
    for s in (-1, 1):
        b = brazos[s] = group("Brazo", c, (s * 0.215, -0.01, 0.86))
        ball(b, Z, 0.075, jersey, n=18)
        cyl(b, (0, 0, -0.18), 0.058, 0.36, jersey, 0.02, top=0.07)
        ball(b, (0, 0, -0.39), 0.068, piel, n=18)
    return raiz, c, n, brazos


# Montaje ---------------------------------------------------------------------------------------------


def mueve_brazos(brazos, pistas):
    for s, b in brazos.items():
        graba(b, GIRO, lambda f, s=s: (deg(pistas[s](f)[0]), deg(-s * pistas[s](f)[1]), 0))


def anima_casa(e):
    mata, arbol = hacer_isla(e)
    tiembla(mata, (4, 10, (3, 7, 0)), (24, 31, (3, 7, 0)), (69, 75, (3, 8, 0)), (105, 110, (3, 7, 0)),
            (118, 124, (4, 9, 0)))
    tiembla(arbol, (37, 44, (3, 6, 0)), (80, 86, (2, 5, 0)), (93, 99, (2, 5, 0)), (119, 126, (3, 6, 0)))
    luz, halo = hacer_casa(e)
    escala(luz, LATIDO)
    escala(halo, HALO)
    p, tapa = hacer_portatil(e)
    aplasta(p, BOTE)
    graba(tapa, GIRO, lambda f: (deg(TAPA(f)), 0, 0))
    raiz, c, cabeza, brazos = hacer_persona(e, (*DUENO, D), 14, VERDE, "#2b2330", "#be7556", True)
    graba(raiz, "location", lambda f: (*DUENO, D + DUENO_Z(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(DUENO_G(f))))
    graba(cabeza, GIRO, lambda f: (deg(DUENO_C(f)[0]), 0, deg(DUENO_C(f)[1])))
    mueve_brazos(brazos, DUENO_B)


def anima_viajeros(e):
    """La carpeta, la película y las dos páginas."""
    def tumba(f):  # tumbada, apoya la cara y no el canto
        return 0, 0, 0.03 * sin(deg(max(0.0, min(90.0, VUELCO(f)))))

    def ladea(giro, talla):  # inclinada, apoya la esquina de abajo
        return lambda f: (0, 0, 0.34 * talla(f) * abs(sin(deg(giro(f)))))

    carpeta, pelicula = hacer_carpeta(e), hacer_pelicula(e)
    graba(carpeta, "location", lambda f: suma(CARPETA(f), tumba(f)))
    escala(carpeta, CARPETA_K)
    graba(carpeta, GIRO, lambda f: (deg(VUELCO(f)), 0, 0))
    graba(pelicula, "location", PELICULA)
    escala(pelicula, PELICULA_K)
    pagina, segunda = hacer_pagina(e, "Página web"), hacer_pagina(e, "Otra página web")
    alza, alza_2 = ladea(INCLINA, PAGINA_K), ladea(INCLINA_2, SEGUNDA_K)
    graba(pagina, "location", lambda f: suma(PAGINA(f), tumba(f), alza(f)))
    escala(pagina, PAGINA_K)
    graba(pagina, GIRO, lambda f: (deg(VUELCO(f)), deg(INCLINA(f)), 0))
    graba(segunda, "location", lambda f: suma(SEGUNDA(f), alza_2(f)))
    escala(segunda, SEGUNDA_K)
    graba(segunda, GIRO, lambda f: (0, deg(INCLINA_2(f)), 0))


def anima_linea(e, mira):
    """El tubo, la sede, el globo, el contador y la carretera que se parte."""
    hacer_boca(e)
    for i, (g, claro) in enumerate(hacer_tubo(e)):
        graba(g, "scale", lambda f, i=i: (1 + 0.45 * bulto(i, f),) * 2 + (1.0,))
        graba(claro, "scale", lambda f, i=i: (1, 1, 1) if bulto(i, f) > 0.42 else (HIDE,) * 3)
        if i in SUELTOS:
            k = SUELTOS.index(i)
            graba(g, "location", lambda f, k=k: caida(k, f)[0])
            graba(g, GIRO, lambda f, k=k: eje(caida(k, f)[1]))
    sede = group("Sede", e, (*SEDE, S))
    hacer_edificio(sede)
    volante, luz = hacer_torre(sede)
    aplasta(sede, SEDE_K)
    graba(volante, GIRO, lambda f: (0, deg(VOLANTE(f)), 0))
    visible(luz, FAROL)
    graba(hacer_globo(e), GIRO, lambda f: (0, 0, deg(MUNDO(f))))
    contador, banderas = hacer_contador(e)
    visible(contador, ACCIONES["completo"], ACCIONES["viaje"])
    for b, giro in zip(banderas, (BANDERA_1, BANDERA_2)):
        graba(b, GIRO, lambda f, giro=giro: (0, deg(giro(f)), 0))
    mitades, cascotes = hacer_grieta(e)
    for s, g in zip((1, -1), mitades):
        graba(g, GIRO, lambda f, s=s: (0, deg(s * GRIETA(f)), 0))
    for g, fin, a in zip(cascotes, ((1.66, -1.52, S), (1.5, -1.96, S), (-0.16, -1.62, S)), (117, 118, 117)):
        vuelta = pista((a, -200.0), (a + 5, 0.0))
        graba(g, "location", salto(a, a + 5, (CORTE[1], -0.8, D - 0.14), fin, 0.7))
        graba(g, "scale", lambda f, a=a: (1, 1, 1) if f > a else (HIDE,) * 3)
        graba(g, GIRO, lambda f, vuelta=vuelta: (deg(vuelta(f)), 0, 0))
    no = hacer_disco(e, DISCO_CORAL, False, 0.38, mira)
    escala(no, CORAL)
    graba(no, GIRO, lambda f: (0, deg(CORAL_G(f)), deg(mira)))


def anima_control(e, mira):
    """El arco, el puesto de oficina y su persona, que solo existen en `controla`."""
    arco, pupila, aro = hacer_arco(e, mira)
    visible(arco, CONTROLA)
    graba(aro, "location", lambda f: (0, 0, ARO(f)))
    mirada = pista((79, (-0.05, 0.03)), (87, (0.0, -0.06)), (92, (0.0, -0.06)), (94, (-0.05, 0.03)), (99, (0.0, -0.06)),
                   (103, (0.0, -0.06)), (107, (0.03, -0.05)))
    graba(pupila, "location", lambda f: (mirada(f)[0], -0.226, mirada(f)[1]))
    escala(hacer_disco(e, DISCO_MENTA, True, 0.33, mira), MENTA)
    visible(hacer_puesto(e), CONTROLA)
    raiz, _, cabeza, brazos = hacer_persona(e, (*OFICINISTA, S), -20, "#9a92c4", "#5b4a44", "#e0b08c", False)
    visible(raiz, CONTROLA)
    graba(raiz, "location", lambda f: (*OFICINISTA, S + OFICINA_Z(f)))
    graba(cabeza, GIRO, lambda f: (deg(OFICINA_C(f)[0]), 0, deg(OFICINA_C(f)[1])))
    mueve_brazos(brazos, OFICINA_B)


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    mira = cfg.get("angle", ESC) - ESC  # los discos y el ojo dan la cara a la cámara
    anima_casa(e)
    anima_linea(e, mira)
    anima_viajeros(e)
    anima_control(e, mira)
    return dict(ACCIONES)
