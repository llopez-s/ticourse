"""El cuadro de mandos: medir, decidir con los datos y mejorar.

Un reloj medidor enorme, con esfera marfil y aguja ámbar, sobre un pupitre azul petróleo. A su izquierda, tres columnas
de cuentas que salen del pupitre; a su derecha, una palanca grande, que maneja la persona de la Unidad de Seguridad
(chaqueta marino y pañuelo menta). Detrás asoma una rueda dentada de latón.

- `mide`: la aguja barre la esfera, duda y se queda en la zona ámbar; las tres columnas crecen a distinta altura.
- `decide`: la columna del centro está alta y en coral. La persona la mira y tira de la palanca con todo el cuerpo: la
  columna baja y pasa a menta, y la aguja llega a la zona menta.
- `mejora`: la rueda gira y levanta las tres columnas; sube una estrella, da media vuelta y se queda.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  mide     1 la persona pulsa el botón y la aguja barre toda la esfera (llega en 9)             reposo 11-12
          13 vuelve, duda a un lado y a otro y se queda en la zona ámbar                        reposo 21-22
          22 las tres columnas salen del pupitre, en cadena                                     reposo 32-34
  decide  35 mira la columna coral, que se agita, la señala y agarra la palanca                 reposo 45-46
          47 toma impulso y tira de la palanca con todo el cuerpo (tope en 53)                  reposo 55-56
          56 la columna baja (61), pasa a menta (62) y la aguja llega a la zona menta           reposo 64-66
  mejora  67 la rueda gira y levanta las columnas en cadena                                     reposo 77-78
          78 sube la estrella; la aguja avanza un poco más                                      reposo 85-86
          86 la estrella da media vuelta y la persona levanta los brazos                        reposo 92-94

La escena está girada `ESC` grados: la cámara ve la esfera desde 6 grados a su izquierda.
"""

from bisect import bisect_right
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, suave, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, rims, ring

CAMERA = (6.2, 1.55, -10, 12)
ACCIONES = dict(mide=[1, 34], decide=[35, 66], mejora=[67, 94])
# La aguja pasada, las columnas pasadas, la palanca atrás y en el tope, las columnas arriba y la estrella pasada.
EXTREMOS = [7, 27, 49, 52, 73, 83, 90]
# Las columnas, fuera del pupitre; la palanca, tirada; las columnas, arriba.
LATE_ANCHORS = {"columnas": 32, "mide": 21, "decide": 62, "mejora": 85}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "esfera": (-0.4078, 0.1889, 3.05),  # la esfera, arriba a la izquierda (siempre)
    "columnas": (-1.8135, 0.1569, 1.7225),  # la columna de la izquierda (32-94)
    "palanca": (1.2842, -0.7013, 0.73),  # el tope de la bancada, a la izquierda del eje (siempre)
    "persona": (1.6226, -1.166, 1.68),  # la cara, junto a la palanca suelta (1-46)
    "mide": (0.0374, 0.1177, 3.096),  # la aguja, parada en la zona ámbar (21-55)
    "decide": (-1.3945, 0.1276, 1.9275),  # la columna del centro, coral (35-61) y ya menta (62-94)
    "mejora": (1.7818, 0.537, 2.88),  # la estrella, arriba (85-94)
    "foco": (0.3929, 0.0928, 2.0),  # la parte baja de la esfera (siempre)
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["mejora"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -4  # giro de la escena en el mundo; la cámara queda 6 grados a su izquierda

PETROLEO, PETROLEO_2, PETROLEO_3 = "#1f5c6b", "#2f7a8b", "#143f4b"
MARFIL, CREMA = "#f7efdc", "#efe3cb"
AMBAR, AMBAR_2 = "#f0a73c", "#e8c27a"
MENTA, CORAL = "#45c9ae", "#ee6a6a"
MARINO, MARINO_2 = "#22365f", "#34508a"
CANO, PIEL = "#c9ccd2", "#be7556"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"
NOGAL = "#7a5236"

# Pupitre: su tapa está en CUBIERTA. Reloj: centro y radio. Columnas: sitio de cada varilla.
PX, PY, PA, PF, CUBIERTA = -0.42, 0.42, 3.3, 0.86, S + 0.78
RX, RY, RZ, RADIO = 0.2, 0.36, 2.5, 1.05
COLUMNAS, COLUMNA_Y = (-1.82, -1.4, -0.98), 0.2
CUENTA, PLATO = 0.205, 0.07  # paso entre cuentas; grueso del plato que las lleva
CUENTAS = (5, 7, 4)
RUEDA = (-1.38, 0.98, 2.3)
# Palanca: eje, largo y giro (0 en vertical, + a la derecha).
EJE, LARGO = (1.62, -0.5, S + 0.34), 1.16
SUELTA, TIRADA = -32.0, 14.0
ESTRELLA = (1.74, 0.72, 2.88)
BOTON = (0.94, -0.98, S + 0.84)
TALLA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
P0, P1 = (1.68, -1.0), (2.1, -0.92)  # junto a la palanca, antes y después de tirar


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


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


def serie(inicial, *tramos):
    """Función de la pose: el último valor que han escrito los gestos, cada uno una lista [(pose, valor)]."""
    claves = {f: v for tramo in tramos for f, v in tramo}
    poses = sorted(claves)

    def valor(f):
        i = bisect_right(poses, f)
        return claves[poses[i - 1]] if i else inicial
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Papel:
    """Lo que hace una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo. `inclina` echa el cuerpo adelante (+) o atrás (-) desde los pies."""

    def __init__(self, nombre, tramos, cuerpo, rumbo, cabeza, manos, anda=(), sube=((1, 0.0),), inclina=((1, 0.0),)):
        self.nombre, self.tramos, self.anda, self.manos = nombre, tramos, anda, manos
        self.cuerpo, self.rumbo, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*cabeza)
        self.sube, self.inclina = pista(*sube), pista(*inclina)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 30 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        dy, dz = gira((dy, p[2] - self.suelo(f)), -self.inclina(f))
        return dx / TALLA, dy / TALLA, dz / TALLA

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dy, dz = gira((p[1] * TALLA, p[2] * TALLA), self.inclina(f))
        dx, dy = gira((p[0] * TALLA, dy), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + dz

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f < b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] or f == a[0] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.62 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)

