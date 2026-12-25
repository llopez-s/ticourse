"""La oficina de los talonarios: cualquiera rellena impresos, pero el modelo y los números los lleva una persona.

A la izquierda, dos empleados en una mesa larga de caoba. A la derecha, sobre una tarima, el escritorio de la
encargada (traje verde oscuro, pelo blanco), el impreso modelo en un marco enorme y la torre de talonarios. Los
impresos de la mesa son el modelo en pequeño: mismo encabezado, mismas casillas. Los números son muescas.

- `rellena`: los dos escriben a la vez, sellan su impreso y lo echan a la bandeja.
- `modelo`: un empleado va a tocar el modelo; caen una barra y un candado. La encargada abre con su llave y lanza una
  casilla ámbar que encaja en el modelo; los impresos de la mesa ganan la misma casilla.
- `reparte`: la encargada lanza un talonario a cada puesto y la torre baja dos pisos.
- `arranca`: (corte) la encargada no está y su lámpara está apagada. Un empleado arranca una hoja de su talonario, la
  pega en una ficha nueva y se enciende un piloto menta. El modelo sigue cerrado.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  rellena   1 los dos escriben                                                                  reposo 10-11
           12 dejan la pluma, alzan el impreso y lo sellan (golpes en 19 y 20)                  reposo 21-22
           23 lo echan a la bandeja (caen en 27 y 28)                                           reposo 30-32
  modelo   33 un empleado va hasta el modelo y alarga la mano                                   reposo 42-43
           44 caen la barra (48) y el candado (49); él salta atrás; ella mete la llave          reposo 53-54
           55 gira la llave, sube la barra, encaja la casilla (62) y aparece en los impresos    reposo 64-66
  reparte  67 ella vuelve a la torre y alza el primer talonario; él vuelve a su sitio           reposo 73-74
           75 lo lanza al puesto cercano (cae en 81) y alza el segundo                          reposo 85-86
           87 lo lanza al otro puesto (cae en 93)                                               reposo 97-100
  arranca 101 (corte) abre su talonario                                                         reposo 109-110
          111 tira y arranca una hoja (113), y la enseña                                        reposo 119-121
          122 la pega en la ficha (126), se enciende el piloto (127) y lo celebran              reposo 131-134

La escena está girada `ESC` grados: la cámara ve la tarima un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cae, golpe, sacude, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, candado
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.0, 1.2, 18, 22)
ACCIONES = dict(rellena=[1, 32], modelo=[33, 66], reparte=[67, 100], arranca=[101, 134])
# Los sellos en alto, el candado en el aire, la casilla al vuelo, los dos talonarios en lo alto y la hoja arrancada.
EXTREMOS = [17, 25, 45, 60, 78, 90, 116]
LATE_ANCHORS = {"candado": 52, "modelo": 63, "talon": 85, "reparte": 97, "arranca": 128}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "impreso": (0.3408, 0.9232, 2.23),  # el sello y las primeras casillas del modelo (siempre)
    "candado": (1.0011, 0.72, 1.31),  # el candado puesto (52-134)
    "torre": (2.2482, -0.2249, 1.64),  # frente de la torre (siempre)
    "talon": (-0.8392, -0.7344, 1.2069),  # talonario del puesto de la derecha (85-134)
    "mesa": (-0.7911, -0.9977, 0.83),  # frente de la mesa (siempre)
    "rellena": (-1.5735, -0.6596, 1.13),  # bandeja; en `arranca` queda detrás de la ficha
    "modelo": (0.2438, 0.8846, 1.37),  # la casilla nueva (63-134)
    "reparte": (-2.1925, -0.7554, 1.2311),  # talonario del puesto de la izquierda (97-134)
    "arranca": (-1.5376, -0.8974, 1.993),  # piloto de la ficha nueva (127-134)
    "foco": (1.2041, 0.005, 1.1),  # esquina del escritorio, entre el modelo y la torre
}

S = 0.35  # suelo: la tapa de la peana
TARIMA = 0.65  # suelo de la encargada
FIN = ACCIONES["arranca"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 5

CAOBA, CAOBA_2, CAOBA_3 = "#8a3d24", "#6a2b1a", "#a9583a"
CREMA, MARFIL = "#f7edd3", "#fbf5e4"
VERDE, VERDE_2, VERDE_3 = "#1f8a5f", "#17513d", "#0f3529"
VERDE_LUZ = "#6fe0a4"
BLANCO, GRIS = "#eef0ec", "#5b6470"
PIEL_A, PIEL_B, PIEL_E = "#d99a6c", "#8f5a3c", "#e6b18d"

# Mesa: centro, medidas y altura; puestos de los dos empleados y bandeja.
MESA, MESA_X, MESA_Y, MESA_Z = (-1.625, -0.55), 2.25, 0.75, 0.99
PUESTO = dict(a=-2.25, b=-1.0)
PAPEL_Y, PAPEL_Z, PAPEL = -0.53, 1.085, 0.38  # centro y escala del impreso de la mesa, igual que el modelo
LLANO, ALZADO = 14.0, 42.0  # inclinación del tablero y del impreso alzado
BANDEJA = (-1.625, -0.5, 1.05)
# Tarima, modelo (centro de la hoja), escritorio y torre.
MARCO = (0.42, 0.95, 1.93)
FILA_NUEVA, BARRA_Z = -0.56, -0.31
CIERRE = (0.64, -0.22, -0.78)  # base del candado, desde el centro del modelo
CANDADO = 0.5
ESCRITORIO, ESCRITORIO_Z = (1.78, -0.2), 1.25
TORRE, PISO, PISOS = (2.22, -0.22), 0.13, 7
# Ficha de persona de `arranca`.
FICHA, FICHA_ALTO, FICHA_TALLA = (-1.61, -0.76, MESA_Z), 0.8, 1.18
HOMBRO, BRAZO, ESCALA = (0.24, -0.02, 0.86), 0.43, 1.1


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


def vuela(tramo, desde, hasta, altura):
    """El recorrido de `lanza` como función de la pose, para que las manos puedan seguirlo."""
    valores = dict(valores_lanza(*tramo, desde, hasta, altura))
    return lambda f: desde if f < tramo[0] else hasta if f > tramo[1] else valores[f]


def en_hoja(centro, inclina, u, v, n=0.0):
    """Un punto de una hoja inclinada `inclina` grados hacia la cámara: `u` a la derecha, `v` hacia arriba de la hoja
    y `n` por encima de ella."""
    c, s = cos(deg(inclina)), sin(deg(inclina))
    return centro[0] + u, centro[1] + v * c - n * s, centro[2] + v * s + n * c


# Los impresos que se sellan: del tablero al aire y a la bandeja. El de la derecha va una pose por detrás.
RETRASO = dict(a=0, b=1)


def impreso_en(q, f):
    """(centro, inclinación) del impreso que rellena el empleado `q`."""
    x, r = PUESTO[q], RETRASO[q]
    mesa, alto = (x, PAPEL_Y, PAPEL_Z + 0.012), (x, PAPEL_Y + 0.02, PAPEL_Z + 0.26)
    atras = (x + (-0.09 if q == "a" else 0.09), PAPEL_Y + 0.04, PAPEL_Z + 0.36)
    posa = (BANDEJA[0], BANDEJA[1], BANDEJA[2] + 0.045 + 0.022 * r)
    if f <= 23 + r:
        p = pista((13 + r, mesa), (16 + r, suma(alto, (0, 0, 0.05))), (18 + r, alto),
                  (19 + r, suma(alto, (0, 0, -0.06))), (21, alto), (22, alto), (23 + r, atras))(f)
    else:
        p = vuela((23 + r, 27 + r), atras, posa, 0.42)(f)
    return p, pista((13 + r, LLANO), (18 + r, ALZADO), (23 + r, ALZADO), (27 + r, LLANO))(f)


def sello_en(q, f):
    """(base, inclinación) del sello de `q`: de la mesa al impreso y vuelta."""
    lado, r = (-1 if q == "a" else 1), RETRASO[q]
    casa = (PUESTO[q] + lado * 0.385, -0.33, MESA_Z)
    marca = en_hoja(*impreso_en(q, 19 + r), 0.33 * PAPEL, 0.52 * PAPEL, 0.012)
    pega = en_hoja(*impreso_en(q, 21), 0.33 * PAPEL, 0.52 * PAPEL, 0.17)
    alto = suma(marca, (lado * 0.06, -0.03, 0.27))
    p = pista((14 + r, casa), (17 + r, alto), (19 + r, marca), (21, pega), (22, pega), (26, casa))(f)
    return p, pista((14 + r, 0.0), (17 + r, 24.0), (19 + r, ALZADO), (22, ALZADO), (26, 0.0))(f)


def tintero(q):
    return PUESTO[q] + (-1 if q == "a" else 1) * 0.385, -0.66, MESA_Z + 0.1


def pluma_en(q, f):
    """Punta de la pluma: corre por los renglones y vuelve al tintero."""
    hoja, r = ((PUESTO[q], PAPEL_Y, PAPEL_Z + 0.012), LLANO), RETRASO[q]
    trazo = [(1, 0.0, 0.3), (3, 0.3, 0.33), (4, 0.0, 0.05), (6, 0.32, 0.08), (7, 0.0, -0.19), (9, 0.3, -0.16),
             (10, 0.32, -0.1), (11, 0.32, -0.1)]
    puntos_ = [(f0, en_hoja(*hoja, u * PAPEL, v * PAPEL, 0.02)) for f0, u, v in trazo]
    return pista(*puntos_, (12 + r, suma(tintero(q), (0, 0, 0.2))), (14 + r, tintero(q)))(f)


# Los dos talonarios que se reparten: de la torre a las manos de la encargada y de ahí al puesto.
ENCIMA = dict(b=((69, 72), (76, 81)), a=((80, 84), (88, 93)))  # (de la torre a lo alto, vuelo)
EN_ALTO, ATRAS = (1.6, 0.2, 2.24), (1.74, 0.32, 2.2)
PUESTO_Z = PAPEL_Z + 0.02


def talonario_en(q, f):
    """(centro de su base, inclinación) del talonario de `q`."""
    (toma, arriba), (sale, llega) = ENCIMA[q]
    piso = (*TORRE, ESCRITORIO_Z + (PISOS - (1 if q == "b" else 2)) * PISO)
    sitio = (PUESTO[q], PAPEL_Y, PUESTO_Z)
    if f <= sale:
        p = pista((toma, piso), (toma + 1, suma(piso, (-0.05, 0.02, 0.12))), (arriba, EN_ALTO), (sale - 2, EN_ALTO),
                  (sale, ATRAS))(f)
    else:
        p = vuela((sale, llega), ATRAS, sitio, 0.75 if q == "b" else 0.7)(f)
    return p, pista((sale, 0.0), (sale + 3, -24.0), (llega, LLANO))(f)


# La hoja que se arranca, y la tapa del talonario de la derecha.
abre = pista((101, 0.0), (103, 0.0), (107, 112.0), (109, 104.0))
agarre = pista((113, -0.17), (116, 0.1), (121, 0.1), (125, 0.14))
TAL_X, TAL_Y, TAL_Z = 0.5, 0.38, 0.13


def en_talonario(u, v, n):
    return en_hoja(*talonario_en("b", FIN), u, v, n)


def tapa_en(f):
    """Borde de la tapa que levanta la mano."""
    a = deg(abre(f))
    return en_talonario(-0.12, TAL_Y / 2 - TAL_Y * cos(a), TAL_Z + 0.02 + TAL_Y * sin(a))


def hoja_en(f):
    """(centro, inclinación) de la hoja del talonario: pegada al bloque, arrancada, en alto y en la ficha."""
    pegada = en_talonario(0, 0, TAL_Z + 0.004)
    tira = en_talonario(0, 0.03, TAL_Z + 0.05)
    alta, pega = (-1.36, -0.32, 1.92), (FICHA[0], FICHA[1] - 0.05, FICHA[2] + 0.215 * FICHA_TALLA)
    antes = suma(pega, (0.14, -0.1, 0.34))
    p = pista((112, pegada), (113, tira), (116, suma(alta, (0.05, 0, 0.12))), (119, alta), (121, alta), (123, antes),
              (126, pega))(f)
    return p, pista((112, LLANO), (113, 26.0), (116, 82.0), (119, 74.0), (121, 74.0), (126, 90.0))(f)


def coge_hoja(f):
    return en_hoja(*hoja_en(f), agarre(f), -0.02, 0.01)


# La casilla nueva y la llave.
def casilla_en(f):
    """(centro, giro en x) de la casilla, desde el centro del modelo: en el escritorio, en la mano y encajada."""
    centro = tuple(-v for v in MARCO)
    mesa, mano_ = suma((1.62, -0.3, ESCRITORIO_Z + 0.03), centro), suma((1.5, 0.05, 1.9), centro)
    if f <= 58:
        p = pista((55, mesa), (58, mano_))(f)
    else:
        p = vuela((58, 62), mano_, (0, -0.075, FILA_NUEVA), 0.3)(f)
    return p, pista((55, -90.0), (58, 0.0))(f)


def coge_casilla(f):
    return suma(suma(MARCO, casilla_en(f)[0]), (0.1, 0.05, -0.05))


CERRADURA = suma(suma(MARCO, CIERRE), (0, -0.2 * CANDADO, 0.48 * CANDADO))


def llave_en(f):
    """Punta de la llave: del cinturón de la encargada a la cerradura y vuelta."""
    cinto = a_la_escena(GENTE["e"], (-0.16, -0.25, 0.62), f)
    return mezcla(cinto, CERRADURA, pista((46, 0.0), (52, 1.0), (58, 1.0), (62, 0.0))(f))


def coge_llave(f):
    return suma(llave_en(f), (0.02, -0.25, 0))


# Personas --------------------------------------------------------------------------------------------
# Cada mano va a un punto del cuerpo («c», sin escalar) o de la escena («e», que puede depender de la pose). El brazo
# apunta hacia él y se estira lo justo. Mano -1: a la izquierda de la pantalla si la persona mira a la cámara.


def fijo(f, *p):
    return f, "c", p


def sigue(f, p):
    return f, "e", p


def ase(q, lado):
    """El borde del impreso que sujeta la mano libre."""
    return lambda f: en_hoja(*impreso_en(q, f), lado * 0.5 * PAPEL, 0.2 * PAPEL, -0.01)


def mango(q):
    return lambda f: en_hoja(*sello_en(q, f), 0, 0, 0.25)


def carga(q, lado):
    """Un canto del talonario, con las dos manos."""
    return lambda f: suma(talonario_en(q, f)[0], (lado * 0.24, 0.02, 0.05))


def escribe(q, lado):
    """Manos de un empleado en `rellena`: la de escribir (`lado`) y la que sujeta el impreso."""
    r, m = RETRASO[q], -lado

    def pluma(f):
        return suma(pluma_en(q, f), (lado * 0.03, 0.03, 0.1))
    return ([sigue(1, pluma), sigue(14 + r, pluma), sigue(15 + r, mango(q)), sigue(25, mango(q)),
             fijo(28, lado * 0.3, -0.3, CALMA)],
            [sigue(1, ase(q, m)), sigue(24 + r, ase(q, m)), fijo(27 + r, m * 0.34, -0.4, 0.72),
             fijo(30, m * 0.3, -0.3, CALMA)])


def susto(f, lado):
    """Las manos saltan y vuelven a la mesa."""
    calma = lado * 0.3, -0.3, CALMA
    return [fijo(f, *calma), fijo(f + 2, lado * 0.44, -0.24, 1.12), fijo(f + 4, *calma)]


CALMA = 0.62  # altura de las manos apoyadas en la mesa
TOCA = (-0.1, 0.86, 1.72)  # el papel del modelo, justo por delante
CASA_B, ANTE, SALTA = (PUESTO["b"], 0.05), (-0.62, 0.5), (-0.8, 0.42)
CASA_E, JUNTO, TOMA = (1.6, 0.3), (1.58, 0.44), (1.74, 0.24)
ESCRIBE_A, SUJETA_A = escribe("a", -1)
ESCRIBE_B, SUJETA_B = escribe("b", 1)
GENTE = dict(
    a=dict(
        suelo=S, anda=(),
        sitio=pista((1, (PUESTO["a"], 0.05))),
        rumbo=pista((1, 0), (36, 0), (41, 14), (66, 14), (70, 8), (100, 8), (101, 12)),
        inclina=pista((1, 12), (11, 12), (17, 0), (19, 12), (21, 6), (22, 6), (27, 12), (30, 4), (93, 4), (95, -8),
                      (97, 3), (112, 3), (116, -3), (122, -3), (126, 3)),
        sube=pista((92, 0.0), (93, 0.0), (95, 0.08), (97, 0.0), (126, 0.0), (127, 0.0), (129, 0.08), (131, 0.0)),
        cabeza=pista((1, (16, 0, 0)), (3, (18, 0, 10)), (4, (16, 0, -4)), (6, (18, 0, 10)), (7, (16, 0, -4)),
                     (10, (14, 0, 6)), (11, (14, 0, 6)), (14, (-4, 0, 0)), (17, (-8, 0, 0)), (19, (16, 0, 0)),
                     (21, (10, 0, 0)), (22, (10, 0, 0)), (27, (8, 0, 18)), (32, (8, 0, 18)), (36, (0, 0, 40)),
                     (47, (0, 0, 40)), (49, (-10, 0, 40)), (53, (0, 0, 40)), (61, (0, 0, 40)), (63, (14, 0, 0)),
                     (66, (14, 0, 0)), (70, (-8, 0, 40)), (75, (-8, 0, 40)), (81, (10, 0, 34)), (84, (-8, 0, 38)),
                     (86, (-8, 0, 38)), (90, (-22, 0, 20)), (93, (18, 0, 0)), (97, (14, 0, 0)), (100, (14, 0, 0)),
                     (101, (4, 0, 24)), (112, (4, 0, 24)), (115, (-12, 0, 30)), (121, (-12, 0, 30)), (126, (8, 0, 24)),
                     (129, (-10, 0, 22)), (131, (0, 0, 22))),
        manos={-1: ESCRIBE_A + susto(93, -1) + [fijo(127, -0.3, -0.3, CALMA), fijo(130, -0.46, -0.16, 1.22),
                                                fijo(131, -0.45, -0.16, 1.18)],
               1: SUJETA_A + susto(93, 1) + [fijo(127, 0.3, -0.3, CALMA), fijo(130, 0.46, -0.16, 1.22),
                                             fijo(131, 0.45, -0.16, 1.18)]}),
    b=dict(
        suelo=S, anda=((34, 40), (67, 73)),
        sitio=pista((33, CASA_B), (34, (PUESTO["b"] - 0.03, 0.05)), (40, ANTE), (47, ANTE), (50, SALTA), (67, SALTA),
                    (73, CASA_B), (112, CASA_B), (114, (-0.98, 0.1)), (121, (-0.98, 0.1)), (125, (-1.1, 0.05))),
        rumbo=pista((33, 0), (34, -8), (37, 100), (47, 100), (50, 85), (67, 85), (69, -40), (71, -30), (73, 0),
                    (121, 0), (125, -24), (128, -24), (131, -8)),
        inclina=pista((1, 12), (11, 12), (18, 0), (20, 12), (21, 9), (22, 9), (28, 12), (30, 4), (33, 4), (34, 0),
                      (38, 6), (47, 6), (49, -10), (53, 0), (80, 0), (81, 4), (83, -8), (84, 0), (100, 0), (101, 8),
                      (110, 8),
                      (111, 13), (112, 13), (114, -11), (119, -4), (121, -4), (125, 15), (127, 15), (131, 0)),
        sube=pista((47, 0.0), (49, 0.1), (51, 0.0), (80, 0.0), (81, 0.0), (83, 0.08), (84, 0.0), (127, 0.0),
                   (128, 0.0), (130, 0.09), (131, 0.0)),
        cabeza=pista((1, (16, 0, 0)), (3, (18, 0, 6)), (4, (16, 0, -8)), (6, (18, 0, 6)), (7, (16, 0, -8)),
                     (10, (14, 0, 4)), (11, (14, 0, 4)), (15, (-4, 0, 0)), (18, (-8, 0, 0)), (20, (16, 0, 0)),
                     (21, (12, 0, 0)), (22, (12, 0, 0)), (28, (8, 0, -18)), (32, (8, 0, -18)), (36, (-8, 0, 0)),
                     (42, (-8, 0, 12)), (47, (-8, 0, 12)), (49, (-18, 0, -10)), (53, (-4, 0, 0)), (61, (-4, 0, 0)),
                     (63, (4, 10, 0)), (67, (4, 10, 0)), (70, (0, 0, 0)), (72, (-10, 0, 35)), (74, (-10, 0, 35)),
                     (78, (-22, 0, 25)), (81, (18, 0, 0)), (84, (12, 0, 0)), (86, (12, 0, 0)), (89, (-14, 0, -10)),
                     (93, (6, 0, -34)), (97, (4, 0, -30)), (100, (4, 0, -30)), (101, (12, 0, 0)), (107, (4, 0, 0)),
                     (109, (12, 0, 0)), (110, (12, 0, 0)), (113, (16, 0, 0)), (116, (-20, 0, -4)), (119, (-14, 0, -4)),
                     (121, (-14, 0, -4)), (126, (14, 0, -6)), (130, (-12, 0, 0)), (131, (-6, 0, 0))),
        manos={1: ESCRIBE_B + [fijo(33, 0.3, -0.3, CALMA), fijo(35, 0.3, -0.12, 0.47), fijo(74, 0.3, -0.12, 0.47),
                               fijo(77, 0.3, -0.3, CALMA)] + susto(80, 1) +
               [fijo(100, 0.3, -0.3, CALMA), fijo(101, 0.3, -0.36, 0.7), fijo(110, 0.3, -0.36, 0.7),
                fijo(114, 0.4, -0.24, 0.76), fijo(121, 0.4, -0.24, 0.76), fijo(126, 0.32, -0.3, 0.62),
                fijo(130, 0.5, -0.12, 1.24), fijo(131, 0.48, -0.12, 1.2)],
               -1: SUJETA_B + [fijo(33, -0.3, -0.3, CALMA), fijo(35, -0.3, -0.12, 0.47), fijo(37, -0.3, -0.12, 0.47),
                               sigue(41, TOCA), sigue(47, TOCA), fijo(49, -0.42, -0.06, 1.2),
                               fijo(53, -0.3, -0.24, 0.72), fijo(66, -0.3, -0.24, 0.72), fijo(69, -0.3, -0.12, 0.47),
                               fijo(74, -0.3, -0.12, 0.47), fijo(77, -0.3, -0.3, CALMA)] + susto(80, -1) +
               [fijo(100, -0.3, -0.3, CALMA), fijo(101, -0.3, -0.36, 0.86), sigue(103, tapa_en), sigue(110, tapa_en),
                sigue(111, coge_hoja), sigue(127, coge_hoja), fijo(131, -0.3, -0.3, CALMA)]}),
    e=dict(
        suelo=TARIMA, anda=((46, 52),), sube=pista((1, 0.0)),
        sitio=pista((46, CASA_E), (52, JUNTO), (67, JUNTO), (69, TOMA), (70, TOMA), (72, CASA_E), (78, CASA_E),
                    (80, TOMA), (81, TOMA), (84, CASA_E)),
        rumbo=pista((1, 0), (43, 0), (47, -50), (52, -72), (57, -72), (60, -60), (67, -60), (69, 46), (70, 46),
                    (72, 6), (74, 6), (76, 26), (78, -44), (80, 46), (81, 46), (84, 6), (86, 6), (88, 26),
                    (90, -46), (93, -30)),
        inclina=pista((1, 0), (46, 0), (52, 6), (55, 6), (57, -5), (60, 12), (64, 0), (67, 0), (68, 6), (70, 0),
                      (72, -3), (74, -3), (76, -10), (78, 14), (81, 4), (84, -3), (86, -3), (88, -10), (90, 14),
                      (93, 2),
                      (96, 0)),
        cabeza=pista((1, (10, 0, 0)), (5, (10, 0, 0)), (10, (2, 0, -28)), (17, (2, 0, -28)), (21, (-6, 8, -28)),
                     (22, (-6, 8, -28)), (26, (8, 0, -20)), (30, (8, 0, -8)), (34, (8, 0, -8)), (38, (0, 0, -40)),
                     (43, (0, 0, -40)), (47, (-6, 0, -20)), (52, (10, 0, 0)), (57, (10, 0, 0)), (61, (-4, 0, 0)),
                     (64, (4, 0, 12)), (67, (4, 0, 12)), (69, (-14, 0, 0)), (72, (-12, 0, -24)), (74, (-12, 0, -24)),
                     (79, (0, 0, -10)), (81, (-14, 0, 0)), (84, (-12, 0, -24)), (86, (-12, 0, -24)), (93, (4, 0, -14)),
                     (97, (0, 0, -10))),
        manos={-1: [fijo(1, -0.3, -0.34, 0.66), fijo(6, -0.3, -0.34, 0.66), fijo(10, -0.26, -0.4, 0.86),
                    fijo(17, -0.26, -0.4, 0.86), fijo(21, -0.3, -0.34, 0.66), fijo(45, -0.3, -0.34, 0.66),
                    sigue(48, coge_llave), sigue(60, coge_llave), fijo(63, -0.3, -0.16, 0.5),
                    fijo(67, -0.3, -0.16, 0.5), sigue(69, carga("b", -1)), sigue(76, carga("b", -1)),
                    fijo(78, -0.32, -0.42, 0.95), sigue(80, carga("a", -1)), sigue(88, carga("a", -1)),
                    fijo(90, -0.32, -0.42, 0.95), fijo(96, -0.44, -0.14, 0.62)],
               1: [fijo(1, 0.3, -0.34, 0.66), fijo(45, 0.3, -0.34, 0.66), fijo(50, 0.3, -0.3, 0.6),
                   fijo(54, 0.3, -0.3, 0.6), sigue(56, coge_casilla), sigue(58, coge_casilla),
                   fijo(60, 0.2, -0.5, 0.96),
                   fijo(64, 0.3, -0.16, 0.5),
                   fijo(67, 0.3, -0.16, 0.5), sigue(69, carga("b", 1)), sigue(76, carga("b", 1)),
                   fijo(78, 0.32, -0.42, 0.95), sigue(80, carga("a", 1)), sigue(88, carga("a", 1)),
                   fijo(90, 0.32, -0.42, 0.95), fijo(96, 0.44, -0.14, 0.62)]}),
)


def marcha(g, f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in g["anda"]:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
    return 0.0, 0.0


def altura(g, f):
    return g["suelo"] + g["sube"](f) + marcha(g, f)[1]


def al_cuerpo(g, p, f):
    x, y = g["sitio"](f)
    dx, dy = gira((p[0] - x, p[1] - y), -g["rumbo"](f))
    dy, dz = gira((dy, p[2] - altura(g, f)), -g["inclina"](f))
    return dx / ESCALA, dy / ESCALA, dz / ESCALA


def a_la_escena(g, p, f):
    x, y = g["sitio"](f)
    dy, dz = gira((p[1] * ESCALA, p[2] * ESCALA), g["inclina"](f))
    dx, dy = gira((p[0] * ESCALA, dy), g["rumbo"](f))
    return x + dx, y + dy, altura(g, f) + dz


def mano(g, lado, f):
    """Dónde está la mano, medido en el cuerpo."""
    def sitio(punto):
        _, tipo, p = punto
        p = p(f) if callable(p) else p
        return al_cuerpo(g, p, f) if tipo == "e" else p
    filas = g["manos"][lado]
    p = sitio(filas[-1])
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
            break
    p = (p[0], p[1] + lado * 0.2 * sin(deg(marcha(g, f)[0]) * 1.6), p[2])
    # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(a - b for a, b in zip(p, hombro))
    falta = max(1, 0.8 * BRAZO / max(hypot(*d), 0.001))
    return tuple(a + b * falta for a, b in zip(hombro, d))


def brazo(g, lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = tuple(a - b for a, b in zip(mano(g, lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    largo = hypot(*d)
    return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        impreso=suma(MARCO, (0, -0.06, 0.3)),
        candado=suma(suma(MARCO, CIERRE), (0, -0.1, 0.16)),
        torre=(TORRE[0], TORRE[1] - 0.2, ESCRITORIO_Z + 3 * PISO),
        talon=en_talonario(0.1, -0.1, TAL_Z),
        mesa=(MESA[0] + 0.75, MESA[1] - MESA_Y / 2, MESA_Z - 0.16),
        rellena=suma(BANDEJA, (0, -0.02, 0.08)),
        modelo=suma(MARCO, (-0.1, -0.09, FILA_NUEVA)),
        reparte=en_hoja(*talonario_en("a", FIN), 0, 0, TAL_Z),
        arranca=(FICHA[0], FICHA[1], FICHA[2] + (FICHA_ALTO + 0.05) * FICHA_TALLA),
        foco=(1.2, -0.1, 1.1),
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


def limites(ob, campo, reposo):
    """El reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def en_x(ob, grados):
    graba(ob, "rotation_euler", lambda f: (deg(grados(f)), 0, 0))


