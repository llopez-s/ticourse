"""El impostor: dos servidores idénticos, y solo el certificado dice cuál es el de verdad.

En una tarima de madera clara, ante un telón burdeos, dos servidores altos con cara y brazos. Cada uno lleva en el pecho
un diploma enorme (el certificado) con un sello lacado. Entre los dos, una lupa grande con pie. Alrededor, candilejas,
una planta y una mesita con flores. No hay letras ni cifras.

- `comprueba`: la lupa se inclina sobre el sello de la izquierda, que se enciende en menta; después cruza hasta el de la
  derecha, que tiembla, se despega y cae al suelo. Salta un aspa coral.
- `engana`: con la lupa caída, una cápsula de acero con candado cian va directa al servidor de la derecha. Él la abre
  con su propia llave y salen las cinco cuentas ámbar. Se le cae la careta: debajo hay una cara coral con antifaz.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  comprueba  1 la lupa toma impulso y se inclina a la izquierda; el sello luce en menta (10)     reposo 12
            13 el de la izquierda da un saltito; la lupa cruza hasta el otro sello              reposo 22
            23 el sello tiembla, cae (golpea en 29) y salta el aspa coral; la lupa se aparta    reposo 33-34
  engana    35 la cápsula llega en dos saltos (39 y 43); el de la derecha se inclina hacia ella  reposo 45
            46 saca la llave, la gira (49-51), la cápsula se abre y las cuentas van a su bandeja reposo 60
            61 la careta tiembla y cae (golpea en 67); el otro servidor se aparta                reposo 69-70

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, suave, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.5, 16, 15)
ACCIONES = dict(comprueba=[1, 34], engana=[35, 70])
# La lupa pasada a cada lado y en lo alto, el saltito, el aspa pasada, la cápsula en el aire, el brazo estirado, las
# cuentas en el aire, la careta cayendo y su rebote.
EXTREMOS = [9, 15, 17, 19, 31, 37, 41, 49, 55, 65, 68]
# El aspa, ya quieta; la cara coral, a la vista.
LATE_ANCHORS = {"comprueba": 33, "engana": 69}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "bueno": (-1.2248, 0.1729, 2.91),  # lo alto del servidor de la izquierda (1-70)
    "falso": (1.1621, 0.4238, 2.91),  # lo alto del servidor de la derecha (1-70)
    "sello1": (-1.1798, -0.2547, 1.11),  # el sello bueno (1-70), en menta entre 10 y 34
    "sello2": (1.207, -0.0039, 1.11),  # el sello falso, en su sitio (1-25 y 35-70)
    "lupa": (0.0523, -0.4973, 0.8),  # la articulación de la lupa, de pie (1-34); en `engana`, caída a la izquierda
    "comprueba": (1.4321, -0.2316, 1.48),  # el aspa, donde estaba el sello falso (33-34)
    "engana": (1.206, 0.0061, 2.44),  # la cara coral con antifaz (69-70)
    "foco": (-0.0314, 0.2984, 1.45),  # entre los dos servidores
}

S = 0.35  # suelo: la tapa de la peana
T = 0.49  # suelo de la tarima
FIN = ACCIONES["engana"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 6  # giro de la escena en el mundo; la cámara queda 10 grados a su derecha

BURDEOS, BURDEOS_2 = "#6e1a33", "#8a2a45"
LACRE, LACRE_2 = "#742347", "#93406a"
MADERA, MADERA_2, MADERA_3 = "#e2c08e", "#c99f68", "#94683c"
MARFIL, TINTA = "#f7efdc", "#8a9bab"
ACERO, ACERO_2 = "#93a6b2", "#6f838f"
CIAN = "#27bfd2"
MENTA = "#18c79c"
BOMBILLA = "#ffe9b0"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Servidores: centro de cada uno, y medidas del cuerpo y de la cabeza. El origen de cada uno está en su base.
SX, SY = (-1.2, 1.2), 0.4
ANCHO, HONDO, ALTO = 1.22, 0.8, 1.5
CUELLO = 1.6  # donde gira la cabeza
HOMBRO = (0.63, -0.08, 1.2)
SELLO = (0.0, -0.5, 0.62)
CARETA = (0.0, -0.36, 0.38)  # desde el cuello
BANDEJA = (0.0, -0.68, 0.2)
# Lupa: eje del brazo, del eje al centro de la lente, y radio.
EJE, LARGO, RADIO = (0.0, -0.5, 0.8), 1.26, 0.36
IZQUIERDA, DERECHA = -71.0, 73.0
# Cápsula: radio, de dónde sale y dónde se para.
CR = 0.23
SALE, BOTA, PARA = (-1.7, -2.0, S + CR), (-0.7, -1.88, S + CR), (0.3, -0.95, T + CR)
CANDADO = (0.0, -0.28, 0.06)
AGARRE = (PARA[0] + 0.24, PARA[1] - 0.5, PARA[2] + 0.2)  # la mano, con la llave metida


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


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


def temblores(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)] como función de la pose."""
    valores = {}
    for a, b, g in tramos:
        for f, v in valores_sacude(a, b, g):
            valores[f] = valores.get(f, 0.0) + v
    return lambda f: valores.get(f, 0.0)


