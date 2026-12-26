"""El telefonillo del portal: la voz sube, pero quien abre está arriba.

Un portal en corte de tres plantas, estrecho y alto, de ladrillo rosado, con una puerta verde botella de dos hojas. A la
izquierda, en su propio pilar, un telefonillo gigante con rejilla, botones de latón y piloto; de él sale un tubo de
latón que acaba en una bocina ante la ventana de arriba, donde está la decisora. A la derecha, un ascensor que es solo
marco, con su polea y su contrapeso. Cada planta tiene su ventana: apagadas las tres, salvo cuando se dice.

- `habla`: alguien de la calle aprieta un botón y habla; tres aros suben por el tubo hasta la ventana. La puerta no
  se mueve.
- `decide`: la decisora descuelga, se asoma, mira y asiente; un pulso menta baja por el tubo, el piloto cambia de
  ámbar a menta y la puerta se abre de par en par.
- `piso`: con la puerta abierta, la persona entra en el ascensor y sube a la segunda planta (la de en medio). Se
  enciende en cian su ventana y ninguna más.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  habla   1 toma impulso y aprieta el botón (6); el panel tiembla y el piloto queda ámbar          reposo 10-11
         12 habla con la mano junto a la boca; tres aros suben por el tubo                         reposo 22-23
         24 la decisora mira la bocina, el auricular tiembla y la persona mira la puerta, cerrada  reposo 29-32
  decide 33 la decisora coge el auricular (36) y se lo lleva al oído (40)                          reposo 40-41
         42 se asoma, mira abajo y asiente                                                         reposo 48-49
         50 baja el pulso, piloto menta (54) y se abren las dos hojas                              reposo 61-64
  piso   65 cruza la puerta, entra en el ascensor y se vuelve                                      reposo 77-78
         79 el ascensor sube y el contrapeso baja                                                  reposo 87-88
         89 se enciende en cian la ventana de en medio y la persona alza el brazo                  reposo 93-96

La escena está girada `ESC` grados: la cámara ve el portal desde su derecha y el fondo del zaguán se adivina.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, suave, valores_gesto, valores_sacude
from maquetas.piezas import FRONT, HIDE, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, mint, rims, ring, violet

CAMERA = (7.0, 1.65, 28, 13)
ACCIONES = dict(habla=[1, 32], decide=[33, 64], piso=[65, 96])
# La mano atrás, los aros a medio tubo, la decisora asomada, las hojas pasadas de largo y el ascensor pasado de largo.
EXTREMOS = [3, 17, 46, 59, 71, 85]
# Los aros, ya junto a la bocina; el piloto, ya menta; la ventana de en medio, ya encendida.
LATE_ANCHORS = {"habla": 22, "decide": 54, "piso": 89}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "panel": (-1.6844, -0.6609, 1.44),  # la rejilla (siempre)
    "puerta": (-0.341, -0.0883, 0.95),  # el centro del vano: cerrada hasta 53, abierta desde 61
    "ventana": (0.099, 0.0139, 3.0),  # la ventana de arriba, con la decisora (siempre)
    "ascensor": (1.3455, 0.2699, 2.24),  # el hueco (siempre); desde 87, con la cabina parada ahí
    "persona": (-0.9325, -0.8379, 1.2088),  # la cabeza de quien llama, junto al panel (6-32)
    "habla": (-1.0135, -0.405, 3.1),  # sobre el aro de en medio, junto a la bocina (22-32)
    "decide": (-1.3717, -0.5866, 1.76),  # el piloto; menta desde 54
    "piso": (-0.304, 0.0078, 2.01),  # el cristal de en medio, encendido desde 89
    "foco": (-0.4456, -0.0626, 1.62),  # sobre la puerta, entre el panel y el ascensor
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["piso"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 8  # giro de la escena en el mundo; la cámara queda 20 grados a su derecha

LADRILLO, LADRILLO_2, LADRILLO_3 = "#cf9a90", "#dcb0a6", "#bd857c"
JUNTA, PIEDRA, CREMA = "#ead2c8", "#f3ebdc", "#efe0bd"
VERDE, VERDE_2, VERDE_3 = "#14573f", "#1f7355", "#0d3a2b"
MADERA, MADERA_2, BARRO = "#a8683f", "#7d4a2b", "#b9785f"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Portal: borde izquierdo y derecho, fondo, y altura del suelo de cada planta.
X0, X1, MURO, HONDO = -0.95, 0.95, 0.14, 0.97
PASO = S + 0.06  # suelo del zaguán y del ascensor parado abajo
PLANTA2, PLANTA3, TEJADO = 1.62, 2.38, 3.4
BAJO2, BAJO3, ALTO3 = 1.76, 2.52, 3.3  # alféizares y dintel de arriba
PUERTA = (-0.8, 0.1, 1.47)  # quicio izquierdo, quicio derecho y altura
ABRE = 105.0
# Telefonillo: centro del panel (x, cara de delante, z) y botón que se aprieta, medido desde ese centro.
PANEL = (-1.68, -0.37, 1.24)
BOTON = (0.2, -0.05, -0.3)
PILOTO = (0.24, -0.02, 0.52)
# Tubo: sube recto, dobla con radio CODO y acaba en la bocina.
TUBO_X, TUBO_Y, TUBO_Z, CODO, TUBO_ALTO, TUBO_FIN = -1.68, -0.26, 1.95, 0.3, 2.9, -0.66
# Ascensor: centro del hueco, media anchura y medio fondo; altura de la cabina.
HUECO, MEDIO, CABINA = (1.37, 0.45), (0.37, 0.37), 1.14
SUBIDA = PLANTA2 - PASO
POLEA = 3.2
GANCHO = (0.5, 0.0, 2.75)  # el auricular colgado
DECISORA, ESC_D = (0.1, 0.42, 2.06), 0.85
ESC_C = 0.76
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def temblor(*sacudidas):
    """Grados de varias sacudidas [(inicio, fin, grados)] que no se pisan; cero entre ellas."""
    valores = {f: v for tramo in sacudidas for f, v in valores_sacude(*tramo)}
    return lambda f: valores.get(f, 0.0)


LARGO_1 = TUBO_ALTO - CODO - TUBO_Z
LARGO_2 = CODO * pi / 2
LARGO = LARGO_1 + LARGO_2 + TUBO_FIN - TUBO_X - CODO


def en_tubo(s):
    """(punto, giro) del tubo a la distancia `s` de su base; el giro va de 0 (vertical) a 90 grados."""
    if s <= LARGO_1:
        return (TUBO_X, TUBO_Y, TUBO_Z + s), 0.0
    if s <= LARGO_1 + LARGO_2:
        a = (s - LARGO_1) / CODO
        return (TUBO_X + CODO * (1 - cos(a)), TUBO_Y, TUBO_ALTO - CODO + CODO * sin(a)), a * 180 / pi
    return (TUBO_X + CODO + s - LARGO_1 - LARGO_2, TUBO_Y, TUBO_ALTO), 90.0


coche = curva(79, 87, 0.0, SUBIDA, previo=0, pasa=0.04)
hojas = [curva(54, 60, 0.0, ABRE, previo=0, pasa=0.1), curva(55, 61, 0.0, ABRE, previo=0, pasa=0.1)]
hunde = pista((5, 0.0), (6, 0.03), (8, 0.03), (9, 0.0))

# Paseo de `piso`: recto hacia dentro, un cuarto de vuelta y recto hasta el ascensor.
ENTRA = (-0.35, -0.62)
GIRA = 0.3
TRAMO_1, TRAMO_2 = HUECO[1] - GIRA - ENTRA[1], HUECO[0] - ENTRA[0] - GIRA
PASEO = TRAMO_1 + GIRA * pi / 2 + TRAMO_2


def paseo(f):
    """(x, y, rumbo) durante el paseo de 66 a 75."""
    t = min(1, max(0, (f - 66) / 9))
    s = PASEO * (0.6 * t + 0.4 * suave(t))
    if s <= TRAMO_1:
        return ENTRA[0], ENTRA[1] + s, 180.0
    a = (s - TRAMO_1) / GIRA
    if a <= pi / 2:
        return ENTRA[0] + GIRA * (1 - cos(a)), ENTRA[1] + TRAMO_1 + GIRA * sin(a), 180 - a * 180 / pi
    return HUECO[0] - (PASEO - s), HUECO[1], 90.0


ANDA = ((66, 75),)


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
    return 0.0, 0.0


class Cuerpo:
    """Dónde está cada parte de una persona en cada pose. Las manos van a un punto del cuerpo («c», sin escalar) o de
    la escena («e», también como función de la pose); el brazo apunta hacia él y se estira lo justo."""

    def __init__(self, escala, sitio, giro, manos):
        self.escala, self.sitio, self.giro, self.manos = escala, sitio, giro, manos

    def fuera(self, p, f):
        """Del cuerpo a la escena. `giro` da (vuelco hacia delante, rumbo)."""
        vuelco, rumbo = self.giro(f)
        y, z = gira(p[1:], vuelco)
        x, y = gira((p[0], y), rumbo)
        return tuple(a + b * self.escala for a, b in zip(self.sitio(f), (x, y, z)))

    def dentro(self, p, f):
        vuelco, rumbo = self.giro(f)
        x, y, z = ((a - b) / self.escala for a, b in zip(p, self.sitio(f)))
        x, y = gira((x, y), -rumbo)
        return (x, *gira((y, z), -vuelco))

    def mano(self, lado, f):
        def punto(fila):
            _, tipo, p = fila
            p = p(f) if callable(p) else p
            return self.dentro(p, f) if tipo == "e" else p
        filas = self.manos[lado]
        p = punto(filas[-1])
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                p = punto(a) if a[1:] == b[1:] else mezcla(punto(a), punto(b), suave((f - a[0]) / (b[0] - a[0])))
                break
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(a - b for a, b in zip(p, hombro))
        falta = max(1, 0.8 * BRAZO / hypot(*d))
        return tuple(a + b * falta for a, b in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(a - b for a, b in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        largo = hypot(*d)
        return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def en_boton(f):
    x, y, z = (a + b for a, b in zip(PANEL, BOTON))
    return x, y - 0.05 + hunde(f), z


def quieta(lado):
    return "c", (lado * 0.29, -0.1, 0.46)


# La persona de la calle: en `habla`, junto al panel; en `decide`, un paso atrás; en `piso`, pasea y sube.
JUNTO, ATRAS = (-1.04, -0.7), (-0.72, -1.15)
pie = pista((1, (-0.96, -0.78)), (3, (-0.94, -0.8)), (6, JUNTO), (32, JUNTO), (33, ATRAS), (56, ATRAS),
            (59, (-0.68, -1.21)), (64, (-0.68, -1.21)))
salto = pista((55, 0.0), (57, 0.09), (59, 0.0))
rumbo_calle = pista((1, -40.0), (3, -30.0), (6, -48.0), (24, -48.0), (28, 95.0), (32, 95.0), (33, 128.0), (64, 128.0))


def sitio_calle(f):
    if f < ACCIONES["piso"][0]:
        return (*pie(f), S + salto(f))
    x, y, _ = paseo(f)
    dentro_ = min(1, max(0, (y + 0.2) / 0.2))  # el escalón de la entrada
    return x, y, S + (PASO - S) * dentro_ + marcha(f)[1] + coche(f)


def giro_calle(f):
    if f < ACCIONES["piso"][0]:
        return 0.0, rumbo_calle(f)
    return 0.0, paseo(f)[2] if f <= 75 else mezcla(90.0, 18.0, suave(min(1, (f - 75) / 2)))


BOCA = (0.16, -0.34, 0.98)
MANOS_CALLE = {
    -1: ((1, *quieta(-1)), (3, "c", (-0.36, -0.3, 0.62)), (6, "e", en_boton), (8, "e", en_boton),
         (10, *quieta(-1)), (55, *quieta(-1)), (58, "c", (-0.44, -0.14, 1.2)), (60, "c", (-0.44, -0.14, 1.14)),
         (64, "c", (-0.44, -0.14, 1.14)), (65, *quieta(-1)), (89, *quieta(-1)), (91, "c", (-0.34, -0.22, 1.24)),
         (93, "c", (-0.34, -0.22, 1.18)), (96, "c", (-0.34, -0.22, 1.18))),
    1: ((1, *quieta(1)), (12, *quieta(1)), (14, "c", BOCA), (24, "c", BOCA), (27, *quieta(1)), (55, *quieta(1)),
        (58, "c", (0.44, -0.14, 1.2)), (60, "c", (0.44, -0.14, 1.14)), (64, "c", (0.44, -0.14, 1.14)),
        (65, *quieta(1)), (96, *quieta(1))),
}
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
cabeza_calle = pista((1, (0, 0, -20)), (3, (-6, 0, -10)), (6, (6, 0, -52)), (10, (0, 0, -52)), (12, (0, 0, -52)),
                     (14, (10, 0, -40)), (17, (2, 0, -40)), (20, (10, 0, -40)), (22, (4, 0, -40)), (24, (4, 0, -40)),
                     (28, (-14, 0, 22)), (32, (-14, 0, 22)), (33, (-26, 0, 0)), (50, (-26, 0, 0)), (54, (0, 0, -8)),
                     (56, (-10, 0, 18)), (60, (-4, 0, 18)), (64, (-4, 0, 18)), (65, (0, 0, 0)), (76, (0, 0, 0)),
                     (78, (0, 0, 0)), (81, (-20, 0, 0)), (87, (0, 0, 0)), (89, (0, 0, 0)), (92, (-8, 10, 0)),
                     (96, (-8, 10, 0)))
calle = Cuerpo(ESC_C, sitio_calle, giro_calle, MANOS_CALLE)

# La decisora: asomarse es adelantarse e inclinar el tronco; un poco, también para coger el auricular.
asoma = pista((33, 0.0), (36, 0.4), (40, 0.0), (42, 0.0), (43, -0.12), (45, 1.08), (46, 1.0), (64, 1.0), (65, 0.0))
OREJA = (0.31, -0.13, 1.15)
MANOS_DECISORA = {
    -1: ((1, "c", (-0.3, -0.24, 0.6)), (42, "c", (-0.3, -0.24, 0.6)), (45, "c", (-0.36, -0.3, 0.68)),
         (64, "c", (-0.36, -0.3, 0.68)), (65, "c", (-0.3, -0.24, 0.6)), (96, "c", (-0.3, -0.24, 0.6))),
    1: ((1, "c", (0.3, -0.24, 0.6)), (33, "c", (0.3, -0.24, 0.6)), (34, "c", (0.32, -0.2, 0.62)),
        (36, "e", (GANCHO[0], GANCHO[1] - 0.05, GANCHO[2])), (40, "c", OREJA), (64, "c", OREJA),
        (65, "c", (0.3, -0.24, 0.6)), (96, "c", (0.3, -0.24, 0.6))),
}
cabeza_decisora = pista((1, (16, 0, 12)), (24, (16, 0, 12)), (28, (-8, 0, -42)), (32, (-8, 0, -42)),
                        (33, (0, 0, -30)), (36, (12, 0, 30)), (40, (0, -8, 0)), (42, (0, -8, 0)), (44, (12, 0, -14)),
                        (45, (12, 0, -14)), (46, (34, 0, -14)), (47, (6, 0, -14)), (48, (14, 0, -14)),
                        (49, (14, 0, -14)), (51, (22, 0, -14)), (54, (14, 0, -14)), (64, (14, 0, -14)),
                        (65, (6, 0, 0)), (79, (6, 0, 0)), (86, (4, 0, 38)), (96, (4, 0, 38)))
decisora = Cuerpo(ESC_D, lambda f: (DECISORA[0], DECISORA[1] - 0.15 * asoma(f), DECISORA[2] + 0.08 * asoma(f)),
                  lambda f: (20 * asoma(f), 0.0), MANOS_DECISORA)


def auricular(f):
    """(posición, giro) del auricular: colgado, en la mano o junto al oído."""
    t = suave(min(1, max(0, (f - 36) / 4))) if f <= ACCIONES["decide"][1] else 0.0
    if not t:
        return GANCHO, Z
    colgado = decisora.dentro(GANCHO, f)
    return decisora.fuera(mezcla(colgado, (0.255, -0.09, 1.1), t), f), (deg(decisora.giro(f)[0]), 0, 0)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        panel=(PANEL[0] - 0.08, PANEL[1] - 0.05, PANEL[2] + 0.2),
        puerta=((PUERTA[0] + PUERTA[1]) / 2, -0.04, 0.95),
        ventana=(0.1, 0.0, 3.0),
        ascensor=(HUECO[0], HUECO[1] - MEDIO[1], PLANTA2 + 0.62),
        persona=(*JUNTO, S + 1.13 * ESC_C),
        habla=(*en_tubo(LARGO - 0.4)[0][:2], TUBO_ALTO + 0.2),
        decide=tuple(a + b for a, b in zip(PANEL, PILOTO)),
        piso=(-0.3, 0.05, (BAJO2 + PLANTA3 - 0.12) / 2),
        foco=(-0.45, 0.0, 1.62),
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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def ladrillo(par, x0, x1, z0, z1, y0=0.0, y1=MURO):
    """Paño de ladrillo con sus hiladas y algún ladrillo suelto de otro tono, que sobresale un poco."""
    ancho, alto, x = x1 - x0, z1 - z0, (x0 + x1) / 2
    box(par, (x, (y0 + y1) / 2, (z0 + z1) / 2), (ancho, y1 - y0, alto), LADRILLO, 0.012)
    n = max(1, round(alto / 0.16))
    for i in range(1, n):
        box(par, (x, y0 - 0.001, z0 + i * alto / n), (ancho - 0.012, 0.008, 0.013), JUNTA, 0.003)
    for i in range(0, n, 3):
        w = min(0.2, ancho * 0.55)
        lugar = x0 + w / 2 + 0.01 + (ancho - w - 0.02) * ((i * 0.37 + 0.2) % 1)
        box(par, (lugar, y0 - 0.004, z0 + (i + 0.5) * alto / n), (w, 0.02, alto / n - 0.022),
            LADRILLO_2 if i % 2 else LADRILLO_3, 0.008)


def marco(par, x0, x1, z0, z1, y, grueso=0.045):
    """Marco de ventana, de piedra clara, con alféizar."""
    for z in (z0, z1):
        box(par, ((x0 + x1) / 2, y, z), (x1 - x0 + grueso, 0.06, grueso), PIEDRA, 0.012)
    for x in (x0, x1):
        box(par, (x, y, (z0 + z1) / 2), (grueso, 0.06, z1 - z0), PIEDRA, 0.012)
    box(par, ((x0 + x1) / 2, y - 0.03, z0 - 0.03), (x1 - x0 + 0.14, 0.14, 0.045), PIEDRA, 0.015)


def hacer_portal(escena):
    """El edificio en corte. Devuelve la luz cian de la ventana de en medio y la lámpara que cuelga ante ella."""
    zq, zd, alto = PUERTA
    ladrillo(escena, X0, zq, S, alto)
    ladrillo(escena, zd, X1, S, alto)
    for z0, z1, bajo, sube in ((PLANTA2, 2.3, BAJO2, 2.26), (PLANTA3, TEJADO, BAJO3, ALTO3)):
        ladrillo(escena, X0, -0.72, z0, z1)
        ladrillo(escena, 0.72, X1, z0, z1)
        box(escena, (0, MURO / 2, (z0 + bajo) / 2), (1.45, MURO - 0.01, bajo - z0), LADRILLO_2, 0.01)
        box(escena, (0, MURO / 2, (sube + z1) / 2), (1.45, MURO - 0.01, z1 - sube), LADRILLO_2, 0.008)
        marco(escena, -0.72, 0.72, bajo, sube, 0.0)
    # Impostas de piedra entre plantas y cornisa.
    for z, h, vuelo in ((1.545, 0.15, 0.05), (2.34, 0.08, 0.05), (TEJADO + 0.035, 0.07, 0.09)):
        box(escena, (0, HONDO / 2 - vuelo / 2, z), (X1 - X0 + vuelo, HONDO + vuelo, h), PIEDRA, 0.02)
    box(escena, (0, -0.06, TEJADO + 0.085), (X1 - X0 + 0.16, 0.14, 0.03), VERDE_2, 0.01)
    # Trasera, medianera izquierda y, desde la segunda planta, la derecha: la baja queda abierta hacia el ascensor.
    box(escena, (0, HONDO - 0.03, (S + TEJADO) / 2), (X1 - X0, 0.06, TEJADO - S), LADRILLO_3, 0.01)
    box(escena, (X0 + 0.035, (MURO + HONDO) / 2, (S + TEJADO) / 2), (0.07, HONDO - MURO, TEJADO - S), LADRILLO, 0.01)
    box(escena, (X1 - 0.035, (MURO + HONDO) / 2, (PLANTA2 + TEJADO) / 2), (0.07, HONDO - MURO, TEJADO - PLANTA2),
        LADRILLO, 0.01)
    # Zaguán: suelo, pared clara, zócalo y dos cuadros de contadores.
    box(escena, (0.0, HONDO / 2 - 0.02, S + 0.03), (X1 - X0 - 0.02, HONDO + 0.04, 0.06), PIEDRA, 0.012)
    box(escena, (0, HONDO - 0.07, 0.95), (1.76, 0.02, 1.06), lit(CREMA, 0.35), 0.006)
    box(escena, (0, HONDO - 0.085, 0.52), (1.76, 0.02, 0.2), VERDE_2, 0.006)
    for x in (-0.62, -0.42):
        box(escena, (x, HONDO - 0.09, 1.05), (0.15, 0.03, 0.22), brass(), 0.01)
    # Ventana de la planta baja, siempre apagada.
    box(escena, (0.53, -0.012, 1.0), (0.46, 0.03, 0.5), PANTALLA, 0.01)
    marco(escena, 0.3, 0.76, 0.75, 1.25, -0.02)
    box(escena, (0.53, -0.03, 1.0), (0.03, 0.03, 0.5), PIEDRA, 0.008)
    # Ventana de en medio: cristal apagado, el mismo encendido, parteluces, una mesa con su portátil y la lámpara.
    zm, hm = (BAJO2 + 2.26) / 2, 2.26 - BAJO2
    box(escena, (0, 0.115, zm), (1.42, 0.03, hm), PANTALLA, 0.006)
    luz = group("Ventana encendida", escena, (0, 0.09, zm))
    box(luz, Z, (1.42, 0.03, hm - 0.01), lit(co, 1.5), 0.006)
    for x in (-0.36, 0.36):
        box(escena, (x, 0.03, zm), (0.032, 0.04, hm), PIEDRA, 0.008)
    box(escena, (0, 0.062, BAJO2 + 0.12), (0.5, 0.02, 0.035), ink, 0.006)
    for x in (-0.2, 0.2):
        box(escena, (x, 0.062, BAJO2 + 0.06), (0.03, 0.02, 0.1), ink, 0.004)
    box(escena, (0.0, 0.06, BAJO2 + 0.2), (0.22, 0.02, 0.14), ink, 0.01)
    lampara = group("Lámpara", escena, (0.54, 0.035, 2.25))
    cyl(lampara, (0, 0, -0.07), 0.008, 0.14, ink, 0.002, n=8)
    cyl(lampara, (0, 0, -0.17), 0.085, 0.09, brass(), 0.008, n=28, top=0.025)
    # Despacho de arriba: fondo oscuro, estante con carpetas y suelo.
    box(escena, (0, HONDO - 0.08, 2.88), (1.76, 0.03, 0.98), PANTALLA, 0.006)
    box(escena, (-0.42, HONDO - 0.16, 2.92), (0.56, 0.14, 0.03), MADERA, 0.008)
    for i, color in enumerate((PIEDRA, VERDE_2, brass(), PIEDRA)):
        box(escena, (-0.62 + i * 0.09, HONDO - 0.16, 3.03), (0.065, 0.1, 0.19), color, 0.01)
    return luz, lampara


def hacer_hoja(escena, lado):
    """Hoja de la puerta, con el origen en el quicio: plafones, cristal, tirador, zócalo de latón y bisagras."""
    x, alto = PUERTA[0] if lado < 0 else PUERTA[1], PUERTA[2] - S - 0.03
    w = (PUERTA[1] - PUERTA[0]) / 2 - 0.006
    h = group("Hoja", escena, (x, -0.02, S + 0.02))
    m = -lado * w / 2
    box(h, (m, 0, alto / 2), (w, 0.05, alto), VERDE, 0.014)
    # Plafón, cristal y zócalo asoman por las dos caras.
    box(h, (m, 0, 0.38), (w - 0.13, 0.07, 0.36), VERDE_2, 0.008)
    box(h, (m, 0, 0.8), (w - 0.13, 0.07, 0.38), VERDE_3, 0.008)
    box(h, (m, 0, 0.08), (w - 0.05, 0.068, 0.1), brass(), 0.005)
    for z in (0.72, 0.88):
        box(h, (m, -0.037, z), (w - 0.15, 0.012, 0.014), brass(), 0.004)
    tira = -lado * (w - 0.05)
    cyl(h, (tira, -0.075, 0.56), 0.017, 0.34, brass(), 0.006, n=16)
    for z in (0.43, 0.69):
        cyl(h, (tira, -0.05, z), 0.012, 0.06, brass(), 0.003, FRONT, n=12)
    for z in (0.18, 0.92):
        cyl(h, (0, -0.02, z), 0.022, 0.12, brass(), 0.006, n=16)
    return h


def hacer_entrada(escena):
    """Jambas, marquesina, felpudo y escalón."""
    zq, zd, alto = PUERTA
    for x in (zq - 0.02, zd + 0.02):
        box(escena, (x, -0.005, (S + alto) / 2), (0.05, 0.05, alto - S), PIEDRA, 0.012)
    m = group("Marquesina", escena, ((zq + zd) / 2, -0.17, 1.6), (deg(8), 0, 0))
    box(m, Z, (1.06, 0.34, 0.04), VERDE_2, 0.014)
    box(m, (0, -0.17, -0.01), (1.08, 0.025, 0.07), brass(), 0.008)
    box(escena, ((zq + zd) / 2, -0.24, S + 0.02), (0.96, 0.42, 0.04), PIEDRA, 0.012)
    box(escena, ((zq + zd) / 2, -0.24, S + 0.047), (0.7, 0.28, 0.016), VERDE_3, 0.005)


def hacer_telefonillo(escena):
    """El pilar, el panel gigante y el tubo con su bocina. Devuelve el panel, el botón y las luces ámbar y menta."""
    x, y, z = PANEL
    ladrillo(escena, x - 0.47, x + 0.47, S, 1.9, -0.27, 0.17)
    box(escena, (x, -0.05, 1.925), (1.02, 0.52, 0.06), PIEDRA, 0.02)
    box(escena, (x, -0.05, S + 0.04), (1.0, 0.5, 0.08), PIEDRA, 0.02)
    p = group("Panel", escena, (x, y, z))
    box(p, (0, 0.06, 0), (0.88, 0.09, 1.3), brass(), 0.05)
    box(p, (0, 0.035, 0), (0.8, 0.1, 1.22), PORCELANA, 0.045)
    # Rejilla: un hueco oscuro con lamas.
    box(p, (-0.1, -0.012, 0.36), (0.5, 0.03, 0.4), ink, 0.04)
    for i in range(5):
        box(p, (-0.1, -0.03, 0.22 + i * 0.07), (0.44, 0.025, 0.022), brass(rims), 0.007)
    ring(p, (PILOTO[0], -0.02, PILOTO[2]), 0.095, 0.02, brass(), rot=FRONT)
    ball(p, (PILOTO[0], -0.018, PILOTO[2]), (0.08, 0.03, 0.08), ink, n=20)
    luces = []
    for nombre, color in (("ámbar", amber), ("menta", mint)):
        g = group("Piloto " + nombre, p, (0, -0.03, 0))
        ball(g, (PILOTO[0], 0, PILOTO[2]), (0.086, 0.042, 0.086), lit(color, 1.8), n=20)
        box(g, (PILOTO[0], 0.012, 0.32), (0.1, 0.02, 0.18), lit(color, 1.4), 0.008)
        luces.append(g)
    # Botones: tres filas de dos, con su rótulo en blanco. El que se aprieta es un grupo aparte.
    pulsado = None
    for i, zb in enumerate((-0.06, BOTON[2], -0.52)):
        for xb in (-0.2, BOTON[0]):
            este = i == 1 and xb > 0
            b = group("Botón", p, (xb, 0, zb))
            ring(b, (0, -0.018, 0), 0.085, 0.012, brass(rims), rot=FRONT)
            t = group("Tecla", b, (0, BOTON[1] + 0.02, 0))
            cyl(t, Z, 0.07, 0.06, brass(), 0.016, FRONT, n=28)
            if este:
                pulsado = t
            box(p, (xb, -0.02, zb - 0.108), (0.24, 0.016, 0.026), VERDE_2 if este else rims, 0.005)
    for a in (-1, 1):
        for b in (-1, 1):
            cyl(p, (a * 0.35, -0.02, b * 0.56), 0.02, 0.02, brass(), 0.005, FRONT, n=12)
    # Tubo, abrazaderas y bocina.
    n = 40
    line(escena, [en_tubo(LARGO * i / n)[0] for i in range(n + 1)], 0.045, brass(), "Tubo de voz")
    cyl(escena, (TUBO_X, TUBO_Y, TUBO_Z + 0.03), 0.085, 0.06, brass(rims), 0.012, n=28)
    cyl(escena, (TUBO_FIN + 0.09, TUBO_Y, TUBO_ALTO), 0.045, 0.2, brass(), 0.008, (0, pi / 2, 0), n=36, top=0.15)
    ring(escena, (TUBO_FIN + 0.19, TUBO_Y, TUBO_ALTO), 0.15, 0.014, brass(), rot=(0, pi / 2, 0))
    box(escena, (-0.86, -0.13, TUBO_ALTO), (0.05, 0.28, 0.035), brass(rims), 0.008)
    return p, pulsado, luces


def hacer_ascensor(escena):
    """El hueco (solo marco), la cabina, el contrapeso, la polea y los dos cables."""
    (x, y), (a, b) = HUECO, MEDIO
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(escena, (x + sx * a, y + sy * b, (S + TEJADO) / 2), (0.05, 0.05, TEJADO - S), VERDE_2, 0.012)
    for z in (PLANTA2 - 0.05, PLANTA3 - 0.05, TEJADO):
        for sy in (-1, 1):
            if sy > 0 or z != PLANTA3 - 0.05:  # por delante, taparía la cara de quien sube
                box(escena, (x, y + sy * b, z), (2 * a, 0.04, 0.045), brass(), 0.01)
        for sx in (-1, 1):
            box(escena, (x + sx * a, y, z), (0.04, 2 * b, 0.045), brass(), 0.01)
    box(escena, (x, y, S + 0.008), (2 * a, 2 * b, 0.016), ink, 0.004)
    polea = group("Polea", escena, (x, y, POLEA))
    ring(polea, Z, 0.13, 0.028, brass(), rot=FRONT)
    for i in range(3):
        box(polea, Z, (0.25, 0.022, 0.026), brass(rims), 0.006, (0, i * pi / 3, 0))
    cyl(escena, (x, y, POLEA), 0.03, 2 * b, brass(rims), 0.006, FRONT, n=16)
    cabina = group("Cabina", escena, (x, y, PASO))
    ca, cb = a - 0.045, b - 0.045
    box(cabina, (0, 0, -0.02), (2 * ca, 2 * cb, 0.04), VERDE, 0.01)
    box(cabina, (0, 0, CABINA), (2 * ca, 2 * cb, 0.05), PORCELANA, 0.015)
    box(cabina, (0, cb - 0.01, CABINA / 2), (2 * ca - 0.03, 0.02, CABINA), CREMA, 0.008)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(cabina, (sx * (ca - 0.015), sy * (cb - 0.015), CABINA / 2), 0.016, CABINA, brass(), 0.004, n=12)
    box(cabina, (0, cb - 0.05, 0.52), (2 * ca - 0.1, 0.025, 0.03), brass(), 0.008)
    contra = group("Contrapeso", escena, (x + 0.2, y + b + 0.065, 0))
    box(contra, (0, 0, 0), (0.2, 0.05, 0.36), brass(rims), 0.012)
    for z in (-0.06, 0.06):
        box(contra, (0, -0.03, z), (0.17, 0.012, 0.02), ink, 0.004)
    cables = []
    for dx, dy in ((0, 0), (0.2, b + 0.065)):
        c = group("Cable", escena, (x + dx, y + dy, POLEA))
        cyl(c, (0, 0, -0.5), 0.011, 1.0, ink, 0.002, n=8)
        cables.append(c)
    return cabina, contra, polea, cables


def hacer_persona(escena, nombre, escala, ropa, pantalon, piel, piernas=True):
    """Persona articulada con el origen en los pies. Devuelve cuerpo, piernas, brazos y cabeza."""
    c = group(nombre, escena, Z, Z, escala)
    patas, brazos = [], {}
    for s in (-1, 1) if piernas else ():
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pantalon, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        patas.append(p)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, ropa, 0.08, top=0.18)
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, ropa)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, ropa, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    return c, patas, brazos, n


def hacer_calle(escena):
    """Quien llama: jersey crema, bufanda verde y pelo castaño con flequillo."""
    partes = hacer_persona(escena, "Persona de la calle", ESC_C, CREMA, "#4a6a94", "#d99a6c")
    c, _, _, n = partes
    ball(n, (0, 0.06, 0.2), (0.215, 0.18, 0.205), "#6a3f2a")
    ball(n, (0.03, -0.1, 0.31), (0.15, 0.09, 0.06), "#6a3f2a")
    ring(c, (0, 0, 0.91), 0.11, 0.045, VERDE_2)
    box(c, (0.09, -0.185, 0.77), (0.085, 0.03, 0.26), VERDE_2, 0.012, (deg(-6), 0, 0))
    ring(c, (0, 0, 0.47), 0.215, 0.018, PIEDRA)
    return partes


def hacer_decisora(escena):
    """La decisora: jersey violeta, moño blanco y gafas de latón. El alféizar tapa lo que no se ve."""
    partes = hacer_persona(escena, "Decisora", ESC_D, violet, ink, "#e0a67c", piernas=False)
    c, _, _, n = partes
    ball(n, (0, 0.055, 0.2), (0.212, 0.18, 0.2), "#f6f3ec")
    ball(n, (0, 0.05, 0.385), 0.085, "#f6f3ec")
    for s in (-1, 1):
        ring(n, (s * 0.078, -0.192, 0.15), 0.052, 0.009, brass(), rot=FRONT)
    ring(c, (0, 0, 0.905), 0.1, 0.028, "#7a5fd0")
    return partes


def hacer_auricular(escena):
    """El auricular y su base, sobre el alféizar."""
    x, _, z = GANCHO
    box(escena, (x, 0.075, z), (0.17, 0.07, 0.34), PORCELANA, 0.02)
    box(escena, (x, 0.05, BAJO3 + 0.03), (0.22, 0.12, 0.05), VERDE_2, 0.012)
    a = group("Auricular", escena, GANCHO)
    box(a, (0, 0.012, 0), (0.05, 0.035, 0.25), VERDE_3, 0.014)
    for s in (-1, 1):
        cyl(a, (0, 0.02, s * 0.12), 0.048, 0.06, VERDE_3, 0.012, FRONT, n=20)
    return a


def hacer_contexto(escena):
    """Un banco con su periódico y una planta. Devuelve la mata, que se mece."""
    b = group("Banco", escena, (0.82, -0.98, S))
    for i in range(3):
        box(b, (0, -0.1 + i * 0.1, 0.25), (0.86, 0.08, 0.035), MADERA, 0.01)
    for sx in (-0.34, 0.34):
        box(b, (sx, 0, 0.115), (0.05, 0.28, 0.23), VERDE_3, 0.012)
    box(b, (0.16, -0.02, 0.28), (0.26, 0.2, 0.025), PIEDRA, 0.006, (0, 0, deg(12)))
    for y in (-0.06, 0.0):
        box(b, (0.16, y, 0.296), (0.18, 0.018, 0.006), rims, 0.002, (0, 0, deg(12)))
    m = group("Planta", escena, (2.36, 0.15, S))
    cyl(m, (0, 0, 0.17), 0.15, 0.34, BARRO, 0.025, top=0.21)
    ring(m, (0, 0, 0.32), 0.205, 0.02, BARRO)
    cyl(m, (0, 0, 0.335), 0.18, 0.02, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.34))
    for i, (giro, incl, alto) in enumerate(((10, 12, 0.66), (75, 30, 0.52), (150, 22, 0.6), (225, 28, 0.48),
                                            (300, 26, 0.55))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=8)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_persona(partes, quien, cabeza):
    c, piernas, brazos, n = partes
    graba(c, "location", quien.sitio)
    graba(c, "rotation_euler", lambda f: tuple(deg(v) for v in (quien.giro(f)[0], 0, quien.giro(f)[1])))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
    for s, b in brazos.items():
        graba(b, "rotation_euler", lambda f, s=s: quien.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: quien.brazo(s, f)[1])
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in cabeza(f)))


def anima_ondas(escena):
    """Tres aros que nacen en el pilar, crecen y quedan en fila junto a la bocina; y el pulso menta que baja."""
    fin = ACCIONES["habla"][1]
    for i, f0 in enumerate(cadena(3, 12, 2)):
        meta = LARGO - 0.14 - 0.26 * i
        s = pista((f0, 0.06), (f0 + 6, meta))
        crece = pista((f0, 0.45), (f0 + 2, 1.0), (f0 + 6, 1.12 - 0.14 * i))
        aro = group("Aro", escena, en_tubo(0.06)[0])
        ring(aro, Z, 0.2, 0.03, lit(co, 1.7))
        graba(aro, "location", lambda f, s=s: en_tubo(s(f))[0])
        graba(aro, "rotation_euler", lambda f, s=s: (0, deg(en_tubo(s(f))[1]), 0))
        graba(aro, "scale", lambda f, a=f0, c=crece: (c(f),) * 3 if a <= f <= fin else (HIDE,) * 3)
    baja = pista((50, LARGO - 0.05), (54, 0.04))
    pulso = group("Pulso", escena, en_tubo(LARGO - 0.05)[0])
    ball(pulso, Z, 0.115, lit(mint, 2.2))
    ring(pulso, Z, 0.17, 0.02, PORCELANA)
    graba(pulso, "location", lambda f: en_tubo(baja(f))[0])
    graba(pulso, "rotation_euler", lambda f: (0, deg(en_tubo(baja(f))[1]), 0))
    visible(pulso, (50, 54))


def anima_ascensor(escena):
    cabina, contra, polea, cables = hacer_ascensor(escena)
    x, y = HUECO
    graba(cabina, "location", lambda f: (x, y, PASO + coche(f)))
    cx, cy, alto = HUECO[0] + 0.2, HUECO[1] + MEDIO[1] + 0.065, 2.7
    graba(contra, "location", lambda f: (cx, cy, alto - coche(f)))
    graba(polea, "rotation_euler", lambda f: (0, coche(f) / 0.13, 0))
    graba(cables[0], "scale", lambda f: (1, 1, POLEA - PASO - CABINA - coche(f)))
    graba(cables[1], "scale", lambda f: (1, 1, POLEA - alto - 0.17 + coche(f)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    ventana, lampara = hacer_portal(escena)
    hacer_entrada(escena)
    puertas = [hacer_hoja(escena, s) for s in (-1, 1)]
    panel, tecla, (ambar, menta) = hacer_telefonillo(escena)
    anima_persona(hacer_calle(escena), calle, cabeza_calle)
    anima_persona(hacer_decisora(escena), decisora, cabeza_decisora)
    auri = hacer_auricular(escena)
    anima_ondas(escena)
    anima_ascensor(escena)
    mata = hacer_contexto(escena)

    # La puerta: quieta en `habla`, se abre al final de `decide` y sigue abierta en `piso`.
    for s, h, abre in zip((-1, 1), puertas, hojas):
        graba(h, "rotation_euler", lambda f, s=s, abre=abre: (0, 0, deg(s * abre(f))))
    # Telefonillo: el botón se hunde; el panel tiembla con la llamada y con la respuesta.
    graba(tecla, "location", lambda f: (0, BOTON[1] + 0.02 + hunde(f), 0))
    tiembla = temblor((6, 10, 2.0), (54, 59, 1.6))
    graba(panel, "rotation_euler", lambda f: (0, deg(tiembla(f)), 0))
    visible(ambar, (6, 53))
    visible(menta, (54, FIN))
    # El auricular suena al llegar la voz.
    suena = temblor((24, 29, 14.0))
    graba(auri, "location", lambda f: auricular(f)[0])
    graba(auri, "rotation_euler", lambda f: (auricular(f)[1][0], deg(suena(f)), 0))
    # La segunda planta.
    visible(ventana, (89, FIN))
    mece = temblor((89, 93, 16.0))
    graba(lampara, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    # La mata nota la puerta y el ascensor.
    aire = temblor((56, 61, 6.0), (68, 75, 6.0), (81, 87, 5.0))
    graba(mata, "rotation_euler", lambda f: (deg(0.6 * aire(f)), deg(aire(f)), 0))
    return dict(ACCIONES)
