"""La aduana entre las plantas y el servidor: un cortafuegos con una sola puerta, y la duda de quién la cruza.

Un muro grueso de ladrillo teja parte la peana en dos. Tiene un arco con una barrera a rayas ámbar y crema y una
garita con su guarda. Delante, a la izquierda, una planta de oficina: un conmutador con dos portátiles. Detrás, a la
derecha, el servidor RADIUS. Una maceta y una taza dan vida al lugar. No hay letras.

- `cruza`: del conmutador sale una cápsula de latón, la barrera sube y la cápsula pasa el arco hasta el servidor,
  cuyo piloto se pone menta.
- `queda`: de un portátil sale una ficha cian, llega a la bandeja del conmutador y ahí se queda. El guarda mira a un
  lado y a otro; no viene nadie y la barrera sigue bajada.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cruza   1 el conmutador se encoge y suelta la cápsula, que cae ante la barrera (9)              reposo 9-10
         11 el guarda alza la mano y la barrera sube, se pasa y se asienta                        reposo 18-20
         20 la cápsula cruza el arco y se posa ante el servidor (26); piloto menta                reposo 29-32
  queda  33 el portátil bota y de su teclado sale la ficha                                        reposo 39-42
         42 la ficha salta al conmutador, cae en su bandeja (47) y ahí se queda                    reposo 51-52
         52 el guarda se lleva la mano a la frente y mira a un lado (55) y a otro (58)            reposo 61-64

Las poses 1 y 33 son iguales y no dan ninguna pista: barrera bajada, nada en camino, piloto apagado y el mismo suelo a
los dos lados del arco. La escena está girada `ESC` grados, para que se vean a la vez la cara del muro, el arco y el
servidor, que asoma por la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, sqrt

from maquetas.gestos import sacude, suave, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.2, -24, 22)
ACCIONES = dict(cruza=[1, 32], queda=[33, 64])
# La cápsula en el aire, la barrera pasada de largo, la cápsula bajo el arco, la ficha en lo alto de su salto.
EXTREMOS = [6, 16, 23, 44]
# La ficha, posada en la bandeja.
LATE_ANCHORS = {"queda": 51}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "muro": (-1.3151, 1.4597, 1.97),  # cara de ladrillo, a la izquierda de la garita (siempre)
    "barrera": (-0.0646, -1.0585, 1.11),  # brazo bajado, sobre el paso (1-11 y 33-64); en 18-32 está levantado
    "conmutador": (-1.2676, -1.1683, 0.85),  # frente con las bocas (siempre)
    "puesto": (-2.3064, -0.3923, 1.11),  # pantalla del portátil de delante, del que sale la ficha (siempre)
    "servidor": (1.6881, -0.4682, 2.03),  # el libro de credenciales (siempre)
    "cruza": (0.3155, -0.4505, 1.53),  # hueco del arco (siempre)
    "queda": (-1.2695, -0.9266, 1.26),  # la ficha posada en la bandeja (51-64)
    "foco": (-0.1721, 0.2457, 1.5),  # centro del muro, entre la garita y el arco
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["queda"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -55  # giro de la escena: el muro corre por su eje x; las plantas quedan en y < 0 y el servidor, en y > 0
CARA_CAM = CAMERA[2] - ESC  # giro, dentro de la escena, de lo que mira a la cámara

TEJA, TEJA_2, TEJA_3 = "#a4593a", "#b86f49", "#8c4a30"
JUNTA, PIEDRA, PIEDRA_2 = "#d8c3a3", "#efe2c8", "#dccbaa"
MADERA, SUELO, CAMINO = "#c9a77c", "#d9cdb4", "#a9b6bd"
MARFIL, CREMA = "#f6ecd2", "#fff3d6"
RAYA = "#f0a02e"
PIZARRA, UNIFORME, UNIFORME_2 = "#34465f", "#56688a", "#3c4b69"
PIEL, PELO = "#c98a62", "#4a2f2a"
HOJA, HOJA_2, TIERRA = "#3f8f78", "#57ab8b", "#5f3519"
LIBRO, TINTA, GRIS = "#2d4f93", "#8fb3c9", "#5b6b7a"

# Muro, en la escena: puntas, grueso, alto; arco: centro, radio y arranque; tramo bajo hasta el borde.
X0, X1, X2 = -2.75, 1.52, 2.84
GRUESO, ALTO, BAJO = 0.44, 1.9, 0.5
ARCO, RADIO, ARRANQUE = 0.5, 0.6, 0.86
HILADA = ALTO / 9
# Barrera: eje, largo del brazo y ángulo al subir.
EJE, BRAZO_L, SUBE = (-0.32, -0.62, S + 0.76), 1.55, 76.0
GARITA = (-1.0, -0.66)
CONM, CONM_H, CW = (0.0, -1.52), 0.34, 1.2  # centro, alto de su mueble y ancho
CONM_TAPA = S + CONM_H + 0.36
PUESTOS = ((-2.3, -0.82), (-0.95, -2.2))  # el del fondo y el de delante, de donde sale la ficha
MESA = 0.42
SERV, SW, SD, SH = (1.12, 1.5), 1.15, 0.8, 2.35
REPISA = 0.74
RC, RF = 0.16, 0.18  # radios de la cápsula y de la ficha


# Movimiento, sin Blender -----------------------------------------------------------------------------


SECO = dict(previo=0, pasa=0)  # sin preparación ni sobrepaso


def guion(valor, *pasos):
    """Un valor por pose. Pasos en orden: (pose, valor) es un corte; (a, b, hasta), un gesto con peso; con un cuarto
    dato, un número es la altura de un arco y un dict, las fases del gesto."""
    v, f = {}, 1
    for paso in pasos:
        while f < paso[0]:
            v[f] = valor
            f += 1
        if len(paso) == 2:
            valor = paso[1]
            continue
        a, b, hasta = paso[:3]
        extra = paso[3] if len(paso) > 3 else {}
        if isinstance(extra, dict):
            v.update(valores_gesto(a, b, valor, hasta, **extra))
        else:
            v.update(valores_lanza(a, b, valor, hasta, extra))
        valor, f = hasta, b + 1
    v.update((g, valor) for g in range(f, FIN + 1))
    return v


def graba(ob, campo, v):
    """Escribe las poses que cambian y siempre la primera y la última de cada acción."""
    for f in range(1, FIN + 1):
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no lleva otra animación de escala."""
    v = {f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3 for f in range(1, FIN + 1)}
    graba(ob, "scale", v)