# Piezas ----------------------------------------------------------------------------------------------


def casilla(par, z, color):
    """Una fila del impreso: casilla y renglón."""
    box(par, (-0.36, -0.035, z), (0.2, 0.03, 0.18), color, 0.012)
    box(par, (-0.36, -0.05, z), (0.13, 0.02, 0.11), MARFIL, 0.006)
    box(par, (0.13, -0.032, z), (0.6, 0.02, 0.07), CELESTE, 0.008)


def casilla_nueva(par):
    box(par, Z, (0.98, 0.03, 0.26), CREMA, 0.012)
    casilla(par, 0, lit(amber, 0.7))


def hacer_impreso(par):
    """Hoja de 1.1 x 1.5 de cara a -y, con el origen en el centro. Devuelve el sello verde de la esquina."""
    box(par, Z, (1.1, 0.05, 1.5), MARFIL, 0.02)
    box(par, (-0.17, -0.032, 0.56), (0.56, 0.025, 0.13), CAOBA, 0.01)
    for z in (0.22, 0.0):
        casilla(par, z, CAOBA_2)
    marca = group("Marca del sello", par, (0.33, -0.03, 0.52))
    cyl(marca, Z, 0.15, 0.03, VERDE, 0.008, FRONT, n=40)
    ring(marca, (0, -0.012, 0), 0.19, 0.018, VERDE, rot=FRONT)
    return marca


