"""Las ventanillas: una pared con dos ventanillas enormes, y se ve cuál de las dos contesta.

Vista frontal, como un teatrillo. A la izquierda, quien navega, con su carta. En el centro, la ventanilla turquesa de
quien está en medio; a la derecha, la violeta de la web. Una cinta baja pasa por delante de los tres puestos. Cada
ventanilla tiene persiana, repisa, campana, un cartel abatible y un brazo con paleta que sale por encima de la pared
cuando habla. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  medio    1 la persona echa la carta (6) y la cinta la lleva ante la turquesa (10)                 reposo 11
          12 su empleado la para con la mano (14), tira del cordón y sube la paleta ámbar (19)      reposo 21
          22 se alza el cartel de la silueta y la llave (29); la persona se palpa los bolsillos     reposo 30-32
  fondo   33 la turquesa la deja pasar y la carta llega a la violeta (41)                           reposo 42
          43 su empleada la para (45), tira del cordón y sube su paleta ámbar (50)                  reposo 52
          53 se alza el mismo cartel en la violeta (60); la persona se lleva la mano a la frente    reposo 60-62
  espera  63 el turquesa da paso a la carta, que llega a la violeta, sin nadie dentro (72)          reposo 74
          75 sale el reloj (78) y da una vuelta entera; la persiana violeta baja despacio (86)      reposo 87
          88 se encoge de hombros (90), sube la paleta coral (96) y la carta vuelve a la persona    reposo 99-100
  nadie  101 con todo cerrado, la carta entra en la cinta (105) y se queda a medio camino (109)     reposo 111
         112 la persona tira de la campana (116), que se balancea, y mira                           reposo 122
         123 las dos persianas dan tirones y no se abren; la persona abre los brazos (130)          reposo 133-134
  rastro 135 baja la lupa hasta la carta (140) y va con ella a la turquesa (145)                    reposo 145
         146 la persiana turquesa se abre (151) y sube la paleta menta (154)                        reposo 156
         157 lupa y carta llegan a la violeta cerrada (161), que tiembla; la rodea un aro (164)     reposo 167-168
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tan

from maquetas.gestos import valores_gesto
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims, ring

CAMERA = (7.4, 1.5, 0, 12)
ACCIONES = dict(medio=[1, 32], fondo=[33, 62], espera=[63, 100], nadie=[101, 134], rastro=[135, 168])
# La carta en alto antes de soltarla, las paletas pasadas de largo, los carteles vencidos hacia fuera, los hombros
# arriba, la campana en sus dos extremos, los brazos abiertos, la lupa arriba y el aro crecido de más.
EXTREMOS = [3, 11, 19, 27, 36, 50, 58, 78, 90, 96, 103, 116, 118, 125, 130, 137, 151, 153, 164]
# Los carteles, ya de pie; el reloj, ya fuera; la violeta, con su aro.
LATE_ANCHORS = {"medio": 29, "fondo": 60, "espera": 80, "rastro": 165}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "proxy": (-0.12, 0.53, 2.6),  # el dintel turquesa (siempre)
    "web": (1.82, 0.53, 2.6),  # el dintel violeta (siempre)
    "persona": (-2.0434, -0.0086, 1.4109),  # la cara de quien navega (siempre)
    "medio": (0.265, 0.77, 1.55),  # el cartel de la turquesa, de pie (29-32)
    "fondo": (2.205, 0.77, 1.55),  # el cartel de la violeta, de pie (60-62)
    "espera": (-0.55, 0.37, 3.19),  # el reloj (80-100)
    "nadie": (-1.33, 0.07, 1.86),  # la campana de la turquesa (siempre)
    "rastro": (1.82, 0.66, 1.75),  # la persiana violeta cerrada, dentro del aro (165-168; cerrada, 86-134)
    "foco": (-0.27, 0.3, 1.45),  # el centro de la ventanilla turquesa
}

ALTURA_C = CAMERA[3]
S = 0.364  # tapa del damero
FIN = ACCIONES["rastro"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"

MOSTAZA, MOSTAZA_2, MOSTAZA_3 = "#d9b45f", "#c0994a", "#ecd399"
CREMA, GRIS, GRIS_2, MARFIL = "#f4ead6", "#a9b0b8", "#8c95a0", "#f1e7d0"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f9a94", "#14736f", "#bfe2dd"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#7a5cc0", "#5b41a0", "#d6cbee"
AMBAR, CORAL, CIAN, LILA, LILA_2 = "#f0a73c", "#e5604d", "#16c3dc", "#b7a3dc", "#9a84c6"
GOMA, GOMA_2, ACERO, ACERO_2 = "#33465c", "#5b7088", "#9fb2c4", "#7b91a6"
PELO, CASTANO, COBRE = "#231f26", "#5a3425", "#8a4a2c"
PIEL_1, PIEL_2, PIEL_3 = "#e0a67c", "#8f5b3e", "#e8b894"
HOJA, HOJA_2, MADERA, MADERA_2 = "#4f9070", "#74b08c", "#c99b66", "#94683f"

# La pared y sus dos ventanillas.
CX_T, CX_V = -0.12, 1.82
PARED_Y, PARED_F = 0.75, 0.14  # cara delantera y fondo
HUECO, REPISA_Z, DINTEL_Z, ALTO_Z = 0.74, 1.1, 2.28, 2.92
# La persiana: nueve lamas que se recogen detrás del dintel.
LAMAS, PASO_L, BARRA, RECOGE, TODO = 9, 0.135, 0.07, 2.45, 1.3
# La cinta: por dónde va la carta, apoyada en la barandilla de atrás.
CINTA_0, CINTA_1, CINTA_Y, CINTA_Z = -1.72, 2.4, 0.17, 0.95
CARTA_L, CARTA_H, VENCE = 0.66, 0.45, -10.0
CAR_Y, CAR_Z = 0.2, CINTA_Z + 0.014
INICIO, ANTE_T, ANTE_V, MEDIA = -1.2, CX_T - 0.3, CX_V - 0.3, -0.8
# Paletas, carteles, campanas, reloj, cordones y lupa.
EJE_P, LARGO_P, R_P, PALETA_Y, TUMBADA = 2.6, 0.66, 0.29, 1.06, 94.0
CARTEL_X, CARTEL_L, CARTEL_H, CARTEL_Y = 0.385, 0.66, 0.84, 0.82
CAMPANA_T, CAMPANA_V, CAMPANA_Y, CAMPANA_Z, BORLA = -1.33, 0.83, 0.22, 2.1, 0.6
RELOJ, R_RELOJ = (CX_T - 0.43, 0.45, 3.19), 0.35
TIRO_X, TIRO_Y, TIRO_Z = -0.6, 0.97, 2.18
LUPA_Y, R_LUPA = -0.42, 0.5
VUELCO = 90.0 - ALTURA_C
PEANA, PEANA_Z = (-2.1, 0.05), 0.49
HOMBRO, BRAZO, CADERA = (0.28, -0.02, 0.86), 0.54, 0.48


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


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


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


def alzados(tumbado, *tramos):
    """Función de la pose: de `tumbado` a 0 grados, con peso, en cada tramo (inicio, fin, hasta qué pose aguanta)."""
    listos = [(a, b, c, dict(valores_gesto(a, b, tumbado, 0.0, 0.03, 0.09))) for a, b, c in tramos]

    def valor(f):
        for a, b, c, tabla in listos:
            if a <= f <= c:
                return tabla[min(f, b)]
        return tumbado
    return valor


def temblor(*tramos):
    """Vaivén que se apaga: 1 como mucho, y cero fuera de los tramos [(primera, última)]."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                t = (f - a) / (b - a)
                return sin(3 * pi * t) * (1 - t)
        return 0.0
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# La carta: origen en el centro de su canto de abajo -------------------------------------------------

