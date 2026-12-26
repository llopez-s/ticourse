"""Lo que pasa por el cable: una canaleta de la aplicación al directorio y una mesa de escucha delante.

La canaleta, de acero y azul noche, cruza la peana a media altura. A la izquierda, la aplicación: quiosco de porcelana
con techo verde petróleo, una ventana por la que se ve lo que va a salir y una compuerta de guillotina. A la derecha, el
directorio: mueble de nogal con tiradores de latón. Detrás, cuatro tapas de acero con bisagra; delante, un candado cian
abierto. En la mesa ámbar tostado, una grabadora de carretes que saca su tira por un atril y un brazo articulado con una
lupa enorme, sin cristal.

- `graba`: rueda una tarjeta con ficha rosa y cinco cuentas; la lupa baja y la grabadora saca las mismas cinco cuentas.
- `dos`: pasan la tarjeta rosa y la violeta; la lupa se inclina a cada una y salen dos tiras con su canto.
- `cifra`: pasa la petición con candado, las tapas se cierran y el candado hace clic; una cápsula las hace saltar y la
  tira sale con rayones grises.
- `corta`: el directorio devuelve la petición con un aspa; la aplicación baja su compuerta y levanta un banderín.
- `sigue`: con la petición rechazada en el suelo, la aplicación suelta la tarjeta y la tira sale con las cinco cuentas.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  graba    1 la tarjeta coge impulso y rueda hasta el centro; la lupa la sigue desde arriba      reposo 13-14
          15 la lupa sube un poco y baja sobre la tarjeta                                         reposo 22-23
          24 giran los carretes y sale la tira con cinco cuentas                                  reposo 30-34
  dos     35 la tarjeta rosa llega al centro y la lupa se inclina hacia ella                      reposo 44-45
          46 sale la tira de canto rosa; la rosa sigue y la violeta ocupa su sitio                reposo 56-57
          58 la lupa se inclina a la violeta y sale la tira de canto violeta                      reposo 63-66
  cifra   67 la petición con candado cruza, a la vista, y entra en el directorio                  reposo 81-82
          83 las tapas se cierran en cadena y el candado hace clic (92)                           reposo 94
          95 la cápsula cruza por debajo, saltan las tapas y sale la tira de rayones              reposo 101-104
  corta  105 la petición cruza y entra en el directorio, que da un respingo                       reposo 115-116
         117 vuelve con un aspa coral y se para junto al directorio                               reposo 125-126
         127 la compuerta golpea (131), se alza el banderín y la tarjeta se queda dentro          reposo 135-138
  sigue  139 la aplicación suelta la tarjeta, que rueda hasta la lupa                             reposo 148-149
         150 la lupa se inclina y sale la tira con cinco cuentas                                  reposo 158-160
         161 la tarjeta entra en el directorio y en la aplicación salta un visto menta            reposo 167-170
"""

from math import asin, atan2, cos, exp, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_sacude
from maquetas.piezas import FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.6, 1.2, 6, 22)
ACCIONES = dict(graba=[1, 34], dos=[35, 66], cifra=[67, 104], corta=[105, 138], sigue=[139, 170])
# Lupa en lo alto, tira pasada, tarjetas en marcha, tapas a medio cerrar y saltando, compuerta y banderín, visto.
EXTREMOS = [16, 29, 52, 87, 98, 122, 128, 132, 145, 164]
# La lupa, ya abajo; las tiras, fuera; las tapas, cerradas; la compuerta, echada; el visto, en la ventana.
LATE_ANCHORS = {"lupa": 22, "tira": 30, "graba": 13, "dos": 56, "cifra": 94, "corta": 134, "sigue": 166}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "canal": (0.62, 0.0, 1.27),  # pared de delante de la canaleta (siempre)
    "lupa": (0.0257, 0.061, 2.6349),  # lo alto del aro, abajo (22-34, 44-48, 62-66 y 155-161; cerca, en lo demás)
    "tira": (0.24, -1.7975, 1.0468),  # centro de la tira, ya fuera (30-34, 63-66, 101-104 y 158-170)
    "app": (-2.32, -0.1, 2.63),  # emblema de la aplicación (siempre)
    "directorio": (2.34, -0.1, 2.36),  # cajones de arriba (siempre)
    "candado": (-0.86, -0.24, 1.14),  # cuerpo del candado (siempre)
    "graba": (0.0, 0.3, 1.62),  # cuentas de la tarjeta, en el centro (13-34)
    "dos": (0.0, 0.42, 2.08),  # placa violeta, en el centro (56-66)
    "cifra": (-0.44, 0.35, 1.61),  # sobre las tapas cerradas (94-104)
    "corta": (-1.55, -0.17, 1.72),  # la compuerta, echada (134-138)
    "sigue": (-2.32, -0.42, 1.82),  # visto en la ventana de la aplicación (166-170)
    "foco": (0.42, 0.3, 1.85),  # a la derecha de la tarjeta, dentro del aro
}

S = 0.35  # suelo: la tapa de la peana
FIN = 170
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

NOCHE, NOCHE_2, NOCHE_3 = "#2a4684", "#1b2f61", "#0f1b3d"
ACERO, ACERO_2, ACERO_3 = "#cfdae2", "#aebfcb", "#7f93a3"
TOSTADO, TOSTADO_2, TOSTADO_3 = "#c98b3f", "#a96e2c", "#7f5020"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#94603b", "#54311c"
PETROLEO, PETROLEO_2 = "#0f6b6b", "#0a4b4d"
MARFIL, MARFIL_2 = "#f7efdc", "#e6d9bd"
AMBAR, ROSA, VIOLETA, CIAN, GRIS = "#f0a030", "#e79ab0", "#7a62c9", "#27bfd2", "#7d8894"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Canaleta: entre las dos paredes, `FONDO` es el suelo por el que se rueda y `BORDE`, el canto de arriba.
CY, ANCHO, FONDO, BORDE = 0.35, 0.7, 1.15, 1.55
X0, X1 = -1.36, 1.74
TAPAS, TAPA_L, BISAGRA = 4, 0.76, (0.74, 1.58)  # cuántas, largo de cada una, y y z del eje
ABIERTA = -110.0
APP, APP_L = -2.32, 1.16  # centro y ancho de la aplicación
DIR, DIR_L = 2.32, 1.12
BAJO = -1.2  # lo que se esconde una pieza bajo la ventana de la aplicación
DENTRO = 2.32  # ya dentro del directorio
PIE = 1.42  # canto de abajo de las tarjetas sobre su carro
PUERTA_X, PUERTA_ALTO = -1.55, 1.12  # compuerta
CANDADO = (-0.86, -0.1, 1.5)  # de donde cuelga el candado
# Mesa y atril: el atril mira hacia arriba y a la cámara; dentro de él, x a la derecha y z cuesta arriba.
MESA = 0.72
ATRIL, ATRIL_G = (0.0, -1.76, 1.0), -51.3
RANURA, LARGO = -0.76, 1.88  # por donde sale la tira, y lo que mide entera
GRABADORA = (-1.27, -1.72)
# Brazo de la lupa.
HOMBRO, L1, L2 = (1.46, -1.28, 1.28), 1.0, 0.98
LENTE, ENGANCHE = 0.62, (0.66, 0.0, -0.44)  # radio, y punto del aro donde se agarra el brazo
MIRA, ALTA = (0.05, -0.17, 2.06), (0.4, -0.3, 2.86)  # la lupa, sobre la tarjeta del centro y en lo alto


