"""La cafetería: dos amigos hablan claro y la mesa de al lado lo oye; luego hablan en clave y ya no lo entiende.

Dos bocadillos enormes en relieve flotan sobre una mesa con dos tazas. A la izquierda, la pareja (verde salvia y azul
gris); a la derecha, el curioso del periódico, con boina y bigote. Al fondo, pared terracota con zócalo crema, y una
barra con cafetera bajo un toldo verde a rayas. No hay letras ni cifras: los bocadillos llevan renglones o formas
revueltas.

- `habla`: la amiga se inclina y levanta la mano; sale un bocadillo crema con tres renglones limpios. El curioso baja el
  periódico, se lleva la mano a la oreja y se inclina hacia ellos.
- `clave`: salen dos bocadillos de acero azulado, uno de cada amigo, llenos de triángulos, aros y zigzags. El curioso
  se inclina más, le sale un interrogante, se encoge de hombros y vuelve a taparse con el periódico.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  habla    1 la amiga toma impulso, se inclina y levanta la mano; él la mira                       reposo 9-10
          11 crece el bocadillo crema (11-17) y se escriben los tres renglones; él asiente          reposo 20-21
          22 el curioso baja el periódico (22-26), mano a la oreja (27) y se inclina                reposo 29-32
  clave   33 arranca sin bocadillos y con el curioso ya a la escucha; habla ella: primer bocadillo   reposo 42-43
          44 contesta él: segundo bocadillo; el curioso se inclina más                             reposo 52-53
          54 interrogante (54-58), se encoge de hombros (57-60) y sube el periódico (60-64)        reposo 64-66

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.balanza import placa
from maquetas.gestos import cadena, sacude, valores_gesto, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (6.8, 1.4, 30, 14)
ACCIONES = dict(habla=[1, 32], clave=[33, 66])
# El impulso y la inclinación de ella, los tres bocadillos pasados de tamaño, el curioso pasado y los brazos abiertos.
EXTREMOS = [4, 7, 15, 26, 39, 49, 50, 58]
# El bocadillo crema, entero; la mano en la oreja, quieta; el segundo bocadillo de acero, entero.
LATE_ANCHORS = {"bocadillo": 20, "habla": 29, "clave": 52}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "bocadillo": (-1.5015, -0.7507, 2.78),
    "amigos": (-0.6353, -0.7953, 1.34),
    "curioso": (1.7632, -0.1842, 1.2),
    "habla": (1.0236, -0.1121, 1.4347),
    "clave": (0.1814, -0.267, 2.82),
    "foco": (0.4256, -0.1772, 1.86),
}

S = 0.36  # suelo, sobre la tapa de la peana
FIN = ACCIONES["clave"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 18  # giro de la escena en el mundo; la cámara queda 12 grados a su derecha

TERRACOTA, TERRACOTA_2, TERRACOTA_3 = "#c4744a", "#96502e", "#6f3a22"
CREMA, MARFIL, ARENA = "#f1e3c6", "#fbf3df", "#dcc39a"
VERDE, VERDE_2 = "#2f7d5b", "#225f45"
MADERA, MADERA_2 = "#9a6a41", "#6e4829"
SALVIA, AZUL_GRIS = "#7fa58c", "#6f879c"
ACERO, ACERO_2, ACERO_3 = "#8ba5ba", "#4d6579", "#2f4457"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"
CAFE = "#5a3524"

# Mesa de los amigos y mesa del curioso: centro, radio y altura del tablero.
MESA, MESA_R, MESA_Z = (-0.85, -0.46), 0.58, S + 0.74
MESITA, MESITA_R, MESITA_Z = (2.32, -0.42), 0.34, S + 0.68
ASIENTO = S + 0.42
MURO = 1.35
BARRA = (1.72, 0.95, S + 1.0)
# Cuerpo sentado, sin escalar y con el origen en el centro del asiento (al frente, -y).
ESCALA, TRONCO, HUESO = 1.15, 0.05, 0.25
# Bocadillos: punta del rabillo (ahí nacen), desvío del cuerpo, ancho y alto.
CREMOSO = ((-1.36, -0.12, 1.88), 0.5, 3.32, 1.24)
CLAVE_1 = ((-1.36, -0.12, 1.88), -0.37, 1.68, 1.12)
CLAVE_2 = ((-0.34, -0.18, 1.98), 0.43, 1.68, 1.12)
RABILLO = 0.28  # lo que cuelga por debajo del cuerpo


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def euler(p, e):
    """Un punto girado como lo hace Blender: primero en x, luego en y y luego en z (grados)."""
    x, (y, z) = p[0], gira(p[1:], e[0])
    z, x = gira((z, x), e[1])
    return (*gira((x, y), e[2]), z)


def deshace(p, e):
    """El giro contrario a `euler`."""
    (x, y), z = gira(p[:2], -e[2]), p[2]
    z, x = gira((z, x), -e[1])
    return (x, *gira((y, z), -e[0]))


def suma(a, b, k=1):
    return tuple(p + k * q for p, q in zip(a, b))


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f == f1:
                return b
            if f < f1:
                t = suave((f - f0) / (f1 - f0))
                return suma(a, suma(b, a, -1), t) if isinstance(a, tuple) else a + (b - a) * t
        return hitos[-1][1]
    return valor


def paso(inicio, fin, desde, hasta, previo=0.08, pasa=0.06):
    """Un gesto con peso (`maquetas.gestos`) como función de la pose."""
    tabla = dict(valores_gesto(inicio, fin, desde, hasta, previo, pasa))
    return lambda f: tabla[min(fin, max(inicio, f))]


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# El periódico, en el asiento del curioso: dónde está y cuánto se tumba (grados en x).
TAPA, BAJO = (0.0, -0.38, 0.7), (-0.05, -0.43, 0.3)
PERIODICO = pista((1, TAPA), (11, TAPA), (15, suma(TAPA, (0, 0, -0.05))), (19, TAPA), (22, TAPA),
                  (23, suma(TAPA, (0, 0, 0.04))), (26, suma(BAJO, (0, 0, -0.03))), (28, BAJO), (54, BAJO),
                  (57, suma(BAJO, (0.12, 0, 0.03))),
                  (60, suma(BAJO, (0.1, 0, 0.02))),
                  (63, suma(TAPA, (0, 0, 0.05))), (64, TAPA))
TUMBA = pista((1, 4.0), (22, 4.0), (26, -59.0), (28, -55.0), (60, -55.0), (63, 9.0), (64, 4.0))


def en_periodico(lado):
    """El borde del periódico donde agarra la mano, medido en el asiento."""
    return lambda f: suma(PERIODICO(f), euler((lado * 0.4, -0.01, -0.06), (TUMBA(f), 0, 0)))


class Sentada:
    """El papel de una persona sentada: torso, cabeza, hombros y a dónde van sus manos en cada pose.

    Una mano va a un punto del torso («t») o del asiento («s», función de la pose). El codo se dobla solo."""

    def __init__(self, sitio, rumbo, torso, cabeza, manos, hombros=((1, 0.0),)):
        self.sitio, self.rumbo, self.manos = sitio, rumbo, manos
        self.torso, self.cabeza, self.hombros = pista(*torso), pista(*cabeza), pista(*hombros)

    def al_torso(self, p, f):
        return deshace(suma(p, (0, 0, TRONCO), -1), self.torso(f))

    def a_la_escena(self, p, f):
        """Un punto del torso, en la escena."""
        x, y, z = suma(euler(p, self.torso(f)), (0, 0, TRONCO))
        return suma((*gira((x * ESCALA, y * ESCALA), self.rumbo), z * ESCALA), (*self.sitio, ASIENTO))

    def hombro(self, lado, f):
        return lado * 0.24, -0.02, 0.38 + self.hombros(f)

    def mano(self, lado, f):
        def sitio(hito):
            return self.al_torso(hito[2](f), f) if hito[1] == "s" else hito[2]
        filas = self.manos[lado]
        if f <= filas[0][0]:
            return sitio(filas[0])
        for a, b in zip(filas, filas[1:]):
            if f <= b[0]:
                return suma(sitio(a), suma(sitio(b), sitio(a), -1), suave((f - a[0]) / (b[0] - a[0])))
        return sitio(filas[-1])

    def brazo(self, lado, f):
        """(codo, giro del brazo, giro del antebrazo, estirón) para que la mano llegue a su punto."""
        a, b = self.hombro(lado, f), self.mano(lado, f)
        d = suma(b, a, -1)
        largo = hypot(*d)
        k = max(1.0, largo / (1.995 * HUESO))
        # El codo sale hacia fuera y hacia abajo, en perpendicular a la línea del hombro a la mano.
        fuera = (lado * 0.7, 0.3, -0.65)
        fuera = suma(fuera, d, -sum(p * q for p, q in zip(fuera, d)) / largo ** 2)
        saca = max(0.0, (k * HUESO) ** 2 - largo ** 2 / 4) ** 0.5 / hypot(*fuera)
        codo = suma(suma(a, d, 0.5), fuera, saca)
        return codo, apunta(suma(codo, a, -1)), apunta(suma(b, codo, -1)), k


def en_mesa(lado):
    """La mano libre, apoyada en el tablero."""
    return lambda f: (lado * 0.09, -0.48, (MESA_Z - ASIENTO) / ESCALA + 0.066)


AMIGA = Sentada(
    (-1.8, -0.36), 65,
    torso=((1, (3, 0, 0)), (4, (-8, 0, 0)), (7, (19, 0, 0)), (9, (15, 0, 0)), (32, (15, 0, 0)), (33, (3, 0, 0)),
           (35, (-7, 0, 0)), (38, (19, 0, 0)), (40, (15, 0, 0)), (44, (15, 0, 0)), (48, (4, 0, 0)), (66, (4, 0, 0))),
    cabeza=((1, (0, 0, 0)), (4, (-8, 0, 0)), (8, (4, 0, -6)), (11, (4, 0, -6)), (13, (-4, 5, -6)), (15, (6, -4, -6)),
            (17, (-3, 4, -6)), (20, (0, 0, -6)), (32, (0, 0, -6)), (33, (0, 0, 0)), (35, (-8, 0, 0)), (39, (4, 0, -6)),
            (44, (4, 0, -6)), (48, (0, 8, 0)), (66, (0, 8, 0))),
    manos={-1: ((1, "s", en_mesa(-1)),),
           1: ((1, "s", en_mesa(1)), (3, "s", en_mesa(1)), (7, "t", (0.24, -0.33, 0.84)), (9, "t", (0.24, -0.34, 0.77)),
               (11, "t", (0.24, -0.34, 0.77)), (14, "t", (0.34, -0.36, 0.6)), (17, "t", (0.24, -0.35, 0.81)),
               (19, "t", (0.24, -0.34, 0.77)), (32, "t", (0.24, -0.34, 0.77)), (33, "s", en_mesa(1)),
               (34, "s", en_mesa(1)), (38, "t", (0.24, -0.33, 0.84)), (40, "t", (0.24, -0.34, 0.77)),
               (44, "t", (0.24, -0.34, 0.77)), (48, "s", en_mesa(1)), (66, "s", en_mesa(1)))},
)
AMIGO = Sentada(
    (0.1, -0.36), -65,
    torso=((1, (3, 0, 0)), (4, (3, 0, 0)), (9, (9, 0, 0)), (32, (9, 0, 0)), (33, (3, 0, 0)), (44, (3, 0, 0)),
           (45, (-7, 0, 0)), (48, (19, 0, 0)), (50, (15, 0, 0)), (66, (15, 0, 0))),
    cabeza=((1, (0, 0, 0)), (4, (0, 0, 0)), (8, (0, 10, 6)), (16, (0, 10, 6)), (18, (16, 10, 6)), (20, (0, 10, 6)),
            (32, (0, 10, 6)), (33, (0, 0, 0)), (37, (0, 0, 0)), (40, (0, 9, 0)), (44, (0, 9, 0)), (45, (-8, 0, 0)),
            (49, (4, 0, 6)), (66, (4, 0, 6))),
    manos={1: ((1, "s", en_mesa(1)),),
           -1: ((1, "s", en_mesa(-1)), (44, "s", en_mesa(-1)), (48, "t", (-0.24, -0.33, 0.84)),
                (50, "t", (-0.24, -0.34, 0.77)), (66, "t", (-0.24, -0.34, 0.77)))},
)
OREJA = (-0.265, -0.07, 0.66)
CURIOSO = Sentada(
    (1.5, -0.36), -10,
    torso=((1, (0, 0, 0)), (22, (0, 0, 0)), (24, (-2, 3, 0)), (27, (7, -23, 0)), (29, (6, -20, 0)), (44, (6, -20, 0)),
           (46, (5, -17, 0)), (50, (9, -35, 0)), (52, (8, -32, 0)), (54, (8, -32, 0)), (57, (-7, 3, 0)),
           (59, (-4, 0, 0)), (64, (0, 0, 0)), (66, (0, 0, 0))),
    cabeza=((1, (8, 0, 0)), (22, (8, 0, 0)), (27, (-4, 6, -26)), (29, (-2, 8, -24)), (44, (-2, 8, -24)),
            (50, (-6, 14, -30)), (52, (-4, 14, -28)), (54, (-4, 14, -28)), (57, (-6, -16, 8)), (60, (-4, -16, 8)),
            (64, (8, 0, 0)), (66, (8, 0, 0))),
    hombros=((1, 0.0), (55, 0.0), (58, 0.09), (60, 0.07), (62, 0.0), (66, 0.0)),
    manos={1: ((1, "s", en_periodico(1)),),
           -1: ((1, "s", en_periodico(-1)), (23, "s", en_periodico(-1)), (27, "t", suma(OREJA, (-0.05, -0.02, 0.05))),
                (29, "t", OREJA), (54, "t", OREJA), (57, "t", (-0.64, -0.2, 0.6)), (59, "t", (-0.62, -0.2, 0.55)),
                (62, "s", en_periodico(-1)), (66, "s", en_periodico(-1)))},
)


def contactos():
    """Avisos de las poses en que un brazo se estira demasiado o se mete en la cabeza."""
    salida = []
    for quien, papel in (("amiga", AMIGA), ("amigo", AMIGO), ("curioso", CURIOSO)):
        for lado in (-1, 1):
            for f in range(1, FIN + 1):
                codo, _, _, k = papel.brazo(lado, f)
                mano = papel.mano(lado, f)
                cerca = min(hypot(*suma(suma(codo, suma(mano, codo, -1), t), (0, 0, 0.63), -1)) for t in (0.5, 0.8, 1))
                if k > 1.25 or cerca < 0.22:
                    salida.append(f"{quien} pose {f} lado {lado}: brazo x{k:.2f}, a {cerca:.2f} de la cabeza")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    def en_bocadillo(datos, dx, dz):
        (x, y, z), desvio, _, alto = datos
        return x + desvio + dx, y - 0.13, z + RABILLO + alto / 2 + dz
    escena = dict(
        bocadillo=en_bocadillo(CREMOSO, -0.8, 0.0),  # sobre el bocadillo crema (17-32); en `clave`, el primero (41-66)
        amigos=(MESA[0], MESA[1] - 0.1, MESA_Z + 0.24),  # entre los dos, sobre las tazas (siempre)
        curioso=(1.62, -0.72, 1.2),  # el pecho del curioso (28-60); antes y después, el periódico
        habla=CURIOSO.a_la_escena(OREJA, 29),  # la mano en la oreja (29-44)
        clave=en_bocadillo(CLAVE_2, 0.0, 0.0),  # el segundo bocadillo de acero (50-66)
        foco=(0.35, -0.3, 1.86),  # entre los bocadillos, la pareja y el curioso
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


def temblor(ob, *tramos):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro de reposo, con clave en los bordes de cada acción."""
    reposo = tuple(ob.rotation_euler)
    for tramo in tramos:
        sacude(ob, *tramo)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


