"""Dos exámenes tipo test en porcelana y madera (analogía, «imagen · no es el Consorcio»).

Dos hojas gigantes en atriles de madera, inclinadas hacia la cámara: cabecera, casilla de nota y cinco filas de
cuatro burbujas con una marcada. A la izquierda, un pupitre y una persona de chaqueta cian con su plantilla
celeste perforada, de asa lateral. A la derecha, más alto, el estrado con un tribunal de tres personas de violeta.
Delante, una mesita con reloj, taza y lapicero.

- `plantilla`: la persona levanta la plantilla, la encaja sobre su propia hoja y los cinco aciertos se encienden.
- `tribunal`: los tres levantan la cabeza; quien preside baja el bolígrafo grande, marca un visto por fila y asienten.
- `cambio`: (corte, sin plantilla y con el atril del estrado vacío) la hoja de la izquierda cruza en arco, se posa en
  el estrado y quien preside la sella con un golpe de tampón: queda un sello cuadrado menta en la casilla de nota.

ETAPAS (cada una acaba en dos o más poses idénticas, donde el montaje puede detener la acción):
  plantilla   1-10   la persona alza la plantilla por encima de la hoja              reposo 9-10
             11-23   la baja, la aprieta y encaja; los huecos dejan ver las marcas   reposo 22-23
             24-40   aciertos en menta fila a fila (24, 27, 30, 33, 36)              reposo 39-40
             41-48   los cinco laten y la persona alza el puño                       reposo 45-48
  tribunal   49-60   los tres levantan la cabeza y se alza el bolígrafo              reposo 59-60
             61-77   vistos de las filas 1-3 (62, 67, 72)                            reposo 76-77
             78-88   vistos de las filas 4 y 5 (78, 83)                              reposo 87-88
             89-102  se retira el bolígrafo y los tres asienten                      reposo 98-102
  cambio    103-114  la persona levanta la hoja de su atril; el tribunal la mira     reposo 113-114
            115-130  la hoja cruza en arco y se posa en el estrado (apoya en 127)    reposo 129-130
            131-140  el tampón sube y golpea (golpe en 136)                          reposo 139-140
            141-150  se aparta el tampón, se ve el sello y los tres asienten         reposo 147-150

Las posiciones se calculan en cada pose (los brazos alcanzan lo que llevan), así que nada deriva en las esperas.
"""

from math import asin, atan2, cos, pi, radians as deg, sin, sqrt, tau
from props import (
    D, Z, amber, ball, base, box, brass, co, cyl, group, ice, ink, line, link, lit, material, mint,
    move, ring, rims, spin, violet, zoom,
)
from maquetas.piezas import CARA, CELESTE, HIDE, NIEBLA, PORCELANA

CAMERA = (7.2, 1.0, -20, 27)
ACCIONES = dict(plantilla=[1, 48], tribunal=[49, 102], cambio=[103, 150])
# La plantilla está encajada desde la pose 22; el sello se ve entero, ya sin el tampón delante, desde la 145.
LATE_ANCHORS = {"plantilla": 22, "cambio": 145}

# Puntos en coordenadas del mundo (maqueta en el origen, escala 1). Salen de `puntos()`; si cambia la geometría,
# recalcúlalos con esa función.
ANCHORS = {
    "propio": (-1.203, 0.4042, 1.9406),
    "mesa": (1.1126, -0.7242, 1.2209),
    "persona": (-2.2704, 0.0421, 1.7964),
    "plantilla": (-0.9971, -0.1086, 1.1445),
    "tribunal": (1.4949, 0.0263, 2.956),
    "cambio": (1.6382, -0.5407, 2.0541),
    "foco": (0.1879, -0.0684, 1.4),
}

FIN = ACCIONES["cambio"][1]
CORTE_C = ACCIONES["cambio"][0]
S = 0.35  # suelo: la tapa de la peana
VERDE = "#08615a"  # los vistos: verde azulado oscuro, para leerse sobre papel y sobre menta
MADERA, OSCURA, CLARA = "#c68445", "#8a5431", "#e4b47c"
GRANATE = "#5b4596"  # violeta oscuro de la tapicería

# ---------------------------------------------------------------- geometría pura (sin Blender)


def _rx(v, a):
    return (v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a))


def _ry(v, a):
    return (v[0] * cos(a) + v[2] * sin(a), v[1], -v[0] * sin(a) + v[2] * cos(a))


def _rz(v, a):
    return (v[0] * cos(a) - v[1] * sin(a), v[0] * sin(a) + v[1] * cos(a), v[2])


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def mezcla(a, b, t):
    if isinstance(a, tuple):
        return tuple(p + (q - p) * t for p, q in zip(a, b))
    return a + (b - a) * t


class Marco:
    """Sistema de referencia con las reglas de un objeto de Blender: posición, rotación XYZ y escala."""

    def __init__(self, pos=Z, rot=Z, escala=1.0):
        self.pos, self.rot, self.escala = pos, rot, escala

    def gira(self, v):
        return _rz(_ry(_rx(v, self.rot[0]), self.rot[1]), self.rot[2])

    def fuera(self, p):
        """Punto local en las coordenadas del padre."""
        return suma(self.pos, self.gira(p), self.escala)

    def dentro(self, p):
        """Punto del padre en coordenadas locales."""
        v = suma(p, self.pos, -1)
        v = _rx(_ry(_rz(v, -self.rot[2]), -self.rot[1]), -self.rot[0])
        return tuple(c / self.escala for c in v)


def curva(*claves):
    """Función de la pose: pasa por (pose, valor) con arranque y frenada suaves, y espera fuera de las claves."""

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f <= f1:
                t = (f - f0) / (f1 - f0)
                return mezcla(a, b, t * t * (3 - 2 * t))
        return claves[-1][1]

    return valor


# ---------------------------------------------------------------- disposición

# Todo el conjunto mira a la cámara de la maqueta; dentro, +x es la derecha de la pantalla y -y viene hacia ella.
ESCENA = Marco(rot=(0, 0, deg(CAMERA[2])))
PUPITRE = Marco((-0.97, 0, 0), (0, 0, deg(9)))  # los dos atriles se vuelven un poco hacia el centro
ESTRADO = Marco((1.33, 0, 0), (0, 0, deg(-7)))
TUMBA = deg(90 - CAMERA[3])  # las hojas se recuestan hasta quedar de frente a la cámara

