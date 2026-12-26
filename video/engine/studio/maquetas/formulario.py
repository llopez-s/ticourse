"""El formulario: falta un dato, lo tiene un ministerio y de ahí sale, sin que el vecino traiga más papeles.

Un impreso de papel marfil gigante, en un atril de nogal sobre un escritorio burdeos, con cinco renglones, un sello de
latón y, en el centro, el hueco del dato con su contorno ámbar. A la derecha, un ministerio de granito con frontón,
cuatro columnas y un cajón en la base. A la izquierda, un vecino con su carpeta. Pluma y tintero. No hay letras.

- `hueco`: la pluma escribe los renglones de arriba, llega al hueco, rebota y cae; el contorno late y el vecino se
  encoge de hombros.
- `pide`: el vecino va a sacar papeles; se abre el cajón del ministerio y asoma la ficha cian; él guarda la carpeta.
- `rellena`: la ficha vuela al hueco, cae el sello menta y el vecino levanta los brazos.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  hueco    1 la pluma escribe tres renglones seguidos y se aparta                             reposo 12-13
          14 pica en el hueco (17), rebota y se queda fuera                                   reposo 21-22
          23 la pluma cae a la mesa (26); el contorno crece y late; el vecino se encoge       reposo 29-30
  pide    31 el vecino abre la carpeta y saca tres papeles                                    reposo 41-42
          43 se abre el cajón (48), sube la ficha cian y él se vuelve a mirarla               reposo 53-54
          55 los papeles bajan (58), la carpeta se cierra (61) y él respira                   reposo 63-64
  rellena 65 la ficha toma impulso, vuela y encaja en el hueco (73), que tiembla              reposo 77
          78 cae el sello menta (83) y el formulario acusa el golpe                           reposo 86
          87 el vecino salta con los brazos en alto y el cajón se cierra (90)                 reposo 93-94
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.55, 14, 13)
ACCIONES = dict(hueco=[1, 30], pide=[31, 64], rellena=[65, 94])
# La pluma al final del primer renglón y en pleno rebote, los papeles en alto, el cajón y la ficha pasados de largo, la
# ficha en lo alto del arco, el sello en el aire y el salto del vecino.
EXTREMOS = [5, 19, 26, 40, 50, 70, 78, 90]
# El cajón está abierto desde 50 y la ficha, asomada desde 52; el sello menta, puesto desde 83.
LATE_ANCHORS = {"pide": 50, "ficha": 52, "rellena": 83}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "hueco1": (-0.2, 0.5317, 1.9051),  # el centro del hueco (siempre); tapado por la ficha en 73-94
    "ficha": (1.75, -0.55, 1.46),  # la ficha, asomada en el cajón (52-65)
    "ministerio": (1.75, -0.11, 2.5),  # el frontón (siempre)
    "vecino": (-1.72, -0.55, 1.9795),  # la cara (siempre, salvo en los saltos)
    "hueco": (0.25, 0.5618, 2.1586),  # esquina del contorno, donde rebota la pluma (siempre)
    "pide": (1.75, -0.82, 0.95),  # el frente del cajón, abierto (50-87)
    "rellena": (0.4, 0.3578, 1.2543),  # el sello menta (83-94)
    "foco": (-0.45, 0.6303, 2.5274),  # los renglones escritos, sobre el hueco
}

T = 0.68  # tablero del escritorio
FIN = ACCIONES["rellena"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
CAM = CAMERA[2]

BURDEOS, BURDEOS_2, BURDEOS_3 = "#7d2f3f", "#97435a", "#5e2130"
MARFIL, MARFIL_2, CREMA = "#f7efdc", "#e6d9bb", "#ead9b5"
NOGAL, NOGAL_2 = "#7a5138", "#5c3a26"
GRANITO, GRANITO_2, GRANITO_3 = "#aab0b6", "#878e96", "#c6cbcf"
TINTA = "#2c4470"
PLUMA, PLUMA_2 = "#2f5f9e", "#5b8fc9"
CIAN = "#27bfd2"
CARPETA, CARPETA_2 = "#4d8a78", "#3a6d5e"
PIEL, CANA = "#d9a07a", "#8b8f98"

# Formulario: origen en el centro de su borde de abajo; la cara mira a -y.
SITIO, VUELCO = (-0.2, 0.42, T + 0.2), -9.0
ANCHO, ALTO = 1.7, 2.3
HUECO, HUECO_L, HUECO_H = 1.03, 0.9, 0.45
RENGLONES = ((1.86, 1.24), (1.66, 1.24), (1.46, 0.96))  # (altura, largo); todos salen de x = -0.62
SELLO = (0.6, -0.07, 0.36)
MX, MY = 1.75, 0.35  # ministerio
ABRE = 0.62
FICHA_Y = MY - 0.24  # la ficha dentro del cajón cerrado
VX, VY = -1.72, -0.35  # vecino
CX, CY = -1.72, -0.98  # carpeta
CARP_L, CARP_H = 0.86, 0.6
E = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def salto(f, a, b, alto):
    """Altura de un bote entre dos poses."""
    t = (f - a) / (b - a)
    return 4 * alto * t * (1 - t) if a < f < b else 0.0


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def forma(p):
    """Un punto del formulario, en el mundo."""
    c, s = cos(deg(VUELCO)), sin(deg(VUELCO))
    return suma(SITIO, (p[0], p[1] * c - p[2] * s, p[1] * s + p[2] * c))


# La pluma: dónde está la punta y hacia dónde apunta el otro extremo.
ESCRIBE = (0.74, -0.55, 0.36)
TUMBADA = (1.0, 0.06, 0.17)
MESA_PLUMA = (-0.12, -1.18, T + 0.03)


def _escritura():
    filas, f = [(1, forma((-0.66, -0.4, 1.94)))], 3
    for z, largo in RENGLONES:
        filas += [(f, forma((-0.62, -0.05, z))), (f + 2, forma((-0.62 + largo, -0.05, z))),
                  (f + 3, forma((0.0, -0.3, z - 0.08)))]
        f += 3
    filas.pop()
    return filas


PUNTA = pista(*_escritura(), (12, forma((0.34, -0.42, 1.5))), (13, forma((0.34, -0.42, 1.5))),
              (15, forma((0.3, -0.72, 1.62))), (17, forma((0.0, -0.07, HUECO))), (19, forma((0.5, -1.0, 1.4))),
              (21, forma((0.52, -0.8, 1.2))), (22, forma((0.52, -0.8, 1.2))), (24, forma((0.4, -0.95, 1.26))),
              (26, MESA_PLUMA), (27, suma(MESA_PLUMA, (0, 0, 0.12))), (28, MESA_PLUMA), (FIN, MESA_PLUMA))
CAIDA = pista((1, ESCRIBE), (15, ESCRIBE), (17, (0.6, -0.7, 0.4)), (19, (0.7, -0.35, 0.62)), (21, ESCRIBE),
              (22, ESCRIBE), (24, (0.6, -0.4, 0.7)), (26, TUMBADA), (FIN, TUMBADA))


def renglon(i, f):
    """Parte escrita del renglón `i`, al paso de la pluma."""
    return min(1, max(0.0, suave(min(1, max(0, (f - 3 - 3 * i) / 2)))))


# El cajón y la ficha.
CAJON = pista((1, 0.0), (43, 0.0), (44, 0.07), (45, 0.02), (48, ABRE + 0.07), (50, ABRE), (64, ABRE), (65, ABRE),
              (87, ABRE), (88, ABRE + 0.06), (90, 0.0), (FIN, 0.0))
SUBE = pista((1, 0.0), (47, 0.0), (50, 0.56), (52, 0.45), (53, 0.47), (59, 0.47), (61, 0.56), (63, 0.47), (64, 0.47),
             (65, 0.47), (67, 0.3))
ENCAJE = forma((0.0, -0.075, HUECO))
SALE = 67
ARCO = dict(valores_lanza(SALE, 73, (MX, FICHA_Y - ABRE, T + 0.31 + 0.3), ENCAJE, 0.95))


def ficha(f):
    """(posición, giro en grados) de la ficha hasta que encaja."""
    if f <= SALE:
        return (MX, FICHA_Y - CAJON(f), T + 0.31 + SUBE(f)), (0.0, 0.0, 0.0)
    t = min(1, (f - SALE) / 6)
    return ARCO[min(f, 73)], (VUELCO * t, -360 * suave(t), 0.0)


# La carpeta y sus papeles.
TAPA = pista((1, 0.0), (31, 0.0), (32, -4.0), (36, 160.0), (37, 150.0), (58, 150.0), (59, 156.0), (61, 0.0), (FIN, 0.0))
CARPETA_Z = pista((1, 0.0), (61, 0.0), (62, 0.1), (63, 0.0), (FIN, 0.0))


def papel(i, f):
    """Cuánto asoma el papel `i`."""
    a = 34 + 2 * i
    alto = 0.43 - 0.13 * i
    return pista((1, 0.0), (a, 0.0), (a + 3, alto + 0.07), (a + 4, alto), (54, alto), (55, alto + 0.06),
                 (57 + i % 2, 0.0), (FIN, 0.0))(f)


def carpeta(p, f):
    c, s = cos(deg(CAM)), sin(deg(CAM))
    return CX + p[0] * c - p[1] * s, CY + p[0] * s + p[1] * c, T + CARPETA_Z(f) + p[2]


def _papel(f):
    return carpeta((-0.2, 0.04, CARP_H + 0.04 + papel(0, f)), f)


def _canto(f):
    return carpeta((0.34, 0.06, CARP_H + 0.02), f)


# El vecino. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose).
BAJA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
ALTA = {s: (s * 0.4, -0.12, 1.27) for s in (-1, 1)}
PALMAS = {s: (s * 0.58, -0.24, 0.86) for s in (-1, 1)}
PECHO = {s: (s * 0.12, -0.3, 0.72) for s in (-1, 1)}
RUMBO = pista((1, CAM + 26), (13, CAM + 26), (17, CAM + 40), (22, CAM + 40), (26, CAM), (30, CAM), (31, CAM),
              (47, CAM), (51, CAM + 52), (54, CAM + 52), (57, CAM), (64, CAM), (65, CAM + 48), (76, CAM + 34),
              (86, CAM + 34), (89, CAM + 6), (94, CAM + 6))
ALZA = pista((1, 0.0), (17, 0.0), (18, 0.12), (20, 0.0), (23, 0.0), (24, -0.04), (26, 0.16), (28, 0.09), (30, 0.09),
             (31, 0.0), (47, 0.0), (49, 0.16), (51, 0.0), (57, 0.0), (59, 0.1), (62, -0.03), (64, 0.0), (72, 0.0),
             (74, 0.12), (76, 0.0), (86, 0.0), (87, -0.06), (90, 0.36), (92, 0.0), (94, 0.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = pista((1, (-8, 0, 10)), (13, (-4, 0, 10)), (22, (0, 0, 10)), (26, (6, 17, 0)), (30, (6, 17, 0)),
               (31, (0, 0, 0)), (34, (22, 0, 0)), (42, (16, 0, 0)), (47, (16, 0, 0)), (51, (-6, 0, 10)),
               (54, (-6, 0, 10)), (57, (20, 0, 0)), (59, (-12, 0, 0)), (62, (8, 0, 0)), (64, (0, 0, 0)),
               (65, (0, 0, 10)), (70, (-16, 0, 6)), (76, (-2, 0, 10)), (83, (-6, 0, 10)), (90, (-12, 0, 0)),
               (94, (-8, 0, 0)))
MANOS = {
    -1: ((1, "c", BAJA[-1]), (23, "c", BAJA[-1]), (26, "c", PALMAS[-1]), (30, "c", PALMAS[-1]), (31, "c", BAJA[-1]),
         (34, "e", _papel), (43, "e", _papel), (46, "e", _papel), (58, "e", _papel), (60, "c", PALMAS[-1]),
         (63, "c", PECHO[-1]), (64, "c", PECHO[-1]), (65, "c", BAJA[-1]), (87, "c", BAJA[-1]), (90, "c", ALTA[-1]),
         (94, "c", ALTA[-1])),
    1: ((1, "c", BAJA[1]), (23, "c", BAJA[1]), (26, "c", PALMAS[1]), (30, "c", PALMAS[1]), (31, "c", BAJA[1]),
        (33, "e", _canto), (46, "e", _canto), (49, "c", (0.46, -0.3, 1.02)), (54, "c", (0.46, -0.3, 1.02)),
        (57, "e", _canto), (59, "c", PALMAS[1]), (63, "c", PECHO[1]), (64, "c", PECHO[1]), (65, "c", BAJA[1]),
        (87, "c", BAJA[1]), (90, "c", ALTA[1]), (94, "c", ALTA[1])),
}


def al_cuerpo(p, f):
    c, s = cos(deg(RUMBO(f))), sin(deg(RUMBO(f)))
    dx, dy = p[0] - VX, p[1] - VY
    return (dx * c + dy * s) / E, (dy * c - dx * s) / E, (p[2] - T - ALZA(f)) / E


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    filas = MANOS[lado]
    a, b = next(((p, q) for p, q in zip(filas, filas[1:]) if p[0] <= f <= q[0]), (filas[-1],) * 2)
    p, q = (al_cuerpo(m[2](f), f) if m[1] == "e" else m[2] for m in (a, b))
    mano = mezcla(p, q, 0 if a is b else suave((f - a[0]) / (b[0] - a[0])))
    d = tuple(m - h for m, h in zip(mano, (lado * HOMBRO[0], *HOMBRO[1:])))
    largo = min(0.64, max(0.3, hypot(*d)))
    return (asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    crudo = dict(
        hueco1=forma((0.0, -0.05, HUECO)),
        ficha=(MX, FICHA_Y - ABRE - 0.04, T + 0.78),
        ministerio=(MX, MY - 0.46, T + 1.82),
        vecino=(VX, VY - 0.2, T + 1.13 * E),
        hueco=forma((HUECO_L / 2, -0.06, HUECO + HUECO_H / 2 + 0.03)),
        pide=(MX, MY - 0.55 - ABRE, T + 0.27),
        rellena=forma(suma(SELLO, (0, -0.05, 0))),
        foco=forma((-0.25, -0.05, 1.66)),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in crudo.items()}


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


def gira(ob, valor):
    """`valor(f)` en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro de `ob`, que se repite en los extremos de cada acción."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_escritorio(parent):
    """Escritorio burdeos con canto claro, cajones con tirador de latón, carpeta de cuero y libros."""
    box(parent, (0, 0, 0.49), (4.72, 2.62, 0.26), BURDEOS_3, 0.03)
    box(parent, (0, 0, T - 0.04), (4.94, 2.84, 0.08), BURDEOS, 0.03)
    box(parent, (0, -1.41, T - 0.04), (4.8, 0.03, 0.03), brass(), 0.008)
    for x in (-1.5, 0.0, 1.5):
        box(parent, (x, -1.32, 0.49), (1.36, 0.03, 0.17), BURDEOS_2, 0.012)
        box(parent, (x, -1.36, 0.49), (0.3, 0.05, 0.035), brass(), 0.012)
    box(parent, (-0.1, -0.35, T + 0.004), (2.1, 1.98, 0.016), BURDEOS_2, 0.006)
    for x in (-1.12, 0.92):
        for y in (-1.31, 0.61):
            box(parent, (x, y, T + 0.012), (0.16, 0.16, 0.014), brass(), 0.004)
    libros = group("Libros", parent, (-1.62, 0.72, T))
    for i, (w, h, c, g) in enumerate(((0.9, 0.17, TINTA, 4), (0.8, 0.14, "#b98a3e", -7), (0.72, 0.12, BURDEOS_2, 10))):
        k = group("Libro", libros, (0, 0, (0.0, 0.17, 0.31)[i]), (0, 0, deg(g)))
        box(k, (0, 0, h / 2), (w, 0.56, h), c, 0.02)
        box(k, (0.02, -0.02, h / 2), (w - 0.02, 0.55, h - 0.05), MARFIL, 0.008)
    t = group("Tintero", parent, (2.2, -1.16, T))
    cyl(t, (0, 0, 0.02), 0.22, 0.04, brass(), 0.012, n=36)
    cyl(t, (0, 0, 0.14), 0.18, 0.22, TINTA, 0.05, n=36, top=0.14)
    cyl(t, (0, 0, 0.27), 0.095, 0.06, brass(), 0.015, n=32)
    cyl(t, (0, 0, 0.303), 0.07, 0.01, ink, 0.003, n=28)
    return libros, t