def hacer_talonario(par, muescas):
    """Talonario con el origen en el centro de su base: bloque de hojas, lomo de latón y muescas en el canto.
    Devuelve la tapa, con el pivote en el borde de atrás."""
    box(par, (0, 0, TAL_Z / 2 - 0.01), (TAL_X - 0.02, TAL_Y - 0.02, TAL_Z - 0.02), CREMA, 0.01)
    box(par, (0, TAL_Y / 2 - 0.02, TAL_Z / 2), (TAL_X + 0.01, 0.05, TAL_Z + 0.004), brass(), 0.012)
    for i, alto in enumerate(muescas):
        box(par, (-0.14 + i * 0.14, -TAL_Y / 2, TAL_Z / 2 - 0.006), (0.06, 0.025, alto), CAOBA_2, 0.006)
    tapa = group("Tapa", par, (0, TAL_Y / 2, TAL_Z - 0.01))
    box(tapa, (0, -TAL_Y / 2, 0.006), (TAL_X, TAL_Y, 0.024), VERDE, 0.009)
    return tapa


def hacer_persona(par, ropa, manga, pelo, piel, detalle):
    """Persona articulada de las proporciones de la serie. Devuelve soporte, cuerpo, piernas, brazos y cabeza."""
    raiz = group("Persona", par)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    piernas, brazos = [], {}
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        piernas.append(p)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, ropa, 0.08, top=0.18)
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink)
    detalle(c, n)
    return raiz, c, piernas, brazos, n


