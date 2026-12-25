"""La carpeta y su lector: un permiso depende del grupo, no del cajón (la OU) en que está la cuenta.

Una carpeta gigante color teja, de pie en un zócalo, con hojas marfil, cierre de latón y un lector de insignias en la
banda fija del frente. A la derecha y algo detrás, otra más pequeña, azul petróleo, que es su imagen en el espejo. La
administrativa, con rebeca menta y moño gris, prueba lo que lleva en la mano. Alrededor, una alfombra, una mesita con
una taza y papeles, y una planta. No hay letras: los papeles llevan renglones.

- `prueba`: acerca al lector un tarjetero de cajón, de latón. Parpadea en coral, el cierre hace amago y rebota, y ella
  se encoge de hombros.
- `grupo`: acerca una insignia redonda con tres cabezas. Luz menta, salta el cierre y la carpeta se abre de par en par.
- `conserva`: con esa misma insignia vuelve a abrir la teja; se gira, la prueba en la azul y esa sigue cerrada, coral.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  prueba   1 entra andando con el tarjetero en la mano y se para junto al lector                  reposo 10-11
          12 lo pega al lector (16): parpadeo coral, el cierre se levanta un poco y rebota         reposo 23-24
          25 se aparta, se vuelve hacia la cámara y se encoge de hombros                           reposo 31-34
  grupo   35 pega la insignia al lector (40): luz menta                                            reposo 42-43
          44 salta el cierre y la tapa se abre entera; ella se hace a un lado                      reposo 55-56
          57 las hojas se despliegan y asoman; ella recoge la insignia y la enseña                 reposo 65-68
  conserva 69 la pega otra vez (74): menta; cierre, tapa y hojas se abren                          reposo 85-86
          87 se gira hacia la azul y le pega la misma insignia (93): coral                         reposo 94-95
          96 el cierre azul hace amago y rebota; parpadea, y ella niega con la cabeza              reposo 101-104

La escena está girada como la cámara: en ella, x va hacia la derecha de la pantalla e y, hacia el fondo.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, lit, mint, rims, ring

CAMERA = (6.4, 1.3, -26, 16)
ACCIONES = dict(prueba=[1, 34], grupo=[35, 68], conserva=[69, 104])
# Media zancada, hombros arriba, cierre en lo alto, tapa pasada, hojas, giro con la insignia y sacudida de la azul.
EXTREMOS = [5, 29, 46, 51, 52, 62, 81, 82, 90, 97]
# Aparecen tarde: el tarjetero en la mano, las hojas desplegadas, la insignia enseñada y la azul en coral.
LATE_ANCHORS = {"prueba": 23, "grupo": 65, "insignia": 65, "conserva": 100}
# Poses quietas en las que el montaje puede detenerse.
REPOSOS = [(10, 11), (23, 24), (31, 34), (42, 43), (55, 56), (65, 68), (85, 86), (94, 95), (101, 104)]

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "lector": (0.2644, 0.7238, 1.692),  # centro del lector teja (siempre)
    "lector2": (1.6214, 0.5045, 1.2708),  # centro del lector azul (siempre)
    "cierre": (0.0571, 0.7444, 0.864),  # eje del cierre teja, que no se mueve (siempre)
    "insignia": (0.7444, -0.4502, 1.3225),  # la insignia enseñada en la mano (65-68)
    "prueba": (0.2716, 0.7576, 2.2152),  # piloto del lector teja, en coral (22-34)
    "grupo": (-0.7356, 1.2186, 1.945),  # las hojas desplegadas (65-68 y 85-104)
    "conserva": (1.7198, 0.4083, 0.7236),  # el cierre azul, que no cede (100-104)
    "foco": (-0.9522, 1.0295, 1.3125),  # frente de la carpeta teja (siempre)
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["conserva"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # giro de la escena

TEJA, TEJA_2, TEJA_3 = "#9a4526", "#b0593a", "#6b2c18"
PETROLEO, PETROLEO_2, PETROLEO_3 = "#1c5a6e", "#2b7389", "#113c4b"
MARFIL, CREMA, RENGLON = "#f6ecd2", "#e6d9ba", "#9fb4bf"
REBECA, REBECA_2, FALDA = "#5cc4a8", "#3f9d86", "#38475f"
PIEL, MONO = "#e0a67c", "#c9ccd2"
TERRACOTA, HOJA, HOJA_2 = "#c98f62", "#3f8f78", "#57ab8b"
MADERA, MADERA_2 = "#a8764a", "#7c5232"

# Cada carpeta: centro en la escena, giro, tamaño, lado de la banda del lector (1, derecha) y sus tres tonos.
ZOCALO = 0.1
ROJA = dict(sitio=(-1.0, 0.94), giro=14, talla=1.15, m=1, tonos=(TEJA, TEJA_2, TEJA_3))
AZUL = dict(sitio=(1.84, 1.3), giro=-12, talla=0.76, m=-1, tonos=(PETROLEO, PETROLEO_2, PETROLEO_3))
# Medidas de una carpeta, desde el centro de su base: el frente mira a -y y la banda fija empieza en BANDA.
ANCHO, FONDO, ALTO, FRENTE = 2.2, 0.5, 1.9, 1.66
BANDA = 0.4
LECTOR = (0.74, -0.29, 1.08)
CIERRE = (0.56, -0.31, 0.36)
BRAZO_CIERRE = 0.38
TAPA_ABRE, CIERRE_ABRE = -118.0, 150.0
HOJAS = ((-0.15, 86.0), (-0.12, 46.0))  # fondo y giro de las dos hojas que se despliegan
SUBE_HOJA = 0.27
ESCALA = 1.25
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def de_accion(por, f):
    """De tres cosas, la que toca en la acción de la pose `f`."""
    return por[sum(f > fin for _, fin in ACCIONES.values())]


def por_accion(*por):
    """Una función por acción: en los cortes, el valor salta."""
    return lambda f: de_accion(por, f)(f)


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def en_carpeta(k, p):
    """Un punto de una carpeta (desde el centro de su base, sin escalar) en la escena."""
    x, y = gira((p[0] * k["m"] * k["talla"], p[1] * k["talla"]), k["giro"])
    return k["sitio"][0] + x, k["sitio"][1] + y, S + ZOCALO + p[2] * k["talla"]


def amago(f0):
    """El cierre intenta levantarse, no cede y rebota."""
    return pista((f0, 0.0), (f0 + 2, 26.0), (f0 + 3, 0.0), (f0 + 4, 9.0), (f0 + 5, 0.0))


def quieta(_):
    return 0.0


# Giros en grados: cierre y tapa de la carpeta teja, y cierre de la azul. La tapa cerrada solo tira hacia fuera.
cierre = por_accion(amago(17), curva(44, 51, 0.0, CIERRE_ABRE), curva(75, 81, 0.0, CIERRE_ABRE))
tapa = por_accion(lambda f: -amago(17)(f) / 9, curva(46, 55, 0.0, TAPA_ABRE, previo=0, pasa=0.05),
                  curva(76, 84, 0.0, TAPA_ABRE, previo=0, pasa=0.05))
cierre_azul = por_accion(quieta, quieta, amago(95))
# Cuánto se han desplegado las hojas, de 0 a 1: la de fuera va un poco por delante.
despliega = [por_accion(quieta, curva(57 + i, 64 + i, 0.0, 1.0, previo=0, pasa=0.09),
                        curva(78 + i, 84 + i, 0.0, 1.0, previo=0, pasa=0.09)) for i in range(2)]


# La administrativa -----------------------------------------------------------------------------------
# Todo se calcula pose a pose. Las manos van a un punto del cuerpo («c», sin escalar) o llevan el centro de lo que
# sostienen a un punto de la escena («i»); el brazo apunta hacia la mano y se estira lo justo para tocarla.

JUNTO, APARTE, ENTRE = (0.6, 0.52), (0.76, 0.32), (0.68, 0.5)
CUERPO = por_accion(pista((1, (1.75, 0.0)), (9, JUNTO), (24, JUNTO), (28, APARTE)),
                    pista((35, JUNTO), (46, JUNTO), (51, (0.74, 0.44))),
                    pista((69, JUNTO), (86, JUNTO), (92, ENTRE)))
RUMBO = por_accion(pista((1, -108), (6, -100), (9, -65), (24, -65), (28, -14)),
                   pista((35, -65), (56, -65), (62, -24)),
                   pista((69, -65), (86, -65), (92, 58)))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = por_accion(
    pista((1, (4, 0, 0)), (11, (4, 0, 0)), (13, (-8, 0, -8)), (16, (10, 0, -12)), (24, (10, 0, -12)),
          (27, (-6, 0, 0)), (29, (2, 18, 0)), (31, (0, 13, 0))),
    pista((35, (4, 0, 0)), (37, (-8, 0, -8)), (40, (8, 0, -12)), (43, (8, 0, -12)), (48, (-10, 0, 6)),
          (54, (-4, 0, 10)), (56, (-4, 0, 10)), (60, (12, 0, 0)), (63, (-6, 0, 0)), (65, (0, 6, 0))),
    pista((69, (4, 0, 0)), (74, (8, 0, -12)), (80, (-8, 0, 0)), (84, (0, 0, 0)), (86, (0, 0, 0)), (89, (8, 0, 0)),
          (93, (8, 0, 8)), (95, (8, 0, 8)), (97, (6, 0, 32)), (99, (6, 0, -22)), (101, (4, 8, -8))))
ANDA = ((1, 9), (24, 28), (46, 51), (86, 92))
SUBE = pista((1, 0.0), (26, 0.0), (29, 0.05), (31, 0.0), (47, 0.0), (49, 0.09), (51, 0.0))


def pegada(k, dx=0.0, dz=0.0):
    """Centro de lo que lleva en la mano cuando toca el lector de una carpeta."""
    return en_carpeta(k, (LECTOR[0] + dx, -0.385, LECTOR[2] + dz))


BAJA = (-0.3, -0.1, 0.47)
LLEVA = (0.16, -0.42, 0.84)
# Su mano izquierda (1) lleva el tarjetero o la insignia; la derecha (-1) acompaña. En la azul, que es menor, la
# insignia queda algo baja y a un lado, para que se vea la luz del lector.
MANOS = {
    1: (
        ((1, "c", LLEVA), (9, "c", LLEVA), (11, "c", LLEVA), (13, "c", (0.22, -0.32, 0.78)), (16, "i", pegada(ROJA)),
         (24, "i", pegada(ROJA)), (27, "c", (0.4, -0.3, 0.66)), (29, "c", (0.52, -0.24, 0.92)),
         (31, "c", (0.52, -0.24, 0.84))),
        ((35, "c", LLEVA), (37, "c", (0.22, -0.32, 0.78)), (40, "i", pegada(ROJA)), (56, "i", pegada(ROJA)),
         (62, "c", (0.34, -0.32, 0.64)), (65, "c", (0.34, -0.32, 0.56))),
        ((69, "c", LLEVA), (71, "c", (0.22, -0.32, 0.78)), (74, "i", pegada(ROJA)), (86, "i", pegada(ROJA)),
         (89, "c", (0.1, -0.44, 0.84)), (93, "i", pegada(AZUL, 0.1, -0.12)))),
    -1: (
        ((1, "c", BAJA), (26, "c", BAJA), (29, "c", (-0.52, -0.24, 0.92)), (31, "c", (-0.52, -0.24, 0.84))),
        ((35, "c", BAJA), (45, "c", BAJA), (50, "c", (-0.42, -0.26, 1.08)), (54, "c", (-0.4, -0.28, 0.8)),
         (56, "c", (-0.4, -0.28, 0.8)), (62, "c", BAJA)),
        ((69, "c", BAJA), (77, "c", BAJA), (81, "c", (-0.4, -0.28, 0.8)), (86, "c", (-0.4, -0.28, 0.8)),
         (91, "c", BAJA), (96, "c", BAJA), (99, "c", (-0.44, -0.24, 0.72)), (101, "c", (-0.42, -0.2, 0.62)))),
}
# Lo que lleva mira a la cámara (0) o se pone paralelo al lector. El borde por el que lo coge, en grados desde abajo.
CARA_ITEM = por_accion(pista((1, 0), (13, 0), (16, ROJA["giro"]), (24, ROJA["giro"]), (28, 0)),
                       pista((35, 0), (37, 0), (40, ROJA["giro"]), (56, ROJA["giro"]), (61, 0)),
                       pista((69, 0), (71, 0), (74, ROJA["giro"]), (86, ROJA["giro"]), (90, 0), (93, AZUL["giro"])))
COGE = por_accion(pista((1, 50), (24, 50), (29, 0)), pista((35, 50), (56, 50), (62, 20)),
                  pista((69, 50), (86, 50), (92, -45)))
RADIO = 0.27  # de la insignia
PLACA = (0.64, 0.38)


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 25 * sin(t) * junta, 0.045 * abs(cos(t)) * junta
    return 0.0, 0.0


def altura(f):
    return S + SUBE(f) + marcha(f)[1]


def al_cuerpo(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] - x, p[1] - y), -RUMBO(f))
    return dx / ESCALA, dy / ESCALA, (p[2] - altura(f)) / ESCALA


def a_la_escena(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), RUMBO(f))
    return x + dx, y + dy, altura(f) + p[2] * ESCALA


def borde(f):
    """Del centro de lo que lleva al punto por donde lo coge."""
    a = deg(COGE(f))
    rx, rz = (PLACA[0] / 2, PLACA[1] / 2 + 0.03) if f <= ACCIONES["prueba"][1] else (RADIO + 0.02,) * 2
    return (*gira((rx * sin(a), -0.02), CARA_ITEM(f)), -rz * cos(a))


def mano(lado, f):
    """Dónde está la mano, medido en el cuerpo."""
    def sitio(fila):
        _, tipo, p = fila
        return al_cuerpo(tuple(a + b for a, b in zip(p, borde(f))), f) if tipo == "i" else p
    filas = de_accion(MANOS[lado], f)
    p = sitio(filas[-1])
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
            break
    if lado < 0:  # el brazo libre se balancea al andar
        p = (p[0], p[1] - 0.2 * sin(deg(marcha(f)[0]) * 1.6), p[2])
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(a - b for a, b in zip(p, hombro))
    falta = max(1, 0.8 * BRAZO / hypot(*d))  # entre dos gestos, el brazo no se encoge
    return tuple(a + b * falta for a, b in zip(hombro, d))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = tuple(a - b for a, b in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    largo = hypot(*d)
    return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def item(f):
    """Centro del tarjetero o de la insignia en la escena."""
    return tuple(a - b for a, b in zip(a_la_escena(mano(1, f), f), borde(f)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        lector=en_carpeta(ROJA, (LECTOR[0], -0.34, LECTOR[2])),  # siempre
        lector2=en_carpeta(AZUL, (LECTOR[0], -0.34, LECTOR[2])),  # siempre
        cierre=en_carpeta(ROJA, (CIERRE[0], -0.36, CIERRE[2])),  # el eje, que no se mueve
        insignia=item(65),  # enseñada en la mano (65-68)
        prueba=en_carpeta(ROJA, (LECTOR[0], -0.31, 1.535)),  # piloto coral, encima del lector (22-34)
        grupo=en_carpeta(ROJA, (-0.2, -0.1, 1.3)),  # las hojas desplegadas (65-68 y 85-104)
        conserva=en_carpeta(AZUL, (CIERRE[0], -0.36, CIERRE[2])),  # el cierre azul, que no cede (100-104)
        foco=en_carpeta(ROJA, (-0.35, -0.3, 0.75)),  # el frente de la carpeta teja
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


def limites(ob, campo, reposo):
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def renglones(par, x, y, z, anchos, paso=0.12, alto=0.035, color=RENGLON):
    """Renglones alineados a la izquierda en `x`, de arriba abajo desde `z`."""
    for i, w in enumerate(anchos):
        box(par, (x + w / 2, y, z - i * paso), (w, 0.012, alto), color, 0.005)


def luz_lector(par, nombre, color):
    """Aro ancho, piloto y marco de la placa encendidos, un poco por delante de los apagados."""
    g = group("Lector " + nombre, par)
    ring(g, (0, -0.035, 0), 0.29, 0.034, lit(color, 1.7), rot=FRONT)
    ball(g, (0, -0.04, 0.455), (0.084, 0.05, 0.084), lit(color, 2.0))
    for s in (-1, 1):
        box(g, (s * 0.302, -0.03, 0.08), (0.045, 0.04, 0.98), lit(color, 1.5), 0.015)
        box(g, (0, -0.03, 0.08 + s * 0.482), (0.6, 0.04, 0.045), lit(color, 1.5), 0.015)
    return g


def hacer_lector(par, m):
    """Placa oscura con aro de latón, aro apagado, diana y piloto. Devuelve las luces coral y menta."""
    g = group("Lector", par, (m * LECTOR[0], *LECTOR[1:]))
    box(g, (0, -0.005, 0.08), (0.64, 0.05, 1.0), brass(), 0.05)
    box(g, (0, -0.022, 0.08), (0.59, 0.04, 0.95), CARA, 0.045)
    ring(g, (0, -0.035, 0), 0.29, 0.024, NIEBLA, rot=FRONT)
    ring(g, (0, -0.04, 0), 0.2, 0.011, CELESTE, rot=FRONT)
    cyl(g, (0, -0.045, 0), 0.075, 0.02, CELESTE, 0.008, FRONT, n=32)
    ball(g, (0, -0.036, 0.455), (0.07, 0.04, 0.07), NIEBLA)
    for sx in (-1, 1):
        for z in (-0.33, 0.49):
            cyl(g, (sx * 0.235, -0.045, z), 0.026, 0.02, brass(rims), 0.006, FRONT, n=16)
    return luz_lector(g, "coral", coral), luz_lector(g, "menta", mint)


def hacer_cierre(par, m):
    """Base de latón en la banda y brazo que cruza hasta la tapa. Devuelve el brazo, que gira sobre su eje."""
    x, y, z = CIERRE
    box(par, (m * (x + 0.02), y + 0.03, z), (0.2, 0.05, 0.26), brass(), 0.03)
    for dz in (-0.09, 0.09):
        cyl(par, (m * (x + 0.07), y, dz + z), 0.018, 0.02, brass(rims), 0.005, FRONT, n=14)
    g = group("Brazo del cierre", par, (m * x, y - 0.02, z))
    box(g, (-m * BRAZO_CIERRE / 2, 0, 0), (BRAZO_CIERRE + 0.04, 0.045, 0.1), brass("#e2ad62"), 0.02)
    cyl(g, (0, -0.025, 0), 0.066, 0.04, brass(), 0.012, FRONT, n=28)
    ball(g, (-m * (BRAZO_CIERRE - 0.03), -0.035, 0), (0.06, 0.05, 0.06), brass(), n=20)
    return g


def hacer_carpeta(escena, k, nombre):
    """Carpeta de pie: dos tapas, pestaña, fuelles, hojas, banda fija con lector y cierre. El origen, en su base."""
    tono, claro, oscuro = k["tonos"]
    m = k["m"]
    x, y = k["sitio"]
    pie = group(nombre, escena, (x, y, S), (0, 0, deg(k["giro"])), k["talla"])
    alto_z = ZOCALO / k["talla"]
    box(pie, (0, 0, alto_z / 2), (ANCHO + 0.16, FONDO + 0.2, alto_z), MADERA_2, 0.03)
    box(pie, (0, -(FONDO + 0.2) / 2, alto_z / 2), (ANCHO + 0.1, 0.02, 0.025), brass(), 0.006)
    g = group("Cuerpo de la carpeta", pie, (0, 0, alto_z))
    # Tapa de atrás con pestaña y su tarjeta.
    box(g, (0, 0.21, ALTO / 2), (ANCHO, 0.08, ALTO), tono, 0.035)
    box(g, (-m * 0.62, 0.21, ALTO + 0.06), (0.84, 0.08, 0.34), tono, 0.05)
    box(g, (-m * 0.62, 0.165, ALTO + 0.09), (0.6, 0.02, 0.17), MARFIL, 0.012)
    renglones(g, -m * 0.62 - 0.23, 0.15, ALTO + 0.12, (0.46, 0.3), 0.065, 0.026)
    # Base y fuelles.
    box(g, (0, 0, 0.035), (ANCHO, FONDO - 0.06, 0.07), oscuro, 0.02)
    for s in (-1, 1):
        for i in range(3):
            box(g, (s * (1.06 - 0.012 * (i % 2)), 0.13 - i * 0.13, FRENTE / 2), (0.055, 0.115, FRENTE - 0.04), oscuro,
                0.02)
    # Tres hojas quietas, escalonadas, con pestañas de color.
    for i, (dx, h, color) in enumerate(((0.0, 1.8, CELESTE), (0.03, 1.75, gold), (-0.02, 1.71, NIEBLA))):
        box(g, (-m * (0.3 - dx), 0.13 - i * 0.055, 0.07 + h / 2), (1.42, 0.035, h), MARFIL if i % 2 else CREMA, 0.008)
        box(g, (-m * (0.02 - 0.3 * i), 0.13 - i * 0.055, 0.09 + h), (0.22, 0.03, 0.08), color, 0.01)
    # Banda fija del frente, con costura y remaches.
    cx = (BANDA + ANCHO / 2) / 2
    box(g, (m * cx, -0.22, FRENTE / 2), (ANCHO / 2 - BANDA, 0.06, FRENTE), tono, 0.022)
    luces = hacer_lector(g, m)
    brazo_cierre = hacer_cierre(g, m)
    # Tapa: gira sobre el canto de fuera. Por delante, etiqueta, plafón y cantoneras; por detrás, forro marfil.
    ancho = BANDA + ANCHO / 2 - 0.01
    t = group("Tapa", g, (-m * ANCHO / 2, -0.25, 0))
    box(t, (m * ancho / 2, 0.03, FRENTE / 2), (ancho, 0.06, FRENTE), tono, 0.022)
    box(t, (m * ancho / 2, -0.004, FRENTE / 2), (ancho - 0.2, 0.02, FRENTE - 0.2), claro, 0.02)
    box(t, (m * ancho / 2, 0.064, FRENTE / 2), (ancho - 0.12, 0.016, FRENTE - 0.12), CREMA, 0.007)
    box(t, (m * ancho / 2, 0.076, 0.42), (ancho - 0.26, 0.016, 0.62), MARFIL, 0.007)
    box(t, (m * (ancho / 2 - 0.06), -0.018, 1.13), (0.98, 0.03, 0.48), brass(), 0.022)
    box(t, (m * (ancho / 2 - 0.06), -0.034, 1.13), (0.9, 0.02, 0.4), MARFIL, 0.012)
    renglones(t, m * (ancho / 2 - 0.06) - 0.36, -0.048, 1.23, (0.72, 0.5, 0.6), 0.105, 0.042)
    for px in (0.09, ancho - 0.09):
        for z in (0.09, FRENTE - 0.09):
            box(t, (m * px, -0.012, z), (0.15, 0.03, 0.15), brass(), 0.02)
    for z in (0.3, 0.83, 1.36):  # bisagras
        cyl(t, (0, -0.002, z), 0.036, 0.22, brass(), 0.01, n=20)
    return dict(pie=pie, cuerpo=g, coral=luces[0], menta=luces[1], cierre=brazo_cierre, tapa=t)


def hacer_hojas(cuerpo):
    """Las hojas que asoman al abrir la carpeta teja: dos que giran sobre el canto y una que sube."""
    giran = []
    for i, (y, _) in enumerate(HOJAS):
        h = group("Hoja que gira", cuerpo, (-1.03, y, 0.08))
        box(h, (0.67, 0, 0.8), (1.34, 0.014, 1.6), MARFIL if i else CREMA, 0.006)
        renglones(h, 0.16, -0.011, 1.38, (0.9, 0.62), 0.15, 0.05, CELESTE if i else gold)
        renglones(h, 0.16, -0.011, 1.0, (1.0, 1.0, 0.86, 1.0, 0.6), 0.15, 0.04)
        giran.append(h)
    sube = group("Hoja que sube", cuerpo, (0, -0.06, 0.08))
    box(sube, (-0.34, 0, 0.79), (1.3, 0.014, 1.58), MARFIL, 0.006)
    renglones(sube, -0.86, -0.011, 1.44, (0.56, 0.86), 0.14, 0.05, CELESTE)
    renglones(sube, -0.86, -0.011, 1.06, (1.0, 0.8, 1.0), 0.15, 0.04)
    return giran, sube


def hacer_persona(escena):
    """La administrativa, articulada: rebeca menta sobre blusa clara, falda, moño gris claro y gafas."""
    raiz = group("Administrativa", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    piernas, brazos = [], {}
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.09, 0, 0.48))
        cyl(p, (0, 0, -0.24), 0.062, 0.46, PIEL, 0.02, top=0.075)
        box(p, (0, -0.04, -0.44), (0.13, 0.24, 0.08), TEJA_3, 0.035)
        piernas.append(p)
    cyl(c, (0, 0, 0.42), 0.235, 0.32, FALDA, 0.04, top=0.2)
    cyl(c, (0, 0, 0.7), 0.215, 0.42, REBECA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.525), 0.222, 0.05, REBECA_2, 0.014)
    box(c, (0, -0.185, 0.72), (0.12, 0.06, 0.34), PORCELANA, 0.025, (deg(-5), 0, 0))
    for z in (0.6, 0.7, 0.8):
        ball(c, (0.085, -0.222 + (z - 0.6) * 0.1, z), 0.016, brass(), n=10)
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.076, REBECA)
        cyl(b, (0, 0, -0.185), 0.058, 0.37, REBECA, 0.02, top=0.07)
        cyl(b, (0, 0, -0.35), 0.064, 0.035, REBECA_2, 0.008)
        ball(b, (0, 0, -BRAZO), 0.068, PIEL)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.075, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.195), (0.213, 0.178, 0.2), MONO)
    ball(n, (0, 0.13, 0.4), (0.115, 0.115, 0.1), MONO)  # moño
    ring(n, (0, 0.12, 0.335), 0.075, 0.016, TEJA_2, rot=(deg(-18), 0, 0))
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink)
        ring(n, (s * 0.076, -0.196, 0.14), 0.052, 0.008, brass(), rot=FRONT)
    return raiz, c, piernas, brazos, n


def hacer_tarjetero(par):
    """Tarjetero de cajón: marco de latón, tarjeta marfil, dos tornillos y tirador, como los del archivador."""
    w, h = PLACA
    box(par, Z, (w, 0.045, h), brass(), 0.03)
    box(par, (0, -0.02, 0.03), (w - 0.14, 0.03, h - 0.15), MARFIL, 0.01)
    renglones(par, -0.16, -0.038, 0.06, (0.32, 0.2), 0.065, 0.026)
    for s in (-1, 1):
        cyl(par, (s * (w / 2 - 0.035), -0.026, 0.03), 0.018, 0.02, brass(rims), 0.005, FRONT, n=14)
    box(par, (0, -0.035, -h / 2 + 0.045), (0.24, 0.05, 0.04), brass("#e2ad62"), 0.016)


def hacer_insignia(par):
    """Insignia de grupo: disco celeste con canto de latón y tres cabezas con hombros en relieve."""
    cyl(par, Z, RADIO, 0.05, brass(), 0.016, FRONT, n=56)
    cyl(par, (0, -0.016, 0), RADIO - 0.03, 0.04, CELESTE, 0.012, FRONT, n=56)
    for x, y, z, t, color in ((-0.115, -0.036, 0.0, 0.8, NIEBLA), (0.115, -0.036, 0.0, 0.8, NIEBLA),
                              (0.0, -0.05, -0.01, 1.0, PORCELANA)):
        ball(par, (x, y, z + 0.07 * t), (0.062 * t, 0.026, 0.066 * t), color, n=20)
        ball(par, (x, y, z - 0.055 * t), (0.1 * t, 0.024, 0.056 * t), color, n=20)


def hacer_contexto(escena):
    """Alfombra, mesita con taza y papeles, y planta. Devuelve la taza y la mata, que reaccionan."""
    box(escena, (0.5, -0.25, S + 0.012), (2.3, 1.15, 0.024), PETROLEO_3, 0.01, (0, 0, deg(4)))
    box(escena, (0.5, -0.25, S + 0.024), (2.14, 1.0, 0.014), PETROLEO_2, 0.005, (0, 0, deg(4)))
    mesa = group("Mesita", escena, (-0.5, -2.0, S))
    for a in (30, 150, 270):
        cyl(mesa, (0.26 * cos(deg(a)), 0.26 * sin(deg(a)), 0.2), 0.024, 0.4, MADERA_2, 0.008, n=14)
    cyl(mesa, (0, 0, 0.42), 0.44, 0.05, MADERA, 0.018, n=56)
    for i in range(3):
        box(mesa, (-0.13, 0.02, 0.455 + i * 0.022), (0.36, 0.44, 0.02), MARFIL if i % 2 else CREMA, 0.005,
            (0, 0, deg(8 - 9 * i)))
    taza = group("Taza", mesa, (0.23, -0.08, 0.445))
    cyl(taza, (0, 0, 0.09), 0.075, 0.18, PORCELANA, 0.018, n=32, top=0.09)
    cyl(taza, (0, 0, 0.17), 0.076, 0.016, MADERA_2, 0.004, n=28)
    ring(taza, (0.1, 0, 0.09), 0.05, 0.014, PORCELANA, rot=FRONT)
    maceta = group("Planta", escena, (2.3, -0.7, S))
    cyl(maceta, (0, 0, 0.15), 0.15, 0.3, TERRACOTA, 0.025, top=0.21)
    ring(maceta, (0, 0, 0.285), 0.21, 0.022, TERRACOTA)
    cyl(maceta, (0, 0, 0.292), 0.18, 0.02, MADERA_2, 0.004)
    mata = group("Mata", maceta, (0, 0, 0.3))
    for i, (giro, incl, alto) in enumerate(((20, 8, 0.52), (95, 30, 0.44), (170, 26, 0.4), (240, 32, 0.42),
                                            (310, 24, 0.46))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    return taza, mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_persona(escena, giro):
    raiz, cuerpo, piernas, brazos, cabeza = hacer_persona(escena)
    graba(raiz, "location", lambda f: (*CUERPO(f), altura(f)))
    graba(cuerpo, "rotation_euler", lambda f: (0, 0, deg(RUMBO(f))))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
    for s, b in brazos.items():
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))
    lleva = group("Lo que lleva", escena)
    graba(lleva, "location", item)
    graba(lleva, "rotation_euler", lambda f: (0, 0, deg(CARA_ITEM(f) + giro)))
    for nombre, hacer, tramo in (("Tarjetero", hacer_tarjetero, (1, 34)), ("Insignia", hacer_insignia, (35, FIN))):
        g = group(nombre, lleva)
        hacer(g)
        visible(g, tramo)


def anima_carpetas(roja, azul):
    graba(roja["cierre"], "rotation_euler", lambda f: (0, deg(cierre(f)), 0))
    graba(roja["tapa"], "rotation_euler", lambda f: (0, 0, deg(tapa(f))))
    graba(azul["cierre"], "rotation_euler", lambda f: (0, -deg(cierre_azul(f)), 0))
    visible(roja["coral"], (16, 17), (19, 20), (22, 34))
    visible(roja["menta"], (40, 68), (74, FIN))
    visible(azul["coral"], (93, 95), (97, 98), (100, FIN))
    visible(azul["menta"])
    giran, sube = hacer_hojas(roja["cuerpo"])
    for h, avance, (_, grados) in zip(giran, despliega, HOJAS):
        graba(h, "rotation_euler", lambda f, a=avance, g=grados: (0, 0, -deg(g * a(f))))
    graba(sube, "location", lambda f: (0, -0.06, 0.08 + SUBE_HOJA * despliega[1](f)))
    # Las dos carpetas acusan los golpes: el rebote del cierre y el tope de la tapa.
    sacude(roja["cuerpo"], 18, 23, (0.5, 1.0, 0))
    sacude(roja["cuerpo"], 50, 55, (0.6, 0, 0))
    sacude(roja["cuerpo"], 80, 85, (0.6, 0, 0))
    sacude(azul["cuerpo"], 96, 101, (0.6, 1.3, 0))
    for k in (roja, azul):
        limites(k["cuerpo"], "rotation_euler", Z)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    roja = hacer_carpeta(escena, ROJA, "Carpeta teja")
    azul = hacer_carpeta(escena, AZUL, "Carpeta azul")
    anima_carpetas(roja, azul)
    anima_persona(escena, giro)
    # La planta se mece al pasar ella y con cada portazo; la taza baila cuando la tapa llega al tope.
    taza, mata = hacer_contexto(escena)
    for ob, tramos, grados in ((mata, ((2, 9), (50, 55), (80, 85), (96, 101)), (3, 5, 0)),
                               (taza, ((18, 23), (50, 55), (80, 85)), (0, 7, 0))):
        for tramo in tramos:
            sacude(ob, *tramo, grados)
        limites(ob, "rotation_euler", Z)
    return dict(ACCIONES)