def aparece(ob, inicio, crece, ultima, pasa=0.06):
    """Crece desde su origen entre `inicio` y `crece`, y sigue a la vista hasta `ultima`."""
    talla = paso(inicio, crece, HIDE, 1.0, 0, pasa)
    graba(ob, "scale", lambda f: (talla(f) if inicio < f <= ultima else HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def taza(par, sitio, color, escala=1.0):
    g = group("Taza", par, sitio, (0, 0, deg(-30)), escala)
    cyl(g, (0, 0, 0.012), 0.13, 0.024, MARFIL, 0.008, n=32)
    cyl(g, (0, 0, 0.1), 0.066, 0.15, color, 0.02, n=32, top=0.088)
    cyl(g, (0, 0, 0.17), 0.074, 0.014, CAFE, 0.004, n=28)
    ring(g, (0.1, 0, 0.1), 0.045, 0.015, color, rot=FRONT)
    return g


def hacer_local(escena):
    """Suelo de baldosas y pared: zócalo crema, friso de madera y revoco terracota, con balda y cuadro."""
    cyl(escena, (0, 0, S - 0.006), 2.78, 0.012, ARENA, 0.004, n=112)
    for i in range(-2, 3):
        d = i * 1.0
        largo = 2 * (2.72 ** 2 - d ** 2) ** 0.5
        for giro in (45, -45):
            box(escena, (*gira((d, 0), giro), S + 0.001), (0.018, largo, 0.004), TERRACOTA, 0.001, (0, 0, deg(giro)))
    x, w = -0.08, 5.0
    box(escena, (x, MURO + 0.1, 1.83), (w, 0.2, 2.94), TERRACOTA, 0.03)
    box(escena, (x, MURO - 0.02, S + 0.47), (w + 0.02, 0.06, 0.94), CREMA, 0.015)
    for i in range(1, 6):
        box(escena, (x - w / 2 + i * 0.6, MURO - 0.052, S + 0.5), (0.02, 0.012, 0.8), ARENA, 0.003)
    box(escena, (x, MURO - 0.03, S + 0.06), (w + 0.04, 0.1, 0.12), MADERA_2, 0.02)
    box(escena, (x, MURO - 0.035, S + 0.97), (w + 0.04, 0.1, 0.07), MADERA, 0.02)
    box(escena, (x, MURO + 0.08, 3.33), (w + 0.08, 0.3, 0.09), CREMA, 0.025)
    # Balda con tazas y un cuadro de montañas, a la vista hasta que sale el bocadillo.
    box(escena, (-1.62, MURO - 0.11, 2.16), (1.1, 0.24, 0.05), MADERA, 0.015)
    for i, color in enumerate((VERDE, MARFIL, AZUL_GRIS)):
        taza(escena, (-1.98 + i * 0.36, MURO - 0.13, 2.185), color, 1.1)
    box(escena, (-0.35, MURO - 0.03, 2.42), (0.9, 0.06, 0.68), MADERA_2, 0.02)
    box(escena, (-0.35, MURO - 0.065, 2.42), (0.78, 0.02, 0.56), MARFIL, 0.006)
    line(escena, [(-0.66, MURO - 0.08, 2.24), (-0.46, MURO - 0.08, 2.5), (-0.36, MURO - 0.08, 2.38),
                  (-0.2, MURO - 0.08, 2.58), (-0.04, MURO - 0.08, 2.24)], 0.02, VERDE)
    ball(escena, (-0.58, MURO - 0.08, 2.58), (0.06, 0.015, 0.06), gold)


def hacer_barra(escena):
    """Barra de madera con encimera crema, cafetera y balda de botellas, bajo el toldo."""
    x, y, z = BARRA
    box(escena, (x, y, S + 0.47), (1.38, 0.42, 0.94), MADERA, 0.03)
    for i in range(3):
        box(escena, (x - 0.44 + i * 0.44, y - 0.215, S + 0.5), (0.36, 0.03, 0.66), TERRACOTA_2, 0.012)
    line(escena, [(x - 0.66, y - 0.31, S + 0.17), (x + 0.6, y - 0.31, S + 0.17)], 0.024, brass())
    box(escena, (x, y - 0.02, z - 0.03), (1.48, 0.52, 0.07), MARFIL, 0.022)
    c = group("Cafetera", escena, (2.06, y + 0.02, z + 0.005))
    box(c, (0, 0, 0.065), (0.62, 0.36, 0.13), rims, 0.02)
    box(c, (0, 0.09, 0.27), (0.6, 0.18, 0.34), VERDE, 0.03)
    box(c, (0, 0, 0.45), (0.64, 0.36, 0.15), VERDE, 0.04)
    box(c, (0, 0, 0.535), (0.58, 0.32, 0.025), brass(), 0.008)
    cyl(c, (0, -0.19, 0.45), 0.055, 0.02, MARFIL, 0.006, FRONT, n=28)
    for s in (-1, 1):
        cyl(c, (s * 0.15, -0.09, 0.35), 0.055, 0.07, rims, 0.012, n=24)
        line(c, [(s * 0.15, -0.12, 0.33), (s * 0.15, -0.28, 0.32)], 0.018, ink)
        cyl(c, (s * 0.15, -0.09, 0.17), 0.04, 0.08, MARFIL, 0.01, n=20, top=0.05)
    box(escena, (1.42, MURO - 0.1, 2.02), (0.76, 0.2, 0.045), MADERA_2, 0.012)
    for i, color in enumerate((VERDE_2, gold, NIEBLA)):
        cyl(escena, (1.18 + i * 0.24, MURO - 0.1, 2.17), 0.062, 0.26, color, 0.02, n=20, top=0.026)


def hacer_toldo(escena):
    """Toldo a rayas verdes y crema con su barra. Devuelve las ondas del faldón, que cuelgan de ella."""
    x0, x1, n = 0.98, 2.5, 7
    ancho = (x1 - x0) / n
    alto, fondo = 0.42, 0.78
    ondas = []
    for i in range(n):
        x, color = x0 + (i + 0.5) * ancho, MARFIL if i % 2 else VERDE
        box(escena, (x, MURO - fondo / 2, 2.98), (ancho, hypot(alto, fondo), 0.035), color, 0.004,
            (atan2(alto, fondo), 0, 0))
        o = group("Onda", escena, (x, MURO - fondo, 2.76))
        box(o, (0, 0, -0.07), (ancho, 0.03, 0.14), color, 0.004)
        cyl(o, (0, 0, -0.14), ancho / 2, 0.028, color, 0.004, FRONT, n=28)
        ondas.append(o)
    line(escena, [(x0 - 0.03, MURO - fondo, 2.77), (x1 + 0.03, MURO - fondo, 2.77)], 0.026, brass())
    for x in (x0 + 0.02, x1 - 0.02):
        line(escena, [(x, MURO, 2.6), (x, MURO - fondo + 0.02, 2.75)], 0.018, brass())
    return ondas


def hacer_mesas(escena):
    """La mesa de los amigos, con sus tazas, y la del curioso. Devuelve las dos tazas."""
    for (x, y), r, z in ((MESA, MESA_R, MESA_Z), (MESITA, MESITA_R, MESITA_Z)):
        cyl(escena, (x, y, z - 0.03), r, 0.06, CREMA, 0.02, n=72)
        ring(escena, (x, y, z - 0.03), r, 0.018, brass())
        cyl(escena, (x, y, (S + z) / 2 - 0.02), 0.05, z - S - 0.08, TERRACOTA_3, 0.01, n=24)
        cyl(escena, (x, y, S + 0.03), r * 0.52, 0.06, TERRACOTA_3, 0.02, n=40, top=r * 0.34)
    # La carta plegada, lisa, y el cruasán del curioso.
    for s in (-1, 1):
        box(escena, (MESA[0], MESA[1] + 0.26 + s * 0.045, MESA_Z + 0.115), (0.26, 0.014, 0.24), VERDE, 0.005,
            (deg(s * 20), 0, 0))
    x, y = MESITA
    ring(escena, (x + 0.06, y - 0.13, MESITA_Z + 0.04), 0.075, 0.034, gold, a0=0.4, a1=pi + 0.5)
    taza(escena, (x - 0.02, y + 0.12, MESITA_Z), VERDE, 0.95)
    return [taza(escena, (MESA[0] + s * 0.17, MESA[1] - 0.29, MESA_Z), TERRACOTA, 1.25) for s in (-1, 1)]


def hacer_planta(escena):
    m = group("Planta", escena, (-2.3, 0.86, S))
    cyl(m, (0, 0, 0.2), 0.17, 0.4, TERRACOTA_2, 0.03, top=0.23)
    ring(m, (0, 0, 0.38), 0.225, 0.024, TERRACOTA_2)
    cyl(m, (0, 0, 0.385), 0.2, 0.02, CAFE, 0.004)
    mata = group("Mata", m, (0, 0, 0.39))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.05), (80, 18, 0.85), (155, 15, 0.9), (230, 17, 0.75),
                                            (300, 20, 0.8), (40, 30, 0.5), (200, 32, 0.5))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_persona(escena, nombre, papel, torso, piel, pelo, extra):
    """Silla y persona sentada que sigue su papel. Devuelve el grupo del asiento."""
    g = group(nombre, escena, (*papel.sitio, ASIENTO), (0, 0, deg(papel.rumbo)))
    cyl(g, (0, 0.02, -0.035), 0.27, 0.07, MADERA, 0.025, n=40)
    for s in (-1, 1):
        for d in (-1, 1):
            cyl(g, (s * 0.17, 0.02 + d * 0.17, -0.23), 0.024, 0.38, MADERA_2, 0.006, n=14)
    ring(g, (0, 0.27, 0.0), 0.23, 0.026, MADERA_2, a0=0, a1=pi, rot=(pi / 2, 0, 0)).scale = (1, 2.1, 1)
    box(g, (0, 0.27, 0.36), (0.36, 0.035, 0.1), MADERA, 0.014)
    c = group("Cuerpo", g, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, -0.2, 0.075), 0.088, 0.44, CARA, 0.035, FRONT, top=0.078)
        ball(c, (s * 0.1, -0.41, 0.07), 0.084, CARA)
        cyl(c, (s * 0.1, -0.42, -0.14), 0.07, 0.4, CARA, 0.02, top=0.08)
        box(c, (s * 0.1, -0.46, -0.325), (0.14, 0.25, 0.075), ink, 0.03)
    t = group("Torso", c, (0, 0, TRONCO))
    cyl(t, (0, 0, 0.22), 0.215, 0.46, torso, 0.08, top=0.18)
    cyl(t, (0, 0, 0.47), 0.078, 0.1, piel)
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        a = group("Brazo", t)
        ball(a, Z, 0.078, torso)
        cyl(a, (0, 0, -HUESO / 2), 0.062, HUESO, torso, 0.012, top=0.072)
        b = group("Antebrazo", t)
        ball(b, Z, 0.063, torso)
        cyl(b, (0, 0, -0.1), 0.054, 0.2, torso, 0.012, top=0.062)
        cyl(b, (0, 0, -0.19), 0.06, 0.03, MARFIL, 0.008)
        ball(b, (0, 0, -HUESO), 0.066, piel)
        graba(a, "location", lambda f, s=s: papel.hombro(s, f))
        graba(a, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[1])
        graba(b, "location", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[2])
        for hueso in (a, b):
            graba(hueso, "scale", lambda f, s=s: (1, 1, papel.brazo(s, f)[3]))
    extra(t, n)
    graba(t, "rotation_euler", lambda f: tuple(deg(v) for v in papel.torso(f)))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    return c


