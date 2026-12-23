"""La mudanza: la casa ya no está donde dice la nota (analogía de un registro cambiado y una copia caducada).

Una calle en arco rodea dos parcelas. La primera tiene un mojón y la segunda, dos. La casa-tienda va sobre una
plataforma con ruedas y se muda de una a otra. El mensajero trae en el manillar una nota con el dibujo de la casa y los
mojones de la parcela: uno en la vieja y dos en la nueva. No hay letras.

- `cambia`: la casa se alza sobre las ruedas, rueda de la parcela 1 a la 2 y se asienta de golpe. En la 1 quedan el
  cuadrado de cimientos, la toma de agua y el felpudo.
- `antigua`: (corte) el mensajero mira la nota vieja, pedalea hasta la parcela 1 y no encuentra nada. Se enciende el
  piloto ámbar de la nota y, donde debería estar la casa, aparece su contorno a trazos.
- `renueva`: la nota vieja se cae, llega otra en arco, el cartel gira hacia la 2 y el mensajero va hasta la casa.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cambia     1 la casa se agacha y se alza sobre las ruedas                                     reposo 14-15
            15 rueda de la parcela 1 a la 2                                                     reposo 32-33
            33 cae sobre sus patas (golpea en 38); tiemblan los árboles                         reposo 45-48
  antigua   49 el mensajero mira su nota y levanta la vista                                     reposo 57-58
            58 pedalea hasta la parcela 1, frena y apoya el pie                                 reposo 77-78
            78 mira a un lado y a otro; pasa rodando el matojo                                  reposo 89-90
            90 se rasca la cabeza; piloto ámbar y contorno a trazos de la casa que falta        reposo 95-98
  renueva   99 cae la nota vieja y llega la nueva en arco (se engancha en 111)                  reposo 115-116
           116 el cartel flecha gira hacia la parcela 2                                         reposo 123-124
           124 pedalea hasta la casa; se abre la puerta y se enciende el farol menta            reposo 141-144

Todas las claves pasan por `Claves`: cada canal guarda su valor pose a pose y al final se escribe solo donde cambia, más
la primera y la última pose de cada acción. Brazos y piernas se resuelven con dos tramos, para que las manos no suelten
el manillar ni los pies los pedales.
"""

from math import acos, atan2, cos, hypot, pi, sin, sqrt, radians as deg

from maquetas.gestos import golpe, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, group, ice, ink, line, link, lit, material, mint, move, rims, ring
from props import spin, zoom

CAMERA = (7.2, 1.0, 34, 28)
ACCIONES = dict(cambia=[1, 48], antigua=[49, 98], renueva=[99, 144])
# La casa alzada y pasada de largo; el frenazo; la mano en la cabeza; la nota en lo alto; el cartel y la puerta.
EXTREMOS = [11, 20, 28, 65, 73, 93, 103, 107, 119, 130, 139]
# La casa ya en la 2; la parcela 1 vacía; el mensajero parado ante ella (hasta 123); la puerta abierta.
LATE_ANCHORS = {"casa": 45, "cambia": 45, "vacia": 32, "mensajero": 77, "nota": 77, "antigua": 95, "renueva": 141}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casa": (1.15, 0.75, 2.16),  # el tejado de la casa en la 2 (45-144)
    "cambia": (1.87, 0.07, 0.57),  # la esquina de la plataforma, ya asentada en la 2 (45-144)
    "vacia": (-1.15, 0.75, 0.43),  # los cimientos vacíos de la 1 (32-144)
    "antigua": (-1.5, 0.03, 0.43),  # el borde de los cimientos donde falta la casa (contorno: 95-99)
    "mensajero": (-0.8379, -2.3022, 1.8416),  # el mensajero parado ante la 1 (77-123)
    "nota": (-0.3526, -2.4563, 1.6932),  # la nota del manillar, ante la 1 (vieja 77-99, nueva 112-123)
    "cartel": (-0.9, 2.2, 2.55),  # el eje del cartel (siempre)
    "renueva": (1.05, 0.09, 1.0),  # la puerta, abierta (141-144)
    "foco": (0.0, 0.0, 1.0),  # el centro de la escena
}

FIN = ACCIONES["renueva"][1]
G = 0.40  # tapa del césped y de la calle
FONDO = 0.75  # y del centro de las parcelas y de la casa
PARCELAS = (-1.15, 1.15)
RUEDA, ALZA = 0.2, 0.2  # radio de las ruedas de la casa y cuánto se alza la caja

# Calle en arco alrededor del centro: radio del carril y ángulos donde sale, frena y acaba el mensajero.
CARRIL = 2.45
SALE, FRENA, LLEGA = 195.0, 250.0, 300.0
ESC = 1.06
TRASERA, DELANTERA = 0.26, 0.19  # radios de las ruedas de la bicicleta
EJE_T, EJE_D = 0.48, -0.6
CADERA, HOMBRO, CUELLO = (0.0, 0.14, 0.7), 0.4, 0.46  # hombro y cuello, medidos desde la cadera
PIEDALIER, BIELA = (0.0, -0.06, 0.27), 0.11
PUNO = (0.25, -0.34, 0.88)
PIE_SUELO = (-0.25, 0.02, 0.038)
NOTA, NOTA_GIRO = (0.02, -0.48, 1.22), (deg(-12), 0.0, deg(-35))
CAIDA = (262.0, 2.81)  # dónde queda la nota vieja: ángulo y radio, fuera del paso de las ruedas
CARTEL = (-0.9, 2.2, 2.55)
MATOJO = ((-2.52, 1.0), (-0.15, -0.35))  # cruza la parcela vacía y acaba en la acera

# Con luz propia, el ámbar y la menta de la marca salen casi blancos: estos dan ese color ya encendidos.
AMBAR, MENTA = "#ffbf1f", "#18c79c"
LADRILLO, LADRILLO_2 = "#e2b99c", "#c99474"
MARFIL = "#f3e6c8"
NOGAL, NOGAL_2 = "#7a4522", "#a9713f"
CESPED, HOJA, HOJA_2 = "#9cc7a0", "#4f936f", "#74b183"
TIERRA, ACERA, CALLE = "#5a4436", "#d3dcd9", "#5c7389"
AZUL, PIEL = "#3b78bd", "#d99a72"
PAJA = "#c9a15c"


# Geometría pura --------------------------------------------------------------------------------------


def en_calle(angulo, radio=CARRIL):
    return radio * cos(deg(angulo)), radio * sin(deg(angulo))