# Movimiento, sin Blender -----------------------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return hitos[-1][1]
    return valor


def curva(*valores):
    """Une listas [(pose, valor)] de `gestos` en una función de la pose; entre dos, se queda en el último valor."""
    tabla = {f: v for lista in valores for f, v in lista}
    poses = sorted(tabla)
    return lambda f: tabla[max((p for p in poses if p <= f), default=poses[0])]


def por_tramos(*tramos):
    """Une funciones: [(primera pose, función)]."""
    return lambda f: next(fn for a, fn in reversed(tramos) if f >= a)(f)


def gira(p, giro):
    """Un punto con el giro `giro` (radianes, en el orden de Blender: x, y, z)."""
    x, y, z = p
    a, b, c = giro
    y, z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
    x, z = x * cos(b) + z * sin(b), -x * sin(b) + z * cos(b)
    return x * cos(c) - y * sin(c), x * sin(c) + y * cos(c), z


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Tarjetas: dónde está cada una (x) y cuánto le falta para asomar a la ventana de la aplicación (z).
ROSA_X = por_tramos((1, pista((1, APP), (3, APP - 0.07), (11, 0.08), (13, 0.0))),
                    (35, pista((35, APP), (37, APP - 0.07), (42, 0.08), (44, 0.0), (48, 0.0), (49, -0.05), (52, 1.2),
                               (54, 1.12))),
                    (105, lambda f: APP),
                    (139, pista((139, APP), (141, APP - 0.08), (146, 0.08), (148, 0.0), (160, 0.0), (162, -0.1),
                                (166, DENTRO))))
ROSA_Z = por_tramos((1, lambda f: 0.0),
                    (105, pista((105, BAJO), (109, BAJO), (113, 0.05), (115, 0.0), (131, 0.0), (132, 0.1), (134, 0.0))),
                    (139, pista((139, 0.0), (140, 0.07), (141, 0.0))))
VIOLETA_X = pista((35, APP), (49, APP), (50, APP - 0.05), (54, 0.07), (56, 0.0))
VIOLETA_Z = pista((35, BAJO), (45, BAJO), (48, 0.04), (49, 0.0))
PETICION_X = por_tramos((1, pista((67, APP), (69, APP - 0.07), (77, DENTRO))),
                        (105, pista((105, APP), (107, APP - 0.07), (113, DENTRO), (117, DENTRO), (122, 0.98),
                                    (124, 1.06))))
CAPSULA_X = pista((67, APP), (94, APP), (95, APP - 0.07), (101, DENTRO))
CAPSULA_Z = pista((67, -0.75), (84, -0.75), (88, 0.03), (90, 0.0))


def vuelco(x):
    """Grados que se echa atrás o adelante una tarjeta por su velocidad."""
    def grados(f):
        parada = f in BORDES or x(f) in (x(f - 1), x(f + 1))
        return 0.0 if parada else max(-6.0, min(6.0, (x(f - 1) - x(f + 1)) * 7))
    return grados


def tapa_x(i):
    return -1.32 + TAPA_L * (i + 0.5)


def cierre(i):
    """Giro de la tapa `i`: de par en par, cerrada en cadena y, con la cápsula debajo, a saltos."""
    a = 82 + 2 * i
    baja = curva([(67, ABIERTA)], [(a, ABIERTA), (a + 1, ABIERTA - 5), (a + 2, -78.0), (a + 3, -36.0), (a + 4, 0.0),
                                   (a + 5, -7.0), (a + 6, 0.0)])

    def giro(f):
        if not 67 <= f <= 104:
            return ABIERTA
        if f < 96:
            return baja(f)
        lejos = (CAPSULA_X(f) - tapa_x(i)) / 0.55
        return -40.0 * exp(-lejos * lejos) if f < 101 else 0.0
    return giro


# Lupa: centro del aro y ladeo (cabeceo, de lado, hacia dónde mira), en grados.
def cerca(dx=0.0, dz=0.0):
    return suma(MIRA, (dx, 0.0, dz))


LUPA = pista((1, ALTA), (4, suma(ALTA, (-0.14, 0, 0))), (12, ALTA), (14, ALTA), (16, suma(ALTA, (0.05, 0, 0.06))),
             (20, cerca(0, -0.05)), (22, MIRA), (34, MIRA),
             (35, cerca(0, 0.2)), (38, cerca(-0.22, 0.2)), (42, cerca(0, -0.04)), (44, MIRA), (48, MIRA),
             (51, cerca(0.2, 0.18)), (56, cerca(0, 0.12)), (57, cerca(0, 0.12)), (60, cerca(0, -0.05)), (62, MIRA),
             (66, MIRA),
             (67, cerca(0, 0.12)), (70, cerca(-0.25, 0.12)), (77, cerca(0.26, 0.12)), (80, cerca(0, 0.12)),
             (84, cerca(0, 0.12)), (88, cerca(0.05, 0.34)), (92, cerca(0, 0.12)), (95, cerca(0, 0.12)),
             (99, cerca(0, 0.3)), (101, cerca(0, 0.12)), (104, cerca(0, 0.12)),
             (105, cerca(0, 0.12)), (108, cerca(-0.2, 0.12)), (113, cerca(0.14, 0.12)), (115, cerca(0, 0.12)),
             (117, cerca(0, 0.12)), (121, cerca(-0.2, 0.2)), (124, cerca(-0.1, 0.12)), (129, cerca(-0.1, 0.12)),
             (132, cerca(0.06, 0.2)), (134, cerca(0, 0.12)), (138, cerca(0, 0.12)),
             (139, cerca(0, 0.24)), (142, cerca(-0.22, 0.24)), (148, cerca(0, 0.24)), (150, cerca(0, 0.24)),
             (153, cerca(0, -0.05)), (155, MIRA), (161, MIRA), (165, cerca(0.24, 0.1)), (167, cerca(0.16, 0.06)),
             (170, cerca(0.16, 0.06)))