# La aguja, en grados desde arriba (+ hacia la derecha). Ámbar entre -60 y 30; menta, a partir de 30.
AGUJA = serie(-122.0, [(f, v[0]) for f, v in (
    *valores_gesto(2, 11, (-122.0,), (112.0,), 0.03, 0.05), *valores_gesto(13, 16, (112.0,), (-52.0,), 0, 0))],
    [(17, -30.0), (18, 14.0), (19, -4.0), (20, -24.0), (21, -16.0), (35, -16.0)],
    [(f, v[0]) for f, v in valores_gesto(56, 64, (-16.0,), (66.0,), 0.06, 0.16)],
    [(f, v[0]) for f, v in valores_gesto(78, 85, (66.0,), (98.0,), 0.1, 0.2)])

# La palanca.
GIRO_PALANCA = pista((1, SUELTA), (46, SUELTA), (49, SUELTA - 7), (52, TIRADA + 4), (54, TIRADA), (94, TIRADA))


def en_palanca(p, f):
    """Un punto de la palanca en vertical, girada con ella."""
    a = deg(GIRO_PALANCA(f))
    return EJE[0] + p[0] * cos(a) + p[2] * sin(a), EJE[1] + p[1], EJE[2] - p[0] * sin(a) + p[2] * cos(a)


def agarre(lado):
    return lambda f: en_palanca((0.05, -0.06, LARGO - (0.2 if lado > 0 else 0.34)), f)


AGARRES = {s: agarre(s) for s in (-1, 1)}

# Lo que falta para que cada columna acabe de salir del pupitre, y lo que la levanta la rueda.
SALEN = [serie(1.6, [(f, v[0]) for f, v in valores_gesto(a, a + 7, (1.6,), (0.0,), 0, 0.09)], [(35, 0.0)])
         for a in cadena(3, 22, 1 + 1)]
SUBE = [serie(0.0, [(f, v[0]) for f, v in valores_gesto(a, a + 6, (0.0,),
                                                        (0.42,), 0.12, 0.2)]) for a in cadena(3, 69, 1 + 1)]
