"""Con programa instalado o por un portal: dos portátiles ante la ventanilla que pide los datos del equipo.

Dos portátiles enormes abiertos, cada uno en su mesa: a la izquierda el de la organización (mesa azul petróleo) y a la
derecha el de la empresa (mesa mostaza). Al fondo, centrada, la ventanilla, con un panel de tres huecos por portátil (el
segundo, con el cierre echado hasta `portal`). Alfombra crema, una planta, una taza y una lámpara de pie. Sin letras.

- `informa`: de la pantalla del portátil de la izquierda sale el informador (un muñeco redondo cian con antena), saluda
  y lanza por encima de la tapa tres cuentas que llenan los tres huecos de su panel; la ventanilla da un bote.
- `portal`: sobre el portátil de la derecha baja un marco de latón con cortina de varillas; el portátil lanza una sola
  cuenta a través de la cortina y en el segundo panel se llena un hueco; los otros dos se quedan vacíos y tiemblan.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  informa  1 la tapa se inclina, el informador sale por el ojo de buey (se pasa en 6) y saluda    reposo 10-11
          11 lanza dos cuentas en cadena (12 y 14); caen en sus huecos (16 y 18) y el panel bota  reposo 20-21
          21 lanza la tercera (22-26); la ventanilla da un bote (28) y él lo celebra              reposo 31-34
  portal  35 el marco baja y golpea la mesa (40): tiemblan la tapa, las varillas y la lámpara     reposo 45-46
          46 la tapa toma impulso y lanza una cuenta, que aparta la cortina (49) y llega (54)     reposo 56-57
          57 dos intentos más (59 y 62) sin cuenta: tiemblan el panel y sus dos huecos vacíos     reposo 65-68

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, exp, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_cae, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (7.0, 1.35, -32, 20)
ACCIONES = dict(informa=[1, 34], portal=[35, 68])
# El informador pasado de largo, las tres cuentas en lo alto de su arco, el bote de la ventanilla, el marco arriba
# y la cuenta del portal en lo alto.
EXTREMOS = [6, 14, 16, 24, 28, 36, 53]
# El informador, asomado; el marco, posado; el segundo panel, sin el cierre.
LATE_ANCHORS = {"informador": 8, "marco": 42, "portal": 35}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portatil1": (-1.9954, 0.663, 1.3152),  # la pantalla del de la organización, abajo a la izquierda (siempre)
    "portatil2": (1.5419, -0.7961, 1.5651),  # el centro de la pantalla del de la empresa (siempre)
    "informador": (-1.5554, 0.5933, 1.6889),  # el cuerpo del informador, asomado (8-68)
    "marco": (1.0366, -1.1369, 2.5),  # la clave del arco, sobre el portátil de la empresa (42-68)
    "ventanilla": (0.8418, 1.5956, 1.72),  # la reja de la ventanilla (siempre)
    "informa": (0.2102, 1.6523, 2.62),  # el hueco central del primer panel; lleno, 18-68
    "portal": (0.9959, 1.3025, 2.62),  # el primer hueco del segundo panel (35-68); lleno, 54-68
    "foco": (0.122, 0.2741, 1.6),  # entre los dos portátiles y la ventanilla
}

S = 0.36  # suelo: la alfombra, sobre la tapa de la peana
FIN = ACCIONES["portal"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -24  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda

PETROLEO, PETROLEO_2, PETROLEO_3 = "#1f5c6b", "#2f7686", "#17434f"
MOSTAZA, MOSTAZA_2, MOSTAZA_3 = "#d9a441", "#e6bb62", "#b5852e"
CREMA, CREMA_2, MARFIL = "#efe3cb", "#dccba6", "#f7efdc"
GRAFITO, GRAFITO_2, GRIS = "#4a4f5c", "#353a45", "#7c8594"
MADERA, TIERRA = "#c99f68", "#6b4a32"
CIAN, CIAN_2 = "#27bfd2", "#1e9fb0"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Mesas y portátiles. Cada portátil tiene el origen en el centro de su base, sobre el tablero, y mira a su -y.
MESA_L, MESA_F, ALTO = 1.86, 1.1, 0.68
T = S + ALTO
MESA_A, YAW_A = (-1.48, -0.5), 24.0
MESA_B, YAW_B = (1.42, -0.6), -32.0
PA, PF, LID, ATRAS, BISAGRA = 1.4, 0.9, 0.92, 0.03, 0.078
ABIERTA = -106.0
O = deg(ABIERTA)
PANT = -0.018  # plano de la pantalla, en la tapa (la pantalla mira a su -z)
NORMAL = (0.0, sin(O), -cos(O))  # hacia fuera de la pantalla, en los ejes del portátil
HOYO = (0.0, -0.54, PANT)  # el ojo de buey por el que sale el informador
ASOMA, TALLA = 0.17, 1.12  # cuánto asoma y su tamaño (el cuerpo mide 0.4 sin escalar)
HOMBRO, BRAZO = (0.17, -0.02, 0.07), 0.2
G0 = CAMERA[2] - ESC - YAW_A  # giro con que el informador mira a la cámara
# Marco del portal: de pie en la mesa de la derecha, a caballo del portátil, con la cortina ante la pantalla.
MARCO_Y, MA, POSTE, FLECHA, CAE = -0.05, 0.8, 1.02, 0.44, 0.98
VARILLAS = [round(0.13 * (i - 5), 2) for i in range(11)]
# Ventanilla: origen en el suelo; el friso lleva los dos paneles.
VENT = (0.12, 1.92)
FRISO, PANEL_X, PANEL_Z, PASO, CUENTA = -0.24, 0.6, 2.26, 0.34, 0.12
PLANTA, LAMPARA = (-1.95, 1.25), (2.12, 0.8)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def onda(f, toca, dura, tanto, cada=3.0):
    """Temblor que se apaga: empieza tras la pose `toca` y a las `dura` poses ya es cero."""
    k = f - toca
    return tanto * sin(2 * pi * k / cada) * (1 - k / dura) ** 1.5 if 0 < k < dura else 0.0


def toque(f, golpes, tanto):
    """Respingo de dos poses en cada golpe."""
    return sum(tanto if f == g else -0.4 * tanto if f == g + 1 else 0.0 for g in golpes)


def sacudida(grados, *tramos):
    """Función de la pose: una sacudida de `gestos` por tramo, en grados por eje."""
    v = {f: g for a, b in tramos for f, g in valores_sacude(a, b, grados)}
    return lambda f: tuple(deg(g) for g in v.get(f, (0, 0, 0)))


def en_tapa(q, abre=0.0):
    """Un punto de la tapa (bisagra en el origen), en los ejes del portátil. `abre`: grados de más hacia delante."""
    c, s = cos(O + deg(abre)), sin(O + deg(abre))
    return q[0], PF / 2 + q[1] * c - q[2] * s, BISAGRA + q[1] * s + q[2] * c


def en_escena(p, mesa, giro):
    """Un punto de un portátil, en la escena."""
    x, y = gira((p[0], p[1] + ATRAS), giro)
    return mesa[0] + x, mesa[1] + y, T + p[2]


def al_portatil(p, mesa, giro):
    x, y = gira((p[0] - mesa[0], p[1] - mesa[1]), -giro)
    return x, y - ATRAS, p[2] - T


def hueco(panel, i):
    """Centro de la cuenta posada en el hueco `i` (-1, 0, 1) del panel de la izquierda (-1) o de la derecha (1)."""
    return VENT[0] + panel * PANEL_X + i * PASO, VENT[1] + FRISO - 0.085, S + PANEL_Z


# Tapas: grados de más sobre la abertura (+ hacia delante). La de la izquierda da un respingo con cada lanzamiento.
TAPA_A = pista((1, 0.0), (3, 7.0), (5, -10.0), (7, 3.0), (8, 0.0), (12, 0.0), (13, -7.0), (14, 0.0), (15, -7.0),
               (16, 2.0), (17, 0.0), (22, 0.0), (23, -7.0), (24, 2.0), (25, 0.0))
TAPA_B = pista((35, 0.0), (37, -9.0), (39, -9.0), (40, 5.0), (41, -4.0), (42, 2.0), (43, 0.0), (46, 0.0), (47, -12.0),
               (48, 9.0), (49, 6.0), (50, -3.0), (51, 0.0), (57, 0.0), (58, -11.0), (59, 8.0), (60, 0.0), (61, -11.0),
               (62, 8.0), (63, -2.0), (64, 0.0))

# El informador: cuánto sale de la pantalla, saltito, ladeo y giro (grados sobre G0, + hacia la derecha).
SALE = pista((1, -0.06), (3, -0.06), (4, 0.04), (5, 0.28), (6, 0.36), (7, 0.13), (8, ASOMA))
BOTE = pista((12, 0.0), (13, 0.06), (14, 0.0), (15, 0.06), (16, 0.0), (22, 0.0), (23, 0.06), (24, 0.0), (26, 0.0),
             (27, -0.03), (28, 0.12), (29, 0.0), (30, 0.04), (31, 0.0))
LADEO = pista((5, 0.0), (6, -12.0), (7, 10.0), (8, -12.0), (9, 6.0), (10, 0.0), (12, 0.0), (13, -14.0), (14, 0.0),
              (15, -14.0), (16, 0.0), (22, 0.0), (23, -14.0), (24, 0.0), (26, 0.0), (28, 9.0), (29, -9.0), (30, 0.0),
              (58, 0.0), (60, 10.0), (63, 10.0), (65, 0.0))
RUMBO = pista((14, 0.0), (16, 40.0), (18, 40.0), (19, 0.0), (22, 0.0), (24, 40.0), (26, 40.0), (27, 0.0), (35, 0.0),
              (37, 55.0), (42, 55.0), (44, 25.0), (47, 25.0), (50, 60.0), (53, 45.0), (55, 25.0), (58, 25.0),
              (60, 45.0), (63, 45.0), (65, 0.0))
# Brazos: dirección de cada uno desde su hombro. El izquierdo saluda; el derecho alza la cuenta y la suelta atrás.
CAIDO = {s: (s * 0.8, -0.1, -0.6) for s in (-1, 1)}
VIVA = {s: (s * 0.5, -0.1, 0.86) for s in (-1, 1)}
DUDA = {s: (s * 0.97, -0.1, 0.22) for s in (-1, 1)}
ALZA, SUELTA = (0.15, 0.1, 1.0), (0.3, 0.85, 0.45)
SALUDO = ((-0.45, -0.15, 0.88), (-0.88, -0.15, 0.45))
BRAZOS = {
    -1: pista((5, CAIDO[-1]), (6, SALUDO[0]), (7, SALUDO[1]), (8, SALUDO[0]), (9, SALUDO[1]), (10, CAIDO[-1]),
              (26, CAIDO[-1]), (28, VIVA[-1]), (29, VIVA[-1]), (30, CAIDO[-1]), (58, CAIDO[-1]), (60, DUDA[-1]),
              (63, DUDA[-1]), (65, CAIDO[-1])),
    1: pista((11, CAIDO[1]), (12, ALZA), (13, SUELTA), (14, ALZA), (15, SUELTA), (16, CAIDO[1]), (21, CAIDO[1]),
             (22, ALZA), (23, SUELTA), (24, CAIDO[1]), (26, CAIDO[1]), (28, VIVA[1]), (29, VIVA[1]), (30, CAIDO[1]),
             (58, CAIDO[1]), (60, DUDA[1]), (63, DUDA[1]), (65, CAIDO[1])),
}


def informador(f):
    """Dónde está el cuerpo del informador, medido desde el ojo de buey en los ejes del portátil."""
    return suma(tuple(n * SALE(f) for n in NORMAL), (0, 0, BOTE(f)))


def mano_alta():
    """La cuenta sobre la mano alzada del informador, en la escena (él, asomado y mirando a la cámara)."""
    largo = hypot(*ALZA)
    mano = tuple(TALLA * v for v in suma(HOMBRO, tuple(BRAZO * v / largo for v in ALZA)))
    x, y = gira(mano[:2], G0)
    cuerpo = suma(en_tapa(HOYO), tuple(n * ASOMA for n in NORMAL))
    return en_escena(suma(cuerpo, (x, y, mano[2] + 0.055 * TALLA + CUENTA - 0.01)), MESA_A, YAW_A)


# Las tres cuentas del informador: (sale, llega, hueco). Y la del portal, que sigue una curva en los ejes del portátil
# de la derecha: sale de la pantalla, cruza la cortina y da la vuelta por encima del arco hasta su hueco.
VUELOS = [(a, a + 4, i) for a, i in zip(cadena(2, 12, 2), (-1, 0))] + [(22, 26, 1)]
PASA, CRUCE = (48, 54), 49
CURVA = (en_tapa((0.0, -LID / 2, PANT - 0.06), 9.0), (0.1, -1.25, 0.6), (-1.1, -1.5, 2.7),
         al_portatil(hueco(1, -1), MESA_B, YAW_B))
ABRE = {-1: 0.2, 0: 1.0, 1: 0.7, 2: -0.3, 3: 0.12}  # cuánto se aparta la cortina, por poses desde el cruce


def cuenta(k, f):
    """La cuenta `k` (0-2) en el aire."""
    a, b, i = VUELOS[k]
    return dict(valores_lanza(a, b, mano_alta(), hueco(-1, i), 0.7))[min(b, max(a, f))]


def cuarta(f):
    """La cuenta del portal en el aire."""
    a, b = PASA
    return en_escena(cubica(*CURVA, min(1.0, max(0.0, (f - a) / (b - a)))), MESA_B, YAW_B)


def marco(f):
    """(sitio, forma) del marco: cae de 36 a 42 y golpea la mesa en 40."""
    sitios, formas = (dict(v) for v in valores_cae(36, 42, (0, MARCO_Y, CAE), (0, MARCO_Y, 0)))
    f = min(42, max(36, f))
    return sitios[f], formas[f]


def varilla(x, f):
    """Grados de una varilla: el golpe del marco, la cuenta que aparta la cortina y los dos intentos sin cuenta."""
    par = round(x / 0.13) % 2
    aparta = 14 * exp(-(x / 0.3) ** 2) * (1 if x <= 0 else -1) * ABRE.get(f - CRUCE, 0.0)
    return aparta + onda(f, 40, 4, 7 + 2 * par) + sum(onda(f, t, 3, 5 - 10 * par) for t in (59, 62))


# La ventanilla bota cuando llega la tercera cuenta; cada panel da un respingo con las suyas.
BOTE_V = pista((27, 0.0), (28, 0.13), (29, 0.04), (30, 0.0))
FORMA_V = pista((26, (1.0, 1.0, 1.0)), (27, (1.025, 1.025, 0.94)), (28, (0.99, 0.99, 1.02)), (29, (1.0, 1.0, 1.0)),
                (30, (1.02, 1.02, 0.955)), (31, (1.0, 1.0, 1.0)))
GOLPES = {-1: [b for _, b, _ in VUELOS], 1: [PASA[1]]}
TIEMBLA = pista((58, 0.0), (59, 4.0), (60, -3.5), (61, 0.0), (62, 4.0), (63, -3.5), (64, 1.5), (65, 0.0))
VACIO = (pista((58, 1.0), (59, 1.3), (60, 0.88), (61, 1.08), (62, 1.3), (63, 0.88), (64, 1.06), (65, 1.0)),
         pista((58, 1.0), (59, 0.88), (60, 1.3), (61, 0.95), (62, 0.88), (63, 1.3), (64, 0.97), (65, 1.0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        portatil1=en_escena(en_tapa((-0.44, -0.2, PANT)), MESA_A, YAW_A),
        portatil2=en_escena(en_tapa((0.0, -LID / 2, PANT)), MESA_B, YAW_B),
        informador=en_escena(suma(en_tapa(HOYO), tuple(n * ASOMA for n in NORMAL)), MESA_A, YAW_A),
        marco=en_escena((0.0, MARCO_Y, POSTE + FLECHA), MESA_B, YAW_B),
        ventanilla=(VENT[0], VENT[1] - 0.12, S + 1.36),
        informa=hueco(-1, 0),
        portal=hueco(1, -1),
        foco=(0.0, 0.3, 1.6),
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


def hacer_alfombra(escena):
    """Alfombra crema redonda con dos cenefas."""
    cyl(escena, (0, 0, S - 0.006), 2.74, 0.012, CREMA, 0.004, n=112)
    ring(escena, (0, 0, S), 2.58, 0.014, CREMA_2)
    ring(escena, (0, 0, S), 2.46, 0.008, MOSTAZA_3)


def hacer_mesa(escena, sitio, giro, tablero, cajon, patas):
    """Mesa baja con faldón, cajón de tirador de latón y cuatro patas con contera."""
    g = group("Mesa", escena, (*sitio, S), (0, 0, deg(giro)))
    box(g, (0, 0, ALTO - 0.035), (MESA_L, MESA_F, 0.07), tablero, 0.028)
    box(g, (0, 0, ALTO - 0.115), (MESA_L - 0.2, MESA_F - 0.18, 0.1), patas, 0.02)
    box(g, (0, -MESA_F / 2 + 0.082, ALTO - 0.115), (0.62, 0.03, 0.066), cajon, 0.01)
    cyl(g, (0, -MESA_F / 2 + 0.06, ALTO - 0.115), 0.032, 0.04, brass(), 0.01, FRONT, n=18)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (MESA_L / 2 - 0.13), sy * (MESA_F / 2 - 0.13)
            cyl(g, (x, y, (ALTO - 0.07) / 2), 0.05, ALTO - 0.062, patas, 0.012, n=20, top=0.062)
            cyl(g, (x, y, 0.022), 0.058, 0.052, brass(), 0.01, n=20)
    return g


def hacer_portatil(mesa, pegatina, trazos):
    """Portátil grafito abierto, de pantalla celeste con `trazos` (x, y, ancho, alto, color). Devuelve (base, tapa)."""
    g = group("Portátil", mesa, (0, ATRAS, ALTO))
    box(g, (0, 0, 0.033), (PA, PF, 0.074), GRAFITO, 0.022)
    for i in range(4):  # teclado, en cuatro filas
        box(g, (0, 0.27 - i * 0.115, 0.073), (PA - 0.2, 0.085, 0.012), GRAFITO_2, 0.005)
    box(g, (0, -0.29, 0.072), (0.38, 0.14, 0.01), GRIS, 0.004)
    box(g, (-0.5, -0.3, 0.072), (0.15, 0.1, 0.01), pegatina, 0.004)
    box(g, (0.5, -PF / 2 + 0.004, 0.036), (0.12, 0.016, 0.018), lit(co, 1.2), 0.004)
    for s in (-1, 1):
        cyl(g, (s * 0.44, PF / 2 - 0.004, BISAGRA), 0.03, 0.16, brass(rims), 0.008, (0, pi / 2, 0), n=18)
    t = group("Tapa", g, (0, PF / 2, BISAGRA), (O, 0, 0))
    box(t, (0, -LID / 2, 0.022), (PA, LID, 0.045), GRAFITO, 0.02)
    box(t, (0, -LID / 2, -0.004), (PA - 0.07, LID - 0.07, 0.014), GRAFITO_2, 0.006)
    box(t, (0, -LID / 2, PANT + 0.006), (PA - 0.18, LID - 0.18, 0.012), lit(CELESTE, 0.25), 0.005)
    for x, y, ancho, alto, color in trazos:
        box(t, (x, y, PANT - 0.002), (ancho, alto, 0.008), color, 0.003)
    return g, t


def hacer_informador(tapa, giro):
    """Muñeco redondo cian con antena, ojos y dos brazos, que sale por el ojo de buey de la pantalla."""
    cyl(tapa, (HOYO[0], HOYO[1], PANT - 0.002), 0.235, 0.012, CARA, 0.004, n=48)
    ring(tapa, (HOYO[0], HOYO[1], PANT - 0.01), 0.24, 0.02, brass())
    erguido = group("Erguido", tapa, HOYO, (-O, 0, 0))
    g = group("Informador", erguido)
    ball(g, Z, 0.2, lit(CIAN, 0.2), n=32)
    ring(g, (0, 0, -0.03), 0.198, 0.017, brass())
    for s in (-1, 1):
        ball(g, (s * 0.075, -0.175, 0.06), (0.036, 0.022, 0.048), ink, n=16)
        b = group("Brazo", g, (s * HOMBRO[0], *HOMBRO[1:]))
        cyl(b, (0, 0, -BRAZO / 2), 0.034, BRAZO, CIAN_2, 0.012, n=14)
        ball(b, (0, 0, -BRAZO), 0.055, PORCELANA, n=16)
        graba(b, "rotation_euler", lambda f, s=s: apunta(BRAZOS[s](f)))
    antena = group("Antena", g, (0, 0, 0.185))
    cyl(antena, (0, 0, 0.11), 0.014, 0.24, brass(rims), 0.004, n=12)
    ball(antena, (0, 0, 0.25), 0.05, lit(co, 1.2), n=16)
    graba(antena, "rotation_euler",
          lambda f: (0, deg(-1.5 * LADEO(f) + onda(f, 5, 5, 22) + onda(f, 27, 4, 18) + onda(f, 40, 4, 16)), 0))
    graba(g, "location", informador)
    graba(g, "rotation_euler", lambda f: (0, deg(LADEO(f)), deg(giro + RUMBO(f))))
    graba(g, "scale", lambda f: (HIDE,) * 3 if f < 4 else (TALLA / 2,) * 3 if f == 4 else (TALLA,) * 3)


def hacer_marco(portatil):
    """Marco del portal: dos postes y un arco rebajado de latón con una cortina de varillas que se apartan."""
    ve = group("Marco a la vista", portatil)
    m = group("Marco", ve)
    for s in (-1, 1):
        cyl(m, (s * MA, 0, POSTE / 2), 0.045, POSTE + 0.008, brass(), 0.01, n=24)
        cyl(m, (s * MA, 0, 0.018), 0.08, 0.044, brass(), 0.012, n=28)
        ring(m, (s * MA, 0, 0.1), 0.05, 0.014, brass(rims))
        ball(m, (s * MA, 0, POSTE), 0.062, brass(), n=20)
    line(m, [(MA * cos(pi * i / 28), 0, POSTE + FLECHA * sin(pi * i / 28)) for i in range(29)], 0.045, brass())
    ball(m, (0, 0, POSTE + FLECHA + 0.02), 0.075, brass(), n=20)
    ring(m, (0, -0.07, POSTE + FLECHA + 0.02), 0.04, 0.012, brass(rims), rot=FRONT)
    for x in VARILLAS:
        alto = POSTE + FLECHA * (1 - (x / MA) ** 2) ** 0.5
        largo = alto - 0.17
        v = group("Varilla", m, (x, 0, alto))
        cyl(v, (0, 0, -largo / 2), 0.015, round(largo, 4), MARFIL, 0.002, n=10)
        ball(v, (0, 0, -largo), 0.034, brass(), n=12)
        graba(v, "rotation_euler", lambda f, x=x: (0, deg(varilla(x, f)), 0))
    graba(m, "location", lambda f: marco(f)[0])
    graba(m, "scale", lambda f: marco(f)[1])
    visible(ve, (36, FIN))


def hacer_panel(par, lado):
    """Panel de tres huecos con marco de latón. Devuelve el panel y los aros de sus huecos."""
    p = group("Panel", par, (lado * PANEL_X, FRISO, PANEL_Z))
    box(p, (0, -0.008, 0), (1.18, 0.03, 0.64), brass(), 0.012)
    box(p, (0, -0.024, 0), (1.1, 0.046, 0.52), MARFIL, 0.02)
    for sx in (-1, 1):  # remaches
        for sz in (-1, 1):
            cyl(p, (sx * 0.57, -0.026, sz * 0.29), 0.014, 0.012, brass(rims), 0.004, FRONT, n=12)
    aros = []
    for i in (-1, 0, 1):
        cyl(p, (i * PASO, -0.05, 0), 0.135, 0.02, CARA, 0.006, FRONT, n=40)
        aros.append(ring(p, (i * PASO, -0.06, 0), 0.142, 0.018, brass(), rot=FRONT))
    return p, aros


def hacer_ventanilla(escena):
    """Ventanilla de porcelana: zócalo, mostrador de madera, reja de latón, friso con dos paneles y cornisa celeste.
    Devuelve el grupo que bota, los dos paneles con sus aros y el timbre."""
    g = group("Ventanilla", escena, (*VENT, S))
    box(g, (0, 0, 0.068), (2.56, 0.56, 0.144), CARA, 0.03)
    box(g, (0, 0, 0.528), (2.4, 0.46, 0.784), PORCELANA, 0.04)
    for s in (-1, 1):  # cuarterones del frente y pilares de la reja
        box(g, (s * 0.6, -0.232, 0.53), (0.92, 0.028, 0.52), NIEBLA, 0.008)
        box(g, (s * 0.6, -0.246, 0.53), (0.76, 0.02, 0.36), PORCELANA, 0.006)
        box(g, (s * 1.0, 0, 1.36), (0.4, 0.44, 0.728), NIEBLA, 0.03)
        ball(g, (s * 1.02, -0.03, 2.95), 0.06, brass(), n=20)
    box(g, (0, -0.07, 0.958), (2.62, 0.68, 0.084), MADERA, 0.025)
    box(g, (0, -0.412, 0.958), (2.5, 0.016, 0.036), brass(), 0.005)
    box(g, (0, 0.13, 1.36), (2.36, 0.2, 0.74), CARA, 0.01)
    for i in range(6):
        cyl(g, (-0.6 + 0.24 * i, -0.1, 1.36), 0.022, 0.73, brass(), 0.004, n=14)
    box(g, (0, -0.1, 1.5), (1.62, 0.035, 0.035), brass(), 0.01)
    box(g, (0, -0.27, 1.008), (0.46, 0.2, 0.024), brass(rims), 0.008)
    timbre = group("Timbre", g, (0.62, -0.26, 0.996))
    ball(timbre, (0, 0, 0.004), (0.09, 0.09, 0.08), brass(), n=24)
    cyl(timbre, (0, 0, 0.09), 0.018, 0.03, brass(rims), 0.006, n=12)
    box(g, (0, 0, 2.218), (2.4, 0.48, 1.004), PORCELANA, 0.04)
    box(g, (0, -0.243, 1.82), (2.3, 0.014, 0.03), brass(), 0.005)
    box(g, (0, -0.04, 2.766), (2.64, 0.64, 0.1), CELESTE, 0.03)
    box(g, (0, -0.03, 2.86), (2.34, 0.5, 0.096), PORCELANA, 0.03)
    box(g, (0, -0.03, 2.96), (0.86, 0.36, 0.11), CELESTE, 0.04)
    ball(g, (0, -0.03, 2.98), 0.05, brass(), n=20)
    paneles = {lado: hacer_panel(g, lado) for lado in (-1, 1)}
    # El cierre del segundo panel: una persianilla echada hasta que empieza `portal`.
    c = group("Cierre", g, (PANEL_X, FRISO, PANEL_Z))
    box(c, (0, -0.008, 0), (1.18, 0.03, 0.64), brass(), 0.012)
    box(c, (0, -0.02, 0), (1.1, 0.04, 0.52), NIEBLA, 0.02)
    for k in range(5):
        box(c, (0, -0.045, -0.2 + k * 0.1), (1.0, 0.03, 0.07), PORCELANA, 0.012)
    cyl(c, (0, -0.066, -0.2), 0.03, 0.03, brass(), 0.008, FRONT, n=16)
    visible(c, ACCIONES["informa"])
    visible(paneles[1][0], ACCIONES["portal"])
    return g, paneles, timbre


def hacer_cuenta(par, sitio=Z):
    """Cuenta cian con su aro de latón."""
    ve = group("Cuenta a la vista", par, sitio)
    g = group("Cuenta", ve)
    ball(g, Z, CUENTA, lit(co, 0.8), n=24)
    ring(g, Z, CUENTA + 0.004, 0.012, brass(), rot=FRONT)
    return ve, g


def hacer_planta(escena):
    """Planta alta junto a la ventanilla. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (*PLANTA, S))
    cyl(m, (0, 0, 0.186), 0.17, 0.38, PETROLEO_2, 0.03, top=0.23)
    ring(m, (0, 0, 0.36), 0.225, 0.024, brass())
    cyl(m, (0, 0, 0.368), 0.2, 0.02, TIERRA, 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.5), (75, 17, 1.15), (150, 14, 1.3), (225, 15, 1.0),
                                            (290, 19, 1.1), (30, 26, 0.7), (190, 28, 0.66))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_lampara(escena):
    """Lámpara de pie de latón con pantalla marfil y cadenilla. Devuelve la pantalla, que se balancea."""
    g = group("Lámpara", escena, (*LAMPARA, S))
    cyl(g, (0, 0, 0.026), 0.22, 0.06, brass(), 0.02, n=40)
    cyl(g, (0, 0, 0.9), 0.028, 1.7, brass(), 0.006, n=16)
    p = group("Pantalla", g, (0, 0, 1.74))
    cyl(p, (0, 0, 0.12), 0.3, 0.36, MARFIL, 0.02, n=40, top=0.17)
    ring(p, (0, 0, -0.05), 0.3, 0.014, brass())
    cyl(p, (0.12, -0.06, -0.17), 0.006, 0.24, brass(rims), 0.001, n=8)
    ball(p, (0.12, -0.06, -0.3), 0.026, brass(), n=12)
    return p


