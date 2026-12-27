"""A quién se le pide la conexión: el operador pone la línea, pero la solicitud va a la comunidad autónoma.

Un palacete verde salvia con cúpula de cobre, balcón y puerta de dos hojas, sobre losetas crema. Delante, un
mostrador-buzón enorme de latón. A la derecha, la furgoneta azul marino del operador y su técnico, con una bobina de
cable. Al fondo a la izquierda, la centralita con su auricular (el soporte de la red). La técnica del ayuntamiento, de
chaleco ocre, trae un sobre grande. No hay letras ni cifras.

- `duda`: la técnica alarga el sobre al operador; él niega y levanta su bobina; el letrero gira hacia el palacete.
- `pide`: el sobre vuela al buzón; sale una copia cian hacia la centralita, que levanta el auricular; se abre la puerta.
- `pregunta`: se planta una tablilla y caen en ella un carrete, un encaminador y un auricular; la funcionaria asiente.
- `supuesto`: entra una casa de varillas a trazos; se enciende una línea de puntos y su sobre se para ante el buzón.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  duda      1 mira al operador, cruza hacia él y le alarga el sobre                             reposo 10-11
           12 el operador se echa atrás, niega y levanta la bobina por encima del casco         reposo 19-20
           21 el letrero da media vuelta y señala al palacete; la cúpula bota y ella se vuelve  reposo 28-30
  pide     31 toma impulso y lanza el sobre; el buzón lo traga (40) con un bote                 reposo 43-44
           45 sale la copia, vuela a la centralita (50) y el auricular se levanta               reposo 54-55
           56 se abren las dos hojas, la luz sale al suelo y ella levanta los brazos            reposo 61-64
  pregunta 65 la tablilla se levanta del suelo y se planta ante el mostrador                    reposo 72-73
           74 caen el carrete (golpe en 78), el encaminador (80) y el auricular (82)            reposo 84
           85 la funcionaria se inclina y asiente dos veces; las tres piezas botan              reposo 91-94
  supuesto 95 la casa de varillas entra en dos saltos                                           reposo 102-103
          104 los ocho puntos se encienden uno a uno hasta el buzón                             reposo 113
          114 el sobre de varillas recorre la línea y se para ante la ranura, sin entrar        reposo 119-122

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, rims, ring
from maquetas.gestos import cadena, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA, encaminador

CAMERA = (7.0, 1.4, 28, 15)
ACCIONES = dict(duda=[1, 30], pide=[31, 64], pregunta=[65, 94], supuesto=[95, 122])
# Ella a media zancada, la bobina en lo alto, el letrero de punta, el sobre y la copia en lo alto de su arco, los brazos
# en alto, la tablilla pasada de vertical, el auricular al soltarse, la casa en el aire y el sobre de varillas a medias.
EXTREMOS = [5, 17, 24, 36, 47, 59, 71, 78, 98, 116]
LATE_ANCHORS = {"tecnica": 10, "tablilla": 72, "pide": 40, "pregunta": 72, "supuesto": 119}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "buzon": (-0.7256, -0.6035, 0.98),  # el frente del mostrador (siempre)
    "operador": (2.3645, -0.3896, 1.625),  # la cara del operador (1-12 y 31-64; en 13-30, un paso atrás)
    "tecnica": (1.3478, -1.1068, 1.625),  # la cara de la técnica, junto al operador (10-30 y 31-64)
    "soporte": (-2.2846, 0.0694, 1.6),  # el auricular en su horquilla (siempre; en 50-64, levantado)
    "tablilla": (0.0211, -1.0769, 1.68),  # los renglones de la tablilla (72-94)
    "duda": (1.0918, 0.5814, 2.74),  # el letrero, en su poste (1-94)
    "pide": (-0.7449, -0.5258, 1.51),  # la ranura, que traga el sobre (40)
    "pregunta": (0.7366, -1.0531, 0.88),  # la casilla del centro, con el encaminador (desde 80)
    "supuesto": (-0.3595, -0.8317, 1.84),  # la esquina del sobre de varillas, ante la ranura (119-122)
    "foco": (0.0486, 0.2183, 1.55),  # la fachada, sobre la puerta
}

S = 0.36  # suelo: las losetas, sobre la tapa de la peana
FIN = ACCIONES["supuesto"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 14  # giro de la escena en el mundo
GIRO = CAMERA[2] - ESC

SALVIA, SALVIA_2, SALVIA_3 = "#7fa08a", "#5f8270", "#a9c4b1"
VERDE = "#3c5d4b"
COBRE, COBRE_2 = "#c0703f", "#8f4d2a"
LOSETA, JUNTA = "#eee2c8", "#cbb994"
MARFIL = "#f7efdc"
OCRE, OCRE_2 = "#d9a648", "#a97a2a"
MARINO, MARINO_2 = "#2a4a80", "#1c3259"
CASCO = "#f2c230"
CIAN = "#27bfd2"
BURDEOS = "#7d2f3f"
ROBLE, ROBLE_2 = "#c99f68", "#9a7040"
LUZ = "#ffd98a"
VARILLA = "#2b6cb0"  # lo supuesto, a trazos

PALACIO = (0.05, 1.15)  # centro del palacete; la fachada queda 0.5 más cerca de la cámara
PUERTA_Y = PALACIO[1] - 0.5
BUZON = (-0.85, -0.1)
RANURA = (BUZON[0], BUZON[1] - 0.23, S + 1.15)
CENTRAL = (-2.2, 0.72)
LETRERO = (1.2, 0.3)
TABLILLA = (0.46, -1.0)
REPISA, PASO = 0.24, 0.6  # altura de la repisa sobre el pie de la tablilla y distancia entre casillas
T0, T, T2, T3 = (0.84, -1.4), (1.25, -1.4), (1.9, -1.25), (-2.0, -1.2)  # la técnica en cada acción
O, O2 = (2.2, -0.95), (2.4, -0.2)  # el operador
TALLA = 1.15
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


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


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)] y llega parada a cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f <= f1:
                return b if f == f1 else a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return hitos[-1][1]
    return valor


def serie(*trozos):
    """Función de la pose a partir de listas [(pose, valor)] seguidas; entre una y otra, el valor se mantiene."""
    v = dict(p for t in trozos for p in t)
    primera = min(v)

    def valor(f):
        while f not in v and f > primera:
            f -= 1
        return v[max(f, primera)]
    return valor


def bote(a, b, k=0.14):
    """[(pose, escala)]: se aplasta, se estira y se recompone."""
    salida = []
    for f in range(a, b + 1):
        t = (f - a) / (b - a)
        v = 0 if f in (a, b) else k * sin(2 * pi * t) * (1.2 - t)
        salida.append((f, (1 + v / 2, 1 + v / 2, 1 - v)))
    return salida


def rota(p, g):
    """Un punto girado como en Blender: primero en x, después en y y después en z (grados)."""
    y, z = gira(p[1:], g[0])
    z, x = gira((z, p[0]), g[1])
    return (*gira((x, y), g[2]), z)


def desrota(p, g):
    x, y = gira(p[:2], -g[2])
    z, x = gira((p[2], x), -g[1])
    return (x, *gira((y, z), -g[0]))


class Papel:
    """Una persona: dónde está, cómo se inclina y mira, y a dónde van sus manos en cada pose.

    `giro` es (inclinado hacia delante, de lado, rumbo). Las manos van a un punto del cuerpo, medido sin escalar;
    con `agarra` = {lado: (peso, punto)}, van además a un punto de la escena según el peso (0 a 1)."""

    def __init__(self, sitio, giro, sube, cabeza, manos, anda=(), agarra=None, talla=TALLA):
        self.sitio, self.giro, self.sube, self.cabeza = pista(*sitio), pista(*giro), pista(*sube), pista(*cabeza)
        self.manos = {lado: pista(*hitos) for lado, hitos in manos.items()}
        self.anda, self.agarra, self.talla = anda, agarra or {}, talla

    def marcha(self, f):
        """(apertura de piernas en grados, bote)."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 28 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def pie(self, f):
        return (*self.sitio(f), S + self.sube(f) + self.marcha(f)[1])

    def a_la_escena(self, p, f):
        return suma(self.pie(f), rota(tuple(c * self.talla for c in p), self.giro(f)))

    def al_cuerpo(self, p, f):
        d = desrota(tuple(a - b for a, b in zip(p, self.pie(f))), self.giro(f))
        return tuple(c / self.talla for c in d)

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        m = self.manos[lado](f)
        m = (m[0], m[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), m[2])
        if lado in self.agarra:
            peso, punto = self.agarra[lado]
            if peso(f):
                m = mezcla(m, self.al_cuerpo(punto(f), f), peso(f))
        d = tuple(q - h for q, h in zip(m, (lado * HOMBRO[0], *HOMBRO[1:])))
        n = hypot(*d)
        return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0), (1, 1, max(0.7, n / BRAZO))


