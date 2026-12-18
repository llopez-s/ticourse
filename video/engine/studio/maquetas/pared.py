"""Dos fachadas con la misma mancha (analogía, «imagen · supuesto»).

A la izquierda, una tienda en marfil con escaparate, toldo y una caja registradora grande. A la derecha, un edificio
público en porcelana con columnas. En cada muro hay una mancha de pintura coral, idéntica.

- `rebota`: la multa gigante vuela hasta el edificio público, choca con la puerta y cae plana al suelo.
- `multa`: (corte) la inspectora mira la mancha de la tienda, pega la multa en el escaparate y salen las monedas.
- `declara`: (corte) ante el edificio guarda la multa, cuelga una placa enorme y deja el cubo y el rodillo.
- `corrige`: (corte) la placa sigue ahí; una persona tapa la mancha con el rodillo y a otra la llaman desde la puerta.
- `mide`: (corte, las dos manchas otra vez) la misma plantilla encaja en las dos, con la multa y la placa a la vista.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas, en la pose anterior a la siguiente)
  rebota     1 la multa vuela desde la tienda y se para ante la puerta (9)                  reposo 9-10
            11 coge impulso (12), choca (14), tiembla todo y sale rebotada (18)             reposo 20
            21 cae planeando y queda plana en el suelo (25)                                 reposo 27-30
  multa     31 la inspectora repasa la mancha con la lupa                                   reposo 39-40
            41 sube la multa de detrás del mostrador (43) y la pega con un golpe (46)       reposo 49-50
            51 se abre la caja (52) y ruedan siete monedas hasta tumbarse (56)              reposo 57-60
  declara   61 dobla la multa (66) y la guarda en la cartera (70)                           reposo 72
            73 saca la placa (75), la cuelga (80) y se enciende el foco (81)                reposo 83
            84 saca el cubo de entre los edificios (86) y lo deja al pie (90)               reposo 91-94
  corrige   95 leen la placa; una persona coge el rodillo (99) y lo levanta                 reposo 104-105
           106 tres pasadas y la mancha queda tapada (109, 112, 115)                        reposo 115-116
           117 se abre la puerta (119); la llaman (121) y entra (124)                       reposo 125-128
  mide     129 la plantilla encaja en la primera mancha y se pone en menta (135)            reposo 136-137
           138 se iluminan la caja (139) y la placa (142): dos respuestas distintas         reposo 145-146
           147 la empuja, rueda sola y encaja igual en la segunda (151)                     reposo 153-155

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, hypot, pi, radians as deg, sin, sqrt
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring
from props import rims, shade, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (7.4, 1.2, -10, 19)
ACCIONES = dict(rebota=[1, 30], multa=[31, 60], declara=[61, 94], corrige=[95, 128], mide=[129, 155])
# El choque; la multa pegada; la placa colgada; el foco; el cubo en su sitio; la pintura; el encaje.
LATE_ANCHORS = {"rebota": 14, "multa": 46, "placa": 80, "declara": 81, "cubo": 90, "corrige": 115, "mide": 151}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "mancha1": (-2.1533, 0.7452, 1.35),
    "mancha2": (0.6632, 0.2486, 1.35),
    "caja": (-0.8927, -0.1675, 1.15),
    "placa": (0.6398, 0.202, 2.17),
    "cubo": (0.3361, -0.9732, 0.55),
    "foco": (0.0, 0.0, 1.35),
    "rebota": (1.8697, -0.482, 1.5),
    "multa": (-0.9101, 0.4245, 1.65),
    "declara": (0.5755, -0.1624, 2.93),
    "corrige": (0.968, 0.1339, 0.95),
    "mide": (0.4385, 0.1258, 1.92),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["mide"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

MARFIL, MARFIL_2 = "#f5e6c4", "#dfc592"
PIEL, PIEL_2 = "#be7556", "#e0ab86"
PELO, PELO_2 = "#332435", "#5b3a29"
LUZ = "#ffdf9e"  # interiores encendidos
E, ALTA = 1.0, 1.2  # escala de las personas y de la inspectora

MURO = 0.40  # plano de las dos fachadas
MANCHA_1, MANCHA_2 = (-2.25, MURO, 1.35), (0.61, MURO, 1.35)
CAJA = (-0.85, -0.12)
PLACA, PLACA_W, PLACA_H = (0.595, 0.36, 2.17), 0.9, 0.56
PUERTA_X, ALTO_P = 1.925, 0.5  # centro de la puerta y suelo del pórtico
CARTERA = (PUERTA_X - 0.15, -0.95)
MULTA_W, MULTA_H, GIGANTE = 0.6, 0.66, 1.7
RAIL, RAIL_Y = 1.92, 0.2  # altura y plano del carril de la plantilla
ASA = 0.43  # del centro de la plantilla a cada asa
CUBO_PIE = (0.5, -0.72)
MANGO = 1.05


# Geometría y tiempo --------------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def unidad(v):
    n = max(largo(v), 1e-9)
    return tuple(c / n for c in v)


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    x, y, z = unidad(v)
    return (acos(max(-1, min(1, z))), 0.0, atan2(x, -y) if x * x + y * y > 1e-9 else 0.0)


def curva(*claves):
    """Valor por pose a partir de [(pose, valor, llegada)]. Llegada: "s" suave, "a" acelera, "d" frena, "l" recta."""
    formas = dict(s=lambda t: t * t * (3 - 2 * t), a=lambda t: t * t, d=lambda t: t * (2 - t), l=lambda t: t)

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a, *_), (f1, b, *forma) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(a, b, formas[forma[0] if forma else "s"]((f - f0) / (f1 - f0)))
        return claves[-1][1]

    return valor


def por_accion(*partes):
    """Una función de la pose por acción, en su orden: en cada corte se salta de una a otra. Cada parte es una lista
    de claves, un valor fijo o una función."""
    def funcion(p):
        if isinstance(p, list):
            return curva(*p)
        return p if callable(p) else lambda f: p

    partes = [funcion(p) for p in partes]
    finales = [b for _, b in ACCIONES.values()]
    return lambda f: partes[next(i for i, b in enumerate(finales) if f <= b)](f)


def viaje(*claves):
    """Como `curva`, con puntos que pueden moverse: cada valor es un punto o una función de la pose."""
    return lambda f: curva(*[(a, b(f) if callable(b) else b, *r) for a, b, *r in claves])(f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def redondea(puntos_, radio):
    """Línea quebrada con los codos en curva: muchos puntos seguidos."""
    sale = [puntos_[0]]
    for a, b, c in zip(puntos_, puntos_[1:], puntos_[2:]):
        u, v = suma(a, b, -1), suma(c, b, -1)
        r = min(radio, largo(u) * 0.49, largo(v) * 0.49)
        p, q = suma(b, unidad(u), r), suma(b, unidad(v), r)
        sale += [mezcla(mezcla(p, b, t / 8), mezcla(b, q, t / 8), t / 8) for t in range(9)]
    return sale + [puntos_[-1]]


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada acción."""

    def limpio(v):
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [valor(f) for f in range(1, FIN + 1)]
    if campo == "rotation_euler":  # siempre por el camino corto: sin vueltas enteras entre dos poses
        for k in range(1, FIN):
            v[k] = tuple(b - 2 * pi * round((b - a) / (2 * pi)) for a, b in zip(v[k - 1], v[k]))
    v = [limpio(x) for x in v]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: 1 if any(a <= f <= b for a, b in tramos) else HIDE)