def desde_bici(angulo, p):
    """Un punto de la bicicleta (que mira hacia -y) en el mundo, con ella en ese ángulo de la calle."""
    x, y = en_calle(angulo)
    a = deg(angulo - 180)
    px, py = p[0] * ESC, p[1] * ESC
    return x + px * cos(a) - py * sin(a), y + px * sin(a) + py * cos(a), G + p[2] * ESC


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    uno, dos = PARCELAS
    crudas = dict(
        casa=(dos, FONDO, G + 1.76),
        cambia=(dos + 0.72, FONDO - 0.68, G + 0.17),
        vacia=(uno, FONDO, G + 0.03),
        antigua=(uno - 0.35, FONDO - 0.72, G + 0.03),
        mensajero=desde_bici(FRENA, (0, 0, 1.36)),
        nota=desde_bici(FRENA, NOTA),
        cartel=CARTEL,
        renueva=(dos - 0.1, FONDO - 0.66, G + 0.6),
        foco=(0.0, 0.0, 1.0),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in crudas.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def hacia(v):
    """Giro que lleva -z a la dirección `v`: así apunta un tramo de brazo o de pierna."""
    largo = sqrt(sum(c * c for c in v)) or 1
    return 0.0, acos(max(-1, min(1, -v[2] / largo))), atan2(-v[1], -v[0])


def codo(a, b, l1, l2, guia):
    """Articulación entre `a` y `b`, doblada hacia `guia`. Devuelve (codo, extremo): si no llega, se estira."""
    v = [q - p for p, q in zip(a, b)]
    d = sqrt(sum(c * c for c in v))
    u = [c / d for c in v]
    alcance = min(d, (l1 + l2) * 0.998)
    t = (l1 * l1 - l2 * l2 + alcance * alcance) / (2 * alcance)
    h = sqrt(max(0, l1 * l1 - t * t))
    k = sum(p * q for p, q in zip(guia, u))
    n = [p - k * q for p, q in zip(guia, u)]
    m = sqrt(sum(c * c for c in n)) or 1
    medio = tuple(p + t * q + h * r / m for p, q, r in zip(a, u, n))
    return medio, tuple(p + alcance * q for p, q in zip(a, u))


# Claves ----------------------------------------------------------------------------------------------


def mantiene(d):
    """Valor de cada pose, de la 1 a la última: entre una clave y la siguiente se queda quieto."""
    actual, salida = d[min(d)], {}
    for f in range(1, FIN + 1):
        actual = d.get(f, actual)
        salida[f] = actual
    return salida


class Pista:
    """Un número o una terna que cambia con gestos; entre gestos se mantiene."""

    def __init__(self, valor):
        self.d = {1: valor}

    def fija(self, f, v):
        self.d[f] = v
        return self

    def va(self, inicio, fin, hasta, previo=0.0, pasa=0.0):
        desde = mantiene(self.d)[inicio]
        self.d.update(valores_gesto(inicio, fin, desde, hasta, previo, pasa))
        return self

    def todo(self):
        return mantiene(self.d)


class Claves:
    """Valores por objeto y canal. Al final se escriben donde cambian y en los extremos de cada acción."""

    CAMPOS = dict(location=move, rotation_euler=spin, scale=zoom)

    def __init__(self):
        self.d = {}

    def __call__(self, ob, campo, *filas):
        self.d.setdefault((ob, campo), {}).update(filas)

    def gesto(self, ob, campo, inicio, fin, desde, hasta, previo=0.08, pasa=0.06):
        self(ob, campo, *valores_gesto(inicio, fin, desde, hasta, previo, pasa))

    def sacude(self, ob, inicio, fin, grados, reposo=Z):
        filas = valores_sacude(inicio, fin, grados)
        self(ob, "rotation_euler", *[(f, tuple(r + deg(g) for r, g in zip(reposo, v))) for f, v in filas])

    def visible(self, ob, *ratos):
        """Solo se ve en los intervalos [(primera, última)]. `ob` es un grupo sin otra animación de escala."""
        self(ob, "scale", *[(f, (1 if any(a <= f <= b for a, b in ratos) else HIDE,) * 3) for f in range(1, FIN + 1)])

    def aplica(self):
        bordes = {f for tramo in ACCIONES.values() for f in tramo}
        for (ob, campo), d in self.d.items():
            v = mantiene(d)
            self.CAMPOS[campo](ob, *[
                (f, v[f]) for f in v if f in bordes or v[f] != v.get(f - 1, v[f]) or v[f] != v.get(f + 1, v[f])
            ])


# Herramientas ----------------------------------------------------------------------------------------


def losa(par, contorno, alto, color, tapa, nombre="Losa", canto=0.01):
    """Plancha horizontal recortada: `contorno` (x, y) y altura de su cara de arriba."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = alto / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, (0, 0, tapa - alto / 2))


def arco(r0, r1, a0, a1, n=48):
    """Contorno de un tramo de corona circular."""
    paso = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    return [en_calle(a, r1) for a in paso] + [en_calle(a, r0) for a in reversed(paso)]


def trazos(linea, paso):
    """Centros (x, z) y giro de los trazos repartidos por una línea quebrada."""
    largos = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(linea, linea[1:])]
    n = max(1, round(sum(largos) / paso))
    salida = []
    for i in range(n):
        s = sum(largos) * (i + 0.5) / n
        for (a, b), largo in zip(zip(linea, linea[1:]), largos):
            if s <= largo:
                t = s / largo
                salida.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, -atan2(b[1] - a[1], b[0] - a[0])))
                break
            s -= largo
    return salida


# Calle y parcelas ------------------------------------------------------------------------------------


def mojon(par, x, y):
    cyl(par, (x, y, G + 0.19), 0.08, 0.34, PORCELANA, 0.02, n=28, top=0.07)
    cyl(par, (x, y, G + 0.25), 0.083, 0.07, CELESTE, 0.012, n=28)
    ball(par, (x, y, G + 0.36), 0.078, CELESTE)


def parcela(par, cx, mojones):
    """Césped, valla al fondo y los cimientos: marco de ladrillo con la tierra a la vista."""
    g = group("Parcela", par, (cx, FONDO, G))
    box(g, (0, 0, -0.045), (1.7, 1.7, 0.09), CESPED, 0.02)
    box(g, (0, 0, -0.012), (1.42, 1.42, 0.032), TIERRA, 0.004)
    for s in (-1, 1):
        for i, color in enumerate((LADRILLO, LADRILLO_2)):
            t = s * (0.36 - 0.72 * i)
            box(g, (t, s * 0.67, -0.008), (0.7, 0.1, 0.044), color, 0.012)
            box(g, (s * 0.67, t * 0.84, -0.008), (0.1, 0.59, 0.044), color, 0.012)
    for x in (-0.2, 0.2):  # vigas de reparto y toma de agua, que se quedan cuando la casa se va
        box(g, (x, 0, 0.0), (0.05, 1.2, 0.02), "#7a6152", 0.005)
    cyl(g, (0.42, 0.36, 0.035), 0.05, 0.07, brass(rims), 0.008, n=20)
    cyl(g, (0.42, 0.36, 0.075), 0.065, 0.02, brass(), 0.006, n=20)
    for i in range(5):
        box(g, (-0.775 + i * 0.3875, 0.81, 0.13), (0.09, 0.03, 0.28), PORCELANA, 0.012)
    box(g, (0, 0.835, 0.17), (1.66, 0.02, 0.05), NIEBLA, 0.006)
    for x in mojones:
        mojon(par, x, FONDO - 1.05)
    for i in range(1 + (cx < 0)):  # losas de la puerta a la calle
        giro = (0, 0, deg(6 - 11 * i))
        box(par, (cx - 0.1, -0.52 - i * 0.3, 0.385), (0.34 - 0.03 * i, 0.2, 0.03), PORCELANA, 0.01, giro)
    return g


def felpudo(par, cx):
    g = group("Felpudo", par, (cx - 0.1, -0.24, 0.381))
    box(g, (0, 0, 0.014), (0.42, 0.2, 0.028), NOGAL_2, 0.01)
    box(g, (0, 0, 0.029), (0.34, 0.13, 0.006), PAJA, 0.002)
    return g


def arbol(par, x, y, alto, ancho, fino=False):
    """Árbol con el pie en el suelo; se mece entero."""
    g = group("Árbol", par, (x, y, 0.35))
    cyl(g, (0, 0, 0.02), 0.12, 0.05, TIERRA, 0.012, n=24)
    cyl(g, (0, 0, alto * 0.25), 0.05, alto * 0.5, NOGAL, 0.01, n=16, top=0.035)
    if fino:
        copas = ((0, 0, 0.58, 1, 0.34), (0, 0, 0.8, 0.7, 0.2))
    else:
        copas = ((0, 0, 0.62, 1, 0.24), (0.3, -0.2, 0.52, 0.66, 0.15), (0.05, 0, 0.84, 0.66, 0.16))
    for i, (dx, dy, z, r, h) in enumerate(copas):
        c = group("Copa", g, (dx * ancho, dy * ancho, z * alto), Z, (r * ancho, r * ancho, h * alto))
        ball(c, Z, 1, HOJA_2 if i % 2 else HOJA, n=28)
    return g


def cartel(par):
    """Poste al fondo y tablero en flecha, que gira sobre él. Devuelve el tablero y el pájaro."""
    x, y, z = CARTEL
    cyl(par, (x, y, 0.38), 0.13, 0.07, rims, 0.02, n=28)
    cyl(par, (x, y, (z + 0.3) / 2), 0.042, z - 0.3, PORCELANA, 0.01, n=24)
    cyl(par, (x, y, z - 0.34), 0.055, 0.05, brass(), 0.01, n=24)
    giro = group("Cartel", par, CARTEL)
    cyl(giro, Z, 0.062, 0.42, brass(), 0.014, n=28)
    # Apunta a -x y hacia abajo, a la parcela; al girar media vuelta apunta a la otra.
    t = group("Flecha", giro, Z, (0, deg(-16), 0))
    box(t, (0.08, 0, 0), (0.76, 0.08, 0.28), PORCELANA, 0.025)
    cyl(t, (-0.35, 0, 0), 0.27, 0.09, MENTA, 0.016, (pi / 2, 0, pi), n=3)
    for s in (-1, 1):
        box(t, (0.06, s * 0.042, 0), (0.6, 0.014, 0.14), MENTA, 0.004)
        cyl(t, (0.4, s * 0.042, 0), 0.028, 0.02, brass(), 0.004, FRONT, n=14)
    p = group("Pájaro", giro, (0.16, 0, 0.2))
    c = group("Cuerpo", p, (0, 0, 0.075), Z, (0.11, 0.075, 0.08))
    ball(c, Z, 1, CELESTE)
    ball(p, (-0.09, 0, 0.17), 0.058, CELESTE)
    cyl(p, (-0.16, 0, 0.17), 0.02, 0.05, brass(), 0.003, (0, -pi / 2, 0), n=10, top=0.003)
    box(p, (0.14, 0, 0.12), (0.12, 0.05, 0.02), AZUL, 0.006, (0, deg(-20), 0))
    for s in (-1, 1):
        ball(p, (-0.115, s * 0.046, 0.185), 0.012, ink, n=10)
    return giro, p


def entorno(par):
    """Acera, calle en arco, parcelas y verde. Devuelve lo que se mueve."""
    cyl(par, (0, 0, 0.355), 2.08, 0.05, ACERA, 0.01, n=112, name="Acera")
    losa(par, arco(2.1, 2.95, 168, 356), 0.06, CALLE, G, "Calle")
    for r in (2.13, 2.92):
        ring(par, (0, 0, G - 0.002), r, 0.014, PORCELANA, "Bordillo", deg(168), deg(356))
    for i in range(7):
        a = 180 + i * 27
        if abs(a - CAIDA[0]) > 9:  # sin raya donde cae la nota
            box(par, (*en_calle(a, 2.69), G), (0.32, 0.04, 0.008), MARFIL, 0.002, (0, 0, deg(a + 90)))
    box(par, (0, FONDO, G - 0.047), (0.66, 1.7, 0.09), ACERA, 0.015)
    for y in (-0.77, 0.77):  # rodadas de una parcela a la otra
        box(par, (0, FONDO + y, G - 0.002), (0.62, 0.15, 0.01), NIEBLA, 0.003)
    uno, dos = PARCELAS
    parcela(par, uno, (uno - 0.55,))
    parcela(par, dos, (dos + 0.57, dos + 0.79))
    alfombras = [felpudo(par, cx) for cx in PARCELAS]

    # Rodal de donde sale el matojo, y parterre de la plaza.
    cyl(par, (-2.52, 1.0, 0.37), 0.3, 0.06, CESPED, 0.015, n=32)
    cyl(par, (0.05, -1.12, 0.41), 0.34, 0.09, PORCELANA, 0.025, n=48)
    cyl(par, (0.05, -1.12, 0.45), 0.28, 0.03, TIERRA, 0.008, n=40)
    for i in range(5):
        a = pi * i / 2
        r = 0.17 if i else 0
        x, y = 0.05 + r * cos(a), -1.12 + r * sin(a)
        ball(par, (x, y, 0.49), 0.095, HOJA_2 if i % 2 else HOJA, n=16)
        ball(par, (x, y - 0.02, 0.58), 0.045, CELESTE if i % 2 else MARFIL, n=14)
    arboles = [arbol(par, -1.9, 1.95, 1.75, 0.29), arbol(par, 1.0, 2.3, 2.2, 0.42),
               arbol(par, 2.42, 1.28, 1.45, 0.25, True)]
    return arboles, alfombras


def matojo(par):
    """Bola de ramas secas: aros cruzados y alguna punta suelta."""
    g = group("Matojo", par, (*MATOJO[0], G + 0.2))
    a, b = MATOJO
    visto = group("Matojo visible", g, Z, (0, 0, atan2(b[1] - a[1], b[0] - a[0])))
    bola = group("Bola", visto)
    for i in range(6):
        giro = (deg(20 * i), deg(37 * i), deg(61 * i))
        ring(bola, Z, 0.19 - 0.012 * (i % 3), 0.011, PAJA if i % 2 else NOGAL_2, rot=giro)
    for i in range(3):
        a, b = deg(120 * i), deg(-40 + 40 * i)
        v = (cos(a) * cos(b), sin(a) * cos(b), sin(b))
        line(bola, [tuple(0.06 * c for c in v), tuple(0.19 * c for c in v)], 0.008, NOGAL_2)
    return g, visto, bola


# La casa ---------------------------------------------------------------------------------------------


def rueda_casa(par, x, y):
    """Rueda de carreta con ocho radios; uno, de latón, deja ver el giro."""
    lado = -1 if y < 0 else 1
    g = group("Rueda", par, (x, y, RUEDA))
    cyl(g, Z, RUEDA, 0.1, NOGAL, 0.018, FRONT, n=48)
    if lado > 0:  # las de detrás no se ven
        return g
    cyl(g, (0, lado * 0.048, 0), RUEDA * 0.78, 0.016, LADRILLO, 0.004, FRONT, n=48)
    for i in range(4):
        box(g, (0, lado * 0.058, 0), (RUEDA * 1.55, 0.014, 0.026), MARFIL, 0.004, (0, deg(45 * i), 0))
    box(g, (0, lado * 0.064, RUEDA * 0.45), (0.036, 0.014, RUEDA * 0.62), brass(), 0.004)
    cyl(g, (0, lado * 0.066, 0), 0.05, 0.03, brass(), 0.01, FRONT, n=24)
    return g


def hacer_casa(par):
    """La casa-tienda sobre su plataforma. El origen está en el suelo, en el centro de la planta."""
    raiz = group("Casa", par, (PARCELAS[0], FONDO, G))
    ruedas = [rueda_casa(raiz, x, y) for x in (-0.56, 0.56) for y in (-0.77, 0.77)]
    for x in (-0.56, 0.56):
        cyl(raiz, (x, 0, RUEDA), 0.028, 1.46, rims, 0.006, FRONT, n=16)
    g = group("Caja", raiz)

    # Plataforma con patas y remaches.
    box(g, (0, 0, 0.17), (1.66, 1.36, 0.14), NOGAL_2, 0.035)
    box(g, (0, 0, 0.225), (1.68, 1.38, 0.03), brass(), 0.01)
    for x in (-0.74, 0.74):
        for y in (-0.54, 0.54):
            cyl(g, (x, y, 0.055), 0.085, 0.11, rims, 0.012, n=24, top=0.05)
    for i in range(3):
        cyl(g, (0.835, -0.44 + i * 0.44, 0.165), 0.022, 0.016, brass(), 0.004, (0, pi / 2, 0), n=14)

    # Muros de ladrillo claro, con ladrillos sueltos en relieve, y tejado abombado.
    box(g, (0, 0, 0.84), (1.5, 1.28, 1.22), LADRILLO, 0.09, seg=5)
    for i, (x, z) in enumerate(((-0.6, 0.62), (-0.5, 0.71), (0.55, 0.4))):
        box(g, (x, -0.64, z), (0.14, 0.02, 0.06), LADRILLO_2 if i % 2 else MARFIL, 0.01)
    for i, (y, z) in enumerate(((-0.42, 0.42), (0.4, 1.2), (-0.44, 1.12))):
        box(g, (0.75, y, z), (0.02, 0.14, 0.06), LADRILLO_2 if i % 2 else MARFIL, 0.01)
    tejado = group("Tejado", g, (0, 0, 1.42), Z, (1, 1, 0.5))
    cyl(tejado, Z, 0.74, 1.62, PORCELANA, 0.05, (0, pi / 2, 0), n=80)
    for x in (-0.5, 0, 0.5):
        cyl(tejado, (x, 0, 0), 0.752, 0.035, MENTA, 0.008, (0, pi / 2, 0), n=80)
    for s in (-1, 1):
        cyl(tejado, (s * 0.81, 0, 0.2), 0.16, 0.03, brass(), 0.01, (0, pi / 2, 0), n=36)

    # Vano iluminado, puerta con bisagra a la izquierda y pomo.
    box(g, (-0.1, -0.632, 0.61), (0.46, 0.05, 0.8), PORCELANA, 0.02)
    box(g, (-0.1, -0.655, 0.6), (0.36, 0.012, 0.72), lit(AMBAR, 0.75), 0.004)
    box(g, (-0.1, -0.7, 0.225), (0.42, 0.12, 0.035), PORCELANA, 0.01)
    puerta = group("Puerta", g, (-0.28, -0.68, 0.245))
    box(puerta, (0.18, 0, 0.36), (0.35, 0.03, 0.71), AZUL, 0.012)
    for z in (0.19, 0.5):
        for s in (-1, 1):
            box(puerta, (0.18, s * 0.014, z), (0.24, 0.008, 0.22), CELESTE, 0.004)
    for s in (-1, 1):
        ball(puerta, (0.31, s * 0.026, 0.35), 0.022, brass(), n=16)

    # Escaparate con género a la vista.
    box(g, (0.45, -0.632, 0.79), (0.56, 0.05, 0.5), PORCELANA, 0.02)
    box(g, (0.45, -0.655, 0.79), (0.48, 0.012, 0.42), PANTALLA, 0.004)
    box(g, (0.45, -0.665, 0.79), (0.48, 0.02, 0.02), PORCELANA, 0.004)
    box(g, (0.45, -0.69, 0.555), (0.6, 0.12, 0.04), NOGAL_2, 0.012)
    for i, color in enumerate((MARFIL, CELESTE, PAJA)):
        ball(g, (0.3 + i * 0.15, -0.672, 0.63), 0.055, color, n=16)
        alto = 0.08 + 0.02 * (i % 2)
        box(g, (0.3 + i * 0.15, -0.667, 0.8 + alto / 2), (0.09, 0.02, alto), (CELESTE, PAJA, MARFIL)[i], 0.008)

    # Costado: ojo de buey y jardinera.
    lado = (0, pi / 2, 0)
    cyl(g, (0.75, 0, 0.88), 0.24, 0.05, PORCELANA, 0.016, lado, n=48)
    cyl(g, (0.772, 0, 0.88), 0.185, 0.02, PANTALLA, 0.004, lado, n=48)
    box(g, (0.785, 0, 0.88), (0.014, 0.37, 0.022), PORCELANA, 0.004)
    box(g, (0.785, 0, 0.88), (0.014, 0.022, 0.37), PORCELANA, 0.004)
    box(g, (0.81, 0, 0.56), (0.13, 0.5, 0.1), NOGAL_2, 0.02)
    for i in range(3):
        ball(g, (0.81, -0.16 + i * 0.16, 0.635), 0.085, HOJA_2 if i % 2 else HOJA, n=14)

    # Toldo de rayas, con guirnalda de bombillas que se enciende con el farol.
    toldo = group("Toldo", g, (0, -0.635, 1.27), (deg(24), 0, 0))
    for i in range(7):
        x, color = -0.66 + i * 0.22, MENTA if i % 2 == 0 else ice
        box(toldo, (x, -0.15, 0), (0.219, 0.31, 0.03), color, 0.008)
        fleco = group("Fleco", toldo, (x, -0.3, -0.005), (deg(-24), 0, 0), (1, 1, 0.55))
        cyl(fleco, Z, 0.109, 0.022, color, 0.005, FRONT, n=28)
    cyl(toldo, (0, 0, 0.02), 0.026, 1.56, brass(), 0.006, lado, n=16)

    antena = group("Antena", g, (-0.45, 0.1, 1.74))
    cyl(antena, (0, 0, 0.02), 0.05, 0.06, rims, 0.012, n=20)
    cyl(antena, (0, 0, 0.24), 0.014, 0.46, rims, 0.003, n=12)
    for i, w in enumerate((0.36, 0.28, 0.2)):
        cyl(antena, (0, 0, 0.27 + i * 0.075), 0.011, w, rims, 0.003, lado, n=10)
    ball(antena, (0, 0, 0.48), 0.03, brass(), n=14)

    # Farol junto a la puerta: apagado siempre y, encima, el encendido.
    fx, fy, fz = 0.13, -0.79, 0.86
    line(g, [(fx, -0.64, fz + 0.17), (fx, fy, fz + 0.17), (fx, fy, fz + 0.1)], 0.012, brass())
    cyl(g, (fx, fy, fz + 0.095), 0.07, 0.03, brass(), 0.008, n=24, top=0.03)
    ball(g, (fx, fy, fz), 0.078, NIEBLA)
    luces = group("Farol encendido", g)
    ball(luces, (fx, fy, fz), 0.092, lit(MENTA, 0.9))
    ring(luces, (fx, fy, fz), 0.14, 0.012, lit(MENTA, 0.75), rot=(deg(90), 0, deg(CAMERA[2])))
    for i in range(5):
        x, y, z = -0.55 + i * 0.275, -0.925, 1.115
        ball(g, (x, y, z), 0.024, NIEBLA, n=12)
        ball(luces, (x, y, z), 0.042, lit(MENTA, 0.9), n=12)
    return dict(raiz=raiz, ruedas=ruedas, caja=g, puerta=puerta, antena=antena, luces=luces)


def contorno(par):
    """La casa que falta, a trazos y en su tamaño: se levanta donde la nota dice que debería estar."""
    g = group("Contorno", par, (PARCELAS[0], FONDO, G + 0.02))
    perfil = [(-0.76, 0.0), (-0.76, 1.4)]
    perfil += [(-0.76 * cos(pi * i / 16), 1.4 + 0.37 * sin(pi * i / 16)) for i in range(1, 16)]
    perfil += [(0.76, 1.4), (0.76, 0.0), (-0.75, 0.0)]
    puerta = [(-0.28, 0.02), (-0.28, 0.74), (0.08, 0.74), (0.08, 0.02)]
    for linea, trazo, hueco, r in ((perfil, 0.19, 0.11, 0.042), (puerta, 0.15, 0.1, 0.032)):
        for x, z, a in trazos(linea, trazo + hueco):
            box(g, (x, 0, z), (trazo, r, r), lit(AMBAR, 0.8), 0.01, (0, a, 0))
    return g


# El mensajero ----------------------------------------------------------------------------------------


def nota(par, mojones, franja):
    """Hoja grande, impresa por la cara que da a la cámara: la casa y, debajo, los mojones de su parcela."""
    g = group("Nota", par)
    box(g, Z, (0.44, 0.022, 0.58), MARFIL, 0.008)
    box(g, (0, 0, 0.262), (0.45, 0.034, 0.06), franja, 0.01)
    cyl(g, (0, -0.013, 0.135), 0.118, 0.012, MENTA, 0.003, FRONT, n=32)
    box(g, (0, -0.018, 0.075), (0.2, 0.014, 0.14), LADRILLO_2, 0.004)
    box(g, (0, -0.027, 0.047), (0.055, 0.008, 0.085), AZUL, 0.002)
    for i in range(mojones):
        x = (i - (mojones - 1) / 2) * 0.17
        box(g, (x, -0.014, -0.125), (0.075, 0.012, 0.15), AZUL, 0.005)
        cyl(g, (x, -0.016, -0.04), 0.055, 0.014, CELESTE, 0.004, FRONT, n=20)
    return g


def piloto(par):
    """Piloto en la esquina de la hoja. Devuelve la luz, para esconderla mientras no toca."""
    p = (0.185, 0, 0.3)
    ball(par, p, 0.045, rims, n=20)
    luz = group("Piloto encendido", par, p)
    ball(luz, Z, 0.066, lit(AMBAR, 1.0), n=24)
    ring(luz, Z, 0.11, 0.014, lit(AMBAR, 0.8), rot=FRONT)
    return luz


def rueda_bici(par, y, r):
    g = group("Rueda", par, (0, y, r))
    lado = (0, pi / 2, 0)
    ring(g, Z, r - 0.024, 0.024, ink, "Cubierta", rot=lado)
    ring(g, Z, r - 0.052, 0.01, PORCELANA, "Llanta", rot=lado)
    for i in range(4):
        box(g, Z, (0.013, 0.013, 2 * r - 0.1), rims, 0.002, (deg(45 * i), 0, 0))
    box(g, (0, 0, r * 0.52), (0.03, 0.05, 0.075), brass(), 0.008)  # reflectante: deja ver el giro
    cyl(g, Z, 0.032, 0.09, brass(rims), 0.006, lado, n=20)
    return g


def hacer_mensajero(par):
    """Bicicleta de carga (mira hacia -y) y mensajero. Devuelve los grupos que se animan."""
    raiz = group("Mensajero", par)
    visto = group("Mensajero visible", raiz)
    talla = group("Talla", visto, Z, Z, ESC)
    # Cabecea sobre el punto donde pisa la rueda de delante.
    cabeceo = group("Cabeceo", talla, (0, EJE_D, 0))
    b = group("Bicicleta", cabeceo, (0, -EJE_D, 0))
    ruedas = [rueda_bici(b, EJE_T, TRASERA), rueda_bici(b, EJE_D, DELANTERA)]
    _, py, pz = PIEDALIER
    cuadro = MENTA
    sillin, direccion = (0, 0.17, 0.6), (0, -0.34, 0.62)
    for tubo in ([sillin, PIEDALIER, direccion], [(0, 0.15, 0.5), (0, -0.33, 0.56)]):
        line(b, tubo, 0.026, cuadro)
    for s in (-1, 1):
        line(b, [(s * 0.045, EJE_T, TRASERA), (s * 0.03, py, pz)], 0.014, cuadro)
        line(b, [(s * 0.045, EJE_T, TRASERA), (s * 0.02, 0.17, 0.56)], 0.014, cuadro)
        line(b, [(s * 0.045, EJE_D, DELANTERA), (s * 0.045, EJE_D + 0.04, 0.42), (0, -0.36, 0.5)], 0.016, cuadro)
        cyl(b, (s * (PUNO[0] - 0.01), PUNO[1], PUNO[2]), 0.027, 0.12, NOGAL, 0.008, (0, pi / 2, 0), n=16)
    line(b, [(0, -0.34, 0.52), (0, -0.36, 0.86)], 0.022, rims)
    line(b, [(-PUNO[0], PUNO[1], PUNO[2]), (0, -0.38, 0.86), (PUNO[0], PUNO[1], PUNO[2])], 0.017, rims)
    box(b, (0, 0.18, 0.645), (0.17, 0.27, 0.06), NOGAL, 0.028)
    cyl(b, (0, 0.17, 0.59), 0.018, 0.1, rims, 0.004, n=14)
    box(b, (0, EJE_T, 0.545), (0.09, 0.3, 0.018), cuadro, 0.006)  # guardabarros
    cyl(b, (0.05, py, pz), 0.07, 0.014, brass(), 0.003, (0, pi / 2, 0), n=28)
    # Cajón de carga con paquetes y correa.
    box(b, (0, EJE_D, 0.56), (0.42, 0.36, 0.22), NOGAL_2, 0.025)
    box(b, (0, EJE_D, 0.55), (0.43, 0.37, 0.022), NOGAL, 0.004)
    box(b, (-0.08, EJE_D - 0.02, 0.72), (0.22, 0.24, 0.13), PAJA, 0.015)
    box(b, (-0.08, EJE_D - 0.02, 0.72), (0.035, 0.245, 0.135), CELESTE, 0.004)
    box(b, (0.12, EJE_D, 0.7), (0.14, 0.2, 0.1), PORCELANA, 0.015)
    # Pinza de latón que sujeta la nota.
    line(b, [(0, -0.37, 0.86), (0.0, -0.46, 0.92), (0.015, NOTA[1] + 0.025, NOTA[2] - 0.2)], 0.013, brass())
    pinza = group("Pinza", b, NOTA, NOTA_GIRO)
    box(pinza, (0, 0, -0.275), (0.13, 0.06, 0.05), brass(), 0.012)

    bielas = group("Bielas", b, PIEDALIER)
    for s in (-1, 1):
        box(bielas, (s * 0.075, 0, s * BIELA / 2), (0.018, 0.026, BIELA), rims, 0.005)
        cyl(bielas, (s * 0.13, 0, s * BIELA), 0.02, 0.1, ink, 0.005, (0, pi / 2, 0), n=14)

    # El tronco gira en la cadera; la cabeza, en el cuello.
    tronco = group("Tronco", b, CADERA)
    box(tronco, Z, (0.26, 0.2, 0.14), CARA, 0.06)
    cyl(tronco, (0, 0, 0.21), 0.175, 0.42, AZUL, 0.07, n=36, top=0.155)
    cyl(tronco, (0, 0, 0.07), 0.18, 0.035, CARA, 0.01, n=36)
    line(tronco, [(-0.13, -0.09, 0.4), (0.04, -0.175, 0.24), (0.16, -0.08, 0.08)], 0.018, MARFIL, soft=True)
    box(tronco, (0.02, 0.2, 0.22), (0.3, 0.14, 0.3), MARFIL, 0.05)
    box(tronco, (0.02, 0.275, 0.27), (0.3, 0.02, 0.16), CELESTE, 0.01)
    cyl(tronco, (0, 0, 0.44), 0.062, 0.1, PIEL, 0.01, n=24)
    cabeza = group("Cabeza", tronco, (0, 0, CUELLO))
    craneo = group("Cráneo", cabeza, (0, -0.01, 0.16), Z, (0.185, 0.18, 0.195))
    ball(craneo, Z, 1, PIEL, n=32)
    pelo = group("Pelo", cabeza, (0, 0.045, 0.19), Z, (0.19, 0.155, 0.17))
    ball(pelo, Z, 1, "#4a2f2a", n=28)
    gorra = group("Gorra", cabeza, (0, 0.005, 0.24), Z, (0.198, 0.195, 0.14))
    ball(gorra, Z, 1, CELESTE, n=32)
    box(cabeza, (0, -0.21, 0.235), (0.24, 0.17, 0.025), AZUL, 0.012, (deg(8), 0, 0))
    for s in (-1, 1):
        ball(cabeza, (s * 0.068, -0.178, 0.165), 0.022, ink, n=14)
        ball(cabeza, (s * 0.18, 0.0, 0.15), 0.035, PIEL, n=14)
    ball(cabeza, (0, -0.195, 0.125), 0.026, PIEL, n=14)

    brazos, piernas = {}, {}
    for s in (-1, 1):
        a, c = group("Brazo", b), group("Antebrazo", b)
        cyl(a, (0, 0, -0.12), 0.055, 0.27, AZUL, 0.024, n=20)
        ball(a, Z, 0.066, AZUL, n=18)
        ball(c, Z, 0.052, AZUL, n=18)
        cyl(c, (0, 0, -0.105), 0.045, 0.21, AZUL, 0.018, n=20)
        ball(c, (0, 0, -0.25), 0.055, PIEL, n=18)
        brazos[s] = (a, c)
        m, t, pie = group("Muslo", b), group("Pantorrilla", b), group("Pie", b)
        cyl(m, (0, 0, -0.17), 0.055, 0.36, CARA, 0.024, n=20, top=0.075)
        cyl(t, (0, 0, -0.16), 0.042, 0.34, CARA, 0.018, n=20, top=0.056)
        ball(t, Z, 0.058, CARA, n=18)
        box(pie, (0, -0.04, 0.0), (0.09, 0.21, 0.075), MARFIL, 0.03)
        piernas[s] = (m, t, pie)
    return dict(raiz=raiz, visto=visto, cabeceo=cabeceo, ruedas=ruedas, bielas=bielas, tronco=tronco, cabeza=cabeza,
                brazos=brazos, piernas=piernas, pinza=pinza)


def coloca(clave, f, partes, a, medio, fin):
    """Coloca los dos tramos de un brazo o una pierna."""
    for ob, p, q in ((partes[0], a, medio), (partes[1], medio, fin)):
        clave(ob, "location", (f, p))
        clave(ob, "rotation_euler", (f, hacia([v - u for u, v in zip(p, q)])))


def monta(clave, m):
    """Todo el recorrido del mensajero, pose a pose, desde unas pocas pistas."""
    calle = Pista(SALE).va(58, 73, FRENA, pasa=0.02).va(124, 136, LLEGA, pasa=0.02)
    cabeceo = Pista(0.0).va(70, 73, 9.0).va(73, 77, 0.0).va(133, 136, 7.0).va(136, 139, 0.0)
    inclina = Pista(10.0).va(58, 62, 19.0).va(72, 77, 8.0).va(90, 93, 4.0).va(100, 105, 10.0)
    inclina.va(124, 128, 19.0).va(135, 140, 5.0)
    # Cabeza: (abajo, ladeada, hacia su izquierda). La cámara queda a su derecha.
    mira = Pista((0.0, 0.0, 0.0)).va(49, 53, (26.0, 0.0, -12.0), pasa=0.1).va(54, 57, (-4.0, 0.0, 0.0))
    mira.va(78, 82, (0.0, 0.0, 72.0), pasa=0.08).va(83, 88, (0.0, 0.0, -48.0), pasa=0.08)
    mira.va(90, 94, (6.0, 12.0, -20.0), pasa=0.15)
    mira.va(99, 103, (26.0, 0.0, -34.0)).va(103, 107, (-14.0, 0.0, 22.0)).va(110, 114, (24.0, 0.0, -8.0))
    mira.va(116, 119, (-8.0, 0.0, 66.0)).va(120, 123, (0.0, 0.0, 10.0)).va(134, 138, (-4.0, 0.0, 58.0), pasa=0.08)
    # Pie derecho: 0 en el pedal, 1 en el suelo.
    pie = Pista(1.0).va(54, 57, 0.0).va(74, 77, 1.0).va(120, 123, 0.0).va(136, 139, 1.0)
    puno = (-PUNO[0], PUNO[1], PUNO[2] + 0.03)
    nuca, saludo = (-0.18, 0.075, 1.475), (-0.42, -0.1, 1.42)
    mano = Pista(puno).va(90, 93, nuca)
    mano.fija(94, (nuca[0], nuca[1] + 0.05, nuca[2] + 0.03)).fija(95, nuca)  # se rasca
    mano.va(99, 104, puno).va(136, 139, saludo).fija(140, (-0.46, -0.1, 1.4)).fija(141, saludo)
    pistas = [p.todo() for p in (calle, cabeceo, inclina, mira, pie, mano)]

    for f in range(ACCIONES["antigua"][0], FIN + 1):
        s, cab, inc, vista, apoyo, der = (p[f] for p in pistas)
        x, y = en_calle(s)
        clave(m["raiz"], "location", (f, (x, y, G)))
        clave(m["raiz"], "rotation_euler", (f, (0, 0, deg(s - 180))))
        clave(m["cabeceo"], "rotation_euler", (f, (deg(cab), 0, 0)))
        # Las ruedas giran lo que avanza la bicicleta; los pedales, con su desarrollo.
        avance = deg(s - SALE) * CARRIL / ESC
        for ob, r in zip(m["ruedas"], (TRASERA, DELANTERA)):
            clave(ob, "rotation_euler", (f, (avance / r, 0, 0)))
        biela = avance / TRASERA / 1.5
        clave(m["bielas"], "rotation_euler", (f, (biela, 0, 0)))
        clave(m["tronco"], "rotation_euler", (f, (deg(inc), 0, 0)))
        clave(m["cabeza"], "rotation_euler", (f, (deg(vista[0] - inc), deg(vista[1]), deg(vista[2]))))

        c, n = cos(deg(inc)), sin(deg(inc))
        for lado in (-1, 1):
            hombro = (lado * 0.19, CADERA[1] - HOMBRO * n, CADERA[2] + HOMBRO * c)
            meta = der if lado < 0 else (PUNO[0], PUNO[1], PUNO[2] + 0.03)
            medio, fin = codo(hombro, meta, 0.25, 0.25, (lado * 0.8, 0.25, -0.6))
            coloca(clave, f, m["brazos"][lado], hombro, medio, fin)
            suela = (lado * 0.13, PIEDALIER[1] - lado * BIELA * sin(biela) + 0.03,
                     PIEDALIER[2] + lado * BIELA * cos(biela) + 0.065)
            if lado < 0:
                suela = tuple(p + (q - p) * apoyo for p, q in zip(suela, PIE_SUELO))
            cadera = (lado * 0.085, CADERA[1] - 0.02, CADERA[2] - 0.02)
            tobillo = (suela[0], suela[1], suela[2] + 0.04)
            medio, fin = codo(cadera, tobillo, 0.34, 0.34, (lado * 0.12, -1, 0.2))
            coloca(clave, f, m["piernas"][lado], cadera, medio, fin)
            clave(m["piernas"][lado][2], "location", (f, suela))


# Las tres acciones -----------------------------------------------------------------------------------


def muda(clave, parent, casa, arboles, alfombras, tablero, pajaro):
    """`cambia`: la casa se agacha, se alza, rueda y se asienta."""
    uno, dos = PARCELAS
    caja, antena = casa["caja"], casa["antena"]
    hondo = (1.03, 1.03, 0.93)
    clave.gesto(caja, "scale", 1, 5, (1, 1, 1), hondo, previo=0, pasa=0)
    clave.gesto(caja, "scale", 5, 11, hondo, (1, 1, 1), previo=0, pasa=0.4)
    clave.gesto(caja, "location", 5, 14, Z, (0, 0, ALZA), previo=0, pasa=0.14)
    clave.sacude(caja, 6, 14, (0, 2.2, 0))
    clave.sacude(antena, 7, 14, (0, 7, 0))
    viaje = valores_gesto(15, 31, uno, dos, 0.04, 0.035)
    clave(casa["raiz"], "location", *[(f, (x, FONDO, G)) for f, x in viaje])
    for ob in casa["ruedas"]:
        clave(ob, "rotation_euler", *[(f, (0, (x - uno) / RUEDA, 0)) for f, x in viaje])
    # La caja se queda atrás al arrancar y se vence hacia delante al frenar.
    vence = Pista(0.0).va(16, 21, -3.6).va(21, 28, 3.6).va(28, 32, 0.0, pasa=0.25).todo()
    clave(caja, "rotation_euler", *[(f, (0, deg(vence[f]), 0)) for f in range(15, 33)])
    clave(antena, "rotation_euler", *[(f, (0, deg(3.4 * vence[f]), 0)) for f in range(15, 33)])

    toca = golpe(33, 42)
    sitios, formas = valores_cae(33, 42, (0, 0, ALZA), Z, 0.09)
    clave(caja, "location", *sitios)
    clave(caja, "scale", *formas)
    clave.sacude(antena, toca, toca + 7, (0, 12, 0))
    for ob, grados in zip(arboles, ((5, 7, 0), (6, -8, 0), (4, 9, 0))):
        clave.sacude(ob, toca, toca + 7, grados)
    clave.sacude(tablero, toca, toca + 7, (0, 3, 0))
    clave(pajaro, "location", *valores_lanza(toca, toca + 6, (0.16, 0, 0.2), (0.16, 0, 0.2), 0.22))
    for ob, cx, f in ((alfombras[0], uno, 10), (alfombras[1], dos, toca)):
        sitio = (cx - 0.1, -0.24, 0.381)
        clave(ob, "location", *valores_lanza(f, f + 4, sitio, sitio, 0.08))
    for x, y, r in ((-0.92, -0.5, 0.11), (-0.92, 0.35, 0.09), (0.0, -0.92, 0.1), (0.4, -0.95, 0.08), (0.9, -0.55, 0.1)):
        polvo = group("Polvo", parent, (dos + x, FONDO + y, G + 0.07), Z, HIDE)
        ball(polvo, Z, r, ACERA, n=16)
        tallas = (HIDE, 0.6, 1.0, 1.15, 0.95, 0.65, 0.3, HIDE)
        clave(polvo, "scale", (1, (HIDE,) * 3), *[(toca - 1 + i, (k,) * 3) for i, k in enumerate(tallas)])


def llega(clave, m, falta, seco, vieja, luz):
    """`antigua`: la casa está en la 2 y él va a la 1."""
    corte = ACCIONES["antigua"][0]
    sitio, visto, bola = seco
    for ob in (m["visto"], visto):
        clave.visible(ob, (corte, FIN))
    salida, llegada = MATOJO
    paso = Pista((*salida, 0.0)).va(77, 89, (*llegada, 0.0), pasa=0.04).todo()
    for f in range(77, 90):
        x, y, _ = paso[f]
        rueda = (x - salida[0]) / (llegada[0] - salida[0]) * hypot(llegada[0] - salida[0], llegada[1] - salida[1])
        bote = 0.13 * abs(sin(3 * pi * (f - 77) / 12)) * (1 - (f - 77) / 14) if f < 89 else 0
        clave(sitio, "location", (f, (x, y, G + 0.2 + bote)))
        clave(bola, "rotation_euler", (f, (0, rueda / 0.2, 0)))
    clave.visible(vieja, (corte, 99))
    clave.visible(luz, (91, FIN))
    # El contorno crece desde los cimientos y se recoge cuando la nota vieja se cae.
    nada, bajo = (HIDE,) * 3, (1, 1, 0.05)
    clave(falta, "scale", (1, nada), (90, nada))
    clave.gesto(falta, "scale", 91, 95, bajo, (1, 1, 1), previo=0, pasa=0.1)
    clave.gesto(falta, "scale", 100, 104, (1, 1, 1), bajo, previo=0, pasa=0)
    clave(falta, "scale", (105, nada))


def renueva(clave, parent, m, casa, tablero, pajaro):
    """`renueva`: nota nueva, cartel y camino bueno."""
    dos = PARCELAS[1]
    sitio = desde_bici(FRENA, NOTA)
    giro = (NOTA_GIRO[0], 0.0, NOTA_GIRO[2] + deg(FRENA - 180))
    suelta = group("Nota que cae", parent, sitio, giro)
    vista = group("Nota que cae, visible", suelta)
    clave.visible(vista, (100, FIN))
    piloto(nota(group("Talla", vista, Z, Z, ESC), 1, LADRILLO_2))
    suelo = (*en_calle(*CAIDA), G + 0.066 * ESC)
    # Salta de la pinza, baja de canto por el costado del cajón, sin tocarlo, y se tumba en la calle.
    caida = ((0, 1.22), (0.4, 1.32), (0.8, 1.3), (1, 1.12), (1, 0.8), (1, 0.46), (1, 0.22))
    for i, (k, z) in enumerate(caida):
        x, y = (a + (b - a) * k for a, b in zip(sitio[:2], suelo[:2]))
        clave(suelta, "location", (99 + i, (x, y, G + z * ESC)))
    clave(suelta, "location", (106, suelo))
    canto = (deg(-90), deg(-80), deg(82))
    clave.gesto(suelta, "rotation_euler", 99, 102, giro, canto, previo=0, pasa=0)
    clave.gesto(suelta, "rotation_euler", 104, 106, canto, (deg(-90), 0.0, deg(82)), previo=0, pasa=0)

    nueva = nota(m["pinza"], 2, MENTA)
    clave.visible(nueva, (112, FIN))
    vuela = group("Nota que llega", parent, sitio, giro)
    vista = group("Nota que llega, visible", vuela)
    clave.visible(vista, (102, 111))
    nota(group("Talla", vista, Z, Z, ESC), 2, MENTA)
    clave(vuela, "location", *valores_lanza(102, 111, (dos - 0.35, -0.45, 1.75), sitio, 0.85))
    clave.gesto(vuela, "rotation_euler", 102, 111, (giro[0], deg(-360), giro[2]), giro, previo=0, pasa=0)
    clave.sacude(m["pinza"], 111, 116, (6, 5, 0), NOTA_GIRO)

    clave.gesto(tablero, "rotation_euler", 116, 123, Z, (0, 0, pi), previo=0.06, pasa=0.1)
    clave(pajaro, "location", *valores_lanza(116, 122, (0.16, 0, 0.2), (0.16, 0, 0.2), 0.2))
    clave.gesto(casa["puerta"], "rotation_euler", 133, 141, Z, (0, 0, deg(-92)), previo=0, pasa=0.06)
    clave.visible(casa["luces"], (138, FIN))
    clave.sacude(casa["antena"], 134, 140, (0, 5, 0))


def build(parent, cfg):
    clave = Claves()
    base(parent, 3.1, accent=mint)
    arboles, alfombras = entorno(parent)
    tablero, pajaro = cartel(parent)
    casa = hacer_casa(parent)
    falta = contorno(parent)
    seco = matojo(parent)
    m = hacer_mensajero(parent)
    vieja = nota(m["pinza"], 1, LADRILLO_2)
    monta(clave, m)
    muda(clave, parent, casa, arboles, alfombras, tablero, pajaro)
    llega(clave, m, falta, seco, vieja, piloto(vieja))
    renueva(clave, parent, m, casa, tablero, pajaro)
    clave.aplica()
    return dict(ACCIONES)