def de_oficina(corbata, visera):
    """Corbata y visera verde de escribiente, o gafas de latón."""
    def pone(c, n):
        box(c, (0, -0.196, 0.74), (0.05, 0.03, 0.24), corbata, 0.012, (deg(-6), 0, 0))
        if visera:
            ring(n, (0, 0.0, 0.25), 0.205, 0.02, VERDE_2)
            cyl(n, (0, -0.13, 0.25), 0.17, 0.02, VERDE, 0.008, (deg(10), 0, 0), n=32)
        else:
            for s in (-1, 1):
                ring(n, (s * 0.078, -0.19, 0.14), 0.052, 0.009, brass(), rot=FRONT)
    return pone


def de_encargada(c, n):
    """Solapas, broche y moño blanco."""
    for s in (-1, 1):
        box(c, (s * 0.06, -0.2, 0.78), (0.05, 0.03, 0.2), VERDE, 0.012, (deg(-6), deg(s * 20), 0))
    cyl(c, (0.12, -0.2, 0.7), 0.03, 0.02, brass(), 0.006, FRONT, n=20)
    cyl(c, (0, 0, 0.5), 0.227, 0.05, VERDE_3, 0.012)
    ball(n, (0, 0.13, 0.38), (0.12, 0.11, 0.1), BLANCO)