def enciende(ob, *tramos, salto=(0.5, 1.15, 0.96, 1)):
    """Solo se ve en los tramos [(primera pose, última, con salto)]. Con salto, al encenderse crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona` y cadera, rodillas, codos y cuello articulados. La raíz está en
    la cadera: de pie, su altura sale del pie más bajo; sentada, la da el asiento. Cada mano va a un punto de la escena,
    así toca lo que lleva."""

    HUESO = 0.23

    def __init__(self, parent, nombre, chaqueta, pelo, piel=PIEL, escala=E, detalle=ice):
        self.e = escala
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, (0, 0, -0.48 * escala), Z, escala)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Muslo", c, (s * 0.1, 0, 0.48))
            ball(p, Z, 0.09, CARA)
            cyl(p, (0, 0, -0.12), 0.08, 0.24, CARA, 0.02, top=0.09)
            r = group("Pantorrilla", p, (0, 0, -0.24))
            ball(r, Z, 0.08, CARA)
            cyl(r, (0, 0, -0.1), 0.074, 0.2, CARA, 0.02, top=0.08)
            box(r, (0, -0.04, -0.2), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append((p, r))
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0, suelo=lambda f: S, asiento=None, piernas=None):
        """sitio (x, y) de pie, giro, inclinación, punto de la escena al que mira, apertura de piernas y altura del
        suelo. `asiento(f)`: (cuánto está sentada, punto de la cadera). `piernas(f)`: muslo y rodilla, sentada."""
        self.giro, self.inclina = giro, inclina

        def angulos(f, s):
            m = s * paso(f)
            k = abs(m) * (0.9 if m < 0 else 0.25)
            t = asiento(f)[0] if asiento else 0
            return mezcla((m, k), piernas(f), t) if piernas and t else (m, k)

        def hondo(f, s):
            m, k = angulos(f, s)
            a = deg(m - k)
            return 0.24 * cos(deg(m)) + 0.24 * cos(a) + max(-0.16 * sin(a), 0.08 * sin(a))

        def cadera(f):
            t, p = asiento(f) if asiento else (0, None)
            if t >= 1:
                return p
            de_pie = (*sitio(f), suelo(f) + self.e * max(hondo(f, -1), hondo(f, 1)))
            return mezcla(de_pie, p, t) if t else de_pie

        self.cadera = cadera
        graba(self.raiz, "location", cadera)
        graba(self.raiz, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-68, min(68, degrees(atan2(x, -y))))
            return (deg(max(-28, min(28, degrees(atan2(1.13 - z, hypot(x, y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, (p, r) in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(-angulos(f, s)[0] - inclina(f)), 0, 0))
            graba(r, "rotation_euler", lambda f, s=s: (deg(angulos(f, s)[1]), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar, con el origen entre los pies) en la escena."""
        return suma(self.cadera(f), gira((self.e * p[0], self.e * p[1], self.e * (p[2] - 0.48)), self.vuelta(f)))

    def dentro(self, p, f):
        """Punto de la escena en el cuerpo: la inversa de `punto`."""
        r = self.vuelta(f)
        x, y, z = gira(gira(suma(p, self.cadera(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return (x / self.e, y / self.e, z / self.e + 0.48)

    def mano(self, i, destino, codo=(0.8, 0.25, -0.55)):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la derecha; 1, la izquierda). `codo`: hacia dónde
        dobla, con x hacia fuera."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            d = suma(self.dentro(destino(f), f), hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = (s * codo[0], codo[1], codo[2])
            fuera = unidad(suma(fuera, u, -sum(a * b for a, b in zip(fuera, u))))
            c = suma(suma(hombro, u, n / 2), fuera, sqrt(max(h * h - n * n / 4, 0)))
            return c, rumbo_a(suma(c, hombro, -1)), rumbo_a(suma(suma(hombro, u, n), c, -1)), k

        brazo, ante = self.brazos[i]
        graba(brazo, "rotation_euler", lambda f: huesos(f)[1])
        graba(brazo, "scale", lambda f: (1, 1, huesos(f)[3]))
        graba(ante, "location", lambda f: huesos(f)[0])
        graba(ante, "rotation_euler", lambda f: huesos(f)[2])
        graba(ante, "scale", lambda f: (1, 1, huesos(f)[3]))


# La mancha -------------------------------------------------------------------------------------------

# Cápsulas (x, z de un extremo, z del otro, radio), medidas desde el centro: gotas redondas y chorretones.
GOTAS = [
    (0, 0, 0, 0.26), (-0.2, 0.08, 0.08, 0.16), (0.2, 0.09, 0.09, 0.15), (0.09, -0.14, -0.14, 0.17),
    (-0.09, 0.2, 0.2, 0.13), (0.12, 0.23, 0.23, 0.1), (-0.17, -0.08, -0.36, 0.05), (0.04, -0.2, -0.45, 0.055),
    (0.21, -0.1, -0.3, 0.04),
]
SALPICADURAS = [(-0.43, 0.2, 0.035), (0.42, 0.23, 0.045), (-0.38, -0.14, 0.028), (0.36, -0.2, 0.03)]


def hacer_mancha(par, pos, color=coral, k=1.0, fondo=0.02, sueltas=True):
    """La mancha en relieve sobre un muro que mira a -y. Es la misma función para los dos muros y para la placa."""
    g = group("Mancha", par, pos, Z, (k, 1, k))
    for n, (x, z, z2, r) in enumerate(GOTAS):
        h = fondo + 0.0012 * n  # cada gota sobresale un pelo más: sin caras superpuestas
        cyl(g, (x, -h / 2, z), r, h, color, 0.006, FRONT, n=40)
        if z2 != z:
            box(g, (x, -h / 2, (z + z2) / 2), (2 * r, h, z - z2), color, 0.004)
            cyl(g, (x, -h / 2 - 0.003, z2), r * 1.12, h + 0.006, color, 0.008, FRONT, n=32)
    for x, z, r in SALPICADURAS if sueltas else ():
        cyl(g, (x, -0.011, z), r, 0.022, color, 0.006, FRONT, n=24)
    return g


def lejos_de_la_mancha(x, z, margen):
    """Distancia al borde de la mancha, con los rincones suavizados."""
    ds = [hypot(x - a, z - max(min(z, b), c)) - r - margen for a, b, c, r in GOTAS]
    d = ds[0]
    for e in ds[1:]:
        h = max(0.07 - abs(d - e), 0) / 0.07
        d = min(d, e) - h * h * 0.07 / 4
    return d


def contorno(margen=0.04, paso=0.022):
    """El borde de la mancha, recorrido a `margen` de distancia: la línea cerrada de la plantilla."""
    def pendiente(x, z):
        e = 1e-4
        a = lejos_de_la_mancha(x + e, z, margen) - lejos_de_la_mancha(x - e, z, margen)
        b = lejos_de_la_mancha(x, z + e, margen) - lejos_de_la_mancha(x, z - e, margen)
        n = max(hypot(a, b), 1e-9)
        return a / n, b / n

    x, z, pts = 0.0, 0.6, []
    for k in range(400):
        for _ in range(4):
            a, b = pendiente(x, z)
            d = lejos_de_la_mancha(x, z, margen)
            x, z = x - d * a, z - d * b
        if k > 20 and hypot(x - pts[0][0], z - pts[0][2]) < paso * 0.9:
            break
        pts.append((x, 0.0, z))
        a, b = pendiente(x, z)
        x, z = x + b * paso, z - a * paso
    return pts


# Los decorados ---------------------------------------------------------------------------------------


def hacer_tienda(escena):
    g = group("Tienda", escena)
    box(g, (-2.2, MURO + 0.32, 1.55), (1.2, 0.64, 2.4), MARFIL, 0.02)
    box(g, (-0.95, MURO + 0.32, 0.65), (1.3, 0.64, 0.6), MARFIL, 0.02)
    box(g, (-0.95, MURO + 0.32, 2.45), (1.3, 0.64, 0.6), MARFIL, 0.02)
    box(g, (-0.36, MURO + 0.32, 1.55), (0.12, 0.64, 1.2), MARFIL, 0.02)
    box(g, (-1.01, MURO + 0.56, 1.55), (1.2, 0.06, 1.2), lit(LUZ, 0.75), 0.01)
    # Escaparate: dos baldas con género y el marco.
    for z in (1.02, 1.52):
        box(g, (-1.01, MURO + 0.3, z), (1.16, 0.34, 0.04), MARFIL_2, 0.01)
    for x, z, alto, color in ((-1.42, 1.04, 0.3, CELESTE), (-1.18, 1.04, 0.2, gold), (-0.72, 1.04, 0.34, violet),
                              (-1.4, 1.54, 0.2, gold), (-0.6, 1.54, 0.3, CELESTE), (-0.8, 1.54, 0.18, co)):
        box(g, (x, MURO + 0.28, z + alto / 2), (0.17, 0.16, alto), color, 0.025)
        box(g, (x, MURO + 0.28, z + alto), (0.07, 0.07, 0.07), PORCELANA, 0.02)
    for x in (-1.585, -0.435):
        box(g, (x, MURO - 0.005, 1.55), (0.06, 0.07, 1.26), CELESTE, 0.014)
    for z in (0.95, 2.15):
        box(g, (-1.01, MURO - 0.005, z), (1.21, 0.075, 0.06), CELESTE, 0.014)
    box(g, (-1.01, MURO - 0.04, 0.9), (1.3, 0.14, 0.05), PORCELANA, 0.014)
    # Toldo a rayas, con su faldón.
    for k in range(7):
        x = -1.6 + 0.195 * k
        color = CELESTE if k % 2 == 0 else PORCELANA
        box(g, (x, 0.13, 2.46), (0.193, 0.6, 0.035), color, 0.01, (deg(32.6), 0, 0))
        box(g, (x, -0.128, 2.24), (0.193, 0.03, 0.13), color, 0.01)
        cyl(g, (x, -0.128, 2.175), 0.094, 0.03, color, 0.008, FRONT, n=32)
    for x in (-1.69, -0.335):
        line(g, [(x, MURO, 2.2), (x, -0.1, 2.28)], 0.014, rims)
    # Zócalo, cornisa y el cartel: una bolsa de la compra.
    box(g, (-2.2, MURO - 0.015, 0.43), (1.2, 0.07, 0.16), MARFIL_2, 0.014)
    box(g, (-1.55, MURO + 0.3, 2.79), (2.56, 0.74, 0.1), PORCELANA, 0.025)
    box(g, (-1.55, MURO + 0.3, 2.72), (2.52, 0.7, 0.06), MARFIL_2, 0.014)
    for k in range(3):
        box(g, (-2.6 + 0.4 * k, MURO + 0.32, 2.87), (0.22, 0.5, 0.06), MARFIL_2, 0.014)
    bolsa = group("Bolsa", g, (-1.1, MURO + 0.22, 2.84))
    box(bolsa, (0, 0, 0.19), (0.36, 0.2, 0.36), CELESTE, 0.03)
    box(bolsa, (0, -0.102, 0.12), (0.36, 0.01, 0.07), PORCELANA, 0.004)
    ring(bolsa, (0, -0.06, 0.38), 0.085, 0.016, gold, a0=0, a1=pi, rot=FRONT)
    hacer_mancha(g, MANCHA_1)
    return g


def hacer_caja(escena):
    """Mostrador y caja registradora, con el cajón que se abre y el brillo que la señala."""
    g = group("Caja registradora", escena, (*CAJA, S))
    box(g, (0, 0, 0.24), (0.78, 0.46, 0.48), MARFIL_2, 0.02)
    for x in (-0.25, 0, 0.25):
        box(g, (x, -0.235, 0.24), (0.2, 0.02, 0.34), MARFIL, 0.012)
    box(g, (0, 0, 0.495), (0.84, 0.52, 0.04), PORCELANA, 0.014)
    box(g, (0, 0.04, 0.655), (0.64, 0.36, 0.28), CARA, 0.03)
    box(g, (0, 0.045, 0.8), (0.67, 0.39, 0.03), brass(), 0.01)
    tabla = group("Teclado", g, (0, -0.02, 0.83), (deg(24), 0, 0))
    box(tabla, (0, 0, 0), (0.58, 0.28, 0.06), shade, 0.02)
    for a in range(4):
        for b in range(3):
            color = (PORCELANA, PORCELANA, PORCELANA, amber)[a]
            cyl(tabla, (-0.2 + 0.133 * a, -0.085 + 0.085 * b, 0.045), 0.034, 0.04, color, 0.01, n=20)
    box(g, (0, 0.17, 0.86), (0.1, 0.06, 0.1), CARA, 0.014)
    box(g, (0, 0.15, 0.94), (0.46, 0.09, 0.1), CARA, 0.024)
    for k in range(4):
        box(g, (-0.15 + 0.1 * k, 0.102, 0.94), (0.065, 0.012, 0.05), lit(amber, 1.4), 0.006)
    line(g, [(0.32, 0.04, 0.66), (0.375, 0.04, 0.66), (0.375, -0.04, 0.82)], 0.018, rims)
    ball(g, (0.375, -0.045, 0.84), 0.04, amber, n=20)
    cajon = group("Cajón", g, (0, -0.14, 0.62))
    box(cajon, (0, -0.015, 0), (0.56, 0.04, 0.15), gold, 0.014)
    box(cajon, (0, 0.13, -0.06), (0.5, 0.28, 0.02), rims, 0.006)
    for s in (-1, 1):
        box(cajon, (s * 0.245, 0.13, -0.015), (0.015, 0.28, 0.09), rims, 0.004)
    for k in range(3):
        for a in range(3):
            cyl(cajon, (-0.16 + 0.16 * k, 0.1, -0.035 + 0.024 * a), 0.07, 0.022, brass(), 0.005, n=28)
    line(cajon, [(-0.09, -0.035, 0), (-0.09, -0.07, 0), (0.09, -0.07, 0), (0.09, -0.035, 0)], 0.013, CARA)
    graba(cajon, "location", por_accion(
        (0, -0.14, 0.62),
        viaje((51, (0, -0.14, 0.62)), (52, (0, -0.4, 0.62), "d"), (53, (0, -0.35, 0.62)), (54, (0, -0.37, 0.62))),
        (0, -0.14, 0.62), (0, -0.14, 0.62), (0, -0.37, 0.62)))
    brillo = group("Brillo de la caja", g, (0, 0, 0.75))
    for t in (20, 50, 130, 160, 200, -20):
        t = deg(t)
        box(brillo, (0.54 * cos(t), -0.02, 0.4 * sin(t)), (0.12, 0.025, 0.035), lit(amber, 2.6), 0.008, (0, -t, 0))
    enciende(brillo, (139, FIN, True))


def hacer_edificio(escena):
    """El edificio público. Devuelve su grupo y las dos hojas de la puerta."""
    g = group("Edificio", escena)
    # Ala del muro manchado.
    box(g, (0.61, MURO + 0.32, 1.535), (0.98, 0.64, 2.37), PORCELANA, 0.02)
    box(g, (0.61, MURO - 0.015, 0.43), (0.98, 0.07, 0.16), NIEBLA, 0.014)
    box(g, (0.61, MURO + 0.3, 2.77), (1.04, 0.72, 0.1), CELESTE, 0.025)
    # Pórtico: podio, escalón, fondo encendido y frente con hueco.
    box(g, (PUERTA_X, 0.4, S + 0.075), (1.65, 1.1, 0.15), NIEBLA, 0.014)
    box(g, (PUERTA_X, -0.24, S + 0.0375), (1.65, 0.2, 0.075), PORCELANA, 0.012)
    box(g, (PUERTA_X, 0.91, 1.45), (1.6, 0.06, 1.9), lit(LUZ, 0.8), 0.01)
    for s in (-1, 1):
        box(g, (PUERTA_X + s * 0.78, 0.54, 1.44), (0.08, 0.78, 1.88), PORCELANA, 0.014)
        box(g, (PUERTA_X + s * 0.61, 0.17, 1.44), (0.4, 0.08, 1.88), PORCELANA, 0.014)
        box(g, (PUERTA_X + s * 0.425, 0.125, 1.26), (0.045, 0.05, 1.54), CELESTE, 0.01)
        for x in (0.515, 0.715):
            cyl(g, (PUERTA_X + s * x, 0.02, 1.43), 0.082, 1.7, PORCELANA, 0.01, n=20, top=0.07)
            for k in range(5):
                a = deg(-90 + 36 * (k - 2))
                cyl(g, (PUERTA_X + s * x + 0.078 * cos(a), 0.02 + 0.078 * sin(a), 1.43), 0.009, 1.5, NIEBLA, 0.002, n=8)
            box(g, (PUERTA_X + s * x, 0.02, 0.54), (0.2, 0.21, 0.08), NIEBLA, 0.014)
            box(g, (PUERTA_X + s * x, 0.02, 2.32), (0.19, 0.2, 0.1), gold, 0.02)
    box(g, (PUERTA_X, 0.17, 2.2), (0.84, 0.08, 0.36), PORCELANA, 0.014)
    box(g, (PUERTA_X, 0.125, 2.04), (0.9, 0.05, 0.05), CELESTE, 0.01)
    box(g, (PUERTA_X, 0.42, 2.47), (1.74, 1.08, 0.2), PORCELANA, 0.02)
    box(g, (PUERTA_X, -0.122, 2.47), (1.6, 0.02, 0.05), CELESTE, 0.006)
    # Frontón: tímpano por hiladas, oculto tras las dos vertientes.
    for k in range(10):
        ancho = 1.6 * (1 - (k + 0.6) / 10.4)
        box(g, (PUERTA_X, 0.44, 2.57 + 0.054 * (k + 0.5)), (ancho, 0.9, 0.056), NIEBLA, 0.002)
    for s in (-1, 1):
        box(g, (PUERTA_X + s * 0.425, 0.42, 2.87), (1.07, 1.08, 0.09), CELESTE, 0.02, (0, s * deg(33.5), 0))
    cyl(g, (PUERTA_X, -0.025, 2.75), 0.12, 0.04, brass(), 0.01, FRONT, n=36)
    ring(g, (PUERTA_X, -0.05, 2.75), 0.085, 0.01, MARFIL, rot=FRONT)
    hojas = []
    for s in (-1, 1):
        h = group("Hoja de la puerta", g, (PUERTA_X + s * 0.4, 0.17, ALTO_P))
        box(h, (-s * 0.2, 0, 0.755), (0.399, 0.05, 1.49), "#3d7fc0", 0.014)
        for z, alto in ((0.4, 0.5), (1.08, 0.62)):
            box(h, (-s * 0.198, -0.028, z), (0.25, 0.015, alto), CELESTE, 0.012)
        ball(h, (-s * 0.34, -0.06, 0.72), 0.034, brass(), n=20)
        hojas.append(h)
    return g, hojas


def hacer_foco(escena):
    """Foco de la cornisa, que alumbra la placa. Devuelve la luz."""
    sitio = (PLACA[0], -0.06, 2.93)
    g = group("Foco", escena, sitio)
    line(g, [(0, 0.5, -0.12), (0, 0.25, 0.03), (0, 0, 0.05)], 0.02, CARA)
    t = group("Pantalla", g, Z, rumbo_a(suma(PLACA, sitio, -1)))
    cyl(t, (0, 0, 0.03), 0.06, 0.2, CARA, 0.014, n=32, top=0.105)
    cyl(t, (0, 0, 0.125), 0.09, 0.012, NIEBLA, 0.004, n=32)
    luz = group("Foco encendido", t)
    cyl(luz, (0, 0, 0.14), 0.098, 0.02, lit(LUZ, 3.0), 0.005, n=32)
    return luz


def hacer_palomas(escena):
    """Dos palomas en las cornisas: saltan con el choque."""
    for k, (x, y, z, giro) in enumerate(((0.3, 0.3, 2.82, 50), (-0.55, 0.3, 2.84, -40))):
        g = group("Paloma", escena, (x, y, z), (0, 0, deg(giro)))
        ball(g, (0, 0.02, 0.085), (0.06, 0.1, 0.06), NIEBLA, n=20)
        ball(g, (0, -0.07, 0.15), 0.042, shade, n=18)
        box(g, (0, 0.13, 0.085), (0.05, 0.1, 0.018), shade, 0.006, (deg(-12), 0, 0))
        box(g, (0, -0.118, 0.148), (0.016, 0.03, 0.014), amber, 0.004)
        for s in (-1, 1):
            cyl(g, (s * 0.022, 0.0, 0.02), 0.007, 0.05, amber, 0.002, n=8)
            ala = group("Ala", g, (s * 0.05, 0.02, 0.11))
            box(ala, (s * 0.045, 0.02, 0), (0.1, 0.1, 0.014), rims, 0.006)
            abre = curva((14, 80), (15, -35), (16, 40), (17, -35), (18, 40), (20, 80))
            graba(ala, "rotation_euler", lambda f, s=s: (0, s * deg(abre(f) if f <= 30 else 80), 0))
        salto = curva((13 + k, 0), (16 + k, 0.2, "d"), (19 + k, 0, "a"))
        graba(g, "location", lambda f, b=(x, y, z), j=salto: (b[0], b[1], b[2] + (j(f) if f <= 30 else 0)))


# Las cosas que se llevan -------------------------------------------------------------------------------


def hacer_multa(escena):
    """La multa: marfil, banda coral, renglones y sello. Se dobla por la mitad hacia quien mira."""
    g = group("Multa", escena)
    tapa = group("Mitad de arriba", g, (0, -0.02, 0))
    m = MULTA_H / 2
    for donde, y, z in ((g, 0, -m / 2), (tapa, 0.02, m / 2)):
        box(donde, (0, y, z), (MULTA_W, 0.03, m), "#fff6df", 0.006)
    box(tapa, (0, 0.002, m - 0.065), (MULTA_W, 0.016, 0.13), coral, 0.004)
    for k, largo_ in enumerate((0.44, 0.36)):
        box(tapa, (-0.25 + largo_ / 2, 0.003, m - 0.19 - 0.07 * k), (largo_, 0.012, 0.026), CARA, 0.004)
    for k, largo_ in enumerate((0.44, 0.24, 0.24)):
        box(g, (-0.25 + largo_ / 2, -0.016, -0.06 - 0.07 * k), (largo_, 0.012, 0.026), CARA, 0.004)
    cyl(g, (0.17, -0.02, -0.2), 0.075, 0.025, brass(), 0.006, FRONT, n=32)
    for s in (-1, 1):
        box(g, (0.17 + s * 0.03, -0.014, -0.27), (0.04, 0.01, 0.08), coral, 0.004, (0, s * deg(-14), 0))
    graba(g, "location", multa_en)
    graba(g, "rotation_euler", multa_rot)
    graba(g, "scale", multa_k)
    graba(tapa, "rotation_euler", lambda f: (deg(multa_dobla(f)), 0, 0))


def _vuelo(f):
    t = max(0, min(1, (f - 2) / 7))
    t = t * t * (3 - 2 * t)
    return (-1.1 + 2.9 * t, -1.0, 1.5 + 1.5 * t * (1 - t))


_choque = (PUERTA_X, -0.15, 1.42)
PEGADA = (-0.97, 0.31, 1.55)
_dentro = (CARTERA[0], CARTERA[1], 0.93)
multa_en = por_accion(
    viaje((1, _vuelo), (10, _vuelo, "l"), (11, _vuelo, "l"), (12, (1.85, -1.3, 1.5)), (14, _choque, "a"),
          (15, _choque), (18, (1.5, -1.2, 2.0), "d"), (20, (1.45, -1.25, 1.92)), (21, (1.45, -1.25, 1.92)),
          (23, (1.62, -1.2, 1.35), "l"), (25, (1.4, -1.3, S + 0.04), "l"), (26, (1.4, -1.3, S + 0.09)),
          (27, (1.4, -1.3, S + 0.04))),
    viaje((31, (-0.9, 0.27, 0.72)), (42, (-0.9, 0.27, 0.72)), (44, (-0.99, 0.24, 1.6)), (46, PEGADA, "a")),
    viaje((61, (CARTERA[0], CARTERA[1], 1.29)), (66, (CARTERA[0], CARTERA[1], 1.38)),
          (67, (CARTERA[0], CARTERA[1], 1.5)), (70, _dentro)),
    _dentro, PEGADA)
_multa_rot = por_accion(
    viaje((1, (6, -8, 0)), (2, (6, -8, 0)), (5, (12, 16, -10)), (9, (0, 0, 0)), (11, (0, 0, 0)), (12, (-16, 0, 0)),
          (14, (0, 0, 0), "a"), (15, (0, 4, 0)), (18, (-34, -22, 6), "d"), (20, (-28, -14, 4)), (21, (-28, -14, 4)),
          (23, (-58, 18, 8)), (25, (-90, 0, 12)), (26, (-86, 0, 12)), (27, (-90, 0, 12))),
    viaje((31, Z), (42, Z), (43, (0, -5, 0)), (46, (0, -2.5, 0))), Z, Z, (0, -2.5, 0))
multa_dobla = por_accion(
    [(1, 6), (4, 16), (9, 4), (11, 4), (12, -8), (14, 3), (15, 48), (17, -6), (19, 16), (20, 10), (21, 10), (23, -5),
     (25, 14), (27, 2)],
    [(31, 2), (41, 2), (43, 12), (45, 14), (46, 0)], [(61, 4), (63, -3), (66, 168)], 168, 0)
multa_k = por_accion(GIGANTE, 1, lambda f: 1 if f <= 71 else HIDE, HIDE, 1)


def multa_rot(f):
    return tuple(deg(a) for a in _multa_rot(f))


def en_multa(x, z, y=-0.05):
    """Punto de la multa (mitad de abajo) en la escena."""
    return lambda f: suma(multa_en(f), gira((x, y, z), multa_rot(f)))


def en_tapa(x, z, y=-0.02):
    """Punto de la mitad que se dobla, en la escena."""
    def donde(f):
        p = suma((0, -0.02, 0), gira((x, y, z), (deg(multa_dobla(f)), 0, 0)))
        return suma(multa_en(f), gira(p, multa_rot(f)))

    return donde


def hacer_monedas(escena):
    """Siete monedas que saltan del cajón, ruedan y se tumban."""
    finales = [(-2.35, -0.75), (-1.95, -1.2), (-0.2, -1.2), (-1.5, -0.85), (-0.5, -0.8), (-1.3, -1.45), (-0.8, -1.2)]
    r, boca = 0.135, (CAJA[0], CAJA[1] - 0.45, S + 0.62)
    for k, (x, y) in enumerate(finales):
        g = group("Moneda", escena)
        c = group("Canto", g)
        cyl(c, Z, r, 0.035, brass(), 0.008, n=40)
        for s in (-1, 1):
            cyl(c, (0, 0, s * 0.0165), r * 0.76, 0.008, MARFIL_2, 0.002, n=36)
            box(c, (0, 0, s * 0.02), (r * 0.3, r * 0.9, 0.008), brass(), 0.003)
        t0 = 51.2 + 0.2 * k
        cae = (mezcla(boca[0], x, 0.35), mezcla(boca[1] - 0.1, y, 0.35))
        rumbo = atan2(y - cae[1], x - cae[0])
        tumba = curva((t0 + 3.2, 90), (t0 + 4.1, -8, "a"), (t0 + 4.5, 0))

        def llano(f, t0=t0, cae=cae, fin=(x, y)):
            if f < t0 + 1.2:
                return mezcla(boca[:2], cae, max(0, (f - t0) / 1.2))
            return curva((t0 + 1.2, cae), (t0 + 3.8, fin, "d"))(f)

        def donde(f, t0=t0, llano=llano, tumba=tumba, fin=(x, y)):
            if f > 60:
                return (*fin, S + 0.02)
            t = max(0, min(1, (f - t0) / 1.2))
            a = deg(tumba(f))
            return (*llano(f), mezcla(boca[2], S + r * abs(sin(a)) + 0.02 * abs(cos(a)), t) + 1.4 * t * (1 - t))

        def rueda(f, llano=llano):
            p = llano(min(f, 60))
            return (0, 0, -hypot(p[0] - boca[0], p[1] - boca[1]) / r)

        graba(g, "location", donde)
        graba(g, "rotation_euler", lambda f, a=rumbo, t=tumba: (deg(t(f) if f <= 60 else 0), 0, a))
        graba(c, "rotation_euler", rueda)
        graba(g, "scale", lambda f, t0=t0: 1 if t0 <= f <= 60 or f >= 129 else HIDE)


def hacer_cartera(escena):
    """La cartera violeta de la inspectora, abierta por arriba: guarda la multa y de ella sale la placa."""
    g = group("Cartera", escena, (*CARTERA, S))
    oscuro = "#6f55bd"
    for y in (-0.105, 0.105):
        box(g, (0, y, 0.34), (1.1, 0.03, 0.66), violet, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.54, 0, 0.33), (0.03, 0.2, 0.62), oscuro, 0.01)
        box(g, (s * 0.3, -0.127, 0.34), (0.08, 0.016, 0.62), oscuro, 0.006)
        box(g, (s * 0.3, -0.14, 0.5), (0.11, 0.02, 0.08), brass(), 0.01)
    box(g, (0, 0, 0.03), (1.1, 0.22, 0.05), oscuro, 0.014)
    line(g, redondea([(-0.14, -0.13, 0.56), (-0.14, -0.17, 0.44), (0.14, -0.17, 0.44), (0.14, -0.13, 0.56)], 0.05),
         0.018, brass())
    visible(g, (61, 94))


_placa_hueco = (CARTERA[0], CARTERA[1], S + 0.35)
placa_en = por_accion(PLACA, PLACA, viaje(
    (61, _placa_hueco), (74, _placa_hueco), (75, (CARTERA[0], -1.02, 1.5)), (77, (0.55, -0.62, 1.62), "a"),
    (79, (PLACA[0], 0.27, 2.2), "d"), (80, PLACA, "a")), PLACA, PLACA)


def placa_giro(f):
    """La placa mira siempre a quien la lleva: sale de espaldas y gira con la inspectora."""
    return curva((73, 180), (74, 180), (77, 85), (79, 0))(f) if 61 <= f < 79 else 0


def hacer_placa(escena):
    """La placa de latón: la mancha en relieve, unos renglones y cuatro tornillos. Sin letras."""
    g = group("Placa", escena)
    box(g, Z, (PLACA_W, 0.04, PLACA_H), brass(), 0.014)
    box(g, (0, -0.022, 0), (PLACA_W - 0.1, 0.012, PLACA_H - 0.1), "#f0c987", 0.008)
    hacer_mancha(g, (-0.24, -0.028, 0.03), CARA, 0.4, 0.014, False)
    for k, largo_ in enumerate((0.4, 0.4, 0.26)):
        box(g, (0.02 + largo_ / 2, -0.032, 0.1 - 0.1 * k), (largo_, 0.014, 0.034), CARA, 0.006)
    for s in (-1, 1):
        for z in (-1, 1):
            cyl(g, (s * (PLACA_W / 2 - 0.028), -0.024, z * (PLACA_H / 2 - 0.028)), 0.016, 0.016, CARA, 0.004, FRONT,
                n=14)
    brillo = group("Brillo de la placa", g)
    for s in (-1, 1):
        box(brillo, (0, -0.02, s * (PLACA_H / 2 + 0.012)), (PLACA_W + 0.05, 0.036, 0.026), lit(amber, 2.2), 0.006)
        box(brillo, (s * (PLACA_W / 2 + 0.012), -0.02, 0), (0.026, 0.036, PLACA_H + 0.05), lit(amber, 2.2), 0.006)
    graba(g, "location", placa_en)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(placa_giro(f))))
    visible(g, (72, 155))
    return brillo


cubo_en = por_accion((*CUBO_PIE, S), (*CUBO_PIE, S), viaje(
    (61, (-0.09, 0.56, S)), (86, (-0.09, 0.56, S)), (87, (-0.09, 0.28, S + 0.12)), (88, (0.1, -0.25, S + 0.16)),
    (89, (0.45, -0.68, S + 0.12)), (90, (*CUBO_PIE, S), "a")), (*CUBO_PIE, S), (*CUBO_PIE, S))


def hacer_cubo(escena):
    """Cubo con asa; de él sale el rodillo."""
    g = group("Cubo", escena)
    cyl(g, (0, 0, 0.15), 0.16, 0.29, CELESTE, 0.014, n=36, top=0.2)
    cyl(g, (0, 0, 0.292), 0.185, 0.012, "#ffffff", 0.004, n=36)
    ring(g, (0, 0, 0.3), 0.2, 0.014, PORCELANA)
    ring(g, (0, 0, 0.28), 0.19, 0.01, rims, a0=0, a1=pi, rot=FRONT)
    graba(g, "location", cubo_en)
    visible(g, (85, 128))


# La inspectora ----------------------------------------------------------------------------------------

plantilla_x = por_accion(
    0, 0, 0, 0,
    [(129, -1.98), (130, -1.98), (134, MANCHA_1[0] - 0.03, "d"), (135, MANCHA_1[0]), (147, MANCHA_1[0]),
     (148, MANCHA_1[0] - 0.06), (151, MANCHA_2[0] + 0.03), (152, MANCHA_2[0])])


def asa(f):
    """El asa derecha de la plantilla, en la escena."""
    return (plantilla_x(f) + ASA, RAIL_Y - 0.05, MANCHA_1[2])


def anima_inspectora(escena):
    p = Persona(escena, "Inspectora", violet, PELO, PIEL_2, ALTA, "#6f55bd")
    ball(p.cabeza, (0, 0.16, 0.33), 0.085, PELO, n=20)
    cyl(p.cuerpo, (0.1, -0.2, 0.84), 0.042, 0.02, brass(), 0.006, FRONT, n=6)
    tras, junto, tramo = (CARTERA[0], -0.6), (PLACA[0], 0.03), (1.0, -0.62)
    cartera = (CARTERA[0], -1.6, 1.5)
    p.anda(
        sitio=por_accion(
            (-1.6, -0.1),
            [(31, (-1.6, -0.12)), (41, (-1.6, -0.12)), (42, (-1.54, -0.04)), (44, (-1.6, -0.08)), (51, (-1.6, -0.08)),
             (53, (-1.66, -0.14)),
             (55, (-1.62, -0.1))],
            [(61, tras), (75, tras), (77, tramo, "a"), (79, junto, "d"), (80, junto), (82, (-0.02, -0.5)),
             (84, (-0.02, -0.5)), (86, (-0.09, -0.02)), (87, (-0.1, -0.25), "l"), (88, (-0.12, -0.6), "l"),
             (89, (-0.02, -0.74), "d")],
            (-1.6, -0.1), (-1.55, -0.2)),
        giro=por_accion(
            0, [(31, -112), (41, -112), (43, 118), (51, 118), (53, 60)],
            [(61, 0), (74, 0), (77, -95), (79, -180), (80, -180), (82, -215), (84, -215), (86, -180), (87, -180),
             (89, -268), (90, -268), (91, -230)],
            0, [(129, -112), (138, -112), (140, 35), (144, 70), (147, 70), (148, 100), (150, 92), (152, 78)]),
        inclina=por_accion(
            0, [(31, 4), (33, 11), (38, 11), (39, 5), (41, 5), (42, 12), (43, 4), (45, -5), (46, 9, "a"), (48, 0),
                (51, 0),
                (52, -8, "d"), (55, 0)],
            [(61, 0), (63, -2), (66, 3), (67, -4), (70, 14), (72, 0), (73, 0), (74, 17), (75, -3), (77, 3), (79, -5),
             (80, 3), (82, -5), (84, -5), (86, 37), (87, 18), (88, 5), (90, 34), (91, 0)],
            0, [(129, 2), (134, 7), (136, 2), (138, 2), (140, -2), (147, -2), (148, -8), (149, 13, "a"), (152, 0)]),
        mira=por_accion(
            MANCHA_1,
            viaje((31, MANCHA_1), (41, MANCHA_1), (43, multa_en), (51, multa_en), (52, (*CAJA, 1.1)),
                  (55, (-1.3, -1.2, S))),
            viaje((61, cartera), (62, cartera), (64, multa_en), (70, multa_en), (72, cartera), (73, cartera),
                  (74, placa_en), (84, placa_en),
                  (86, cubo_en), (90, cubo_en), (91, MANCHA_2)),
            MANCHA_1,
            viaje((129, (-1.98, 0.3, 1.4)), (134, MANCHA_1), (138, MANCHA_1), (139, (*CAJA, 1.2)), (141, (*CAJA, 1.2)),
                  (143, PLACA), (147, PLACA), (148, asa), (150, asa), (152, MANCHA_2))),
        paso=por_accion(
            0, [(41, 0), (42, 14), (43, 0), (51, 0), (53, -10), (55, 0)],
            [(75, 0), (76, 22), (77, -22), (78, 18), (79, 0), (80, 0), (81, -18), (82, 0), (84, 0), (85, 18), (86, 6),
             (87, -18), (88, 14), (89, -10), (90, 0)],
            0, [(147, 0), (149, 16), (150, 16), (152, 0)]),
    )
    cuerpo = lambda x, y, z: lambda f: p.punto((x, y, z), f)
    cadera_0, cadera_1 = cuerpo(-0.3, -0.06, 0.5), cuerpo(0.3, -0.06, 0.5)
    jarra, alza_lupa = cuerpo(0.27, 0.02, 0.62), cuerpo(-0.34, -0.2, 0.66)

    def lupa_mano(f):  # la mano que pasea la lupa por la mancha
        t = max(0, min(1, (f - 32) / 6)) * 2 * pi
        return (-1.97 + 0.07 * cos(t), 0.12, 1.22 + 0.1 * sin(t))

    def en_placa(x, z):
        return lambda f: suma(placa_en(f), gira((x, -0.035, z), (0, 0, deg(placa_giro(f)))))

    def asa_cubo(f):
        return suma(cubo_en(f), (0, 0, 0.47))

    def apunta(q):
        h = cuerpo(0.24, -0.02, 0.86)
        return lambda f: suma(h(f), unidad(suma(q, h(f), -1)), 0.5)

    derecha = por_accion(
        cadera_0, viaje((31, lupa_mano), (41, lupa_mano), (43, alza_lupa)),
        viaje((61, en_multa(-0.28, -0.14)), (62, en_multa(-0.28, -0.14)), (63, en_tapa(-0.24, 0.3)),
              (66, en_tapa(-0.24, 0.3)), (67, en_multa(-0.2, 0.0)), (70, en_multa(-0.2, 0.0)), (72, cadera_0),
              (73, cadera_0), (74, en_placa(0.3, 0.27)), (75, en_placa(0.3, 0.1)), (76, en_placa(0.3, -0.27)),
              (80, en_placa(0.26, -0.27)), (82, cadera_0), (84, cadera_0), (86, asa_cubo), (90, asa_cubo),
              (91, cadera_0)),
        cadera_0, viaje((129, asa), (138, asa), (140, cadera_0)))
    izquierda = por_accion(
        cadera_1,
        viaje((31, jarra), (41, jarra), (42, en_multa(-0.28, 0.2)), (44, en_multa(-0.28, 0.02)),
              (46, en_multa(-0.22, 0.0)), (47, en_multa(-0.22, 0.0)), (49, cadera_1), (51, cadera_1),
              (53, cuerpo(0.34, -0.3, 0.9), "d"), (56, cadera_1)),
        viaje((61, en_multa(0.28, -0.14)), (66, en_multa(0.28, -0.14)), (67, en_multa(0.2, 0.0)),
              (70, en_multa(0.2, 0.0)), (72, cadera_1), (73, cadera_1), (74, en_placa(-0.3, 0.27)),
              (75, en_placa(-0.3, 0.1)), (76, en_placa(-0.3, -0.27)), (80, en_placa(-0.26, -0.27)), (82, cadera_1)),
        cadera_1,
        viaje((129, jarra), (138, jarra), (140, apunta((*CAJA, 1.1)), "d"), (141, apunta((*CAJA, 1.1))),
              (143, apunta(PLACA)), (147, apunta(PLACA)), (148, asa), (149, asa), (150, apunta(MANCHA_2)),
              (152, apunta(MANCHA_2))))
    p.mano(0, derecha)
    p.mano(1, izquierda)
    visible(p.raiz, (31, 94), (129, 155))
    lupa = group("Lupa", escena)
    cyl(lupa, (0, 0, 0.05), 0.022, 0.18, CARA, 0.008, n=18)
    ring(lupa, (0, 0, 0.27), 0.13, 0.022, brass(), rot=FRONT)
    ring(lupa, (0, 0, 0.27), 0.108, 0.006, lit(co, 1.4), rot=FRONT)
    graba(lupa, "location", derecha)
    tumba = curva((31, -55), (41, -55), (43, 8))
    graba(lupa, "rotation_euler", lambda f: (0, deg(tumba(f)), 0))
    visible(lupa, (31, 60))


# La gente del edificio y la puerta ----------------------------------------------------------------------

FRANJAS = (0.29, 0.61, 0.93)  # centros de las tres pasadas
ARRIBA, ABAJO = 1.8, 0.78
_en_cubo = suma((*CUBO_PIE, S), (0.0, 0.0, 0.2))
_tieso = unidad((-0.22, 0.12, 1))
rodillo = curva(
    (95, _en_cubo), (99, _en_cubo), (101, suma(_en_cubo, (-0.06, 0.08, 0.36))), (104, (FRANJAS[0], 0.2, 1.72)),
    (106, (FRANJAS[0], 0.2, 1.72)), (107, (FRANJAS[0], 0.295, ARRIBA), "a"), (109, (FRANJAS[0], 0.295, ABAJO)),
    (110, (FRANJAS[1], 0.295, ARRIBA)), (112, (FRANJAS[1], 0.295, ABAJO)), (113, (FRANJAS[2], 0.295, ARRIBA)),
    (115, (FRANJAS[2], 0.295, ABAJO)))


def hacer_franjas(edificio):
    """Pintura nueva: tres franjas que crecen hacia abajo con el rodillo y tapan la mancha."""
    alto = ARRIBA - ABAJO + 0.12
    for x, a in zip(FRANJAS, (107, 110, 113)):
        g = group("Pintura", edificio, (x, MURO - 0.02, ARRIBA + 0.06))
        box(g, (0, 0, -alto / 2), (0.318, 0.042, alto), "#ffffff", 0.004)

        def crece(f, a=a):
            if not a <= f <= 128:
                return HIDE
            return (1, 1, max(0.06, min(1, (ARRIBA + 0.12 - rodillo(f)[2]) / alto)) if f < a + 2 else 1)

        graba(g, "scale", crece)


def solo_en(accion, parte, resto):
    """Una función de la pose que solo cambia en una acción; en las demás, donde la pieza está oculta, es `resto`."""
    return por_accion(*[parte if a == accion else resto for a in ACCIONES])


def p_punto(p, q):
    return lambda f: p.punto(q, f)


def anima_pintor(escena):
    p = Persona(escena, "Quien pinta", co, PELO_2, PIEL)
    pie = (-0.18, -0.55)
    p.anda(
        sitio=solo_en("corrige", [
            (95, pie), (97, pie), (99, (0.0, -0.55)), (101, (0.0, -0.55)), (104, (-0.2, -0.6)), (109, (-0.2, -0.6)),
            (110, (-0.04, -0.56)), (112, (-0.04, -0.56)), (113, (0.1, -0.5))], pie),
        giro=solo_en("corrige", [(95, 140), (97, 140), (99, 105), (101, 110), (104, 152), (109, 152), (110, 143),
                                 (112, 143), (113, 135), (118, 135), (121, 112)], 0),
        inclina=solo_en("corrige", [(95, -3), (97, 3), (99, 6), (101, 0), (106, -4), (107, -5), (109, 12), (110, -4),
                                    (112, 12), (113, -4), (115, 12), (118, 12), (120, 0)], 0),
        mira=solo_en("corrige", viaje((95, PLACA), (97, PLACA), (99, (*CUBO_PIE, 1.1)), (101, (*CUBO_PIE, 1.1)),
                                      (104, rodillo), (117, rodillo), (120, (PUERTA_X, 0, 1.5))), PLACA),
        paso=solo_en("corrige", [(97, 0), (98, 14), (99, 0), (102, 0), (103, -12), (104, 8), (109, 8), (110, -8),
                                 (112, -8), (113, 10)], 0),
    )
    lleva = curva((99, 0), (104, 1))

    def agarre(f):  # las manos suben cuando el rodillo baja
        t = max(0, min(1, (ARRIBA - rodillo(f)[2]) / (ARRIBA - ABAJO)))
        return p.punto((-0.08, -0.34 + 0.06 * t, 0.7 + 0.2 * t), f)


    def mango(f):
        """Dirección del mango desde el rodillo: en el cubo, apoyado; después, hacia las manos."""
        return unidad(mezcla(_tieso, unidad(suma(agarre(f), rodillo(f), -1)), lleva(f)))

    def en_mango(atras=0.0):
        def donde(f):
            d = largo(suma(agarre(f), rodillo(f), -1))
            return suma(rodillo(f), mango(f), mezcla(0.72, min(d, MANGO - 0.05), lleva(f)) - atras)

        return donde

    cadera = [p_punto(p, (s * 0.3, -0.05, 0.52)) for s in (-1, 1)]
    barbilla = p_punto(p, (0.12, -0.3, 0.98))
    p.mano(0, solo_en("corrige", viaje((95, cadera[0]), (97, cadera[0]), (99, en_mango()), (128, en_mango())),
                      cadera[0]))
    p.mano(1, solo_en("corrige", viaje((95, barbilla), (97, barbilla), (100, cadera[1]), (103, en_mango(0.17)),
                                       (128, en_mango(0.17))), cadera[1]))
    visible(p.raiz, (95, 128))
    g = group("Rodillo", escena)
    cyl(g, Z, 0.055, 0.28, PORCELANA, 0.014, (0, pi / 2, 0), n=28)
    for s in (-1, 1):
        cyl(g, (s * 0.145, 0, 0), 0.03, 0.014, gold, 0.004, (0, pi / 2, 0), n=18)
    m = group("Mango", g)
    cyl(m, (0, 0, MANGO / 2), 0.02, MANGO, gold, 0.006, n=18)
    cyl(m, (0, 0, MANGO - 0.12), 0.03, 0.24, CARA, 0.01, n=18)
    graba(g, "location", lambda f: rodillo(f) if 95 <= f <= 128 else suma(cubo_en(f), (0, 0, 0.2)))
    graba(m, "rotation_euler", lambda f: rumbo_a(mango(f) if 95 <= f <= 128 else _tieso))
    visible(g, (85, 128))


def escalones(y):
    """Altura del suelo del pórtico según se sube."""
    return curva((-0.52, S), (-0.36, S + 0.075), (-0.26, S + 0.075), (-0.1, ALTO_P))(y)


def anima_llamada(escena, hojas):
    """Se abre la puerta, la jefa llama a quien leía la placa y entran."""
    abre = solo_en("corrige", [(117, 0), (119, 84, "d"), (120, 80)], 0)
    for s, h in zip((-1, 1), hojas):
        graba(h, "rotation_euler", lambda f, s=s: (0, 0, -s * deg(abre(f))))
    j = Persona(escena, "Jefa", gold, "#8d8f9c", PIEL_2, E, MARFIL)
    ball(j.cabeza, (0, 0.17, 0.27), 0.09, "#8d8f9c", n=20)
    b = Persona(escena, "Quien lee", CELESTE, PELO, PIEL)
    hondo, umbral, dentro = (PUERTA_X, 0.5), (PUERTA_X, 0.36), (PUERTA_X + 0.2, 0.6)
    pie = (1.25, -0.72)
    sitio_b = solo_en("corrige", [(95, pie), (120, pie), (121.5, (1.72, -0.6), "l"),
                                  (123.5, (1.82, -0.12), "l"), (125, (1.78, 0.2), "d")], pie)
    cadera = [(s * 0.3, -0.05, 0.52) for s in (-1, 1)]
    j.anda(
        sitio=solo_en("corrige", [(117, hondo), (119, hondo), (121, umbral), (122, umbral), (124, dentro)], umbral),
        giro=solo_en("corrige", [(117, -20), (121, -38), (122, -25), (124, -55)], 0),
        inclina=solo_en("corrige", [(119, 0), (121, 5), (122, 2), (124, 0)], 0),
        mira=lambda f: (*sitio_b(f), 1.5),
        paso=solo_en("corrige", [(119, 0), (120, 16), (121, 0), (122, 0), (123, -16), (124, 0)], 0),
        suelo=lambda f: ALTO_P)
    j.mano(0, solo_en("corrige", viaje(
        (119, p_punto(j, cadera[0])), (120, p_punto(j, (-0.34, -0.36, 1.12)), "d"), (121,
            p_punto(j, (-0.26, -0.2, 1.2))),
        (122, p_punto(j, (-0.34, -0.36, 1.1))), (124, p_punto(j, cadera[0]))),
        p_punto(j, cadera[0])))
    j.mano(1, p_punto(j, cadera[1]))
    visible(j.raiz, (95, 128))
    b.anda(
        sitio=sitio_b,
        giro=solo_en("corrige", [(95, -140), (118, -140), (120, -210), (122, -250, "l"), (124, -195, "l"),
                                 (125, -180)], 0),
        inclina=solo_en("corrige", [(95, -3), (98, 4), (101, -2), (106, -2), (111, 3), (114, -2), (120, -2), (122, 6),
                                    (123, 8), (125, 0)], 0),
        mira=solo_en("corrige", viaje(
            (95, PLACA), (106, PLACA), (108, rodillo), (117, rodillo), (119, (PUERTA_X, 0.4, 1.6)),
            (123, (PUERTA_X, 0.4, 1.6)), (125, (PUERTA_X + 0.2, 0.9, 1.6))), PLACA),
        paso=solo_en("corrige", [(120, 0), (121, 24), (122, -24), (123, 26), (124, -24), (125, 0)], 0),
        suelo=lambda f: escalones(sitio_b(f)[1]))
    quieta, piensa = [p_punto(b, c) for c in cadera], p_punto(b, (-0.06, -0.26, 0.98))
    yo = p_punto(b, (0.1, -0.28, 0.84))
    b.mano(0, solo_en("corrige", viaje(
        (95, quieta[0]), (97, piensa), (103, piensa), (105, quieta[0]), (120, quieta[0]),
        (122, p_punto(b, (-0.28, -0.22, 0.6))), (123, p_punto(b, (-0.28, 0.14, 0.58))), (125, quieta[0])), quieta[0]))
    b.mano(1, solo_en("corrige", viaje(
        (95, quieta[1]), (117, quieta[1]), (119, yo, "d"), (120, yo), (122, p_punto(b, (0.28, 0.14, 0.58))),
        (123, p_punto(b, (0.28, -0.22, 0.6))), (125, quieta[1])), quieta[1]))
    visible(b.raiz, (95, 128))


def hacer_plantilla(escena):
    """La plantilla: el contorno de la mancha, colgado de un carril que recorre las dos fachadas."""
    carril = group("Carril", escena)
    cyl(carril, (-0.83, RAIL_Y, RAIL), 0.018, 3.9, CARA, 0.004, (0, pi / 2, 0), n=18)
    for x in (-2.74, 1.06):
        cyl(carril, (x, (RAIL_Y + MURO) / 2, RAIL), 0.022, MURO - RAIL_Y, CARA, 0.004, FRONT, n=16)
        cyl(carril, (x, MURO - 0.01, RAIL), 0.05, 0.02, brass(), 0.005, FRONT, n=20)
    visible(carril, (129, 155))
    g = group("Plantilla", escena)
    pts = contorno()
    line(g, pts, 0.034, CARA, closed=True)
    frente = [(x, -0.03, z) for x, _, z in pts]
    apagada, menta = group("Contorno", g), group("Contorno encajado", g)
    line(apagada, frente, 0.016, PORCELANA, closed=True)
    line(menta, frente, 0.026, lit(mint, 2.2), closed=True)
    enciende(menta, (135, 147, True), (151, 155, True), salto=(1.06, 1.03, 1))
    graba(apagada, "scale", lambda f: HIDE if 135 <= f <= 147 or f >= 151 else 1)
    techo = RAIL - MANCHA_1[2]
    for s in (-1, 1):
        x = s * 0.2
        alto = max(z for a, _, z in pts if abs(a - x) < 0.04)
        cyl(g, (x, 0, (alto + techo) / 2), 0.012, techo - alto, rims, 0.003, n=12)
        cyl(g, (x, 0, techo + 0.03), 0.045, 0.03, brass(), 0.008, FRONT, n=24)
        borde = max(s * a for a, _, z in pts if abs(z) < 0.1)
        line(g, redondea([(s * borde, 0, 0.09), (s * ASA, -0.05, 0.09), (s * ASA, -0.05, -0.09), (s * borde, 0, -0.09)],
                         0.04), 0.017, brass())
    graba(g, "location", lambda f: (plantilla_x(f), RAIL_Y, MANCHA_1[2]))
    visible(g, (129, 155))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    en_escena = dict(
        mancha1=(MANCHA_1[0], 0.36, MANCHA_1[2]),
        mancha2=(MANCHA_2[0], 0.36, MANCHA_2[2]),
        caja=(CAJA[0], CAJA[1] - 0.2, S + 0.8),
        placa=(PLACA[0], PLACA[1] - 0.05, PLACA[2]),
        cubo=(CUBO_PIE[0], CUBO_PIE[1] - 0.18, S + 0.2),
        foco=(0.0, 0.0, 1.35),
        rebota=(PUERTA_X, -0.15, 1.5),
        multa=(PEGADA[0], PEGADA[1] - 0.05, PEGADA[2] + 0.1),
        declara=(PLACA[0], -0.06, 2.93),
        corrige=(FRANJAS[2], 0.3, 0.95),
        mide=(MANCHA_2[0] - 0.2, RAIL_Y, RAIL),
    )
    return {k: tuple(round(c, 4) for c in gira(p, (0, 0, deg(GIRO)))) for k, p in en_escena.items()}


def anclas(cfg):
    """Puntos del mundo que pueden señalar los rótulos, con la escala de la escena."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    # Acera ante las dos fachadas.
    box(escena, (-0.05, -0.02, S + 0.004), (5.4, 0.78, 0.012), shade, 0.004)
    hacer_tienda(escena)
    hacer_caja(escena)
    edificio, hojas = hacer_edificio(escena)
    sacude = temblor((14, 1.0))
    graba(edificio, "location", lambda f: (0.012 * sacude(f), 0.03 * abs(sacude(f)), 0))
    mancha = hacer_mancha(edificio, MANCHA_2)
    graba(mancha, "scale", lambda f: HIDE if 115 <= f <= 128 else 1)
    hacer_franjas(edificio)
    hacer_palomas(escena)
    hacer_multa(escena)
    hacer_monedas(escena)
    hacer_cartera(escena)
    for ob in (hacer_placa(escena), hacer_foco(escena)):
        enciende(ob, (81, 94, True), (95, 128, False), (142, 155, True), salto=(0.7, 1.1, 1))
    hacer_cubo(escena)
    anima_inspectora(escena)
    anima_pintor(escena)
    anima_llamada(escena, hojas)
    hacer_plantilla(escena)
    return dict(ACCIONES)