def temblores(ob, *golpes):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro que tiene `ob` en reposo."""
    reposo = tuple(ob.rotation_euler)
    for a, b, g in golpes:
        sacude(ob, a, b, g)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mueble(centro, p):
    """Un punto de un mueble que mira a la cámara (x a la derecha, y hacia el fondo) en la escena."""
    x, y = gira(p, CARA_CAM)
    return (centro[0] + x, centro[1] + y, *p[2:])


# Recorridos.
CAP_DENTRO = (CONM[0], CONM[1], CONM_TAPA - 0.18)
CAP_ESPERA = (ARCO + 0.2, -0.95, S + 0.03 + RC)
CAP_SERV = mueble(SERV, (0, -SD / 2 - 0.2, S + REPISA + RC))
FICHA_SALE = mueble(PUESTOS[1], (0.0, -0.2, S + MESA - 0.1))
FICHA_TECLADO = (*FICHA_SALE[:2], S + MESA + 0.09 + RF)
FICHA_BANDEJA = mueble(CONM, (0.0, -0.06, CONM_TAPA + 0.03 + RF))


def paso_del_arco(f, a=20, b=26):
    """(posición, giro) de la cápsula mientras cruza: recta bajo el arco y, detrás, un salto a la repisa."""
    t = min(1, max(0, (f - a) / (b - a)))
    u = suave(max(0, (t - 0.5) / 0.5))
    (x0, y0, z0), (x1, y1, z1) = CAP_ESPERA, CAP_SERV
    avance = t * t * (3 - 2 * t) * 0.5 + t * 0.5
    sitio = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * avance, z0 + (z1 - z0) * u + 0.22 * sin(pi * u))
    return (CAP_SERV if t == 1 else sitio), (CARA_CAM - 90) * u


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        muro=(-1.95, -GRUESO / 2 - 0.02, S + 1.62),
        barrera=(EJE[0] + 1.15, EJE[1] - 0.04, EJE[2]),
        conmutador=mueble(CONM, (0.1, -0.28, S + CONM_H + 0.16)),
        puesto=mueble(PUESTOS[1], (0, 0.1, S + MESA + 0.34)),
        servidor=mueble(SERV, (0, -SD / 2 - 0.05, S + 1.68)),
        cruza=(ARCO + 0.05, 0, S + 1.18),
        queda=FICHA_BANDEJA,
        foco=(-0.3, 0, S + 1.15),
    )
    return {k: tuple(round(float(v), 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# El muro ---------------------------------------------------------------------------------------------


def media_luz(z, margen=0.0):
    """Medio ancho del hueco del arco a la altura z del suelo, ensanchado en `margen`; 0 si ya no hay hueco."""
    if z <= ARRANQUE:
        return RADIO + margen
    r = RADIO + margen
    return sqrt(max(0, r * r - (z - ARRANQUE) ** 2))


def hacer_muro(par):
    """Muro con arco de dovelas, ladrillos en relieve por la cara que se ve, esquina de sillares y albardilla."""
    g = group("Muro", par, (0, 0, S))
    izq, der = ARCO - RADIO, ARCO + RADIO
    for a, b in ((X0, izq), (der, X1)):
        box(g, ((a + b) / 2, 0, ALTO / 2), (b - a, GRUESO, ALTO), JUNTA, 0.012)
    n = 10
    for i in range(n):  # el macizo de encima del arco, por columnas; las dovelas tapan los escalones
        x = izq + (i + 0.5) * 2 * RADIO / n
        dentro = max(0, abs(x - ARCO) - RADIO / n)
        z = ARRANQUE + sqrt(RADIO**2 - dentro**2)
        box(g, (x, 0, (z + ALTO) / 2), (2 * RADIO / n + 0.004, GRUESO, ALTO - z), JUNTA, 0.002)
    largo, y = 0.5, -GRUESO / 2 - 0.004
    for fila in range(9):
        z = (fila + 0.5) * HILADA
        libre = media_luz(z, 0.2)
        x = X0 - (largo / 2 if fila % 2 else 0)
        i = 0
        while x < X1:
            tramo = [(max(x, X0 + 0.01), min(x + largo - 0.03, X1 - 0.16))]
            if libre:
                a, b = tramo[0]
                tramo = [(a, min(b, ARCO - libre - 0.02)), (max(a, ARCO + libre + 0.02), b)]
            for a, b in tramo:
                if b - a > 0.07:
                    color = (TEJA, TEJA_2, TEJA, TEJA_3, TEJA_2)[(i + 2 * fila) % 5]
                    box(g, ((a + b) / 2, y, z), (round(b - a, 3), 0.05, HILADA - 0.03), color, 0.016)
            x += largo
            i += 1
    for i in range(9):  # sillares de la esquina, a soga y tizón
        w = 0.3 if i % 2 else 0.2
        box(g, (X1 - w / 2 + 0.02, 0, (i + 0.5) * HILADA), (w, GRUESO + 0.07, HILADA - 0.02),
            (PIEDRA, PIEDRA_2)[i % 2], 0.02)
    # Jambas, dovelas y clave con escudo.
    for x in (izq - 0.1, der + 0.1):
        for i in range(4):
            alto = ARRANQUE / 4
            box(g, (x, 0, (i + 0.5) * alto), (0.2, GRUESO + 0.09, alto - 0.015), (PIEDRA_2, PIEDRA)[i % 2], 0.02)
    for i in range(9):
        a = (i + 0.5) * pi / 9
        r = RADIO + 0.1
        box(g, (ARCO + r * cos(a), 0, ARRANQUE + r * sin(a)), (0.2, GRUESO + 0.09, 0.245),
            (PIEDRA, PIEDRA_2)[i % 2], 0.02, (0, -a, 0))
    clave = group("Escudo", g, (ARCO, -GRUESO / 2 - 0.07, ARRANQUE + RADIO + 0.15))
    box(clave, (0, 0, 0.05), (0.26, 0.06, 0.18), brass(), 0.03)
    box(clave, (0, 0, -0.04), (0.184, 0.06, 0.184), brass(), 0.025, (0, deg(45), 0))
    # Albardilla y tramo bajo, que llega al borde de la peana.
    box(g, ((X0 + X1) / 2, 0, ALTO + 0.045), (X1 - X0 + 0.12, GRUESO + 0.16, 0.09), PIEDRA, 0.03)
    box(g, ((X0 + X1) / 2, 0, ALTO + 0.115), (X1 - X0 + 0.02, GRUESO - 0.04, 0.06), PIEDRA_2, 0.025)
    m = (X1 + X2) / 2
    box(g, (m, 0, BAJO / 2), (X2 - X1, GRUESO - 0.08, BAJO), JUNTA, 0.012)
    for fila in range(2):
        for i in range(3):
            w = (X2 - X1 - 0.06) / 3
            box(g, (X1 + 0.05 + (i + 0.5) * w, -GRUESO / 2 + 0.036, 0.12 + fila * 0.24), (w - 0.03, 0.05, 0.21),
                (TEJA_2, TEJA, TEJA_3)[(i + fila) % 3], 0.016)
    box(g, (m, 0, BAJO + 0.035), (X2 - X1 + 0.04, GRUESO + 0.06, 0.07), PIEDRA, 0.025)
    # Farol en el pilar de la derecha.
    f = group("Farol", g, (X1 - 0.16, -GRUESO / 2 - 0.16, 1.38))
    box(f, (0, 0.08, 0.17), (0.05, 0.16, 0.04), brass(), 0.01)
    cyl(f, (0, 0, 0.0), 0.07, 0.2, CREMA, 0.01, n=24)
    cyl(f, (0, 0, 0.125), 0.1, 0.07, brass(), 0.01, n=24, top=0.03)
    cyl(f, (0, 0, -0.115), 0.08, 0.035, brass(), 0.008, n=24)


def hacer_barrera(par):
    """Poste, horquilla de apoyo y brazo a rayas con contrapeso. Devuelve el poste, que tiembla, y el brazo."""
    x, y, z = EJE
    poste = group("Poste", par, (x, y + 0.18, S))
    box(poste, (0, 0, 0.03), (0.36, 0.34, 0.06), CARA, 0.015)
    box(poste, (0, 0, 0.44), (0.25, 0.22, 0.84), PIZARRA, 0.035)
    box(poste, (0, -0.115, 0.3), (0.15, 0.02, 0.26), brass(), 0.008)
    cyl(poste, (0, -0.13, z - S), 0.1, 0.06, brass(), 0.014, FRONT, n=32)
    apoyo = x + BRAZO_L - 0.1
    cyl(par, (apoyo, y, S + 0.32), 0.04, 0.64, PIZARRA, 0.01, n=20)
    cyl(par, (apoyo, y, S + 0.015), 0.1, 0.03, CARA, 0.01, n=24)
    for s in (-1, 1):
        box(par, (apoyo, y + s * 0.065, S + 0.68), (0.07, 0.025, 0.14), brass(), 0.008)
    b = group("Brazo de la barrera", par, EJE)
    box(b, (BRAZO_L / 2, 0, 0), (BRAZO_L, 0.075, 0.2), CREMA, 0.025)
    for i in range(4):
        box(b, (0.3 + i * 0.36, 0, 0), (0.18, 0.085, 0.21), RAYA, 0.02)
    box(b, (-0.2, 0, 0), (0.24, 0.13, 0.24), PIZARRA, 0.03)
    cyl(b, (0, -0.05, 0), 0.065, 0.05, brass(rims), 0.012, FRONT, n=24)
    ball(b, (BRAZO_L, 0, 0), 0.075, brass(), n=20)
    return poste, b


HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


def hacer_garita(par):
    """Garita abierta por los lados que se ven, con antepecho, postes y tejado, y el guarda dentro.
    Devuelve el cuerpo del guarda, su cabeza y sus brazos."""
    g = group("Garita", par, (*GARITA, S))
    w, d, h = 0.94, 0.74, 1.62
    box(g, (0, 0, 0.04), (w + 0.1, d + 0.1, 0.08), CARA, 0.02)
    box(g, (0, d / 2 - 0.02, h / 2), (w, 0.04, h), MARFIL, 0.012)
    for x, y, bw, bd in ((0, -d / 2 + 0.03, w, 0.06), (w / 2 - 0.03, 0, 0.06, d), (-w / 2 + 0.03, 0, 0.06, d)):
        box(g, (x, y, 0.38), (bw, bd, 0.62), NIEBLA, 0.02)
        box(g, (x, y, 0.71), (bw + 0.06, bd + 0.06, 0.05), MADERA, 0.016)
    for x in (-0.24, 0.0, 0.24):
        box(g, (x, -d / 2 - 0.004, 0.38), (0.19, 0.02, 0.42), PORCELANA, 0.008)
    for x in (-w / 2 + 0.03, w / 2 - 0.03):
        box(g, (x, -d / 2 + 0.03, 1.15), (0.055, 0.055, 0.86), PIZARRA, 0.012)
    box(g, (0, -0.02, h + 0.03), (w + 0.24, d + 0.26, 0.08), PIZARRA, 0.028)
    box(g, (0, 0.0, h + 0.1), (w - 0.02, d - 0.02, 0.08), CELESTE, 0.03)
    ball(g, (0, 0, h + 0.17), 0.05, brass(), n=20)
    c = group("Guarda", g, (0, 0.02, 0.08), (0, 0, deg(CARA_CAM)))
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.24), 0.085, 0.48, UNIFORME_2, 0.03, top=0.095, n=24)
    cyl(c, (0, 0, 0.68), 0.21, 0.46, UNIFORME, 0.08, top=0.175)
    box(c, (0, -0.2, 0.8), (0.07, 0.03, 0.16), MARFIL, 0.01, (deg(-8), 0, 0))
    ball(c, (0.1, -0.185, 0.76), 0.026, brass(), n=12)
    brazos = {}
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.074, UNIFORME, n=20)
        cyl(b, (0, 0, -0.185), 0.055, 0.37, UNIFORME, 0.02, top=0.066, n=28)
        ball(b, (0, 0, -BRAZO), 0.068, PIEL, n=20)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL, n=24)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.17), (0.207, 0.17, 0.19), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink, n=12)
    cyl(n, (0, 0.01, 0.27), 0.205, 0.06, UNIFORME_2, 0.014)
    cyl(n, (0, 0.01, 0.325), 0.2, 0.07, UNIFORME, 0.025, top=0.23)
    cyl(n, (0, -0.12, 0.245), 0.165, 0.02, ink, 0.008, (deg(8), 0, 0))
    cyl(n, (0, -0.205, 0.31), 0.035, 0.02, brass(), 0.006, FRONT, n=18)
    return c, n, brazos


# Las plantas y el servidor ---------------------------------------------------------------------------


def hacer_conmutador(par):
    """Conmutador en su mueble, con seis bocas, pilotos y una bandeja encima. Devuelve el que se estira."""
    m = group("Mueble", par, (*CONM, S), (0, 0, deg(CARA_CAM)))
    box(m, (0, 0, 0.03), (CW - 0.06, 0.5, 0.06), CARA, 0.018)
    box(m, (0, 0, CONM_H / 2 + 0.02), (CW - 0.14, 0.44, CONM_H - 0.04), MADERA, 0.03)
    for x in (-0.27, 0.27):
        box(m, (x, -0.225, CONM_H / 2 + 0.03), (0.48, 0.02, CONM_H - 0.12), JUNTA, 0.008)
        ball(m, (x, -0.245, CONM_H / 2 + 0.05), 0.022, brass(), n=12)
    g = group("Conmutador", m, (0, 0, CONM_H))
    box(g, (0, 0, 0.17), (CW, 0.54, 0.33), PORCELANA, 0.05)
    box(g, (0, -0.272, 0.165), (CW - 0.1, 0.02, 0.24), CARA, 0.009)
    for i in range(6):
        x = -0.45 + i * 0.18
        box(g, (x, -0.284, 0.13), (0.135, 0.018, 0.115), rims, 0.007)
        box(g, (x, -0.292, 0.127), (0.095, 0.014, 0.078), ink, 0.005)
        cyl(g, (x, -0.284, 0.23), 0.025, 0.02, lit(CELESTE, 1.0), 0.006, FRONT, n=18)
    box(g, (0, 0, 0.335), (CW - 0.1, 0.46, 0.025), CELESTE, 0.01)
    for y in (-0.17, 0.17):  # la bandeja
        box(g, (0, y, 0.365), (0.62, 0.025, 0.055), brass(), 0.008)
    for x in (-0.31, 0.31):
        box(g, (x, 0, 0.365), (0.025, 0.36, 0.055), brass(), 0.008)
    return g


def hacer_puesto(par, centro):
    """Mesa con un portátil del Consorcio abierto hacia la cámara. Devuelve el portátil, que bota."""
    m = group("Puesto", par, (*centro, S), (0, 0, deg(CARA_CAM)))
    box(m, (0, 0.02, MESA - 0.025), (1.02, 0.66, 0.05), MADERA, 0.018)
    for x in (-0.43, 0.43):
        box(m, (x, 0.02, (MESA - 0.05) / 2), (0.05, 0.54, MESA - 0.05), PIZARRA, 0.012)
    g = group("Portátil", m, (0, 0, MESA))
    box(g, (0, -0.06, 0.03), (0.8, 0.5, 0.05), PORCELANA, 0.02)
    for fila in range(2):
        box(g, (0, 0.05 - fila * 0.09, 0.058), (0.66, 0.06, 0.01), CARA, 0.004)
    box(g, (0, -0.21, 0.056), (0.22, 0.11, 0.008), NIEBLA, 0.003)
    t = group("Tapa", g, (0, 0.18, 0.055), (deg(-12), 0, 0))
    box(t, (0, 0.012, 0.26), (0.8, 0.035, 0.52), co, 0.016)
    box(t, (0, -0.005, 0.26), (0.77, 0.02, 0.49), PORCELANA, 0.008)
    box(t, (0, -0.016, 0.265), (0.69, 0.012, 0.41), GRIS, 0.005)
    box(t, (0, -0.024, 0.39), (0.6, 0.008, 0.05), TINTA, 0.003)
    for z, w in ((0.29, 0.44), (0.22, 0.5), (0.15, 0.32)):
        box(t, ((w - 0.6) / 2, -0.024, z), (w, 0.008, 0.032), NIEBLA, 0.003)
    return g


def hacer_servidor(par):
    """Torre de porcelana con puerta oscura, libro de credenciales con cierre de latón, repisa y piloto."""
    g = group("Servidor", par, (*SERV, S), (0, 0, deg(CARA_CAM)))
    f = -SD / 2
    box(g, (0, 0, 0.04), (SW - 0.1, SD - 0.1, 0.08), CARA, 0.02)
    box(g, (0, 0, SH / 2 + 0.03), (SW, SD, SH - 0.06), PORCELANA, 0.07)
    box(g, (0, f - 0.002, SH / 2 + 0.03), (SW - 0.14, 0.03, SH - 0.22), CARA, 0.012)
    for z in (0.22, 0.3, 0.38, 0.46, 2.02, 2.1):
        box(g, (0, f - 0.02, z), (0.76, 0.02, 0.035), rims, 0.008)
    box(g, (0, 0, SH + 0.01), (SW + 0.08, SD + 0.08, 0.06), CELESTE, 0.024)
    # El libro, cerrado, en su marco.
    w, h, z = 0.62, 0.72, 1.52
    box(g, (0, f - 0.03, z), (w + 0.14, 0.04, h + 0.14), brass(), 0.014)
    box(g, (0.01, f - 0.075, z), (w - 0.02, 0.07, h - 0.04), CREMA, 0.01)
    box(g, (0, f - 0.12, z), (w, 0.03, h), LIBRO, 0.012)
    cyl(g, (-w / 2, f - 0.08, z), 0.045, h, LIBRO, 0.012, n=24)
    box(g, (0, f - 0.14, z + 0.07), (0.27, 0.02, 0.19), co, 0.03)
    box(g, (0, f - 0.14, z - 0.025), (0.191, 0.02, 0.191), co, 0.025, (0, deg(45), 0))
    for s in (-1, 1):
        box(g, (w / 2 - 0.05, f - 0.14, z + s * (h / 2 - 0.05)), (0.1, 0.016, 0.1), brass(), 0.006)
    box(g, (w / 2 - 0.01, f - 0.13, z), (0.13, 0.05, 0.14), brass(), 0.012)
    # Repisa donde se posa la cápsula.
    box(g, (0, f - 0.2, REPISA - 0.03), (SW - 0.1, 0.42, 0.06), PORCELANA, 0.02)
    box(g, (0, f - 0.41, REPISA - 0.03), (SW - 0.1, 0.02, 0.05), brass(), 0.008)
    for x in (-0.36, 0.36):
        box(g, (x, f - 0.13, REPISA - 0.13), (0.05, 0.28, 0.045), brass(), 0.012, (deg(-38), 0, 0))
    cyl(g, (0, -0.05, SH + 0.07), 0.19, 0.07, brass(), 0.018, n=36)
    ball(g, (0, -0.05, SH + 0.1), (0.15, 0.15, 0.17), GRIS, n=28)
    piloto = group("Piloto menta", g, (0, -0.05, SH + 0.1))
    ball(piloto, Z, (0.158, 0.158, 0.178), lit(mint, 1.7), n=28)
    ring(piloto, (0, 0, 0.03), 0.215, 0.014, lit(mint, 1.2), rot=FRONT)
    return g, piloto


def hacer_contexto(par):
    """Suelos a los dos lados, cables de los puestos, maceta y taza. Devuelve la mata, que se mece."""
    cyl(par, (-0.78, -1.34, S + 0.008), 1.42, 0.02, SUELO, 0.006, n=80)
    cyl(par, (1.2, 1.4, S + 0.008), 1.0, 0.02, SUELO, 0.006, n=80)
    box(par, (ARCO, 0.0, S + 0.016), (1.0, 1.9, 0.024), CAMINO, 0.008)
    destino = mueble(CONM, (-0.5, -0.1, S + 0.035))
    for c, medio in zip(PUESTOS, ((-1.2, -1.5), (-0.75, -1.72))):
        line(par, [mueble(c, (0.3, 0.2, S + 0.035)), (*medio, S + 0.035), destino], 0.022, PIZARRA, soft=True)
    m = group("Maceta", par, (2.15, -0.72, S))
    cyl(m, (0, 0, 0.14), 0.13, 0.28, PORCELANA, 0.025, top=0.18)
    ring(m, (0, 0, 0.21), 0.166, 0.012, brass())
    cyl(m, (0, 0, 0.275), 0.15, 0.02, TIERRA, 0.004)
    mata = group("Mata", m, (0, 0, 0.28))
    for i, (giro, incl, alto) in enumerate(((10, 12, 0.5), (90, 34, 0.4), (165, 24, 0.44), (240, 30, 0.36),
                                            (310, 36, 0.38))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.011, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.026, 0.08, 0.14), HOJA if i % 2 else HOJA_2, n=16)
    x, y, z = mueble(PUESTOS[0], (0.44, -0.2, S + MESA))
    cyl(par, (x, y, z + 0.055), 0.048, 0.11, amber, 0.012, n=24)
    cyl(par, (x, y, z + 0.108), 0.038, 0.01, TIERRA, 0.002, n=20)
    return mata


def hacer_capsula(par):
    """Cápsula de latón tumbada a lo largo de y, el sentido de la marcha."""
    g = group("Cápsula", par)
    cyl(g, Z, RC, 0.36, brass(), 0.01, FRONT, n=36)
    for s in (-1, 1):
        ball(g, (0, s * 0.18, 0), (RC * 0.98, 0.09, RC * 0.98), brass(), n=24)
        ring(g, (0, s * 0.13, 0), RC, 0.016, brass(rims), rot=FRONT)
    cyl(g, Z, RC + 0.007, 0.11, CREMA, 0.004, FRONT, n=36)
    return g


def hacer_ficha(par, giro):
    """Trama de identificación: disco cian de canto claro, de cara a la cámara."""
    g = group("Ficha", par, Z, (0, 0, deg(giro)))
    cyl(g, Z, RF, 0.07, PORCELANA, 0.02, FRONT, n=40)
    cyl(g, (0, -0.012, 0), RF * 0.86, 0.066, lit(co, 0.8), 0.012, FRONT, n=40)
    for z, w in ((0.045, 0.16), (-0.025, 0.1)):
        box(g, (0, -0.05, z), (w, 0.012, 0.03), CARA, 0.004)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def alza(ob, s, v):
    """Lleva la mano a los puntos de `v` (medidos en el cuerpo): el brazo cuelga hacia -z y apunta hacia ella."""
    giro, talla = {}, {}
    for f, p in v.items():
        d = tuple(a - b for a, b in zip(p, (s * HOMBRO[0], *HOMBRO[1:])))
        largo = hypot(*d)
        giro[f] = (asin(d[1] / largo), atan2(-d[0], -d[2]), 0)
        talla[f] = (1, 1, largo / BRAZO)
    graba(ob, "rotation_euler", giro)
    graba(ob, "scale", talla)


def monta_guarda(par):
    cuerpo, cabeza, brazos = hacer_garita(par)
    mira = dict(previo=0, pasa=0.08)
    v = guion((0, 0, 10), (2, 8, (14, 0, 20), mira), (11, 17, (-10, 0, 34), mira), (21, 27, (4, 0, 58), mira),
              (33, (0, 0, 10)), (34, 39, (8, 0, -22), mira), (42, 48, (14, 0, 20), mira), (52, 55, (-4, 0, 52), mira),
              (55, 58, (-4, 0, -48), mira), (58, 61, (0, 0, 10), mira))
    graba(cabeza, "rotation_euler", {f: tuple(deg(x) for x in p) for f, p in v.items()})
    # Se vuelve con todo el cuerpo hacia donde mira.
    v = guion(0.0, (21, 27, 14.0, mira), (33, 0.0), (52, 55, 20.0, mira), (55, 58, -20.0, mira), (58, 61, 0.0, mira))
    graba(cuerpo, "rotation_euler", {f: (0, 0, deg(CARA_CAM + x)) for f, x in v.items()})
    codo = {s: (s * 0.29, -0.14, 0.48) for s in (-1, 1)}
    alza(brazos[1], 1, guion(codo[1], (11, 16, (0.42, -0.3, 1.1), mira), (24, 28, codo[1], mira)))
    alza(brazos[-1], -1, guion(codo[-1], (52, 55, (-0.17, -0.26, 1.2), dict(previo=0, pasa=0))))


def build(parent, cfg):
    base(parent, 3.1, PIZARRA, amber)
    par = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_muro(par)
    mata = hacer_contexto(par)
    conm = hacer_conmutador(par)
    portatiles = [hacer_puesto(par, c) for c in PUESTOS]
    servidor, piloto = hacer_servidor(par)
    poste, brazo = hacer_barrera(par)
    monta_guarda(par)

    # `cruza`: el conmutador suelta la cápsula, la barrera sube y la cápsula llega al servidor.
    uno = (1, 1, 1)
    graba(conm, "scale", guion(uno, (1, 4, (1.04, 1.04, 0.8), SECO), (4, 9, uno, dict(previo=0, pasa=0.5)),
                               (46, 48, (1.03, 1.03, 0.88), SECO), (48, 51, uno, dict(previo=0, pasa=0.3))))
    ve = group("Cápsula a la vista", par)
    capsula = hacer_capsula(ve)
    v = guion(CAP_DENTRO, (4, 9, CAP_ESPERA, 0.55), (33, CAP_DENTRO))
    graba(capsula, "location", {f: paso_del_arco(f)[0] if 20 <= f <= 32 else p for f, p in v.items()})
    graba(capsula, "rotation_euler",
          {f: (0, 0, deg(paso_del_arco(f)[1]) if 20 <= f <= 32 else 0.0) for f in v})
    visible(ve, (4, 32))
    v = guion(0.0, (11, 18, -SUBE, dict(previo=0.02, pasa=0.09)), (33, 0.0))
    graba(brazo, "rotation_euler", {f: (0, deg(x), 0) for f, x in v.items()})
    temblores(poste, (13, 18, 2.5))
    temblores(servidor, (25, 29, 1.5))
    visible(piloto, (26, 32))

    # `queda`: la ficha va del portátil de delante a la bandeja del conmutador, y no sigue.
    temblores(portatiles[1], (33, 38, (4, 3, 0)))
    ve = group("Ficha a la vista", par)
    ficha = hacer_ficha(ve, cfg.get("angle", CAMERA[2]) - ESC)
    graba(ficha, "location", guion(FICHA_SALE, (34, 39, FICHA_TECLADO, dict(previo=0, pasa=0.25)),
                                   (42, 47, FICHA_BANDEJA, 0.55)))
    visible(ve, (34, FIN))
    temblores(mata, (5, 9, (3, 5, 0)), (23, 28, (4, 6, 0)), (46, 51, (3, 4, 0)))
    return dict(ACCIONES)