HUNDE = serie(0.0, [(f, v[0]) for f, v in valores_gesto(56, 61, (0.0,), (3 * CUENTA,), 0.08, 0)])


def pulsar(f):
    return BOTON[0] + 0.03, BOTON[1], BOTON[2] + 0.17 - (0.05 if 3 <= f <= 6 else 0)


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo

UNIDAD = Papel(
    "Persona de la Unidad", ((1, 94),),
    cuerpo=((1, P0), (42, P0), (45, (1.5, -0.98)), (46, (1.5, -0.98)),
            (49, (1.44, -0.96)), (53, (2.1, -0.92)), (55, P1), (56, P1), (94, P1)),
    rumbo=((1, 208), (8, 208), (11, 218), (16, 218), (20, 230), (22, 230), (25, 262), (33, 262), (34, 262), (35, 300),
           (38, 246), (42, 246), (45, 232), (49, 232), (54, 212), (57, 212), (61, 256), (66, 256), (67, 256),
           (71, 262), (78, 262), (82, 214),
           (85, 214), (89, 352), (94, 352)),
    cabeza=((1, (-8, 0, 0)), (4, (-14, 12, 14)), (9, (-14, -14, -24)), (12, (-14, -10, -20)), (15, (-14, 10, 14)),
            (18, (-14, -10, -12)), (21, (-14, 0, 0)), (22, (-12, 0, 0)), (26, (-2, 0, 0)), (32, (-14, 0, -8)),
            (34, (-14, 0, -8)), (35, (0, 0, 12)), (39, (-12, 0, 0)), (42, (-12, 0, 0)), (45, (6, 0, 0)),
            (49, (12, 0, 0)),
            (53, (-14, 0, 0)), (56, (-8, 0, 0)), (61, (-4, 0, -4)), (66, (-8, 0, -4)), (67, (-8, 0, -4)),
            (73, (-14, 0, 6)), (77, (-10, 0, 0)), (82, (-20, 0, 4)), (85, (-20, 0, 4)), (90, (-14, 8, 8)),
            (94, (-14, 8, 8))),
    anda=((49, 54),),
    sube=((1, 0.0), (22, 0.0), (24, -0.05), (28, 0.05), (31, 0.0), (35, 0.0), (37, 0.07), (39, 0.0), (86, 0.0),
          (87, -0.07), (89, 0.24), (91, 0.0)),
    inclina=((1, 6.0), (3, 13.0), (7, 2.0), (12, -5.0), (22, 0.0), (35, 0.0), (39, 7.0), (43, 5.0), (46, 6.0),
             (49, 15.0),
             (52, -21.0), (55, -14.0), (57, -14.0), (61, 0.0), (94, 0.0)),
    manos={
        -1: [(1, "c", CAIDA[-1]), (34, "c", CAIDA[-1]), (35, "c", CAIDA[-1]), (42, "c", CAIDA[-1]),
             (45, "e", AGARRES[1]),
             (57, "e", AGARRES[1]), (61, "c", CAIDA[-1]), (86, "c", CAIDA[-1]), (89, "c", (-0.42, -0.1, 1.28)),
             (94, "c", (-0.4, -0.12, 1.2))],
        1: [(1, "c", (0.2, -0.36, 0.9)), (3, "e", pulsar), (6, "e", pulsar), (10, "c", (0.3, -0.24, 0.84)),
            (15, "c", (0.12, -0.24, 0.98)), (21, "c", (0.12, -0.24, 0.98)), (25, "c", CAIDA[1]), (34, "c", CAIDA[1]),
            (35, "c", CAIDA[1]), (38, "c", (0.2, -0.56, 1.02)), (41, "c", (0.2, -0.56, 1.02)), (45, "e", AGARRES[-1]),
            (57, "e", AGARRES[-1]), (61, "c", CAIDA[1]), (86, "c", CAIDA[1]), (89, "c", (0.42, -0.1, 1.28)),
            (94, "c", (0.4, -0.12, 1.2))],
    },
)


