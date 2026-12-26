"""La vitrina de servicios: el catálogo está a la vista, pero cada caja pide su acuerdo firmado.

Una vitrina ancha de latón sobre un mueble berenjena, con seis compartimentos de puerta de varillas y una caja distinta
en cada uno. La cian, arriba en el centro, lleva una estrella. Delante, una mesa de firma con un papel en su atril. A
la izquierda, la técnica del ayuntamiento; a la derecha, la funcionaria del ministerio. No hay letras ni cifras.

ESTADO al empezar cada acción (cada una puede verse suelta)
   1 puertas cerradas, cajas dentro y tapadas
  31 puertas cerradas, cajas dentro y sin tapar, el marco ante la de abajo a la izquierda
  61 puertas cerradas, candado en la de la cian, papel en blanco, pluma tumbada, las dos lejos de la mesa
  95 igual que 61, sin la funcionaria

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  muestra  1 columna de la izquierda: puertas, paños y cajas                                   reposo 8-9
          10 columna del centro, con la cian arriba                                            reposo 17-18
          19 columna de la derecha                                                             reposo 26-30
  elige   31 el marco salta dos veces por la fila de abajo                                     reposo 40-41
          41 sube a la derecha y se para en la cian                                            reposo 49-50
          50 se abre la puerta; la cian sale y crece; caen las tarjetas (golpes en 53 y 55)    reposo 57-60
  firma   61 las dos caminan hasta la mesa                                                     reposo 67-68
          69 la pluma se levanta, firma a la izquierda (72-75) y a la derecha (76-79)          reposo 81-82
          83 vuela la copia, salta el candado (84-88), se abre la puerta y sale la cian        reposo 91-94
  cerrada 95 caen en cadena las baldosas menta (última, 105)                                   reposo 105-106
         106 la técnica recorre el camino, sube al escalón y coge el tirador                   reposo 112-113
         114 tira y no se abre: tiembla el candado, cae el aspa (golpe en 117) y ella recula   reposo 121-122
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, golpe, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, PORCELANA, candado
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.5, 8, 14)
ACCIONES = dict(muestra=[1, 30], elige=[31, 60], firma=[61, 94], cerrada=[95, 122])
# Puertas de más, marco en lo alto, tarjetas arriba, pluma en pie, copia en el arco, baldosas y aspa cayendo.
EXTREMOS = [5, 14, 23, 33, 43, 51, 73, 86, 88, 90, 97, 101, 115, 118]
# La tarjeta, posada; la copia de la firma no cuenta: el papel está siempre. El aspa, posada; el candado, con el corte.
LATE_ANCHORS = {"elige": 55, "candado": 61, "cerrada": 118}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "caja": (0.0, 0.1, 2.6),  # estrella de la tapa de la cian, sacada (57-60 y 91-94); dentro, queda algo detrás
    "candado": (0.0, 0.37, 2.1806),  # cuerpo del candado en la puerta (61-83 y 95-122)
    "mesa": (0.0, -2.07, 0.87),  # canto de la mesa (siempre)
    "tecnica": (-2.3, -1.15, 1.726),  # su cara, en su sitio (1-61 y 95-106)
    "funcionaria": (2.3, -1.15, 1.726),  # su cara, en su sitio (1-61); no está en `cerrada`
    "muestra": (0.0, 0.25, 1.3),  # la caja de abajo en el centro, asomada (17-30)
    "elige": (-1.0, 0.32, 2.3),  # la tarjeta de la izquierda (53-60)
    "firma": (0.0, -1.5316, 1.1678),  # el papel, entre las dos firmas (72-94)
    "cerrada": (0.97, 0.38, 2.31),  # el aspa, sobre la repisa (117-122)
    "foco": (0.0, 0.5, 1.7),  # centro de la vitrina
}

S = 0.37  # suelo: la alfombra, sobre la tapa de la peana
FIN = ACCIONES["cerrada"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
RADIO = 3.0  # con 6.6 de encuadre, una peana de 3.1 quedaría a menos del 4 % del borde

BERENJENA, BERENJENA_2, BERENJENA_3 = "#4d2a52", "#6b4171", "#36193b"
MENTA_PALIDO, MENTA_PALIDO_2 = "#cfe9dc", "#aed4c3"
CREMA, MARFIL = "#f1e4cc", "#fbf3e0"
LATON, DORADO = "#c08a3e", "#ffd06a"
CIAN, CIAN_2 = "#27bfd2", "#c4f2f5"
COBALTO, COBALTO_2 = "#3f68b8", "#8fa9dc"
VAINILLA, BURDEOS = "#ead2c0", "#7d2f3f"
BOTELLA, BOTELLA_2 = "#2f6b52", "#8fb39c"
COBRE, COBRE_2 = "#b4714a", "#7d4a2d"
LAVANDA, LAVANDA_2 = "#9c8bd0", "#6f5cab"
PANO, PANO_2 = "#98a1a8", "#858e96"
NOGAL, NOGAL_2 = "#8a5a38", "#6a4228"
OCRE, OCRE_2 = "#d9a648", "#b5842c"
TRAJE, TRAJE_2 = "#76828e", "#5b6670"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Vitrina: plano de las puertas, suelos de las dos filas y repisa entre ellas.
FRENTE = 0.6
COLUMNAS = (-1.0, 0.0, 1.0)
SUELOS = BAJA, REP = (0.95, 1.89)
PUERTA_H, PUERTA_W, GOZNE = 0.77, 0.86, 0.43
LADO = (-1, 1, 1)  # de qué lado están las bisagras de cada columna
DENTRO, ASOMA, FUERA = 1.02, 0.5, 0.0  # fondo de una caja guardada, asomada y sacada
LA_CIAN = (1, 1)
TIRADOR = (-0.37, FRENTE - 0.09, REP + 0.25)
# Candado: cuelga de un pivote en lo alto del arco.
CAND_S, CAND_ALTO = 0.54, 1.06 * 0.54
CUELGA = (0.0, 0.47, REP + 0.06 + CAND_ALTO)
POSADO = (0.97, 0.43, REP - 0.032 + CAND_ALTO)
# Mesa y atril.
MESA, MESA_R, TABLERO, INCLINA = (0.0, -1.45), 0.64, 0.92, 58.0
ATRIL = (MESA[0], MESA[1], TABLERO + 0.04 + 0.31 * sin(deg(INCLINA)))
PLUMA_POS, PLUMA_GIRO, ESCRIBE = (-0.42, -1.83, TABLERO + 0.045), (-90.0, 0.0, -90.0), (-12.0, 22.0, 0.0)
FIRMAS = ((-0.35, 72), (0.05, 76))  # (dónde empieza en el papel, pose); cada una mide 0.3 y dura tres poses
FIRMA_V = -0.09
# Camino y escalón.
ESCALON, ESCALON_H = (-0.8, 0.02), 0.36
CAMINO = ((-1.9, -1.16, S), (-1.43, -1.12, S), (-0.96, -0.93, S), (-0.8, -0.47, S), (*ESCALON, S + ESCALON_H))
CAEN, LOSA = [(f, f + 5) for f in cadena(5, 96, 1)], 0.05
# Personas.
ESCALA, HOMBRO, BRAZO = 1.2, (0.24, -0.02, 0.86), 0.43
T0, T1, F0, F1 = (-2.3, -1.15), (-0.92, -1.42), (2.3, -1.15), (0.92, -1.42)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def esperas(filas):
    """[(pose, valor)] a partir de filas (pose, valor) o (desde, hasta, valor)."""
    return [(f, fila[-1]) for fila in filas for f in fila[:-1]]


def pista(*filas):
    """Función de la pose: pasa por cada fila (véase `esperas`), y sale y llega parada en cada punto."""
    hitos = esperas(filas)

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


def serie(inicio, *trozos):
    """Función de la pose que junta listas [(pose, valor)]; entre ellas se queda en el último valor. Un corte es un
    trozo de una sola pose."""
    fijos = {f: v for trozo in trozos for f, v in trozo}
    filas, v = [], inicio
    for f in range(1, FIN + 1):
        v = fijos.get(f, v)
        filas.append(v)
    return lambda f: filas[max(1, min(FIN, f)) - 1]


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def bote(tramos, alto):
    """Saltitos: [(primera, última)] con media onda de altura `alto`."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                return alto * sin(pi * (f - a) / (b - a))
        return 0.0
    return valor