def anima_persona(g, partes):
    raiz, cuerpo, piernas, brazos, cabeza = partes
    graba(raiz, "location", lambda f: (*g["sitio"](f), altura(g, f)))
    graba(cuerpo, "rotation_euler", lambda f: (deg(g["inclina"](f)), 0, deg(g["rumbo"](f))))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(g, f)[0] - g["inclina"](f) * 0.6), 0, 0))
    for s, b in brazos.items():
        graba(b, "rotation_euler", lambda f, s=s: brazo(g, s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(g, s, f)[1])
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in g["cabeza"](f)))


def hacer_mesa(escena):
    """La mesa larga con los dos tableros inclinados y la bandeja, que se hunde al recibir."""
    x, y = MESA
    box(escena, (x, y, MESA_Z - 0.035), (MESA_X, MESA_Y, 0.07), CAOBA, 0.02)
    box(escena, (x, y, MESA_Z - 0.082), (MESA_X - 0.04, MESA_Y - 0.04, 0.024), brass(), 0.008)
    box(escena, (x, y - 0.02, MESA_Z - 0.19), (MESA_X - 0.12, MESA_Y - 0.12, 0.2), CAOBA_2, 0.02)
    for i in range(3):
        cx = x + (i - 1) * 0.7
        box(escena, (cx, y - MESA_Y / 2 + 0.035, MESA_Z - 0.19), (0.6, 0.03, 0.14), CAOBA_3, 0.012)
        ball(escena, (cx, y - MESA_Y / 2 + 0.01, MESA_Z - 0.19), 0.028, brass(), n=14)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(escena, (x + sx * (MESA_X / 2 - 0.12), y + sy * (MESA_Y / 2 - 0.1), (S + 0.7) / 2), 0.045, 0.36,
                CAOBA_2, 0.012, n=20, top=0.06)
    for q, px in PUESTO.items():
        t = group("Tablero", escena, (px, PAPEL_Y, PAPEL_Z - 0.03), (deg(LLANO), 0, 0))
        box(t, Z, (0.5, 0.62, 0.03), VERDE_2, 0.012)
        box(t, (0, -0.31, 0.012), (0.5, 0.025, 0.04), brass(), 0.008)
        box(t, (0, 0.2, -0.05), (0.44, 0.05, 0.09), CAOBA_2, 0.01)
        ix, iy, _ = tintero(q)
        cyl(escena, (ix, iy, MESA_Z + 0.045), 0.06, 0.09, ink, 0.015, n=24, top=0.05)
        ring(escena, (ix, iy, MESA_Z + 0.09), 0.04, 0.011, brass())
    b = group("Bandeja", escena, BANDEJA, (deg(LLANO), 0, 0))
    box(b, (0, 0, -0.01), (0.54, 0.64, 0.03), CAOBA_2, 0.01)
    for s in (-1, 1):
        box(b, (s * 0.265, 0, 0.03), (0.026, 0.64, 0.08), CAOBA_3, 0.01)
        box(b, (0, s * 0.31, 0.03), (0.54, 0.026, 0.08), CAOBA_3, 0.01)
    cyl(b, (0, -0.33, 0.03), 0.03, 0.02, brass(), 0.006, FRONT, n=18)
    hunde = pista((26, 0.0), (27, -0.022), (28, -0.03), (30, 0.0))
    graba(b, "location", lambda f: suma(BANDEJA, (0, 0, hunde(f))))