def aire_amiga(t, n):
    """Moño, pendientes y pañuelo crema."""
    ball(n, (0, 0.16, 0.37), (0.1, 0.1, 0.09), "#2f2a33", n=20)
    for s in (-1, 1):
        ball(n, (s * 0.205, -0.02, 0.06), 0.022, brass(), n=12)
    ring(t, (0, 0, 0.435), 0.105, 0.036, CREMA)
    box(t, (0.05, -0.2, 0.36), (0.07, 0.03, 0.16), CREMA, 0.012, (deg(6), 0, deg(8)))


def aire_amigo(t, n):
    """Flequillo, cuello de la camisa y botones."""
    ball(n, (0.05, -0.09, 0.3), (0.14, 0.09, 0.06), "#c79a5b", n=18)
    ring(t, (0, 0, 0.435), 0.1, 0.028, MARFIL)
    for z in (0.16, 0.29):
        ball(t, (0, -0.205 + z * 0.04, z), (0.018, 0.012, 0.018), MARFIL, n=12)


def aire_curioso(t, n):
    """Boina, gafas de latón, bigote y chaleco de punto."""
    cyl(n, (0, 0.03, 0.335), 0.2, 0.08, VERDE_2, 0.035, (deg(-6), deg(7), 0), n=40, top=0.15)
    ball(n, (0.01, 0.03, 0.385), 0.026, VERDE_2, n=12)
    for s in (-1, 1):
        ring(n, (s * 0.076, -0.195, 0.15), 0.052, 0.009, brass(), rot=FRONT)
        ball(n, (s * 0.05, -0.19, 0.055), (0.06, 0.028, 0.024), "#8b8f96", n=14)
    ball(n, (0, -0.2, 0.1), (0.026, 0.03, 0.026), "#cf9570", n=12)
    box(t, (0, -0.202, 0.21), (0.022, 0.03, 0.32), MADERA_2, 0.006, (deg(5), 0, 0))
    ring(t, (0, 0, 0.435), 0.1, 0.028, MARFIL)