def hacer_formulario(parent):
    """Atril de nogal e impreso. Devuelve el grupo que tiembla, los renglones y el contorno del hueco."""
    x, y, _ = SITIO
    box(parent, (x, y + 0.16, T + 0.05), (1.5, 0.66, 0.1), NOGAL_2, 0.03)
    for s in (-1, 1):
        box(parent, (x + s * 0.52, y + 0.42, T + 0.72), (0.09, 0.09, 1.4), NOGAL_2, 0.02, (deg(6), 0, 0))
    g = group("Formulario", parent, SITIO, (deg(VUELCO), 0, 0))
    box(g, (0, 0.075, ALTO / 2), (ANCHO + 0.17, 0.07, ALTO + 0.14), NOGAL, 0.03)
    box(g, (0, -0.08, -0.06), (ANCHO + 0.22, 0.3, 0.09), NOGAL, 0.03)
    box(g, (0, -0.215, -0.02), (ANCHO + 0.22, 0.035, 0.1), brass(), 0.012)
    for s in (-1, 1):
        for z in (0.02, ALTO - 0.02):
            box(g, (s * (ANCHO / 2 + 0.02), 0.03, z), (0.14, 0.03, 0.14), brass(), 0.012)
    box(g, (0.02, 0.02, ALTO / 2 - 0.01), (ANCHO, 0.03, ALTO), MARFIL_2, 0.01)
    box(g, (0, -0.01, ALTO / 2), (ANCHO, 0.04, ALTO), MARFIL, 0.012)
    box(g, (0, -0.05, ALTO), (0.6, 0.1, 0.13), brass(rims), 0.03)  # pinza
    cyl(g, (0, -0.09, ALTO + 0.06), 0.06, 0.4, brass(), 0.015, (0, pi / 2, 0), n=24)
    cara = -0.034
    box(g, (-0.2, cara, 2.08), (0.84, 0.012, 0.1), BURDEOS, 0.005)  # cabecera
    cyl(g, (0.56, cara, 2.05), 0.1, 0.012, BURDEOS_2, 0.004, FRONT, n=32)
    renglones = []
    for z, largo in RENGLONES:
        box(g, (-0.74, cara, z), (0.07, 0.012, 0.07), BURDEOS_2, 0.004)
        box(g, (-0.62 + largo / 2, cara + 0.002, z - 0.045), (largo, 0.008, 0.01), GRANITO_2, 0.002)
        r = group("Renglón", g, (-0.62, cara, z))
        box(r, (largo / 2, 0, 0), (largo, 0.016, 0.052), TINTA, 0.006)
        renglones.append(r)
    for z, largo in ((0.52, 0.5), (0.3, 0.62)):
        box(g, (-0.22 + largo / 2, cara, z), (largo, 0.014, 0.05), GRANITO_2, 0.006)
    # Sello de latón, con su cordoncillo y una estrella lisa de cuatro puntas.
    s = group("Sello de latón", g, (-0.54, cara, 0.4))
    cyl(s, Z, 0.2, 0.04, brass(), 0.012, FRONT, n=48)
    ring(s, (0, -0.022, 0), 0.155, 0.012, brass(rims), rot=FRONT)
    for a in (0, 45):
        box(s, (0, -0.026, 0), (0.13, 0.016, 0.13), brass(rims), 0.005, (0, deg(a), 0))
    # El hueco: recuadro oscuro y contorno ámbar.
    box(g, (0, cara, HUECO), (HUECO_L, 0.012, HUECO_H), ink, 0.004)
    box(g, (0, cara - 0.005, HUECO), (HUECO_L - 0.1, 0.01, HUECO_H - 0.1), CARA, 0.003)
    fuera = group("Contorno a la vista", g)
    c = group("Contorno", fuera, (0, cara - 0.02, HUECO))
    for d in (-1, 1):
        box(c, (0, 0, d * HUECO_H / 2), (HUECO_L + 0.08, 0.05, 0.075), lit(amber, 0.7), 0.018)
        box(c, (d * HUECO_L / 2, 0, 0), (0.075, 0.05, HUECO_H + 0.08), lit(amber, 0.7), 0.018)
    return g, renglones, fuera, c