LADEA = pista((1, (0, 0, 0)), (4, (0, -14, -10)), (12, (6, 0, 0)), (14, (6, 0, 0)), (16, (-10, 0, 0)), (20, (8, 0, 0)),
              (22, (0, 0, 0)), (34, (0, 0, 0)),
              (35, (0, 0, 0)), (38, (0, -20, -16)), (42, (12, -6, 0)), (44, (4, -6, 0)), (48, (4, -6, 0)),
              (51, (0, 18, 14)), (56, (0, 0, 0)), (57, (0, 0, 0)), (60, (12, 12, 0)), (62, (4, 7, 0)), (66, (4, 7, 0)),
              (67, (0, 0, 0)), (70, (0, -18, -14)), (77, (0, 18, 14)), (80, (0, 0, 0)), (84, (0, 0, 0)),
              (88, (-12, -10, 0)), (92, (0, 0, 0)), (95, (0, 0, 0)), (98, (0, -14, 0)), (100, (0, 14, 0)),
              (101, (0, 8, 0)), (104, (0, 8, 0)),
              (105, (0, 0, 0)), (108, (0, -18, -14)), (113, (0, 16, 14)), (115, (0, 0, 0)), (117, (0, 0, 0)),
              (121, (0, 16, 16)), (124, (0, 6, 8)), (128, (0, 6, 8)), (132, (0, -14, -14)), (134, (0, -8, -8)),
              (138, (0, -8, -8)),
              (139, (0, 0, 0)), (142, (0, -18, -14)), (148, (0, 0, 0)), (150, (0, 0, 0)), (153, (12, -8, 0)),
              (155, (3, -4, 0)), (161, (3, -4, 0)), (165, (0, 16, 14)), (167, (0, 8, 8)), (170, (0, 8, 8)))


def giro_lupa(f):
    x, y, z = LADEA(f)
    return deg(x - CAMERA[3]), deg(y), deg(z + CAMERA[2])


def brazo(f):
    """(codo, enganche) del brazo articulado: dos tramos fijos entre la mesa y el aro."""
    fin = suma(LUPA(f), gira(ENGANCHE, giro_lupa(f)))
    d = tuple(q - p for p, q in zip(HOMBRO, fin))
    largo = hypot(*d)
    u = tuple(v / largo for v in d)
    a = (L1 ** 2 - L2 ** 2 + largo ** 2) / (2 * largo)
    alto = max(0.0, L1 ** 2 - a * a) ** 0.5
    polo = (1.0, -0.3, -0.35)
    k = sum(p * q for p, q in zip(polo, u))
    n = tuple(p - k * q for p, q in zip(polo, u))
    m = hypot(*n)
    return tuple(h + a * p + alto * q / m for h, p, q in zip(HOMBRO, u, n)), fin


# Tiras: cuánto ha salido de cada una.
def sale_tira(inicio, fin):
    return pista((inicio, 0.0), (fin - 1, LARGO + 0.06), (fin, LARGO))


def entre(a, b, valor):
    """`valor` solo cuenta entre las poses `a` y `b`; fuera, cero."""
    return lambda f: valor(f) if a <= f <= b else 0.0


GIROS = ((24, 30), (46, 52), (57, 63), (95, 101), (151, 158))  # cuándo trabaja la grabadora
TIRA_ROSA = por_tramos((1, entre(1, 34, sale_tira(*GIROS[0]))), (139, sale_tira(*GIROS[4])))
TIRA_1, TIRA_2 = (entre(35, 66, sale_tira(*g)) for g in GIROS[1:3])
TIRA_GRIS = entre(67, 104, sale_tira(*GIROS[3]))


def carrete(f):
    """Grados que han girado los carretes: solo mientras sale una tira."""
    return sum(300 * suave(min(1, max(0, (f - a) / (b - a)))) for a, b in GIROS)


TEMBLOR = curva([(1, 0.0)], *(valores_sacude(a, b, 3.5) for a, b in GIROS))
CAJON = por_tramos((1, pista((77, 0.0), (79, 0.34), (81, 0.0), (99, 0.0), (100, 0.34), (101, 0.26))),
                   (105, pista((111, 0.0), (113, 0.34), (115, 0.0), (117, 0.0), (118, 0.3), (121, 0.0))),
                   (139, pista((165, 0.0), (166, 0.36), (167, 0.28))))
DIR_G = curva([(1, 0.0)], valores_sacude(76, 81, 2.2), valores_sacude(110, 115, 2.6), valores_sacude(117, 122, 2.0),
              valores_sacude(162, 167, 2.0))
APP_G = curva([(1, 0.0)], valores_sacude(2, 8, 1.8), valores_sacude(36, 42, 1.8), valores_sacude(68, 74, 1.8),
              valores_sacude(106, 112, 1.8), valores_sacude(130, 135, 2.8), valores_sacude(140, 146, 2.4),
              valores_sacude(161, 166, 2.0))
CIERRA, SUBIDA = FONDO, 2.3  # canto de abajo de la compuerta, echada y arriba
COMPUERTA = curva([(1, SUBIDA)], [(127, SUBIDA + 0.05), (128, SUBIDA + 0.08), (129, 2.02), (130, 1.5), (131, CIERRA),
                                  (132, CIERRA + 0.1), (133, CIERRA + 0.03), (134, CIERRA)], [(139, SUBIDA)])
BAJADO = 0.62  # lo que baja el banderín para quedar bajo el techo
BANDERIN = curva([(1, BAJADO)], valores_gesto(128, 134, BAJADO, 0.0, 0.0, 0.07), [(139, BAJADO)])
ONDEA = curva([(1, 0.0)], valores_sacude(130, 135, 9))
CANAL_Z = curva([(1, 0.0)], [(92, -0.03), (93, 0.0)], [(131, -0.045), (132, 0.02), (133, 0.0)])
# Candado: arco abierto (1) o cerrado, y balanceo.
ARCO = por_tramos((1, pista((67, 1.0), (88, 1.0), (90, 1.15), (92, 0.0))), (105, lambda f: 1.0))
MECE = curva([(1, 0.0)], valores_sacude(84, 90, 10), valores_sacude(90, 94, 13), valores_sacude(97, 101, 7),
             valores_sacude(131, 135, 9))
