"""El salón y el despacho: la misma web se prueba desde casa, que queda fuera de la red, y desde dentro.

Dos portátiles enormes en dos decorados pegados, separados por un muro alto. A la izquierda, un salón de noche con sofá,
luna y lámpara, y el compañero en pijama; a la derecha, un despacho melocotón de día con archivador ocre y la técnica.
Tras el tabique del despacho flota la esfera de la red, con anillos de latón. No hay letras ni cifras.

- `casa`: el compañero teclea, su ficha cian sale del portátil, choca con el muro y cae. En su pantalla cae una persiana
  gris y él se lleva las manos a la cabeza. La primera pose es neutra: las dos pantallas están apagadas.
- `funciona`: la esfera gira y manda un pulso al portátil del despacho, que salta con un visto menta. En casa, la ficha
  vuelve a probar y vuelve a rebotar.
- `dentro`: la técnica abre el portátil y teclea; su ficha va a la esfera y vuelve; sube la persiana de la pantalla y
  aparece una portada con seis recuadros de colores.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  casa      1 teclea y el portátil brinca; la ficha cian sale de la pantalla y flota (10)       reposo 11-13
           14 la ficha coge impulso, choca con el muro (17), que tiembla, y cae al suelo (21)   reposo 22-23
           24 cae la persiana gris (27); él se vuelve y se lleva las manos a la cabeza          reposo 30-32
  funciona 33 la esfera gira y bota; el pulso cian vuela al portátil del despacho (39)          reposo 42-43
           44 salta el portátil con el visto menta (47); la técnica levanta los brazos          reposo 50-51
           52 en casa, la ficha coge impulso, choca con el muro (54) y cae (57)                 reposo 59-60
  dentro   61 la técnica levanta la tapa (67) y teclea                                          reposo 72-73
           74 la ficha vuela a la esfera (78), que bota, y vuelve a la pantalla (82)            reposo 84-85
           86 sube la persiana, la portada queda a la vista y ella levanta los brazos           reposo 90-92

La escena está girada `ESC` grados: la cámara la ve un poco desde la izquierda y enseña la cara del muro que da a casa.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.4, 1.4, -28, 14)
ACCIONES = dict(casa=[1, 32], funciona=[33, 60], dentro=[61, 92])
EXTREMOS = [15, 35, 45, 80]
# El choque, el visto menta en la pantalla del despacho y la portada, ya a la vista.
LATE_ANCHORS = {"casa": 17, "funciona": 46, "dentro": 89}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casa1": (-1.5034, -0.8163, 0.9),
    "oficina": (1.0388, -1.4501, 0.9),
    "muro": (-0.2322, -0.9315, 1.98),
    "esfera": (1.9302, 0.6318, 2.6),
    "casa": (-0.2763, -0.364, 2.12),
    "funciona": (1.3569, -0.6627, 1.3829),
    "dentro": (1.0653, -0.4234, 1.5452),
    "foco": (-0.0723, -0.7034, 1.5),
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["dentro"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -14  # giro de la escena en el mundo

INDIGO, INDIGO_2, INDIGO_3 = "#2b3468", "#3b478a", "#1c2349"
MELOCOTON, MELOCOTON_2, MELOCOTON_3 = "#f5bd9a", "#fbdcc5", "#e09a72"
NOGAL, NOGAL_2, HAYA, HAYA_2 = "#7d5236", "#5e3c27", "#ead2a8", "#cfae7a"
OCRE, OCRE_2, MARFIL = "#d9a648", "#b98330", "#f7efdc"
GRAFITO, GRIS, GRIS_2 = "#343943", "#8b97a3", "#6d7a87"
MURO_C, MURO_1, MURO_2 = "#56677a", "#8fa0af", "#a3b2bf"
CIAN, LUZ, LUNA = "#27bfd2", "#ffd58a", "#fff3cf"
VERDE, VERDE_2, VIOLETA = "#2f6b4f", "#24543e", "#8b74d6"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Portátiles: ancho, fondo, tablero de las mesas y sitio de cada uno (origen en el centro de la base).
PA, PF, TABLERO = 1.3, 0.84, S + 0.5
CASA, OFICINA = (-1.2, -0.72, TABLERO), (1.42, -0.72, TABLERO)
VUELTA = -8.0  # giro de los portátiles, hacia la cámara
ABIERTA = -104.0
MURO_X, MURO_Y, MURO_L, MURO_H = 0.3, 0.06, 1.96, 2.3
ESFERA = (1.72, 1.5, 2.5)
ESCALA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
FW, FH = 0.66, 0.46  # ficha

# Recorrido de la ficha de casa: pantalla, flotando, impulso, choque y suelo.
SALE = (-1.2, -0.62, 1.3)
FLOTA = (-1.12, -0.6, 2.12)
COGE = (-1.5, -0.62, 2.2)
CHOCA = (-0.15 - FW / 2 - 0.03, -0.42, 2.12)
SUELO = (-0.72, -1.5, S + 0.285)
# Y el de la ficha del despacho.
PANTALLA_O = (1.42, -0.62, 1.4)
LLEGA = (ESFERA[0] - 0.1, ESFERA[1] - 0.62, ESFERA[2])


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto. Con un tercer dato, «cae»
    acelera hasta el golpe y un número es la altura del arco."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for a, b in zip(hitos, hitos[1:]):
            if f == b[0]:
                return b[1]
            if f < b[0]:
                t, modo = (f - a[0]) / (b[0] - a[0]), b[2] if len(b) > 2 else None
                if modo is None:
                    return mezcla(a[1], b[1], (1 - cos(pi * t)) / 2)
                if modo == "cae":
                    return mezcla(a[1], b[1], t * t)
                return suma(mezcla(a[1], b[1], t), (0, 0, 4 * modo * t * (1 - t)))
        return hitos[-1][1]
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def bote(*poses, k=0.12):
    """Escala de una pieza que recibe un golpe en cada pose: se aplasta, se estira y se asienta."""
    fases = (1.0, -0.85, 0.35)
    def valor(f):
        for p in poses:
            if 0 <= f - p < len(fases):
                q = k * fases[f - p]
                return 1 + q / 2, 1 + q / 2, 1 - q
        return 1.0, 1.0, 1.0
    return valor


def en_portatil(sitio, p):
    return suma((*gira(p[:2], VUELTA), p[2]), sitio)


def en_tapa(sitio, x, d, grados, fuera=0.03):
    """Un punto de la cara de la pantalla, a distancia `d` de la bisagra, con la tapa a `grados`."""
    a = deg(-grados)
    return en_portatil(sitio, (x, PF / 2 - d * cos(a) - fuera * sin(a), 0.07 + d * sin(a) - fuera * cos(a)))


# Tapa del portátil del despacho: cerrada solo al empezar `dentro`.
TAPA = pista((1, ABIERTA), (60, ABIERTA), (61, 0.0), (63, 0.0), (66, ABIERTA - 9), (67, ABIERTA))
AGARRE = pista((61, PF), (63, PF), (66, PF * 0.55))

FICHA_C = pista((1, SALE), (6, SALE), (9, suma(FLOTA, (0, 0, 0.08))), (10, FLOTA), (13, FLOTA), (15, COGE),
                (17, CHOCA, "cae"), (21, SUELO, 0.42), (32, SUELO), (33, FLOTA), (51, FLOTA), (52, COGE),
                (54, CHOCA, "cae"), (57, SUELO, 0.4), (60, SUELO), (61, SALE))
FICHA_CG = pista((1, 0.0), (13, 0.0), (15, -16.0), (17, 6.0), (21, 372.0), (22, 368.0), (32, 368.0), (33, 0.0),
                 (51, 0.0), (52, -16.0), (54, 6.0), (57, -348.0), (58, -352.0), (60, -352.0), (61, 0.0))
FICHA_CT = pista((1, 0.12), (6, 0.12), (9, 1.12), (10, 1.0))
FICHA_O = pista((1, PANTALLA_O), (74, PANTALLA_O), (78, LLEGA, 0.45), (82, PANTALLA_O, 0.45))
FICHA_OT = pista((1, 0.15), (73, 0.15), (75, 1.0), (81, 1.0), (82, 0.35))

ESFERA_Z = pista((1, 0.0), (33, 0.0), (35, 0.3), (38, 0.0), (60, 0.0), (78, 0.0), (80, 0.26), (83, 0.0))
ESFERA_G = pista((1, 0.0), (33, 0.0), (41, 270.0), (60, 270.0), (61, 0.0), (76, 0.0), (83, 220.0))


class Papel:
    """Una persona junto a su portátil: hacia dónde mira y a dónde van sus manos en cada pose.

    Una mano va a un punto del cuerpo (tres números, sin escalar) o de la escena (función de la pose)."""

    def __init__(self, sitio, rumbo, cabeza, sube, manos):
        self.sitio, self.manos = sitio, manos
        self.rumbo, self.cabeza, self.sube = pista(*rumbo), pista(*cabeza), pista(*sube)

    def al_cuerpo(self, p, f):
        x, y = gira((p[0] - self.sitio[0], p[1] - self.sitio[1]), -self.rumbo(f))
        return x / ESCALA, y / ESCALA, (p[2] - S - self.sube(f)) / ESCALA

    def mano(self, lado, f):
        filas = self.manos[lado]
        def sitio(v):
            return self.al_cuerpo(v(f), f) if callable(v) else v
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return mezcla(sitio(a[1]), sitio(b[1]), (1 - cos(pi * (f - a[0]) / (b[0] - a[0]))) / 2)
        return sitio(filas[-1][1])

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def tecla(sitio, x, y, inicio, fin, turno):
    """La mano sobre el teclado: sube y baja en vaivén entre `inicio` y `fin` (duración par)."""
    p = en_portatil(sitio, (x, y, 0.13))
    def valor(f):
        alza = max(0, sin(pi * (f - inicio) / 2 + pi * turno)) if inicio < f < fin else 0
        return suma(p, (0, 0, 0.2 * alza))
    return valor


CAIDA = {s: (s * 0.31, -0.08, 0.46) for s in (-1, 1)}
TC = {s: tecla(CASA, -PA / 2 + 0.14 + 0.05 * s, -0.02 + 0.15 * s, 2, 8, s > 0) for s in (-1, 1)}
TO = {s: tecla(OFICINA, PA / 2 - 0.14 + 0.05 * s, -0.02 - 0.15 * s, 68, 72, s > 0) for s in (-1, 1)}


def borde_tapa(f):
    """El canto de la tapa por el que la técnica la levanta: la mano resbala hacia la bisagra al subirla."""
    return en_tapa(OFICINA, PA / 2, AGARRE(f), TAPA(f), 0.0)


def cabeza_manos(s, extra=0.0):
    return s * 0.27, -0.1, 1.24 + extra


def brazos_arriba(s, extra=0.0):
    return s * 0.38, -0.12, 1.4 + extra


COMPANERO = Papel(
    (-2.23, -0.6),
    rumbo=((1, 55.0), (23, 55.0), (28, -22.0), (32, -22.0), (33, 25.0), (51, 25.0), (53, 50.0), (55, 50.0),
           (57, 10.0), (60, 10.0), (61, 30.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (14, 0, -14)), (6, (14, 0, -14)), (9, (-14, 0, 0)), (15, (-14, 0, 0)), (17, (-10, 0, 14)),
            (21, (16, 0, 14)), (23, (16, 0, 14)), (27, (-8, 12, 0)), (29, (4, -8, 0)), (32, (4, -8, 0)),
            (33, (0, 0, 0)), (51, (0, 0, 0)), (53, (-12, 0, 0)), (57, (20, 0, 0)), (60, (20, 0, 0)), (61, (0, 0, 0)),
            (77, (0, 0, 0)), (80, (-6, 0, 24)), (92, (-6, 0, 24))),
    sube=((1, 0.0), (24, 0.0), (26, 0.1), (28, 0.0)),
    manos={s: ((1, TC[s]), (8, TC[s]), (11, CAIDA[s]), (24, CAIDA[s]), (27, cabeza_manos(s, 0.08)),
               (29, cabeza_manos(s)), (32, cabeza_manos(s)), (33, CAIDA[s]), (51, CAIDA[s]),
               (53, (s * 0.42, -0.3, 0.86)), (55, (s * 0.42, -0.3, 0.86)), (57, CAIDA[s]), (92, CAIDA[s]))
           for s in (-1, 1)},
)
TECNICA = Papel(
    (2.38, -0.6),
    rumbo=((1, -40.0), (33, -40.0), (35, -120.0), (37, -120.0), (41, -52.0), (43, -52.0), (46, -20.0), (60, -20.0),
           (61, -58.0), (73, -58.0), (76, -100.0), (80, -100.0), (83, -50.0), (85, -50.0), (88, -20.0), (92, -20.0)),
    cabeza=((1, (0, 0, 0)), (33, (0, 0, 0)), (35, (-16, 0, 0)), (38, (-16, 0, 0)), (41, (12, 0, 0)), (43, (12, 0, 0)),
            (46, (-14, 0, 0)), (60, (-14, 0, 0)), (61, (14, 0, 0)), (64, (14, 0, 0)), (67, (4, 0, 0)), (74, (4, 0, 0)),
            (77, (-16, 0, 0)), (80, (-16, 0, 0)), (83, (10, 0, 0)), (85, (10, 0, 0)), (88, (-14, 0, 0)),
            (92, (-14, 0, 0))),
    sube=((1, 0.0), (43, 0.0), (45, 0.16), (47, 0.0), (85, 0.0), (87, 0.16), (89, 0.0)),
    manos={s: ((1, CAIDA[s]), (43, CAIDA[s]), (45, brazos_arriba(s, 0.08)), (47, brazos_arriba(s)),
               (60, brazos_arriba(s)), (61, borde_tapa if s > 0 else CAIDA[s]),
               (66, borde_tapa if s > 0 else CAIDA[s]), (68, TO[s]), (73, TO[s]), (76, CAIDA[s]), (85, CAIDA[s]),
               (87, brazos_arriba(s, 0.08)), (89, brazos_arriba(s)), (92, brazos_arriba(s))) for s in (-1, 1)},
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        casa1=en_portatil(CASA, (0.0, -PF / 2 - 0.02, 0.04)),
        oficina=en_portatil(OFICINA, (0.0, -PF / 2 - 0.02, 0.04)),
        muro=(0.0, MURO_Y - MURO_L / 2 - 0.04, S + 1.62),
        esfera=(ESFERA[0], ESFERA[1] - 0.42, ESFERA[2] + 0.1),
        casa=(-MURO_X / 2 - 0.03, CHOCA[1], CHOCA[2]),
        funciona=en_tapa(OFICINA, 0.0, PF * 0.52, ABIERTA, 0.12),
        dentro=en_tapa(OFICINA, -0.36, PF * 0.74, ABIERTA, 0.05),
        foco=(0.1, -0.7, 1.5),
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


# Los dos decorados -----------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Disco melocotón con juntas y, encima, la media tarima índigo de casa, en tablas."""
    r, paso = 2.7, 0.36
    cyl(escena, (0, 0, S - 0.01), r, 0.02, MELOCOTON_2, 0.004, n=112)
    for i in range(-5, 3):
        largo = (r * r - (i * paso) ** 2) ** 0.5 - 0.02
        box(escena, (largo / 2, i * paso, S + 0.001), (largo, 0.018, 0.004), MELOCOTON_3, 0.001)
    for i in range(-7, 8):
        cerca = max(0, abs(i * paso) - paso / 2)
        largo = (r * r - cerca * cerca) ** 0.5
        box(escena, (-largo / 2, i * paso, S - 0.004), (largo, paso - 0.01, 0.02), (INDIGO_2, INDIGO)[i % 2], 0.006)


