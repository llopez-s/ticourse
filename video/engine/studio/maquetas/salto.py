"""El salto de altura: el listón marca el mínimo, un análisis puede subirlo y nada impide pasar muy por encima.

Un listón entre dos postes de porcelana con muescas, sus carros de latón y una colchoneta azul enorme, en una pista
naranja teja con calles blancas. El atleta lleva camiseta celeste; la jueza, chaqueta crema y tablilla. Detrás, una
valla de paneles y una cuerda de banderines entre dos focos. No hay letras ni cifras.

- `minimo`: listón a media altura; el atleta toma carrera, lo salta de espaldas y cae en la colchoneta, que se hunde y
  lo devuelve sentado. El listón tiembla y aguanta.
- `exige`: (corte: el atleta de pie, listón a media altura) la jueza levanta una hoja con la silueta de una persona; el
  listón sube a tirones hasta arriba y dos topes de latón lo bloquean; el atleta mira hacia arriba y se echa atrás.
- `margen`: (corte: listón a media altura) el atleta salta con pértiga muy por encima del listón y una marca menta se
  planta en el poste, bastante más arriba.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  minimo   1 toma impulso, corre (3-12) y se agacha delante del listón                          reposo 13-14
          15 salta (pasa el listón en 19), cae (23) y la colchoneta se hunde                    reposo 26-27
          28 la colchoneta lo lanza y cae sentado (33); levanta los brazos                      reposo 36-38
  exige   39 la jueza levanta la hoja y le da la vuelta: la silueta queda a la vista (47)       reposo 49-50
          51 tres tirones: el listón llega arriba del todo (60)                                 reposo 61-62
          63 los dos topes giran y lo bloquean (67); el atleta se echa atrás                    reposo 71-72
  margen  73 corre con la pértiga y la clava delante del listón (81)                            reposo 81-82
          83 sube con ella, pasa muy por encima (87) y cae (90); la pértiga cae hacia atrás     reposo 91-92
          93 la marca menta vuela y se planta en el poste (96); el atleta se sienta             reposo 99-100

La escena está girada `ESC` grados para que +x sea el sentido de la carrera e +y vaya de un poste al otro: en pantalla,
la carrera va de abajo a la izquierda hacia el fondo a la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.0, 1.5, 22, 15)
ACCIONES = dict(minimo=[1, 38], exige=[39, 72], margen=[73, 100])
# El salto en lo alto, el rebote, la hoja y el listón arriba, el paso atrás, la pértiga y lo más alto del vuelo.
EXTREMOS = [19, 30, 46, 60, 68, 76, 85, 87, 94]
# El atleta sobre el listón; el listón, arriba del todo; la marca, plantada en el poste.
LATE_ANCHORS = {"minimo": 19, "exige": 60, "margen": 96}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "liston": (0.5314, 0.1003, 1.71),  # el listón, hacia el poste de la derecha, a media altura (1-50 y 73-100)
    "poste": (1.0907, -0.2457, 2.08),  # el poste de la derecha, entre muescas (siempre)
    "colchoneta": (1.4795, 0.8494, 0.63),  # el costado de la colchoneta que mira a la cámara (siempre)
    "atleta": (-0.2889, -2.2674, 1.6824),  # la cabeza del atleta, en la salida (1-3)
    "jueza": (-2.2813, 0.5121, 1.752),  # la cabeza de la jueza (siempre)
    "minimo": (0.1172, 0.2762, 2.42),  # el hueco por el que pasa el atleta, sobre el listón (19)
    "exige": (-0.1129, 0.3738, 2.81),  # el listón, arriba del todo (60-72)
    "margen": (-1.266, 0.5023, 2.64),  # la marca menta, en el poste de la izquierda (96-100)
    "foco": (0.1172, 0.2762, 2.0),  # entre los postes, sobre el listón
}

S = 0.36  # suelo: la pista, sobre la tapa de la peana
FIN = ACCIONES["margen"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 67  # giro de la escena en el mundo

TEJA, TEJA_2 = "#c8643a", "#a94f2c"
AZUL, AZUL_2, AZUL_3 = "#2f6fd0", "#4d8ae0", "#1f4f9c"
MARFIL, CREMA, CREMA_2 = "#f7efdc", "#efe3cb", "#d8c8a4"
VIOLETA = "#8f7be0"
MADERA_3 = "#8a5f35"

# Postes, listón y colchoneta: alturas desde el suelo.
LX, LY, ALTO = 0.3, 1.1, 2.6
MEDIA, TOPE = 1.2, 2.3  # altura de los carros
SOBRE = 0.15  # del carro al eje del listón
CX, CLARGO, CANCHO, CALTO = 1.36, 1.6, 2.06, 0.5
MARCA = 2.28
CAJETIN = (0.02, 0.0, S + 0.05)  # donde se clava la pértiga
PERTIGA, AGARRE = 2.2, 1.75  # largo y distancia de la punta a la mano de arriba


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def rota(p, giro):
    """Gira `p` como un objeto de Blender (primero en x, luego en y, luego en z), en grados."""
    x, y, z = p
    y, z = gira((y, z), giro[0])
    z, x = gira((z, x), giro[1])
    x, y = gira((x, y), giro[2])
    return x, y, z


def desrota(p, giro):
    x, y, z = p
    x, y = gira((x, y), -giro[2])
    z, x = gira((z, x), -giro[1])
    y, z = gira((y, z), -giro[0])
    return x, y, z


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / (hypot(*d) or 1)))), atan2(-d[0], -d[2]), 0


def dobla(a, b, largo, hacia):
    """(articulación, estirón) de un miembro de dos tramos iguales que va de `a` a `b` y se dobla hacia `hacia`."""
    d = resta(b, a)
    n = hypot(*d) or 1e-6
    estira = max(1, n / (1.99 * largo))
    u = tuple(v / n for v in d)
    k = sum(p * q for p, q in zip(hacia, u))
    lado = tuple(p - k * q for p, q in zip(hacia, u))
    m = hypot(*lado) or 1e-6
    fuera = sqrt(max(0, (largo * estira) ** 2 - n * n / 4))
    return tuple(p + q * n / 2 + r / m * fuera for p, q, r in zip(a, u, lado)), estira


CADERA, PIERNA, BRAZO = 0.48, 0.21, 0.215
HOMBRO = (0.235, -0.01, 0.375)  # desde la cadera
CAIDA = {s: (s * 0.31, -0.07, -0.03) for s in (-1, 1)}  # la mano, junto al cuerpo


class Papel:
    """Dónde está una persona, hacia dónde mira y a dónde van sus manos en cada pose.

    `rumbo` es el giro en z o los tres giros. Las manos van a un punto del tronco («c», desde la cadera y sin escalar)
    o de la escena («e», función de la pose). `pies`: (y, z) de cada pie, izquierdo y derecho, y su inclinación."""

    def __init__(self, talla, cuerpo, rumbo, manos, tronco=((1, Z),), cabeza=((1, Z),), sube=((1, 0.0),),
                 baja=((1, 0.0),), anda=(), pies=((1, (0.0,) * 5),)):
        self.talla, self.manos, self.anda = talla, manos, anda
        self.rumbo = pista(*((f, r if isinstance(r, tuple) else (0.0, 0.0, float(r))) for f, r in rumbo))
        self.cuerpo, self.tronco, self.cabeza = pista(*cuerpo), pista(*tronco), pista(*cabeza)
        self.sube, self.baja, self.pies = pista(*sube), pista(*baja), pista(*pies)

    def paso(self, f):
        """(fase, amplitud) de la zancada: medio ciclo cada tres poses, con los pies juntos al empezar y al acabar."""
        for a, b in self.anda:
            if a < f < b:
                return pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
        return 0.0, 0.0

    def cadera(self, f):
        t, k = self.paso(f)
        return (*self.cuerpo(f), S + CADERA * self.talla + self.sube(f) - self.baja(f) + 0.04 * abs(cos(t)) * k)

    def a_la_escena(self, p, f):
        q = rota(rota(p, self.tronco(f)), self.rumbo(f))
        return suma(self.cadera(f), tuple(v * self.talla for v in q))

    def al_tronco(self, p, f):
        q = tuple(v / self.talla for v in resta(p, self.cadera(f)))
        return desrota(desrota(q, self.rumbo(f)), self.tronco(f))

    def mano(self, lado, f):
        """Dónde está la mano, medido en el tronco."""
        def sitio(punto):
            return self.al_tronco(punto[2](f), f) if punto[1] == "e" else punto[2]
        filas = self.manos[lado]
        a = b = filas[0] if f < filas[0][0] else filas[-1]
        for p, q in zip(filas, filas[1:]):
            if p[0] <= f <= q[0]:
                a, b = p, q
                break
        t, k = self.paso(f)
        vaiven = (0, lado * 0.15 * sin(t) * k if a[1] == b[1] == "c" else 0, 0)
        if a[1:] == b[1:]:
            return suma(sitio(a), vaiven)
        return suma(mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0]))), vaiven)

    def brazo(self, lado, f):
        """(codo, mano, estirón), en el tronco."""
        m = self.mano(lado, f)
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        return *dobla(hombro, m, BRAZO, (lado * 0.6, 0.45, -0.7)), m

    def pierna(self, lado, f):
        """(rodilla, tobillo), en el cuerpo."""
        t, k = self.paso(f)
        yi, zi, yd, zd, _ = self.pies(f)
        y, z = (yi, zi) if lado < 0 else (yd, zd)
        pie = (lado * 0.1, y - lado * 0.19 * sin(t) * k,
               z - 0.418 + self.baja(f) / self.talla + 0.07 * k * max(0, lado * cos(t)))
        return dobla((lado * 0.1, 0, 0), pie, PIERNA, (0, -1, 0.01))[0], pie


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def graba_giro(ob, valor):
    """Como `graba`, con los tres giros en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(v) for v in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Personas --------------------------------------------------------------------------------------------