HOJA_W, HOJA_H, GRUESO = 1.45, 1.95, 0.036
CARA_HOJA = GRUESO / 2
EN_PUPITRE, EN_ESTRADO = (0, -0.25, 1.38), (0, -0.15, 1.48)  # centro de cada hoja en su atril
BURBUJAS, RADIO = (-0.4, -0.18, 0.04, 0.26), 0.092  # algo a la izquierda: la derecha es de los vistos
FILAS = (0.2, -0.05, -0.3, -0.55, -0.8)
NOTA, NOTA_L = (0.385, 0.625), 0.54  # casilla de nota: centro y lado
VISTO_X = 0.53
VISTO = ((-0.13, 0.015), (-0.045, -0.125), (0.15, 0.12))  # trazo del visto, alrededor de su centro
MIAS, SUYAS = (1, 3, 0, 2, 1), (2, 0, 3, 1, 2)  # la burbuja marcada en cada fila

# Plantilla: cubre las filas y deja a la vista la cabecera. El asa sale por su borde izquierdo.
PLANTILLA_Y = (-0.96, 0.355)
ASA = (-0.885, -0.5, 0.02)
APOYADA = CARA_HOJA + 0.022  # separación del centro de la plantilla al centro de la hoja

# Estrado.
TARIMA, TAPA, PISO = 0.5, 2.06, 1.6  # tarima, tablero de la mesa y suelo del tribunal
SILLAS = (-0.68, 0.0, 0.68)
FONDO = 0.66
LAPICERO_T = (1.05, 0.3)  # vaso del bolígrafo, en el extremo derecho de la mesa
SELLO_MESA = (-1.02, 0.4)  # el tampón, en el extremo izquierdo

BOLI, AGARRE = 1.5, 1.32  # largo del bolígrafo y distancia de la punta a la mano
TAMPON = 0.5  # de la cara del tampón a la mano

CADERA = 0.5
HOMBRO = (0.24, -0.02, 0.35)

HOJA_I = Marco(PUPITRE.fuera(EN_PUPITRE), (TUMBA, 0, PUPITRE.rot[2]))  # en la escena
HOJA_D = Marco(EN_ESTRADO, (TUMBA, 0, 0))  # en el estrado
HOJA_F = Marco(ESTRADO.fuera(EN_ESTRADO), (TUMBA, 0, ESTRADO.rot[2]))  # la hoja que llega, en la escena

ALUMNO = dict(pos=(-2.2, -0.62, S), giro=24, escala=1.28, brazo=0.285)
JUEZ = dict(giro=0, escala=1.2, brazo=0.36)

# Poses clave.
ACIERTOS = (24, 27, 30, 33, 36)
VISTOS = (62, 67, 72, 78, 83)
APOYA, GOLPE = 127, 136


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    juez = suma((SILLAS[1], FONDO, PISO), (0, -0.1, 1.13), JUEZ["escala"])
    alumno = Marco(ALUMNO["pos"], (0, 0, deg(ALUMNO["giro"])), ALUMNO["escala"])
    escena = dict(
        propio=HOJA_I.fuera((-0.3, 0.62, CARA_HOJA)),  # cabecera de la hoja izquierda (a la vista con la plantilla)
        mesa=ESTRADO.fuera(HOJA_D.fuera((0, -0.3, CARA_HOJA))),  # centro de las filas de la hoja derecha
        persona=alumno.fuera((0, -0.1, 1.13)),  # cabeza, pose 1
        plantilla=HOJA_I.fuera((0, -0.3, APOYADA + 0.03)),  # centro de la plantilla encajada, desde la pose 22
        tribunal=ESTRADO.fuera(juez),  # cabeza de quien preside, pose 60
        cambio=HOJA_F.fuera((*NOTA, CARA_HOJA + 0.02)),  # el sello, desde la pose 145
        foco=(0.2, 0.0, 1.4),
    )
    return {k: tuple(round(c, 4) for c in ESCENA.fuera(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# ---------------------------------------------------------------- claves


def graba(ob, campo, valor):
    """Escribe las claves de `valor(pose)`: solo donde cambia, más los dos extremos de cada acción."""
    hacer = dict(location=move, rotation_euler=spin, scale=zoom)[campo]
    v = [None] + [valor(f) for f in range(1, FIN + 1)]
    v = [tuple(round(c, 5) for c in x) if isinstance(x, tuple) else x for x in v]
    if all(x == v[1] for x in v[1:]):
        setattr(ob, campo, (v[1],) * 3 if campo == "scale" and not isinstance(v[1], tuple) else v[1])
        return
    limites = {f for tramo in ACCIONES.values() for f in tramo}
    hacer(ob, *[(f, v[f]) for f in range(1, FIN + 1) if f in limites or v[f] != v[f - 1] or v[f] != v[f + 1]])


def aparece(f0, f1=FIN, salto=(0.6, 1.4, 1.12, 1.0), otro=None, latido=(1.15, 1.35, 1.3, 1.12, 1.0)):
    """Escala de algo que se enciende en f0 con un salto y se apaga tras f1. `otro` es una pose de latido."""

    def valor(f):
        if f < f0 or f > f1:
            return HIDE
        if f - f0 < len(salto):
            return salto[f - f0]
        if otro and 0 <= f - otro < 5:
            return latido[f - otro]
        return 1.0

    return valor


# ---------------------------------------------------------------- piezas


def madera(color=MADERA):
    return material(color, 0.02, 0.5)


def recorte(parent, pos, contorno, agujeros, grosor, color, rot=Z, nombre="Plancha"):
    """Plancha plana (plano XY local) con su contorno y agujeros redondos de verdad: [(x, y, radio)]."""
    data = D.curves.new(nombre, "CURVE")
    data.dimensions = "2D"
    data.fill_mode = "BOTH"
    data.extrude = grosor / 2 - 0.004
    data.bevel_depth = 0.004
    data.bevel_resolution = 1
    lazos = [contorno]
    for x, y, r in agujeros:
        lazos.append([(x + r * cos(i * tau / 36), y + r * sin(i * tau / 36)) for i in range(36)])
    for lazo in lazos:
        sp = data.splines.new("POLY")
        sp.points.add(len(lazo) - 1)
        for p, (x, y) in zip(sp.points, lazo):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    data.materials.append(material(color))
    return link(nombre, data, parent, pos, rot)


def redondeado(x0, y0, x1, y1, r):
    """Contorno de un rectángulo con las esquinas redondeadas."""
    esquinas = ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 1), (x0 + r, y0 + r, 2), (x1 - r, y0 + r, 3))
    return [
        (cx + r * cos((c + i / 6) * pi / 2), cy + r * sin((c + i / 6) * pi / 2)) for cx, cy,
        c in esquinas for i in range(7)
    ]


def hoja(parent, marco, marcadas, acento):
    """Hoja de examen: papel, marcas de registro, cabecera, casilla de nota y cinco filas de cuatro burbujas."""
    g = group("Hoja", parent, marco.pos, marco.rot)
    z = CARA_HOJA
    box(g, Z, (HOJA_W, HOJA_H, GRUESO), PORCELANA, 0.014)
    for x in (-0.655, 0.655):
        for y in (-0.905, 0.905):
            box(g, (x, y, z), (0.07, 0.07, 0.008), CARA, 0.002)
    box(g, (-0.27, 0.79, z), (0.62, 0.12, 0.012), acento, 0.005)
    for y, w in ((0.645, 0.62), (0.54, 0.62), (0.435, 0.4)):
        box(g, (-0.58 + w / 2, y, z), (w, 0.032, 0.008), rims, 0.003)
    m = NOTA_L / 2
    box(g, (*NOTA, z), (NOTA_L, NOTA_L, 0.008), NIEBLA, 0.003)
    for s in (-1, 1):
        box(g, (NOTA[0] + s * m, NOTA[1], z + 0.003), (0.026, NOTA_L + 0.026, 0.014), CARA, 0.004)
        box(g, (NOTA[0], NOTA[1] + s * m, z + 0.003), (NOTA_L + 0.026, 0.026, 0.014), CARA, 0.004)
    for i, y in enumerate(FILAS):
        box(g, (-0.585, y, z), (0.12, 0.12, 0.01), acento, 0.004)
        if i:
            box(g, (-0.06, y + 0.125, z), (1.14, 0.01, 0.004), NIEBLA, 0.001)
        for j, x in enumerate(BURBUJAS):
            cyl(g, (x, y, z), RADIO, 0.012, CARA, 0.003, n=32)
            if j != marcadas[i]:
                cyl(g, (x, y, z + 0.003), RADIO - 0.022, 0.012, ice, 0.003, n=32)
    return g


def visto(parent, pos, color, escala=1.0, grueso=0.038):
    g = group("Visto", parent, pos)
    line(g, [(x * escala, y * escala, 0) for x, y in VISTO], grueso, color)
    for x, y in VISTO[1:2]:
        ball(g, (x * escala, y * escala, 0), grueso, color, n=12)
    return g


def atril(parent, marco, w=HOJA_W + 0.17, h=HOJA_H + 0.16):
    """Tablero de madera inclinado, con bastidor, hueco de la hoja en celeste, repisa y topes de latón."""
    g = group("Atril", parent, marco.pos, marco.rot)
    z = -GRUESO / 2
    box(g, (0, 0, z - 0.05), (w, h, 0.09), madera(), 0.03)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.02), 0, z - 0.03), (0.07, h + 0.03, 0.13), madera(OSCURA), 0.02)
    box(g, (0, h / 2, z - 0.03), (w + 0.03, 0.07, 0.13), madera(OSCURA), 0.02)
    # Silueta del sitio de la hoja: solo se ve con el atril vacío.
    box(g, (0, 0, z - 0.005), (HOJA_W - 0.1, HOJA_H - 0.1, 0.008), madera(CLARA), 0.003)
    for s in (-1, 1):
        box(g, (s * (HOJA_W / 2 - 0.12), 0, z - 0.001), (0.018, HOJA_H - 0.24, 0.006), brass(), 0.002)
        box(g, (0, s * (HOJA_H / 2 - 0.12), z - 0.001), (HOJA_W - 0.24, 0.018, 0.006), brass(), 0.002)
    y = -HOJA_H / 2 - 0.05
    box(g, (0, y, 0.015), (w + 0.1, 0.085, 0.21), madera(OSCURA), 0.025)
    box(g, (0, y + 0.03, 0.125), (w + 0.04, 0.05, 0.025), brass(), 0.01)
    for s in (-1, 1):
        cyl(g, (s * (w / 2 - 0.02), h / 2, z + 0.04), 0.022, 0.02, brass(), 0.005, n=16)
        cyl(g, (s * (w / 2 - 0.02), 0, z + 0.04), 0.022, 0.02, brass(), 0.005, n=16)
    return g


