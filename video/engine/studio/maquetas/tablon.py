"""El tablón del Servicio de Informática: una mañana con tres avisos, que son los tres casos del vídeo.

Un tablón enorme de corcho con marco de nogal, de pie sobre dos postes, detrás de una mesa ancha con flexo ámbar,
teclado, café y teléfono. A la izquierda, el técnico («tú», chaleco cian) y un perchero. No hay letras.

- `llega`: el técnico entra andando con la mochila a la espalda, la cuelga en el perchero y enciende el flexo.
- `avisos`: suena el teléfono y de él salen tres avisos en arco: una persona con un signo más, una persona con una
  flecha y una casita con el cable cortado. Caen en cadena al corcho y una chincheta clava cada uno.
- `resuelve`: el técnico levanta el brazo y a cada aviso le cae una marca de visto menta; se queda en jarras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  llega     1 entra andando hasta el perchero, de espaldas, con la mochila                       reposo 10-11
           11 se quita la mochila y la cuelga (16); el perchero cede; va hacia la mesa            reposo 21-22
           22 aprieta el interruptor (24): se enciende el flexo y levanta la pantalla             reposo 30-32
  avisos   33 suena el teléfono, con dos timbrazos; el técnico da un respingo                     reposo 41-42
           42 salen los tres avisos y se clavan (50, 54 y 58); el corcho tiembla                  reposo 63
           63 el técnico se vuelve hacia el tablón y se echa la mano a la barbilla                reposo 67-68
  resuelve 69 coge aire y levanta el brazo                                                        reposo 78-79
           79 caen las tres marcas (golpean en 84, 88 y 92); cada aviso se balancea               reposo 97
           97 se vuelve a la cámara y pone los brazos en jarras                                   reposo 101-104

Arranques: `avisos`, con el flexo encendido, la mochila colgada y el corcho vacío; `resuelve`, con los tres avisos.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import cadena, golpe, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, rims, ring

CAMERA = (6.8, 1.35, -14, 16)
ACCIONES = dict(llega=[1, 32], avisos=[33, 68], resuelve=[69, 104])
# Medidas: la zancada, el teléfono que salta y los golpes de la segunda chincheta y las marcas en la planta y el corcho.
EXTREMOS = [4, 36, 55, 89, 93]
# El técnico, en su sitio; el flexo, encendido; cada aviso, clavado y quieto; la última marca, asentada.
LATE_ANCHORS = {"tecnico": 21, "llega": 30, "aviso1": 54, "aviso2": 58, "aviso3": 62, "avisos": 62, "resuelve": 97}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "aviso1": (-0.4, 0.86, 2.53),  # el pecho del icono: persona con signo más (54-104)
    "aviso2": (0.62, 0.86, 2.53),  # persona con flecha (58-104)
    "aviso3": (1.64, 0.86, 2.53),  # casita con el cable cortado (62-104)
    "tecnico": (-1.56, -0.4, 1.6495),  # su cara, en el sitio que ocupa desde la 21
    "llega": (-0.5, 0.06, 1.77),  # pantalla del flexo, ya encendido (30-104)
    "avisos": (0.62, 0.8, 2.94),  # canto de arriba del aviso central (62-104)
    "resuelve": (1.77, 0.75, 2.05),  # marca del tercer aviso (97-104)
    "foco": (0.11, 0.92, 2.22),  # corcho entre los dos primeros avisos (siempre)
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["resuelve"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#935c38", "#53301c"
CORCHO, CORCHO_2, CORCHO_3 = "#cf9a5f", "#b98249", "#e0b078"
MARFIL, CREMA = "#f8f0dc", "#e8dcc0"
MENTA, MENTA_2 = "#18c79c", "#0b6b56"
LILA = "#8f74e0"
AZUL, AZUL_2 = "#2f5fa8", "#24497f"
PANTALON = "#2b3f63"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Tablón: centro, plano del corcho, medidas. Los avisos cuelgan de su chincheta, medidos desde el pie del tablón.
TX, TY, TZ = 0.62, 0.95, 2.42
TW, TH, MARCO = 3.2, 1.7, 0.11
PIE_T = TZ - TH / 2 - MARCO
AVISOS = (-1.02, 0.0, 1.02)
AW, AH, PIN = 0.85, 1.1, 0.09  # la chincheta entra a PIN del borde de arriba
CUELGA = 2.86 - PIE_T
# Mesa.
MX, MY, MW, MD, MZ = 0.6, 0.08, 3.05, 0.74, 1.15
FLEXO, BOTON = (-0.62, 0.16), (-0.84, -0.06)
TELEFONO = (1.42, 0.02)
PERCHERO, GANCHO = (-2.45, 0.35), (-2.36, 0.2, 1.72)
ESCALA = 1.15
HOMBRO, BRAZO, CODO = (0.25, -0.01, 0.86), 0.26, 0.26


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def suma(*partes):
    """Suma de funciones de la pose que dan tuplas, eje a eje."""
    return lambda f: tuple(sum(c) for c in zip(*(p(f) for p in partes)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    frente, icono = TY - 0.09, PIE_T + CUELGA - 0.33
    sitio = dict(
        aviso1=(TX + AVISOS[0], frente, icono),
        aviso2=(TX + AVISOS[1], frente, icono),
        aviso3=(TX + AVISOS[2], frente, icono),
        tecnico=(PUESTO[0], PUESTO[1] - 0.2, S + 1.13 * ESCALA),
        llega=(FLEXO[0] + 0.12, FLEXO[1] - 0.1, MZ + 0.62),
        avisos=(TX, frente - 0.06, PIE_T + CUELGA + 0.08),
        resuelve=(TX + AVISOS[2] + VISTO[0] + 0.1, TY - 0.2, PIE_T + VISTO[2] + 0.12),
        foco=(TX + (AVISOS[0] + AVISOS[1]) / 2, TY - 0.03, TZ - 0.2),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in sitio.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# El técnico ------------------------------------------------------------------------------------------
# Todo se calcula pose a pose. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e»), que puede
# ser una función de la pose; el codo se dobla lo que haga falta.

PUESTO = (-1.56, -0.2)
VISTO = (0.03, -0.12, 0.47)  # vértice de la marca, desde el centro del aviso, el corcho y el pie del tablón
VISTOS = cadena(3, 79, 4)  # pose en que cae cada marca, y pose en que golpea
GOLPES = [golpe(f, f + 9) for f in VISTOS]
CUERPO = pista((1, (-0.95, -1.72)), (10, (-1.98, -0.2)), (16, (-1.98, -0.2)), (21, PUESTO))
RUMBO = pista((1, -146), (8, -146), (10, -138), (16, -138), (21, -254), (25, -254), (30, -318), (32, -318), (33, 42),
              (34, 42), (38, 72), (63, 72), (67, 128), (68, 128), (69, 112), (97, 112), (101, 24))
INCLINA = pista((1, 4), (8, 4), (10, 0), (11, 0), (13, -5), (15, 7), (18, 0), (22, 0), (24, 12), (26, 12), (30, 0),
                (63, 0), (65, -4), (67, 0), (69, 0), (72, 7), (76, -5), (78, -2), (97, -2), (99, -6), (101, -3))
SALTA = pista((33, 0.0), (34, 0.0), (36, 0.12), (38, 0.0), (97, 0.0), (98, 0.0), (100, 0.03), (101, 0.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = pista((1, (0, 0, 0)), (10, (-8, 0, 0)), (11, (-8, 0, 0)), (13, (6, 0, -14)), (16, (-10, 0, 0)),
               (21, (12, 0, 0)), (22, (12, 0, 0)), (24, (16, 0, 0)), (27, (-8, 0, 0)), (30, (0, 0, 0)), (33, (0, 0, 0)),
               (37, (-10, 0, 22)), (41, (4, 0, 22)), (42, (4, 0, 22)), (46, (-16, 0, 26)), (50, (-12, 0, 24)),
               (54, (-14, 0, 28)), (58, (-12, 0, 32)), (63, (-12, 0, 32)), (65, (-16, -9, 0)), (67, (-12, 8, 0)),
               (68, (-12, 8, 0)), (69, (-6, 0, 0)), (72, (8, 0, 0)), (76, (-16, 0, 0)), (78, (-12, 0, 0)),
               (79, (-12, 0, 0)), (82, (-20, 0, 0)), (84, (-8, 0, 0)), (86, (-20, 0, 6)), (88, (-8, 0, 6)),
               (90, (-20, 0, 12)), (92, (-8, 0, 12)), (95, (-12, 0, 12)), (97, (-12, 0, 12)), (99, (8, 0, 0)),
               (101, (-4, 7, 0)))
ANDA = ((1, 10), (16, 21))
QUITA = (11, 16)
CAIDA = (0.31, -0.08, 0.38)  # la mano, con el brazo suelto
JARRA = (0.2, -0.13, 0.54)  # la mano en la cadera


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 30 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
    return 0.0, 0.0


def altura(f):
    # Al inclinarse gira desde los pies: sube lo justo para que ni el talón ni la punta entren en el suelo.
    return S + SALTA(f) + marcha(f)[1] + 0.0017 * abs(INCLINA(f))


def al_cuerpo(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] - x, p[1] - y), -RUMBO(f))
    dy, dz = gira((dy, p[2] - altura(f)), -INCLINA(f))
    return dx / ESCALA, dy / ESCALA, dz / ESCALA


def a_la_escena(p, f):
    x, y = CUERPO(f)
    dy, dz = gira((p[1] * ESCALA, p[2] * ESCALA), INCLINA(f))
    dx, dy = gira((p[0] * ESCALA, dy), RUMBO(f))
    return x + dx, y + dy, altura(f) + dz


def mochila(f):
    """El asa: a la espalda, en el aire por su izquierda y colgada."""
    a, b = QUITA
    if f >= b:
        return GANCHO
    t = suave(max(0, (f - a) / (b - a)))
    x, y, z = mezcla(a_la_escena((0, 0.3, 0.9), f), GANCHO, t)
    fuera = sin(pi * t)
    return x - 0.32 * fuera, y - 0.42 * fuera, z + 0.16 * fuera


def _boton(f):
    return BOTON[0], BOTON[1], MZ + (0.07 if f == 24 else 0.1)


def _manda(f):
    """El brazo que hace caer las marcas baja un poco con cada golpe."""
    baja = sum(max(0, 1 - abs(f - g) / 2) for g in GOLPES)
    return -0.3, -0.42 - 0.05 * baja, 1.22 - 0.26 * baja


# Su mano derecha (-1, hacia -x del cuerpo) y la izquierda (1).
MANOS = {
    -1: ((1, "c", (-0.31, -0.1, 0.4)), (11, "c", (-0.31, -0.1, 0.4)), (14, "c", (-0.36, -0.26, 0.62)),
         (18, "c", (-0.31, -0.1, 0.4)), (22, "c", (-0.31, -0.1, 0.4)), (24, "e", _boton), (25, "e", _boton),
         (30, "c", (-0.31, -0.08, 0.38)), (33, "c", (-0.31, -0.08, 0.38)), (36, "c", (-0.46, -0.24, 0.66)),
         (41, "c", (-0.31, -0.08, 0.38)), (63, "c", (-0.31, -0.08, 0.38)), (67, "c", (-0.08, -0.29, 0.98)),
         (68, "c", (-0.08, -0.29, 0.98)), (69, "c", (-0.31, -0.08, 0.38)), (72, "c", (-0.34, 0.14, 0.42)),
         (76, "c", (-0.3, -0.42, 1.3)), (78, "c", _manda), (97, "c", _manda),
         (100, "c", (-JARRA[0] - 0.06, *JARRA[1:])), (101, "c", (-JARRA[0], *JARRA[1:]))),
    1: ((1, "c", (0.22, -0.2, 0.74)), (11, "c", (0.22, -0.2, 0.74)), (13, "e", mochila), (16, "e", mochila),
        (20, "c", CAIDA), (33, "c", CAIDA), (36, "c", (0.46, -0.24, 0.66)), (41, "c", CAIDA), (63, "c", CAIDA),
        (67, "c", (0.12, -0.24, 0.6)), (68, "c", (0.12, -0.24, 0.6)), (69, "c", CAIDA), (97, "c", CAIDA),
        (100, "c", (JARRA[0] + 0.06, *JARRA[1:])), (101, "c", JARRA)),
}


def mano(lado, f):
    """Dónde está la mano, medido en el cuerpo."""
    def sitio(fila):
        _, tipo, p = fila
        p = p(f) if callable(p) else p
        return al_cuerpo(p, f) if tipo == "e" else p
    filas = MANOS[lado]
    p = sitio(filas[-1])
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
            break
    balanceo = 0.2 * sin(deg(marcha(f)[0]) * 1.6) if lado < 0 else 0
    return p[0], p[1] - balanceo, p[2]


def hombro(lado):
    return lado * HOMBRO[0], *HOMBRO[1:]


def codo(lado, f):
    """Punto del codo: hacia fuera y algo atrás. Si la mano queda lejos, el brazo se estira."""
    h, m = hombro(lado), mano(lado, f)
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


def hueso(desde, hasta, largo):
    """(giro, escala) de una pieza que cuelga hacia -z y mide `largo`, para ir de un punto a otro."""
    d = tuple(b - a for a, b in zip(desde, hasta))
    n = max(0.01, hypot(*d))
    return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, n / largo)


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
    reposo = tuple(ob.rotation_euler)
    ondas = suma(*(curva(valores_sacude(a, b, g)) for a, b, g in tramos))
    graba(ob, "rotation_euler", lambda f: tuple(r + deg(g) for r, g in zip(reposo, ondas(f))))


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, ancho, color, y=0.0, fondo=0.035):
    """Listón entre dos puntos (x, z) del plano de un aviso, de cara a -y."""
    (x0, z0), (x1, z1) = a, b
    giro = -atan2(z1 - z0, x1 - x0)
    return box(par, ((x0 + x1) / 2, y, (z0 + z1) / 2), (hypot(x1 - x0, z1 - z0) + ancho * 0.6, fondo, ancho), color,
               0.012, (0, giro, 0), "Trazo")


def hacer_tablon(par):
    """Corcho con marco de nogal, postes y pies. Devuelve el grupo que tiembla, con el origen en su pie."""
    for s in (-1, 1):
        x = TX + s * 1.38
        box(par, (x, TY + 0.12, (S + 3.3) / 2), (0.12, 0.08, 3.3 - S), NOGAL_3, 0.02)
        box(par, (x, TY + 0.02, S + 0.05), (0.16, 0.72, 0.1), NOGAL, 0.03)
        cyl(par, (x, TY - 0.24, S + 0.105), 0.03, 0.02, brass(), 0.005, n=18)
    box(par, (TX, TY + 0.12, 0.9), (2.7, 0.05, 0.12), NOGAL, 0.02)
    t = group("Tablón", par, (TX, TY, PIE_T))
    medio = TH / 2 + MARCO
    box(t, (0, 0.03, medio), (TW + 0.1, 0.06, TH + 0.1), NOGAL_3, 0.01)
    box(t, (0, -0.005, medio), (TW, 0.05, TH), CORCHO, 0.012)
    for i in range(34):  # vetas del corcho
        x, z = ((i * 0.7549) % 1 - 0.5) * (TW - 0.2), ((i * 0.5698) % 1 - 0.5) * (TH - 0.16)
        r = 0.022 + 0.016 * (i * 7 % 3)
        ball(t, (x, -0.028, medio + z), (r, 0.008, r * 0.7), CORCHO_2 if i % 3 else CORCHO_3, n=12)
    for s in (-1, 1):
        box(t, (0, -0.02, medio + s * (TH + MARCO) / 2), (TW + 2 * MARCO, 0.13, MARCO), NOGAL, 0.03)
        box(t, (s * (TW + MARCO) / 2, -0.02, medio), (MARCO, 0.13, TH + 0.02), NOGAL, 0.03)
        box(t, (0, -0.088, medio + s * (TH / 2 + 0.012)), (TW, 0.012, 0.016), brass(), 0.004)
        for z in (MARCO / 2, TH + 1.5 * MARCO):
            box(t, (s * (TW + MARCO) / 2, -0.086, z), (0.15, 0.02, 0.15), brass(), 0.008)
            cyl(t, (s * (TW + MARCO) / 2, -0.1, z), 0.022, 0.015, brass(rims), 0.004, FRONT, n=16)
    return t


def busto(par, x, z, color):
    ball(par, (x, -0.035, z + 0.15), (0.115, 0.04, 0.12), color, n=28)
    ball(par, (x, -0.03, z - 0.075), (0.2, 0.035, 0.115), color, n=32)


def hacer_aviso(par, cual):
    """Papel que cuelga de su chincheta (el origen), con banda de color, icono en relieve y tres renglones."""
    color = (CELESTE, LILA, amber)[cual]
    box(par, (0, 0, PIN - AH / 2), (AW, 0.024, AH), MARFIL, 0.01, name="Aviso")
    box(par, (0, -0.012, PIN - 0.055), (AW, 0.018, 0.11), color, 0.006)
    for z, w in ((-0.68, 0.62), (-0.78, 0.5), (-0.88, 0.58)):
        box(par, ((w - 0.62) / 2, -0.016, z), (w, 0.012, 0.04), "#b9cfdc", 0.004)
    z = -0.33
    if cual == 2:
        # Casita y cable cortado, con dos chispas coral en el corte.
        box(par, (-0.12, -0.03, z - 0.06), (0.32, 0.05, 0.24), CARA, 0.012)
        barra(par, (-0.34, z + 0.04), (-0.12, z + 0.22), 0.06, amber, -0.045, 0.06)
        barra(par, (-0.12, z + 0.22), (0.1, z + 0.04), 0.06, amber, -0.045, 0.06)
        box(par, (-0.12, -0.06, z - 0.1), (0.09, 0.02, 0.16), MARFIL, 0.006)
        line(par, [(0.04, -0.03, z - 0.13), (0.12, -0.03, z - 0.15), (0.17, -0.03, z - 0.08)], 0.022, CARA, soft=True)
        line(par, [(0.27, -0.03, z - 0.02), (0.33, -0.03, z - 0.08), (0.4, -0.03, z - 0.07)], 0.022, CARA, soft=True)
        barra(par, (0.15, z + 0.03), (0.2, z + 0.12), 0.035, lit(coral, 1.0), -0.035)
        barra(par, (0.25, z - 0.17), (0.3, z - 0.25), 0.035, lit(coral, 1.0), -0.035)
        return
    busto(par, -0.12, z, CARA)
    if cual == 0:
        barra(par, (0.15, z + 0.04), (0.35, z + 0.04), 0.075, CELESTE, -0.035, 0.05)
        barra(par, (0.25, z - 0.06), (0.25, z + 0.14), 0.075, CELESTE, -0.035, 0.05)
    else:
        barra(par, (0.13, z + 0.04), (0.34, z + 0.04), 0.065, LILA, -0.035, 0.05)
        for s in (-1, 1):
            barra(par, (0.35, z + 0.04), (0.25, z + 0.04 + s * 0.11), 0.065, LILA, -0.035, 0.05)


def hacer_visto(par):
    """Marca de visto con el origen en su vértice de abajo."""
    for ancho, color, y, fondo in ((0.19, MENTA_2, 0.02, 0.05), (0.125, lit(MENTA, 0.55), -0.02, 0.07)):
        barra(par, (-0.17, 0.25), (0, 0.08), ancho, color, y, fondo)
        barra(par, (0, 0.08), (0.36, 0.5), ancho, color, y, fondo)


def hacer_mesa(par):
    """Mesa ancha de nogal con dos cuerpos de cajones, tiradores de latón y un travesaño."""
    box(par, (MX, MY, MZ - 0.035), (MW, MD, 0.07), NOGAL_2, 0.025, name="Mesa")
    box(par, (MX, MY, MZ - 0.085), (MW - 0.12, MD - 0.1, 0.04), NOGAL_3, 0.01)
    box(par, (MX, MY - MD / 2, MZ - 0.062), (MW - 0.06, 0.016, 0.014), brass(), 0.004)
    alto = MZ - 0.1 - S
    for x, n in ((MX - 1.12, 2), (MX + 1.12, 3)):
        box(par, (x, MY, S + alto / 2), (0.66, MD - 0.12, alto), NOGAL, 0.02)
        paso = (alto - 0.08) / n
        for i in range(n):
            z = S + 0.06 + paso * (i + 0.5)
            box(par, (x, MY - MD / 2 + 0.055, z), (0.56, 0.03, paso - 0.05), NOGAL_2, 0.012)
            box(par, (x, MY - MD / 2 + 0.025, z), (0.2, 0.04, 0.035), brass(), 0.012)
    box(par, (MX, MY + 0.2, S + alto / 2 + 0.1), (1.62, 0.04, alto - 0.24), NOGAL_3, 0.01)


def hacer_flexo(par):
    """Flexo ámbar. Devuelve el brazo que se levanta y las dos luces: la bombilla y su charco en la mesa."""
    f = group("Flexo", par, (*FLEXO, MZ))
    cyl(f, (0, 0, 0.03), 0.17, 0.06, NOGAL_3, 0.02)
    ring(f, (0, 0, 0.06), 0.13, 0.01, brass())
    line(f, [(0, 0.02, 0.05), (-0.17, 0.03, 0.46)], 0.022, brass())
    line(f, [(0.04, 0.02, 0.05), (-0.13, 0.03, 0.46)], 0.012, brass(rims))
    alto = group("Brazo del flexo", f, (-0.15, 0.03, 0.46))
    ball(alto, Z, 0.045, brass(), n=20)
    line(alto, [Z, (0.27, -0.06, 0.2)], 0.022, brass())
    pantalla = group("Pantalla", alto, (0.3, -0.07, 0.2), (deg(-20), deg(-24), 0))
    cyl(pantalla, (0, 0, -0.03), 0.2, 0.24, amber, 0.02, top=0.075)
    cyl(pantalla, (0, 0, 0.11), 0.06, 0.07, brass(), 0.012, n=28)
    ring(pantalla, (0, 0, -0.15), 0.196, 0.014, brass())
    cyl(pantalla, (0, 0, -0.147), 0.175, 0.01, NOGAL_3, 0.003)
    bombilla = group("Bombilla", pantalla, (0, 0, -0.15))
    cyl(bombilla, Z, 0.18, 0.016, lit("#ffe0a0", 3.0), 0.004)
    ball(bombilla, (0, 0, -0.03), (0.1, 0.1, 0.07), lit("#fff0cc", 4.0), n=24)
    charco = group("Charco de luz", par, (FLEXO[0] + 0.24, FLEXO[1] - 0.14, MZ + 0.003))
    cyl(charco, Z, 0.27, 0.006, lit("#ffcf80", 0.9), 0.002, n=56)
    # Interruptor de pie, al borde de la mesa.
    cyl(par, (*BOTON, MZ + 0.015), 0.06, 0.03, PORCELANA, 0.01, n=28)
    cyl(par, (*BOTON, MZ + 0.035), 0.035, 0.02, amber, 0.006, n=20)
    line(par, [(BOTON[0], BOTON[1] + 0.05, MZ + 0.015), (BOTON[0] + 0.03, 0.12, MZ + 0.012),
               (FLEXO[0] - 0.14, FLEXO[1], MZ + 0.02)], 0.01, ink, soft=True)
    return alto, (bombilla, charco)


def hacer_telefono(par):
    """Teléfono de mesa con disco. Devuelve el cuerpo, el auricular y las rayas del timbre."""
    t = group("Teléfono", par, (*TELEFONO, MZ))
    box(t, (0, 0.02, 0.06), (0.6, 0.44, 0.12), CREMA, 0.045)
    box(t, (0, 0.06, 0.16), (0.42, 0.28, 0.16), CREMA, 0.05)
    cyl(t, (0, -0.14, 0.17), 0.13, 0.05, brass(), 0.014, (deg(52), 0, 0), n=40)
    cyl(t, (0, -0.16, 0.185), 0.055, 0.05, MARFIL, 0.01, (deg(52), 0, 0), n=28)
    for s in (-1, 1):
        box(t, (s * 0.17, 0.08, 0.26), (0.07, 0.16, 0.08), CREMA, 0.02)
    a = group("Auricular", t, (0, 0.08, 0.32))
    box(a, (0, 0, 0.04), (0.5, 0.09, 0.07), NOGAL_3, 0.03)
    for s in (-1, 1):
        cyl(a, (s * 0.25, 0, 0), 0.085, 0.09, NOGAL_3, 0.025, n=28)
    timbre = group("Timbre", t, (0, 0.05, 0.42))
    for g in (28, 62, 118, 152):
        c, s = cos(deg(g)), sin(deg(g))
        box(timbre, (0.42 * c, 0, 0.3 * s), (0.2, 0.03, 0.045), lit(amber, 1.4), 0.014, (0, -deg(g), 0))
    return t, a, timbre


def hacer_contexto(par):
    """Teclado, ratón, taza, lápices, papeles, alfombra, perchero y planta. Devuelve la taza, el perchero y la mata."""
    box(par, (0.18, -0.06, MZ + 0.018), (0.78, 0.27, 0.036), PORCELANA, 0.014)
    for i in range(4):
        tecla = (0.7 if i else 0.4, 0.042, 0.018)
        box(par, (0.18, -0.15 + i * 0.058, MZ + 0.042), tecla, NIEBLA if i else CELESTE, 0.007)
    box(par, (0.68, -0.06, MZ + 0.018), (0.09, 0.15, 0.036), PORCELANA, 0.016)
    box(par, (0.42, 0.26, MZ + 0.02), (0.42, 0.3, 0.04), MARFIL, 0.008, (0, 0, deg(7)))
    taza = group("Taza", par, (0.93, -0.12, MZ))
    cyl(taza, (0, 0, 0.09), 0.085, 0.18, CELESTE, 0.02, top=0.095, n=36)
    cyl(taza, (0, 0, 0.175), 0.08, 0.014, NOGAL_3, 0.004, n=32)
    ring(taza, (0.1, 0, 0.09), 0.055, 0.016, CELESTE, rot=FRONT)
    bote = group("Bote", par, (1.9, 0.2, MZ))
    cyl(bote, (0, 0, 0.1), 0.08, 0.2, brass(), 0.012, n=32)
    for i, color in enumerate((amber, CELESTE, HOJA)):
        cyl(bote, (0.03 * (i - 1), 0.02 * (i % 2), 0.24), 0.014, 0.3, color, 0.003, (0, deg(8 * (i - 1)), 0), n=8)
    cyl(par, (-1.4, -0.55, S + 0.008), 1.0, 0.016, AZUL_2, 0.004, n=64)
    ring(par, (-1.4, -0.55, S + 0.017), 0.9, 0.012, brass())
    p = group("Perchero", par, (*PERCHERO, S))
    cyl(p, (0, 0, 0.04), 0.26, 0.08, NOGAL_3, 0.025)
    cyl(p, (0, 0, 0.95), 0.04, 1.8, NOGAL_2, 0.012, n=28)
    ball(p, (0, 0, 1.88), 0.07, brass(), n=24)
    for g in (-59, 60, 180):
        c, s = cos(deg(g)), sin(deg(g))
        line(p, [(0, 0, 1.4), (0.1 * c, 0.1 * s, 1.32), (0.18 * c, 0.18 * s, 1.43)], 0.018, brass(), soft=True)
    m = group("Planta", par, (2.5, 0.35, S))
    cyl(m, (0, 0, 0.17), 0.15, 0.34, PORCELANA, 0.03, top=0.21)
    ring(m, (0, 0, 0.27), 0.2, 0.012, brass())
    mata = group("Mata", m, (0, 0, 0.32))
    ramas = ((15, 16, 0.72), (80, 30, 0.55), (160, 18, 0.62), (230, 30, 0.5), (300, 34, 0.56))
    for i, (g, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.18), HOJA if i % 2 else HOJA_2, n=16)
    return taza, p, mata


def hacer_mochila(par):
    """Mochila con el origen en el asa; el bolsillo mira hacia +y, lejos de la espalda."""
    box(par, (0, 0.02, -0.3), (0.42, 0.22, 0.52), AZUL, 0.09)
    box(par, (0, 0.15, -0.4), (0.32, 0.09, 0.26), AZUL_2, 0.035)
    box(par, (0, 0.2, -0.32), (0.26, 0.012, 0.022), brass(), 0.005)
    box(par, (0, 0.135, -0.17), (0.3, 0.02, 0.05), amber, 0.008)
    ring(par, (0, 0, -0.04), 0.06, 0.018, AZUL_2, a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        tirante = [(s * 0.13, -0.09, -0.08), (s * 0.15, -0.17, -0.26), (s * 0.14, -0.09, -0.48)]
        line(par, tirante, 0.02, AZUL_2, soft=True)


def hacer_tecnico(par):
    """Persona articulada: chaleco cian sobre camisa clara, acreditación y pelo corto."""
    raiz = group("Técnico", par)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    piel, pelo, piernas, brazos = "#be7556", "#332435", [], {}
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, PANTALON, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        piernas.append(p)
    cyl(c, (0, 0, 0.68), 0.21, 0.46, MARFIL, 0.08, top=0.17)
    cyl(c, (0, 0.012, 0.68), 0.228, 0.4, co, 0.05, top=0.196)
    box(c, (0, -0.2, 0.69), (0.11, 0.06, 0.36), MARFIL, 0.02, (deg(-4), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.13, -0.2, 0.58), (0.1, 0.025, 0.08), CELESTE, 0.008, (0, 0, deg(s * 30)))
    box(c, (0, -0.24, 0.66), (0.09, 0.015, 0.12), PORCELANA, 0.006)
    box(c, (0, -0.25, 0.69), (0.05, 0.008, 0.035), CARA, 0.003)
    for s in (-1, 1):
        alto = group("Brazo", c, hombro(s))
        ball(alto, Z, 0.08, MARFIL)
        cyl(alto, (0, 0, -BRAZO / 2), 0.064, BRAZO, MARFIL, 0.02, top=0.074)
        bajo = group("Antebrazo", c)
        ball(bajo, Z, 0.064, MARFIL)
        cyl(bajo, (0, 0, -CODO / 2), 0.052, CODO, MARFIL, 0.015, top=0.063)
        palma = group("Mano", c)
        ball(palma, Z, 0.074, piel)
        brazos[s] = alto, bajo, palma
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.06, 0.21), (0.212, 0.172, 0.195), pelo)
    ball(n, (0.03, -0.07, 0.32), (0.15, 0.1, 0.055), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.198, 0, 0.14), (0.025, 0.04, 0.05), piel)
    ball(n, (0, -0.192, 0.11), (0.024, 0.022, 0.026), piel, n=12)
    return raiz, c, piernas, brazos, n


# Montaje ---------------------------------------------------------------------------------------------


def anima_tecnico(par):
    raiz, cuerpo, piernas, brazos, cabeza = hacer_tecnico(par)
    graba(raiz, "location", lambda f: (*CUERPO(f), altura(f)))
    graba(cuerpo, "rotation_euler", lambda f: (deg(INCLINA(f)), 0, deg(RUMBO(f))))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
    for s, (alto, bajo, palma) in brazos.items():
        graba(alto, "rotation_euler", lambda f, s=s: hueso(hombro(s), codo(s, f), BRAZO)[0])
        graba(alto, "scale", lambda f, s=s: hueso(hombro(s), codo(s, f), BRAZO)[1])
        graba(bajo, "location", lambda f, s=s: codo(s, f))
        graba(bajo, "rotation_euler", lambda f, s=s: hueso(codo(s, f), mano(s, f), CODO)[0])
        graba(bajo, "scale", lambda f, s=s: hueso(codo(s, f), mano(s, f), CODO)[1])
        graba(palma, "location", lambda f, s=s: mano(s, f))
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))


def anima_llega(par, perchero, flexo, luces):
    bolsa = group("Mochila", par)
    hacer_mochila(bolsa)
    graba(bolsa, "location", mochila)
    # Colgada, enseña el bolsillo a la cámara y se balancea del asa.
    giro, mece = pista((11, -138), (16, -186)), curva(valores_sacude(16, 21, (13, 0, 0)))
    graba(bolsa, "rotation_euler", lambda f: (deg(mece(f)[0] + (INCLINA(f) if f <= 11 else 0)), 0,
                                              deg(giro(f) if f > 11 else RUMBO(f))))
    tiembla(perchero, (16, 21, (2, 3, 0)), (57, 63, (0, 1.5, 0)))
    # El flexo levanta la pantalla al encenderse; con el timbre da un respingo.
    sube = curva(valores_gesto(23, 30, 34.0, 0.0, previo=0.1, pasa=0.14))
    pica = curva(valores_sacude(35, 41, 5))
    graba(flexo, "rotation_euler", lambda f: (0, deg(sube(f) + pica(f)), 0))
    for luz in luces:
        visible(luz, (24, FIN))


def anima_avisos(par, tablon, taza):
    cuerpo, auricular, timbre = hacer_telefono(par)
    tiembla(cuerpo, (33, 38, (0, 7, 5)), (36, 41, (0, 6, -4)))
    salto = pista((33, 0.0), (35, 0.15), (37, 0.02), (39, 0.11), (41, 0.0))
    ladeo = pista((33, 0), (35, 13), (37, -5), (39, -9), (41, 0))
    graba(auricular, "location", lambda f: (0, 0.08, 0.32 + salto(f)))
    graba(auricular, "rotation_euler", lambda f: (0, deg(ladeo(f)), 0))
    visible(timbre, (34, 36), (38, 40))

    sale, clava = (TELEFONO[0] - TX, TELEFONO[1] - TY - 0.12, MZ + 0.5 - PIE_T), []
    for i, f in enumerate(cadena(3, 42, 4)):
        llega, pincha, x = f + 6, f + 8, AVISOS[i]
        clava.append(pincha)
        ve = group("Aviso a la vista", tablon)
        visible(ve, (f + 1, FIN))
        papel = group("Papel", ve)
        hacer_aviso(papel, i)
        graba(papel, "location", curva(valores_lanza(f, llega, sale, (x, -0.05, CUELGA), 0.9)))
        talla = pista((f, 0.22), (llega, 1.0))
        graba(papel, "scale", lambda p, t=talla: (t(p),) * 3)
        # Llega torcido, la chincheta lo endereza y las marcas de `resuelve` lo balancean.
        cuelga = pista((f, -40), (llega, 9), (pincha, 7), (pincha + 2, -3.5), (pincha + 4, 0))
        vuela, golpes = pista((f, 34), (llega, 0)), curva(valores_sacude(GOLPES[i], GOLPES[i] + 5, 6))
        graba(papel, "rotation_euler", lambda p, c=cuelga, v=vuela, g=golpes: (deg(v(p)), deg(c(p) + g(p)), 0))
        ve = group("Chincheta a la vista", tablon)
        visible(ve, (f + 4, FIN))
        chincheta, color = group("Chincheta", ve), (AZUL, LILA, amber)[i]
        cyl(chincheta, (0, -0.03, 0), 0.03, 0.06, color, 0.008, FRONT, n=20)
        cyl(chincheta, (0, -0.075, 0), 0.062, 0.04, color, 0.014, FRONT, n=28)
        graba(chincheta, "location", curva(valores_gesto(f + 4, pincha, (x, -0.85, CUELGA + 0.24),
                                                         (x, -0.06, CUELGA), previo=0.05, pasa=0)))
    # El corcho acusa cada chincheta y cada marca; la taza salta en la mesa.
    tiembla(tablon, *((p, p + 5, (g, 0, 0)) for hits in (clava, GOLPES) for p, g in zip(hits, (1.5, -1.2, 1.5))))
    tiembla(taza, (34, 40, (5, 9, 0)), (clava[2], 63, (0, 6, 0)), (GOLPES[0], 90, (0, 8, 0)), (91, 97, (0, 8, 0)))


def anima_resuelve(tablon):
    for x, f in zip(AVISOS, VISTOS):
        ve = group("Marca a la vista", tablon)
        visible(ve, (f + 1, FIN))
        marca = group("Marca", ve)
        hacer_visto(marca)
        sitio = (x + VISTO[0], *VISTO[1:])
        baja, talla = valores_cae(f, f + 9, (sitio[0], sitio[1] - 0.45, sitio[2] + 1.02), sitio)
        graba(marca, "location", curva(baja))
        graba(marca, "scale", curva(talla))


def build(parent, cfg):
    base(parent, 3.1, accent=amber)
    escena = group("Escena", parent)
    tablon = hacer_tablon(escena)
    hacer_mesa(escena)
    flexo, luces = hacer_flexo(escena)
    taza, perchero, mata = hacer_contexto(escena)
    anima_tecnico(escena)
    anima_llega(escena, perchero, flexo, luces)
    anima_avisos(escena, tablon, taza)
    anima_resuelve(tablon)
    # La planta se mece cuando pasa algo grande: el timbre, la última chincheta y la última marca.
    tiembla(mata, (3, 10, (3, 5, 0)), (35, 41, (3, 6, 0)), (57, 63, (3, 5, 0)), (GOLPES[2], 97, (3, 5, 0)))
    return dict(ACCIONES)