def hacer_salon(escena):
    """Pared índigo con ventana y luna, sofá con cojines, lámpara cálida y cuadro."""
    box(escena, (-1.38, 1.08, S + 1.2), (2.66, 0.14, 2.4), INDIGO, 0.03)
    box(escena, (-1.38, 1.0, S + 0.08), (2.6, 0.05, 0.16), INDIGO_3, 0.012)
    box(escena, (-1.38, 1.06, S + 2.43), (2.74, 0.22, 0.07), INDIGO_2, 0.02)
    v = group("Ventana", escena, (-1.62, 0.99, S + 1.72))
    box(v, Z, (1.06, 0.06, 0.94), MARFIL, 0.02)
    box(v, (0, -0.03, 0), (0.92, 0.03, 0.8), INDIGO_3, 0.008)
    cyl(v, (0.18, -0.05, 0.12), 0.19, 0.025, lit(LUNA, 1.5), 0.006, FRONT, n=48)
    cyl(v, (0.1, -0.062, 0.17), 0.15, 0.025, INDIGO_3, 0.004, FRONT, n=48)
    for x, z in ((-0.34, 0.26), (-0.2, -0.06), (-0.36, -0.22), (0.34, -0.24)):
        ball(v, (x, -0.05, z), 0.022, lit(LUNA, 1.6), n=10)
    box(v, (0, -0.055, 0), (0.035, 0.03, 0.82), MARFIL, 0.008)
    box(v, (0, -0.055, 0), (0.94, 0.03, 0.035), MARFIL, 0.008)
    box(v, (0, -0.08, -0.5), (1.14, 0.16, 0.05), MARFIL, 0.015)
    s = group("Sofá", escena, (-1.3, 0.52, S))
    box(s, (0, 0.0, 0.24), (1.7, 0.66, 0.3), "#6a5fb0", 0.07)
    box(s, (0, 0.27, 0.56), (1.7, 0.2, 0.6), "#6a5fb0", 0.08)
    for x in (-0.8, 0.8):
        box(s, (x, -0.02, 0.38), (0.22, 0.68, 0.4), "#574c9a", 0.08)
        cyl(s, (x, -0.24, 0.05), 0.035, 0.1, NOGAL_2, 0.01, n=14)
    for x, color in ((-0.42, OCRE), (0.4, "#c9d3f2")):
        box(s, (x, 0.06, 0.55), (0.36, 0.14, 0.34), color, 0.06, (deg(-14), 0, deg(8)))
    x, y = -2.46, 0.42
    cyl(escena, (x, y, S + 0.03), 0.17, 0.05, NOGAL_2, 0.015, n=36)
    cyl(escena, (x, y, S + 0.8), 0.022, 1.5, brass(), 0.006, n=16)
    cyl(escena, (x, y, S + 1.66), 0.26, 0.36, lit(LUZ, 1.5), 0.012, n=40, top=0.16)
    for z, r in ((1.48, 0.262), (1.84, 0.162)):
        ring(escena, (x, y, S + z), r, 0.014, brass())