VISTO_Y = pista((139, 0.2), (161, 0.2), (164, -0.5), (166, -0.36))
VISTO_K = pista((139, 0.3), (161, 0.3), (164, 1.12), (166, 1.0))
VISTO_G = curva([(1, 0.0)], valores_sacude(161, 167, 12))
ASPA_K = pista((117, 1.0), (122, 1.0), (123, 1.22), (125, 1.0))


def en_atril(x, y, z):
    return suma(ATRIL, gira((x, y, z), (deg(ATRIL_G), 0, 0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    sitios = dict(
        canal=(0.62, 0.0, 1.27),  # pared de delante de la canaleta (siempre)
        lupa=suma(MIRA, gira((0, 0, LENTE), (deg(-CAMERA[3]), 0, deg(CAMERA[2])))),  # lo alto del aro, abajo (22-34)
        tira=en_atril(RANURA + 1.0, -0.06, 0.0),  # centro de la tira, ya fuera (30-34, 63-66, 101-104, 158-170)
        app=(APP, -0.1, 2.63),  # emblema de la aplicación (siempre)
        directorio=(DIR + 0.02, -0.1, 2.36),  # cajones de arriba (siempre)
        candado=suma(CANDADO, (0, -0.14, -0.36)),  # cuerpo del candado (siempre)
        graba=(0.0, 0.3, PIE + 0.2),  # cuentas de la tarjeta, en el centro (13-34)
        dos=(0.0, 0.42, PIE + 0.66),  # placa violeta, en el centro (56-66)
        cifra=(-0.44, 0.35, BORDE + 0.06),  # sobre las tapas cerradas (94-104)
        corta=(PUERTA_X, -0.17, 1.72),  # la compuerta, echada (134-138)
        sigue=(APP, -0.42, 1.82),  # visto en la ventana de la aplicación (166-170)
        foco=(0.42, 0.3, 1.85),  # a la derecha de la tarjeta, dentro del aro
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in sitios.items()}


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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def carro(par, largo=0.86):
    """Carrito con dos ejes que rueda por el fondo de la canaleta."""
    box(par, (0, 0, 0.2), (largo, 0.36, 0.05), ACERO_2, 0.015)
    box(par, (0, 0, 0.245), (largo - 0.1, 0.12, 0.07), NOCHE_2, 0.015)
    for x in (-largo / 2 + 0.13, largo / 2 - 0.13):
        cyl(par, (x, 0, 0.09), 0.09, 0.44, NOCHE_3, 0.02, FRONT, n=24)


def hacer_tarjeta(par, violeta=False):
    """Tarjeta de presentación sobre su carro: arriba, el nombre; abajo, la contraseña de cinco cuentas."""
    carro(par)
    t = group("Tarjeta", par, (0, 0, PIE - FONDO), (deg(-10), 0, 0))
    box(t, (0, 0.012, 0.39), (1.03, 0.04, 0.82), brass(), 0.018)
    box(t, (0, -0.016, 0.39), (0.97, 0.04, 0.76), MARFIL, 0.018)
    box(t, (0, -0.036, 0.57), (0.86, 0.012, 0.32), MARFIL_2, 0.005)
    box(t, (0, -0.036, 0.2), (0.9, 0.012, 0.26), NOCHE_2, 0.005)
    for i in range(5):
        ball(t, (-0.35 + 0.175 * i, -0.055, 0.2), (0.077, 0.05, 0.077), lit(AMBAR, 0.5), n=24)
    if violeta:
        box(t, (0, -0.05, 0.57), (0.46, 0.03, 0.26), VIOLETA, 0.012)
        ring(t, (-0.03, -0.075, 0.6), 0.066, 0.017, brass(), rot=FRONT)
        line(t, [(0.02, -0.075, 0.555), (0.1, -0.075, 0.485)], 0.021, brass())
        return
    f = group("Ficha", t, (-0.24, -0.05, 0.57))
    cyl(f, Z, 0.145, 0.035, ROSA, 0.012, FRONT, n=40)
    ball(f, (0, -0.028, 0.045), (0.046, 0.02, 0.046), MARFIL, n=16)
    box(f, (0, -0.028, -0.058), (0.145, 0.022, 0.065), MARFIL, 0.03)
    for i in range(4):  # la cadena: el camino
        ring(t, (-0.02 + 0.11 * i, -0.055, 0.57), 0.052, 0.015, brass(), rot=(pi / 2, 0, 0 if i % 2 else 0.5))


def disco(par, bien, r=0.32):
    """Respuesta: disco marfil de cara a -y, con visto menta o aspa coral."""
    color = lit(mint, 0.9) if bien else lit(coral, 0.9)
    cyl(par, Z, r, 0.07, MARFIL, 0.02, FRONT, n=56)
    ring(par, (0, -0.036, 0), r - 0.03, 0.028, color, rot=FRONT)
    if bien:
        line(par, [(-0.48 * r, -0.05, 0), (-0.12 * r, -0.05, -0.36 * r), (0.5 * r, -0.05, 0.38 * r)], 0.145 * r, color)
        return
    for s in (-1, 1):
        box(par, (0, -0.05, 0), (1.12 * r, 0.035, 0.27 * r), color, 0.015, (0, s * pi / 4, 0))


def hacer_peticion(par):
    """Petición de cifrar: tarjeta pequeña con un candado cian en relieve."""
    box(par, (0, 0.01, 0.34), (0.68, 0.04, 0.7), brass(), 0.018)
    box(par, (0, -0.018, 0.34), (0.62, 0.04, 0.64), MARFIL, 0.018)
    box(par, (0, -0.06, 0.24), (0.36, 0.06, 0.27), CIAN, 0.03)
    ring(par, (0, -0.055, 0.37), 0.115, 0.03, brass(rims), a0=0, a1=pi, rot=FRONT)
    cyl(par, (0, -0.095, 0.26), 0.04, 0.014, ink, 0.004, FRONT, n=20)
    box(par, (0, -0.095, 0.205), (0.026, 0.014, 0.08), ink, 0.004)


def hacer_canaleta(esc):
    """Canal en U de acero con paneles azul noche, costillas, remaches y dos caballetes. Devuelve lo que tiembla."""
    g = group("Canaleta", esc)
    largo, medio = X1 - X0, (X0 + X1) / 2
    box(g, (medio, CY, FONDO - 0.05), (largo, ANCHO + 0.06, 0.1), ACERO_2, 0.02)
    for y in (0.0, ANCHO):
        box(g, (medio, y, (FONDO + BORDE) / 2 - 0.03), (largo, 0.05, BORDE - FONDO + 0.06), ACERO, 0.015)
        box(g, (medio, y, BORDE - 0.012), (largo + 0.02, 0.085, 0.034), brass(rims), 0.012)
    for i in range(TAPAS):
        box(g, (tapa_x(i), -0.028, 1.33), (TAPA_L - 0.14, 0.02, 0.25), NOCHE, 0.008)
    for i in range(TAPAS + 1):
        x = -1.32 + TAPA_L * i
        box(g, (x, -0.034, 1.31), (0.07, 0.03, 0.4), ACERO_2, 0.01)
        ball(g, (x, -0.052, 1.45), (0.024, 0.016, 0.024), brass(), n=12)
    for x in (-1.0, 1.2):  # caballetes, firmes en el suelo
        for y in (0.06, ANCHO - 0.06):
            cyl(esc, (x, y, (S + FONDO) / 2 - 0.03), 0.05, FONDO - S - 0.1, ACERO_3, 0.012, n=20)
        box(esc, (x, CY, S + 0.03), (0.2, ANCHO + 0.1, 0.06), NOCHE_2, 0.018)
    graba(g, "location", lambda f: (0, 0, CANAL_Z(f)))
    return g


def hacer_tapas(g):
    """Cuatro tapas de acero con la bisagra detrás: abiertas, su cara azul noche hace de fondo a lo que pasa."""
    for i in range(TAPAS):
        y, z = BISAGRA
        cyl(g, (tapa_x(i), y, z - 0.01), 0.03, TAPA_L - 0.12, brass(), 0.008, (0, pi / 2, 0), n=16)
        t = group("Tapa", g, (tapa_x(i), y, z), (deg(ABIERTA), 0, 0))
        box(t, (0, -0.4, 0.012), (TAPA_L - 0.02, 0.8, 0.045), ACERO, 0.016)
        box(t, (0, -0.4, -0.018), (TAPA_L - 0.07, 0.64, 0.02), NOCHE_2, 0.008)
        box(t, (0, -0.4, 0.04), (TAPA_L - 0.2, 0.5, 0.02), ACERO_2, 0.008)
        box(t, (0, -0.72, 0.062), (0.26, 0.05, 0.045), NOCHE, 0.016)
        for sx in (-1, 1):
            ball(t, (sx * (TAPA_L / 2 - 0.07), -0.72, 0.036), (0.022, 0.022, 0.014), brass(), n=12)
        graba(t, "rotation_euler", lambda f, giro=cierre(i): (deg(giro(f)), 0, 0))


def hacer_aplicacion(esc):
    """Quiosco hueco de porcelana con ventana, emblema de calendario y techo verde petróleo, que tiembla entero."""
    g = group("Aplicación", esc, (APP, 0, S))
    w, y0, y1 = APP_L, -0.05, 0.76
    for x, z, dx, dz in ((0, 0.43, w, 0.86), (0, 2.28, w, 0.54), (-0.53, 1.43, 0.1, 1.2), (0.53, 1.43, 0.1, 1.2)):
        box(g, (x, y0 + 0.03, z), (dx, 0.08, dz), PORCELANA, 0.025)
    box(g, (0, y1, 1.27), (w, 0.06, 2.54), NOCHE_3, 0.02)
    box(g, (-w / 2 + 0.03, CY, 1.27), (0.06, y1 - y0, 2.54), PORCELANA, 0.02)
    # Marco de la ventana y panel de abajo, con ranura y botón.
    for z in (0.87, 2.01):
        box(g, (0, y0 - 0.03, z), (1.04, 0.07, 0.05), brass(), 0.014)
    for x in (-0.5, 0.5):
        box(g, (x, y0 - 0.03, 1.44), (0.05, 0.06, 1.18), brass(), 0.014)
    box(g, (0, y0 - 0.02, 0.47), (0.9, 0.03, 0.56), PETROLEO, 0.012)
    box(g, (-0.1, y0 - 0.045, 0.58), (0.5, 0.02, 0.07), NOCHE_3, 0.008)
    cyl(g, (0.31, y0 - 0.05, 0.58), 0.07, 0.05, brass(), 0.014, FRONT, n=28)
    for z in (0.3, 0.38):
        box(g, (0, y0 - 0.045, z), (0.7, 0.016, 0.03), PETROLEO_2, 0.006)
    box(g, (0, CY, 0.03), (w + 0.04, y1 - y0 + 0.08, 0.06), PETROLEO_2, 0.018)
    # Emblema: hoja de calendario con anillas y cuadrícula de latón.
    e = group("Calendario", g, (0, y0 - 0.03, 2.27))
    box(e, Z, (0.54, 0.04, 0.42), MARFIL, 0.02)
    box(e, (0, -0.02, 0.155), (0.54, 0.03, 0.1), PETROLEO, 0.012)
    for x in (-0.15, 0.15):
        cyl(e, (x, -0.03, 0.21), 0.022, 0.1, brass(), 0.006, n=14)
    for x in (-0.13, 0.0, 0.13):
        box(e, (x, -0.026, -0.05), (0.018, 0.016, 0.26), brass(), 0.004)
    for z in (-0.1, 0.0):
        box(e, (0, -0.026, z), (0.44, 0.016, 0.018), brass(), 0.004)
    box(g, (0, CY, 2.6), (w + 0.08, y1 - y0 + 0.12, 0.12), PETROLEO, 0.04)
    box(g, (0, CY, 2.69), (w - 0.2, 0.56, 0.08), PETROLEO_2, 0.03)
    graba(g, "rotation_euler", lambda f: (0, deg(APP_G(f)), 0))
    # Banderín ámbar, guardado bajo el techo hasta que avisa: sube por su ranura como un periscopio.
    box(g, (-0.02, 0.2, 2.735), (0.6, 0.09, 0.02), NOCHE_3, 0.006)
    b = group("Banderín", g, (-0.2, 0.2, 2.72 - BAJADO))
    cyl(b, (0, 0, 0.22), 0.026, 0.5, brass(rims), 0.005, n=14)
    box(b, (0.2, 0, 0.3), (0.38, 0.035, 0.28), lit(amber, 0.7), 0.012)
    graba(b, "location", lambda f: (-0.2, 0.2, 2.72 - BANDERIN(f)))
    graba(b, "rotation_euler", lambda f: (0, deg(ONDEA(f)), 0))


def hacer_compuerta(esc):
    """Guillotina entre la aplicación y la canaleta: carriles, travesaño y una hoja gruesa con costillas de acero."""
    x = PUERTA_X
    box(esc, (x, CY, FONDO - 0.06), (0.36, ANCHO + 0.1, 0.12), ACERO_3, 0.02)
    cyl(esc, (x, CY, (S + FONDO) / 2 - 0.05), 0.09, FONDO - S - 0.1, ACERO_3, 0.02, n=28)
    for y in (-0.065, ANCHO + 0.1):
        box(esc, (x, y, 2.27), (0.07, 0.06, 2.34), ACERO_2, 0.015)
    box(esc, (x, CY, 3.54), (0.3, ANCHO + 0.3, 0.07), ACERO_3, 0.025)
    g = group("Compuerta", esc, (x, CY, SUBIDA))
    box(g, (0, 0, PUERTA_ALTO / 2), (0.31, ANCHO, PUERTA_ALTO), PETROLEO, 0.03)
    # Placa de delante, por fuera del carril: a rayas ámbar para que el golpe se lea de lejos.
    box(g, (0, -0.48, PUERTA_ALTO / 2), (0.46, 0.05, PUERTA_ALTO), PETROLEO, 0.02)
    for i in range(3):
        box(g, (0, -0.51, 0.24 + 0.32 * i), (0.4, 0.02, 0.1), AMBAR, 0.006, (0, deg(-24), 0))
    box(g, (0, -0.48, 0.04), (0.48, 0.07, 0.08), ACERO, 0.02)
    graba(g, "location", lambda f: (x, CY, COMPUERTA(f)))


def hacer_directorio(esc):
    """Mueble de nogal con ocho cajones; uno se abre de golpe cuando llega algo."""
    g = group("Directorio", esc, (DIR, 0, S))
    box(g, (0, CY + 0.02, 1.2), (DIR_L, 0.76, 2.26), NOGAL, 0.03)
    box(g, (0, CY, 0.05), (DIR_L + 0.04, 0.86, 0.1), NOGAL_3, 0.025)
    box(g, (0, CY, 2.37), (DIR_L + 0.08, 0.88, 0.1), NOGAL_2, 0.03)
    box(g, (0, CY, 2.435), (DIR_L - 0.1, 0.7, 0.04), NOGAL_3, 0.012)
    for i in range(8):
        x, z = (-0.265, 0.265)[i % 2], 0.38 + 0.53 * (i // 2)
        c = group("Cajón", g, (x, -0.04, z))
        box(c, Z, (0.48, 0.05, 0.47), NOGAL_2, 0.02)
        box(c, (0, -0.03, 0.08), (0.18, 0.02, 0.08), MARFIL, 0.006)
        ball(c, (0, -0.05, -0.07), 0.045, brass(), n=20)
        if i == 4:
            box(c, (0, 0.2, -0.02), (0.42, 0.36, 0.36), NOGAL_3, 0.012)
            for k in range(3):
                box(c, (0, 0.08 + 0.09 * k, 0.03), (0.36, 0.02, 0.36), (MARFIL, NIEBLA, MARFIL_2)[k], 0.006)
            graba(c, "location", lambda f, x=x, z=z: (x, -0.04 - CAJON(f), z))
    graba(g, "rotation_euler", lambda f: (0, deg(DIR_G(f)), 0))
    # Un archivador encima: detalle del lugar.
    box(g, (-0.22, CY, 2.54), (0.36, 0.42, 0.17), NIEBLA, 0.02)
    box(g, (-0.22, CY - 0.215, 2.54), (0.16, 0.015, 0.07), brass(), 0.005)


def hacer_candado(g):
    """Candado cian grande, colgado de una argolla de la pared de delante. El origen, en la argolla."""
    x, y, z = CANDADO
    box(g, (x, -0.045, z), (0.2, 0.04, 0.14), brass(), 0.014)
    ring(g, (x, y + 0.01, z), 0.05, 0.018, brass(), rot=(0, pi / 2, 0))
    c = group("Candado", g, (x, y, z))
    box(c, (0, -0.02, -0.38), (0.56, 0.16, 0.42), CIAN, 0.06)
    box(c, (0, -0.103, -0.38), (0.44, 0.014, 0.3), co, 0.006)
    for dz in (-0.21, -0.55):
        box(c, (0, -0.02, dz), (0.575, 0.17, 0.03), NOCHE_2, 0.01)
    cyl(c, (0, -0.115, -0.35), 0.06, 0.014, ink, 0.004, FRONT, n=24)
    box(c, (0, -0.115, -0.43), (0.036, 0.014, 0.12), ink, 0.005)
    a = group("Arco", c, (0.17, 0, -0.16))
    ring(a, (-0.17, 0, 0.0), 0.17, 0.042, brass(rims), a0=0, a1=pi, rot=FRONT)
    for dx in (0, -0.34):
        cyl(a, (dx, 0, -0.04), 0.042, 0.1, brass(rims), 0.008, n=20)
    graba(c, "rotation_euler", lambda f: (0, deg(MECE(f)), 0))
    graba(a, "rotation_euler", lambda f: (0, deg(34 * ARCO(f)), 0))
    graba(a, "location", lambda f: (0.17, 0, -0.16 + 0.03 * ARCO(f)))


def hacer_mesa(esc):
    """Mesa de escucha ámbar tostado con el atril por el que sale la tira. Devuelve el atril."""
    box(esc, (-0.03, -1.7, (S + MESA) / 2), (3.3, 0.8, MESA - S - 0.02), TOSTADO, 0.03)
    box(esc, (-0.03, -1.7, MESA), (3.46, 0.92, 0.06), TOSTADO_2, 0.022)
    for x in (-1.13, -0.03, 1.07):
        box(esc, (x, -2.105, 0.53), (0.98, 0.02, 0.22), TOSTADO_2, 0.01)
        cyl(esc, (x, -2.13, 0.53), 0.035, 0.05, brass(), 0.01, FRONT, n=20)
    box(esc, (-0.03, -1.7, S + 0.02), (3.36, 0.86, 0.05), TOSTADO_3, 0.015)
    box(esc, (0.18, -1.46, 0.95), (1.9, 0.2, 0.42), TOSTADO_3, 0.03)
    a = group("Atril", esc, ATRIL, (deg(ATRIL_G), 0, 0))
    box(a, (0.18, 0.02, 0), (2.08, 0.05, 0.92), TOSTADO, 0.02)
    box(a, (0.2, -0.012, 0), (1.98, 0.02, 0.8), NOCHE_2, 0.008)
    for z in (-0.44, 0.44):
        box(a, (0.18, -0.03, z), (2.08, 0.07, 0.045), brass(), 0.014)
    return a


def hacer_grabadora(esc, a):
    """Grabadora de carretes, con la ranura de latón en el atril. Tiembla mientras trabaja."""
    g = group("Grabadora", esc, (*GRABADORA, MESA + 0.03))
    box(g, (0, 0, 0.36), (0.88, 0.74, 0.7), NOCHE_2, 0.05)
    box(g, (0, -0.375, 0.37), (0.8, 0.025, 0.6), ACERO, 0.012)
    for s in (-1, 1):
        r = group("Carrete", g, (s * 0.2, -0.41, 0.46))
        cyl(r, Z, 0.175, 0.03, MARFIL, 0.01, FRONT, n=48)
        cyl(r, (0, -0.012, 0), 0.06, 0.04, brass(), 0.01, FRONT, n=24)
        for k in range(3):
            c, d = cos(2 * pi * k / 3 + 0.5), sin(2 * pi * k / 3 + 0.5)
            cyl(r, (0.112 * c, -0.012, 0.112 * d), 0.038, 0.02, NOCHE_3, 0.004, FRONT, n=20)
        graba(r, "rotation_euler", lambda f: (0, deg(carrete(f)), 0))
    line(g, [(-0.2, -0.4, 0.285), (-0.12, -0.4, 0.2), (0.12, -0.4, 0.2), (0.2, -0.4, 0.285)], 0.012, TOSTADO_3)
    for k, color in enumerate((AMBAR, ACERO_3, ACERO_3)):
        box(g, (-0.22 + 0.13 * k, -0.4, 0.13), (0.09, 0.04, 0.06), color, 0.012)
    cyl(g, (0.25, -0.395, 0.13), 0.055, 0.03, brass(), 0.008, FRONT, n=24)
    line(g, [(-0.28, 0.1, 0.7), (-0.24, 0.1, 0.78), (0.24, 0.1, 0.78), (0.28, 0.1, 0.7)], 0.028, ACERO_3)
    graba(g, "rotation_euler", lambda f: (0, deg(TEMBLOR(f)), 0))
    box(a, (RANURA - 0.02, -0.06, 0), (0.09, 0.1, 0.92), brass(), 0.02)
    # Piloto de grabación: apagado y encendido.
    ball(g, (0.36, -0.37, 0.66), 0.045, ACERO_3, n=18)
    luz = group("Grabando", g, (0.36, -0.37, 0.66))
    ball(luz, Z, 0.055, lit(amber, 2.0), n=18)
    visible(luz, *((a + 1, b - 1) for a, b in GIROS))


def hacer_tira(a, sale, alto, z, canto, rayones=False):
    """Tira de papel que asoma por la ranura; sus marcas viajan con la punta y solo se ven cuando ya han salido."""
    ve = group("Tira", a, (RANURA, -0.035, z))
    p = group("Papel", ve)
    box(p, (LARGO / 2, 0, 0), (LARGO, 0.014, alto), MARFIL, 0.004)
    box(p, (LARGO / 2, -0.006, alto / 2 - 0.032), (LARGO, 0.016, 0.055), canto, 0.004)
    graba(p, "scale", lambda f: (max(0.001, sale(f) / LARGO), 1, 1) if sale(f) else (HIDE,) * 3)
    r = 0.13 if alto > 0.5 else 0.108
    for i in range(5):
        x = 0.36 + 0.315 * i
        if rayones:
            c = ((-0.13, -0.1), (-0.07, 0.15), (-0.03, -0.14), (0.03, 0.1), (0.06, -0.12), (0.13, 0.13))
            m, talla = line(ve, [(px if i % 2 else -px, 0, pz) for px, pz in c], 0.026, GRIS), (1, 1, 1)
        else:
            talla = (r, 0.06, r)
            m = ball(ve, Z, talla, lit(AMBAR, 0.5), n=28)
        graba(m, "location", lambda f, x=x: (x - LARGO + sale(f), -0.02, -0.03))
        # La marca se esconde a la vez que su sitio: nunca flota sobre la ranura.
        graba(m, "scale", lambda f, x=x: talla if x - LARGO + sale(f) > 0.14 else (HIDE,) * 3)


def hacer_lupa(esc):
    """Brazo de dos tramos con sus rótulas y la lupa sin cristal: aro de latón, forro oscuro y dos brillos."""
    x, y, z = HOMBRO
    cyl(esc, (x, y, MESA + 0.06), 0.2, 0.08, NOCHE_2, 0.022, n=44)
    cyl(esc, (x, y, (MESA + z) / 2), 0.065, z - MESA, ACERO_2, 0.014, n=24)
    ball(esc, HOMBRO, 0.1, brass(), n=28)
    for nombre, largo, tramo in (("Brazo", L1, lambda f: (HOMBRO, brazo(f)[0])), ("Antebrazo", L2, brazo)):
        t = group(nombre, esc)
        for s in (-1, 1):
            cyl(t, (0, s * 0.045, -largo / 2), 0.03, largo, ACERO, 0.006, n=16)
        box(t, (0, 0, -largo * 0.5), (0.09, 0.14, 0.12), NOCHE, 0.02)
        if nombre == "Antebrazo":
            ball(t, Z, 0.095, brass(), n=28)
        graba(t, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(t, "rotation_euler", lambda f, tramo=tramo: apunta(tuple(q - p for p, q in zip(*tramo(f)))))
    g = group("Lupa", esc)
    ring(g, Z, LENTE, 0.062, brass(), rot=FRONT)
    ring(g, (0, -0.02, 0), LENTE - 0.055, 0.024, NOCHE_3, rot=FRONT)
    for r, a0, a1 in ((LENTE - 0.115, 1.85, 2.75), (LENTE - 0.17, 2.1, 2.5)):
        ring(g, Z, r, 0.014, lit(PORCELANA, 0.8), a0=a0, a1=a1, rot=FRONT)
    ex, _, ez = ENGANCHE
    line(g, [(ex * 0.76, 0, ez * 0.76), ENGANCHE], 0.055, brass(rims))
    ball(g, ENGANCHE, 0.09, brass(), n=28)
    graba(g, "location", LUPA)
    graba(g, "rotation_euler", giro_lupa)


def hacer_contexto(esc):
    """Taburete con unos auriculares, una taza y una planta baja."""
    t = group("Taburete", esc, (-2.28, -1.2, S), (0, 0, deg(20)))
    cyl(t, (0, 0, 0.42), 0.27, 0.08, TOSTADO_2, 0.025, n=44)
    cyl(t, (0, 0, 0.2), 0.05, 0.4, ACERO_3, 0.01, n=20)
    cyl(t, (0, 0, 0.025), 0.21, 0.05, ACERO_3, 0.016, n=40)
    ring(t, (0, 0, 0.56), 0.19, 0.03, NOCHE_2, a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(t, (s * 0.19, 0, 0.56), 0.1, 0.08, MARFIL, 0.025, (0, pi / 2, 0), n=32)
        cyl(t, (s * 0.145, 0, 0.56), 0.08, 0.05, NOCHE_2, 0.015, (0, pi / 2, 0), n=28)
    c = group("Taza", esc, (1.52, -1.86, MESA + 0.03))
    cyl(c, (0, 0, 0.1), 0.075, 0.2, PORCELANA, 0.018, n=30, top=0.09)
    cyl(c, (0, 0, 0.195), 0.074, 0.014, NOGAL_3, 0.004, n=26)
    ring(c, (0.11, 0, 0.1), 0.05, 0.016, PORCELANA, rot=FRONT)
    p = group("Planta", esc, (2.62, -0.98, S))
    cyl(p, (0, 0, 0.11), 0.12, 0.22, MARFIL_2, 0.02, n=32, top=0.16)
    for k, (giro, incl) in enumerate(((0, 20), (75, 38), (145, 26), (215, 40), (290, 30))):
        h = group("Hoja", p, (0, 0, 0.2), (0, deg(incl), deg(giro)))
        ball(h, (0, 0, 0.17), (0.035, 0.085, 0.19), HOJA if k % 2 else HOJA_2, n=16)


# Montaje ---------------------------------------------------------------------------------------------


def en_carro(esc, nombre, x, z, tramos, hace):
    """Algo que rueda por la canaleta. `x` y `z` dan el sitio en cada pose. Devuelve lo que rueda."""
    ve = group(nombre + " a la vista", esc)
    g = group(nombre, ve, (APP, CY, FONDO))
    hace(g)
    graba(g, "location", lambda f: (x(f), CY, FONDO + z(f)))
    graba(g, "rotation_euler", lambda f: (0, deg(vuelco(x)(f)), 0))
    visible(ve, *tramos)
    return g


def hacer_viaje_de_peticion(g):
    carro(g, 0.62)
    hacer_peticion(group("Tarjeta con candado", g, (0, 0, PIE - FONDO), (deg(-10), 0, 0)))


def hacer_capsula(g):
    """Cápsula de acero lisa: lo que lleva dentro no se ve."""
    cyl(g, (0, 0, 0.17), 0.165, 0.5, ACERO, 0.03, (0, pi / 2, 0), n=40)
    for s in (-1, 1):
        ball(g, (s * 0.25, 0, 0.17), (0.17, 0.165, 0.165), ACERO, n=32)
        cyl(g, (s * 0.2, 0, 0.17), 0.172, 0.035, ACERO_3, 0.01, (0, pi / 2, 0), n=40)


def anima_viajeros(esc, mira):
    en_carro(esc, "Tarjeta rosa", ROSA_X, ROSA_Z, ((1, 66), (105, 166)), hacer_tarjeta)
    en_carro(esc, "Tarjeta violeta", VIOLETA_X, VIOLETA_Z, ((35, 66),), lambda g: hacer_tarjeta(g, True))
    tramos = (67, 78), (105, 113), (117, 138)
    p = en_carro(esc, "Petición", PETICION_X, lambda f: 0.0, tramos, hacer_viaje_de_peticion)
    ve = group("Aspa a la vista", p, (0.27, -0.14, 1.1))
    k = group("Aspa", ve, Z, (0, 0, mira))
    disco(k, False, 0.28)
    graba(k, "scale", lambda f: (ASPA_K(f),) * 3)
    visible(ve, (117, 138))
    en_carro(esc, "Cápsula", CAPSULA_X, CAPSULA_Z, ((67, 100),), hacer_capsula)
    # La petición rechazada, caída contra el pie del directorio: solo en `sigue`.
    ve = group("Rechazada a la vista", esc)
    c = group("Rechazada", ve, (2.02, -0.62, S + 0.02), (deg(-24), deg(9), deg(6)))
    hacer_peticion(c)
    disco(group("Aspa", c, (0.17, -0.14, 0.56)), False, 0.27)
    visible(ve, tuple(ACCIONES["sigue"]))


def anima_visto(esc, mira):
    """El visto menta engañoso sale por la ventana de la aplicación, con un muelle detrás."""
    ve = group("Visto a la vista", esc)
    g = group("Visto", ve, (APP, 0.2, 1.82))
    r = group("Visto que se mece", g, Z, (0, 0, mira))
    disco(r, True, 0.42)
    for i in range(4):
        ring(g, (0, 0.08 + 0.09 * i, 0), 0.1, 0.018, brass(rims), rot=FRONT)
    graba(g, "location", lambda f: (APP, VISTO_Y(f), 1.82))
    graba(g, "scale", lambda f: (VISTO_K(f),) * 3)
    graba(r, "rotation_euler", lambda f: (0, deg(VISTO_G(f)), mira))
    visible(ve, (161, FIN))


def build(parent, cfg):
    mira = deg(cfg.get("angle", CAMERA[2]))
    base(parent, 3.1)
    esc = group("Canaleta y mesa de escucha", parent)
    canal = hacer_canaleta(esc)
    hacer_tapas(canal)
    hacer_candado(canal)
    hacer_aplicacion(esc)
    hacer_compuerta(esc)
    hacer_directorio(esc)
    anima_viajeros(esc, mira)
    anima_visto(esc, mira)
    atril = hacer_mesa(esc)
    hacer_grabadora(esc, atril)
    hacer_tira(atril, TIRA_ROSA, 0.6, 0.0, ROSA)
    hacer_tira(atril, TIRA_1, 0.375, 0.195, ROSA)
    hacer_tira(atril, TIRA_2, 0.375, -0.195, VIOLETA)
    hacer_tira(atril, TIRA_GRIS, 0.6, 0.0, ACERO_3, True)
    hacer_lupa(esc)
    hacer_contexto(esc)
    return dict(ACCIONES)