def hacer_tarima(escena):
    """Tarima con escalón, escritorio, butaca y lámpara de pie. Devuelve la pantalla apagada y la encendida."""
    t = group("Tarima", escena, (1.12, 0.25, S))
    box(t, (0, 0, 0.13), (2.74, 1.74, 0.26), CAOBA_2, 0.03)
    box(t, (0, 0, 0.28), (2.78, 1.78, 0.04), CAOBA_3, 0.015)
    box(t, (0, -0.885, 0.13), (2.6, 0.02, 0.035), brass(), 0.008)
    box(t, (-0.86, -1.03, 0.07), (0.78, 0.3, 0.14), CAOBA, 0.025)
    box(t, (0.5, 0.05, 0.302), (1.5, 1.2, 0.016), VERDE_2, 0.006)
    d = group("Escritorio", escena, (*ESCRITORIO, TARIMA))
    alto = ESCRITORIO_Z - TARIMA
    box(d, (0, 0, alto - 0.035), (1.34, 0.6, 0.07), CAOBA, 0.022)
    box(d, (0, 0, (alto - 0.07) / 2), (1.22, 0.5, alto - 0.07), CAOBA_2, 0.02)
    for s in (-1, 1):
        box(d, (s * 0.31, -0.255, 0.27), (0.54, 0.02, 0.4), CAOBA_3, 0.012)
        ring(d, (s * 0.31, -0.275, 0.27), 0.055, 0.012, brass(), rot=FRONT)
        cyl(d, (s * 0.31, -0.268, 0.27), 0.03, 0.02, brass(), 0.006, FRONT, n=18)
        box(d, (s * 0.62, -0.262, 0.27), (0.05, 0.03, 0.5), CAOBA, 0.012)
    b = group("Butaca", escena, (1.7, 0.86, TARIMA))
    box(b, (0, 0.08, 0.78), (0.6, 0.12, 0.96), CAOBA_2, 0.05)
    box(b, (0, 0.01, 0.8), (0.48, 0.06, 0.8), VERDE, 0.03)
    for bx, bz in ((-0.12, 0.98), (0.12, 0.98), (0, 0.8)):
        ball(b, (bx, -0.025, bz), 0.02, brass(), n=10)
    box(b, (0, -0.08, 0.34), (0.6, 0.36, 0.12), VERDE, 0.04)
    box(b, (0, 0, 0.14), (0.5, 0.3, 0.28), CAOBA_2, 0.02)
    p = group("Lámpara", escena, (2.3, 0.72, TARIMA))
    cyl(p, (0, 0, 0.03), 0.17, 0.06, brass(), 0.018, n=40)
    cyl(p, (0, 0, 0.95), 0.024, 1.84, brass(), 0.006, n=18)
    line(p, [(0, 0, 1.84), (-0.02, -0.04, 2.02), (-0.12, -0.14, 2.08), (-0.2, -0.22, 2.0)], 0.02, brass(), soft=True)
    pantallas = []
    for nombre, tono, bombilla in (("apagada", VERDE_3, GRIS), ("encendida", lit(VERDE_LUZ, 0.9), lit(amber, 3))):
        g = group("Pantalla " + nombre, p, (-0.2, -0.22, 1.9))
        cyl(g, Z, 0.3, 0.24, tono, 0.02, n=48, top=0.12)
        cyl(g, (0, 0, -0.125), 0.27, 0.02, bombilla, 0.006, n=40)
        pantallas.append(g)
    ring(p, (-0.2, -0.22, 1.785), 0.3, 0.014, brass())
    return pantallas


def hacer_modelo(escena):
    """El impreso modelo en su marco de caoba, con caballete, barra y cerradura. Devuelve marco y barra."""
    m = group("Modelo", escena, MARCO)
    for s in (-1, 1):
        box(m, (s * 0.63, 0, 0), (0.16, 0.13, 1.8), CAOBA, 0.03)
        box(m, (0, 0, s * 0.83), (1.42, 0.13, 0.16), CAOBA, 0.03)
        box(m, (s * 0.545, -0.045, 0), (0.025, 0.06, 1.5), brass(), 0.008)
        for t in (-1, 1):
            cyl(m, (s * 0.63, -0.07, t * 0.83), 0.045, 0.025, brass(), 0.008, FRONT, n=24)
        line(m, [(s * 0.45, 0.06, -0.8), (s * 0.58, 0.1, -1.27)], 0.045, CAOBA_2)
    line(m, [(0, 0.08, 0.6), (0, 0.24, -1.27)], 0.04, CAOBA_2)
    box(m, (0, 0.09, -1.02), (1.1, 0.05, 0.07), CAOBA_3, 0.015)
    box(m, (0, 0, 0.96), (0.5, 0.12, 0.1), CAOBA_3, 0.03)
    cyl(m, (0, -0.065, 0.97), 0.07, 0.03, VERDE, 0.01, FRONT, n=32)
    hacer_impreso(group("Hoja", m, (0, -0.02, 0)))
    box(m, (0.64, -0.075, BARRA_Z), (0.1, 0.03, 0.22), brass(), 0.012)
    ring(m, (0.64, -0.17, BARRA_Z), 0.075, 0.018, brass(rims), rot=(0, deg(90), 0))
    barra = group("Barra", m, (-0.63, -0.115, BARRA_Z))
    box(barra, (0.63, 0, 0), (1.36, 0.04, 0.085), brass(), 0.014)
    cyl(barra, Z, 0.07, 0.06, brass(rims), 0.012, FRONT, n=28)
    return m, barra