CAE = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ALTO = {s: (s * 0.46, -0.16, 1.3) for s in (-1, 1)}
DUDA = {s: (s * 0.56, -0.26, 0.92) for s in (-1, 1)}
COGE = {s: (s * 0.07, -0.42, 0.62) for s in (-1, 1)}  # por el borde de abajo del sobre


# El sobre, medido en el cuerpo de ella mientras lo lleva.
EN_MANO = pista((1, (0.0, -0.42, 0.82)), (3, (0.0, -0.36, 0.76)), (8, (0.0, -0.44, 0.84)), (10, (0.0, -0.5, 0.92)),
                (12, (0.0, -0.5, 0.92)), (15, (0.0, -0.46, 0.8)), (22, (0.0, -0.46, 0.8)), (24, (0.0, -0.5, 1.12)),
                (27, (0.0, -0.44, 0.84)), (31, (0.0, -0.44, 0.84)), (33, (0.0, -0.34, 1.16)), (34, (0.0, -0.5, 1.2)))
SUELTA, TRAGA = 34, 40


def _mano_sobre(lado):
    def punto(f):
        x, y, z = EN_MANO(min(f, SUELTA))
        return TECNICA.a_la_escena((x + lado * 0.07, y, z - 0.19), min(f, SUELTA))
    return punto


SUJETA = pista((1, 1.0), (SUELTA, 1.0), (SUELTA + 3, 0.0))
TECNICA = Papel(
    sitio=((1, (-0.15, -1.6)), (3, (-0.21, -1.6)), (9, T0), (30, T0), (31, T), (64, T), (65, T2), (94, T2), (95, T3),
           (122, T3)),
    giro=((1, (0, 0, 20)), (3, (-3, 0, 70)), (5, (6, 0, 104)), (10, (9, 0, 104)), (12, (9, 0, 104)),
          (15, (-6, 0, 104)), (21, (-6, 0, 104)), (23, (0, 0, 104)), (27, (7, 0, 246)), (30, (7, 0, 246)),
          (31, (0, 0, 246)), (33, (-12, 0, 240)), (35, (14, 0, 248)), (38, (0, 0, 240)), (45, (0, 0, 240)),
          (49, (0, 0, 246)), (55, (0, 0, 246)), (59, (-4, 0, 330)), (64, (-4, 0, 330)),
          (65, (0, 0, 300)), (73, (0, 0, 300)), (85, (0, 0, 300)), (89, (0, -7, 330)), (94, (0, -7, 330)),
          (95, (0, 0, 60)), (103, (0, 0, 66)), (113, (0, 0, 96)), (115, (0, 0, 96)), (119, (-6, 0, 40)),
          (122, (-6, 0, 40))),
    sube=((1, 0.0), (55, 0.0), (57, -0.02), (59, 0.12), (61, 0.0), (77, 0.0), (79, 0.06), (81, 0.0), (85, 0.0),
          (87, -0.02), (89, 0.13), (91, 0.0), (95, 0.0), (104, 0.0), (106, 0.07), (108, 0.0), (117, 0.0), (119, 0.05),
          (120, 0.0)),
    cabeza=((1, (12, 0, 0)), (3, (0, 0, 30)), (9, (-4, 0, 0)), (12, (-4, 0, 0)), (15, (-10, 8, 0)), (20, (-10, 8, 0)),
            (23, (-20, 0, 30)), (27, (-12, 0, -14)), (31, (-12, 0, -14)), (40, (4, 0, -14)), (45, (0, 0, 10)),
            (50, (-6, 0, 20)), (56, (-4, 0, 0)), (59, (-12, 8, 20)), (64, (-12, 8, 20)), (65, (16, 0, 0)),
            (71, (-6, 0, 0)), (74, (-22, 0, 0)), (82, (6, 0, 0)), (86, (-14, 0, -10)), (91, (-8, -8, 10)),
            (94, (-8, -8, 10)), (95, (0, 0, 20)), (103, (6, 0, 0)), (119, (-6, 12, 0)), (122, (-6, 12, 0))),
    manos={s: ((1, COGE[s]), (SUELTA, COGE[s]), (37, (s * 0.3, -0.36, 0.95)), (42, CAE[s]), (55, CAE[s]), (59, ALTO[s]),
               (64, ALTO[s]), (65, CAE[s]), (71, CAE[s]), (74, (s * 0.3, -0.36, 0.86)), (82, (s * 0.3, -0.36, 0.86)),
               (85, CAE[s]), (89, ALTO[s]), (94, ALTO[s]), (95, CAE[s]), (115, CAE[s]), (119, DUDA[s]), (122, DUDA[s]))
           for s in (-1, 1)},
    anda=((3, 9),),
    agarra={s: (SUJETA, _mano_sobre(s)) for s in (-1, 1)},
)

