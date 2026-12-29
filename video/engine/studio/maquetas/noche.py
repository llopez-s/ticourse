"""Aquel lunes de madrugada: alguien entra por la puerta de la VPN de administración con una contraseña robada.

A la izquierda, un arco grueso de porcelana con su puerta maciza y una cerradura de latón enorme. En el centro, la
garita del cortafuegos con un mástil de dos paletas. A la derecha, el servidor de banda ámbar y, más al fondo, el de
banda menta. Detrás, una pared azul noche con una luna de latón, un farol y un reloj grande. No hay letras ni cifras.

- `entra`: el intruso llega de puntillas con la llave coral, la mete y la gira; el pasador se retira, la puerta se
  abre de golpe y él queda en el umbral. El reloj da un bote y el farol se enciende.
- `salta`: salta en arco al servidor ámbar y luego al menta; cada uno da un bote y una paleta se voltea a menta.
  Entre los dos saltos, las manecillas dan una vuelta larga y la luna se desplaza.
- `factor`: la puerta tiene una segunda cerradura, redonda y violeta. La llave retira el pasador de latón, pero la
  puerta no cede al empujón: la cerradura violeta crece, él rebota, cae sentado y la llave rueda.
- `frena`: delante del servidor menta hay una barrera con ventanilla. Toma carrera y salta; la reja sube de golpe,
  choca y cae de espaldas. En la ventanilla salta un disco coral con aspa. El servidor menta ni se mueve.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  entra    1 el intruso se asoma y avanza de puntillas hasta la puerta; el farol apagado se mece     reposo 11-12
          13 da un paso, mete la llave (16) y la gira (19); el pasador se retira y la hoja cede     reposo 21-22
          23 la puerta se abre de golpe (27); él se echa atrás y pasa al umbral; bote del reloj,
             el farol se enciende (27) y se balancea                                                reposo 31-34
  salta   35 se agacha y salta al servidor ámbar (42), que da un bote; la paleta baja pasa a menta  reposo 46-47
          48 las manecillas dan una vuelta larga, el reloj se mece y la luna se desplaza; él mira   reposo 57-58
          59 se agacha y salta al servidor menta (65), que da un bote; la paleta alta pasa a menta  reposo 69-72
  factor  73 da un paso, mete la llave (76) y la gira (78); el pasador se retira; levanta el puño   reposo 81-82
          83 retrocede, embiste con el hombro (88) y la puerta no cede; la cerradura violeta crece  reposo 92-93
          94 la cerradura late, él rebota y cae sentado (98); la llave vuela y rueda (101)          reposo 101-104
  frena  105 mira al servidor menta, retrocede y se agazapa; la reja da un respingo                 reposo 112-113
         114 corre y salta (115); la reja sube de golpe (119), choca y cae de espaldas (123)        reposo 124-125
         126 en la ventanilla salta el disco coral con aspa; él levanta la cabeza y patalea         reposo 132-136

La escena está girada `ESC` grados: la cámara ve la pared un poco desde la izquierda, y la puerta, a 20 grados.
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, key, line, lit, mint, ring

CAMERA = (7.4, 1.5, -26, 17)
ACCIONES = dict(entra=[1, 34], salta=[35, 72], factor=[73, 104], frena=[105, 136])
# El intruso asomado, la puerta pasada de más y el bote del reloj, lo alto de los dos saltos, la embestida, el rebote
# con la llave en el aire, la reja pasada de más con él en el aire, la caída y el disco en lo más alto.
EXTREMOS = [2, 27, 40, 63, 88, 96, 118, 121, 129]
# La cerradura violeta solo existe en `factor`; la barrera y su reja, en `frena`.
LATE_ANCHORS = {"cerradura2": 73, "barrera": 105, "frena": 105}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "puerta": (-1.6978, -0.0075, 2.82),  # la clave del arco, sobre la puerta (siempre)
    "servidor1": (0.5837, -0.3825, 1.64),  # la banda ámbar, de frente (siempre); el intruso cae encima en 42
    "servidor2": (2.1293, -0.6177, 1.64),  # la banda menta, de frente (siempre); el intruso cae encima en 65
    "garita": (-0.634, -1.4779, 1.16),  # la ventana de la garita (siempre); las paletas, encima
    "reloj": (0.8558, 1.5335, 2.78),  # el centro del reloj (siempre); bota en 26-30 y gira en 48-56
    "cerradura2": (-1.358, 0.0149, 1.98),  # la cerradura violeta (73-104); crece en 88-92
    "barrera": (1.2971, -0.2416, 2.01),  # la ventanilla de la barrera (105-136); el disco coral salta encima en 126-130
    "entra": (-1.3364, 0.0357, 1.31),  # la bocallave (1-22 y 73-104; desde 23, la hoja está abierta)
    "salta": (0.7347, -0.1587, 2.43),  # sobre el servidor ámbar, donde cae el intruso (42-59)
    "factor": (-1.6688, 0.4376, 1.21),  # la hoja, donde embiste el hombro (88)
    "frena": (1.5909, -0.6635, 1.31),  # el centro de la reja, donde choca (119); la reja está arriba en 119-136
    "foco": (0.0205, -0.1099, 1.6),  # entre la puerta y los servidores, a media altura
}

S = 0.36  # suelo: el empedrado, sobre la tapa de la peana
FIN = ACCIONES["frena"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -16  # giro de la escena en el mundo; la cámara queda 10 grados a su izquierda
GIRO = "rotation_euler"

NOCHE, NOCHE_2, NOCHE_3 = "#26345c", "#34467a", "#1b2644"
TINTA, MARFIL, AMBAR, VIOLETA, VIOLETA_2 = "#2f4f8f", "#f1e7d0", "#f0a73c", "#7a62c9", "#a593e6"
CARBON, CARBON_2, SOMBRA, GRIS, PIZARRA = "#3a3f4a", "#2a2e37", "#1c1f26", "#6b7280", "#56607a"
MADERA, MADERA_2, BARRO, VERDE, VERDE_2 = "#b98a5a", "#8f643c", "#b5694f", "#3f8f6c", "#63b184"

# Puerta: `D` es el centro del vano en el suelo; x a lo ancho, y hacia dentro. La hoja gira en su canto de atrás.
D, PUERTA_G, ABRE = (-1.5, -0.25), -30.0, 85.0
VANO, FONDO, IMPOSTA = 1.44, 0.44, 1.55
CERROJO = (0.22, 0.95)  # la bocallave, en la hoja
PASADOR_0 = (0.69 + CERROJO[0], -0.215, 1.17)  # el pasador echado, medido en la hoja
MURO = 1.83  # cara de la pared
RELOJ, LUNA, FAROL = (0.4, 2.78), ((-1.25, 2.85), (-0.7, 3.05)), (-0.35, 2.72)
GARITA, PALETAS = (-0.15, -1.3), (1.78, 2.22)
AMBAR_S, GIRO_S, ALTO_S = (0.75, 0.05), -18.0, 1.52
# Barrera: su frente mira al intruso, que llega en la dirección `N`. El servidor menta queda justo detrás.
N, BARRERA = (0.795, 0.607), (1.744, -0.175)
BARRERA_G = degrees(atan2(-N[0], N[1]))
MENTA_S = (BARRERA[0] + 0.7 * N[0], BARRERA[1] + 0.7 * N[1])
POSTE, BAJA, ALTA = 1.45, 0.42, 1.4
ESCALA = 0.74  # el intruso mide 1,05 con la capucha
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
SENTADO, TUMBADO = -(0.48 - 0.085) * ESCALA, 0.18


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    """Los extremos se devuelven tal cual, para que un reposo sea exacto."""
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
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


def hacia(a, b):
    """Rumbo de quien va de `a` a `b` (el cuerpo mira a su -y)."""
    return degrees(atan2(b[0] - a[0], a[1] - b[1])) % 360


def en_puerta(p):
    """Un punto de la puerta (x a lo ancho, y hacia dentro, z desde el suelo), en la escena."""
    x, y = gira(p[:2], PUERTA_G)
    return (D[0] + x, D[1] + y, *(S + z for z in p[2:]))


def en(p, alto=0.0):
    return p[0], p[1], alto


def retro(p, d):
    """El punto `p` del suelo, `d` unidades antes de llegar en la dirección del salto a la barrera."""
    return p[0] - d * N[0], p[1] - d * N[1]


class Guion:
    """El papel del intruso: dónde está (con su altura), rumbo, vuelco (+ hacia delante), piernas, cabeza y manos.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, vuelco, piernas, cabeza, anda, manos):
        self.cuerpo, self.rumbo, self.vuelco = pista(*cuerpo), pista(*rumbo), pista(*vuelco)
        self.piernas, self.cabeza, self.anda, self.manos = pista(*piernas), pista(*cabeza), anda, manos

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 25 * sin(t) * junta, 0.045 * abs(cos(t)) * junta
        return 0.0, 0.0

    def sitio(self, f):
        x, y, alto = self.cuerpo(f)
        return x, y, S + alto + self.marcha(f)[1]

    def a_la_escena(self, p, f):
        y, z = gira((p[1] * ESCALA, p[2] * ESCALA), self.vuelco(f))
        return suma((*gira((p[0] * ESCALA, y), self.rumbo(f)), z), self.sitio(f))

    def al_cuerpo(self, p, f):
        d = tuple(a - b for a, b in zip(p, self.sitio(f)))
        x, y = gira(d[:2], -self.rumbo(f))
        y, z = gira((y, d[2]), -self.vuelco(f))
        return x / ESCALA, y / ESCALA, z / ESCALA

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo. Entre dos gestos el brazo no se encoge: da un rodeo."""
        filas = self.manos[lado]
        a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)

        def sitio(fila):
            return self.al_cuerpo(fila[2](f), f) if fila[1] == "e" else fila[2]
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def bote(golpe):
    """Alto de un servidor que recibe un salto en la pose `golpe`: se aplasta, se pasa y se asienta."""
    return pista((golpe, 1.0), (golpe + 1, 0.86), (golpe + 2, 1.07), (golpe + 3, 0.97), (golpe + 4, 1.0))


BOTE_A, BOTE_M = bote(42), bote(65)

# Sitios del intruso en el suelo. Ante la puerta, la mano de la llave (su lado -1) queda del lado de la cámara.
A0 = (-1.05, -2.2)
P, PB, T = (en_puerta(p) for p in ((-0.08, -0.62), (-0.08, -1.02), (0.08, 0.55)))
A1 = mezcla(A0, P, 0.55)
P2, P3, P4, SIT = (en_puerta(p) for p in ((-0.12, -1.25), (-0.22, -0.16), (-0.22, -0.34), (-0.05, -1.3)))
CHOCA = retro(BARRERA, 0.22)
SALE, F0, F1, YACE = retro(CHOCA, 0.72), retro(CHOCA, 0.85), retro(CHOCA, 1.42), retro(CHOCA, 0.2)
R0, R1, R2, RN = hacia(A0, P), hacia(T, AMBAR_S), hacia(AMBAR_S, MENTA_S), hacia((0, 0), N)

ANTE = en_puerta((CERROJO[0], -0.66, CERROJO[1] + 0.02))  # la llave, apuntando a la bocallave
METIDA = en_puerta((CERROJO[0], -0.415, CERROJO[1]))
PORTA, ALZA, FUERA, SUSTO = (-0.3, -0.3, 0.8), (-0.36, -0.22, 1.24), (0.5, -0.1, 0.62), (0.45, -0.22, 1.02)
CADERA, VISERA, PUNO, ENCOGE = (0.34, -0.12, 0.5), (0.2, -0.36, 1.08), (0.4, -0.3, 1.2), (0.2, -0.3, 0.72)
CAE, ATRAS, ABIERTA, APOYA, YACEN = ({s: (s * x, y, z) for s in (-1, 1)} for x, y, z in (
    (0.31, -0.08, 0.45), (0.3, 0.14, 0.6), (0.52, -0.25, 1.05), (0.36, 0.34, 0.46), (0.52, 0.17, 0.85)))


def _ante(f):
    return ANTE


def _metida(f):
    return METIDA


INTRUSO = Guion(
    cuerpo=(
        (1, en(A0)), (3, en(A0)), (7, en(A1)), (8, en(A1)), (11, en(PB)), (12, en(PB)), (14, en(P)), (22, en(P)),
        (25, en(PB)), (26, en(PB)),
        (30, en(T)), (35, en(T)), *valores_lanza(37, 42, en(T, -0.075), en(AMBAR_S, ALTO_S), 0.95),
        *((f, en(AMBAR_S, ALTO_S * BOTE_A(f))) for f in range(43, 47)), (59, en(AMBAR_S, ALTO_S)),
        *valores_lanza(60, 65, en(AMBAR_S, ALTO_S - 0.075), en(MENTA_S, ALTO_S), 0.5),
        *((f, en(MENTA_S, ALTO_S * BOTE_M(f))) for f in range(66, 70)), (72, en(MENTA_S, ALTO_S)),
        (73, en(PB)), (75, en(P)), (83, en(P)), (85, en(P2)), (86, en(P2, -0.048)), (88, en(P3)), (89, en(P3)),
        (91, en(P4)),
        *valores_lanza(93, 98, en(P4), en(SIT, SENTADO), 0.4), (99, en(SIT, SENTADO + 0.05)), (100, en(SIT, SENTADO)),
        (104, en(SIT, SENTADO)), (105, en(F0)), (106, en(F0)), (110, en(F1)), (111, en(F1)), (112, en(F1, -0.06)),
        (113, en(F1, -0.06)), *valores_lanza(115, 119, en(SALE), en(CHOCA, 0.3), 0.4), (120, en(CHOCA, 0.3)),
        (123, en(YACE, TUMBADO))),
    rumbo=((1, R0), (10, R0), (11, 150.0), (26, 150.0), (27, 141.0), (30, 141.0), (31, R1), (48, R1), (51, 150.0),
           (55, 150.0), (57, R2), (72, R2), (73, 150.0), (85, 150.0), (86, 105.0), (88, 60.0), (93, 60.0),
           (98, 150.0), (104, 150.0), (105, RN)),
    vuelco=((1, 0.0), (2, 12.0), (7, 12.0), (8, 2.0), (9, 12.0), (10, 12.0), (11, 0.0), (12, 0.0), (14, 8.0),
            (22, 8.0), (24, -14.0),
            (26, 0.0), (35, 0.0), (37, 20.0), (38, 6.0), (40, -10.0), (42, 14.0), (44, 0.0), (59, 0.0), (60, 20.0),
            (61, 6.0), (63, -10.0), (65, 14.0), (67, 0.0), (73, 0.0), (75, 8.0), (82, 8.0), (84, 0.0), (85, 0.0),
            (86, 16.0), (88, 4.0), (90, 0.0), (93, 0.0),
            (95, -28.0), (98, -20.0), (100, -8.0), (104, -8.0), (105, 0.0), (111, 0.0), (112, 16.0), (115, 16.0),
            (117, -4.0), (119, 0.0), (120, 0.0), (122, -55.0), (123, -90.0)),
    piernas=((1, 0.0), (2, -20.0), (3, 0.0), (35, 0.0), (37, -38.0), (38, -8.0), (40, -55.0), (42, 0.0), (59, 0.0),
             (60, -38.0), (61, -8.0), (63, -55.0), (65, 0.0), (85, 0.0), (86, -30.0), (87, 0.0), (93, 0.0),
             (95, -50.0), (98, -82.0), (104, -82.0), (105, 0.0), (111, 0.0), (112, -34.0), (113, -34.0), (114, 0.0),
             (115, -20.0), (117, -50.0), (119, 0.0), (126, 0.0), (128, -42.0), (130, -10.0), (131, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (2, (6, 0, 40)), (3, (6, 0, -30)), (5, (8, 0, 0)), (7, (0, 0, 45)), (8, (0, 0, -45)),
            (9, (8, 0, 0)), (11, (4, 0, 0)), (12, (4, 0, 0)), (14, (10, 0, -12)), (22, (10, 0, -12)),
            (24, (-14, 0, 0)), (27, (-4, 0, 0)), (34, (-4, 0, 0)), (35, (0, 0, 0)), (37, (14, 0, 0)),
            (40, (-10, 0, 0)), (42, (10, 0, 0)), (44, (-6, 0, 0)), (48, (-6, 0, 0)), (51, (-18, 0, 30)),
            (55, (-18, 0, 30)), (57, (0, 0, 0)), (59, (0, 0, 0)), (60, (14, 0, 0)), (63, (-10, 0, 0)),
            (65, (10, 0, 0)), (67, (-8, 8, 0)), (72, (-8, 8, 0)), (73, (8, 0, -12)), (82, (8, 0, -12)),
            (84, (0, 0, 0)), (86, (14, 0, 0)), (88, (0, -14, 0)), (90, (-16, 0, 0)), (93, (-16, 0, 0)),
            (95, (-25, 0, 0)), (98, (15, 0, 0)), (100, (4, 0, -35)), (104, (4, 0, -35)), (105, (0, 0, 0)),
            (106, (-8, 0, 0)), (109, (-8, 0, 0)), (111, (0, 0, 0)), (112, (10, 0, 0)), (113, (10, 0, 0)),
            (115, (0, 0, 0)), (117, (-12, 0, 0)), (119, (-20, 0, 0)), (121, (10, 0, 0)), (123, (-8, 0, 0)),
            (126, (-8, 0, 0)), (128, (28, 0, 0)), (130, (28, 0, 0)), (132, (-6, 0, 0))),
    anda=((3, 7), (8, 11), (12, 14), (26, 30), (73, 75), (83, 85), (106, 110), (113, 115)),
    manos={
        -1: ((1, "c", PORTA), (12, "c", PORTA), (14, "e", _ante), (16, "e", _metida), (19, "e", _metida),
             (21, "e", _ante), (22, "e", _ante), (24, "c", PORTA), (35, "c", PORTA), (37, "c", ATRAS[-1]),
             (40, "c", PORTA), (42, "c", PORTA), (45, "c", ALZA), (47, "c", ALZA), (50, "c", PORTA), (59, "c", PORTA),
             (60, "c", ATRAS[-1]), (63, "c", PORTA), (65, "c", PORTA), (68, "c", ALZA), (72, "c", ALZA),
             (73, "c", PORTA), (75, "e", _ante), (76, "e", _metida), (78, "e", _metida), (80, "e", _ante),
             (82, "e", _ante), (84, "c", PORTA), (93, "c", PORTA), (96, "c", ABIERTA[-1]), (98, "c", APOYA[-1]),
             (104, "c", APOYA[-1]), (105, "c", PORTA), (111, "c", PORTA), (112, "c", ATRAS[-1]),
             (113, "c", ATRAS[-1]), (114, "c", PORTA), (117, "c", ALZA), (119, "c", ABIERTA[-1]),
             (120, "c", ABIERTA[-1]), (123, "c", YACEN[-1]), (136, "c", YACEN[-1])),
        1: ((1, "c", CAE[1]), (2, "c", FUERA), (10, "c", FUERA), (11, "c", CAE[1]), (23, "c", CAE[1]),
            (24, "c", SUSTO), (26, "c", CAE[1]), (35, "c", CAE[1]), (37, "c", ATRAS[1]), (40, "c", ABIERTA[1]),
            (42, "c", FUERA), (44, "c", CAE[1]), (48, "c", CAE[1]), (51, "c", VISERA), (55, "c", VISERA),
            (57, "c", CAE[1]), (59, "c", CAE[1]), (60, "c", ATRAS[1]), (63, "c", ABIERTA[1]), (65, "c", FUERA),
            (67, "c", CADERA), (72, "c", CADERA), (73, "c", CAE[1]), (78, "c", CAE[1]), (80, "c", PUNO),
            (81, "c", CADERA), (82, "c", CADERA), (84, "c", CAE[1]), (85, "c", CAE[1]), (86, "c", ATRAS[1]),
            (88, "c", ENCOGE), (93, "c", ENCOGE), (96, "c", ABIERTA[1]), (98, "c", APOYA[1]), (104, "c", APOYA[1]),
            (105, "c", CAE[1]), (106, "c", VISERA), (109, "c", VISERA), (110, "c", CAE[1]), (111, "c", CAE[1]),
            (112, "c", ATRAS[1]), (113, "c", ATRAS[1]), (114, "c", CAE[1]), (117, "c", ABIERTA[1]),
            (120, "c", ABIERTA[1]), (123, "c", YACEN[1]), (126, "c", YACEN[1]), (128, "c", PUNO), (130, "c", PUNO),
            (132, "c", YACEN[1]), (136, "c", YACEN[1])),
    },
)

# La llave va en la mano -1: derecha mientras la lleva, y tumbada hacia la bocallave (peso `METE`) al usarla.
METE = pista((1, 0.0), (12, 0.0), (14, 1.0), (22, 1.0), (24, 0.0), (73, 0.0), (75, 1.0), (82, 1.0), (84, 0.0))
VUELTA = pista((1, 90.0), (16, 90.0), (19, -90.0), (72, -90.0), (73, 90.0), (76, 90.0), (78, -90.0))
SUELTA = (94, 104)  # en `factor` se le escapa, vuela y rueda por el suelo
K1, K2 = en_puerta((0.7, -1.2, 0.035)), en_puerta((1.25, -1.0, 0.035))


def en_mano(f):
    return INTRUSO.a_la_escena(INTRUSO.mano(-1, f), f)


LLAVE_S = pista(*valores_lanza(94, 98, en_mano(93), K1, 0.55), (101, K2))
LLAVE_G = pista((94, (90.0, 0.0, -120.0)), (98, (0.0, 0.0, 240.0)), (101, (0.0, 0.0, 600.0)))


def llave(f):
    """(sitio, giro en grados) de la llave."""
    if SUELTA[0] <= f <= SUELTA[1]:
        return LLAVE_S(f), LLAVE_G(f)
    lleva = (90 - INTRUSO.vuelco(f), 0.0, INTRUSO.rumbo(f) - 180)
    return en_mano(f), mezcla(lleva, (0.0, VUELTA(f), PUERTA_G), METE(f))


# La puerta y sus cerraduras. La hoja se abre sin retroceso: delante tiene el cerradero.
HOJA = pista((1, 0.0), (19, 0.0), (21, 9.0), *valores_gesto(23, 28, 9.0, ABRE, 0, 0.16), (72, ABRE), (73, 0.0),
             (87, 0.0), (88, 3.5), (89, 0.5), (90, 2.0), (91, 0.0), (104, 0.0), (105, ABRE))
PASADOR = pista((1, 0.0), *valores_gesto(17, 20, 0.0, -0.45, 0.1, 0.08), (72, -0.45), (73, 0.0),
                *valores_gesto(77, 80, 0.0, -0.45, 0.1, 0.08), (104, -0.45))
CRECE = pista((72, HIDE), (73, 1.0), *valores_gesto(88, 92, 1.0, 1.5, 0.1, 0.12), (94, 1.5), (95, 1.78), (96, 1.5),
              (97, 1.7), (98, 1.5), (104, 1.5), (105, HIDE))
RELOJ_Z = pista((25, 0.0), (26, -0.03), (27, 0.2), (28, 0.0), (29, 0.06), (30, 0.0))
MINUTERO = pista((48, 60.0), (56, 510.0), (72, 510.0), (73, 60.0))
HORARIO = pista((48, 95.0), (56, 170.0), (72, 170.0), (73, 95.0))
LUNA_P = pista((49, LUNA[0]), (56, LUNA[1]), (72, LUNA[1]), (73, LUNA[0]))
ENCENDIDO = ((27, 72), (105, 136))
PALETA_1 = pista((1, 0.0), *valores_gesto(43, 46, 0.0, 180.0, 0.08, 0.1), (72, 180.0), (73, 0.0), (104, 0.0),
                 (105, 180.0))
PALETA_2 = pista((1, 0.0), *valores_gesto(66, 69, 0.0, 180.0, 0.08, 0.1), (72, 180.0), (73, 0.0))
RIEL = pista((108, BAJA), (110, BAJA + 0.3), (112, BAJA), (115, BAJA),
             *valores_gesto(115, 119, BAJA, ALTA, 0.04, 0.07)[1:])
DISCO = pista(*valores_gesto(126, 130, 0.21, 0.85, 0, 0.18))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    giro = CAMERA[2] - ESC
    escena = dict(
        puerta=en_puerta((0.0, -0.26, 2.46)),
        servidor1=(*suma(AMBAR_S, gira((0, -0.27), GIRO_S)), S + 1.28),
        servidor2=(*suma(MENTA_S, gira((0, -0.27), GIRO_S)), S + 1.28),
        garita=(*suma(GARITA, gira((0, -0.3), giro)), S + 0.8),
        reloj=(RELOJ[0], MURO - 0.12, RELOJ[1]),
        cerradura2=en_puerta((CERROJO[0], 0.0, 1.62)),
        barrera=(*suma(BARRERA, gira((-0.5, -0.16), BARRERA_G)), S + POSTE + 0.2),
        entra=en_puerta((CERROJO[0], 0.03, CERROJO[1])),
        salta=(*AMBAR_S, S + ALTO_S + 0.55),
        factor=en_puerta((-0.3, 0.07, 0.85)),
        frena=(*retro(BARRERA, 0.04), S + 0.95),
        foco=(0.05, -0.1, 1.6),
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
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(primera, última, grados)] alrededor del giro de reposo de `ob`."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    limites(ob, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pared(escena):
    """Pared azul noche con molduras, zócalo, albardilla y estrellas de latón."""
    box(escena, (0.15, MURO + 0.08, (S + 3.5) / 2), (4.3, 0.16, 3.5 - S), NOCHE, 0.03)
    box(escena, (0.15, MURO + 0.08, 3.535), (4.34, 0.22, 0.09), NOCHE_2, 0.025)
    box(escena, (0.15, MURO - 0.015, S + 0.1), (4.32, 0.05, 0.2), NOCHE_2, 0.015)
    for z in (0.78, 3.36):
        box(escena, (0.15, MURO - 0.008, z), (4.1, 0.03, 0.035), NOCHE_2, 0.01)
    for x in (-1.9, 1.15, 2.2):
        box(escena, (x, MURO - 0.008, 2.07), (0.035, 0.03, 2.58), NOCHE_2, 0.01)
    for x, z, r in ((-0.1, 3.2, 0.04), (1.35, 3.18, 0.05), (1.75, 2.72, 0.035), (1.5, 2.3, 0.03), (2.0, 3.0, 0.04)):
        ball(escena, (x, MURO - 0.005, z), (r, 0.018, r), lit(gold, 0.9), n=12)


def hacer_reloj(escena):
    """Reloj de pared: caja de latón, esfera marfil con doce muescas y dos manecillas. Devuelve (reloj, horario,
    minutero)."""
    g = group("Reloj", escena, (RELOJ[0], MURO, RELOJ[1]))
    cyl(g, (0, -0.045, 0), 0.46, 0.1, brass(), 0.02, FRONT, n=64)
    cyl(g, (0, -0.1, 0), 0.4, 0.03, MARFIL, 0.008, FRONT, n=64)
    ring(g, (0, -0.112, 0), 0.4, 0.014, brass(), rot=FRONT)
    for i in range(12):
        a = i * pi / 6
        box(g, (0.32 * sin(a), -0.118, 0.32 * cos(a)), (0.035, 0.012, 0.06 if i % 3 else 0.1), CARA, 0.004, (0, a, 0))
    manos = []
    for y, ancho, largo, color in ((-0.132, 0.06, 0.25, CARA), (-0.152, 0.042, 0.35, TINTA)):
        m = group("Manecilla", g, (0, y, 0))
        box(m, (0, 0, largo / 2 - 0.04), (ancho, 0.016, largo), color, 0.006)
        manos.append(m)
    cyl(g, (0, -0.166, 0), 0.045, 0.03, brass(), 0.008, FRONT, n=24)
    return (g, *manos)


def hacer_luna(escena):
    """Luna menguante de latón: un disco y, delante, otro del color de la pared que le come un lado."""
    g = group("Luna", escena)
    cyl(g, Z, 0.3, 0.05, brass(), 0.012, FRONT, n=56)
    cyl(g, (0.13, -0.012, 0.07), 0.25, 0.05, NOCHE, 0.008, FRONT, n=48)
    return g


def hacer_farol(escena):
    """Farol colgado de un brazo de latón. Devuelve el farol, que se balancea, y sus dos estados."""
    x, z = FAROL
    box(escena, (x, MURO - 0.2, z + 0.06), (0.045, 0.42, 0.045), brass(), 0.012)
    box(escena, (x, MURO - 0.02, z - 0.06), (0.045, 0.05, 0.28), brass(), 0.012)
    g = group("Farol", escena, (x, MURO - 0.36, z + 0.035))
    ring(g, (0, 0, -0.035), 0.035, 0.01, brass(), rot=FRONT)
    cyl(g, (0, 0, -0.11), 0.16, 0.08, brass(), 0.012, n=24, top=0.05)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * 0.1, sy * 0.1, -0.28), (0.024, 0.024, 0.28), brass(), 0.006)
    cyl(g, (0, 0, -0.435), 0.13, 0.04, brass(), 0.01, n=24)
    apagado, encendido = group("Apagado", g, (0, 0, -0.28)), group("Encendido", g, (0, 0, -0.28))
    box(apagado, Z, (0.2, 0.2, 0.27), PIZARRA, 0.02)
    box(encendido, Z, (0.2, 0.2, 0.27), lit(AMBAR, 2.4), 0.02)
    ring(encendido, Z, 0.2, 0.016, lit(AMBAR, 1.5), rot=FRONT)
    return g, apagado, encendido


def hacer_puerta(escena):
    """El arco con su puerta. Devuelve el conjunto, la hoja, la cerradura de latón, su pasador, la cerradura
    violeta, sus dos halos y el segundo cierre."""
    p = group("Puerta", escena, (*D, S), (0, 0, deg(PUERTA_G)))
    box(p, (0, 0, 0.025), (2.3, FONDO + 0.18, 0.05), NIEBLA, 0.015)
    for s in (-1, 1):
        x = s * (VANO / 2 + 0.16)
        box(p, (x, 0, 0.11), (0.42, FONDO + 0.1, 0.18), NIEBLA, 0.03)
        box(p, (x, 0, 0.83), (0.32, FONDO, 1.3), PORCELANA, 0.03)
        box(p, (x, 0, IMPOSTA - 0.05), (0.4, FONDO + 0.08, 0.1), brass(), 0.02)
    for i in range(9):  # dovelas; la clave, celeste y más grande
        a, clave = deg(10 + 20 * i), i == 4
        r, talla = (0.9, (0.4, FONDO + 0.06, 0.36)) if clave else (0.88, (0.32, FONDO, 0.33))
        box(p, (r * cos(a), 0, IMPOSTA + r * sin(a)), talla, CELESTE if clave else (PORCELANA, NIEBLA)[i % 2], 0.03,
            (0, -a, 0))
    box(p, (VANO / 2 - 0.04, 0, 1.17), (0.12, 0.12, 0.24), brass(), 0.015)  # cerradero
    h = group("Hoja", p, (-0.69, FONDO / 2, 0))
    box(h, (0.69, -0.07, 0.805), (1.38, 0.14, 1.49), CELESTE, 0.02)
    cyl(h, (0.69, -0.07, IMPOSTA), 0.69, 0.132, CELESTE, 0.02, FRONT, n=64)
    for dx in (-0.35, 0.0, 0.35):  # juntas de los tablones
        box(h, (0.69 + dx, -0.143, 0.9), (0.022, 0.012, 1.6), TINTA, 0.004)
    for z in (0.32, 1.42):  # bisagras de pletina con remaches
        box(h, (0.33, -0.15, z), (0.66, 0.03, 0.11), brass(), 0.012)
        for x in (0.08, 0.33, 0.58):
            cyl(h, (x, -0.168, z), 0.028, 0.02, brass(MADERA_2), 0.006, FRONT, n=16)
    x = 0.69 + CERROJO[0]
    for dx in (-0.34, 0.33):  # guías del pasador
        box(h, (x + dx, -0.185, 1.17), (0.06, 0.1, 0.22), brass(), 0.012)
    c = group("Cerradura", h, (x, -0.14, 0.98))
    box(c, (0, -0.02, 0), (0.5, 0.05, 0.6), brass(), 0.03)
    cyl(c, (0, -0.048, CERROJO[1] - 0.98), 0.06, 0.012, SOMBRA, 0.003, FRONT, n=24)
    box(c, (0, -0.048, CERROJO[1] - 1.07), (0.05, 0.012, 0.14), SOMBRA, 0.003)
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl(c, (sx * 0.19, -0.05, sz * 0.24), 0.026, 0.016, brass(MADERA_2), 0.005, FRONT, n=16)
    b = group("Pasador", h, PASADOR_0)
    box(b, (0.13, 0, 0), (0.7, 0.07, 0.14), brass(), 0.02)
    cyl(b, (-0.13, -0.05, 0), 0.05, 0.06, brass(MADERA_2), 0.01, FRONT, n=20)
    c2 = group("Cerradura violeta", h, (x, -0.14, 1.62))
    cyl(c2, (0, -0.03, 0), 0.2, 0.07, VIOLETA, 0.02, FRONT, n=48)
    ring(c2, (0, -0.066, 0), 0.165, 0.014, brass(), rot=FRONT)
    box(c2, (0, -0.068, 0.14), (0.07, 0.02, 0.1), SOMBRA, 0.005)
    cyl(c2, (0, -0.07, -0.01), 0.06, 0.02, lit(VIOLETA_2, 0.8), 0.005, FRONT, n=24)
    halos = []
    for r in (0.36, 0.46):
        halo = group("Halo", h, (x, -0.2, 1.62))
        ring(halo, Z, r, 0.022, lit(VIOLETA_2, 1.3), rot=FRONT)
        halos.append(halo)
    cierre = group("Segundo cierre", p)
    box(cierre, (0.49, 0.03, 1.62), (0.42, 0.05, 0.09), VIOLETA, 0.015)
    box(cierre, (VANO / 2 - 0.04, 0, 1.62), (0.12, 0.12, 0.2), brass(), 0.015)
    return p, h, c, b, c2, halos, cierre


def hacer_servidor(escena, sitio, banda):
    """Torre de porcelana con frente azul tinta, tres ranuras, piloto y banda de color. El origen, en su base."""
    g = group("Servidor", escena, (*sitio, S), (0, 0, deg(GIRO_S)))
    box(g, (0, 0, 0.03), (0.5, 0.45, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.775), (0.55, 0.5, 1.45), PORCELANA, 0.045)
    box(g, (0, -0.25, 0.6), (0.45, 0.03, 0.9), TINTA, 0.012)
    for i in range(3):
        box(g, (0, -0.268, 0.34 + 0.17 * i), (0.34, 0.012, 0.07), SOMBRA, 0.005)
    cyl(g, (0, -0.27, 0.92), 0.065, 0.02, lit(co, 1.6), 0.006, FRONT, n=24)
    for z in (0.4, 0.55):  # rejilla lateral
        box(g, (-0.277, 0.02, z), (0.012, 0.3, 0.05), NIEBLA, 0.005)
    box(g, (0, 0, 1.28), (0.57, 0.52, 0.2), banda, 0.02)
    box(g, (0, 0, 1.5), (0.47, 0.42, 0.04), NIEBLA, 0.012)
    return g


def hacer_garita(escena, giro):
    """Garita del cortafuegos con su escudo y un mástil de dos paletas: gris por delante, menta con visto por
    detrás. Devuelve el mástil y las paletas."""
    g = group("Garita", escena, (*GARITA, S), (0, 0, deg(giro)))
    box(g, (0, 0, 0.1), (0.68, 0.68, 0.2), NIEBLA, 0.03)
    box(g, (0, 0, 0.66), (0.58, 0.58, 0.96), PORCELANA, 0.04)
    box(g, (0, -0.285, 0.84), (0.32, 0.03, 0.34), CARA, 0.012)
    box(g, (0, -0.31, 0.64), (0.4, 0.07, 0.04), brass(), 0.012)
    box(g, (0, -0.296, 0.4), (0.2, 0.03, 0.14), lit(co, 0.6), 0.02)
    box(g, (0, -0.292, 0.34), (0.141, 0.03, 0.141), lit(co, 0.6), 0.015, (0, deg(45), 0))
    cyl(g, (0, 0, 1.3), 0.5, 0.34, CELESTE, 0.02, (0, 0, deg(45)), n=4, top=0.08)
    m = group("Mástil", g, (0, 0, 1.45))
    cyl(m, (0, 0, 0.5), 0.03, 1.0, brass(), 0.008, n=16)
    ball(m, (0, 0, 1.02), 0.05, brass(), n=16)
    paletas = []
    for z in PALETAS:
        pal = group("Paleta", m, (0, 0, z - 1.45))
        cyl(pal, Z, 0.2, 0.08, PORCELANA, 0.015, FRONT, n=48)
        ring(pal, Z, 0.2, 0.018, brass(), rot=FRONT)
        cyl(pal, (0, -0.042, 0), 0.15, 0.012, PIZARRA, 0.004, FRONT, n=40)
        box(pal, (0, -0.05, 0), (0.16, 0.01, 0.04), NIEBLA, 0.004)
        cyl(pal, (0, 0.042, 0), 0.15, 0.012, lit(mint, 0.9), 0.004, FRONT, n=40)
        line(pal, [(0.07, 0.052, 0.0), (0.02, 0.052, -0.06), (-0.08, 0.052, 0.07)], 0.02, PORCELANA)
        paletas.append(pal)
    return m, paletas


def hacer_barrera(escena, giro):
    """Barrera ante el servidor menta: caja baja, dos postes, reja que sube y ventanilla con su disco coral.
    Devuelve el conjunto a la vista, el que tiembla, el riel, la reja y el disco con su soporte a la vista."""
    ve = group("Barrera a la vista", escena)
    g = group("Barrera", ve, (*BARRERA, S), (0, 0, deg(BARRERA_G)))
    box(g, (0, 0, 0.15), (0.92, 0.26, 0.3), NIEBLA, 0.03)
    box(g, (0, -0.135, 0.15), (0.7, 0.02, 0.1), brass(), 0.008)
    for s in (-1, 1):
        box(g, (s * 0.5, 0, POSTE / 2), (0.13, 0.13, POSTE), CELESTE, 0.025)
    ball(g, (0.5, 0, POSTE + 0.04), 0.075, brass(), n=20)
    riel = group("Riel", g, (0, 0, BAJA))
    box(riel, Z, (0.9, 0.08, 0.09), brass(), 0.02)
    reja = group("Reja", g, (0, 0, 0.29))
    for i in range(5):
        cyl(reja, (-0.32 + 0.16 * i, 0, 0.5), 0.032, 1.0, PORCELANA, 0.006, n=16)
    v = group("Ventanilla", g, (-0.5, 0, POSTE), (0, 0, deg(giro - BARRERA_G)))
    box(v, (0, 0, 0.2), (0.36, 0.3, 0.42), PORCELANA, 0.03)
    box(v, (0, -0.145, 0.21), (0.24, 0.03, 0.24), CARA, 0.01)
    box(v, (0, -0.165, 0.07), (0.3, 0.05, 0.035), brass(), 0.01)
    box(v, (0, 0, 0.43), (0.42, 0.36, 0.05), CELESTE, 0.015)
    ve_d = group("Disco a la vista", v)
    d = group("No", ve_d, (0, -0.22, 0.21))
    cyl(d, Z, 0.3, 0.05, lit(coral, 0.7), 0.012, FRONT, n=48)
    for i, a in enumerate((45, -45)):  # el aspa: un brazo, 4 mm por delante del otro
        box(d, (0, -0.03 - 0.004 * i, 0), (0.38, 0.02, 0.07), PORCELANA, 0.008, (0, deg(a), 0))
    cyl(d, (0, 0.04, -0.4), 0.02, 0.4, brass(), 0.005, n=12)
    return ve, g, riel, reja, d, ve_d


def hacer_llave(escena):
    """Llave coral grande: el origen en el centro del ojo, la caña hacia su +y y los dientes hacia +x."""
    g = group("Llave", escena)
    ring(g, Z, 0.12, 0.032, lit(coral, 0.6))
    cyl(g, (0, 0.33, 0), 0.036, 0.44, lit(coral, 0.6), 0.01, FRONT, n=20)
    for y, largo in ((0.5, 0.11), (0.4, 0.085)):
        box(g, (largo / 2 + 0.02, y, 0), (largo, 0.06, 0.04), lit(coral, 0.6), 0.01)
    graba(g, "location", lambda f: llave(f)[0])
    graba(g, GIRO, lambda f: tuple(deg(v) for v in llave(f)[1]))


def hacer_intruso(escena, guion):
    """Silueta gris carbón con capucha, sin cara ni manos claras, articulada como las personas de `sala`."""
    raiz = group("Intruso", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARBON_2, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), SOMBRA, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0] + guion.piernas(f)), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, CARBON)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CARBON, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, GRIS, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, CARBON_2)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, CARBON, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.226, 0.05, GRIS, 0.012)
    cyl(c, (0, 0, 0.94), 0.09, 0.1, CARBON_2)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0.02, 0.16), (0.225, 0.225, 0.235), CARBON)
    ball(n, (0, -0.1, 0.14), (0.15, 0.13, 0.165), SOMBRA)
    ring(n, (0, -0.17, 0.14), 0.165, 0.022, GRIS, rot=FRONT)
    cyl(n, (0, 0.13, 0.36), 0.1, 0.16, CARBON, 0.02, (deg(-35), 0, 0), n=20, top=0.025)
    graba(raiz, "location", guion.sitio)
    graba(c, GIRO, lambda f: (deg(guion.vuelco(f)), 0, deg(guion.rumbo(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def hacer_contexto(escena):
    """Una planta junto a la pared (devuelve la mata, que se mece) y una caja de madera con la taza de la guardia."""
    m = group("Planta", escena, (1.5, 1.42, S))
    cyl(m, (0, 0, 0.16), 0.15, 0.32, BARRO, 0.03, top=0.2)
    ring(m, (0, 0, 0.3), 0.2, 0.022, BARRO)
    cyl(m, (0, 0, 0.305), 0.175, 0.02, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.31))
    for i, (giro, incl, alto) in enumerate(((10, 6, 0.95), (80, 16, 0.75), (155, 13, 0.85), (230, 15, 0.65),
                                            (300, 18, 0.72))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, VERDE, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), VERDE if i % 2 else VERDE_2, n=16)
    c = group("Caja", escena, (2.05, -1.3, S), (0, 0, deg(14)))
    box(c, (0, 0, 0.2), (0.42, 0.42, 0.4), MADERA, 0.02)
    for z in (0.1, 0.3):
        box(c, (0, -0.2, z), (0.44, 0.03, 0.07), MADERA_2, 0.01)
    cyl(c, (0.05, 0.02, 0.47), 0.06, 0.14, MARFIL, 0.015, n=24, top=0.07)
    ring(c, (0.13, 0.02, 0.47), 0.04, 0.013, MARFIL, rot=FRONT)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_puerta(escena):
    puerta, hoja, cerradura, pasador, violeta, halos, cierre = hacer_puerta(escena)
    x, y, z = PASADOR_0
    graba(hoja, GIRO, lambda f: (0, 0, deg(HOJA(f))))
    graba(pasador, "location", lambda f: (x + PASADOR(f), y, z))
    graba(violeta, "scale", lambda f: (CRECE(f),) * 3)
    visible(cierre, (73, 104))
    visible(halos[0], (94, 94), (96, 96))
    visible(halos[1], (95, 95), (97, 97))
    # La cerradura tiembla con el pasador; el arco entero, con el portazo y con la embestida.
    tiembla(cerradura, (17, 21, 4), (77, 81, 4))
    tiembla(puerta, (17, 21, (0, 0.8, 0)), (27, 31, (0, 1.4, 0)), (77, 81, (0, 0.8, 0)), (88, 92, (0, 2.4, 0)))


def anima_pared(escena):
    hacer_pared(escena)
    reloj, horario, minutero = hacer_reloj(escena)
    graba(reloj, "location", lambda f: (RELOJ[0], MURO, RELOJ[1] + RELOJ_Z(f)))
    graba(horario, GIRO, lambda f: (0, deg(HORARIO(f)), 0))
    graba(minutero, GIRO, lambda f: (0, deg(MINUTERO(f)), 0))
    tiembla(reloj, (26, 31, (0, 6, 0)), (48, 56, (0, 6, 0)))
    luna = hacer_luna(escena)
    graba(luna, "location", lambda f: (LUNA_P(f)[0], MURO - 0.02, LUNA_P(f)[1]))
    farol, apagado, encendido = hacer_farol(escena)
    visible(encendido, *ENCENDIDO)
    visible(apagado, (1, 26), (73, 104))
    tiembla(farol, (4, 10, 4), (27, 31, 11), (42, 46, 3), (88, 92, 5), (119, 123, 5))


def anima_barrera(escena, giro):
    ve, barrera, riel, reja, disco, ve_d = hacer_barrera(escena, giro)
    graba(riel, "location", lambda f: (0, 0, RIEL(f)))
    graba(reja, "scale", lambda f: (1, 1, RIEL(f) - 0.33))
    graba(disco, "location", lambda f: (0, -0.22, DISCO(f)))
    tiembla(barrera, (108, 112, (1.5, 0, 0)), (119, 124, (4, 0, 0)), (126, 131, (0, 1.6, 0)))
    visible(ve_d, (126, 136))
    visible(ve, (105, 136))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.82, 0.012, NOCHE_2, 0.004, n=112)
    for r in (0.95, 1.75, 2.55):  # juntas del empedrado
        ring(escena, (0, 0, S + 0.001), r, 0.006, NOCHE_3)
    giro = cfg.get("angle", CAMERA[2]) - ESC
    anima_pared(escena)
    anima_puerta(escena)
    for sitio, banda, salto in ((AMBAR_S, AMBAR, BOTE_A), (MENTA_S, lit(mint, 0.5), BOTE_M)):
        servidor = hacer_servidor(escena, sitio, banda)
        graba(servidor, "scale", lambda f, k=salto: (1.5 - 0.5 * k(f), 1.5 - 0.5 * k(f), k(f)))
    mastil, paletas = hacer_garita(escena, giro)
    for paleta, vuelta in zip(paletas, (PALETA_1, PALETA_2)):
        graba(paleta, GIRO, lambda f, v=vuelta: (0, 0, deg(v(f))))
    tiembla(mastil, (42, 46, 5), (65, 69, 5), (119, 123, 3))
    anima_barrera(escena, giro)
    mata = hacer_contexto(escena)
    tiembla(mata, (27, 31, (3, 4, 0)), (42, 46, (3, 5, 0)), (65, 69, (4, 6, 0)), (88, 92, (3, 4, 0)),
            (119, 124, (4, 6, 0)))
    hacer_intruso(escena, INTRUSO)
    hacer_llave(escena)
    return dict(ACCIONES)
