"""El puente: dos salas pegadas que, para hablarse, tienen que cruzar el río hasta la puerta de enlace y volver.

Un río azul verdoso parte la peana en diagonal y un puente de piedra ocre con dos arcos une las orillas. A la izquierda,
el centro viejo, pequeño y de ladrillo, y el arco de latón de la puerta de enlace, muy grande, con su barrera y su
garita. A la derecha, el centro nuevo en corte: el servidor (suelo turquesa) y un puesto (suelo violeta), con un tabique
entre los dos. No hay letras ni cifras.

- `rodeo`: el paquete intenta ir directo y rebota en el tabique; cruza el puente, da la vuelta en el arco, donde su
  canto pasa de turquesa a violeta, y vuelve hasta el puesto, que salta. La primera pose es neutra: no da pistas.
- `corta`: una crecida sube el agua y se lleva la clave del puente; el paquete frena al borde y sale un aspa coral en
  cada sala.
- `garita`: un foco grande busca por la orilla derecha, no encuentra nada, cruza y se para en el arco, que se estira y
  levanta la barrera.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  rodeo    1 quieto (1-2); toma impulso, choca con el tabique (6) y vuelve a su sitio               reposo 10-11
          12 sale de la sala, cruza el puente y entra en el arco, con la barrera ya arriba           reposo 22-23
          24 gira y cambia de canto (25), vuelve por el puente y entra en el puesto (34), que salta  reposo 38-40
  corta   41 llega la ola, el agua se desborda y rompe contra el puente (49)                         reposo 51-52
          53 el puente tiembla y caen las dos dovelas (59); el paquete corre y frena al borde (58)   reposo 62
          63 cae un aspa coral en cada sala (66 y 67), que tiembla                                   reposo 68-70
  garita  71 el foco toma impulso y barre la orilla derecha: fuera y ante las salas                  reposo 80-81
          82 dice que no con la cabeza y cruza el puente hasta el arco (89)                          reposo 90
          91 el arco se agacha, se estira y bota; la barrera sube y el guarda levanta la paleta      reposo 96-98
"""

from math import acos, asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.8, 1.15, 10, 24)
ACCIONES = dict(rodeo=[1, 40], corta=[41, 70], garita=[71, 98])
# El choque, el paquete en lo alto del puente, el salto del puesto, la ola, las dovelas en el aire, las aspas al caer,
# el foco más abierto y el arco estirado.
EXTREMOS = [6, 17, 36, 46, 49, 56, 64, 76, 94]
# El hueco del puente solo existe cuando han caído las dovelas.
LATE_ANCHORS = {"corta": 59}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "servidor": (1.38, 0.36, 1.6),  # la placa del servidor (siempre)
    "puesto": (2.34, 0.45, 1.48),  # la pantalla del puesto (siempre)
    "arco": (-2.1, 0.0, 2.95),  # lo alto del arco de la puerta de enlace (siempre)
    "puente1": (-0.53, -1.42, 0.86),  # el pilar central del puente (siempre)
    "tabique": (1.905, -0.2, 1.75),  # canto del tabique, arriba (siempre); el choque es en la 6
    "rodeo": (-2.1, 0.1, 1.2),  # el hueco del arco, donde el paquete da la vuelta (22-26)
    "corta": (-0.94, -0.85, 1.25),  # el hueco del puente (59-70)
    "garita": (-2.28, -1.4, 1.2),  # la ventanilla de la garita; levanta la paleta en 93-98
    "foco": (-0.1, -0.4, 1.35),  # entre el puente y las dos orillas
}

FIN = ACCIONES["garita"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

OCRE, OCRE_2, OCRE_3 = "#d9a85a", "#c48f42", "#efc981"
AGUA, AGUA_2 = "#16808c", "#22959d"
ESPUMA, MARFIL = "#eefaf6", "#f7efdc"
HIERBA, PIEDRA, PIEDRA_2 = "#c3d3a4", "#dcd3bf", "#bdb29b"
TEJA, TEJA_2, MADERA = "#b5533c", "#93402d", "#8a5a34"
TURQUESA, VIOLETA = "#2fa7a0", "#7a62c9"
CIAN = "#3fc6da"
AMBAR = "#f0a73c"
SOLAR = "#1f3a78"
HOJA, HOJA_2 = "#4f9a6c", "#6cb585"
LUZ = "#fff0b8"

S, W0 = 0.72, 0.47  # suelo de las orillas y nivel del agua
R = 2.93  # radio de las orillas
# El río: en su propio marco corre por y; el eje pasa por x = EJE y mide 2 * MEDIO de ancho.
RIO, EJE, MEDIO = -11.86, -0.343, 0.76
# El puente va por x en y = PY; la clave ocupa de HUECO[0] a HUECO[2].
PY, PC, PL, ALTO = -0.85, -0.53, 1.42, 0.62
ANCHO = 0.8
OJOS, OJO_X, OJO_Z, SALMER = (-0.94, -0.12), 0.33, 0.42, 0.58
HUECO = (-1.24, -0.94, -0.64)
ARCO, ARCO_G = (-2.1, 0.1, S), 10
# Las salas: caras interiores de sus paredes.
SALA_A, SALA_B, FRENTE, FONDO = (0.86, 1.86), (1.95, 2.7), -0.2, 0.92
TABIQUE = 1.905
LADO = 0.42  # paquete
FOCO = (0.55, -2.05, S + 1.4)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def tablero(x):
    """Altura de la calzada del puente; fuera de él, la del suelo."""
    return S + 0.02 + ALTO * max(0, 1 - ((x - PC) / PL) ** 2)


def pendiente(x):
    return atan2(tablero(x + 0.02) - tablero(x - 0.02), 0.04) if abs(x - PC) < PL else 0.0


def piso(x, y):
    return tablero(x) if abs(y - PY) < 0.3 else S


def recorre(camino, u):
    """Punto (x, y) a la parte `u` de una línea quebrada, con las esquinas redondeadas."""
    largos = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(camino, camino[1:])]
    total = sum(largos)

    def punto(d):
        for (a, b), largo in zip(zip(camino, camino[1:]), largos):
            if d <= largo:
                return mezcla(a, b, max(0, d) / largo)
            d -= largo
        return camino[-1]
    radio = 0.22 * min(1, u * total / 0.22, (1 - u) * total / 0.22)
    muestras = [punto(u * total + radio * k / 2) for k in (-2, -1, 0, 1, 2)]
    return tuple(sum(c) / 5 for c in zip(*muestras))