def hacer_despacho(escena):
    """Tabique melocotón bajo, archivador ocre, planta y un cuadro con un sol."""
    box(escena, (1.38, 1.0, S + 0.66), (2.44, 0.12, 1.32), MELOCOTON, 0.03)
    box(escena, (1.38, 0.93, S + 0.08), (2.38, 0.05, 0.16), MELOCOTON_3, 0.012)
    box(escena, (1.38, 0.99, S + 1.35), (2.52, 0.2, 0.07), MARFIL, 0.02)
    a = group("Archivador", escena, (0.98, 0.62, S))
    box(a, (0, 0, 0.6), (0.6, 0.52, 1.16), OCRE, 0.035)
    box(a, (0, 0, 1.2), (0.64, 0.56, 0.05), OCRE_2, 0.018)
    for i in range(3):
        box(a, (0, -0.265, 0.24 + i * 0.36), (0.52, 0.03, 0.31), "#e6bd69", 0.014)
        box(a, (0, -0.295, 0.29 + i * 0.36), (0.2, 0.035, 0.035), brass(), 0.01)
        box(a, (0, -0.284, 0.17 + i * 0.36), (0.14, 0.01, 0.06), MARFIL, 0.004)
    for i, color in enumerate((CELESTE, VIOLETA, MARFIL)):
        box(a, (-0.16 + i * 0.1, 0.02, 1.37), (0.08, 0.32, 0.3), color, 0.012)
    m = group("Planta", escena, (2.34, 0.66, S))
    cyl(m, (0, 0, 0.17), 0.14, 0.34, PORCELANA, 0.03, n=36, top=0.19)
    mata = group("Mata", m, (0, 0, 0.34))
    for i, (giro, incl, alto) in enumerate(((10, 5, 1.0), (80, 18, 0.8), (165, 17, 0.86), (250, 20, 0.74),
                                            (320, 24, 0.6))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    for inicio in (35, 45, 78, 85):
        sacude(mata, inicio, inicio + 5, (3, 5, 0))
    limites(mata, "rotation_euler", Z)


def hacer_mesas(escena):
    """Mesa baja de nogal en casa y escritorio de haya en el despacho, con una taza en cada una."""
    for (x, y, z), tapa, pata, taza, tx in ((CASA, NOGAL, NOGAL_2, VIOLETA, 0.0), (OFICINA, HAYA, HAYA_2, OCRE, 0.0)):
        g = group("Mesa", escena, (x, y, 0), (0, 0, deg(VUELTA)))
        box(g, (0, -0.04, z - 0.035), (1.46, 1.08, 0.07), tapa, 0.025)
        box(g, (0, -0.04, z - 0.1), (1.32, 0.94, 0.07), pata, 0.015)
        for sx in (-1, 1):
            for sy in (-1, 1):
                cyl(g, (sx * 0.62, -0.04 + sy * 0.42, S + 0.2), 0.035, 0.4, pata, 0.01, n=18, top=0.05)
        t = group("Taza", g, (0.6 if x < 0 else -0.6, -0.49, z))
        cyl(t, (0, 0, 0.065), 0.045, 0.13, taza, 0.014, n=28, top=0.058)
        ring(t, (0.06, 0, 0.07), 0.034, 0.011, taza, rot=FRONT)


def hacer_muro(escena):
    """Muro alto de sillares: enseña a la cámara el canto y la cara que da a casa."""
    g = group("Muro", escena, (0, MURO_Y, S))
    nucleo = (MURO_X - 0.04, MURO_L - 0.04, MURO_H)
    box(g, (0, 0, MURO_H / 2), nucleo, MURO_C, 0.02)
    alto = MURO_H / 6
    for i in range(6):
        z = alto * (i + 0.5)
        box(g, (0, -MURO_L / 2, z), (MURO_X, 0.06, alto - 0.03), (MURO_1, MURO_2)[i % 2], 0.02)
        cortes = (-0.98, -0.33, 0.32, 0.98) if i % 2 else (-0.98, -0.65, 0.0, 0.65, 0.98)
        for j, (a, b) in enumerate(zip(cortes, cortes[1:])):
            box(g, (-MURO_X / 2, (a + b) / 2, z), (0.06, b - a - 0.03, alto - 0.03),
                (MURO_2, MURO_1)[(i + j) % 2], 0.02)
    box(g, (0, 0, MURO_H + 0.04), (MURO_X + 0.14, MURO_L + 0.12, 0.09), PORCELANA, 0.025)
    for f in (17, 54):
        sacude(g, f, f + 5, (0, 3.5, 0))
    limites(g, "rotation_euler", Z)
    # Rayos de rechazo alrededor del choque.
    r = group("Rechazo", escena, (-MURO_X / 2 - 0.08, CHOCA[1], CHOCA[2]))
    for a in (25, 65, 115, 155, 205, 245, 295, 335):
        c, d = cos(deg(a)), sin(deg(a))
        box(r, (0, 0.46 * c, 0.42 * d), (0.05, 0.24, 0.06), lit(coral, 1.3), 0.014, (deg(a), 0, 0))
    visible(r, (17, 19), (54, 56))


def hacer_esfera(escena):
    """La red: esfera de porcelana con dos anillos de latón inclinados y nudos cian, sobre una columna."""
    x, y, z = ESFERA
    cyl(escena, (x, y, S + 0.75), 0.1, 1.5, MURO_2, 0.02, n=32, top=0.07)
    cyl(escena, (x, y, S + 1.52), 0.2, 0.06, brass(), 0.018, n=40)
    e = group("Esfera", escena, ESFERA)
    ball(e, Z, 0.4, PORCELANA, n=48)
    giro = group("Anillos", e)
    for a, b in ((66, 0), (-58, 24)):
        ring(giro, Z, 0.5, 0.034, brass(), rot=(deg(a), deg(b), 0))
    for i in range(6):
        a, h = i * pi / 3, (0.16, -0.14)[i % 2]
        r = (0.4 ** 2 - h * h) ** 0.5
        ball(giro, (r * cos(a), r * sin(a), h), 0.07, lit(co, 1.3), n=16)
    graba(e, "location", lambda f: (x, y, z + ESFERA_Z(f)))
    en_grados(giro, lambda f: (0, 0, ESFERA_G(f)))


# Portátiles ------------------------------------------------------------------------------------------


def hacer_persiana(tapa, color, listones, baja):
    """Persiana de láminas que cuelga de lo alto de la pantalla; `baja(f)` va de casi 0 (recogida) a 1."""
    alto = PF - 0.12
    g = group("Persiana", tapa, (0, -PF + 0.06, -0.055))
    for i in range(6):
        box(g, (0, alto * (i + 0.5) / 6, -0.008), (PA - 0.12, alto / 6 - 0.012, 0.02), color, 0.006)
    box(g, (0, alto / 2, -0.002), (PA - 0.12, alto, 0.008), listones, 0.003)
    liston = group("Listón", tapa)
    box(liston, Z, (PA - 0.06, 0.055, 0.04), listones, 0.012)
    cyl(liston, (0, 0.05, 0), 0.03, 0.03, brass(), 0.008, n=16)
    graba(g, "scale", lambda f: (1, max(0.03, baja(f)), 1))
    graba(liston, "location", lambda f: (0, -PF + 0.08 + (alto - 0.03) * baja(f), -0.075))


def hacer_portatil(escena, sitio, canto, salto, golpes):
    """Portátil grande de porcelana. Devuelve la tapa; la pantalla es su cara inferior (arriba es -y)."""
    raiz = group("Portátil", escena, sitio, (0, 0, deg(VUELTA)))
    g = group("Base", raiz)
    box(g, (0, 0, 0.032), (PA, PF, 0.06), PORCELANA, 0.022)
    box(g, (0, -PF / 2, 0.03), (PA - 0.06, 0.02, 0.028), canto, 0.006)
    for i in range(4):
        box(g, (0, 0.24 - i * 0.105, 0.065), (PA - 0.2, 0.08, 0.014), CARA, 0.006)
        box(g, (0, 0.24 - i * 0.105, 0.074), (PA - 0.26, 0.05, 0.01), GRIS_2, 0.004)
    box(g, (0, -0.28, 0.065), (0.38, 0.17, 0.01), NIEBLA, 0.004)
    for s in (-1, 1):
        cyl(g, (s * 0.46, PF / 2 - 0.005, 0.065), 0.03, 0.2, brass(rims), 0.007, (0, pi / 2, 0), n=18)
    t = group("Tapa", g, (0, PF / 2, 0.075))
    box(t, (0, -PF / 2, 0.022), (PA, PF, 0.044), canto, 0.02)
    box(t, (0, -PF / 2, -0.002), (PA - 0.03, PF - 0.03, 0.012), PORCELANA, 0.005)
    box(t, (0, -PF / 2, -0.01), (PA - 0.1, PF - 0.1, 0.01), GRAFITO, 0.004)
    cyl(t, (0, -PF / 2, 0.05), 0.12, 0.014, PORCELANA, 0.004, n=32)
    graba(raiz, "location", lambda f: suma(sitio, (0, 0, salto(f))))
    graba(g, "scale", bote(*golpes))
    return t


def hacer_portatil_casa(escena):
    salto = pista((1, 0.0), (4, 0.0), (5, 0.07), (6, 0.0), (26, 0.0), (28, 0.12), (30, 0.0, "cae"))
    t = hacer_portatil(escena, CASA, VIOLETA, salto, (8, 27, 55))
    t.rotation_euler = (deg(ABIERTA), 0, 0)
    ve = group("Persiana a la vista", t)
    hacer_persiana(ve, GRIS, GRIS_2, pista((1, 0.0), (24, 0.0), (27, 1.0, "cae"), (92, 1.0)))
    visible(ve, (24, 92))


def hacer_visto(par, sitio):
    """Visto menta: disco grande con marca clara, en el plano de la pantalla."""
    g = group("Visto", par, sitio)
    cyl(g, Z, 0.34, 0.05, lit(mint, 0.9), 0.014, n=56)
    ring(g, (0, 0, -0.03), 0.3, 0.018, PORCELANA)
    line(g, [(-0.16, 0.0, -0.045), (-0.04, 0.12, -0.045), (0.18, -0.13, -0.045)], 0.04, PORCELANA)
    return g


def hacer_portatil_oficina(escena):
    salto = pista((1, 0.0), (43, 0.0), (45, 0.26), (47, 0.0, "cae"), (85, 0.0), (87, 0.14), (89, 0.0, "cae"))
    t = hacer_portatil(escena, OFICINA, CIAN, salto, (39, 47, 67, 81))
    en_grados(t, lambda f: (TAPA(f), 0, 0))
    m = -PF / 2
    ve = group("Pantalla encendida", t, (0, m, -0.017))
    box(ve, Z, (PA - 0.12, PF - 0.12, 0.008), lit("#9fd8ee", 0.7), 0.003)
    visible(ve, (39, 60))
    ve = group("Visto a la vista", t)
    v = hacer_visto(ve, (0, m, -0.05))
    talla = pista((1, 0.2), (43, 0.2), (46, 1.12), (47, 1.0))
    graba(v, "scale", lambda f: (talla(f),) * 3)
    visible(ve, (44, 60))
    # Portada: cabecera y seis recuadros de colores, tapados por la persiana hasta que sube.
    ve = group("Portada a la vista", t)
    p = group("Portada", ve, (0, m, -0.017))
    box(p, Z, (PA - 0.12, PF - 0.12, 0.008), lit(MARFIL, 0.6), 0.003)
    box(p, (0, -0.29, -0.008), (PA - 0.14, 0.11, 0.012), CIAN, 0.004)
    cyl(p, (-0.49, -0.29, -0.018), 0.035, 0.012, brass(), 0.003, n=5)
    for i, color in enumerate((VIOLETA, amber, mint, CELESTE, OCRE, HOJA)):
        c = group("Recuadro", p, (-0.37 + (i % 3) * 0.37, -0.09 + (i // 3) * 0.27, -0.012))
        box(c, Z, (0.32, 0.22, 0.03), color, 0.01)
        box(c, (0, 0.05, -0.018), (0.2, 0.03, 0.01), PORCELANA, 0.003)
        ball(c, (0, -0.035, -0.016), (0.045, 0.045, 0.014), PORCELANA, n=16)
        brinco = bote(85 + i % 3, k=0.3)
        graba(c, "scale", lambda f, brinco=brinco: (brinco(f)[0], brinco(f)[1], 1))
    visible(ve, (84, 92))
    ve = group("Persiana a la vista", t)
    hacer_persiana(ve, "#bfe3f0", CELESTE, pista((1, 1.0), (85, 1.0), (88, 0.0), (92, 0.0)))
    visible(ve, (61, 92))


# Fichas y pulso --------------------------------------------------------------------------------------


def hacer_ficha(par):
    """La consulta: ficha cian brillante con tres renglones y una estrella de latón, de cara a la cámara."""
    box(par, Z, (FW, 0.07, FH), lit(CIAN, 0.75), 0.025)
    box(par, (0, -0.03, 0), (FW - 0.07, 0.03, FH - 0.07), CIAN, 0.01)
    for i, w in enumerate((0.28, 0.34, 0.22)):
        box(par, ((w - 0.34) / 2 + 0.1, -0.052, 0.11 - i * 0.11), (w, 0.02, 0.045), PORCELANA, 0.006)
    cyl(par, (-0.2, -0.055, 0.02), 0.09, 0.03, brass(), 0.008, FRONT, n=5)


def anima_fichas(escena, giro):
    ve = group("Ficha de casa", escena)
    g = group("Vuelo", ve)
    hacer_ficha(g)
    graba(g, "location", FICHA_C)
    graba(g, "scale", lambda f: (FICHA_CT(f),) * 3)
    en_grados(g, lambda f: (0, FICHA_CG(f), giro))
    visible(ve, (6, 60))
    ve = group("Ficha del despacho", escena)
    g = group("Vuelo", ve)
    hacer_ficha(g)
    graba(g, "location", FICHA_O)
    graba(g, "scale", lambda f: (FICHA_OT(f),) * 3)
    vuelta = pista((73, 0.0), (74, 0.0), (78, 20.0), (82, 0.0))
    en_grados(g, lambda f: (0, vuelta(f), giro))
    visible(ve, (74, 82))
    # El pulso de la esfera al portátil, con dos estelas.
    camino = pista((1, LLEGA), (34, LLEGA), (39, PANTALLA_O, 0.35))
    for i, talla in enumerate((1.0, 0.62, 0.4)):
        ve = group("Pulso a la vista", escena)
        g = group("Pulso", ve, Z, (0, 0, deg(giro)), talla)
        ball(g, Z, 0.2, lit(co, 1.5), n=28)
        if i == 0:
            for r in (0.27, 0.35):
                ring(g, Z, r, 0.025, PORCELANA, rot=FRONT)
        graba(g, "location", lambda f, i=i: camino(f - i))
        visible(ve, (34 + i, 38 + (i > 0)))


# Personas --------------------------------------------------------------------------------------------


def hacer_persona(escena, papel, nombre, torso, manga, piernas, pies, pelo, piel, extra):
    """Persona articulada que sigue su papel."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, piernas, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.26, 0.09), pies, 0.035)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.072, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*papel.sitio, S + 0.01 + papel.sube(f)))
    en_grados(c, lambda f: (0, 0, papel.rumbo(f)))
    en_grados(n, papel.cabeza)


def aire_pijama(c, n):
    """Pijama verde botella: solapa y botones marfil, bajos y gorro de dormir caído."""
    ring(c, (0, 0, 0.905), 0.1, 0.028, MARFIL)
    box(c, (0, -0.205, 0.7), (0.03, 0.03, 0.36), MARFIL, 0.008, (deg(5), 0, 0))
    for z in (0.58, 0.7, 0.82):
        ball(c, (0.05, -0.215 + (z - 0.58) * 0.1, z), 0.018, MARFIL, n=10)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.12), 0.095, 0.045, MARFIL, 0.012, n=28)
        ball(c, (s * 0.1, -0.13, 0.09), 0.04, MARFIL, n=12)


def aire_tecnica(c, n):
    """Moño, cuello de la camisa, bolsillos del chaleco y cinturón."""
    ball(n, (0, 0.12, 0.41), (0.1, 0.1, 0.09), "#5a3425", n=20)
    ring(n, (0, 0.11, 0.35), 0.07, 0.016, brass())
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.05, 0.03, 0.38), MARFIL, 0.008, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.1, -0.198, 0.6), (0.1, 0.03, 0.09), OCRE_2, 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(escena)
    hacer_salon(escena)
    hacer_despacho(escena)
    hacer_mesas(escena)
    hacer_muro(escena)
    hacer_esfera(escena)
    hacer_portatil_casa(escena)
    hacer_portatil_oficina(escena)
    anima_fichas(escena, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_persona(escena, COMPANERO, "Compañero", VERDE, VERDE, VERDE_2, VIOLETA, "#332435", "#be7556", aire_pijama)
    hacer_persona(escena, TECNICA, "Técnica", OCRE, MARFIL, CARA, ink, "#5a3425", "#e0a67c", aire_tecnica)
    return dict(ACCIONES)