def hacer_persona(escena, papel, nombre, ropa, manga, pantalon, pelo, piel, extra, *tramos):
    """Persona con codos y rodillas que sigue su papel. `extra(tronco, cabeza)` le pone lo suyo."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, papel.talla)
    cyl(c, (0, 0, 0.01), 0.185, 0.17, pantalon, 0.06, top=0.2)
    t = group("Tronco", c)
    for s in (-1, 1):
        muslo, canilla, pie = group("Muslo", c, (s * 0.1, 0, 0)), group("Canilla", c), group("Pie", c)
        cyl(muslo, (0, 0, -PIERNA / 2), 0.08, PIERNA + 0.02, pantalon, 0.02, top=0.092)
        ball(canilla, Z, 0.08, pantalon, n=20)
        cyl(canilla, (0, 0, -PIERNA / 2), 0.076, PIERNA, pantalon, 0.012, top=0.08)
        box(pie, (0, -0.045, -0.01), (0.15, 0.25, 0.085), ink, 0.035)
        box(pie, (0, -0.045, -0.048), (0.156, 0.258, 0.022), NIEBLA, 0.009)
        graba(muslo, "rotation_euler", lambda f, s=s: apunta(resta(papel.pierna(s, f)[0], (s * 0.1, 0, 0))))
        graba(canilla, "location", lambda f, s=s: papel.pierna(s, f)[0])
        graba(canilla, "rotation_euler", lambda f, s=s: apunta(resta(*papel.pierna(s, f)[::-1])))
        graba(pie, "location", lambda f, s=s: papel.pierna(s, f)[1])
        graba_giro(pie, lambda f: (papel.pies(f)[4], 0, 0))
        hombro = (s * HOMBRO[0], *HOMBRO[1:])
        alto, bajo, mano = group("Brazo", t, hombro), group("Antebrazo", t), group("Mano", t)
        ball(alto, Z, 0.08, manga, n=20)
        cyl(alto, (0, 0, -0.105), 0.062, 0.21, manga, 0.012, top=0.075)
        ball(bajo, Z, 0.064, manga, n=20)
        cyl(bajo, (0, 0, -0.085), 0.056, 0.17, manga, 0.01, top=0.063)
        cyl(bajo, (0, 0, -0.165), 0.063, 0.03, MARFIL, 0.008)
        ball(mano, Z, 0.069, piel, n=20)
        graba(alto, "rotation_euler", lambda f, s=s, h=hombro: apunta(resta(papel.brazo(s, f)[0], h)))
        graba(alto, "scale", lambda f, s=s: (1, 1, papel.brazo(s, f)[1]))
        graba(bajo, "location", lambda f, s=s: papel.brazo(s, f)[0])
        graba(bajo, "rotation_euler", lambda f, s=s: apunta(resta(papel.brazo(s, f)[2], papel.brazo(s, f)[0])))
        graba(bajo, "scale", lambda f, s=s: (1, 1, papel.brazo(s, f)[1]))
        graba(mano, "location", lambda f, s=s: papel.brazo(s, f)[2])
    cyl(t, (0, 0, 0.2), 0.215, 0.44, ropa, 0.075, top=0.18)
    cyl(t, (0, 0, 0.455), 0.075, 0.1, piel)
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, -0.193, 0.125), (0.024, 0.026, 0.022), piel, n=14)
    line(n, [(-0.045, -0.183, 0.066), (0, -0.189, 0.055), (0.045, -0.183, 0.066)], 0.008, ink, soft=True)
    for s in (-1, 1):
        ball(n, (s * 0.2, -0.005, 0.14), (0.03, 0.045, 0.05), piel, n=14)
        ball(n, (s * 0.075, -0.18, 0.16), (0.021, 0.013, 0.029), ink, n=14)
        box(n, (s * 0.075, -0.178, 0.218), (0.066, 0.018, 0.016), pelo, 0.006, (deg(-16), deg(7 * s), 0))
    extra(t, n)
    graba(raiz, "location", papel.cadera)
    graba_giro(c, papel.rumbo)
    graba_giro(t, papel.tronco)
    graba_giro(n, papel.cabeza)
    visible(ve, *tramos)
    return ve


# El guion --------------------------------------------------------------------------------------------


def golpes(f, *tandas):
    """Suma de temblores que se apagan: [(primera, última, tamaño)]."""
    return sum(k * sin(0.9 * pi * (f - a)) * (1 - (f - a) / (b - a)) for a, b, k in tandas if a < f < b)


def arco(a, b, desde, hasta, alto):
    """[(pose, altura)] de un vuelo de la pose `a` a la `b`, pasando `alto` por encima de la recta."""
    return [(f, desde + (hasta - desde) * t + 4 * alto * t * (1 - t)) for f in range(a, b + 1)
            for t in [(f - a) / (b - a)]]


# Altura de cada carro: el de la izquierda (+y) tira primero.
_TIRONES = ((51, MEDIA), (53, 1.6), (54, 1.55), (56, 1.98), (57, 1.93), (59, TOPE + 0.05), (60, TOPE), (72, TOPE),
            (73, MEDIA), (100, MEDIA))
_CARRO = {1: pista((1, MEDIA), *_TIRONES),
          -1: pista((1, MEDIA), (51, MEDIA), (52, MEDIA + 0.05), (54, 1.6), (55, 1.55), (57, 1.98), (58, 1.93),
                    (60, TOPE), (72, TOPE), (73, MEDIA), (100, MEDIA))}
ROCES = ((18, 25, 0.055), (28, 35, 0.05), (63, 70, 0.045), (86, 91, 0.03), (95, 98, 0.04))


def carro(s, f):
    return _CARRO[s](f)


def liston(f):
    """(altura del centro, inclinación en grados) del listón, con el temblor de los roces."""
    a, b = carro(1, f), carro(-1, f)
    inclina = asin((a - b) / (2 * LY)) * 180 / pi
    return (a + b) / 2 + SOBRE + abs(golpes(f, *ROCES)), inclina + 42 * golpes(f, *ROCES)


# Cuánto queda de alta la colchoneta: se hunde al caer él y lo devuelve.
BLANDA = pista((1, 1.0), (22, 1.0), (25, 0.56), (27, 0.56), (29, 1.16), (31, 0.94), (33, 1.0), (34, 0.78), (36, 0.9),
               (38, 0.9), (39, 1.0), (89, 1.0), (91, 0.52), (92, 0.52), (95, 1.08), (96, 0.86), (98, 0.9), (100, 0.9))
TALLA = 1.14
_PIE = S + CADERA * TALLA  # altura de la cadera, de pie


def _tumbado(f, sobre):
    """Cuánto sube la cadera cuando el atleta está en la colchoneta."""
    return S + CALTO * BLANDA(f) + sobre - _PIE


SALIDA, ANTES, CAIDO = (-2.2, -0.62), (-0.52, -0.02), (1.26, 0.5)
SENTADA = (1.34, 0.58)
LOMO, SENTADO = 0.2, 0.15  # de la colchoneta a la cadera, echado y sentado
_ALTURAS = [(1, 0.0), *arco(15, 23, 0.0, _tumbado(23, LOMO), 1.2), *((f, _tumbado(f, LOMO)) for f in range(24, 29)),
            *arco(28, 33, _tumbado(28, LOMO), _tumbado(33, SENTADO), 0.42)[1:],
            *((f, _tumbado(f, SENTADO)) for f in range(34, 39)), (39, 0.0), (82, 0.0)]
_ALTURAS += [(83, 0.28), (84, 0.72), (85, 1.24), (86, 1.7), (87, 1.9), (88, 1.66), (89, 1.02)]
_ALTURAS += [*((f, _tumbado(f, LOMO)) for f in (90, 91, 92, 93)), (94, _tumbado(94, 0.2)), (95, _tumbado(95, 0.22)),
             *((f, _tumbado(f, SENTADO)) for f in range(96, 101))]

QUIETOS = (0.0,) * 5
ENCOGE = (0.1, 0.16, 0.04, 0.1, 20.0)
ESTIRA = (-0.36, 0.36, -0.4, 0.33, -62.0)
CUELGA = (0.06, 0.02, -0.2, 0.2, 30.0)
_BRAZOS_V = {s: (s * 0.36, -0.12, 0.84) for s in (-1, 1)}
_ATRAS = {s: (s * 0.33, 0.24, 0.1) for s in (-1, 1)}


# En `margen`, la izquierda lleva la pértiga; la derecha bracea, se agarra al clavarla y se suelta antes.
_EN_PERTIGA = {
    -1: ((73, "e", lambda f: pertiga(AGARRE, min(f, 85))), (85, "e", lambda f: pertiga(AGARRE, min(f, 85)))),
    1: ((73, "c", (0.3, -0.2, 0.1)), (78, "c", (0.3, -0.2, 0.1)),
        (81, "e", lambda f: pertiga(AGARRE - 0.36, min(f, 83))),
        (83, "e", lambda f: pertiga(AGARRE - 0.36, min(f, 83)))),
}


# La pértiga: de la punta a la mano de arriba. En la carrera va con él; clavada, se dobla y se endereza.
_LLEVA = pista((73, (-0.3, 0.06, 0.08)), (78, (-0.3, 0.02, 0.12)), (81, (-0.14, -0.3, 0.7)), (82, (-0.14, -0.3, 0.7)))
_ALZA = pista((73, 15.0), (75, 20.0), (78, 12.0), (80, 0.0))
_VUELA = pista((82, 0.0), (86, 1.0))
_TUMBA = pista((86, 2.0), (87, 7.0), (88, 27.0), (89, 62.0), (90, 89.0), (91, 91.0), (100, 91.0))


def mano_alta(f):
    """Dónde está la mano de arriba."""
    if f <= 82:
        return ATLETA.a_la_escena(_LLEVA(f), f)
    a, t = ATLETA.a_la_escena(_LLEVA(82), 82), _VUELA(f)
    x, y, z = mezcla(a, suma(CAJETIN, (0.06, 0.0, AGARRE)), t)
    return x, y, z + 0.1 * sin(pi * t)


def pertiga(largo, f):
    """El punto de la pértiga que está a `largo` de su punta."""
    if f > 86:  # suelta: cae hacia atrás, girando sobre la punta, hasta quedar tumbada
        a = deg(_TUMBA(f) - 2)
        return CAJETIN[0] - largo * sin(a) * 0.95, -largo * sin(a) * 0.31, max(S + 0.035, CAJETIN[2] + largo * cos(a))
    mano = mano_alta(f)
    sube = deg(_ALZA(f))
    punta = suma(mano, tuple(AGARRE * v for v in (0.955 * cos(sube), 0.297 * cos(sube), sin(sube))))
    punta = mezcla(punta, CAJETIN, suave(max(0, min(1, (f - 77) / 4))))
    d = resta(mano, punta)
    n = hypot(*d)
    comba = 0.62 * sqrt(max(0, AGARRE ** 2 - n ** 2)) if f >= 79 else 0
    t = largo / AGARRE
    x, y, z = suma(punta, tuple(v * t for v in d))
    hueco = comba * sin(pi * min(1, t)) if t < 1 else -comba * (t - 1) * 1.6
    return x - hueco * 0.75, y - hueco * 0.2, z + hueco * 0.2


ATLETA = Papel(
    TALLA,
    cuerpo=((1, SALIDA), (3, (-2.28, -0.65)), (12, ANTES), (15, ANTES), (19, (LX, 0.2)), (23, CAIDO), (28, CAIDO),
            (33, SENTADA), (38, SENTADA), (39, (-1.3, -0.22)), (64, (-1.3, -0.22)), (68, (-1.66, -0.3)),
            (72, (-1.66, -0.3)), (73, SALIDA), (75, (-2.24, -0.64)), (81, (-0.62, -0.1)), (82, (-0.62, -0.1)),
            (84, (-0.3, 0.02)), (87, (0.42, 0.22)), (90, CAIDO), (93, CAIDO), (96, SENTADA),
            (100, SENTADA)),
    rumbo=((1, 72), (3, 106), (13, 108), (15, (0.0, 0.0, 108.0)), (17, (-22.0, 0.0, 150.0)), (19, (-82.0, 0.0, 215.0)),
           (21, (-98.0, 0.0, 222.0)), (23, (-88.0, 0.0, 225.0)), (28, (-88.0, 0.0, 225.0)), (32, (-14.0, 0.0, 294.0)),
           (33, (-6.0, 0.0, 300.0)), (38, (-6.0, 0.0, 300.0)), (39, 30), (50, 30), (60, 40), (64, 40), (68, 32),
           (72, 32), (73, 104), (82, (0.0, 0.0, 104.0)), (84, (-26.0, 0.0, 132.0)), (86, (-68.0, 0.0, 196.0)),
           (87, (-86.0, 0.0, 214.0)), (89, (-98.0, 0.0, 223.0)), (90, (-88.0, 0.0, 225.0)),
           (93, (-88.0, 0.0, 225.0)), (96, (-10.0, 0.0, 296.0)), (97, (-6.0, 0.0, 300.0)), (100, (-6.0, 0.0, 300.0))),
    sube=tuple(_ALTURAS),
    baja=((1, 0.0), (3, 0.08), (5, 0.03), (11, 0.03), (13, 0.17), (15, 0.17), (16, 0.0), (39, 0.0), (52, 0.0),
          (63, 0.0), (65, 0.1), (68, 0.03), (70, 0.0), (73, 0.0), (75, 0.08), (79, 0.03), (81, 0.12), (82, 0.12),
          (83, 0.0), (100, 0.0)),
    tronco=((1, Z), (3, (14, 0, 0)), (11, (16, 0, 0)), (13, (20, 0, 0)), (15, (20, 0, 0)), (17, (-6, 0, 0)),
            (19, (-22, 0, 0)), (21, (-14, 0, 0)), (23, (8, 0, 0)), (28, (8, 0, 0)), (33, (4, 0, 0)), (38, (4, 0, 0)),
            (39, Z), (62, Z), (65, (-4, 0, 0)), (68, (-20, 0, 0)), (71, (-14, 0, 0)), (72, (-14, 0, 0)),
            (73, (4, 0, 0)), (76, (12, 0, 0)), (80, (6, 0, 0)), (81, (2, 0, 0)), (82, (2, 0, 0)), (84, (-4, 0, 0)),
            (87, (-12, 0, 0)), (90, (8, 0, 0)), (93, (8, 0, 0)), (97, (4, 0, 0)), (100, (4, 0, 0))),
    cabeza=((1, (0, 0, -20)), (3, (-12, 0, 0)), (13, (-24, 0, 0)), (15, (-24, 0, 0)), (19, (10, 0, 0)),
            (23, (22, 0, 0)), (28, (22, 0, 0)), (33, (0, 0, 10)), (38, (0, 0, 10)), (39, (-4, 0, 10)),
            (43, (-4, 0, 10)), (47, (-10, 0, -40)), (50, (-10, 0, -40)), (54, (-16, 0, 14)), (60, (-34, 0, 14)),
            (62, (-34, 0, 14)), (66, (-38, 0, 10)), (70, (-34, 0, 10)), (72, (-34, 0, 10)), (73, (-8, 0, 0)),
            (81, (-26, 0, 0)), (82, (-26, 0, 0)), (87, (12, 0, 0)), (90, (22, 0, 0)), (93, (22, 0, 0)),
            (97, (-6, 0, 10)), (100, (-6, 0, 10))),
    anda=((3, 12), (64, 68), (75, 81)),
    pies=((1, QUIETOS), (15, QUIETOS), (17, (0.1, 0.1, -0.12, 0.22, 20.0)), (19, ENCOGE),
          (21, (-0.16, 0.12, -0.2, 0.1, 0.0)), (23, (-0.3, 0.2, -0.24, 0.12, -10.0)),
          (28, (-0.3, 0.2, -0.24, 0.12, -10.0)), (32, ESTIRA), (38, ESTIRA), (39, QUIETOS), (82, QUIETOS),
          (84, CUELGA), (86, ENCOGE), (88, (-0.16, 0.12, -0.2, 0.1, 0.0)), (90, (-0.3, 0.2, -0.24, 0.12, -10.0)),
          (93, (-0.3, 0.2, -0.24, 0.12, -10.0)), (96, ESTIRA), (100, ESTIRA)),
    manos={s: (
        (1, "c", CAIDA[s]), (3, "c", (s * 0.28, -0.2, 0.12)), (11, "c", (s * 0.28, -0.2, 0.12)), (13, "c", _ATRAS[s]),
        (15, "c", _ATRAS[s]), (17, "c", _BRAZOS_V[s]), (20, "c", (s * 0.5, -0.1, 0.42)),
        (23, "c", (s * 0.56, 0.0, 0.5)), (28, "c", (s * 0.56, 0.0, 0.5)), (31, "c", (s * 0.4, -0.2, 0.3)),
        (34, "c", _BRAZOS_V[s]), (38, "c", _BRAZOS_V[s]), (39, "c", CAIDA[s]), (62, "c", CAIDA[s]),
        (66, "c", (s * 0.52, -0.2, 0.42)), (69, "c", (s * 0.46, -0.22, 0.34)), (72, "c", (s * 0.46, -0.22, 0.34)),
        *_EN_PERTIGA[s],
        (88, "c", (s * 0.5, -0.1, 0.42)), (90, "c", (s * 0.56, 0.0, 0.5)), (93, "c", (s * 0.56, 0.0, 0.5)),
        (97, "c", _BRAZOS_V[s]), (100, "c", _BRAZOS_V[s])) for s in (-1, 1)},
)

# La jueza: tablilla en el brazo o, en `exige`, la hoja con las dos manos.
ALZADA = pista((39, 0.0), (41, -0.08), (46, 1.08), (48, 1.0), (72, 1.0))
_CARPETA = (-0.12, -0.27, 0.16)
JUEZA = Papel(
    1.2,
    cuerpo=((1, (-0.42, 2.3)), (100, (-0.42, 2.3))),
    rumbo=((1, -16), (38, -16), (39, -36), (72, -36), (73, -16), (92, -16), (94, -6), (100, -6)),
    baja=((1, 0.0), (28, 0.0), (30, 0.07), (33, 0.0), (39, 0.0), (41, 0.1), (46, 0.0), (92, 0.0), (93, 0.08), (95, 0.0),
          (100, 0.0)),
    tronco=((1, Z), (15, Z), (19, (-6, 0, 0)), (25, (4, 0, 0)), (28, (4, 0, 0)), (32, Z), (38, Z), (39, (8, 0, 0)),
            (41, (14, 0, 0)), (46, (-6, 0, 0)), (48, Z), (92, Z), (93, (-8, 0, -14)), (95, (8, 0, 12)), (97, Z),
            (100, Z)),
    cabeza=((1, (0, 0, -10)), (4, (4, 0, -14)), (12, (4, 0, 34)), (15, (4, 0, 34)), (19, (-14, 0, 40)),
            (23, (0, 0, 52)), (28, (0, 0, 52)), (31, (12, 0, 40)), (33, (-6, 0, 40)), (35, (4, 0, 40)),
            (38, (4, 0, 40)), (39, (10, 0, 0)), (46, (-8, 0, 0)), (50, (-8, 0, 0)), (54, (-14, 0, 40)),
            (60, (-24, 0, 44)), (72, (-24, 0, 44)), (73, (4, 0, -10)), (81, (4, 0, 34)), (82, (4, 0, 34)),
            (87, (-22, 0, 40)), (90, (0, 0, 46)), (92, (0, 0, 46)), (95, (-20, 0, 30)), (100, (-20, 0, 30))),
    manos={
        -1: ((1, "c", (-0.24, -0.22, 0.06)), (38, "c", (-0.24, -0.22, 0.06)),
             (39, "e", lambda f: en_hoja(_agarre(-1, f), f)), (72, "e", lambda f: en_hoja(_agarre(-1, f), f)),
             (73, "c", (-0.24, -0.22, 0.06)), (100, "c", (-0.24, -0.22, 0.06))),
        1: ((1, "c", CAIDA[1]), (28, "c", CAIDA[1]), (32, "c", (0.44, -0.18, 0.8)), (38, "c", (0.44, -0.18, 0.8)),
            (39, "e", lambda f: en_hoja(_agarre(1, f), f)), (72, "e", lambda f: en_hoja(_agarre(1, f), f)),
            (73, "c", CAIDA[1]), (87, "c", CAIDA[1]), (90, "c", (0.44, 0.12, 0.66)), (92, "c", (0.44, 0.12, 0.66)),
            (93, "c", (0.42, -0.24, 0.72)), (95, "c", (0.3, -0.42, 0.5)), (98, "c", (0.34, -0.4, 0.5)),
            (100, "c", (0.34, -0.4, 0.5))),
    },
)


def hoja(f):
    """(sitio, giro en z) de la hoja: sale de abajo, del revés, y acaba en alto mirando a la cámara."""
    t = ALZADA(max(39, min(72, f)))
    x, y = JUEZA.cuerpo(f)
    lejos = 0.34 - 0.06 * t
    return (x - 0.6 * lejos, y - 0.8 * lejos, S + 0.95 + 1.25 * t), GIRO + 180 * (1 - max(0, min(1, t)))


def _agarre(lado, f):
    """La mano sujeta la hoja por el canto y resbala hasta el mango al levantarla."""
    return mezcla((lado * 0.46, 0.0, -0.12), (lado * 0.3, 0.0, -0.68), max(0, min(1, ALZADA(f))))


def en_hoja(p, f):
    sitio, giro = hoja(f)
    if giro > GIRO + 90:  # del revés, cada mano sigue en su lado
        p = (-p[0], -p[1], p[2])
    return suma((*gira(p[:2], giro), p[2]), sitio)


GIRO = CAMERA[2] - ESC
VUELO = (93, 96)


def marca(f):
    """(sitio, vueltas) de la flecha menta: de la mano de la jueza al poste."""
    fin = (LX, LY, S + MARCA)
    if f >= VUELO[1]:
        return fin, golpes(f, (96, 98, 9.0))
    t = (f - VUELO[0]) / (VUELO[1] - VUELO[0])
    x, y, z = mezcla(JUEZA.a_la_escena((0.42, -0.24, 0.8), VUELO[0]), fin, max(0, t))
    return (x, y, z + 1.2 * t * (1 - t)), -360 * (1 - t)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        liston=(LX, -0.45, S + MEDIA + SOBRE),
        poste=(LX - 0.1, -LY, S + 1.72),
        colchoneta=(CX, -CANCHO / 2, S + 0.27),
        atleta=ATLETA.a_la_escena((0, 0, 0.68), 1),
        jueza=JUEZA.a_la_escena((0, 0, 0.68), 1),
        minimo=(LX, 0.0, S + 2.06),
        exige=(LX, 0.25, S + TOPE + SOBRE),
        margen=(*suma(gira((-0.42, -0.05), GIRO), (LX, LY)), S + MARCA),
        foco=(LX, 0.0, S + 1.64),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pista(escena):
    """Suelo naranja teja con el pasillo de la carrera, el arco de salida y el cajetín de la pértiga."""
    cyl(escena, (0, 0, S - 0.006), 2.84, 0.012, TEJA, 0.004, n=128)
    ring(escena, (0, 0, S + 0.001), 2.72, 0.016, MARFIL)
    calle = group("Calles", escena, (-1.32, -0.33, S + 0.002), (0, 0, deg(17.5)))
    for y, largo, x in ((-0.84, 2.0, 0.22), (-0.42, 2.2, 0.12), (0.42, 2.3, 0.06), (0.84, 2.1, 0.12)):
        box(calle, (x, y, 0), (largo, 0.05, 0.01), MARFIL, 0.003)
    box(calle, (-1.02, 0, 0), (0.06, 0.84, 0.01), MARFIL, 0.003)
    for i in range(3):
        box(calle, (-0.55 + i * 0.5, 0, 0), (0.24, 0.045, 0.01), TEJA_2, 0.003)
    box(escena, (CAJETIN[0] + 0.02, 0, S + 0.012), (0.34, 0.26, 0.024), brass(rims), 0.01)
    box(escena, (CAJETIN[0] + 0.02, 0, S + 0.024), (0.24, 0.16, 0.012), ink, 0.004)


def hacer_poste(escena, s):
    """Poste de porcelana con pie, muescas grandes y remate. Devuelve el grupo que vibra."""
    g = group("Poste", escena, (LX, s * LY, S))
    box(g, (-0.02, 0, 0.05), (0.56, 0.44, 0.1), CARA, 0.035)
    box(g, (-0.02, 0, 0.115), (0.4, 0.32, 0.05), brass(), 0.018)
    box(g, (0, 0, ALTO / 2 + 0.06), (0.17, 0.17, ALTO - 0.1), PORCELANA, 0.035)
    for i in range(9):
        box(g, (0, 0, 0.36 + i * 0.255), (0.186, 0.186, 0.06), CELESTE if i % 2 else AZUL, 0.012)
    box(g, (0, 0, ALTO + 0.03), (0.23, 0.23, 0.07), brass(), 0.025)
    ball(g, (0, 0, ALTO + 0.1), 0.075, brass(), n=24)
    return g


def hacer_carro(escena, s):
    """Carro de latón que abraza el poste, con su pomo y la uña donde descansa el listón."""
    g = group("Carro", escena)
    for x in (-0.12, 0.12):
        box(g, (x, 0, 0), (0.05, 0.29, 0.2), brass(), 0.016)
    for y in (-0.12, 0.12):
        box(g, (0, y, 0), (0.29, 0.05, 0.2), brass(), 0.016)
    cyl(g, (-0.18, 0, 0), 0.05, 0.09, CARA, 0.014, (0, pi / 2, 0), n=24)
    box(g, (0, -s * 0.2, 0.055), (0.16, 0.16, 0.035), brass(rims), 0.01)
    graba(g, "location", lambda f: (LX, s * LY, S + carro(s, f)))


def hacer_liston(escena):
    """Listón de siete tramos claros y azules, con sus remates."""
    g = group("Listón", escena)
    tumba = (pi / 2, 0, 0)
    largo = 2 * LY - 0.31
    for i in range(7):
        y = (i - 3) * largo / 7
        cyl(g, (0, y, 0), 0.066, largo / 7 + 0.002, AZUL if i % 2 else PORCELANA, 0.006, tumba, n=32)
    for s in (-1, 1):
        box(g, (0, s * (largo / 2 - 0.04), -0.02), (0.15, 0.09, 0.12), CARA, 0.02)
    graba(g, "location", lambda f: (LX, 0, S + liston(f)[0]))
    graba_giro(g, lambda f: (liston(f)[1], 0, 0))


def hacer_tope(poste, s):
    """Tope de latón: un pestillo que cuelga del poste y gira hasta quedar debajo del carro."""
    cyl(poste, (-0.115, 0, TOPE - 0.2), 0.1, 0.05, brass(rims), 0.014, (0, pi / 2, 0), n=32)
    g = group("Tope", poste, (-0.165, 0, TOPE - 0.2))
    cyl(g, Z, 0.115, 0.05, brass(), 0.016, (0, pi / 2, 0), n=32)
    box(g, (0, 0, -0.3), (0.05, 0.13, 0.5), brass(), 0.02)
    ball(g, (-0.01, 0, -0.56), 0.095, CARA, n=24)
    abre = pista((1, 0.0), (63, 0.0), (64, -14.0), (67, 100.0), (68, 82.0), (70, 90.0), (72, 90.0), (73, 0.0),
                 (100, 0.0))
    graba_giro(g, lambda f: (-s * abre(f), 0, 0))


def hacer_colchoneta(escena):
    """Colchoneta de dos pisos con ribetes, asas y respiraderos. Se hunde desde su base."""
    box(escena, (CX, 0, S + 0.02), (CLARGO + 0.04, CANCHO + 0.04, 0.04), CARA, 0.015)
    g = group("Colchoneta", escena, (CX, 0, S + 0.03))
    for z, h, color in ((0.115, 0.23, AZUL_3), (0.345, 0.25, AZUL)):
        box(g, (0, 0, z), (CLARGO, CANCHO, h), color, 0.07, seg=4)
    for z in (0.235, 0.462):
        box(g, (0, 0, z), (CLARGO + 0.012, CANCHO + 0.012, 0.026), MARFIL, 0.012)
    box(g, (0, 0, 0.466), (CLARGO - 0.16, CANCHO - 0.16, 0.02), AZUL_2, 0.008)
    for x in (-0.4, 0.4):
        line(g, [(x - 0.13, -CANCHO / 2 - 0.005, 0.38), (x, -CANCHO / 2 - 0.05, 0.31),
                 (x + 0.13, -CANCHO / 2 - 0.005, 0.38)],
             0.02, MARFIL, soft=True)
        for k in range(3):
            cyl(g, (x - 0.1 + k * 0.1, -CANCHO / 2 - 0.002, 0.12), 0.025, 0.02, brass(rims), 0.005, FRONT, n=16)
    graba(g, "scale", lambda f: (1 + 0.06 * (1 - BLANDA(f)), 1 + 0.06 * (1 - BLANDA(f)), BLANDA(f)))


def hacer_pertiga(escena):
    """Pértiga de diez tramos, que se comba, con su puño de cinta. Solo en `margen`."""
    ve = group("Pértiga", escena)
    n = 10
    for i in range(n):
        g = group("Tramo", ve)
        cyl(g, (0, 0, -0.5), 0.042, 1.0, CARA if i in (7, 8) else MARFIL if i % 2 else VIOLETA, 0.002, n=18)
        if i == 0:
            ball(g, Z, 0.052, ink, n=14)

        def tramo(f, i=i):
            f = max(73, f)
            return pertiga(i * PERTIGA / n, f), pertiga((i + 1) * PERTIGA / n, f)
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(resta(*tramo(f)[::-1])))
        graba(g, "scale", lambda f, tramo=tramo: (1, 1, hypot(*resta(*tramo(f))) * 1.03))
    visible(ve, (73, 100))


def hacer_hoja(escena, giro):
    """La hoja grande: marco, papel y, por un lado, la silueta de cabeza y hombros."""
    ve = group("Hoja a la vista", escena)
    g = group("Hoja", ve)
    box(g, Z, (0.92, 0.04, 1.02), CARA, 0.018)
    box(g, (0, -0.02, 0), (0.84, 0.02, 0.94), MARFIL, 0.008)
    box(g, (0, 0.021, 0), (0.84, 0.012, 0.94), CREMA, 0.005)
    for s in (-1, 1):
        cyl(g, (s * 0.3, 0, -0.63), 0.026, 0.26, MADERA_3, 0.008, n=18)
    ball(g, (0, -0.03, 0.17), (0.155, 0.03, 0.18), AZUL, n=36)
    hombros = group("Hombros", g, (0, -0.032, -0.36))
    cyl(hombros, (0, 0, 0.12), 0.33, 0.26, AZUL, 0.05, Z, n=48, top=0.24)
    cyl(hombros, (0, -0.1, 0.3), 0.07, 0.14, AZUL, 0.004, Z, n=24)
    hombros.scale = (1, 0.09, 1)
    box(g, (0, -0.04, 0.485), (0.3, 0.06, 0.07), brass(), 0.018)
    graba(g, "location", lambda f: hoja(f)[0])
    graba_giro(g, lambda f: (0, 0, hoja(f)[1] - GIRO + giro))
    visible(ve, (39, 72))


def hacer_marca(escena, giro):
    """Flecha menta con abrazadera que se planta en el poste, y la franja que mide lo que sobra."""
    ve = group("Marca a la vista", escena)
    g = group("Marca", ve)
    v = group("De cara", g, Z, (0, 0, deg(giro)))
    box(v, (-0.5, -0.03, 0), (0.44, 0.08, 0.16), lit(mint, 0.7), 0.025)
    cyl(v, (-0.36, -0.03, 0), 0.23, 0.1, lit(mint, 0.7), 0.02, (FRONT[0], pi / 2, 0), n=3)  # la punta, al poste
    box(g, Z, (0.25, 0.25, 0.13), PORCELANA, 0.03)
    graba(g, "location", lambda f: marca(max(f, VUELO[0]))[0])
    graba_giro(g, lambda f: (0, 0, marca(max(f, VUELO[0]))[1]))
    visible(ve, (93, 100))
    franja = group("Franja a la vista", escena, (LX, LY, S + MEDIA + 0.11))
    f_ = group("Franja", franja)
    box(f_, (0, 0, 0.5), (0.2, 0.2, 1.0), lit(mint, 0.4), 0.012)
    crece = pista((1, 0.05), (95, 0.05), (98, MARCA - MEDIA - 0.17), (100, MARCA - MEDIA - 0.17))
    graba(f_, "scale", lambda f: (1, 1, crece(f)))
    visible(franja, (96, 100))


def hacer_fondo(escena, giro):
    """Valla de paneles en arco, dos focos y la cuerda de banderines. Devuelve los banderines, que ondean."""
    for i in range(8):
        a = -10 + i * 13.2
        g = group("Panel", escena, (2.74 * cos(deg(a)), 2.74 * sin(deg(a)), S), (0, 0, deg(a - 90)))
        box(g, (0, 0, 0.42), (0.59, 0.06, 0.62), (CREMA, CELESTE)[i % 2], 0.03)
        box(g, (0, -0.034, 0.42), (0.45, 0.014, 0.12), (CELESTE, MARFIL)[i % 2], 0.005)
        box(g, (0, 0, 0.76), (0.62, 0.09, 0.05), PORCELANA, 0.018)
        for s in (-0.22, 0.22):
            box(g, (s, 0, 0.055), (0.05, 0.12, 0.11), CARA, 0.012)
    puntas = ((0.34, 2.56), (2.52, -0.3))
    for x, y in puntas:
        cyl(escena, (x, y, S + 0.06), 0.13, 0.12, CARA, 0.03, n=36)
        cyl(escena, (x, y, S + 1.56), 0.04, 3.02, brass(rims), 0.012, n=24, top=0.032)
        g = group("Foco", escena, (x, y, S + 3.05), (deg(16), 0, deg(giro)))
        box(g, Z, (0.52, 0.1, 0.27), CARA, 0.035)
        for s in (-0.125, 0.125):
            cyl(g, (s, -0.05, 0), 0.1, 0.05, PORCELANA, 0.014, FRONT, n=32)
            cyl(g, (s, -0.07, 0), 0.078, 0.03, lit("#fff1c9", 1.3), 0.008, FRONT, n=32)
    (x0, y0), (x1, y1) = puntas

    def cuerda(t):
        return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, S + 2.82 - 1.3 * t * (1 - t)
    line(escena, [cuerda(i / 12) for i in range(13)], 0.012, MARFIL)
    banderines = []
    rumbo = atan2(y1 - y0, x1 - x0)
    for i in range(9):
        g = group("Banderín", escena, cuerda((i + 0.75) / 9.5), (0, 0, rumbo))
        cyl(g, (0, 0, -0.1), 0.155, 0.022, (MARFIL, VIOLETA, CELESTE)[i % 3], 0.004, (pi / 2, pi / 6, 0), n=3)
        banderines.append(g)
    return banderines, rumbo


def hacer_tablilla(jueza_tronco):
    """Tablilla con pinza de latón y hoja de renglones, en el brazo de la jueza."""
    ve = group("Tablilla", jueza_tronco)
    g = group("En el brazo", ve, _CARPETA, (deg(-58), 0, deg(8)))
    box(g, Z, (0.3, 0.38, 0.025), MADERA_3, 0.01)
    box(g, (0, -0.015, 0.016), (0.25, 0.31, 0.01), MARFIL, 0.003)
    box(g, (0, 0.165, 0.025), (0.13, 0.05, 0.03), brass(), 0.01)
    for i in range(4):
        box(g, (0.02, 0.08 - i * 0.06, 0.023), (0.16, 0.016, 0.006), CELESTE, 0.002)
        ball(g, (-0.09, 0.08 - i * 0.06, 0.023), 0.012, AZUL, n=10)
    visible(ve, (1, 38), (73, 100))


def aire_atleta(t, n):
    """Cinta del pelo, tirantes de la camiseta, dorsal liso y cinturilla."""
    ring(n, (0, 0.0, 0.235), 0.192, 0.026, MARFIL)
    ring(t, (0, 0, 0.415), 0.095, 0.022, MARFIL)
    box(t, (0, -0.208, 0.2), (0.2, 0.02, 0.17), MARFIL, 0.012, (deg(5), 0, 0))
    box(t, (0, -0.219, 0.2), (0.12, 0.012, 0.05), AZUL, 0.005, (deg(5), 0, 0))
    box(t, (0, 0.205, 0.2), (0.2, 0.02, 0.17), MARFIL, 0.012, (deg(-5), 0, 0))
    cyl(t, (0, 0, 0.0), 0.216, 0.045, MARFIL, 0.012)


def aire_jueza(t, n):
    """Solapas, botones, pañuelo violeta, moño y gorra de visera."""
    ring(t, (0, 0, 0.42), 0.1, 0.03, VIOLETA)
    for s in (-1, 1):
        box(t, (s * 0.062, -0.196, 0.28), (0.065, 0.024, 0.19), CREMA_2, 0.01, (deg(5), deg(-14 * s), 0))
    for z in (0.06, 0.14):
        ball(t, (0.0, -0.22, z), (0.02, 0.012, 0.02), brass(), n=12)
    ball(n, (0, 0.24, 0.16), (0.1, 0.1, 0.1), "#4a2f2a", n=20)
    cyl(n, (0, 0.03, 0.335), 0.2, 0.1, MARFIL, 0.04, n=40, top=0.15)
    box(n, (0, -0.2, 0.3), (0.27, 0.2, 0.025), VIOLETA, 0.012, (deg(8), 0, 0))
    hacer_tablilla(t)


VIENTO = ((3, 13, 14), (16, 26, 30), (28, 36, 22), (41, 49, 18), (51, 61, 24), (63, 71, 24), (74, 81, 16), (83, 91, 32),
          (93, 98, 26))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=CELESTE)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_pista(escena)
    banderines, rumbo = hacer_fondo(escena, giro)
    hacer_colchoneta(escena)
    for s in (-1, 1):
        poste = hacer_poste(escena, s)
        hacer_carro(escena, s)
        hacer_tope(poste, s)
        # El poste acusa los tirones, los topes y la marca.
        tandas = ((52, 60, 1.3), (66, 71, 1.6), *(((95, 98, 2.2),) if s > 0 else ()))
        graba_giro(poste, lambda f, tandas=tandas: (golpes(f, *tandas), 0, 0))
    hacer_liston(escena)
    hacer_pertiga(escena)
    hacer_persona(escena, ATLETA, "Atleta", "#4fa9e8", "#4fa9e8", "#27406f", "#5a3425", "#be7556", aire_atleta,
                  (1, 100))
    hacer_persona(escena, JUEZA, "Jueza", CREMA, CREMA, "#5c6b86", "#4a2f2a", "#e0a67c", aire_jueza, (1, 100))
    hacer_hoja(escena, giro)
    hacer_marca(escena, giro)
    # Los banderines ondean con cada salto y con cada tirón, uno detrás de otro.
    for i, g in enumerate(banderines):
        def ondea(f, i=i):
            return sum(k * sin(0.95 * (f - a) - 0.5 * i) * sin(pi * (f - a) / (b - a))
                       for a, b, k in VIENTO if a < f < b)
        graba_giro(g, lambda f, ondea=ondea: (ondea(f), 0, rumbo * 180 / pi))
    return dict(ACCIONES)