# El paquete: sitio de cada pose.
CASA, PUESTO = (1.1, -0.02), (2.32, -0.02)
UMBRAL = ARCO[:2]
IDA = (CASA, (1.08, -0.8), (0.8, PY), (PC, PY), (-1.8, PY), (-2.02, -0.45), UMBRAL)
VUELTA = (UMBRAL, (-2.02, -0.45), (-1.8, PY), (PC, PY), (0.8, PY), (2.28, -0.8), PUESTO)
PARADA = 1.15, -0.36
SOBRE = LADO * 0.41 + 0.01


def paquete(f):
    """(sitio, giro) del paquete en las dos primeras acciones."""
    if f <= 11:
        x = pista((1, CASA[0]), (2, CASA[0]), (4, CASA[0] - 0.02), (6, 1.86 - LADO / 2), (9, CASA[0]), (11, CASA[0]))(f)
        bote = {5: 0.1, 7: 0.17, 8: 0.14}.get(f, 0.0)
        vuelco = {3: -9, 4: -14, 5: 10, 6: 4, 7: -16, 8: -9, 9: 5, 10: -2}.get(f, 0)
        return (x, CASA[1], S + SOBRE + bote), (0, deg(vuelco), 0)
    if f <= 23:
        u = suave(max(0, min(1, (f - 12) / 10))) * 0.35 + max(0, min(1, (f - 12) / 10)) * 0.65
        x, y = recorre(IDA, u)
        salto = 0.1 * abs(sin(pi * u * 5)) if 0 < u < 1 else 0
        return (x, y, piso(x, y) + SOBRE + salto), (0, -pendiente(x) if abs(y - PY) < 0.3 else 0, 0)
    if f <= 40:
        u = max(0, min(1, (f - 26) / 8))
        u = suave(u) * 0.3 + u * 0.7
        x, y = recorre(VUELTA, u)
        salto = 0.1 * abs(sin(pi * u * 6)) if 0 < u < 1 else {24: 0.16, 25: 0.26, 26: 0.0}.get(f, 0)
        giro = -180 * suave(max(0, min(1, (f - 23) / 3)))
        return (x, y, piso(x, y) + SOBRE + salto), (0, -pendiente(x) if abs(y - PY) < 0.3 else 0, deg(giro))
    a, b = PARADA
    x = pista((41, a), (53, a), (54, a + 0.05), (58, b - 0.03), (61, b), (70, b))(f)
    morro = {54: 8, 55: -4, 56: -6, 57: -10, 58: -27, 59: -20, 60: 7, 61: -3}.get(f, 0)
    salta = {55: 0.06, 56: 0.1, 57: 0.04, 58: 0.09, 59: 0.07, 60: 0.02}.get(f, 0)
    return (x, PY, tablero(x) + SOBRE + salta), (0, deg(morro) - pendiente(x), 0)


# La crecida: cuánto sube el agua y por dónde va la ola (y, en el marco del río).
CRECIDA = pista((1, 0.0), (42, 0.0), (49, 0.37), (52, 0.33), (70, 0.33), (71, 0.0))
OLA = (42, 50)


def ola(f):
    a, b = OLA
    return mezcla(2.35, 0.12, max(0, min(1, (f - a) / (b - a))))


def empuje(y, f):
    """Lo que la ola levanta en el punto `y` del río."""
    a, b = OLA
    return 0.3 * max(0, 1 - abs(ola(f) - y) / 0.6) if a <= f <= b else 0.0


# El foco: dónde da su luz (x, y) y a qué altura apunta.
MANCHA = pista((71, (1.2, -1.35)), (72, (1.2, -1.35)), (73, (1.0, -1.32)), (76, (2.38, -0.9)), (77, (2.38, -0.9)),
               (80, (1.28, -0.72)), (82, (1.28, -0.72)), (83, (1.75, -0.76)), (84, (1.05, -0.82)), (85, (1.3, -0.84)),
               (87, (-0.5, PY)), (88, (-1.75, -0.8)), (89, (-2.02, -0.42)), (98, (-2.02, -0.42)))
APUNTA = pista((71, 0.0), (86, 0.0), (89, 0.95), (98, 0.95))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        servidor=(1.38, 0.36, S + 0.88),
        puesto=(2.34, 0.45, S + 0.76),
        arco=(ARCO[0], ARCO[1] - 0.1, S + 2.23),
        puente1=(PC, PY - ANCHO / 2 - 0.17, 0.86),
        tabique=(TABIQUE, FRENTE, S + 1.03),
        rodeo=(*UMBRAL, S + 0.48),
        corta=(OJOS[0], PY, 1.25),
        garita=(-2.28, -1.4, S + 0.48),
        foco=(-0.1, -0.4, 1.35),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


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