# La lupa: giro del brazo; 0 es vertical y los positivos van a la derecha.
BRAZO_LUPA = pista((1, 0.0), (2, 0.0), (4, 10.0), (9, IZQUIERDA - 6), (11, IZQUIERDA), (13, IZQUIERDA),
                   (15, IZQUIERDA - 7), (19, DERECHA + 6), (21, DERECHA), (26, DERECHA), (30, 6.0), (32, 14.0),
                   (34, 14.0))
# Cada servidor: (hacia delante, hacia la derecha) en grados, su salto y el giro de la cabeza (cabeceo, ladeo, vuelta).
INCLINA = (
    pista((1, (0.0, 0.0)), (12, (0.0, 0.0)), (34, (0.0, 0.0)), (61, (0.0, 0.0)), (64, (0.0, 1.0)),
          (67, (-1.0, -5.5)), (69, (-1.0, -4.5)), (70, (-1.0, -4.5))),
    pista((1, (0.0, 0.0)), (24, (0.0, 0.0)), (29, (-2.0, 3.5)), (32, (-1.5, 2.5)), (34, (-1.5, 2.5)),
          (35, (0.0, 0.0)), (38, (0.0, 1.5)), (42, (3.5, -3.0)), (44, (3.0, -2.5)), (55, (3.0, -2.5)),
          (59, (0.0, 0.0)), (61, (0.0, 0.0)), (64, (-2.0, 0.0)), (67, (4.0, 0.0)), (69, (3.0, 0.0)), (70, (3.0, 0.0))),
)
SALTO = (pista((1, 0.0), (13, 0.0), (14, 0.0), (16, 0.16), (18, 0.0), (34, 0.0), (40, 0.0), (42, 0.07), (44, 0.0)),
         pista((1, 0.0), (70, 0.0)))
CABEZA = (
    pista((1, (0, 0, 0)), (4, (0, 0, 8)), (9, (12, 0, 12)), (13, (12, 0, 12)), (16, (-10, 0, 0)), (20, (0, 0, 24)),
          (26, (0, 0, 24)), (30, (8, 0, 30)), (34, (8, 0, 30)), (35, (0, 0, 0)), (39, (10, 0, 14)), (44, (6, 0, 34)),
          (61, (6, 0, 34)), (65, (-6, 0, 40)), (69, (-4, 8, 36)), (70, (-4, 8, 36))),
    pista((1, (0, 0, 0)), (4, (0, 0, -6)), (9, (4, 0, -26)), (13, (4, 0, -26)), (20, (14, 0, -8)), (24, (14, 0, -8)),
          (28, (-8, 0, 6)), (32, (16, 0, -4)), (34, (16, 0, -4)), (35, (0, 0, 0)), (39, (10, 0, -22)),
          (44, (16, 0, -22)), (52, (16, 0, -22)), (59, (0, 0, 0)), (61, (0, 0, 0)), (63, (-8, 0, 0)), (66, (8, 0, 6)),
          (69, (4, 0, 4)), (70, (4, 0, 4))),
)
# Las manos, medidas en su servidor: x va hacia fuera del cuerpo.
CAIDA, ALEGRE, MANOS_ARRIBA = (0.76, -0.1, 0.62), (0.88, -0.3, 1.5), (0.8, -0.34, 1.72)
MANOS = {
    (0, -1): pista((1, CAIDA), (13, CAIDA), (16, ALEGRE), (20, CAIDA), (62, CAIDA), (67, MANOS_ARRIBA), (69, ALEGRE),
                   (70, ALEGRE)),
    (0, 1): pista((1, CAIDA), (13, CAIDA), (16, ALEGRE), (20, CAIDA), (62, CAIDA), (67, MANOS_ARRIBA), (69, ALEGRE),
                  (70, ALEGRE)),
    (1, -1): pista((1, CAIDA), (26, CAIDA), (30, MANOS_ARRIBA), (32, ALEGRE), (34, ALEGRE), (35, CAIDA), (39, CAIDA),
                   (43, (0.74, 0.3, 0.7)), (46, (0.74, 0.3, 0.7)), (55, CAIDA), (62, CAIDA), (67, MANOS_ARRIBA),
                   (69, ALEGRE), (70, ALEGRE)),
    (1, 1): pista((1, CAIDA), (26, CAIDA), (30, MANOS_ARRIBA), (32, ALEGRE), (34, ALEGRE), (35, CAIDA), (62, CAIDA),
                  (67, MANOS_ARRIBA), (69, ALEGRE), (70, ALEGRE)),
}
COGE = pista((45, 0.0), (49, 1.0), (54, 1.0), (59, 0.0))  # cuánto ha ido la mano de la llave a la cápsula
LLAVE = (46, 58)
SALE_CUENTA = cadena(5, 52, 1)
VUELO_CUENTA = 3