def pupitre(parent):
    """Pupitre escolar: costados en cuña bajo el atril, travesaños, cajón trasero y pies de latón."""
    g = group("Pupitre", parent, PUPITRE.pos, PUPITRE.rot)
    perfil = [(-0.58, 0.39), (0.52, 0.39), (0.46, 0.75), (0.16, 1.9), (0.1, 1.9), (-0.58, 0.56)]
    for s in (-1, 1):
        recorte(g, (s * 0.66, 0, 0), perfil, [], 0.08, madera(OSCURA), (pi / 2, 0, pi / 2), "Costado")
        for y in (-0.5, 0.44):
            cyl(g, (s * 0.66, y, 0.37), 0.06, 0.04, brass(), 0.01, n=24)
    box(g, (0, -0.42, 0.47), (1.28, 0.07, 0.14), madera(), 0.02)
    box(g, (0, 0.4, 0.62), (1.28, 0.07, 0.34), madera(), 0.02)
    atril(g, Marco(EN_PUPITRE, (TUMBA, 0, 0)))


def estrado(parent):
    """Estrado alto: tarima con escalón, mesa con paneles y paños violeta, tres sillones de respaldo alto y atril."""
    g = group("Estrado", parent, ESTRADO.pos, ESTRADO.rot)
    box(g, (0, 0.19, (S + TARIMA) / 2), (2.42, 1.72, TARIMA - S), madera(OSCURA), 0.03)
    box(g, (0, -0.672, TARIMA - 0.025), (2.36, 0.012, 0.025), brass(), 0.004)
    alto = TAPA - 0.06 - TARIMA
    box(g, (0, 0.32, TARIMA + alto / 2), (2.3, 0.12, alto), madera(), 0.025)
    box(g, (0, 0.32, TAPA - 0.03), (2.4, 0.16, 0.06), madera(OSCURA), 0.02)
    for s in (-1, 1):
        box(g, (s * 1.04, 0.43, TAPA - 0.03), (0.34, 0.4, 0.06), madera(OSCURA), 0.02)
        box(g, (s * 1.04, 0.5, TARIMA + alto / 2), (0.24, 0.26, alto), madera(), 0.02)
        box(g, (s * 1.0, 0.25, 1.3), (0.24, 0.03, 1.3), madera(CLARA), 0.01)
        box(g, (s * 1.0, 0.23, 1.36), (0.17, 0.025, 1.1), violet, 0.01)
        box(g, (s * 1.0, 0.222, 0.83), (0.17, 0.025, 0.045), brass(), 0.008)
        box(g, (s * 0.5, -0.1, 0.72), (0.09, 0.6, 0.4), madera(OSCURA), 0.02)
    box(g, (0, 0.72, (TARIMA + PISO) / 2), (2.26, 0.62, PISO - TARIMA), madera(OSCURA), 0.02)
    for i, x in enumerate(SILLAS):
        z1 = 3.2 if i == 1 else 3.02
        m = (PISO + z1) / 2
        box(g, (x, 0.99, m), (0.6, 0.08, z1 - PISO), madera(), 0.035)
        box(g, (x, 0.945, m + 0.02), (0.47, 0.03, z1 - PISO - 0.16), GRANATE, 0.012)
        for s in (-1, 1):
            ball(g, (x + s * 0.27, 0.99, z1 + 0.02), 0.05, brass(), n=16)
            for k in range(3):
                ball(g, (x + s * 0.265, 0.946, z1 - 0.12 - 0.22 * k), 0.014, brass(), n=10)
    atril(g, HOJA_D)
    cyl(g, (*LAPICERO_T, TAPA + 0.12), 0.1, 0.24, CARA, 0.015, n=32, top=0.115)
    cyl(g, (*LAPICERO_T, TAPA + 0.2), 0.118, 0.025, brass(), 0.006, n=32)
    return g