def hacer_periodico(c):
    """Periódico abierto de dos hojas, con foto y renglones; se mueve con el asiento."""
    g = group("Periódico", c)
    tiembla = group("Temblor", g)
    for s in (-1, 1):
        h = group("Hoja", tiembla, Z, (0, 0, deg(s * 7)))
        box(h, (s * 0.2, 0, 0), (0.4, 0.016, 0.6), MARFIL, 0.005)
        box(h, (s * 0.2, 0.012, -0.01), (0.385, 0.01, 0.58), ARENA, 0.004)
        box(h, (s * 0.2, -0.011, 0.24), (0.32, 0.008, 0.05), ACERO_3, 0.003)
        if s < 0:
            box(h, (-0.2, -0.011, 0.09), (0.32, 0.008, 0.18), ACERO, 0.003)
        for i in range(3 if s < 0 else 6):
            z = (-0.05 if s < 0 else 0.17) - i * 0.062
            box(h, (s * 0.2 - (0.04 if i % 3 == 2 else 0), -0.011, z), (0.24 if i % 3 == 2 else 0.32, 0.008, 0.024),
                rims, 0.003)
    graba(g, "location", PERIODICO)
    graba(g, "rotation_euler", lambda f: (deg(TUMBA(f)), 0, 0))
    temblor(tiembla, (13, 19, (0, 2.5, 0)))
    return g