def en_server(i, p, f):
    """Un punto de un servidor (medido desde su base) en la escena."""
    a, b = INCLINA[i](f)
    y, z = gira(p[1:], a)
    c, s = cos(deg(b)), sin(deg(b))
    return SX[i] + p[0] * c + z * s, SY + y, T + SALTO[i](f) - p[0] * s + z * c


def hombro(i, lado, f):
    return en_server(i, (lado * HOMBRO[0], *HOMBRO[1:]), f)


def mano(i, lado, f):
    x, y, z = MANOS[i, lado](f)
    p = en_server(i, (lado * x, y, z), f)
    return mezcla(p, AGARRE, COGE(f)) if (i, lado) == (1, -1) else p


def hueco(i):
    """Sitio de cada cuenta en la bandeja, medido en el servidor."""
    return (i - 2) * 0.2, BANDEJA[1], BANDEJA[2] + 0.115


def cuenta(i, f):
    inicio = SALE_CUENTA[i]
    dentro, llega = (PARA[0] + (i - 2) * 0.05, PARA[1], PARA[2] + 0.05), inicio + VUELO_CUENTA
    if f <= inicio:
        return dentro
    if f >= llega:
        return en_server(1, hueco(i), f)
    return dict(valores_lanza(inicio, llega, dentro, en_server(1, hueco(i), llega), 0.5))[f]


_capsula = dict(valores_lanza(36, 39, SALE, BOTA, 0.4)) | dict(valores_lanza(39, 43, BOTA, PARA, 0.45))


def capsula(f):
    return SALE if f < 36 else _capsula.get(f, PARA)


# El sello de la derecha, medido en su servidor: (sitio, vuelco). La careta, en la escena.
def sello(f):
    if f <= 26:
        return SELLO, 0.0
    suelo, t = (0.2, -0.72, 0.05), min(1.0, (f - 26) / 3)
    x, y, _ = mezcla(SELLO, suelo, t)
    bote = {30: 0.13, 31: 0.05}.get(f, 0.0)
    return (x, y, SELLO[2] + (suelo[2] - SELLO[2]) * t * t + bote), {30: -98.0, 31: -84.0}.get(f, -88.0 * t)


CAE_CARETA = (63, 67)
CARETA_SUELO = (1.68, -1.02, T + 0.165)