def hacer_llave(par):
    """Llave de latón con la punta en el origen y el ojo hacia la cámara."""
    line(par, [Z, (0, -0.22, 0)], 0.02, brass())
    ring(par, (0, -0.3, 0), 0.08, 0.024, brass(), rot=(0, deg(90), 0))
    for y in (-0.02, -0.07):
        box(par, (0, y, -0.035), (0.02, 0.03, 0.06), brass(), 0.004)


def hacer_ficha(escena, giro):
    """Ficha de persona de pie en un soporte, con hueco de trazos para el número y un piloto que se enciende."""
    ve = group("Ficha a la vista", escena)
    visible(ve, tuple(ACCIONES["arranca"]))
    box(ve, (FICHA[0], FICHA[1] + 0.01, FICHA[2] + 0.025), (0.5, 0.14, 0.05), CAOBA_2, 0.015)
    g = group("Ficha", ve, FICHA, (0, 0, deg(giro * 0.4)), FICHA_TALLA)
    box(g, (0, 0, FICHA_ALTO / 2), (0.6, 0.035, FICHA_ALTO), MARFIL, 0.03)
    box(g, (0, -0.002, FICHA_ALTO - 0.02), (0.6, 0.045, 0.05), VERDE, 0.018)
    cyl(g, (-0.15, -0.026, 0.63), 0.075, 0.02, CAOBA_3, 0.006, FRONT, n=28)
    box(g, (-0.15, -0.026, 0.5), (0.2, 0.02, 0.1), CAOBA_3, 0.04)
    for z, w in ((0.64, 0.22), (0.53, 0.16)):
        box(g, (0.05 + w / 2, -0.024, z), (w, 0.016, 0.04), CELESTE, 0.006)
    for x in (-0.18, -0.06, 0.06, 0.18):
        for z in (0.075, 0.355):
            box(g, (x, -0.022, z), (0.07, 0.014, 0.018), CAOBA_3, 0.005)
    ball(g, (0, 0, FICHA_ALTO + 0.05), 0.06, VERDE_3, n=20)
    piloto = group("Piloto encendido", g, (0, 0, FICHA_ALTO + 0.05))
    ball(piloto, Z, 0.075, lit(mint, 2.2), n=24)
    ring(piloto, Z, 0.125, 0.014, lit(mint, 1.6), rot=FRONT)
    visible(piloto, (127, FIN))
    sacude(g, 126, 131, (5, 0, 0))
    limites(g, "rotation_euler", (0, 0, deg(giro * 0.4)))


def hacer_hoja(par):
    """Hoja numerada, de cara a -y: cuatro barras de alturas distintas y una franja verde."""
    box(par, Z, (0.44, 0.012, 0.3), MARFIL, 0.005)
    box(par, (0, -0.008, 0.135), (0.44, 0.012, 0.03), VERDE, 0.004)
    for i, alto in enumerate((0.09, 0.16, 0.12, 0.19)):
        box(par, (-0.13 + i * 0.087, -0.01, -0.12 + alto / 2), (0.05, 0.016, alto), CAOBA, 0.006)


