"""El interruptor: una palanca enorme que abre al mundo la persiana del servidor.

Una caja de palanca amarillo señal en un muro bajo de pizarra, unida por un tubo de latón a una persiana enrollable
blanca. Detrás de la persiana, el servidor de banda menta; delante y fuera, el globo de Internet. Junto a la palanca,
una persona de jersey azul gris; de pie junto a la persiana, el travesaño que la cierra. No hay letras ni cifras.

- `tienta`: la persona agarra la palanca y la sube un tercio; la persiana sube una rendija y tiembla; ella duda mirando
  al globo, suelta, la palanca cae con rebote y la persiana baja de golpe.
- `abre`: sube la palanca entera de un empujón; la persiana se enrolla del todo y tres llaves coral salen del globo en
  arco, golpean el frente del servidor y caen al suelo.
- `precinta`: baja una tapa de marco de latón sobre la palanca, un candado menta cae y se cierra en su pasador, y el
  travesaño cruza la persiana; la persona asiente.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  tienta    1 la persona mira la palanca, da un paso, la agarra (6) y la sube un tercio (9)          reposo 10-11
           12 la persiana sube una rendija (15) y tiembla; el globo da un bote; ella duda           reposo 20-21
           22 suelta y retrocede; la palanca cae y rebota (25), la persiana baja de golpe (26)      reposo 29-32
  abre     33 se agacha y empuja: la palanca sube entera (38) y la caja tiembla                     reposo 40-41
           42 la persiana se enrolla del todo (48) y aparece el servidor; ella se aparta a mirar    reposo 50-51
           52 tres llaves salen del globo (52, 54, 56), golpean el servidor (56, 58, 60) y caen     reposo 64-68
  precinta 69 la tapa baja y encaja sobre la palanca (74); la caja tiembla; ella la sigue           reposo 78-79
           80 el pasador se cierra (83), el candado llega a la argolla (84) y echa el arco (86)     reposo 88-89
           90 el travesaño cae sobre la persiana (93) y rebota; la persona asiente                  reposo 97-100

La escena está girada `ESC` grados: la cámara ve el muro casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.2, 1.5, 18, 12)
ACCIONES = dict(tienta=[1, 32], abre=[33, 68], precinta=[69, 100])
# La palanca pasada de su tercio, la persiana pasada de la rendija, el salto del empujón, la palanca y la persiana
# pasadas de arriba, las tres llaves en lo alto de su arco, la tapa y el candado en lo más alto, y el travesaño atrás.
EXTREMOS = [9, 15, 37, 38, 48, 54, 56, 58, 71, 81, 91]
# El pomo llega a su tercio; el servidor se ve entero; la primera llave golpea; el candado echa el arco.
LATE_ANCHORS = {"tienta": 10, "servidor": 48, "abre": 56, "precinta": 86}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "palanca": (-1.484, -0.2187, 1.78),  # la caja, justo encima del eje de la palanca (siempre)
    "persiana": (0.7457, 0.8016, 2.05),  # lo alto de la persiana; abierta, su zócalo recogido (siempre)
    "servidor": (0.4633, 1.0144, 1.52),  # el frente del servidor, bajo la banda menta (15-24 la base; 48-68 entero)
    "globo": (1.8992, -1.2983, 1.18),  # el frente del globo (siempre)
    "tienta": (-1.4024, -0.7992, 1.4665),  # el pomo, subido un tercio (10-23)
    "abre": (0.4745, 0.9351, 1.02),  # donde las llaves golpean el servidor (56-63)
    "precinta": (-0.9257, -0.0241, 1.22),  # el candado, cerrado en su pasador (86-100)
    "foco": (-0.2398, 0.2692, 1.7),  # entre la caja y la persiana
}

S = 0.36  # suelo, sobre la tapa de la peana
RADIO = 2.8  # con 3.1 la peana tocaría los bordes de un encuadre de 6.2
FIN = ACCIONES["precinta"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 8  # giro de la escena en el mundo; la cámara queda 10 grados a su derecha
GIRA = "rotation_euler"

PIZARRA, PIZARRA_2, PIZARRA_3 = "#5b6577", "#454e5f", "#737e92"
SENAL, SENAL_2 = "#e8b730", "#f3cd5e"
BLANCO, BLANCO_2 = "#f6f4ee", "#dfe3e6"
TINTA, GLOBO, GLOBO_2 = "#2f4f8f", "#56607a", "#7d88a2"
JERSEY, JERSEY_2, PIEL, PELO = "#7f93ad", "#62748d", "#d9a07a", "#3b2f2f"
SUELO, SUELO_2, MARFIL, GRAFITO, AZUL = "#c3ccd8", "#a8b3c2", "#f1e7cf", "#3d4350", "#3f6fb5"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Muro: cara de delante en y = MURO; el hueco de la persiana va de HUECO[0] a HUECO[1] y sube hasta DINTEL.
MURO, GRUESO, ALTO, X0, X1 = 0.6, 0.3, 2.6, -2.28, 2.1
HUECO, DINTEL = (0.05, 1.65), 2.26
# Caja de la palanca (centro) y eje de la palanca: `PY` es el centro del buje y `LARGO`, del eje al pomo.
CX, CY, CZ = -1.35, 0.44, 1.85
PX, PY, PZ, LARGO = -1.5, 0.18, 1.66, 0.8
BAJA, TERCIO, ALTA = -50.0, -14.0, 50.0
# Tapa: origen abajo, en el centro de su plano de atrás. Ancho, fondo y alto; `TAPA_Z`, encajada.
TW, TD, TH, TAPA_Y, TAPA_Z, TAPA_SUBE = 0.6, 0.8, 1.07, 0.2, 0.85, 1.5
CANDADO, CANDADO_SUBE, TALLA = (-0.92, 0.105, 1.22), 1.8, 1.4
# Persiana: lamas en el plano y = PERS_Y; `sube` 0 cerrada, RENDIJA y ABIERTA.
PERS_X, PERS_Y, LAMAS, PASO, RENDIJA, ABIERTA = 0.85, 0.72, 12, 0.15, 0.6, 1.72
SERVIDOR, GLOBO_EN, GLOBO_Z = (0.6, 1.2), (1.7, -1.15), S + 0.75
BARRA, BARRA_L = (-0.25, 0.35, 1.4), 2.15
ESCALA = 0.8
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
R, E, ATRAS = (-2.1, -0.7), (-1.88, -0.42), (-2.05, -0.92)  # en su sitio, junto a la palanca y apartada


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def sacudida(*tramos):
    """Temblores [(inicio, fin, grados)] alrededor de cero, como función de la pose."""
    v = {}
    for a, b, grados in tramos:
        v.update(valores_sacude(a, b, grados))
    return lambda f: v.get(f, 0.0)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


# La palanca (grados sobre la horizontal), la persiana (cuánto ha subido) y lo que tiembla con ellas.
PAL = pista((1, BAJA), *valores_gesto(6, 10, BAJA, TERCIO, 0.1, 0.08), (23, TERCIO), (24, -28.0), (25, BAJA),
            (26, -40.0), (27, BAJA), (28, -46.0), (29, BAJA), (33, BAJA),
            *valores_gesto(34, 40, BAJA, ALTA, 0.06, 0.07), (68, ALTA), (69, BAJA), (100, BAJA))
SUBE = pista((1, 0.0), *valores_gesto(12, 16, 0.0, RENDIJA, 0, 0.1), (17, 0.64), (18, 0.57), (19, 0.62),
             (20, RENDIJA), (24, RENDIJA), (25, 0.42), (26, 0.0), (27, 0.07), (28, 0.0), (33, 0.0),
             *valores_gesto(42, 50, 0.0, ABIERTA, 0, 0.04), (68, ABIERTA), (69, 0.0), (100, 0.0))
TAPA = pista(*valores_gesto(69, 76, TAPA_Z + TAPA_SUBE, TAPA_Z, 0.05, 0.03))
PASADOR = pista((80, -90.0), (81, -97.0), (83, 5.0), (84, 0.0))
# El candado llega en diagonal, desde delante y arriba, para no rozar el piloto ni la placa.
CAE_CANDADO = pista(*valores_gesto(81, 85, suma(CANDADO, (0, -0.25, CANDADO_SUBE)), CANDADO, 0, 0.05))
ARCO = pista((85, 0.235), (86, 0.155), (87, 0.165))
CRUZA = pista((90, 0.0), (91, -6.0), (93, 90.0), (94, 84.0), (95, 90.0))
T_CAJA = sacudida((25, 29, 2.2), (36, 40, 2.2), (74, 78, 2.0), (84, 88, 2.0))
T_CORTINA = sacudida((16, 20, 1.6), (93, 97, 1.4))
T_SERVIDOR = sacudida((56, 60, 4.0), (58, 62, 4.0), (60, 64, 4.0))
T_MATA = sacudida((25, 29, 5.0), (46, 50, 4.0), (57, 61, 3.0), (74, 78, 3.0), (93, 97, 5.0))
BOTE = pista((26, 0.0), (27, 0.07), (28, 0.0), (38, 0.0), (39, 0.05), (40, 0.0), (93, 0.0), (94, 0.07), (95, 0.0))
GLOBO_GIRA = pista((13, 0.0), (19, 70.0), (22, 70.0), (27, 0.0), (51, 0.0), (64, 400.0), (68, 400.0), (69, 0.0))
GLOBO_BOTA = pista((15, 0.0), (17, 0.1), (19, 0.0))
GLOBO_INFLA = pista((51, 1.0), (52, 1.12), (53, 1.0), (54, 1.12), (55, 1.0), (56, 1.12), (57, 1.0))


def pomo(f):
    """Centro del pomo de la palanca en la escena."""
    a = deg(PAL(f))
    return PX, PY - LARGO * cos(a), PZ + LARGO * sin(a)


def _pomo(f):
    return suma(pomo(f), (-0.17, 0.0, -0.02))


def _bajo(f):
    return suma(pomo(f), (-0.1, -0.05, -0.17))


def estado(f):
    """El piloto de la caja: 0 cerrado, 1 a medias y 2 abierto del todo."""
    return 2 if SUBE(f) > 1.5 else 1 if SUBE(f) > 0.02 or PAL(f) > BAJA + 5 else 0


def lama(i, f):
    """Altura del centro de la lama `i` (0 es la de abajo) y si se ve: al entrar en el dintel se esconde."""
    z = S + 0.175 + i * PASO + SUBE(f)
    return z, z < DINTEL + 0.14


# Las llaves: salen del globo cada dos poses, golpean el servidor a las cuatro y caen al suelo en tres más.
LANZA, VUELO, CAIDA_LL = cadena(3, 52, 2), 4, 3
SALE = (GLOBO_EN[0] - 0.3, GLOBO_EN[1] + 0.3, GLOBO_Z + 0.2)
GOLPES = ((0.52, 0.86, 1.35), (0.7, 0.86, 1.05), (0.6, 0.86, 0.75))
# Dónde quedan: dos apoyadas en el pie del servidor (una con la anilla abajo y otra arriba) y una tumbada delante.
EN_SUELO = (((0.43, 0.637, S + 0.349), (90.0, -50.0, 90.0)), ((0.79, 0.602, S + 0.328), (90.0, 50.0, -90.0)),
            ((0.55, 0.0, S + 0.058), (90.0, 0.0, 12.0)))


def llave(i, giro):
    """(sitio, giro en grados) de la llave `i` como funciones de la pose. De canto mira a la cámara."""
    a = LANZA[i]
    sitio, tumbada = EN_SUELO[i]
    camino = dict(valores_lanza(a, a + VUELO, SALE, GOLPES[i], 0.55))
    camino.update(valores_lanza(a + VUELO, a + VUELO + CAIDA_LL, GOLPES[i], sitio, 0.1))
    vuelta = pista((a, (0.0, 0.0, giro)), (a + VUELO, (0.0, -300.0, giro)), (a + VUELO + CAIDA_LL, tumbada))
    return (lambda f: camino[min(a + VUELO + CAIDA_LL, max(a, f))]), vuelta


class Guion:
    """El papel de la persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.anda, self.manos = anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / ESCALA, dy / ESCALA, (p[2] - self.suelo(f)) / ESCALA

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + p[2] * ESCALA

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            _, tipo, p = punto
            return self.al_cuerpo(p(f), f) if tipo == "e" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