# La bobina, medida en el cuerpo del operador.
BOBINA = pista((1, (0.17, -0.38, 0.64)), (14, (0.2, -0.38, 0.56)), (17, (0.0, -0.16, 1.72)), (19, (0.0, -0.16, 1.64)),
               (30, (0.0, -0.16, 1.64)), (31, (0.2, -0.38, 0.64)), (94, (0.2, -0.38, 0.64)))
OPERADOR = Papel(
    sitio=((1, O), (12, O), (15, (2.28, -0.84)), (30, (2.28, -0.84)), (31, O), (64, O), (65, O2), (94, O2)),
    giro=((1, (0, 0, 0)), (3, (0, 0, 350)), (10, (0, 0, 344)), (12, (0, 0, 344)), (14, (-8, 0, 356)),
          (16, (-4, 0, 298)), (18, (-2, 0, 344)), (19, (0, 0, 332)), (24, (0, 0, 332)), (27, (0, -7, 332)),
          (30, (0, -7, 332)), (31, (0, 0, 350)), (36, (0, 0, 350)), (40, (0, 0, 326)), (58, (0, 0, 326)),
          (62, (0, 0, 350)), (64, (0, 0, 350)), (65, (0, 0, 350)), (94, (0, 0, 350))),
    sube=((1, 0.0), (12, 0.0), (14, -0.02), (17, 0.1), (19, 0.0), (30, 0.0), (64, 0.0), (65, 0.0), (94, 0.0)),
    cabeza=((1, (0, 0, 0)), (6, (4, 0, -40)), (12, (4, 0, -40)), (14, (0, 0, 34)), (16, (0, 0, -34)), (18, (0, 0, 24)),
            (20, (-6, 0, 0)), (25, (-14, 0, -20)), (30, (-14, 0, -20)), (31, (0, 0, 0)), (37, (0, 0, -26)),
            (64, (0, 0, -26)), (65, (4, 0, 0)), (94, (4, 0, 0))),
    manos={s: ((1, CAE[s]), (94, CAE[s])) for s in (-1, 1)},
    agarra={s: (lambda f: 1.0, lambda f, s=s: OPERADOR.a_la_escena(suma(BOBINA(f), (s * 0.2, 0.0, -0.17)), f))
            for s in (-1, 1)},
)

ASIENTE = ((85, (0, 0, 14)), (87, (26, 0, 14)), (88, (-4, 0, 14)), (90, (22, 0, 14)), (91, (0, 0, 14)))
FUNCIONARIA = Papel(
    sitio=((1, (PALACIO[0], PUERTA_Y - 0.14)), (122, (PALACIO[0], PUERTA_Y - 0.14))),
    giro=((1, (0, 0, 30)), (10, (0, 0, 40)), (22, (0, 0, 40)), (27, (10, 0, 20)), (30, (10, 0, 20)), (31, (0, 0, 14)),
          (36, (0, 0, -20)), (41, (14, 0, -44)), (45, (14, 0, -44)), (50, (0, 0, -50)), (56, (0, 0, -20)),
          (60, (6, 0, 24)), (64, (6, 0, 24)), (65, (0, 0, 14)), *ASIENTE, (94, (0, 0, 14)), (95, (0, 0, 30)),
          (102, (8, 0, 50)), (113, (8, 0, -30)), (122, (8, 0, -30))),
    sube=((1, 0.96), (84, 0.96), (87, 1.0), (91, 0.96), (122, 0.96)),
    cabeza=((1, (6, 0, 0)), (84, (6, 0, 0)), (87, (20, 0, 0)), (88, (-8, 0, 0)), (90, (18, 0, 0)), (91, (0, 0, 0)),
            (94, (0, 0, 0)), (95, (8, 0, 0)), (122, (8, 0, 0))),
    manos={s: ((1, (s * 0.3, -0.22, 0.72)), (84, (s * 0.3, -0.22, 0.72)), (87, (s * 0.44, -0.3, 0.98)),
               (91, (s * 0.44, -0.28, 0.9)), (94, (s * 0.44, -0.28, 0.9)), (95, (s * 0.3, -0.22, 0.72)),
               (122, (s * 0.3, -0.22, 0.72))) for s in (-1, 1)},
    talla=0.98,
)

BOCA = (RANURA[0], RANURA[1] - 0.26, RANURA[2])  # el sobre, tumbado, ante la ranura
SOBRE = serie([(f, TECNICA.a_la_escena(EN_MANO(f), f)) for f in range(1, SUELTA)],
              valores_lanza(SUELTA, 38, TECNICA.a_la_escena(EN_MANO(SUELTA), SUELTA), BOCA, 0.75),
              [(39, suma(BOCA, (0, 0.24, 0))), (TRAGA, suma(BOCA, (0, 0.52, 0)))])

# La copia sale por arriba del buzón y acaba de pie en la repisa de la centralita.
ASOMA = (BUZON[0], BUZON[1] + 0.02, S + 2.02)
EN_CENTRAL = (*suma(CENTRAL, gira((0, -0.36), GIRO)), S + 0.37 + 0.3)
COPIA = serie(valores_gesto(44, 47, suma(ASOMA, (0, 0, -0.72)), ASOMA, 0, 0),
              valores_lanza(47, 51, ASOMA, EN_CENTRAL, 0.5))

