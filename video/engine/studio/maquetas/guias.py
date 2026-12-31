"""Tres guías técnicas que no coinciden: tres libros enormes en abanico, cada uno con su desplegable.

A la izquierda, el ciruela; al fondo, en el atril alto, el petróleo; a la derecha, el ocre. Cada libro descansa en un
atril de roble con un paño de su color. Al abrirse, de sus páginas baja una repisa de papel y encima se levanta una
escena. Delante, en una tarima redonda, la persona de Informática va de uno a otro. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  primera    1 se abre el libro ciruela y baja su repisa; la persona se vuelve hacia él                  reposo 12
            13 se levanta una vía que se bifurca: un ramal a la torre violeta y otro al globo             reposo 20-21
            22 una señal de alto coral con una mano cae sobre el ramal del globo; ella da un paso atrás   reposo 30-32
  segunda   33 (el ciruela, abierto) se abre el petróleo; la persona se vuelve hacia él                   reposo 44
            45 se levantan la taza, con sus tres ondas, y el cuadro de la palanca                         reposo 53-54
            55 la palanca baja a la mitad y duda; se enciende el ámbar y ella se rasca la cabeza          reposo 63-64
  tercera   65 (los dos primeros, abiertos) se abre el ocre; la persona se vuelve hacia él                reposo 76
            77 se levantan la torre y el servidor, y un puente crece por encima de la torre               reposo 87-88
            89 una carta cruza el puente, sale el disco menta; ella abre los brazos y mira los tres       reposo 98-100
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, sacude, valores_cae
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.5, 28, 13)
ACCIONES = dict(primera=[1, 32], segunda=[33, 64], tercera=[65, 100])
# Las tapas a medio giro, la señal en lo alto, el paso atrás, la mano en la cabeza, la carta en lo alto y los brazos.
EXTREMOS = [6, 17, 22, 28, 38, 49, 59, 70, 81, 91, 95]
LATE_ANCHORS = {"primera": 27, "segunda": 50, "tercera": 96}

ANCHORS = {
    "libro1": (-1.5772, -0.2364, 2.9001),  # parte alta del libro ciruela, cerrado o abierto (siempre)
    "libro2": (-0.0589, 1.0389, 3.1701),  # lo mismo, en el petróleo (siempre)
    "libro3": (1.9162, 0.7787, 2.9001),  # lo mismo, en el ocre (siempre)
    "persona": (0.4446, -1.2216, 1.5018),  # la cabeza (siempre; en `primera` se aparta un poco)
    "primera": (-1.1277, -0.4914, 2.1804),  # la mano de la señal de alto (27-100)
    "segunda": (0.1381, 0.7317, 2.3027),  # el cuadro de la palanca (50-100)
    "tercera": (2.2162, 0.5234, 2.6039),  # el disco menta (96-100)
    "foco": (0.0, 0.0, 1.6),  # en medio de los tres libros
}

S = 0.36
FIN = ACCIONES["tercera"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2] - 8  # la escena se ve un poco de lado
GIRO = "rotation_euler"

CIRUELA, PETROLEO, OCRE = "#6d3b5e", "#1f5c6b", "#c08a2e"
ROBLE, ROBLE_2, ROBLE_3 = "#b98a56", "#94683f", "#6f4a2b"
PAPEL, PAPEL_2, PAPEL_3, RENGLON = "#f3ead6", "#d9c8a6", "#e4d8bd", "#9b9284"
SUELO, SUELO_2, TARIMA, ALFOMBRA = "#b9c4d6", "#93a2ba", "#e8dcc6", "#8fa3a0"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#6f5cc0", "#8b78d8", "#51429a"
TINTA, SOMBRA, GRAFITO, PIZARRA, AMBAR = "#2f4f8f", "#1c1f26", "#4a4f5c", "#56607a", "#f0a73c"
CAFE, CAFE_2, ONDA = "#8a5236", "#3a2118", "#1f9cc4"
CHALECO, CHALECO_2, CAMISA, MONO, PIEL, PANTALON = "#c98f3a", "#a87328", "#f1e7d0", "#5a3425", "#e0a67c", "#41506b"
BARRO, HOJA, HOJA_2 = "#b9603f", "#3f8f6c", "#63b184"

# Libros: (sitio, giro, alto del atril, color, color oscuro, pose en que empieza a abrirse).
LIBROS = (
    ((-1.85, 0.22), 27, 1.06, CIRUELA, "#4e2843", ACCIONES["primera"][0]),
    ((0.0, 1.04), 0, 1.33, PETROLEO, "#143f4a", ACCIONES["segunda"][0]),
    ((1.8, 0.22), -20, 1.06, OCRE, "#96681c", ACCIONES["tercera"][0]),
)
CAE = -10  # los libros se recuestan en el atril
ANCHO, ALTO = 0.95, 1.6  # hojas
TAPA, TAPA_H = 1.02, 1.72
FONDO = -0.045  # espalda del libro, medida desde el tablero
PISO = 0.034  # cara de arriba de la repisa de papel
TARIMA_P, TARIMA_H = (0.0, -1.35), 0.17
ESCALA = 0.86
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def en_libro(i, p):
    """Un punto del libro `i` (x a la derecha, -y hacia quien lee, z hacia arriba por la hoja) en la escena."""
    (x, y), giro, alto = LIBROS[i][:3]
    fondo, z = gira(p[1:], CAE)
    dx, dy = gira((p[0], fondo), giro)
    return x + dx, y + dy, S + alto + z


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def abre(t0):
    """(lomo en x, vuelta de la tapa, caída de la repisa) de un libro que empieza a abrirse en `t0`."""
    cerrado = -TAPA / 2
    return (pista((t0, cerrado), (t0 + 2, cerrado - 0.07), (t0 + 8, 0.03), (t0 + 10, 0.0)),
            pista((t0 + 2, 0.0), (t0 + 8, 180.0), (t0 + 9, 172.0), (t0 + 10, 180.0)),
            pista((t0 + 8, 0.0), (t0 + 10, 90.0)))


def sube(a, b=5):
    """(giro, talla) de una pieza de papel que se levanta desde la pose `a` y se pasa un poco."""
    return (pista((a, 86.0), (a + b, -9.0), (a + b + 2, 3.0), (a + b + 3, 0.0)),
            pista((a - 1, HIDE), (a, 0.45), (a + b, 1.06), (a + b + 2, 1.0)))


def recibe(toca, hondo=0.1):
    return ((toca, 1.0), (toca + 1, 1 - hondo), (toca + 2, 1 + hondo / 2), (toca + 3, 1.0))


# Primera: la señal de alto cae sobre el ramal.
SENAL, ALTURA_SENAL = (0.42, -0.62), 1.05
SITIOS_SENAL, FORMAS_SENAL = (dict(v) for v in valores_cae(22, 29, ALTURA_SENAL, 0.0, 0.2))
TOCA = golpe(22, 29)
SENAL_K = pista((21, HIDE), (22, 0.75), (23, 1.0))

# Segunda: la palanca baja a la mitad y duda.
PALANCA = pista((54, -56.0), (55, -62.0), (58, 6.0), (59, 13.0), (60, -13.0), (61, 9.0), (62, -5.0), (63, 0.0))

# Tercera: el puente, en el plano de la escena, y la carta que lo cruza.
PUENTE, TRAMOS = ((-0.62, 0.74), (-0.08, 1.52), (0.46, 0.82)), 8


def en_puente(t):
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(*PUENTE))


CARTA = pista((88, 0.03), (94, 0.95))
CARTA_K = pista((88, HIDE), (89, 1.0), (93, 1.0), (94, HIDE))
DISCO_K = pista((93, HIDE), (95, 1.25), (96, 0.92), (97, 1.0))
SERVIDOR_K = pista(*recibe(93, 0.12))


class Guion:
    """El papel de la persona: dónde está, hacia dónde mira y a dónde van sus manos, medidas en su cuerpo."""

    def __init__(self, cuerpo, rumbo, salta, cabeza, anda, manos):
        self.anda = anda
        self.cuerpo, self.rumbo, self.salta, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*salta), pista(*cabeza)
        self.manos = {lado: pista(*claves) for lado, claves in manos.items()}

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 26 * sin(t) * junta, 0.05 * abs(sin(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + TARIMA_H + 0.004 + self.salta(f) + self.marcha(f)[1]

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        x, y, z = self.manos[lado](f)
        d = lado * (x - HOMBRO[0]), y + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6) - HOMBRO[1], z - HOMBRO[2]
        largo = max(0.8, hypot(*d) / BRAZO)  # entre dos gestos, el brazo no se encoge
        return apunta(d), (1, 1, largo)


# Rumbo: 0 mira a la cámara, -90 a la izquierda, 90 a la derecha. Cabeza: cabeceo (+ abajo), ladeo y giro.
CUELGA, SUSTO, JUNTAS = (0.33, -0.06, 0.45), (0.34, -0.44, 1.1), (0.2, -0.3, 0.62)
ABIERTOS, PASADOS, FRENO = (0.62, -0.2, 1.02), (0.66, -0.12, 1.16), (0.36, -0.36, 0.92)
CERCA, LEJOS, MEDIO = (-0.28, -1.12), (0.14, -1.56), (0.0, -1.3)
PERSONA = Guion(
    cuerpo=((1, CERCA), (24, CERCA), (28, LEJOS), (32, LEJOS), (33, MEDIO), (100, MEDIO)),
    rumbo=((1, 6.0), (2, 6.0), (3, 14.0), (8, -122.0), (32, -122.0), (33, -104.0), (34, -98.0), (40, -146.0),
           (55, -146.0), (59, -24.0), (64, -24.0), (65, -24.0), (66, -32.0), (72, 122.0), (89, 122.0), (94, 4.0),
           (100, 4.0)),
    salta=((1, 0.0), (24, 0.0), (26, 0.1), (28, 0.0), (90, 0.0), (92, 0.1), (94, 0.0)),
    cabeza=((1, (0, 0, 0)), (3, (6, 0, 20)), (8, (-14, 0, -8)), (13, (-14, 0, -8)), (18, (-22, 0, -8)),
            (22, (-24, 0, -8)), (26, (6, 0, 0)), (29, (-10, 8, 0)), (32, (-10, 8, 0)), (33, (-8, 0, 0)),
            (40, (-22, 0, 14)), (45, (-22, 0, 14)), (50, (-26, 12, 14)), (54, (-26, 0, 14)), (59, (4, 20, -22)),
            (61, (4, 26, -22)), (63, (2, 20, -20)), (64, (2, 20, -20)), (65, (0, 0, 0)), (72, (-16, 0, 6)),
            (77, (-16, 0, 6)), (83, (-26, 0, 6)), (88, (-24, 0, 6)), (90, (-6, 0, 20)), (92, (-8, 0, 62)),
            (93, (-8, 0, 62)), (96, (-8, 0, -62)), (98, (-6, 10, -8)), (100, (-6, 10, -8))),
    anda=((3, 9), (24, 29), (34, 41), (66, 73)),
    manos={
        -1: ((1, CUELGA), (24, CUELGA), (26, SUSTO), (28, FRENO), (32, FRENO), (33, CUELGA), (55, CUELGA),
             (59, JUNTAS), (64, JUNTAS), (65, CUELGA), (89, CUELGA), (93, PASADOS), (95, ABIERTOS), (100, ABIERTOS)),
        1: ((1, CUELGA), (24, CUELGA), (26, SUSTO), (28, FRENO), (32, FRENO), (33, CUELGA), (54, CUELGA),
            (57, (0.5, -0.24, 1.1)), (58, (0.24, -0.06, 1.33)), (59, (0.3, -0.06, 1.24)), (60, (0.21, -0.06, 1.36)),
            (61, (0.3, -0.06, 1.24)), (62, (0.23, -0.06, 1.33)), (64, (0.23, -0.06, 1.33)), (65, CUELGA),
            (89, CUELGA), (93, PASADOS), (95, ABIERTOS), (100, ABIERTOS)),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        libro1=en_libro(0, (0.3, -0.3, 1.45)),
        libro2=en_libro(1, (0.3, -0.3, 1.45)),
        libro3=en_libro(2, (0.3, -0.3, 1.45)),
        persona=(*MEDIO, S + TARIMA_H + 1.13 * ESCALA),
        primera=en_libro(0, (SENAL[0], SENAL[1] - 0.05, PISO + 0.62)),
        segunda=en_libro(1, (0.38, -0.5, PISO + 0.5)),
        tercera=en_libro(2, (0.6, -0.5, PISO + 1.08)),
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


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


def talla(ob, valor):
    graba(ob, "scale", lambda f: (valor(f),) * 3)


def bota(ob, valor):
    """Se aplasta y se estira sobre su base."""
    graba(ob, "scale", lambda f: (1.5 - 0.5 * valor(f),) * 2 + (valor(f),))


def levanta(ob, a, b=5):
    """Se levanta de la repisa como el papel de un desplegable."""
    vuelta, tamano = sube(a, b)
    graba(ob, GIRO, lambda f: (deg(vuelta(f)), 0, 0))
    talla(ob, tamano)


# Piezas ----------------------------------------------------------------------------------------------


def emblema(par, i, pos, k=1.0):
    """Relieve marfil de cada guía: la boca de un túnel, una casa y un escudo con su visto."""
    g = group("Emblema", par, pos, Z, k)
    oscuro = LIBROS[i][4]
    if i == 0:
        for r in (0.24, 0.15):
            ring(g, Z, r, 0.02, PAPEL, rot=FRONT)
        cyl(g, Z, 0.07, 0.03, PAPEL, 0.008, FRONT, n=32)
    elif i == 1:
        box(g, (0, 0.002, 0.07), (0.27, 0.02, 0.27), PAPEL, 0.008, (0, deg(45), 0))
        box(g, (0, -0.004, -0.07), (0.3, 0.02, 0.24), PAPEL, 0.008)
        box(g, (0, -0.012, -0.12), (0.09, 0.014, 0.15), oscuro, 0.004)
    else:
        box(g, (0, -0.002, 0.07), (0.36, 0.02, 0.22), PAPEL, 0.012)
        box(g, (0, 0.002, -0.05), (0.255, 0.02, 0.255), PAPEL, 0.012, (0, deg(45), 0))
        box(g, (-0.06, -0.014, -0.01), (0.12, 0.014, 0.04), oscuro, 0.004, (0, deg(45), 0))
        box(g, (0.045, -0.017, 0.03), (0.22, 0.014, 0.04), oscuro, 0.004, (0, deg(-45), 0))


def hacer_atril(e, i):
    """Atril de roble. Devuelve el conjunto recostado y el paño, que se mecen."""
    sitio, giro, alto, color, oscuro, _ = LIBROS[i]
    a = group("Atril", e, (*sitio, S), (0, 0, deg(giro)))
    y = -0.3
    box(a, (0, y, 0.045), (0.86, 0.7, 0.09), ROBLE_2, 0.025)
    box(a, (0, y, 0.12), (0.6, 0.5, 0.08), ROBLE, 0.022)
    cyl(a, (0, y, 0.15 + (alto - 0.22) / 2), 0.15, alto - 0.22, ROBLE, 0.02, n=8, top=0.115)
    for z, r in ((0.2, 0.185), (alto - 0.2, 0.155)):
        cyl(a, (0, y, z), r, 0.05, brass(), 0.014, n=40)
    r = group("Recostado", a, (0, 0, alto), (deg(CAE), 0, 0))
    box(r, (0, y, -0.12), (0.62, 0.46, 0.11), ROBLE_2, 0.025)
    box(r, (0, -0.352, -0.035), (1.58, 0.8, 0.07), ROBLE, 0.018)
    box(r, (0, -0.757, -0.035), (1.5, 0.02, 0.028), brass(), 0.006)
    box(r, (0, 0.027, 0.62), (1.5, 0.05, 1.28), ROBLE_2, 0.02)
    box(r, (0, 0.03, 1.27), (1.58, 0.09, 0.07), ROBLE, 0.02)
    for s in (-1, 1):
        box(r, (s * 0.755, 0.03, 0.62), (0.07, 0.08, 1.26), ROBLE, 0.018)
        ball(r, (s * 0.755, 0.03, 1.34), 0.05, brass(), n=20)
    p = group("Paño", r, (0, -0.784, -0.012), (deg(-CAE), 0, 0))
    box(p, (0, 0, -0.33), (0.6, 0.022, 0.64), color, 0.008)
    for s in (-1, 1):
        box(p, (s * 0.262, -0.013, -0.33), (0.022, 0.01, 0.6), brass(), 0.003)
    box(p, (0, 0, -0.655), (0.66, 0.034, 0.036), brass(), 0.01)
    box(p, (0, 0, -0.7), (0.58, 0.016, 0.07), oscuro, 0.004)
    emblema(p, i, (0, -0.018, -0.33), 0.84)
    return r, p


def hacer_pliego(par, lado, color):
    """Medio libro de hojas, con cantos y marcas. `lado`, 1 si la cara que se lee mira a -y y -1 si mira a +y."""
    y = 0.05 * lado
    box(par, (0.48, y, 0.86), (ANCHO, 0.1, ALTO), PAPEL, 0.012)
    for k in (-0.02, 0.02):  # cantos de las hojas
        box(par, (0.484, y + k, 0.86), (ANCHO + 0.002, 0.01, ALTO + 0.008), PAPEL_2, 0.001)
    v = -0.004 * lado
    box(par, (0.5, v, 1.52), (0.72, 0.012, 0.09), color, 0.004)
    for k, w in enumerate((0.72, 0.72, 0.56, 0.4)):
        box(par, (0.5 - lado * (0.72 - w) / 2, v, 1.38 - k * 0.095), (w, 0.01, 0.032), RENGLON, 0.003)
    box(par, (0.5, v, 0.78), (0.72, 0.01, 0.42), PAPEL_3, 0.003)


def hacer_libro(r, i):
    """El libro entero. Se abre desde la pose de su ficha y desdobla la repisa de papel."""
    color, oscuro, t0 = LIBROS[i][3:]
    lomo_x, vuelta, caida = abre(t0)
    b = group("Libro", r)
    graba(b, "location", lambda f: (lomo_x(f), FONDO, 0.004))
    box(b, (TAPA / 2, -0.015, TAPA_H / 2), (TAPA, 0.03, TAPA_H), color, 0.012)
    hacer_pliego(group("Hojas de la derecha", b, (0, -0.13, 0)), 1, color)
    for k, c in enumerate((AMBAR, "#a99bd8")):  # marcas que asoman por el canto
        box(b, (0.985, -0.08 - k * 0.038, 1.42 - k * 0.17), (0.16, 0.012, 0.11), c, 0.004)
    box(b, (0, -0.122, 0.86), (0.014, 0.014, ALTO - 0.03), PAPEL_2, 0.003)
    # Tapa de delante con las hojas de la izquierda; cerrada, deja ver su marco, sus cantoneras y su emblema.
    t = group("Tapa", b, (0, -0.13, 0))
    graba(t, GIRO, lambda f: (0, 0, deg(-vuelta(f))))
    box(t, (TAPA / 2, -0.115, TAPA_H / 2), (TAPA, 0.03, TAPA_H), color, 0.012)
    hacer_pliego(t, -1, color)
    for z in (0.13, TAPA_H - 0.13):
        box(t, (0.53, -0.132, z), (0.74, 0.012, 0.022), brass(), 0.004)
    for x in (0.16, 0.9):
        box(t, (x, -0.133, TAPA_H / 2), (0.022, 0.012, TAPA_H - 0.26), brass(), 0.004)
    for z in (0.072, TAPA_H - 0.072):
        box(t, (0.944, -0.1335, z), (0.13, 0.016, 0.13), brass("#b5792f"), 0.006)
    emblema(t, i, (0.53, -0.136, 0.98), 1.12)
    box(t, (0.53, -0.132, 0.42), (0.4, 0.012, 0.04), PAPEL, 0.004)
    # El lomo gira a la espalda del libro.
    lomo = group("Lomo", b)
    box(lomo, (0, 0, TAPA_H / 2), (0.03, 0.26, TAPA_H - 0.004), oscuro, 0.01)
    graba(lomo, GIRO, lambda f: (0, 0, deg(vuelta(f) / 2)))
    graba(lomo, "location", lambda f: mezcla((-0.019, -0.13, 0.0), (0.0, 0.017, 0.0), vuelta(f) / 180))
    # Repisa de papel: doblada sobre las hojas y después apoyada en el atril.
    ve = group("Repisa a la vista", r)
    visible(ve, (t0 + 8, FIN))
    p = group("Repisa", ve, (0, FONDO - 0.153, 0.02))
    box(p, (0, 0, 0.28), (1.46, 0.02, 0.54), PAPEL_3, 0.006)
    box(p, (0, 0, 0.54), (1.468, 0.027, 0.028), color, 0.005)
    graba(p, GIRO, lambda f: (deg(caida(f)), 0, 0))


def via(par, desde, hasta, color, y=0.0):
    """Un tramo de vía de papel, de pie: balasto, traviesas y dos raíles."""
    (x0, z0), (x1, z1) = desde, hasta
    largo = hypot(x1 - x0, z1 - z0)
    g = group("Vía", par, ((x0 + x1) / 2, y, (z0 + z1) / 2), (0, atan2(x1 - x0, z1 - z0), 0))
    box(g, Z, (0.27, 0.06, largo), color, 0.012)
    n = max(3, round(largo / 0.13))
    for k in range(n):
        box(g, (0, -0.034, (k + 0.5 - n / 2) * largo / n), (0.23, 0.02, 0.045), ROBLE_3, 0.006)
    for s in (-1, 1):
        box(g, (s * 0.066, -0.046, 0), (0.026, 0.024, largo - 0.01), PORCELANA, 0.006)


def hacer_torre(par, pos, k=1.0):
    """La pasarela violeta en pequeño: cornisas, embudo, volante y farol menta."""
    t = group("Torre", par, pos, Z, k)
    box(t, (0, 0, 0.03), (0.4, 0.36, 0.06), VIOLETA_3, 0.014)
    box(t, (0, 0, 0.31), (0.33, 0.3, 0.56), VIOLETA, 0.022)
    box(t, (0, 0, 0.25), (0.35, 0.32, 0.03), VIOLETA_2, 0.008)
    box(t, (0, 0, 0.6), (0.4, 0.36, 0.05), PORCELANA, 0.014)
    cyl(t, (0, -0.17, 0.43), 0.065, 0.05, brass(), 0.008, FRONT, n=32, top=0.09)
    cyl(t, (0, -0.193, 0.43), 0.055, 0.012, VIOLETA_3, 0.003, FRONT, n=28)
    ring(t, (0, -0.172, 0.13), 0.062, 0.013, brass(), rot=FRONT)
    cyl(t, (0, 0, 0.64), 0.085, 0.04, brass(), 0.01, n=28)
    cyl(t, (0, 0, 0.7), 0.062, 0.09, lit(mint, 1.4), 0.012, n=28)
    cyl(t, (0, 0, 0.775), 0.09, 0.065, brass(), 0.006, n=28, top=0.02)


def hacer_mano(par, pos, k=1.0):
    """Mano abierta en relieve, con la palma al frente."""
    g = group("Mano", par, pos, Z, k)
    box(g, (0, 0, -0.06), (0.22, 0.05, 0.22), PORCELANA, 0.022)
    for x, alto in ((-0.083, 0.15), (-0.028, 0.19), (0.028, 0.18), (0.083, 0.14)):
        box(g, (x, 0.002, 0.03 + alto / 2), (0.047, 0.044, alto), PORCELANA, 0.02)
    box(g, (-0.142, 0.004, -0.03), (0.05, 0.04, 0.17), PORCELANA, 0.019, (0, deg(-38), 0))
    box(g, (0, 0.003, -0.2), (0.15, 0.042, 0.09), PORCELANA, 0.012)


def escena_primera(r):
    """La vía que se bifurca y la señal de alto."""
    v = group("Bifurcación", r, (0, -0.42, PISO))
    levanta(v, 13)
    box(v, (0, 0.01, 0.025), (0.5, 0.24, 0.05), CIRUELA, 0.014)
    nudo = (0.0, 0.42)
    via(v, (0, 0.05), nudo, PIZARRA)
    via(v, nudo, (-0.5, 0.92), lit("#12a9c4", 0.35), -0.004)
    via(v, nudo, (0.5, 0.92), PIZARRA, 0.004)
    cyl(v, (0, -0.03, 0.43), 0.17, 0.09, brass(), 0.02, FRONT, n=48)
    cyl(v, (0, -0.082, 0.43), 0.09, 0.03, PORCELANA, 0.008, FRONT, n=32)
    hacer_torre(v, (-0.52, 0.0, 0.86), 0.72)
    globo = group("Globo", v, (0.54, 0.02, 1.08))
    ball(globo, Z, 0.21, PIZARRA, n=36)
    for giro in ((pi / 2, 0, 0), (pi / 2, 0, deg(62)), (0, 0, 0)):
        ring(globo, Z, 0.212, 0.012, brass(), rot=giro)
    # Señal octogonal con su poste; el origen está en el suelo de la repisa.
    s = group("Señal de alto", r, (*SENAL, PISO))
    graba(s, "location", lambda f: (*SENAL, PISO + SITIOS_SENAL.get(f, ALTURA_SENAL if f < 22 else 0.0)))
    graba(s, "scale", lambda f: tuple(SENAL_K(f) * q for q in FORMAS_SENAL.get(f, (1, 1, 1))))
    cyl(s, (0, 0.01, 0.02), 0.11, 0.04, GRAFITO, 0.01, n=36)
    cyl(s, (0, 0.03, 0.2), 0.032, 0.36, brass(rims), 0.006, n=20)
    octogono = pi / 2, pi / 8, 0
    cyl(s, (0, 0, 0.63), 0.42, 0.05, PORCELANA, 0.012, octogono, n=8)
    cyl(s, (0, -0.012, 0.63), 0.375, 0.05, lit(coral, 0.35), 0.01, octogono, n=8)
    hacer_mano(s, (0.012, -0.05, 0.635), 1.18)


def escena_segunda(r):
    """La taza de café con sus ondas y el cuadro de la palanca."""
    t = group("Taza", r, (-0.38, -0.47, PISO))
    levanta(t, 45)
    cyl(t, (0, 0, 0.018), 0.24, 0.036, PORCELANA, 0.012, n=56, top=0.27)
    cyl(t, (0, 0, 0.22), 0.17, 0.37, CAFE, 0.03, n=56, top=0.225)
    cyl(t, (0, 0, 0.215), 0.204, 0.13, PAPEL, 0.01, n=56, top=0.219)
    ring(t, (0, 0, 0.402), 0.218, 0.014, CAFE)
    cyl(t, (0, 0, 0.4), 0.2, 0.024, CAFE_2, 0.003, n=48)
    ring(t, (-0.235, 0, 0.23), 0.1, 0.028, CAFE, rot=FRONT)
    for k, (radio, a) in enumerate(((0.05, 48), (0.18, 49), (0.31, 50), (0.44, 51))):
        o = group("Onda", t, (0.0, 0.0, 0.52))
        if k:
            ring(o, Z, radio, 0.034, lit(ONDA, 0.5), a0=deg(48), a1=deg(132), rot=FRONT)
        else:
            ball(o, Z, 0.06, lit(ONDA, 0.5), n=24)
        talla(o, pista((a, HIDE), (a + 2, 1.18), (a + 3, 1.0)))
    # Cuadro: la palanca gira sobre un eje a la izquierda y recorre un arco con topes de latón.
    c = group("Cuadro", r, (0.36, -0.43, PISO))
    levanta(c, 46)
    box(c, (0, 0.02, 0.03), (0.74, 0.24, 0.06), LIBROS[1][4], 0.014)
    box(c, (0, 0.03, 0.5), (0.72, 0.06, 0.92), PETROLEO, 0.03)
    box(c, (0, -0.004, 0.5), (0.63, 0.02, 0.83), NIEBLA, 0.008)
    eje = group("Eje", c, (-0.2, -0.03, 0.5))
    ring(eje, (0, 0.012, 0), 0.4, 0.02, PIZARRA, a0=deg(-58), a1=deg(58), rot=FRONT)
    for a in (-58, 58):
        cyl(eje, (0.4 * cos(deg(a)), 0.0, 0.4 * sin(deg(a))), 0.04, 0.05, brass(), 0.01, FRONT, n=24)
    p = group("Palanca", eje, (0, -0.04, 0))
    box(p, (0.24, 0, 0), (0.5, 0.045, 0.075), GRAFITO, 0.018)
    cyl(p, (0.35, 0, 0), 0.05, 0.1, brass(), 0.01, (0, pi / 2, 0), n=24)
    ball(p, (0.52, 0, 0), 0.105, AMBAR, n=32)
    cyl(p, (0, -0.012, 0), 0.1, 0.075, brass(), 0.016, FRONT, n=36)
    cyl(p, (0, -0.056, 0), 0.04, 0.02, GRAFITO, 0.005, FRONT, n=20)
    graba(p, GIRO, lambda f: (0, deg(PALANCA(f)), 0))
    cyl(c, (0, 0.03, 0.985), 0.12, 0.06, brass(), 0.012, n=36)
    ball(c, (0, 0.03, 1.02), (0.095, 0.095, 0.11), PIZARRA, n=28)
    luz = group("Aviso encendido", c, (0, 0.03, 1.02))
    ball(luz, Z, (0.112, 0.112, 0.13), lit(AMBAR, 1.5), n=28)
    talla(luz, pista((57, HIDE), (59, 1.3), (60, 0.95), (61, 1.0)))


def escena_tercera(r):
    """La torre, el puente que le pasa por encima y el servidor con su visto."""
    y = -0.46
    # Arranque del puente: un pilar con el portátil delante.
    a = group("Arranque", r, (-0.64, y, PISO))
    levanta(a, 77, 4)
    box(a, (0, 0.03, 0.025), (0.2, 0.32, 0.05), ROBLE_3, 0.01)
    box(a, (0, 0.03, 0.37), (0.15, 0.22, 0.66), ROBLE, 0.016)
    box(a, (0, 0.03, 0.705), (0.2, 0.28, 0.05), ROBLE_2, 0.012)
    p = group("Portátil", a, (0.06, -0.15, 0))
    box(p, (0, -0.03, 0.02), (0.36, 0.2, 0.034), GRAFITO, 0.01)
    box(p, (0, 0.045, 0.155), (0.36, 0.024, 0.25), GRAFITO, 0.01, (deg(-12), 0, 0))
    box(p, (0, 0.03, 0.157), (0.31, 0.012, 0.2), lit(CELESTE, 0.7), 0.004, (deg(-12), 0, 0))
    t = group("Torre de papel", r, (-0.1, y, PISO))
    levanta(t, 78)
    hacer_torre(t, Z, 1.02)
    # Servidor con frente azul tinta.
    s = group("Servidor de papel", r, (0.54, y, PISO))
    levanta(s, 79)
    b = group("Bote", s)
    bota(b, SERVIDOR_K)
    box(b, (0, 0, 0.03), (0.32, 0.32, 0.06), GRAFITO, 0.012)
    box(b, (0, 0, 0.42), (0.36, 0.34, 0.74), PORCELANA, 0.03)
    box(b, (0, -0.172, 0.41), (0.29, 0.018, 0.62), TINTA, 0.006)
    for k in range(3):
        box(b, (-0.02, -0.184, 0.24 + 0.15 * k), (0.2, 0.012, 0.07), SOMBRA, 0.004)
        cyl(b, (0.112, -0.184, 0.24 + 0.15 * k), 0.016, 0.014, lit(mint, 1.4), 0.004, FRONT, n=14)
    box(b, (0, 0, 0.795), (0.38, 0.36, 0.04), CELESTE, 0.01)
    d = group("Disco del sí", s, (0.06, -0.05, 1.08))
    cyl(d, Z, 0.26, 0.06, lit(mint, 0.45), 0.016, FRONT, n=56)
    ring(d, (0, -0.03, 0), 0.222, 0.012, PORCELANA, rot=FRONT)
    line(d, [(-0.1, -0.038, 0.0), (-0.03, -0.038, -0.075), (0.11, -0.038, 0.085)], 0.027, PORCELANA)
    cyl(d, (0, 0.01, -0.25), 0.025, 0.1, brass(), 0.006, n=16)
    talla(d, DISCO_K)
    # El puente crece tabla a tabla, del portátil al servidor.
    nudos = [en_puente(k / TRAMOS) for k in range(TRAMOS + 1)]
    for k, ((x0, z0), (x1, z1)) in enumerate(zip(nudos, nudos[1:])):
        g = group("Tramo del puente", r, ((x0 + x1) / 2, y, PISO + (z0 + z1) / 2), (0, atan2(z0 - z1, x1 - x0), 0))
        largo = round(hypot(x1 - x0, z1 - z0), 3)
        box(g, Z, (largo - 0.012, 0.26, 0.045), ROBLE_2 if k % 2 else ROBLE_3, 0.01)
        for lado in (-1, 1):
            box(g, (0, lado * 0.125, 0.115), (largo + 0.006, 0.022, 0.026), brass(), 0.006)
        box(g, (0, -0.125, 0.055), (0.026, 0.014, 0.1), brass(), 0.005)
        f0 = 79 + round(k * 0.8)
        talla(g, pista((f0, HIDE), (f0 + 2, 1.3), (f0 + 3, 1.0)))
    c = group("Carta", r)
    box(c, (0, 0.012, 0), (0.41, 0.03, 0.3), TINTA, 0.012)
    box(c, (0, -0.006, 0), (0.36, 0.04, 0.25), PORCELANA, 0.01)
    for lado in (-1, 1):
        box(c, (lado * 0.083, -0.03, 0.042), (0.21, 0.012, 0.022), TINTA, 0.003, (0, lado * deg(-34), 0))
    cyl(c, (0, -0.034, -0.02), 0.042, 0.02, AMBAR, 0.005, FRONT, n=20)
    graba(c, "location", lambda f: (en_puente(CARTA(f))[0], y, PISO + en_puente(CARTA(f))[1] + 0.22))
    talla(c, CARTA_K)


def hacer_persona(e):
    """La persona de Informática: chaleco ocre, camisa clara y moño castaño."""
    g = PERSONA
    raiz = group("Persona de Informática", e)
    graba(raiz, "location", lambda f: (*g.cuerpo(f), g.suelo(f)))
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    graba(c, GIRO, lambda f: (0, 0, deg(g.rumbo(f))))
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, PANTALON, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * g.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, CAMISA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CAMISA, 0.02, top=0.074)
        cyl(b, (0, 0, -0.35), 0.067, 0.035, CHALECO_2, 0.008)
        ball(b, (0, 0, -BRAZO), 0.072, PIEL)
        graba(b, GIRO, lambda f, s=s: g.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: g.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.225, 0.46, CHALECO, 0.08, top=0.185)
    cyl(c, (0, 0, 0.468), 0.23, 0.05, CHALECO_2, 0.014)
    ring(c, (0, 0, 0.905), 0.1, 0.028, CAMISA)
    box(c, (0, -0.208, 0.7), (0.022, 0.03, 0.34), CAMISA, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.105, -0.2, 0.59), (0.1, 0.03, 0.09), CHALECO_2, 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.213, 0.176, 0.2), MONO)
    ball(n, (0, 0.13, 0.4), (0.115, 0.115, 0.105), MONO)
    ring(n, (0, 0.115, 0.335), 0.07, 0.02, CHALECO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.197, -0.01, 0.13), (0.03, 0.04, 0.05), PIEL, n=16)
    graba(n, GIRO, lambda f: tuple(deg(v) for v in g.cabeza(f)))


def hacer_suelo(e):
    """Moqueta, tarima redonda, planta y una pila de libros corrientes. Devuelve la mata."""
    cyl(e, (0, 0, S - 0.006), 2.6, 0.012, SUELO, 0.004, n=112)
    ring(e, (0, 0, S + 0.001), 2.42, 0.01, SUELO_2)
    x, y = TARIMA_P
    cyl(e, (x, y, S + 0.05), 0.96, 0.1, ROBLE_2, 0.02, n=88)
    cyl(e, (x, y, S + 0.11), 0.9, 0.1, TARIMA, 0.02, n=88)
    ring(e, (x, y, S + 0.1), 0.9, 0.013, brass())
    cyl(e, (x, y, S + 0.16), 0.78, 0.016, ALFOMBRA, 0.005, n=88)
    m = group("Planta", e, (-1.92, -1.2, S))
    cyl(m, (0, 0, 0.16), 0.15, 0.32, BARRO, 0.025, n=36, top=0.2)
    ring(m, (0, 0, 0.31), 0.195, 0.022, BARRO)
    cyl(m, (0, 0, 0.315), 0.178, 0.024, ROBLE_3, 0.004, n=32)
    mata = group("Mata", m, (0, 0, 0.31))
    for i, (giro, incl, alto) in enumerate(((10, 5, 0.6), (75, 24, 0.5), (150, 20, 0.54), (225, 22, 0.46),
                                            (290, 27, 0.48))):
        rama = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(rama, (0, 0, alto * 0.42), 0.013, alto * 0.84, HOJA, 0.003, n=10)
        ball(rama, (0, 0, alto), (0.04, 0.1, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    p = group("Pila de libros", e, (1.9, -1.24, S), (0, 0, deg(-14)))
    z = 0.002
    for giro, w, h, color in ((0, 0.62, 0.13, "#8fa0b8"), (9, 0.56, 0.11, "#e9dcc0"), (-7, 0.52, 0.12, "#b5a6dc")):
        b = group("Libro corriente", p, (0, 0, z + h / 2), (0, 0, deg(giro)))
        box(b, (0.012, 0.004, 0), (w - 0.03, 0.4, h - 0.036), PAPEL, 0.006)
        for s in (-1, 1):
            box(b, (0, 0, s * (h / 2 - 0.011)), (w, 0.43, 0.02), color, 0.006)
        box(b, (-w / 2 + 0.012, 0, 0), (0.03, 0.424, h - 0.008), color, 0.008)
        z += h + 0.002
    cyl(p, (0.03, -0.02, z + 0.075), 0.068, 0.15, PORCELANA, 0.014, n=32, top=0.08)
    cyl(p, (0.03, -0.02, z + 0.148), 0.066, 0.01, CAFE_2, 0.002, n=28)
    ring(p, (0.12, -0.02, z + 0.078), 0.045, 0.015, PORCELANA, rot=FRONT)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 2.9, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    mata = hacer_suelo(e)
    atriles = [hacer_atril(e, i) for i in range(3)]
    for i, (r, _) in enumerate(atriles):
        hacer_libro(r, i)
    escena_primera(atriles[0][0])
    escena_segunda(atriles[1][0])
    escena_tercera(atriles[2][0])
    hacer_persona(e)
    # Reacciones: cada atril acusa su tapa y lo que cae o se levanta en él; el paño lo sigue una pose después.
    golpes = (((8, 12, 3), (TOCA, TOCA + 5, 5), (91, 95, 3)), ((40, 44, 3), (58, 63, 2.5), (92, 96, 3)),
              ((72, 76, 3), (82, 87, 2), (93, 98, 4)))
    for (r, p), filas in zip(atriles, golpes):
        tiembla(r, *((a, b, (g, g / 3, 0)) for a, b, g in filas))
        tiembla(p, *((a + 1, b, (g * 4, 0, 0)) for a, b, g in filas if b - a > 4))
    tiembla(mata, (3, 10, (5, 7, 0)), (14, 20, (3, 5, 0)), (TOCA, 31, (6, 8, 0)), (36, 43, (3, 5, 0)),
            (56, 62, (3, 5, 0)), (68, 75, (3, 5, 0)), (90, 97, (4, 6, 0)))
    return dict(ACCIONES)
