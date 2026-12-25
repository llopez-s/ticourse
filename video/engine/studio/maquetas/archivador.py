"""El archivador: las unidades organizativas del dominio como cajones de un mueble.

Un archivador metálico enorme, verde salvia y latón. Cinco cajones: 1 y 2 (gente) en la columna izquierda; 3 (puestos),
4 (servidores) y 5 (administración) en la derecha. Cada uno lleva tarjetero, tirador, cerradura y piloto, con sitio a la
derecha para una hoja de instrucciones; dentro, carpetas de su color. A la izquierda, el técnico («tú», chaleco cian).
A la derecha, siempre en el mismo sitio, un llavero con insignias redondas de grupo. No hay letras.

- `abre`: los cinco cajones se abren en cadena, retroceden y se quedan entreabiertos con las carpetas asomando.
- `guarda`: el técnico alza la ficha de una persona, se abre el cajón 1, la ficha cae dentro y el cajón se cierra.
- `instruye`: el técnico lanza dos hojas de instrucciones; la celeste (tres casillas) se pega en el cajón 3 y la ámbar
  (cinco), en el 4. En cada uno asoman las carpetas con pestañas del mismo color.
- `delega`: el técnico lanza una llave a la técnica; con ella abre el cajón 3, pero el 4 no cede.
- `traslada`: la ficha de una persona pasa del cajón 2 al 1 y la hoja que lleva prendida cambia de la ámbar a la
  celeste. El llavero de insignias no se mueve.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  abre       1 se abren el 1 y el 2                                                             reposo 11-12
            12 se abren el 3, el 4 y el 5                                                       reposo 22-23
            23 retroceden en escalera y asoman las carpetas                                     reposo 30-32
  guarda    33 el técnico alza la ficha                                                         reposo 40-42
            42 se abre el cajón 1, la ficha vuela y cae dentro (50)                             reposo 55-56
            56 el cajón se cierra de golpe (60) y se enciende su tarjetero                      reposo 65-66
  instruye  67 vuela la hoja celeste y se pega en el 3 (74)                                     reposo 79-80
            80 se abre el 3 y asoman sus pestañas celestes                                      reposo 85-86
            86 vuela la ámbar, se pega en el 4 (92), que se abre con pestañas ámbar             reposo 98-100
  delega   101 vuela la llave y la técnica la coge (109)                                        reposo 111-112
           112 sube al escalón, mete la llave (117), la gira y tira: se abre el 3               reposo 123-124
           124 prueba en el 4 (128): tiembla, piloto coral y no se abre                         reposo 134-136
  traslada 137 se abre el 2 y sube la ficha con su hoja ámbar                                   reposo 146-147
           147 cruza por la izquierda; la hoja gira y enseña la celeste; se cierra el 2         reposo 156-157
           157 se abre el 1, la ficha entra y el cajón se queda entreabierto con la hoja fuera  reposo 168-170

Arranques: todas empiezan con los cinco cajones cerrados. En `instruye` y `delega` no hay hojas pegadas al empezar; en
`traslada`, el 1 lleva la celeste y el 2 la ámbar. La escena está girada `ESC` grados, para que abrir un cajón se note.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import (Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, material, rims,
                   ring)

CAMERA = (6.6, 1.55, 24, 14)
ACCIONES = dict(abre=[1, 32], guarda=[33, 66], instruye=[67, 100], delega=[101, 136], traslada=[137, 170])
# Medidas: el respingo y la ficha en marcha del técnico, la planta con cada golpe, la llave atrás y la ficha en lo alto.
EXTREMOS = [5, 7, 36, 61, 75, 102, 129, 154, 162]
# La ficha en alto, el tarjetero encendido, las hojas pegadas, la llave en el 4, el 3 abierto y la hoja celeste fuera.
LATE_ANCHORS = {"abre": 30, "ficha": 40, "guarda": 60, "instruye": 74, "delega": 123, "llave": 128, "traslada": 168}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cajon1": (-0.8716, 0.1537, 2.435),  # tarjetero, a medio abrir (como los demás cajones)
    "cajon2": (-0.8716, 0.1537, 1.305),  # gente de las oficinas
    "cajon3": (0.6746, -0.1189, 2.5485),  # puestos
    "cajon4": (0.6746, -0.1189, 1.795),  # servidores
    "cajon5": (0.6746, -0.1189, 1.0415),  # administración
    "llave": (0.2248, -0.3666, 1.55),  # anillo de la llave, metida en el 4 (128-136)
    "ficha": (-2.1404, -0.506, 2.3),  # la ficha en alto (40-42)
    "insignias": (2.3751, -0.0634, 1.71),  # entre las tres insignias (siempre)
    "abre": (-0.3333, -0.652, 0.985),  # frente del cajón 2, entreabierto (30-32)
    "guarda": (-0.5107, 0.2424, 1.965),  # frente del 1, ya cerrado (60-66)
    "instruye": (1.3077, -0.0986, 2.4035),  # hoja celeste en el 3 (74-100)
    "delega": (0.2373, -0.2957, 2.3035),  # cerradura del 3, abierto (123-136)
    "traslada": (-0.6879, -0.0716, 2.9),  # hoja celeste que asoma del 1 (168-170)
    "foco": (-0.3482, 0.2137, 1.62),  # centro de la columna izquierda, hacia la derecha
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["traslada"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -10  # giro de la escena en el mundo; la cámara queda 34 grados a la derecha del mueble
GIRO = CAMERA[2] - ESC

SALVIA, SALVIA_2, SALVIA_3, FONDO = "#86ab8f", "#a6c6ab", "#5f8569", "#22382d"
MARFIL = "#f8f0dc"
MENTA = "#18c79c"
PLACA_LUZ = "#ffe3a1"
CARPETAS = ("#efd9a0", "#a58be8", "#3f7fc0", "#b5714a", "#2f7f86")  # una por cajón
PANTALON, MADERA, MADERA_2 = "#2b3f63", "#a8683f", "#7a4a2c"
HOJA_V, HOJA_V2 = "#3f8f78", "#57ab8b"

# Mueble: frente en y = F; cada cajón, (centro x, centro z, alto del frente).
CX, F, ANCHO, HONDO, ARRIBA = 0.12, 0.25, 3.2, 1.05, 2.85
XI, XD, FRENTE = CX - 0.785, CX + 0.785, 1.5
CAJONES = ((XI, 2.215, 1.1), (XI, 1.085, 1.1), (XD, 2.4035, 0.725), (XD, 1.65, 0.725), (XD, 0.8965, 0.725))
MANDO, CERRADURA, PORTA = -0.22, (-0.62, -0.1), 0.4  # x del tirador, sitio de la cerradura y x de la hoja
CARA_Y = -0.072  # delante del frente, medido en el cajón
TECNICO, ESCALON = (-2.1, -0.7), (-0.35, -0.32, 0.42)
LLAVERO = (2.35, 0.45)
FW, FH = 0.95, 0.62  # ficha de persona
ESCALA = 1.15
HOMBRO, BRAZO, CODO = (0.25, -0.01, 0.86), 0.26, 0.26


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * min(1, max(0, t)))) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def mas(p, q):
    return tuple(a + b for a, b in zip(p, q))


def pista(*filas):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= filas[0][0]:
            return filas[0][1]
        for (f0, a), (f1, b) in zip(filas, filas[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return filas[-1][1]
    return valor


def curva(filas):
    """Los valores de un gesto de `gestos` como función de la pose: antes y después, los extremos."""
    valores, (a, desde), (b, hasta) = dict(filas), filas[0], filas[-1]
    return lambda f: desde if f < a else hasta if f > b else valores[f]


def recorrido(*tramos):
    """Gestos encadenados [(inicio, fin, desde, hasta, previo, pasa)]. Cada acción vuelve a empezar en cero."""
    curvas = [(a, curva(valores_gesto(a, b, *resto))) for a, b, *resto in tramos]

    def valor(f):
        inicio, v = max(a for a, _ in ACCIONES.values() if a <= f), 0.0
        for a, c in curvas:
            if inicio <= a <= f:
                v = c(f)
        return v
    return valor


# Cuánto sale cada cajón y cuánto suben sus carpetas de delante.
FORCEJEO = curva(valores_sacude(128, 134, 0.07))
ABIERTO = [
    recorrido((1, 8, 0.0, 0.95, 0, 0.09), (23, 28, 0.95, 0.4, 0, 0.05), (42, 47, 0.0, 0.95, 0, 0.07),
              (56, 60, 0.95, 0.0, 0.05, 0), (157, 161, 0.0, 0.75, 0, 0.08), (164, 168, 0.75, 0.45, 0, 0.06)),
    recorrido((4, 11, 0.0, 0.95, 0, 0.09), (23, 28, 0.95, 0.85, 0, 0.3), (137, 142, 0.0, 0.9, 0, 0.08),
              (149, 154, 0.9, 0.0, 0.05, 0)),
    recorrido((12, 18, 0.0, 0.9, 0, 0.09), (23, 28, 0.9, 0.3, 0, 0.05), (80, 84, 0.0, 0.3, 0, 0.15),
              (119, 123, 0.0, 0.4, 0, 0.12)),
    recorrido((14, 20, 0.0, 0.9, 0, 0.09), (23, 28, 0.9, 0.62, 0, 0.08), (93, 97, 0.0, 0.72, 0, 0.08)),
    recorrido((16, 22, 0.0, 0.9, 0, 0.09), (23, 28, 0.9, 1.0, 0, 0.3)),
]
ASOMA = [recorrido((26, 30, 0.0, 0.2, 0, 0.25), *extra) for extra in (
    (), (), ((82, 85, 0.0, 0.2, 0, 0.3), (120, 123, 0.0, 0.2, 0, 0.3)), ((95, 98, 0.0, 0.2, 0, 0.3),), ())]


def salida(i, f):
    """Cuánto está fuera el cajón `i` (desde 0). El 4 forcejea con la llave puesta."""
    return ABIERTO[i](f) + (abs(FORCEJEO(f)) if i == 3 else 0)


def en_cajon(i, p, f):
    """Un punto del cajón, en la escena."""
    x, z, _ = CAJONES[i]
    return x + p[0], F - salida(i, f) + p[1], z + p[2]


def frente(p):
    """Del plano de la pantalla a la escena."""
    return (*gira(p, GIRO), *p[2:])


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = {f"cajon{i + 1}": (x + MANDO, F - 0.25, z + 0.2 * h) for i, (x, z, h) in enumerate(CAJONES)}
    escena |= dict(
        llave=llave(136),
        ficha=mas(ficha(41), (0, -0.05, 0)),
        insignias=(LLAVERO[0], LLAVERO[1] - 0.1, S + 1.36),
        abre=en_cajon(1, (0.45, -0.1, -0.1), 30),
        guarda=en_cajon(0, (0.12, -0.1, -0.25), 66),
        instruye=en_cajon(2, (PORTA, -0.12, 0), 80),
        delega=en_cajon(2, (CERRADURA[0], -0.1, CERRADURA[1]), 123),
        traslada=mas(ficha_2(170), (0, -0.05, 0.6)),
        foco=(CX - 0.5, F - 0.1, 1.62),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Las personas ----------------------------------------------------------------------------------------
# Todo se calcula pose a pose. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e»), que puede
# ser una función de la pose; el codo se dobla lo que haga falta.


def hombro(lado):
    return lado * HOMBRO[0], *HOMBRO[1:]


def hueso(desde, hasta, largo):
    """(giro, escala) de una pieza que cuelga hacia -z y mide `largo`, para ir de un punto a otro."""
    d = tuple(b - a for a, b in zip(desde, hasta))
    n = max(0.01, hypot(*d))
    return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, n / largo)


class Actor:
    """Movimiento de una persona: sitio, altura, rumbo, inclinación, cabeza y manos en función de la pose."""

    def __init__(self, sitio, sube, rumbo, inclina, cabeza, manos):
        self.sitio, self.sube, self.rumbo = pista(*sitio), pista(*sube), pista(*rumbo)
        self.inclina, self.cabeza, self.manos = pista(*inclina), pista(*cabeza), manos

    def pies(self, f):
        # Al inclinarse gira desde los pies: sube lo justo para que no entren en el suelo.
        return *self.sitio(f), S + self.sube(f) + 0.0017 * abs(self.inclina(f))

    def al_cuerpo(self, p, f):
        x, y, z = self.pies(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        dy, dz = gira((dy, p[2] - z), -self.inclina(f))
        return dx / ESCALA, dy / ESCALA, dz / ESCALA

    def a_la_escena(self, p, f):
        dy, dz = gira((p[1] * ESCALA, p[2] * ESCALA), self.inclina(f))
        return mas(self.pies(f), (*gira((p[0] * ESCALA, dy), self.rumbo(f)), dz))

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(fila):
            _, tipo, p = fila
            p = p(f) if callable(p) else p
            return self.al_cuerpo(p, f) if tipo == "e" else p
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        return sitio(filas[0] if f < filas[0][0] else filas[-1])

    def codo(self, lado, f):
        """Punto del codo: hacia fuera y algo atrás. Si la mano queda lejos, el brazo se estira."""
        h, m = hombro(lado), self.mano(lado, f)
        d = tuple(b - a for a, b in zip(h, m))
        n = max(0.05, hypot(*d))
        if n >= BRAZO + CODO:
            return mezcla(h, m, BRAZO / (BRAZO + CODO))
        u = tuple(c / n for c in d)
        t = (BRAZO ** 2 - CODO ** 2 + n * n) / (2 * n)
        polo = (lado * 0.9, 0.35, -0.2)
        e = sum(a * b for a, b in zip(polo, u))
        q = tuple(a - e * b for a, b in zip(polo, u))
        k = sqrt(max(0, BRAZO ** 2 - t * t)) / max(0.01, hypot(*q))
        return tuple(a + b * t + c * k for a, b, c in zip(h, u, q))


def suelta(lado):
    """La mano, con el brazo suelto."""
    return lado * 0.31, -0.08, 0.38


# La ficha de `guarda` y la de `traslada`: centro de la tarjeta, en la escena.
FICHA_BAJA, FICHA_ALTA = (-1.84, -1.09, 1.3), (-2.02, -0.82, 2.3)
ALZA = curva(valores_gesto(33, 40, FICHA_BAJA, FICHA_ALTA, 0.1, 0.05))
COGE = (FICHA_ALTA[0] - 0.06, FICHA_ALTA[1], FICHA_ALTA[2] - 0.13)
RANURA = 0.06  # hueco entre el frente del cajón y la primera carpeta
CAE = curva(valores_lanza(44, 50, COGE, (XI, F - 0.95 + RANURA, 2.03), 0.95))
SACA_Z = curva(valores_gesto(141, 146, 0.95, 2.0, 0, 0.06))
VUELO_2 = (-1.75, -0.15, 2.68)
CRUZA = curva(valores_gesto(147, 156, (XI, F - 0.9 + RANURA, 2.0), VUELO_2, 0.05, 0.04))
ENTRA = curva(valores_lanza(160, 165, VUELO_2, (XI, F - ABIERTO[0](165) + RANURA, 2.3), 0.2))


def ficha(f):
    if f <= 42:
        return ALZA(f)
    if f <= 44:
        return mezcla(FICHA_ALTA, COGE, suave((f - 42) / 2))
    return CAE(f) if f <= 50 else (XI, F - salida(0, f) + RANURA, 2.03)


def ficha_2(f):
    if f <= 147:
        return XI, F - salida(1, f) + RANURA, SACA_Z(f)
    if f <= 160:
        x, y, z = CRUZA(f)
        comba = sin(pi * min(1, (f - 147) / 9))
        return x, y - 0.25 * comba, z + 0.06 * comba
    return ENTRA(f) if f <= 165 else (XI, F - salida(0, f) + RANURA, 2.3)


def _borde(lado):
    """Por dónde coge la ficha: por los lados al principio y por el canto de abajo cuando está en alto."""
    agarre = pista((33, (lado * 0.43, -0.04, -0.12)), (40, (lado * 0.3, 0.0, -0.3)))

    def punto(f):
        x, y, z = agarre(f)
        return mas(ficha(min(f, 44)), (*gira((x, y), GIRO), z))
    return punto


# La llave: centro del anillo. El paletón queda a LARGO por delante y entra en la cerradura.
LARGO = 0.5
CAZA, COGIDA = (-0.8, -1.36, 1.8), (-0.72, -1.3, 1.55)


def cerradura(i, f):
    return en_cajon(i, (CERRADURA[0], CARA_Y - LARGO, CERRADURA[1]), f)


def llave(f):
    if f <= 103:
        return mas(EL.a_la_escena(EL.mano(1, f), f), (0, 0, 0.06))
    if f <= 109:
        return VUELA(f)
    if f <= 117:
        return pista((109, CAZA), (111, COGIDA), (112, COGIDA), (115, (0.12, -0.72, 2.1)), (117, cerradura(2, 117)))(f)
    if f <= 124:
        return cerradura(2, f)
    x, y, z = cerradura(3, 128)
    fuera = mas(cerradura(2, 124), (0, -0.2, -0.1))
    return cerradura(3, f) if f >= 128 else pista((124, cerradura(2, 124)), (126, fuera), (127, (x, y - 0.3, z + 0.1)),
                                                  (128, (x, y, z)))(f)


# De frente a la cámara, con el paletón hacia arriba; en la cerradura, tumbada hacia el mueble.
VUELTA_X = pista((103, 90), (106, -90), (109, -270), (112, -270), (117, -360))
VUELTA_Z = pista((112, GIRO - 90), (117, 0))
GIRA_LLAVE = pista((117, 0), (119, 90), (124, 90), (126, 0))
PRUEBA = curva(valores_sacude(128, 134, 28))


def giro_llave(f):
    return deg(VUELTA_X(f)), deg(GIRA_LLAVE(f) + PRUEBA(f)), deg(VUELTA_Z(f))


def _hoja(lado):
    """La hoja que el técnico sujeta en `instruye`: su centro, algo por encima de la mano."""
    def punto(f):
        return mas(EL.a_la_escena(EL.mano(lado, f), f), (*gira((lado * 0.12, -0.05), GIRO), 0.2))
    return punto


EL = Actor(
    sitio=((1, TECNICO), (143, TECNICO), (147, TECNICO), (151, (-2.2, -0.92)), (170, (-2.2, -0.92))),
    sube=((1, 0.0), (3, 0.0), (5, 0.1), (7, 0.0), (12, 0.0), (15, 0.0), (17, 0.08), (19, 0.0), (60, 0.0), (61, 0.0),
          (62, 0.07), (64, 0.0)),
    rumbo=((1, 62), (12, 62), (16, 88), (23, 88), (28, 52), (32, 52), (33, GIRO), (44, GIRO), (50, 82), (60, 82),
           (64, 50), (66, 50), (67, GIRO), (69, GIRO), (74, 78), (80, 78), (86, 78), (87, 50), (92, 84), (100, 84),
           (101, 48), (103, 48), (108, 88), (136, 88), (137, 76), (147, 76), (156, 100), (160, 100), (165, 82)),
    inclina=((1, 0), (3, 0), (5, -8), (9, 0), (23, 0), (26, 7), (29, 0), (33, 0), (36, 5), (40, -4), (42, -4),
             (44, -9), (49, 8), (54, 0), (67, 0), (69, -8), (73, 8), (78, 0), (86, 0), (87, -8), (91, 8), (96, 0),
             (101, 0), (102, -9), (106, 9), (111, 0), (137, 0), (147, 0), (152, -9), (156, -7), (157, -7), (165, 0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 10)), (5, (-12, 0, 20)), (9, (-4, 0, 14)), (12, (-4, 0, 14)), (17, (-12, 0, 16)),
            (21, (0, 0, 16)), (23, (0, 0, 16)), (28, (6, 0, 28)), (32, (6, 0, 28)), (33, (10, 0, 0)), (40, (-4, 0, 0)),
            (42, (-4, 0, 0)), (46, (-20, 0, 10)), (50, (-4, 0, 16)), (54, (-4, 0, 16)), (56, (-4, 0, 16)),
            (60, (-14, 0, 14)), (63, (8, 0, 0)), (65, (-4, 6, 0)), (66, (-4, 6, 0)), (67, (0, 0, 10)),
            (72, (-14, 0, 20)), (78, (-8, 0, 20)), (80, (-8, 0, 20)), (84, (-14, 8, 20)), (86, (-14, 8, 20)),
            (90, (-10, 0, 14)), (96, (2, 0, 14)), (100, (2, 0, 14)), (101, (0, 0, 20)), (106, (-18, 0, 10)),
            (110, (0, 0, 6)), (112, (0, 0, 6)), (117, (-14, 0, 6)), (123, (-10, 7, 6)), (124, (-10, 7, 6)),
            (128, (-4, 0, 6)), (130, (0, 0, -16)), (132, (0, 0, 24)), (134, (4, -9, 6)), (136, (4, -9, 6)),
            (137, (4, 0, 14)), (146, (-14, 0, 14)), (147, (-14, 0, 14)), (156, (-32, 0, 0)), (157, (-32, 0, 0)),
            (165, (-14, 0, 12)), (167, (-6, 7, 12)), (170, (-6, 7, 12))),
    manos={
        -1: ((1, "c", suelta(-1)), (3, "c", suelta(-1)), (6, "c", (-0.5, -0.22, 0.74)), (10, "c", suelta(-1)),
             (32, "c", suelta(-1)), (33, "e", _borde(-1)), (44, "e", _borde(-1)), (47, "c", (-0.3, -0.42, 1.1)),
             (54, "c", suelta(-1)), (66, "c", suelta(-1)), (67, "c", (-0.42, -0.3, 0.72)),
             (86, "c", (-0.42, -0.3, 0.72)),
             (87, "c", (-0.36, -0.12, 0.96)), (90, "c", (-0.24, -0.48, 1.02)), (96, "c", suelta(-1)),
             (100, "c", suelta(-1)), (101, "c", suelta(-1)), (128, "c", suelta(-1)), (131, "c", (-0.5, -0.24, 0.84)),
             (134, "c", (-0.5, -0.24, 0.78)), (136, "c", (-0.5, -0.24, 0.78)), (137, "c", suelta(-1)),
             (147, "c", suelta(-1)), (152, "c", (-0.36, -0.3, 1.28)), (160, "c", (-0.36, -0.3, 1.28)),
             (166, "c", suelta(-1))),
        1: ((1, "c", suelta(1)), (3, "c", suelta(1)), (6, "c", (0.5, -0.22, 0.74)), (10, "c", suelta(1)),
            (23, "c", suelta(1)), (28, "c", (0.12, -0.3, 0.94)), (32, "c", (0.12, -0.3, 0.94)), (33, "e", _borde(1)),
            (44, "e", _borde(1)), (47, "c", (0.3, -0.42, 1.1)), (54, "c", suelta(1)), (66, "c", suelta(1)),
            (67, "c", (0.42, -0.3, 0.72)), (69, "c", (0.5, 0.05, 0.9)), (72, "c", (0.24, -0.48, 1.02)),
            (78, "c", suelta(1)), (100, "c", suelta(1)), (101, "c", (0.36, -0.22, 1.24)), (102, "c", (0.4, 0.06, 1.2)),
            (103, "c", (0.34, -0.3, 1.26)), (106, "c", (0.24, -0.48, 0.9)), (111, "c", suelta(1)),
            (128, "c", suelta(1)), (131, "c", (0.5, -0.24, 0.84)), (134, "c", (0.5, -0.24, 0.78)),
            (136, "c", (0.5, -0.24, 0.78)), (137, "c", suelta(1)), (147, "c", suelta(1)),
            (152, "c", (0.36, -0.3, 1.28)),
            (160, "c", (0.36, -0.3, 1.28)), (166, "c", suelta(1))),
    })
VUELA = curva(valores_lanza(103, 109, mas(EL.a_la_escena(EL.mano(1, 103), 103), (0, 0, 0.06)), CAZA, 0.8))

ELLA = Actor(
    sitio=((101, (-0.33, -1.15)), (112, (-0.33, -1.15)), (116, (-0.33, -0.36)), (119, (-0.33, -0.36)),
           (123, (-0.33, -0.44)), (124, (-0.33, -0.44)), (128, (-0.33, -0.36))),
    sube=((101, 0.0), (107, 0.0), (109, 0.1), (111, 0.0), (112, 0.0), (114, 0.52), (116, ESCALON[2])),
    rumbo=((101, -52), (112, -52), (116, -190), (136, -190)),
    inclina=((101, 0), (106, -4), (109, 5), (111, 0), (112, 0), (113, 8), (116, 0), (119, 0), (122, -9), (123, -6),
             (124, -6), (128, 6), (130, -5), (132, 5), (134, 0)),
    cabeza=((101, (0, 0, 0)), (106, (-18, 0, 0)), (109, (0, 0, 0)), (111, (-4, 6, 0)), (112, (-4, 6, 0)),
            (117, (-14, 0, -14)), (119, (-14, 0, -14)), (123, (-4, 0, -34)), (124, (-4, 0, -34)), (128, (14, 0, -16)),
            (130, (20, 0, -16)), (132, (6, -10, -40)), (134, (6, -10, -52)), (136, (6, -10, -52))),
    manos={
        -1: ((101, "c", (-0.32, -0.2, 0.6)), (106, "e", CAZA), (109, "e", llave), (136, "e", llave)),
        1: ((101, "c", suelta(1)), (106, "c", (0.4, -0.3, 0.9)), (111, "c", suelta(1)), (128, "c", suelta(1)),
            (132, "c", (0.5, -0.2, 0.8)), (134, "c", (0.5, -0.2, 0.74)), (136, "c", (0.5, -0.2, 0.74))),
    })


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *tramos):
    """Sacudidas que se apagan, [(inicio, fin, (x, y, z) en grados)], alrededor del giro que tiene `ob`."""
    reposo, ondas = tuple(ob.rotation_euler), [curva(valores_sacude(a, b, g)) for a, b, g in tramos]
    graba(ob, "rotation_euler", lambda f: tuple(r + deg(sum(o(f)[i] for o in ondas)) for i, r in enumerate(reposo)))


# Piezas ----------------------------------------------------------------------------------------------


def metal(color):
    return material(color, 0.3, 0.36)


def hacer_mueble(par):
    """Cuerpo hueco: costados, tapas, separación, baldas y fondo oscuro, con rejilla en el costado."""
    y, alto = F + HONDO / 2, ARRIBA - 0.45
    zc = 0.45 + alto / 2
    for s in (-1, 1):
        x = CX + s * (ANCHO / 2 - 0.035)
        box(par, (x, y, zc), (0.07, HONDO, alto), metal(SALVIA), 0.02, name="Costado")
        for fy in (F + 0.13, F + HONDO - 0.13):
            cyl(par, (CX + s * (ANCHO / 2 - 0.16), fy, 0.4), 0.07, 0.1, ink, 0.02, n=24)
    box(par, (CX, y, zc), (0.08, HONDO - 0.02, alto - 0.05), metal(SALVIA), 0.01, name="Separación")
    box(par, (CX, F + HONDO - 0.03, zc), (ANCHO - 0.1, 0.05, alto - 0.05), FONDO, 0.01, name="Fondo")
    box(par, (CX, y, 0.485), (ANCHO, HONDO, 0.07), metal(SALVIA_3), 0.02)
    box(par, (CX, y, ARRIBA - 0.042), (ANCHO, HONDO, 0.084), metal(SALVIA), 0.01)
    box(par, (CX, y - 0.02, ARRIBA + 0.02), (ANCHO + 0.1, HONDO + 0.12, 0.05), metal(SALVIA_3), 0.02)
    box(par, (CX, F - 0.085, ARRIBA + 0.02), (ANCHO + 0.02, 0.012, 0.018), brass(), 0.004)
    for x, zs in ((XI, (1.65,)), (XD, (2.027, 1.273))):
        for z in zs:
            box(par, (x, y, z), (1.48, HONDO - 0.04, 0.03), metal(SALVIA_3), 0.006, name="Balda")
    # Costado que ve la cámara: panel hundido, y rejilla.
    x = CX + ANCHO / 2
    box(par, (x + 0.004, y, zc), (0.02, HONDO - 0.22, alto - 0.3), metal(SALVIA_2), 0.008)
    for i in range(3):
        box(par, (x + 0.018, y, 2.4 - i * 0.13), (0.02, 0.5, 0.05), metal(SALVIA_3), 0.008)


def hacer_carpeta(par, y, h, x, color):
    """Cartulina con pestaña. El origen del grupo está en el fondo del cajón."""
    alto = h - 0.24
    box(par, (0, y, alto / 2), (1.28, 0.045, alto), color, 0.012, name="Carpeta")
    box(par, (x, y, alto + 0.03), (0.34, 0.045, 0.12), color, 0.014, name="Pestaña")


def hacer_cajon(par, i):
    """Frente con tarjetero, tirador, cerradura y piloto; caja de laterales bajos y carpetas."""
    x, z, h = CAJONES[i]
    c = group(f"Cajón {i + 1}", par, (x, F, z))
    graba(c, "location", lambda f: (x, F - salida(i, f), z))
    box(c, (0, -0.03, 0), (FRENTE, 0.06, h), metal(SALVIA_2), 0.022, name="Frente")
    box(c, (0, -0.062, 0), (FRENTE - 0.1, 0.012, h - 0.1), metal(SALVIA), 0.005)
    # Tarjetero de latón con su tarjeta, y su gemela encendida.
    zt, zm = 0.2 * h, -0.1 * h
    box(c, (MANDO, -0.075, zt), (0.5, 0.03, 0.2), brass(), 0.012, name="Tarjetero")
    box(c, (MANDO, -0.088, zt), (0.42, 0.016, 0.13), MARFIL, 0.006)
    box(c, (MANDO - 0.05, -0.098, zt), (0.26, 0.008, 0.032), SALVIA_3, 0.003)
    box(c, (MANDO, -0.12, zm), (0.5, 0.11, 0.065), brass(), 0.026, name="Tirador")
    cx, cz = CERRADURA
    cyl(c, (cx, -0.075, cz), 0.075, 0.03, brass(rims), 0.01, FRONT, n=32)
    box(c, (cx, -0.092, cz), (0.022, 0.01, 0.08), ink, 0.003)
    cyl(c, (cx, -0.072, cz + 0.19), 0.045, 0.02, CARA, 0.006, FRONT, n=24)
    # Caja: laterales bajos para que se vean las carpetas de lado.
    lado, fondo = 0.36 * h, -h / 2 + 0.05
    for s in (-1, 1):
        box(c, (s * 0.705, 0.46, fondo + lado / 2), (0.03, 0.92, lado), metal(SALVIA_3), 0.008, name="Lateral")
    box(c, (0, 0.46, fondo), (1.4, 0.92, 0.03), FONDO, 0.006)
    detras = group("Carpetas de atrás", c, (0, 0, fondo + 0.02))
    hacer_carpeta(detras, 0.52, h, -0.36, CARPETAS[i])
    asoman = group("Carpetas que asoman", c, (0, 0, fondo + 0.02))
    hacer_carpeta(asoman, 0.15, h, 0.36, CARPETAS[i])
    hacer_carpeta(asoman, 0.29, h, 0.0, CARPETAS[i])
    graba(asoman, "location", lambda f: (0, 0, fondo + 0.02 + ASOMA[i](f)))
    return c, asoman


def hacer_hoja(par, color, casillas):
    """Hoja de instrucciones de 0.6 x 0.64: banda, y una casilla con su renglón por línea. Mira a -y."""
    box(par, Z, (0.6, 0.026, 0.64), color, 0.01, name="Hoja")
    paso = 0.54 / casillas
    lado = min(0.13, paso * 0.72)
    for i in range(casillas):
        z = 0.27 - paso * (i + 0.5)
        box(par, (-0.18, -0.018, z), (lado, 0.02, lado), MARFIL, 0.008, name="Casilla")
        box(par, (0.08, -0.016, z), (0.28, 0.014, lado * 0.36), CARA, 0.004)


def hacer_ficha(par, canto):
    """Ficha de persona: tarjeta marfil con retrato, dos renglones celestes y un canto de color. Mira a -y."""
    box(par, Z, (FW, 0.035, FH), MARFIL, 0.016, name="Ficha")
    box(par, (0, -0.004, -FH / 2 + 0.045), (FW + 0.006, 0.04, 0.09), canto, 0.012)
    box(par, (-0.24, -0.02, 0.05), (0.34, 0.012, 0.42), NIEBLA, 0.006)
    ball(par, (-0.24, -0.03, 0.13), (0.085, 0.03, 0.09), CARA, n=24)
    ball(par, (-0.24, -0.028, -0.055), (0.145, 0.028, 0.085), CARA, n=28)
    for z, w in ((0.13, 0.4), (0.0, 0.3)):
        box(par, (0.02 + w / 2, -0.02, z), (w, 0.012, 0.06), CELESTE, 0.005)


def hacer_llave(par):
    """Llave de latón: anillo en el origen y caña hacia +y, con dos dientes."""
    ring(par, Z, 0.125, 0.036, brass(), rot=(0, pi / 2, 0))
    cyl(par, (0, 0.33, 0), 0.034, 0.42, brass(), 0.008, FRONT, n=24)
    for y, alto in ((0.5, 0.13), (0.41, 0.1)):
        box(par, (0, y, -alto / 2 - 0.02), (0.035, 0.05, alto), brass(), 0.008)


def hacer_llavero(par, giro):
    """Soporte con un aro y tres insignias redondas de grupo: tres cabezas en relieve. No se anima. Mira a la cámara."""
    g = group("Llavero", par, (*LLAVERO, S), (0, 0, deg(giro)))
    cyl(g, (0, 0, 0.04), 0.3, 0.08, SALVIA_3, 0.025)
    ring(g, (0, 0, 0.08), 0.24, 0.012, brass())
    cyl(g, (0, 0.06, 0.95), 0.032, 1.76, brass(), 0.01, n=24)
    ring(g, (0, 0, 1.66), 0.2, 0.026, brass(), rot=FRONT)
    for x, z in ((-0.23, 1.28), (0.23, 1.28), (0, 0.9)):
        line(g, [(x * 0.6, 0, 1.52), (x, -0.03, z + 0.2)], 0.012, brass(rims))
        cyl(g, (x, -0.04, z), 0.205, 0.05, brass(), 0.014, FRONT, n=40)
        cyl(g, (x, -0.065, z), 0.175, 0.03, CELESTE, 0.008, FRONT, n=40)
        for dx, dz, r in ((-0.08, 0.0, 0.042), (0.08, 0.0, 0.042), (0, 0.045, 0.052)):
            ball(g, (x + dx, -0.09, z + dz), (r, 0.022, r), MARFIL, n=16)
        ball(g, (x, -0.085, z - 0.075), (0.12, 0.022, 0.045), MARFIL, n=20)


def hacer_contexto(par):
    """Sobre el mueble, una planta y una caja de archivo. Devuelve la mata y la caja, que acusan los golpes."""
    m = group("Planta", par, (1.28, 0.75, ARRIBA + 0.045))
    cyl(m, (0, 0, 0.11), 0.12, 0.22, PORCELANA, 0.025, top=0.16)
    ring(m, (0, 0, 0.17), 0.15, 0.01, brass())
    mata = group("Mata", m, (0, 0, 0.2))
    for i, (g, incl, alto) in enumerate(((20, 24, 0.34), (140, 32, 0.3), (260, 26, 0.34))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.4), 0.01, alto * 0.8, HOJA_V, 0.003, n=8)
        ball(r, (0, 0, alto), (0.025, 0.07, 0.13), HOJA_V if i % 2 else HOJA_V2, n=14)
    caja = group("Caja de archivo", par, (0.62, 0.78, ARRIBA + 0.045), (0, 0, deg(9)))
    box(caja, (0, 0, 0.15), (0.6, 0.42, 0.3), MADERA, 0.02)
    box(caja, (0, 0, 0.31), (0.64, 0.46, 0.07), MADERA_2, 0.016)
    box(caja, (0, -0.215, 0.14), (0.24, 0.014, 0.12), MARFIL, 0.006)
    # Escalón de `delega`.
    e = group("Escalón", par, (ESCALON[0], ESCALON[1], S))
    alto = ESCALON[2]
    box(e, (0, 0, alto - 0.025), (0.62, 0.46, 0.05), MADERA, 0.015)
    for s in (-1, 1):
        box(e, (s * 0.26, 0, alto / 2 - 0.025), (0.05, 0.4, alto - 0.05), MADERA_2, 0.012)
    box(e, (0, 0, 0.16), (0.5, 0.34, 0.04), MADERA_2, 0.01)
    visible(e, tuple(ACCIONES["delega"]))
    return mata, caja


def hacer_persona(par, nombre, prenda, manga, piel, pelo, mono=False):
    """Persona articulada. Con `mono`, la prenda sigue en las piernas y el pelo lleva coleta."""
    raiz = group(nombre, par)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    brazos = {}
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, prenda if mono else PANTALON, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.21, 0.46, manga, 0.08, top=0.17)
    cyl(c, (0, 0.012, 0.68), 0.228, 0.4, prenda, 0.05, top=0.196)
    if mono:
        cyl(c, (0, 0.006, 0.5), 0.234, 0.05, CARA, 0.012)
        box(c, (0.08, -0.215, 0.74), (0.1, 0.02, 0.08), MARFIL, 0.006)
    else:
        box(c, (0, -0.2, 0.69), (0.11, 0.06, 0.36), manga, 0.02, (deg(-4), 0, 0))
        box(c, (0, -0.24, 0.66), (0.09, 0.015, 0.12), CELESTE, 0.006)
    for s in (-1, 1):
        alto = group("Brazo", c, hombro(s))
        ball(alto, Z, 0.08, manga)
        cyl(alto, (0, 0, -BRAZO / 2), 0.064, BRAZO, manga, 0.02, top=0.074)
        bajo = group("Antebrazo", c)
        ball(bajo, Z, 0.064, manga)
        cyl(bajo, (0, 0, -CODO / 2), 0.052, CODO, manga, 0.015, top=0.063)
        palma = ball(c, Z, 0.074, piel)
        brazos[s] = alto, bajo, palma
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.06, 0.21), (0.212, 0.172, 0.195), pelo)
    ball(n, (0.03, -0.07, 0.32), (0.15, 0.1, 0.055), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    if mono:
        cyl(n, (0, 0.235, 0.26), 0.05, 0.05, CELESTE, 0.012, FRONT, n=20)
        ball(n, (0, 0.29, 0.13), (0.075, 0.075, 0.17), pelo)
    return raiz, c, brazos, n


# Montaje ---------------------------------------------------------------------------------------------


def anima_persona(actor, piezas):
    raiz, cuerpo, brazos, cabeza = piezas
    graba(raiz, "location", actor.pies)
    graba(cuerpo, "rotation_euler", lambda f: (deg(actor.inclina(f)), 0, deg(actor.rumbo(f))))
    for s, (alto, bajo, palma) in brazos.items():
        for i, campo in enumerate(("rotation_euler", "scale")):
            graba(alto, campo, lambda f, s=s, i=i: hueso(hombro(s), actor.codo(s, f), BRAZO)[i])
            graba(bajo, campo, lambda f, s=s, i=i: hueso(actor.codo(s, f), actor.mano(s, f), CODO)[i])
        graba(bajo, "location", lambda f, s=s: actor.codo(s, f))
        graba(palma, "location", lambda f, s=s: actor.mano(s, f))
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in actor.cabeza(f)))


def anima_luces(cajones):
    """Tarjetero encendido del 1; piloto menta del 3 y coral del 4, en `delega`."""
    x, z, h = CAJONES[0]
    luz = group("Tarjetero encendido", cajones[0], (MANDO, -0.1, 0.2 * h))
    box(luz, Z, (0.46, 0.02, 0.17), lit(PLACA_LUZ, 1.6), 0.008)
    box(luz, (-0.05, -0.012, 0), (0.26, 0.008, 0.032), SALVIA_3, 0.003)
    visible(luz, (60, ACCIONES["guarda"][1]), (168, FIN))
    for i, color, desde in ((2, MENTA, 119), (3, coral, 128)):
        piloto = group("Piloto encendido", cajones[i], (CERRADURA[0], -0.085, CERRADURA[1] + 0.19))
        ball(piloto, Z, (0.075, 0.04, 0.075), lit(color, 1.8), n=24)
        visible(piloto, (desde, ACCIONES["delega"][1]))


def anima_hojas(cajones, carpetas, giro):
    """Las hojas de `instruye`, que vuelan desde las manos del técnico, y las que ya están puestas en `traslada`."""
    fin = ACCIONES["instruye"][1]
    for i, lado, color, casillas, sale, llega in ((2, 1, CELESTE, 3, 69, 74), (3, -1, amber, 5, 87, 92)):
        x, z, h = CAJONES[i]
        origen, en_mano = (-x, -F, -z), _hoja(lado)
        puesta = (PORTA, CARA_Y - 0.015, 0.0)
        vuela = curva(valores_lanza(sale, llega, mas(en_mano(sale), origen), puesta, 0.45))
        ve = group("Hoja a la vista", cajones[i])
        visible(ve, (ACCIONES["instruye"][0], fin))
        hoja = group("Hoja", ve)
        hacer_hoja(hoja, color, casillas)
        graba(hoja, "location", lambda f, m=en_mano, v=vuela, o=origen, s=sale: (
            mas(m(max(f, ACCIONES["instruye"][0])), o) if f < s else v(f)))
        # Gira hasta quedar plana contra el frente y se aplasta con el golpe.
        tumba = pista((sale, (0, lado * 5, giro)), ((sale + llega) // 2, (-25, -30, giro * 0.5)), (llega, (0, 0, 0)))
        graba(hoja, "rotation_euler", lambda f, t=tumba: tuple(deg(v) for v in t(f)))
        talla = pista((llega - 1, 1.0), (llega, 1.16), (llega + 2, 0.96), (llega + 3, 1.0))
        graba(hoja, "scale", lambda f, t=talla: (t(f), 1, t(f)))
        # Pestañas del color de la hoja, prendidas en las carpetas que asoman.
        ve = group("Pestañas a la vista", carpetas[i])
        visible(ve, (llega, fin))
        for y, px in ((0.15, 0.36), (0.29, 0.0), (0.15, -0.36)):
            box(ve, (px, y - 0.006, h - 0.17), (0.37, 0.06, 0.2), lit(color, 0.35), 0.016, name="Pestaña de color")
    for i, color, casillas in ((0, CELESTE, 3), (1, amber, 5)):
        ve = group("Hoja puesta", cajones[i], (PORTA, CARA_Y - 0.015, 0))
        hacer_hoja(ve, color, casillas)
        visible(ve, tuple(ACCIONES["traslada"]))


def anima_fichas(par, giro):
    ve = group("Ficha a la vista", par)
    visible(ve, tuple(ACCIONES["guarda"]))
    f1 = group("Ficha", ve)
    hacer_ficha(f1, CELESTE)
    graba(f1, "location", lambda f: ficha(max(33, f)))
    plano = pista((44, giro), (48, 0))
    tumba = pista((33, 0), (36, 6), (38, -4), (40, 0), (42, 0), (44, 9), (47, -14), (50, 0))
    graba(f1, "rotation_euler", lambda f: (0, deg(tumba(f)), deg(plano(f))))

    ve = group("Ficha que se traslada, a la vista", par)
    visible(ve, tuple(ACCIONES["traslada"]))
    f2 = group("Ficha que se traslada", ve)
    hacer_ficha(f2, SALVIA_3)
    graba(f2, "location", lambda f: ficha_2(max(137, f)))
    mira = pista((141, 0), (146, giro * 0.5), (147, giro * 0.5), (156, giro), (160, giro), (164, 0))
    ladea = pista((147, 0), (149, 6), (152, -9), (156, 0), (160, 0), (162, 8), (165, 0))
    graba(f2, "rotation_euler", lambda f: (0, deg(ladea(f)), deg(mira(f))))
    # Prendida arriba con una pinza, una hoja de dos caras: la ámbar delante y la celeste detrás.
    box(f2, (0, 0, FH / 2 + 0.015), (0.16, 0.075, 0.07), brass(), 0.014, name="Pinza")
    hoja = group("Hoja prendida", f2, (0, 0, FH / 2 + 0.24))
    for color, casillas, y, vuelta in ((amber, 5, -0.01, 0), (CELESTE, 3, 0.01, 180)):
        cara = group("Cara de la hoja", hoja, (0, y, 0), (0, 0, deg(vuelta)), 0.68)
        hacer_hoja(cara, color, casillas)
    cambia = curva(valores_gesto(149, 156, 0.0, 180.0, 0.06, 0.08))
    graba(hoja, "rotation_euler", lambda f: (0, 0, deg(cambia(f))))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    mueble = group("Archivador", escena)
    hacer_mueble(mueble)
    cajones, carpetas = zip(*(hacer_cajon(mueble, i) for i in range(5)))
    hacer_llavero(escena, giro)
    mata, caja = hacer_contexto(escena)
    anima_luces(cajones)
    anima_hojas(cajones, carpetas, giro)
    anima_fichas(escena, giro)

    anima_persona(EL, hacer_persona(escena, "Técnico", co, MARFIL, "#be7556", "#332435"))
    ve = group("Técnica a la vista", escena)
    visible(ve, tuple(ACCIONES["delega"]))
    anima_persona(ELLA, hacer_persona(ve, "Técnica", amber, MARFIL, "#e0a67c", "#7a4a2a", mono=True))
    ve = group("Llave a la vista", escena)
    visible(ve, tuple(ACCIONES["delega"]))
    grande = group("Llave", ve)
    hacer_llave(grande)
    graba(grande, "location", lambda f: llave(min(max(101, f), 136)))
    graba(grande, "rotation_euler", giro_llave)

    # Reacciones: las carpetas del 1 al caer la ficha, el 4 al forcejear, y lo de encima con cada golpe.
    tiembla(carpetas[0], (50, 55, (7, 0, 0)))
    tiembla(cajones[3], (128, 134, (0, 0, 1.6)))
    golpes = ((6, 11), (17, 22), (60, 65), (74, 79), (92, 97), (128, 134), (161, 167))
    tiembla(mata, *((a, b, (4, 7, 0)) for a, b in golpes))
    tiembla(caja, *((a, b, (0, 0, 4)) for a, b in golpes))
    return dict(ACCIONES)