def limites(ob, campo, reposo):
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *tramos):
    """Varias sacudidas [(primera, última, grados)] y quieto en los extremos de las acciones."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in tramos:
        sacude(ob, a, b, grados)
    limites(ob, "rotation_euler", reposo)


# Terreno ---------------------------------------------------------------------------------------------


def hacer_orillas(rio):
    """Las dos orillas en tiras paralelas, con el borde redondo de sillares, y los muelles del río."""
    cortes = (0.95, 1.33, 1.62, 1.86, 2.07, 2.26, 2.43, 2.59, 2.74, 2.86)
    for lado, borde in ((-1, EJE - MEDIO), (1, EJE + MEDIO)):
        filas = [((R * R - b * b) ** 0.5, b) for b in cortes if (R * R - b * b) ** 0.5 > abs(borde) + 0.04]
        for (fuera, b), (dentro, _) in zip(filas, [*filas[1:], (abs(borde), 0)]):
            box(rio, (lado * (dentro + fuera) / 2, 0, (S + 0.4) / 2), (fuera - dentro, 2 * b, S - 0.4), HIERBA, 0.003)
        medio = acos(abs(borde) / (R - 0.03))
        centro = 0 if lado > 0 else pi
        for z, tono in ((0.42, PIEDRA_2), (0.54, PIEDRA), (0.665, PIEDRA_2)):
            ring(rio, (0, 0, z), R - 0.03, 0.078, tono, "Sillares", centro - medio, centro + medio)
        largo = 2 * (R * R - borde * borde) ** 0.5 - 0.12
        box(rio, (borde + lado * 0.05, 0, (S + 0.28) / 2), (0.12, largo, S - 0.28), PIEDRA_2, 0.01)
        for i in range(6):  # losas del muelle
            box(rio, (borde + lado * 0.07, (i - 2.5) * largo / 6, S + 0.012), (0.2, largo / 6 - 0.025, 0.07), PIEDRA,
                0.018)


def hacer_agua(rio):
    """El agua, en cinco bandas que suben juntas; vetas de espuma que bajan con la corriente, y la ola."""
    agua = group("Agua", rio)
    paso = 2 * MEDIO / 5
    for i in range(5):
        x0 = EJE - MEDIO + i * paso
        largo = 2 * ((R + 0.03) ** 2 - max(abs(x0), abs(x0 + paso)) ** 2) ** 0.5
        box(agua, (x0 + paso / 2, 0, W0 - 0.17), (paso, largo, 0.34), AGUA if i % 2 else AGUA_2, 0.012)
        box(rio, (x0 + paso / 2, 0, W0 - 0.18), (paso, largo - 0.03, 0.32), AGUA if i % 2 else AGUA_2, 0.012)
    graba(agua, "location", lambda f: (0, 0, CRECIDA(f)))
    for i, (x, y) in enumerate(((-0.82, 2.2), (-0.05, 1.55), (-0.6, 0.75), (0.02, -1.1), (-0.72, -0.95))):
        v = group("Veta", agua, (x, y, W0 + 0.008))
        line(v, [(-0.05, 0.36, 0), (0.05, 0.14, 0), (-0.05, -0.1, 0), (0.04, -0.34, 0)], 0.017, ESPUMA, soft=True)
        tramos = [pista((a, 0.0), (b - 4, -0.95), (b, -0.95)) for a, b in ACCIONES.values()]
        lugar = [t for t, (a, b) in zip(tramos, ACCIONES.values()) for _ in range(a, b + 1)]
        graba(v, "location", lambda f, x=x, y=y, lugar=lugar: (x, y + lugar[f - 1](f), W0 + 0.008))
    ve = group("Ola a la vista", rio)
    g = group("Ola", ve)
    cyl(g, (EJE, 0, 0), 0.27, 2 * MEDIO - 0.06, AGUA_2, 0.05, (0, pi / 2, 0))
    for i in range(6):
        ball(g, (EJE - 0.62 + i * 0.25, -0.12 - 0.05 * (i % 2), 0.2), 0.13 + 0.03 * (i % 2), ESPUMA, n=18)
    graba(g, "location", lambda f: (0, ola(f), W0 + CRECIDA(f) + 0.02))
    visible(ve, (OLA[0], OLA[1]))
    # Al romper, la espuma salta por encima del puente.
    for i, (dx, alto) in enumerate(((-0.55, 0.75), (-0.25, 1.15), (0.0, 0.9), (0.3, 1.2), (0.55, 0.7))):
        ve = group("Espuma a la vista", rio)
        g = group("Espuma", ve)
        ball(g, Z, 0.15 - 0.02 * (i % 2), ESPUMA, n=18)
        ida = dict(valores_lanza(48, 53, (EJE + dx * 0.6, 0.1, 0.9), (EJE + dx * 1.3, 0.35, 0.8), alto))
        graba(g, "location", lambda f, ida=ida: ida[min(53, max(48, f))])
        visible(ve, (49, 52))


def hacer_barca(rio):
    """Barca de madera con su remo: flota aguas arriba y la crecida la lleva contra el puente."""
    g = group("Barca", rio)
    box(g, (0, 0, 0.05), (0.3, 0.52, 0.14), MADERA, 0.05)
    box(g, (0, 0, 0.115), (0.22, 0.42, 0.03), CARA, 0.012)
    for y in (-0.28, 0.28):
        cyl(g, (0, y, 0.06), 0.15, 0.13, MADERA, 0.03, n=24)
    for s in (-1, 1):
        box(g, (s * 0.145, 0, 0.13), (0.03, 0.54, 0.035), OCRE_3, 0.01)
    for y in (-0.1, 0.12):
        box(g, (0, y, 0.135), (0.28, 0.07, 0.025), OCRE_3, 0.008)
    line(g, [(-0.3, 0.2, 0.1), (0.28, -0.12, 0.24)], 0.018, OCRE_3)
    deriva = pista((1, 1.3), (45, 1.3), (50, 0.42), (52, 0.5), (70, 0.5), (71, 1.3))
    graba(g, "location", lambda f: (-0.05, deriva(f), W0 + CRECIDA(f) + empuje(deriva(f), f) - 0.01))
    ladeo = pista((1, 0.0), (43, 0.0), (46, 16.0), (49, -14.0), (51, 6.0), (52, 0.0), (71, 0.0))
    rumbo = pista((1, 14.0), (43, 14.0), (50, 62.0), (70, 62.0), (71, 14.0))
    graba(g, "rotation_euler", lambda f: (deg(ladeo(f)), deg(ladeo(f) * 0.6), deg(rumbo(f))))


# El puente -------------------------------------------------------------------------------------------


def hacer_puente(parent):
    """Sillería en rebanadas con dos ojos, calzada curva con pretiles y pilar con tajamar. Las dos dovelas de la clave
    son grupos aparte: caen al río."""
    fijo = group("Puente", parent)
    sueltas = {}
    for nombre, a, b in (("Dovela 1", HUECO[0], HUECO[1]), ("Dovela 2", HUECO[1], HUECO[2])):
        sueltas[nombre] = group(nombre, parent, ((a + b) / 2, PY, 1.17))

    def sitio(x, y, z):
        """El grupo al que toca una pieza y su sitio dentro de él."""
        for nombre, a, b in (("Dovela 1", HUECO[0], HUECO[1]), ("Dovela 2", HUECO[1], HUECO[2])):
            if a < x < b:
                return sueltas[nombre], (x - (a + b) / 2, y - PY, z - 1.17)
        return fijo, (x, y, z)

    for i in range(28):  # rebanadas de 0.1
        x = -1.89 + 0.1 * i
        abajo = 0.3 if abs(x - PC) < 0.95 else S - 0.12
        for c in OJOS:
            if abs(x - c) < OJO_X:
                abajo = SALMER + OJO_Z * (1 - ((x - c) / OJO_X) ** 2) ** 0.5
        arriba = tablero(x) - 0.05
        if arriba - abajo < 0.03:
            continue
        g, p = sitio(x, PY, (abajo + arriba) / 2)
        box(g, p, (0.1, ANCHO, arriba - abajo), OCRE if i % 2 else OCRE_2, 0.006)
    for i in range(9):  # calzada y pretiles
        x = -1.69 + 0.3 * i
        giro = (0, -pendiente(x), 0)
        largo = 0.3 / cos(pendiente(x)) + 0.004
        g, p = sitio(x, PY, tablero(x) - 0.03)
        box(g, p, (largo, ANCHO + 0.06, 0.07), OCRE_3, 0.012, giro)
        for y in (-1, 1):
            g, p = sitio(x, PY + y * (ANCHO / 2 - 0.01), tablero(x) + 0.05)
            box(g, p, (largo - 0.02, 0.1, 0.11), PIEDRA, 0.022, giro)
    for c in OJOS:  # dovelas del frente; la del centro sobresale
        for i in range(7):
            t = pi * (i + 0.5) / 7
            clave = i == 3
            x, z = c + (OJO_X + 0.055) * cos(t), SALMER + (OJO_Z + 0.055) * sin(t)
            g, p = sitio(x - 0.001, PY - ANCHO / 2 - (0.03 if clave else 0.012), z + (0.03 if clave else 0))
            box(g, p, (0.17 if clave else 0.155, 0.1, 0.25 if clave else 0.15), OCRE_3 if i % 2 else PIEDRA, 0.02,
                (0, pi / 2 - t, 0))
    for y in (-1, 1):  # tajamares
        cyl(fijo, (PC, PY + y * (ANCHO / 2 + 0.01), 0.6), 0.14, 0.66, PIEDRA_2, 0.02, n=6)
        cyl(fijo, (PC, PY + y * (ANCHO / 2 + 0.01), 0.98), 0.155, 0.14, PIEDRA, 0.01, n=6, top=0.05)
    for x in (-1.86, 0.8):
        for y in (-1, 1):
            cyl(fijo, (x, PY + y * (ANCHO / 2 + 0.03), S + 0.13), 0.06, 0.28, PIEDRA, 0.012, n=20)
            ball(fijo, (x, PY + y * (ANCHO / 2 + 0.03), S + 0.32), 0.07, brass(), n=16)
    return fijo, sueltas


CAIDAS = {
    "Dovela 1": (54, 59, (-1.16, -1.78, 0.9), (14, -30, 9)),
    "Dovela 2": (54, 59, (-0.5, -1.98, 0.88), (-15, 26, -17)),
}


def anima_puente(parent, fijo, sueltas):
    tiembla(fijo, (49, 53, (0.7, 0, 0)))
    for i, (nombre, g) in enumerate(sueltas.items()):
        inicio, toca, fin, giro = CAIDAS[nombre]
        toca -= 1 - i
        casa = (HUECO[i] + HUECO[i + 1]) / 2, PY, 1.17
        vuelo = dict(valores_lanza(inicio, toca, casa, suma(fin, (0, 0, -0.1)), 0.34))

        def lugar(f, casa=casa, vuelo=vuelo, fin=fin, inicio=inicio, toca=toca, i=i):
            if f <= inicio or f > 70:
                salta = {50: 0.05, 51: 0.02, 53: 0.04 + 0.03 * i}.get(f, 0)
                return suma(casa, (0, 0, salta))
            if f <= toca:
                return vuelo[f]
            return suma(fin, (0, 0, {1: 0.05, 2: 0.07, 3: 0.02}.get(f - toca, 0)))

        def vuelco(f, giro=giro, inicio=inicio, toca=toca):
            t = 0 if f <= inicio or f > 70 else min(1, (f - inicio) / (toca - inicio))
            pasa = {1: 1.12, 2: 1.05, 3: 0.97}.get(f - toca, 1) if 0 < t else 1
            return tuple(deg(v * t * pasa) for v in giro)
        graba(g, "location", lugar)
        graba(g, "rotation_euler", vuelco)
        # Salpicadura: corona de gotas y un aro en el agua, que se abren.
        ve = group("Salpicadura a la vista", parent, (fin[0], fin[1], 0.83))
        q = group("Salpicadura", ve)
        for j in range(5):
            t = 2 * pi * j / 5
            ball(q, (0.36 * cos(t), 0.28 * sin(t), 0.2), 0.07, ESPUMA, n=14)
        ring(q, Z, 0.34, 0.024, ESPUMA)
        abre = pista((toca, 0.9), (toca + 3, 1.4))
        graba(q, "scale", lambda f, abre=abre: (abre(f), abre(f), 2 * abre(f) - 0.9))
        visible(ve, (toca, toca + 3))


# Orilla izquierda: puerta de enlace, garita y centro viejo -------------------------------------------


def hacer_arco(parent):
    """El arco de latón con basas de porcelana, clave turquesa, farol y barrera a rayas."""
    g = group("Puerta de enlace", parent, ARCO, (0, 0, deg(ARCO_G)))
    for s in (-1, 1):
        box(g, (s * 0.6, 0, 0.1), (0.36, 0.44, 0.2), PORCELANA, 0.03)
        box(g, (s * 0.6, 0, 0.82), (0.24, 0.32, 1.3), brass(), 0.03)
        box(g, (s * 0.6, -0.165, 0.82), (0.12, 0.02, 1.08), TURQUESA, 0.008)
        box(g, (s * 0.6, 0, 1.5), (0.34, 0.42, 0.1), PORCELANA, 0.025)
    ring(g, (0, 0, 1.55), 0.6, 0.12, brass(), "Vuelta", 0, pi, FRONT)
    ring(g, (0, -0.09, 1.55), 0.6, 0.045, TURQUESA, "Filete", 0, pi, FRONT)
    ring(g, (0, 0.0, 1.55), 0.735, 0.04, PORCELANA, "Cornisa", 0, pi, FRONT)
    box(g, (0, -0.03, 2.17), (0.24, 0.36, 0.34), PORCELANA, 0.03, (0, 0, 0))
    ball(g, (0, -0.21, 2.17), (0.075, 0.04, 0.075), brass(), n=20)
    cyl(g, (0, 0, 2.39), 0.09, 0.1, brass(), 0.015, n=24)
    ball(g, (0, 0, 2.47), 0.085, NIEBLA, n=20)
    farol = group("Farol encendido", g, (0, 0, 2.47))
    ball(farol, Z, 0.1, lit(co, 1.8), n=20)
    visible(farol, (21, 40), (92, 98))
    # Barrera: gira en el pilar izquierdo y descansa en una horquilla del derecho.
    box(g, (-0.6, -0.3, 0.26), (0.18, 0.18, 0.52), PORCELANA, 0.025)
    box(g, (0.6, -0.3, 0.2), (0.1, 0.12, 0.4), PORCELANA, 0.02)
    b = group("Barrera", g, (-0.6, -0.42, 0.45))
    cyl(b, Z, 0.085, 0.08, brass(), 0.012, FRONT, n=24)
    for i in range(6):
        box(b, (0.09 + 0.21 * i, 0, 0), (0.212, 0.055, 0.1), CARA if i % 2 else AMBAR, 0.01)
    box(b, (-0.14, 0, 0), (0.16, 0.09, 0.15), CARA, 0.02)
    sube = {}
    for a, z, desde, hasta in ((14, 20, 0, -80), (28, 34, -80, 0), (92, 97, 0, -80)):
        sube.update((f, v) for f, (v, _, _) in valores_gesto(a, z, (desde, 0, 0), (hasta, 0, 0), 0.06, 0.06))
    abierta = {**{f: -80 for f in range(20, 29)}, 98: -80, **sube}
    graba(b, "rotation_euler", lambda f: (0, deg(abierta.get(f, 0)), 0))
    # Reacciones del arco: una sacudida al cambiar el canto; en la garita se agacha, se estira y bota.
    talla = {24: 0.97, 25: 1.05, 26: 1.02, 27: 0.99,
             91: 0.95, 92: 0.88, 93: 1.02, 94: 1.08, 95: 1.03, 96: 1.0}

    def forma(f):
        k = talla.get(f, 1)
        return 1 + (1 - k) * 0.45, 1 + (1 - k) * 0.45, k
    graba(g, "scale", forma)
    bote = {93: 0.06, 94: 0.09, 95: 0.03}
    graba(g, "location", lambda f: suma(ARCO, (0, 0, bote.get(f, 0))))
    # Cerco de luz cuando el foco se para en él.
    halo = group("Cerco", g)
    ring(halo, (0, -0.05, 1.55), 0.86, 0.034, lit(LUZ, 1.4), "Luz", 0, pi, FRONT)
    visible(halo, (89, 98))
    return g


def hacer_garita(parent):
    """Garita de tejado turquesa con su guarda, que levanta una paleta menta al abrir."""
    g = group("Garita", parent, (-2.28, -1.15, S), (0, 0, deg(8)))
    box(g, (0, 0, 0.03), (0.54, 0.5, 0.06), PIEDRA_2, 0.015)
    box(g, (0, 0, 0.18), (0.46, 0.42, 0.28), PORCELANA, 0.02)
    box(g, (0, 0.17, 0.52), (0.46, 0.06, 0.46), PORCELANA, 0.015)
    for x in (-0.2, 0.2):
        box(g, (x, -0.18, 0.52), (0.05, 0.05, 0.44), PORCELANA, 0.012)
    box(g, (0, -0.215, 0.33), (0.5, 0.07, 0.04), brass(), 0.012)
    box(g, (0, -0.215, 0.18), (0.3, 0.02, 0.14), TURQUESA, 0.01)
    cyl(g, (0, 0, 0.86), 0.43, 0.26, TURQUESA, 0.02, (0, 0, pi / 4), n=4, top=0.06)
    ball(g, (0, 0, 1.01), 0.05, brass(), n=16)
    # El guarda, de medio cuerpo.
    p = group("Guarda", g, (0.0, 0.02, 0.32))
    cyl(p, (0, 0, 0.08), 0.12, 0.18, "#4b6b8c", 0.03, n=24, top=0.09)
    ball(p, (0, -0.02, 0.24), (0.095, 0.09, 0.1), "#e0a67c", n=20)
    cyl(p, (0, -0.02, 0.325), 0.1, 0.05, TURQUESA, 0.012, n=24)
    for s in (-1, 1):
        ball(p, (s * 0.035, -0.107, 0.245), (0.012, 0.008, 0.016), ink, n=10)
    mira = pista((1, 40.0), (11, 40.0), (14, 62.0), (23, 62.0), (26, 40.0), (40, 40.0), (41, 40.0), (43, 40.0),
                 (46, 80.0), (52, 80.0), (55, 60.0), (70, 60.0), (71, 10.0), (76, 10.0), (80, 50.0), (86, 50.0),
                 (90, 20.0), (93, 0.0), (98, 0.0))
    graba(p, "rotation_euler", lambda f: (0, 0, deg(mira(f))))
    m = group("Paleta", g, (-0.19, -0.29, 0.4))
    cyl(m, (0, 0, 0.17), 0.022, 0.36, brass(rims), 0.005, n=12)
    cyl(m, (0, 0, 0.42), 0.13, 0.04, mint, 0.012, FRONT, n=32)
    ring(m, (0, -0.02, 0.42), 0.105, 0.012, PORCELANA, rot=FRONT)
    alza = pista((1, 150.0), (13, 150.0), (17, -10.0), (18, 0.0), (28, 0.0), (32, 150.0), (91, 150.0), (94, -12.0),
                 (96, 0.0), (98, 0.0))
    graba(m, "rotation_euler", lambda f: (0, deg(alza(f)), 0))


def hacer_centro_viejo(parent):
    """Centro de datos viejo: ladrillo teja, cubierta plana, dos plantas y puerta de madera."""
    g = group("Centro viejo", parent, (-1.46, 1.62, S), (0, 0, deg(4)))
    box(g, (0, 0, 0.5), (0.86, 0.58, 1.0), TEJA, 0.02)
    box(g, (0, 0, 0.52), (0.89, 0.61, 0.05), TEJA_2, 0.012)
    box(g, (0, 0, 1.02), (0.94, 0.66, 0.08), PIEDRA, 0.018)
    box(g, (0.22, 0.08, 1.12), (0.24, 0.24, 0.14), PIEDRA_2, 0.02)
    box(g, (0.24, -0.295, 0.2), (0.2, 0.03, 0.38), MADERA, 0.012)
    for x, z in ((-0.26, 0.26), (0.0, 0.26), (-0.26, 0.76), (0.0, 0.76), (0.26, 0.76)):
        box(g, (x, -0.293, z), (0.15, 0.03, 0.22), PANTALLA, 0.01)
    box(g, (0, -0.31, 0.63), (0.72, 0.05, 0.03), MARFIL, 0.008)


# Orilla derecha: las dos salas -----------------------------------------------------------------------


def hacer_centro_nuevo(parent):
    """Centro nuevo en corte: dos salas pegadas, suelos de colores distintos y cubierta con placas solares.
    Devuelve el tabique."""
    g = group("Centro nuevo", parent)
    x0, x1 = SALA_A[0] - 0.05, SALA_B[1] + 0.05
    cx, ancho, cy, fondo = (x0 + x1) / 2, x1 - x0, (FRENTE + FONDO) / 2, FONDO - FRENTE
    box(g, (cx, cy, S + 0.005), (ancho + 0.02, fondo + 0.06, 0.05), PORCELANA, 0.015)
    for (a, b), tono in ((SALA_A, TURQUESA), (SALA_B, VIOLETA)):
        box(g, ((a + b) / 2, cy, S + 0.034), (b - a - 0.01, fondo - 0.02, 0.02), tono, 0.006)
        box(g, ((a + b) / 2, FONDO - 0.02, S + 0.98), (b - a - 0.2, 0.03, 0.42), CELESTE, 0.012)
        box(g, ((a + b) / 2, FONDO - 0.035, S + 0.98), (0.03, 0.03, 0.42), PORCELANA, 0.006)
    box(g, (cx, FONDO + 0.03, S + 0.72), (ancho, 0.07, 1.44), PORCELANA, 0.015)
    for x in (x0 + 0.02, x1 - 0.02):
        box(g, (x, cy, S + 0.14), (0.06, fondo, 0.28), PORCELANA, 0.015)
        box(g, (x, FONDO - 0.2, S + 0.72), (0.05, 0.42, 1.0), CELESTE, 0.012)
        box(g, (x, FONDO - 0.42, S + 0.7), (0.07, 0.07, 1.3), PORCELANA, 0.014)
    t = group("Tabique", g, (TABIQUE, 0, S + 0.02))
    box(t, (0, cy, 0.52), (0.09, fondo, 1.04), NIEBLA, 0.018)
    box(t, (0, FRENTE + 0.012, 0.52), (0.11, 0.05, 1.05), "#7f97a8", 0.014)
    box(t, (0, cy, 1.05), (0.12, fondo + 0.03, 0.05), "#7f97a8", 0.014)
    box(t, (-0.05, cy, 0.08), (0.02, fondo - 0.04, 0.12), "#7f97a8", 0.006)
    # Cubierta inclinada hacia la cámara, sobre la mitad de atrás.
    c = group("Cubierta", g, (cx, FONDO - 0.16, S + 1.46), (deg(24), 0, 0))
    box(c, Z, (ancho + 0.1, 0.72, 0.06), PORCELANA, 0.018)
    for i in range(4):
        px = (i - 1.5) * 0.46
        box(c, (px, -0.02, 0.045), (0.42, 0.56, 0.035), SOLAR, 0.01)
        box(c, (px, -0.02, 0.066), (0.018, 0.54, 0.008), CELESTE, 0.002)
    box(c, (0, -0.02, 0.066), (1.76, 0.018, 0.008), CELESTE, 0.002)
    return t


def hacer_servidor(parent):
    """El servidor que se mudó: cuatro bandejas con canto cian y su placa de cinco cuentas ámbar."""
    g = group("Servidor", parent, (1.38, 0.62, S + 0.04))
    box(g, (0, 0, 0.03), (0.5, 0.48, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.54), (0.48, 0.44, 1.0), PORCELANA, 0.035)
    for i in range(4):
        z = 0.17 + i * 0.15
        box(g, (0, -0.222, z), (0.4, 0.03, 0.115), CARA, 0.01)
        box(g, (0, -0.235, z + 0.045), (0.4, 0.025, 0.022), lit(co, 0.8), 0.006)
    p = group("Placa", g, (0, -0.24, 0.86))
    box(p, Z, (0.46, 0.04, 0.17), MARFIL, 0.018)
    for i in range(5):
        ball(p, (-0.16 + i * 0.08, -0.028, 0), 0.032, amber, n=16)
    return g


def hacer_puesto(parent):
    """El puesto de la otra sala: mesa, pantalla y taburete. Devuelve el grupo que salta."""
    casa = 2.33, 0.56, S + 0.04
    g = group("Puesto", parent, casa)
    box(g, (0, 0, 0.42), (0.68, 0.44, 0.05), OCRE_3, 0.016)
    for x in (-0.3, 0.3):
        box(g, (x, 0, 0.2), (0.035, 0.36, 0.4), rims, 0.01)
    box(g, (0, 0.06, 0.47), (0.2, 0.14, 0.03), PORCELANA, 0.01)
    box(g, (0, 0.08, 0.54), (0.05, 0.04, 0.14), PORCELANA, 0.01)
    box(g, (0, 0.05, 0.76), (0.64, 0.06, 0.44), PORCELANA, 0.03)
    box(g, (0, 0.016, 0.76), (0.55, 0.02, 0.35), PANTALLA, 0.01)
    for w, z in ((0.3, 0.84), (0.4, 0.76), (0.24, 0.68)):
        box(g, (0.2 - w / 2 - 0.0, 0.003, z), (w, 0.012, 0.032), NIEBLA, 0.004)
    box(g, (0, -0.13, 0.455), (0.34, 0.12, 0.02), CARA, 0.006)
    llega = group("Pantalla encendida", g, (0, -0.004, 0.76))
    box(llega, Z, (0.56, 0.02, 0.36), lit(mint, 1.0), 0.01)
    line(llega, [(-0.13, -0.02, 0.0), (-0.03, -0.02, -0.1), (0.15, -0.02, 0.1)], 0.028, PORCELANA)
    visible(llega, (35, 40))
    alto = {34: -0.03, 35: 0.2, 36: 0.32, 37: 0.17, 38: 0.0}
    graba(g, "location", lambda f: suma(casa, (0, 0, alto.get(f, 0))))
    forma = {34: 0.93, 35: 1.07, 36: 1.03, 38: 0.94}
    graba(g, "scale", lambda f: (1, 1, forma.get(f, 1)))
    tiembla(g, (64, 69, 3.5))
    return g


# Paquete, veredictos y foco --------------------------------------------------------------------------


def hacer_paquete(parent):
    """Caja cian con dos bandas de color: turquesa mientras es de la red de siempre, violeta al pasar por el arco."""
    ve = group("Paquete a la vista", parent)
    g = group("Paquete", ve)
    c = group("Mirada", g, Z, (0, 0, deg(CAMERA[2] + 12)))
    h = LADO * 0.82
    box(c, Z, (LADO, LADO * 0.9, h), CIAN, 0.035)
    for s in (-1, 1):
        box(c, (0, 0, s * (h / 2 - 0.012)), (LADO + 0.015, LADO * 0.9 + 0.015, 0.03), PORCELANA, 0.01)
    for tono, tramos in ((TURQUESA, ((1, 24), (41, 98))), (VIOLETA, ((25, 40),))):
        b = group("Canto", c)
        for s in (-1, 1):
            box(b, (s * LADO * 0.34, 0, 0), (0.1, LADO * 0.9 + 0.035, h + 0.035), tono, 0.014)
        box(b, Z, (LADO + 0.03, LADO * 0.9 + 0.03, 0.09), tono, 0.014)
        visible(b, *tramos)
    graba(g, "location", lambda f: paquete(min(f, 70))[0])
    graba(g, "rotation_euler", lambda f: paquete(min(f, 70))[1])
    aprieta = {6: 0.8, 7: 1.06, 25: 1.14, 26: 1.06, 34: 1.05, 58: 0.9}
    graba(g, "scale", lambda f: (aprieta.get(f, 1), 1, 2 - aprieta.get(f, 1)) if f < 20 or f > 40
          else (aprieta.get(f, 1),) * 3)
    visible(ve, (1, 70))
    # Tres bolas de estela mientras corre.
    for i in (1, 2, 3):
        ve = group("Estela a la vista", parent)
        e = group("Estela", ve)
        ball(e, Z, 0.1 - 0.02 * i, lit(co, 1.1), n=14)
        graba(e, "location", lambda f, i=i: suma(paquete(max(1, min(f - i, 70)))[0], (0, 0, -0.03)))
        visible(ve, (13 + i, 21), (27 + i, 33))


def hacer_choque(parent, giro):
    """Rayitas ámbar donde el paquete da contra el tabique."""
    g = group("Choque", parent, (SALA_A[1] - 0.06, -0.27, S + 0.3), (0, 0, deg(giro)))
    for a in (100, 140, 180, 220, 75):
        c, d = cos(deg(a)), sin(deg(a))
        box(g, (0.42 * c, 0, 0.42 * d + 0.06), (0.2, 0.04, 0.05), lit(amber, 1.0), 0.014, (0, -deg(a), 0))
    visible(g, (6, 8))


def hacer_aspa(parent, sitio, inicio, giro):
    """Disco coral con un aspa clara, de cara a la cámara: cae y se queda."""
    ve = group("Aspa a la vista", parent)
    g = group("Aspa", ve, sitio, (0, 0, deg(giro)))
    cyl(g, Z, 0.37, 0.08, lit(coral, 0.75), 0.025, FRONT, n=56)
    ring(g, (0, -0.04, 0), 0.33, 0.02, PORCELANA, rot=FRONT)
    for a in (45, -45):
        box(g, (0, -0.06, 0), (0.46, 0.05, 0.1), PORCELANA, 0.02, (0, deg(a), 0))
    toca = golpe(inicio, inicio + 5)
    baja = {inicio: 1.0, inicio + 1: 0.78, inicio + 2: 0.38, toca: -0.05, toca + 1: 0.06}
    graba(g, "location", lambda f: suma(sitio, (0, 0, baja.get(f, 0))))
    forma = {toca: (1.12, 1, 0.86), toca + 1: (0.96, 1, 1.05)}
    graba(g, "scale", lambda f: forma.get(f, (1, 1, 1)))
    visible(ve, (inicio, 70))


def hacer_foco(parent):
    """Foco grande de teatro sobre un pie de tres patas, con su haz de varillas y la mancha de luz en el suelo."""
    ve = group("Foco a la vista", parent)
    x, y, z = FOCO
    pie = group("Pie", ve, (x, y, S))
    for i in range(3):
        t = 2 * pi * i / 3 + 0.5
        line(pie, [(0, 0, 0.42), (0.3 * cos(t), 0.3 * sin(t), 0.03)], 0.03, CARA)
        ball(pie, (0.3 * cos(t), 0.3 * sin(t), 0.035), 0.045, brass(), n=14)
    cyl(pie, (0, 0, 0.72), 0.04, 0.9, brass(rims), 0.01, n=20)
    cyl(pie, (0, 0, 0.44), 0.075, 0.12, CARA, 0.015, n=24)

    def mira(f):
        mx, my = MANCHA(f)
        destino = mx, my, piso(mx, my) + 0.02 + APUNTA(f)
        return tuple(p - q for p, q in zip(destino, FOCO))
    c = group("Cabeza del foco", ve, FOCO)
    cyl(c, (0, 0, 0.0), 0.3, 0.5, CARA, 0.04, n=40, top=0.2)
    cyl(c, (0, 0, -0.26), 0.33, 0.08, brass(), 0.02, n=40)
    cyl(c, (0, 0, -0.3), 0.27, 0.03, lit(LUZ, 2.0), 0.008, n=40)
    cyl(c, (0, 0, 0.28), 0.13, 0.12, CARA, 0.03, n=28)
    for k in (-0.05, 0.12):
        ring(c, (0, 0, k), 0.29 - (k + 0.25) * 0.2 + 0.01, 0.014, brass(rims))
    graba(c, "rotation_euler", lambda f: apunta(mira(f)))
    haz = group("Haz", ve, FOCO)
    for i in range(6):
        t = 2 * pi * i / 6
        line(haz, [(0.25 * cos(t), 0.25 * sin(t), -0.16), (0.34 * cos(t), 0.34 * sin(t), -0.97)], 0.012, lit(LUZ, 1.3))
    graba(haz, "rotation_euler", lambda f: apunta(mira(f)))
    graba(haz, "scale", lambda f: (1, 1, hypot(*mira(f))))
    m = group("Mancha", ve)
    cyl(m, Z, 0.4, 0.016, lit(LUZ, 0.9), 0.004, n=56)
    ring(m, (0, 0, 0.006), 0.4, 0.02, lit(amber, 0.9))

    def suelo(f):
        mx, my = MANCHA(f)
        return mx, my, piso(mx, my) + (0.12 if abs(my - PY) < 0.3 and abs(mx - PC) < PL else 0.03)
    graba(m, "location", suelo)
    graba(m, "rotation_euler", lambda f: (0, -pendiente(suelo(f)[0]) if abs(suelo(f)[1] - PY) < 0.3 else 0, 0))
    visible(ve, (71, 98))


def hacer_jardin(parent):
    """Dos chopos detrás, un banco y matas bajas. Los chopos se inclinan con la crecida y cuando el arco bota."""
    for i, (x, y, alto) in enumerate(((1.1, 2.0, 1.95), (1.72, 1.78, 1.6))):
        a = group("Chopo", parent, (x, y, S))
        cyl(a, (0, 0, 0.18), 0.05, 0.4, MADERA, 0.01, n=14)
        for k, (z, r) in enumerate(((0.32, 0.25), (0.55, 0.2), (0.76, 0.13))):
            ball(a, (0, 0, alto * z + 0.12), (r, r, alto * 0.27), HOJA if (i + k) % 2 else HOJA_2, n=20)
        tiembla(a, (43, 51 + i, (4, 9, 0)), (92, 97, (2, 5, 0)))
    for x, y, r in ((2.2, -1.68, 0.17), (1.2, -2.38, 0.13), (-1.85, -1.95, 0.18), (-2.05, -1.72, 0.13)):
        ball(parent, (x, y, S + r * 0.6), (r, r, r * 0.85), HOJA_2 if r < 0.15 else HOJA, n=20)
    b = group("Banco", parent, (1.7, -1.95, S), (0, 0, deg(38)))
    box(b, (0, 0, 0.2), (0.6, 0.2, 0.045), MADERA, 0.014)
    box(b, (0, 0.11, 0.34), (0.6, 0.035, 0.14), MADERA, 0.012)
    for s in (-1, 1):
        box(b, (s * 0.22, 0.02, 0.1), (0.05, 0.2, 0.2), CARA, 0.012)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    giro = cfg.get("angle", CAMERA[2])
    rio = group("Río", parent, Z, (0, 0, deg(RIO)))
    hacer_orillas(rio)
    hacer_agua(rio)
    hacer_barca(rio)
    anima_puente(parent, *hacer_puente(parent))
    hacer_arco(parent)
    hacer_garita(parent)
    hacer_centro_viejo(parent)
    tabique = hacer_centro_nuevo(parent)
    tiembla(tabique, (6, 11, 7))
    servidor = hacer_servidor(parent)
    tiembla(servidor, (6, 11, 2.5), (63, 68, 3.5))
    hacer_puesto(parent)
    hacer_jardin(parent)
    hacer_paquete(parent)
    hacer_choque(parent, giro)
    hacer_aspa(parent, (1.36, -0.42, S + 0.92), 63, giro)
    hacer_aspa(parent, (2.32, -0.42, S + 0.92), 64, giro)
    hacer_foco(parent)
    return dict(ACCIONES)