def plancha(par, centro, ancho, alto, radio, grueso, color):
    """Rectángulo de esquinas redondas, de pie en el plano x-z."""
    x, z = ancho / 2 - radio, alto / 2 - radio
    placa(par, [[(sx * x + radio * cos(a + k * pi / 20), sz * z + radio * sin(a + k * pi / 20))
                 for sx, sz, a in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, pi * 1.5)) for k in range(11)]],
          grueso, color, centro, "Plancha", 0.035)


def hacer_bocadillo(escena, nombre, datos, giro, color, canto):
    """Bocadillo en relieve con el origen en la punta del rabillo. Devuelve (grupo que crece, cuerpo, centro)."""
    punta, desvio, ancho, alto = datos
    ve = group(nombre, escena, punta)
    g = group("Hacia la cámara", ve, Z, (0, 0, deg(giro)))
    centro = (desvio, 0, RABILLO + alto / 2)
    vuelca = atan2(0.2 if desvio > 0 else -0.2, 0.42)
    plancha(g, centro, ancho, alto, 0.34, 0.18, color)
    # El canto: un tubo que sigue el contorno.
    x, z, r = ancho / 2 - 0.34, alto / 2 - 0.34, 0.35
    line(g, [(centro[0] + sx * x + r * cos(a + k * pi / 16), 0.03, centro[2] + sz * z + r * sin(a + k * pi / 16))
             for sx, sz, a in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, pi * 1.5)) for k in range(9)],
         0.065, canto, closed=True)
    for y, mas, tono in ((0.05, 0.05, canto), (0.0, 0.0, color)):
        rabo = group("Rabillo", g, (0, y, 0), (0, vuelca, 0), (1, 0.4, 1))
        cyl(rabo, (0, 0, 0.23 - mas / 2), 0.012 + mas * 0.5, 0.46 + mas, tono, 0.005, top=0.2 + mas)
    return ve, g, centro