EN_MANO, EN_ALTO = (-1.56, -0.16, 1.0), (-1.64, -0.2, 1.1)
EN_CINTA, TRAS_T, TRAS_V, PARADA, PASADA = ((x, CAR_Y, CAR_Z) for x in (INICIO, ANTE_T, ANTE_V, MEDIA, MEDIA + 0.07))
CARTA = pista(
    (1, EN_MANO), (3, EN_ALTO), (6, EN_CINTA), (10, TRAS_T), (35, TRAS_T), (41, TRAS_V), (62, TRAS_V),
    (63, TRAS_T), (65, TRAS_T), (72, TRAS_V), (88, TRAS_V), (96, EN_CINTA), (99, EN_MANO), (101, EN_MANO),
    (103, EN_ALTO), (105, EN_CINTA), (108, PASADA), (109, PARADA), (134, PARADA),
    (135, EN_CINTA), (140, EN_CINTA), (145, TRAS_T), (157, TRAS_T), (161, TRAS_V), (FIN, TRAS_V),
)
_MENEO_C = temblor((8, 11), (13, 20), (39, 42), (44, 51), (70, 74), (107, 111), (160, 166))


def balanceo(f):
    """Cabeceo de la carta en grados: al frenar y al recibir la mano."""
    return 6.0 * _MENEO_C(f)


def sitio_carta(f):
    x, y, z = CARTA(f)
    return x, y, z + CARTA_L / 2 * abs(sin(deg(balanceo(f))))


def en_carta(p, f):
    """Punto de la escena de un punto de la carta (x a la derecha, z hacia arriba)."""
    y, z = gira(p[1:], VENCE)
    z, x = gira((z, p[0]), balanceo(f))
    return suma((x, y, z), sitio_carta(f))


def rueda(f):
    """Lo que ha corrido la cinta: va con la carta mientras la lleva."""
    return max(INICIO, CARTA(f)[0])


# Las ventanillas -------------------------------------------------------------------------------------

# Cuánto está subida cada persiana, en unidades. Los tirones de `nadie` y `rastro` la levantan un palmo y cae.
SUBE_T = pista((1, TODO), (100, TODO), (101, 0.0), (123, 0.0), (125, 0.2), (126, 0.0), (128, 0.15), (129, 0.0),
               (131, 0.08), (132, 0.0), (147, 0.0), (151, TODO))
SUBE_V = pista((1, TODO), (75, TODO), (86, 0.0), (124, 0.0), (126, 0.2), (127, 0.0), (129, 0.15), (130, 0.0),
               (132, 0.08), (133, 0.0), (159, 0.0), (161, 0.18), (162, 0.0), (163, 0.12), (164, 0.0), (165, 0.06),
               (166, 0.0))
# Paletas: tumbadas, detrás de la pared; 0 grados, en alto. Carteles: 90, abatidos dentro; 0, de pie tras la repisa.
SUBIDA_T, SUBIDA_V = alzados(TUMBADA, (15, 21, 32), (91, 98, 100), (149, 155, FIN)), alzados(TUMBADA, (46, 52, 62))
ALZA_T, ALZA_V = alzados(90.0, (22, 29, 32)), alzados(90.0, (53, 60, 62))
# El cordón del que tira cada empleado.
TIRA_T = pista((15, 0.0), (18, -0.2), (21, 0.0), (91, 0.0), (94, -0.2), (97, 0.0), (149, 0.0), (152, -0.2),
               (155, 0.0))
TIRA_V = pista((46, 0.0), (49, -0.2), (52, 0.0))
# La campana de la turquesa: hacia la persona, positivo.
TOCA = pista((1, 0.0), (114, 0.0), (116, 24.0), (118, -21.0), (120, 12.0), (121, -4.0), (122, 0.0))


def en_cartel(cx, alza_, x, z, f, fuera=0.0):
    """Punto del cartel: `x` desde su centro y `z` desde la bisagra."""
    y, alto = gira((-fuera, z), -alza_(f))
    return cx + CARTEL_X + x, CARTEL_Y + y, REPISA_Z + 0.03 + alto


def en_borla(f):
    """La borla de la campana, de la que tira la persona."""
    a = deg(TOCA(f))
    return CAMPANA_T - BORLA * sin(a), CAMPANA_Y, CAMPANA_Z - BORLA * cos(a)


LUPA_0, LUPA_1 = (-2.0, LUPA_Y, 2.82), (-2.06, LUPA_Y, 2.94)


def lupa(f):
    """Centro de la lente: baja de lo alto y después va pegada a la carta, vista desde la cámara."""
    x, y, z = CARTA(f)
    sobre = x, LUPA_Y, z + CARTA_H / 2 + (y + 0.04 - LUPA_Y) * tan(deg(ALTURA_C))
    if f <= 137:
        return mezcla(LUPA_0, LUPA_1, suave(max(0, f - 135) / 2))
    return mezcla(LUPA_1, sobre, suave(min(1, (f - 137) / 3)))


# Las personas ----------------------------------------------------------------------------------------


