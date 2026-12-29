"""La fuga: el rastro de aquella sesión, y por dónde se fueron los datos.

Un muelle de carga de pizarra. A la izquierda, el servidor de banda ámbar, grande, con una trampilla en el costado; de
ella sale una cinta de rodillos de latón que cruza un muro bajo, entre dos pilastras, hasta un buzón coral con su
banderín, a la derecha. Arriba, una grúa de muelle sostiene de dos cadenas una tira con tres casillas giratorias: por
detrás son de pizarra y por delante llevan, en relieve, una silueta, un reloj y una casita. No hay letras ni cifras.

- `rastro`: las tres casillas dan la vuelta en cadena, una por etapa, y la tira se balancea con cada una.
- `sale`: la casilla de la casita se suelta, vuela en arco y encaja en el hueco del buzón, que tiene su misma forma;
  se abre la trampilla y siete cajas arena salen por la cinta; el buzón engorda con cada una y levanta el banderín.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  rastro  1 da la vuelta la casilla de la silueta (toma impulso en 3, se pasa en 6) y la tira se balancea  reposo 9-10
         11 da la vuelta la del reloj (13, 16) y la tira vuelve a balancearse                              reposo 19-20
         21 da la vuelta la de la casita (23, 26); último balanceo, con el farol y la planta               reposo 29-32
  sale   33 la casita se suelta (35), vuela (36-38) y encaja en el buzón (39); la tira queda ladeada       reposo 41-42
         43 se abre la trampilla (44-47); salen tres cajas (44, 46, 48) y entran en el buzón (49, 51, 53)  reposo 54
         55 salen otras cuatro (entran en 60-66); sube el banderín (62-67) y la trampilla se cierra (64)   reposo 67-70
"""

from math import atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, key, line, lit, rims, ring

CAMERA = (7.0, 1.5, 34, 15)
ACCIONES = dict(rastro=[1, 32], sale=[33, 70])
# La tira en lo más ancho de cada balanceo, la casita en lo alto de su arco (con la tira ladeada del todo), la
# trampilla pasada de abierta, el buzón hinchado con la primera caja de cada tanda y el banderín pasado de vertical.
EXTREMOS = [5, 15, 25, 37, 45, 49, 60, 66]
# La casilla de la casita está en su sitio desde el principio, pero no enseña la casita hasta que da la vuelta.
LATE_ANCHORS = {"origen": 28}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "servidor": (-2.05, -0.74, 2.3),  # la banda ámbar, por delante (siempre)
    "tira": (-0.1214, 0.4483, 2.62),  # la casilla del medio, la del reloj (siempre; vuelta desde 18)
    "origen": (0.5749, 0.918, 2.62),  # la casilla de la casita, en la tira (1-34; vuelta desde 28; luego, al buzón)
    "cinta": (-0.55, -0.35, 1.1),  # los rodillos, antes del muro (siempre; con cajas de 45 a 65)
    "buzon": (2.2, -0.8, 1.92),  # el frente del buzón, bajo el banderín (siempre)
    "rastro": (-0.8178, -0.0215, 2.62),  # la primera casilla, la de la silueta (siempre; vuelta desde 8)
    "sale": (-1.43, -0.35, 1.35),  # la boca de la trampilla, sobre la cinta (siempre; abierta de 45 a 62)
    "foco": (-0.1, -0.1, 1.6),  # sobre la cinta, entre el servidor y el muro
}