def hacer_pluma(parent):
    """Pluma de ave gigante: la punta en el origen y el resto hacia +z."""
    g = group("Pluma", parent, Z, Z, 1.16)
    cyl(g, (0, 0, 0.07), 0.006, 0.14, brass(), 0.001, n=16, top=0.034)
    cyl(g, (0, 0, 0.19), 0.036, 0.12, brass(rims), 0.008, n=20)
    cyl(g, (0, 0, 0.8), 0.026, 1.2, MARFIL, 0.006, n=16, top=0.012)
    for i in range(6):  # barbas, a los dos lados del cañón
        z, w = 0.52 + i * 0.165, (0.11, 0.155, 0.17, 0.165, 0.14, 0.1)[i]
        for s in (-1, 1):
            ball(g, (s * w * 0.5, 0, z), (w * 0.62, 0.022, 0.15), PLUMA if (i + s) % 3 else PLUMA_2, n=20)
    return g


def hacer_ficha(parent):
    """El dato: ficha cian con canto claro, tres renglones y una estrella de latón. Centrada en el origen."""
    g = group("Ficha", parent)
    box(g, Z, (HUECO_L - 0.02, 0.05, HUECO_H - 0.02), PORCELANA, 0.02)
    box(g, (0, -0.014, 0), (HUECO_L - 0.08, 0.05, HUECO_H - 0.08), lit(CIAN, 0.75), 0.018)
    for z, w in ((0.1, 0.42), (0.0, 0.36), (-0.1, 0.42)):
        box(g, (0.34 - w / 2, -0.043, z), (w, 0.012, 0.042), PORCELANA, 0.005)
    for a in range(5):
        t = deg(90 + 72 * a)
        box(g, (-0.24 + 0.05 * cos(t), -0.045, 0.05 * sin(t)), (0.11, 0.02, 0.045), brass(), 0.008, (0, -t, 0))
    cyl(g, (-0.24, -0.045, 0), 0.05, 0.022, brass(), 0.005, FRONT, n=20)
    return g