def hacer_taza(mesa):
    """Taza con su plato, en el borde de la mesa de la izquierda. Devuelve el grupo, que salta."""
    t = group("Taza", mesa, (0.81, -0.2, ALTO))
    cyl(t, (0, 0, 0.008), 0.085, 0.024, MARFIL, 0.008, n=32)
    cyl(t, (0, 0, 0.095), 0.052, 0.15, MOSTAZA_2, 0.02, n=32, top=0.064)
    cyl(t, (0, 0, 0.166), 0.05, 0.012, TIERRA, 0.004, n=28)
    ring(t, (0.075, 0, 0.1), 0.04, 0.013, MOSTAZA_2, rot=FRONT)
    return t


# Montaje ---------------------------------------------------------------------------------------------


def anima_cuentas(escena, paneles):
    """Cada cuenta vuela por la escena y, al llegar, la releva otra posada en su hueco, que se mueve con el panel."""
    for k, (a, b, i) in enumerate(VUELOS):
        ve, g = hacer_cuenta(escena)
        graba(g, "location", lambda f, k=k: cuenta(k, f))
        visible(ve, (a, b - 1))
        visible(hacer_cuenta(paneles[-1][0], (i * PASO, -0.085, 0))[0], (b, FIN))
    a, b = PASA
    ve, g = hacer_cuenta(escena)
    graba(g, "location", cuarta)
    graba(g, "scale", lambda f: (0.5,) * 3 if f <= a else (1, 1, 1))
    visible(ve, (a, b - 1))
    visible(hacer_cuenta(paneles[1][0], (-PASO, -0.085, 0))[0], (b, FIN))