def hacer_renglones(g, centro):
    """Tres renglones limpios que se escriben de izquierda a derecha."""
    for (dz, ancho), inicio in zip(((0.35, 2.55), (0.0, 2.7), (-0.35, 1.7)), cadena(3, 13, 1)):
        r = group("Renglón", g, (centro[0] - 1.35, -0.1, centro[2] + dz))
        box(r, (ancho / 2, 0, 0), (ancho, 0.07, 0.17), TERRACOTA_3, 0.03)
        crece = paso(inicio, inicio + 5, HIDE, 1.0, 0, 0.05)
        graba(r, "scale", lambda f, crece=crece, a=inicio: (crece(f) if a < f <= 32 else HIDE, 1, 1))


def hacer_formas(g, centro, inicio, semilla):
    """Nueve formas revueltas: triángulos, aros y zigzags. Saltan en cadena y giran al asentarse."""
    tonos = (MARFIL, ACERO_3, "#cfe3ee")
    for i in range(9):
        fila, col = divmod(i, 3)
        x = centro[0] + (col - 1) * 0.5 + 0.06 * sin(i * 2.3 + semilla)
        z = centro[2] + (1 - fila) * 0.34 + 0.035 * cos(i * 3.1 + semilla)
        q = group("Forma", g, (x, -0.11, z))
        tipo, color = (i * 2 + fila + semilla) % 3, tonos[(i + fila + semilla) % 3]
        if tipo == 0:
            line(q, [(0.15 * cos(a), 0, 0.15 * sin(a)) for a in (pi / 2, pi * 7 / 6, pi * 11 / 6)], 0.032, color,
                 closed=True)
        elif tipo == 1:
            ring(q, Z, 0.115, 0.034, color, rot=FRONT)
        else:
            line(q, [(-0.19 + k * 0.095, 0, 0.075 * (-1) ** k) for k in range(5)], 0.032, color)
        a = inicio + i // 3
        reposo = (37 * i + 20 * semilla) % 80 - 40
        vuelta = paso(a, a + 5, reposo + 150.0 * (-1) ** i, float(reposo), 0, 0.08)
        graba(q, "rotation_euler", lambda f, vuelta=vuelta: (0, deg(vuelta(f)), 0))
        aparece(q, a, a + 4, FIN, 0.2)