def hacer_ministerio(parent):
    """Templo de granito: pedestal con cajón, gradas, cuatro columnas, puerta y frontón. Devuelve grupo y cajón."""
    g = group("Ministerio", parent, (MX, MY, T))
    for s in (-1, 1):
        box(g, (s * 0.61, 0, 0.29), (0.14, 1.0, 0.58), GRANITO_2, 0.02)
    box(g, (0, 0.46, 0.29), (1.3, 0.08, 0.58), GRANITO_2, 0.02)
    box(g, (0, 0, 0.03), (1.34, 1.0, 0.06), GRANITO_2, 0.015)
    box(g, (0, 0, 0.57), (1.4, 1.06, 0.07), GRANITO, 0.02)
    box(g, (0, 0.38, 0.3), (1.08, 0.04, 0.46), ink, 0.005)
    box(g, (0, 0.02, 0.64), (1.3, 0.96, 0.07), GRANITO_3, 0.015)
    box(g, (0, 0.06, 0.7), (1.2, 0.86, 0.06), GRANITO, 0.015)
    box(g, (0, 0.18, 1.12), (1.04, 0.5, 0.8), GRANITO_2, 0.015)
    box(g, (0, -0.08, 1.05), (0.3, 0.03, 0.62), NOGAL_2, 0.01)
    box(g, (0, -0.1, 1.05), (0.02, 0.012, 0.6), brass(), 0.003)
    for x in (-0.48, -0.16, 0.16, 0.48):
        box(g, (x, -0.26, 0.75), (0.21, 0.21, 0.05), GRANITO_3, 0.012)
        cyl(g, (x, -0.26, 1.12), 0.088, 0.72, GRANITO_3, 0.01, n=28, top=0.072)
        box(g, (x, -0.26, 1.5), (0.22, 0.22, 0.05), GRANITO_3, 0.012)
    box(g, (0, 0.03, 1.58), (1.3, 0.86, 0.12), GRANITO, 0.018)
    # Frontón: tímpano de tablas cada vez más cortas, tapado por las dos vertientes de la cubierta.
    for i in range(5):
        box(g, (0, 0.03, 1.67 + i * 0.06), (1.22 - i * 0.24, 0.76, 0.066), GRANITO_2, 0.004)
    for s in (-1, 1):
        box(g, (s * 0.35, 0.03, 1.82), (0.8, 0.94, 0.06), GRANITO_3, 0.015, (0, s * deg(26.5), 0))
    cyl(g, (0, -0.37, 1.76), 0.085, 0.03, brass(), 0.008, FRONT, n=32)
    ball(g, (0, -0.3, 2.04), 0.06, brass(), n=20)
    for s in (-1, 1):
        ball(g, (s * 0.66, -0.36, 1.7), 0.045, brass(), n=16)
    k = group("Cajón", g)
    box(k, (0, -0.51, 0.29), (1.06, 0.06, 0.48), GRANITO_3, 0.02)
    box(k, (0, -0.545, 0.29), (0.92, 0.02, 0.35), GRANITO, 0.012)
    line(k, [(-0.2, -0.55, 0.29), (-0.2, -0.63, 0.29), (0.2, -0.63, 0.29), (0.2, -0.55, 0.29)], 0.026, brass())
    box(k, (0, -0.09, 0.09), (1.0, 0.8, 0.03), NOGAL, 0.006)
    for s in (-1, 1):
        box(k, (s * 0.49, -0.09, 0.24), (0.03, 0.8, 0.32), NOGAL, 0.006)
    return g, k


