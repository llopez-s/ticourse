"""La ventanilla de atención, en menta y madera (analogía, «imagen · no es el Consorcio»).

Un mostrador de madera con persiana y cajón. Delante, un recinto de valla baja con una puerta baja y un botón gigante
con forma de casilla. Detrás, en alto, una cinta mueve carpetas. Encima del mostrador, un atril y una trituradora; a la
izquierda, la bandeja de revisión con su lámpara.

- `alta`: la vecina pulsa la casilla, cae dentro el visto, se abre la puerta y le llega un sobre. Consentir es un gesto.
- `trabas`: (corte) ya está dentro y quiere salir. La puerta no cede, la mandan al mostrador y le ponen en brazos una
  torre de papeles; la persiana baja. Retirar el consentimiento no puede ser esto.
- `iguala`: (empieza donde acaba `trabas`) sube la persiana, le quitan los papeles y brota un botón gemelo. Lo pulsa una
  vez, el visto se cae de la casilla y la puerta la deja salir.
- `pide`: (corte) pide ver su carpeta, que sale del cajón; una pieza torcida se cambia por la buena; una hoja que sobra
  pasa por la trituradora.
- `opone`: (corte; el atril y la cesta, ya vacíos) levanta la mano, la cinta frena y su carpeta va a la bandeja de
  revisión con luz ámbar. Acaba en ámbar a propósito: se revisa, todavía no está resuelto.

ETAPAS (pose en que empieza cada una; todas acaban quietas, en la pose anterior a la siguiente)
  alta      1 la vecina llega hasta la casilla vacía (10), 11 reposo
           13 la pulsa (16); cae el visto (20) y se enciende en menta, 23 reposo
           25 se abre la puerta (30) y el sobre vuela hasta sus manos (33), 35 reposo
  trabas   37 sacude la puerta, que no cede (40 y 42); la llaman y va al mostrador (48), 49 reposo
           51 sube la torre de papeles (55), golpea el mostrador (57) y acaba en sus brazos (60); baja la persiana (63)
  iguala   67 sube la persiana (69), la torre vuelve detrás del mostrador (75) y brota el botón gemelo (77), 78 reposo
           80 lo pulsa una vez (84); el visto se cae (88), la puerta se abre (89) y ella sale (94), 95 reposo
  pide     97 la empleada pulsa el resorte (99), sale el cajón (102) y la carpeta se abre en el atril (110), 110 reposo
          112 la empleada saca la pieza torcida (115) y encaja la buena (122), 125 reposo
          127 saca la hoja (130), la mete en la trituradora (134) y caen las tiras (138), 139 reposo
  opone   141 la vecina levanta la mano (146) al ver pasar su carpeta por la cinta, 150 reposo
          152 la empleada tira de la cadena (155), la cinta frena y las carpetas se amontonan (158), 161 reposo
          163 el empujador echa la carpeta a la bandeja (168), que se enciende en ámbar, 171 reposo

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, amber, ball, base, box, brass, coral, cyl, gold, group, ice, ink, lit, mint, move, ring, rims, spin, violet,
    zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.2, 1.0, -18, 22)
ACCIONES = dict(alta=[1, 36], trabas=[37, 66], iguala=[67, 96], pide=[97, 140], opone=[141, 174])
# El sobre en sus manos, la torre en sus brazos, el gemelo arriba y la carpeta abierta en el atril.
LATE_ANCHORS = {"alta": 33, "trabas": 63, "iguala": 77, "pide": 110}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casilla": (-1.2589, -0.8001, 0.92),  # el centro de la casilla (siempre)
    "puerta": (-2.0804, -0.4807, 0.66),  # la puerta baja, cerrada
    "cajon": (0.8067, -0.0413, 0.86),  # el frente del cajón (siempre)
    "cinta": (0.8891, 1.6037, 2.5),  # las carpetas en alto (siempre)
    "bandeja": (-0.7828, 1.474, 1.77),  # la bandeja de revisión (siempre; con su carpeta, 168-174)
    "alta": (-0.9025, -1.8232, 1.2),  # el sobre en sus manos (33-36)
    "trabas": (-0.4105, -0.8018, 1.31),  # la torre en sus brazos (63-67)
    "iguala": (-1.0039, 0.5996, 1.38),  # el botón gemelo (77-96)
    "pide": (0.9019, 0.2517, 1.4931),  # la carpeta abierta (110-140)
    "opone": (1.3547, 1.095, 1.92),  # el tirador de la cadena (siempre)
    "foco": (0.0, 0.0, 1.6),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["opone"][1]
ETAPAS = (1, 13, 25, 37, 51, 67, 80, 97, 112, 127, 141, 152, 163)
BORDES = {f for e in ETAPAS for f in (e - 1, e) if f} | {FIN}

MARINO, MARINO_2 = "#1d3f78", "#2b5aa0"
MADERA, MADERA_2, NOGAL = "#a3673b", "#b97a48", "#6b4325"
MENTA, MENTA_2 = "#9fdccb", "#5fb8a3"  # menta pálida, sin luz: es el color de la casa
MARFIL, PAPEL = "#efe1bd", "#f4f1e4"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel
FALLO = "#f0686c"
E = 1.12  # escala de las personas
TARIMA = 0.2

# Mostrador: lados, frente, trasera y tapa.
MX0, MX1, MY0, MY1, TAPA = -0.6, 2.2, 0.25, 0.85, 1.15
DINTEL, PERSIANA = 2.55, 0.46  # bajo del dintel y largo de la persiana bajada
# Recinto: línea de la valla, fondo de los lados, puerta (bisagra y ancho) y alturas.
VALLA_Y, VALLA_X, BISAGRA, PUERTA = -1.05, 2.45, -2.25, 0.84
VALLA_Z, PUERTA_Z = 0.74, 0.94
# Casilla y su gemela: centro y lado.
CASILLA, GEMELA, LADO = (-0.95, VALLA_Y, 0.92), (-1.14, 0.36, 1.38), 0.8
# Cajón y atril con la carpeta: centro de la carpeta abierta, inclinación y tamaño de cada hoja.
CAJON_X, CAJON_Z, CAJON_A, SALE = 0.78, 0.86, 0.96, 0.5
ATRIL, INCL, HOJA_A, HOJA_B = (0.78, 0.53, 1.45), 42, 0.57, 0.64
NORMAL = (0, -sin(deg(INCL)), cos(deg(INCL)))
RESORTE = (-0.02, 0.76)  # botón que abre el cajón
CAJA = (-0.07, 0.5)  # caja de piezas
TRITURA = (1.78, 0.5)
# Cinta: línea, alto, entrada, paso entre carpetas y número de carpetas.
CINTA_Y, CINTA_Z, ENTRA, PASO, N = 1.9, 2.3, 1.9, 0.62, 6
PARADA = ENTRA - 5 * PASO  # la carpeta se para frente a la bandeja
BANDEJA = (PARADA, 1.36, 1.72)
CADENA = (0.95, 1.46, 1.92)


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def unidad(v):
    n = max(largo(v), 1e-9)
    return tuple(c / n for c in v)


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    x, y, z = unidad(v)
    return (acos(max(-1, min(1, z))), 0.0, atan2(x, -y) if x * x + y * y > 1e-9 else 0.0)


def curva(*claves):
    """Valor por pose a partir de [(pose, valor, llegada)]. Llegada: "s" suave, "a" acelera, "d" frena, "l" recta."""
    formas = dict(s=lambda t: t * t * (3 - 2 * t), a=lambda t: t * t, d=lambda t: t * (2 - t), l=lambda t: t)

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a, *_), (f1, b, *forma) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(a, b, formas[forma[0] if forma else "s"]((f - f0) / (f1 - f0)))
        return claves[-1][1]

    return valor


def por_accion(*partes):
    """Una función de la pose por acción: en cada corte se salta de una a otra. Admite claves, función o valor."""
    partes = [curva(*p) if isinstance(p, list) else p if callable(p) else (lambda f, p=p: p) for p in partes]
    ultimas = [b for _, b in ACCIONES.values()]
    return lambda f: partes[sum(f > b for b in ultimas[:-1])](f)


def temblor(*golpes, forma=(0.6, 1, -0.6, 0.25, 0)):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere con su `forma`."""
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 < len(forma))


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


def en_hoja(x, z, fuera=0.0):
    """Punto de la escena de una coordenada (x, z) de la carpeta abierta en el atril, separado `fuera` de la hoja."""
    return suma(suma(ATRIL, gira((x, 0, z), (deg(INCL - 90), 0, 0))), NORMAL, fuera)