ARRANQUE = (1, 10, 19)  # pose en que arranca cada columna en `muestra`
SALTOS = ((0, 0), (1, 0), (2, 0), (2, 1), LA_CIAN)
BRINCOS = ((31, 34), (35, 38), (41, 44), (44, 47))  # el marco va de una caja a la siguiente
ABRE_ELIGE, ABRE_FIRMA = (50, 54), (86, 90)
TIRA = (115, 120)


def giro_puerta(c, r):
    """Grados de apertura de la puerta de la columna `c` y la fila `r`."""
    a = ARRANQUE[c] + 1 - r
    trozos = [valores_gesto(a, a + 5, 0.0, 90.0, 0.03, 0.05), [(31, 0.0)]]
    if (c, r) == LA_CIAN:
        trozos += [valores_gesto(*ABRE_ELIGE, 0.0, 90.0, 0.03, 0.05), [(61, 0.0)],
                   valores_gesto(*ABRE_FIRMA, 0.0, 90.0, 0.03, 0.05), [(95, 0.0)], valores_sacude(*TIRA, 3.0)]
    return serie(0.0, *trozos)


def sitio_caja(c, r):
    """Fondo y altura de la caja con su tabla."""
    a = ARRANQUE[c] + 3 - r
    llegadas = [b for (_, b), celda in zip(BRINCOS, SALTOS[1:]) if celda == (c, r)]
    trozos = [valores_gesto(a, a + 4, DENTRO, ASOMA, 0.06, 0.08), [(31, DENTRO)]]
    if (c, r) == LA_CIAN:
        trozos += [valores_gesto(51, 56, DENTRO, FUERA, 0.05, 0.06), [(61, DENTRO)],
                   valores_gesto(87, 91, DENTRO, FUERA, 0.05, 0.06), [(95, DENTRO)]]
    fondo = serie(DENTRO, *trozos)
    salta = bote([(b, b + 2) for b in llegadas], 0.12)
    return lambda f: (COLUMNAS[c], fondo(f), SUELOS[r] + 0.005 + salta(f))


# Crece al salir; tras el corte está algo mayor dentro, para verse detrás del candado.
TALLA_CIAN = serie(1.0, valores_gesto(53, 57, 1.0, 1.4, 0, 0.1), [(61, 1.25)],
                   valores_gesto(88, 91, 1.25, 1.4, 0, 0.1), [(95, 1.25)])


def pano(c, r):
    """(altura, talla) del paño, que cuelga desde su borde de arriba."""
    a = ARRANQUE[c] + 2 - r
    sube = serie(0.0, valores_gesto(a, a + 5, 0.0, 1.0, 0.05, 0.04))
    return (lambda f: (COLUMNAS[c], DENTRO, SUELOS[r] + 0.74 + 0.11 * min(1, sube(f))),
            lambda f: (1 + 0.12 * sube(f), 1.0, 1 - 0.84 * sube(f)))