def hacer_carpeta(parent):
    """Carpeta de pie, con solapa que se abre como un libro hacia la derecha y tres papeles dentro."""
    g = group("Carpeta", parent, (CX, CY, T), (0, 0, deg(CAM)))
    box(g, (0, 0.09, CARP_H / 2), (CARP_L, 0.035, CARP_H), CARPETA_2, 0.015)
    box(g, (0, 0.03, 0.02), (CARP_L, 0.14, 0.035), CARPETA_2, 0.012)
    box(g, (-0.27, 0.095, CARP_H + 0.04), (0.26, 0.03, 0.1), CARPETA_2, 0.015)  # pestaña
    hojas = []
    for i in range(3):
        h = group("Papel", g, (0, 0.06 - i * 0.026, 0))
        box(h, (0, 0, 0.3), (CARP_L - 0.1, 0.014, 0.52), (MARFIL, NIEBLA, MARFIL)[i], 0.004)
        for k in range(3):
            box(h, (-0.08 + 0.03 * k, -0.009, 0.48 - k * 0.09), (0.46 - 0.06 * k, 0.006, 0.03), GRANITO_2, 0.002)
        hojas.append(h)
    t = group("Solapa", g, (CARP_L / 2, -0.035, 0))
    box(t, (-CARP_L / 2, 0, CARP_H / 2), (CARP_L, 0.03, CARP_H - 0.04), CARPETA, 0.014)
    box(t, (-CARP_L / 2, 0.018, CARP_H / 2), (CARP_L - 0.1, 0.01, CARP_H - 0.14), CREMA, 0.003)
    box(t, (-CARP_L / 2, -0.018, 0.36), (0.44, 0.012, 0.17), MARFIL, 0.004)
    box(t, (-CARP_L / 2, -0.026, 0.36), (0.3, 0.008, 0.03), GRANITO_2, 0.002)
    box(t, (-CARP_L + 0.08, -0.018, CARP_H / 2), (0.04, 0.014, CARP_H - 0.05), BURDEOS_2, 0.005)
    return g, t, hojas


