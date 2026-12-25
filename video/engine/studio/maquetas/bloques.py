"""El SID como un tren de bloques: los del dominio, iguales para todos, y un último bloque distinto en cada cuenta.

Un banco de montaje azul marino en dos alturas, con un raíl de latón en cada una. En el de atrás, más alto, va el
protagonista: cinco bloques celestes con muescas abstractas (el dominio) y un bloque ámbar más alto (la cuenta). Por el
de delante llega otra fila, que sale de un túnel. Las columnas de las dos filas coinciden en pantalla. Al fondo, una
prensa que marca los bloques, una grúa y un técnico en su pasarela. A la izquierda, una regla de latón de pie sobre el
canto del banco, donde hay un piloto por columna. No hay letras ni cifras.

- `forma`: los cinco celestes caen en cadena; la grúa trae el ámbar, lo deja caer y cierra la fila; el raíl tiembla.
- `separa`: se suelta el enganche y el ámbar se aparta 0.9; los cinco celestes suben juntos sobre su cama y caen.
- `compara`: (corte, la fila entera) llega otra fila. La regla recorre las columnas: en las cinco primeras, la pareja
  da un salto y se enciende un piloto menta; en la última, los bloques son distintos y el piloto es ámbar.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  forma    1 caen los cinco celestes (golpean en 5, 7, 9, 11 y 13); la prensa marca          reposo 16-17
          17 la grúa gira y pone el ámbar sobre su sitio                                     reposo 23-24
          24 el ámbar cae (golpea en 26), se cierra el enganche y tiembla el raíl            reposo 29-32
  separa  33 sube el enganche y el ámbar se aparta hasta el tope                             reposo 43-44
          44 los cinco celestes suben juntos                                                 reposo 52-53
          53 caen a la vez (golpean en 57); el ámbar y el gancho lo acusan                   reposo 61-64
  compara 65 la otra fila sale del túnel y para contra su tope; los pilotos, apagados        reposo 77-78
          78 la regla pasa por las cinco columnas iguales (80, 82, 84, 86 y 88): menta       reposo 90-91
          91 la regla llega a la última (94): saltan los dos ámbar, distintos; piloto ámbar  reposo 97-100

La escena está girada `ESC` grados: la cámara ve las filas desde su izquierda, 12 grados de lado.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tan

from maquetas.gestos import cadena, golpe, valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.0, 1.0, -34, 22)
ACCIONES = dict(forma=[1, 32], separa=[33, 64], compara=[65, 100])
# Un bloque en lo alto, la grúa atrás, el ámbar contra el tope, los celestes arriba, el tren llegando, el último salto.
EXTREMOS = [2, 6, 18, 40, 50, 70, 95]
# El ámbar, posado y enganchado; el ámbar, apartado; la otra fila, parada; el último piloto, encendido.
LATE_ANCHORS = {"dominio": 16, "cuenta": 26, "forma": 28, "separa": 42, "fila2": 75, "cuenta2": 75, "compara": 94}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "dominio": (-0.6041, 0.0931, 1.9),  # el tercer celeste, en medio de los cinco (16-100)
    "cuenta": (1.4542, -0.7385, 2.2),  # el ámbar en su sitio de la fila (26-36 y 65-100)
    "fila2": (-1.233, -0.8392, 1.12),  # el tercer celeste de la otra fila (75-100)
    "cuenta2": (0.8254, -1.6709, 1.3),  # el ámbar de la otra fila (75-100)
    "forma": (1.1112, -0.5999, 1.55),  # la junta y el enganche que cierran la fila (28-33)
    "separa": (2.2887, -1.0757, 2.2),  # el ámbar, apartado (42-64)
    "compara": (0.7753, -1.6614, 0.49),  # el piloto ámbar de la última columna (94-100)
    "foco": (0.0, 0.0, 1.5),  # centro del banco
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["compara"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -22
UNO = (1, 1, 1)
NADA = (HIDE,) * 3

MARINO, MARINO_2, MARINO_3 = "#1d3f6e", "#2b5790", "#122b4d"
CELESTE_2 = "#2f6fb4"
AMBAR, AMBAR_2 = amber, "#a8641c"
PIEL, PELO = "#be7556", "#332435"

# Los bloques. Las dos filas usan las mismas muescas celestes; solo cambia el último bloque.
DOMINIO = ((0.35, 0.95, 0.6), (1.0, 0.4, 0.7), (0.6, 0.25, 1.0), (0.9, 0.65, 0.3), (0.3, 1.0, 0.45))
CUENTAS = (((0.4, 0.7, 1.0), 1.28), ((1.0, 0.3, 0.65), 0.94))  # muescas y altura del ámbar de cada fila
ALTO = 0.8
LARGO, PASO, HONDO = 0.69, 0.74, 0.5
YT, ZT = 0.15, 1.45  # fila de atrás: plano y altura de apoyo
YD, ZD = -0.95, 0.7  # fila de delante
XT = -2.075  # primer bloque de atrás
XD = XT - (YT - YD) * tan(deg(ESC - CAMERA[2]))  # el de delante, en su misma columna de pantalla
APARTA, SUBE = 0.9, 0.5
ULTIMO = XT + 5 * PASO
# Grúa: radio de la pluma, giro sobre la fila y giro de espera; altura de la pluma, del gancho y del ámbar colgado.
RADIO, SOBRE, ESPERA = 1.25, -15.0, 22.0
EJE = (ULTIMO - RADIO * sin(deg(SOBRE)), YT + RADIO * cos(deg(SOBRE)))
PLUMA, GANCHO, CUELGA = 3.32, 3.08, 0.25
TUNEL = 2.2  # centro del túnel, en x
REGLA = (-2.72, -1.3)  # la regla, en su sitio de espera
PRENSA = (-1.3, 1.4)
TECNICO, PASARELA = (0.45, 1.3), 1.42
ESCALA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def tramos(reposo, *listas):
    """Función de la pose hecha con los valores de `gestos`: entre dos gestos se queda en el último valor. Una lista
    [(pose, valor)] coloca la pieza de golpe, en un corte."""
    v = dict(par for lista in listas for par in lista)
    fijo, actual = {}, reposo
    for f in range(1, FIN + 1):
        actual = v.get(f, actual)
        fijo[f] = actual
    return fijo.__getitem__


def cae_en(inicio, fin, alto):
    """Caída vertical de `alto` a 0: acelera hasta la pose `fin`."""
    return [(f, alto * (1 - ((f - inicio) / (fin - inicio)) ** 2)) for f in range(inicio, fin + 1)]


def entre(*tramos_):
    """Escala 1 dentro de los intervalos [(primera, última)] y oculto fuera."""
    return lambda f: UNO if any(a <= f <= b for a, b in tramos_) else NADA


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: tuple(round(c, 6) for c in valor(f)) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def tiembla(ob, eje, *golpes):
    """Temblores [(inicio, fin, grados)] alrededor del reposo, en un eje."""
    giro = tramos(0, *(valores_sacude(*g) for g in golpes))
    graba(ob, "rotation_euler", lambda f: tuple(deg(giro(f)) if i == eje else 0 for i in range(3)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara_t, cara_d = YT - HONDO / 2 - 0.04, YD - HONDO / 2 - 0.04
    escena = dict(
        dominio=(XT + 2 * PASO, cara_t, ZT + 0.45),
        cuenta=(ULTIMO, cara_t, ZT + 0.75),
        fila2=(XD + 2 * PASO, cara_d, ZD + 0.42),
        cuenta2=(XD + 5 * PASO, cara_d, ZD + 0.6),
        forma=(ULTIMO - PASO / 2, cara_t, ZT + 0.1),
        separa=(ULTIMO + APARTA, cara_t, ZT + 0.75),
        compara=(XD + 5 * PASO - 0.05, YD - 0.3, 0.49),
        foco=(0.0, 0.0, 1.5),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Bloques ---------------------------------------------------------------------------------------------


def hacer_bloque(par, muescas, alto, cuenta=None):
    """Un bloque con el origen en el centro de su base: cuerpo, panel hundido y tres muescas en relieve. Los del dominio
    son celestes; con `cuenta` (0 o 1) es el ámbar de esa fila, con su propio remate."""
    es = cuenta is not None
    box(par, (0, 0, alto / 2), (LARGO, HONDO, alto), AMBAR if es else CELESTE, 0.055)
    panel = alto - 0.24
    box(par, (0, -HONDO / 2 - 0.004, 0.14 + panel / 2), (0.58, 0.02, panel), AMBAR_2 if es else CELESTE_2, 0.009)
    for i, h in enumerate(muescas):
        largo = h * (panel - 0.08)
        box(par, ((i - 1) * 0.18, -HONDO / 2 - 0.03, 0.18 + largo / 2), (0.115, 0.05, largo), PORCELANA, 0.016)
    box(par, (0, 0, 0.05), (LARGO + 0.012, HONDO + 0.02, 0.045), brass(), 0.012)
    if cuenta == 0:
        for x in (-0.17, 0.17):
            cyl(par, (x, 0, alto + 0.02), 0.09, 0.09, brass(), 0.02, n=28)
    elif cuenta == 1:
        box(par, (0, 0, alto + 0.015), (0.4, 0.28, 0.06), brass(), 0.018)


def enganche(par):
    """Gancho de latón que coge el bloque de la izquierda. Gira hacia arriba en su pivote."""
    g = group("Enganche", par, (-LARGO / 2 + 0.06, -HONDO / 2 - 0.045, 0.07))
    box(g, (-0.1, 0, 0), (0.25, 0.045, 0.075), brass(), 0.016)
    cyl(g, Z, 0.055, 0.06, brass(rims), 0.01, FRONT, n=20)
    return g


# Escenario -------------------------------------------------------------------------------------------


def rail(par, x0, x1, y, z):
    """Dos carriles de latón con su apoyo en z."""
    for s in (-1, 1):
        box(par, ((x0 + x1) / 2, y + s * 0.19, z - 0.05), (x1 - x0, 0.06, 0.1), brass(), 0.016)


def hacer_banco(escena):
    """Banco en dos alturas. Devuelve la vía de atrás, que tiembla, los pilotos y el tope."""
    # Cuerpo de atrás: x de -2.5 a 2.94.
    box(escena, (0.22, YT, 0.815), (5.4, 0.52, 0.93), MARINO, 0.04)
    box(escena, (0.22, YT, 1.315), (5.46, 0.58, 0.07), NIEBLA, 0.024)
    box(escena, (0.22, YT - 0.265, 1.18), (5.36, 0.02, 0.07), CELESTE, 0.008)
    for i in range(6):
        x = XT + i * PASO + 0.03
        box(escena, (x, YT - 0.264, 0.9), (0.6, 0.02, 0.36), MARINO_2, 0.009)
        cyl(escena, (x, YT - 0.28, 0.9), 0.05, 0.025, brass(), 0.007, FRONT, n=20)
    # Cuerpo de delante: x de -2.72 a 2.62.
    box(escena, (-0.05, YD, 0.48), (5.32, 0.5, 0.28), MARINO_2, 0.035)
    box(escena, (-0.05, YD, 0.62), (5.36, 0.54, 0.05), NIEBLA, 0.02)
    rail(escena, -2.68, 1.8, YD, ZD)
    box(escena, (-2.7, YD, ZD + 0.02), (0.05, 0.34, 0.2), brass(rims), 0.016)
    menta, ambar = lit(mint, 1.6), lit(amber, 1.8)
    pilotos = []
    for i in range(6):
        x = XD + i * PASO - 0.05
        box(escena, (x, YD - 0.256, 0.485), (0.54, 0.02, 0.19), brass(), 0.009)
        box(escena, (x, YD - 0.27, 0.485), (0.47, 0.03, 0.125), CARA, 0.014)
        luz = group("Piloto encendido", escena, (x, YD - 0.276, 0.485))
        box(luz, Z, (0.49, 0.045, 0.145), menta if i < 5 else ambar, 0.02)
        pilotos.append(luz)
    via = group("Vía", escena, (0, YT, ZT))
    rail(via, -2.48, 2.92, 0, 0)
    for i in range(8):
        box(via, (-2.3 + i * 0.71, 0, -0.075), (0.1, 0.5, 0.04), MARINO_3, 0.01)
    tope = group("Tope", via, (2.92, 0, 0))
    box(tope, (0.0, 0, 0.05), (0.045, 0.36, 0.2), brass(rims), 0.016)
    return via, pilotos, tope


def hacer_tunel(escena):
    """El túnel por el que entra la otra fila, a la derecha del raíl de delante."""
    g = group("Túnel", escena, (TUNEL, YD, 0.64))
    box(g, (0, 0, 0.59), (0.8, 0.58, 1.18), PORCELANA, 0.07)
    box(g, (-0.4, 0, 0.55), (0.02, 0.5, 1.06), ink, 0.009)
    box(g, (0, -0.292, 0.6), (0.56, 0.02, 0.78), CELESTE, 0.009)
    box(g, (0, -0.302, 0.6), (0.48, 0.02, 0.7), NIEBLA, 0.009)
    for i in range(3):  # rejilla
        box(g, (0, -0.314, 0.42 + i * 0.17), (0.34, 0.016, 0.05), MARINO_2, 0.007)
    box(g, (0, 0, 1.17), (0.84, 0.62, 0.05), brass(), 0.016)
    return g


def hacer_prensa(escena):
    """Prensa de porcelana con un bloque en blanco en la mesa. Devuelve el martillo."""
    g = group("Prensa", escena, (*PRENSA, S))
    box(g, (0, 0, 0.68), (1.5, 0.75, 1.36), MARINO, 0.05)
    box(g, (0, 0, 1.4), (1.6, 0.85, 0.1), PORCELANA, 0.03)
    for s in (-1, 1):
        cyl(g, (s * 0.6, 0, 1.98), 0.07, 1.14, brass(rims), 0.014, n=24)
        cyl(g, (s * 0.6, 0, 1.49), 0.11, 0.09, brass(), 0.016, n=24)
    box(g, (0, 0, 2.64), (1.46, 0.62, 0.28), MARINO_2, 0.06)
    box(g, (0, -0.316, 2.64), (1.1, 0.02, 0.1), NIEBLA, 0.009)
    for s in (-1, 1):
        cyl(g, (s * 0.63, -0.32, 2.64), 0.035, 0.03, brass(), 0.008, FRONT, n=16)
    box(g, (0, 0, 1.64), (0.69, 0.5, 0.36), PORCELANA, 0.05)
    m = group("Martillo", g, (0, 0, 2.24))
    box(m, (0, 0, 0.0), (0.92, 0.5, 0.18), PORCELANA, 0.035)
    box(m, (0, -0.255, 0.0), (0.76, 0.02, 0.06), lit(co, 0.8), 0.008)
    cyl(m, (0, 0, 0.26), 0.12, 0.4, brass(), 0.014, n=28)
    for i in range(3):
        box(m, ((i - 1) * 0.2, 0, -0.12), (0.12, 0.4, 0.07), brass(), 0.014)
    return m


def hacer_grua(escena):
    """Grúa de columna con pluma. Devuelve la pluma, el cable y el gancho."""
    cyl(escena, (*EJE, 1.8), 0.085, 2.9, PORCELANA, 0.02, n=32)
    cyl(escena, (*EJE, 0.45), 0.24, 0.2, MARINO_2, 0.04, n=40)
    for zz in (0.62, 2.2, 3.1):
        cyl(escena, (*EJE, zz), 0.115, 0.07, brass(), 0.014, n=28)
    p = group("Pluma", escena, (*EJE, PLUMA))
    box(p, (0, -0.52, 0.02), (0.13, 1.6, 0.12), PORCELANA, 0.03)
    box(p, (0, -0.55, 0.02), (0.14, 1.3, 0.035), CELESTE, 0.01)
    box(p, (0, 0.22, -0.06), (0.3, 0.2, 0.24), MARINO_2, 0.04)
    cyl(p, (0, 0, -0.06), 0.13, 0.12, brass(rims), 0.02, n=28)
    cyl(p, (0, -RADIO, -0.05), 0.075, 0.08, brass(), 0.014, (0, pi / 2, 0), n=24)
    cable = group("Cable", escena)
    cyl(cable, (0, 0, -0.5), 0.017, 1.0, ink, 0.003, n=12)
    gancho = group("Gancho", escena)
    ball(gancho, (0, 0, 0.0), 0.06, brass(), n=18)
    ring(gancho, (0, 0, -0.085), 0.05, 0.02, brass(rims), a0=-pi * 0.75, a1=pi * 0.7, rot=FRONT)
    return p, cable, gancho


def hacer_regla(escena):
    """Regla de latón de pie, con su zapata en el canto del banco y divisiones a un lado."""
    g = group("Regla", escena, (*REGLA, 0))
    box(g, (0, 0, 1.86), (0.15, 0.035, 2.8), brass(), 0.01)
    box(g, (0, 0, 0.47), (0.17, 0.055, 0.16), MARINO_3, 0.02)
    cyl(g, (0, -0.03, 0.47), 0.045, 0.03, brass(rims), 0.008, FRONT, n=20)
    for i in range(14):
        w = 0.1 if i % 3 == 0 else 0.06
        box(g, (-0.07 + w / 2, -0.019, 0.7 + i * 0.185), (w, 0.012, 0.022), ink, 0.004)
    return g


def hacer_contexto(escena):
    """Pasarela del técnico, caja de herramientas y rollo de cable."""
    x, y = TECNICO
    box(escena, (x, y, PASARELA - 0.05), (1.6, 0.62, 0.1), NIEBLA, 0.025)
    for s in (-1, 1):
        box(escena, (x + s * 0.7, y, 0.85), (0.1, 0.45, 1.0), MARINO_2, 0.02)
        cyl(escena, (x + s * 0.74, y + 0.26, PASARELA + 0.4), 0.025, 0.8, brass(), 0.006, n=14)
    cyl(escena, (x, y + 0.26, PASARELA + 0.78), 0.028, 1.52, brass(), 0.008, (0, pi / 2, 0), n=16)
    c = group("Caja de herramientas", escena, (0.75, -2.4, S), (0, 0, deg(-16)))
    box(c, (0, 0, 0.13), (0.66, 0.34, 0.26), CELESTE_2, 0.03)
    box(c, (0, 0, 0.27), (0.7, 0.38, 0.05), brass(), 0.016)
    line(c, [(-0.2, 0, 0.28), (-0.2, 0, 0.38), (0.2, 0, 0.38), (0.2, 0, 0.28)], 0.022, PORCELANA)
    for s in (-1, 1):
        box(c, (s * 0.2, -0.18, 0.2), (0.07, 0.03, 0.09), brass(rims), 0.01)
    r = group("Rollo de cable", escena, (-1.25, -2.15, S))
    for i in range(3):
        ring(r, (0, 0, 0.045 + i * 0.075), 0.24 - 0.012 * i, 0.04, AMBAR if i == 1 else MARINO_2)


# El técnico ------------------------------------------------------------------------------------------
# Las manos van a puntos del cuerpo; cada brazo apunta hacia la suya y se estira lo justo.

MIRA = pista((1, (0, 0, 0)), (4, (12, 0, -28)), (14, (10, 0, 12)), (16, (8, 0, 12)),
             (17, (8, 0, 12)),
             (20, (-14, 0, 40)), (23, (-4, 0, 26)), (24, (-4, 0, 26)), (27, (14, 0, 22)), (29, (8, 0, 14)),
             (32, (8, 0, 14)),
             (33, (8, 0, 14)), (37, (6, 0, 24)), (42, (8, 0, 38)), (44, (8, 0, 38)), (48, (-10, 0, -10)),
             (52, (-4, 0, -8)), (53, (-4, 0, -8)), (57, (16, 0, -8)), (60, (8, 0, 0)), (64, (8, 0, 0)),
             (65, (8, 0, 30)), (75, (14, 0, -20)), (77, (12, 0, -20)), (78, (12, 0, -20)), (80, (12, 0, -32)),
             (88, (12, 0, 10)),
             (91, (12, 0, 10)), (94, (16, 0, 26)), (97, (10, 16, 22)))
BAJA_I, BAJA_D = (-0.3, -0.12, 0.47), (0.3, -0.12, 0.47)
MANOS = {
    -1: pista((1, BAJA_I), (4, (-0.36, -0.34, 0.9)), (5, (-0.34, -0.38, 0.7)), (8, (-0.36, -0.34, 0.95)),
              (9, (-0.34, -0.38, 0.7)), (12, (-0.36, -0.34, 0.95)), (13, (-0.34, -0.38, 0.7)), (16, BAJA_I),
              (33, BAJA_I), (42, (-0.52, -0.2, 0.86)), (44, (-0.52, -0.2, 0.86)), (46, (-0.44, -0.2, 0.62)),
              (51, (-0.44, -0.12, 1.24)), (53, (-0.44, -0.12, 1.24)), (57, BAJA_I), (78, BAJA_I)),
    1: pista((1, BAJA_D), (17, BAJA_D), (20, (0.56, -0.2, 1.1)), (23, (0.4, -0.38, 1.0)), (24, (0.4, -0.38, 1.0)),
             (26, (0.34, -0.38, 0.62)), (29, BAJA_D), (33, BAJA_D), (42, (0.6, -0.2, 0.92)), (44, (0.6, -0.2, 0.92)),
             (46, (0.44, -0.2, 0.62)), (51, (0.44, -0.12, 1.24)), (53, (0.44, -0.12, 1.24)), (57, BAJA_D),
             (78, BAJA_D), (82, (0.3, -0.4, 0.74)), (91, (0.3, -0.4, 0.74)), (94, (0.52, -0.3, 1.04)),
             (97, (0.12, -0.27, 0.98))),
}


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = [a - b for a, b in zip(MANOS[lado](f), (lado * HOMBRO[0], *HOMBRO[1:]))]
    falta = max(1, 0.8 * BRAZO / hypot(*d))  # entre dos gestos, el brazo no se encoge
    d = [v * falta for v in d]
    largo = hypot(*d)
    return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def anima_tecnico(escena):
    """Camisa clara y chaleco cian. Marca el ritmo de la prensa, guía la grúa, abre los brazos y señala."""
    raiz = group("Técnico", escena, (*TECNICO, PASARELA))
    c = group("Cuerpo", raiz, Z, (0, 0, deg(-12)), ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, PORCELANA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, PORCELANA, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.072, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, co, 0.08, top=0.18)
    box(c, (0, -0.2, 0.72), (0.07, 0.05, 0.34), PORCELANA, 0.015, (deg(-5), 0, 0))
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.21), (0.21, 0.17, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.022, 0.013, 0.03), ink)
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in MIRA(f)))
    bota = pista((26, 0.0), (27, 0.05), (29, 0.0), (57, 0.0), (58, 0.07), (60, 0.0), (94, 0.0), (95, 0.06), (97, 0.0))
    graba(raiz, "location", lambda f: (*TECNICO, PASARELA + bota(f)))


# Montaje ---------------------------------------------------------------------------------------------

COLUMNAS = cadena(5, 80, 2)  # pose en que la regla pasa cada columna igual
DISTINTA = 94


def salto(i):
    """Salto de la pareja de la columna `i` cuando la regla la pasa: pequeño si es igual, mayor en la última."""
    f, alto = (COLUMNAS[i], 0.09) if i < 5 else (DISTINTA, 0.16)
    return pista((f - 1, 0.0), (f, alto * 0.7), (f + 1, alto), (f + 2 if i < 5 else f + 3, 0.0))


def anima_dominio(via):
    """Los cinco celestes, cada uno con su caída, sobre una cama que los sube a la vez."""
    eleva = tramos(0.0, valores_gesto(44, 52, 0.0, SUBE, previo=0, pasa=0.12),
                   [(54, SUBE + 0.03)], cae_en(54, 57, SUBE + 0.03))
    cama = group("Cama", via)
    graba(cama, "location", lambda f: (0, 0, eleva(f)))
    box(cama, (XT + 2 * PASO, 0, -0.035), (5 * PASO - 0.1, 0.3, 0.07), MARINO_2, 0.018)
    for x in (-1.6, 0, 1.6):
        cyl(cama, (XT + 2 * PASO + x * 0.8, 0, -0.38), 0.075, 0.68, brass(rims), 0.012, n=24)
    empuja = pista((26, 0.0), (27, -0.05), (29, 0.0))
    for i, inicio in enumerate(cadena(5, 1, 2)):
        ve = group("Bloque a la vista", cama)
        graba(ve, "scale", entre((inicio + 1, FIN)))
        g = group("Bloque del dominio", ve)
        hacer_bloque(g, DOMINIO[i], ALTO)
        if i:
            enganche(g)
        x = XT + i * PASO
        baja, forma = valores_cae(inicio, inicio + 7, (x, 0, 1.28), (x, 0, 0))
        sitio, talla, sube = tramos((x, 0, 1.28), baja), tramos(UNO, forma), salto(i)
        graba(g, "location", lambda f, p=sitio, h=sube: (p(f)[0] + empuja(f), 0, p(f)[2] + h(f)))
        graba(g, "scale", talla)


def anima_cuenta(escena, via):
    """El ámbar de la fila de atrás, con la grúa que lo trae."""
    pluma, cable, gancho = hacer_grua(escena)
    giro = tramos(ESPERA, valores_gesto(17, 23, ESPERA, SOBRE, previo=0.08, pasa=0.08))
    graba(pluma, "rotation_euler", lambda f: (0, 0, deg(giro(f))))
    baja = tramos(CUELGA, cae_en(24, 26, CUELGA))
    rebota = pista((57, 0.0), (58, 0.1), (60, 0.0))
    aparta = tramos(0.0, valores_gesto(36, 42, 0.0, APARTA, previo=0, pasa=0.03), [(65, 0.0)])
    sube = salto(5)

    def punta(f):
        a = deg(giro(f))
        return EJE[0] + RADIO * sin(a), EJE[1] - RADIO * cos(a)

    def sitio(f):
        x, y = punta(f) if f < 24 else (ULTIMO, YT)
        return x + aparta(f), y - YT, baja(f) + rebota(f) + sube(f)
    g = group("Bloque de la cuenta", via)
    hacer_bloque(g, *CUENTAS[0], cuenta=0)
    ring(g, (0, 0, CUENTAS[0][1] + 0.045), 0.055, 0.018, brass(rims), rot=FRONT)
    graba(g, "location", sitio)
    # El enganche espera levantado hasta que el bloque se posa; en `separa` se vuelve a levantar.
    e = enganche(g)
    abre = tramos(105.0, [(27, 40.0), (28, 0.0)], valores_gesto(33, 36, 0.0, 105.0, previo=0, pasa=0), [(65, 0.0)])
    graba(e, "rotation_euler", lambda f: (0, deg(abre(f)), 0))
    # El gancho baja con el bloque y, cuando lo suelta, sube.
    alto = tramos(GANCHO + 0.08, [(f, GANCHO + 0.08 - CUELGA + baja(f)) for f in range(24, 27)], [(27, GANCHO - 0.12)],
                  [(28, GANCHO + 0.04)], [(29, GANCHO + 0.08)])
    graba(gancho, "location", lambda f: (*punta(f), alto(f)))
    graba(cable, "location", lambda f: (*punta(f), PLUMA - 0.03))
    graba(cable, "scale", lambda f: (1, 1, PLUMA - 0.03 - alto(f)))
    tiembla(gancho, 1, (56, 61, 22), (73, 77, 14))


def anima_otra(escena, pilotos):
    """La otra fila sale del túnel. Cada bloque aparece cuando está dentro, tapado del todo."""
    avanza = tramos(TUNEL - XD, valores_gesto(65, 75, TUNEL - XD, 0.0, previo=0, pasa=0.012))
    tren = group("Otra fila", escena, (0, YD, ZD))
    graba(tren, "location", lambda f: (avanza(f), YD, ZD))
    for i in range(6):
        x, sube = XD + i * PASO, salto(i)
        g = group("Bloque de la otra fila", tren, (x, 0, 0))
        if i < 5:
            hacer_bloque(g, DOMINIO[i], ALTO)
        else:
            hacer_bloque(g, *CUENTAS[1], cuenta=1)
        if i:
            enganche(g)
        graba(g, "location", lambda f, x=x, h=sube: (x, 0, h(f)))
        graba(g, "scale", lambda f, x=x: UNO if f > 65 and x + avanza(f) <= TUNEL else NADA)
        graba(pilotos[i], "scale", entre(((*COLUMNAS, DISTINTA)[i], FIN)))


def anima_regla(escena):
    regla = hacer_regla(escena)
    x, y = REGLA
    paradas = [(f, x + PASO * (i + 1)) for i, f in enumerate(COLUMNAS)]
    corre = pista((78, x), *paradas, (91, paradas[-1][1]), (92, paradas[-1][1] - 0.08), (DISTINTA, x + PASO * 6 + 0.05))
    graba(regla, "location", lambda f: (corre(f), y, 0))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    via, pilotos, tope = hacer_banco(escena)
    tunel = hacer_tunel(escena)
    martillo = hacer_prensa(escena)
    hacer_contexto(escena)
    anima_dominio(via)
    anima_cuenta(escena, via)
    anima_otra(escena, pilotos)
    anima_regla(escena)
    anima_tecnico(escena)
    # La prensa marca a la vez que caen los bloques, y acusa el golpe de cada fila.
    arriba, abajo = 2.24, 1.97
    marca = pista((1, arriba), (3, arriba + 0.06), (5, abajo), (7, arriba), (9, abajo), (11, arriba), (13, abajo),
                  (16, arriba), (55, arriba), (57, abajo), (60, arriba), (73, arriba), (75, abajo), (77, arriba))
    graba(martillo, "location", lambda f: (0, 0, marca(f)))
    toca = [golpe(p, p + 7) for p in cadena(5, 1, 2)]
    tiembla(via, 1, (toca[0], toca[-1] - 1, 0.35), (toca[-1] - 1, 16, 0.5), (25, 29, 1.1), (56, 61, 1.1))
    tiembla(tope, 1, (39, 43, 9))
    tiembla(tunel, 1, (65, 74, 1.2))
    return dict(ACCIONES)