class Guion:
    """Papel de una persona: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, talla, piso, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.talla, self.piso, self.anda, self.manos = talla, piso, anda, manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def pierna(self, f):
        """Apertura de las piernas en grados: con los pies juntos al empezar y al acabar cada paso."""
        for a, b in self.anda:
            if a < f < b:
                return 22 * sin(2 * pi * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return self.piso + self.sube(f)

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / self.talla, y / self.talla, (p[2] - self.suelo(f)) / self.talla - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, baja = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * self.talla, y * self.talla), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * self.talla

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el tronco."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        largo = max(hypot(*d), 0.6 * BRAZO)  # entre dos gestos, el brazo no se encoge: la mano da un rodeo
        if a[1:] != b[1:]:  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.3 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def _canto(f):
    return en_carta((-CARTA_L / 2 - 0.03, -0.02, 0.12), f)


def _dorso(f):
    return en_carta((-0.17, 0.075, 0.3), f)


def _sobre(f):
    return en_carta((0.1, 0.02, CARTA_H + 0.055), f)


def _tiro_t(f):
    return CX_T + TIRO_X, TIRO_Y, TIRO_Z + TIRA_T(f)


def _tiro_v(f):
    return CX_V + TIRO_X, TIRO_Y, TIRO_Z + TIRA_V(f)


def _esquina_t(f):
    return en_cartel(CX_T, ALZA_T, -0.22, CARTEL_H + 0.05, f)


def _esquina_v(f):
    return en_cartel(CX_V, ALZA_V, -0.22, CARTEL_H + 0.05, f)


CAE_I, CAE_D = (-0.38, -0.08, 0.35), (0.38, -0.08, 0.35)
JUNTA_I, JUNTA_D = (-0.06, -0.3, 0.66), (0.09, -0.3, 0.68)
BOLSO_I, BOLSO_D, PECHO_I, PECHO_D = (-0.25, -0.17, 0.5), (0.25, -0.17, 0.5), (-0.13, -0.28, 0.82), (0.13, -0.28, 0.82)
ABRE_I, ABRE_D = (-0.7, -0.26, 1.06), (0.7, -0.26, 1.06)
FRENTE_P, SALUDA = (0.1, -0.25, 1.24), (0.4, -0.4, 0.95)
P0, P1, P2 = PEANA, (-1.97, 0.02), (-2.0, 0.07)

PERSONA = Guion(
    0.815, PEANA_Z,
    cuerpo=((1, P0), (3, P0), (6, P2), (8, P2), (11, P0), (91, P0), (94, P2), (96, P2), (99, P0), (103, P0), (105, P2),
            (107, P2), (110, P0), (112, P0), (114, P1), (123, P1), (126, P0)),
    rumbo=((1, 44), (11, 48), (21, 48), (24, 18), (32, 18), (33, 44), (52, 44), (55, 16), (62, 16), (63, 40), (74, 40),
           (78, 26), (87, 26), (91, 44), (99, 32), (100, 32), (101, 44), (111, 48), (114, 54), (122, 48), (126, 14),
           (134, 14), (135, 34), (145, 46)),
    sube=((1, 0.0), (22, 0.0), (23, 0.05), (25, 0.0), (53, 0.0), (55, 0.07), (57, 0.0), (76, 0.0), (78, 0.07),
          (80, 0.0), (126, 0.0), (128, 0.08), (130, 0.0), (147, 0.0), (149, 0.07), (151, 0.0)),
    # Tronco: adelante, de lado (+ hacia su izquierda) y lo que baja.
    tronco=((1, (0, 0, 0)), (3, (-8, -3, 0)), (6, (16, 2, 0.02)), (8, (16, 2, 0.02)), (11, (0, 0, 0)), (21, (0, 0, 0)),
            (24, (4, -9, 0)), (26, (4, 9, 0)), (28, (4, -9, 0)), (30, (6, 0, 0)), (32, (6, 0, 0)),
            (33, (0, 0, 0)), (38, (8, 4, 0)), (42, (0, 0, 0)), (53, (0, 0, 0)), (55, (-9, 0, 0)), (58, (13, -5, 0.03)),
            (60, (10, -4, 0.02)), (62, (10, -4, 0.02)),
            (63, (0, 0, 0)), (69, (9, 4, 0)), (74, (2, 0, 0)), (77, (-7, 0, 0)), (82, (3, -7, 0)), (87, (3, 0, 0)),
            (91, (-3, 0, 0)), (95, (15, 2, 0)), (99, (0, 0, 0)), (101, (0, 0, 0)),
            (103, (-8, -3, 0)), (105, (16, 2, 0.02)), (107, (14, 2, 0)), (110, (5, 0, 0)),
            (112, (5, 0, 0)), (114, (14, 4, 0)), (116, (2, -6, 0.05)), (119, (0, 0, 0)), (123, (0, 0, 0)),
            (126, (5, 0, 0)), (130, (-9, 0, 0)), (132, (-6, 0, 0)), (134, (-6, 0, 0)),
            (135, (0, 0, 0)), (138, (-9, 0, 0)), (142, (6, 4, 0)), (145, (0, 0, 0)), (157, (0, 0, 0)), (161, (9, 5, 0)),
            (165, (6, 3, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (8, 0, -6)), (3, (-4, 0, 6)), (6, (12, 0, 14)), (11, (-4, 0, 22)), (21, (-6, 0, 22)),
            (24, (14, 0, -16)),
            (26, (14, 0, 18)), (28, (14, 0, -16)), (30, (-4, 0, 36)), (32, (-4, 0, 36)), (33, (-2, 0, 10)),
            (38, (-4, 0, 30)), (52, (-8, 0, 34)), (55, (-12, 0, 30)), (58, (14, -6, 12)), (62, (14, -6, 12)),
            (63, (0, 0, 20)), (70, (-4, 0, 34)), (74, (-4, 0, 34)), (78, (-20, 0, 24)), (82, (-16, 12, 30)),
            (87, (-10, 0, 40)), (91, (0, 0, 26)), (95, (10, 0, 10)), (98, (16, 0, 0)), (100, (16, 0, 0)),
            (101, (8, 0, -6)), (103, (-4, 0, 6)), (105, (12, 0, 14)), (110, (6, 0, 24)), (112, (-8, 0, 14)),
            (116, (-16, 0, 10)), (119, (-10, 0, 34)), (122, (-10, 0, 34)), (126, (-6, 0, 52)), (130, (-8, 12, 14)),
            (134, (-8, 12, 14)), (135, (-24, 0, 10)), (140, (6, 0, 20)), (145, (-4, 0, 28)), (149, (-12, 0, 28)),
            (156, (-4, 0, 28)), (161, (-4, 0, 36))),
    anda=((3, 6), (8, 11), (91, 94), (96, 99), (102, 105), (107, 110), (112, 114), (123, 126)),
    manos={
        -1: ((1, "e", _canto), (4, "e", _canto), (8, "c", CAE_I), (21, "c", CAE_I), (24, "c", BOLSO_I),
             (26, "c", PECHO_I), (28, "c", BOLSO_I), (32, "c", BOLSO_I), (33, "c", CAE_I),
             (37, "c", JUNTA_I), (52, "c", JUNTA_I), (55, "c", (-0.55, -0.25, 0.75)), (59, "c", CAE_I),
             (62, "c", CAE_I), (63, "c", JUNTA_I), (76, "c", JUNTA_I), (79, "c", BOLSO_I), (88, "c", BOLSO_I),
             (92, "c", (-0.3, -0.5, 0.8)), (98, "e", _canto), (103, "e", _canto), (107, "c", CAE_I), (123, "c", CAE_I),
             (127, "c", JUNTA_I), (130, "c", ABRE_I), (134, "c", ABRE_I), (135, "c", CAE_I),
             (138, "c", (-0.5, -0.35, 0.95)), (143, "c", CAE_I), (157, "c", CAE_I), (161, "c", JUNTA_I)),
        1: ((1, "e", _dorso), (7, "e", _dorso), (11, "c", JUNTA_D), (21, "c", JUNTA_D), (24, "c", PECHO_D),
            (26, "c", BOLSO_D), (28, "c", PECHO_D), (30, "c", BOLSO_D), (32, "c", BOLSO_D), (33, "c", CAE_D),
            (37, "c", JUNTA_D), (52, "c", JUNTA_D), (55, "c", (0.5, -0.35, 1.0)), (58, "c", FRENTE_P),
            (62, "c", FRENTE_P), (63, "c", JUNTA_D), (78, "c", JUNTA_D), (82, "c", (0.36, -0.42, 1.0)),
            (86, "c", JUNTA_D), (88, "c", JUNTA_D), (92, "c", (0.3, -0.5, 0.9)), (96, "e", _dorso), (105, "e", _dorso),
            (109, "c", JUNTA_D), (112, "c", JUNTA_D), (114, "e", en_borla), (116, "e", en_borla), (119, "c", SALUDA),
            (123, "c", SALUDA), (127, "c", JUNTA_D), (130, "c", ABRE_D), (134, "c", ABRE_D), (135, "c", CAE_D),
            (140, "c", (0.45, -0.5, 0.85)), (145, "c", JUNTA_D), (147, "c", JUNTA_D), (150, "c", (0.5, -0.4, 1.12)),
            (155, "c", JUNTA_D)),
    },
)

MESA_I, MESA_D = (-0.3, -0.33, 0.33), (0.3, -0.33, 0.33)  # las manos, en la repisa
DENTRO_I, DENTRO_D = (-0.3, -0.14, 0.5), (0.3, -0.14, 0.5)  # y detrás de la persiana cerrada
AVISA, PASA_D, CRUZA = (0.34, -0.5, 1.12), (0.72, -0.42, 0.98), (-0.02, -0.56, 0.82)
OFRECE_I, OFRECE_D, VISERA = (-0.52, -0.42, 1.0), (0.6, -0.36, 1.0), (0.17, -0.26, 1.2)


def empleado(cx, **papel):
    return Guion(0.9, 0.913, cuerpo=((1, (cx - 0.33, 1.0)),), rumbo=((1, 0),), anda=(), **papel)


TURNO_T = empleado(
    CX_T,
    sube=((1, 0.0), (88, 0.0), (90, 0.05), (92, 0.0)),
    tronco=((1, (4, 0, 0)), (6, (4, -6, 0)), (10, (-6, 0, 0)), (12, (-6, 0, 0)), (14, (30, 2, 0.02)),
            (16, (26, 0, 0.02)),
            (18, (22, -4, 0.02)), (21, (22, 0, 0)), (24, (4, -4, 0)), (28, (6, 7, 0)), (30, (6, 5, 0)), (32, (6, 5, 0)),
            (33, (28, 2, 0.02)), (35, (12, -6, 0)), (38, (14, 12, 0)), (42, (8, 8, 0)), (52, (8, 8, 0)),
            (56, (8, -7, 0)),
            (60, (8, -5, 0)), (62, (8, -5, 0)),
            (63, (28, 2, 0.02)), (65, (12, -6, 0)), (68, (14, 12, 0)), (74, (8, 6, 0)), (78, (18, 14, 0)),
            (84, (18, 14, 0)), (87, (4, 0, 0)), (88, (4, 0, 0)), (90, (-4, 0, -0.06)), (92, (2, 0, 0)),
            (94, (20, -6, 0)),
            (97, (4, -6, 0)), (99, (4, -4, 0)), (100, (4, -4, 0)),
            (101, (0, 0, 0)), (147, (0, 0, 0)), (151, (12, 0, 0)), (155, (4, 0, 0)), (157, (4, 0, 0)),
            (161, (12, 10, 0)),
            (165, (8, 8, 0))),
    cabeza=((1, (0, 0, -34)), (6, (4, 0, -34)), (10, (12, 0, -12)), (14, (-14, 0, -12)), (17, (-20, 0, -18)),
            (21, (-10, 0, -36)), (24, (4, 0, 20)), (28, (0, 0, -36)), (32, (0, 0, -36)),
            (33, (-16, 0, -8)), (36, (-4, 0, 36)), (52, (-4, 0, 36)), (56, (0, 8, -32)), (62, (0, 8, -32)),
            (63, (-16, 0, -8)), (66, (-4, 0, 36)), (74, (-4, 0, 36)), (78, (-8, 0, 44)), (84, (-8, 0, 44)),
            (87, (-6, 0, 0)), (90, (-4, 16, -26)), (92, (-4, 16, -26)), (95, (0, 0, -34)), (100, (4, 0, -34)),
            (101, (0, 0, 0)), (147, (0, 0, 0)), (151, (4, 0, -30)), (155, (-4, 0, -8)), (157, (0, 0, 0)),
            (161, (-4, 0, 38))),
    manos={
        -1: ((1, "c", MESA_I), (12, "c", MESA_I), (15, "e", _tiro_t), (18, "e", _tiro_t), (21, "c", MESA_I),
             (52, "c", MESA_I), (56, "c", OFRECE_I), (60, "c", MESA_I), (87, "c", MESA_I), (90, "c", OFRECE_I),
             (92, "e", _tiro_t), (94, "e", _tiro_t), (98, "c", MESA_I), (100, "c", MESA_I), (101, "c", DENTRO_I),
             (147, "c", DENTRO_I), (149, "e", _tiro_t),
             (152, "e", _tiro_t), (156, "c", MESA_I)),
        1: ((1, "c", MESA_D), (5, "c", MESA_D), (10, "c", AVISA), (12, "c", AVISA), (14, "e", _sobre),
            (21, "e", _sobre),
            (24, "c", AVISA), (29, "e", _esquina_t), (32, "e", _esquina_t), (33, "e", _sobre), (35, "c", CRUZA),
            (38, "c", PASA_D), (42, "c", MESA_D), (62, "c", MESA_D), (63, "e", _sobre), (65, "c", CRUZA),
            (68, "c", PASA_D), (73, "c", MESA_D), (75, "c", MESA_D), (78, "c", VISERA), (84, "c", VISERA),
            (87, "c", MESA_D), (90, "c", OFRECE_D), (91, "c", OFRECE_D), (95, "c", CRUZA), (99, "c", MESA_D),
            (100, "c", MESA_D), (101, "c", DENTRO_D), (150, "c", DENTRO_D), (154, "c", MESA_D), (157, "c", MESA_D),
            (161, "c", PASA_D)),
    },
)

TURNO_V = empleado(
    CX_V,
    sube=((1, 0.0),),
    tronco=((1, (4, 0, 0)), (33, (4, 0, 0)), (36, (4, -6, 0)), (41, (-6, 0, 0)), (43, (-6, 0, 0)), (45, (30, 2, 0.02)),
            (47, (26, 0, 0.02)), (49, (22, -4, 0.02)), (52, (22, 0, 0)), (55, (4, -4, 0)), (59, (6, 7, 0)),
            (60, (6, 5, 0))),
    cabeza=((1, (0, 0, -24)), (33, (0, 0, -24)), (37, (4, 0, -36)), (41, (12, 0, -12)), (45, (-14, 0, -12)),
            (48, (-20, 0, -18)), (52, (-8, 0, -38)), (55, (4, 0, 20)), (59, (0, 0, -38))),
    manos={
        -1: ((1, "c", MESA_I), (43, "c", MESA_I), (46, "e", _tiro_v), (49, "e", _tiro_v), (52, "c", MESA_I)),
        1: ((1, "c", MESA_D), (36, "c", MESA_D), (41, "c", AVISA), (43, "c", AVISA), (45, "e", _sobre),
            (52, "e", _sobre),
            (55, "c", AVISA), (60, "e", _esquina_v), (62, "e", _esquina_v), (63, "c", MESA_D)),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for quien, guion in (("persona", PERSONA), ("turquesa", TURNO_T), ("violeta", TURNO_V)):
        for lado in (-1, 1):
            for f in range(1, FIN + 1):
                a, b = guion.tramo_mano(lado, f)
                if a[1:] == b[1:] and a[1] == "e":
                    falta = hypot(*resta(guion.a_la_escena(guion.mano(lado, f), f), a[2](f)))
                    estira = guion.brazo(lado, f)[1][2]
                    if falta > 0.02 or estira > 1.35:
                        salida.append(f"{quien}, pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        proxy=(CX_T, 0.53, 2.6),
        web=(CX_V, 0.53, 2.6),
        persona=PERSONA.a_la_escena((0, -0.1, 1.13), 1),
        medio=en_cartel(CX_T, ALZA_T, 0, CARTEL_H / 2, 32, 0.05),
        fondo=en_cartel(CX_V, ALZA_V, 0, CARTEL_H / 2, 62, 0.05),
        espera=(RELOJ[0], RELOJ[1] - 0.08, RELOJ[2]),
        nadie=(CAMPANA_T, CAMPANA_Y - 0.15, CAMPANA_Z - 0.24),
        rastro=(CX_V, 0.66, 1.75),
        foco=(CX_T - 0.15, 0.3, 1.45),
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


# Piezas ----------------------------------------------------------------------------------------------

EJE_X = (0, pi / 2, 0)


def chapa(par, contornos, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.012):
    """Pieza plana de un solo contorno (x, y); los demás son huecos u otras piezas. El canto crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, y) in zip(sp.points, contorno):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def marco(x, y, ancho, alto):
    """Contorno de un rectángulo por su centro."""
    return [(x + s * ancho / 2, y + t * alto / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def baldosa(x0, y0, lado, radio):
    """Una baldosa recortada por el borde redondo del suelo, o nada si queda fuera."""
    poli = [(x0, y0), (x0 + lado, y0), (x0 + lado, y0 + lado), (x0, y0 + lado)]
    for i in range(72):
        n = cos(pi * i / 36), sin(pi * i / 36)
        fuera = [p[0] * n[0] + p[1] * n[1] - radio for p in poli]
        nuevo = []
        for j, q in enumerate(poli):
            p, a, b = poli[j - 1], fuera[j - 1], fuera[j]
            if (a > 0) != (b > 0):
                nuevo.append(mezcla(p, q, a / (a - b)))
            if b <= 0:
                nuevo.append(q)
        poli = nuevo
        if len(poli) < 3:
            return None
    ancho = [max(p[i] for p in poli) - min(p[i] for p in poli) for i in (0, 1)]
    return poli if min(ancho) > 0.06 else None


def hacer_suelo(escena):
    """Damero crema y gris, redondo como la peana."""
    cyl(escena, (0, 0, S - 0.011), 2.66, 0.014, CREMA, 0.004, n=112)
    paso = 0.48
    losas = [baldosa((i - 0.5) * paso + 0.006, (j - 0.5) * paso + 0.006, paso - 0.012, 2.63)
             for i in range(-6, 7) for j in range(-6, 7) if (i + j) % 2]
    chapa(escena, [p for p in losas if p], 0.012, GRIS, (0, 0, S - 0.006), nombre="Baldosas grises", canto=0.003)


def hacer_pared(escena):
    """La pared mostaza, de un solo contorno, con los dos huecos, el zócalo y el tablón de la izquierda."""
    izq, der, bajo = -2.74, 2.76, 2.5
    arco = [(-1.36 + 0.3 * sin(pi * i / 20), bajo + 0.3 - 0.3 * cos(pi * i / 20)) for i in range(11)]
    fuera = [(izq, 0.37), (der, 0.37), (der, ALTO_Z), (-1.06, ALTO_Z), *reversed(arco), (izq, bajo)]
    huecos = [[(cx - HUECO, 1.02), (cx - HUECO, DINTEL_Z + 0.02), (cx + HUECO, DINTEL_Z + 0.02), (cx + HUECO, 1.02)]
              for cx in (CX_T, CX_V)]
    chapa(escena, [fuera, *huecos], PARED_F, MOSTAZA, (0, PARED_Y + PARED_F / 2, 0), FRONT, "Pared", 0.014)
    y = PARED_Y - 0.008
    borde = [(izq + 0.02, bajo + 0.018), *((x - 0.016, z + 0.016) for x, z in arco), (-1.076, ALTO_Z + 0.014)]
    line(escena, [(x, PARED_Y + 0.05, z) for x, z in borde], 0.026, MOSTAZA_3, "Remate")
    box(escena, ((izq + der) / 2, y - 0.012, 0.47), (der - izq - 0.02, 0.05, 0.2), CREMA, 0.014, name="Rodapié")
    box(escena, ((izq + der) / 2, y - 0.004, 0.94), (der - izq - 0.03, 0.045, 0.045), MOSTAZA_3, 0.012, name="Cenefa")
    chapa(escena, [marco(izq + 0.29 + i * 0.492, 0.745, 0.38, 0.23) for i in range(11)], 0.03, MOSTAZA_2,
          (0, y + 0.001, 0), FRONT, "Cuarterones", 0.01)
    # Tablón con papeles de renglones, encima de la persona.
    t = group("Tablón", escena, (-2.1, PARED_Y - 0.02, 2.08))
    box(t, Z, (0.92, 0.05, 0.62), MADERA_2, 0.016)
    box(t, (0, -0.02, 0), (0.82, 0.03, 0.52), MADERA, 0.008)
    for x, z, w, h, color in ((-0.24, 0.02, 0.26, 0.36, PORCELANA), (0.07, 0.08, 0.24, 0.26, NIEBLA),
                              (0.08, -0.15, 0.26, 0.13, CREMA), (0.31, 0.0, 0.14, 0.36, PORCELANA)):
        box(t, (x, -0.04, z), (w, 0.012, h), color, 0.004)
        chapa(t, [marco(x - 0.01, z + h / 2 - 0.07 - k * 0.07, w * (0.72 - 0.16 * (k % 2)), 0.012)
                  for k in range(int(h / 0.08))], 0.008, GRIS_2, (0, -0.048, 0), FRONT, "Renglones", 0.002)
        ball(t, (x, -0.05, z + h / 2 - 0.025), 0.018, TURQUESA, n=12)


def hacer_persiana(par, sube, color, filo):
    """Nueve lamas que bajan de detrás del dintel, una tras otra, y la barra con su tirador."""
    for i in range(LAMAS):
        g = group("Lama", par)
        box(g, Z, (2 * HUECO - 0.03, 0.022, PASO_L - 0.008), color, 0.008)
        box(g, (0, -0.011, -0.03), (2 * HUECO - 0.07, 0.014, 0.022), filo, 0.005)
        if i == 0:
            box(g, (0, -0.003, -PASO_L / 2 - BARRA / 2 + 0.002), (2 * HUECO - 0.02, 0.036, BARRA), brass(), 0.01)
            box(g, (0, -0.03, -PASO_L / 2 - BARRA / 2), (0.3, 0.03, 0.03), CARA, 0.01)
        cerrada = REPISA_Z + BARRA + 0.004 + (i + 0.5) * PASO_L
        graba(g, "location", lambda f, i=i, z=cerrada: (0, 0.672 + 0.005 * i, min(z + sube(f), RECOGE + 0.006 * i)))


def emblema_medio(par):
    """Dos flechas opuestas: quien está en medio."""
    puntas = [(-0.2, -0.022), (0.06, -0.022), (0.06, -0.06), (0.2, 0), (0.06, 0.06), (0.06, 0.022), (-0.2, 0.022)]
    for s in (-1, 1):
        chapa(par, [[(s * x, y) for x, y in puntas]], 0.03, PORCELANA, (0, 0, 0.065 * s), FRONT, "Flecha", 0.006)


def emblema_web(par):
    """Un globo de meridianos: la web."""
    cyl(par, Z, 0.115, 0.03, PORCELANA, 0.008, FRONT, n=40)
    for a in (-0.055, 0.0, 0.055):
        line(par, [(a * cos(pi * i / 16), -0.016, 0.1 * sin(pi * i / 16)) for i in range(-8, 9)], 0.006, VIOLETA_2)
    for z in (-0.045, 0.0, 0.045):
        q = (0.1 ** 2 - z ** 2) ** 0.5
        line(par, [(-q, -0.016, z), (q, -0.016, z)], 0.006, VIOLETA_2)


def hacer_ventanilla(escena, cx, sube, tonos, web):
    """Marco, dintel con su cajón de persiana, repisa, interior con estantes y la persiana."""
    color, oscuro, claro = tonos
    v = group("Ventanilla violeta" if web else "Ventanilla turquesa", escena, (cx, 0, 0))
    alto = DINTEL_Z - REPISA_Z
    for s in (-1, 1):
        box(v, (s * (HUECO + 0.05), 0.69, REPISA_Z + alto / 2 + 0.02), (0.1, 0.15, alto + 0.1), color, 0.018)
        box(v, (s * (HUECO + 0.05), 0.613, REPISA_Z + alto / 2), (0.03, 0.02, alto - 0.14), brass(), 0.005)
        box(v, (s * 0.56, 0.6, 0.955), (0.12, 0.3, 0.15), oscuro, 0.022)
        box(v, (s * (HUECO + 0.02), 1.26, 1.6), (0.03, 0.74, 1.28), claro, 0.006)
    box(v, (0, 0.665, 1.063), (2 * HUECO + 0.3, 0.5, 0.072), CREMA, 0.02, name="Repisa")
    box(v, (0, 0.413, 1.063), (2 * HUECO + 0.2, 0.02, 0.026), brass(), 0.006)
    # Interior: pared del fondo, estantes con carpetas y la mesa en la que descansa el cartel.
    box(v, (0, 1.665, 1.6), (2 * HUECO + 0.08, 0.05, 1.3), claro, 0.01)
    box(v, (0.39, 1.27, 1.045), (0.7, 0.72, 0.05), MADERA, 0.01)
    for k, z in enumerate((1.42, 1.78)):
        box(v, (0.3, 1.56, z), (0.8, 0.16, 0.03), PORCELANA, 0.008)
    for q, tono in enumerate((color, PORCELANA, oscuro)):  # carpetas, una pieza por color
        sitios = [(0.02 + i * 0.105, z, 0.2 + 0.035 * ((i * 3 + k) % 3)) for k, z in enumerate((1.437, 1.797))
                  for i in range(6) if (i + k) % 3 == q]
        chapa(v, [marco(x, z + h / 2, 0.06, h - 0.014) for x, z, h in sitios], 0.12, tono, (0, 1.555, 0), FRONT,
              "Carpetas", 0.007)
    # Cajón de la persiana: frente, mejillas y cornisa.
    c = group("Cajón", v)
    medio = (DINTEL_Z + ALTO_Z) / 2
    box(c, (0, 0.55, medio), (2 * HUECO + 0.26, 0.05, ALTO_Z - DINTEL_Z), color, 0.02)
    for s in (-1, 1):
        box(c, (s * (HUECO + 0.103), 0.655, medio), (0.04, 0.175, ALTO_Z - DINTEL_Z - 0.03), oscuro, 0.01)
        for z in (-0.2, 0.2):
            cyl(c, (s * 0.77, 0.522, medio + z), 0.028, 0.022, brass(), 0.006, FRONT, n=20)
    for z in (DINTEL_Z + 0.05, ALTO_Z - 0.07):
        box(c, (0, 0.523, z), (2 * HUECO - 0.08, 0.018, 0.022), brass(), 0.005)
    box(c, (0, 0.64, ALTO_Z + 0.022), (2 * HUECO + 0.34, 0.27, 0.06), CREMA, 0.02)
    (emblema_web if web else emblema_medio)(group("Emblema", c, (0.0, 0.512, medio - 0.01), Z, 1.5))
    if web:  # faldón de ondas
        for q, tono in enumerate((color, PORCELANA)):
            ondas = [[(-0.707 + i * 0.202 + 0.093 * cos(pi * j / 18), 0.093 * sin(pi * j / 18)) for j in range(36)]
                     for i in range(q, 8, 2)]
            chapa(c, ondas, 0.022, tono, (0, 0.607, DINTEL_Z + 0.02), FRONT, "Faldón", 0.006)
    meneo = temblor((124, 133), (160, 167)) if web else temblor((15, 21), (91, 98), (123, 132), (147, 155))
    graba(c, "location", lambda f: (0, 0, 0.035 * abs(meneo(f))))
    hacer_persiana(v, sube, color, oscuro)
    return v


def hacer_paleta(par, lado, subida, discos):
    """Brazo con el eje detrás de la pared; sube de estar tumbado hacia `lado`. Un disco liso por color."""
    g = group("Brazo de la paleta", par, (0.3, PALETA_Y, EJE_P))
    cyl(g, (0, 0, LARGO_P / 2 - 0.1), 0.032, LARGO_P - 0.2, brass(), 0.008, n=24)
    cyl(g, Z, 0.07, 0.07, CARA, 0.014, FRONT, n=32)
    for color, tramos in discos:
        d = group("Disco", g, (0, 0, LARGO_P))
        cyl(d, Z, R_P, 0.07, lit(color, 0.55), 0.018, FRONT, n=72)
        ring(d, (0, -0.03, 0), R_P - 0.012, 0.016, PORCELANA, rot=FRONT)
        visible(d, *tramos)
    graba(g, GIRO, lambda f: (0, deg(lado * subida(f)), 0))


def hacer_cartel(par, alza_):
    """Cartel abatible con una silueta y una llave en relieve: pide que te identifiques."""
    g = group("Cartel", par, (CARTEL_X, CARTEL_Y, REPISA_Z + 0.03))
    m = CARTEL_H / 2
    box(g, (0, 0, m), (CARTEL_L, 0.045, CARTEL_H), AMBAR, 0.02)
    box(g, (0, -0.02, m), (CARTEL_L - 0.09, 0.024, CARTEL_H - 0.09), MARFIL, 0.008)
    for s in (-1, 1):
        cyl(g, (s * 0.22, 0, 0.0), 0.022, 0.1, brass(), 0.005, EJE_X, n=18)
    hombros = [(0.19 * cos(pi * i / 20), 0.19 * sin(pi * i / 20)) for i in range(21)]
    chapa(g, [hombros], 0.04, CARA, (0, -0.042, 0.345), FRONT, "Hombros", 0.01)
    cyl(g, (0, -0.042, 0.65), 0.105, 0.04, CARA, 0.012, FRONT, n=40)
    k = group("Llave", g, (-0.02, -0.046, 0.19))
    ring(k, (-0.13, 0, 0), 0.062, 0.022, brass(), rot=FRONT)
    cyl(k, (0.06, 0, 0), 0.02, 0.27, brass(), 0.005, EJE_X, n=20)
    for x, h in ((0.1, 0.08), (0.165, 0.1)):
        box(k, (x, 0, -h / 2), (0.032, 0.034, h), brass(), 0.006)
    graba(g, GIRO, lambda f: (deg(-alza_(f)), 0, 0))


def hacer_tiro(par, tira):
    """Cordón con pera de latón, del que tira el empleado para subir la paleta."""
    g = group("Cordón", par)
    cyl(g, (TIRO_X, TIRO_Y, TIRO_Z + 0.33), 0.011, 0.6, CREMA, 0.002, n=12)
    cyl(g, (TIRO_X, TIRO_Y, TIRO_Z), 0.03, 0.1, brass(), 0.01, n=20, top=0.02)
    graba(g, "location", lambda f: (0, 0, tira(f)))


def hacer_campana(escena, x, color, giro_):
    """Campana de latón colgada de una escuadra que sale de la pared, con su cuerda y su borla."""
    y0 = PARED_Y + 0.01
    box(escena, (x, y0 - 0.02, CAMPANA_Z), (0.13, 0.05, 0.34), color, 0.014)
    box(escena, (x, (y0 + CAMPANA_Y) / 2 - 0.03, CAMPANA_Z + 0.07), (0.045, y0 - CAMPANA_Y + 0.05, 0.045), CARA, 0.01)
    line(escena, [(x, y0 - 0.04, CAMPANA_Z - 0.12), (x, 0.55, CAMPANA_Z - 0.02), (x, 0.42, CAMPANA_Z + 0.05)], 0.014,
         CARA, soft=True)
    g = group("Campana", escena, (x, CAMPANA_Y, CAMPANA_Z))
    ring(g, (0, 0, 0.012), 0.032, 0.011, CARA, rot=(pi / 2, 0, pi / 2))
    cyl(g, (0, 0, -0.045), 0.05, 0.05, brass(), 0.012, n=28)
    ball(g, (0, 0, -0.125), (0.115, 0.115, 0.085), brass(), n=36)
    cyl(g, (0, 0, -0.215), 0.175, 0.19, brass(), 0.012, n=56, top=0.112)
    ring(g, (0, 0, -0.308), 0.178, 0.018, brass(rims))
    ring(g, (0, 0, -0.17), 0.137, 0.007, color)
    ball(g, (0, 0, -0.325), 0.042, CARA, n=18)
    cyl(g, (0, 0, -0.45), 0.01, 0.22, CREMA, 0.002, n=12)
    cyl(g, (0, 0, -BORLA), 0.04, 0.11, color, 0.014, n=22, top=0.024)
    graba(g, GIRO, lambda f: (0, deg(giro_(f)), 0))


def hacer_cinta(escena):
    """Cinta baja: bastidor con volantes de radios, goma con listones que corren, barandilla y patas."""
    largo, medio = CINTA_1 - CINTA_0, (CINTA_0 + CINTA_1) / 2
    box(escena, (medio, CINTA_Y, CINTA_Z - 0.04), (largo - 0.05, 0.44, 0.07), GOMA, 0.02, name="Goma")
    for s in (-1, 1):
        box(escena, (medio, CINTA_Y + s * 0.235, CINTA_Z - 0.055), (largo, 0.035, 0.12), PORCELANA, 0.014)
    box(escena, (medio, CINTA_Y - 0.256, CINTA_Z - 0.055), (largo - 0.1, 0.014, 0.03), CIAN, 0.005)
    for x in (CINTA_0 + 0.05, CINTA_1 - 0.05):
        box(escena, (x, CINTA_Y, CINTA_Z - 0.035), (0.13, 0.512, 0.16), ACERO, 0.03, name="Tope")
    n, vuelta = 14, largo - 0.14
    for i in range(n):
        g = box(escena, Z, (0.035, 0.42, 0.018), GOMA_2, 0.005, name="Listón")
        graba(g, "location", lambda f, i=i: (CINTA_0 + 0.07 + (i * vuelta / n + rueda(f) - INICIO) % vuelta, CINTA_Y,
                                             CINTA_Z + 0.003))
    line(escena, [(CINTA_0 + 0.1, 0.292, CINTA_Z + 0.17), (CINTA_1 - 0.1, 0.292, CINTA_Z + 0.17)], 0.015, brass(),
         "Barandilla")
    for i in range(5):
        cyl(escena, (CINTA_0 + 0.2 + i * (largo - 0.4) / 4, 0.298, CINTA_Z + 0.08), 0.011, 0.18, brass(), 0.002, n=12)
    for x in (CINTA_0 + 0.24, -0.1, 1.05, CINTA_1 - 0.2):
        for s in (-1, 1):
            cyl(escena, (x, CINTA_Y + s * 0.19, (S + CINTA_Z - 0.08) / 2), 0.032, CINTA_Z - 0.08 - S, ACERO_2, 0.006,
                n=20)
            cyl(escena, (x, CINTA_Y + s * 0.19, S + 0.016), 0.06, 0.03, CARA, 0.008, n=24)
    r, z = 0.19, CINTA_Z - 0.2
    for x in (-0.68, 0.48, 1.62):  # volantes que giran con la cinta
        cyl(escena, (x, CINTA_Y - 0.25, z), 0.03, 0.1, brass(rims), 0.006, FRONT, n=20)
        g = group("Volante", escena, (x, CINTA_Y - 0.31, z))
        ring(g, Z, r, 0.024, TURQUESA_2, rot=FRONT)
        for a in range(3):
            cyl(g, Z, 0.014, 2 * r - 0.03, PORCELANA, 0.003, (0, pi * a / 3, 0), n=12)
        cyl(g, (0, -0.012, 0), 0.045, 0.05, brass(), 0.01, FRONT, n=24)
        graba(g, GIRO, lambda f: (0, (rueda(f) - INICIO) / r, 0))


def hacer_carta(escena):
    """La petición: sobre marfil de canto cian, con solapa y sello liso."""
    g = group("Carta", escena)
    h = CARTA_H
    box(g, (0, 0, h / 2), (CARTA_L, 0.034, h), CIAN, 0.012)
    box(g, (0, -0.011, h / 2), (CARTA_L - 0.035, 0.03, h - 0.035), MARFIL, 0.008)
    a, b = CARTA_L / 2 - 0.03, h - 0.03
    chapa(g, [[(-a, b), (0, 0.17), (a, b)]], 0.014, "#e4d6b8", (0, -0.029, 0), FRONT, "Solapa", 0.004)
    line(g, [(-a, -0.037, b), (0, -0.037, 0.165), (a, -0.037, b)], 0.007, CIAN)
    cyl(g, (0, -0.041, 0.19), 0.055, 0.02, CIAN, 0.006, FRONT, n=32)
    chapa(g, [marco(-0.17, 0.1, 0.2, 0.014), marco(-0.2, 0.055, 0.14, 0.014)], 0.01, GRIS_2, (0, -0.028, 0), FRONT,
          "Renglones", 0.002)
    graba(g, "location", sitio_carta)
    graba(g, GIRO, lambda f: (deg(VENCE), deg(balanceo(f)), 0))


def hacer_reloj(escena):
    """Reloj grande que asoma sobre la turquesa: una vuelta entera mientras nadie contesta."""
    talla = pista((75, HIDE), (78, 1.06), (80, 1.0))
    x, y, z = RELOJ
    g = group("Reloj", escena, (x, y, z - R_RELOJ + 0.03))
    c = group("Esfera", g, (0, 0, R_RELOJ - 0.03))
    cyl(c, Z, R_RELOJ, 0.11, brass(), 0.026, FRONT, n=80)
    cyl(c, (0, -0.04, 0), R_RELOJ - 0.045, 0.05, PORCELANA, 0.01, FRONT, n=72)
    marcas = [[suma(gira(p, 30 * i), gira((0, 0.255), 30 * i))
               for p in (marco(0, 0, 0.026, 0.07) if i % 3 == 0 else marco(0, 0, 0.012, 0.04))] for i in range(12)]
    chapa(c, marcas, 0.014, CARA, (0, -0.066, 0), FRONT, "Marcas", 0.003)
    for nombre, largo, ancho, dy, color, vuelta in (
            ("Horaria", 0.15, 0.04, -0.074, CARA, pista((78, -60.0), (86, -30.0))),
            ("Minutero", 0.235, 0.032, -0.092, AMBAR, pista((78, 0.0), (86, 360.0)))):
        m = group(nombre, c, (0, dy, 0))
        box(m, (0, 0, largo / 2 - 0.025), (ancho, 0.014, largo + 0.05), color, 0.005)
        graba(m, GIRO, lambda f, v=vuelta: (0, deg(v(f)), 0))
    cyl(c, (0, -0.1, 0), 0.032, 0.03, brass(), 0.008, FRONT, n=24)
    for s in (-1, 1):
        cyl(g, (s * 0.16, 0.0, 0.0), 0.03, 0.1, CARA, 0.008, n=18)
    graba(g, "scale", lambda f: (talla(f) if 63 <= f <= 100 else HIDE,) * 3)
    meneo = temblor((77, 87))
    graba(c, GIRO, lambda f: (0, deg(7 * meneo(f)), 0))


def hacer_lupa(escena):
    """Lupa enorme de latón, sin cristal opaco, para que la carta se vea dentro."""
    ve = group("Lupa a la vista", escena)
    g = group("Lupa", ve, Z, (deg(VUELCO), 0, 0))
    ring(g, Z, R_LUPA, 0.045, brass())
    ring(g, (0, 0, 0.02), R_LUPA - 0.055, 0.016, PORCELANA)
    ring(g, Z, R_LUPA - 0.12, 0.014, PORCELANA, a0=0.6 * pi, a1=0.92 * pi)
    m = group("Mango", g, Z, (0, 0, deg(-52)))
    cyl(m, (R_LUPA + 0.09, 0, 0), 0.045, 0.14, brass(), 0.01, EJE_X, n=24)
    cyl(m, (R_LUPA + 0.33, 0, 0), 0.066, 0.36, MADERA_2, 0.024, EJE_X, n=32)
    cyl(m, (R_LUPA + 0.52, 0, 0), 0.07, 0.04, brass(), 0.012, EJE_X, n=32)
    graba(g, "location", lambda f: lupa(max(135, f)))
    meneo = temblor((138, 145), (146, 152), (160, 167))
    graba(m, GIRO, lambda f: (0, 0, deg(-52 + 10 * meneo(f))))
    visible(ve, (135, FIN))


def hacer_aro(escena):
    """Aro ámbar que rodea la ventanilla que no contesta, entre la barandilla y la repisa."""
    g = ring(escena, (CX_V + 0.04, 0.355, 1.83), 0.76, 0.04, lit(AMBAR, 0.9), "Aro ámbar", rot=FRONT)
    talla = pista((160, HIDE), (164, 1.04), (166, 1.0))
    graba(g, "scale", lambda f: (talla(f),) * 3)


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel, extra, pies=True):
    """Persona articulada que sigue su guion. Devuelve el soporte."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, guion.talla)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.1)
        if pies:
            box(p, (0, -0.04, -0.438), (0.15, 0.25, 0.084), ink, 0.035)
            graba(p, GIRO, lambda f, s=s: (deg(s * guion.pierna(f)), 0, 0))
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.2), 0.225, 0.48, torso, 0.08, top=0.2)
    if not pies:
        cyl(t, (0, 0, -0.08), 0.2, 0.3, CARA, 0.03)
    cyl(t, (0, 0, 0.465), 0.082, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.092, manga)
        cyl(b, (0, 0, -0.225), 0.066, 0.45, manga, 0.02, top=0.086)
        cyl(b, (0, 0, -0.435), 0.074, 0.04, brass(rims) if pies else CREMA, 0.01)
        ball(b, (0, 0, -BRAZO), 0.076, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, -0.19, 0.115), (0.026, 0.026, 0.03), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.155), (0.022, 0.014, 0.03), ink, n=14)
    extra(t, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return ve


def aire_navegante(t, n):
    """Media melena, cuello vuelto, bolsillos y bandolera."""
    ball(n, (0, 0.1, 0.07), (0.205, 0.15, 0.2), CASTANO)
    cyl(t, (0, 0, 0.43), 0.118, 0.07, CREMA, 0.022)
    line(t, [(-0.2, -0.12, 0.33), (-0.04, -0.222, 0.2), (0.14, -0.19, 0.06), (0.215, -0.09, 0.0)], 0.016, LILA_2,
         soft=True)
    for s in (-1, 1):
        box(t, (s * 0.115, -0.2, 0.08), (0.12, 0.035, 0.1), LILA_2, 0.014, (0, 0, deg(28 * s)))
    cyl(t, (0, 0, 0.0), 0.232, 0.05, LILA_2, 0.014)


def aire_ventanilla(pelo, chaleco, oscuro, mono):
    """Chaleco con botones, cuello de camisa, visera de ventanilla y, si toca, un moño."""
    def viste(t, n):
        cyl(t, (0, 0, 0.43), 0.112, 0.06, CREMA, 0.02)
        box(t, (0, -0.2, 0.25), (0.07, 0.04, 0.28), CREMA, 0.01, (deg(-4), 0, 0))
        for z in (0.15, 0.24, 0.33):
            ball(t, (0.0, -0.22 - 0.07 * (0.25 - z), z), 0.016, brass(), n=12)
        for s in (-1, 1):
            box(t, (s * 0.125, -0.19, 0.13), (0.1, 0.03, 0.08), oscuro, 0.01, (0, 0, deg(30 * s)))
        cyl(n, (0, 0.035, 0.265), 0.212, 0.045, oscuro, 0.012, n=48)
        cyl(n, (0, -0.1, 0.25), 0.175, 0.022, chaleco, 0.008, (deg(10), 0, 0), n=40)
        if mono:
            ball(n, (0, 0.1, 0.43), 0.095, pelo, n=24)
            ring(n, (0, 0.09, 0.375), 0.055, 0.018, brass())
    return viste


def hacer_contexto(escena):
    """Delante, un banco con un gato que sigue la carta con la mirada, y una planta que se mece."""
    b = group("Banco", escena, (-0.75, -1.5, S))
    box(b, (0, 0, 0.3), (1.35, 0.42, 0.07), MADERA, 0.024)
    for s in (-1, 1):
        box(b, (s * 0.5, 0, 0.135), (0.09, 0.34, 0.27), TURQUESA_2, 0.02)
        box(b, (0, s * 0.07, 0.337), (1.25, 0.012, 0.006), MADERA_2, 0.002)
    box(b, (0, 0, 0.14), (0.94, 0.05, 0.06), TURQUESA_2, 0.014)
    g = group("Gato", b, (-0.12, 0, 0.335))
    ball(g, (-0.05, 0, 0.13), (0.27, 0.15, 0.135), NIEBLA, n=32)
    ball(g, (0.15, 0.0, 0.15), (0.12, 0.13, 0.15), NIEBLA, n=28)
    for s in (-1, 1):
        ball(g, (0.24, s * 0.06 - 0.02, 0.03), (0.075, 0.038, 0.034), PORCELANA, n=18)
    for x in (-0.18, -0.08, 0.02):  # rayas del lomo
        r = 0.135 * (1 - ((x + 0.05) / 0.27) ** 2) ** 0.5
        ring(g, (x, 0, 0.13), r + 0.004, 0.012, ACERO_2, a0=0.2 * pi, a1=0.8 * pi, rot=(pi / 2, 0, pi / 2))
    cab = group("Cabeza del gato", g, (0.19, -0.02, 0.3))
    ball(cab, Z, (0.118, 0.105, 0.1), NIEBLA, n=28)
    for s in (-1, 1):
        cyl(cab, (s * 0.066, 0.01, 0.1), 0.042, 0.085, ACERO, 0.006, (0, deg(14 * s), 0), n=16, top=0.006)
        ball(cab, (s * 0.043, -0.094, 0.018), (0.016, 0.01, 0.02), ink, n=12)
    ball(cab, (0, -0.1, -0.022), (0.036, 0.022, 0.024), PORCELANA, n=14)
    graba(cab, GIRO, lambda f: (deg(-14), 0, deg(max(-62, min(66, 34 * (CARTA(f)[0] + 0.68))))))
    cola = group("Cola", g, (-0.29, 0.02, 0.07))
    line(cola, [(0, 0, 0), (-0.13, -0.02, 0.01), (-0.2, -0.02, 0.12), (-0.16, -0.02, 0.25)], 0.034, ACERO, soft=True)
    meneo = temblor((3, 11), (14, 21), (24, 31), (36, 42), (45, 52), (55, 61), (66, 74), (77, 87), (89, 99), (104, 111),
                    (115, 122), (124, 133), (138, 145), (148, 156), (159, 166))
    graba(cola, GIRO, lambda f: (0, deg(20 * meneo(f)), deg(14 * meneo(f))))
    m = group("Maceta", escena, (2.05, -1.35, S))
    cyl(m, (0, 0, 0.15), 0.17, 0.3, CREMA, 0.022, n=48, top=0.225)
    ring(m, (0, 0, 0.29), 0.226, 0.018, brass())
    cyl(m, (0, 0, 0.294), 0.2, 0.02, MADERA_2, 0.004, n=40)
    mata = group("Mata", m, (0, 0, 0.29))
    for i in range(7):
        a, alto = 2.4 * i, 0.4 + 0.06 * (i % 3)
        r = 0.06 if i == 0 else 0.2 + 0.03 * (i % 2)
        x, y = r * cos(a), r * sin(a)
        line(mata, [(0.2 * x, 0.2 * y, 0), (0.55 * x, 0.55 * y, alto * 0.55), (x, y, alto * 0.9)], 0.011, HOJA,
             soft=True)
        ball(mata, (x, y, alto), (0.085, 0.06, 0.15), HOJA if i % 2 else HOJA_2, n=20)
    graba(mata, GIRO, lambda f: (0, deg(9 * meneo(f)), 0))


# Montaje ---------------------------------------------------------------------------------------------


def hacer_peana(escena):
    """El escalón redondo en el que está de pie la persona."""
    x, y = PEANA
    alto = PEANA_Z - S
    cyl(escena, (x, y, S + alto / 2), 0.42, alto, LILA_2, 0.024, n=72)
    ring(escena, (x, y, PEANA_Z - 0.03), 0.42, 0.012, brass())
    cyl(escena, (x, y, PEANA_Z), 0.36, 0.008, CREMA, 0.003, n=64)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    hacer_suelo(escena)
    hacer_pared(escena)
    hacer_cinta(escena)
    hacer_peana(escena)
    hacer_contexto(escena)
    v = hacer_ventanilla(escena, CX_T, SUBE_T, (TURQUESA, TURQUESA_2, TURQUESA_3), False)
    hacer_paleta(v, 1, SUBIDA_T, ((AMBAR, [(1, 32)]), (CORAL, [(63, 100)]), (mint, [(135, FIN)])))
    hacer_cartel(v, ALZA_T)
    hacer_tiro(v, TIRA_T)
    v = hacer_ventanilla(escena, CX_V, SUBE_V, (VIOLETA, VIOLETA_2, VIOLETA_3), True)
    hacer_paleta(v, -1, SUBIDA_V, ((AMBAR, [(1, 62)]),))
    hacer_cartel(v, ALZA_V)
    hacer_tiro(v, TIRA_V)
    eco, eco_v = temblor((15, 21), (91, 99), (149, 156)), temblor((46, 52), (82, 87))
    hacer_campana(escena, CAMPANA_T, TURQUESA, lambda f: TOCA(f) + 7 * eco(f))
    hacer_campana(escena, CAMPANA_V, VIOLETA, lambda f: 7 * eco_v(f))
    hacer_persona(escena, PERSONA, "Quien navega", LILA, LILA, CASTANO, PIEL_1, aire_navegante)
    medio = hacer_persona(escena, TURNO_T, "Empleado turquesa", TURQUESA, CREMA, PELO, PIEL_2,
                          aire_ventanilla(PELO, TURQUESA, TURQUESA_2, False), False)
    visible(medio, (1, 100), (135, FIN))
    web = hacer_persona(escena, TURNO_V, "Empleada violeta", VIOLETA, CREMA, COBRE, PIEL_3,
                        aire_ventanilla(COBRE, VIOLETA, VIOLETA_2, True), False)
    visible(web, (1, 62))
    hacer_carta(escena)
    hacer_reloj(escena)
    hacer_lupa(escena)
    hacer_aro(escena)
    return dict(ACCIONES)