def hacer_vecino(parent):
    """Vecino de jersey crema, bufanda burdeos, pelo cano y gafas."""
    raiz = group("Vecino", parent)
    c = group("Cuerpo", raiz, Z, Z, E)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, CREMA)
        cyl(b, (0, 0, -0.185), 0.062, 0.37, CREMA, 0.02, top=0.074)
        ball(b, (0, 0, -BRAZO), 0.075, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, CREMA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.48), 0.226, 0.06, MARFIL_2, 0.02)
    ring(c, (0, 0, 0.91), 0.115, 0.045, BURDEOS_2)
    box(c, (0.09, -0.2, 0.76), (0.09, 0.04, 0.28), BURDEOS_2, 0.015, (deg(6), 0, 0))
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.2), (0.212, 0.172, 0.2), CANA)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ring(n, (s * 0.078, -0.195, 0.15), 0.055, 0.009, brass(), rot=FRONT)
    box(n, (0, -0.2, 0.152), (0.045, 0.01, 0.012), brass(), 0.003)
    graba(raiz, "location", lambda f: (VX, VY, T + ALZA(f)))
    gira(c, lambda f: (0, 0, RUMBO(f)))
    gira(n, CABEZA)


# Montaje ---------------------------------------------------------------------------------------------


def anima_formulario(parent):
    g, renglones, fuera, contorno = hacer_formulario(parent)
    for i, r in enumerate(renglones):
        graba(r, "scale", lambda f, i=i: (max(HIDE, renglon(i, f)), 1, 1))
    late = pista((1, 1.0), (17, 1.0), (18, 1.16), (20, 1.0), (23, 1.0), (26, 1.42), (28, 1.12), (30, 1.12), (31, 1.0),
                 (FIN, 1.0))
    graba(contorno, "scale", lambda f: (late(f),) * 3)
    visible(fuera, (1, 72))
    puesta = group("Dato puesto", g)
    box(puesta, (0, -0.045, HUECO), (HUECO_L + 0.09, 0.03, HUECO_H + 0.09), PORCELANA, 0.012)
    dato = hacer_ficha(puesta)
    dato.location = (0, -0.075, HUECO)
    asienta = pista((73, 1.16), (75, 0.97), (77, 1.0))
    graba(dato, "scale", lambda f: (asienta(f),) * 3)
    visible(puesta, (73, FIN))
    tiembla(g, (17, 22, (2.0, 2.4, 0)), (73, 77, (3.0, 3.0, 0)), (83, 87, (3.4, -3.4, 0)))