def careta(f):
    a, b = CAE_CARETA
    x, y, z = CARETA
    cabeceo, _, vuelta = CABEZA[1](min(f, a))
    y, z = gira((y, z), cabeceo)
    x, y = gira((x, y), vuelta)
    puesta = en_server(1, (x, y, CUELLO + z), min(f, a))
    if f <= a:
        return puesta, (cabeceo, 0.0, vuelta)
    t = min(1.0, (f - a) / (b - a))
    x, y, _ = mezcla(puesta, CARETA_SUELO, t)
    z = puesta[2] + 0.35 * t + (CARETA_SUELO[2] - puesta[2] - 0.35) * t * t + {68: 0.14}.get(f, 0.0)
    return (x, y, z), ({68: -52.0}.get(f, cabeceo + (-70 - cabeceo) * t), 14 * t, vuelta * (1 - t))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    pecho = SY + SELLO[1] - 0.03
    escena = dict(
        bueno=(SX[0], SY - 0.1, T + 2.42),
        falso=(SX[1], SY - 0.1, T + 2.42),
        sello1=(SX[0], pecho, T + SELLO[2]),
        sello2=(SX[1], pecho, T + SELLO[2]),
        lupa=EJE,
        comprueba=(SX[1] + 0.2, -0.38, 1.48),
        engana=(SX[1], -0.12, T + CUELLO + CARETA[2] - 0.03),
        foco=(0.0, 0.3, 1.45),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_escenario(escena):
    """Tarima de tablas con canto de latón, candilejas y telón de pliegues. Devuelve el telón, colgado de su barra."""
    box(escena, (0, 0.02, S + 0.065), (4.8, 2.94, 0.13), MADERA_2, 0.02)
    for i in range(6):
        box(escena, (-2.0 + i * 0.8, 0.02, T - 0.02), (0.786, 2.92, 0.04), MADERA, 0.01)
    box(escena, (0, -1.455, T - 0.045), (4.82, 0.03, 0.035), brass(), 0.008)
    for x in (-0.6, 0.8):
        g = group("Candileja", escena, (x, -1.56, S))
        cyl(g, (0, 0, 0.02), 0.12, 0.04, brass(rims), 0.01, n=28)
        ball(g, (0, -0.01, 0.1), (0.12, 0.06, 0.11), brass(), n=24)
        ball(g, (0, 0.03, 0.12), (0.085, 0.05, 0.08), lit(BOMBILLA, 1.3), n=20)
    y, alto = 1.36, 3.42
    cyl(escena, (0, y, alto), 0.042, 4.72, brass(), 0.01, (0, pi / 2, 0), n=24)
    for s in (-1, 1):
        ball(escena, (s * 2.4, y, alto), 0.085, brass(), n=20)
    telon = group("Telón", escena, (0, y, alto))
    for i in range(14):
        color = BURDEOS if i % 2 else BURDEOS_2
        cyl(telon, (-2.145 + i * 0.33, 0.03 * (i % 2), -1.47), 0.21, 2.86, color, 0.02, n=20, top=0.18)
    for i in range(6):  # bambalina
        x = -1.9 + i * 0.76
        ball(telon, (x, -0.12, -0.08), (0.42, 0.1, 0.23), BURDEOS_2, n=28)
        ring(telon, (x, -0.16, 0.0), 0.36, 0.018, brass(), a0=pi * 1.12, a1=pi * 1.88, rot=FRONT)
    for s in (-1, 1):  # paños recogidos a los lados
        cyl(telon, (s * 2.16, -0.2, -0.75), 0.2, 1.35, BURDEOS, 0.03, (0, deg(6 * s), 0), n=24, top=0.26)
        cyl(telon, (s * 2.2, -0.2, -2.05), 0.3, 1.5, BURDEOS, 0.03, n=24, top=0.15)
        ring(telon, (s * 2.19, -0.2, -1.36), 0.18, 0.032, brass())
        ball(telon, (s * 2.08, -0.38, -1.5), (0.045, 0.045, 0.1), brass(), n=14)
    return telon


def hacer_sello(par):
    """Sello lacado con anillo de latón y gotas en el borde; el origen es su centro y mira a -y."""
    cyl(par, Z, 0.17, 0.05, LACRE, 0.016, FRONT, n=40)
    for i in range(7):
        a = deg(i * 360 / 7)
        ball(par, (0.15 * cos(a), 0, 0.15 * sin(a)), (0.062, 0.026, 0.062), LACRE, n=14)
    cyl(par, (0, -0.026, 0), 0.115, 0.014, LACRE_2, 0.005, FRONT, n=32)
    ring(par, (0, -0.032, 0), 0.115, 0.013, brass(), rot=FRONT)
    ball(par, (0, -0.032, 0), (0.05, 0.02, 0.05), brass(), n=18)


def hacer_careta(par):
    """La careta de porcelana: ojos tranquilos, mejillas, sonrisa y canto de latón. El origen es su centro."""
    ball(par, Z, (0.5, 0.12, 0.34), PORCELANA, n=40)
    canto = group("Canto", par, (0, 0.012, 0), Z, (0.5, 1, 0.34))
    ring(canto, Z, 1.0, 0.045, brass(), rot=FRONT)
    for s in (-1, 1):
        ball(par, (s * 0.18, -0.108, 0.06), (0.052, 0.025, 0.08), ink, n=20)
        ball(par, (s * 0.31, -0.08, -0.07), (0.06, 0.018, 0.04), NIEBLA, n=16)
    line(par, [(-0.12, -0.112, -0.09), (-0.06, -0.12, -0.135), (0.06, -0.12, -0.135), (0.12, -0.112, -0.09)], 0.017,
         ink, soft=True)


def hacer_diploma(c):
    """El certificado: marco de latón, papel marfil, orla, renglones abstractos y dos cintas bajo el sello."""
    g = group("Diploma", c, (0, -HONDO / 2 - 0.015, 0.9))
    box(g, Z, (1.04, 0.05, 1.12), brass(), 0.018)
    box(g, (0, -0.022, 0), (0.94, 0.03, 1.02), MARFIL, 0.008)
    box(g, (0, -0.035, 0), (0.86, 0.01, 0.94), CELESTE, 0.004)
    box(g, (0, -0.037, 0), (0.83, 0.012, 0.91), MARFIL, 0.004)
    box(g, (0, -0.044, 0.33), (0.52, 0.014, 0.075), CARA, 0.005)
    for z, w in ((0.2, 0.66), (0.12, 0.58), (0.04, 0.64)):
        box(g, (0, -0.043, z), (w, 0.012, 0.03), TINTA, 0.004)
    cyl(g, (0, -0.041, SELLO[2] - 0.9), 0.15, 0.012, NIEBLA, 0.004, FRONT, n=32)
    for s in (-1, 1):
        box(g, (s * 0.075, -0.05, -0.43), (0.075, 0.014, 0.22), LACRE_2, 0.004, (0, deg(-14 * s), 0))


def hacer_servidor(escena, i):
    """Un servidor: torre de porcelana con diploma, rejillas, ranura, cabeza y brazos. Los dos son iguales.
    Devuelve el cuerpo y la cabeza."""
    c = group("Servidor", escena, (SX[i], SY, T))
    graba(c, "location", lambda f: (SX[i], SY, T + SALTO[i](f)))
    graba(c, "rotation_euler", lambda f: (*(deg(v) for v in INCLINA[i](f)), 0))
    box(c, (0, 0, 0.05), (ANCHO - 0.08, HONDO - 0.06, 0.1), CARA, 0.02)
    box(c, (0, 0, 0.07 + ALTO / 2 - 0.02), (ANCHO, HONDO, ALTO - 0.03), PORCELANA, 0.07)
    box(c, (0, 0, ALTO + 0.05), (ANCHO - 0.1, HONDO - 0.08, 0.07), CELESTE, 0.025)
    box(c, (0, -HONDO / 2, BANDEJA[2]), (1.12, 0.03, 0.12), CARA, 0.01)
    for s in (-1, 1):  # rejillas a los lados, hombros
        for k in range(3):
            box(c, (s * ANCHO / 2, 0.08, 0.42 + k * 0.16), (0.03, 0.5, 0.07), CARA, 0.012)
        ball(c, (s * HOMBRO[0], *HOMBRO[1:]), 0.11, brass(rims), n=20)
    hacer_diploma(c)
    cyl(c, (0, 0, CUELLO), 0.2, 0.12, brass(rims), 0.02, n=32)
    n = group("Cabeza", c, (0, 0, CUELLO))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA[i](f)))
    box(n, (0, 0, 0.38), (1.14, 0.7, 0.68), PORCELANA, 0.08)
    box(n, (0, -0.345, 0.38), (1.02, 0.03, 0.57), CARA, 0.012)
    box(n, (0, 0, 0.735), (0.98, 0.56, 0.05), CELESTE, 0.02)
    for s in (-1, 1):
        cyl(n, (s * 0.585, 0, 0.38), 0.13, 0.06, CELESTE, 0.018, (0, pi / 2, 0), n=28)
    cyl(n, (0, 0, 0.8), 0.022, 0.12, brass(rims), 0.004, n=14)
    ball(n, (0, 0, 0.88), 0.06, lit(CELESTE, 0.8), n=18)
    return c, n