def hacer_interrogante(escena, giro):
    """Interrogante de geometría: tres cuartos de aro, un tubo y una bola."""
    ve = group("Interrogante", escena, (1.5, -0.4, 2.04))
    g = group("Hacia la cámara", ve, Z, (0, 0, deg(giro)))
    luz = lit(amber, 0.7)
    ball(g, (0, 0, 0.08), 0.078, luz, n=28)
    line(g, [(0, 0, 0.23), (0, 0, 0.42)], 0.062, luz)
    ring(g, (0, 0, 0.62), 0.2, 0.062, luz, a0=-pi / 2, a1=pi, rot=FRONT)
    aparece(ve, 54, 58, FIN, 0.12)
    ladea = dict(valores_sacude(56, 63, 14))
    graba(g, "rotation_euler", lambda f: (0, deg(ladea.get(f, 0)), deg(giro)))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_local(escena)
    hacer_barra(escena)
    ondas = hacer_toldo(escena)
    tazas = hacer_mesas(escena)
    mata = hacer_planta(escena)
    hacer_persona(escena, "Amiga", AMIGA, SALVIA, "#a9694a", "#2f2a33", aire_amiga)
    hacer_persona(escena, "Amigo", AMIGO, AZUL_GRIS, "#e6b491", "#c79a5b", aire_amigo)
    asiento = hacer_persona(escena, "Curioso", CURIOSO, CREMA, "#dba57f", "#8b8f96", aire_curioso)
    hacer_periodico(asiento)

    ve, g, centro = hacer_bocadillo(escena, "Bocadillo claro", CREMOSO, giro, MARFIL, TERRACOTA_3)
    aparece(ve, 11, 17, 32, 0.05)
    hacer_renglones(g, centro)
    for datos, inicio, semilla in ((CLAVE_1, 35, 0), (CLAVE_2, 45, 1)):
        ve, g, centro = hacer_bocadillo(escena, "Bocadillo en clave", datos, giro, ACERO, ACERO_2)
        aparece(ve, inicio, inicio + 6, FIN, 0.05)
        hacer_formas(g, centro, inicio, semilla)
    hacer_interrogante(escena, giro)

    # Reacciones: las tazas y la planta con cada bocadillo, y el faldón del toldo, en ola.
    temblor(tazas[0], (15, 20, (0, 7, 0)), (37, 42, (0, 7, 0)))
    temblor(tazas[1], (15, 20, (0, -7, 0)), (47, 52, (0, -7, 0)))
    temblor(mata, (14, 20, (3, 6, 0)), (37, 42, (3, 6, 0)))
    for i, onda in enumerate(ondas):
        a = i // 3
        temblor(onda, (13 + a, 18 + a, (16, 0, 0)), (45 + a, 50 + a, (16, 0, 0)), (55 + a, 60 + a, (12, 0, 0)))
    return dict(ACCIONES)