def nivel(c, j, extra=0.0):
    """Altura del centro de la cuenta `j` de la columna `c`, con la columna fuera del pupitre."""
    return CUBIERTA + PLATO + CUENTA * (j + 0.5) + extra


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    a = deg(112)
    escena = dict(
        esfera=(RX - 0.62, RY - 0.2, RZ + 0.55),
        columnas=(COLUMNAS[0], COLUMNA_Y - 0.17, nivel(0, 2)),
        palanca=(EJE[0] - 0.29, EJE[1] - 0.11, S + 0.37),
        persona=(P0[0] + 0.02, P0[1] - 0.05, S + 1.1 * TALLA),
        mide=(RX + 0.62 * sin(deg(-16)), RY - 0.24, RZ + 0.62 * cos(deg(-16))),
        decide=(COLUMNAS[1], COLUMNA_Y - 0.17, nivel(1, 3)),
        mejora=(ESTRELLA[0], ESTRELLA[1] - 0.06, ESTRELLA[2]),
        foco=(RX + 0.2 * sin(a), RY - 0.24, RZ - 0.5),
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


# Personas --------------------------------------------------------------------------------------------


def hacer_persona(escena, papel, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su papel. `extra(cuerpo, cabeza)` le pone la ropa y el peinado."""
    ve = group(papel.nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, TALLA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * papel.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, torso, 0.01)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.198, 0.0, 0.14), (0.028, 0.04, 0.05), piel)
    extra(c, n)
    graba(raiz, "location", lambda f: (*papel.cuerpo(f), papel.suelo(f)))
    graba(c, "rotation_euler", lambda f: (deg(papel.inclina(f)), 0, deg(papel.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in papel.cabeza(f)))
    visible(ve, *papel.tramos)

def vestir_unidad(c, n):
    """Solapas, botones y pañuelo menta; pelo corto cano y gafas."""
    for s in (-1, 1):
        box(c, (s * 0.062, -0.193, 0.78), (0.075, 0.03, 0.22), MARINO_2, 0.01, (deg(7), 0, deg(17 * s)))
        ring(n, (s * 0.078, -0.195, 0.15), 0.05, 0.009, brass(), rot=FRONT)
    box(c, (0, -0.2, 0.8), (0.05, 0.03, 0.17), MARFIL, 0.008, (deg(6), 0, 0))
    for z in (0.56, 0.64):
        cyl(c, (0, -0.222 + (z - 0.56) * 0.1, z), 0.017, 0.02, brass(), 0.004, FRONT, n=16)
    cyl(c, (0, 0, 0.465), 0.226, 0.04, MARINO_2, 0.012)
    ring(c, (0, 0, 0.915), 0.1, 0.034, MENTA)
    box(c, (0.05, -0.15, 0.855), (0.08, 0.05, 0.13), MENTA, 0.02, (deg(14), deg(-20), 0))
    ball(n, (0, -0.03, 0.335), (0.17, 0.14, 0.07), CANO, n=20)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pupitre(escena):
    """Pupitre: zócalo, cuerpo con tres registros, frente inclinado con mandos, y tapa de canto de latón."""
    g = group("Pupitre", escena, (PX, PY, S))
    alto = CUBIERTA - S
    box(g, (0, 0.02, 0.05), (PA - 0.1, PF - 0.06, 0.1), PETROLEO_3, 0.02)
    box(g, (0, 0, alto / 2 + 0.03), (PA, PF, alto - 0.12), PETROLEO, 0.05)
    box(g, (0, 0, alto - 0.035), (PA + 0.08, PF + 0.06, 0.07), PETROLEO_2, 0.025)
    box(g, (0, -PF / 2 - 0.034, alto - 0.035), (PA - 0.02, 0.014, 0.024), brass(), 0.005)
    for x, w in ((-1.0, 1.12), (0.12, 0.96), (1.13, 0.88)):
        box(g, (x, -PF / 2 - 0.006, 0.37), (w, 0.03, 0.46), PETROLEO_2, 0.014)
        box(g, (x, -PF / 2 - 0.018, 0.37), (w - 0.1, 0.02, 0.36), PETROLEO, 0.01)
        for s in (-1, 1):
            for z in (0.18, 0.56):
                cyl(g, (x + s * (w / 2 - 0.028), -PF / 2 - 0.024, z), 0.014, 0.012, brass(), 0.003, FRONT, n=12)
    for i in range(4):  # rejilla
        box(g, (-1.0, -PF / 2 - 0.03, 0.27 + i * 0.07), (0.8, 0.014, 0.026), PETROLEO_3, 0.006)
    for i, color in enumerate((CREMA, AMBAR, CREMA)):  # ruedecillas
        cyl(g, (-0.18 + i * 0.3, -PF / 2 - 0.05, 0.37), 0.095, 0.07, color, 0.018, FRONT, n=32)
        box(g, (-0.18 + i * 0.3, -PF / 2 - 0.09, 0.405), (0.02, 0.012, 0.075), PETROLEO_3, 0.004)
    for i in range(3):  # cajetín de llaves
        box(g, (0.94 + i * 0.19, -PF / 2 - 0.036, 0.37), (0.1, 0.03, 0.2), PETROLEO_3, 0.01)
        box(g, (0.94 + i * 0.19, -PF / 2 - 0.07, 0.33 if i == 1 else 0.41), (0.055, 0.06, 0.08), PORCELANA, 0.012)
    return g


def hacer_boton(escena):
    """Botón ámbar grande, en su poste. Devuelve la parte que se hunde."""
    x, y, z = BOTON
    cyl(escena, (x, y, S + 0.03), 0.18, 0.06, PETROLEO_3, 0.02, n=36)
    cyl(escena, (x, y, (S + z) / 2), 0.055, z - S, PETROLEO, 0.012, n=28)
    cyl(escena, (x, y, z), 0.17, 0.09, PETROLEO_2, 0.025, n=40)
    ring(escena, (x, y, z + 0.045), 0.125, 0.016, brass())
    b = group("Botón", escena, BOTON)
    cyl(b, (0, 0, 0.07), 0.105, 0.08, AMBAR, 0.03, n=36)
    return b


def arco(par, r, ancho, grueso, a0, a1, y, color):
    """Banda de la esfera entre dos ángulos medidos desde arriba, hecha de tramos rectos."""
    n = max(2, round((a1 - a0) / 11))
    paso = (a1 - a0) / n
    for i in range(n):
        a = a0 + (i + 0.5) * paso
        largo = 2 * (r + ancho / 2) * sin(deg(paso / 2)) + 0.006
        box(par, (r * sin(deg(a)), y, r * cos(deg(a))), (largo, grueso, ancho), color, 0.004, (0, deg(a), 0))


def hacer_reloj(escena):
    """Reloj: cuna y dos brazos de latón, caja, aro, esfera con tres zonas y muescas, y tornillos.
    Devuelve el grupo, con el origen en la cuna, y la aguja."""
    g = group("Reloj", escena, (RX, RY, CUBIERTA))
    alto = RZ - CUBIERTA
    box(g, (0, 0.02, 0.06), (0.96, 0.5, 0.12), PETROLEO_3, 0.03)
    box(g, (0, 0.03, 0.21), (0.6, 0.28, 0.26), brass(), 0.03)
    c = group("Caja del reloj", g, (0, 0, alto))
    cyl(c, (0, 0.05, 0), RADIO, 0.3, PETROLEO, 0.05, FRONT, n=96)
    cyl(c, (0, 0.23, 0), RADIO * 0.7, 0.1, PETROLEO_3, 0.03, FRONT, n=64)
    ring(c, (0, -0.11, 0), RADIO - 0.05, 0.058, brass(), rot=FRONT)
    cyl(c, (0, -0.1, 0), RADIO - 0.07, 0.02, MARFIL, 0.004, FRONT, n=96)
    arco(c, 0.8, 0.15, 0.012, -125, -60, -0.114, CORAL)
    arco(c, 0.8, 0.15, 0.012, -60, 30, -0.114, AMBAR_2)
    arco(c, 0.8, 0.15, 0.012, 30, 125, -0.114, MENTA)
    for i in range(11):  # muescas
        a, larga = -125 + 25 * i, i % 5 == 0
        r = 0.655 if larga else 0.675
        box(c, (r * sin(deg(a)), -0.114, r * cos(deg(a))), (0.032 if larga else 0.02, 0.014,
                                                            0.12 if larga else 0.075), CARA,
            0.004, (0, deg(a), 0))
    box(c, (0, -0.113, -0.5), (0.5, 0.014, 0.17), PETROLEO_3, 0.006)
    for i in range(4):
        ball(c, (-0.165 + i * 0.11, -0.122, -0.5), (0.034, 0.012, 0.034), AMBAR if i < 2 else CREMA, n=16)
    for a in (45, 135, 225, 315):
        cyl(c, ((RADIO - 0.05) * cos(deg(a)), -0.17, (RADIO - 0.05) * sin(deg(a))), 0.034, 0.02, brass(rims),
            0.006, FRONT, n=18)
    aguja = group("Aguja", c, (0, -0.15, 0))
    cyl(aguja, (0, 0, 0.33), 0.052, 0.86, AMBAR, 0.008, n=4, top=0.012)
    cyl(aguja, (0, 0, -0.17), 0.06, 0.16, AMBAR, 0.02, n=24)
    cyl(aguja, (0, -0.01, 0), 0.115, 0.07, brass(), 0.02, FRONT, n=40)
    cyl(aguja, (0, -0.05, 0), 0.05, 0.03, PETROLEO_3, 0.008, FRONT, n=24)
    return g, aguja


def hacer_columna(escena, c):
    """Varilla con remate, boca de latón y plato elevador. Devuelve el plato."""
    x = COLUMNAS[c]
    cyl(escena, (x, COLUMNA_Y, CUBIERTA + 0.02), 0.2, 0.04, brass(), 0.01, n=44)
    cyl(escena, (x, COLUMNA_Y, (CUBIERTA + 3.12) / 2), 0.02, 3.12 - CUBIERTA, brass(rims), 0.004, n=16)
    ball(escena, (x, COLUMNA_Y, 3.14), 0.062, brass(), n=20)
    p = group("Plato", escena, (x, COLUMNA_Y, CUBIERTA))
    cyl(p, (0, 0, 0.052), 0.18, 0.034, PORCELANA, 0.01, n=40)
    cyl(p, (0, 0, -0.24), 0.07, 0.56, brass(), 0.01, n=24)
    return p


def hacer_cuentas(par, n, color):
    """Cuentas gruesas y redondeadas, con el origen en el centro."""
    lista = []
    for _ in range(n):
        g = group("Cuenta", par)
        ball(g, Z, (0.185, 0.185, CUENTA / 2 + 0.004), color, n=32)
        lista.append(g)
    return lista


def hacer_rueda(escena):
    """Rueda dentada de latón con cinco radios, en su soporte. Devuelve la parte que gira."""
    x, y, z = RUEDA
    box(escena, (x, y + 0.14, (S + z) / 2), (0.2, 0.1, z - S), PETROLEO_3, 0.02)
    box(escena, (x, y + 0.14, S + 0.04), (0.62, 0.34, 0.08), PETROLEO_3, 0.02)
    g = group("Rueda", escena, RUEDA)
    ring(g, Z, 0.6, 0.085, brass(), rot=FRONT)
    ring(g, (0, -0.075, 0), 0.6, 0.02, "#a8712c", rot=FRONT)
    for i in range(12):
        a = i * 30
        box(g, (0.72 * cos(deg(a)), 0, 0.72 * sin(deg(a))), (0.15, 0.13, 0.15), brass(), 0.025, (0, -deg(a), 0))
    for i in range(5):
        a = i * 72 + 18
        box(g, (0.3 * cos(deg(a)), 0, 0.3 * sin(deg(a))), (0.56, 0.07, 0.1), brass(), 0.02, (0, -deg(a), 0))
    cyl(g, Z, 0.17, 0.18, brass(), 0.03, FRONT, n=40)
    cyl(g, (0, -0.1, 0), 0.075, 0.05, PETROLEO_3, 0.012, FRONT, n=24)
    return g


def hacer_palanca(escena):
    """Palanca: bancada con ranura y topes, vara de latón y pomo ámbar. Devuelve la parte que gira."""
    x, y, z = EJE
    box(escena, (x, y, S + 0.05), (0.86, 0.52, 0.1), PETROLEO_3, 0.025)
    for s in (-1, 1):
        box(escena, (x, y + s * 0.15, S + 0.24), (0.6, 0.09, 0.36), PETROLEO, 0.035)
        cyl(escena, (x, y + s * 0.205, z), 0.085, 0.03, brass(), 0.01, FRONT, n=32)
        box(escena, (x + s * 0.27, y, S + 0.36), (0.07, 0.22, 0.1), PORCELANA, 0.02)
    g = group("Palanca", escena, EJE)
    cyl(g, Z, 0.11, 0.17, brass(rims), 0.02, FRONT, n=32)
    cyl(g, (0, 0, LARGO / 2), 0.05, LARGO, brass(), 0.012, n=28, top=0.04)
    cyl(g, (0, 0, LARGO - 0.27), 0.066, 0.3, PETROLEO_3, 0.02, n=28)
    for z in (0.1, 0.44):
        cyl(g, (0, 0, LARGO - z), 0.078, 0.035, brass(rims), 0.01, n=28)
    ball(g, (0, 0, LARGO), 0.13, AMBAR, n=32)
    return g


def hacer_estrella(escena):
    """Tubo con boca de latón y estrella de cinco puntas en una vara que sube de él. Devuelve la estrella."""
    x, y, z = ESTRELLA
    cyl(escena, (x, y, S + 0.04), 0.23, 0.08, PETROLEO_3, 0.025, n=40)
    cyl(escena, (x, y, (S + 1.86) / 2), 0.075, 1.86 - S, PETROLEO, 0.015, n=32)
    for h in (1.0, 1.84):
        cyl(escena, (x, y, h), 0.1, 0.07, brass(), 0.018, n=32)
    g = group("Estrella", escena, ESTRELLA)
    cyl(g, (0, 0, -0.62), 0.028, 1.0, brass(), 0.006, n=20)
    e = group("Puntas", g)
    cyl(e, Z, 0.2, 0.13, brass(), 0.03, FRONT, n=5)
    for i in range(5):
        a = 72 * i
        cyl(e, (0.27 * sin(deg(a)), 0, 0.27 * cos(deg(a))), 0.145, 0.34, brass(), 0.012, (0, deg(a), 0), n=4, top=0.012)
    for s in (-1, 1):
        cyl(e, (0, s * 0.08, 0), 0.095, 0.03, MENTA, 0.01, FRONT, n=32)
    return g, e


def hacer_contexto(escena):
    """Planta baja a la izquierda, delante del pupitre, y taza sobre la tapa. Devuelve la mata."""
    m = group("Planta", escena, (-2.0, -0.95, S))
    cyl(m, (0, 0, 0.15), 0.16, 0.3, PORCELANA, 0.035, top=0.22)
    ring(m, (0, 0, 0.22), 0.206, 0.018, CELESTE)
    cyl(m, (0, 0, 0.297), 0.19, 0.02, NOGAL, 0.004)
    mata = group("Mata", m, (0, 0, 0.29))
    for i, (giro, incl, alto) in enumerate(((0, 8, 0.52), (70, 30, 0.42), (140, 34, 0.4), (210, 30, 0.42),
                                            (285, 36, 0.4))):
        r = group("Hoja", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.4), 0.014, alto * 0.8, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.12, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_columnas(escena):
    """Tres columnas neutras en `mide`; en `decide`, la del centro es coral y alta, y acaba menta y baja."""
    agita = serie(0.0, [(37, 0.1), (38, 0.0), (39, 0.13), (40, 0.0), (41, 0.07), (42, 0.0)])
    bota = serie(0.0, [(62, 0.11), (63, 0.03), (64, 0.0)])

    def empuje(c, f):
        """El plato sube con la columna que lleva encima; si ella baja, espera."""
        extra = agita(f) + bota(f) if c == 1 else 0.4 * agita(max(1, f - 1))
        return max(0.0, SUBE[c](f) + (extra if f > 34 else -SALEN[c](f)))

    for c, n in enumerate(CUENTAS):
        plato = hacer_columna(escena, c)
        x = COLUMNAS[c]
        graba(plato, "location", lambda f, c=c, x=x: (x, COLUMNA_Y, CUBIERTA + empuje(c, f)))
        final = 4 if c == 1 else n
        juegos = [("neutra", NIEBLA, n, (1, 34), lambda f, c=c: -SALEN[c](f))]
        if c == 1:
            juegos.append(("coral", CORAL, n, (35, 61), lambda f: agita(f) - HUNDE(f)))
            juegos.append(("menta", MENTA, final, (62, 94), lambda f: bota(f) + SUBE[1](f)))
        else:
            juegos.append(("menta", MENTA, final, (35, 94), lambda f, c=c: SUBE[c](f) + 0.4 * agita(max(1, f - 1))))
        for nombre, color, m, tramo, alza in juegos:
            ve = group("Columna " + nombre, escena)
            for j, g in enumerate(hacer_cuentas(ve, m, color)):
                # Las cuentas que aún no han salido esperan dentro del pupitre.
                graba(g, "location", lambda f, c=c, j=j, x=x, alza=alza: (
                    x, COLUMNA_Y, max(CUBIERTA - 0.3, nivel(c, j, alza(f)))))
            visible(ve, tramo)


def anima_reloj(escena):
    reloj, aguja = hacer_reloj(escena)
    graba(aguja, "rotation_euler", lambda f: (0, deg(AGUJA(f)), 0))
    tiembla = serie(0.0, valores_sacude(8, 13, 2.2), valores_sacude(16, 21, 1.8), valores_sacude(53, 58, 2.2),
                    valores_sacude(62, 66, 1.4), valores_sacude(82, 87, 1.6))
    graba(reloj, "rotation_euler", lambda f: (0, deg(tiembla(f)), 0))
    boton = hacer_boton(escena)
    graba(boton, "location", serie(BOTON, [(3, suma(BOTON, (0, 0, -0.045))), (7, BOTON)]))


def anima_estrella(escena, giro):
    g, puntas = hacer_estrella(escena)
    x, y, z = ESTRELLA
    graba(g, "location", serie((x, y, 1.62), valores_gesto(78, 85, (x, y, 1.62), ESTRELLA, 0, 0.09)))
    talla = serie((HIDE,) * 3, valores_gesto(78, 85, (0.2,) * 3, (1.0,) * 3, 0, 0.1))
    graba(g, "scale", talla)
    vuelta = serie((0.0,), valores_gesto(86, 92, (0.0,), (180.0,), 0.12, 0.1))
    graba(puntas, "rotation_euler", lambda f: (0, 0, deg(giro + vuelta(f)[0])))


def build(parent, cfg):
    base(parent, 2.8, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    cyl(escena, (0, 0, S - 0.006), 2.38, 0.012, CREMA, 0.004, n=112)
    cyl(escena, (0.2, -0.5, S - 0.001), 1.72, 0.014, "#d9c7a4", 0.005, n=96)
    ring(escena, (0.2, -0.5, S + 0.005), 1.6, 0.012, PETROLEO_2)
    hacer_pupitre(escena)
    rueda = hacer_rueda(escena)
    anima_columnas(escena)
    anima_reloj(escena)
    palanca = hacer_palanca(escena)
    graba(palanca, "rotation_euler", lambda f: (0, deg(GIRO_PALANCA(f)), 0))
    giro_rueda = serie((0.0,), valores_gesto(8, 13, (0.0,), (15.0,), 0, 0.2), valores_gesto(22, 32, (15.0,),
                                                                                            (75.0,), 0.1, 0.1),
                       valores_gesto(53, 61, (75.0,), (15.0,), 0.1, 0.1), valores_gesto(67, 77, (15.0,),
                                                                                        (195.0,), 0.08, 0.05),
                       valores_gesto(86, 92, (195.0,), (255.0,), 0.1, 0.1))
    graba(rueda, "rotation_euler", lambda f: (0, deg(giro_rueda(f)[0]), 0))
    anima_estrella(escena, giro)
    mata = hacer_contexto(escena)
    mece = serie(0.0, valores_sacude(10, 16, 9), valores_sacude(26, 33, 8), valores_sacude(39, 45, 7),
                 valores_sacude(53, 60, 10),
                 valores_sacude(62, 66, 7), valores_sacude(72, 78, 9), valores_sacude(89, 94, 8))
    graba(mata, "rotation_euler", lambda f: (deg(mece(f) / 2), deg(mece(f)), 0))
    hacer_persona(escena, UNIDAD, MARINO, MARINO, CANO, PIEL, vestir_unidad)
    return dict(ACCIONES)