FICHA, FICHA_PASO, TORCIDA = 0.21, 0.235, 24  # lado de cada pieza, separación y giro de la mala
HUECO = (-HOJA_A / 2 + FICHA_PASO / 2, -FICHA_PASO / 2 - 0.03)  # dónde va la pieza mala, en la hoja izquierda


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.

    casilla: el centro de la casilla (siempre). puerta: la puerta baja (cerrada: 1-25, 37-86 y 97-174). cajon: el frente
    del cajón (siempre). cinta: las carpetas en alto (siempre). bandeja: la bandeja de revisión (siempre; con carpeta,
    168-174). alta: el sobre en sus manos (33-36). trabas: la torre en sus brazos (63-67). iguala: el botón gemelo
    (77-96). pide: la carpeta abierta (110-140). opone: el tirador de la cadena (siempre)."""
    escena = dict(
        casilla=suma(CASILLA, (0, -0.1, 0)),
        puerta=(BISAGRA + PUERTA / 2, VALLA_Y - 0.05, 0.66),
        cajon=(CAJON_X, MY0 - 0.04, CAJON_Z),
        cinta=(0.35, CINTA_Y - 0.1, CINTA_Z + 0.2),
        bandeja=suma(BANDEJA, (0, -0.2, 0.05)),
        alta=SOBRE_FIN,
        trabas=suma(TORRE_FIN, (0, -0.14, 0.26)),
        iguala=suma(GEMELA, (0, -0.1, 0)),
        pide=en_hoja(0.0, 0.02, 0.04),
        opone=CADENA,
        foco=(0.0, 0.0, 1.6),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Trayectorias ----------------------------------------------------------------------------------------

golpe_mesa = temblor((57, -0.02), (99, -0.008), (107, -0.015), (122, -0.015), forma=(1, 0.4, 0))
persiana = por_accion(
    0.03,
    [(60, 0.03), (63, 1.04, "a"), (64, 0.97), (65, 1)],
    [(67, 1), (69, 0.0, "d"), (70, 0.05), (71, 0.03)],
    0.03, 0.03)
# La puerta, en grados: 0 cerrada; se abre hacia quien mira.
puerta = por_accion(
    [(25, 0), (26, 5), (27, 0), (30, -80, "a"), (31, -70), (32, -74)],
    [(38, 0), (39, 3), (40, -5, "a"), (41, 3), (42, -6, "a"), (43, 2), (44, 0)],
    [(85, 0), (86, 4), (89, -82, "a"), (90, -71), (91, -74)],
    0, 0)
# El visto: distancia a su sitio. Cae dentro de la casilla y, al retirarlo, se cae fuera.
cae_visto = curva((16, 0.62), (18, 0.45, "a"), (20, 0, "a"), (21, 0.05, "d"), (22, 0, "a"))
quita_visto = curva((84, 0), (85, 0.06, "d"), (88, -0.5, "a"))
sube_gemela = curva((71, 0), (76, 1.06, "d"), (77, 1))
cajon = por_accion(0, 0, 0, [(99, 0), (100, 0.1), (102, 1.06, "d"), (103, 1), (106, 1), (109, 0)], 0)

# La carpeta: en el cajón, en el aire y en el atril. Gira de tumbada a inclinada y se abre.
_EN_CAJON = (CAJON_X - HOJA_A / 2, 0, CAJON_Z + 0.1)


def carpeta_sitio(f):
    """Lomo de la carpeta en la escena."""
    if f <= 103:
        return suma(_EN_CAJON, (0, MY0 + 0.28 - SALE * cajon(f), 0))
    quieta = suma(_EN_CAJON, (0, MY0 + 0.28 - SALE, 0))
    t = curva((103, 0), (107, 1))(f)
    p = suma(mezcla(quieta, suma(ATRIL, NORMAL, 0.02), t), (0, -0.1 * sin(pi * t), 0.5 * t * (1 - t) * 1.6))
    return suma(p, NORMAL, 0.03 if f in (107, 123) else 0)


carpeta_incl = curva((103, 0), (107, INCL))
carpeta_tapa = curva((106, 180), (108, 125, "a"), (109, 50), (110, 0, "a"))


def carpeta_giro(f):
    return (deg(carpeta_incl(f) - 90), 0, 0)


# Las piezas: la torcida sale de la hoja a la caja; la buena, de la caja a la hoja.
_PUESTA = en_hoja(*HUECO, 0.045)
_TORCIDA = en_hoja(HUECO[0] + 0.02, HUECO[1] - 0.02, 0.045)
_BUENA, _MALA = (CAJA[0] + 0.07, CAJA[1], TAPA + 0.17), (CAJA[0] - 0.09, CAJA[1], TAPA + 0.12)
pieza_mala = curva((114, _TORCIDA), (115, suma(_TORCIDA, NORMAL, 0.1)), (116, (0.2, 0.46, 1.62)),
                   (117, suma(_MALA, (0, 0, 0.3))), (118, _MALA, "a"))
pieza_buena = curva((118, _BUENA), (119, suma(_BUENA, (0.02, 0, 0.26))), (121, suma(_PUESTA, NORMAL, 0.12)),
                    (122, _PUESTA, "a"))
incl_mala = curva((114, INCL - 90), (116, -20), (118, 0))
incl_buena = curva((118, 0), (119, -10), (121, INCL - 90))

# La hoja que sobra: asoma por detrás de la carpeta y acaba en la trituradora.
HOJA_SOBRA = (HOJA_A / 2 + 0.02, 0.03, 0.19)
_SUELTA = en_hoja(HOJA_SOBRA[0], HOJA_SOBRA[2], 0.01)
_BOCA = (TRITURA[0], TRITURA[1], TAPA + 0.42)
hoja = curva((129, _SUELTA), (131, (1.1, 0.74, 1.84)), (133, suma(_BOCA, (0, 0, 0.23))),
             (134, suma(_BOCA, (0, 0, 0.17))), (138, suma(_BOCA, (0, 0, -0.2)), "l"))
incl_hoja = curva((129, INCL - 90), (131, -8), (133, 0))
tiras = curva((134, 0.02), (138, 1, "l"))


def torre(f):
    """Base de la torre de papeles y su giro (grados): detrás del mostrador, encima o en brazos de la vecina."""
    if f <= 58 or 71 <= f <= 96:
        p = curva((51, (-0.2, 1.04, 0.5)), (55, (-0.2, 1.04, 1.26), "d"), (57, (-0.2, 0.55, TAPA + 0.01), "a"),
                  (58, (-0.2, 0.52, TAPA + 0.01)), (71, (-0.2, 0.5, TAPA + 0.01)), (72, (-0.2, 0.6, TAPA + 0.06)),
                  (73, (-0.2, 1.04, 1.26)), (75, (-0.2, 1.04, 0.5), "a"))
        return p(f), 0
    t = curva((58, 0), (60, 1), (69, 1), (71, 0))(f)
    vuelta = mezcla(0, VECINA["giro"](f) - 180, t)
    return mezcla((-0.2, 0.52, TAPA + 0.01), en_brazos(f), t), vuelta


def en_brazos(f):
    """Dónde lleva la torre la vecina: delante del cuerpo, más alta mientras pasa por encima del mostrador."""
    g = deg(VECINA["giro"](f))
    x, y = VECINA["sitio"](f)
    alto = curva((60, 1.22), (62, 1.1), (63, 1.02, "a"), (64, 1.05), (67, 1.05), (69, 1.22))(f)
    return (x + 0.42 * sin(g), y - 0.42 * cos(g), alto)


ladeo_torre = por_accion(0, [(58, 0), (60, 4), (62, -6), (63, 4), (64, 0)], [(67, 0), (68, 4), (70, 0)], 0, 0)

# La cinta avanza un hueco por etapa y descansa con ella. En `opone` se para de golpe.
_avances = [(e + 1, e + 9) for e in ETAPAS if e < 141]


def avance(f):
    """Huecos que ha avanzado la cinta."""
    if f < 141:
        return sum(curva((a, 0), (b, 1))(f) for a, b in _avances)
    return curva((141, 0), (149, 2, "l"), (150, 2), (152, 2), (155, 3, "l"))(f)


# En `opone` la carpeta de la vecina empieza dos huecos después de la entrada; detrás se amontonan tres.
MONTON = {4: 0.12, 3: 0.23, 2: 0.32}


def carpeta_cinta(k, f):
    """Sitio en x de la carpeta `k` de la cinta, o None si está dentro de un túnel."""
    u = (k + avance(f)) % N
    if f >= 141:
        if f > 155 and round(u) in MONTON:
            u += MONTON[round(u)] / PASO * curva((155, 0), (157, 1.12, "d"), (158, 1))(f)
    return ENTRA - u * PASO


SUYA = 2  # la carpeta de la vecina: hueco en el que empieza `opone`


def suya_sitio(f):
    """La carpeta violeta: en la cinta, y luego empujada a la bandeja."""
    en_cinta = (carpeta_cinta(SUYA, min(f, 160)), CINTA_Y, CINTA_Z)
    return curva((165, en_cinta), (166, suma(en_cinta, (0, -0.2, 0.02)), "a"),
                 (168, suma(BANDEJA, (0, 0.02, 0.04)), "a"),
                 (169, suma(BANDEJA, (0, 0.02, 0.1)), "d"), (170, suma(BANDEJA, (0, 0.02, 0.04)), "a"))(f)


freno = curva((155, 0), (156, 1, "d"), (157, -0.4), (158, 0))  # las carpetas cabecean al frenar
empujador = curva((163, 0), (164, -0.04), (166, 0.3, "a"), (168, 0.3), (170, 0))
tirador = curva((153, 0), (155, -0.2, "a"), (158, -0.2), (160, 0))

# Por dónde anda la vecina y hacia dónde mira el cuerpo. Aquí, porque la torre y el sobre dependen de ella.
VECINA = dict(
    sitio=por_accion(
        [(1, (0.75, -1.85)), (2, (0.75, -1.85)), (9, (-0.3, -1.46), "l"), (24, (-0.3, -1.46)), (29, (-0.12, -1.62))],
        [(37, (-1.78, -0.56)), (43, (-1.78, -0.56)), (48, (-0.3, -0.3), "l"), (62, (-0.3, -0.3)), (64, (-0.3, -0.36))],
        [(67, (-0.3, -0.36)), (70, (-0.3, -0.3)), (73, (-0.3, -0.3)), (76, (-0.48, -0.08)), (87, (-0.48, -0.08)),
         (90, (-1.5, -0.45), "l"), (92, (-1.76, -1.0), "l"), (94, (-1.74, -1.75), "l")],
        [(97, (-0.4, -0.35)), (101, (-0.4, -0.35)), (103, (0.0, -0.33)), (106, (0.0, -0.33)), (109, (-0.36, -0.35))],
        (-0.36, -0.35),
    ),
    giro=por_accion(
        [(1, -72), (8, -80), (11, -100), (24, -100), (28, -60), (31, -28), (33, -24)],
        [(37, 0), (43, 0), (45, 90), (48, 150), (60, 150), (63, 22)],
        [(67, 22), (70, 150), (73, 150), (76, -100), (86, -100), (89, -70), (91, -10), (93, 0), (94, 14)],
        [(97, 100), (101, 100), (104, 100), (109, 84), (127, 84), (131, 96), (138, 96)],
        [(141, 84), (143, 84), (146, 24), (163, 24), (166, -60), (169, -60)],
    ),
)
TORRE_FIN = en_brazos(66)


def sobre_manos(f):
    """Dónde sostiene el sobre: delante del pecho."""
    g = deg(VECINA["giro"](f))
    x, y = VECINA["sitio"](f)
    return (x + 0.43 * sin(g), y - 0.43 * cos(g), 1.2)


SOBRE_FIN = sobre_manos(36)


def sobre(f):
    """El sobre: sale por la puerta, hace un arco y llega a las manos."""
    t = curva((27, 0), (33, 1))(f)
    return suma(mezcla((-1.8, -0.8, 0.7), sobre_manos(max(f, 27)), t), (0, -0.5 * t * (1 - t), 3.0 * t * (1 - t)))


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada etapa."""

    def limpio(v):
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [limpio(valor(f)) for f in range(1, FIN + 1)]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: 1 if any(a <= f <= b for a, b in tramos) else HIDE)