def hacer_brazo(escena, i, lado):
    """Brazo telescópico que va del hombro a la mano. Devuelve la mano."""
    b = group("Brazo", escena)
    cyl(b, (0, 0, -0.5), 0.042, 1.0, ACERO, 0.004, n=16)

    def tramo(f):
        return tuple(q - p for p, q in zip(hombro(i, lado, f), mano(i, lado, f)))
    graba(b, "location", lambda f: hombro(i, lado, f))
    graba(b, "rotation_euler", lambda f: apunta(tramo(f)))
    graba(b, "scale", lambda f: (1, 1, hypot(*tramo(f))))
    m = group("Mano", escena)
    ball(m, Z, 0.092, PORCELANA, n=20)
    graba(m, "location", lambda f: mano(i, lado, f))
    return m


def hacer_lupa(par):
    """Lupa con pie; el origen está en el centro de la base. Devuelve el brazo, que gira en lo alto del pie."""
    cyl(par, (0, 0, 0.035), 0.3, 0.07, CARA, 0.02, n=48)
    ring(par, (0, 0, 0.072), 0.25, 0.012, brass())
    alto = EJE[2] - T
    cyl(par, (0, 0, alto / 2), 0.06, alto, brass(), 0.012, n=24, top=0.045)
    cyl(par, (0, 0, alto), 0.09, 0.16, brass(rims), 0.02, FRONT, n=28)
    a = group("Brazo de la lupa", par, (0, 0, alto))
    cyl(a, (0, 0, 0.4), 0.06, 0.62, MADERA_3, 0.024, n=28)
    for z in (0.1, 0.71):
        cyl(a, (0, 0, z), 0.07, 0.06, brass(), 0.012, n=28)
    cyl(a, (0, 0, (0.72 + LARGO - RADIO) / 2), 0.036, LARGO - RADIO - 0.7, brass(), 0.008, n=20)
    aro = group("Lente", a, (0, 0, LARGO))
    ring(aro, Z, RADIO, 0.05, brass(), rot=FRONT)
    # Sin vidrio, para que se vea el sello: solo un brillo.
    ring(aro, (0, -0.02, 0), RADIO - 0.1, 0.016, PORCELANA, a0=deg(105), a1=deg(165), rot=FRONT)
    return a