class Figura:
    """Persona de porcelana articulada: el tronco se inclina desde la cadera, la cabeza gira en el cuello y cada
    brazo tiene hombro y codo, que se resuelven en cada pose para que la mano llegue a donde se le pide."""

    def __init__(self, parent, nombre, pos, giro, escala, brazo, chaqueta, pelo, piel="#be7556", toga=False):
        self.pos, self.giro, self.escala, self.l = pos, deg(giro), escala, brazo
        self.raiz = group(nombre, parent, pos, (0, 0, self.giro), escala)
        for s in (-1, 1):
            cyl(self.raiz, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(self.raiz, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
        t = self.tronco = group("Tronco", self.raiz, (0, 0, CADERA))
        cyl(t, (0, 0, 0.18), 0.23 if toga else 0.22, 0.46, chaqueta, 0.08, top=0.18)
        if toga:
            box(t, (0, -0.185, 0.31), (0.1, 0.05, 0.2), ice, 0.02, (deg(-8), 0, 0))
            ring(t, (0, 0, 0.4), 0.125, 0.03, ice)
        else:
            box(t, (0, -0.2, 0.2), (0.016, 0.03, 0.36), CARA, 0.005, (deg(-5), 0, 0))
            ring(t, (0, 0, 0.395), 0.12, 0.026, ice)
        cyl(t, (0, 0, 0.44), 0.08, 0.1, piel)
        c = self.cabeza = group("Cabeza", t, (0, 0, 0.48))
        ball(c, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(c, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(c, (s * 0.075, -0.18, 0.15), (0.022, 0.012, 0.03), ink)
            ball(c, (s * 0.2, 0.0, 0.14), (0.03, 0.04, 0.05), piel, n=12)
        self.huesos = []
        for s in (-1, 1):
            h = (s * HOMBRO[0], HOMBRO[1], HOMBRO[2])
            a = group("Brazo", t, h)
            ball(a, Z, 0.085, chaqueta, n=16)
            cyl(a, (0, 0, -brazo / 2), 0.07, brazo, chaqueta, 0.02, n=20)
            b = group("Antebrazo", t, suma(h, (0, 0, -brazo)))
            ball(b, Z, 0.07, chaqueta, n=16)
            cyl(b, (0, 0, -brazo / 2 + 0.02), 0.058, brazo - 0.04, chaqueta, 0.02, n=20, top=0.068)
            ball(b, (0, 0, -brazo), 0.075, piel, n=16)
            self.huesos.append((h, a, b, s))

    def marco(self, incl, alza=0.0):
        """El tronco en coordenadas del padre de la figura."""
        raiz = Marco(suma(self.pos, (0, 0, alza)), (0, 0, self.giro), self.escala)
        return raiz, Marco((0, 0, CADERA), (deg(incl), 0, 0))

    def anima(self, incl, cabeza, izquierda, derecha, alza=lambda f: 0.0):
        """`incl`: grados hacia delante. `cabeza`: (cabeceo, giro). Las manos, por pose: ("cuerpo", punto del tronco)
        o ("mundo", punto del padre de la figura), o una mezcla ("mezcla", punto, punto, peso del segundo)."""
        graba(self.raiz, "location", lambda f: suma(self.pos, (0, 0, alza(f))))
        graba(self.tronco, "rotation_euler", lambda f: (deg(incl(f)), 0.0, 0.0))
        graba(self.cabeza, "rotation_euler", lambda f: (deg(cabeza(f)[0]), 0.0, deg(cabeza(f)[1])))
        for (h, a, b, s), mano in zip(self.huesos, (izquierda, derecha)):

            def punto(f, mano=mano):
                raiz, tronco = self.marco(incl(f), alza(f))
                modo, *p = mano(f)
                if modo == "cuerpo":
                    return p[0]
                dentro = tronco.dentro(raiz.dentro(p[-2] if modo == "mezcla" else p[0]))
                return mezcla(p[0], dentro, p[-1]) if modo == "mezcla" else dentro

            def huesos(f, h=h, s=s, punto=punto):
                return codo(h, punto(f), self.l, s)

            graba(a, "rotation_euler", lambda f, z=huesos, h=h: hacia(suma(z(f)[0], h, -1)))
            graba(b, "location", lambda f, z=huesos: z(f)[0])
            graba(b, "rotation_euler", lambda f, z=huesos: hacia(suma(z(f)[1], z(f)[0], -1)))


def hacia(d):
    """Rotación que lleva el eje -z de un hueso a la dirección d."""
    n = largo(d) or 1
    x, y, z = (c / n for c in d)
    return (asin(max(-1, min(1, y))), atan2(-x, -z), 0.0)


def eje(d):
    """Rotación que lleva el eje +z (del bolígrafo) a la dirección d."""
    return hacia(tuple(-c for c in d))


def codo(h, mano, l, lado):
    """Codo y mano de un brazo de dos tramos iguales; el codo cae hacia fuera y hacia abajo."""
    d = suma(mano, h, -1)
    n = largo(d)
    if n > 1.999 * l:  # no llega: se estira hasta donde puede (la comprobación avisa)
        mano, n = suma(h, d, 1.999 * l / n), 1.999 * l
        d = suma(mano, h, -1)
    u = tuple(c / n for c in d)
    polo = (0.75 * lado, 0.25, -0.65)
    k = sum(p * q for p, q in zip(polo, u))
    w = suma(polo, u, -k)
    m = largo(w) or 1
    return suma(suma(h, d, 0.5), w, sqrt(max(0, l * l - n * n / 4)) / m), mano


def boligrafo(parent):
    """Bolígrafo grande: el origen es la punta y el cuerpo sube por +z."""
    g = group("Bolígrafo", parent)
    cyl(g, (0, 0, 0.09), 0.014, 0.18, brass(), 0.003, n=24, top=0.068)
    ball(g, (0, 0, 0.012), 0.022, lit(mint, 1.2), n=12)
    cyl(g, (0, 0, 0.2), 0.074, 0.05, brass(), 0.008, n=32)
    cyl(g, (0, 0, 0.79), 0.07, 1.16, GRANATE, 0.015, n=32)
    cyl(g, (0, 0, 0.8), 0.076, 0.04, brass(), 0.008, n=32)
    cyl(g, (0, 0, BOLI - 0.07), 0.04, 0.14, brass(), 0.015, n=24)
    box(g, (0, -0.085, 1.16), (0.04, 0.025, 0.36), brass(), 0.01)
    return g


def tampon(parent):
    """Tampón cuadrado: el origen es la cara que sella y el mango sube por +z."""
    g = group("Tampón", parent)
    l = NOTA_L - 0.04
    box(g, (0, 0, 0.02), (l - 0.04, l - 0.04, 0.04), lit(mint, 0.6), 0.008)
    box(g, (0, 0, 0.1), (l, l, 0.13), madera(OSCURA), 0.03)
    box(g, (0, 0, 0.17), (l - 0.12, l - 0.12, 0.03), brass(), 0.01)
    cyl(g, (0, 0, 0.32), 0.07, 0.3, madera(), 0.02, n=32, top=0.055)
    ball(g, (0, 0, TAMPON), 0.1, violet)
    return g


def plantilla(parent):
    """Plantilla celeste con un agujero por fila, en el sitio del acierto, y un asa de latón y madera."""
    g = group("Plantilla", parent)
    y0, y1 = PLANTILLA_Y
    m = HOJA_W / 2 + 0.01
    huecos = [(BURBUJAS[c], y) for c, y in zip(MIAS, FILAS)]
    contorno = redondeado(-m, y0, m, y1, 0.07)
    recorte(g, Z, contorno, [(x, y, RADIO + 0.022) for x, y in huecos], 0.03, CELESTE)
    line(g, [(x * 0.985, y, 0.012) for x, y in contorno], 0.014, ice, closed=True)
    for x, y in huecos:
        ring(g, (x, y, 0.014), RADIO + 0.03, 0.013, ice)
    for y in FILAS:  # renglón grabado y número de fila
        box(g, (-0.585, y, 0.016), (0.09, 0.09, 0.008), CARA, 0.003)
    x, y, z = ASA
    line(g, [(-m + 0.05, y + 0.24, z), (x, y + 0.2, z), (x, y - 0.2, z), (-m + 0.05, y - 0.24, z)], 0.026, brass())
    cyl(g, (x, y, z), 0.045, 0.3, madera(OSCURA), 0.012, (pi / 2, 0, 0), n=24)
    for s in (-1, 1):
        cyl(g, (-m + 0.06, y + s * 0.24, 0.018), 0.04, 0.02, brass(), 0.005, n=16)
    return g


def bodegon(parent, mirar):
    """Mesita delantera con reloj, taza y lapicero. Devuelve la aguja del reloj."""
    g = group("Mesita", parent, (0.2, -1.72, S))
    box(g, (0, 0, 0.27), (1.24, 0.5, 0.06), madera(), 0.025)
    box(g, (0, 0, 0.215), (1.1, 0.38, 0.05), madera(OSCURA), 0.015)
    for x in (-0.5, 0.5):
        for y in (-0.15, 0.15):
            cyl(g, (x, y, 0.1), 0.028, 0.2, madera(OSCURA), 0.008, n=16, top=0.038)
    z = 0.3
    r = group("Reloj", g, (0.02, 0, z + 0.27), (0, 0, mirar))
    for s in (-1, 1):
        cyl(r, (s * 0.13, 0, -0.22), 0.025, 0.12, brass(), 0.008, (0, deg(-28 * s), 0), n=16)
        ball(r, (s * 0.13, 0.01, 0.235), (0.08, 0.06, 0.055), brass(), n=16)
    esfera = group("Esfera", r, Z, (deg(90 - 14), 0, 0))  # +z mira a la cámara
    cyl(esfera, Z, 0.235, 0.13, brass(), 0.03)
    cyl(esfera, (0, 0, 0.062), 0.2, 0.02, PORCELANA, 0.004)
    for i in range(12):
        a = i * tau / 12
        grande = not i % 3
        box(esfera, (0.165 * cos(a), 0.165 * sin(a), 0.074), (0.04 if grande else 0.022, 0.016, 0.006), CARA, 0.002,
            (0, 0, a))
    hora = group("Hora", esfera, (0, 0, 0.08), (0, 0, deg(50)))
    box(hora, (0, 0.045, 0), (0.026, 0.11, 0.01), CARA, 0.003)
    aguja = group("Minutero", esfera, (0, 0, 0.092))
    box(aguja, (0, 0.065, 0), (0.02, 0.17, 0.01), violet, 0.003)
    cyl(esfera, (0, 0, 0.098), 0.022, 0.02, brass(), 0.004, n=16)
    cyl(g, (-0.43, -0.02, z + 0.01), 0.15, 0.02, PORCELANA, 0.006, n=32)
    cyl(g, (-0.43, -0.02, z + 0.11), 0.085, 0.18, CELESTE, 0.02, n=32, top=0.1)
    cyl(g, (-0.43, -0.02, z + 0.199), 0.085, 0.008, "#5a3422", 0.002, n=32)
    ring(g, (-0.55, -0.02, z + 0.11), 0.052, 0.016, CELESTE, rot=(pi / 2, 0, 0))
    cyl(g, (0.45, 0, z + 0.11), 0.09, 0.22, CARA, 0.015, n=32)
    cyl(g, (0.45, 0, z + 0.18), 0.094, 0.025, brass(), 0.006, n=32)
    for dx, dy, color, incl in ((-0.03, 0.01, amber, -9), (0.035, 0.02, CELESTE, 10), (0.0, -0.03, violet, 2)):
        lapiz = group("Lápiz", g, (0.45 + dx, dy, z + 0.04), (0, deg(incl), 0))
        cyl(lapiz, (0, 0, 0.19), 0.02, 0.36, color, 0.004, n=6)
        cyl(lapiz, (0, 0, 0.395), 0.02, 0.05, CLARA, 0.002, n=12, top=0.005)
    return aguja


def taburete(parent):
    """Taburete del alumno, a su espalda."""
    g = group("Taburete", parent, (-2.6, 0.3, S))
    cyl(g, (0, 0, 0.5), 0.21, 0.07, madera(), 0.02)
    ring(g, (0, 0, 0.22), 0.14, 0.014, brass())
    for i in range(4):
        a = deg(45 + 90 * i)
        cyl(g, (0.14 * cos(a), 0.14 * sin(a), 0.24), 0.024, 0.48, madera(OSCURA), 0.006, n=12)


# ---------------------------------------------------------------- movimiento

# plantilla: la persona la lleva por el asa. (altura sobre la hoja, separación de la hoja, alabeo en grados)
LLEVA = curva(
    (1, (0.3, 0.3, -5.0)), (3, (0.2, 0.32, -10.0)), (8, (0.78, 0.26, 9.0)), (9, (0.72, 0.26, 5.0)),
    (10, (0.72, 0.26, 5.0)), (13, (0.78, 0.26, 9.0)), (18, (0.06, 0.12, -2.0)), (20, (0.0, 0.0, 0.0)),
    (21, (0.0, 0.035, 0.0)), (22, (0.0, 0.0, 0.0)),
)


def marco_plantilla(f):
    alto, fuera, alabeo = LLEVA(f)
    pos = suma(HOJA_I.fuera((0, 0, APOYADA + fuera)), (0, 0, alto))
    return Marco(pos, (TUMBA, deg(alabeo), HOJA_I.rot[2]))


# cambio: cuánto ha cruzado la hoja (0 pupitre, 1 estrado), altura y separación añadidas, y alabeo.
CRUZA = curva((115, 0.0), (125, 1.0))
SUELTA = curva(
    (103, (0.0, 0.0, 0.0)), (106, (0.07, 0.06, -4.0)), (111, (0.42, 0.32, 9.0)), (113, (0.34, 0.28, 5.0)),
    (115, (0.34, 0.28, 5.0)), (120, (0.3, 0.34, -13.0)), (123, (0.24, 0.52, 5.0)), (125, (0.05, 0.34, 1.0)),
    (APOYA, (0.0, 0.0, 0.0)), (128, (0.0, 0.07, 0.0)), (129, (0.0, 0.0, 0.0)),
)


def marco_hoja(f):
    """La hoja de la izquierda: quieta en su pupitre hasta que cruza en arco, por delante de todo, al estrado."""
    e = CRUZA(f)
    alto, fuera, alabeo = SUELTA(f)
    b = 4 * e * (1 - e)
    m = Marco(mezcla(HOJA_I.pos, HOJA_F.pos, e), (TUMBA, deg(alabeo), mezcla(HOJA_I.rot[2], HOJA_F.rot[2], e)))
    m.pos = suma(suma(m.fuera((0, 0, fuera)), (0, 0, alto)), (0, -0.4 * b, 0.66 * b))
    return m


# El bolígrafo, en el estrado: dónde está la punta. En reposo apunta abajo, a la derecha de la hoja.
QUIETO, EN_ALTO = (1.12, -0.42, 1.86), (1.06, -0.62, 2.2)
INCL_PRESIDE = curva(
    (49, 8.0), (52, 11.0), (57, -3.0), (59, 0.0), (60, 0.0), (62, 15.0), (67, 19.0), (72, 24.0), (76, 26.0),
    (77, 26.0), (78, 31.0), (83, 38.0), (88, 38.0), (94, -2.0), (97, 0.0), (102, 0.0), (103, 3.0), (115, 3.0),
    (121, -3.0), (130, -3.0), (134, -5.0), (136, 24.0), (140, 24.0), (142, 25.0), (145, 5.0), (147, 0.0),
)


def en_hoja(x, y, z=0.0):
    return HOJA_D.fuera((x, y, CARA_HOJA + z))


def _trazos():
    """La punta: espera, se alza, traza un visto por fila (tres poses y una para salir) y vuelve arriba."""
    punta = [
        (49, QUIETO), (52, suma(QUIETO, (0.02, 0.05, -0.14))), (57, suma(EN_ALTO, (0, 0, 0.06))), (59, EN_ALTO),
        (60, EN_ALTO),
    ]
    for k, (f, y) in enumerate(zip(VISTOS, FILAS)):
        punta += [(f + d, en_hoja(VISTO_X + x, y + dy, 0.05 + 0.008 * k)) for d, (x, dy) in enumerate(VISTO)]
        # Tras las filas 3 y 5 (reposos) la punta se aparta a la izquierda y deja ver todos los vistos.
        aparte = (-0.36, 0.04, 0.2) if k in (2, 4) else (0.16, -0.06, 0.14)
        sale = en_hoja(VISTO_X + aparte[0], y + aparte[1], aparte[2])
        punta += [(f + 4, sale), (f + 5, sale)] if k == 2 else [(f + 4, sale)]
    return curva(*punta, (88, punta[-1][1]), (93, suma(EN_ALTO, (0.04, 0, 0.05))), (96, EN_ALTO))


PUNTA = _trazos()


def hombro_preside(f):
    raiz = Marco((SILLAS[1], FONDO, PISO), Z, JUEZ["escala"])
    return raiz.fuera(Marco((0, 0, CADERA), (deg(INCL_PRESIDE(f)), 0, 0)).fuera(HOMBRO))


def mano_boli(punta, hombro):
    """Punto a AGARRE de la punta y al alcance del brazo, por delante y a la izquierda, para no tapar los vistos."""
    d = suma(hombro, punta, -1)
    n = largo(d)
    u = tuple(c / n for c in d)
    brazo = min(1.96 * JUEZ["brazo"] * JUEZ["escala"], max(0.72, n - AGARRE + 0.04))
    x = (n * n + AGARRE * AGARRE - brazo * brazo) / (2 * n)
    w = (-0.55, -0.8, 0.25)
    w = suma(w, u, -sum(p * q for p, q in zip(w, u)))
    return suma(suma(punta, u, x), w, sqrt(max(0.0, AGARRE * AGARRE - x * x)) / largo(w))


EN_VASO = ((LAPICERO_T[0] - 0.03, LAPICERO_T[1], TAPA + 0.02), (0.08, 0.02, 1.0))


def pose_boli(f):
    """Punta, dirección y mano del bolígrafo. En `cambio` espera en su vaso y se tambalea con el golpe."""
    if f >= CORTE_C:
        punta, d = EN_VASO
        t = f - GOLPE
        if 0 <= t < 3:
            d = suma(d, ((0.0, 0.16, -0.08)[t], 0, 0))
    else:
        punta = PUNTA(f)
        d = suma(mano_boli(punta, hombro_preside(f)), punta, -1)
    n = largo(d)
    d = tuple(c / n for c in d)
    return punta, d, suma(punta, d, AGARRE)


# El tampón, en el estrado: cara y giro en x. En las dos primeras acciones descansa en la mesa.
SOBRE = en_hoja(*NOTA, 0.012)
LISTO, GIRO_LISTO, GIRO_SELLA = (0.34, 0.16, 2.52), 6.0, 90.0 - CAMERA[3]
SELLA = curva(
    (103, (*LISTO, GIRO_LISTO)), (106, (*suma(LISTO, (0, 0.02, 0.1)), 12.0)), (111, (*LISTO, GIRO_LISTO)),
    (115, (*LISTO, GIRO_LISTO)),
    (120, (*suma(LISTO, (0.02, 0.06, 0.08)), 0.0)), (127, (*LISTO, GIRO_LISTO)), (130, (*LISTO, GIRO_LISTO)),
    (134, (0.36, 0.14, 2.76, 10.0)), (GOLPE, (*SOBRE, GIRO_SELLA)), (137, (*SOBRE, GIRO_SELLA)),
    (138, (*en_hoja(*NOTA, 0.04), GIRO_SELLA)), (139, (*SOBRE, GIRO_SELLA)), (140, (*SOBRE, GIRO_SELLA)),
    (142, (*en_hoja(*NOTA, 0.09), GIRO_SELLA)), (145, (0.36, 0.06, 2.72, 16.0)), (147, (*LISTO, GIRO_LISTO)),
)


def pose_tampon(f):
    """Cara, rotación y mano del tampón."""
    if f < CORTE_C:
        m = Marco((*SELLO_MESA, TAPA), (0, 0, deg(8)))
    else:
        x, y, z, a = SELLA(f)
        m = Marco((x, y, z), (deg(a), 0, 0))
    return m, m.fuera((0, 0, TAMPON))


def con(cabeceo, giro):
    """Cabeceo y giro de cabeza en una sola función."""
    a, b = curva(*cabeceo), curva(*giro)
    return lambda f: (a(f), b(f))


def anima_alumno(p):
    colgada, atras, arriba, puno = (-0.3, -0.08, -0.16), (-0.36, -0.2, -0.1), (-0.52, -0.16, 0.86), (-0.5, -0.16, 0.8)
    incl = curva(
        (1, 2.0), (3, 5.0), (8, -4.0), (9, -2.0), (10, -2.0), (13, -4.0), (19, 15.0), (21, 10.0), (22, 11.0),
        (40, 11.0), (44, 0.0), (89, 0.0), (92, 4.0), (95, 0.0), (102, 0.0), (103, 4.0), (106, 9.0), (111, -6.0),
        (113, -4.0), (115, -4.0), (119, 10.0), (124, 0.0), (141, 0.0), (145, -5.0), (147, -3.0),
    )
    cabeceo = [(1, 6.0), (3, 12.0), (8, -12.0), (9, -8.0), (10, -8.0), (13, -12.0), (19, 18.0), (22, 14.0), (23, 14.0)]
    for k, f in enumerate(ACIERTOS):  # sigue las filas con un golpe de cabeza en cada acierto
        cabeceo += [(f, 8.0 + 3 * k), (f + 1, 16.0 + 3 * k)]
    cabeceo += [
        (40, 28.0), (43, -8.0), (45, -4.0), (90, -4.0), (93, 16.0), (96, -4.0), (102, -4.0), (103, 10.0), (106, 16.0),
        (111, -8.0), (113, -6.0), (115, -6.0), (120, -16.0), (127, -2.0), (136, -2.0), (137, -9.0), (139, -4.0),
    ]
    giro = [
        (40, 20.0), (45, -12.0), (49, -12.0), (54, 24.0), (102, 24.0), (103, 18.0), (115, 18.0), (126, 28.0),
        (141, 28.0), (146, 8.0),
    ]
    cabeza = con(cabeceo, giro)
    libre = curva(
        (40, colgada), (41, atras), (43, arriba), (45, puno), (48, puno), (49, colgada), (141, colgada), (142, atras),
        (145, arriba), (147, puno),
    )
    agarra = curva((115, 1.0), (120, 0.0))
    baja = curva((115, (0.42, -0.2, 0.2)), (121, (0.44, -0.2, 0.26)), (126, (0.3, -0.08, -0.16)))

    def derecha(f):
        if f < CORTE_C:
            return "mundo", marco_plantilla(f).fuera(ASA)
        borde = marco_hoja(min(f, 115)).fuera((-HOJA_W / 2 - 0.03, ASA[1] + 0.06, 0.01))
        return "mezcla", baja(f), borde, agarra(f)

    p.anima(incl, cabeza, lambda f: ("cuerpo", libre(f)), derecha)


def anima_tribunal(jueces):
    hundida = 36.0  # leyendo, con la cabeza baja
    for i, juez in enumerate(jueces):
        centro, x, d = i == 1, SILLAS[i], (1, 0, 2)[i]  # cada cual con su retardo
        lado = (1, 0, -1)[i]  # hacia dónde queda el centro
        fondo = 30.0 if centro else 26.0
        # Levantan la cabeza; miran la hoja mientras se marca y asienten dos veces.
        cabeceo = [
            (49, hundida), (51 + d, hundida + 7), (54 + d, -13.0), (57 + d, -4.0), (60, -4.0), (64, fondo), (88, fondo),
            (90, -10.0), (92, 34.0), (94, -10.0), (96, 26.0), (98, -4.0), (102, -4.0),
        ]
        # Ven llegar la otra hoja, siguen el golpe y asienten.
        cabeceo += [
            (103, 8.0), (106 + d, 14.0), (111 + d, 2.0), (115, 2.0), (120, -12.0), (125, 4.0), (127, 22.0), (129, 16.0),
            (130, 16.0), (134, 2.0), (136, 26.0), (139, 20.0), (140, 20.0), (142, -10.0), (144, 34.0), (146, -6.0),
            (147, 0.0),
        ]
        giro = [
            (49, 0.0), (54 + d, 10.0 * lado), (57 + d, 0.0), (60, 0.0), (64, 26.0 * lado), (88, 26.0 * lado), (92, 0.0),
            (103, 0.0), (111, -34.0 + 6 * lado), (115, -34.0 + 6 * lado), (121, -14.0), (127, 24.0 * lado),
            (141, 24.0 * lado), (145, 0.0),
        ]
        incl = curva(
            (49, 8.0), (52, 11.0), (57, -3.0), (59, 0.0), (60, 0.0), (64, 11.0), (88, 11.0), (90, -2.0), (92, 8.0),
            (94, -2.0), (97, 0.0), (103, 0.0), (111, 6.0), (115, 6.0), (121, -4.0), (127, 12.0), (129, 10.0),
            (140, 10.0), (142, -3.0), (144, 8.0), (147, 0.0),
        )
        brinco = curva((135, 0.0), (137, 0.0 if centro else 0.09), (139, 0.0))
        apoyo = [(x + s * 0.2, 0.33, TAPA + 0.08) for s in (-1, 1)]

        def derecha(f, centro=centro, apoyo=apoyo):
            if not centro:
                return "mundo", apoyo[1]
            return "mundo", pose_boli(f)[2] if f < CORTE_C else pose_tampon(f)[1]

        def izquierda(f, apoyo=apoyo):
            return "mundo", apoyo[0]

        juez.anima(INCL_PRESIDE if centro else incl, con(cabeceo, giro), izquierda, derecha, brinco)


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, ESCENA.rot)
    mirar = deg(cfg.get("angle", CAMERA[2]) - CAMERA[2])  # lo que mira a cámara, dentro de la escena ya girada
    pupitre(escena)
    taburete(escena)
    sala = estrado(escena)
    aguja = bodegon(escena, mirar)

    # ---- hojas
    mia = hoja(escena, HOJA_I, MIAS, CELESTE)
    suya = hoja(sala, HOJA_D, SUYAS, violet)
    graba(mia, "location", lambda f: marco_hoja(f).pos)
    graba(mia, "rotation_euler", lambda f: marco_hoja(f).rot)
    graba(suya, "scale", lambda f: 1.0 if f < CORTE_C else HIDE)
    for f0, c, y in zip(ACIERTOS, MIAS, FILAS):
        e = group("Acierto", mia, (BURBUJAS[c], y, APOYADA + 0.012))
        cyl(e, Z, RADIO + 0.008, 0.05, lit(mint, 1.5), 0.012, n=32)
        ring(e, (0, 0, 0.016), RADIO + 0.034, 0.02, lit(mint, 1.1))
        graba(e, "scale", aparece(f0, CORTE_C - 1, otro=41))
    for f0, y in zip(VISTOS, FILAS):
        e = visto(suya, (VISTO_X, y, CARA_HOJA + 0.026), VERDE)
        # Saltan poco: no deben pisar la última burbuja.
        latido = (1.04, 1.1, 1.08, 1.03, 1.0)
        graba(e, "scale", aparece(f0 + 1, CORTE_C - 1, (0.45, 0.85, 1.1, 1.0), 91, latido))

    # ---- sello de la casilla de nota: placa cuadrada menta con su visto, y un destello cuadrado al descubrirse
    sello = group("Sello", mia, (*NOTA, CARA_HOJA + 0.01))
    box(sello, Z, (NOTA_L + 0.05, NOTA_L + 0.05, 0.02), lit(mint, 1.0), 0.008)
    for s in (-1, 1):
        box(sello, (s * 0.274, 0, 0.011), (0.02, 0.568, 0.008), ice, 0.003)
        box(sello, (0, s * 0.274, 0.011), (0.568, 0.02, 0.008), ice, 0.003)
    visto(sello, (-0.015, 0.004, 0.022), VERDE, 1.5, 0.05)
    latido = {141: 1.0, 142: 1.12, 143: 1.22, 144: 1.12, 145: 1.0}
    graba(sello, "scale", lambda f: HIDE if f < GOLPE else latido.get(f, 1.0))
    onda = group("Onda", mia, (*NOTA, CARA_HOJA + 0.03))
    m = 0.36
    line(onda, [(-m, -m, 0), (m, -m, 0), (m, m, 0), (-m, m, 0)], 0.02, lit(mint, 2.0), closed=True)
    tam = {GOLPE: 0.9, GOLPE + 1: 1.15, GOLPE + 2: 1.35, 142: 0.95, 143: 1.2, 144: 1.4}
    graba(onda, "scale", lambda f: tam.get(f, HIDE))

    # ---- lo que se lleva en la mano
    calco = plantilla(escena)
    graba(calco, "location", lambda f: marco_plantilla(f).pos)
    graba(calco, "rotation_euler", lambda f: marco_plantilla(f).rot)
    graba(calco, "scale", lambda f: 1.0 if f < CORTE_C else HIDE)
    boli = boligrafo(sala)
    graba(boli, "location", lambda f: pose_boli(f)[0])
    graba(boli, "rotation_euler", lambda f: eje(pose_boli(f)[1]))
    sello_t = tampon(sala)
    graba(sello_t, "location", lambda f: pose_tampon(f)[0].pos)
    graba(sello_t, "rotation_euler", lambda f: pose_tampon(f)[0].rot)

    # ---- personas
    alumno = Figura(escena, "Alumno", ALUMNO["pos"], ALUMNO["giro"], ALUMNO["escala"], ALUMNO["brazo"], co, "#332435")
    anima_alumno(alumno)
    pelos, pieles = ("#d5dbe2", "#4a2f2a", "#231f2e"), ("#e0a883", "#be7556", "#8d5238")
    jueces = [
        Figura(sala, "Tribunal",
            (x, FONDO, PISO), JUEZ["giro"], JUEZ["escala"], JUEZ["brazo"], violet, pelo, piel, toga=True)
        for x, pelo, piel in zip(SILLAS, pelos, pieles)
    ]
    for s in (-1, 1):  # gafas de quien preside
        ring(jueces[1].cabeza, (s * 0.078, -0.195, 0.15), 0.055, 0.01, brass(), rot=(pi / 2, 0, 0))
    anima_tribunal(jueces)

    # ---- el minutero avanza con cada fila corregida y con el golpe del tampón
    pasos, angulo = [(1, 0.0)], 0.0
    for f in (*ACIERTOS, *VISTOS, GOLPE):
        pasos.append((f, angulo))
        angulo -= 30.0
        pasos.append((f + 2, angulo))
    minutero = curva(*pasos)
    graba(aguja, "rotation_euler", lambda f: (0.0, 0.0, deg(minutero(f))))
    return dict(ACCIONES)
