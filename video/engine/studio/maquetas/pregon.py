"""El pregón: un pregonero con una bocina enorme pregunta quién tiene el archivo, y le contesta quien no debe.

Una plaza lavanda partida por una verja de latón. Dentro, el pregonero (el navegador, con su ventana marfil detrás),
el mostrador de las direcciones, la guía en su atril y la torre turquesa. Fuera, una calle a oscuras y un desconocido de
gabardina apoyado en una farola, con un pergamino coral bajo el brazo. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  marca      1 la casilla se adelanta (8) y el lápiz baja hasta apuntarla (9)                       reposo 10-11
            12 el lápiz golpea (14), cae el visto ámbar (17) y el panel bota                       reposo 21-22
            23 el pregonero coge aire (26), gira y levanta la bocina (31)                          reposo 33-34
  busca     35 tres aros van al mostrador; el cajón se abre vacío (41-44) y se cierra (46)         reposo 46-47
            48 gira hacia la guía (52); ella pasa tres hojas (53-58) y niega                       reposo 59-60
            61 se vuelve a la verja, la puerta se abre sola (67) y los aros salen (64-72)          reposo 73-74
  fuera     75 la calle toma impulso, sube (81) y se ilumina (79)                                  reposo 83-84
            85 brotan en cadena dos figurantes, el kiosco (91) y el tercero (93)                   reposo 93-94
            95 tres aros más; el desconocido levanta la cabeza y se despega de la farola (100)     reposo 102-104
  entrega  105 el desconocido va a la puerta (112) y tiende el pergamino; el pregonero lo coge     reposo 116-117
           118 el pregonero se vuelve (122) y despliega el pergamino (126)                         reposo 128-129
           130 las tres flechas giran en cadena hacia el desconocido (140), que se frota las manos reposo 140-142
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, rims, ring

CAMERA = (7.8, 1.4, 34, 24)
ACCIONES = dict(marca=[1, 34], busca=[35, 74], fuera=[75, 104], entrega=[105, 142])
# El lápiz en lo alto, el visto en el aire, la bocina pasada de alto, el cajón fuera, las hojas de canto, la puerta
# pasada, la calle pasada de alto, los figurantes y el kiosco crecidos, los últimos aros y el pergamino pasado de ancho.
EXTREMOS = [3, 8, 13, 19, 31, 41, 45, 52, 55, 57, 67, 72, 81, 88, 91, 92, 101, 109, 126, 132, 137, 139]
# La puerta abierta, la calle ya arriba y el pergamino desplegado.
LATE_ANCHORS = {"verja": 67, "busca": 67, "desconocido": 102, "fuera": 91, "entrega": 126}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casilla": (1.4243, -1.307, 1.14),  # el centro de la casilla (solo en `marca`, 10-34)
    "mostrador": (-0.647, -2.2118, 0.92),  # el frente del cajón grande (siempre)
    "guia": (-1.5695, 0.4491, 1.95),  # el centro del libro (siempre)
    "desconocido": (1.6199, 0.8858, 1.5342),  # la cara, ya erguido junto a la farola (102-106)
    "verja": (1.0392, 0.1582, 1.0),  # el hueco de la puerta (67-142)
    "marca": (1.4357, -1.3596, 1.61),  # lo alto de la casilla, donde apunta el lápiz (9-14)
    "busca": (0.7117, 0.0017, 1.4202),  # la campana, vuelta hacia fuera (67-104)
    "fuera": (1.8847, 0.2459, 0.75),  # el centro de la calle iluminada (84-142)
    "entrega": (0.6864, -0.7673, 1.08),  # el pergamino desplegado (126-142)
    "foco": (0.2362, -0.0819, 1.3),  # entre el pregonero y la puerta
}

S, CALLE_0, ALZA = 0.4, 0.385, 0.24  # suelo de dentro; calle hundida, y lo que sube
FIN = ACCIONES["entrega"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO, EJE_X = "rotation_euler", (0, pi / 2, 0)
R_SUELO = 2.9

LAVANDA, LAVANDA_2, LAVANDA_3 = "#b9b2dd", "#978fc4", "#77719a"
CALLE_LUZ, JUNTA_CALLE, LUZ = "#f0e4c8", "#a298bd", "#ffdf94"
TURQUESA, TURQUESA_2, VIOLETA, VIOLETA_2 = "#1f9a94", "#14726e", "#7a5cc0", "#5b41a0"
CORAL, CORAL_2 = "#e5604d", "#b8402f"
MARFIL, CREMA, AMBAR, PIZARRA, PIZARRA_2, LATON_2 = "#f1e7d0", "#f7efdc", "#f0a73c", "#56608a", "#434c70", "#b97f35"
AZUL_GRIS, AZUL_GRIS_2, GABAN, GABAN_2, FIELTRO = "#6f88a8", "#4f6785", "#8d9098", "#6b6e77", "#4c4f58"
LILA, NOGAL, NOGAL_2, HOJA, HOJA_2 = "#a98cc9", "#94683f", "#6f4b2c", "#4f9070", "#74b08c"
PIEL_1, PIEL_2, PIEL_3, PELO, CASTANO = "#e0a67c", "#8f5b3e", "#e8b894", "#231f26", "#5a3425"

P, PODIO, R_PODIO = (-0.55, -0.35), 0.2, 0.45  # el pregonero y su tarima
VERJA, GV, HUECO = (0.95, -0.45), 15, 0.475  # centro de la puerta, giro de la verja y medio hueco
MOSTRADOR, GM, ALTO_M = (-1.9, -1.2), 25, 0.74
GUIA, VUELCO_G = (-1.05, 1.35, 1.95), 62
TORRE, FAROLA, KIOSCO = (-2.3, 1.35), (2.36, -0.1), (1.95, 1.35)
CASILLA_0, CASILLA_1, ALTO_C = (0.28, -0.98), (0.45, -1.78), 0.74  # alto del centro de la casilla sobre el suelo
LARGO_B, R_B = 0.9, 0.27  # bocina
FLECHAS, R_DISCO = ((-0.95, -2.12), (-0.03, -1.86), (0.76, -1.38)), 0.44
LLEGA = (1.38, -0.3)  # el desconocido, en la puerta
ANTE_PUERTA = (0.12, -0.48)  # el pregonero, delante de la puerta
ALTO_P = 0.62  # alto del pergamino
CADERA, BRAZO, HOMBRO = 0.48, 0.58, (0.3, -0.02, 0.86)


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


def entre(f, a, b):
    """Parte recorrida del tramo [a, b], con salida y llegada paradas."""
    return suave(max(0, min(1, (f - a) / (b - a))))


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


def gira_xyz(p, grados):
    """Gira `p` como un objeto con ese giro XYZ, en grados."""
    (x, y, z), (a, b, c) = p, grados
    y, z = gira((y, z), a)
    z, x = gira((z, x), b)
    x, y = gira((x, y), c)
    return x, y, z


def rumbo_a(desde, hasta):
    """Rumbo de quien está en `desde` y mira a `hasta`; con 0 se mira a la cámara."""
    return atan2(hasta[0] - desde[0], desde[1] - hasta[1]) * 180 / pi


def en_verja(s, t):
    """Punto de la escena a partir de la verja: `s` hacia fuera y `t` a lo largo, hacia el fondo."""
    return suma(VERJA, gira((s, t), GV))


def en_mostrador(x, y, z):
    return (*suma(MOSTRADOR, gira((x, y), GM)), S + z)


CALLE = pista((75, 0.0), (77, -0.06), (81, ALZA + 0.07), (83, ALZA - 0.01), (84, ALZA))


def suelo_calle(f):
    return CALLE_0 + CALLE(f)


class Guion:
    """Papel de una persona: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, talla, piso, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.talla, self.piso, self.anda, self.manos = talla, piso, anda, manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def pierna(self, f):
        for a, b in self.anda:
            if a < f < b:
                return 24 * sin(2 * pi * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return self.piso(f) + self.sube(f)

    def al_cuerpo(self, p, f):
        k, (x, y) = self.talla, self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / k, y / k, (p[2] - self.suelo(f)) / k - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        k, (a, b, baja) = self.talla, self.tronco(f)
        x, y, z = gira_xyz((p[0], p[1], p[2] - CADERA), (a, b, 0))
        dx, dy = gira((x * k, y * k), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * k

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


# La bocina: boquilla en el tronco del pregonero, rumbo respecto al cuerpo e inclinación ------------------

LABIOS = (0.0, -0.25, 1.07)
BAJA = (0.0, -0.33, 0.9, -50.0, -34.0)


def tono(grados):
    return (*LABIOS, 0.0, float(grados))


BOCINA = pista((1, BAJA), (4, (0.0, -0.33, 0.93, -44.0, -30.0)), (8, BAJA), (16, BAJA),
               (18, (0.0, -0.33, 0.96, -46.0, -24.0)), (21, BAJA), (23, BAJA), (26, (0.0, -0.34, 0.87, -56.0, -40.0)),
               (31, tono(23)), (33, tono(16)), (35, tono(16)), (36, tono(23)), (38, tono(-10)), (40, tono(-4)),
               (42, tono(-8)), (47, tono(-6)), (48, tono(-6)), (51, tono(7)), (52, tono(0)), (54, tono(4)),
               (57, tono(1)),
               (61, tono(1)), (64, tono(12)), (66, tono(-9)), (68, tono(-3)), (70, tono(-7)), (73, tono(-4)),
               (75, tono(-4)), (78, tono(-12)), (81, tono(9)), (84, tono(-2)), (87, tono(4)), (91, tono(-3)),
               (94, tono(0)), (95, tono(0)), (96, tono(12)), (98, tono(-8)), (100, tono(-2)), (103, tono(-3)))


def boquilla(f):
    if f >= 105:
        return P[0], P[1], S + PODIO + LARGO_B + 0.012
    return PREGONERO.a_la_escena(BOCINA(f)[:3], f)


def direccion(f):
    """Hacia dónde suena. En `entrega` la bocina descansa boca abajo en la tarima."""
    if f >= 105:
        return 0.0, 0.0, -1.0
    _, _, _, giro, sube = BOCINA(f)
    h = PREGONERO.rumbo(f) + giro
    return cos(deg(sube)) * sin(deg(h)), -cos(deg(sube)) * cos(deg(h)), sin(deg(sube))


def campana(f):
    return suma(boquilla(f), tuple(LARGO_B * v for v in direccion(f)))


def en_bocina(lado, lejos):
    """Función de la pose: el punto de la bocina que coge una mano, a un costado y algo por debajo."""
    def valor(f):
        d = direccion(f)
        plano = hypot(d[0], d[1]) or 1
        return suma(boquilla(f), (d[0] * lejos - lado * 0.085 * d[1] / plano,
            d[1] * lejos + lado * 0.085 * d[0] / plano,
                                  d[2] * lejos - 0.03))
    return valor


# El pergamino: bajo el brazo, en la puerta y desplegado ----------------------------------------------------

ENTREGA, ABIERTO = (0.78, -0.44, 1.2), (0.14, -0.97, 1.02)
DESPLIEGA = pista((105, 0.13), (122, 0.13), (123, 0.12), (126, 1.03), (128, 0.95))


def _bajo_brazo(f):
    return DESCONOCIDO.a_la_escena((-0.33, -0.1, 0.66), f)


def _giro_brazo(f):
    x, y = gira((0.12, -1.0), DESCONOCIDO.rumbo(f))
    return tuple(v * 180 / pi for v in apunta((x, y, -0.22)))


def rollo(f):
    if f < 110:
        return _bajo_brazo(f)
    if f < 118:
        bache = 0.05 * sin(pi * max(0, min(1, (f - 114) / 3)))
        return suma(mezcla(_bajo_brazo(f), ENTREGA, entre(f, 110, 114)), (0, 0, -bache))
    return suma(mezcla(ENTREGA, ABIERTO, entre(f, 118, 122)), (0, 0, 0.12 * sin(pi * entre(f, 118, 122))))


def giro_rollo(f):
    if f < 110:
        return _giro_brazo(f)
    if f < 118:
        return mezcla(_giro_brazo(f), (0.0, 90.0, 0.0), entre(f, 110, 114))
    return mezcla((0.0, 90.0, 0.0), (-14.0, 0.0, 0.0), entre(f, 118, 122))


def en_rollo(p, f):
    return suma(rollo(f), gira_xyz(p, giro_rollo(f)))


def coge(lado):
    """El pregonero: primero un extremo del rollo; después, un rodillo en cada mano."""
    def valor(f):
        t = entre(f, 118, 122)
        return en_rollo(mezcla((0.0, lado * 0.1, -0.23), (lado * (DESPLIEGA(f) / 2 + 0.03), 0.06, -0.04), t), f)
    return valor


def tiende(lado):
    return lambda f: en_rollo((0.0, -lado * 0.1, 0.22), f)


def sujeta(f):
    """La mano con la que el desconocido aprieta el rollo contra el costado."""
    return en_rollo((0.0, 0.02, -0.17), f)


def frota(lado):
    """Las manos juntas ante el pecho, una contra otra."""
    def valor(f):
        onda = sin(pi * (f - 130) / 2.5) * min(1, max(0, (140 - f) / 4)) if 130 <= f <= 140 else 0.0
        return DESCONOCIDO.a_la_escena((lado * 0.075, -0.42 + 0.09 * lado * onda, 0.92 + 0.07 * lado * onda), f)
    return valor


# Las personas ----------------------------------------------------------------------------------------------

AL_MOSTRADOR, A_LA_GUIA = rumbo_a(P, en_mostrador(0.1, -0.4, 0)), rumbo_a(P, GUIA)
A_LA_VERJA = rumbo_a(P, (1.9, -0.45)) - 360  # da la vuelta por detrás
CAE_I, CAE_D = (-0.4, -0.08, 0.31), (0.4, -0.08, 0.31)
QUIETO = (0.0, 0.0, 0.0)

PREGONERO = Guion(
    0.84, lambda f: S,
    cuerpo=((1, P), (104, P), (105, ANTE_PUERTA), (109, ANTE_PUERTA), (114, (0.2, -0.5)), (118, (0.2, -0.5)),
            (122, (0.14, -0.5))),
    rumbo=((1, 30.0), (8, 36.0), (23, 32.0), (26, 40.0), (31, AL_MOSTRADOR - 6), (33, AL_MOSTRADOR), (48, AL_MOSTRADOR),
           (49, AL_MOSTRADOR + 8), (52, A_LA_GUIA - 5), (54, A_LA_GUIA), (61, A_LA_GUIA), (62, A_LA_GUIA + 8),
           (65, A_LA_VERJA - 6), (67, A_LA_VERJA), (104, A_LA_VERJA), (105, 84.0), (118, 88.0), (122, 4.0), (130, 4.0),
           (136, 14.0)),
    sube=((1, PODIO), (16, PODIO), (18, PODIO + 0.07), (20, PODIO), (28, PODIO), (30, PODIO + 0.05), (32, PODIO),
          (78, PODIO), (81, PODIO + 0.07), (83, PODIO), (104, PODIO), (105, 0.0), (135, 0.0), (137, 0.06), (139, 0.0)),
    # Tronco: adelante, de lado y lo que baja.
    tronco=((1, (10, 0, 0)), (8, (14, 0, 0)), (12, (12, 0, 0)), (18, (-2, 0, 0)), (21, (10, 0, 0)), (23, (10, 0, 0)),
            (26, (18, 0, 0.05)), (30, (-12, 0, 0)), (33, (-3, 0, 0)), (35, (-3, 0, 0)), (36, (-10, 0, 0)),
            (38, (12, 0, 0)),
            (40, (6, 0, 0)), (42, (9, 0, 0)), (47, (4, 0, 0)), (51, (-6, 0, 0)), (53, (8, 0, 0)), (57, (3, 0, 0)),
            (61, (3, 0, 0)), (64, (-9, 0, 0)), (66, (12, 0, 0)), (68, (6, 0, 0)), (70, (9, 0, 0)), (73, (4, 0, 0)),
            (75, (4, 0, 0)), (77, (8, 0, 0.03)), (81, (-10, 0, 0)), (84, (0, 0, 0)), (94, (0, 0, 0)), (96, (-9, 0, 0)),
            (98, (12, 0, 0)), (100, (5, 0, 0)), (103, (4, 0, 0)), (104, (4, 0, 0)), (105, QUIETO), (108, (-5, 0, 0)),
            (114, (13, 0, 0)), (117, (9, 0, 0)), (120, (-4, 0, 0)), (123, (8, 0, 0.03)), (126, (-9, 0, 0)),
            (128, QUIETO),
            (131, (4, 0, 0)), (136, (-3, 6, 0)), (140, QUIETO)),
    cabeza=((1, (10, 0, 4)), (8, (16, 0, 0)), (11, (14, 0, 0)), (14, (-12, 0, 2)), (18, (18, 0, 0)), (22, (12, 0, 0)),
            (26, (20, 0, 0)), (30, (-8, 0, 0)), (34, QUIETO), (61, QUIETO), (62, (0, 0, -26)), (65, QUIETO),
            (84, (-4, 0, 0)),
            (88, (-4, 0, 16)), (92, (-4, 0, -14)), (95, QUIETO), (105, QUIETO), (110, (-6, 0, 0)),
            (115, (12, 0, 0)), (122, (18, 0, 0)), (126, (8, 0, 0)), (129, (18, 0, 0)), (132, (18, 0, 0)),
            (136, (2, 0, 40)),
            (140, (6, 0, 34))),
    anda=((109, 114),),
    manos={
        -1: ((1, "e", en_bocina(-1, 0.1)), (105, "c", CAE_I), (109, "c", CAE_I),
             (114, "e", coge(-1)), (142, "e", coge(-1))),
        1: ((1, "e", en_bocina(1, 0.3)), (105, "c", CAE_D), (110, "c", CAE_D),
            (115, "e", coge(1)), (142, "e", coge(1))),
    },
)
for _lado in (-1, 1):  # la bocina se coge hasta la última pose de `fuera`
    _primera = PREGONERO.manos[_lado][0]
    PREGONERO.manos[_lado] = (_primera, (104, *_primera[1:]), *PREGONERO.manos[_lado][1:])

APOYO, ERGUIDO = (4, 11, 0), (-3, 2, 0)
DORMIDO = (34, 0, 0)
DESCONOCIDO = Guion(
    0.8, suelo_calle,
    cuerpo=((1, (1.98, -0.06)), (97, (1.98, -0.06)), (101, (1.9, -0.1)), (106, (1.9, -0.1)), (112, LLEGA)),
    rumbo=((1, -34.0), (97, -34.0), (101, -52.0), (105, -52.0), (106, -46.0), (110, -88.0), (127, -88.0), (134, -46.0)),
    sube=((1, 0.0), (98, 0.0), (99, 0.06), (101, 0.0), (106, 0.0), (107, 0.04), (109, 0.0), (110, 0.04), (112, 0.0),
          (130, 0.0), (132, 0.05), (134, 0.0), (135, 0.05), (137, 0.0), (138, 0.03), (140, 0.0)),
    tronco=((1, APOYO), (5, APOYO), (9, (7, 11, 0)), (14, APOYO), (26, APOYO), (31, (7, 11, 0)), (34, APOYO),
             (40, APOYO),
            (44, (7, 11, 0)), (48, APOYO), (54, APOYO), (58, (7, 11, 0)), (61, APOYO), (69, APOYO), (71, (8, 10, 0)),
            (73, APOYO), (78, APOYO), (81, (10, 12, 0.03)), (84, APOYO), (96, APOYO), (97, (9, 12, 0.02)),
            (100, (-9, 0, 0)),
            (102, ERGUIDO), (105, ERGUIDO), (106, (-6, 2, 0)), (109, (8, 0, 0)), (112, (4, 0, 0)), (114, (13, 0, 0)),
            (117, (10, 0, 0)), (121, (-5, 0, 0)), (129, (2, 0, 0)), (132, (10, 0, 0.04)), (135, (5, 5, 0)),
            (138, (10, -4, 0.03)), (140, (7, 0, 0.02))),
    cabeza=((1, DORMIDO), (5, DORMIDO), (9, (28, 0, 4)), (14, DORMIDO), (69, DORMIDO), (71, (26, 0, 6)), (73, DORMIDO),
            (78, DORMIDO), (81, (24, 0, 0)), (84, DORMIDO), (96, DORMIDO), (97, (40, 0, 0)), (100, (-20, 0, -14)),
            (102, (-10, 0, -10)), (105, (-10, 0, -10)), (110, (0, 0, 0)), (114, (12, 0, 0)), (121, (-6, 0, 0)),
            (129, (4, 0, 0)), (132, (14, 0, 10)), (135, (-4, 0, 20)), (138, (14, 0, 14)), (140, (6, 0, 16))),
    anda=((106, 109), (109, 112)),
    manos={
        -1: ((1, "e", sujeta), (110, "e", sujeta), (113, "e", tiende(-1)), (118, "e", tiende(-1)),
             (121, "c", (-0.42, -0.3, 0.7)), (128, "e", frota(-1)), (142, "e", frota(-1))),
        1: ((1, "c", (0.36, -0.14, 0.33)), (97, "c", (0.36, -0.14, 0.33)), (100, "c", (0.5, -0.24, 0.62)),
            (103, "c", CAE_D), (109, "c", CAE_D), (113, "e", tiende(1)), (118, "e", tiende(1)),
            (121, "c", (0.42, -0.3, 0.7)),
            (128, "e", frota(1)), (142, "e", frota(1))),
    },
)


def _tabla(lado):
    punto = en_mostrador(lado * 0.3, 0.12, ALTO_M + 0.075)
    return lambda f: punto


NO_HAY_I, NO_HAY_D = (-0.6, -0.34, 1.0), (0.6, -0.34, 1.0)
ATENTA = (6, 0, 0)
EMPLEADO = Guion(
    0.78, lambda f: S,
    cuerpo=((1, en_mostrador(0, 0.5, 0)[:2]),),
    rumbo=((1, 28.0), (23, 28.0), (31, 50.0), (35, 50.0), (41, 22.0), (47, 30.0), (52, 74.0), (74, 78.0), (105, 78.0),
           (122, 60.0), (130, 50.0), (136, 34.0)),
    sube=((1, 0.0), (17, 0.0), (19, 0.05), (21, 0.0), (43, 0.0), (45, 0.06), (46, 0.0), (79, 0.0), (82, 0.06),
           (84, 0.0),
          (131, 0.0), (133, 0.05), (135, 0.0)),
    tronco=((1, ATENTA), (4, (2, 5, 0)), (9, ATENTA), (17, ATENTA), (19, (-4, 0, 0)), (22, ATENTA), (26, (2, -5, 0)),
            (31, (4, 6, 0)), (34, ATENTA), (37, ATENTA), (38, (0, 0, 0)), (41, (20, 0, 0)), (43, (18, 0, 0)),
            (45, (-6, 0, 0)),
            (47, (2, 0, 0)), (52, ATENTA), (57, (2, 6, 0)), (60, ATENTA), (65, (2, -5, 0)), (70, ATENTA), (78, ATENTA),
            (81, (-5, 0, 0)), (84, ATENTA), (88, (2, 6, 0)), (93, ATENTA), (109, (2, -5, 0)), (115, ATENTA),
            (124, (0, 6, 0)), (128, ATENTA), (131, ATENTA), (135, (14, 0, 0)), (140, (10, 0, 0))),
    cabeza=((1, (4, 0, 10)), (11, (4, 0, 10)), (18, (-8, 0, 14)), (22, (4, 0, 10)), (38, (-4, 0, 0)), (41, (26, 0, 0)),
            (43, (24, 0, 0)), (45, (0, 0, 26)), (46, (0, 0, 6)), (47, (0, 0, 12)), (60, QUIETO), (78, QUIETO),
            (81, (-10, 0, 0)), (84, QUIETO), (105, QUIETO), (126, (-8, 0, 0)), (130, QUIETO), (135, (20, 0, 0))),
    anda=(),
    manos={
        -1: ((1, "e", _tabla(-1)), (142, "e", _tabla(-1))),
        1: ((1, "e", _tabla(1)), (142, "e", _tabla(1))),
    },
)
for _lado, _gesto in ((-1, NO_HAY_I), (1, NO_HAY_D)):  # suelta la tabla y abre las manos: no hay nada
    _a, _b = EMPLEADO.manos[_lado]
    EMPLEADO.manos[_lado] = (_a, (42, *_a[1:]), (45, "c", _gesto), (47, "c", _gesto), (52, *_a[1:]), _b)


def paseante(talla, sitio, rumbo, hacia, fase, brazo):
    """Figurante de la calle: brota, saluda, mira al desconocido y luego a la puerta."""
    return Guion(
        talla, suelo_calle, cuerpo=((1, sitio),),
        rumbo=((1, rumbo), (96, rumbo), (101, hacia), (105, hacia), (112, hacia - 14), (130, hacia - 14), (136, hacia)),
        sube=((1, 0.0), (85 + fase, 0.16), (88 + fase, 0.1), (90 + fase, 0.0), (97, 0.0), (99, 0.05), (101, 0.0),
              (123, 0.0), (126, 0.06), (128, 0.0)),
        tronco=((1, QUIETO), (85 + fase, QUIETO), (88 + fase, (-8, 0, 0)), (90 + fase, (5, 0, 0)), (93, QUIETO),
                (105, QUIETO), (110, (0, -6, 0)), (116, QUIETO), (123, QUIETO), (126, (-5, 0, 0)), (129, QUIETO),
                (134, (4, 5, 0)), (139, QUIETO)),
        cabeza=((1, QUIETO), (95, QUIETO), (99, (-10, 0, 10)), (102, (0, 0, 8)), (105, (0, 0, 8)), (112, (0, 0, -10)),
                (126, (-10, 0, -6)), (130, QUIETO)),
        anda=(),
        manos={
            -1: ((1, "c", CAE_I), (142, "c", CAE_I)),
            1: ((1, "c", CAE_D), (85 + fase, "c", CAE_D), (87 + fase, "c", brazo), (89 + fase, "c", brazo),
                 (93, "c", CAE_D),
                (130, "c", CAE_D), (134, "c", (0.36, -0.4, 0.7)), (142, "c", (0.36, -0.4, 0.7))),
        })


SALUDO = (0.56, -0.3, 1.2)
FIGURANTES = (paseante(0.76, (1.02, 0.95), -34.0, 36.0, 0, SALUDO), paseante(0.74, (1.84, -1.84), 20.0, -160.0, 1,
    SALUDO),
              paseante(0.72, (2.52, 0.5), -36.0, -62.0, 3, (0.4, -0.42, 1.25)))

# Aros de voz: (aro, primera pose, última, destino, tamaño final). Salen de la campana y crecen.
VUELOS = [(i, a, a + 4, en_mostrador(0.15, -0.88, 0.56), 1.4) for i, a in enumerate((37, 39, 41))]
VUELOS += [(i, a, a + 4, (GUIA[0], GUIA[1] - 0.3, GUIA[2] - 0.02), 1.5) for i, a in enumerate((52, 53, 54))]
VUELOS += [(i, a, a + 4, (1.94, -0.5, 1.12), 1.5) for i, a in enumerate((64, 66, 68))]
VUELOS += [(i, a, a + 4, (1.86, -0.42, 1.5), 1.5) for i, a in enumerate((95, 96, 97))]
R_ARO = 0.27


def cara_del_aro(d):
    """Giro de un aro que viaja hacia `d`, algo vuelto a la cámara para que nunca se vea de canto."""
    d = tuple(v / hypot(*d) for v in d)
    ojo = (0.0, -cos(deg(CAMERA[3])), sin(deg(CAMERA[3])))
    lado = -1 if sum(p * q for p, q in zip(d, ojo)) < 0 else 1
    return apunta(tuple(lado * p + 0.85 * q for p, q in zip(d, ojo)))


def aro_de_voz(i, f):
    """(sitio, giro, tamaño) del aro `i`; escondido si no vuela."""
    for n, a, b, destino, talla in VUELOS:
        if n == i and a <= f <= b:
            t = (f - a) / (b - a)
            salida = suma(campana(a), tuple(0.05 * v for v in direccion(a)))
            x, y, z = mezcla(salida, destino, t)
            return (x, y, z + 0.16 * sin(pi * t)), cara_del_aro(resta(destino, salida)), mezcla(0.8, talla, t)
    return campana(1), (0, 0, 0), HIDE


def rumbo_flecha(i, fin):
    """Ángulo en el suelo de la flecha `i`: hacia la torre, o hacia el desconocido si `fin`."""
    x, y = FLECHAS[i]
    bx, by = LLEGA if fin else TORRE
    return atan2(by - y, bx - x) * 180 / pi


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for quien, guion in (("pregonero", PREGONERO), ("desconocido", DESCONOCIDO), ("empleado", EMPLEADO)):
        for lado in (-1, 1):
            for f in range(1, FIN + 1):
                a, b = guion.tramo_mano(lado, f)
                if a[1:] == b[1:] and a[1] == "e":
                    falta = hypot(*resta(guion.a_la_escena(guion.mano(lado, f), f), a[2](f)))
                    estira = guion.brazo(lado, f)[1][2]
                    if falta > 0.02 or estira > 1.5:
                        salida.append(f"{quien}, pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        casilla=(CASILLA_1[0], CASILLA_1[1] - 0.1, S + ALTO_C),
        mostrador=en_mostrador(0.0, -0.3, 0.52),
        guia=(GUIA[0], GUIA[1] - 0.1, GUIA[2]),
        desconocido=DESCONOCIDO.a_la_escena((0, -0.15, 1.13), 102),
        verja=(*en_verja(0, 0), 1.0),
        marca=(CASILLA_1[0] - 0.02, CASILLA_1[1] - 0.15, S + ALTO_C + 0.47),
        busca=campana(74),
        fuera=(1.7, -0.85, S + 0.35),
        entrega=(ABIERTO[0], ABIERTO[1] - 0.05, ABIERTO[2] + 0.06),
        foco=(0.15, -0.2, 1.3),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ------------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def brota(ob, a, b):
    """Escondido hasta `a`; crece de golpe, se pasa y se asienta en `b`."""
    talla = pista((a, HIDE), (b - 2, 1.14), (b - 1, 0.97), (b, 1.0))
    graba(ob, "scale", lambda f: (talla(f),) * 3)


# Piezas ------------------------------------------------------------------------------------------------


def chapa(par, contorno, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.012):
    """Pieza plana de un solo contorno (x, y). El canto redondeado crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def varillas(par, tramos, r, color, nombre="Varillas"):
    """Muchas varillas rectas [(a, b)] en un solo objeto: barrotes, juntas y renglones."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "3D"
    datos.bevel_depth = r
    datos.bevel_resolution = 2
    datos.use_fill_caps = True
    for a, b in tramos:
        sp = datos.splines.new("POLY")
        sp.points.add(1)
        for p, q in zip(sp.points, (a, b)):
            p.co = (*q, 1)
    datos.materials.append(material(color))
    return link(nombre, datos, par)


def media_plaza(fuera):
    """Contorno de la parte de dentro o de fuera, en coordenadas de la verja."""
    cx, cy = gira((-VERJA[0], -VERJA[1]), -GV)
    signo = 1 if fuera else -1
    medio = (R_SUELO ** 2 - (cx - 0.02 * signo) ** 2) ** 0.5
    desde = atan2(-medio, 0.02 * signo - cx)
    hasta = atan2(medio, 0.02 * signo - cx) - (0 if fuera else 2 * pi)
    giros = [desde + (hasta - desde) * i / 90 for i in range(91)]
    return [(cx + R_SUELO * cos(a), cy + R_SUELO * sin(a)) for a in giros]


def juntas(par, fuera, z, color, paso):
    """Juntas del empedrado: dos juegos de varillas medio hundidas que no pasan del borde."""
    cx, cy = gira((-VERJA[0], -VERJA[1]), -GV)
    r, tramos = R_SUELO - 0.03, []
    for i in range(1, 9):
        s = (1 if fuera else -1) * (i * paso - 0.1)
        if abs(s - cx) < r - 0.3:
            m = (r ** 2 - (s - cx) ** 2) ** 0.5
            tramos.append(((s, cy - m, z), (s, cy + m, z)))
    for i in range(-5, 6):
        t, m = cy + i * paso, max(0, r ** 2 - (i * paso) ** 2) ** 0.5
        a, b = (0.08, cx + m) if fuera else (cx - m, -0.08)
        if b - a > 0.3:
            tramos.append(((a, t, z), (b, t, z)))
    varillas(par, tramos, 0.01, color, "Juntas")


def hacer_plaza(escena):
    """El suelo lavanda de dentro, el peldaño de la puerta y la tarima del pregonero."""
    g = group("Plaza", escena, (*VERJA, 0), (0, 0, deg(GV)))
    chapa(g, media_plaza(False), 0.07, LAVANDA, (0, 0, S - 0.035), nombre="Suelo de dentro", canto=0.014)
    juntas(g, False, S, LAVANDA_2, 0.52)
    box(g, (-0.17, 0, S + 0.055), (0.24, 2 * HUECO - 0.2, 0.11), MARFIL, 0.018)
    x, y = P
    cyl(escena, (x, y, S + 0.05), R_PODIO + 0.05, 0.1, NOGAL_2, 0.02, n=64)
    cyl(escena, (x, y, S + 0.15), R_PODIO, 0.1, NOGAL, 0.016, n=64)
    ring(escena, (x, y, S + 0.1), R_PODIO + 0.006, 0.014, brass())


def hacer_calle(escena):
    """La calle de fuera: una losa que sube, a oscuras o encendida, con farola y ciprés."""
    g = group("Calle", escena)
    graba(g, "location", lambda f: (0, 0, CALLE(f)))
    v = group("Losa", g, (*VERJA, 0), (0, 0, deg(GV)))
    for color, tramo in ((LAVANDA_3, (1, 78)), (lit(CALLE_LUZ, 0.22), (79, FIN))):
        h = group("Losa a la vista", v)
        chapa(h, media_plaza(True), 0.3, color, (0, 0, CALLE_0 - 0.15), nombre="Suelo de fuera", canto=0.014)
        visible(h, tramo)
    juntas(v, True, CALLE_0, JUNTA_CALLE, 0.46)

    x, y = FAROLA
    f = group("Farola", g, (x, y, CALLE_0))
    cyl(f, (0, 0, 0.06), 0.13, 0.12, FIELTRO, 0.03, n=32)
    cyl(f, (0, 0, 0.16), 0.085, 0.1, brass(), 0.02, n=28)
    cyl(f, (0, 0, 1.18), 0.042, 2.1, FIELTRO, 0.008, n=24)
    for z in (0.75, 1.95):
        cyl(f, (0, 0, z), 0.056, 0.05, brass(), 0.012, n=24)
    line(f, [(0, 0, 2.18), (-0.02, 0, 2.38), (-0.16, 0, 2.46), (-0.3, 0, 2.4)], 0.03, FIELTRO, soft=True)
    cyl(f, (-0.3, 0, 2.35), 0.05, 0.08, brass(), 0.014, n=24)
    cyl(f, (-0.3, 0, 2.27), 0.21, 0.12, FIELTRO, 0.016, n=40, top=0.07)
    for nombre, color, tramo in (("Bombilla apagada", "#8c8aa0", (1, 78)), ("Bombilla", lit(LUZ, 2.2), (79, FIN))):
        b = group(nombre, f, (-0.3, 0, 2.19))
        ball(b, Z, 0.115, color, n=28)
        visible(b, tramo)
    charco = group("Charco de luz", g, (x - 0.3, y, CALLE_0 + 0.009))
    cyl(charco, Z, 0.68, 0.006, lit(LUZ, 0.55), 0.002, n=72)
    cyl(charco, (0, 0, 0.004), 0.44, 0.006, lit("#fff0c4", 0.7), 0.002, n=64)
    crece = pista((78, HIDE), (82, 1.12), (84, 1.0))
    graba(charco, "scale", lambda f: (crece(f), crece(f), 1 if f > 78 else HIDE))

    viento = temblor((3, 11), (16, 24), (30, 38), (42, 50), (54, 62), (68, 76), (79, 86), (90, 96), (99, 105),
                     (110, 118),
                     (122, 130), (134, 141))
    c = group("Ciprés", g, (1.02, 2.1, CALLE_0))
    cyl(c, (0, 0, 0.13), 0.24, 0.26, MARFIL, 0.03, n=40, top=0.28)
    cyl(c, (0, 0, 0.265), 0.245, 0.02, NOGAL_2, 0.005, n=40)
    copa = group("Copa del ciprés", c, (0, 0, 0.27))
    cyl(copa, (0, 0, 0.12), 0.045, 0.26, NOGAL_2, 0.01, n=18)
    for z, r, h, color in ((0.62, 0.3, 0.5, HOJA), (1.08, 0.26, 0.5, HOJA_2), (1.52, 0.18, 0.44, HOJA)):
        ball(copa, (0, 0, z), (r, r, h), color, n=28)
    graba(copa, GIRO, lambda f: (0, deg(6 * viento(f)), 0))
    return g


def hacer_kiosco(calle):
    """Kiosco de la calle: una web cualquiera, con toldo violeta a rayas."""
    g = group("Kiosco", calle, (*KIOSCO, CALLE_0), (0, 0, deg(-16)))
    box(g, (0, 0, 0.04), (1.02, 0.72, 0.08), CARA, 0.02)
    box(g, (0, 0, 0.34), (0.94, 0.64, 0.54), PORCELANA, 0.035)
    box(g, (0, -0.325, 0.34), (0.8, 0.03, 0.36), VIOLETA, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.2, -0.343, 0.34), (0.32, 0.03, 0.26), VIOLETA_2, 0.01)
        for d in (-1, 1):
            box(g, (s * 0.43, d * 0.28, 0.98), (0.07, 0.07, 0.8), PORCELANA, 0.014)
    box(g, (0, 0.29, 0.98), (0.8, 0.04, 0.78), "#cfc6ea", 0.012)
    box(g, (0, -0.07, 0.635), (1.04, 0.68, 0.06), MARFIL, 0.018)
    for i in range(4):  # láminas expuestas
        x = -0.27 + i * 0.18
        box(g, (x, 0.02, 0.77), (0.14, 0.02, 0.22), (MARFIL, NIEBLA)[i % 2], 0.006, (deg(-14), 0, 0))
        box(g, (x, 0.021, 0.83), (0.11, 0.016, 0.04), (VIOLETA, AZUL_GRIS)[i % 2], 0.004, (deg(-14), 0, 0))
    box(g, (0, 0.02, 1.41), (1.02, 0.7, 0.08), PORCELANA, 0.025)
    toldo = group("Toldo", g, (0, -0.33, 1.39), (deg(28), 0, 0))
    for i in range(6):
        color = (VIOLETA, CREMA)[i % 2]
        box(toldo, (-0.44 + i * 0.176, -0.22, 0), (0.172, 0.44, 0.035), color, 0.01)
        cyl(toldo, (-0.44 + i * 0.176, -0.44, 0), 0.086, 0.03, color, 0.008, n=28)
    cyl(g, (0, 0.02, 1.53), 0.34, 0.16, VIOLETA, 0.03, n=48, top=0.12)
    ball(g, (0, 0.02, 1.65), 0.07, brass(), n=20)
    brota(g, 87, 93)


def hacer_verja(escena):
    """Verja de latón con zócalo de piedra, pilares y una hoja que se abre hacia dentro."""
    g = group("Verja", escena, (*VERJA, 0), (0, 0, deg(GV)))
    bajo, alto = 0.69, 1.12
    for a, b in ((-2.06, -HUECO), (HUECO, 2.98)):
        largo, medio = b - a, (a + b) / 2
        box(g, (0, medio, (0.34 + bajo) / 2), (0.13, largo, bajo - 0.34), MARFIL, 0.02)
        for z in (bajo + 0.07, alto):
            box(g, (0, medio, z), (0.05, largo, 0.04), brass(), 0.01)
        n = round(largo / 0.19)
        pies = [a + largo * i / n for i in range(1, n)]
        varillas(g, [((0, y, bajo - 0.02), (0, y, alto + 0.1)) for y in pies], 0.017, brass(), "Barrotes")
        varillas(g, [((0, y, alto + 0.06), (0, y, alto + 0.15)) for y in pies], 0.028, brass(), "Remates")
        fin = a if a < 0 else b
        cyl(g, (0, fin, 0.8), 0.08, 0.9, brass(LATON_2), 0.012, n=24)
        ball(g, (0, fin, 1.29), 0.085, brass(), n=20)
    for s in (-1, 1):
        y = s * HUECO
        box(g, (0, y, 0.53), (0.2, 0.17, 0.38), MARFIL, 0.022)
        box(g, (0, y, 1.0), (0.12, 0.11, 0.66), brass(LATON_2), 0.018)
        box(g, (0, y, 1.35), (0.17, 0.16, 0.05), brass(), 0.014)
        ball(g, (0, y, 1.45), 0.085, brass(), n=24)
    hoja = group("Hoja de la puerta", g, (-0.02, HUECO - 0.085, 0))
    largo = 2 * HUECO - 0.17
    for z in (0.62, 0.86, 1.14):
        box(hoja, (0, -largo / 2, z), (0.045, largo, 0.045), brass(), 0.01)
    for y in (-0.025, -largo + 0.025):
        box(hoja, (0, y, 0.88), (0.055, 0.05, 0.62), brass(LATON_2), 0.01)
    varillas(hoja, [((0, -largo * i / 5, 0.62), (0, -largo * i / 5, 1.13)) for i in range(1, 5)], 0.015, brass(),
        "Barrotes")
    ring(hoja, (0, -largo / 2, 1.0), 0.1, 0.018, brass(rims), rot=EJE_X)
    ball(hoja, (-0.05, -largo + 0.06, 0.86), 0.032, CARA, n=16)
    abre = pista((61, 0.0), (62, 6.0), (67, -84.0), (69, -71.0), (71, -75.0), (80, -75.0), (82, -69.0), (84, -75.0),
                 (112, -75.0), (114, -81.0), (116, -75.0))
    graba(hoja, GIRO, lambda f: (0, 0, deg(abre(f))))


def hacer_mostrador(escena):
    """Mostrador de las direcciones: fichero con cajones; el grande sale vacío."""
    g = group("Mostrador", escena, (*MOSTRADOR, S), (0, 0, deg(GM)))
    w, d = 1.04, 0.52
    box(g, (0, 0, 0.04), (w - 0.06, d - 0.06, 0.08), CARA, 0.014)
    box(g, (0, 0, 0.37), (w, d, 0.62), "#8fa6bd", 0.03)
    box(g, (0, -0.01, ALTO_M - 0.03), (w + 0.1, d + 0.1, 0.06), MARFIL, 0.018)
    box(g, (0, -d / 2 - 0.004, 0.62), (w - 0.1, 0.02, 0.025), brass(), 0.006)
    for i in range(3):  # cajones pequeños, cerrados
        x = (i - 1) * 0.32
        box(g, (x, -d / 2 - 0.006, 0.2), (0.29, 0.035, 0.17), NIEBLA, 0.012)
        cyl(g, (x, -d / 2 - 0.036, 0.2), 0.022, 0.03, brass(), 0.006, FRONT, n=16)
    box(g, (0, -d / 2 - 0.002, 0.44), (0.9, 0.02, 0.25), ink, 0.006)  # el hueco del cajón grande
    c = group("Cajón", g, (0, -d / 2, 0.44))
    box(c, (0, -0.02, 0), (0.93, 0.045, 0.27), CREMA, 0.014)
    line(c, [(-0.15, -0.045, 0.03), (-0.15, -0.1, 0.0), (0.15, -0.1, 0.0), (0.15, -0.045, 0.03)], 0.017, brass())
    box(c, (0, 0.2, -0.095), (0.84, 0.42, 0.02), "#d8cfe8", 0.004)
    for s in (-1, 1):
        box(c, (s * 0.42, 0.2, -0.01), (0.022, 0.42, 0.19), CREMA, 0.005)
    sale = pista((38, 0.0), (39, -0.012), (41, 0.47), (42, 0.43), (44, 0.44), (46, 0.0))
    graba(c, "location", lambda f: (0, -d / 2 - sale(f), 0.44))
    f = group("Fichero", g, (0.33, 0.05, ALTO_M))
    box(f, (0, 0, 0.05), (0.26, 0.3, 0.1), NOGAL, 0.014)
    for i in range(4):
        box(f, (0, -0.1 + i * 0.065, 0.13), (0.2, 0.012, 0.16), (MARFIL, CREMA)[i % 2], 0.004, (deg(-8), 0, 0))
    t = group("Timbre", g, (-0.1, -0.12, ALTO_M))
    cyl(t, (0, 0, 0.015), 0.09, 0.03, CARA, 0.008, n=28)
    ball(t, (0, 0, 0.03), (0.075, 0.075, 0.07), brass(), n=24)
    ball(t, (0, 0, 0.108), 0.016, brass(rims), n=12)
    salta = temblor((40, 47))
    graba(f, GIRO, lambda f: (deg(7 * salta(f)), 0, 0))


def hacer_guia(escena):
    """La guía de las direcciones: libro enorme en un atril alto. Pasa tres hojas y después niega."""
    x, y, z = GUIA
    g = group("Atril", escena, (x, y, S))
    box(g, (0, 0, 0.06), (0.86, 0.6, 0.12), MARFIL, 0.025)
    box(g, (0, 0, 0.16), (0.62, 0.42, 0.09), LAVANDA_2, 0.02)
    cyl(g, (0, 0, 0.72), 0.09, 1.1, NOGAL, 0.02, n=32, top=0.065)
    for h, r in ((0.27, 0.105), (0.9, 0.088)):
        cyl(g, (0, 0, h), r, 0.05, brass(), 0.012, n=32)
    b = group("Libro", g, (0, 0, z - S))
    niega = temblor((56, 60))
    graba(b, GIRO, lambda f: (deg(VUELCO_G), 0, deg(13 * niega(f))))
    ancho, alto = 0.54, 0.7
    ball(b, (0, -0.1, -0.1), 0.085, brass(), n=24)
    box(b, (0, 0, -0.035), (2 * ancho + 0.08, alto + 0.08, 0.05), TURQUESA_2, 0.02)
    box(b, (0, -alto / 2 - 0.06, 0.01), (0.96, 0.05, 0.11), NOGAL_2, 0.014)
    for s in (-1, 1):
        box(b, (s * (ancho / 2 + 0.004), 0, 0.015), (ancho - 0.01, alto, 0.05), CREMA, 0.016)
        renglones = [(s * ancho / 2, 0.19 - 0.035 * (i % 3), 0.26 - i * 0.1) for i in range(6)]
        varillas(b, [((x - m, y, 0.04), (x + m, y, 0.04)) for x, m, y in renglones], 0.012, AZUL_GRIS, "Renglones")
    for i in range(3):
        h = group("Hoja de la guía", b)
        box(h, (ancho / 2, 0, 0), (ancho - 0.02, alto - 0.02, 0.008), (CREMA, MARFIL)[i % 2], 0.003)
        renglones = [(0.18 - 0.04 * ((k + i) % 3), 0.24 - k * 0.12) for k in range(5)]
        varillas(h, [((ancho / 2 - m, y, 0), (ancho / 2 + m, y, 0)) for m, y in renglones], 0.011, AZUL_GRIS,
            "Renglones")
        a = 53 + i
        pasa = pista((a, 0.0), (a + 1, -26.0), (a + 3, -176.0), (a + 4, -172.0))
        derecha, izquierda = 0.066 + 0.013 * (2 - i), 0.066 + 0.013 * i
        graba(h, GIRO, lambda f, v=pasa: (0, deg(v(f) - 2), 0))
        graba(h, "location", lambda f, v=pasa, p=derecha, q=izquierda: (0, 0, mezcla(p, q, min(1.0, v(f) / -172))))


def hacer_torre(escena):
    """La torre turquesa de dentro: el camino bueno, al que apuntaban las flechas."""
    g = group("Torre", escena, (*TORRE, S))
    cyl(g, (0, 0, 0.07), 0.4, 0.14, MARFIL, 0.03, n=56)
    cyl(g, (0, 0, 1.18), 0.33, 2.1, TURQUESA, 0.02, n=56, top=0.27)
    for z, r in ((0.2, 0.345), (1.0, 0.32), (1.75, 0.3)):
        cyl(g, (0, 0, z), r, 0.055, brass(), 0.014, n=56)
    for z in (0.62, 1.38):
        y = -0.305 + (z - 0.62) * 0.03
        box(g, (0, y, z), (0.16, 0.05, 0.32), MARFIL, 0.014)
        box(g, (0, y - 0.017, z), (0.11, 0.05, 0.26), TURQUESA_2, 0.01)
    cyl(g, (0, 0, 2.25), 0.37, 0.08, MARFIL, 0.022, n=56)
    ring(g, (0, 0, 2.36), 0.34, 0.014, brass())
    pies = [(0.34 * cos(pi * i / 4), 0.34 * sin(pi * i / 4)) for i in range(8)]
    varillas(g, [((u, v, 2.28), (u, v, 2.36)) for u, v in pies], 0.012, brass(), "Barandilla")
    cyl(g, (0, 0, 2.41), 0.2, 0.28, lit(CREMA, 0.5), 0.02, n=40)
    techo = group("Tejado de la torre", g, (0, 0, 2.55))
    cyl(techo, (0, 0, 0.21), 0.32, 0.4, TURQUESA_2, 0.02, n=48, top=0.04)
    ball(techo, (0, 0, 0.45), 0.055, brass(), n=20)
    cyl(techo, (0, 0, 0.51), 0.012, 0.12, brass(), 0.003, n=12)
    meneo = temblor((18, 24), (40, 46), (52, 58), (80, 84), (131, 141))
    graba(techo, GIRO, lambda f: (0, deg(7 * meneo(f)), 0))


def hacer_arbol(escena):
    """El árbol de la plaza, detrás de la guía."""
    g = group("Árbol", escena, (-0.5, 2.22, S))
    cyl(g, (0, 0, 0.06), 0.34, 0.12, MARFIL, 0.03, n=48)
    cyl(g, (0, 0, 0.125), 0.28, 0.02, NOGAL_2, 0.005, n=48)
    c = group("Copa", g, (0, 0, 0.13))
    cyl(c, (0, 0, 0.9), 0.085, 1.8, NOGAL_2, 0.02, n=24, top=0.055)
    for x, y, z, r, color in ((0, 0.05, 2.3, 0.5, HOJA), (-0.32, 0, 2.1, 0.33, HOJA_2), (0.34, 0, 2.14, 0.35, HOJA),
                              (0.1, -0.14, 2.62, 0.33, HOJA_2)):
        ball(c, (x, y, z), r, color, n=32)
    viento = temblor((2, 10), (17, 24), (27, 34), (37, 46), (51, 60), (64, 73), (78, 84), (88, 94), (97, 103),
                     (107, 116),
                     (120, 128), (132, 141))
    graba(c, GIRO, lambda f: (0, deg(4 * viento(f)), 0))


def hacer_casilla(escena, giro):
    """Panel de pie con la casilla enorme, el lápiz basculante y el visto ámbar. Solo está en `marca`."""
    ve = group("Panel a la vista", escena)
    visible(ve, tuple(ACCIONES["marca"]))
    g = group("Panel", ve)
    va = pista((1, 0.0), (3, -0.06), (8, 1.06), (10, 1.0))
    paso = resta(CASILLA_1, CASILLA_0)
    graba(g, "location", lambda f: (CASILLA_0[0] + va(f) * paso[0], CASILLA_0[1] + va(f) * paso[1], S))
    bota = pista((16, 0.0), (17, 0.11), (19, -0.07), (21, 0.0))
    graba(g, "scale", lambda f: (1 + bota(f) / 2, 1, 1 - bota(f)))
    cabecea = pista((1, -12.0), (3, -17.0), (8, 9.0), (10, 0.0), (16, 0.0), (17, -7.0), (19, 5.0), (21, 0.0))
    graba(g, GIRO, lambda f: (deg(cabecea(f)), 0, deg(giro)))
    for s in (-1, 1):
        box(g, (s * 0.42, 0.0, 0.035), (0.1, 0.44, 0.07), CARA, 0.02)
        box(g, (s * 0.42, 0.03, 0.16), (0.07, 0.07, 0.3), brass(LATON_2), 0.014)
    box(g, (0, 0, 0.81), (1.16, 0.1, 1.32), PIZARRA, 0.05)
    box(g, (0, -0.045, 1.35), (1.02, 0.03, 0.17), PIZARRA_2, 0.012)  # cabecera con renglones
    for x, largo in ((-0.18, 0.5), (0.3, 0.26)):
        box(g, (x, -0.062, 1.35), (largo, 0.016, 0.05), NIEBLA, 0.006)
    box(g, (0, -0.05, ALTO_C), (0.84, 0.03, 0.84), "#fdf9ee", 0.008)
    for s in (-1, 1):  # marco de latón de 0.9
        box(g, (0, -0.075, ALTO_C + s * 0.42), (0.92, 0.08, 0.075), brass(), 0.018)
        box(g, (s * 0.4195, -0.073, ALTO_C), (0.075, 0.076, 0.8), brass(), 0.018)
        for d in (-1, 1):
            ball(g, (s * 0.42, -0.117, ALTO_C + d * 0.42), 0.02, brass(rims), n=14)

    v = group("Visto", g)
    trazo = [(-0.27, -0.16, 0.0), (-0.07, -0.16, -0.2), (0.28, -0.16, 0.22)]
    line(v, trazo, 0.072, lit(AMBAR, 0.35), "Trazo ámbar")
    for p in trazo:
        ball(v, p, 0.0725, lit(AMBAR, 0.35), n=24)
    graba(v, "location", lambda f: (0, 0, ALTO_C + 1.15 * (1 - max(0, min(1, (f - 13) / 4)) ** 2)))
    talla = pista((12, HIDE), (14, 1.2), (16, 1.05), (17, 1.22), (19, 0.94), (21, 1.0))
    graba(v, "scale", lambda f: (talla(f),) * 3)

    x, z, largo = 0.6, 1.5, 0.74
    box(g, (x, -0.02, 1.4), (0.1, 0.07, 0.34), brass(LATON_2), 0.018)
    cyl(g, (x, -0.16, z), 0.03, 0.26, brass(rims), 0.008, FRONT, n=20)
    n = group("Lápiz", g, (x, -0.31, z))
    cyl(n, (0, 0, 0.05), 0.07, 0.11, LILA, 0.02, n=24)
    cyl(n, (0, 0, -0.03), 0.073, 0.06, brass(rims), 0.008, n=24)
    cyl(n, (0, 0, -0.28), 0.07, 0.44, TURQUESA, 0.008, n=6)
    cyl(n, (0, 0, -0.565), 0.012, 0.13, MARFIL, 0.003, n=24, top=0.064)
    cyl(n, (0, 0, -0.66), 0.006, 0.075, ink, 0.002, n=16, top=0.022)
    ball(n, (0, 0, -largo + 0.045), 0.011, ink, n=10)
    bascula = pista((1, 196.0), (3, 208.0), (7, 46.0), (9, 58.0), (12, 58.0), (13, 74.0), (14, 40.0), (18, 200.0),
                    (20, 184.0), (22, 188.0), (26, 188.0), (29, 196.0), (33, 188.0))
    graba(n, GIRO, lambda f: (0, deg(bascula(f)), 0))


def hacer_persona(escena, guion, nombre, ropa, ropa_2, piel, pelo, extra):
    """Persona que sigue su guion, de cabeza grande, con cuello, manos y zapatos."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, guion.talla)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.12, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.09, 0.46, CARA, 0.04, top=0.11)
        box(p, (0, -0.04, -0.435), (0.17, 0.28, 0.09), ink, 0.035)
        if guion.anda:
            graba(p, GIRO, lambda f, s=s: (deg(s * guion.pierna(f)), 0, 0))
    t = group("Tronco", c)
    pecho = group("Pecho", t)
    cyl(pecho, (0, 0, 0.21), 0.24, 0.5, ropa, 0.09, top=0.225)
    cyl(t, (0, 0, 0.44), 0.125, 0.07, ropa_2, 0.02)
    cyl(t, (0, 0, 0.48), 0.085, 0.09, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.105, ropa)
        cyl(b, (0, 0, -0.24), 0.076, 0.48, ropa, 0.02, top=0.1)
        cyl(b, (0, 0, -0.47), 0.084, 0.05, ropa_2, 0.012)
        ball(b, (0, 0, -BRAZO), 0.084, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.205), piel)
    ball(n, (0, 0.05, 0.18), (0.21, 0.176, 0.195), pelo)
    ball(n, (0, -0.195, 0.115), (0.03, 0.028, 0.032), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.155), (0.021, 0.013, 0.029), ink, n=14)
    extra(pecho, t, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return raiz, pecho


def aire_pregonero(pecho, t, n):
    """Cinturón, botones, sombrero con pluma y, a la espalda, la ventana marfil del navegador."""
    cyl(t, (0, 0, 0.0), 0.25, 0.07, NOGAL_2, 0.016)
    box(t, (0, -0.25, 0.0), (0.09, 0.025, 0.06), brass(), 0.008)
    for s in (-1, 1):
        for z in (0.12, 0.24, 0.35):
            ball(pecho, (s * 0.07, -0.232 + 0.02 * (z > 0.3), z), 0.02, brass(), n=12)
        line(t, [(s * 0.15, 0.22, 0.34), (s * 0.15, 0.05, 0.475), (s * 0.15, -0.17, 0.42), (s * 0.14, -0.248, 0.2)],
            0.018,
             NOGAL_2, soft=True)
    cyl(n, (0, 0.02, 0.27), 0.27, 0.03, AZUL_GRIS_2, 0.01, n=40)
    cyl(n, (0, 0.02, 0.35), 0.195, 0.15, AZUL_GRIS_2, 0.035, n=36, top=0.16)
    cyl(n, (0, 0.02, 0.305), 0.2, 0.04, brass(), 0.01, n=36)
    ball(n, (0.17, 0.08, 0.43), (0.035, 0.06, 0.13), CREMA, n=18)
    v = group("Ventana del navegador", t, (0, 0.285, 0.26))
    box(v, Z, (0.68, 0.05, 0.52), MARFIL, 0.022)
    box(v, (0, 0.02, 0.2), (0.62, 0.03, 0.08), AZUL_GRIS, 0.01)
    for i in range(3):
        ball(v, (0.25 - i * 0.06, 0.036, 0.2), 0.016, CREMA, n=12)
    box(v, (0.15, 0.018, -0.05), (0.26, 0.03, 0.3), AZUL_GRIS_2, 0.01)
    for i in range(3):
        box(v, (-0.16, 0.018, 0.07 - i * 0.1), (0.24, 0.03, 0.045), LAVANDA_2, 0.008)


def aire_desconocido(pecho, t, n):
    """Gabardina larga con cinturón y solapas, y sombrero de ala que le tapa los ojos."""
    cyl(t, (0, 0, -0.1), 0.285, 0.36, GABAN, 0.03, top=0.235)
    box(t, (0.02, -0.262, -0.1), (0.018, 0.03, 0.34), GABAN_2, 0.005, (deg(-8), 0, 0))
    cyl(t, (0, 0, 0.09), 0.252, 0.06, GABAN_2, 0.014)
    box(t, (0.05, -0.252, 0.09), (0.08, 0.025, 0.075), FIELTRO, 0.008)
    for s in (-1, 1):
        box(t, (s * 0.08, -0.222, 0.31), (0.1, 0.03, 0.19), GABAN_2, 0.012, (deg(4), deg(-20 * s), 0))
        box(t, (s * 0.1, -0.085, 0.485), (0.13, 0.05, 0.13), GABAN_2, 0.016, (deg(-10), 0, deg(38 * s)))
    cyl(n, (0, -0.01, 0.225), 0.315, 0.03, FIELTRO, 0.012, n=44)
    cyl(n, (0, 0.01, 0.33), 0.2, 0.2, FIELTRO, 0.04, n=36, top=0.165)
    cyl(n, (0, 0.01, 0.265), 0.206, 0.05, ink, 0.01, n=36)


def aire_empleado(pecho, t, n):
    """Corbata, cinturón y visera."""
    box(t, (0, -0.236, 0.22), (0.05, 0.03, 0.3), AZUL_GRIS_2, 0.01)
    cyl(t, (0, 0, 0.0), 0.246, 0.05, NOGAL, 0.012)
    cyl(n, (0, 0.01, 0.25), 0.214, 0.045, AZUL_GRIS_2, 0.012, n=36)
    box(n, (0, -0.24, 0.245), (0.28, 0.16, 0.022), AZUL_GRIS_2, 0.01, (deg(8), 0, 0))


def aire_paseante(color, mono):
    """Bufanda, cinturón y, si lo lleva, moño."""
    def extra(pecho, t, n):
        ring(t, (0, 0, 0.47), 0.125, 0.032, color)
        cyl(t, (0, 0, 0.0), 0.246, 0.05, CARA, 0.012)
        if mono:
            ball(n, (0, 0.16, 0.34), 0.085, mono, n=20)
    return extra


def hacer_bocina(escena):
    """La bocina: cono de latón de 0.9 con boquilla, aros y campana de fondo oscuro. Late al sonar."""
    g = group("Bocina", escena)
    ring(g, (0, 0, -0.012), 0.045, 0.016, brass(rims))
    cyl(g, (0, 0, -0.27), 0.095, 0.5, brass(), 0.006, n=48, top=0.034)
    cyl(g, (0, 0, -0.6), 0.16, 0.18, brass(), 0.004, n=56, top=0.093)
    cyl(g, (0, 0, -0.785), R_B - 0.01, 0.21, brass(), 0.004, n=64, top=0.157)
    for z, r in ((-0.1, 0.055), (-0.34, 0.104), (-0.515, 0.106), (-0.69, 0.167)):
        ring(g, (0, 0, z), r, 0.014, brass(rims))
    cyl(g, (0, 0, -LARGO_B + 0.007), R_B - 0.018, 0.012, brass("#8a5522"), 0.003, n=64)
    cyl(g, (0, 0, -LARGO_B - 0.001), R_B - 0.09, 0.012, "#4a2c12", 0.003, n=48)
    ring(g, (0, 0, -LARGO_B + 0.012), R_B - 0.004, 0.022, brass())
    graba(g, "location", boquilla)
    graba(g, GIRO, lambda f: apunta(direccion(f)))
    late = {a + d: v for d, v in ((1, 1.05), (0, 1.16)) for _, a, _, _, _ in VUELOS}
    graba(g, "scale", lambda f: (late.get(f, 1.0), late.get(f, 1.0), 1))


def hacer_aros(escena):
    for i in range(3):
        g = group("Aro de voz", escena)
        ring(g, Z, R_ARO, 0.03, lit(amber, 0.9))
        ring(g, Z, R_ARO - 0.07, 0.012, lit(CREMA, 0.6))
        graba(g, "location", lambda f, i=i: aro_de_voz(i, f)[0])
        graba(g, GIRO, lambda f, i=i: aro_de_voz(i, f)[1])
        graba(g, "scale", lambda f, i=i: (aro_de_voz(i, f)[2],) * 3)


def hacer_pergamino(escena):
    """Pergamino coral: dos rodillos que se separan y la hoja que se abre entre ellos."""
    g = group("Pergamino", escena)
    hoja = group("Hoja del pergamino", g)
    box(hoja, (0, 0, 0), (1.0, 0.014, ALTO_P - 0.06), CORAL, 0.004)
    for i in range(4):
        largo = 0.56 - 0.13 * (i % 2)
        box(hoja, ((largo - 0.66) / 2, -0.008, 0.18 - i * 0.115), (largo, 0.01, 0.036), CREMA, 0.003)
    box(hoja, (0.32, -0.008, -0.1), (0.14, 0.01, 0.2), CORAL_2, 0.003)
    graba(hoja, "scale", lambda f: (DESPLIEGA(f), 1, 1))
    for s in (-1, 1):
        r = group("Rodillo", g)
        cyl(r, Z, 0.062, ALTO_P - 0.04, CORAL, 0.01, n=32)
        for d in (-1, 1):
            cyl(r, (0, 0, d * (ALTO_P / 2)), 0.036, 0.07, CORAL_2, 0.012, n=24)
        graba(r, "location", lambda f, s=s: (s * DESPLIEGA(f) / 2, 0, 0))
        graba(r, GIRO, lambda f, s=s: (0, 0, s * 9 * (DESPLIEGA(f) - 0.13)))
    lazo = group("Lazo", g)
    for z in (-0.02, 0.05):
        box(lazo, (0, 0, z), (0.268, 0.136, 0.03), CREMA, 0.012)
    visible(lazo, (1, 121))
    graba(g, "location", rollo)
    graba(g, GIRO, lambda f: tuple(deg(v) for v in giro_rollo(f)))


def hacer_flechas(escena):
    """Tres flechas de camino en platos giratorios del suelo. Se apartan en `marca`, donde está el panel."""
    ve = group("Flechas a la vista", escena)
    visible(ve, (35, FIN))
    contorno = [(-0.34, -0.085), (0.04, -0.085), (0.04, -0.215), (0.38, 0.0), (0.04, 0.215), (0.04, 0.085), (-0.34,
        0.085)]
    for i, (x, y) in enumerate(FLECHAS):
        cyl(ve, (x, y, S + 0.014), R_DISCO, 0.028, CREMA, 0.008, n=72)
        ring(ve, (x, y, S + 0.026), R_DISCO - 0.012, 0.012, brass())
        g = group("Flecha de camino", ve, (x, y, S + 0.06))
        chapa(g, contorno, 0.055, TURQUESA, nombre="Flecha")
        cyl(g, (-0.06, 0, 0.032), 0.045, 0.02, brass(), 0.006, n=24)
        antes, despues = rumbo_flecha(i, False), rumbo_flecha(i, True)
        a = 130 + 2 * i
        giros = dict(valores_gesto(a, a + 6, antes, despues, 0.18, 0.14))
        alza = pista((a, 0.0), (a + 2, 0.02), (a + 4, 0.14), (a + 6, 0.0))
        graba(g, GIRO, lambda f, v=giros, a=a, p=antes, q=despues: (0, 0, deg(p if f < a else v.get(f, q))))
        graba(g, "location", lambda f, v=alza, x=x, y=y: (x, y, S + 0.06 + v(f)))


# Montaje -----------------------------------------------------------------------------------------------


def hacer_gente(escena):
    _, pecho = hacer_persona(escena, PREGONERO, "Pregonero", AZUL_GRIS, CREMA, PIEL_1, CASTANO, aire_pregonero)
    aire = pista((1, 1.0), (23, 1.0), (26, 0.96), (30, 1.14), (33, 1.05), (35, 1.05), (36, 1.13), (38, 0.97), (47, 1.0),
                 (50, 1.12), (53, 0.97), (60, 1.0), (63, 1.12), (66, 0.97), (74, 1.0), (94, 1.0), (96, 1.12),
                 (98, 0.97),
                 (102, 1.0))
    graba(pecho, "scale", lambda f: (aire(f), aire(f), 1))
    hacer_persona(escena, DESCONOCIDO, "Desconocido", GABAN, GABAN_2, PIEL_3, PELO, aire_desconocido)
    hacer_persona(escena, EMPLEADO, "Empleado", CREMA, AZUL_GRIS, PIEL_2, PELO, aire_empleado)
    ropas = ((LILA, CREMA, PIEL_2, PELO, None), (CREMA, LILA, PIEL_3, CASTANO, CASTANO), (AZUL_GRIS, CREMA, PIEL_1,
        PELO, None))
    for guion, (ropa, ropa_2, piel, pelo, mono), a in zip(FIGURANTES, ropas, (85, 86, 88)):
        raiz, _ = hacer_persona(escena, guion, "Figurante", ropa, ropa_2, piel, pelo, aire_paseante(ropa_2, mono))
        brota(raiz, a, a + 5)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_plaza(escena)
    calle = hacer_calle(escena)
    hacer_kiosco(calle)
    hacer_verja(escena)
    hacer_torre(escena)
    hacer_arbol(escena)
    hacer_guia(escena)
    hacer_mostrador(escena)
    hacer_flechas(escena)
    hacer_gente(escena)
    hacer_bocina(escena)
    hacer_aros(escena)
    hacer_pergamino(escena)
    hacer_casilla(escena, cfg.get("angle", CAMERA[2]) - ESC)
    return dict(ACCIONES)