def hacer_capsula(par):
    """Cápsula de acero lisa, tumbada en x, con el candado cian delante. Devuelve las mitades, el candado y su arco."""
    mitades = []
    for s in (-1, 1):
        m = group("Mitad", par)
        cyl(m, (s * 0.15, 0, 0), CR, 0.3, brass(ACERO), 0.012, (0, pi / 2, 0), n=40)
        ball(m, (s * 0.3, 0, 0), (0.15, CR - 0.004, CR - 0.004), brass(ACERO), n=32)
        cyl(m, (s * 0.02, 0, 0), CR + 0.012, 0.04, brass(ACERO_2), 0.01, (0, pi / 2, 0), n=40)
        cyl(m, (s * 0.002, 0, 0), CR - 0.03, 0.01, ink, 0.002, (0, pi / 2, 0), n=32)
        mitades.append(m)
    k = group("Candado", par, CANDADO)
    box(k, Z, (0.24, 0.1, 0.19), CIAN, 0.03)
    cyl(k, (0, -0.052, 0.01), 0.03, 0.014, CARA, 0.004, FRONT, n=18)
    box(k, (0, -0.054, -0.03), (0.02, 0.014, 0.05), CARA, 0.004)
    arco = group("Arco", k, (0.07, 0, 0.09))
    ring(arco, (-0.07, 0, 0.03), 0.07, 0.022, brass(rims), a0=0, a1=pi, rot=FRONT)
    for x in (0, -0.14):
        cyl(arco, (x, 0, 0.005), 0.022, 0.06, brass(rims), 0.004, n=14)
    return mitades, k, arco


def hacer_llave(m):
    """La llave en la mano, apuntando al candado. Devuelve la parte que gira sobre su eje."""
    d = tuple(p + c - q for p, c, q in zip(PARA, CANDADO, AGARRE))
    g = group("Llave a la vista", m)
    eje = group("Dirección", g, Z, apunta(d))
    v = group("Llave", eje)
    ring(v, (0, 0, -0.07), 0.085, 0.024, brass(), rot=FRONT)
    cyl(v, (0, 0, -0.23), 0.02, 0.2, brass(), 0.004, n=16)
    for z, w in ((-0.27, 0.07), (-0.315, 0.09)):
        box(v, (w / 2, 0, z), (w, 0.022, 0.028), brass(), 0.005)
    return g, v


def hacer_cara_falsa(n):
    """Lo que hay bajo la careta: cara coral con antifaz oscuro, ojos rasgados y sonrisa torcida."""
    g = group("Cara falsa", n, CARETA)
    ball(g, (0, 0.01, 0), (0.47, 0.1, 0.3), lit(coral, 0.7), n=40)
    for s in (-1, 1):  # antifaz
        ball(g, (s * 0.17, -0.04, 0.07), (0.21, 0.075, 0.115), ink, n=28)
        box(g, (s * 0.38, -0.03, 0.1), (0.2, 0.04, 0.06), ink, 0.015, (0, deg(-16 * s), deg(18 * s)))
        ball(g, (s * 0.17, -0.105, 0.065), (0.082, 0.02, 0.042), PORCELANA, n=20)
        ball(g, (s * 0.17 - 0.02, -0.122, 0.06), (0.028, 0.012, 0.034), ink, n=14)
        box(g, (s * 0.17, -0.112, 0.118), (0.2, 0.03, 0.03), ink, 0.008, (0, deg(16 * s), 0))
    line(g, [(-0.16, -0.085, -0.1), (-0.05, -0.098, -0.15), (0.08, -0.098, -0.14), (0.19, -0.082, -0.06)], 0.02, ink,
         soft=True)
    return g