def anima_sello(parent):
    """El sello menta: cae desde delante y arriba y se queda en la esquina del impreso."""
    ve = group("Sello a la vista", parent)
    g = group("Sello menta", ve, Z, (deg(VUELCO), 0, 0))
    sitios, _ = (dict(filas) for filas in valores_cae(78, 86, (1.5, -1.3, 2.9), forma(SELLO)))
    talla = pista((78, 1.35), (83, 1.0), (84, 1.14), (86, 1.0))
    graba(g, "location", lambda f: sitios[min(86, max(78, f))])
    graba(g, "scale", lambda f: (talla(f),) * 3)
    cyl(g, Z, 0.4, 0.05, PORCELANA, 0.015, FRONT, n=64)
    for i in range(12):  # canto ondulado
        t = i * pi / 6
        cyl(g, (0.37 * cos(t), 0, 0.37 * sin(t)), 0.075, 0.05, PORCELANA, 0.012, FRONT, n=20)
    cyl(g, (0, -0.025, 0), 0.34, 0.05, lit(mint, 0.8), 0.015, FRONT, n=64)
    line(g, [(-0.17, -0.062, 0.0), (-0.045, -0.062, -0.13), (0.19, -0.062, 0.15)], 0.042, PORCELANA)
    visible(ve, (78, FIN))


