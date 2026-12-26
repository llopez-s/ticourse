"""La esclusa: la zona protegida entre dos barreras, una hacia la Red SARA y otra hacia la red de la comunidad.

Una cámara menta pálido, en corte, entre dos compuertas ámbar de guillotina abiertas en abanico, con contrapesos,
volante y semáforo. Dentro, tres armarios de servicios y un vigilante con linterna. A la izquierda, la esfera de la Red
SARA; a la derecha, el palacete de la comunidad o, en la última acción, el ayuntamiento. No hay letras ni cifras.

- `zona`: la caja cian entra por la izquierda, la compuerta cae detrás, el vigilante la revisa, y solo entonces sube la
  derecha y la caja sale al palacete. Nunca hay dos compuertas subidas.
- `tuneles`: por la compuerta izquierda salen tres tubos de acero hasta tres edificios y en cada uno se cierra un
  candado cian. La furgoneta del operador pasa por delante y su técnico no puede mirar dentro.
- `aviso`: un camino de losas crece desde la compuerta derecha hasta el ayuntamiento, que enciende las ventanas, iza un
  banderín menta y hace sonar la campana.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  zona     1 sube la compuerta izquierda, entra la caja y la hoja cae detrás (golpe en 10)      reposo 14
          15 el vigilante se inclina con la linterna; la caja salta y da una vuelta entera      reposo 22-23
          24 sube la compuerta derecha y la caja sale; el palacete bota al recibirla (29)       reposo 32-34
  tuneles 35 tres tubos salen en cadena y tocan cada edificio, que bota (39, 41 y 43)           reposo 46
          47 caen tres candados cian en cadena (50, 52 y 54) y se cierran                       reposo 57-58
          59 la furgoneta arranca y frena ante los tubos; el técnico se asoma, busca y niega    reposo 64-66
  aviso   67 caen las losas del camino, en cadena, hasta la puerta; el ayuntamiento bota (74)   reposo 77-78
          79 se encienden las cinco ventanas y sube el banderín menta                           reposo 84-85
          86 la campana se balancea, el edificio bota y el vigilante levanta los brazos         reposo 91-94

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, golpe, sacude, valores_cae, valores_gesto
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.4, 1.25, 16, 18)
ACCIONES = dict(zona=[1, 34], tuneles=[35, 66], aviso=[67, 94])
EXTREMOS = [4, 26, 29, 87]
# La caja, ya en la cámara; los tubos y candados, puestos; el ayuntamiento, a la vista desde el corte.
LATE_ANCHORS = {"zona": 10, "tubos": 43, "tuneles": 53, "ayuntamiento": 67, "aviso": 67}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "barrera1": (-1.8617, -0.5506, 3.16),
    "barrera2": (1.1499, -0.0196, 3.16),
    "camara": (-0.512, 0.6002, 1.72),
    "tubos": (-2.1609, -0.4573, 1.3329),
    "ayuntamiento": (2.0408, -0.2291, 1.36),
    "zona": (-0.2654, -0.7982, 0.7),
    "tuneles": (-1.6379, -2.2283, 0.98),
    "aviso": (2.2169, -0.0762, 2.36),
    "foco": (-0.2781, -0.1506, 1.31),
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["aviso"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 10  # giro de la escena en el mundo
GIRO = CAMERA[2] - ESC

AMBAR, AMBAR_2, NEGRO = "#c98a1e", "#a86f12", "#1d2229"
MENTA, MENTA_2, MENTA_3 = "#cdeee0", "#a5d9c6", "#7fbfa9"
ACERO, ACERO_2, ACERO_3 = "#8496a6", "#56677a", "#b9c7d2"
PIEDRA, PIEDRA_2 = "#d8d2c4", "#b9b1a0"
CIAN, CIAN_2 = "#27bfd2", "#1791a3"
SALVIA, SALVIA_2, COBRE = "#7fa08a", "#5f7f6b", "#b8683c"
OCRE, OCRE_2, OCRE_3 = "#d9a648", "#b98330", "#f0cf8a"
MARINO, MARINO_2, CASCO = "#1f3a6b", "#142848", "#f2c230"
MARFIL, LUZ = "#f7efdc", "#ffe39a"

# La cámara: centro `CX`; cada compuerta gira 45 grados y enseña su cara exterior a la cámara.
CX = -0.4
PUERTA = {-1: (CX - 1.43, -0.12), 1: (CX + 1.43, -0.12)}
ALTO_HOJA, SUBE = 1.3, 1.36
DENTRO = (CX, -0.44)
ESFERA = (-2.7, 0.24)
SEDE = (2.17, -0.18)
# Los tres tubos: desplazamiento en la boca, altura y edificio (sitio y alto).
TUBOS = ((-0.36, 1.06, (-2.62, -0.66), 0.58), (0.0, 0.86, (-2.02, -1.5), 0.52), (0.36, 0.66, (-1.1, -1.9), 0.46))
SALEN = cadena(3, 36, 2)
CIERRAN = cadena(3, 47, 2)
LOSAS = ((1.32, -0.44, 45), (1.62, -0.84, 32), (2.06, -1.1, 6), (2.24, -0.78, 0))
CAEN = cadena(4, 68, 1)
ESCALA = 0.95
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto. Con un tercer dato, acelera
    hasta el golpe."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for a, b in zip(hitos, hitos[1:]):
            if f == b[0]:
                return b[1]
            if f < b[0]:
                t = (f - a[0]) / (b[0] - a[0])
                return mezcla(a[1], b[1], t * t if len(b) > 2 else (1 - cos(pi * t)) / 2)
        return hitos[-1][1]
    return valor


def en_puerta(lado, p):
    """Un punto de la compuerta (x a lo ancho, -y hacia fuera) en la escena."""
    return suma((*gira(p[:2], 45 * lado), p[2]), (*PUERTA[lado], S))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Altura de cada hoja. La izquierda está subida en todo `tuneles`.
HOJA = {
    -1: pista((1, 0.0), (4, SUBE + 0.05), (5, SUBE), (7, SUBE), (10, 0.0, "cae"), (11, 0.05), (12, 0.0),
              (34, 0.0), (35, SUBE), (66, SUBE), (67, 0.0)),
    1: pista((1, 0.0), (23, 0.0), (26, SUBE + 0.05), (27, SUBE), (34, SUBE), (35, 0.0)),
}
FUERA = (*suma(PUERTA[-1], (-0.55, -0.6)), 0.0)
ANTE = (*suma(PUERTA[-1], (-0.63, -0.68)), 0.0)
RECIBE = (1.72, -1.04, 0.0)
CAJA = pista((1, FUERA), (3, ANTE), (6, (*PUERTA[-1], 0.0)), (9, (DENTRO[0] + 0.07, DENTRO[1], 0.0)),
             (11, (*DENTRO, 0.0)), (15, (*DENTRO, 0.0)), (17, (*DENTRO, 0.2)), (19, (*DENTRO, 0.0), "cae"),
             (23, (*DENTRO, 0.0)), (25, (DENTRO[0] - 0.12, DENTRO[1], 0.0)), (27, (*PUERTA[1], 0.0)), (29, RECIBE))
CAJA_G = pista((1, -45.0), (6, -45.0), (9, 0.0), (15, 0.0), (16, -14.0), (19, 366.0), (21, 360.0), (25, 360.0),
               (27, 405.0), (29, 372.0))
FURGO = pista((35, 1.12), (58, 1.12), (59, 1.18), (62, -0.15), (63, -0.08))
CURIOSO = pista((35, -0.42), (59, -0.42), (62, 0.06), (63, 0.0))


def bote(*poses, k=0.13):
    """Escala de una pieza que recibe un golpe en cada pose: se aplasta, se estira y se asienta."""
    fases = (1.0, -0.85, 0.35)
    def valor(f):
        for p in poses:
            if 0 <= f - p < len(fases):
                q = k * fases[f - p]
                return 1 + q / 2, 1 + q / 2, 1 - q
        return 1.0, 1.0, 1.0
    return valor


def tubo(i):
    """(origen, dirección, largo) del tubo `i`, de dentro de la cámara a la caja del tejado de su edificio."""
    dx, z, sitio, alto = TUBOS[i]
    a = en_puerta(-1, (dx, 0.12, z))
    d = (sitio[0] - a[0], sitio[1] - a[1], S + alto + 0.22 - a[2])
    return a, d, hypot(*d) - 0.18


def en_tubo(i, t):
    a, d, largo = tubo(i)
    return tuple(p + q / hypot(*d) * largo * t for p, q in zip(a, d))


def sitio_candado(i):
    (x, y), alto = TUBOS[i][2:]
    return x + 0.02, y - 0.31, S + alto - 0.1


# El vigilante: junto a la caja, mirándola; en los cortes, hacia la cámara.
VIGIA = (CX + 0.5, 0.08)
RUMBO = pista((1, -70.0), (4, -70.0), (8, -46.0), (23, -46.0), (26, 40.0), (34, 40.0), (35, -30.0), (66, -30.0),
              (67, 40.0), (94, 40.0))
CABEZA = pista((1, (0, 0, 0)), (14, (0, 0, 0)), (16, (16, 0, 0)), (19, (16, 0, 0)), (21, (0, 0, 0)), (28, (0, 0, 0)),
               (29, (14, 0, 0)), (30, (0, 0, 0)), (47, (0, 0, 0)), (50, (12, 0, -20)), (54, (12, 0, 10)),
               (57, (0, 0, 0)), (66, (0, 0, 0)), (79, (0, 0, 0)), (81, (-14, 0, 12)), (94, (-14, 0, 12)))
INCLINA = pista((1, 0.0), (14, 0.0), (16, 15.0), (19, 15.0), (21, 0.0))
BAJA = {s: (s * 0.31, -0.08, 0.46) for s in (-1, 1)}
MANOS = {
    -1: pista((1, BAJA[-1]), (25, BAJA[-1]), (28, (-0.6, -0.2, 0.98)), (34, (-0.6, -0.2, 0.98)), (35, BAJA[-1]),
              (85, BAJA[-1]), (88, (-0.56, -0.12, 1.3)), (90, (-0.52, -0.12, 1.24)), (94, (-0.52, -0.12, 1.24))),
    1: pista((1, (0.3, -0.24, 0.62)), (14, (0.3, -0.24, 0.62)), (16, (0.16, -0.36, 1.2)), (19, (0.16, -0.36, 1.2)),
             (21, (0.3, -0.24, 0.62)), (85, (0.3, -0.24, 0.62)), (88, (0.56, -0.12, 1.3)), (90, (0.52, -0.12, 1.24)),
             (94, (0.52, -0.12, 1.24))),
}
FOCO = pista((14, 0.0), (16, -16.0), (17, 18.0), (19, -8.0), (21, 0.0))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = tuple(q - h for q, h in zip(MANOS[lado](f), (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, hypot(*d) / BRAZO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        barrera1=en_puerta(-1, (0, -0.14, 2.8)),
        barrera2=en_puerta(1, (0, -0.14, 2.8)),
        camara=(CX, 0.68, S + 1.36),
        tubos=en_tubo(0, 0.4),
        ayuntamiento=(SEDE[0] - 0.2, SEDE[1] - 0.4, S + 1.0),
        zona=(DENTRO[0], DENTRO[1] - 0.3, S + 0.34),
        tuneles=suma(sitio_candado(1), (0, -0.1, 0.2)),
        aviso=(SEDE[0], SEDE[1] - 0.28, S + 2.0),
        foco=(CX + 0.1, -0.1, S + 0.95),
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


def en_grados(ob, valor):
    graba(ob, "rotation_euler", lambda f: tuple(deg(v) for v in valor(f)))


def limites(ob, campo, reposo):
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def cae_en(ob, inicio, fin, desde, hasta):
    """La caída de `gestos.cae`, con la espera arriba y el reposo abajo en todas las acciones."""
    sitios, formas = (dict(v) for v in valores_cae(inicio, fin, desde, hasta))
    graba(ob, "location", lambda f: sitios.get(f, desde if f < inicio else hasta))
    graba(ob, "scale", lambda f: formas.get(f, (1, 1, 1)))


# La esclusa ------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Suelo de piedra con juntas y, dentro de la esclusa, losa menta con raya de seguridad."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, PIEDRA, 0.004, n=112)
    for i in range(4):
        y = -2.2 + i * 0.7
        box(escena, (0, y, S + 0.001), (2 * (2.58 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), PIEDRA_2, 0.001)
    box(escena, (CX, -0.02, S + 0.02), (1.92, 1.52, 0.04), MENTA, 0.01)
    box(escena, (CX, 0.53, S + 0.019), (3.84, 0.42, 0.038), MENTA, 0.01)
    for s in (-1, 1):
        x, y = suma(PUERTA[s], (-s * 0.18, 0.18))
        box(escena, (x, y, S + 0.018), (1.36, 0.5, 0.036), MENTA, 0.01, (0, 0, deg(45 * s)))
    box(escena, (CX, -0.79, S + 0.022), (1.96, 0.07, 0.05), AMBAR, 0.012)
    for i in range(8):
        box(escena, (CX - 0.84 + i * 0.24, -0.79, S + 0.024), (0.1, 0.075, 0.05), NEGRO, 0.006)


def hacer_camara(escena):
    """Muro del fondo en corte: paneles con remaches, ojo de buey de latón, tubería y tres armarios de servicios."""
    y = 0.8
    box(escena, (CX, y, S + 0.85), (3.94, 0.14, 1.7), MENTA, 0.03)
    box(escena, (CX, y, S + 1.73), (4.02, 0.22, 0.09), PORCELANA, 0.025)
    box(escena, (CX, y - 0.08, S + 0.09), (3.86, 0.05, 0.12), MENTA_3, 0.012)
    for s in (-1, 1):
        box(escena, (CX + s * 1.93, 0.58, S + 0.85), (0.12, 0.44, 1.7), MENTA_2, 0.03)
        for x in (0.62, 1.32):
            box(escena, (CX + s * x, y - 0.078, S + 0.9), (0.06, 0.03, 1.5), MENTA_3, 0.01)
    ring(escena, (CX, y - 0.09, S + 1.32), 0.26, 0.045, brass(), rot=FRONT)
    cyl(escena, (CX, y - 0.085, S + 1.32), 0.24, 0.03, CELESTE, 0.008, FRONT)
    box(escena, (CX, y - 0.11, S + 1.32), (0.48, 0.02, 0.035), brass(), 0.008)
    box(escena, (CX, y - 0.11, S + 1.32), (0.035, 0.02, 0.48), brass(), 0.008)
    for s in (-1, 1):
        line(escena, [(CX + s * 0.34, y - 0.12, S + 1.32), (CX + s * 1.0, y - 0.12, S + 1.32),
                      (CX + s * 1.0, y - 0.12, S + 0.7)], 0.03, ACERO)
    for i, color in enumerate((CELESTE, CIAN_2, MENTA_3)):
        a = group("Armario", escena, (CX - 0.86 + i * 0.86, 0.53, S + 0.04))
        box(a, (0, 0, 0.36), (0.6, 0.34, 0.68), PORCELANA, 0.035)
        box(a, (0, 0, 0.71), (0.64, 0.38, 0.05), color, 0.018)
        box(a, (0, -0.175, 0.35), (0.5, 0.02, 0.54), NIEBLA, 0.008)
        for k in range(2):
            box(a, (-0.05, -0.19, 0.48 - k * 0.2), (0.34, 0.02, 0.12), CARA, 0.008)
            ball(a, (0.19, -0.19, 0.48 - k * 0.2), 0.026, lit(co, 1.2), n=12)


def hacer_compuerta(escena, lado):
    """Marco de acero con raíles, semáforo y dos contrapesos, y la hoja ámbar con franjas negras y volante."""
    g = group("Compuerta", escena, (*PUERTA[lado], S), (0, 0, deg(45 * lado)))
    for s in (-1, 1):
        box(g, (s * 0.65, 0, 1.38), (0.15, 0.24, 2.76), ACERO_2, 0.03)
        box(g, (s * 0.65, -0.13, 1.38), (0.05, 0.03, 2.5), brass(), 0.008)
        box(g, (s * 0.65, 0, 0.06), (0.24, 0.34, 0.12), ACERO, 0.025)
        cyl(g, (s * 0.47, -0.02, 2.93), 0.1, 0.09, brass(), 0.02, FRONT, n=32)
        cyl(g, (s * 0.47, -0.075, 2.93), 0.04, 0.03, ACERO_2, 0.008, FRONT, n=20)
        peso = group("Contrapeso", g, (s * 0.65, -0.18, 2.3))
        box(peso, Z, (0.19, 0.11, 0.36), ACERO_3, 0.025)
        graba(peso, "location", lambda f, s=s: (s * 0.65, -0.18, 2.36 - HOJA[lado](f) * 1.35))
    box(g, (0, 0, 2.8), (1.5, 0.28, 0.17), ACERO, 0.035)
    box(g, (0, 0, 0.045), (1.16, 0.26, 0.03), NEGRO, 0.008)
    # Semáforo: ámbar con la hoja bajada, menta con la hoja subida.
    cyl(g, (0, -0.02, 2.99), 0.15, 0.12, ACERO_2, 0.02, FRONT, n=40)
    for color, sube in ((lit(amber, 1.4), False), (lit(mint, 1.6), True)):
        luz = group("Semáforo", g, (0, -0.09, 2.99))
        ball(luz, Z, (0.115, 0.05, 0.115), color, n=24)
        graba(luz, "scale", lambda f, sube=sube: (1, 1, 1) if (HOJA[lado](f) > 0.3) == sube else (HIDE,) * 3)
    h = group("Hoja", g)
    box(h, (0, 0, ALTO_HOJA / 2), (1.14, 0.12, ALTO_HOJA), AMBAR, 0.03)
    for z, alto in ((0.15, 0.26), (1.17, 0.2)):
        box(h, (0, -0.062, z), (1.1, 0.02, alto), OCRE_3, 0.006)
        for i in range(5):  # franjas inclinadas; los listones tapan sus puntas
            box(h, (-0.42 + i * 0.21, -0.072, z), (0.09, 0.016, alto * 1.12), NEGRO, 0.003, (0, deg(32), 0))
        for d in (-1, 1):
            box(h, (0, -0.075, z + d * (alto / 2 + 0.02)), (1.12, 0.045, 0.05), AMBAR_2, 0.012)
    for s in (-1, 1):
        for k in range(2):
            ball(h, (s * 0.5, -0.064, 0.44 + k * 0.48), 0.027, brass(), n=12)
        box(h, (s * 0.36, -0.07, 0.68), (0.05, 0.03, 0.6), AMBAR_2, 0.012)
    v = group("Volante", h, (0, -0.1, 0.68))
    ring(v, Z, 0.23, 0.032, brass(), rot=FRONT)
    for a in (0, 60, 120):
        box(v, Z, (0.44, 0.03, 0.04), brass(), 0.01, (0, deg(a), 0))
    cyl(v, (0, -0.02, 0), 0.07, 0.06, ACERO_2, 0.015, FRONT, n=24)
    graba(h, "location", lambda f: (0, 0, HOJA[lado](f) + 0.03))
    en_grados(v, lambda f: (0, lado * 150 * HOJA[lado](f), 0))
    return g


def hacer_red(escena):
    """La esfera de la Red SARA sobre su columna, con anillos de latón que giran."""
    x, y = ESFERA
    cyl(escena, (x, y, S + 0.05), 0.24, 0.1, ACERO_2, 0.025, n=40)
    cyl(escena, (x, y, S + 0.5), 0.07, 0.9, ACERO_3, 0.02, n=28, top=0.055)
    cyl(escena, (x, y, S + 0.95), 0.13, 0.05, brass(), 0.015, n=32)
    e = group("Esfera", escena, (x, y, S + 1.28))
    ball(e, Z, 0.24, PORCELANA, n=40)
    giro = group("Anillos", e)
    for a, b in ((62, 0), (-50, 30)):
        ring(giro, Z, 0.3, 0.022, brass(), rot=(deg(a), deg(b), 0))
    for a in (20, 140, 260):
        ball(giro, (0.23 * cos(deg(a)), 0.23 * sin(deg(a)), 0.04), 0.05, lit(co, 1.4), n=14)
    vuelta = pista((1, 0.0), (9, 150.0), (34, 150.0), (35, 0.0), (45, 230.0), (66, 230.0), (67, 0.0), (75, 90.0))
    en_grados(giro, lambda f: (0, 0, vuelta(f)))
    alto = pista((1, 0.0), (4, 0.12), (7, 0.0), (34, 0.0), (35, 0.0), (38, 0.14), (42, 0.0))
    graba(e, "location", lambda f: (x, y, S + 1.28 + alto(f)))


# Personas y vehículos --------------------------------------------------------------------------------


def hacer_vigilante(escena):
    """Vigilante de uniforme azul gris con gorra y linterna."""
    azul, piel = "#6d86a3", "#c98d63"
    raiz = group("Vigilante", escena, (*VIGIA, S + 0.04))
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.08), ink, 0.035)
    t = group("Tronco", c, (0, 0, 0.46))
    alto = group("Torso", t, (0, 0, -0.46))
    cyl(alto, (0, 0, 0.68), 0.22, 0.46, azul, 0.08, top=0.18)
    cyl(alto, (0, 0, 0.48), 0.226, 0.05, ink, 0.012)
    box(alto, (0, -0.222, 0.48), (0.08, 0.02, 0.05), brass(), 0.008)
    box(alto, (0.09, -0.2, 0.78), (0.07, 0.02, 0.08), brass(), 0.01)
    cyl(alto, (0, 0, 0.94), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", alto, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, azul)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, azul, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(rims), 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    n = group("Cabeza", alto, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.05, 0.17), (0.205, 0.17, 0.19), "#3a2a26")
    cyl(n, (0, 0.01, 0.31), 0.19, 0.12, CARA, 0.03, n=36, top=0.215)
    box(n, (0, -0.2, 0.265), (0.28, 0.16, 0.03), ink, 0.014, (deg(10), 0, 0))
    ball(n, (0, -0.195, 0.33), (0.035, 0.02, 0.035), brass(), n=12)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    en_grados(c, lambda f: (0, 0, RUMBO(f)))
    en_grados(t, lambda f: (INCLINA(f), 0, 0))
    en_grados(n, CABEZA)
    # La linterna va en la mano derecha; el haz solo existe mientras revisa.
    li = group("Linterna", alto)
    cyl(li, (0, 0, -0.04), 0.045, 0.24, NEGRO, 0.012, n=20)
    cyl(li, (0, 0, -0.19), 0.085, 0.09, brass(), 0.012, n=24, top=0.05)
    cyl(li, (0, 0, -0.24), 0.075, 0.015, lit(LUZ, 2.0), 0.003, n=24)
    haz = group("Haz", li, (0, 0, -0.25))
    cyl(haz, (0, 0, -0.17), 0.2, 0.32, lit(LUZ, 1.1), 0.004, n=32, top=0.075)
    graba(li, "location", lambda f: MANOS[1](f))
    vuelco = pista((1, -64.0), (14, -64.0), (16, -38.0), (19, -38.0), (21, -64.0))
    en_grados(li, lambda f: (vuelco(f), FOCO(f), 0))
    visible(haz, (16, 19))


def hacer_caja(escena):
    """La trama: caja cian con los cantos claros y una estrella de latón en la tapa."""
    ve = group("Caja a la vista", escena)
    g = group("Caja", ve)
    forma = group("Forma", g)
    m = 0.54
    box(forma, (0, 0, m / 2 + 0.01), (m, m, m), CIAN, 0.04)
    for s in (-1, 1):
        for z in (0.035, m - 0.015):
            box(forma, (0, s * m / 2, z), (m + 0.03, 0.05, 0.05), PORCELANA, 0.015)
            box(forma, (s * m / 2, 0, z), (0.05, m + 0.03, 0.05), PORCELANA, 0.015)
        for d in (-1, 1):
            box(forma, (s * m / 2, d * m / 2, m / 2), (0.05, 0.05, m), PORCELANA, 0.015)
        box(forma, (0, s * (m / 2 + 0.008), m / 2), (0.24, 0.02, 0.16), CARA, 0.006)
        for k in (-1, 1):
            box(forma, (0, s * (m / 2 + 0.02), m / 2 + k * 0.035), (0.17, 0.012, 0.024), NIEBLA, 0.004)
    cyl(forma, (0, 0, m + 0.03), 0.12, 0.03, brass(), 0.008, n=5)
    graba(g, "location", lambda f: suma(CAJA(f), (0, 0, S + 0.045)) if f > 5 else suma(CAJA(f), (0, 0, S)))
    en_grados(g, lambda f: (0, 0, CAJA_G(f)))
    graba(forma, "scale", bote(10, 19, 29))
    visible(ve, (1, 34))


def hacer_furgoneta(escena):
    """Furgoneta azul marino del operador, con antena, escalera y un técnico de casco amarillo que se asoma."""
    ve = group("Furgoneta a la vista", escena)
    g = group("Furgoneta", ve)
    chapa = group("Carrocería", g)
    box(chapa, (0.16, 0, 0.37), (0.84, 0.46, 0.5), MARINO, 0.06)
    box(chapa, (-0.4, 0, 0.28), (0.34, 0.45, 0.32), MARINO, 0.07)
    box(chapa, (-0.29, 0, 0.47), (0.2, 0.4, 0.22), CARA, 0.05, (0, deg(24), 0))
    box(chapa, (0.14, -0.235, 0.36), (0.66, 0.02, 0.1), CASCO, 0.008)
    box(chapa, (-0.31, -0.232, 0.43), (0.15, 0.02, 0.13), CELESTE, 0.01)
    box(chapa, (0.0, 0, 0.13), (1.14, 0.48, 0.07), ACERO_2, 0.02)
    ball(chapa, (-0.565, -0.14, 0.26), (0.03, 0.05, 0.05), lit(LUZ, 1.6), n=14)
    box(chapa, (0.42, 0, 0.64), (0.2, 0.4, 0.05), ACERO_3, 0.012)
    cyl(chapa, (0.06, 0, 0.63), 0.17, 0.05, ACERO_3, 0.012, n=32)
    ruedas = []
    for x in (-0.34, 0.34):
        for y in (-0.22, 0.22):
            r = group("Rueda", g, (x, y, 0.115))
            cyl(r, Z, 0.115, 0.09, ink, 0.02, FRONT, n=28)
            cyl(r, (0, -0.045, 0), 0.055, 0.02, ACERO_3, 0.006, FRONT, n=5)
            ruedas.append(r)
    t = group("Técnico", g, (0.06, 0, 0.62))
    cyl(t, (0, 0, 0.02), 0.13, 0.24, MARINO_2, 0.03, n=28, top=0.11)
    mira = group("Mirada", t, (0, 0, 0.16))
    ball(mira, (0, 0, 0.1), 0.14, "#e0a67c", n=24)
    ball(mira, (0, 0.01, 0.16), (0.155, 0.155, 0.115), CASCO, n=28)
    cyl(mira, (0, -0.03, 0.135), 0.18, 0.02, CASCO, 0.006, n=32)
    for s in (-1, 1):  # prismáticos
        cyl(mira, (s * 0.055, -0.17, 0.09), 0.045, 0.14, NEGRO, 0.012, FRONT, n=20)
        cyl(mira, (s * 0.055, -0.245, 0.09), 0.036, 0.012, CELESTE, 0.003, FRONT, n=20)
    graba(g, "location", lambda f: (FURGO(f), -2.16, S))
    for r in ruedas:
        en_grados(r, lambda f: (0, (FURGO(f) - 1.12) * 480, 0))
    cabeceo = pista((35, 0.0), (58, 0.0), (59, 4.0), (60, 4.0), (61, -7.0), (62, 2.0), (63, 0.0))
    en_grados(chapa, lambda f: (0, cabeceo(f), 0))
    graba(t, "location", lambda f: (0.06, 0, 0.62 + CURIOSO(f)))
    niega = pista((35, -40.0), (61, -40.0), (62, 25.0), (63, -50.0), (64, -35.0))
    en_grados(mira, lambda f: (0, 0, niega(f)))
    visible(ve, (35, 66))


# Los túneles -----------------------------------------------------------------------------------------


def hacer_candado(escena, i, giro):
    """Candado cian que cae sobre su tubo; el arco se cierra después del golpe."""
    ve = group("Candado a la vista", escena)
    g = group("Candado", ve, Z, (0, 0, deg(giro)))
    box(g, (0, 0, 0.19), (0.5, 0.17, 0.38), brass(CIAN), 0.05)
    box(g, (0, -0.08, 0.19), (0.41, 0.03, 0.29), CIAN_2, 0.03)
    cyl(g, (0, -0.1, 0.23), 0.06, 0.02, CARA, 0.006, FRONT, n=24)
    box(g, (0, -0.1, 0.14), (0.042, 0.02, 0.13), CARA, 0.006)
    arco = group("Arco", g, (0, 0, 0.4))
    ring(arco, (0, 0, 0.05), 0.155, 0.04, brass(rims), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(arco, (s * 0.155, 0, 0.0), 0.04, 0.14, brass(rims), 0.01, n=20)
    a, (x, y, z) = CIERRAN[i], sitio_candado(i)
    cae_en(g, a, a + 5, (x, y, z + 0.85), (x, y, z))
    toca = golpe(a, a + 5)
    cierra = pista((35, 0.15), (toca, 0.15), (toca + 2, 0.0, "cae"), (66, 0.0))
    graba(arco, "location", lambda f: (0, 0, 0.4 + cierra(f)))
    visible(ve, (a, 66))


def hacer_tuneles(escena, giro):
    """Tres edificios pequeños y sus tubos de acero, que crecen desde la compuerta con una brida en la punta."""
    for i, (_, z, (x, y), alto) in enumerate(TUBOS):
        llega = SALEN[i] + 3
        ve = group("Edificio a la vista", escena)
        e = group("Edificio", ve, (x, y, S), (0, 0, deg(GIRO)))
        color, techo = ((MARFIL, OCRE_2), (NIEBLA, MARINO), ("#e9d3cf", "#7d2f3f"))[i]
        box(e, (0, 0, alto / 2), (0.5, 0.42, alto), color, 0.03)
        box(e, (0, 0, alto + 0.03), (0.58, 0.5, 0.07), techo, 0.02)
        box(e, (0, 0, alto + 0.21), (0.32, 0.32, 0.3), ACERO_2, 0.04)
        box(e, (0, 0, 0.03), (0.56, 0.48, 0.06), PIEDRA_2, 0.012)
        for s in (-1, 1):
            box(e, (s * 0.15, -0.215, 0.24), (0.12, 0.02, 0.15), CARA, 0.008)
        box(e, (0, -0.215, 0.15), (0.12, 0.02, 0.2), techo, 0.008)
        graba(e, "scale", bote(llega, golpe(CIERRAN[i], CIERRAN[i] + 5)))
        visible(ve, (35, 66))

        a, d, largo = tubo(i)
        ve = group("Tubo a la vista", escena)
        g = group("Tubo", ve, a, apunta(d))
        cede = {golpe(CIERRAN[i], CIERRAN[i] + 5) + k: dz for k, dz in enumerate((-0.09, 0.06, -0.02))}
        graba(g, "location", lambda f, a=a, cede=cede: suma(a, (0, 0, cede.get(f, 0.0))))
        crece = pista((35, 0.12), (SALEN[i], 0.12), (llega, largo, "cae"), (66, largo))
        cano = group("Caño", g)
        cyl(cano, (0, 0, -0.5), 0.125, 1.0, ACERO, 0.004, n=36)
        punta = group("Brida", g)
        cyl(punta, (0, 0, 0.05), 0.18, 0.07, ACERO_3, 0.018, n=36)
        medio = group("Abrazadera", g)
        cyl(medio, Z, 0.155, 0.08, CELESTE, 0.018, n=36)
        graba(cano, "scale", lambda f, c=crece: (1, 1, c(f)))
        graba(punta, "location", lambda f, c=crece: (0, 0, -c(f)))
        graba(medio, "location", lambda f, c=crece: (0, 0, -0.42 * c(f)))
        visible(ve, (35, 66))
        hacer_candado(escena, i, giro)


# El lado de la comunidad -----------------------------------------------------------------------------


def hacer_palacete(escena):
    """Palacete salvia de la comunidad: soportal, ventanas con arco, balaustrada y cúpula de cobre."""
    ve = group("Palacete a la vista", escena)
    g = group("Palacete", ve, (*SEDE, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.05), (1.12, 0.74, 0.1), PIEDRA_2, 0.02)
    box(g, (0, 0, 0.52), (0.98, 0.62, 0.88), SALVIA, 0.03)
    box(g, (0, 0, 0.98), (1.08, 0.72, 0.08), MARFIL, 0.02)
    box(g, (0, -0.315, 0.54), (0.98, 0.03, 0.04), MARFIL, 0.01)
    for x in (-0.34, 0.34):
        for z in (0.32, 0.74):
            box(g, (x, -0.315, z), (0.19, 0.03, 0.25), MARFIL, 0.012)
            box(g, (x, -0.33, z), (0.13, 0.02, 0.19), CARA, 0.008)
    box(g, (0, -0.33, 0.3), (0.28, 0.05, 0.42), MARFIL, 0.015)
    box(g, (0, -0.355, 0.28), (0.2, 0.03, 0.36), "#6b4630", 0.01)
    box(g, (0, -0.33, 0.76), (0.2, 0.03, 0.24), CARA, 0.01)
    for i in range(4):
        box(g, (-0.48 + i * 0.32, -0.31, 1.07), (0.07, 0.07, 0.13), MARFIL, 0.014)
    box(g, (0, -0.31, 1.08), (1.0, 0.03, 0.05), MARFIL, 0.01)
    cu = group("Cúpula", g, (0, 0.04, 1.02))
    cyl(cu, (0, 0, 0.12), 0.27, 0.24, SALVIA_2, 0.02, n=40)
    for i in range(4):
        t = -pi / 2 + (i - 1.5) * pi / 5
        box(cu, (0.265 * cos(t), 0.265 * sin(t), 0.13), (0.06, 0.06, 0.15), MARFIL, 0.012)
    cyl(cu, (0, 0, 0.255), 0.31, 0.04, MARFIL, 0.012, n=40)
    ball(cu, (0, 0, 0.27), (0.28, 0.28, 0.3), brass(COBRE), n=40)
    cyl(cu, (0, 0, 0.6), 0.035, 0.12, brass(), 0.01, n=16)
    ball(cu, (0, 0, 0.69), 0.045, brass(), n=16)
    graba(g, "scale", bote(29, k=0.12))
    visible(ve, (1, 66))


def hacer_ayuntamiento(escena):
    """Casa consistorial ocre: soportales, balcón, torre con reloj, campana grande y un mástil con banderín."""
    ve = group("Ayuntamiento a la vista", escena)
    g = group("Ayuntamiento", ve, (*SEDE, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.04), (1.22, 0.82, 0.08), PIEDRA_2, 0.02)
    box(g, (0, 0.06, 0.6), (1.08, 0.58, 1.08), OCRE, 0.03)
    box(g, (0, -0.24, 0.29), (1.0, 0.04, 0.42), CARA, 0.01)
    for i in range(4):  # soportales
        x = -0.48 + i * 0.32
        box(g, (x, -0.33, 0.27), (0.09, 0.09, 0.4), MARFIL, 0.018)
        if i < 3:
            ring(g, (x + 0.16, -0.33, 0.4), 0.115, 0.03, MARFIL, a0=0, a1=pi, rot=FRONT)
    box(g, (0, -0.28, 0.56), (1.12, 0.24, 0.08), OCRE_3, 0.02)
    for i in range(6):  # balcón
        cyl(g, (-0.48 + i * 0.192, -0.375, 0.655), 0.014, 0.12, ink, 0.003, n=8)
    box(g, (0, -0.375, 0.72), (1.02, 0.04, 0.03), ink, 0.008)
    box(g, (0, 0.04, 1.16), (1.2, 0.7, 0.08), MARFIL, 0.02)
    box(g, (0, 0.04, 1.23), (1.06, 0.58, 0.08), "#b5533c", 0.03)
    luces = [(-0.34, -0.245, 0.9), (0, -0.245, 0.9), (0.34, -0.245, 0.9)]
    for x, y, z in luces:
        box(g, (x, y, z), (0.24, 0.03, 0.36), MARFIL, 0.012)
        box(g, (x, y - 0.015, z), (0.18, 0.02, 0.3), CARA, 0.008)
    # Torre: reloj con agujas y campanario abierto.
    box(g, (0, -0.02, 1.47), (0.62, 0.49, 0.44), OCRE, 0.025)
    cyl(g, (0, -0.26, 1.48), 0.17, 0.04, MARFIL, 0.01, FRONT, n=40)
    ring(g, (0, -0.28, 1.48), 0.165, 0.022, brass(), rot=FRONT)
    box(g, (0.03, -0.285, 1.5), (0.1, 0.012, 0.022), ink, 0.004, (0, deg(-30), 0))
    box(g, (0, -0.285, 1.53), (0.018, 0.012, 0.12), ink, 0.004)
    box(g, (0, -0.02, 1.72), (0.86, 0.54, 0.07), MARFIL, 0.018)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * 0.37, -0.02 + sy * 0.2, 1.99), (0.075, 0.075, 0.5), OCRE_2, 0.014)
    box(g, (0, -0.02, 2.25), (0.9, 0.56, 0.07), MARFIL, 0.018)
    tejado = group("Tejado", g, (0, -0.02, 2.28), Z, (1.5, 0.92, 1))
    cyl(tejado, (0, 0, 0.11), 0.4, 0.22, "#b5533c", 0.012, (0, 0, deg(45)), n=4, top=0.05)
    ball(g, (0, -0.02, 2.53), 0.05, brass(), n=16)
    encendidas = [group("Ventana encendida", g, p) for p in luces]
    for e in encendidas:
        box(e, (0, -0.032, 0), (0.18, 0.02, 0.3), lit(LUZ, 1.5), 0.008)
        box(e, (0, -0.045, 0), (0.02, 0.012, 0.3), OCRE_2, 0.004)
    for s in (-1, 1):  # faroles bajo los soportales
        e = group("Farol encendido", g, (s * 0.32, -0.29, 0.3))
        box(e, Z, (0.21, 0.02, 0.32), lit(LUZ, 1.2), 0.01)
        encendidas.append(e)
    for e, f in zip(encendidas, cadena(5, 79, 1)):
        visible(e, (f, 94))
    c = group("Campana", g, (0, -0.02, 2.2))
    cyl(c, (0, 0, -0.03), 0.03, 0.08, ACERO_2, 0.008, n=14)
    cyl(c, (0, 0, -0.19), 0.175, 0.28, brass(), 0.03, n=36, top=0.1)
    cyl(c, (0, 0, -0.33), 0.195, 0.045, brass(), 0.015, n=36)
    ball(c, (0, 0, -0.37), 0.05, ACERO_2, n=16)
    sacude(c, 85, 91, (0, 27, 0))
    limites(c, "rotation_euler", Z)
    # Mástil: el banderín está plegado en la base y sube con un pequeño exceso.
    cyl(g, (0.5, -0.12, 1.72), 0.022, 0.98, ACERO_3, 0.006, n=16)
    ball(g, (0.5, -0.12, 2.24), 0.04, brass(), n=14)
    b = group("Banderín", g, (0.5, -0.12, 1.42))
    p = group("Paño", b)
    box(p, (0.19, 0, 0), (0.34, 0.03, 0.34), lit(mint, 0.7), 0.012)
    box(p, (0.19, -0.018, 0), (0.28, 0.012, 0.07), PORCELANA, 0.004)
    iza = dict(valores_gesto(79, 83, (0.5, -0.12, 1.42), (0.5, -0.12, 2.02)))
    graba(b, "location", lambda f: iza.get(f, iza[79] if f < 79 else iza[83]))
    ancho = pista((67, 0.28), (79, 0.28), (82, 1.1), (83, 1.0), (94, 1.0))
    graba(p, "scale", lambda f: (ancho(f), 1, 1))
    graba(g, "scale", bote(74, 81, 86, 88, k=0.1))
    visible(ve, (67, 94))


def hacer_camino(escena):
    """Losas claras con canto cian que caen una tras otra, de la compuerta derecha a la puerta del ayuntamiento."""
    for (x, y, giro), f in zip(LOSAS, CAEN):
        ve = group("Losa a la vista", escena)
        g = group("Losa", ve, Z, (0, 0, deg(giro)))
        box(g, (0, 0, 0.025), (0.46, 0.42, 0.05), lit(CIAN, 0.5), 0.012)
        box(g, (0, 0, 0.055), (0.37, 0.33, 0.03), PORCELANA, 0.01)
        cae_en(g, f, f + 5, (x, y, S + 1.0), (x, y, S))
        visible(ve, (f, 94))


def hacer_contexto(escena):
    """Jardinera y bolardos delante, cuando no pasa la furgoneta."""
    ve = group("Jardinera a la vista", escena)
    g = group("Jardinera", ve, (-1.15, -1.72, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.13), (0.72, 0.3, 0.24), PIEDRA, 0.03)
    box(g, (0, 0, 0.25), (0.78, 0.36, 0.05), PIEDRA_2, 0.015)
    mata = group("Mata", g, (0, 0, 0.26))
    for i, (x, r) in enumerate(((-0.24, 0.15), (-0.02, 0.18), (0.22, 0.14))):
        ball(mata, (x, 0, 0.08), (r, r * 0.85, r), ("#3f8f6c", "#63b184", "#4c9f7a")[i], n=20)
    for inicio in (8, 26, 71):
        sacude(mata, inicio, inicio + 5, (0, 9, 0))
    limites(mata, "rotation_euler", Z)
    for x in (0.1, 0.5):
        cyl(ve, (x, -1.75, S + 0.15), 0.06, 0.3, ACERO_2, 0.015, n=24)
        cyl(ve, (x, -1.75, S + 0.23), 0.064, 0.05, AMBAR, 0.01, n=24)
        ball(ve, (x, -1.75, S + 0.3), 0.06, ACERO_2, n=20)
    visible(ve, (1, 34), (67, 94))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(escena)
    hacer_camara(escena)
    marcos = {s: hacer_compuerta(escena, s) for s in (-1, 1)}
    # El marco tiembla con el golpe de la hoja y con cada tubo que sale.
    for f in (10, 39):
        sacude(marcos[-1], f, f + 4, (0, 2.2, 0))
    sacude(marcos[1], 26, 31, (0, 2.2, 0))
    for s, g in marcos.items():
        limites(g, "rotation_euler", (0, 0, deg(45 * s)))
    hacer_red(escena)
    hacer_vigilante(escena)
    hacer_caja(escena)
    hacer_palacete(escena)
    hacer_tuneles(escena, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_furgoneta(escena)
    hacer_ayuntamiento(escena)
    hacer_camino(escena)
    hacer_contexto(escena)
    return dict(ACCIONES)