S = 0.35  # tapa de la peana
FIN = ACCIONES["sale"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"
OCULTO, UNO = (HIDE,) * 3, (1.0, 1.0, 1.0)

PIZARRA, PIZARRA_2, PIZARRA_3 = "#44506a", "#353f55", "#5b6885"
ARENA, ARENA_2, MARFIL = "#d8bd8c", "#b99a63", "#f7efdc"
TINTA, SOMBRA, CORAL_2 = "#2f4f8f", "#1d3260", "#c23c48"
HOJA_1, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

SERVIDOR = (-2.05, -0.35)  # centro del servidor
CY = -0.35  # eje de la cinta
X0, X1 = -1.58, 1.2  # donde empieza y acaba la cinta
RUEDA = 1.05  # altura a la que ruedan las cajas
MURO = 0.3  # eje del muro
BUZON = (1.95, CY, S + 0.62)  # base del cuerpo del buzón, que es lo que engorda
HUECO = (-0.2, -0.52, 0.43)  # centro de la casilla encajada, en el cuerpo del buzón
GANCHO = (-0.155, 0.498, 3.36)  # de aquí cuelga la tira
MASTIL = (-2.585, 1.15)
PASO = 0.84  # de casilla a casilla
CUELGA = 0.74  # lo que cuelgan los centros de las casillas bajo el gancho
SOBREVUELO = (1.75, -1.9, 2.9)  # hacia donde tira el arco de la casita: por delante del buzón
SALEN = cadena(3, 44, 2) + cadena(4, 55, 2)  # pose en que cada caja arranca, dentro del servidor
VIAJE = 5  # poses que tarda una caja en llegar al buzón
LLEGAN = [f + VIAJE for f in SALEN]


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def arco(a, b, c, t):
    """Punto de la curva que sale de `a`, tira hacia `b` y llega a `c`."""
    return mezcla(mezcla(a, b, t), mezcla(b, c, t), t)


def en_tira(p, cara=CAMERA[2]):
    """Un punto de la tira en reposo (x a lo largo, -y hacia la cámara, z desde el gancho), en la maqueta."""
    return suma(GANCHO, (*gira(p[:2], cara), p[2]))


def en_buzon(p, talla=UNO):
    """Un punto del cuerpo del buzón, en la maqueta, con el cuerpo hinchado a `talla`."""
    return tuple(b + s * q for b, s, q in zip(BUZON, talla, p))


def gordo(e):
    """La talla del buzón hinchado: engorda sobre todo de panza y de alto, poco de largo."""
    return (1 + 0.3 * e, 1 + e, 1 + 0.8 * e)


class Canal:
    """Valor de un campo en cada pose (los giros, en grados). Lo que escribe un tramo dura hasta que otro lo cambia."""

    def __init__(self, valor):
        self.v = [valor] * (FIN + 2)

    def pon(self, f, valor):
        self.v[f:] = [valor] * (FIN + 2 - f)
        return self

    def serie(self, valores):
        for f, valor in valores:
            self.v[f] = valor
        return self.pon(*valores[-1])

    def gesto(self, a, b, hasta, previo=0.08, pasa=0.06):
        """Retrocede, va, se pasa y se asienta."""
        return self.serie(valores_gesto(a, b, self.v[a], hasta, previo, pasa))

    def sacude(self, a, b, cuanto):
        """Temblor que se apaga alrededor del valor que tiene."""
        quieto = self.v[a]
        return self.serie([(f, quieto if f in (a, b) else suma(quieto, g)) for f, g in valores_sacude(a, b, cuanto)])

    def graba(self, ob, campo):
        """Clave en las poses que cambian y siempre en la primera y la última de cada acción."""
        v = self.v
        for f in range(1, FIN + 1):
            if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
                key(ob, f, campo, tuple(deg(g) for g in v[f]) if campo == GIRO else v[f])
        return ob


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    salida = dict(
        servidor=(SERVIDOR[0], SERVIDOR[1] - 0.39, S + 1.95),
        tira=en_tira((0, -0.06, -CUELGA)),
        origen=en_tira((PASO, -0.06, -CUELGA)),
        cinta=(-0.55, CY, RUEDA + 0.05),
        buzon=en_buzon((0.25, -0.45, 0.95)),
        rastro=en_tira((-PASO, -0.06, -CUELGA)),
        sale=(X0 + 0.15, CY, RUEDA + 0.3),
        foco=(-0.1, -0.1, 1.6),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in salida.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """La losa de pizarra del muelle, con sus juntas."""
    cyl(escena, (0, 0, S + 0.002), 2.86, 0.012, PIZARRA, 0.004, n=112)
    for y in (-2.25, -1.3, 0.55, 1.45, 2.2):
        box(escena, (0, y, S + 0.008), (2 * (2.8 ** 2 - y ** 2) ** 0.5, 0.018, 0.006), PIZARRA_3, 0.002)


def hacer_caja(par, sitio, talla=1.0, giro=0.0, nombre="Caja"):
    """Caja arena con su cinta de embalar y una etiqueta en blanco. El origen, en el centro de su base."""
    g = group(nombre, par, sitio, (0, 0, deg(giro)), talla)
    box(g, (0, 0, 0.19), (0.44, 0.44, 0.38), ARENA, 0.025)
    box(g, (0, 0, 0.381), (0.1, 0.45, 0.012), ARENA_2, 0.004)
    box(g, (0.09, -0.222, 0.21), (0.16, 0.012, 0.1), MARFIL, 0.004)
    return g


def hacer_servidor(escena):
    """El servidor de banda ámbar, a vez y media de su tamaño: frente azul tinta con tres ranuras y piloto, y en el
    costado que da a la cinta, la boca con su trampilla, que cuelga de una bisagra. Devuelve (servidor, trampilla)."""
    g = group("Servidor", escena, (*SERVIDOR, S))
    box(g, (0, 0, 0.04), (0.76, 0.69, 0.08), CARA, 0.02)
    box(g, (0, 0, 1.165), (0.82, 0.75, 2.17), PORCELANA, 0.06)
    box(g, (0, -0.387, 0.95), (0.66, 0.04, 1.34), TINTA, 0.015)
    for i in range(3):
        box(g, (0, -0.411, 0.5 + 0.25 * i), (0.5, 0.014, 0.1), SOMBRA, 0.005)
    cyl(g, (0, -0.412, 1.36), 0.095, 0.03, lit(co, 1.6), 0.008, FRONT, n=28)
    box(g, (0, 0, 1.95), (0.85, 0.78, 0.3), amber, 0.03)
    box(g, (0, 0, 2.28), (0.7, 0.63, 0.06), NIEBLA, 0.015)
    for i in range(3):  # rejilla, encima de la trampilla
        box(g, (0.412, 0, 1.42 + 0.09 * i), (0.014, 0.44, 0.04), NIEBLA, 0.005)
    box(g, (0.412, 0, 0.93), (0.02, 0.58, 0.52), CARA, 0.006)  # la boca
    box(g, (0.42, 0, 1.225), (0.04, 0.68, 0.05), brass(), 0.012)
    for s in (-1, 1):
        box(g, (0.416, s * 0.315, 0.93), (0.028, 0.05, 0.54), brass(), 0.01)
    trampilla = group("Trampilla", g, (0.447, 0, 1.2))
    cyl(trampilla, Z, 0.022, 0.62, brass(rims), 0.006, FRONT, n=16)
    box(trampilla, (0, 0, -0.27), (0.03, 0.56, 0.54), NIEBLA, 0.012)
    box(trampilla, (0.022, 0, -0.42), (0.022, 0.24, 0.045), brass(), 0.01)
    for s in (-1, 1):
        cyl(trampilla, (0.017, s * 0.22, -0.08), 0.022, 0.012, brass(rims), 0.004, (0, pi / 2, 0), n=14)
    return g, trampilla


def hacer_cinta(escena):
    """La cinta: dos largueros con filete de latón, dieciséis rodillos y tres pares de patas con su travesaño."""
    largo, medio = X1 - X0, (X0 + X1) / 2
    for s in (-1, 1):
        box(escena, (medio, CY + s * 0.31, 0.975), (largo, 0.05, 0.13), PORCELANA, 0.015)
    box(escena, (medio, CY - 0.339, 1.0), (largo - 0.12, 0.012, 0.03), brass(), 0.004)
    for x in (-1.3, -0.5, 0.82):
        for s in (-1, 1):
            box(escena, (x, CY + s * 0.31, 0.63), (0.06, 0.04, 0.56), PIZARRA_2, 0.012)
            cyl(escena, (x, CY + s * 0.31, S + 0.02), 0.06, 0.04, brass(rims), 0.01, n=16)
        box(escena, (x, CY, 0.55), (0.03, 0.6, 0.04), PIZARRA_2, 0.01)
    for i in range(16):
        cyl(escena, (X0 + 0.09 + i * 0.168, CY, RUEDA - 0.05), 0.05, 0.56, brass(), 0.01, FRONT, n=20)


def hacer_muro(escena):
    """El muro bajo que cruza la cinta: dos paños con albardilla y juntas, y dos pilastras con bola de latón."""
    for y0, y1 in ((-1.9, CY - 0.48), (CY + 0.48, 2.45)):
        medio, largo = (y0 + y1) / 2, y1 - y0
        box(escena, (MURO, medio, S + 0.325), (0.24, largo, 0.65), PORCELANA, 0.03)
        box(escena, (MURO, medio, S + 0.68), (0.3, largo + 0.04, 0.06), NIEBLA, 0.02)
        for z in (0.56, 0.78):
            box(escena, (MURO + 0.1215, medio, z), (0.012, largo - 0.12, 0.02), NIEBLA, 0.004)
        n = int(largo / 0.5)
        for i in range(n):  # llagas, a tresbolillo
            y = y0 + (i + 0.5 + 0.2 * (i % 2)) * largo / n
            box(escena, (MURO + 0.1215, y, (0.455, 0.67, 0.89)[i % 3]), (0.012, 0.02, 0.18), NIEBLA, 0.004)
    for s in (-1, 1):
        y = CY + s * 0.48
        box(escena, (MURO, y, S + 0.575), (0.28, 0.24, 1.15), PORCELANA, 0.03)
        box(escena, (MURO, y, S + 1.18), (0.34, 0.3, 0.06), NIEBLA, 0.02)
        ball(escena, (MURO, y, S + 1.27), 0.075, brass(), n=20)


def silueta(g):
    ball(g, (0, 0.085, 0), (0.08, 0.08, 0.036), TINTA, n=24)
    ball(g, (0, -0.07, 0), (0.15, 0.09, 0.03), TINTA, n=24)


def reloj(g):
    cyl(g, (0, 0, 0.014), 0.155, 0.028, brass(), 0.008, n=36)
    cyl(g, (0, 0, 0.02), 0.125, 0.03, PORCELANA, 0.006, n=32)
    box(g, (0, 0.045, 0.038), (0.022, 0.1, 0.008), CARA, 0.003)
    box(g, (0.03, -0.02, 0.042), (0.085, 0.022, 0.008), CARA, 0.003, (0, 0, deg(-34)))
    cyl(g, (0, 0, 0.044), 0.018, 0.012, brass(rims), 0.003, n=12)


def casita(g, pared=NIEBLA, tejado=CELESTE, grueso=1.0):
    """Casa de tejado a dos aguas, centrada. Con `grueso` pequeño es solo su huella, sin puerta."""
    box(g, (0, -0.1075, 0.015 * grueso), (0.26, 0.16, 0.03 * grueso), pared, 0.01)
    cyl(g, (0, 0.0175, 0.018 * grueso), 0.17, 0.036 * grueso, tejado, 0.008, (0, 0, pi / 2), n=3)
    if grueso == 1.0:
        box(g, (0, -0.1375, 0.018), (0.07, 0.1, 0.036), CARA, 0.008)


RELIEVES = ((silueta, 1.8), (reloj, 1.8), (casita, 1.5))


def hacer_casilla(par, sitio, relieve, talla):
    """Casilla de pie, de cara a -y: placa de porcelana con sus dos pivotes, el relieve sobre marfil por delante y,
    por detrás, pizarra con un remache. El origen, en su centro."""
    g = group("Casilla", par, sitio)
    box(g, Z, (0.66, 0.05, 0.66), PORCELANA, 0.02)
    for s in (-1, 1):
        cyl(g, (0, 0, s * 0.35), 0.016, 0.05, brass(rims), 0.005, n=12)
    box(g, (0, -0.027, 0), (0.58, 0.012, 0.58), MARFIL, 0.005)
    relieve(group("Relieve", g, (0, -0.033, 0), FRONT, talla))
    box(g, (0, 0.027, 0), (0.58, 0.012, 0.58), PIZARRA, 0.005)
    cyl(g, (0, 0.036, 0), 0.06, 0.012, brass(), 0.004, FRONT, n=20)
    return g


def hacer_tira(escena, cara):
    """La tira, de cara a la cámara: marco de pizarra con tres ventanas, colgado del gancho por dos cadenas de cuentas.
    El origen, en el gancho, para que se balancee entera."""
    p = group("Tira", escena, GANCHO, (0, 0, deg(cara)))
    ring(p, Z, 0.06, 0.018, brass(), rot=FRONT)
    for s in (-1, 1):
        arriba, abajo = (0, 0, -0.05), (s * 1.02, 0, 0.44 - CUELGA)
        line(p, [arriba, abajo], 0.012, brass(rims))
        for i in range(7):
            ball(p, mezcla(arriba, abajo, (i + 1) / 7), 0.034, brass(), n=14)
    for z in (0.405 - CUELGA, -0.405 - CUELGA):
        box(p, (0, 0, z), (2.62, 0.1, 0.07), PIZARRA_2, 0.02)
        for x in (-1.26, 1.26):
            cyl(p, (x, -0.054, z), 0.026, 0.012, brass(rims), 0.004, FRONT, n=14)
    for x in (-1.26, -0.42, 0.42, 1.26):
        box(p, (x, 0, -CUELGA), (0.1, 0.09, 0.74), PIZARRA_2, 0.02)
    return p


def hacer_grua(escena):
    """La grúa del muelle: mástil detrás del servidor, pluma con jabalcón hasta el gancho y un farol colgado.
    Devuelve el farol, que se mece."""
    x, y = MASTIL
    cyl(escena, (x, y, S + 0.03), 0.2, 0.06, PIZARRA_2, 0.015, n=32)
    cyl(escena, (x, y, (S + 3.5) / 2), 0.075, 3.5 - S, PIZARRA_2, 0.01, n=24)
    cyl(escena, (x, y, 2.85), 0.1, 0.07, brass(), 0.012, n=24)
    ball(escena, (x, y, 3.51), 0.07, brass(), n=18)
    dx, dy = GANCHO[0] - x, GANCHO[1] - y
    largo = hypot(dx, dy)
    pluma = group("Pluma", escena, (x, y, 3.47), (0, 0, atan2(dy, dx)))
    box(pluma, (largo / 2 + 0.03, 0, 0), (largo + 0.3, 0.09, 0.09), PIZARRA_2, 0.02)
    line(pluma, [(0.07, 0, -0.6), (0.85, 0, -0.045)], 0.026, PIZARRA_2)
    cyl(pluma, (largo + 0.19, 0, 0), 0.055, 0.02, brass(), 0.006, (0, pi / 2, 0), n=16)
    farol = group("Farol", pluma, (0.3, 0, -0.045))
    cyl(farol, (0, 0, -0.06), 0.01, 0.12, brass(rims), 0.003, n=8)
    cyl(farol, (0, 0, -0.14), 0.075, 0.05, brass(), 0.008, n=20, top=0.03)
    cyl(farol, (0, 0, -0.225), 0.055, 0.13, lit(amber, 1.2), 0.01, n=20)
    cyl(farol, (0, 0, -0.3), 0.065, 0.025, brass(), 0.006, n=20)
    return farol


def hacer_buzon(escena):
    """El buzón coral, sobre su poste: caja de tejado redondo con la boca hacia la cinta, el hueco de la casilla en el
    frente (marco y huella de la casita) y el banderín tumbado en el caballete. Devuelve (cuerpo, banderín)."""
    pie = group("Poste del buzón", escena, (BUZON[0], BUZON[1], S))
    box(pie, (0, 0, 0.03), (0.8, 0.6, 0.06), PIZARRA_2, 0.02)
    box(pie, (0, 0, 0.33), (0.34, 0.34, 0.56), PORCELANA, 0.03)
    box(pie, (0, 0, 0.6), (0.52, 0.46, 0.04), brass(), 0.012)
    c = group("Cuerpo del buzón", escena, BUZON)
    box(c, (0, 0, 0.375), (1.4, 0.9, 0.75), coral, 0.04)
    cyl(c, (0, 0, 0.75), 0.455, 1.392, coral, 0.02, (0, pi / 2, 0), n=56)
    box(c, (0.46, -0.455, 0.035), (0.44, 0.014, 0.05), brass(), 0.004)  # zócalo, junto al hueco
    box(c, (-0.702, 0, 0.36), (0.02, 0.6, 0.56), CARA, 0.006)  # la boca, hacia la cinta
    x, _, z = HUECO
    box(c, (x, -0.452, z), (0.72, 0.02, 0.72), CARA, 0.006)
    for s in (-1, 1):
        box(c, (x, -0.502, z + s * 0.385), (0.82, 0.12, 0.05), CORAL_2, 0.012)
        box(c, (x + s * 0.385, -0.502, z), (0.05, 0.12, 0.716), CORAL_2, 0.012)
    casita(group("Huella", c, (x, -0.461, z), FRONT, 1.5), CORAL_2, CORAL_2, 0.2)
    for dx in (0.4, 0.58):
        cyl(c, (dx, -0.455, 0.6), 0.03, 0.014, brass(rims), 0.004, FRONT, n=14)
    box(c, (0.45, 0, 1.2), (0.12, 0.2, 0.05), brass(), 0.012)
    b = group("Banderín", c, (0.45, -0.075, 1.25))  # tumbado hacia -x; de pie, con 90 grados en y
    cyl(b, Z, 0.05, 0.07, brass(rims), 0.008, FRONT, n=20)
    box(b, (-0.36, 0, 0), (0.78, 0.03, 0.045), brass(), 0.01)
    box(b, (-0.6, 0, 0.155), (0.3, 0.02, 0.28), amber, 0.008)
    return c, b


def hacer_contexto(escena):
    """Dos cajas apiladas, la carretilla con su carga y una planta en su tiesto. Devuelve la mata, que se mece."""
    hacer_caja(escena, (-0.2, -1.8, S), 1.15, 8)
    hacer_caja(escena, (-0.24, -1.78, S + 0.437), 0.9, -14)
    c = group("Carretilla", escena, (1.38, -1.72, S), (0, 0, deg(24)))
    for s in (-1, 1):
        cyl(c, (s * 0.24, 0.1, 0.11), 0.11, 0.05, CARA, 0.015, (0, pi / 2, 0), n=24)
        cyl(c, (s * 0.268, 0.1, 0.11), 0.04, 0.012, brass(rims), 0.004, (0, pi / 2, 0), n=14)
    cyl(c, (0, 0.1, 0.11), 0.018, 0.5, brass(rims), 0.004, (0, pi / 2, 0), n=10)
    box(c, (0, -0.1, 0.02), (0.42, 0.34, 0.025), brass(rims), 0.008)
    line(c, [(-0.17, 0.08, 0.03), (-0.17, 0.08, 0.9), (0.17, 0.08, 0.9), (0.17, 0.08, 0.03)], 0.02, PIZARRA_2)
    for z in (0.35, 0.68):
        box(c, (0, 0.08, z), (0.34, 0.025, 0.04), PIZARRA_2, 0.008)
    hacer_caja(c, (0, -0.15, 0.033), 0.85)
    hacer_caja(c, (0.01, -0.14, 0.356), 0.7, 10)
    p = group("Planta", escena, (2.3, 1.3, S))
    cyl(p, (0, 0, 0.17), 0.17, 0.34, BARRO, 0.03, n=28, top=0.22)
    ring(p, (0, 0, 0.33), 0.215, 0.02, BARRO)
    mata = group("Mata", p, (0, 0, 0.33))
    for i, (giro, cae, alto) in enumerate(((10, 8, 0.86), (80, 20, 0.62), (150, 16, 0.74), (225, 22, 0.56),
                                           (300, 18, 0.66))):
        r = group("Rama", mata, Z, (0, deg(cae), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA_1, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.1, 0.19), HOJA_1 if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_tira(escena, cara):
    """Las tres casillas dan la vuelta en cadena y la tira se balancea; al irse la casita, queda ladeada."""
    tira = hacer_tira(escena, cara)
    vuelco = Canal((0.0, 0.0, cara))
    for i, a in enumerate((1, 11, 21)):
        casilla = hacer_casilla(tira, ((i - 1) * PASO, 0, -CUELGA), *RELIEVES[i])
        giro = Canal((0.0, 0.0, 180.0)).gesto(a, a + 7, (0.0, 0.0, 0.0))
        vuelco.sacude(a + 3, a + 8, (3.0, 7.0, 0.0))
        if i < 2:  # las que se quedan bailan en sus pivotes cuando la tercera se suelta
            giro.sacude(36 + i, 41, (0.0, 0.0, 14.0))
        else:  # la de la casita deja su sitio a la que vuela
            Canal(UNO).pon(33, OCULTO).graba(casilla, "scale")
        giro.graba(casilla, GIRO)
    # Sin la casita pesa menos de ese lado: el extremo salta hacia arriba y la tira se queda ladeada.
    vuelco.serie([(35, (0.0, 0.0, cara)), (36, (1.5, -6.0, cara)), (37, (2.5, -9.0, cara)), (38, (1.0, -5.5, cara)),
                  (39, (-0.5, -2.5, cara)), (40, (0.0, -4.5, cara)), (41, (0.0, -3.5, cara))])
    vuelco.graba(tira, GIRO)


def anima_buzon(escena):
    """El buzón se encoge cuando encaja la casita y engorda con cada caja; el banderín salta y, al final, se levanta.
    Devuelve la talla del cuerpo, que la casilla encajada tiene que seguir."""
    cuerpo, banderin = hacer_buzon(escena)
    hincha, iza = Canal(UNO), Canal((0.0, 0.0, 0.0))
    hincha.serie([(40, (1.04, 0.93, 1.05)), (41, (0.99, 1.03, 0.99)), (42, UNO)])
    iza.serie([(40, (0.0, 7.0, 0.0)), (41, (0.0, 2.0, 0.0)), (42, (0.0, 0.0, 0.0))])
    for k, f in enumerate(LLEGAN, 1):  # cada caja lo hincha de golpe y lo deja un poco más gordo
        hincha.serie([(f, gordo(0.012 * k + 0.1)), (f + 1, gordo(0.012 * k))])
        if k < 5:
            iza.serie([(f, (0.0, 7.0, 0.0)), (f + 1, (0.0, 0.0, 0.0))])
    iza.gesto(62, 67, (0.0, 90.0, 0.0), 0, 0.1)
    hincha.graba(cuerpo, "scale")
    iza.graba(banderin, GIRO)
    return hincha


def anima_viajera(escena, cara, hincha):
    """La casilla de la casita, suelta: sale de la tira hacia la cámara, vuela en arco por delante del buzón y encaja
    en su hueco. Desde ahí sigue al cuerpo del buzón cuando engorda."""
    viajera = hacer_casilla(escena, Z, *RELIEVES[2])
    fuera = (sin(deg(cara)), -cos(deg(cara)), 0.0)  # hacia la cámara
    colgada = en_tira((PASO, 0, -CUELGA), cara)
    suelta = suma(colgada, (0.3 * fuera[0], 0.3 * fuera[1], 0.08))
    sitio, giro, talla = Canal(colgada), Canal((0.0, 0.0, cara)), Canal(OCULTO).pon(33, UNO)
    sitio.serie([(34, suma(colgada, (-0.04 * fuera[0], -0.04 * fuera[1], 0.0))), (35, suelta)])
    giro.serie([(34, (0.0, 5.0, cara)), (35, (0.0, -12.0, cara))])
    for f, t, ladeo in ((36, 0.3, 10.0), (37, 0.58, 6.0), (38, 0.84, -3.0)):
        sitio.pon(f, arco(suelta, SOBREVUELO, en_buzon(HUECO), t))
        giro.pon(f, (0.0, ladeo, cara * (1 - t)))
    giro.pon(39, (0.0, 0.0, 0.0))
    for f in range(39, FIN + 2):  # encajada: rebota una vez y luego va con el buzón
        sitio.v[f] = suma(en_buzon(HUECO, hincha.v[f]), (0.0, -0.05 if f == 40 else 0.0, 0.0))
        talla.v[f] = hincha.v[f]
    sitio.graba(viajera, "location")
    giro.graba(viajera, GIRO)
    talla.graba(viajera, "scale")


def anima_cajas(escena):
    """Siete cajas: cada una arranca dentro del servidor, traquetea por los rodillos y se mete en el buzón."""
    for i, sale in enumerate(SALEN):
        caja = hacer_caja(escena, Z, nombre="Caja que sale")
        sitio, giro = Canal((-2.0, CY, RUEDA)), Canal((0.0, 0.0, 0.0))
        talla = Canal(OCULTO).pon(sale, UNO).pon(sale + VIAJE + 1, OCULTO)
        for k in range(1, VIAJE + 1):
            sitio.pon(sale + k, (-2.0 + 0.7 * k, CY, RUEDA + (0.02 if k % 2 else 0.0)))
            giro.pon(sale + k, (0.0, 0.0, (5.0, -4.0, 3.0)[(i + k) % 3] if k < VIAJE else 0.0))
        sitio.graba(caja, "location")
        giro.graba(caja, GIRO)
        talla.graba(caja, "scale")


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    cara = cfg.get("angle", CAMERA[2])
    hacer_suelo(escena)
    servidor, trampilla = hacer_servidor(escena)
    hacer_cinta(escena)
    hacer_muro(escena)
    farol = hacer_grua(escena)
    mata = hacer_contexto(escena)
    anima_tira(escena, cara)
    anima_viajera(escena, cara, anima_buzon(escena))
    anima_cajas(escena)
    # La trampilla se abre de un tirón, pasándose, y al salir la última caja se cierra de golpe y rebota.
    abre = Canal((0.0, 0.0, 0.0))
    abre.serie([(44, (0.0, -65.0, 0.0)), (45, (0.0, -112.0, 0.0)), (46, (0.0, -96.0, 0.0)), (47, (0.0, -100.0, 0.0))])
    abre.serie([(63, (0.0, -55.0, 0.0)), (64, (0.0, 0.0, 0.0)), (65, (0.0, -10.0, 0.0)), (66, (0.0, 0.0, 0.0))])
    abre.graba(trampilla, GIRO)
    # Reacciones: el servidor tiembla al abrirse y con el portazo; el farol y la planta se mecen un poco después.
    tiembla = Canal((0.0, 0.0, 0.0)).sacude(44, 49, (0.0, 1.6, 0.0))
    tiembla.serie([(65, (0.0, -1.0, 0.0)), (66, (0.0, 0.0, 0.0))]).graba(servidor, GIRO)
    cuelga, mece = Canal((0.0, 0.0, 0.0)), Canal((0.0, 0.0, 0.0))
    for a in (4, 14, 24, 36, 45, 62):
        cuelga.sacude(a, a + 5, (9.0, 6.0, 0.0))
    for a, b in ((5, 9), (15, 19), (25, 29), (38, 42), (48, 53), (61, 66)):
        mece.sacude(a, b, (3.0, 5.0, 0.0))
    cuelga.graba(farol, GIRO)
    mece.graba(mata, GIRO)
    return dict(ACCIONES)