def enciende(ob, *tramos, salto=(0.4, 0.85, 1.16, 0.96, 1)):
    """Se ve en los tramos [(primera, última, con salto)]. Con salto, al encenderse crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto de la escena, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel="#be7556", detalle=ice, pantalon=CARA):
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, pantalon, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, pantalon, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            cyl(a, (0, 0, self.HUESO * 0.8), 0.066, 0.035, detalle, 0.01)  # puño
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso, alto, tope=28):
        """Por pose: sitio (x, y), giro e inclinación, punto de la escena al que mira, apertura de piernas y altura."""
        self.sitio, self.giro, self.inclina, self.paso, self.alto = sitio, giro, inclina, paso, alto
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-65, min(65, degrees(atan2(x, -y))))
            return (deg(max(-28, min(tope, degrees(atan2(1.13 - z, sqrt(x * x + y * y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48) + self.alto(f)
        return suma((*self.sitio(f), S + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en la escena."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def dentro(self, p, f):
        """Punto de la escena en el cuerpo (sin escalar): la inversa de `punto`."""
        r = self.vuelta(f)
        v = gira(gira(suma(p, self.apoyo(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return tuple(c / E for c in v)

    def mano(self, i, destino):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x), con el codo hacia fuera."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            d = suma(self.dentro(destino(f), f), hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = (s * 0.8, 0.25, -0.55)
            fuera = unidad(suma(fuera, u, -sum(a * b for a, b in zip(fuera, u))))
            codo = suma(suma(hombro, u, n / 2), fuera, sqrt(max(h * h - n * n / 4, 0)))
            return codo, rumbo_a(suma(codo, hombro, -1)), rumbo_a(suma(suma(hombro, u, n), codo, -1)), k

        brazo, ante = self.brazos[i]
        graba(brazo, "rotation_euler", lambda f: huesos(f)[1])
        graba(brazo, "scale", lambda f: (1, 1, huesos(f)[3]))
        graba(ante, "location", lambda f: huesos(f)[0])
        graba(ante, "rotation_euler", lambda f: huesos(f)[2])
        graba(ante, "scale", lambda f: (1, 1, huesos(f)[3]))

    def manos(self, gestos, tocas, objetos):
        """Cada mano mezcla su gesto, en coordenadas del cuerpo con x hacia fuera, con lo que toca (0 a 1)."""
        for i in (0, 1):

            def destino(f, i=i):
                x, y, z = gestos[i](f)
                return mezcla(self.punto((x * (-1, 1)[i], y, z), f), objetos[i](f), tocas[i](f))

            self.mano(i, destino)


# Piezas ----------------------------------------------------------------------------------------------


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.8, fondo, ancho), color,
        0.008, (0, -atan2(dz, dx), 0))


def visto(par, x, y, z, k, color, ancho=0.085, fondo=0.016):
    """Marca de visto de frente, centrada en (x, z)."""
    a, b, c = (x - 0.17 * k, z), (x - 0.05 * k, z - 0.12 * k), (x + 0.18 * k, z + 0.14 * k)
    barra(par, a, b, y, ancho * k, fondo, color)
    barra(par, b, c, y, ancho * k, fondo, color)


def silueta(par, x, y, z, k, color):
    cyl(par, (x, y, z + 0.1 * k), 0.07 * k, 0.012, color, 0.003, FRONT, n=28)
    cyl(par, (x, y, z - 0.07 * k), 0.12 * k, 0.012, color, 0.003, FRONT, n=32)
    box(par, (x, y, z - 0.13 * k), (0.24 * k, 0.012, 0.1 * k), color, 0.004)


def hacer_mostrador(escena):
    """Mostrador de listones con tapa de porcelana, pilares, dintel y persiana. Devuelve las luces del dintel."""
    g = group("Mostrador", escena)
    cx, ancho, cy, fondo = (MX0 + MX1) / 2, MX1 - MX0, (MY0 + MY1) / 2, MY1 - MY0
    graba(g, "location", lambda f: (0, 0, golpe_mesa(f) if f in (57, 58) else 0))
    box(g, (cx, cy, S + 0.05), (ancho - 0.06, fondo - 0.06, 0.1), NOGAL, 0.02)
    box(g, (cx, cy + 0.02, (S + TAPA) / 2), (ancho - 0.06, fondo - 0.08, TAPA - S - 0.1), MADERA, 0.02)
    n = 14
    for i in range(n):  # listones
        x = MX0 + ancho * (i + 0.5) / n
        if abs(x - CAJON_X) > CAJON_A / 2 + 0.02:
            box(g, (x, MY0 + 0.016, 0.75), (ancho / n - 0.025, 0.04, 0.56), (MADERA_2, MADERA)[i % 2], 0.012)
    box(g, (CAJON_X, MY0 + 0.016, 0.56), (CAJON_A, 0.04, 0.18), MADERA_2, 0.012)
    for k in range(3):
        box(g, (MX0 + 0.014, MY0 + 0.1 + 0.2 * k, 0.75), (0.04, 0.17, 0.56), (MADERA_2, MADERA)[k % 2], 0.012)
    box(g, (cx, cy, TAPA - 0.045), (ancho + 0.08, fondo + 0.08, 0.09), PORCELANA, 0.035)
    box(g, (cx, MY0 - 0.036, TAPA - 0.05), (ancho + 0.04, 0.02, 0.03), MENTA_2, 0.006)
    box(g, (cx, 1.2, S + TARIMA / 2), (ancho, 0.66, TARIMA), NOGAL, 0.02)  # tarima de la empleada
    # Hueco del cajón.
    marco(g, CAJON_X, MY0 - 0.008, CAJON_Z, CAJON_A - 0.02, 0.34, 0.03, NOGAL, 0.02)
    # Pared del fondo con casilleros.
    y = 1.6
    box(g, (cx, y, (S + 2.1) / 2), (ancho + 0.1, 0.06, 2.1 - S), PANTALLA, 0.015)
    box(g, (cx, y, 2.12), (ancho + 0.16, 0.1, 0.05), brass(gold), 0.012)
    for i in range(8):
        box(g, (MX0 + 0.1 + i * (ancho - 0.2) / 7, y - 0.035, (S + 2.1) / 2), (0.035, 0.02, 2.0 - S), CARA, 0.006)
    for i in range(3):
        for j in range(2):
            x, z = 1.36 + i * 0.28, 1.62 + j * 0.27
            box(g, (x, y - 0.1, z), (0.26, 0.16, 0.25), MADERA, 0.015)
            box(g, (x, y - 0.17, z), (0.2, 0.04, 0.19), ink, 0.006)
            if (i + j) % 3:
                color = (CELESTE, MARFIL, MENTA)[(i + 2 * j) % 3]
                box(g, (x - 0.02, y - 0.185, z - 0.03), (0.15, 0.05, 0.1), color, 0.01)
    # Pilares y dintel.
    for x in (MX0 + 0.05, MX1 - 0.05):
        cyl(g, (x, MY0 + 0.07, (TAPA + DINTEL) / 2), 0.04, DINTEL - TAPA, PORCELANA, 0.01, n=28)
        for z in (TAPA + 0.03, DINTEL - 0.03):
            cyl(g, (x, MY0 + 0.07, z), 0.06, 0.05, brass(gold), 0.012, n=28)
    z = DINTEL + 0.12
    box(g, (cx, MY0 + 0.07, z), (ancho + 0.12, 0.28, 0.24), MADERA, 0.05)
    box(g, (cx, MY0 + 0.07, z + 0.135), (ancho + 0.2, 0.34, 0.05), PORCELANA, 0.018)
    box(g, (cx, MY0 - 0.074, z), (ancho - 0.1, 0.02, 0.1), CARA, 0.008)
    luces = []
    for color in (mint, coral, amber):
        luz = group("Dintel encendido", g, (cx, MY0 - 0.084, z))
        box(luz, Z, (ancho - 0.14, 0.03, 0.08), lit(color, 2.3), 0.012)
        luces.append(luz)
    # Persiana: las lamas se estiran desde el dintel y la barra baja con ellas.
    p = group("Persiana", g, (cx, MY0 + 0.07, DINTEL + 0.01))
    for k in range(7):
        box(p, (0, 0, -(k + 0.5) / 7), (ancho - 0.2, 0.03, 1 / 7 - 0.012), (PORCELANA, MENTA)[k % 2], 0.006)
    graba(p, "scale", lambda f: (1, 1, PERSIANA * persiana(f)))
    b = group("Barra de la persiana", g)
    box(b, Z, (ancho - 0.18, 0.06, 0.05), brass(gold), 0.015)
    box(b, (0, -0.04, -0.005), (0.3, 0.04, 0.035), NOGAL, 0.012)
    graba(b, "location", lambda f: (cx, MY0 + 0.07, DINTEL - 0.015 - PERSIANA * persiana(f)))
    # Resorte del cajón y caja de las piezas.
    cyl(g, (*RESORTE, TAPA + 0.012), 0.085, 0.025, NOGAL, 0.008, n=32)
    r = group("Resorte", g)
    cyl(r, Z, 0.058, 0.05, brass(gold), 0.014, n=32)
    graba(r, "location", lambda f: (*RESORTE, TAPA + curva((98, 0.04), (99, 0.015, "a"), (100, 0.015), (102, 0.04))(f)))
    x, y = CAJA
    box(g, (x, y, TAPA + 0.03), (0.36, 0.22, 0.05), NOGAL, 0.014)
    for s in (-1, 1):
        box(g, (x + s * 0.175, y, TAPA + 0.06), (0.02, 0.22, 0.11), MADERA_2, 0.006)
        box(g, (x, y + s * 0.105, TAPA + 0.06), (0.36, 0.02, 0.11), MADERA_2, 0.006)
    return luces


def hacer_cajon(escena):
    g = group("Cajón", escena)
    w, fondo = CAJON_A - 0.06, 0.5
    box(g, (0, 0, 0), (w, 0.05, 0.3), MADERA_2, 0.016)
    marco(g, 0, -0.026, 0, w - 0.1, 0.2, 0.016, MADERA, 0.012)
    box(g, (0, -0.045, 0.0), (0.3, 0.05, 0.05), brass(gold), 0.02)
    box(g, (0, fondo / 2, -0.12), (w - 0.04, fondo, 0.03), NOGAL, 0.006)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.03), fondo / 2, -0.01), (0.025, fondo, 0.22), MADERA, 0.006)
    graba(g, "location", lambda f: (CAJON_X, MY0 - 0.02 - SALE * cajon(f), CAJON_Z))


def hacer_casilla(escena, centro, nombre):
    """Botón gigante con forma de casilla, de frente. Devuelve el grupo, la tecla que se hunde y la luz menta."""
    g = group(nombre, escena, centro)
    box(g, Z, (LADO, 0.12, LADO), PORCELANA, 0.06)
    marco(g, 0, -0.06, 0, LADO - 0.13, LADO - 0.13, 0.055, MARINO, 0.03)
    for sx in (-1, 1):
        for sz in (-1, 1):
            ball(g, (sx * (LADO / 2 - 0.05), -0.06, sz * (LADO / 2 - 0.05)), 0.018, brass(gold), n=12)
    tecla = group("Tecla", g)
    box(tecla, (0, -0.05, 0), (LADO - 0.2, 0.06, LADO - 0.2), PAPEL, 0.03)
    luz = group("Casilla encendida", g)
    marco(luz, 0, -0.068, 0, LADO - 0.13, LADO - 0.13, 0.062, lit(mint, 2.4), 0.032)
    return g, tecla, luz


def hacer_recinto(escena):
    """Valla baja con su puerta, la casilla y la gemela. Devuelve las luces de la puerta y las de las casillas."""
    g = group("Recinto", escena)
    x1, z = CASILLA[0] + LADO / 2, VALLA_Z

    def tramo(a, b, n):
        for t in (k / n for k in range(n + 1)):
            x, y = mezcla(a, b, t)
            cyl(g, (x, y, (S + z) / 2), 0.032, z - S, PORCELANA, 0.008, n=20)
            ball(g, (x, y, z + 0.02), 0.045, brass(gold), n=16)
            cyl(g, (x, y, S + 0.015), 0.06, 0.03, CARA, 0.01, n=20)
        largo_ = largo(suma(b, a, -1))
        for dz in (0.14, 0.31):
            box(g, (*mezcla(a, b, 0.5), S + dz), (largo_, 0.035, 0.05), (MENTA_2, MENTA)[dz > 0.2], 0.012,
                (0, 0, atan2(b[1] - a[1], b[0] - a[0])))

    tramo((x1 + 0.05, VALLA_Y), (VALLA_X, VALLA_Y), 6)
    tramo((VALLA_X, VALLA_Y), (VALLA_X, 0.4), 3)
    tramo((BISAGRA, VALLA_Y), (BISAGRA, 0.75), 4)
    # Puerta baja: marco de madera y tablas, con el canto por el que se la agarra.
    for x in (BISAGRA, BISAGRA + PUERTA + 0.03):
        box(g, (x, VALLA_Y, (S + PUERTA_Z) / 2 + 0.03), (0.07, 0.09, PUERTA_Z - S + 0.06), NOGAL, 0.015)
    p = group("Puerta", g, (BISAGRA + 0.03, VALLA_Y, 0))
    ancho = PUERTA - 0.07
    for k in range(4):
        tabla = (ancho / 4 - 0.02, 0.04, PUERTA_Z - S - 0.1)
        box(p, (0.02 + ancho * (k + 0.5) / 4, 0, (S + PUERTA_Z) / 2 + 0.01), tabla, (MENTA, PORCELANA)[k % 2], 0.014)
    for dz in (0.16, 0.44):
        box(p, (0.02 + ancho / 2, -0.028, S + dz), (ancho, 0.025, 0.06), MADERA_2, 0.01)
    box(p, (0.02 + ancho / 2, 0, PUERTA_Z - 0.02), (ancho, 0.08, 0.045), MADERA, 0.016)
    ball(p, (ancho - 0.04, -0.055, 0.72), 0.035, brass(gold), n=16)
    graba(p, "rotation_euler", lambda f: (0, 0, deg(puerta(f))))
    # Farol de la puerta, en el poste de la bisagra.
    cyl(g, (BISAGRA, VALLA_Y, 1.1), 0.022, 0.34, rims, 0.006, n=16)
    farol = (BISAGRA, VALLA_Y, 1.33)
    cyl(g, suma(farol, (0, 0.02, 0)), 0.12, 0.06, CARA, 0.014, FRONT, n=36)
    luces = []
    for color in (mint, coral):
        luz = group("Farol", g, suma(farol, (0, -0.03, 0)))
        cyl(luz, Z, 0.1, 0.05, lit(color, 2.6), 0.014, FRONT, n=36)
        luces.append(luz)
    # La casilla, sobre dos patas, y su gemela, sobre una columna que crece.
    for s in (-1, 1):
        box(g, (CASILLA[0] + s * 0.26, VALLA_Y + 0.02, S + 0.1), (0.09, 0.14, 0.2), NOGAL, 0.02)
    _, tecla, luz = hacer_casilla(g, CASILLA, "Casilla")
    graba(tecla, "location", lambda f: (0, curva((14, 0), (16, 0.045, "a"), (17, 0.045), (19, 0))(f), 0))
    marca = group("Visto", tecla, (0, -0.095, 0))
    visto(marca, 0, 0, 0, 1.3, OSCURO, 0.12, 0.03)
    graba(marca, "location", lambda f: (0, -0.095, cae_visto(f) if f <= 36 else quita_visto(f)))
    graba(marca, "rotation_euler", lambda f: (0, deg(curva((85, 0), (88, 50))(f)), 0))
    visible(marca, (17, 87))
    doble, tecla_2, luz_2 = hacer_casilla(g, GEMELA, "Casilla gemela")
    box(tecla_2, (0, -0.095, 0), (0.36, 0.03, 0.11), OSCURO, 0.02)  # un «menos»: el gesto contrario
    graba(tecla_2, "location", lambda f: (0, curva((82, 0), (84, 0.045, "a"), (85, 0.045), (87, 0))(f), 0))
    baja = S + LADO / 2 + 0.02
    graba(doble, "location",
          lambda f: (GEMELA[0], GEMELA[1], baja + (GEMELA[2] - baja) * sube_gemela(f)))
    enciende(doble, (71, 96, True), salto=(0.25, 0.6, 0.9, 1.05, 1))
    fuste = group("Columna de la gemela", g, (GEMELA[0], GEMELA[1] + 0.02, S))
    cyl(fuste, (0, 0, 0.5), 0.1, 1, brass(gold), 0.004, n=32)
    crece = lambda f: (1, 1, 0.04 + (GEMELA[2] - baja) * max(sube_gemela(f), 0))
    graba(fuste, "scale", lambda f: crece(f) if 71 <= f <= 96 else HIDE)
    pie = group("Pie de la gemela", g, (GEMELA[0], GEMELA[1] + 0.02, S + 0.02))
    cyl(pie, Z, 0.22, 0.04, NOGAL, 0.012, n=40)
    visible(pie, (71, 96))
    return luces, luz, luz_2


CRECE = 1.14  # escala de las carpetas de la cinta
COLORES = (CELESTE, MARFIL, MENTA, NIEBLA, MADERA_2, MARINO_2)


def hacer_cinta(escena):
    """La cinta en alto, con dos túneles, rodillos y carpetas que pasan. Anima también la carpeta de la vecina."""
    g = group("Cinta", escena)
    y, z = CINTA_Y, CINTA_Z
    box(g, (0, y, z - 0.06), (3.7, 0.34, 0.07), ink, 0.03)
    box(g, (0, y - 0.18, z - 0.07), (3.7, 0.03, 0.12), PORCELANA, 0.012)
    box(g, (0, y - 0.198, z - 0.07), (3.7, 0.01, 0.03), MENTA_2, 0.003)
    for k in range(13):
        rodillo = group("Rodillo", g, (-1.5 + k * 0.25, y - 0.2, z - 0.07))
        cyl(rodillo, Z, 0.036, 0.03, brass(gold), 0.008, FRONT, n=20)
        box(rodillo, (0, -0.016, 0), (0.05, 0.008, 0.012), NOGAL, 0.002)
        graba(rodillo, "rotation_euler", lambda f: (0, deg(-360 * (avance(f) % 1)), 0))
    for s in (-1, 1):
        x = s * 1.9
        box(g, (x, y, z + 0.2), (0.56, 0.46, 0.64), MADERA, 0.06)
        box(g, (x, y, z + 0.54), (0.6, 0.5, 0.06), PORCELANA, 0.02)
        box(g, (x - s * 0.275, y, z + 0.17), (0.02, 0.34, 0.42), ink, 0.005)
        marco(g, x, y - 0.232, z + 0.2, 0.4, 0.46, 0.02, MENTA_2, 0.014)
        for dy in (-0.12, 0.12):
            cyl(g, (x, y + dy, (S + z - 0.12) / 2), 0.04, z - 0.12 - S, PORCELANA, 0.01, n=24)
        box(g, (x, y, S + 0.02), (0.3, 0.42, 0.04), CARA, 0.012)
    for k in range(N):
        c = group("Carpeta de la cinta", g)
        carpeta_de_pie(c, COLORES[k])

        def dentro(f, k=k):
            x = carpeta_cinta(k, f)
            return abs(x) < 2.0 and not (k == SUYA and f >= 141)

        graba(c, "location", lambda f, k=k: (carpeta_cinta(k, f), y, z - 0.02))
        graba(c, "rotation_euler", lambda f: (deg(-6), deg(-9 * freno(f)), 0))
        graba(c, "scale", lambda f, dentro=dentro: CRECE if dentro(f) else HIDE)
    suya = group("Su carpeta", escena)
    carpeta_de_pie(suya, violet)
    graba(suya, "location", lambda f: suma(suya_sitio(f), (0, 0, -0.02)))
    graba(suya, "rotation_euler",
          lambda f: (deg(curva((165, -6), (167, 14), (168, -30, "a"), (170, -24))(f)), deg(-9 * freno(f)), 0))
    graba(suya, "scale", lambda f: CRECE if f >= 141 else HIDE)
    # Cadena del freno.
    cadena = group("Cadena", escena)
    x, y, z = CADENA
    for k in range(7):
        ring(cadena, (0, 0.0, 0.07 + k * 0.05), 0.02, 0.008, brass(gold), rot=(pi / 2, 0, pi / 2 * (k % 2)))
    ball(cadena, Z, 0.07, coral)
    cyl(cadena, (0, 0, 0.06), 0.03, 0.04, brass(gold), 0.01, n=20)
    box(g, (x, (y + CINTA_Y) / 2 - 0.1, CINTA_Z - 0.06), (0.1, 0.3, 0.05), brass(gold), 0.015)
    graba(cadena, "location", lambda f: suma(CADENA, (0, 0, tirador(f))))


def carpeta_de_pie(g, color):
    """Carpeta de pie, de frente, con pestaña y hojas. El origen, en el canto de abajo."""
    box(g, (0, 0.02, 0.17), (0.42, 0.02, 0.34), color, 0.01)
    box(g, (0.11, 0.02, 0.35), (0.16, 0.02, 0.05), color, 0.01)
    box(g, (0, 0.0, 0.17), (0.38, 0.03, 0.31), PAPEL, 0.006)
    box(g, (0, -0.022, 0.155), (0.42, 0.02, 0.31), color, 0.01)
    silueta(g, 0, -0.036, 0.17, 0.75, PAPEL if color not in (PAPEL, MARFIL) else MARINO)


def hacer_bandeja(escena):
    """Bandeja de revisión sobre un pie, con su lámpara y el empujador de la cinta. Devuelve las luces ámbar."""
    x, y, z = BANDEJA
    g = group("Bandeja de revisión", escena)
    cyl(g, (x, y + 0.06, (S + z) / 2), 0.045, z - S, PORCELANA, 0.01, n=28)
    cyl(g, (x, y + 0.06, S + 0.02), 0.2, 0.04, NOGAL, 0.012, n=40)
    box(g, (x, y, z), (0.62, 0.4, 0.04), MADERA_2, 0.012)
    box(g, (x, y - 0.19, z + 0.05), (0.62, 0.025, 0.12), MADERA, 0.01)
    for s in (-1, 1):
        box(g, (x + s * 0.3, y, z + 0.06), (0.025, 0.4, 0.16), MADERA, 0.01)
    # Rampa de la cinta a la bandeja.
    a, b = (CINTA_Y - 0.21, CINTA_Z - 0.06), (y + 0.19, z + 0.1)
    caida = atan2(a[1] - b[1], a[0] - b[0])
    box(g, (x, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (0.52, largo(suma(a, b, -1)), 0.025), MENTA_2, 0.008,
        (caida, 0, 0))
    # Lámpara con brazo.
    cyl(g, (x - 0.38, y + 0.05, z + 0.3), 0.018, 0.66, brass(gold), 0.005, n=16)
    box(g, (x - 0.34, y + 0.05, z - 0.0), (0.12, 0.06, 0.04), brass(gold), 0.01)
    foco = (x - 0.38, y + 0.0, z + 0.68)
    ball(g, foco, 0.115, NOGAL)
    luz = group("Lámpara de revisión", g, foco)
    ball(luz, (0, -0.015, 0), 0.13, lit(amber, 2.6))
    ring(luz, (0, -0.02, 0), 0.18, 0.016, lit(amber, 2.2), rot=FRONT)
    canto = group("Canto encendido", g, (x, y - 0.206, z + 0.05))
    box(canto, Z, (0.56, 0.02, 0.06), lit(amber, 2.0), 0.008)
    # Empujador.
    e = group("Empujador", g)
    box(e, (0, 0, 0.16), (0.36, 0.035, 0.24), brass(gold), 0.02)
    cyl(e, (0, 0.12, 0.16), 0.025, 0.24, rims, 0.006, FRONT, n=16)
    box(g, (x, CINTA_Y + 0.32, CINTA_Z + 0.14), (0.3, 0.14, 0.34), MADERA, 0.025)
    graba(e, "location", lambda f: (x, CINTA_Y + 0.15 - empujador(f), CINTA_Z))
    return luz, canto


def hacer_torre(escena):
    """Torre de papeles en paquetes desiguales, con clips y una cinta. El origen, en la base."""
    g = group("Torre de papeles", escena)
    z = 0
    for k, (w, d, h, giro, color) in enumerate((
        (0.42, 0.3, 0.12, 0, MARFIL), (0.38, 0.28, 0.1, 7, PAPEL), (0.4, 0.29, 0.04, -5, MENTA_2),
        (0.39, 0.28, 0.12, -8, PAPEL), (0.41, 0.28, 0.04, 5, CELESTE), (0.36, 0.27, 0.11, 10, MARFIL),
    )):
        p = group("Paquete", g, (0.012 * (-1) ** k, 0, z), (0, 0, deg(giro)))
        box(p, (0, 0, h / 2), (w, d, h - 0.006), color, 0.01)
        if h > 0.06:
            for j in range(3):
                box(p, (0, 0, h * (j + 1) / 4), (w + 0.004, d + 0.004, 0.005), NIEBLA, 0.001)
        z += h
    box(g, (0.1, -0.05, z + 0.005), (0.16, 0.1, 0.012), FALLO, 0.004, (0, 0, deg(14)))
    graba(g, "location", lambda f: torre(f)[0] if 51 <= f <= 96 else torre(51)[0])
    graba(g, "rotation_euler", lambda f: (0, deg(ladeo_torre(f)), deg(torre(f)[1])) if 51 <= f <= 96 else Z)
    visible(g, (52, 74))


def hacer_sobre(escena):
    g = group("Sobre", escena)
    box(g, Z, (0.44, 0.025, 0.3), PAPEL, 0.01)
    for s in (-1, 1):
        barra(g, (s * 0.21, 0.14), (0, -0.02), -0.016, 0.014, 0.01, rims)
    cyl(g, (0, -0.02, -0.02), 0.05, 0.016, MENTA_2, 0.005, FRONT, n=28)
    marco(g, 0, 0, 0, 0.44, 0.3, 0.014, MENTA_2, 0.028)
    graba(g, "location", sobre)
    graba(g, "rotation_euler", lambda f: (deg(-12), deg(curva((27, 0), (30, -16), (33, 0))(f)), deg(
        mezcla(0, VECINA["giro"](min(max(f, 1), 36)), curva((29, 0), (33, 1))(f)))))
    graba(g, "scale", lambda f: curva((27, 0.4), (30, 1))(f) if 27 <= f <= 36 else HIDE)


def ficha(par, color, k=1.0):
    """Pieza cuadrada de frente, con un pivote: encaja en su hueco."""
    box(par, Z, (FICHA * k, 0.035, FICHA * k), MARINO, 0.016)
    box(par, (0, -0.016, 0), (FICHA * k - 0.035, 0.02, FICHA * k - 0.035), color, 0.01)
    ball(par, (0, -0.028, 0), 0.028, PAPEL, n=16)


def hacer_carpeta(escena):
    """La carpeta de la vecina: a la izquierda, un mosaico de cuatro piezas; a la derecha, su foto y sus renglones."""
    g = group("Carpeta", escena)
    a, b = HOJA_A, HOJA_B

    def hoja_(par, s, y):
        box(par, (s * a / 2, y + 0.045, 0), (a, 0.024, b), violet, 0.01)
        box(par, (s * (a / 2 - 0.008), y + 0.017, 0), (a - 0.03, 0.032, b - 0.04), PAPEL, 0.006)

    hoja_(g, 1, -0.03)
    y = -0.034
    box(g, (0.285, y, 0.09), (0.31, 0.01, 0.33), CELESTE, 0.005)
    silueta(g, 0.285, y - 0.008, 0.09, 1.1, MARINO)
    for k, w in enumerate((0.4, 0.3)):
        box(g, (0.07 + w / 2, y, -0.14 - k * 0.07), (w, 0.01, 0.032), rims, 0.003)
    tapa = group("Tapa", g, (0, -0.03, 0))
    hoja_(tapa, -1, 0.0)
    box(tapa, (-a - 0.02, 0.045, 0.12), (0.06, 0.022, 0.14), violet, 0.008)  # pestaña
    for i, (sx, sz) in enumerate(((-1, 1), (1, 1), (-1, -1))):
        p = group("Ficha", tapa, (-a / 2 + sx * FICHA_PASO / 2, -0.02, sz * FICHA_PASO / 2 + (-0.03 if sz < 0 else 0)
                                  + (0.0 if sz < 0 else -0.03)))
        ficha(p, (CELESTE, MADERA_2, MENTA_2)[i])
    x, z = HUECO
    marco(tapa, x, -0.004, z, FICHA, FICHA, 0.012, rims, 0.012)
    mala = group("Pieza torcida", tapa, (x + 0.02, -0.032, z - 0.02), (0, deg(TORCIDA), 0))
    ficha(mala, FALLO)
    visible(mala, (97, 113))
    buena = group("Pieza buena", tapa, (x, -0.02, z))
    ficha(buena, mint, 1.04)
    visible(buena, (123, FIN))
    graba(g, "location", carpeta_sitio)
    graba(g, "rotation_euler", carpeta_giro)
    graba(tapa, "rotation_euler", lambda f: (0, 0, deg(carpeta_tapa(f))))
    visible(g, (97, 140))
    # Las dos piezas en el aire, y la hoja que sobra.
    for nombre, color, sitio, incl, tramo in (
        ("Pieza torcida en el aire", FALLO, pieza_mala, incl_mala, (114, 140)),
        ("Pieza buena en el aire", mint, pieza_buena, incl_buena, (97, 122)),
    ):
        p = group(nombre, escena)
        ficha(p, color, 1.0 if color == FALLO else 1.04)
        graba(p, "location", sitio)
        tuerce = TORCIDA if color == FALLO else 0
        graba(p, "rotation_euler", lambda f, incl=incl, tuerce=tuerce: (deg(incl(f)), deg(tuerce), 0))
        visible(p, tramo)
    dentro = group("Hoja que sobra", g, HOJA_SOBRA)
    hoja_suelta(dentro)
    visible(dentro, (97, 128))
    fuera = group("Hoja que sobra en el aire", escena)
    hoja_suelta(fuera)
    graba(fuera, "location", hoja)
    graba(fuera, "rotation_euler", lambda f: (deg(incl_hoja(f)), 0, 0))
    visible(fuera, (129, 137))


def hoja_suelta(g):
    box(g, Z, (0.34, 0.014, 0.4), PAPEL, 0.005)
    box(g, (0.0, -0.002, 0.165), (0.34, 0.016, 0.07), FALLO, 0.004)
    for k in range(4):
        box(g, (-0.02, -0.009, 0.08 - k * 0.065), (0.24, 0.006, 0.022), rims, 0.002)


def hacer_atril(escena):
    g = group("Atril", escena)
    ancho, alto = 2 * HOJA_A + 0.1, HOJA_B + 0.08
    t = group("Tablero", g, suma(ATRIL, NORMAL, -0.05), (deg(INCL - 90), 0, 0))
    box(t, Z, (ancho, 0.045, alto), MADERA, 0.02)
    marco(t, 0, -0.012, 0, ancho - 0.02, alto - 0.02, 0.024, NOGAL, 0.04)
    box(t, (0, -0.05, -alto / 2 + 0.005), (ancho - 0.1, 0.09, 0.03), brass(gold), 0.01)
    for s in (-1, 1):
        box(t, (s * HOJA_A / 2, -0.024, 0), (HOJA_A - 0.1, 0.008, HOJA_B - 0.1), MADERA_2, 0.003)
        box(g, (ATRIL[0] + s * 0.38, ATRIL[1] + 0.16, TAPA + 0.13), (0.06, 0.06, 0.28), NOGAL, 0.014)
    luz = group("Atril encendido", t)
    marco(luz, 0, -0.016, 0, ancho + 0.01, alto + 0.01, 0.034, lit(mint, 2.2), 0.045)
    return luz


def hacer_trituradora(escena):
    """Trituradora pequeña: la hoja entra por arriba y las tiras salen por delante hasta la cesta. Devuelve su luz."""
    x, y = TRITURA
    g = group("Trituradora", escena)
    cuerpo = group("Cuerpo", g, (x, y, TAPA))
    graba(cuerpo, "location", lambda f: (x + (0.008 * (-1) ** f if 134 <= f <= 137 else 0), y, TAPA))
    box(cuerpo, (0, 0, 0.21), (0.54, 0.34, 0.4), PORCELANA, 0.06)
    box(cuerpo, (0, 0, 0.405), (0.42, 0.07, 0.03), ink, 0.008)
    for s in (-1, 1):
        box(cuerpo, (0, s * 0.075, 0.41), (0.46, 0.05, 0.04), MENTA_2, 0.012)
    box(cuerpo, (0, -0.172, 0.1), (0.42, 0.02, 0.08), ink, 0.008)
    for s in (-1, 1):
        ring(cuerpo, (s * 0.12, -0.175, 0.26), 0.055, 0.014, brass(gold), rot=FRONT)
        rueda = group("Rueda", cuerpo, (s * 0.12, -0.18, 0.26))
        for k in range(3):
            box(rueda, Z, (0.1, 0.012, 0.016), MADERA_2, 0.004, (0, k * pi / 3, 0))
        graba(rueda, "rotation_euler", lambda f, s=s: (0, deg(s * curva((133, 0), (138, 360))(f)), 0))
    luz = group("Piloto", cuerpo, (0, -0.18, 0.34))
    box(luz, Z, (0.3, 0.02, 0.03), lit(mint, 2.2), 0.006)
    # Cesta delante del mostrador.
    cy, alto = 0.05, 0.34
    box(g, (x, cy, S + 0.02), (0.5, 0.28, 0.04), NOGAL, 0.01)
    for s in (-1, 1):
        box(g, (x, cy + s * 0.13, S + alto / 2), (0.5, 0.02, alto), (MADERA, MADERA_2)[s < 0], 0.008)
        box(g, (x + s * 0.24, cy, S + alto / 2), (0.02, 0.28, alto), MADERA, 0.008)
    marco(g, x, cy - 0.145, S + alto / 2, 0.44, alto - 0.08, 0.02, MENTA_2, 0.012)
    t = group("Tiras", escena, (x, 0.17, TAPA + 0.1))
    for k in range(9):
        box(t, (-0.16 + k * 0.04, 0, -0.5), (0.026, 0.014, 1), FALLO if k % 4 == 1 else PAPEL, 0.003)
    graba(t, "scale", lambda f: (1, 1, 0.62 * tiras(f)) if 135 <= f <= 140 else HIDE)
    return luz


def hacer_planta(escena, x, y):
    cyl(escena, (x, y, S + 0.13), 0.13, 0.26, PORCELANA, 0.02, n=40, top=0.17)
    cyl(escena, (x, y, S + 0.2), 0.162, 0.03, MENTA_2, 0.008, n=40)
    cyl(escena, (x, y, S + 0.262), 0.14, 0.02, NOGAL, 0.004, n=32)
    for k, (a, cae, h) in enumerate(((0, 24, 0.5), (75, 32, 0.42), (150, 22, 0.55), (215, 34, 0.4), (290, 26, 0.48))):
        h_ = group("Hoja", escena, (x, y, S + 0.26), (deg(cae), 0, deg(a)))
        ball(h_, (0, 0, h / 2), (0.075, 0.022, h / 2), ("#3f9b76", "#5fb98d")[k % 2], n=20)


# Gestos ----------------------------------------------------------------------------------------------

BAJA = (0.28, -0.1, 0.47)
JARRA = (0.27, -0.16, 0.56)


def anima_empleada(escena):
    """La empleada: llama a la vecina, le da la torre, abre el cajón, cambia la pieza, tritura y frena la cinta."""
    a = Persona(escena, "Empleada", "#27a3c4", "#a8502c", "#e6b08f", PORCELANA, MARINO)
    ball(a.cabeza, (0, 0.12, 0.38), 0.1, "#a8502c")  # moño
    ball(a.cabeza, (0, 0.03, 0.25), (0.215, 0.185, 0.15), "#a8502c")  # flequillo
    for s in (-1, 1):  # gafas
        ring(a.cabeza, (s * 0.075, -0.195, 0.15), 0.045, 0.008, MARINO, rot=FRONT)
    box(a.cabeza, (0, -0.2, 0.15), (0.06, 0.01, 0.01), MARINO, 0.003)
    casa, atras, caja = (-0.1, 1.16), (-0.2, 1.4), (0.26, 1.13)
    acerca = (0.4, 1.13)
    monton, saca, meter, freno_ = (-0.2, 1.1), (0.62, 1.13), (1.48, 1.13), (0.66, 1.18)
    vecina = lambda f: (*VECINA["sitio"](f), 1.75)
    encima = (-0.2, 0.8, 1.4)
    parada, bandeja = (PARADA, CINTA_Y, CINTA_Z + 0.2), suma(BANDEJA, (0, 0, 0.1))
    ojos = [vecina, lambda f: encima, lambda f: en_hoja(0, 0), lambda f: hoja(f), lambda f: (*CADENA[:2], 2.1),
            lambda f: parada, lambda f: bandeja, lambda f: (*RESORTE, TAPA), lambda f: (0.4, 0.1, 1.0),
            lambda f: suma(GEMELA, (0, 0, 0.2)), lambda f: (*CAJA, TAPA + 0.2)]
    V, T, P, H, C, B, R, M, D, G, K = range(len(ojos))
    mira = [(1, V), (17, V), (18, (-0.95, -1.0, 1.0)), (24, (-0.95, -1.0, 1.0)), (27, (-1.8, -1.0, 1.0)), (31, V),
            (36, V), (37, V), (51, V), (53, T), (59, T), (61, V), (66, V), (67, V), (70, T), (75, T), (77, G), (83, G),
            (86, V), (96, V), (97, V), (98, M), (99, M), (102, D), (105, D), (108, P), (111, P), (112, P), (116, K),
            (119, K), (121, P), (126, P), (127, P), (131, H), (137, H), (139, V), (141, V), (146, V), (149, V),
            (152, V), (154, C), (157, C), (159, B), (165, B), (168, R), (174, R)]

    def mirada(f):
        punto = lambda q: ojos[q](f) if isinstance(q, int) else q
        for (f0, p), (f1, q) in zip(mira, mira[1:]):
            if f0 <= f <= f1:
                return mezcla(punto(p), punto(q), curva((f0, 0), (f1, 1))(f))
        return punto(mira[-1][1])

    a.anda(
        sitio=por_accion(
            casa,
            [(37, casa), (51, casa), (53, atras), (55, atras), (57, monton), (61, monton), (64, casa)],
            [(67, casa), (70, monton), (72, monton), (73, atras), (75, atras), (78, casa)],
            [(97, casa), (103, casa), (105, acerca), (108, acerca), (110, caja), (115, caja), (117, casa), (119, casa),
             (121, caja), (127, caja), (129, saca), (130, saca), (133, meter), (138, meter)],
            [(141, caja), (152, caja), (154, freno_), (161, freno_)],
        ),
        giro=por_accion(
            [(1, 10), (14, 10), (18, -24), (25, -24), (30, -30), (34, -6)],
            [(37, -34), (43, -34), (48, -8), (51, -8), (53, 0), (60, 0), (63, -6)],
            [(67, -6), (70, 0), (75, 0), (77, -30), (83, -30), (92, -36), (94, -36)],
            [(97, -6), (99, 6), (103, 12), (107, 12), (110, 0), (112, 0), (115, 14), (118, -24), (122, 12), (125, 0),
             (127, 0), (129, 10), (131, 40), (134, 22), (138, 10)],
            [(141, 0), (146, -14), (149, -14), (152, -14), (154, 16), (158, 16), (161, -14), (163, -14), (167, -34),
             (170, -34)],
        ),
        inclina=por_accion(
            [(1, 0), (14, 0), (16, 5), (19, -5), (22, 0), (25, 0), (28, 6), (32, 0)],
            [(37, 0), (40, -4), (42, 3), (46, 4), (49, 0), (51, 0), (53, 24), (55, -6), (57, 16, "a"), (60, 20),
             (62, -4), (64, 0)],
            [(67, 0), (69, 4), (71, 18), (73, -4), (75, 22), (77, 0), (83, 0), (85, -5), (88, 0)],
            [(97, 0), (98, -4), (99, 12, "a"), (101, 4), (103, 4),
             (105, 20), (108, 18), (109, 20), (110, 10), (112, 10), (113, 8),
             (115, 24), (116, 6), (118, 16), (120, 8), (122, 25, "a"), (123, 22), (125, 8), (127, 8), (129, 25),
             (131, 2), (133, 18), (134, 18), (136, 20), (138, 2)],
            [(141, 2), (145, 0), (152, 0), (153, -4), (155, 7, "a"), (157, 4), (160, 0), (163, 0), (167, 5), (170, 0)],
        ),
        mira=mirada,
        paso=por_accion(
            0, [(51, 0), (52, 12), (53, 0), (55, 0), (56, -12), (57, 0), (61, 0), (63, 8), (64, 0)],
            [(67, 0), (69, -8), (70, 0), (72, 0), (73, 10), (74, 0), (75, 0), (77, -10), (78, 0)],
            [(103, 0), (104, 10), (105, 0), (108, 0), (109, -8), (110, 0), (115, 0), (116, -8), (117, 0), (119, 0),
             (120, 8), (121, 0), (127, 0), (128, 14), (129, 0), (130, 0), (131, 18), (132, -18), (133, 0)],
            [(152, 0), (153, 16), (154, 0)]),
        alto=lambda f: TARIMA,
        tope=16,
    )
    de_torre = lambda s: lambda f: suma(torre(f)[0], gira((s * 0.22, 0.02, 0.22), (0, 0, deg(torre(f)[1]))))

    def objeto_0(f):
        if f <= 96:
            return de_torre(-1)(f)
        return suma(bandeja, (0.3, -0.1, 0.3))

    def objeto_1(f):
        if f <= 96:
            return de_torre(1)(f)
        if f <= 101:
            return (*RESORTE, TAPA + 0.1)
        if f <= 107:  # recoge el lomo por arriba
            return suma(carpeta_sitio(f), gira((-0.02, -0.02, 0.24), carpeta_giro(f)))
        if f <= 111:  # y acompaña la tapa hasta que cae
            t = deg(min(carpeta_tapa(f), 50))
            return suma(carpeta_sitio(f), gira((-HOJA_A * cos(t), -HOJA_A * sin(t) - 0.04, 0.12), carpeta_giro(f)))
        if f <= 118:
            return suma(pieza_mala(f), (0.0, 0.03, 0.11))
        if f <= 126:
            return suma(pieza_buena(f), (0.0, 0.03, 0.11))
        if f <= 140:
            return suma(hoja(f), gira((-0.04, 0.03, 0.15), (deg(incl_hoja(f)), 0, 0)))
        return suma(CADENA, (0, -0.02, tirador(f)))

    gesto_0 = por_accion(
        [(1, (0.22, -0.34, 0.66)), (14, (0.22, -0.34, 0.66)), (18, (0.4, -0.3, 1.0)), (22, (0.22, -0.34, 0.66)),
         (25, (0.22, -0.34, 0.66)), (29, (0.5, -0.24, 1.04)), (32, (0.46, -0.28, 0.94))],
        [(37, (0.22, -0.34, 0.66)), (40, (0.24, -0.34, 0.72)), (44, (0.44, -0.3, 1.16)), (45, (0.36, -0.36, 1.0)),
         (46, (0.44, -0.3, 1.16)), (48, (0.22, -0.34, 0.7)), (51, (0.22, -0.34, 0.7)), (62, (0.36, -0.2, 0.6)),
         (64, JARRA)],
        [(67, JARRA), (76, (0.36, -0.3, 0.8)), (78, (0.46, -0.3, 0.96)), (84, (0.46, -0.3, 0.96)),
         (90, (0.5, -0.2, 1.16)), (94, (0.5, -0.2, 1.16))],
        [(97, JARRA), (107, JARRA), (110, (0.24, -0.32, 0.64)), (127, (0.24, -0.32, 0.64)), (133, JARRA)],
        [(141, (0.24, -0.32, 0.64)), (147, JARRA), (163, JARRA), (167, (0.5, -0.24, 1.0)), (170, (0.5, -0.24, 1.0))],
    )
    gesto_1 = por_accion(
        [(1, (0.22, -0.34, 0.66)), (14, (0.22, -0.34, 0.66)), (19, JARRA), (36, JARRA)],
        [(37, JARRA), (51, JARRA), (62, (0.36, -0.2, 0.6)), (64, JARRA)],
        [(67, JARRA), (78, JARRA)],
        [(97, JARRA), (101, (0.3, -0.36, 0.8)), (104, (0.3, -0.36, 0.8)), (110, (0.26, -0.36, 0.78)),
         (112, (0.26, -0.36, 0.78)), (124, (0.28, -0.36, 0.82)),
         (127, (0.28, -0.36, 0.82)), (138, (0.26, -0.34, 0.72))],
        [(141, (0.26, -0.34, 0.72)), (146, JARRA), (160, JARRA)],
    )
    con_torre = ([(52, 0), (53, 1), (59, 1), (61, 0)], [(69, 0), (71, 1), (74, 1), (76, 0)])
    a.manos(
        (gesto_0, gesto_1),
        (por_accion(0, *con_torre, 0, 0),
         por_accion(0, *con_torre,
                    [(97, 0), (98, 0.8), (99, 1), (101, 0), (104, 0), (105, 1),
                     (107, 1), (108, 0.4), (109, 1), (111, 1), (112, 0.4),
                     (114, 1),
                     (122, 1), (124, 0), (127, 0), (129, 1), (136, 1), (138, 0)],
                    [(152, 0), (154, 1), (158, 1), (160, 0)])),
        (objeto_0, objeto_1),
    )


def anima_vecina(escena):
    """La vecina, con chaqueta violeta."""
    v = Persona(escena, "Vecina", violet, "#3a2430", "#8f5b3e", PORCELANA, "#34406a")
    ball(v.cabeza, (0, 0.1, 0.04), (0.2, 0.14, 0.2), "#3a2430")  # media melena
    ring(v.cabeza, (0, 0.05, 0.2), 0.205, 0.018, MENTA_2, rot=(deg(62), 0, 0))  # diadema
    sitio, giro = VECINA["sitio"], VECINA["giro"]
    centro = CASILLA
    ella = (-0.1, 1.1, 1.8)
    mesa = en_hoja(0, 0)
    suya = lambda f: suma(suya_sitio(f), (0, 0, 0.2))
    frente = (0.2, -4, 1.5)
    mira_5 = curva((141, 0), (143, 1))
    v.anda(
        sitio=sitio, giro=giro,
        inclina=por_accion(
            [(1, 2), (3, 6), (8, 6), (9, -3), (11, 0), (13, 0), (14, -7), (16, 14, "a"), (18, 4), (20, 0), (25, 0),
             (27, -5), (30, 2), (33, 5, "a"), (34, 0)],
            [(37, 8), (38, 12), (39, 4), (40, 16, "a"), (41, 3), (42, 17, "a"), (44, 0), (48, 3), (49, 0), (51, 0),
             (55, -5), (58, 6), (60, -8, "a"), (63, -5), (65, -6)],
            [(67, -6), (69, 2), (71, 8), (73, 0), (76, 0), (80, 0), (82, -7), (84, 15, "a"), (86, 2), (88, 7), (92, 7),
             (94, 0)],
            [(97, 0), (101, 4), (103, 22), (105, 8), (108, 0), (112, 0), (114, 8), (117, 2), (120, 2), (122, 6),
             (124, 0), (127, 0), (130, 6), (136, 6), (138, 0)],
            [(141, 0), (143, 6), (146, -7, "d"), (149, -4), (153, -4), (155, -10), (158, -4), (163, -4), (166, 2),
             (169, 0)],
        ),
        mira=por_accion(
            [(1, centro), (16, centro), (18, suma(centro, (0, 0, 0.6))), (20, centro), (25, centro),
             (27, (-1.8, -1.0, 0.9)), (30, (-0.9, -1.6, 1.9)), (33, SOBRE_FIN)],
            [(37, (-1.8, -1.6, 0.7)), (42, (-1.8, -1.6, 0.7)), (45, ella), (51, ella), (55, (-0.2, 0.9, 1.7)),
             (60, (-0.2, 0.5, 1.6)), (63, (0.1, -3, 1.6))],
            [(67, (0.1, -3, 1.6)), (70, ella), (73, ella), (76, GEMELA), (86, GEMELA), (87, centro), (88, centro),
             (90, (-1.8, -1.6, 1.0)), (92, (-1.4, -4, 1.4)), (94, frente)],
            [(97, ella), (100, ella), (103, (0.6, -0.1, 0.9)), (107, mesa), (112, mesa), (117, (*CAJA, 1.5)),
             (121, mesa), (128, mesa), (133, _BOCA), (137, (TRITURA[0], 0, 0.8)), (139, ella)],
            lambda f: mezcla(ella, suya(f), mira_5(f)),
        ),
        paso=por_accion(
            [(1, 18), (2, 18), (4, -22), (6, 22), (8, -14), (9, 0), (24, 0), (26, 14), (28, -8), (29, 0)],
            [(43, 0), (44, 20), (45, -22), (46, 24), (47, -18), (48, 0), (62, 0), (63, 8), (64, 0)],
            [(67, 0), (69, -8), (70, 0), (73, 0), (75, 16), (76, 0), (87, 0), (88, 20), (89, -24), (90, 22), (91, -20),
             (92, 22), (93, -14), (94, 0)],
            [(101, 0), (102, 14), (103, 0), (106, 0), (108, -14), (109, 0)],
            0),
        alto=lambda f: 0,
        tope=20,
    )
    borde_puerta = lambda s: lambda f: suma(
        (BISAGRA + 0.03, VALLA_Y, PUERTA_Z + 0.03),
        gira((PUERTA / 2 + s * 0.17, 0.02, 0), (0, 0, deg(puerta(f)))))

    def objeto(i):
        s = (-1, 1)[i]
        puerta_ = borde_puerta(s)

        def punto(f):
            if f <= 22:
                tecla = curva((14, 0), (16, 0.045, "a"), (17, 0.045), (19, 0))(f)
                return suma(CASILLA, (0.1, -0.14 + tecla, 0.04))
            if f <= 36:
                return suma(sobre_manos(f), gira((s * 0.23, 0, 0), (0, 0, deg(giro(f)))))
            if f <= 49:
                return puerta_(f)
            if f <= 77:
                p, r = torre(min(max(f, 58), 72))
                return suma(p, gira((s * 0.2, 0, 0.08), (0, 0, deg(r + 180))))
            if f <= 96:
                tecla = curva((82, 0), (84, 0.045, "a"), (85, 0.045), (87, 0))(f)
                return suma(GEMELA, (0.16, -0.14 + tecla, -0.04))
            return suma(carpeta_sitio(f), gira((0.0, -0.07, 0.02), carpeta_giro(f)))

        return punto

    pecho = (0.18, -0.32, 0.78)
    gesto_0 = por_accion(
        [(1, BAJA), (10, BAJA), (12, BAJA), (14, (0.22, -0.22, 0.96)), (20, (0.3, -0.26, 0.86)), (22, BAJA),
         (26, BAJA), (30, (0.24, -0.4, 0.9))],
        [(37, BAJA), (44, BAJA), (48, JARRA), (51, JARRA), (56, (0.22, -0.36, 0.7))],
        [(70, (0.22, -0.36, 0.7)), (74, (0.24, -0.34, 0.8)), (78, (0.2, -0.3, 0.8)),
         (80, (0.2, -0.3, 0.8)), (82, (0.2, -0.24, 0.9)),
         (87, BAJA), (92, BAJA), (94, (0.44, -0.2, 1.14))],
        [(97, (0.24, -0.36, 0.76)), (100, BAJA), (112, BAJA), (114, (0.12, -0.48, 0.96)), (117, (0.12, -0.46, 0.9)),
         (120, BAJA), (138, BAJA)],
        [(141, BAJA), (143, (0.3, -0.26, 0.6)), (146, (0.42, -0.14, 1.36), "d"), (149, (0.42, -0.14, 1.31)),
         (163, (0.42, -0.14, 1.31)), (167, (0.24, -0.34, 0.86)), (169, pecho)],
    )
    gesto_1 = por_accion(
        [(1, BAJA), (26, BAJA), (30, (0.24, -0.4, 0.9))],
        [(37, BAJA), (44, BAJA), (48, JARRA), (51, JARRA), (56, (0.22, -0.36, 0.7))],
        [(70, (0.22, -0.36, 0.7)), (74, BAJA), (94, BAJA)],
        [(97, BAJA), (107, BAJA), (109, JARRA), (121, JARRA), (123, (0.3, -0.36, 0.9)), (125, pecho), (130, pecho),
         (136, pecho), (138, BAJA)],
        [(141, BAJA), (163, BAJA), (169, BAJA)],
    )
    v.manos(
        (gesto_0, gesto_1),
        (por_accion([(14, 0), (16, 1), (17, 1), (19, 0), (30, 0), (33, 1)],
                    [(37, 0), (38, 1), (43, 1), (44, 0), (57, 0), (59, 1), (66, 1)],
                    [(67, 1), (70, 1), (72, 0), (82, 0), (84, 1), (85, 1), (87, 0)], 0, 0),
         por_accion([(30, 0), (33, 1)],
                    [(37, 0), (38, 1), (43, 1), (44, 0), (57, 0), (59, 1), (66, 1)],
                    [(67, 1), (70, 1), (72, 0)],
                    [(101, 0), (103, 1), (105, 1), (107, 0)], 0)),
        (objeto(0), objeto(1)),
    )


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    dintel = hacer_mostrador(escena)
    hacer_cajon(escena)
    farol, casilla, gemela = hacer_recinto(escena)
    hacer_cinta(escena)
    revisa = hacer_bandeja(escena)
    atril = hacer_atril(escena)
    tritura = hacer_trituradora(escena)
    hacer_carpeta(escena)
    hacer_torre(escena)
    hacer_sobre(escena)
    hacer_planta(escena, 2.2, -1.62)
    anima_empleada(escena)
    anima_vecina(escena)

    # Menta cuando la ley se cumple, coral cuando hay trabas, ámbar cuando queda por revisar.
    late = (1.06, 1.02, 1)
    enciende(dintel[0], (30, 36, True), (89, 96, True), (123, 140, True), salto=late)
    enciende(dintel[1], (63, 66, True), (67, 68, False), salto=late)
    enciende(dintel[2], (169, FIN, True), salto=late)
    enciende(farol[0], (28, 36, True), (87, 96, True))
    enciende(farol[1], (40, 66, True), (67, 85, False))
    enciende(casilla, (20, 36, True), (37, 84, False), salto=late)
    enciende(gemela, (84, 96, True), salto=late)
    enciende(atril, (122, 140, True), salto=late)
    enciende(tritura, (134, 138, True), salto=late)
    enciende(revisa[0], (169, FIN, True), salto=(0.6, 1.14, 1))
    enciende(revisa[1], (169, FIN, False))
    return dict(ACCIONES)
