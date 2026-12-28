"""El termómetro y el soplete: calentar el bulbo para que marque más no es tener fiebre.

Un termómetro gigante de líquido violeta, de pie en un soporte de latón con tres marcas anchas (una, dos y tres
cuentas: baja, media y alta), delante de una pared rosa empolvado con una balda de tarros y una planta.
Un cursor de latón rodea el tubo y sube y baja con el líquido. No hay letras ni cifras.

- `fuerza`: el compañero acerca un soplete al bulbo; el líquido trepa a tirones de la marca baja a la media, el tubo se
  dobla hacia un lado y salta un aspa coral.
- `mide`: (corte: líquido en la media) la persona de la Unidad de Seguridad le quita el soplete, que cae y sale rodando;
  el líquido vuelve a la marca baja y un anillo menta baja por el tubo hasta ella.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  fuerza  1 el compañero, quieto; anda hasta el bulbo y levanta el soplete                       reposo 12-13
         14 llama encendida: tres tirones del líquido, de la baja a la media; todo vibra         reposo 25-26
         27 el tubo se dobla (tope en 32), salta el aspa coral (30) y él da un paso atrás        reposo 36-38
  mide   39 llega la persona de la Unidad; él se vuelve y ella agarra el soplete                 reposo 49-50
         51 tirón: el soplete vuela, cae (56) y rueda; el líquido baja a la marca baja           reposo 60-61
         62 el anillo menta cae por el tubo hasta la marca (golpe en 65); ella lo señala         reposo 69-70

La escena está girada `ESC` grados: la cámara ve la pared casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import cae, sacude, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (5.8, 1.6, -28, 13)
ACCIONES = dict(fuerza=[1, 38], mide=[39, 70])
# Andando con el soplete, el tubo doblado de más, el paso atrás, el tirón, el soplete en el aire y el anillo en lo alto.
EXTREMOS = [6, 31, 34, 52, 54, 63]
# El compañero, junto al bulbo; el aspa, salida; el anillo, en su marca.
LATE_ANCHORS = {"persona": 12, "fuerza": 32, "mide": 67}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "bulbo": (0.694, -0.5234, 1.06),  # frente del bulbo (siempre)
    "baja": (1.717, 0.2315, 1.74),  # placa de la marca baja, a la derecha (siempre)
    "media": (1.717, 0.2315, 2.29),  # placa de la marca media (siempre)
    "alta": (1.717, 0.2315, 2.84),  # placa de la marca alta (siempre)
    "persona": (-0.8212, 0.1959, 1.9931),  # la cabeza del compañero, junto al bulbo (12-27 y 39-42)
    "fuerza": (-0.08, -0.0728, 2.86),  # el aspa coral (30-38)
    "mide": (0.5144, -0.4168, 1.85),  # el anillo menta, en la marca baja (67-70)
    "foco": (0.5142, -0.0045, 2.14),  # el tubo, un poco a la izquierda
}

S = 0.36  # suelo: la alfombra, sobre la tapa de la peana
RADIO = 2.65  # la peana de siempre (3.1) no cabe en un encuadre de 5.8
FIN = ACCIONES["mide"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -14  # giro de la escena en el mundo
GIRO = CAMERA[2] - ESC

ROSA, ROSA_2, ROSA_3 = "#d9a7a0", "#e8c3bb", "#b98078"
VIOLETA, VIOLETA_2, VIOLETA_3 = "#7a62c9", "#a794e6", "#56429c"
VIDRIO, HUECO = "#dcecf5", "#9fbccd"
MADERA, MADERA_2 = "#c99f68", "#a87a47"
MARFIL, CREMA = "#f7efdc", "#efe3cb"
MARINO, BOTELLA = "#27406f", "#2f6b4f"
PETROLEO = "#2c6474"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#8d5a86"

# Termómetro: alturas medidas desde el suelo.
TX, TY = 0.8, 0.12
BULBO, R_BULBO = 0.7, 0.46
PIE_TUBO, ALTO_TUBO, TRAMOS = 1.08, 1.74, 10
ANCHO, FONDO, R_LIQUIDO = 0.62, 0.15, 0.1  # el tubo es una tablilla de vidrio con su canal
BAJA, MEDIA, ALTA = 1.38, 1.93, 2.48
MARCA_Y, MARCA_L = 0.6, 2.1
ASPA = (TX - 0.86, TY - 0.15, 2.5)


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


def limites(ob, campo, reposo):
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


# El guion --------------------------------------------------------------------------------------------

# Altura del líquido, inclinación del tubo en lo alto y temblor de todo el aparato.
NIVEL = pista((1, BAJA), (15, BAJA), (17, BAJA + 0.25), (18, BAJA + 0.19), (19, BAJA + 0.19), (21, BAJA + 0.44),
              (22, BAJA + 0.38), (23, BAJA + 0.38), (25, MEDIA), (52, MEDIA), (56, BAJA - 0.11), (58, BAJA + 0.05),
              (60, BAJA), (70, BAJA))
DOBLA = pista((1, 0.0), (26, 0.0), (28, -5.0), (31, 40.0), (33, 29.0), (35, 34.0), (36, 33.0), (38, 33.0), (39, 0.0),
              (51, 0.0), (53, -7.0), (56, 5.0), (58, -2.0), (60, 0.0), (70, 0.0))


def eje(f):
    """El tubo en la pose `f`: [(x, z, giro)] en las juntas de sus tramos. Se curva más cuanto más arriba."""
    x, z, salida = 0.0, PIE_TUBO, []
    paso = ALTO_TUBO / TRAMOS
    for i in range(TRAMOS + 1):
        giro = DOBLA(f) * (i / TRAMOS) ** 1.2
        salida.append((x, z, giro))
        x, z = x + paso * sin(deg(giro)), z + paso * cos(deg(giro))
    return salida


def llena(parte):
    """Escala de un tramo de líquido según la parte que ocupa."""
    return (1, 1, min(1, parte)) if parte > 0.01 else (HIDE,) * 3


def en_tubo(alto, f):
    """(x, z, giro) del punto del tubo que está a esa altura cuando está recto."""
    juntas = eje(f)
    i = min(TRAMOS, max(0, int((alto - PIE_TUBO) / ALTO_TUBO * TRAMOS + 1e-6)))
    x, z, giro = juntas[i]
    resto = alto - PIE_TUBO - i * ALTO_TUBO / TRAMOS
    return x + resto * sin(deg(giro)), z + resto * cos(deg(giro)), giro


# El compañero: empieza lejos y acaba al lado del bulbo. La persona de la Unidad llega por la izquierda.
LEJOS, CERCA, ATRAS = (-1.8, -0.6), (-1.09, 0.0), (-1.34, 0.0)
FUERA, JUNTO = (-2.0, -1.25), (-1.98, -0.42)
FUEGO = (-0.46, -0.02, S + BULBO + 0.04)  # sitio del soplete cuando la llama toca el bulbo
CRUZADO = (-1.1, -0.4, 1.14)
VUELO, RUEDA = (52, 56), (56, 60)
CAE, PARA = (-0.75, -1.72, S + 0.19), (0.62, -1.86, S + 0.19)


def soplete(f):
    """(sitio, giro en grados) del soplete. Su eje es x y la boquilla mira a +x."""
    if f <= 13:
        lleva, t = COMPA.a_la_escena((0.04, -0.4, 0.05), f), suave(max(0, (f - 6) / 6)) if f < 12 else 1
        return mezcla(lleva, FUEGO, t), (0, 35 * (1 - t), (COMPA.rumbo(f)[2] - 40) * (1 - t))
    if f <= 38:
        tiembla = 0.018 * sin(2.4 * f) if 14 < f < 25 else 0
        return suma(FUEGO, (_RETIRA(f) + tiembla, 0, _CAIDO(f))), (0, _BAJA(f), 0)
    if f <= VUELO[0]:
        return _TRASPASO(f), (0, 0, 0)
    if f <= VUELO[1]:
        t = (f - VUELO[0]) / (VUELO[1] - VUELO[0])
        return dict(valores_lanza(*VUELO, _TRASPASO(VUELO[0]), CAE, 0.55))[f], (0, -360 * t, -90 * suave(t))
    t = min(1, (f - RUEDA[0]) / (RUEDA[1] - RUEDA[0]))
    t = 1 - (1 - t) ** 2
    return mezcla(CAE, PARA, t), (-450 * t, 0, -90)


_RETIRA = pista((1, 0.0), (26, 0.0), (28, 0.05), (32, -0.42), (34, -0.37), (38, -0.37))
_CAIDO = pista((1, 0.0), (27, 0.0), (32, -0.1), (38, -0.1))
_BAJA = pista((1, 0.0), (27, 0.0), (32, 26.0), (34, 20.0), (38, 20.0))
_TRASPASO = pista((39, FUEGO), (42, FUEGO), (47, CRUZADO), (50, CRUZADO), (51, suma(CRUZADO, (0.12, 0, -0.03))),
                  (52, suma(CRUZADO, (-0.32, -0.1, 0.16))))


def en_soplete(p):
    return lambda f: suma(rota(p, soplete(f)[1]), soplete(f)[0])


def suelta(p, ultima):
    """Punto agarrado del soplete hasta la pose `ultima`; después, la mano se queda donde lo soltó."""
    return lambda f: suma(rota(p(f), soplete(min(f, ultima))[1]), soplete(min(f, ultima))[0])


# Agarres del compañero (al volverse, las manos corren hacia la boquilla) y de quien se lo quita, por la culata.
AGARRE_I = suelta(pista((1, (-0.16, -0.17, -0.02)), (42, (-0.16, -0.17, -0.02)), (46, (-0.02, 0.1, 0.13))), 51)
AGARRE_D = suelta(pista((1, (-0.19, 0.15, 0.05)), (42, (-0.19, 0.15, 0.05)), (46, (0.21, 0.1, 0.02))), 51)
QUITA_I = suelta(pista((1, (-0.3, -0.14, -0.04))), 52)
QUITA_D = suelta(pista((1, (-0.32, 0.12, 0.06))), 52)

COMPA = Papel(
    1.24,
    cuerpo=((1, LEJOS), (3, LEJOS), (11, CERCA), (28, CERCA), (33, ATRAS), (38, ATRAS), (39, CERCA), (42, CERCA),
            (46, (-1.08, 0.06)), (51, (-1.08, 0.06)), (54, (-0.86, 0.12)), (70, (-0.86, 0.12))),
    rumbo=((1, 32), (3, 32), (6, 122), (9, 122), (12, 88), (28, 88), (33, 70), (38, 70), (39, 88), (42, 88), (46, 8),
           (51, 8), (54, -18), (60, -18), (64, 24), (70, 24)),
    baja=((1, 0.0), (2, 0.03), (4, 0.0), (13, 0.0), (16, 0.06), (24, 0.06), (25, 0.03), (26, 0.03), (28, 0.0),
          (30, 0.08), (33, 0.0), (51, 0.0), (53, 0.07), (56, 0.0), (70, 0.0)),
    tronco=((1, Z), (4, (8, 0, 0)), (9, (8, 0, 0)), (12, (12, 0, 0)), (13, (12, 0, 0)), (16, (16, 0, 0)),
            (25, (16, 0, 0)), (28, (12, 0, 0)), (31, (-9, 0, 0)), (34, (-3, 0, 0)), (38, (-3, 0, 0)),
            (39, (16, 0, 0)), (42, (16, 0, 0)), (46, (4, 0, 0)), (51, (4, 0, 0)), (53, (-14, 0, 10)),
            (56, (2, 0, 0)), (60, Z), (70, Z)),
    cabeza=((1, (0, 0, 0)), (5, (4, 0, 0)), (12, (8, 0, -8)), (15, (8, 0, -8)), (24, (-22, 0, -14)),
            (26, (-22, 0, -14)), (31, (-30, 0, 0)), (35, (-24, 8, 0)), (38, (-24, 8, 0)), (39, (4, 0, -14)),
            (41, (4, 0, -14)), (44, (0, 0, -50)), (50, (0, 0, -50)), (53, (-10, 0, -20)), (56, (14, 0, 20)),
            (60, (14, 0, 20)), (64, (-4, 8, 40)), (66, (6, 8, 40)), (68, (-2, 8, 40)), (70, (-2, 8, 40))),
    anda=((3, 11), (28, 33), (51, 54)),
    manos={
        -1: ((1, "e", AGARRE_I), (51, "e", AGARRE_I), (54, "c", (-0.5, -0.3, 0.42)), (58, "c", CAIDA[-1]),
             (70, "c", CAIDA[-1])),
        1: ((1, "e", AGARRE_D), (51, "e", AGARRE_D), (54, "c", (0.52, -0.3, 0.5)), (59, "c", (0.46, -0.3, 0.5)),
            (63, "c", (0.23, 0.0, 0.8)), (64, "c", (0.25, 0.02, 0.86)), (65, "c", (0.23, 0.0, 0.78)),
            (66, "c", (0.25, 0.02, 0.86)), (67, "c", (0.23, 0.0, 0.8)), (70, "c", (0.23, 0.0, 0.8))),
    },
)

UNIDAD = Papel(
    1.27,
    cuerpo=((39, FUERA), (40, FUERA), (45, JUNTO), (50, JUNTO), (52, (-2.05, -0.42)), (56, (-1.98, -0.42)),
            (70, (-1.98, -0.42))),
    rumbo=((39, 165), (40, 165), (43, 150), (47, 82), (51, 82), (53, 40), (56, 40), (60, 70), (62, 70), (66, 34),
           (70, 34)),
    baja=((39, 0.0), (50, 0.0), (51, 0.05), (53, 0.0), (62, 0.0), (64, 0.07), (66, 0.0), (70, 0.0)),
    tronco=((39, Z), (43, Z), (47, (20, 0, 0)), (50, (20, 0, 0)), (51, (24, 0, 0)), (53, (-12, 0, 14)), (57, Z),
            (70, Z)),
    cabeza=((39, Z), (43, Z), (47, (-10, 0, 0)), (51, (-10, 0, 0)), (54, (14, 0, 10)), (60, (14, 0, 30)),
            (64, (-10, 0, 14)), (67, (-4, 0, 10)), (70, (-4, 0, 10))),
    anda=((40, 45),),
    manos={
        -1: ((39, "c", CAIDA[-1]), (44, "c", CAIDA[-1]), (47, "e", QUITA_I), (52, "e", QUITA_I),
             (55, "c", (-0.42, -0.34, 0.2)), (59, "c", CAIDA[-1]), (70, "c", CAIDA[-1])),
        1: ((39, "c", CAIDA[1]), (44, "c", CAIDA[1]), (47, "e", QUITA_D), (52, "e", QUITA_D),
            (55, "c", (0.45, -0.36, 0.4)), (60, "c", CAIDA[1]), (62, "c", CAIDA[1]), (65, "c", (0.38, -0.32, 0.62)),
            (67, "c", (0.38, -0.32, 0.55)), (70, "c", (0.38, -0.32, 0.55))),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    marca = {n: (TX + MARCA_L / 2 - 0.24, TY + MARCA_Y - 0.08, S + z) for n, z in
             (("baja", BAJA), ("media", MEDIA), ("alta", ALTA))}
    escena = dict(
        bulbo=(TX, TY - R_BULBO, S + BULBO),
        **marca,
        persona=COMPA.a_la_escena((0, -0.02, 0.86), 12),
        fuerza=(ASPA[0], ASPA[1] - 0.06, S + ASPA[2]),
        mide=(TX - 0.2, TY - 0.4, S + BAJA + 0.11),
        foco=(TX - 0.3, TY, S + 1.78),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pared(escena):
    """Pared rosa con cuarterones, rodapié y cornisa. Devuelve los tarros de la balda, que saltan con los golpes."""
    y = 1.34
    box(escena, (0, y + 0.1, S + 1.52), (4.1, 0.2, 3.04), ROSA, 0.03)
    for x, w in ((-1.0, 1.86), (1.0, 1.86)):
        for dx in (-w / 2, w / 2):
            box(escena, (x + dx, y - 0.01, S + 1.6), (0.04, 0.03, 2.56), ROSA_2, 0.012)
        for z in (0.34, 2.88):
            box(escena, (x, y - 0.01, S + z), (w + 0.04, 0.03, 0.04), ROSA_2, 0.012)
    box(escena, (0, y - 0.03, S + 0.11), (4.12, 0.08, 0.22), ROSA_3, 0.022)
    box(escena, (0, y + 0.06, S + 3.05), (4.18, 0.36, 0.1), MARFIL, 0.03)
    box(escena, (0, y + 0.02, S + 2.97), (4.12, 0.28, 0.06), ROSA_2, 0.02)
    # Balda con tres tarros.
    bx, bz = -1.22, S + 2.06
    box(escena, (bx, y - 0.17, bz), (1.3, 0.34, 0.06), MADERA, 0.018)
    for s in (-1, 1):
        box(escena, (bx + s * 0.48, y - 0.06, bz - 0.11), (0.05, 0.12, 0.17), MADERA_2, 0.015)
    tarros = []
    for x, r, h, color in ((-0.42, 0.13, 0.34, PETROLEO), (-0.06, 0.15, 0.24, CREMA), (0.34, 0.12, 0.44, BARRO)):
        t = group("Tarro", escena, (bx + x, y - 0.18, bz + 0.032))
        cyl(t, (0, 0, h / 2), r, h, color, 0.035, n=36)
        cyl(t, (0, 0, h * 0.5), r + 0.004, h * 0.36, MARFIL, 0.006, n=36)
        cyl(t, (0, 0, h + 0.025), r * 0.92, 0.055, MADERA_2, 0.016, n=36)
        ball(t, (0, 0, h + 0.075), 0.035, brass(), n=14)
        tarros.append(t)
    return tarros


def hacer_termometro(escena):
    """El soporte (base, cuna, dos varas y tres marcas con sus cuentas), el bulbo y el tubo por tramos."""
    g = group("Termómetro", escena, (TX, TY, S))
    cyl(g, (0, 0.06, 0.05), 0.92, 0.1, brass(), 0.03, n=80)
    cyl(g, (0, 0.06, 0.13), 0.82, 0.07, PORCELANA, 0.025, n=80)
    cyl(g, (0, 0, 0.23), 0.24, 0.16, brass(), 0.03, n=56, top=0.33)
    ring(g, (0, 0, 0.33), 0.335, 0.032, brass())
    for s in (-1, 1):
        cyl(g, (s * 0.42, MARCA_Y + 0.06, 1.47), 0.042, 2.66, brass(), 0.012, n=24)
        cyl(g, (s * 0.42, MARCA_Y + 0.06, 0.19), 0.075, 0.06, brass(rims), 0.015, n=24)
        ball(g, (s * 0.42, MARCA_Y + 0.06, 2.83), 0.065, brass(), n=20)
    box(g, (0, MARCA_Y + 0.06, 2.74), (1.0, 0.07, 0.09), brass(), 0.025)
    for i, z in enumerate((BAJA, MEDIA, ALTA)):
        box(g, (0, MARCA_Y, z), (MARCA_L, 0.07, 0.24), brass(), 0.03)
        box(g, (0, MARCA_Y - 0.035, z), (MARCA_L - 0.06, 0.04, 0.18), (CELESTE, NIEBLA, PORCELANA)[i], 0.016)
        for s in (-1, 1):
            for k in range(i + 1):
                x = s * (MARCA_L / 2 - 0.12 - k * 0.13)
                ball(g, (x, MARCA_Y - 0.06, z), (0.05, 0.03, 0.05), VIOLETA_3, n=16)
        if i < 2:  # rayas intermedias
            for k in (1, 2):
                box(g, (0, MARCA_Y + 0.02, z + k * 0.187), (0.98, 0.04, 0.035), brass(rims), 0.012)

    b = group("Bulbo", g, (0, 0, BULBO))
    ball(b, Z, R_BULBO, VIOLETA, n=48)
    ball(b, (-0.19, -0.325, 0.17), (0.09, 0.05, 0.12), PORCELANA, n=20)
    caliente = group("Bulbo caliente", b)
    ball(caliente, (0, 0, 0), R_BULBO + 0.006, lit(VIOLETA_2, 0.35), n=48)
    cyl(g, (0, 0, BULBO + R_BULBO - 0.05), 0.2, 0.12, brass(), 0.03, n=48, top=0.26)
    box(g, (0, 0, PIE_TUBO + 0.01), (ANCHO + 0.12, FONDO + 0.12, 0.14), brass(), 0.035)

    paso = ALTO_TUBO / TRAMOS
    for i in range(TRAMOS):
        t = group("Tramo", g)
        m = 0.004 * (i % 2)  # un pelo más estrecho uno de cada dos: se solapan sin enrasar
        box(t, (0, 0, paso / 2), (ANCHO - m, FONDO - m, paso + 0.03), VIDRIO, 0.004)
        for s in (-1, 1):
            box(t, (s * (ANCHO / 2 - 0.018), -0.006, paso / 2), (0.045 - m, FONDO + 0.02 - m, paso + 0.034), CELESTE,
                0.004)
            largo = 0.13 if i % 2 else 0.08
            box(t, (s * (ANCHO / 2 - 0.05 - largo / 2), -FONDO / 2 - 0.004, 0), (largo, 0.02, 0.022), CARA, 0.005)
        cyl(t, (0, -FONDO / 2, paso / 2), R_LIQUIDO - 0.012, paso + 0.006, HUECO, 0.002, n=32)
        lleno = group("Líquido", t)
        cyl(lleno, (0, -FONDO / 2 - 0.004, paso / 2), R_LIQUIDO, paso + 0.012, lit(VIOLETA, 0.25), 0.002, n=32)
        graba(t, "location", lambda f, i=i: (eje(f)[i][0], 0, eje(f)[i][1]))
        graba_giro(t, lambda f, i=i: (0, eje(f)[i][2], 0))
        graba(lleno, "scale", lambda f, z=PIE_TUBO + i * paso: llena((NIVEL(f) - z) / paso))
    p = group("Remate", g)
    box(p, (0, 0, 0.03), (ANCHO + 0.1, FONDO + 0.1, 0.14), brass(), 0.035)
    ring(p, (0, 0, 0.19), 0.1, 0.028, brass(), rot=FRONT)
    graba(p, "location", lambda f: (eje(f)[-1][0], 0, eje(f)[-1][1]))
    graba_giro(p, lambda f: (0, eje(f)[-1][2], 0))

    # El cursor abraza el tubo a la altura del líquido y señala las marcas a los dos lados.
    c = group("Cursor", g)
    for s in (-1, 1):
        box(c, (0, s * (FONDO / 2 + 0.13), 0), (ANCHO + 0.16, 0.045, 0.065), brass(), 0.016)
        box(c, (s * (ANCHO / 2 + 0.06), 0, 0), (0.05, FONDO + 0.29, 0.065), brass(), 0.016)
        cyl(c, (s * (ANCHO / 2 + 0.17), 0, 0), 0.15, 0.11, VIOLETA_3, 0.02, (pi / 2, 0, pi if s < 0 else 0), n=3)
    graba(c, "location", lambda f: (en_tubo(NIVEL(f), f)[0], 0, en_tubo(NIVEL(f), f)[1]))
    graba_giro(c, lambda f: (0, en_tubo(NIVEL(f), f)[2], 0))
    return g, b, caliente


def hacer_soplete(escena):
    """Soplete de cocina grande: bombona con dos aros de goma, válvula, gatillo, boquilla y dos llamas que se turnan."""
    g = group("Soplete", escena)
    tumba = (0, pi / 2, 0)
    cyl(g, (-0.1, 0, 0), 0.155, 0.44, PETROLEO, 0.05, tumba, n=40)
    cyl(g, (-0.1, 0, 0), 0.159, 0.16, MARFIL, 0.008, tumba, n=40)
    for x in (-0.25, 0.07):
        cyl(g, (x, 0, 0), 0.19, 0.06, CARA, 0.022, tumba, n=40)
    cyl(g, (-0.34, 0, 0), 0.075, 0.08, brass(), 0.02, tumba, n=24)
    cyl(g, (0.22, 0, 0), 0.12, 0.16, brass(), 0.03, tumba, n=32, top=0.07)
    box(g, (0.2, 0, -0.12), (0.07, 0.06, 0.12), CARA, 0.02, (0, deg(-18), 0))
    cyl(g, (0.36, 0, 0), 0.058, 0.18, brass(rims), 0.012, tumba, n=28)
    cyl(g, (0.47, 0, 0), 0.075, 0.12, brass(rims), 0.014, tumba, n=32, top=0.098)
    cyl(g, (0.53, 0, 0), 0.07, 0.008, ink, 0.002, tumba, n=28)
    llamas = []
    for largo, ancho in ((0.33, 0.105), (0.25, 0.125)):
        ll = group("Llama", g, (0.52, 0, 0))
        cyl(ll, (largo / 2, 0, 0), ancho, largo, lit(amber, 1.5), 0.01, tumba, n=28, top=0.022)
        ball(ll, (0.02, 0, 0), (0.05, ancho, ancho), lit(amber, 1.5), n=20)
        for a in (90, 210, 330):  # lenguas azules junto a la boquilla
            y, z = gira((ancho * 0.72, 0), a)
            ball(ll, (0.07, y, z), (0.11, 0.04, 0.04), lit(co, 1.2), n=14)
        llamas.append(ll)
    graba(g, "location", lambda f: soplete(f)[0])
    graba_giro(g, lambda f: soplete(f)[1])
    encendido = [f for f in range(1, FIN + 1) if 14 <= f <= 27 or 39 <= f <= 42]
    for i, ll in enumerate(llamas):
        visible(ll, *[(f, f) for f in encendido if f % 2 == i])
    return g


def hacer_aspa(escena, giro):
    """Disco coral con aspa clara, de cara a la cámara."""
    ve = group("Aspa a la vista", escena, (ASPA[0], ASPA[1], S + ASPA[2]), (0, 0, deg(giro)))
    g = group("Aspa", ve)
    cyl(g, Z, 0.4, 0.1, lit(coral, 0.7), 0.03, FRONT, n=64)
    ring(g, (0, -0.05, 0), 0.34, 0.018, PORCELANA, rot=FRONT)
    for a in (45, -45):
        box(g, (0, -0.06, 0), (0.46, 0.05, 0.105), PORCELANA, 0.022, (0, deg(a), 0))
    talla = pista((1, 0.2), (29, 0.2), (32, 1.18), (34, 0.94), (36, 1.0), (70, 1.0))
    graba(g, "scale", lambda f: (talla(f),) * 3)
    vuelta = pista((1, -90.0), (29, -90.0), (32, 10.0), (34, -4.0), (36, 0.0), (70, 0.0))
    graba_giro(g, lambda f: (0, vuelta(f), 0))
    visible(ve, (30, 38))


def hacer_anillo(escena):
    """El anillo menta que baja por el tubo y se queda en la marca baja."""
    ve = group("Anillo a la vista", escena, (TX, TY, S))
    g = group("Anillo", ve, (0, 0, BAJA + 0.05))
    ring(g, (0, 0, 0.062), 0.44, 0.062, lit(mint, 0.8))
    for a in range(0, 360, 60):
        x, y = gira((0.44, 0), a + 30)
        ball(g, (x, y, 0.062), 0.082, PORCELANA, n=16)
    limites(g, "scale", (1, 1, 1))
    limites(g, "location", (0, 0, BAJA + 0.05))
    cae(g, 62, 67, (0, 0, 2.92), (0, 0, BAJA + 0.05))
    visible(ve, (62, 70))


def hacer_planta(escena):
    """Maceta con una planta de hojas anchas. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (2.12, 0.62, S))
    cyl(m, (0, 0, 0.17), 0.16, 0.34, BARRO, 0.03, top=0.215)
    ring(m, (0, 0, 0.33), 0.21, 0.024, BARRO)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, alto) in enumerate(((0, 5, 1.1), (80, 17, 0.86), (160, 15, 0.95), (235, 18, 0.72),
                                            (300, 20, 0.8), (40, 30, 0.5), (200, 30, 0.48))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def aire_compa(t, n):
    """Cuello de la camisa, puños y canalé del jersey, y flequillo."""
    ring(t, (0, 0, 0.415), 0.105, 0.028, MARFIL)
    cyl(t, (0, 0, 0.03), 0.218, 0.06, "#275a42", 0.018)
    for x in (-0.07, 0.0, 0.07):
        box(t, (x, -0.2, 0.2), (0.018, 0.024, 0.28), "#275a42", 0.006, (deg(5), 0, 0))
    ball(n, (0.03, -0.11, 0.3), (0.13, 0.08, 0.06), "#332435", n=18)


def aire_unidad(t, n):
    """Solapas, botones de latón, pañuelo menta y flequillo de lado."""
    ring(t, (0, 0, 0.42), 0.1, 0.034, mint)
    box(t, (0.03, -0.19, 0.37), (0.09, 0.05, 0.12), mint, 0.018, (deg(8), 0, deg(-12)))
    for s in (-1, 1):
        box(t, (s * 0.062, -0.196, 0.26), (0.07, 0.024, 0.2), "#1d3259", 0.01, (deg(5), deg(-14 * s), 0))
    for z in (0.06, 0.14):
        ball(t, (0.02, -0.219, z), (0.02, 0.012, 0.02), brass(), n=12)
    ball(n, (-0.05, -0.1, 0.31), (0.14, 0.09, 0.055), "#c9ccd2", n=18)
    for s in (-1, 1):
        ball(n, (s * 0.212, -0.03, 0.08), 0.02, brass(), n=10)


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, RADIO, accent=VIOLETA_2)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), RADIO * 0.93, 0.012, "#c98f86", 0.004, n=112)
    cyl(escena, (0.1, -0.3, S + 0.001), 1.9, 0.012, CREMA, 0.004, n=96)
    ring(escena, (0.1, -0.3, S + 0.004), 1.76, 0.012, ROSA_3)
    tarros = hacer_pared(escena)
    termo, bulbo, caliente = hacer_termometro(escena)
    mata = hacer_planta(escena)
    hacer_soplete(escena)
    hacer_aspa(escena, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_anillo(escena)
    hacer_persona(escena, COMPA, "Compañero", BOTELLA, BOTELLA, CARA, "#332435", "#8f573c", aire_compa, (1, 70))
    hacer_persona(escena, UNIDAD, "Unidad de Seguridad", MARINO, MARINO, "#46536b", "#c9ccd2", "#be7556", aire_unidad,
                  (39, 70))
    # Reacciones: el aparato vibra con cada tirón; tarros y planta acusan los golpes.
    visible(caliente, *[(f, f) for f in (16, 17, 18, 20, 21, 22, 24, 25, 26, 27)], (39, 44))
    for tramo, grados in (((15, 24), 1.5), ((29, 35), 1.4), ((65, 69), 1.1)):
        sacude(termo, *tramo, grados)
    limites(termo, "rotation_euler", Z)
    hincha = pista((1, 1.0), (14, 1.0), (16, 1.06), (18, 1.0), (20, 1.06), (22, 1.0), (24, 1.06), (25, 1.0), (70, 1.0))
    graba(bulbo, "scale", lambda f: (hincha(f),) * 3)
    for tramo in ((16, 24), (30, 36), (56, 60), (65, 69)):
        sacude(mata, *tramo, (3, 6, 0))
    limites(mata, "rotation_euler", Z)
    for i, t in enumerate(tarros):
        x, y, z = t.location
        saltos = [(a + i, a + 4 + i, alto) for a, alto in ((29, 0.16), (56, 0.12))]

        def brinco(f, saltos=saltos):
            return sum(4 * h * (f - a) * (b - f) / (b - a) ** 2 for a, b, h in saltos if a < f < b)
        graba(t, "location", lambda f, x=x, y=y, z=z, brinco=brinco: (x, y, z + brinco(f)))
    return dict(ACCIONES)