def hacer_contexto(escena):
    """Planta y mesita con flores, detrás de los servidores. Devuelve lo que se mece."""
    m = group("Planta", escena, (-2.12, 0.78, T))
    cyl(m, (0, 0, 0.18), 0.15, 0.36, CELESTE, 0.03, top=0.2)
    ring(m, (0, 0, 0.3), 0.19, 0.013, brass())
    mata = group("Mata", m, (0, 0, 0.36))
    for i, (giro, incl, tallo) in enumerate(((180, 6, 1.0), (120, 14, 0.8), (240, 15, 0.7), (60, 12, 0.9),
                                             (200, 24, 0.5))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, tallo * 0.45), 0.014, tallo * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, tallo), (0.035, 0.1, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    p = group("Mesita", escena, (2.12, 0.78, T))
    cyl(p, (0, 0, 0.02), 0.17, 0.04, MADERA_3, 0.012, n=32)
    cyl(p, (0, 0, 0.34), 0.035, 0.64, MADERA_3, 0.01, n=18, top=0.05)
    cyl(p, (0, 0, 0.68), 0.22, 0.05, MADERA_2, 0.016, n=40)
    cyl(p, (0, 0, 0.82), 0.07, 0.24, PORCELANA, 0.02, n=24, top=0.1)
    ramo = group("Ramo", p, (0, 0, 0.92))
    for giro, incl, alto, color in ((0, 4, 0.5, MARFIL), (80, 20, 0.42, BOMBILLA), (200, 18, 0.4, MARFIL),
                                    (300, 22, 0.44, BOMBILLA)):
        r = group("Flor", ramo, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto / 2), 0.011, alto, HOJA, 0.002, n=10)
        ball(r, (0, 0, alto), (0.085, 0.085, 0.06), color, n=16)
    return mata, ramo


# Montaje ---------------------------------------------------------------------------------------------


def anima_sellos(cuerpos):
    # El bueno se enciende: una pieza menta encima, con su visto y un halo.
    fijo = group("Sello bueno", cuerpos[0], SELLO)
    hacer_sello(fijo)
    luz = group("Sello encendido", cuerpos[0], (SELLO[0], SELLO[1] - 0.03, SELLO[2]))
    cyl(luz, Z, 0.2, 0.06, lit(MENTA, 1.1), 0.018, FRONT, n=40)
    ring(luz, Z, 0.265, 0.02, lit(mint, 1.3), rot=FRONT)
    line(luz, [(-0.09, -0.04, 0.0), (-0.025, -0.04, -0.075), (0.105, -0.04, 0.08)], 0.026, PORCELANA)
    visible(luz, (10, ACCIONES["comprueba"][1]))
    # El falso tiembla, se despega y cae.
    malo = group("Sello falso", cuerpos[1], SELLO)
    hacer_sello(malo)
    fin = ACCIONES["comprueba"][1]
    suelta = temblores((22, 26, 16))
    graba(malo, "location", lambda f: sello(f if f <= fin else 1)[0])
    graba(malo, "rotation_euler", lambda f: (deg(sello(f if f <= fin else 1)[1]), deg(suelta(f)), 0))


def anima_aspa(escena, giro):
    g = group("Aspa", escena, Z, (0, 0, deg(giro)))
    for a in (45, -45):
        box(g, (0, 0.012 if a > 0 else 0, 0), (0.78, 0.09, 0.19), lit(coral, 1.0), 0.03, (0, deg(a), 0))
    cyl(g, (0, 0.06, 0), 0.47, 0.05, PORCELANA, 0.016, FRONT, n=48)
    ring(g, (0, 0.04, 0), 0.46, 0.022, lit(coral, 1.0), rot=FRONT)
    crece = pista((28, HIDE), (31, 1.2), (32, 0.95), (33, 1.0), (34, 1.0))
    sale = pista((28, 1.1), (31, 1.34), (33, 1.28))
    graba(g, "scale", lambda f: (crece(f),) * 3 if 29 <= f <= 34 else (HIDE,) * 3)
    graba(g, "location", lambda f: (SX[1], -0.36, sale(f)))


def anima_lupa(escena):
    # En `engana` está caída a un lado: se apoya en el canto de la base y en el del aro.
    sitio = group("Lupa", escena)
    pie = group("Pie", sitio)
    brazo = hacer_lupa(pie)
    fin = ACCIONES["comprueba"][1]
    graba(sitio, "location", lambda f: (EJE[0], EJE[1], T) if f <= fin else (-0.42, -1.12, T + 0.3))
    graba(sitio, "rotation_euler", lambda f: Z if f <= fin else (deg(-62), 0, 0))
    graba(pie, "rotation_euler", lambda f: Z if f <= fin else (0, deg(-97.7), 0))
    graba(brazo, "rotation_euler", lambda f: (0, deg(BRAZO_LUPA(f) if f <= fin else 0), 0))


