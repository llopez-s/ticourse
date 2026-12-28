"""El taller del sastre: los tirantes no sustituyen al cinturón, se suman a él.

Un maniquí de sastre enorme, con pantalón azul gris y cinturón marfil de canto celeste, sobre un pie de madera. A la
derecha, el sastre: chaleco oliva, gafas, bigote y cinta métrica al cuello. A la izquierda, una cajonera de tres
cajones con su acerico y sus carretes. Detrás, la pared verde oliva con rollos de tela, tijeras y regla. Sin letras.

- `tirantes`: el sastre saca unos tirantes menta y los lanza sobre los hombros del maniquí; las cuatro
  pinzas se cierran en cadena, el cinturón sigue en su sitio y el maniquí gira un cuarto y vuelve.
- `cajones`: (corte: con cinturón y tirantes) se abren los tres cajones y asoman unos botones, una hebilla y una
  pajarita, que salta a la mano del sastre; él la coloca de un brinco en el cuello.
- `estira`: (corte: cinturón y tirantes, sin pajarita y con los cajones cerrados) el sastre tira del cinturón, que
  aguanta, y de los tirantes, que vuelven con un latigazo y hacen botar el pantalón; levanta el pulgar.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  tirantes  1 el sastre se lleva la mano atrás, saca los tirantes y los enseña en alto          reposo 10-11
           12 los lanza (salen en 13 y caen en 19) y las pinzas se cierran en 21, 23, 25 y 27   reposo 28-29
           30 el maniquí gira un cuarto (34) y vuelve                                           reposo 39-40
  cajones  41 los tres cajones se abren en cadena y asoma lo que guardan                        reposo 54-55
           56 la pajarita salta en arco hasta la mano del sastre (61)                           reposo 61-62
           63 brinco: la pajarita llega al cuello (68), que rebota                              reposo 71-72
  estira   73 tira de la punta del cinturón: el maniquí se inclina, el cinturón aguanta         reposo 81-82
           83 tira de un tirante (86) y lo suelta (87): latigazo y bote del pantalón            reposo 91-92
           93 levanta el pulgar con un saltito                                                  reposo 98-100

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import cadena
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, mint, rims, ring

CAMERA = (5.8, 1.7, 16, 10)
ACCIONES = dict(tirantes=[1, 40], cajones=[41, 72], estira=[73, 100])
# Los tirantes en alto y en el aire, el maniquí de lado, la pajarita en el aire, el brinco y los dos tirones.
EXTREMOS = [9, 16, 34, 58, 67, 77, 86, 89]
# Los tirantes, ya abrochados; la pajarita, en el cuello.
LATE_ANCHORS = {"tirante": 28, "tirantes": 28, "estira": 28, "cajones": 71}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cinturon": (-0.2861, -0.2133, 1.823),  # el cinturón, a la izquierda de la hebilla (siempre)
    "tirante": (-0.2668, -0.2808, 2.5742),  # el tirante de la izquierda, en el pecho (28-100)
    "cajon": (-1.6391, -0.7828, 0.92),  # frente del cajón de en medio, cerrado (1-45 y 73-100)
    "sastre1": (1.4658, -0.1223, 2.1),  # la cabeza del sastre (en reposo, 1-72)
    "tirantes": (0.3765, 0.0762, 3.013),  # el tirante de la derecha, en el hombro (28-100)
    "cajones": (0.0397, -0.1589, 3.121),  # la pajarita, en el cuello (71-72)
    "estira": (0.3298, -0.1751, 2.332),  # el tirante de la derecha, donde tira de él (28-100)
    "foco": (0.0515, -0.2556, 2.46),  # el pecho del maniquí
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
RADIO = 2.65  # la peana de siempre (3.1) no cabe en un encuadre de 5.8
FIN = ACCIONES["estira"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 7  # giro de la escena en el mundo

OLIVA, OLIVA_2, OLIVA_3 = "#6f7a3c", "#8a9553", "#525b2a"
PANA, PANA_2 = "#6c7f9b", "#53657f"
LINO, LINO_2 = "#eadfc6", "#c9b993"
MADERA, MADERA_2, MADERA_3 = "#d6ae78", "#b98a52", "#8a5f35"
MARFIL, CREMA = "#f7efdc", "#efe3cb"
MENTA_2 = "#2fae96"
AMBAR, AMBAR_2 = "#f0a73c", "#c97f1f"
MOSTAZA, BURDEOS, CIRUELA = "#e0b33c", "#8c3344", "#6d3b5e"

# Maniquí: alturas desde el suelo. El cinturón va por debajo de la pretina, donde muerden las pinzas.
MX, MY, TALLE = 0.02, 0.14, 1.1
CINTURA, PRETINA, PECHO, NUCA = 1.33, 1.455, 2.14, 2.54
R_CINTURA, R_PECHO, PLANO = 0.45, 0.62, 0.68  # el cuerpo es una elipse: `PLANO` es su fondo entre su ancho
CAJA = (-1.52, -0.12)  # cajonera
CAJON_Z, CAJON_H = (0.24, 0.56, 0.88), 0.29
SALE = (0.68, 0.47, 0.26)  # cuánto se abre cada cajón, de abajo arriba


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


PINZAS = cadena(4, 19, 2)  # cada pinza tarda tres poses en cerrarse
_TUERCE = pista((1, 0.0), (30, 0.0), (31, -10.0), (34, 97.0), (35, 90.0), (36, 90.0), (38, -7.0), (39, 0.0), (100, 0.0))
_VENCE = pista((1, 0.0), (75, 0.0), (77, 7.0), (78, 7.0), (79, 1.0), (80, -3.0), (81, 0.0), (82, 0.0), (84, 0.0),
               (86, 5.0), (87, 5.0), (88, -6.0), (89, 3.0), (90, -1.5), (91, 0.0), (92, 0.0), (100, 0.0))
BOTE = pista((1, 0.0), (87, 0.0), (88, 0.17), (89, 0.12), (90, 0.03), (91, 0.0), (92, 0.0), (100, 0.0))


def maniqui(f):
    """Giros del maniquí: cabecea al recibir los tirantes, con cada pinza y con la pajarita."""
    cabecea = golpes(f, (18, 21, 3.0), *((p + 1, p + 4, 2.4) for p in PINZAS), (67, 71, 4.0))
    return cabecea, _VENCE(f) + golpes(f, (95, 98, 2.0)), _TUERCE(f)


def en_maniqui(p, f):
    return suma((v * TALLE for v in rota(p, maniqui(f))), (MX, MY, S))


def pecho(x, z, fuera=0.02):
    """La `y` de la superficie de delante del cuerpo en ese punto."""
    if z < PECHO:
        r = R_CINTURA + (R_PECHO - R_CINTURA) * max(0, (z - PRETINA) / (PECHO - PRETINA))
    else:
        r = R_PECHO * sqrt(max(0, 1 - ((z - PECHO) / 0.32) ** 2))
    return -PLANO * sqrt(max(0, r * r - x * x)) - fuera


def _hombro(x):
    return PECHO + 0.32 * sqrt(1 - (x / R_PECHO) ** 2) + 0.02


# El tirante puesto: de delante, abajo, a la espalda, pasando por el hombro.
PUESTO = [(x, pecho(x, z), z) for x, z in ((0.25, 1.68), (0.26, 1.79), (0.275, 1.9), (0.29, 2.01), (0.305, 2.13))]
PUESTO += [(0.32, pecho(0.32, 2.29), 2.3), (0.33, -0.12, _hombro(0.33) - 0.02), (0.33, 0.02, _hombro(0.33) + 0.005)]
PUESTO += [(0.33, 0.2, 2.36), (0.29, 0.43, 2.13), (0.22, 0.38, 1.8), (0.15, 0.33, 1.5)]
N = len(PUESTO)
PESOS = (0.45, 1.0, 0.85, 0.6, 0.35, 0.12, 0.03) + (0.0,) * 5  # cuánto cede cada punto al tirar
TIRA = pista((1, 0.0), (84, 0.0), (86, 1.0), (87, 1.0), (88, -0.06), (89, 0.14), (90, -0.04), (91, 0.0), (92, 0.0),
             (100, 0.0))
LARGO = pista((1, 0.1), (4, 0.1), (9, 1.0), (100, 1.0))
SUELTA, LLEGA = 13, 19


def en_mano(s, i, f):
    """Los tirantes doblados sobre la mano, con los cabos colgando. En la escena."""
    v = 2 * i / (N - 1) - 1
    lado = max(-1, min(1, v * 3.2))
    x, y, z = SASTRE.a_la_escena(SASTRE.mano(1, min(f, SUELTA)), min(f, SUELTA))
    vuelo = 0.05 * sin(0.9 * f + 2 * v) * abs(v)
    return x + 0.075 * lado + s * 0.16 + vuelo, y - 0.05 + s * 0.02, z + 0.06 - 0.92 * LARGO(f) * abs(v)


def tirante(s, i, f):
    """Punto `i` del tirante de ese lado, en el maniquí. Los cabos llegan más tarde que el centro."""
    x, y, z = PUESTO[i]
    fijo = (s * x, y, z)
    if f < LLEGA + 2:
        a = tuple(v / TALLE for v in resta(en_mano(s, i, f), (MX, MY, S)))
        if f <= SUELTA:
            return a
        t = (f - SUELTA) / (LLEGA - SUELTA)
        v = abs(2 * i / (N - 1) - 1)
        u = max(0, min(1, t * 1.12 - 0.3 * v))
        q = mezcla(a, fijo, suave(u))
        return q[0], q[1] - 0.25 * sin(pi * u) * (i < 6), q[2] + 0.72 * 4 * u * (1 - u)
    k = TIRA(f) * PESOS[i] * (1 if s > 0 else 0.12)
    return fijo[0] + 0.46 * k, fijo[1] - 0.3 * k, fijo[2] - 0.2 * k + BOTE(f) * max(0, 1 - i / 4)


MUERDE = ((-1, -0.375), (-1, -0.125), (1, 0.125), (1, 0.375))  # (tirante, x) de cada pinza


def pinza(k, f):
    """(sitio, apertura en grados) de una pinza: cuelga del tirante hasta que muerde la pretina."""
    s, x = MUERDE[k]
    muerde = (x, pecho(x, PRETINA + 0.05, 0.035), PRETINA + 0.05 + BOTE(f))
    a = PINZAS[k]
    t = suave(max(0, min(1, (f - a) / 2)))
    cabo = tirante(s, 0, f)
    meneo = 0.05 * sin(1.3 * f + k)
    libre = (cabo[0] + (x - s * 0.25) * 0.8 + meneo * (1 - t), cabo[1] - 0.06, cabo[2] - 0.2)
    return mezcla(libre, muerde, t), 58.0 * (1 - suave(max(0, min(1, (f - a - 1) / 1.5))))


# La punta del cinturón: en reposo cuelga a la derecha de la hebilla; tirante, va recta a la mano del sastre.
_CUELGA = ((0.12, -0.36, CINTURA), (0.27, -0.325, CINTURA - 0.005), (0.41, -0.25, CINTURA - 0.04),
           (0.485, -0.2, CINTURA - 0.15), (0.5, -0.2, CINTURA - 0.27))
JALA = pista((1, 0.0), (75, 0.0), (77, 1.0), (78, 1.0), (80, 0.0), (100, 0.0))


def punta(i, f):
    recta = mezcla(_CUELGA[0], (0.66, -0.52, CINTURA + 0.03), i / 4)
    return mezcla(_CUELGA[i], recta, JALA(f))


# La cajonera y lo que asoma.
ABRE = [pista((1, 0.0), (42 + 3 * i, 0.0), (45 + 3 * i, 1.09), (47 + 3 * i, 1.0), (72, 1.0), (73, 0.0), (100, 0.0))
        for i in range(3)]
ASOMA = [pista((1, 88.0), (43 + 3 * i, 88.0), (46 + 3 * i, -16.0), (47 + 3 * i, 5.0), (48 + 3 * i, 0.0), (72, 0.0),
               (73, 88.0), (100, 88.0)) for i in range(3)]


def cajon(i, f):
    """Sitio del cajón `i` (0, el de abajo) en la cajonera."""
    return 0.0, -SALE[i] * ABRE[i](f), CAJON_Z[i]


def en_cajonera(p):
    return suma((*gira(p[:2], RUMBO_CAJA), p[2]), (*CAJA, S))


RUMBO_CAJA = CAMERA[2] - ESC + 4
VUELO, COLOCA = (56, 61), (66, 68)
CUELLO = (0.0, -0.215, NUCA - 0.03)


def pajarita(f):
    """(sitio, giro) de la pajarita desde que asoma, en la escena."""
    if f <= VUELO[0]:
        x, y, z = cajon(2, f)
        return en_cajonera((x, y - 0.24, z + 0.2)), (-ASOMA[2](f), 0, RUMBO_CAJA)
    if f <= VUELO[1]:
        t = (f - VUELO[0]) / (VUELO[1] - VUELO[0])
        sale, _ = pajarita(VUELO[0])
        x, y, z = mezcla(sale, PALMA(VUELO[1]), t)
        return (x, y - 0.5 * t * (1 - t) * 4, z + 3.0 * t * (1 - t)), (0, 360 * t, RUMBO_CAJA * (1 - t))
    if f <= COLOCA[0]:
        return PALMA(f), Z
    cuello = en_maniqui(CUELLO, f)
    if f >= COLOCA[1]:
        return cuello, maniqui(f)
    t = (f - COLOCA[0]) / (COLOCA[1] - COLOCA[0])
    x, y, z = mezcla(PALMA(COLOCA[0]), cuello, t)
    return (x, y - 0.12, z + 0.1), (0, 25 * (1 - t), 0)


def agarra(punto, fuera, ultima):
    """Punto agarrado del maniquí hasta la pose `ultima`; después, la mano se queda donde lo soltó."""
    return lambda f: en_maniqui(suma(punto(min(f, ultima)), fuera), min(f, ultima))


COGE_I = agarra(lambda f: punta(4, f), (-0.1, -0.05, 0.03), 78)
COGE_D = agarra(lambda f: punta(4, f), (0, -0.05, 0), 78)
PELLIZCA = agarra(lambda f: tirante(1, 1, f), (0.02, -0.05, 0.03), 87)
SITIO, CERCA, LEJOS, JUNTO = (1.44, -0.3), (1.02, -0.26), (1.34, -0.42), (0.92, -0.5)

SASTRE = Papel(
    1.5,
    cuerpo=((1, SITIO), (12, SITIO), (14, (1.36, -0.32)), (18, SITIO), (63, SITIO), (67, (1.02, -0.34)),
            (70, (1.12, -0.32)), (72, (1.12, -0.32)), (73, CERCA), (75, CERCA), (77, LEJOS), (81, LEJOS),
            (82, LEJOS), (84, JUNTO), (86, (1.4, -0.5)), (87, (1.4, -0.5)), (90, (1.46, -0.45)), (100, (1.46, -0.45))),
    rumbo=((1, -30), (5, -24), (9, -20), (12, -20), (15, -76), (20, -76), (24, -36), (40, -36), (41, -36), (47, -58),
           (55, -58), (61, -50), (63, -50), (67, -82), (71, -40), (72, -40), (73, -66), (81, -66), (82, -66),
           (87, -72), (91, -50), (92, -50), (96, -26), (100, -26)),
    sube=((1, 0.0), (64, 0.0), (67, 0.5), (70, 0.0), (83, 0.0), (84, 0.12), (85, 0.12), (87, 0.0), (94, 0.0),
          (95, 0.12), (97, 0.0), (100, 0.0)),
    baja=((1, 0.0), (11, 0.0), (13, 0.09), (15, 0.0), (18, 0.0), (55, 0.0), (57, 0.06), (59, 0.0), (62, 0.0),
          (64, 0.16), (65, 0.05), (66, 0.0), (68, 0.0), (69, 0.1), (71, 0.0), (72, 0.0), (75, 0.0), (77, 0.12),
          (78, 0.12), (81, 0.0), (82, 0.0), (85, 0.0), (86, 0.08), (88, 0.03), (90, 0.0), (93, 0.0), (94, 0.07),
          (95, 0.0), (97, 0.05), (98, 0.0), (100, 0.0)),
    tronco=((1, Z), (4, (6, 0, 14)), (9, (-6, 0, 0)), (11, (-6, 0, 0)), (13, (-14, 0, 12)), (15, (18, 0, -12)),
            (19, (4, 0, 0)), (23, Z), (30, Z), (34, (-6, 0, 0)), (39, Z), (41, Z), (47, (10, 0, 0)), (55, (10, 0, 0)),
            (61, (-6, 0, 0)), (62, (-6, 0, 0)), (64, (12, 0, 0)), (67, (-4, 0, 0)), (69, (10, 0, 0)), (71, Z), (72, Z),
            (73, (6, 0, 0)), (75, (14, 0, 0)), (77, (-6, 0, 0)), (78, (-6, 0, 0)), (80, (-14, 0, 0)), (81, Z),
            (82, Z), (84, (12, 0, 0)), (86, (-2, 0, 0)), (87, (-2, 0, 0)), (89, (-20, 0, 0)), (91, Z), (92, Z),
            (100, Z)),
    cabeza=((1, (0, 0, 0)), (4, (6, 0, 26)), (9, (-10, 0, -10)), (11, (-10, 0, -10)), (16, (-20, 0, 0)),
            (24, (-12, 0, -18)), (27, (-8, 0, -18)), (30, (-8, 0, -18)), (34, (-14, 12, -18)), (37, (4, 6, -18)),
            (39, (-8, 0, -18)), (41, (-8, 0, -18)), (46, (12, 0, 0)), (52, (12, 0, -8)), (55, (12, 0, -8)),
            (58, (-18, 0, 0)), (61, (-16, 0, 12)), (62, (-16, 0, 12)), (67, (-18, 0, 0)), (71, (-12, 0, -18)),
            (72, (-12, 0, -18)), (73, (4, 0, 0)), (75, (10, 0, 0)), (78, (12, 0, 0)), (81, (0, 0, 0)),
            (82, (0, 0, 0)), (84, (-14, 0, 0)), (87, (-10, 0, 0)), (89, (-22, 0, 0)), (91, (-10, 0, 0)),
            (92, (-10, 0, 0)), (96, (-4, 8, 6)), (100, (-4, 8, 6))),
    anda=((82, 84), (87, 90)),
    pies=((1, (0.0,) * 5), (83, (0.0,) * 5), (84, (0.0, 0.0, 0.0, 0.0, 26.0)), (85, (0.0, 0.0, 0.0, 0.0, 26.0)),
          (87, (0.0,) * 5), (100, (0.0,) * 5)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (12, "c", CAIDA[-1]), (15, "c", (-0.42, -0.24, 0.3)), (19, "c", (-0.3, -0.12, 0.02)),
             (23, "c", (-0.3, -0.1, 0.02)), (41, "c", (-0.3, -0.1, 0.02)), (55, "c", (-0.3, -0.1, 0.02)),
             (61, "c", CAIDA[-1]), (63, "c", CAIDA[-1]), (67, "c", (-0.4, -0.2, 0.6)), (71, "c", CAIDA[-1]),
             (73, "c", CAIDA[-1]), (75, "e", COGE_I), (78, "e", COGE_I),
             (81, "c", CAIDA[-1]), (82, "c", CAIDA[-1]), (84, "e", PELLIZCA), (87, "e", PELLIZCA),
             (89, "c", (-0.46, -0.2, 0.5)), (91, "c", CAIDA[-1]), (92, "c", CAIDA[-1]), (100, "c", CAIDA[-1])),
        1: ((1, "c", CAIDA[1]), (4, "c", (0.27, 0.17, -0.02)), (9, "c", (0.5, -0.1, 0.74)),
            (11, "c", (0.5, -0.1, 0.74)), (12, "c", (0.46, -0.02, 0.8)), (13, "c", (0.36, -0.2, 0.8)),
            (15, "c", (0.2, -0.42, 0.56)), (18, "c", (0.2, -0.42, 0.5)), (23, "c", (0.3, -0.1, 0.02)),
            (55, "c", (0.3, -0.1, 0.02)), (58, "c", (0.26, -0.3, 0.7)), (61, "c", (0.26, -0.3, 0.7)),
            (62, "c", (0.26, -0.3, 0.7)), (66, "c", (0.18, -0.24, 0.8)), (68, "c", (0.14, -0.28, 0.76)),
            (71, "c", CAIDA[1]), (73, "c", CAIDA[1]), (75, "e", COGE_D), (78, "e", COGE_D),
            (81, "c", CAIDA[1]), (82, "c", CAIDA[1]), (85, "c", (0.4, -0.2, 0.12)), (87, "c", (0.4, -0.2, 0.12)),
            (89, "c", (0.44, -0.26, 0.6)), (91, "c", CAIDA[1]), (92, "c", CAIDA[1]), (96, "c", (0.44, -0.28, 0.42)),
            (97, "c", (0.44, -0.28, 0.38)), (100, "c", (0.44, -0.28, 0.38))),
    },
)


def PALMA(f):
    """Dónde lleva la pajarita: sobre la mano de +x."""
    return suma(SASTRE.a_la_escena(SASTRE.mano(1, f), f), (0, -0.05, 0.12))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        cinturon=en_maniqui((-0.3, pecho(-0.3, PRETINA, 0.06), CINTURA), 1),
        tirante=en_maniqui(tirante(-1, 3, 28), 28),
        cajon=en_cajonera((-0.3, -0.4, CAJON_Z[1])),
        sastre1=SASTRE.a_la_escena((0, 0, 0.68), 40),
        tirantes=en_maniqui(tirante(1, 6, 28), 28),
        cajones=en_maniqui(suma(CUELLO, (0, -0.06, 0)), 71),
        estira=en_maniqui(tirante(1, 1, 28), 28),
        foco=(MX, MY - 0.4, S + 2.1),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_cinta(par, n, punto, ancho, grueso, color, canto=None):
    """Cinta plana de `n` tramos; `punto(i, f)` da sus juntas en cada pose."""
    for i in range(n):
        g = group("Tramo de cinta", par)
        box(g, (0, 0, -0.5), (ancho, grueso, 1.0), color, 0.004)
        if canto:
            box(g, (0, 0, -0.5), (ancho * 0.34, grueso * 1.4, 1.0), canto, 0.002)

        def tramo(f, i=i):
            return punto(i, f), punto(i + 1, f)
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(resta(*tramo(f)[::-1])))
        graba(g, "scale", lambda f, tramo=tramo: (1, 1, hypot(*resta(*tramo(f))) + 0.02))


def hacer_pared(escena):
    """Pared oliva con friso, balda de rollos de tela y, colgadas, las tijeras y la regla, que se mecen."""
    y = 1.34
    box(escena, (0, y + 0.1, S + 1.55), (4.1, 0.2, 3.1), OLIVA, 0.03)
    for i in range(11):  # friso de tablas
        box(escena, (-1.86 + i * 0.372, y - 0.012, S + 0.62), (0.34, 0.04, 0.98), OLIVA_3, 0.014)
    box(escena, (0, y - 0.03, S + 1.14), (4.12, 0.09, 0.09), MADERA_2, 0.022)
    box(escena, (0, y - 0.03, S + 0.08), (4.12, 0.08, 0.16), MADERA_2, 0.02)
    box(escena, (0, y + 0.06, S + 3.1), (4.18, 0.36, 0.1), MADERA, 0.03)
    bx, bz = -1.22, S + 2.0
    box(escena, (bx, y - 0.24, bz), (1.44, 0.48, 0.065), MADERA, 0.02)
    for s in (-1, 1):
        box(escena, (bx + s * 0.56, y - 0.1, bz - 0.12), (0.06, 0.2, 0.18), MADERA_3, 0.018)
    telas = ((-0.5, 0, BURDEOS), (-0.17, 0, MOSTAZA), (0.16, 0, PANA), (0.49, 0, CIRUELA), (-0.335, 1, CREMA),
             (0.0, 1, OLIVA_2))
    for x, fila, color in telas:
        z = bz + 0.198 + fila * 0.284
        cyl(escena, (bx + x, y - 0.24, z), 0.163, 0.46, color, 0.02, FRONT, n=40)
        cyl(escena, (bx + x, y - 0.475, z), 0.05, 0.02, MADERA_3, 0.006, FRONT, n=20)
        ring(escena, (bx + x, y - 0.471, z), 0.11, 0.008, LINO_2, rot=FRONT)
    # Tijeras de latón, abiertas, y una regla.
    t = group("Tijeras", escena, (0.98, y - 0.06, S + 2.82))
    ball(t, Z, 0.035, brass(), n=14)
    for s in (-1, 1):
        h = group("Hoja", t, (0, -0.02 * s, -0.36), (0, deg(15 * s), 0))
        box(h, (0, 0, -0.27), (0.085, 0.02, 0.52), brass(rims), 0.008)
        box(h, (0, 0, 0.1), (0.05, 0.025, 0.2), brass(), 0.01)
        ring(h, (s * 0.02, 0, 0.26), 0.09, 0.026, brass(), rot=FRONT)
    cyl(t, (0, -0.045, -0.36), 0.035, 0.03, brass(), 0.008, FRONT, n=20)
    r = group("Regla", escena, (1.62, y - 0.05, S + 2.86))
    ball(r, (0, -0.01, 0), 0.03, brass(), n=12)
    box(r, (0, 0, -0.62), (0.17, 0.03, 1.2), MADERA, 0.012)
    for i in range(7):
        largo = 0.08 if i % 2 else 0.12
        box(r, (0.08 - largo / 2, -0.018, -0.14 - i * 0.16), (largo, 0.01, 0.018), MADERA_3, 0.003)
    return t, r


def hacer_maniqui(escena):
    """Pie de madera, pantalón con cinturón, busto de lino y cuello. Devuelve el grupo que gira."""
    pie = group("Pie del maniquí", escena, (MX, MY, S), Z, TALLE)
    cyl(pie, (0, 0, 0.05), 0.6, 0.1, MADERA_3, 0.03, n=72)
    cyl(pie, (0, 0, 0.12), 0.5, 0.06, MADERA_2, 0.022, n=72, top=0.44)
    ring(pie, (0, 0, 0.1), 0.56, 0.014, brass())
    cyl(pie, (0, 0, 0.18), 0.11, 0.08, brass(), 0.02, n=36, top=0.08)
    g = group("Maniquí", escena, (MX, MY, S), Z, TALLE)
    graba_giro(g, maniqui)
    cyl(g, (0, 0, 0.52), 0.055, 0.7, MADERA_2, 0.01, n=28)

    p = group("Pantalón", g)
    graba(p, "location", lambda f: (0, 0, BOTE(f)))
    for s in (-1, 1):
        cyl(p, (s * 0.235, 0, 0.72), 0.19, 0.9, PANA, 0.02, n=48, top=0.225)
        cyl(p, (s * 0.235, 0, 0.31), 0.203, 0.1, PANA_2, 0.02, n=48)
        box(p, (s * 0.24, -0.205, 0.72), (0.014, 0.02, 0.74), PANA_2, 0.004, (deg(2.2), 0, 0))
        line(p, [(s * 0.42, -0.19, 1.22), (s * 0.36, -0.27, 1.1), (s * 0.33, -0.27, 0.98)], 0.012, PANA_2, soft=True)
    talle = group("Talle", p, Z, Z, (1, PLANO, 1))
    cyl(talle, (0, 0, 1.2), 0.47, 0.34, PANA, 0.05, n=64, top=0.465)
    cyl(talle, (0, 0, PRETINA + 0.01), 0.468, 0.12, PANA_2, 0.02, n=64)
    cyl(talle, (0, 0, CINTURA), 0.5, 0.17, CELESTE, 0.02, n=64)
    cyl(talle, (0, 0, CINTURA), 0.512, 0.118, MARFIL, 0.012, n=64)
    for x in (-0.4, -0.2, 0.26):  # trabillas
        box(p, (x, -PLANO * sqrt(0.512 ** 2 - x * x) - 0.012, CINTURA + 0.01), (0.045, 0.03, 0.23), PANA_2, 0.01,
            (0, 0, deg(-46 * x)))
    h = group("Hebilla", p, (0.03, -0.365, CINTURA))
    for x, z, w, a in ((0, 0.11, 0.25, 0.04), (0, -0.11, 0.25, 0.04), (-0.115, 0, 0.04, 0.25), (0.115, 0, 0.04, 0.25)):
        box(h, (x, -0.012, z), (w, 0.045, a), brass(), 0.014)
    box(h, (0.03, -0.03, 0), (0.17, 0.02, 0.024), brass(), 0.008)
    hacer_cinta(p, 4, punta, 0.115, 0.024, MARFIL, CELESTE)

    b = group("Busto", g, Z, Z, (1, PLANO, 1))
    alto = PECHO - PRETINA
    cyl(b, (0, 0, PRETINA + alto / 2), R_CINTURA, alto, LINO, 0.004, n=64, top=R_PECHO)
    ball(b, (0, 0, PECHO), (R_PECHO, R_PECHO, 0.32), LINO, n=48)
    cyl(b, (0, 0, NUCA - 0.06), 0.18, 0.26, LINO, 0.02, n=48, top=0.155)
    cyl(b, (0, 0, NUCA + 0.09), 0.2, 0.06, MADERA_2, 0.02, n=48)
    ball(g, (0, 0, NUCA + 0.18), (0.075, 0.075, 0.085), brass(), n=24)
    for s in (-1, 1):
        cyl(g, (s * 0.6, 0, PECHO + 0.05), 0.17, 0.07, MADERA_2, 0.025, (0, pi / 2, 0), n=40)
        cyl(g, (s * 0.64, 0, PECHO + 0.05), 0.05, 0.04, brass(), 0.012, (0, pi / 2, 0), n=24)
    zs = [PRETINA + 0.07 + i * 0.1 for i in range(10)]
    line(g, [(0, pecho(0, z, 0.002), z) for z in zs], 0.007, LINO_2)
    for z in (1.72, 1.98):
        ball(g, (0, pecho(0, z, 0.004), z), (0.026, 0.014, 0.026), LINO_2, n=14)
    return g


def hacer_tirantes(maniqui_):
    """Dos tirantes menta con su anilla y cuatro pinzas de latón."""
    ve = group("Tirantes", maniqui_)
    for s in (-1, 1):
        hacer_cinta(ve, N - 1, lambda i, f, s=s: tirante(s, i, f), 0.145, 0.03, mint, MENTA_2)
        a = group("Anilla", ve)
        box(a, (0, -0.02, 0), (0.19, 0.035, 0.07), brass(), 0.014)
        graba(a, "location", lambda f, s=s: tirante(s, 0, f))
    for k, (s, _) in enumerate(MUERDE):
        hacer_cinta(ve, 1, lambda i, f, k=k, s=s: suma(pinza(k, f)[0], (0, 0, 0.05)) if i else tirante(s, 0, f),
                    0.085, 0.024, mint)
        c = group("Pinza", ve)
        box(c, (0, 0.0, 0.02), (0.135, 0.035, 0.15), brass(), 0.014)
        boca = group("Boca", c, (0, -0.022, 0.07))
        box(boca, (0, -0.012, -0.075), (0.115, 0.03, 0.16), brass(rims), 0.012)
        box(boca, (0, -0.03, -0.03), (0.07, 0.02, 0.05), brass(), 0.008)
        graba(c, "location", lambda f, k=k: pinza(k, f)[0])
        graba_giro(boca, lambda f, k=k: (-pinza(k, f)[1], 0, 0))
    visible(ve, (4, 100))


def hacer_boton(par, sitio, r, color):
    g = group("Botón", par, sitio)
    cyl(g, Z, r, 0.06, color, 0.02, FRONT, n=44)
    ring(g, (0, -0.03, 0), r * 0.78, 0.016, color, rot=FRONT)
    for x in (-0.045, 0.045):
        for z in (-0.045, 0.045):
            cyl(g, (x, -0.028, z), 0.02, 0.02, ink, 0.004, FRONT, n=14)


def hacer_pajarita(escena):
    ve = group("Pajarita", escena)
    g = group("Lazo", ve)
    rebota = group("Rebote", g)
    for s in (-1, 1):
        ala = group("Ala", rebota, (s * 0.15, 0, 0), Z, (1, 0.42, 1))
        cyl(ala, Z, 0.06, 0.25, AMBAR, 0.02, (0, s * pi / 2, 0), n=32, top=0.17)
        for x in (-0.03, 0.05):
            cyl(ala, (s * x, 0, 0), 0.119 + 0.44 * x, 0.022, AMBAR_2, 0.004, (0, s * pi / 2, 0), n=32,
                top=0.127 + 0.44 * x)
    box(rebota, (0, -0.01, 0), (0.105, 0.13, 0.135), AMBAR_2, 0.035)
    graba(g, "location", lambda f: pajarita(min(f, 72))[0])
    graba_giro(g, lambda f: pajarita(min(f, 72))[1])
    infla = pista((1, (1.0, 1.0)), (67, (1.0, 1.0)), (68, (1.4, 0.65)), (69, (0.8, 1.35)), (70, (1.16, 0.9)),
                  (71, (1.0, 1.0)), (100, (1.0, 1.0)))
    graba(rebota, "scale", lambda f: (infla(f)[0], 1, infla(f)[1]))
    visible(ve, (41, 72))


def hacer_cajonera(escena):
    """Cajonera de tres cajones de verdad. Devuelve los carretes y el acerico de encima, que saltan."""
    g = group("Cajonera", escena, (*CAJA, S), (0, 0, deg(RUMBO_CAJA)))
    box(g, (0, 0.02, 0.05), (1.02, 0.62, 0.1), MADERA_3, 0.02)
    for s in (-1, 1):
        box(g, (s * 0.53, 0, 0.58), (0.07, 0.72, 1.0), MADERA_2, 0.02)
    box(g, (0, 0.33, 0.58), (1.04, 0.05, 1.0), MADERA_3, 0.012)
    for z in (0.08, 0.4, 0.72, 1.05):
        box(g, (0, 0.0, z), (1.02, 0.66, 0.026), MADERA_3, 0.006)
    box(g, (0, -0.01, 1.105), (1.2, 0.82, 0.07), MADERA, 0.025)
    for i in range(3):
        c = group("Cajón", g)
        box(c, (0, -0.36, 0), (0.99, 0.05, CAJON_H), CREMA, 0.02)
        box(c, (0, -0.388, 0), (0.87, 0.016, CAJON_H - 0.1), MARFIL, 0.006)
        for s in (-1, 1):
            box(c, (s * 0.465, -0.05, -0.02), (0.03, 0.6, 0.21), MADERA, 0.008)
        box(c, (0, -0.05, -0.115), (0.92, 0.6, 0.025), MADERA, 0.006)
        box(c, (0, 0.24, -0.02), (0.92, 0.03, 0.21), MADERA, 0.008)
        ball(c, (0, -0.44, 0), (0.06, 0.05, 0.05), brass(), n=24)
        cyl(c, (0, -0.4, 0), 0.03, 0.03, brass(), 0.006, FRONT, n=20)
        graba(c, "location", lambda f, i=i: cajon(i, f))
        if i == 2:
            continue  # lo de este cajón es la pajarita, que va suelta
        cosa = group("Lo que asoma", c, (0, -0.24, 0.02 if i else -0.03))
        if i == 0:
            hacer_boton(cosa, (-0.23, 0, 0.17), 0.17, BURDEOS)
            hacer_boton(cosa, (0.2, 0, 0.17), 0.17, PANA)
        else:
            for x, z, w, a in ((0, 0.04, 0.46, 0.07), (0, 0.34, 0.46, 0.07), (-0.2, 0.19, 0.07, 0.36),
                               (0.2, 0.19, 0.07, 0.36)):
                box(cosa, (x, 0, z), (w, 0.06, a), brass(), 0.024)
            box(cosa, (0.03, -0.035, 0.19), (0.4, 0.03, 0.04), brass(rims), 0.012)
        graba_giro(cosa, lambda f, i=i: (-ASOMA[i](f), 0, 0))
    encima = []
    for x, y, color in ((-0.4, -0.12, BURDEOS), (-0.16, 0.06, PANA), (0.04, -0.14, MOSTAZA)):
        t = group("Carrete", g, (x, y, 1.141))
        for z in (0.02, 0.23):
            cyl(t, (0, 0, z), 0.085, 0.035, MADERA_2, 0.01, n=32)
        cyl(t, (0, 0, 0.125), 0.07, 0.18, color, 0.012, n=32)
        encima.append(t)
    a = group("Acerico", g, (0.36, -0.06, 1.141))
    cyl(a, (0, 0, 0.03), 0.13, 0.06, MADERA_3, 0.015, n=36)
    ball(a, (0, 0, 0.1), (0.15, 0.15, 0.1), CIRUELA, n=28)
    for x, y, giro in ((-0.05, -0.03, -20), (0.04, -0.05, 14), (0.02, 0.05, 28)):
        t = group("Alfiler", a, (x, y, 0.18), (0, deg(giro), 0))
        cyl(t, (0, 0, 0.05), 0.007, 0.12, brass(rims), 0.001, n=8)
        ball(t, (0, 0, 0.12), 0.022, MARFIL, n=12)
    encima.append(a)
    return encima


def aire_sastre(t, n):
    """Chaleco con botones y bolsillos, camisa, cinta métrica al cuello, gafas y bigote."""
    ring(t, (0, 0, 0.41), 0.105, 0.03, MARFIL)
    box(t, (0, -0.186, 0.33), (0.12, 0.05, 0.16), MARFIL, 0.02, (deg(8), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.075, -0.196, 0.28), (0.05, 0.03, 0.22), OLIVA_2, 0.01, (deg(6), deg(-20 * s), 0))
        box(t, (s * 0.115, -0.198, 0.09), (0.1, 0.026, 0.075), OLIVA_2, 0.01, (0, 0, deg(28 * s)))
        ring(n, (s * 0.078, -0.198, 0.155), 0.058, 0.0105, ink, rot=(pi / 2, 0, deg(16 * s)))
        ball(n, (s * 0.045, -0.196, 0.088), (0.055, 0.024, 0.021), "#6b4a35", n=16)
        # La cinta métrica: dos cabos por delante, con sus rayas.
        line(t, [(s * 0.075, 0.09, 0.44), (s * 0.13, 0.0, 0.45), (s * 0.125, -0.14, 0.39), (s * 0.135, -0.215, 0.26)],
             0.02, MOSTAZA, soft=True)
        largo = 0.3 if s > 0 else 0.22
        box(t, (s * 0.138, -0.232, 0.27 - largo / 2), (0.058, 0.014, largo), MOSTAZA, 0.005)
        for i in range(4):
            box(t, (s * 0.138 - 0.012, -0.242, 0.24 - i * 0.055), (0.03, 0.006, 0.01), ink, 0.002)
    box(n, (0, -0.21, 0.165), (0.04, 0.012, 0.012), ink, 0.004)
    for z in (0.04, 0.12, 0.2):
        ball(t, (0, -0.222, z), (0.018, 0.012, 0.018), brass(), n=12)


def anima_pulgar(escena):
    """El pulgar del sastre, sobre su mano."""
    ve = group("Pulgar", escena)
    g = group("En la mano", ve)
    cyl(g, (0, 0, 0.12), 0.048, 0.17, "#e0a67c", 0.024, n=24)
    graba(g, "location", lambda f: SASTRE.a_la_escena(SASTRE.mano(1, max(f, 94)), max(f, 94)))
    visible(ve, (95, 100))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), RADIO * 0.93, 0.012, MADERA, 0.004, n=112)
    for i in range(6):  # juntas de la tarima
        y = -2.0 + i * 0.6
        largo = 2 * ((RADIO * 0.915) ** 2 - y ** 2) ** 0.5
        box(escena, (0, y, S + 0.001), (largo, 0.016, 0.004), MADERA_3, 0.001)
    tijeras, regla = hacer_pared(escena)
    maniqui_ = hacer_maniqui(escena)
    hacer_tirantes(maniqui_)
    encima = hacer_cajonera(escena)
    hacer_pajarita(escena)
    hacer_persona(escena, SASTRE, "Sastre", OLIVA_3, MARFIL, "#3d4759", "#6b4a35", "#e0a67c", aire_sastre, (1, 100))
    anima_pulgar(escena)
    # Reacciones: lo de encima de la cajonera salta con cada cajón; tijeras y regla se mecen con los golpes.
    for i, t in enumerate(encima):
        x, y, z = t.location
        saltos = [(43 + 3 * k + i % 2, 47 + 3 * k + i % 2, 0.13) for k in range(3)] + [(56 + i % 2, 60 + i % 2, 0.1)]
        saltos += [(88, 91, 0.12)] if i % 2 else [(87, 90, 0.12)]

        def brinco(f, saltos=saltos):
            return sum(4 * h * (f - a) * (b - f) / (b - a) ** 2 for a, b, h in saltos if a < f < b)
        graba(t, "location", lambda f, x=x, y=y, z=z, brinco=brinco: (x, y, z + brinco(f)))
    for t, retraso, grados in ((tijeras, 0, 9), (regla, 1, 6)):
        tandas = [(a + retraso, b, grados) for a, b in ((18, 28), (32, 39), (67, 71), (87, 91))]

        def mece(f, tandas=tandas):
            return sum(k * sin(1.1 * (f - a)) * (1 - (f - a) / (b - a)) for a, b, k in tandas if a < f < b)
        graba_giro(t, lambda f, mece=mece: (0, mece(f), 0))
    return dict(ACCIONES)