ARRIBA, ASUSTA, QUIETA = (-0.34, -0.3, 1.26), (0.5, -0.2, 1.15), (0.42, -0.24, 1.05)
MENTON, VISERA, SENALA, PULGAR, CADERA = ((0.12, -0.2, 1.02), (0.2, -0.3, 1.12), (0.3, -0.45, 0.95),
                                          (0.4, -0.38, 1.1), (-0.38, -0.14, 0.5))

PERSONA = Guion(
    cuerpo=((1, R), (2, R), (5, E), (23, E), (26, R), (32, R), (33, E), (43, E), (46, R), (54, R), (57, ATRAS),
            (68, ATRAS), (69, R), (100, R)),
    rumbo=((1, 60), (2, 60), (5, 82), (14, 82), (17, 58), (22, 58), (24, 80), (26, 72), (32, 72), (33, 82), (43, 82),
           (46, 72), (54, 72), (57, 60), (68, 60), (69, 85), (90, 85), (93, 52), (100, 52)),
    sube=((1, 0.0), (6, 0.0), (7, -0.03), (9, 0.05), (22, 0.05), (24, 0.0), (33, 0.0), (35, -0.07), (37, 0.1),
          (39, 0.0), (54, 0.0), (55, -0.04), (56, 0.1), (58, 0.0), (74, 0.0), (75, 0.06), (77, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (3, (4, 0, 40)), (5, (8, 0, 8)), (9, (-6, 0, 8)), (13, (-6, 0, 8)), (15, (-8, 0, 30)),
            (18, (-2, 12, 20)), (22, (-2, 12, 20)), (24, (12, 0, 10)), (26, (14, 0, 35)), (29, (6, 0, 30)),
            (32, (6, 0, 30)), (33, (8, 0, 6)), (35, (14, 0, 6)), (37, (-14, 0, 6)), (40, (-8, 0, 6)), (43, (-8, 0, 6)),
            (46, (-10, 0, 38)), (52, (-10, 0, 38)), (53, (-4, 0, 8)), (57, (-12, 0, 36)), (60, (-8, 8, 40)),
            (68, (-8, 8, 40)), (69, (-4, 0, 30)), (71, (-28, 0, 38)), (76, (2, 0, 38)), (81, (2, 0, 38)),
            (82, (-22, 0, 42)), (85, (4, 0, 44)), (90, (4, 0, 44)), (92, (-4, 0, 20)), (93, (0, 0, 10)),
            (94, (16, 0, 10)), (95, (-3, 0, 10)), (96, (13, 0, 10)), (97, (0, 0, 10))),
    anda=((2, 5), (23, 26), (43, 46), (54, 57)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (3, "c", CAIDA[-1]), (6, "e", _pomo), (22, "e", _pomo), (24, "c", (-0.3, -0.3, 0.8)),
             (27, "c", CAIDA[-1]), (33, "c", CAIDA[-1]), (35, "e", _bajo), (36, "e", _bajo), (37, "c", ARRIBA),
             (38, "c", ARRIBA), (40, "c", CAIDA[-1]), (54, "c", CAIDA[-1]), (57, "c", (-ASUSTA[0], *ASUSTA[1:])),
             (60, "c", (-QUIETA[0], *QUIETA[1:])), (68, "c", (-QUIETA[0], *QUIETA[1:])), (69, "c", CAIDA[-1]),
             (93, "c", CAIDA[-1]), (96, "c", CADERA), (100, "c", CADERA)),
        1: ((1, "c", CAIDA[1]), (14, "c", CAIDA[1]), (17, "c", MENTON), (22, "c", MENTON), (25, "c", CAIDA[1]),
            (54, "c", CAIDA[1]), (57, "c", ASUSTA), (60, "c", QUIETA), (68, "c", QUIETA), (69, "c", CAIDA[1]),
            (70, "c", CAIDA[1]), (72, "c", VISERA), (76, "c", VISERA), (78, "c", CAIDA[1]), (82, "c", CAIDA[1]),
            (85, "c", SENALA), (90, "c", SENALA), (93, "c", CAIDA[1]), (96, "c", PULGAR), (100, "c", PULGAR)),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    a = deg(TERCIO)
    escena = dict(
        palanca=(PX, PY - 0.19, PZ + 0.12),
        persiana=(PERS_X, PERS_Y - 0.03, 2.05),
        servidor=(SERVIDOR[0], SERVIDOR[1] - 0.26, S + 1.16),
        globo=(GLOBO_EN[0], GLOBO_EN[1] - 0.4, GLOBO_Z + 0.07),
        tienta=(PX, PY - LARGO * cos(a), PZ + LARGO * sin(a)),
        abre=(0.6, 0.86, 1.02),
        precinta=CANDADO,
        foco=(-0.2, 0.3, 1.7),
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


def visible(ob, cuando):
    """Solo se ve en las poses donde `cuando(f)`. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if cuando(f) else (HIDE,) * 3)


def ladea(ob, temblor, eje=1):
    """Temblor en grados alrededor de un eje, con el reposo en cero."""
    graba(ob, GIRA, lambda f: tuple(deg(temblor(f)) if i == eje else 0.0 for i in range(3)))


def entre(par, x, y, z, color, bisel=0.03):
    """Caja dada por sus extremos (mínimo, máximo) en cada eje."""
    return box(par, tuple((a + b) / 2 for a, b in (x, y, z)), tuple(b - a for a, b in (x, y, z)), color, bisel)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_muro(e):
    """Muro bajo de pizarra con el hueco de la persiana, albardilla clara, zócalo, juntas y el cuarto del servidor."""
    y = (MURO, MURO + GRUESO)
    entre(e, (X0, HUECO[0]), y, (S - 0.02, ALTO), PIZARRA)
    entre(e, (HUECO[1], X1), y, (S - 0.02, ALTO), PIZARRA)
    for x in ((X0 - 0.04, -0.1), (HUECO[1] + 0.14, X1 + 0.04)):
        entre(e, x, (MURO - 0.05, MURO + GRUESO + 0.05), (ALTO, ALTO + 0.07), NIEBLA, 0.02)
    for x in ((X0 - 0.02, HUECO[0] - 0.03), (HUECO[1] + 0.03, X1 + 0.02)):
        entre(e, x, (MURO - 0.04, MURO + 0.1), (S - 0.01, S + 0.2), PIZARRA_2, 0.02)
        for z in (0.82, 1.42, 2.02):  # juntas, un poco salidas
            entre(e, (x[0] + 0.04, x[1] - 0.05), (MURO - 0.009, MURO + 0.014), (z, z + 0.022), PIZARRA_3, 0.004)
    # El cuarto de detrás: fondo y costados oscuros, para que el servidor se recorte.
    entre(e, (-0.05, 1.75), (1.6, 1.66), (S - 0.015, 2.2), CARA, 0.02)
    for x in (-0.04, 1.68):
        entre(e, (x, x + 0.06), (MURO + GRUESO - 0.02, 1.62), (S - 0.012, 2.19), CARA, 0.02)


def hacer_tubo(e):
    """Tubo de latón de la caja al cajón de la persiana, con sus bridas, un poste y una abrazadera."""
    y, alto, sale = 0.57, 3.47, CZ + 1.0
    line(e, [(CX, y, sale - 0.02), (CX, y, alto - 0.12), (CX + 0.12, y, alto), (PERS_X - 0.12, y, alto),
             (PERS_X, y, alto - 0.12), (PERS_X, y, 2.7)], 0.06, brass())
    cyl(e, (CX, y, sale + 0.035), 0.1, 0.07, brass(rims), 0.015, n=32)
    cyl(e, (PERS_X, y, 2.755), 0.1, 0.07, brass(rims), 0.015, n=32)
    for x in (-0.75, 0.3):
        cyl(e, (x, y, alto), 0.082, 0.09, brass(rims), 0.012, (0, pi / 2, 0), n=32)
    cyl(e, (-0.45, y + 0.04, (ALTO + 0.07 + alto) / 2 - 0.03), 0.028, alto - ALTO - 0.13, brass(), 0.006, n=16)
    ring(e, (-0.45, y, alto), 0.075, 0.02, brass(rims), rot=(0, pi / 2, 0))


def hacer_caja(e):
    """La caja amarilla: panel, ranura, buje, palanca, remaches, bisagras, placa, piloto y franja de aviso.
    Devuelve el grupo que tiembla."""
    g = group("Caja", e, (CX, CY, CZ))
    box(g, Z, (1.3, 0.4, 2.0), SENAL, 0.06)
    box(g, (0, -0.205, 0), (1.14, 0.02, 1.84), SENAL_2, 0.01)
    x = PX - CX
    box(g, (x, -0.218, PZ - CZ), (0.26, 0.02, 1.4), GRAFITO, 0.01)
    box(g, (x, -0.229, PZ - CZ), (0.09, 0.012, 1.26), ink, 0.004)
    for z in (-0.71, -0.45, -0.19, 0.07, 0.33):  # muescas de la escala
        box(g, (x - 0.21, -0.221, z), (0.1, 0.014, 0.028), GRAFITO, 0.004)
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl(g, (sx * 0.5, -0.218, sz * 0.85), 0.035, 0.02, brass(), 0.006, FRONT, n=20)
        cyl(g, (-0.665, -0.17, sx * 0.6), 0.035, 0.24, brass(), 0.008, n=16)  # bisagras
    box(g, (0.665, -0.17, 0.0), (0.05, 0.08, 0.24), brass(), 0.012)
    for i in range(5):  # franja de aviso
        box(g, (-0.36 + i * 0.18, -0.221, 0.8), (0.07, 0.014, 0.13), GRAFITO, 0.004, (0, deg(32), 0))
    box(g, (0.4, -0.221, 0.2), (0.4, 0.014, 0.22), brass(), 0.008)  # placa con renglones
    for i, w in enumerate((0.3, 0.22, 0.26)):
        box(g, (0.4 - (0.3 - w) / 2, -0.231, 0.26 - i * 0.06), (w, 0.008, 0.02), GRAFITO, 0.003)
    ring(g, (0.43, -0.3, -0.3), 0.1, 0.016, brass(rims), rot=(0, pi / 2, 0))  # la argolla del pasador
    # Piloto: menta cerrado, ámbar a medias y coral abierto del todo.
    p = group("Piloto", g, (0.4, -0.215, 0.52))
    cyl(p, (0, -0.012, 0), 0.115, 0.03, brass(rims), 0.01, FRONT, n=36)
    ball(p, (0, -0.03, 0), (0.08, 0.035, 0.08), GRAFITO, n=24)
    for i, color in enumerate((mint, amber, coral)):
        luz = group("Piloto encendido", p, (0, -0.034, 0))
        ball(luz, Z, (0.09, 0.045, 0.09), lit(color, 1.6), n=24)
        visible(luz, lambda f, i=i: estado(f) == i)
    cyl(g, (x, PY - CY, PZ - CZ), 0.15, 0.26, brass(), 0.03, (0, pi / 2, 0), n=36)
    pal = group("Palanca", g, (x, PY - CY, PZ - CZ))
    box(pal, (0, -0.04, 0), (0.14, 0.2, 0.14), brass(rims), 0.02)
    cyl(pal, (0, -0.38, 0), 0.06, 0.7, brass(rims), 0.012, FRONT, n=24)
    cyl(pal, (0, -0.65, 0), 0.082, 0.06, brass(), 0.012, FRONT, n=24)
    ball(pal, (0, -LARGO, 0), 0.14, CARA, n=32)
    graba(pal, GIRA, lambda f: (-deg(PAL(f)), 0, 0))
    ladea(g, T_CAJA)
    return g


def hacer_tapa(caja):
    """La tapa: jaula de marco de latón con cuatro nervios, sin fondo por detrás, y el pasador en su costado."""
    ve = group("Tapa a la vista", caja)
    t = group("Tapa", ve)
    for sx in (-1, 1):
        for y in (-0.025, -TD + 0.025):
            box(t, (sx * TW / 2, y, TH / 2), (0.05, 0.05, TH), brass(), 0.01)
            ball(t, (sx * TW / 2, y, TH), 0.042, brass(), n=16)
        for z in (0.025, TH - 0.025):  # nervios
            box(t, (sx * TW / 2, -TD / 2, z), (0.036, TD - 0.1, 0.036), brass(), 0.008)
    for y, z in ((-TD + 0.025, 0.025), (-TD + 0.025, TH - 0.025), (-0.025, TH - 0.025)):
        box(t, (0, y, z), (TW - 0.05, 0.04, 0.04), brass(), 0.008)
    box(t, (TW / 2 + 0.045, -0.03, 0.7), (0.05, 0.03, 0.086), brass(rims), 0.008)
    p = group("Pasador", t, (TW / 2 + 0.08, -0.03, 0.7))
    box(p, (0.2, 0, 0), (0.44, 0.022, 0.1), brass(), 0.01)
    cyl(p, Z, 0.032, 0.05, brass(rims), 0.008, FRONT, n=16)
    graba(t, "location", lambda f: (PX - CX, TAPA_Y - CY, TAPA(f) - CZ))
    graba(p, GIRA, lambda f: (0, deg(PASADOR(f)), 0))
    visible(ve, lambda f: f >= 69)


def hacer_candado(caja):
    """Candado menta grande: cae con el arco levantado y lo echa al llegar a la argolla."""
    ve = group("Candado a la vista", caja)
    c = group("Candado", ve, Z, Z, TALLA)
    box(c, Z, (0.31, 0.11, 0.3), mint, 0.05)
    box(c, (0, 0, 0.1), (0.318, 0.118, 0.035), brass(), 0.008)
    cyl(c, (0, -0.06, -0.02), 0.035, 0.02, CARA, 0.006, FRONT, n=20)
    box(c, (0, -0.061, -0.075), (0.03, 0.014, 0.07), CARA, 0.004)
    arco = group("Arco", c)
    ring(arco, Z, 0.085, 0.03, brass(rims), a0=0, a1=pi, rot=FRONT)
    for sx in (-1, 1):
        cyl(arco, (sx * 0.085, 0, -0.045), 0.03, 0.09, brass(rims), 0.008, n=16)
    graba(c, "location", lambda f: tuple(v - o for v, o in zip(CAE_CANDADO(f), (CX, CY, CZ))))
    graba(arco, "location", lambda f: (0, 0, ARCO(f)))
    visible(ve, lambda f: f >= 81)


def hacer_persiana(e):
    """Cajón blanco con polea, guías, doce lamas y el zócalo con su asa. La cortina tiembla desde arriba."""
    entre(e, (HUECO[0] - 0.12, HUECO[1] + 0.12), (MURO - 0.1, MURO + GRUESO + 0.03), (2.22, 2.72), BLANCO, 0.05)
    for x in (0.12, 1.58):
        entre(e, (x - 0.03, x + 0.03), (MURO - 0.118, MURO - 0.09), (2.21, 2.73), brass(), 0.008)
    polea = group("Polea", e, (PERS_X, MURO - 0.12, 2.47))
    cyl(polea, Z, 0.16, 0.05, brass(), 0.012, FRONT, n=40)
    box(polea, (0, -0.034, 0), (0.26, 0.03, 0.04), GRAFITO, 0.006)
    box(polea, (0, -0.03, 0), (0.04, 0.03, 0.26), GRAFITO, 0.006)
    cyl(polea, (0.11, -0.05, 0), 0.028, 0.06, CARA, 0.008, FRONT, n=16)
    graba(polea, GIRA, lambda f: (0, -SUBE(f) / 0.16, 0))
    for x in (HUECO[0], HUECO[1] - 0.07):  # guías
        entre(e, (x, x + 0.07), (PERS_Y - 0.05, PERS_Y + 0.05), (S - 0.01, DINTEL), brass(rims), 0.012)
    cortina = group("Cortina", e, (PERS_X, PERS_Y, DINTEL))
    for i in range(LAMAS):
        g = group("Lama", cortina)
        box(g, Z, (1.5, 0.05, PASO - 0.008), BLANCO if i % 2 else BLANCO_2, 0.02)
        graba(g, "location", lambda f, i=i: (0, 0, lama(i, f)[0] - DINTEL))
        visible(g, lambda f, i=i: lama(i, f)[1])
    z = group("Zócalo", cortina)
    box(z, Z, (1.5, 0.08, 0.1), GRAFITO, 0.02)
    box(z, (0, -0.07, 0.0), (0.3, 0.03, 0.03), brass(), 0.01)
    for sx in (-1, 1):
        box(z, (sx * 0.13, -0.05, 0.0), (0.03, 0.04, 0.022), brass(), 0.006)
    graba(z, "location", lambda f: (0, 0, S + 0.05 + SUBE(f) - DINTEL))
    ladea(cortina, T_CORTINA)


def hacer_travesano(e):
    """El travesaño: de pie en su bisagra, sujeto por una pinza, cae hasta el gancho del otro lado."""
    x, y, z = BARRA
    entre(e, (x - 0.09, x + 0.09), (y + 0.035, MURO + 0.01), (z - 0.08, z + 0.08), brass(rims), 0.02)
    entre(e, (x - 0.1, x + 0.1), (y + 0.035, MURO + 0.01), (2.42, 2.49), brass(rims), 0.015)
    b = group("Travesaño", e, BARRA)
    box(b, (0, 0, BARRA_L / 2 - 0.03), (0.1, 0.06, BARRA_L + 0.06), GRAFITO, 0.02)
    for h in (0.5, 1.0, 1.5, BARRA_L - 0.03):
        box(b, (0, 0, h), (0.108, 0.068, 0.07), brass(), 0.01)
    cyl(b, (0, -0.045, 0), 0.05, 0.04, brass(), 0.01, FRONT, n=20)
    graba(b, GIRA, lambda f: (0, deg(CRUZA(f)), 0))
    gx = x + BARRA_L - 0.12  # gancho en el machón de la derecha
    entre(e, (gx - 0.1, gx + 0.1), (MURO - 0.03, MURO + 0.01), (z - 0.16, z + 0.14), brass(), 0.01)
    entre(e, (gx - 0.08, gx + 0.08), (y - 0.07, MURO - 0.02), (z - 0.1, z - 0.054), brass(), 0.01)
    entre(e, (gx - 0.07, gx + 0.07), (y - 0.074, y - 0.034), (z - 0.06, z + 0.06), brass(), 0.01)


def hacer_servidor(e):
    """Servidor de porcelana con frente azul tinta, tres ranuras, banda menta y piloto doble. Tiembla desde su pie."""
    g = group("Servidor", e, (*SERVIDOR, S))
    box(g, (0, 0, 0.75), (0.55, 0.5, 1.5), PORCELANA, 0.04)
    box(g, (0, -0.253, 0.64), (0.47, 0.02, 1.12), TINTA, 0.012)
    box(g, (0, 0, 1.32), (0.57, 0.52, 0.2), mint, 0.02)
    for i in range(3):
        box(g, (0, -0.266, 0.82 - i * 0.2), (0.36, 0.012, 0.06), NIEBLA, 0.005)
    cyl(g, (0, -0.266, 1.05), 0.085, 0.02, brass(rims), 0.006, FRONT, n=28)
    for color, cuando in ((mint, lambda f: not 57 <= f <= 68), (coral, lambda f: 57 <= f <= 68)):
        luz = group("Piloto", g, (0, -0.276, 1.05))
        ball(luz, Z, (0.065, 0.03, 0.065), lit(color, 1.8), n=20)
        visible(luz, cuando)
    ladea(g, T_SERVIDOR)


def hacer_globo(e):
    """Globo de Internet gris pizarra con dos meridianos de latón, sobre su pie. Gira, bota y se hincha."""
    pie = group("Globo", e, (*GLOBO_EN, S))
    cyl(pie, (0, 0, 0.035), 0.27, 0.07, CARA, 0.02, n=40)
    cyl(pie, (0, 0, 0.09), 0.16, 0.05, brass(), 0.012, n=32)
    cyl(pie, (0, 0, 0.22), 0.045, 0.24, brass(), 0.01, n=20)
    eje = group("Eje", pie, (0, 0, GLOBO_Z - S), (0, deg(16), 0))
    cyl(eje, (0, 0, 0.47), 0.03, 0.06, brass(), 0.008, n=16)
    g = group("Esfera", eje)
    ball(g, Z, 0.45, GLOBO, n=48)
    ring(g, Z, 0.456, 0.016, brass(), rot=FRONT)
    ring(g, Z, 0.456, 0.016, brass(), rot=(pi / 2, 0, pi / 2))
    for a, h in ((40, 0.12), (160, -0.1), (275, 0.2)):  # manchas sin forma de país
        m = ball(g, (0.43 * cos(deg(a)), 0.43 * sin(deg(a)), h), (0.05, 0.19, 0.15), GLOBO_2, n=20)
        m.rotation_euler = (0, 0, deg(a))
    graba(pie, "location", lambda f: (*GLOBO_EN, S + GLOBO_BOTA(f)))
    graba(eje, "scale", lambda f: (GLOBO_INFLA(f),) * 3)
    graba(g, GIRA, lambda f: (0, 0, deg(GLOBO_GIRA(f))))


def hacer_llaves(e, giro):
    """Tres llaves coral grandes: anilla, caña y dos dientes."""
    for i in range(3):
        ve = group("Llave a la vista", e)
        g = group("Llave", ve, Z, Z, 1.2)
        ring(g, (-0.22, 0, 0), 0.12, 0.04, coral, rot=FRONT)
        box(g, (0.11, 0, 0), (0.45, 0.05, 0.06), coral, 0.015)
        for x, h in ((0.2, 0.1), (0.3, 0.07)):
            box(g, (x, 0, -0.025 - h / 2), (0.055, 0.04, h), coral, 0.012)
        sitio, vuelta = llave(i, giro)
        graba(g, "location", sitio)
        graba(g, GIRA, lambda f, vuelta=vuelta: tuple(deg(v) for v in vuelta(f)))
        visible(ve, lambda f, i=i: LANZA[i] <= f <= ACCIONES["abre"][1])


def hacer_persona(e, guion):
    """Persona de jersey azul gris, articulada, que sigue su guion."""
    raiz = group("Persona", e)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRA, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, JERSEY)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, JERSEY, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, JERSEY_2, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        graba(b, GIRA, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, JERSEY, 0.08, top=0.18)
    cyl(c, (0, 0, 0.47), 0.226, 0.06, JERSEY_2, 0.014)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRA, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, GIRA, lambda f: tuple(deg(v) for v in guion.cabeza(f)))


def hacer_contexto(e):
    """Una planta sobre el machón, que se cimbrea, y una caja de herramientas en el suelo, que da un bote."""
    m = group("Planta", e, (1.93, MURO + GRUESO / 2, ALTO + 0.07))
    cyl(m, (0, 0, 0.1), 0.1, 0.2, CELESTE, 0.02, top=0.14, n=32)
    ring(m, (0, 0, 0.19), 0.138, 0.018, CELESTE)
    cyl(m, (0, 0, 0.193), 0.125, 0.012, GRAFITO, 0.003, n=24)
    mata = group("Mata", m, (0, 0, 0.2))
    ramas = ((10, 5, 0.5), (80, 20, 0.4), (150, 16, 0.44), (225, 22, 0.34), (300, 24, 0.3))
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.011, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.075, 0.12), HOJA if i % 2 else HOJA_2, n=16)
    graba(mata, GIRA, lambda f: (deg(0.5 * T_MATA(f)), deg(T_MATA(f)), 0))
    c = group("Herramientas", e, (-1.15, -1.4, S), (0, 0, deg(-14)))
    box(c, (0, 0, 0.1), (0.5, 0.26, 0.2), AZUL, 0.03)
    box(c, (0, 0, 0.212), (0.52, 0.28, 0.035), CARA, 0.012)
    box(c, (0, -0.134, 0.14), (0.08, 0.016, 0.07), brass(), 0.008)
    ring(c, (0, 0, 0.225), 0.09, 0.016, brass(), a0=0, a1=pi, rot=FRONT)
    graba(c, "location", lambda f: (-1.15, -1.4, S + BOTE(f)))


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(e, (0, 0, S - 0.006), 2.38, 0.012, SUELO, 0.004, n=112)
    for i in range(7):  # juntas del suelo, por delante del muro
        y = -2.1 + i * 0.4
        medio = (2.34 ** 2 - y ** 2) ** 0.5
        entre(e, (-medio, medio), (y - 0.008, y + 0.008), (S - 0.002, S + 0.003), SUELO_2, 0.001)
    hacer_muro(e)
    hacer_tubo(e)
    caja = hacer_caja(e)
    hacer_tapa(caja)
    hacer_candado(caja)
    hacer_persiana(e)
    hacer_travesano(e)
    hacer_servidor(e)
    hacer_globo(e)
    hacer_llaves(e, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_persona(e, PERSONA)
    hacer_contexto(e)
    return dict(ACCIONES)