def anima_capsula(escena):
    ve = group("Cápsula a la vista", escena)
    g = group("Cápsula", ve)
    mitades, candado, arco = hacer_capsula(g)
    graba(g, "location", capsula)
    ladeo = pista((35, 0.0), (36, 0.0), (37, -14.0), (39, 8.0), (41, -16.0), (43, 0.0))
    graba(g, "rotation_euler", lambda f: (0, deg(ladeo(f)), 0))
    aplasta = pista((35, 1.0), (38, 1.0), (39, 0.88), (40, 1.0), (42, 1.0), (43, 0.84), (44, 1.0))
    graba(g, "scale", lambda f: (1.5 - aplasta(f) / 2, 1.5 - aplasta(f) / 2, aplasta(f)))
    visible(ve, tuple(ACCIONES["engana"]))
    # Se abre: las mitades se separan y el candado cae delante, con el arco suelto.
    abre = pista((50, 0.0), (53, 0.25), (55, 0.22))
    for s, m in zip((-1, 1), mitades):
        graba(m, "location", lambda f, s=s: ((1.25 if s > 0 else -0.5) * abre(f), 0, 0))
        graba(m, "rotation_euler", lambda f, s=s: (0, 0, deg(-s * 70 * abre(f))))
    suelto = pista((50, 0.0), (51, 0.0), (54, 1.0))
    cae = (-0.08, -0.36, 0.055 - CR)
    graba(candado, "location", lambda f: (*mezcla(CANDADO, cae, suelto(f))[:2],
                                          CANDADO[2] + (cae[2] - CANDADO[2]) * suelto(f) ** 2))
    graba(candado, "rotation_euler", lambda f: (deg(-82 * suelto(f)), 0, deg(20 * suelto(f))))
    salta = pista((50, 0.0), (52, 62.0), (54, 50.0))
    graba(arco, "rotation_euler", lambda f: (0, deg(salta(f)), 0))
    # Las cinco cuentas van en cadena a la bandeja.
    for i, inicio in enumerate(SALE_CUENTA):
        v = group("Cuenta a la vista", escena)
        b = group("Cuenta", v)
        ball(b, Z, 0.1, lit(amber, 0.6), n=24)
        graba(b, "location", lambda f, i=i: cuenta(i, f))
        visible(v, (inicio, FIN))


def anima_bandeja(cuerpo):
    """La tira marfil con cinco huecos que el servidor falso saca de su ranura."""
    b = group("Bandeja", cuerpo, BANDEJA)
    box(b, Z, (1.06, 0.5, 0.045), MARFIL, 0.014)
    box(b, (0, -0.25, 0), (1.08, 0.03, 0.06), brass(), 0.01)
    for i in range(5):
        cyl(b, (hueco(i)[0], 0, 0.022), 0.085, 0.01, CARA, 0.003, n=24)
    dentro = (0.0, -0.12, BANDEJA[2])
    sale = pista((46, 0.0), (47, 0.0), (51, 1.06), (53, 1.0))
    graba(b, "location", lambda f: mezcla(dentro, BANDEJA, sale(f)))
    visible(b, (47, FIN))


def anima_caretas(escena, cabezas):
    hacer_careta(group("Careta", cabezas[0], CARETA))
    falsa = group("Careta falsa", escena)
    hacer_careta(falsa)
    tiembla = pista((61, 0.0), (62, 7.0), (63, -9.0), (67, 0.0))
    graba(falsa, "location", lambda f: careta(f)[0])
    graba(falsa, "rotation_euler", lambda f: suma((deg(v) for v in careta(f)[1]), (0, deg(tiembla(f)), 0)))
    visible(hacer_cara_falsa(cabezas[1]), (CAE_CARETA[0] + 1, FIN))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    telon = hacer_escenario(escena)
    vecinos = hacer_contexto(escena)
    cuerpos, cabezas = zip(*(hacer_servidor(escena, i) for i in (0, 1)))
    manos = {(i, s): hacer_brazo(escena, i, s) for i in (0, 1) for s in (-1, 1)}
    llave, vuelta = hacer_llave(manos[1, -1])
    visible(llave, LLAVE)
    abre = pista((48, 0.0), (49, 0.0), (51, 100.0), (55, 90.0))
    graba(vuelta, "rotation_euler", lambda f: (0, 0, deg(abre(f))))
    anima_sellos(cuerpos)
    anima_aspa(escena, giro)
    anima_lupa(escena)
    anima_capsula(escena)
    anima_bandeja(cuerpos[1])
    anima_caretas(escena, cabezas)
    # El telón, la planta y las flores acusan cada golpe.
    ondea = temblores((7, 11, 1.2), (28, 33, 1.6), (39, 44, 1.2), (64, 69, 1.8))
    graba(telon, "rotation_euler", lambda f: (deg(ondea(f)), 0, 0))
    for ob, fuerza in zip(vecinos, (3.0, -4.0)):
        graba(ob, "rotation_euler", lambda f, k=fuerza: (deg(ondea(f)), deg(k * ondea(f)), 0))
    return dict(ACCIONES)