def hacer_contexto(escena):
    """Perchero con sombrero, planta y papelera. Devuelve lo que se mece."""
    p = group("Perchero", escena, (-2.3, 1.3, S))
    cyl(p, (0, 0, 0.03), 0.2, 0.06, CAOBA_2, 0.02, n=32)
    cyl(p, (0, 0, 0.95), 0.032, 1.8, CAOBA, 0.01, n=18)
    for a in (20, 160, 270):
        c, s = cos(deg(a)), sin(deg(a))
        line(p, [(0, 0, 1.62), (0.16 * c, 0.16 * s, 1.64), (0.22 * c, 0.22 * s, 1.76)], 0.018, brass(), soft=True)
    gorro = group("Sombrero", p, (0, 0, 1.84))
    cyl(gorro, (0, 0, 0.01), 0.22, 0.025, VERDE_3, 0.01, n=40)
    cyl(gorro, (0, 0, 0.1), 0.14, 0.17, VERDE_3, 0.03, n=36, top=0.12)
    cyl(gorro, (0, 0, 0.05), 0.144, 0.04, CREMA, 0.006, n=36)
    m = group("Planta", escena, (2.15, -1.35, S))
    cyl(m, (0, 0, 0.17), 0.15, 0.34, CREMA, 0.03, top=0.21)
    ring(m, (0, 0, 0.26), 0.198, 0.014, brass())
    mata = group("Mata", m, (0, 0, 0.32))
    for i, (giro, incl, alto) in enumerate(((10, 14, 0.5), (75, 32, 0.42), (150, 22, 0.46), (225, 30, 0.4),
                                            (295, 30, 0.42))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        ball(r, (0, 0, alto * 0.62), (0.03, 0.085, alto * 0.42), VERDE if i % 2 else "#3fa27a", n=16)
    c = group("Papelera", escena, (-0.05, -1.55, S))
    cyl(c, (0, 0, 0.2), 0.16, 0.4, CAOBA_3, 0.015, n=36, top=0.21)
    for z, r in ((0.05, 0.172), (0.37, 0.212)):
        ring(c, (0, 0, z), r, 0.012, brass())
    for x, y, r in ((-0.07, 0.03, 0.1), (0.08, 0.02, 0.09), (0.0, -0.07, 0.08)):
        ball(c, (x, y, 0.41), r, CREMA, n=8)
    return gorro, mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_rellena(escena):
    """Impresos, plumas y sellos. Devuelve los impresos de la mesa, que luego ganan la casilla."""
    hojas = []
    for q, x in PUESTO.items():
        debajo = group("Impreso siguiente", escena, (x, PAPEL_Y, PAPEL_Z - 0.008), (deg(LLANO - 90), 0, 0), PAPEL)
        visible(hacer_impreso(debajo))
        suelto = group("Impreso rellenado", escena, Z, Z, PAPEL)
        visible(hacer_impreso(suelto), (19 + RETRASO[q], FIN))
        graba(suelto, "location", lambda f, q=q: impreso_en(q, f)[0])
        en_x(suelto, lambda f, q=q: impreso_en(q, f)[1] - 90)
        hojas += [debajo, suelto]
        pluma = group("Pluma", escena)
        cyl(pluma, (0, 0.05, 0.18), 0.012, 0.32, CREMA, 0.003, (deg(-16), 0, 0), n=12, top=0.02)
        cyl(pluma, (0, 0.007, 0.025), 0.004, 0.05, brass(), 0.001, (deg(-16), 0, 0), n=10, top=0.016)
        graba(pluma, "location", lambda f, q=q: pluma_en(q, f))
        sello = group("Sello", escena)
        cyl(sello, (0, 0, 0.03), 0.075, 0.06, VERDE, 0.012, n=28)
        cyl(sello, (0, 0, 0.12), 0.03, 0.14, CAOBA, 0.01, n=18, top=0.022)
        ball(sello, (0, 0, 0.21), 0.05, CAOBA_3, n=18)
        graba(sello, "location", lambda f, q=q: sello_en(q, f)[0])
        en_x(sello, lambda f, q=q: sello_en(q, f)[1])
    return hojas


def anima_modelo(escena, hojas):
    marco, barra = hacer_modelo(escena)
    sacude(marco, 48, 53, 2.2)
    limites(marco, "rotation_euler", Z)
    for f, g in ((61, 0), (62, 1.4), (63, -0.7), (64, 0)):
        key(marco, f, "rotation_euler", (deg(g), 0, 0))
    cae_barra = pista((44, -90.0), (45, -96.0), (48, 0.0), (49, -10.0), (51, 0.0), (52, -2.0), (53, 0.0), (57, 0.0),
                      (60, -96.0), (62, -90.0), (100, -90.0), (101, 0.0))
    graba(barra, "rotation_euler", lambda f: (0, deg(cae_barra(f)), 0))
    # El candado cae, se cierra, se abre con la llave y vuelve a estar cerrado en `arranca`.
    fuera = group("Candado a la vista", marco)
    visible(fuera, (45, FIN))
    alto = suma(CIERRE, (0, 0, 1.45))
    peso = group("Candado que cae", fuera, CIERRE)
    arco = candado(peso, Z, 0, CANDADO).partes["arco"]
    cae(peso, 45, 52, alto, CIERRE)
    for f in BORDES:
        key(peso, f, "location", alto if f < 45 else CIERRE)
        key(peso, f, "scale", (1, 1, 1))
    toca = golpe(45, 52)
    abierto = pista((44, 1.0), (toca, 1.0), (toca + 1, 0.0), (56, 0.0), (58, 1.0), (100, 1.0), (101, 0.0))
    graba(arco, "location", lambda f: (0, 0, 0.78 + 0.16 * abierto(f)))
    graba(arco, "rotation_euler", lambda f: (0, 0, deg(-38 * abierto(f))))
    # La casilla nueva, en el modelo y en los impresos.
    tira = group("Casilla nueva", marco)
    casilla_nueva(tira)
    graba(tira, "location", lambda f: casilla_en(f)[0])
    en_x(tira, lambda f: casilla_en(f)[1])
    crece = pista((62, HIDE), (63, 1.25), (64, 1.0))
    for hoja in hojas:
        g = group("Casilla ganada", hoja, (0, -0.02, FILA_NUEVA))
        casilla_nueva(g)
        graba(g, "scale", lambda f: (crece(f),) * 3)


def anima_reparte(escena):
    """La torre y los dos talonarios que se reparten. El de la derecha se abre después."""
    alturas = ((0.05, 0.085, 0.035), (0.085, 0.035, 0.065), (0.035, 0.065, 0.085))
    torre = group("Torre", escena, (*TORRE, ESCRITORIO_Z))
    for i in range(PISOS - 2):
        g = group("Talonario", torre, (0.012 * (-1) ** i, 0, i * PISO), (0, 0, deg((-1) ** i * 2.5)))
        hacer_talonario(g, alturas[i % 3])
    sacude(torre, 68, 72, 2.4)
    sacude(torre, 80, 84, 2.4)
    limites(torre, "rotation_euler", Z)
    tiembla = dict(zip(range(111, 119), (0, 2, -7, 6, -4, 2, -1, 0)))
    for i, (q, (_, (_, llega))) in enumerate(ENCIMA.items()):
        t = group("Talonario de " + q, escena)
        peso = group("Peso", t)
        tapa = hacer_talonario(peso, alturas[i])
        graba(t, "location", lambda f, q=q: talonario_en(q, f)[0])
        en_x(t, lambda f, q=q: talonario_en(q, f)[1])
        aplasta = pista((llega - 1, 0.0), (llega, 0.3), (llega + 2, -0.12), (llega + 3, 0.0))
        graba(peso, "scale", lambda f, a=aplasta: (1 + a(f) / 3, 1 + a(f) / 3, 1 - a(f)))
        if q == "b":
            en_x(tapa, lambda f: -abre(f))
            box(tapa, (0, -TAL_Y / 2, -0.008), (TAL_X - 0.05, TAL_Y - 0.05, 0.012), CREMA, 0.004)
            en_x(peso, lambda f: tiembla.get(f, 0))


def anima_arranca(escena, giro):
    hacer_ficha(escena, giro)
    ve = group("Hojas a la vista", escena)
    visible(ve, (104, FIN))
    hacer_hoja(group("Hoja siguiente", ve, en_talonario(0, 0, TAL_Z - 0.006), (deg(LLANO - 90), 0, 0)))
    suelta = group("Hoja arrancada", ve)
    hacer_hoja(suelta)
    graba(suelta, "location", lambda f: hoja_en(f)[0])
    en_x(suelta, lambda f: hoja_en(f)[1] - 90)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_mesa(escena)
    apagada, encendida = hacer_tarima(escena)
    presente = ACCIONES["reparte"][1]
    visible(encendida, (1, presente))
    visible(apagada, (presente + 1, FIN))
    aspecto = dict(a=(CAOBA_3, CREMA, "#3a2a22", PIEL_A, de_oficina(VERDE_2, False)),
                   b=(CREMA, CREMA, "#1f1a1c", PIEL_B, de_oficina(CAOBA, True)),
                   e=(VERDE_2, VERDE_2, BLANCO, PIEL_E, de_encargada))
    for q, g in GENTE.items():
        partes = hacer_persona(escena, *aspecto[q])
        anima_persona(g, partes)
        if q == "e":
            visible(partes[0], (1, presente))
    anima_modelo(escena, anima_rellena(escena))
    llave = group("Llave", escena)
    hacer_llave(llave)
    graba(llave, "location", llave_en)
    cuelga = pista((46, 80.0), (51, 0.0), (58, 0.0), (62, 80.0))
    vuelta = pista((55, 0.0), (57, 90.0), (60, 90.0), (63, 0.0))
    graba(llave, "rotation_euler", lambda f: (deg(cuelga(f)), deg(vuelta(f)), 0))
    visible(llave, (1, presente))
    anima_reparte(escena)
    anima_arranca(escena, giro)
    # Sombrero y planta: los mueven el sello, el candado, los talonarios al caer y la hoja al arrancarse.
    for ob, sacudidas in zip(hacer_contexto(escena), (((25, 29), (81, 85), (93, 97), (113, 118)),
                                                      ((25, 29), (48, 52), (81, 85), (113, 118)))):
        for tramo in sacudidas:
            sacude(ob, *tramo, (4, 5, 0))
        limites(ob, "rotation_euler", Z)
    return dict(ACCIONES)