def anima_pluma(parent):
    g = hacer_pluma(parent)
    graba(g, "location", PUNTA)

    def giro(f):
        x, y, z = CAIDA(f)
        n = hypot(x, y, z)
        return asin(-y / n), atan2(x, z), 0.0
    graba(g, "rotation_euler", giro)


def anima_ministerio(parent):
    g, cajon = hacer_ministerio(parent)
    graba(cajon, "location", lambda f: (0, -CAJON(f), 0))
    graba(g, "location", lambda f: (MX, MY, T + salto(f, 48, 52, 0.07) + salto(f, 90, 93, 0.1)))
    tiembla(g, (43, 48, 1.5), (66, 71, (2, 0, 0)))
    ve = group("Ficha a la vista", parent)
    v = hacer_ficha(ve)
    graba(v, "location", lambda f: ficha(f)[0])
    gira(v, lambda f: ficha(f)[1])
    visible(ve, (45, 72))


def anima_carpeta(parent):
    g, tapa, hojas = hacer_carpeta(parent)
    graba(g, "location", lambda f: (CX, CY, T + CARPETA_Z(f) + salto(f, 90, 93, 0.12)))
    gira(tapa, lambda f: (0, 0, TAPA(f)))
    for i, h in enumerate(hojas):
        graba(h, "location", lambda f, i=i: (0.03 * (i - 1), 0.06 - i * 0.026, papel(i, f)))


def build(parent, cfg):
    base(parent, 2.93, accent=gold)
    libros, tintero = hacer_escritorio(parent)
    anima_formulario(parent)
    anima_ministerio(parent)
    anima_carpeta(parent)
    hacer_vecino(parent)
    anima_pluma(parent)
    anima_sello(parent)
    tiembla(libros, (17, 22, 3), (48, 53, 3), (73, 78, 3), (83, 88, 4))
    tiembla(tintero, (26, 30, 9), (48, 53, 7), (83, 88, 7))
    return dict(ACCIONES)