# La línea de puntos va del umbral de la casa de varillas al buzón.
CASA_0, CASA_1 = (2.21, -0.72), (1.6, -0.85)
CAMINO = [(1.0, -1.42), (0.7, -1.6), (0.38, -1.68), (0.05, -1.68), (-0.27, -1.58), (-0.55, -1.4), (-0.75, -1.14),
          (-0.85, -0.84)]
ENCIENDE = cadena(len(CAMINO), 104, 1)
ANTE_BUZON = (-0.85, -0.72, S + 1.2)


def sobre_varillas(f):
    """Sentado en la casa; recorre la línea a saltos, casi toca el buzón y se queda un palmo antes."""
    casa = (*CASA(f), S + 0.62 + SALTO_CASA(f))
    if f <= 114:
        return casa
    hitos = [casa[:2], *CAMINO[1:7], (-0.85, -0.6)]
    if f <= 118:
        u = (f - 114) / 4 * (len(hitos) - 1)
        i = min(int(u), len(hitos) - 2)
        x, y = mezcla(hitos[i], hitos[i + 1], u - i)
        return x, y, mezcla(casa[2], ANTE_BUZON[2], (f - 114) / 4) + 0.16 * abs(sin(pi * (f - 114) / 2))
    return mezcla((-0.85, -0.6, ANTE_BUZON[2]), ANTE_BUZON, min(1, (f - 118) / 1))


CASA = serie(valores_gesto(95, 98, CASA_0, suma(CASA_0, (-0.32, -0.06)), 0, 0),
             valores_gesto(98, 101, suma(CASA_0, (-0.32, -0.06)), CASA_1, 0, 0))
SALTO_CASA = serie([(95, 0.0), (96, 0.2), (97, 0.2), (98, 0.0), (99, 0.24), (100, 0.2), (101, 0.0)],
                   [(106, 0.0), (107, 0.12), (108, 0.0)], [(110, 0.0), (111, 0.12), (112, 0.0)],
                   [(118, 0.0), (119, 0.1), (120, 0.0)])


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        buzon=(BUZON[0], BUZON[1] - 0.31, S + 0.62),
        operador=(*O, S + 1.1 * TALLA),
        tecnica=(1.04, -1.4, S + 1.1 * TALLA),
        soporte=(CENTRAL[0], CENTRAL[1] - 0.1, S + 1.24),
        tablilla=(TABLILLA[0] - 0.7, TABLILLA[1] - 0.05, S + 1.32),
        duda=(LETRERO[0], LETRERO[1], 2.74),
        pide=RANURA,
        pregunta=(TABLILLA[0], TABLILLA[1] - 0.2, S + REPISA + 0.28),
        supuesto=suma(ANTE_BUZON, (0.3, 0, 0.28)),
        foco=(0.1, 0.2, 1.55),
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


def graba_giro(ob, valor):
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    cyl(escena, (0, 0, S - 0.006), 2.64, 0.012, LOSETA, 0.004, n=112)
    for i in range(-4, 5):
        largo = 2 * (2.6 ** 2 - (i * 0.58) ** 2) ** 0.5
        box(escena, (0, i * 0.58, S + 0.001), (largo, 0.018, 0.004), JUNTA, 0.001)
        box(escena, (i * 0.58, 0, S + 0.001), (0.018, largo, 0.004), JUNTA, 0.001)


def ventana(par, x, z):
    box(par, (x, -0.505, z), (0.42, 0.04, 0.6), MARFIL, 0.012)
    box(par, (x, -0.525, z), (0.3, 0.03, 0.48), CELESTE, 0.008)
    box(par, (x, -0.54, z), (0.03, 0.02, 0.48), MARFIL, 0.004)
    box(par, (x, -0.55, z - 0.32), (0.5, 0.12, 0.05), SALVIA_3, 0.012)