def celda(c, r):
    return COLUMNAS[c], 0.2, SUELOS[r] + 0.44


# El marco dorado salta por delante de las puertas.
MARCO = serie(celda(0, 0), *(
    [(f, (x, y - 0.5 * sin(pi * (f - a) / (b - a)), z))
     for f, (x, y, z) in valores_lanza(a, b, celda(*p), celda(*q), 0.12)]
    for (a, b), p, q in zip(BRINCOS, SALTOS, SALTOS[1:])))


def papel(u, v, h=0.0):
    """Un punto del papel (u a la derecha, v hacia arriba) separado `h` de él."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    return ATRIL[0] + u, ATRIL[1] + v * c - (h + 0.02) * s, ATRIL[2] + v * s + (h + 0.02) * c


def trazo(t):
    """El garabato de una firma: vueltas que se achatan y un rasgo final."""
    return 0.3 * t, 0.085 * sin(14 * t) * (1 - 0.75 * t) + 0.02 * cos(29 * t)


def pluma(f):
    """(plumín, giro) de la pluma: tumbada en la mesa, en pie al firmar y otra vez tumbada."""
    uno, dos = (papel(u, FIRMA_V, 0.03) for u, _ in FIRMAS)
    for u, a in FIRMAS:
        if a <= f <= a + 3:
            x, y = trazo((f - a) / 3)
            return papel(u + x, FIRMA_V + y, 0.02), ESCRIBE
    alto = suma(papel(0.3, 0.0, 0.2), (0, -0.05, 0.12))
    sitio = pista((69, PLUMA_POS), (70, suma(PLUMA_POS, (0, -0.02, 0.05))), (71, mezcla(PLUMA_POS, suma(uno, Z), 0.6)),
                  (72, uno), (76, dos), (79, alto), (80, mezcla(alto, PLUMA_POS, 0.7)), (81, PLUMA_POS))(f)
    giro = pista((69, PLUMA_GIRO), (70, PLUMA_GIRO), (72, ESCRIBE), (79, ESCRIBE), (81, PLUMA_GIRO))(f)
    return suma(sitio, {71: (0, -0.1, 0.25), 80: (0, -0.08, 0.1)}.get(f, Z)), giro


def agarre(f):
    """Punto de la caña donde la coge la mano."""
    p, (gx, gy, _) = pluma(f)
    a, b = deg(gx), deg(gy)
    return suma(p, (0.3 * cos(a) * sin(b), -0.3 * sin(a), 0.3 * cos(a) * cos(b)))


COPIA, COPIA_FIN = (83, 90), (-2.5, -1.0, 2.35)


def copia(f):
    """(sitio, giro, talla): sale del papel, pasa por delante y por encima de la técnica y se pierde a la izquierda."""
    a, b = COPIA
    sitio = serie(papel(0, 0, 0.03), valores_lanza(a, b, papel(0, 0, 0.03), COPIA_FIN, 0.95))(f)
    t = max(0.0, min(1.0, (f - a) / (b - a)))
    sitio = suma(sitio, (0, -0.55 * sin(pi * t) ** 0.5 if 0 < t < 1 else 0.0, 0))  # por delante de su cara
    return sitio, (deg(INCLINA + 24 * t), deg(-32 * sin(pi * t)), deg(24 * t)), 1 - 0.72 * max(0, 2 * t - 1) ** 1.4


CANDADO_SITIO = serie(CUELGA, valores_lanza(84, 88, CUELGA, POSADO, 0.24), [(95, CUELGA)])
CANDADO_GIRO = serie(0.0, valores_sacude(84, 90, 14.0), [(95, 0.0)], valores_sacude(114, 120, -24.0))
ASPA, ASPA_CAE = (0.97, 0.38, REP), (114, 119)


class Papel:
    """Dónde está una persona, hacia dónde mira y a dónde van sus manos en cada pose.

    Una mano va a un punto del cuerpo (tres números, sin escalar), toca uno de la escena («e», función de la pose) o
    señala hacia él («d»). El brazo apunta y se estira lo justo."""

    def __init__(self, sitio, rumbo, sube, cabeza, anda, manos):
        self.sitio, self.rumbo, self.sube, self.cabeza = pista(*sitio), pista(*rumbo), pista(*sube), pista(*cabeza)
        self.anda, self.manos = anda, {s: esperas(filas) for s, filas in manos.items()}

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t = pi * (f - a) / 2 + 0.6
                return 30 * sin(t), 0.05 * abs(cos(t))
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.sitio(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / ESCALA, dy / ESCALA, (p[2] - self.suelo(f)) / ESCALA

    def tramo(self, lado, f):
        filas = self.manos[lado]
        return next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f < b[0]), (filas[-1],) * 2)

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])

        def desde(punto):
            p = punto if len(punto) == 3 else self.al_cuerpo(punto[1](f), f)
            d = tuple(q - h for q, h in zip(p, hombro))
            return tuple(u * 1.12 * BRAZO / hypot(*d) for u in d) if punto[0] == "d" else d
        (a, p), (b, q) = self.tramo(lado, f)
        d = desde(p) if p == q else mezcla(desde(p), desde(q), suave((f - a) / (b - a)))
        if p == q and len(p) == 3:  # el brazo libre se balancea al andar
            d = (d[0], d[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), d[2])
        largo = hypot(*d) / BRAZO
        return apunta(d), (1, 1, largo if p == q and p[0] == "e" else max(0.8, largo))


def _tirador(f):
    """El tirador, que apenas se mueve con la puerta."""
    dx, dy = gira((TIRADOR[0] - GOZNE, TIRADOR[1] - FRENTE), giro_puerta(*LA_CIAN)(f))
    return GOZNE + dx, FRENTE + dy, TIRADOR[2]


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ARRIBA = {s: (s * 0.4, -0.16, 1.3) for s in (-1, 1)}
ABIERTA = {s: (s * 0.62, -0.26, 0.98) for s in (-1, 1)}
PECHO = (0.14, -0.36, 0.78)
SENALA = [("d", lambda f, x=x: (x, FRENTE, 1.9)) for x in COLUMNAS]
AL_MARCO, A_LA_CIAN, PLUMA, TIRA_DE = ("d", MARCO), ("d", lambda f: (0.0, 0.3, 2.4)), ("e", agarre), ("e", _tirador)

# Cada fila es (pose, valor) o, si se queda quieta, (desde, hasta, valor).
TECNICA = Papel(
    sitio=((1, 62, T0), (66, 94, T1), (95, 106, T0), (108, (-1.3, -1.1)), (109, (-0.95, -0.85)), (111, 113, ESCALON),
           (114, (-0.8, 0.05)), (115, (-0.82, -0.1)), (116, (-0.8, 0.0)), (117, (-0.83, -0.12)), (119, (-1.02, -0.88))),
    rumbo=((1, 62), (6, 10, 128), (15, 19, 104), (24, 30, 80), (31, 34, 122), (37, 44, 90), (47, 51, 108), (55, 60, 70),
           (61, 62), (63, 80), (65, 66), (67, 82, 22), (86, 94, 12), (95, 96, 62), (101, 106, 112), (108, 96),
           (110, 150), (112, 117, 180), (119, 34), (120, 20)),
    sube=((1, 4, 0.0), (6, 0.13), (8, 13, 0.0), (15, 0.13), (17, 22, 0.0), (24, 0.17), (26, 52, 0.0), (54, 0.17),
          (56, 87, 0.0), (89, 0.17), (91, 97, 0.0), (99, 0.2), (101, 106, 0.0), (107, 109, LOSA), (110, 0.24),
          (111, 117, ESCALON_H + LOSA), (118, 0.4), (119, LOSA)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, Z), (5, 10, (-10, 0, 22)), (14, 19, (-10, 0, 8)), (23, 30, (-10, 0, -14)), (31, 34, (4, 0, 16)),
            (37, 41, (4, 0, 0)), (44, (-12, 0, 0)), (47, 50, (-12, 0, 12)), (55, 60, (-8, 8, 20)), (61, 65, Z),
            (67, 82, (14, 0, 12)), (86, 94, (-14, 0, 24)), (95, Z), (98, 106, (16, 0, 10)), (112, 117, (-10, 0, -8)),
            (119, (10, -12, 0)), (120, (-4, 13, 16))),
    anda=((62, 66), (106, 110)),
    manos={
        -1: ((1, CAIDA[-1]), (5, 10, SENALA[0]), (14, 19, SENALA[1]), (23, 30, SENALA[2]), (31, 51, AL_MARCO),
             (54, 60, ARRIBA[-1]), (61, 86, CAIDA[-1]), (89, 94, ARRIBA[-1]), (95, 110, CAIDA[-1]), (112, 117, TIRA_DE),
             (119, 122, ABIERTA[-1])),
        1: ((1, 21, CAIDA[1]), (24, 30, ARRIBA[1]), (31, 51, CAIDA[1]), (54, 60, ARRIBA[1]), (61, 69, CAIDA[1]),
            (72, 75, PLUMA), (78, 86, CAIDA[1]), (89, 94, ARRIBA[1]), (95, CAIDA[1]), (98, 106, PECHO),
            (109, 117, CAIDA[1]), (119, 122, ABIERTA[1])),
    },
)

FUNCIONARIA = Papel(
    sitio=((1, 62, F0), (66, 94, F1)),
    rumbo=((1, -62), (6, 10, -80), (15, 19, -104), (24, 30, -128), (31, 34, -100), (37, 44, -118), (47, 51, -100),
           (55, 60, -76), (61, -62), (63, -80), (65, -66), (67, 82, -22), (86, 94, -12)),
    sube=((1, 50, 0.0), (52, 0.1), (54, 87, 0.0), (89, 0.15), (91, 0.0)),
    cabeza=((1, Z), (5, 10, (-10, 0, 10)), (14, 19, (-10, 0, 0)), (23, 30, (-10, 0, -20)), (31, 41, (4, 0, -8)),
            (44, 50, (-12, 0, -8)), (54, 60, (-10, -6, -18)), (61, 65, Z), (67, 82, (14, 0, -12)),
            (86, 94, (-14, 0, -24))),
    anda=((62, 66),),
    manos={
        -1: ((1, 73, CAIDA[-1]), (76, 79, PLUMA), (81, 87, CAIDA[-1]), (90, 94, ARRIBA[-1])),
        1: ((1, CAIDA[1]), (5, 10, SENALA[0]), (14, 19, SENALA[1]), (23, 30, SENALA[2]), (31, 50, CAIDA[1]),
            (53, 60, A_LA_CIAN), (61, 87, CAIDA[1]), (90, 94, ARRIBA[1])),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        caja=(COLUMNAS[1], 0.1, REP + 0.71),
        candado=(CUELGA[0], CUELGA[1] - 0.1, CUELGA[2] - CAND_ALTO + 0.427 * CAND_S),
        mesa=(MESA[0], MESA[1] - MESA_R + 0.02, TABLERO - 0.05),
        tecnica=(*T0, S + 1.13 * ESCALA),
        funcionaria=(*F0, S + 1.13 * ESCALA),
        muestra=(COLUMNAS[1], ASOMA - 0.25, BAJA + 0.35),
        elige=(COLUMNAS[0], 0.32, REP + 0.41),
        firma=papel(0, FIRMA_V, 0.02),
        cerrada=(ASPA[0], ASPA[1], REP + 0.42),
        foco=(0.0, 0.5, 1.7),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def oculto(par, nombre, *tramos):
    """Grupo que se puede mover, dentro de otro que decide cuándo se ve."""
    fuera = group(nombre, par)
    visible(fuera, *tramos)
    return group(nombre + " que se mueve", fuera)


def desploma(ob, a, b, sitio, altura):
    """Cae sobre `sitio` desde `altura` y se aplasta."""
    sitios, formas = valores_cae(a, b, suma(sitio, (0, 0, altura)), sitio)
    graba(ob, "location", serie(sitios[0][1], sitios))
    graba(ob, "scale", serie((1, 1, 1), formas))


# Piezas ----------------------------------------------------------------------------------------------


def estrella(par, pos, r, rot=FRONT):
    """Estrella de latón de cinco puntas, en el plano x-y del grupo."""
    g = group("Estrella", par, pos, rot)
    cyl(g, Z, r * 0.42, 0.06, brass(DORADO), 0.01, n=20)
    for i in range(5):
        a = 90 + 72 * i
        x, y = r * 0.6 * cos(deg(a)), r * 0.6 * sin(deg(a))
        cyl(g, (x, y, 0), r * 0.3, r * 0.85, brass(DORADO), 0.004, (0, pi / 2, deg(a)), n=4, top=r * 0.04)
    return g


def hacer_mueble(par):
    """Mueble berenjena con zócalo, tres cajones y cantos de latón."""
    box(par, (0, 1.04, S + 0.035), (3.2, 0.74, 0.07), BERENJENA_3, 0.015)
    box(par, (0, 1.04, 0.635), (3.34, 0.86, 0.41), BERENJENA, 0.035)
    box(par, (0, 1.03, 0.87), (3.5, 0.94, 0.06), BERENJENA_2, 0.022)
    box(par, (0, 0.555, 0.87), (3.5, 0.02, 0.022), brass(LATON), 0.006)
    for x in COLUMNAS:
        box(par, (x * 1.06, 0.6, 0.63), (0.96, 0.03, 0.3), BERENJENA_2, 0.014)
        cyl(par, (x * 1.06, 0.57, 0.63), 0.045, 0.05, brass(LATON), 0.012, FRONT, n=20)


def hacer_vitrina(par):
    """Armazón de latón con fondo y divisiones claras, repisa entre las filas y remate en dos escalones."""
    box(par, (0, 1.42, 1.86), (3.06, 0.05, 1.9), CREMA, 0.01)
    for x in (-1.5, -0.5, 0.5, 1.5):
        box(par, (x, FRENTE, 1.86), (0.09, 0.09, 1.9), brass(LATON), 0.018)
        box(par, (x, 1.02, 1.86), (0.04, 0.78, 1.88), CREMA, 0.01)
    box(par, (0, 1.0, 0.925), (3.1, 0.88, 0.05), brass(LATON), 0.012)
    box(par, (0, 0.86, 1.86), (3.1, 1.16, 0.06), brass(LATON), 0.016)  # llega hasta y = 0.28: es la repisa
    box(par, (0, 1.0, 2.8), (3.1, 0.88, 0.06), brass(LATON), 0.012)
    for z in SUELOS:  # largueros de arriba de cada fila
        box(par, (0, FRENTE, z + 0.853), (3.0, 0.05, 0.05), brass(LATON), 0.01)
    box(par, (0, 0.99, 2.88), (3.36, 0.98, 0.1), BERENJENA, 0.03)
    box(par, (0, 0.99, 2.945), (3.44, 1.04, 0.035), brass(LATON), 0.012)
    box(par, (0, 0.99, 3.04), (1.9, 0.6, 0.16), BERENJENA_2, 0.05)
    box(par, (0, 0.99, 3.17), (0.96, 0.5, 0.12), BERENJENA, 0.04)
    cyl(par, (0, 0.7, 3.09), 0.17, 0.06, brass(LATON), 0.014, FRONT, n=40)
    cyl(par, (0, 0.665, 3.09), 0.125, 0.03, MARFIL, 0.008, FRONT, n=36)
    ball(par, (0, 0.99, 3.3), 0.09, brass(LATON))


def hacer_puerta(par, c, r):
    """Puerta de marco y varillas, sin vidrio, con el origen en sus bisagras."""
    s = LADO[c]
    g = group("Puerta", par, (COLUMNAS[c] + s * GOZNE, FRENTE, SUELOS[r] + 0.055 + PUERTA_H / 2))
    m = -s * PUERTA_W / 2
    for z in (-1, 1):
        box(g, (m, 0, z * (PUERTA_H / 2 - 0.03)), (PUERTA_W, 0.04, 0.06), brass(gold), 0.012)
    for x in (-1, 1):
        box(g, (m + x * (PUERTA_W / 2 - 0.03), 0, 0), (0.06, 0.04, PUERTA_H), brass(gold), 0.012)
    for x in (-0.13, 0.13):
        cyl(g, (m + x, 0, 0), 0.013, PUERTA_H - 0.08, brass(gold), 0.003, n=12)
    z = TIRADOR[2] - (REP + 0.055 + PUERTA_H / 2)
    cyl(g, (-s * (PUERTA_W - 0.06), -0.06, z), 0.028, 0.26, BERENJENA, 0.01, n=16)
    giro = giro_puerta(c, r)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(s * giro(f))))


def caja_cian(g):
    """La del dato: cian, con tapa clara, tres renglones y una estrella de latón en la tapa."""
    box(g, (0, 0, 0.2), (0.54, 0.46, 0.38), lit(CIAN, 0.35), 0.04)
    box(g, (0, 0, 0.4), (0.56, 0.49, 0.06), CIAN_2, 0.02)
    for i, w in enumerate((0.36, 0.36, 0.24)):
        box(g, ((w - 0.36) / 2, -0.235, 0.29 - i * 0.085), (w, 0.02, 0.036), MARFIL, 0.008)
    estrella(g, (0, -0.06, 0.525), 0.14)


# Las otras: («box», sitio, medidas, color, bisel, giro) o («cyl», altura, radio, alto, color, lados, radio de arriba).
CAJAS = {
    (0, 1): (("cyl", 0.23, 0.27, 0.44, COBALTO), ("cyl", 0.47, 0.29, 0.07, COBALTO_2),
             ("cyl", 0.12, 0.28, 0.04, brass()), ("cyl", 0.53, 0.05, 0.07, brass())),
    (2, 1): (("box", (0, 0, 0.19), (0.5, 0.42, 0.36), VAINILLA, 0.03),
             ("box", (0, -0.125, 0.45), (0.6, 0.34, 0.05), BURDEOS, 0.018, (deg(38), 0, 0)),
             ("box", (0, 0.125, 0.45), (0.6, 0.34, 0.05), BURDEOS, 0.018, (deg(-38), 0, 0)),
             ("box", (0, -0.215, 0.15), (0.14, 0.02, 0.24), BURDEOS, 0.01)),
    (0, 0): (("cyl", 0.26, 0.29, 0.5, BOTELLA, 6), ("cyl", 0.12, 0.3, 0.05, BOTELLA_2, 6),
             ("cyl", 0.4, 0.3, 0.05, BOTELLA_2, 6), ("cyl", 0.53, 0.2, 0.06, brass(), 6)),
    (1, 0): (("cyl", 0.12, 0.18, 0.24, COBRE, 48, 0.28), ("cyl", 0.27, 0.285, 0.07, COBRE_2),
             ("cyl", 0.39, 0.28, 0.18, COBRE, 48, 0.14), ("cyl", 0.52, 0.13, 0.1, COBRE_2, 48, 0.18)),
    (2, 0): (("box", (0, 0, 0.16), (0.58, 0.42, 0.3), LAVANDA, 0.025),
             ("box", (0, 0, 0.38), (0.6, 0.44, 0.16), LAVANDA_2, 0.07),
             ("box", (-0.19, -0.216, 0.22), (0.055, 0.02, 0.4), brass(), 0.006),
             ("box", (0.19, -0.216, 0.22), (0.055, 0.02, 0.4), brass(), 0.006),
             ("box", (0, -0.222, 0.29), (0.12, 0.03, 0.12), brass(), 0.01)),
}


def hacer_caja(par, c, r):
    """Caja sobre su tabla de cajón, que sale con ella."""
    g = group("Cajón", par)
    box(g, (0, 0.02, 0.02), (0.74, 0.62, 0.035), MARFIL, 0.012)
    box(g, (0, -0.3, 0.02), (0.74, 0.02, 0.03), brass(), 0.006)
    b = group("Caja", g, (0, 0, 0.04))
    if (c, r) == LA_CIAN:
        caja_cian(b)
    for tipo, *datos in CAJAS.get((c, r), ()):
        if tipo == "box":
            box(b, *datos)
        else:
            z, radio, alto, color, lados, arriba = (*datos, *(48, None)[len(datos) - 4:])
            cyl(b, (0, 0, z), radio, alto, color, 0.02, n=lados, top=arriba)
    graba(g, "location", sitio_caja(c, r))
    if (c, r) == LA_CIAN:
        graba(b, "scale", lambda f: (TALLA_CIAN(f),) * 3)


def hacer_pano(par, c, r):
    """Paño gris con pliegues; recogido, queda como una guirnalda bajo el techo del compartimento."""
    g = oculto(par, "Paño", (1, 60))
    box(g, (0, 0, -0.34), (0.68, 0.6, 0.68), PANO, 0.09)
    for i in range(4):
        cyl(g, (-0.255 + i * 0.17, -0.285, -0.38), 0.065, 0.62, PANO_2 if i % 2 else PANO, 0.02, n=16, top=0.04)
    sitio, talla = pano(c, r)
    graba(g, "location", sitio)
    graba(g, "scale", talla)


def hacer_marco(par):
    """Marco dorado con bolas en las esquinas."""
    g = oculto(par, "Marco", ACCIONES["elige"])
    for s in (-1, 1):
        box(g, (0, 0, s * 0.495), (1.08, 0.08, 0.09), lit(DORADO, 0.55), 0.025)
        box(g, (s * 0.505, 0, 0), (0.09, 0.08, 1.06), lit(DORADO, 0.55), 0.025)
        for z in (-1, 1):
            ball(g, (s * 0.505, 0, z * 0.495), 0.08, brass(DORADO))
    graba(g, "location", MARCO)
    lleno = bote([(b, b + 2) for _, b in BRINCOS], 0.07)
    graba(g, "scale", lambda f: (1 + lleno(f),) * 3)


def hacer_tarjetas(par):
    """Dos tarjetas de pie sobre la repisa: una con una rueda dentada (lo técnico) y otra con un busto (el contacto)."""
    for s, a, b, color in ((-1, 50, 55, COBALTO), (1, 52, 57, BURDEOS)):
        cae = oculto(par, "Tarjeta", (a, 60))
        g = group("Inclinada", cae, Z, (deg(-9), 0, 0))
        box(g, (0, 0, 0.4), (0.74, 0.04, 0.8), MARFIL, 0.016)
        box(g, (0, -0.024, 0.735), (0.7, 0.02, 0.1), color, 0.008)
        for i, w in enumerate((0.54, 0.54, 0.36)):
            box(g, ((w - 0.54) / 2, -0.024, 0.27 - i * 0.085), (w, 0.016, 0.034), color if i == 0 else PANO, 0.006)
        if s < 0:
            for k in range(4):
                box(g, (0, -0.024, 0.5), (0.31, 0.03, 0.06), color, 0.008, (0, deg(45 * k), 0))
            cyl(g, (0, -0.03, 0.5), 0.115, 0.04, color, 0.008, FRONT, n=28)
            cyl(g, (0, -0.04, 0.5), 0.05, 0.04, MARFIL, 0.006, FRONT, n=20)
        else:
            ball(g, (0, -0.03, 0.58), (0.075, 0.03, 0.08), color)
            ball(g, (0, -0.03, 0.42), (0.145, 0.03, 0.09), color)
        desploma(cae, a, b, (s * 1.0, 0.36, REP), 0.7)


def garabato(par, u):
    """Una firma abstracta, con el origen donde empieza."""
    g = group("Firma", par, (u, FIRMA_V, 0.016))
    line(g, [(*trazo(i / 36), 0) for i in range(37)], 0.011, CARA)
    box(g, (0.15, -0.105, 0), (0.3, 0.014, 0.008), OCRE_2 if u < 0 else TRAJE_2, 0.003)
    return g


def hacer_mesa(par):
    """Mesa redonda de nogal con el atril, el papel, las dos firmas y la pluma."""
    x, y = MESA
    cyl(par, (x, y, S + 0.03), 0.34, 0.06, NOGAL_2, 0.02)
    cyl(par, (x, y, 0.63), 0.09, 0.48, NOGAL_2, 0.02, top=0.13)
    cyl(par, (x, y, TABLERO - 0.035), MESA_R, 0.07, NOGAL, 0.022, n=72)
    box(par, (x, y + 0.2, TABLERO + 0.2), (0.5, 0.05, 0.42), NOGAL_2, 0.015, (deg(-20), 0, 0))
    a = group("Atril", par, ATRIL, (deg(INCLINA), 0, 0))
    box(a, (0, 0, -0.02), (0.98, 0.62, 0.05), NOGAL_2, 0.016)
    box(a, (0, -0.3, 0.02), (0.98, 0.04, 0.05), brass(), 0.012)
    box(a, (0, 0.015, 0.011), (0.88, 0.54, 0.012), MARFIL, 0.004)
    for u, f in FIRMAS:
        g = garabato(a, u)
        crece = pista((f, 0.02), (f + 3, 1.0))
        graba(g, "scale", lambda p, f=f, crece=crece: (crece(p), 1, 1) if f <= p <= 94 else (HIDE,) * 3)
    p = group("Pluma", par)
    cyl(p, (0, 0, 0.055), 0.006, 0.11, brass(DORADO), 0.001, n=14, top=0.026)
    cyl(p, (0, 0, 0.5), 0.02, 0.8, MARFIL, 0.004, n=14, top=0.012)
    ball(p, (0, 0, 0.62), (0.115, 0.018, 0.33), COBALTO, n=28)
    ball(p, (0.045, 0, 0.75), (0.09, 0.02, 0.2), COBALTO_2, n=24)
    graba(p, "location", lambda f: pluma(f)[0])
    graba(p, "rotation_euler", lambda f: tuple(deg(v) for v in pluma(f)[1]))


def hacer_copia(par):
    """La copia firmada, de canto cian."""
    g = oculto(par, "Copia", COPIA)
    box(g, Z, (0.9, 0.56, 0.014), CIAN, 0.005)
    box(g, (0, 0, 0.008), (0.84, 0.5, 0.01), MARFIL, 0.004)
    for u, _ in FIRMAS:
        garabato(g, u)
    for i, w in enumerate((0.7, 0.7, 0.44)):
        box(g, ((w - 0.7) / 2, 0.19 - i * 0.07, 0.014), (w, 0.024, 0.008), PANO, 0.003)
    for n, campo in enumerate(("location", "rotation_euler")):
        graba(g, campo, lambda f, n=n: copia(f)[n])
    graba(g, "scale", lambda f: (copia(f)[2],) * 3)


def hacer_candado(par):
    """Candado ámbar que cuelga de la puerta de la cian; su arco se levanta al abrirse."""
    g = oculto(par, "Candado", (61, 122))
    arco = candado(g, (0, 0, -CAND_ALTO), 0, CAND_S, amber, rims).partes["arco"]
    alza = serie(0.78, valores_gesto(83, 85, 0.78, 0.98, 0, 0), [(95, 0.78)])
    graba(arco, "location", lambda f: (0, 0, alza(f)))
    graba(g, "location", CANDADO_SITIO)
    graba(g, "rotation_euler", lambda f: (0, deg(CANDADO_GIRO(f)), 0))


def hacer_camino(par):
    """Cinco baldosas menta; la última, sobre el escalón. El escalón está siempre."""
    x, y = ESCALON
    box(par, (x, y, S + 0.17), (0.6, 0.5, 0.32), BERENJENA_2, 0.03)
    box(par, (x, y, S + ESCALON_H - 0.025), (0.66, 0.54, 0.05), NOGAL, 0.018)
    box(par, (x, y - 0.255, S + 0.16), (0.36, 0.02, 0.05), brass(), 0.01)
    for sitio, (a, b) in zip(CAMINO, CAEN):
        g = oculto(par, "Baldosa", (a, 122))
        box(g, (0, 0, LOSA / 2), (0.45, 0.45, LOSA), lit(mint, 0.8), 0.014)
        box(g, (0, 0, LOSA), (0.2, 0.2, 0.012), PORCELANA, 0.005, (0, 0, deg(45)))
        desploma(g, a, b, sitio, 0.95)


def hacer_aspa(par):
    """Disco coral con el aspa clara, de pie sobre la repisa."""
    cae = oculto(par, "Aspa", (ASPA_CAE[0], 122))
    g = group("Disco", cae, (0, 0, 0.42), (deg(-7), 0, 0))
    cyl(g, Z, 0.42, 0.09, lit(coral, 0.5), 0.02, FRONT, n=64)
    ring(g, (0, -0.045, 0), 0.36, 0.014, PORCELANA, rot=FRONT)
    for a in (45, -45):
        box(g, (0, -0.055, 0), (0.52, 0.04, 0.11), PORCELANA, 0.015, (0, deg(a), 0))
    desploma(cae, *ASPA_CAE, ASPA, 0.75)


def hacer_persona(par, guion, nombre, torso, manga, piel, extra, tramo):
    """Persona articulada que sigue su papel."""
    raiz = oculto(par, nombre, tramo)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.sitio(f), guion.suelo(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def aire_tecnica(c, n):
    """Chaleco ocre con cremallera, cuello de camisa y moño castaño."""
    cyl(c, (0, 0, 0.66), 0.235, 0.4, OCRE, 0.06, top=0.197)
    ring(c, (0, 0, 0.9), 0.1, 0.026, MARFIL)
    box(c, (0, -0.222, 0.66), (0.05, 0.03, 0.34), MARFIL, 0.01, (deg(5), 0, 0))
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), "#5a3425")
    ball(n, (0, 0.14, 0.4), (0.1, 0.1, 0.09), "#5a3425", n=20)
    ring(n, (0, 0.12, 0.345), 0.07, 0.018, OCRE, rot=(deg(-30), 0, 0))


def aire_funcionaria(c, n):
    """Chaqueta gris con solapas, blusa clara y melena corta plateada."""
    box(c, (0, -0.2, 0.8), (0.1, 0.03, 0.2), MARFIL, 0.012, (deg(8), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.075, -0.208, 0.78), (0.055, 0.03, 0.26), TRAJE_2, 0.012, (deg(6), deg(-16 * s), 0))
    ball(n, (0, 0.05, 0.2), (0.222, 0.185, 0.205), "#d5d3d8")
    ball(n, (0, 0.09, 0.06), (0.21, 0.13, 0.15), "#d5d3d8")


def hacer_contexto(par):
    """Alfombra, lámpara de pie y planta. Devuelve la pantalla y la mata, que se mecen con los golpes."""
    cyl(par, (0, 0, 0.361), 2.56, 0.02, MENTA_PALIDO, 0.006, n=96)
    ring(par, (0, 0, 0.37), 2.4, 0.014, MENTA_PALIDO_2)
    m = group("Lámpara", par, (-2.16, 0.72, S))
    cyl(m, (0, 0, 0.03), 0.2, 0.06, brass(LATON), 0.02)
    cyl(m, (0, 0, 0.9), 0.022, 1.74, brass(LATON), 0.005, n=16)
    pantalla = group("Pantalla", m, (0, 0, 1.68))
    cyl(pantalla, (0, 0, 0.16), 0.29, 0.38, MARFIL, 0.02, top=0.18)
    ring(pantalla, (0, 0, -0.03), 0.285, 0.018, BERENJENA_2)
    t = group("Maceta", par, (2.16, 0.68, S))
    cyl(t, (0, 0, 0.19), 0.17, 0.38, BERENJENA_2, 0.03, top=0.23)
    ring(t, (0, 0, 0.37), 0.225, 0.022, brass(LATON))
    mata = group("Mata", t, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.4), (75, 15, 1.1), (150, 13, 1.2), (250, 15, 1.0))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return pantalla, mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, RADIO)
    escena = group("Vitrina", parent)
    pantalla, mata = hacer_contexto(escena)
    hacer_mueble(escena)
    hacer_vitrina(escena)
    for sitio in ((c, r) for c in range(3) for r in range(2)):
        for hacer in (hacer_puerta, hacer_caja, hacer_pano):
            hacer(escena, *sitio)
    for hacer in (hacer_marco, hacer_tarjetas, hacer_mesa, hacer_copia, hacer_candado, hacer_camino, hacer_aspa):
        hacer(escena)
    hacer_persona(escena, TECNICA, "Técnica", MARFIL, MARFIL, "#e0a67c", aire_tecnica, (1, FIN))
    hacer_persona(escena, FUNCIONARIA, "Funcionaria", TRAJE, TRAJE, "#be7556", aire_funcionaria, (1, 94))
    # La lámpara y la planta acusan cada apertura y cada golpe.
    aspa = golpe(*ASPA_CAE)
    for ob, grados in ((pantalla, 6.0), (mata, 5.0)):
        mece = serie(0.0, *(valores_sacude(a, a + 4, g * grados) for a, g in (
            (3, 0.7), (12, 0.7), (21, 0.7), (golpe(50, 55), 0.8), (87, 0.9), (aspa, 1.0))))
        graba(ob, "rotation_euler", lambda f, mece=mece: (0, deg(mece(f)), 0))
    return dict(ACCIONES)