def anima_ventanilla(g, paneles, timbre):
    graba(g, "location", lambda f: (*VENT, S + BOTE_V(f)))
    graba(g, "scale", FORMA_V)
    graba(timbre, "location", lambda f: (0.62, -0.26, 0.996 + toque(f, (27, 29), 0.07)))
    for lado, (p, aros) in paneles.items():
        golpes = GOLPES[lado]
        graba(p, "location", lambda f, lado=lado, golpes=golpes: (lado * PANEL_X, FRISO,
                                                                  PANEL_Z + toque(f, golpes, -0.06)))
        graba(p, "rotation_euler", lambda f, lado=lado, golpes=golpes: (
            0, deg(toque(f, golpes, 3.0 * lado) + (TIEMBLA(f) if lado > 0 else 0.0)), 0))
    for aro, golpe in zip(paneles[-1][1], GOLPES[-1]):
        graba(aro, "scale", lambda f, golpe=golpe: (1 + toque(f, (golpe,), 0.35),) * 3)
    lleno, *vacios = paneles[1][1]
    graba(lleno, "scale", lambda f: (1 + toque(f, GOLPES[1], 0.35),) * 3)
    for aro, late in zip(vacios, VACIO):
        graba(aro, "scale", lambda f, late=late: (late(f),) * 3)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_alfombra(escena)
    giro = cfg.get("angle", CAMERA[2]) - ESC - YAW_A
    mesa_a = hacer_mesa(escena, MESA_A, YAW_A, PETROLEO, PETROLEO_2, PETROLEO_3)
    mesa_b = hacer_mesa(escena, MESA_B, YAW_B, MOSTAZA, MOSTAZA_2, MOSTAZA_3)
    renglones = [(s * 0.4, y, 0.3, 0.035, PORCELANA) for s in (-1, 1) for y in (-0.15, -0.22)]
    _, tapa_a = hacer_portatil(mesa_a, PETROLEO_2, renglones)
    ventana = [(0, -0.76, 1.06, 0.055, NIEBLA), (-0.33, -0.64, 0.4, 0.04, PORCELANA), (0, -0.13, 0.6, 0.035, NIEBLA),
               (0.34, -0.2, 0.38, 0.04, PORCELANA), (-0.34, -0.2, 0.38, 0.04, PORCELANA)]
    portatil_b, tapa_b = hacer_portatil(mesa_b, MOSTAZA_3, ventana)
    graba(tapa_a, "rotation_euler", lambda f: (O + deg(TAPA_A(f)), 0, 0))
    graba(tapa_b, "rotation_euler", lambda f: (O + deg(TAPA_B(f)), 0, 0))
    hacer_informador(tapa_a, giro)
    hacer_marco(portatil_b)
    ventanilla, paneles, timbre = hacer_ventanilla(escena)
    anima_ventanilla(ventanilla, paneles, timbre)
    anima_cuentas(escena, paneles)
    # Reacciones: la taza salta cuando sale el informador; la planta se mece con las cuentas y con el bote de la
    # ventanilla; la pantalla de la lámpara, con el golpe del marco y con los intentos sin cuenta.
    taza = hacer_taza(mesa_a)
    salto = pista((5, 0.0), (6, 0.07), (7, 0.0), (8, 0.02), (9, 0.0))
    graba(taza, "location", lambda f: (0.81, -0.2, ALTO + salto(f)))
    graba(hacer_planta(escena), "rotation_euler", sacudida((2, 3, 0), (16, 20), (27, 31), (40, 44)))
    graba(hacer_lampara(escena), "rotation_euler", sacudida((4, 7, 0), (27, 31), (40, 44), (59, 64)))
    return dict(ACCIONES)