def hacer_palacete(escena):
    """El palacete de la comunidad. Devuelve las dos hojas de la puerta, la alfombra de luz y la cúpula."""
    g = group("Palacete", escena, (*PALACIO, S))
    box(g, (0, 0, 0.07), (2.34, 1.12, 0.14), SALVIA_2, 0.03)
    box(g, (0, 0, 1.18), (2.2, 1.0, 2.1), SALVIA, 0.04)
    box(g, (0, -0.02, 1.32), (2.26, 1.04, 0.06), SALVIA_3, 0.018)
    for s in (-1, 1):
        for i in range(4):
            box(g, (s * 1.06, -0.49, 0.28 + i * 0.52), (0.2 if i % 2 else 0.28, 0.08, 0.24), SALVIA_3, 0.02)
        ventana(g, s * 0.68, 0.78)
        ventana(g, s * 0.76, 1.8)
        ball(g, (s * 1.06, -0.46, 2.44), 0.075, brass())
    box(g, (0, 0, 2.26), (2.38, 1.16, 0.09), SALVIA_3, 0.025)
    box(g, (0, 0, 2.33), (2.24, 1.04, 0.06), SALVIA_2, 0.018)
    cupula = group("Cúpula", g, (0, 0, 2.36))
    cyl(cupula, (0, 0, 0.06), 0.62, 0.12, SALVIA_3, 0.02, n=64)
    ball(cupula, (0, 0, 0.12), (0.58, 0.58, 0.44), COBRE, n=48)
    for i in range(4):
        a = group("Nervio", cupula, (0, 0, 0.12), (0, 0, pi * (i + 0.5) / 4), (1, 1, 0.76))
        ring(a, Z, 0.585, 0.017, COBRE_2, a0=0, a1=pi, rot=FRONT)
    cyl(cupula, (0, 0, 0.6), 0.1, 0.14, MARFIL, 0.02, n=32)
    ball(cupula, (0, 0, 0.7), 0.07, brass())
    # Puerta: el zaguán encendido queda detrás de las hojas y solo se ve al abrirlas.
    box(g, (0, -0.505, 0.55), (0.68, 0.02, 0.84), lit(LUZ, 1.2), 0.004)
    cyl(g, (0, -0.51, 0.96), 0.35, 0.05, MARFIL, 0.01, FRONT, n=48)
    for a in (35, 90, 145):
        box(g, (0.18 * cos(deg(a)), -0.545, 0.98 + 0.18 * sin(deg(a))), (0.26, 0.02, 0.025), VERDE, 0.004,
            (0, -deg(a), 0))
    ring(g, (0, -0.52, 0.96), 0.38, 0.045, SALVIA_3, a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        box(g, (s * 0.38, -0.53, 0.55), (0.09, 0.09, 0.84), SALVIA_3, 0.018)
    box(g, (0, -0.7, 0.045), (1.05, 0.42, 0.09), MARFIL, 0.018)
    box(g, (0, -0.62, 0.11), (0.9, 0.24, 0.06), LOSETA, 0.014)
    hojas = []
    for s in (-1, 1):
        h = group("Hoja", g, (s * 0.33, -0.545, 0.14))
        box(h, (-s * 0.165, 0, 0.41), (0.32, 0.045, 0.8), VERDE, 0.012)
        for z in (0.22, 0.58):
            box(h, (-s * 0.165, -0.026, z), (0.2, 0.014, 0.26), SALVIA_2, 0.006)
        ball(h, (-s * 0.28, -0.05, 0.4), 0.032, brass(), n=16)
        hojas.append(h)
    # Balcón con su ventana, donde se asoma la funcionaria.
    box(g, (0, -0.51, 1.82), (0.76, 0.05, 0.82), MARFIL, 0.014)
    box(g, (0, -0.53, 1.82), (0.6, 0.03, 0.72), PANTALLA, 0.008)
    box(g, (0, -0.72, 1.37), (1.12, 0.44, 0.08), MARFIL, 0.02)
    for i in range(6):
        cyl(g, (-0.5 + i * 0.2, -0.89, 1.54), 0.03, 0.28, MARFIL, 0.008, n=16)
    box(g, (0, -0.89, 1.7), (1.12, 0.08, 0.055), SALVIA_3, 0.014)
    luz = group("Alfombra de luz", escena, (PALACIO[0], PUERTA_Y - 0.42, S + 0.008))
    box(luz, (0, -0.62, 0), (0.74, 1.24, 0.012), lit(LUZ, 0.9), 0.004)
    return hojas, luz, cupula


def hacer_buzon(escena):
    """Mostrador-buzón de latón. Devuelve su grupo (bota desde la base) y la trampilla de la ranura."""
    g = group("Buzón", escena, (*BUZON, S))
    box(g, (0, 0, 0.05), (1.0, 0.66, 0.1), CARA, 0.02)
    box(g, (0, 0, 0.5), (0.94, 0.58, 0.82), brass(), 0.04)
    for s in (-1, 1):
        box(g, (s * 0.22, -0.295, 0.5), (0.36, 0.02, 0.6), brass(OCRE_2), 0.008)
        box(g, (s * 0.22, -0.308, 0.5), (0.27, 0.016, 0.5), brass(), 0.006)
    box(g, (0, -0.05, 0.93), (1.06, 0.74, 0.06), MARFIL, 0.02)
    box(g, (0, 0.03, 1.1), (0.94, 0.46, 0.3), brass(), 0.02)
    cyl(g, (0, 0.03, 1.22), 0.47, 0.46, brass(), 0.025, FRONT, n=64)
    ring(g, (0, -0.2, 1.22), 0.43, 0.02, brass(rims), a0=0, a1=pi, rot=FRONT)
    box(g, (0, -0.2, 1.15), (0.86, 0.03, 0.22), brass(OCRE_2), 0.01)
    box(g, (0, -0.212, 1.15), (0.78, 0.02, 0.14), ink, 0.004)
    # Sobre en relieve, encima de la ranura.
    box(g, (0, -0.205, 1.46), (0.34, 0.03, 0.2), MARFIL, 0.008)
    line(g, [(-0.15, -0.225, 1.54), (0, -0.225, 1.44), (0.15, -0.225, 1.54)], 0.012, OCRE_2)
    # Timbre sobre el mostrador.
    cyl(g, (0.43, -0.3, 0.98), 0.075, 0.03, CARA, 0.008, n=24)
    ball(g, (0.43, -0.3, 0.995), (0.065, 0.065, 0.055), brass(rims), n=20)
    t = group("Trampilla", g, (0, -0.225, 1.235))
    box(t, (0, -0.01, -0.085), (0.8, 0.02, 0.16), brass(rims), 0.006)
    box(t, (0, -0.028, -0.13), (0.26, 0.02, 0.03), brass(), 0.006)
    return g, t


def auricular(par, pos, color, largo=0.78, rot=Z):
    """Auricular con el origen en el centro del mango y las dos campanas hacia -z."""
    a = group("Auricular", par, pos, rot, largo / 0.78)
    box(a, (0, 0, 0.06), (0.62, 0.13, 0.09), color, 0.035)
    for s in (-1, 1):
        cyl(a, (s * 0.31, 0, 0.0), 0.125, 0.13, color, 0.03, n=32)
        cyl(a, (s * 0.31, 0, -0.065), 0.09, 0.03, brass(), 0.008, n=28)
    return a


def hacer_centralita(escena):
    """Centralita con clavijero y repisa. Devuelve su grupo y el auricular, que sube con su varilla."""
    g = group("Centralita", escena, (*CENTRAL, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.05), (0.9, 0.6, 0.1), CARA, 0.02)
    box(g, (0, 0, 0.53), (0.84, 0.54, 0.9), PORCELANA, 0.045)
    box(g, (0, -0.272, 0.68), (0.72, 0.02, 0.48), CARA, 0.012)
    for i in range(8):
        cyl(g, (-0.27 + (i % 4) * 0.18, -0.286, 0.8 - (i // 4) * 0.2), 0.045, 0.03, brass(), 0.008, FRONT, n=20)
    line(g, [(-0.27, -0.3, 0.8), (-0.2, -0.4, 0.66), (-0.09, -0.3, 0.6)], 0.018, BURDEOS, soft=True)
    line(g, [(0.27, -0.3, 0.6), (0.2, -0.42, 0.62), (0.09, -0.3, 0.8)], 0.018, OCRE, soft=True)
    box(g, (0, -0.35, 0.34), (0.66, 0.2, 0.05), CELESTE, 0.016)
    box(g, (0, 0, 1.0), (0.9, 0.6, 0.06), CELESTE, 0.02)
    for s in (-1, 1):
        box(g, (s * 0.16, 0, 1.08), (0.08, 0.22, 0.14), PORCELANA, 0.02)
    a = auricular(g, (0, 0, 1.16), BURDEOS, 0.86)
    cyl(a, (0, 0, -0.34), 0.028, 0.72, brass(rims), 0.006, n=16)
    return g, a


def hacer_furgoneta(escena):
    """La furgoneta del operador, de lado, con escalera en el techo."""
    ve = group("Furgoneta", escena, (2.03, 0.95, S))
    g = group("Carrocería", ve)
    box(g, (0.2, 0, 0.54), (0.88, 0.6, 0.72), MARINO, 0.06)
    box(g, (-0.4, 0, 0.42), (0.46, 0.58, 0.48), MARINO, 0.06)
    box(g, (-0.3, 0, 0.7), (0.34, 0.54, 0.34), MARINO, 0.05, (0, deg(-24), 0))
    box(g, (-0.3, -0.275, 0.68), (0.24, 0.03, 0.22), CELESTE, 0.02)
    box(g, (0.2, -0.305, 0.46), (0.86, 0.02, 0.07), CASCO, 0.006)
    box(g, (0.32, -0.303, 0.62), (0.018, 0.02, 0.5), MARINO_2, 0.004)
    box(g, (0.22, -0.312, 0.62), (0.1, 0.02, 0.03), brass(rims), 0.006)
    box(g, (0, 0, 0.18), (1.3, 0.54, 0.1), ink, 0.03)
    cyl(g, (-0.64, -0.18, 0.4), 0.05, 0.03, lit(LUZ, 0.8), 0.008, (0, pi / 2, 0), n=20)
    for x in (-0.36, 0.38):
        cyl(ve, (x, 0, 0.16), 0.16, 0.66, ink, 0.03, FRONT, n=36)
        cyl(ve, (x, -0.332, 0.16), 0.075, 0.02, brass(rims), 0.006, FRONT, n=24)
    for y in (-0.15, 0.15):
        line(g, [(-0.2, y, 0.96), (0.62, y, 0.96)], 0.022, brass(rims))
    for i in range(3):
        line(g, [(-0.06 + i * 0.27, -0.15, 0.96), (-0.06 + i * 0.27, 0.15, 0.96)], 0.016, brass(rims))
    return ve, g


def hacer_letrero(escena):
    """Poste con una flecha gigante de marfil y canto de latón, que apunta hacia +x. Devuelve el grupo y la flecha."""
    ve = group("Letrero", escena, (*LETRERO, S))
    cyl(ve, (0, 0, 0.03), 0.2, 0.06, CARA, 0.015, n=36)
    cyl(ve, (0, 0, 1.2), 0.045, 2.36, brass(rims), 0.01, n=20)
    f = group("Flecha", ve, (0, 0, 2.38))
    cyl(f, (0, 0, 0), 0.085, 0.4, brass(), 0.012, n=24)
    for ancho, y, color in ((0.0, 0.0, brass()), (-0.035, 0.0, MARFIL)):
        fondo = 0.08 if ancho == 0 else 0.11
        box(f, (-0.17, y, 0), (0.86 + 2 * ancho, fondo, 0.26 + 2 * ancho), color, 0.02)
        cyl(f, (0.36, y, 0), 0.31 + 1.6 * ancho, fondo, color, 0.012, FRONT, n=3)
    for x in (-0.48, -0.08):
        for s in (-1, 1):
            ball(f, (x, s * 0.058, 0), 0.028, COBRE_2, n=12)
    return ve, f


def bobina(par, pos, r=0.3, color=CASCO):
    """Bobina de cable vista de frente: dos tapas de madera y el cable enrollado."""
    b = group("Bobina", par, pos)
    k = r / 0.3
    for y in (-0.13, 0.13):
        cyl(b, (0, y * k, 0), r, 0.05 * k, ROBLE, 0.012, FRONT, n=48)
    cyl(b, Z, r * 0.8, 0.22 * k, color, 0.02, FRONT, n=48)
    cyl(b, (0, -0.16 * k, 0), r * 0.3, 0.03 * k, ROBLE_2, 0.006, FRONT, n=28)
    cyl(b, (0, -0.178 * k, 0), r * 0.15, 0.02 * k, ink, 0.004, FRONT, n=20)
    ring(b, (0, -0.158 * k, 0), r * 0.84, 0.014 * k, ROBLE_2, rot=FRONT)
    return b


def hacer_sobre(par):
    """Sobre ocre de cara a -y, con solapa y lacre."""
    box(par, Z, (0.74, 0.045, 0.48), OCRE, 0.014)
    line(par, [(-0.34, -0.028, 0.21), (0, -0.032, -0.03), (0.34, -0.028, 0.21)], 0.016, OCRE_2)
    cyl(par, (0, -0.035, 0.0), 0.075, 0.03, BURDEOS, 0.01, FRONT, n=28)


def hacer_copia(par):
    """La copia: hoja cian con tres renglones y una esquina marfil."""
    box(par, Z, (0.48, 0.04, 0.6), lit(CIAN, 0.5), 0.014)
    for i, w in enumerate((0.34, 0.34, 0.22)):
        box(par, (-(0.34 - w) / 2, -0.026, 0.02 - i * 0.12), (w, 0.014, 0.045), MARFIL, 0.005)
    box(par, (-0.09, -0.026, 0.18), (0.16, 0.014, 0.12), OCRE, 0.005)


def hacer_tablilla(escena):
    """Tablilla con pinza, renglones y tres casillas con repisa. Gira por el pie."""
    ve = group("Tablilla", escena)
    g = group("Tablero", ve, (*TABLILLA, S + 0.02))
    box(g, (0, 0, 0.77), (1.94, 0.08, 1.5), ROBLE, 0.035)
    box(g, (0, -0.045, 0.74), (1.8, 0.02, 1.32), MARFIL, 0.008)
    box(g, (0, -0.07, 1.47), (0.6, 0.08, 0.13), brass(), 0.025)
    cyl(g, (0, -0.07, 1.56), 0.07, 0.09, brass(rims), 0.012, FRONT, n=28)
    for z, w in ((1.3, 1.2), (1.14, 0.86)):
        box(g, (-0.82 + w / 2, -0.06, z), (w, 0.014, 0.05), CELESTE, 0.005)
    for x in (-PASO, 0.0, PASO):
        box(g, (x, -0.058, 0.6), (0.56, 0.02, 0.76), CARA, 0.012)
        box(g, (x, -0.068, 0.6), (0.5, 0.02, 0.7), NIEBLA, 0.008)
    box(g, (0, -0.23, REPISA - 0.03), (1.86, 0.4, 0.06), ROBLE_2, 0.016)
    for x in (-0.6, 0.6):
        box(g, (x, -0.15, 0.0), (0.24, 0.38, 0.05), ROBLE_2, 0.014)
    return ve, g


def hacer_casa(par):
    """Casa de varillas a trazos, con el origen en el centro de su base."""
    w, d, h, t = 0.55, 0.3, 0.92, 1.42
    aristas = []
    for y in (-d, d):
        aristas += [((-w, y, 0.03), (-w, y, h)), ((w, y, 0.03), (w, y, h)), ((-w, y, h), (0, y, t)),
                    ((w, y, h), (0, y, t)), ((-w, y, 0.03), (w, y, 0.03))]
    aristas += [((x, -d, z), (x, d, z)) for x, z in ((-w, h), (w, h), (0, t))]
    for a, b in aristas:
        for i in range(2):
            tramo = [mezcla(a, b, (i + 0.14) / 2), mezcla(a, b, (i + 0.82) / 2)]
            line(par, tramo, 0.044 if a[1] < 0 else 0.032, VARILLA)
    for a, b in (((-0.14, -d, 0.03), (-0.14, -d, 0.46)), ((0.14, -d, 0.03), (0.14, -d, 0.46)),
                 ((-0.12, -d, 0.5), (0.12, -d, 0.5))):
        line(par, [mezcla(a, b, 0.1), mezcla(a, b, 0.9)], 0.034, VARILLA)


def hacer_sobre_varillas(par):
    a, b = 0.42, 0.28
    esquinas = [(-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b)]
    for p, q in zip(esquinas, esquinas[1:] + esquinas[:1]):
        for i in range(2):
            line(par, [mezcla(p, q, (i + 0.1) / 2), mezcla(p, q, (i + 0.85) / 2)], 0.042, VARILLA)
    for s in (-1, 1):
        line(par, [(s * a * 0.86, 0, b * 0.8), (s * 0.05, 0, -0.03)], 0.036, VARILLA)


def persona(escena, nombre, papel, torso, manga, pelo, piel, extra, piernas=True):
    """Persona articulada que sigue su papel. Devuelve el soporte, para esconderla."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, papel.talla)
    for s in (-1, 1):
        if piernas:
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.22), 0.085, 0.46, torso if torso == MARINO else CARA, 0.04, top=0.095, n=28)
            box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * papel.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072, n=24)
        ball(b, (0, 0, -BRAZO), 0.072, piel)
        graba(b, "rotation_euler", lambda f, s=s: papel.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: papel.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel, n=24)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, -0.045, 0.29), (0.19, 0.15, 0.09), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    extra(c, n)
    graba(raiz, "location", papel.pie)
    graba_giro(c, papel.giro)
    graba_giro(n, papel.cabeza)
    return ve


def aire_tecnica(c, n):
    """Moño, cuello de la camisa y cremallera del chaleco."""
    ball(n, (0, 0.16, 0.36), 0.105, "#5a3425", n=20)
    ring(n, (0, 0.13, 0.31), 0.075, 0.02, OCRE, rot=(deg(-35), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.36), MARFIL, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.11, -0.2, 0.58), (0.1, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(24 * s)))


def aire_operador(c, n):
    """Casco amarillo, tirantes del mono y cinturón."""
    ball(n, (0, 0.01, 0.25), (0.25, 0.25, 0.195), CASCO, n=28)
    cyl(n, (0, -0.02, 0.225), 0.265, 0.03, CASCO, 0.01, n=36)
    box(n, (0, 0.01, 0.435), (0.05, 0.3, 0.04), CASCO, 0.014)
    for s in (-1, 1):
        box(c, (s * 0.1, -0.2, 0.76), (0.05, 0.03, 0.26), CASCO, 0.008, (deg(6), 0, 0))
    cyl(c, (0, 0, 0.48), 0.225, 0.05, ink, 0.012)
    box(c, (0, -0.222, 0.48), (0.07, 0.02, 0.05), brass(), 0.008)


def aire_funcionaria(c, n):
    """Media melena y pañuelo."""
    ball(n, (0, 0.07, 0.1), (0.225, 0.16, 0.2), "#4a4a55", n=24)
    ring(c, (0, 0, 0.9), 0.105, 0.032, MARFIL)
    ball(c, (0.05, -0.19, 0.84), (0.05, 0.03, 0.06), OCRE, n=14)


# Montaje ---------------------------------------------------------------------------------------------


def anima_palacete(escena):
    hojas, luz, cupula = hacer_palacete(escena)
    for s, h in zip((-1, 1), hojas):
        abre = serie([(1, Z)], valores_gesto(56, 61, Z, (0, 0, s * 116.0), 0, 0.06), [(65, Z)])
        graba_giro(h, abre)
    crece = serie([(1, (1, 1, 1))], valores_gesto(58, 61, (1, 0.05, 1), (1, 1, 1), 0, 0))
    graba(luz, "scale", lambda f: crece(f) if 58 <= f <= 64 else (HIDE,) * 3)
    graba(cupula, "scale", serie([(1, (1, 1, 1))], bote(24, 28, 0.13), bote(58, 62, 0.13), bote(86, 90, 0.08)))


def anima_buzon(escena):
    g, trampilla = hacer_buzon(escena)
    graba(g, "scale", serie([(1, (1, 1, 1))], bote(40, 44, 0.2), bote(118, 122, 0.08)))
    graba_giro(trampilla, serie([(1, Z)], valores_gesto(35, 37, Z, (-100.0, 0, 0), 0, 0),
                                valores_gesto(40, 43, (-100.0, 0, 0), Z, 0, 0.1)))


def anima_papeles(escena, giro):
    """El sobre, que ella lanza al buzón, y la copia que va a la centralita."""
    ve = group("Sobre a la vista", escena)
    g = group("Sobre", ve)
    hacer_sobre(g)
    graba(g, "location", SOBRE)
    graba_giro(g, pista((1, (0, 0, giro)), (SUELTA, (0, 0, giro)), (38, (90, 0, 0)), (FIN, (90, 0, 0))))
    visible(ve, (1, TRAGA))
    ve = group("Copia a la vista", escena)
    g = group("Copia", ve)
    hacer_copia(g)
    graba(g, "location", COPIA)
    graba_giro(g, pista((1, (0, 0, 0)), (46, (0, 0, 0)), (47, (0, 0, 0)), (49, (0, 24, giro)), (51, (-8, 0, giro)),
                        (FIN, (-8, 0, giro))))
    visible(ve, (44, 64))


def anima_centralita(escena):
    g, a = hacer_centralita(escena)
    bajo, alto = (0, 0, 1.16), (0, 0, 1.72)
    graba(a, "location", serie([(1, bajo)], valores_gesto(50, 54, bajo, alto, 0, 0.12), [(65, bajo)]))
    graba_giro(a, serie([(1, Z)], valores_gesto(50, 54, Z, (0, -20.0, 0), 0, 0.2), [(65, Z)]))
    graba(g, "scale", serie([(1, (1, 1, 1))], bote(50, 54, 0.1)))


def anima_operador(escena, giro):
    ve, carroceria = hacer_furgoneta(escena)
    visible(ve, (1, 94))
    graba_giro(carroceria, serie([(1, Z)], valores_sacude(14, 19, (0, 3.0, 0)), valores_sacude(80, 84, (0, 2.0, 0))))
    ve = persona(escena, "Operador", OPERADOR, MARINO, MARINO, "#332435", "#be7556", aire_operador)
    visible(ve, (1, 94))
    b = bobina(ve, Z)
    graba(b, "location", lambda f: OPERADOR.a_la_escena(BOBINA(f), f))
    graba_giro(b, pista((1, (0, 0, giro)), (14, (0, 0, giro)), (17, (0, 150, giro)), (19, (0, 180, giro)),
                        (30, (0, 180, giro)), (31, (0, 0, giro)), (94, (0, 0, giro))))


def anima_letrero(escena):
    """Gira por delante, de punta a la cámara, para no rozar la fachada."""
    ve, f = hacer_letrero(escena)
    visible(ve, (1, 94))
    graba_giro(f, serie([(1, Z)], valores_gesto(21, 27, Z, (0, 0, -180.0), 0.07, 0.08), [(31, (0, 0, -180.0))]))


def anima_tablilla(escena):
    ve, g = hacer_tablilla(escena)
    visible(ve, (65, 94))
    recta = (-6.0, 0, 0)
    golpes = cadena(3, 78, 2)
    graba_giro(g, serie([(1, (-80.0, 0, 0))], valores_gesto(66, 72, (-80.0, 0, 0), recta, 0.04, 0.12),
                        *([(f, (-9.0, 0, 0)), (f + 1, recta)] for f in golpes)))
    piezas = []
    for i, nombre in enumerate(("Carrete", "Encaminador", "Teléfono")):
        p = group(nombre, ve)
        if i == 0:
            bobina(p, (0, 0, 0.27), 0.27)
        elif i == 1:
            encaminador(p, Z, 0, 0.42)
            for s in (-1, 1):
                cyl(p, (s * 0.16, 0.12, 0.38), 0.026, 0.34, CARA, 0.006, (0, deg(s * 12), 0), n=14)
        else:
            auricular(p, (0.03, 0.0, 0.33), BURDEOS, 0.6, (pi / 2, pi / 2, 0))
        piezas.append(p)
    # Las casillas, en la escena: la tablilla ya está recta cuando caen.
    for i, p in enumerate(piezas):
        a = 74 + 2 * i
        y, z = gira((-0.25, REPISA), recta[0])
        casilla = (TABLILLA[0] + (i - 1) * PASO, TABLILLA[1] + y, S + 0.02 + z)
        sitios, formas = valores_cae(a, a + 6, (*casilla[:2], 2.75), casilla)
        salto = serie(sitios, [(85 + i, casilla), (86 + i, suma(casilla, (0, 0, 0.12))),
                               (87 + i, suma(casilla, (0, 0, 0.12))), (88 + i, casilla)])
        talla = serie(formas)
        graba(p, "location", salto)
        graba(p, "scale", lambda f, a=a, talla=talla: talla(f) if a <= f <= 94 else (HIDE,) * 3)


def anima_supuesto(escena, giro):
    """La casa a trazos, la línea de puntos y el sobre de varillas."""
    ve = group("Supuesto", escena)
    visible(ve, (95, 122))
    casa = group("Casa a trazos", ve)
    hacer_casa(casa)
    graba(casa, "location", lambda f: (*CASA(f), S + SALTO_CASA(f)))
    graba_giro(casa, serie([(1, (0, 0, -8.0)), (95, (0, 0, -8.0)), (96, (0, -9.0, -8.0)), (98, (0, 2.0, -8.0)),
                            (99, (0, -9.0, -8.0)), (101, (0, 2.0, -8.0)), (102, (0, 0, -8.0))]))
    for (x, y), f0 in zip(CAMINO, ENCIENDE):
        cyl(ve, (x, y, S + 0.012), 0.11, 0.024, CARA, 0.006, n=32)
        p = group("Punto encendido", ve, (x, y, S + 0.03))
        cyl(p, Z, 0.145, 0.05, lit(CIAN, 1.0), 0.015, n=32)
        sube = serie([(1, 0.0), (f0, 0.3), (f0 + 1, 0.16), (f0 + 2, 0.0)])
        crece = serie([(1, (HIDE,) * 3), (f0, (1.5,) * 3), (f0 + 1, (1.25,) * 3), (f0 + 2, (1, 1, 1))])
        graba(p, "location", lambda f, x=x, y=y, sube=sube: (x, y, S + 0.03 + sube(f)))
        graba(p, "scale", crece)
    g = group("Sobre de varillas", ve)
    hacer_sobre_varillas(g)
    graba(g, "location", sobre_varillas)
    graba_giro(g, pista((1, (0, 0, giro)), (114, (0, 0, giro)), (116, (0, 16, giro)), (118, (0, -14, giro)),
                        (119, (0, 0, giro)), (122, (0, 0, giro))))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(escena)
    anima_palacete(escena)
    anima_buzon(escena)
    anima_centralita(escena)
    anima_letrero(escena)
    anima_operador(escena, giro)
    persona(escena, "Funcionaria", FUNCIONARIA, BURDEOS, BURDEOS, "#4a4a55", "#e0a67c", aire_funcionaria, piernas=False)
    persona(escena, "Técnica", TECNICA, OCRE, MARFIL, "#5a3425", "#e0a67c", aire_tecnica)
    anima_papeles(escena, giro)
    anima_tablilla(escena)
    anima_supuesto(escena, giro)
    return dict(ACCIONES)
