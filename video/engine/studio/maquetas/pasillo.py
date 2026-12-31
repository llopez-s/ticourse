"""Conectado, pero ¿a qué?: un pasillo con seis puertas, y lo que abre cada una según quién llega.

Una pared melocotón, ligeramente en arco, con zócalo y cornisa ciruela sobre un suelo de damero. En el centro, cuatro
puertas crema con farolillo; a la derecha, la acorazada gris con volante y dos barras en sus guías (la red de gestión);
a la izquierda, tras un pilar, la entrada aparte azul marino con frontón (la de administración). Detrás de cada puerta
hay una hornacina con algo dentro. Delante, una planta y un banco. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  todo       1 llega quien teletrabaja, con el portátil bajo el brazo, y se para ante las puertas  reposo 9-10
            11 se abren de golpe y en cadena las cuatro normales y la acorazada; da un respingo    reposo 22-23
            24 se vuelve, mira a los dos lados y abre los brazos                                   reposo 30-32
  filtra    33 le llega volando al pecho una chapa ámbar grande y se tambalea                      reposo 43-44
            45 portazo de la cuarta (50) y de la acorazada (54); las otras tres se cimbrean y
               encienden su farolillo menta en cadena                                              reposo 59-60
            61 señala la primera y da un paso hacia ella                                           reposo 67-70
  gestion   71 va hasta la acorazada y alarga la mano                                              reposo 81-82
            83 el volante gira solo y caen las dos barras (87 y 90)                                reposo 91-92
            93 empuja, choca (95), rebota y sale el disco coral                                    reposo 100-102
  admin    103 otra persona, con una llave grande, va a las puertas del personal: cae una valla
               delante (110) y la para                                                             reposo 113-114
           115 va hasta la entrada marino y mete la llave                                          reposo 123-124
           125 gira la llave: la puerta marino se abre y, a la vez, suben las barras               reposo 134-136
  robado   137 el intruso entra corriendo con el portátil robado y mira las tres abiertas          reposo 146-147
           148 se lanza contra la cuarta, choca (152) y rebota                                     reposo 156-157
           158 choca con la acorazada (160) y cae sentado (164); el portátil rueda por el suelo    reposo 168-170
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (7.4, 1.6, -16, 12)
ACCIONES = dict(todo=[1, 32], filtra=[33, 70], gestion=[71, 102], admin=[103, 136], robado=[137, 170])
# Puertas pasadas de abiertas, la chapa en el aire, el tambaleo, la barra alta, el disco pasado de tamaño, la valla en
# lo alto, la marino pasada de abierta, los dos choques del intruso y su vuelo.
EXTREMOS = [5, 15, 21, 28, 37, 41, 52, 65, 75, 86, 95, 98, 107, 119, 131, 141, 152, 154, 160, 162]
LATE_ANCHORS = {"persona": 9, "todo": 20, "filtra": 57, "gestion": 98, "robado": 166}

ANCHORS = {
    "puerta1": (-0.9605, 1.1473, 1.676),
    "puerta2": (-0.0727, 1.0286, 1.676),
    "puerta3": (0.784, 0.7668, 1.676),
    "acorazada": (2.1857, -0.2819, 1.316),
    "aparte": (-2.0173, 1.0181, 2.496),
    "persona": (-0.3103, -1.2634, 1.376),  # desde la 9 y en `filtra`
    "todo": (1.5865, 0.369, 1.476),  # la cuarta, recién abierta
    "filtra": (-0.1394, 0.8587, 2.676),  # un farolillo encendido
    "gestion": (2.0823, -0.404, 2.576),  # el disco coral
    "admin": (-2.1235, 1.0532, 1.576),
    "robado": (0.2514, -1.3725, 1.096),  # el intruso, ya sentado
    "foco": (0.0, 0.0, 1.6),
}

S = 0.376  # suelo: la tapa de las baldosas
FIN = ACCIONES["robado"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

MELOCOTON, CIRUELA, CIRUELA_2 = "#e8b795", "#6b3553", "#8a4c6d"
CREMA, CREMA_2, BALDOSA, BALDOSA_2 = "#f6ead6", "#e6d3b8", "#f3ece0", "#d5c5b8"
MARINO, MARINO_2, AZULADA = "#26345c", "#40558f", "#a9b7d3"
ACERO, ACERO_2, ACERO_3 = "#8b95a4", "#aeb8c5", "#5f6979"
VERDE, VERDE_2, HOJA, AMBAR = "#3f8f6c", "#2f7256", "#4f9a6a", "#f0a73c"
PELO, PIEL, GRAFITO, CARBON, SOMBRA, GRIS = "#2b2330", "#be7556", "#4a4f5c", "#3a3f4a", "#1c1f26", "#7b8494"
TINTA, MADERA, MADERA_2 = "#2f4f8f", "#c99b66", "#94683f"

RADIO, FRENTE = 5.5, 1.0  # el arco de la pared y dónde queda su cara en el centro
GRUESO, ALTO = 0.3, 2.88
HOJA_W, HOJA_H, VANO_H = 0.72, 1.8, 1.82
# Cada vano: centro sobre el arco, ancho de la puerta, bordes izquierdo y derecho del paño, lado de la bisagra.
VANOS = dict(
    aparte=(-2.33, HOJA_W, -0.475, 0.53, 1),
    n1=(-1.285, HOJA_W, -0.515, 0.45, -1),
    n2=(-0.385, HOJA_W, -0.45, 0.45, -1),
    n3=(0.515, HOJA_W, -0.45, 0.45, -1),
    n4=(1.415, HOJA_W, -0.45, 0.465, -1),
    acorazada=(2.33, 0.8, -0.45, 0.5, -1),
)
NORMALES = ("n1", "n2", "n3", "n4")
EP, BRAZO, HOMBRO = 0.8, 0.4, (0.24, -0.02, 0.86)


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


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def angulo(vano):
    return VANOS[vano][0] / RADIO * 180 / pi


def en_vano(vano, p):
    """Un punto del vano (x a lo largo de la pared, y hacia dentro, z desde el suelo), en la escena."""
    t = angulo(vano)
    x, y = gira(p[:2], -t)
    return RADIO * sin(deg(t)) + x, FRENTE - RADIO + RADIO * cos(deg(t)) + y, S + p[2]


def ante(vano, lejos, lado=0.0):
    """El sitio del suelo a `lejos` de la puerta, mirándola de frente."""
    return en_vano(vano, (lado, -lejos, 0))[:2]


def abierta(vano):
    """Lo que gira la hoja para quedar de canto hacia la cámara, volcada sobre la pared."""
    return 72.0 if vano == "aparte" else 101.0 - angulo(vano)


def portazo(a, b, desde, bota=8.0):
    """Coge impulso, se cierra acelerando y pega en `b`, con un rebote."""
    cierre = [(f, desde * (1 - ((f - a - 1) / (b - a - 1)) ** 2)) for f in range(a + 2, b)]
    return [(a, desde), (a + 1, desde + 7), *cierre, (b, 0.0), (b + 1, bota), (b + 2, bota * 0.4), (b + 3, 0.0)]


def cimbreo(a, reposo):
    return [(a, reposo), (a + 2, reposo - 30), (a + 4, reposo + 9), (a + 6, reposo - 3), (a + 7, reposo)]


# Las hojas. Cada acción fija su arranque, así que los cortes no se interpolan.
ABREN = dict(zip((*NORMALES, "acorazada"), (11, 13, 14, 16, 17)))
VAIVEN = dict(n3=50, n2=51, n1=52)


def _hoja(vano):
    a = abierta(vano)
    if vano == "aparte":
        return pista((1, 0.0), *valores_gesto(127, 133, 0.0, a, 0.03, 0.14), (136, a), (137, 0.0))
    claves = [(1, 0.0), *valores_gesto(ABREN[vano], ABREN[vano] + 6, 0.0, a, 0.03, 0.13)]
    if vano in VAIVEN:
        return pista(*claves, *cimbreo(VAIVEN[vano], a))
    return pista(*claves, *(portazo(45, 50, a) if vano == "n4" else portazo(48, 54, a, 5.0)))


HOJAS = {v: _hoja(v) for v in VANOS}
LUCES = dict(n3=53, n2=55, n1=57)

# El volante y las barras de la acorazada.
VOLANTE_Z, BARRA_Y = 0.94, -0.23
BARRAS_Z = ((2.14, 0.5), (2.42, 1.38))  # recogida y echada
VOLANTE = pista((1, 0.0), *valores_gesto(83, 90, 0.0, 320.0, 0.08, 0.06), (102, 320.0), (103, 0.0),
                *valores_gesto(126, 132, 0.0, -300.0, 0.06, 0.06), (136, -300.0), (137, 0.0))


def _barra(i):
    arriba, abajo = BARRAS_Z[i]
    a, b, c = 83 + 3 * i, 87 + 3 * i, 129 - i
    baja = [(f, arriba + (abajo - arriba) * ((f - a) / (b - a)) ** 2) for f in range(a, b)]
    return pista((1, arriba), *baja, (b, abajo), (b + 1, abajo + 0.07), (b + 2, abajo),
                 *valores_gesto(c, c + 5, abajo, arriba, 0.03, 0.06), (136, arriba), (137, abajo))


BARRAS = [_barra(i) for i in (0, 1)]
DISCO = pista((94, HIDE), (95, 0.3), (98, 1.2), (100, 0.96), (101, 1.0))

# La valla que para a quien administra. Golpea el suelo en la 110.
VALLA = (-0.12, -0.42)
VALLA_CAE = valores_cae(105, 113, (*VALLA, S + 1.75), (*VALLA, S), 0.14)


# Las personas -----------------------------------------------------------------------------------------


CAIDA = {s: (s * 0.33, -0.07, 0.47) for s in (-1, 1)}
AGARRA = (-0.45, -0.1, 0.5)  # la mano que aprieta el portátil contra el cuerpo


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Papel:
    """Dónde está una persona, hacia dónde mira y a dónde van sus manos (medidas en el cuerpo) en cada pose."""

    def __init__(self, tramo, cuerpo, rumbo, cabeza, manos, anda, sube=((1, 0.0),), vuelco=((1, 0.0),),
                 sienta=((1, 0.0),), zancada=27, carga=()):
        self.tramo, self.anda, self.zancada, self.carga = tramo, anda, zancada, carga
        self.cuerpo, self.rumbo, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*cabeza)
        self.sube, self.vuelco, self.sienta = pista(*sube), pista(*vuelco), pista(*sienta)
        self.manos = {s: pista(*manos[s]) for s in (-1, 1)}

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return self.zancada * sin(t) * junta, 0.045 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def pierna(self, s, f):
        return s * self.marcha(f)[0] - 86 * self.sienta(f)

    def mano(self, s, f):
        """El brazo no se encoge entre dos gestos: la mano da un rodeo. El libre se balancea al andar."""
        x, y, z = self.manos[s](f)
        if s not in self.carga:
            y += s * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6)
        hombro = (s * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip((x, y, z), hombro))
        falta = max(1, 0.82 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, s, f):
        d = tuple(q - h for q, h in zip(self.mano(s, f), (s * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)

    def en_escena(self, p, f):
        y, z = gira(p[1:], self.vuelco(f))
        return suma((*gira((p[0] * EP, y * EP), self.rumbo(f)), self.suelo(f) + z * EP), (*self.cuerpo(f), 0))


CENTRO, ATRAS, PASO = (0.05, -1.3), (0.05, -1.45), (-0.3, -1.05)
MIRA_V, CHOCA_V, FUERA_V = ante("acorazada", 0.86, -0.42), ante("acorazada", 0.5, -0.3), ante("acorazada", 1.35, -0.8)

TELE = Papel(
    (1, 102),
    cuerpo=((1, (-1.95, -1.0)), (8, CENTRO), (12, CENTRO), (15, ATRAS), (24, ATRAS), (28, CENTRO), (39, CENTRO),
            (41, (0.1, -1.1)), (43, CENTRO), (61, CENTRO), (65, PASO), (71, PASO), (80, MIRA_V), (92, MIRA_V),
            (93, suma(MIRA_V, (-0.05, -0.06))), (95, CHOCA_V), (98, FUERA_V), (102, FUERA_V)),
    rumbo=((1, 98), (6, 98), (9, 176), (24, 176), (28, 356), (32, 356), (33, -4), (45, -4), (49, 112), (54, 112),
           (58, 186), (61, 186), (64, 238), (71, 238), (74, 108), (77, 108), (80, 140), (95, 140), (98, 112),
           (102, 112)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 20)), (8, (-8, 0, 0)), (10, (-8, 0, 30)), (12, (-12, 0, 42)), (20, (-10, 0, -46)),
            (24, (-10, 0, -46)), (26, (0, 0, -40)), (28, (-4, 0, 42)), (30, (-6, 9, 0)), (32, (-6, 9, 0)),
            (33, (0, 0, 0)),
            (35, (-26, 0, 0)), (39, (-20, 0, 0)), (41, (24, 0, 0)), (43, (12, 0, 0)), (45, (12, 0, 0)),
            (47, (-6, 0, 20)),
            (54, (-4, 0, 6)), (56, (-14, 0, 0)), (59, (-14, 0, 24)), (61, (-14, 0, 24)), (64, (-8, 0, 0)),
            (70, (-8, 0, 0)), (71, (0, 0, 0)), (80, (-6, 0, 0)), (82, (-6, 0, 0)), (85, (-24, 0, 0)), (91, (4, 0, 0)),
            (92, (4, 0, 0)), (94, (16, 0, 0)), (97, (-22, 0, 0)), (99, (-18, 0, 10)), (102, (-18, 0, 10))),
    manos={
        -1: ((1, AGARRA), (24, AGARRA), (28, (-0.63, -0.2, 1.06)), (30, (-0.61, -0.22, 0.98)),
             (32, (-0.61, -0.22, 0.98)),
             (33, AGARRA), (102, AGARRA)),
        1: ((1, CAIDA[1]), (12, CAIDA[1]), (15, (0.52, -0.2, 1.1)), (20, (0.38, -0.24, 0.65)),
            (24, (0.38, -0.24, 0.65)),
            (28, (0.66, -0.2, 1.12)), (30, (0.62, -0.22, 1.02)), (32, (0.62, -0.22, 1.02)), (33, CAIDA[1]),
            (37, (0.36, -0.3, 0.72)), (39, (0.36, -0.3, 0.72)), (41, (0.52, -0.22, 0.95)), (43, (0.2, -0.33, 0.62)),
            (45, (0.2, -0.33, 0.62)), (48, CAIDA[1]), (49, CAIDA[1]), (51, (0.5, -0.2, 0.9)), (54, (0.46, -0.24, 0.8)),
            (58, CAIDA[1]), (61, CAIDA[1]), (62, (0.34, 0.12, 0.5)), (65, (0.26, -0.5, 1.04)), (67, (0.26, -0.5, 0.98)),
            (70, (0.26, -0.5, 0.98)), (71, CAIDA[1]), (77, CAIDA[1]), (80, (0.2, -0.48, 0.94)),
            (84, (0.2, -0.48, 0.94)),
            (87, (0.42, -0.24, 0.9)), (92, (0.42, -0.24, 0.9)), (94, (0.2, -0.42, 0.98)), (95, (0.2, -0.42, 0.98)),
            (98, (0.6, -0.14, 1.16)), (100, (0.56, -0.18, 1.02)), (102, (0.56, -0.18, 1.02))),
    },
    anda=((1, 8), (12, 16), (24, 29), (61, 65), (71, 80), (95, 99)),
    sube=((1, 0.0), (12, 0.0), (14, 0.1), (16, 0.0), (26, 0.0), (28, 0.05), (29, 0.0), (49, 0.0), (51, 0.07), (52, 0.0),
          (53, 0.0), (55, 0.08), (57, 0.0), (95, 0.0), (97, 0.12), (99, 0.0)),
    vuelco=((1, 0.0), (12, 0.0), (15, -9.0), (19, 0.0), (39, 0.0), (41, -14.0), (43, 0.0), (79, 0.0), (81, 5.0),
            (84, 5.0), (87, -7.0), (90, 0.0), (92, 0.0), (93, -6.0), (95, 9.0), (97, -14.0), (99, 0.0)),
    carga=(-1,),
)
CHAPA_PECHO = (0.0, -0.245, 0.7)
CHAPA = dict(valores_lanza(34, 40, (0.75, -0.75, 1.9), CHAPA_PECHO, 0.3))
CHAPA_K = pista((33, HIDE), (36, 1.7), (38, 1.6), (40, 1.0), (41, 1.25), (43, 1.0))
CHAPA_G = pista((34, 300.0), (40, 0.0))

# Quien administra. La punta de su llave acaba en la cerradura de la puerta marino.
LLAVE_L = 0.6
CERRADURA = en_vano("aparte", (-0.24, -0.02, 0.8))
RUMBO_M = 180.0 - angulo("aparte")
MANO_M, LLEVA = (0.2, -0.42, 1.0), (0.36, -0.32, 0.78)
CERCA_M = suma(CERRADURA[:2], tuple(-EP * v for v in gira((MANO_M[0], MANO_M[1] - LLAVE_L + 0.05), RUMBO_M)))
LEJOS_M, ANTE_VALLA, FRENA = (-2.34, -0.98), (0.62, -0.86), (0.85, -1.12)

ADMIN = Papel(
    (103, 136),
    cuerpo=((103, (2.15, -1.05)), (109, ANTE_VALLA), (110, ANTE_VALLA), (112, FRENA), (115, FRENA), (123, CERCA_M),
            (127, CERCA_M), (131, LEJOS_M), (136, LEJOS_M)),
    rumbo=((103, 276), (107, 276), (109, 222), (115, 222), (117, 272), (120, 272), (123, RUMBO_M), (127, RUMBO_M),
           (132, 48.0), (136, 48.0)),
    cabeza=((103, (0, 0, 0)), (108, (-10, 0, 0)), (110, (-20, 0, 0)), (112, (18, 0, 0)), (113, (6, 0, 14)),
            (115, (6, 0, 14)), (117, (0, 0, 0)), (122, (6, 0, 0)), (124, (6, 0, 0)), (126, (14, 0, 0)),
            (128, (0, 0, 0)),
            (132, (-14, 0, 22)), (136, (-14, 0, 22))),
    manos={
        -1: ((103, CAIDA[-1]), (108, CAIDA[-1]), (110, (-0.4, -0.36, 0.95)), (112, (-0.56, -0.2, 1.08)),
             (113, (-0.5, -0.2, 0.9)), (115, (-0.5, -0.2, 0.9)), (117, CAIDA[-1]), (129, CAIDA[-1]),
             (132, (-0.6, -0.2, 1.08)), (134, (-0.57, -0.22, 0.98)), (136, (-0.57, -0.22, 0.98))),
        1: ((103, LLEVA), (108, LLEVA), (110, (0.36, -0.4, 0.95)), (112, (0.5, -0.24, 1.0)), (113, LLEVA), (120, LLEVA),
            (123, MANO_M), (127, MANO_M), (129, (0.34, -0.4, 0.85)), (132, (0.46, -0.24, 1.26)),
            (134, (0.45, -0.25, 1.2)),
            (136, (0.45, -0.25, 1.2))),
    },
    anda=((103, 109), (110, 113), (115, 123), (127, 131)),
    sube=((103, 0.0), (110, 0.0), (111, 0.08), (113, 0.0), (131, 0.0), (132, 0.07), (134, 0.0)),
    vuelco=((103, 0.0), (109, 6.0), (111, -13.0), (113, 0.0)),
    carga=(1,),
)
LLAVE_G = pista((103, (-68.0, 0.0)), (118, (-68.0, 0.0)), (122, (0.0, 0.0)), (124, (0.0, 0.0)), (127, (0.0, 100.0)),
                (128, (0.0, 100.0)), (132, (-88.0, 0.0)), (134, (-78.0, 0.0)), (136, (-78.0, 0.0)))
LLAVE_EJE = pista((103, 90.0), (118, 90.0), (122, 0.0))

# El intruso.
MIRON, CHOQUE_4, FUERA_4 = (0.42, -1.02), ante("n4", 0.3, -0.03), (1.0, -0.5)
CHOQUE_V, SENTADO = ante("acorazada", 0.5, -0.12), (0.62, -1.15)
BAJO = -0.312  # lo que baja el cuerpo al sentarse
EN_SUELO = {s: (s * 0.4, 0.2, 0.52) for s in (-1, 1)}

INTRUSO = Papel(
    (137, 170),
    cuerpo=((137, (-2.5, -1.0)), (145, MIRON), (148, MIRON), (149, suma(MIRON, (-0.08, -0.06))), (152, CHOQUE_4),
            (155, FUERA_4), (157, FUERA_4), (158, suma(FUERA_4, (-0.06, -0.05))), (160, CHOQUE_V), (164, SENTADO),
            (170, SENTADO)),
    rumbo=((137, 92), (144, 92), (146, 128), (148, 128), (150, 145), (152, 166), (155, 166), (156, 150), (157, 150),
           (158, 124), (160, 150), (164, 74), (170, 74)),
    cabeza=((137, (0, 0, 0)), (139, (-4, 0, 48)), (141, (-4, 0, 48)), (143, (-4, 0, 70)), (145, (-6, 0, 56)),
            (147, (-6, 0, 56)), (149, (8, 0, 0)), (152, (10, 0, 0)), (153, (-24, 0, 0)), (155, (0, 14, 0)),
            (156, (0, 0, -30)), (157, (0, 0, -30)), (159, (8, 0, 0)), (160, (10, 0, 0)), (162, (-26, 0, 0)),
            (164, (22, 0, -10)), (166, (6, -14, -26)), (168, (12, 0, -34)), (170, (12, 0, -34))),
    manos={
        -1: ((137, AGARRA), (159, AGARRA), (160, (-0.36, -0.36, 1.0)), (162, (-0.6, -0.12, 1.1)), (164, EN_SUELO[-1]),
             (170, EN_SUELO[-1])),
        1: ((137, CAIDA[1]), (148, CAIDA[1]), (151, (0.22, -0.4, 1.0)), (152, (0.22, -0.34, 0.98)),
            (154, (0.6, -0.1, 1.05)),
            (156, CAIDA[1]), (158, CAIDA[1]), (160, (0.24, -0.38, 1.0)), (162, (0.62, -0.1, 1.12)), (164, EN_SUELO[1]),
            (170, EN_SUELO[1])),
    },
    anda=((137, 145), (148, 152), (152, 155), (157, 160)),
    sube=((137, 0.0), (152, 0.0), (153, 0.1), (155, 0.0), (160, 0.0), (162, 0.24), (164, BAJO), (165, BAJO + 0.07),
          (166, BAJO), (170, BAJO)),
    vuelco=((137, 0.0), (139, 9.0), (143, 9.0), (145, 0.0), (148, 0.0), (149, -8.0), (151, 12.0), (152, 6.0),
            (153, -16.0),
            (155, 0.0), (157, 0.0), (158, -8.0), (159, 12.0), (160, 6.0), (162, -18.0), (164, -10.0), (166, -7.0),
            (170, -7.0)),
    sienta=((137, 0.0), (160, 0.0), (163, 1.0), (170, 1.0)),
    zancada=40,
    carga=(-1,),
)

# El portátil, de canto: bajo el brazo o en alto, sujeto por su canto inferior.
PORTATIL_BAJO = ((-0.305, -0.04, 0.56), (0.0, 22.0, 0.0))
PORTATIL_ALTO = ((-0.68, -0.23, 1.17), (0.0, 0.0, 78.0))
PORTATIL = [pista((1, PORTATIL_BAJO[k]), (24, PORTATIL_BAJO[k]), (28, suma(PORTATIL_ALTO[k], (0, 0, 0.08 * (1 - k)))),
                  (30, PORTATIL_ALTO[k]), (32, PORTATIL_ALTO[k]), (33, PORTATIL_BAJO[k])) for k in (0, 1)]
SUELTA, BOTA, RUEDA = 160, (0.0, -1.5, S + 0.02), (-0.24, -1.58, S + 0.02)
CAIDO = pista(*valores_lanza(SUELTA, 165, INTRUSO.en_escena(PORTATIL_BAJO[0], SUELTA), BOTA, 0.45),
              *valores_lanza(165, 168, BOTA, RUEDA, 0.07)[1:])
CAIDO_G = pista((SUELTA, (0.0, 22.0, 150.0)), (165, (0.0, 90.0, 20.0)), (168, (0.0, 90.0, 44.0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        puerta1=en_vano("n1", (0.03, -0.02, 1.3)),
        puerta2=en_vano("n2", (0.03, -0.02, 1.3)),
        puerta3=en_vano("n3", (0.03, -0.02, 1.3)),
        acorazada=en_vano("acorazada", (0.0, -0.2, VOLANTE_Z)),
        aparte=en_vano("aparte", (0.0, -0.1, 2.12)),
        persona=(*CENTRO, S + 1.0),  # desde la 9 y en `filtra`
        todo=en_vano("n4", (0.03, -0.02, 1.1)),  # la cuarta, recién abierta
        filtra=en_vano("n2", (0.0, -0.2, 2.3)),  # un farolillo encendido, desde la 57
        gestion=en_vano("acorazada", (0.0, -0.36, 2.2)),  # el disco coral, desde la 98
        admin=en_vano("aparte", (-0.1, -0.05, 1.2)),  # la puerta marino
        robado=(SENTADO[0], SENTADO[1] - 0.1, S + 0.72),  # sentado, desde la 166
        foco=(0.0, 0.0, 1.6),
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


def graba_giro(ob, grados):
    graba(ob, GIRO, lambda f: tuple(deg(v) for v in grados(f)))


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# El pasillo ------------------------------------------------------------------------------------------


def hacer_suelo(e):
    """Damero claro con cenefa ciruela."""
    cyl(e, (0, 0, 0.361), 2.9, 0.022, BALDOSA, 0.004, n=112)
    lado = 0.72
    for i in range(-5, 5):
        for j in range(-5, 5):
            x, y = (i + 0.5) * lado, (j + 0.5) * lado
            if (i + j) % 2 and hypot(abs(x) + lado / 2, abs(y) + lado / 2) < 2.8:
                box(e, (x, y, S - 0.006), (lado - 0.012, lado - 0.012, 0.012), BALDOSA_2, 0.003)
    ring(e, (0, 0, 0.368), 2.845, 0.02, CIRUELA_2)


def hacer_pano(e, vano, i):
    """La pared de un vano: jambas, dintel, zócalo, moldura, cornisa, marco, felpudo y hornacina."""
    v = group("Vano " + vano, e, en_vano(vano, Z), (0, 0, deg(-angulo(vano))))
    _, w, izq, der, _ = VANOS[vano]
    aparte, fuerte = vano == "aparte", vano == "acorazada"
    muro, tono = (AZULADA, MARINO) if aparte else (MELOCOTON, CIRUELA)
    m, sube = w / 2, 0.004 * (i % 2)
    for a, b in ((izq, -m), (m, der)):
        box(v, ((a + b) / 2, GRUESO / 2, VANO_H / 2), (b - a, GRUESO, VANO_H + 0.01), muro, 0.004)
        box(v, ((a + b) / 2, -0.012, 0.13), (b - a - 0.006, 0.05, 0.27 + sube), tono, 0.01)
    cx, ancho = (izq + der) / 2, der - izq
    box(v, (cx, GRUESO / 2, (VANO_H + ALTO) / 2), (ancho, GRUESO, ALTO - VANO_H), muro, 0.004)
    box(v, (cx, -0.014, 1.98 + sube), (ancho + 0.01, 0.045, 0.05), CREMA, 0.012)
    box(v, (cx, 0.12, ALTO + 0.05 + sube), (ancho + 0.03, 0.42, 0.14), tono, 0.03)
    box(v, (cx, 0.12, ALTO + 0.135 + sube), (ancho + 0.04, 0.48, 0.045), CREMA, 0.014)
    marco = ACERO_3 if fuerte else MARINO_2 if aparte else CIRUELA
    for s in (-1, 1):
        box(v, (s * (m + 0.018), 0.125, 0.92), (0.05, 0.36, 1.84), marco, 0.012)
    box(v, (0, 0.121, 1.852), (w + 0.09, 0.37, 0.072), marco, 0.014)
    box(v, (0, 0.13, 0.006), (w - 0.02, 0.32, 0.02), ACERO_2 if fuerte else CREMA_2, 0.004)
    box(v, (0, -0.24, 0.008), (0.62, 0.32, 0.028), ACERO_3 if fuerte else tono, 0.01)
    # La hornacina: fondo con luz y, delante, lo que guarda.
    luz = lit("#bcd3f5", 0.5) if aparte or fuerte else lit("#ffe3ad", 0.55)
    box(v, (0, GRUESO + 0.012, 0.92), (w + 0.04, 0.03, 1.86), luz, 0.004)
    return v


def guarda(v, vano):
    """Lo que hay detrás de cada puerta, sobre un pedestal."""
    y = 0.19
    if vano != "acorazada":
        box(v, (0, y, 0.26), (0.46, 0.17, 0.5), MARINO_2 if vano == "aparte" else CREMA_2, 0.016)
        box(v, (0, y, 0.53), (0.52, 0.19, 0.05), PORCELANA, 0.012)
    if vano == "n1":  # una carpeta
        box(v, (0, y + 0.02, 0.81), (0.5, 0.05, 0.42), TINTA, 0.014)
        box(v, (-0.12, y + 0.02, 1.03), (0.2, 0.042, 0.08), TINTA, 0.014)
        box(v, (0.02, y - 0.02, 0.83), (0.42, 0.02, 0.36), PORCELANA, 0.004)
        box(v, (0, y - 0.045, 0.75), (0.5, 0.03, 0.3), CELESTE, 0.01)
    elif vano == "n2":  # una página web
        box(v, (0, y, 0.84), (0.54, 0.045, 0.56), PORCELANA, 0.014)
        box(v, (0, y - 0.024, 1.06), (0.5, 0.02, 0.09), CELESTE, 0.005)
        box(v, (-0.12, y - 0.024, 0.86), (0.2, 0.02, 0.22), AMBAR, 0.005)
        for z in (0.93, 0.8):
            box(v, (0.12, y - 0.024, z), (0.2, 0.02, 0.07), GRIS, 0.005)
        box(v, (0, y - 0.024, 0.66), (0.44, 0.02, 0.06), GRIS, 0.005)
    elif vano == "n3":  # un archivador
        box(v, (0, y + 0.01, 0.9), (0.46, 0.16, 0.68), VERDE, 0.018)
        for z in (0.7, 0.91, 1.12):
            box(v, (0, y - 0.076, z), (0.4, 0.02, 0.17), "#5fae8b", 0.006)
            box(v, (0, y - 0.094, z), (0.13, 0.025, 0.032), brass(), 0.006)
    elif vano == "n4":  # tres columnas de monedas
        for x, n in ((-0.15, 3), (0.01, 6), (0.17, 4)):
            cyl(v, (x, y, 0.555 + 0.035 * n), 0.075, 0.07 * n, brass(), 0.01, n=28)
    elif vano == "aparte":  # un engranaje
        ring(v, (0, y, 0.88), 0.19, 0.055, brass(), rot=FRONT)
        for k in range(8):
            a = k * pi / 4
            box(v, (0.27 * sin(a), y, 0.88 + 0.27 * cos(a)), (0.085, 0.085, 0.09), brass(), 0.012, (0, a, 0))
    else:  # un servidor
        box(v, (0, y, 0.72), (0.54, 0.18, 1.4), PORCELANA, 0.03)
        box(v, (0, y - 0.09, 0.74), (0.46, 0.02, 1.22), TINTA, 0.008)
        for k in range(3):
            box(v, (-0.05, y - 0.104, 0.36 + 0.36 * k), (0.28, 0.014, 0.12), SOMBRA, 0.004)
            cyl(v, (0.17, y - 0.104, 0.36 + 0.36 * k), 0.028, 0.02, lit(mint, 1.4), 0.005, FRONT, n=16)


def hacer_hoja(v, vano):
    """La hoja, con el origen en la bisagra."""
    w, h = VANOS[vano][1], VANOS[vano][4]
    g = group("Hoja " + vano, v, (h * w / 2, 0, 0))
    c, ancho = -h * w / 2, w - 0.012
    if vano == "acorazada":
        box(g, (c, 0.05, HOJA_H / 2 + 0.012), (ancho, 0.11, HOJA_H - 0.01), ACERO, 0.02)
        box(g, (c, -0.012, HOJA_H / 2 + 0.012), (ancho - 0.13, 0.025, HOJA_H - 0.14), ACERO_2, 0.012)
        for x in (-0.3, 0.3):
            for z in (0.14, 1.7):
                cyl(g, (c + x, -0.03, z), 0.026, 0.02, ACERO_3, 0.007, FRONT, n=14)
        for z in (0.35, 1.5):
            cyl(g, (h * 0.012, -0.02, z), 0.034, 0.2, ACERO_3, 0.01, n=18)
        cyl(g, (c, -0.055, VOLANTE_Z), 0.1, 0.07, ACERO_3, 0.012, FRONT, n=28)
        r = group("Volante", g, (c, -0.11, VOLANTE_Z))
        ring(r, Z, 0.23, 0.03, brass(), rot=FRONT)
        for k in range(3):
            box(r, Z, (0.46, 0.026 + 0.004 * k, 0.036), brass(), 0.009, (0, k * pi / 3, 0))
        cyl(r, (0, -0.012, 0), 0.062, 0.05, brass("#b5792f"), 0.012, FRONT, n=24)
        graba_giro(r, lambda f: (0, VOLANTE(f), 0))
        return g
    cuerpo, panel = (MARINO, MARINO_2) if vano == "aparte" else (CREMA, CREMA_2)
    box(g, (c, 0.036, HOJA_H / 2 + 0.012), (ancho, 0.06, HOJA_H - 0.012), cuerpo, 0.014)
    for z, alto in ((0.6, 0.62), (1.33, 0.66)):
        for y in (0.003, 0.069):
            box(g, (c, y, z), (ancho - 0.2, 0.018, alto), panel, 0.007)
    box(g, (c, 0.002, 0.13), (ancho - 0.05, 0.02, 0.15), brass() if vano == "aparte" else CIRUELA_2, 0.006)
    for z in (0.32, 1.55):
        cyl(g, (h * 0.006, 0.0, z), 0.018, 0.12, brass(), 0.005, n=14)
    if vano == "aparte":  # cerradura grande de latón
        box(g, (c - 0.24, -0.004, 0.8), (0.15, 0.028, 0.26), brass(), 0.012)
        cyl(g, (c - 0.24, -0.02, 0.83), 0.036, 0.012, ink, 0.003, FRONT, n=20)
        box(g, (c - 0.24, -0.023, 0.76), (0.03, 0.016, 0.1), ink, 0.003)
    else:
        for y in (-0.006, 0.078):
            box(g, (c + w / 2 - 0.085, y, 0.93), (0.06, 0.02, 0.17), brass(), 0.007)
            ball(g, (c + w / 2 - 0.085, y + (0.036 if y > 0 else -0.036), 0.94), 0.034, brass(), n=16)
    return g


def hacer_farolillo(v, vano):
    """Farolillo colgado de una palomilla: apagado y, encima, el encendido en menta."""
    box(v, (0, -0.02, 2.66), (0.1, 0.03, 0.2), CIRUELA, 0.01)
    box(v, (0, -0.12, 2.7), (0.034, 0.22, 0.034), brass(), 0.008)
    g = group("Farolillo", v, (0, -0.2, 2.69))
    cyl(g, (0, 0, -0.05), 0.012, 0.09, brass(), 0.003, n=12)
    cyl(g, (0, 0, -0.13), 0.165, 0.09, CIRUELA, 0.01, n=6, top=0.05)
    cyl(g, (0, 0, -0.3), 0.105, 0.26, NIEBLA, 0.012, n=6, top=0.13)
    cyl(g, (0, 0, -0.445), 0.12, 0.04, CIRUELA, 0.01, n=6)
    ball(g, (0, 0, -0.475), 0.03, brass(), n=14)
    if vano in LUCES:
        a = LUCES[vano]
        luz = group("Luz del farolillo", g, (0, 0, -0.3))
        cyl(luz, Z, 0.122, 0.25, lit(mint, 1.6), 0.012, n=6, top=0.147)
        crece = pista((a - 1, HIDE), (a, 0.95), (a + 1, 1.3), (a + 3, 1.0))
        graba(luz, "scale", lambda f: (crece(f), crece(f), min(1.0, crece(f))))
    # Lo balancean las puertas que se abren, los portazos, las barras y la valla.
    abre, golpe = ABREN[vano] + 1, 50 if vano == "n4" else VAIVEN[vano]
    tiembla(g, (abre, 22, (12, 0, 0)), (golpe, 59, (22, 8, 0)), (86, 92, (12, 0, 0)), (110, 114, (14, 0, 0)))


def hacer_barras(v):
    """Las guías de la acorazada y sus dos barras gruesas."""
    for s in (-1, 1):
        box(v, (s * 0.462, -0.14, 1.36), (0.075, 0.25, 2.72), ACERO_3, 0.014)
        box(v, (s * 0.462, -0.14, 2.735), (0.1, 0.28, 0.05), ACERO_2, 0.012)
    for i, z in enumerate(BARRAS):
        g = group("Barra", v, (0, BARRA_Y, BARRAS_Z[i][0]))
        box(g, (0, -0.02, 0), (1.03, 0.13, 0.17), ACERO_2, 0.028)
        for x in (-0.3, 0.0, 0.3):
            box(g, (x, -0.024, 0), (0.12, 0.135, 0.178), AMBAR, 0.026)
        for s in (-1, 1):
            cyl(g, (s * 0.462, -0.09, 0), 0.036, 0.024, ACERO_3, 0.008, FRONT, n=16)
        graba(g, "location", lambda f, z=z: (0, BARRA_Y, z(f)))


def hacer_pilar(e):
    """El pilar que separa la entrada aparte."""
    t = -1.8 / RADIO
    p = group("Pilar", e, (RADIO * sin(t), FRENTE - RADIO + RADIO * cos(t), S), (0, 0, -t))
    box(p, (0, 0.05, 0.12), (0.2, 0.42, 0.24), CIRUELA_2, 0.02)
    box(p, (0, 0.06, 1.55), (0.15, 0.36, 2.95), CREMA, 0.02)
    box(p, (0, 0.06, 3.0), (0.21, 0.52, 0.1), CIRUELA_2, 0.02)
    ball(p, (0, 0.0, 3.11), 0.075, brass(), n=22)


def hacer_fronton(v):
    """Remate de la entrada de administración: marquesina, frontón a dos aguas y dos ménsulas."""
    box(v, (0, -0.1, 2.06), (0.9, 0.3, 0.07), MARINO, 0.018)
    box(v, (0, -0.1, 2.108), (0.93, 0.33, 0.03), brass(), 0.01)
    for s in (-1, 1):
        box(v, (s * 0.2, -0.1 - 0.002 * s, 2.28), (0.52, 0.26, 0.075), MARINO, 0.018, (0, s * deg(33), 0))
        box(v, (s * 0.38, -0.08, 1.96), (0.07, 0.2, 0.14), MARINO_2, 0.014)
    cyl(v, (0, -0.06, 2.22), 0.085, 0.13, brass(), 0.012, FRONT, n=28)


def hacer_planta(e):
    g = group("Planta", e, (-1.52, -2.12, S))
    cyl(g, (0, 0, 0.15), 0.12, 0.3, CIRUELA, 0.02, n=32, top=0.17)
    cyl(g, (0, 0, 0.29), 0.185, 0.05, CIRUELA_2, 0.014, n=32)
    cyl(g, (0, 0, 0.312), 0.15, 0.02, "#4a3428", 0.004, n=28)
    h = group("Hojas", g, (0, 0, 0.3))
    for k in range(9):
        r = 0.15 + 0.012 * k
        t = group("Hoja", h, Z, (0, deg(14 + 4.6 * k), k * 2.4))
        ball(t, (0, 0, 0.13 + r), (0.028, 0.072, r + 0.06), HOJA if k % 2 else VERDE, n=16)
    tiembla(h, (3, 9, (4, 6, 0)), (15, 22, (6, 8, 0)), (38, 43, (4, 6, 0)), (50, 58, (8, 12, 0)), (74, 80, (3, 5, 0)),
            (86, 91, (5, 8, 0)), (95, 100, (4, 6, 0)), (108, 113, (8, 12, 0)), (128, 134, (4, 7, 0)),
            (139, 146, (9, 14, 0)),
            (151, 156, (5, 8, 0)), (163, 168, (6, 10, 0)))


def hacer_banco(e):
    """Un banco bajo con cojín, dos revistas y una taza que bota con los golpes."""
    g = group("Banco", e, (1.62, -1.98, S), (0, 0, deg(24)))
    box(g, (0, 0, 0.27), (0.98, 0.32, 0.05), MADERA, 0.018)
    for x in (-0.38, 0.38):
        box(g, (x, 0, 0.12), (0.06, 0.27, 0.25), MADERA_2, 0.014)
    box(g, (0, 0, 0.13), (0.72, 0.05, 0.05), MADERA_2, 0.012)
    box(g, (-0.22, 0, 0.32), (0.46, 0.29, 0.06), CIRUELA_2, 0.026)
    box(g, (0.2, 0.0, 0.306), (0.23, 0.2, 0.024), CELESTE, 0.006, (0, 0, deg(12)))
    box(g, (0.21, 0.0, 0.33), (0.22, 0.19, 0.022), CREMA, 0.006, (0, 0, deg(-8)))
    t = group("Taza", g, (0.41, -0.02, 0.297))
    cyl(t, (0, 0, 0.055), 0.042, 0.11, PORCELANA, 0.01, n=24, top=0.055)
    ring(t, (0.062, 0, 0.058), 0.03, 0.01, PORCELANA, rot=FRONT)
    golpes = (15, 51, 55, 88, 91, 97, 111, 153, 161, 165)
    graba(t, "location", lambda f: (0.41, -0.02, 0.297 + max(0.0, *(0.09 * (1 - abs(f - k) / 1.5) for k in golpes))))


def hacer_valla(e):
    """Valla de obra: dos pies, dos tablones a rayas coral."""
    g = group("Valla", e, (*VALLA, S))
    for s in (-1, 1):
        box(g, (s * 0.56, 0, 0.03), (0.09, 0.42, 0.06), ACERO_3, 0.018)
        box(g, (s * 0.56, 0, 0.37), (0.065, 0.07, 0.66), ACERO_2, 0.014)
        ball(g, (s * 0.56, 0, 0.72), 0.048, brass(), n=18)
    for z in (0.3, 0.56):
        box(g, (0, -0.052, z), (1.34, 0.045, 0.16), PORCELANA, 0.014)
        for k in range(4):
            box(g, (-0.495 + 0.33 * k, -0.054, z), (0.165, 0.053, 0.168), coral, 0.012)
    sitios, formas = (pista(*v) for v in VALLA_CAE)
    graba(g, "location", sitios)
    crece = pista((104, HIDE), (106, 1.0), (136, 1.0), (137, HIDE))
    graba(g, "scale", lambda f: tuple(crece(f) * k for k in formas(f)))


def hacer_disco(e):
    """El no: disco coral con aspa, delante de la acorazada y mirando a cámara."""
    g = group("Disco coral", e, en_vano("acorazada", (-0.04, -0.42, 2.2)))
    cyl(g, Z, 0.34, 0.07, lit(coral, 0.5), 0.02, FRONT, n=56)
    ring(g, (0, -0.03, 0), 0.31, 0.022, PORCELANA, rot=FRONT)
    for s in (-1, 1):
        box(g, (0, -0.045 - 0.004 * s, 0), (0.38, 0.04, 0.085), PORCELANA, 0.012, (0, s * deg(45), 0))
    graba(g, "scale", lambda f: (DISCO(f) if f <= 102 else HIDE,) * 3)


# Las figuras ------------------------------------------------------------------------------------------


def hacer_figura(e, papel, nombre, torso, pierna, zapato, mano, puno):
    """Persona articulada que sigue su papel. Devuelve el cuerpo y la cabeza para vestirlos."""
    ve = group(nombre, e)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, EP)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.21), 0.085, 0.46, pierna, 0.03, top=0.095)
        box(p, (0, -0.042, -0.438), (0.155, 0.255, 0.084), zapato, 0.036)
        graba_giro(p, lambda f, s=s: (papel.pierna(s, f), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, torso)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, torso, 0.02, top=0.074)
        cyl(b, (0, 0, -0.34), 0.069, 0.045, puno, 0.012)
        ball(b, (0, 0, -BRAZO), 0.07, mano)
        graba(b, GIRO, lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.225, 0.46, torso, 0.08, top=0.18)
    n = group("Cabeza", c, (0, 0, 0.98))
    graba(raiz, "location", lambda f: (*papel.cuerpo(f), papel.suelo(f)))
    graba_giro(c, lambda f: (papel.vuelco(f), 0, papel.rumbo(f)))
    graba_giro(n, papel.cabeza)
    visible(ve, papel.tramo)
    return c, n


def cara(c, n, piel, pelo):
    cyl(c, (0, 0, 0.945), 0.078, 0.12, piel)
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.06, 0.2), (0.215, 0.18, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.198, 0.0, 0.14), (0.03, 0.04, 0.05), piel, n=14)
    line(n, [(-0.045, -0.186, 0.075), (0, -0.192, 0.06), (0.045, -0.186, 0.075)], 0.009, "#7a3f35", soft=True)


def hacer_portatil(par, nombre):
    """El portátil cerrado, de canto: la tapa mira a -x y la bisagra queda arriba."""
    g = group(nombre, par)
    box(g, (0.011, 0, 0), (0.021, 0.5, 0.34), GRIS, 0.008)
    box(g, (-0.011, 0, 0), (0.021, 0.5, 0.34), GRAFITO, 0.008)
    box(g, (0, 0, 0.166), (0.034, 0.36, 0.024), CELESTE, 0.008)
    cyl(g, (-0.023, 0, 0), 0.05, 0.008, CELESTE, 0.002, (0, pi / 2, 0), n=24)
    return g


def hacer_teletrabajo(e):
    c, n = hacer_figura(e, TELE, "Quien teletrabaja", VERDE, CARA, CREMA, PIEL, VERDE_2)
    cyl(c, (0, 0, 0.475), 0.232, 0.055, VERDE_2, 0.016)
    ring(c, (0, 0, 0.905), 0.095, 0.03, VERDE_2)
    cara(c, n, PIEL, PELO)
    for x, y, z, r in ((-0.17, -0.04, 0.27, 0.085), (-0.06, -0.09, 0.335, 0.09), (0.07, -0.09, 0.34, 0.09),
                       (0.17, -0.03, 0.27, 0.085), (-0.2, 0.08, 0.17, 0.09), (0.2, 0.08, 0.17, 0.09),
                       (0.0, 0.06, 0.38, 0.1),
                       (-0.1, 0.19, 0.12, 0.09), (0.1, 0.19, 0.12, 0.09), (0.0, 0.2, 0.26, 0.1)):
        ball(n, (x, y, z), r, PELO, n=16)
    p = hacer_portatil(c, "Portátil")
    graba(p, "location", PORTATIL[0])
    graba_giro(p, PORTATIL[1])
    # La chapa ámbar: llega volando y se queda en el pecho.
    k = group("Chapa", c)
    cyl(k, Z, 0.21, 0.045, lit(AMBAR, 0.35), 0.014, FRONT, n=6)
    ring(k, (0, -0.02, 0), 0.135, 0.017, CREMA, rot=FRONT)
    cyl(k, (0, -0.026, 0), 0.06, 0.024, CREMA, 0.006, FRONT, n=6)
    graba(k, "location", lambda f: CHAPA.get(f, CHAPA_PECHO if f > 40 else CHAPA[34]))
    graba(k, "scale", lambda f: (CHAPA_K(f),) * 3)
    graba_giro(k, lambda f: (0, CHAPA_G(f), 0))


def hacer_administracion(e):
    tela, piel, pelo = "#8195b0", "#e0a67c", "#8a5a34"
    c, n = hacer_figura(e, ADMIN, "Quien administra", tela, "#3a4258", SOMBRA, piel, CREMA)
    cara(c, n, piel, pelo)
    ball(n, (0.03, -0.06, 0.33), (0.15, 0.11, 0.07), pelo, n=20)
    box(c, (0, -0.196, 0.75), (0.11, 0.04, 0.3), CREMA, 0.012, (deg(6), 0, 0))
    for s in (-1, 1):  # solapas y bolsillos
        box(c, (s * 0.075, -0.206, 0.78), (0.05, 0.035, 0.25), "#61748f", 0.012, (deg(6), s * deg(14), 0))
        box(c, (s * 0.12, -0.196, 0.55), (0.1, 0.03, 0.055), "#61748f", 0.01, (0, 0, s * deg(28)))
    cyl(c, (0, 0, 0.468), 0.233, 0.05, "#61748f", 0.014)
    ll = group("Llave", c)  # la mano la coge junto al ojo; el paletón mira hacia delante
    k = group("Eje de la llave", ll)  # al andar gira sobre sí: el ojo y el paletón se ven de cara
    ring(k, (0, 0.05, 0), 0.1, 0.03, brass())
    cyl(k, (0, -LLAVE_L / 2 + 0.01, 0), 0.028, LLAVE_L - 0.1, brass(), 0.008, FRONT, n=20)
    cyl(k, (0, -0.1, 0), 0.044, 0.04, brass("#b5792f"), 0.01, FRONT, n=20)
    for y, l in ((-LLAVE_L + 0.09, 0.13), (-LLAVE_L + 0.17, 0.09)):
        box(k, (l / 2 + 0.015, y, 0), (l, 0.045, 0.034), brass(), 0.008)
    graba_giro(k, lambda f: (0, LLAVE_EJE(f), 0))
    graba(ll, "location", lambda f: ADMIN.mano(1, f))
    graba_giro(ll, lambda f: (*LLAVE_G(f), 0))


def hacer_intruso(e):
    c, n = hacer_figura(e, INTRUSO, "Intruso", CARBON, SOMBRA, "#12151b", GRIS, SOMBRA)
    cyl(c, (0, 0, 0.475), 0.234, 0.055, SOMBRA, 0.016)
    box(c, (0, -0.205, 0.6), (0.26, 0.05, 0.13), "#4b515e", 0.02)
    ring(c, (0, 0.01, 0.92), 0.13, 0.05, "#4b515e")
    ball(n, (0, 0.02, 0.15), (0.24, 0.24, 0.25), CARBON)
    ball(n, (0, 0.14, 0.27), (0.12, 0.13, 0.13), CARBON, n=18)
    ball(n, (0, -0.1, 0.13), (0.16, 0.14, 0.175), SOMBRA)
    ring(n, (0, -0.175, 0.13), 0.17, 0.024, "#59606e", rot=FRONT)
    p = hacer_portatil(c, "Portátil robado")
    p.location, p.rotation_euler = PORTATIL_BAJO[0], tuple(deg(v) for v in PORTATIL_BAJO[1])
    visible(p, (137, SUELTA))
    q = group("Portátil caído", e)
    hacer_portatil(q, "Portátil suelto").scale = (EP,) * 3
    graba(q, "location", CAIDO)
    graba_giro(q, CAIDO_G)
    visible(q, (SUELTA + 1, FIN))


def build(parent, cfg):
    base(parent, 3.1, accent=CIRUELA_2)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(e)
    for i, vano in enumerate(VANOS):
        v = hacer_pano(e, vano, i)
        guarda(v, vano)
        h, lado = hacer_hoja(v, vano), VANOS[vano][4]
        graba_giro(h, lambda f, vano=vano, lado=lado: (0, 0, lado * HOJAS[vano](f)))
        if vano in NORMALES:
            hacer_farolillo(v, vano)
        elif vano == "acorazada":
            hacer_barras(v)
        else:
            hacer_fronton(v)
    hacer_pilar(e)
    hacer_planta(e)
    hacer_banco(e)
    hacer_valla(e)
    hacer_disco(e)
    hacer_teletrabajo(e)
    hacer_administracion(e)
    hacer_intruso(e)
    return dict(ACCIONES)
