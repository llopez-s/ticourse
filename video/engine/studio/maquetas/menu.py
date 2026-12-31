"""Comer a la carta o el menú cerrado: elegir plato entre dos, o que te lo traigan todo ya puesto.

Una mesa de restaurante enorme con mantel de cuadros mostaza. A los lados, dos comensales; al fondo, un camarero junto
al pasaplatos de la cocina, en una pared verde oliva. Primero, una carta gigante de dos hojas, de pie en la mesa;
después, una campana de plata enorme y, debajo, tres platos encadenados a su bandeja con un candado. No hay letras ni
cifras.

ETAPAS de `elige` (pose en que empieza cada una; todas acaban quietas)
   1 la carta, cerrada, da un salto y se abre de par en par; los comensales se echan atrás               reposo 14-15
  16 él señala un plato, que sale de la hoja; ella niega y señala otro; los dos asienten, y el elegido
     cae en la mesa (golpe en 39) con un disco menta                                                     reposo 42-43
  44 el plato vuelve a su hoja, la carta se cierra (51) y se va a su repisa de la pared; el camarero
     saca la campana de la cocina y la posa de golpe (58)                                                reposo 62-63
  64 la levanta en alto: tres platos ya puestos, con candado; los comensales cogen los cubiertos         reposo 75-76
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, ring

CAMERA = (6.2, 1.4, -30, 18)
ACCIONES = dict(elige=[1, 76])
# La hoja a medio abrir y pasada, el plato fuera, los saltos del elegido, la carta en el aire, la campana en lo alto del
# arco, el susto del golpe y la campana levantada de más.
EXTREMOS = [3, 8, 11, 23, 34, 37, 46, 49, 53, 55, 56, 60, 71, 72]
LATE_ANCHORS = {"campana": 58}

ANCHORS = {
    "carta1": (-0.4435, 0.3269, 2.36),
    "campana": (-0.4109, -0.6968, 1.5),
    "mesa": (-1.2442, -0.5435, 0.8),
    "elige": (-0.08, -0.5717, 1.14),
    "foco": (0.0, 0.0, 1.5),
}

S = 0.36
FIN = ACCIONES["elige"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -22  # giro de la escena; la cámara queda 8 grados a su izquierda
MIRA = CAMERA[2] - ESC
GIRO = "rotation_euler"
RADIO = 2.82  # con 3.1, la peana llegaría al borde del encuadre

MOSTAZA, MOSTAZA_2, CREMA, MARFIL = "#d9a02f", "#b57f1e", "#f6ecd4", "#f1e7d0"
OLIVA, OLIVA_2, OLIVA_3 = "#76804a", "#8a955b", "#565e35"
SUELO, SUELO_2, ROBLE, ROBLE_2 = "#a87350", "#8a5b3d", "#b98a5c", "#8c6240"
CUERO, CUERO_2, PLATA, PLATA_2 = "#6a3b29", "#4c291c", "#dfe6ea", "#aab6be"
AZUL, AZUL_2, LILA, LILA_2, BLANCO, MUSGO = "#7f9ab8", "#64809f", "#b19ad2", "#957dba", "#f3f3ee", "#3f4a2c"
HOJA, HOJA_2, TIERRA, HORNO = "#4f8a4a", "#6fa35a", "#b0673f", "#ecd2a0"

ALTO_MESA = 0.64
T = S + ALTO_MESA
MX, MY0, MY1 = 1.42, -0.95, 0.65  # medio ancho de la mesa, borde de delante y borde de detrás
MURO = 1.35
VANO, VANO_Z0, VANO_Z1 = 0.88, 1.0, 2.4  # el pasaplatos
HOJA_W, HOJA_H = 1.14, 1.5
BISAGRA = 0.055  # de la bisagra a la página: deja sitio a los platos en relieve
REPISA = 1.63
R_CAMPANA, R_BANDEJA = 0.7, 0.79
CENTRO = (0.0, -0.14)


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


def salta(f, *tramos):
    """Altura de una pieza que bota: parábolas [(sale, cae, altura)]."""
    for a, b, alto in tramos:
        if a < f < b:
            t = (f - a) / (b - a)
            return 4 * t * (1 - t) * alto
    return 0.0


# La mesa se hunde un poco con cada golpe.
GOLPES = pista((38, 1.0), (39, 0.97), (40, 1.012), (41, 1.0), (57, 1.0), (58, 0.915), (60, 1.035), (61, 0.99),
               (62, 1.0))


def tablero(f):
    return S + ALTO_MESA * GOLPES(f)


# La carta: el lomo es el eje; la hoja izquierda gira hacia la cámara y se posa sobre la derecha.
LOMO = curva((51, (-0.57, 0.27, T)), (53, (-1.4, 0.68, 1.86)), (55, (-2.03, 1.16, REPISA + 0.004)))
LOMO_X = pista((3, -0.57), (11, 0.0), (46, 0.0), (51, -0.57))
HOJA_I = pista((3, 180.0), (11, 1.0), (13, 18.0), (14, 14.0), (46, 14.0), (51, 180.0))
HOJA_D = pista((4, 0.0), (11, -3.0), (13, -17.0), (14, -14.0), (46, -14.0), (51, 0.0))
LADEO = pista((1, 0.0), (2, -7.0), (4, 5.0), (6, 0.0), (51, 0.0), (53, -13.0), (55, 4.0), (57, 0.0))


def lomo(f):
    if f >= 51:
        x, y, z = LOMO(f)
        return x, y, z + salta(f, (55, 57, 0.05))
    return LOMO_X(f), 0.27, tablero(f) + salta(f, (1, 5, 0.13), (5, 12, 0.08), (12, 14, 0.02), (46, 51, 0.07))


def en_hoja(lado, p, f):
    """Un punto de una hoja abierta, en la escena. `lado` es -1 (izquierda) o 1."""
    x, y = gira((lado * p[0], p[1]), HOJA_I(f) if lado < 0 else HOJA_D(f))
    return suma(lomo(f), (x, y, p[2]))


# Los platos de la hoja: (distancia al lomo, altura). El primero de cada hoja es el que se señala.
SITIOS = ((0.7, 0.98), (0.47, 0.36))
R_HOJA, R_MESA = 0.22, 0.38
SALE_A = pista((19, 0.0), (20, -0.06), (23, 1.18), (24, 1.0), (27, 1.0), (29, 1.08), (31, 0.0))
SALE_C = pista((30, 0.0), (31, -0.06), (33, 1.2), (34, 1.0))
EN_MESA = (0.14, -0.44)


def plato_c(f):
    """(sitio, vuelco, tamaño, grueso) del plato elegido: en la hoja, en relieve, por el aire y en la mesa."""
    x, z = SITIOS[0]
    k = R_MESA / R_HOJA
    if f <= 34:
        s = SALE_C(f)
        return en_hoja(1, (x, BISAGRA - 0.34 * s, z), f), 90.0, 1 + 0.55 * s, 0.4 + 0.6 * max(0, min(1, s))
    fuera, posado = en_hoja(1, (x, BISAGRA - 0.34, z), 34), (*EN_MESA, T + 0.004)
    if f < 39:
        t = (f - 34) / 5
        return dict(valores_lanza(34, 39, fuera, posado, 0.42))[f], 90.0 * (1 - suave(t)), mezcla(1.55, k, t), 1.0
    if f <= 44:
        bote = salta(f, (39, 42, 0.16))
        return (*EN_MESA, tablero(f) + 0.004 + bote), 0.0, k, (0.8 if f == 39 else 0.94 if f == 42 else 1.0)
    dentro = en_hoja(1, (x, BISAGRA, z), max(f, 48))
    if f < 48:
        t = (f - 44) / 4
        return dict(valores_lanza(44, 48, posado, dentro, 0.36))[f], 90.0 * suave(t), mezcla(k, 1.0, t), 1 - 0.6 * t
    return dentro, 90.0, 1.0, 0.4


# La campana: sale de la cocina con su bandeja, da el golpe y después sube ella sola, abierta hacia la cámara.
COCINA = (0.0, 1.58, VANO_Z0 + 0.064)
VIAJE = curva((52, COCINA), (53, (-0.03, 1.4, 1.1)), (54, (-0.1, 1.02, 1.22)), (55, (-0.1, 0.56, 1.76)),
              (56, (-0.06, 0.2, 2.02)), (57, (-0.03, -0.04, 1.62)), (58, (*CENTRO, T - 0.05)))
LADO_ASA = pista((52, -30.0), (54, 0.0), (57, 52.0))  # hacia dónde queda el camarero
BASE_C = 0.052  # la campana, sobre la bandeja
SUBE_C = curva((66, (0.0, 0.0, 0.0)), (68, (-0.05, 0.14, 0.62)), (71, (-0.1, 0.34, 1.34)), (73, (-0.1, 0.34, 1.27)))
TUMBA = pista((66, 0.0), (71, 51.0), (73, 47.0))
APRIETA = pista((57, 1.0), (58, 0.9), (60, 1.04), (62, 1.0), (63, 1.0), (65, 0.95), (67, 1.0))


def bandeja(f):
    if f < 58:
        return VIAJE(f)
    return (*CENTRO, tablero(f) + 0.004 + salta(f, (58, 61, 0.07)))


def campana(f):
    return suma(bandeja(f), (0, 0, BASE_C), SUBE_C(f))


def en_campana(p, f):
    """Un punto de la campana (x hacia el camarero), en la escena."""
    a = deg(TUMBA(f))
    x, z = p[0] * cos(a) + p[2] * sin(a), p[2] * cos(a) - p[0] * sin(a)
    return suma(campana(f), (*gira((x, p[1]), LADO_ASA(f)), z * APRIETA(f)))


# Personas --------------------------------------------------------------------------------------------

HOMBRO, TRAMO = (0.24, -0.02, 0.41), 0.28


class Papel:
    """Dónde está una persona, hacia dónde mira y a dónde van sus manos en cada pose.

    Cada mano va a un punto del tronco («c», sin escalar) o de la escena («e», función de la pose)."""

    def __init__(self, talla, cadera, sitio, rumbo, sube, tronco, cabeza, tramo=TRAMO):
        self.e, self.cadera, self.manos, self.largo = talla, cadera, {}, tramo * talla
        self.sitio, self.rumbo, self.sube = pista(*sitio), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def origen(self, f):
        return (*self.sitio(f), self.cadera + self.sube(f))

    def en_cuerpo(self, p, f):
        delante, lado = self.tronco(f)
        y, z = gira(p[1:], delante)
        z, x = gira((z, p[0]), lado)
        return suma((*gira((x * self.e, y * self.e), self.rumbo(f)), z * self.e), self.origen(f))

    def mano(self, lado, f):
        """Dónde está la mano. Entre dos sitios da un rodeo hacia delante."""
        def sitio(punto):
            return punto[2](f) if punto[1] == "e" else self.en_cuerpo(punto[2], f)
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                if a[1:] == b[1:] or f == a[0]:
                    return sitio(a)
                t = suave((f - a[0]) / (b[0] - a[0]))
                p, q = self.en_cuerpo((lado * 0.24, -1.0, 0.6), f), self.en_cuerpo((lado * 0.24, 0, 0.4), f)
                return suma(mezcla(sitio(a), sitio(b), t), tuple(0.1 * sin(pi * t) * (u - v) for u, v in zip(p, q)))
        return sitio(filas[-1])

    def hombro(self, lado, f):
        return self.en_cuerpo((lado * HOMBRO[0], *HOMBRO[1:]), f)

    def brazo(self, lado, f):
        """(hombro, codo, mano): dos tramos iguales con el codo hacia fuera y abajo."""
        a, m = self.hombro(lado, f), self.mano(lado, f)
        d = tuple(q - p for p, q in zip(a, m))
        n, largo = hypot(*d), self.largo
        fuera = tuple(q - p for p, q in zip(self.en_cuerpo((0, 0, 0.4), f), self.en_cuerpo((lado * 0.5, 0.3, -0.1), f)))
        k = sum(p * q for p, q in zip(d, fuera)) / n**2
        normal = tuple(q - k * p for p, q in zip(d, fuera))
        alto = max(0.0, largo**2 - (n / 2) ** 2) ** 0.5 / hypot(*normal)
        return a, tuple((p + q) / 2 + alto * v for p, q, v in zip(a, m, normal)), m

    def senala(self, lado, destino):
        """La mano, con el brazo casi estirado hacia un punto."""
        def valor(f):
            a = self.hombro(lado, f)
            d = tuple(q - p for p, q in zip(a, destino))
            return tuple(p + q * 0.545 * self.e / hypot(*d) for p, q in zip(a, d))
        return valor


SENTADO = 1.1
CADERA = S + 0.4445 * SENTADO
COMENSAL_X, COMENSAL_Y, RUMBO = 1.87, -0.14, 60.0
TENEDOR_Y, CUCHILLO_Y, CUBIERTO_X = -0.7, -0.16, 1.27
COGE = 69  # pose en que la mano se cierra sobre el cubierto


def comensal(s, tronco, cabeza):
    """`s` es -1 (izquierda, mira a la derecha) o 1. Los giros van en espejo: + es hacia la carta."""
    return Papel(SENTADO, CADERA, ((1, (s * COMENSAL_X, COMENSAL_Y)),), ((1, -s * RUMBO),),
                 ((58, 0.0), (59, 0.13), (61, 0.0), (72, 0.0), (74, 0.05), (75, 0.0)),
                 [(f, (a, -s * b)) for f, a, b in tronco], [(f, (a, -s * b, -s * c)) for f, a, b, c in cabeza])


# Lo que hacen a la vez: sobresaltarse con la campana, inclinarse a mirar y coger los cubiertos.
FINAL_T = ((56, 6, 0), (60, -19, -4), (62, -11, 0), (63, -11, 0), (67, 20, 0), (70, 22, 0), (73, 0, 0), (75, 6, 0))
FINAL_C = ((56, -16, 0, 34), (60, -10, 12, 14), (63, 0, 8, 14), (67, 14, 0, 14), (71, -16, 0, 26), (75, 6, -6, 16))
SI_SI = ((33, -8, 0, 22), (35, 22, 0, 20), (36, -6, 0, 20), (38, 22, 0, 16), (40, 6, 0, 10), (43, 6, 0, 10),
         (48, 4, 0, 26))
IZQ = comensal(
    -1,
    tronco=((1, 4, 0), (3, 12, 0), (5, 10, 0), (9, -15, 0), (13, 2, 0), (15, 2, 0), (17, -4, -3), (20, 17, 5),
            (27, 15, 5), (30, 0, 0), (33, 4, 0), (35, 13, 0), (37, 2, 0), (39, 8, 0), (41, -3, 0), (43, 2, 0),
            (44, 2, 0), (48, -3, 0), (52, 4, 0), *FINAL_T),
    cabeza=((1, 0, 0, 22), (4, 12, 0, 16), (9, -14, 0, 26), (13, -4, 0, 22), (15, -4, 0, 22), (19, -6, 8, 30),
            (24, -6, 8, 34), (28, 8, -12, 24), (31, 0, 0, 24), *SI_SI, (52, -14, 0, 44), *FINAL_C),
)
DER = comensal(
    1,
    tronco=((1, 4, 0), (3, 12, 0), (6, 10, 0), (10, -13, 0), (14, 2, 0), (20, 3, 0), (22, -2, 0), (27, -2, 0),
            (28, -4, -3), (32, 17, 5), (34, 15, 5), (36, 2, 0), (39, 9, 0), (41, -3, 0), (43, 2, 0), (45, 2, 0),
            (49, -3, 0), (53, 4, 0), *FINAL_T),
    cabeza=((1, 0, 0, 22), (4, 12, 0, 16), (10, -14, 0, 26), (14, -4, 0, 22), (18, -4, 0, 22), (20, 2, 0, 40),
            (22, 4, 0, 0), (24, 4, 0, 52), (26, 4, 0, 0), (28, 2, 0, 40), (31, -8, 8, 30), *SI_SI, (52, -14, 0, 40),
            *FINAL_C),
)


def en_mesa(x, y, z):
    return lambda f: (x, y, tablero(f) + z)


def reparte_manos(papel, s, desde, hasta):
    """La mano de fuera señala el plato y coge el tenedor; la otra coge el cuchillo."""
    fuera, dentro = s, -s
    a, b = en_mesa(s * 1.38, -0.46, 0.06), en_mesa(s * 1.38, 0.05, 0.06)
    dedo = papel.senala(fuera, en_hoja(s, (SITIOS[0][0], -0.1, SITIOS[0][1] + 0.02), 20))
    susto = {k: (k * 0.45, -0.3, 0.66) for k in (-1, 1)}
    for lado, casa, y in ((fuera, a, TENEDOR_Y), (dentro, b, CUCHILLO_Y)):
        cubierto = en_mesa(s * CUBIERTO_X, y, 0.055)
        arriba, posada = en_mesa(s * 1.44, y + 0.06, 0.4), en_mesa(s * 1.36, y + 0.04, 0.075)
        filas = [(1, "e", casa), (5, "e", casa), (9, "c", susto[lado]), (13, "e", casa)]
        if lado == fuera:
            filas += [(desde, "e", casa), (desde + 4, "e", dedo), (hasta, "e", dedo), (hasta + 4, "e", casa)]
        filas += [(56, "e", casa), (59, "c", susto[lado]), (61, "c", susto[lado]),
                  (63, "c", (lado * 0.36, -0.34, 0.42)), (67, "e", cubierto), (COGE, "e", cubierto), (72, "e", arriba),
                  (74, "e", posada), (76, "e", posada)]
        papel.manos[lado] = tuple(filas)


reparte_manos(IZQ, -1, 16, 27)
reparte_manos(DER, 1, 28, 34)

DE_PIE, TARIMA = 1.16, 0.16
CAMARERO = Papel(
    DE_PIE, S + TARIMA + 0.47 * DE_PIE,
    sitio=((1, (1.47, 0.97)), (44, (1.47, 0.97)), (49, (1.08, 1.06)), (54, (1.08, 1.03)), (57, (0.8, 0.96)),
           (64, (0.8, 0.96)), (71, (0.95, 0.96))),
    rumbo=((1, -14.0), (15, -14.0), (20, -24.0), (44, -24.0), (50, -118.0), (53, -112.0), (57, -40.0), (63, -34.0),
           (71, -30.0)),
    sube=((6, 0.0), (9, 0.05), (12, 0.0), (37, 0.0), (39, 0.06), (41, 0.0), (45, 0.0), (47, 0.05), (49, 0.0),
          (52, -0.05), (55, 0.1), (57, 0.06), (58, -0.05), (60, 0.0), (64, 0.0), (66, -0.07), (71, 0.09), (73, 0.05)),
    tronco=((1, (2, 0)), (4, (2, 0)), (9, (-5, 0)), (13, (2, 0)), (18, (2, 0)), (22, (6, 6)), (28, (6, -5)),
            (33, (2, 0)), (38, (-4, 0)), (40, (14, 0)), (42, (4, 0)), (44, (4, 0)), (50, (10, 0)), (52, (15, 0)),
            (55, (-8, 0)), (58, (24, 0)), (61, (17, 0)), (64, (17, 0)), (66, (23, 0)), (71, (-6, 0)), (73, (-3, 0))),
    cabeza=((1, (4, 0, 8)), (5, (4, 0, 8)), (9, (-8, 0, -12)), (14, (2, 0, -12)), (18, (2, 0, -20)), (24, (4, 6, 6)),
            (30, (4, -6, 22)), (36, (4, 0, -6)), (40, (18, 0, -16)), (42, (4, 0, -14)), (45, (4, 0, -14)),
            (50, (0, 0, 0)), (55, (-12, 0, -6)), (58, (8, 0, 0)), (61, (-10, 0, 10)), (64, (-10, 0, 10)),
            (66, (6, 0, 0)), (71, (-18, 0, -8)), (73, (-10, -8, 6))),
    tramo=0.32,
)


def asa(lado):
    """Por dónde coge la campana: el borde, a los dos lados del punto que mira al camarero."""
    return lambda f: en_campana((R_CAMPANA * 0.93 + 0.055, -lado * 0.25, 0.03), f)


PANO, ESPALDA = (-0.1, -0.3, 0.2), (0.3, -0.12, 0.02)
CAMARERO.manos = {
    -1: ((1, "c", PANO), (46, "c", PANO), (51, "e", asa(-1)), (76, "e", asa(-1))),
    1: ((1, "c", ESPALDA), (4, "c", ESPALDA), (9, "c", (0.42, -0.3, 0.42)), (13, "c", (0.4, -0.3, 0.36)),
        (36, "c", (0.4, -0.3, 0.36)), (39, "c", (0.36, -0.36, 0.62)), (43, "c", (0.36, -0.3, 0.4)),
        (45, "c", (0.36, -0.3, 0.4)), (51, "e", asa(1)), (76, "e", asa(1))),
}


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        carta1=en_hoja(-1, (0.55, 0.0, 1.36), 14),  # la hoja izquierda, arriba (14-46)
        campana=(CENTRO[0] - 0.12, CENTRO[1] - 0.66, T + 0.5),  # la chapa de delante, con la campana puesta (58-66)
        mesa=(-0.95, MY0 - 0.02, T - 0.2),  # el mantel (siempre)
        elige=(EN_MESA[0], EN_MESA[1] - 0.12, T + 0.14),  # el plato elegido (39-44) y, al final, la bandeja (68-76)
        foco=(0.0, 0.0, 1.5),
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
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def temblor(f, *tramos):
    """Grados de una sacudida que se apaga: [(empieza, acaba, grados)]."""
    for a, b, g in tramos:
        if a < f < b:
            return g * sin(pi * (f - a) * 0.6) * (1 - (f - a) / (b - a))
    return 0.0


# Piezas ----------------------------------------------------------------------------------------------


def hacer_sala(e):
    """Suelo de tablas, pared oliva con zócalo y pasaplatos abierto a la cocina."""
    cyl(e, (0, 0, S - 0.006), RADIO * 0.91, 0.012, SUELO, 0.004, n=112)
    for i in range(9):  # juntas de las tablas
        y = -2.2 + i * 0.44
        largo = 2 * ((RADIO * 0.9) ** 2 - y**2) ** 0.5
        box(e, (0, y, S + 0.001), (largo, 0.018, 0.006), SUELO_2, 0.002)
    box(e, (0, -0.52, S + 0.008), (3.02, 2.42, 0.022), CREMA, 0.008)  # alfombra
    box(e, (0, -0.52, S + 0.016), (2.86, 2.26, 0.022), "#6b7544", 0.008)
    alto, medio, fondo = 2.94, S + 1.47, MURO + 0.09
    for s in (-1, 1):
        ancho = 2.16 - VANO
        x = s * (VANO + ancho / 2)
        box(e, (x, fondo, medio), (ancho, 0.18, alto), OLIVA, 0.012)
        box(e, (x, MURO - 0.012, S + 0.42), (ancho - 0.1, 0.03, 0.62), OLIVA_3, 0.01)
        box(e, (x, MURO - 0.018, S + 0.77), (ancho - 0.02, 0.055, 0.06), MARFIL, 0.014)
        box(e, (s * (VANO + 0.045), MURO - 0.02, medio - 0.004), (0.11, 0.07, alto - 0.03), ROBLE, 0.018)  # jamba
        for dx in (-0.38, 0.38):  # listones de la pared
            box(e, (x + dx + s * 0.04, MURO - 0.006, 2.2), (0.035, 0.022, 1.98), OLIVA_2, 0.006)
    box(e, (0, fondo, (S + VANO_Z0) / 2), (2 * VANO, 0.17, VANO_Z0 - S), OLIVA_3, 0.01)
    box(e, (0, fondo, (VANO_Z1 + S + alto) / 2), (2 * VANO, 0.17, S + alto - VANO_Z1), OLIVA, 0.01)
    box(e, (0, MURO + 0.06, S + alto + 0.035), (4.4, 0.3, 0.085), MARFIL, 0.025)
    box(e, (0, MURO + 0.05, S + alto - 0.05), (4.34, 0.25, 0.05), MOSTAZA, 0.012)
    # Pasaplatos: repisa, dintel y tres lámparas de latón; detrás, la cocina con luz cálida.
    box(e, (0, 1.6, VANO_Z0 + 0.024), (2 * VANO - 0.02, 1.06, 0.06), ROBLE, 0.018)
    box(e, (0, 1.085, VANO_Z0 - 0.03), (2 * VANO - 0.06, 0.04, 0.05), brass(), 0.01)
    box(e, (0, MURO - 0.03, VANO_Z1 + 0.05), (2 * VANO + 0.36, 0.1, 0.14), ROBLE_2, 0.022)
    box(e, (0, 2.16, 1.75), (2.0, 0.05, 1.6), lit(HORNO, 0.35), 0.01)
    for s in (-1, 1):
        box(e, (s * 0.98, 1.84, 1.75), (0.05, 0.6, 1.6), HORNO, 0.01)
    box(e, (0, 1.84, 2.58), (2.0, 0.68, 0.05), ROBLE_2, 0.01)
    line(e, [(-0.92, 2.02, 2.2), (0.92, 2.02, 2.2)], 0.018, brass())
    for x, r, color in ((-0.56, 0.17, CUERO), (-0.14, 0.13, PLATA_2), (0.24, 0.19, "#c0763f"), (0.62, 0.13, PLATA_2)):
        cyl(e, (x, 2.02, 2.06), 0.014, 0.26, ROBLE_2, 0.004, n=12)  # sartenes colgadas
        cyl(e, (x, 2.02, 1.94 - r), r, 0.06, brass(color), 0.02, FRONT, n=36)
    for x in (-0.5, 0.0, 0.5):
        cyl(e, (x, MURO - 0.1, VANO_Z1), 0.02, 0.1, brass(), 0.004, n=14)
        cyl(e, (x, MURO - 0.1, VANO_Z1 - 0.09), 0.13, 0.12, brass(), 0.01, n=32, top=0.045)
        cyl(e, (x, MURO - 0.1, VANO_Z1 - 0.153), 0.1, 0.012, lit("#ffdf9a", 1.3), 0.003, n=28)


def hacer_pared(e):
    """A la izquierda, la repisa donde acaba la carta; a la derecha, la balda de las botellas."""
    box(e, (-1.46, 1.2, REPISA - 0.03), (1.26, 0.3, 0.06), ROBLE, 0.016)
    box(e, (-1.46, 1.055, REPISA + 0.02), (1.26, 0.025, 0.08), brass(), 0.008)
    for x in (-1.92, -1.06):
        box(e, (x, 1.25, REPISA - 0.13), (0.05, 0.19, 0.15), ROBLE_2, 0.014)
    box(e, (1.55, 1.2, 2.34), (1.06, 0.3, 0.055), ROBLE, 0.016)
    for x in (1.16, 1.94):
        box(e, (x, 1.25, 2.25), (0.05, 0.19, 0.13), ROBLE_2, 0.014)
    for x, r, h, color in ((1.18, 0.08, 0.34, MUSGO), (1.4, 0.075, 0.4, "#8a5a2b"), (1.62, 0.085, 0.3, "#c7b06a")):
        cyl(e, (x, 1.2, 2.37 + h / 2), r, h, color, 0.02, n=28)
        cyl(e, (x, 1.2, 2.37 + h + 0.03), r * 0.95, 0.08, color, 0.01, n=28, top=0.03)
        cyl(e, (x, 1.2, 2.37 + h + 0.11), 0.03, 0.11, color, 0.006, n=18)
        cyl(e, (x, 1.2, 2.37 + h * 0.45), r + 0.004, h * 0.4, CREMA, 0.003, n=28)
    for k in range(4):  # pila de platos
        cyl(e, (1.88, 1.19, 2.385 + 0.032 * k), 0.085, 0.024, PORCELANA if k % 2 else MARFIL, 0.006, n=32, top=0.12)


def hacer_silla(e, s):
    g = group("Silla", e, (s * COMENSAL_X, COMENSAL_Y, S), (0, 0, deg(-s * RUMBO)))
    alto = CADERA - S - 0.05
    box(g, (0, 0.0, alto - 0.075), (0.56, 0.54, 0.06), ROBLE_2, 0.02)
    box(g, (0, -0.01, alto - 0.022), (0.5, 0.48, 0.06), OLIVA_2, 0.026)
    for x in (-0.23, 0.23):
        cyl(g, (x, -0.22, (alto - 0.09) / 2), 0.026, alto - 0.09, ROBLE_2, 0.006, n=16, top=0.034)
        cyl(g, (x, 0.24, 0.5), 0.028, 1.0, ROBLE_2, 0.008, n=16)
        ball(g, (x, 0.24, 1.01), 0.042, brass(), n=16)
    for z in (0.64, 0.8, 0.93):
        box(g, (0, 0.24, z), (0.44, 0.032, 0.075), ROBLE, 0.014)


def hacer_mesa(e):
    """Mantel de cuadros con caída, patas torneadas y el servicio de cada comensal. Todo se hunde con los golpes."""
    m = group("Mesa", e, (0, 0, S))
    fondo, medio = MY1 - MY0, (MY0 + MY1) / 2
    caida, z0 = 0.47, ALTO_MESA - 0.47
    for x in (-1.18, 1.18):
        for y in (MY0 + 0.24, MY1 - 0.24):
            cyl(m, (x, y, 0.14), 0.045, 0.28, ROBLE_2, 0.01, n=20, top=0.07)
            ball(m, (x, y, 0.045), (0.06, 0.06, 0.045), brass(), n=18)
    box(m, (0, medio, z0 + caida / 2), (2 * MX, fondo, caida), CREMA, 0.045)
    # Cuadros: la tapa, la caída de delante y la del costado que se ve.
    n, k = 8, 5
    a, b, c = (2 * MX - 0.1) / n, (fondo - 0.1) / k, 0.2
    for i in range(n):
        x = -MX + 0.05 + a * (i + 0.5)
        for j in range(k):
            if (i + j) % 2 == 0:
                box(m, (x, MY0 + 0.05 + b * (j + 0.5), ALTO_MESA), (a, b, 0.008), MOSTAZA, 0.003)
        for j in range(2):
            if (i + j) % 2 == 1:
                box(m, (x, MY0, ALTO_MESA - 0.05 - c * (j + 0.5)), (a, 0.012, c), MOSTAZA, 0.004)
    for i in range(k):
        for j in range(2):
            if (i + j) % 2 == 1:
                donde = -MX, MY0 + 0.05 + b * (i + 0.5), ALTO_MESA - 0.05 - c * (j + 0.5)
                box(m, donde, (0.012, b, c), MOSTAZA, 0.004)
    box(m, (0, medio, z0 + 0.012), (2 * MX + 0.03, fondo + 0.03, 0.035), MOSTAZA_2, 0.012)
    for x in (-MX + 0.012, MX - 0.012):  # vuelos de las esquinas
        cyl(m, (x, MY0 + 0.012, z0 + 0.2), 0.075, 0.4, CREMA, 0.02, n=24, top=0.03)
    graba(m, "scale", lambda f: (1, 1, GOLPES(f)))
    for s in (-1, 1):
        y = (TENEDOR_Y + CUCHILLO_Y) / 2
        cyl(m, (s * 1.19, y, ALTO_MESA + 0.014), 0.12, 0.02, brass(), 0.006, n=40, top=0.18)
        box(m, (s * 1.19, y, ALTO_MESA + 0.036), (0.17, 0.17, 0.024), BLANCO, 0.01, (0, 0, deg(45)))
        ring(m, (s * 1.19, y, ALTO_MESA + 0.052), 0.05, 0.014, brass())
        copa = group("Copa", m)
        cyl(copa, (0, 0, 0.012), 0.085, 0.018, PORCELANA, 0.005, n=32, top=0.06)
        cyl(copa, (0, 0, 0.1), 0.014, 0.17, PORCELANA, 0.003, n=14)
        cyl(copa, (0, 0, 0.255), 0.05, 0.15, "#cfe3e6", 0.012, n=32, top=0.088)
        cyl(copa, (0, 0, 0.328), 0.078, 0.012, "#e3c46a", 0.003, n=32)

        def bota(f, s=s):
            return s * 1.3, 0.47, ALTO_MESA + 0.004 + salta(f, (39, 42, 0.05), (58, 61, 0.2))
        graba(copa, "location", bota)
        graba(copa, GIRO, lambda f, s=s: (0, deg(temblor(f, (9, 15, 6 * s), (39, 43, 7 * s), (58, 63, 20 * s))), 0))


def hacer_plato(par, tipo, r):
    """Plato tumbado (la comida mira a +z), con el origen en su base."""
    g = group("Plato", par, Z, Z, r / 0.36)
    cyl(g, (0, 0, 0.022), 0.25, 0.04, PORCELANA, 0.01, n=56, top=0.36)
    ring(g, (0, 0, 0.044), 0.342, 0.012, brass())
    cyl(g, (0, 0, 0.05), 0.235, 0.012, BLANCO, 0.003, n=48)
    if tipo == "pescado":
        ball(g, (-0.02, 0, 0.08), (0.19, 0.085, 0.055), "#7d9bb4", n=32)
        cyl(g, (0.19, 0, 0.075), 0.085, 0.03, "#5f7f9b", 0.008, (0, 0, pi), n=3)
        ball(g, (-0.13, -0.025, 0.118), 0.016, ink, n=12)
        cyl(g, (0.02, 0.15, 0.068), 0.06, 0.03, "#efd35c", 0.008, n=28)
    elif tipo == "huevo":
        ball(g, (-0.04, 0.02, 0.055), (0.17, 0.14, 0.022), BLANCO, n=32)
        ball(g, (-0.05, 0.03, 0.082), (0.065, 0.065, 0.045), "#f2b632", n=28)
        ball(g, (0.13, -0.08, 0.085), (0.05, 0.12, 0.045), "#a9583a", n=24)
    elif tipo == "asado":  # el que eligen: muslo dorado con guarnición
        ball(g, (-0.03, 0.03, 0.12), (0.16, 0.125, 0.09), "#b96f2c", n=36)
        cyl(g, (0.15, -0.045, 0.12), 0.05, 0.16, "#c98241", 0.02, (0, pi / 2, deg(-22)), n=24, top=0.026)
        ball(g, (0.245, -0.083, 0.12), 0.036, MARFIL, n=18)
        for x, y in ((-0.14, -0.12), (-0.06, -0.16)):
            ball(g, (x, y, 0.08), (0.055, 0.05, 0.045), "#ecc765", n=20)
        for x, y in ((0.06, -0.17), (0.1, 0.16), (0.17, 0.1)):
            ball(g, (x, y, 0.075), 0.036, HOJA, n=18)
    else:  # crema en su cuenco
        cyl(g, (0, 0, 0.09), 0.13, 0.1, OLIVA_2, 0.016, n=44, top=0.2)
        cyl(g, (0, 0, 0.147), 0.18, 0.012, "#e39a3b", 0.004, n=44)
        ball(g, (0.02, 0.0, 0.156), (0.05, 0.035, 0.012), CREMA, n=18)
    return g


def hacer_hoja(c, lado):
    """Una hoja de la carta: tapa de cuero por detrás y página marfil con dos platos en relieve. Devuelve la hoja."""
    h = group("Hoja", c)
    x, y, z = lado * (HOJA_W / 2 + 0.012), BISAGRA + 0.045, HOJA_H / 2 + 0.03
    box(h, (x, y, z), (HOJA_W, 0.05, HOJA_H), CUERO, 0.018)
    box(h, (x, BISAGRA + 0.012, z), (HOJA_W - 0.08, 0.024, HOJA_H - 0.08), CREMA, 0.006)
    box(h, (x, BISAGRA - 0.002, HOJA_H - 0.09), (HOJA_W - 0.2, 0.012, 0.085), MOSTAZA, 0.004)
    for s in (-1, 1):
        cyl(h, (x + s * 0.42, BISAGRA - 0.01, HOJA_H - 0.09), 0.022, 0.012, brass(), 0.004, FRONT, n=16)
    for i, (d, alto) in enumerate(SITIOS):  # dos renglones y los puntos del precio, al lado de cada plato
        fuera = 0.26 if i == 0 else 0.91
        for q, ancho in ((0.07, 0.3), (-0.03, 0.22)):
            box(h, (lado * fuera, BISAGRA - 0.002, alto + q), (ancho, 0.01, 0.04), CARA, 0.003)
        for q in range(3):
            punto = lado * fuera + (q - 1) * 0.08, BISAGRA - 0.002, alto - 0.13
            cyl(h, punto, 0.024, 0.01, brass(), 0.003, FRONT, n=14)
        if i:
            g = group("En la hoja", h, (lado * d, BISAGRA, alto), FRONT, (1, 1, 0.4))
            hacer_plato(g, "huevo" if lado < 0 else "crema", R_HOJA)
    return h


def hacer_cubierto(par, tipo):
    """Cubierto de plata de pie: el origen, donde lo coge la mano; la punta, hacia +z."""
    cyl(par, (0, 0, 0.03), 0.024, 0.28, brass(PLATA), 0.01, n=18, top=0.015)
    ball(par, (0, 0, -0.11), (0.03, 0.022, 0.03), brass(PLATA), n=16)
    if tipo == "tenedor":
        box(par, (0, 0, 0.2), (0.115, 0.02, 0.075), brass(PLATA), 0.009)
        for k in range(4):
            box(par, (-0.0465 + k * 0.031, 0, 0.295), (0.018, 0.016, 0.14), brass(PLATA), 0.007)
    else:
        box(par, (0.01, 0, 0.27), (0.06, 0.014, 0.24), brass(PLATA), 0.006)
        ball(par, (0.01, 0, 0.385), (0.03, 0.0068, 0.05), brass(PLATA), n=18)


def hacer_carta(e):
    """La carta gigante: lomo, dos hojas y la tapa con sus cantoneras y los cubiertos cruzados."""
    c = group("Carta", e)
    cyl(c, (0, 0.01, HOJA_H / 2 + 0.03), 0.034, HOJA_H - 0.03, CUERO_2, 0.01, n=24)
    izq, der = hacer_hoja(c, -1), hacer_hoja(c, 1)
    y, x = BISAGRA + 0.074, -HOJA_W / 2 - 0.012
    for s in (-1, 1):
        for z in (0.13, HOJA_H - 0.07):
            box(izq, (x + s * (HOJA_W / 2 - 0.1), y, z), (0.2, 0.014, 0.2), brass(), 0.005)
            cyl(izq, (x + s * (HOJA_W / 2 - 0.1), y + 0.008, z), 0.03, 0.016, CUERO_2, 0.004, FRONT, n=18)
    cyl(izq, (x, y, HOJA_H / 2 + 0.03), 0.4, 0.012, CUERO_2, 0.004, FRONT, n=56)
    ring(izq, (x, y + 0.006, HOJA_H / 2 + 0.03), 0.4, 0.016, brass(), rot=FRONT)
    for s, tipo in ((-1, "tenedor"), (1, "cuchillo")):  # cruzados, en relieve
        donde = x - s * 0.065, y + 0.02 + 0.012 * s, HOJA_H / 2 - 0.08
        g = group("Emblema", izq, donde, (0, deg(26 * s), 0), (1.25, 0.9, 1.25))
        hacer_cubierto(g, tipo)
    graba(c, "location", lomo)
    graba(c, GIRO, lambda f: (0, deg(LADEO(f)), 0))
    graba(izq, GIRO, lambda f: (0, 0, deg(HOJA_I(f))))
    graba(der, GIRO, lambda f: (0, 0, deg(HOJA_D(f))))
    # El plato que no eligen vive en la hoja izquierda.
    a = group("Plato señalado", izq, Z, FRONT)
    hacer_plato(a, "pescado", R_HOJA)
    d, z = SITIOS[0]
    graba(a, "location", lambda f: (-d, BISAGRA - 0.36 * SALE_A(f), z))
    graba(a, "scale", lambda f: (1 + 0.6 * SALE_A(f),) * 2 + (0.4 + 0.8 * max(0, min(1, SALE_A(f))),))
    p = group("Plato elegido", e)
    hacer_plato(p, "asado", R_HOJA)
    graba(p, "location", lambda f: plato_c(f)[0])
    graba(p, GIRO, lambda f: (deg(plato_c(f)[1]), deg(LADEO(f)), deg(HOJA_D(f)) * plato_c(f)[1] / 90))
    graba(p, "scale", lambda f: (plato_c(f)[2],) * 2 + (plato_c(f)[2] * plato_c(f)[3],))


def hacer_si(e, giro):
    """Disco menta con un visto en relieve, de pie en la mesa."""
    g = group("Sí", e, Z, (0, 0, deg(giro)))
    box(g, (0, 0, 0.025), (0.26, 0.16, 0.05), PORCELANA, 0.018)
    d = group("Disco", g, (0, 0, 0.32))
    cyl(d, Z, 0.285, 0.075, lit(mint, 0.7), 0.02, FRONT, n=56)
    ring(d, (0, -0.036, 0), 0.24, 0.014, PORCELANA, rot=FRONT)
    line(d, [(-0.13, -0.05, 0.0), (-0.035, -0.05, -0.1), (0.14, -0.05, 0.11)], 0.034, PORCELANA)
    sale = pista((39, HIDE), (41, 1.16), (42, 0.96), (43, 1.0), (44, 1.0), (45, 1.08), (47, HIDE))
    graba(g, "location", lambda f: (-0.56, -0.6, tablero(f) + 0.004))
    graba(g, "scale", lambda f: (sale(f),) * 3)
    graba(d, GIRO, lambda f: (0, 0, deg(-70 * (1 - min(1, max(0, (f - 39) / 3))))))


def hacer_bandeja(e):
    """Bandeja de plata con tres platos sujetos por dos cadenas a un candado grande."""
    b = group("Bandeja", e)
    cyl(b, (0, 0, 0.022), 0.66, 0.04, brass(PLATA_2), 0.012, n=72, top=R_BANDEJA)
    ring(b, (0, 0, 0.044), R_BANDEJA - 0.015, 0.02, brass(PLATA))
    for s in (-1, 1):
        medio = 0 if s > 0 else pi
        ring(b, (s * (R_BANDEJA - 0.02), 0, 0.05), 0.1, 0.02, brass(), a0=medio - pi / 2, a1=medio + pi / 2)
    dentro = group("Lo de dentro", b, (0, 0, 0.046))
    for x, y, alto, tipo in ((-0.37, 0.0, 0.1, "pescado"), (0.37, 0.0, 0.1, "crema"), (0.0, 0.31, 0.23, "huevo")):
        cyl(dentro, (x, y, alto / 2), 0.13, alto, brass(), 0.012, n=36, top=0.09)
        g = group("Puesto", dentro, (x, y, alto - 0.004), (deg(15), 0, deg(MIRA)))
        hacer_plato(g, tipo, 0.255)
    # Cadenas: del candado, por encima de cada plato, a una argolla de detrás.
    for s in (-1, 1):
        camino = [(0.08, -0.42, 0.2), (0.22, -0.24, 0.23), (0.37, 0.0, 0.31), (0.35, 0.24, 0.33), (0.22, 0.52, 0.1)]
        camino = [(s * x, y, z) for x, y, z in camino]
        line(dentro, camino, 0.021, brass("#b5792f"), soft=True)
        for p in camino[1:4]:
            ball(dentro, p, 0.034, brass(), n=16)
    c = group("Candado", dentro, (0, -0.44, 0.004), (0, 0, deg(MIRA)))
    box(c, (0, 0, 0.105), (0.28, 0.12, 0.21), brass(), 0.032)
    ring(c, (0, 0, 0.205), 0.085, 0.027, brass(PLATA_2), a0=0, a1=pi, rot=FRONT)
    cyl(c, (0, -0.063, 0.125), 0.034, 0.014, CARA, 0.004, FRONT, n=20)
    box(c, (0, -0.064, 0.08), (0.026, 0.014, 0.07), CARA, 0.004)
    graba(b, "location", bandeja)
    graba(dentro, "scale", lambda f: (1, 1, 1 + 0.16 * sin(pi * min(1, max(0, (f - 67) / 5)))))


def hacer_campana(e):
    """Campana de plata: falda, cúpula, pomo de latón y, por debajo, el hueco oscuro."""
    fuera = group("Campana", e)
    g = group("Vuelco", fuera)
    r = R_CAMPANA
    cyl(g, (0, 0, 0.2), r - 0.012, 0.39, brass(PLATA), 0.012, n=96, top=r - 0.05)
    ball(g, (0, 0, 0.392), (r - 0.05, r - 0.05, 0.355), brass(PLATA), n=96)
    ring(g, (0, 0, 0.03), r - 0.012, 0.03, brass(PLATA_2))
    ring(g, (0, 0, 0.392), r - 0.046, 0.017, brass())
    ring(g, (0, 0, 0.125), r - 0.02, 0.009, brass(PLATA_2))
    ring(g, (0, 0, 0.652), 0.45, 0.01, brass(PLATA_2))
    cyl(g, (0, 0, 0.755), 0.14, 0.035, brass(), 0.012, n=40, top=0.09)
    cyl(g, (0, 0, 0.795), 0.04, 0.07, brass(), 0.008, n=24)
    ball(g, (0, 0, 0.875), (0.105, 0.105, 0.08), brass(), n=36)
    for k, (q, color) in enumerate(((0.945, "#8d99a3"), (0.8, "#6f7b86"), (0.6, "#57626d"), (0.36, "#434d57"))):
        cyl(g, (0, 0, 0.004 - 0.004 * k), r * q, 0.012, color, 0.002, n=64)
    graba(fuera, "location", campana)
    graba(fuera, GIRO, lambda f: (0, 0, deg(LADO_ASA(f))))
    graba(fuera, "scale", lambda f: (1.5 - 0.5 * APRIETA(f),) * 2 + (APRIETA(f),))
    graba(g, GIRO, lambda f: (0, deg(TUMBA(f)), 0))


def hacer_persona(e, papel, nombre, colores, aire, sentado=True):
    """Persona de tronco y brazos articulados; los brazos van aparte, en la escena. Devuelve los antebrazos."""
    ropa, ropa_2, piel, pelo = colores
    sitio = group(nombre, e)
    piernas = group("Piernas", sitio, Z, Z, papel.e)
    for s in (-1, 1):
        if sentado:
            cyl(piernas, (s * 0.1, -0.17, 0.055), 0.088, 0.38, CARA, 0.035, FRONT, n=28, top=0.095)
            cyl(piernas, (s * 0.1, -0.33, -0.17), 0.07, 0.44, CARA, 0.03, n=28, top=0.082)
            box(piernas, (s * 0.1, -0.37, -0.405), (0.13, 0.24, 0.075), ink, 0.032)
        else:
            cyl(piernas, (s * 0.1, 0, -0.2), 0.08, 0.46, CARA, 0.03, n=28, top=0.095)
            box(piernas, (s * 0.1, -0.04, -0.43), (0.14, 0.25, 0.08), ink, 0.032)
    t = group("Tronco", sitio, Z, Z, papel.e)
    cyl(t, (0, 0, 0.23), 0.225, 0.46, ropa, 0.07, top=0.175)
    cyl(t, (0, 0, 0.03), 0.232, 0.05, ropa_2, 0.016)
    cyl(t, (0, 0, 0.49), 0.075, 0.11, piel, 0.014, n=28)
    n = group("Cabeza", t, (0, 0, 0.53))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel, n=36)
    ball(n, (0, 0.055, 0.2), (0.213, 0.176, 0.2), pelo, n=36)
    ball(n, (0, -0.192, 0.125), (0.02, 0.02, 0.018), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.179, 0.155), (0.022, 0.014, 0.03), ink, n=16)
        ball(n, (s * 0.196, 0.0, 0.14), (0.026, 0.04, 0.05), piel, n=16)
    aire(t, n)
    graba(sitio, "location", papel.origen)
    graba(sitio, GIRO, lambda f: (0, 0, deg(papel.rumbo(f))))
    graba(t, GIRO, lambda f: (*(deg(v) for v in papel.tronco(f)), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    largo, antebrazos = papel.largo, {}
    for lado in (-1, 1):
        for i, (r0, r1) in enumerate(((0.07, 0.062), (0.062, 0.054))):
            g = group(("Brazo", "Antebrazo")[i], e)
            ball(g, Z, r0 + 0.004, ropa, n=24)
            cyl(g, (0, 0, -largo / 2), r1, largo, ropa, 0.008, n=28, top=r0)
            if i:
                cyl(g, (0, 0, -largo + 0.05), r1 + 0.01, 0.04, ropa_2, 0.008, n=28)
                antebrazos[lado] = g

            def tramo(f, lado=lado, i=i):
                p = papel.brazo(lado, f)
                return p[i], tuple(b - a for a, b in zip(p[i], p[i + 1]))
            graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
            graba(g, GIRO, lambda f, tramo=tramo: apunta(tramo(f)[1]))
            graba(g, "scale", lambda f, tramo=tramo: (1, 1, hypot(*tramo(f)[1]) / largo))
        m = group("Mano", e)
        ball(m, (0, 0, -0.012), (0.066, 0.056, 0.074), piel, n=24)
        ball(m, (-lado * 0.05, -0.02, -0.01), (0.026, 0.026, 0.044), piel, n=16)
        for quien, a, b in ((IZQ, 18, 28), (DER, 30, 35)):
            if papel is quien and (lado < 0) == (quien is IZQ):
                dedo = group("Dedo", m)
                cyl(dedo, (0, 0, -0.11), 0.024, 0.13, piel, 0.01, n=18)
                visible(dedo, (a, b))
        graba(m, "location", lambda f, lado=lado: papel.brazo(lado, f)[2])
        graba(m, GIRO, lambda f, lado=lado: apunta(tuple(b - a for a, b in zip(*papel.brazo(lado, f)[1:]))))
    return antebrazos


def aire_izq(t, n):
    """Flequillo corto, gafas de latón y cuello de camisa."""
    ball(n, (0, -0.07, 0.325), (0.165, 0.1, 0.06), "#4a372c", n=28)
    for s in (-1, 1):
        ring(n, (s * 0.075, -0.2, 0.155), 0.052, 0.009, brass(), rot=FRONT)
    box(n, (0, -0.205, 0.16), (0.05, 0.01, 0.012), brass(), 0.003)
    ring(t, (0, 0, 0.452), 0.094, 0.026, BLANCO)
    for z in (0.16, 0.26, 0.36):
        ball(t, (0, -0.222 + 0.05 * (z - 0.1), z), (0.017, 0.014, 0.017), BLANCO, n=14)


def aire_der(t, n):
    """Melena corta con diadema y un collar."""
    for s in (-1, 1):
        ball(n, (s * 0.165, 0.05, 0.07), (0.075, 0.12, 0.17), "#7a4a30", n=28)
    ball(n, (0, 0.13, 0.05), (0.17, 0.09, 0.17), "#7a4a30", n=28)
    ball(n, (-0.05, -0.085, 0.315), (0.14, 0.09, 0.055), "#7a4a30", n=28)
    ring(n, (0, 0.03, 0.2), 0.217, 0.017, MOSTAZA, a0=0.12, a1=pi - 0.12, rot=(deg(78), 0, 0))
    ring(t, (0, -0.012, 0.445), 0.112, 0.017, brass(), rot=(deg(10), 0, 0))


def aire_camarero(t, n):
    """Delantal musgo, pajarita, botones y bigote."""
    cyl(t, (0, 0, 0.1), 0.24, 0.26, MUSGO, 0.03, top=0.226)
    box(t, (0, -0.2, 0.27), (0.24, 0.05, 0.16), MUSGO, 0.016, (deg(-7), 0, 0))
    for s in (-1, 1):
        cyl(t, (s * 0.045, -0.165, 0.432), 0.045, 0.036, MUSGO, 0.01, (0, 0, pi if s > 0 else 0), n=3)
        ball(n, (s * 0.045, -0.196, 0.083), (0.055, 0.022, 0.02), "#2f2622", n=20)
        ball(t, (s * 0.07, -0.214, 0.3), (0.016, 0.014, 0.016), brass(), n=14)
    ball(n, (0.03, -0.06, 0.335), (0.16, 0.11, 0.055), "#2f2622", n=28)


def hacer_plantas(e):
    """Delante, a los lados: una maceta y la cubitera con su botella."""
    m = group("Maceta", e, (-1.72, -1.5, S))
    cyl(m, (0, 0, 0.14), 0.13, 0.28, TIERRA, 0.02, n=36, top=0.19)
    ring(m, (0, 0, 0.27), 0.192, 0.022, TIERRA)
    cyl(m, (0, 0, 0.278), 0.17, 0.014, CUERO_2, 0.003, n=32)
    mata = group("Mata", m, (0, 0, 0.27))
    for i in range(9):
        a, b, alto = i * 40 + 12, (14, 34, 24)[i % 3], (0.42, 0.3, 0.36)[i % 3]
        r = group("Rama", mata, Z, (0, deg(b), deg(a)))
        ball(r, (0, 0, alto * 0.62), (0.022, 0.07, alto * 0.62), HOJA if i % 2 else HOJA_2, n=18)
    graba(mata, GIRO, lambda f: tuple(deg(v * temblor(f, (8, 16, 1), (39, 45, 0.8), (58, 63, 1.5))) for v in (7, 9, 0)))
    c = group("Cubitera", e, (1.72, -1.46, S))
    for k in range(3):
        a = k * 2 * pi / 3 + 0.5
        x, y = cos(a), sin(a)
        cyl(c, (0.13 * x, 0.13 * y, 0.2), 0.018, 0.4, brass(), 0.004, (0.12 * y, -0.12 * x, 0), n=12)
    ring(c, (0, 0, 0.385), 0.15, 0.017, brass())
    cubo = group("Cubo", c, (0, 0, 0.3))
    cyl(cubo, (0, 0, 0.15), 0.125, 0.3, brass(PLATA), 0.014, n=44, top=0.18)
    ring(cubo, (0, 0, 0.3), 0.182, 0.016, brass(PLATA_2))
    cyl(cubo, (0, 0, 0.297), 0.165, 0.012, "#d5ebf0", 0.003, n=36)
    b = group("Botella", cubo, (0.02, 0.0, 0.24), (deg(-6), deg(16), 0))
    cyl(b, (0, 0, 0.12), 0.066, 0.24, MUSGO, 0.012, n=28)
    cyl(b, (0, 0, 0.275), 0.064, 0.08, MUSGO, 0.008, n=28, top=0.028)
    cyl(b, (0, 0, 0.37), 0.028, 0.13, brass(), 0.006, n=20)
    graba(cubo, GIRO, lambda f: (0, deg(temblor(f, (39, 44, 4), (58, 63, 9))), 0))


# Montaje ---------------------------------------------------------------------------------------------


def anima_cubiertos(e):
    """Tenedor y cuchillo de cada comensal: en la mesa y, desde COGE, en la mano, de pie."""
    alza = pista((COGE, 1.0), (72, 0.05), (74, 0.0))
    for papel, s in ((IZQ, -1), (DER, 1)):
        for lado, y, tipo in ((s, TENEDOR_Y, "tenedor"), (-s, CUCHILLO_Y, "cuchillo")):
            g = group(tipo.capitalize(), e)
            hacer_cubierto(group("De plano", g, Z, (0, 0, deg(90))), tipo)
            sitio = en_mesa(s * CUBIERTO_X, y, 0.032)

            def donde(f, papel=papel, lado=lado, sitio=sitio):
                p = sitio(min(f, COGE))
                if f <= COGE:
                    return suma(p, (0, 0, salta(f, (39, 42, 0.04), (58, 62, 0.16))))
                return mezcla(p, papel.mano(lado, f), min(1.0, (f - COGE) / 2))

            def giro(f, s=s):
                k = alza(f)
                return 0, deg(-s * (90 * k + 6 * (1 - k))), deg((MIRA + 90) * (1 - k))
            graba(g, "location", donde)
            graba(g, GIRO, giro)


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_sala(e)
    hacer_pared(e)
    box(e, (1.06, 0.98, S + TARIMA / 2 - 0.002), (1.5, 0.62, TARIMA - 0.004), ROBLE_2, 0.02)  # tarima del camarero
    for s in (-1, 1):
        hacer_silla(e, s)
    hacer_mesa(e)
    hacer_plantas(e)
    hacer_carta(e)
    hacer_si(e, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_bandeja(e)
    hacer_campana(e)
    hacer_persona(e, IZQ, "Comensal de la izquierda", (AZUL, AZUL_2, "#d9a07a", "#4a372c"), aire_izq)
    hacer_persona(e, DER, "Comensal de la derecha", (LILA, LILA_2, "#a8694a", "#7a4a30"), aire_der)
    colores = BLANCO, PORCELANA, "#e3b08c", "#2f2622"
    pano = group("Paño", hacer_persona(e, CAMARERO, "Camarero", colores, aire_camarero, False)[-1])
    box(pano, (0, -0.01, -0.17), (0.16, 0.17, 0.16), CREMA, 0.03)  # al brazo hasta que coge la campana
    box(pano, (0, -0.075, -0.17), (0.17, 0.02, 0.05), MOSTAZA, 0.006)
    visible(pano, (1, 46))
    anima_cubiertos(e)
    return dict(ACCIONES)
