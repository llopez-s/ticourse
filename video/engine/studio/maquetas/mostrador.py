"""El mostrador del directorio: presentarse con un nombre y una contraseña.

Una tarjeta de presentación gigante (marfil, canto de latón, dos casillas) sobre un mostrador de nogal y mostaza.
Detrás, el encargado (bigote gris, gafas, chaleco salvia) y el mueble de cajones; a la izquierda, la aplicación, un
robot de quiosco con ruedas; a la derecha, una barrera baja de latón. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  pregunta   1 el robot abre el cajón de su barriga (7): está vacío                               reposo 9-10
            11 lo cierra (14), da un bote y se asoma hacia el mostrador                           reposo 18-19
            20 se estira y toca el timbre (23); el encargado cierra su cajón y se vuelve          reposo 27-30
  presenta  31 la tarjeta sale del robot en arco y se planta en el mostrador (38)                 reposo 42-43
            44 cae una ficha, sin cadena, en la casilla de arriba (47)                            reposo 51-52
            53 cae la tira de cinco cuentas en la de abajo (56); él se ajusta las gafas (57)      reposo 59-62
  camino    63 una ficha pequeña, sin cadena, entra (67), baila y se cae al suelo (73)            reposo 75-76
            77 baja la ficha rosa con la cadena plegada y encaja a la izquierda (80)              reposo 83-84
            85 la cadena se despliega eslabón a eslabón y encaja (93)                             reposo 93-96
  acepta    97 el encargado abre el libro (103) y mira la tarjeta                                 reposo 105-106
           107 cae el visto menta (110); la tarjeta tiembla y el robot da un bote                 reposo 114-115
           116 la barrera sube con rebote y pasa Ana                                              reposo 127-130
  rechaza  131 el encargado pasa una hoja del libro (137)                                         reposo 137-138
           139 mira la tarjeta y la señala; aún no hay veredicto                                  reposo 144-146
           147 niega con la cabeza, cae el aspa coral (151), la tarjeta tiembla y resbala hasta
               el robot (158); la persona crema se para; ni la barrera ni las cuentas se mueven   reposo 159-162

La escena está girada `ESC` grados: la cámara ve el mostrador casi de frente, un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, sacude, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.0, 1.35, 22, 15)
ACCIONES = dict(pregunta=[1, 30], presenta=[31, 62], camino=[63, 96], acepta=[97, 130], rechaza=[131, 162])
# El cajón abierto de más, el robot estirado, la tarjeta en lo alto del arco, las piezas que caen al aparecer, la ficha
# suelta, la cadena a medio abrir, el visto en el aire, la barrera pasada, Ana andando, el aspa y la tarjeta de vuelta.
EXTREMOS = [7, 23, 36, 45, 54, 71, 87, 108, 121, 123, 148, 157]
# La tarjeta plantada, el nombre y la clave en su casilla, la cadena abierta, el visto puesto y el aspa ya con la
# tarjeta de vuelta. Desde 153 la tarjeta, el nombre y la clave se van 0.6 a la izquierda.
LATE_ANCHORS = {"tarjeta": 42, "nombre": 51, "clave": 59, "presenta": 42, "camino": 93, "acepta": 114, "rechaza": 159}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "tarjeta": (-0.3269, -0.3856, 1.9),  # canto izquierdo de la tarjeta, entre las dos casillas (42-152)
    "nombre": (-0.1581, -0.3498, 2.25),  # la ficha, en la casilla de arriba (51-62 y 83-152)
    "clave": (0.1665, -0.2186, 1.55),  # la cuenta del centro, en la casilla de abajo (59-152)
    "robot": (-1.3758, -1.0919, 1.704),  # la cara de la aplicación (siempre; en 159-162, 0.12 a la izquierda)
    "encargado": (0.8797, 0.7297, 1.904),  # la cara del encargado (27-162)
    "barrera": (1.803, -0.2097, 1.02),  # el poste de la barrera (siempre)
    "pregunta": (-0.785, 0.0376, 1.22),  # el timbre (siempre)
    "presenta": (0.6374, 0.004, 1.9),  # canto derecho de la tarjeta, entre las dos casillas (42-152)
    "camino": (0.3867, -0.1297, 2.25),  # el tercer eslabón de la cadena (93-152)
    "acepta": (0.174, -0.2372, 2.82),  # el visto menta (110-130)
    "rechaza": (-0.4129, -0.3619, 2.82),  # el aspa coral, con la tarjeta ya de vuelta (159-162)
    "foco": (0.8021, 0.1705, 1.5),  # entre la tarjeta y el encargado
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["rechaza"][1]
BORDES = sorted(f for tramo_ in ACCIONES.values() for f in tramo_)
ESC = 12
GIRO = CAMERA[2] - ESC  # lo que mira a la cámara, dentro de la escena

NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#94603b", "#573220"
MOSTAZA, MOSTAZA_2 = "#d3a03c", "#ad7f28"
AZUL_GRIS, AZUL_GRIS_2 = "#6f8699", "#8a9fb0"
MARFIL, CREMA = "#f7efdc", "#e9d9b8"
PETROLEO = "#0f6b6b"
SALVIA, SALVIA_2 = "#7fa893", "#5f8a75"
CIAN, ROSA, ROSA_2 = "#27bfd2", "#e79ab0", "#cf7c95"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

MESA = S + 0.72  # tapa del mostrador
SITIO = (0.1, -0.15, MESA)  # la tarjeta: origen en el centro de su base
LARGO, ALTO = 1.2, 1.6
NOMBRE_Z, CLAVE_Z = 1.17, 0.47
SELLO = (0.0, -0.12, 1.74)  # el visto o el aspa, a caballo del borde de arriba: no tapa las casillas
VUELTA = -0.6  # lo que resbala la tarjeta hacia el robot
TIMBRE = (-0.76, 0.2)
LIBRO = (1.16, 0.12, MESA + 0.015)
PASO = 0.165  # de un eslabón al siguiente
FICHA_X, FICHA_R = -0.35, 0.175
BARRERA, BRAZO_B = (1.72, -0.5), 1.04
ESCALA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
ROBOT_K = 1.12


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


def tramo(filas):
    """Función de la pose a partir de las filas de un gesto: quieta antes de la primera y después de la última."""
    d = dict(filas)
    a, b = min(d), max(d)
    return lambda f: d[max(a, min(b, f))]


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def asiento(f, toca, n, k):
    """Cuánto se aplasta una pieza que golpea en `toca` y se recompone en `n` poses."""
    t = (f - toca) / n
    return k * cos(1.5 * pi * t) * (1 - t) if 0 <= t < 1 else 0.0


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose)."""

    def __init__(self, tramo_, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.tramo, self.anda, self.manos = tramo_, anda, manos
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

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo. Entre dos gestos el brazo no se encoge: la mano da un rodeo."""
        filas = self.manos[lado]
        a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)

        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.7 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


# La tarjeta: sale del robot, se planta, tiembla con cada golpe y al final resbala de vuelta.
SALE = (-1.42, -0.98, 0.72)
_VUELO = tramo(valores_lanza(33, 38, SALE, SITIO, 0.8))
_RESBALA = tramo(valores_gesto(153, 158, 0.0, VUELTA, 0.05, 0.05))
_TALLA = pista((31, 0.16), (33, 0.16), (38, 1.0))
TEMBLORES = [tramo(valores_sacude(*t)) for t in
             ((38, 42, 3.0), (47, 51, 2.0), (67, 72, 1.6), (110, 114, 3.0), (151, 157, 4.5))]
APLASTA = ((38, 3, 0.12), (47, 3, 0.035), (56, 3, 0.035), (80, 3, 0.06), (92, 1, 0.05), (110, 3, 0.04), (151, 3, 0.04))


def carta(f):
    """(sitio, giro, escala) de la tarjeta."""
    x, y, z = _VUELO(f)
    lado = sum(t(f) for t in TEMBLORES)
    vuelo = max(0.0, min(1.0, (f - 33) / 5))
    k = sum(asiento(f, *a) for a in APLASTA)
    s = _TALLA(f)
    # Al ladearse se apoya en una esquina: sube lo justo para no hundirse en la tapa.
    z += sin(deg(abs(lado))) * LARGO / 2
    giro = (0.0, deg(lado - 14 * sin(pi * vuelo)), deg(GIRO + 24 * (1 - vuelo)))
    return (x + _RESBALA(f), y, z), giro, (s * (1 + k / 2), s, s * (1 - k))


def cae_en(f, inicio, toca, x, z, alto=2.18):
    """Sitio de una pieza que cae por delante de la tarjeta y entra en su casilla en `toca`."""
    t = max(0.0, min(1.0, (f - inicio) / (toca - inicio)))
    return x, -0.36 * (1 - max(0.0, (t - 0.6) / 0.4) ** 2), alto + (z - alto) * t * t


def aparece(f, inicio):
    return min(1.0, 0.45 + 0.3 * max(0, f - inicio))


# La ficha pequeña: entra, baila en una casilla que le queda larga y se cae al suelo, donde rebota.
_BAILA = pista((67, (-0.36, 0.0)), (69, (0.3, 34.0)), (71, (-0.12, -30.0)))
CHARCO = (-0.34, -0.78, S - MESA + 0.04)


def suelta(f):
    """(sitio, giro) de la ficha pequeña, medidos en la tarjeta."""
    if f <= 67:
        return cae_en(f, 63, 67, -0.36, NOMBRE_Z - 0.03), Z
    x, ladeo = _BAILA(f)
    if f <= 71:
        return (x, -0.03, NOMBRE_Z - 0.03 + 0.05 * abs(sin(pi * (f - 67) / 2))), (0, deg(ladeo), 0)
    t = min(1.0, (f - 71) / 2)
    bote = 0.12 if f == 74 else 0.0
    sitio = mezcla((x, -0.1, 0), (CHARCO[0], CHARCO[1], 0), t)
    return (*sitio[:2], NOMBRE_Z + (CHARCO[2] - NOMBRE_Z) * t * t + bote), (deg(-90 * t), deg(ladeo * (1 - t)), 0)


# La cadena: cuatro eslabones, cada uno con su eje en el final del anterior; plegados van en zigzag tras la ficha.
ESLABONES = [tramo(valores_gesto(a, a + 3, 180.0, 0.0, 0, 0)) for a in cadena(4, 84, 2)]

# El libro del encargado. La tapa gira sobre el lomo: 0, cerrada; -180, abierta.
TAPA = pista((1, 0.0), (97, 0.0), (98, 0.0), (103, -180.0), (130, -180.0), (162, -180.0))
HOJA_G = pista((1, 0.0), (131, 0.0), (132, 0.0), (137, -180.0), (162, -180.0))


def _borde(giro):
    return lambda f: suma(LIBRO, (0.35 * cos(deg(giro(f))), 0.14, 0.1 - 0.35 * sin(deg(giro(f)))))


CAIDA = {s: (s * 0.31, -0.06, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
APOYO = {s: (lambda f, s=s: (1.16 + s * 0.42, 0.36, MESA + 0.09)) for s in (-1, 1)}  # las manos, sobre el mostrador
E = (1.16, 0.72)
FONDO_CAJON = {s: (lambda f, s=s: (0.88 - s * 0.17, 1.1, 2.14 + 0.05 * sin(f * 1.3 + s) * (f < 9))) for s in (-1, 1)}

ENCARGADO = Guion(
    (1, FIN),
    cuerpo=((1, E), (FIN, E)),
    rumbo=((1, 190), (23, 190), (27, 300), (30, 300), (31, 318), (71, 318), (75, 336), (76, 336), (80, 318), (96, 318),
           (97, 345), (103, 345), (105, 318), (116, 318), (120, 372), (130, 372), (131, 350), (138, 350), (142, 322)),
    sube=((1, 0.2), (22, 0.2), (23, 0.2), (25, 0.3), (27, 0.2), (38, 0.2), (40, 0.26), (42, 0.2), (109, 0.2),
          (111, 0.25), (113, 0.2), (FIN, 0.2)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (-14, 0, 14)), (4, (-14, 0, 14)), (7, (-14, 0, -12)), (10, (-14, 0, -12)), (13, (-10, 8, 0)),
            (17, (-14, 0, 8)), (22, (-14, 0, 8)), (25, (-10, 0, -16)), (27, (4, 0, -8)), (30, (4, 0, -8)),
            (31, (0, 0, -8)), (33, (0, 0, -8)), (36, (-14, 0, -14)), (40, (4, 0, 0)), (44, (4, 0, 0)),
            (46, (-12, 0, 0)), (50, (12, 0, 0)), (52, (12, 0, 0)), (55, (6, 0, 0)), (58, (20, 0, 0)), (62, (20, 0, 0)),
            (63, (4, 0, 0)), (65, (-10, 0, 0)), (68, (4, 10, 4)), (70, (4, -10, -4)), (73, (28, 0, -8)),
            (76, (28, 0, -8)), (78, (-10, 0, 0)), (81, (8, 0, 0)), (84, (8, 0, 0)), (87, (8, -8, 8)), (90, (2, 6, -6)),
            (93, (16, 0, 0)), (96, (16, 0, 0)), (97, (30, 0, 0)), (102, (30, 0, 0)), (105, (0, 0, -4)),
            (107, (0, 0, -4)), (109, (-12, 0, -4)), (111, (14, 0, -4)), (114, (0, 0, -4)), (116, (0, 0, -4)),
            (120, (0, 8, 24)), (130, (0, 8, 24)), (131, (30, 0, 6)), (133, (30, 0, 14)), (137, (30, 0, -12)),
            (138, (30, 0, -12)), (142, (-2, 0, -4)), (146, (-2, 0, -4)), (148, (4, 0, 32)), (150, (4, 0, -38)),
            (152, (4, 0, 28)), (154, (4, 0, -30)), (156, (6, 0, 10)), (158, (8, -8, -4))),
    anda=(),
    manos={
        -1: ((1, "e", FONDO_CAJON[-1]), (23, "e", FONDO_CAJON[-1]), (27, "e", APOYO[-1]), (118, "e", APOYO[-1]),
             (130, "e", APOYO[-1]), (139, "e", APOYO[-1]), (142, "c", (-0.3, -0.5, 1.02)),
             (144, "c", (-0.32, -0.46, 0.96)), (147, "c", (-0.32, -0.46, 0.96)), (150, "e", APOYO[-1])),
        1: ((1, "e", FONDO_CAJON[1]), (23, "e", FONDO_CAJON[1]), (27, "c", CAIDA[1]), (30, "c", CAIDA[1]),
            (31, "e", APOYO[1]), (53, "e", APOYO[1]), (56, "c", (0.27, -0.24, 1.0)), (57, "c", (0.21, -0.2, 1.13)),
            (62, "c", (0.21, -0.2, 1.13)), (63, "e", APOYO[1]), (96, "e", APOYO[1]),
            (97, "e", _borde(TAPA)), (100, "e", _borde(TAPA)), (103, "e", APOYO[1]), (116, "e", APOYO[1]),
            (120, "c", (0.4, -0.24, 1.42)), (122, "c", (0.42, -0.24, 1.34)), (130, "c", (0.42, -0.24, 1.34)),
            (131, "e", _borde(HOJA_G)), (134, "e", _borde(HOJA_G)), (137, "e", APOYO[1])),
    },
)

ESPERA, DENTRO = (2.4, -1.15), (2.16, 0.62)
ANA = Guion(
    (97, 130),
    cuerpo=((97, ESPERA), (117, ESPERA), (118, (2.4, -1.19)), (125, DENTRO)),
    rumbo=((97, 215), (117, 215), (119, 180), (123, 180), (126, 368), (130, 368)),
    sube=((97, 0.0), (109, 0.0), (111, 0.09), (113, 0.0), (130, 0.0)),
    cabeza=((97, (-4, 0, 6)), (99, (-4, 0, 6)), (102, (-8, 10, 0)), (105, (-4, 0, 6)), (106, (-4, 0, 6)),
            (109, (-14, 0, 8)), (113, (-6, -8, 6)), (116, (-6, -8, 6)), (119, Z), (124, Z), (126, (-4, 8, 0))),
    anda=((118, 125),),
    manos={
        -1: ((97, "c", CAIDA[-1]), (107, "c", CAIDA[-1]), (111, "c", (-0.36, -0.3, 0.86)), (114, "c", CAIDA[-1])),
        1: ((97, "c", CAIDA[1]), (107, "c", CAIDA[1]), (111, "c", (0.36, -0.3, 0.86)), (114, "c", CAIDA[1]),
            (122, "c", CAIDA[1]), (125, "c", (0.44, -0.24, 1.28)), (127, "c", (0.42, -0.24, 1.2))),
    },
)

LEJOS, ANTE = (2.31, -1.52), (2.4, -1.12)
CREMA_G = Guion(
    (131, 162),
    cuerpo=((131, LEJOS), (147, LEJOS), (152, ANTE), (153, ANTE), (156, (2.38, -1.22))),
    rumbo=((131, 212), (147, 212), (149, 192), (154, 192), (158, 244)),
    sube=((131, 0.0), (162, 0.0)),
    cabeza=((131, (-4, 0, 6)), (133, (-4, 0, 6)), (136, (-8, 10, 0)), (139, (-8, 10, 0)), (143, (-6, -6, 8)),
            (147, (-6, -6, 8)), (152, (-8, 0, 0)), (156, (18, 0, 0)), (159, (22, 8, 0))),
    anda=((147, 152),),
    manos={s: ((131, "c", CAIDA[s]), (153, "c", CAIDA[s]), (156, "c", (s * 0.52, -0.3, 0.78)),
               (159, "c", (s * 0.48, -0.26, 0.66))) for s in (-1, 1)},
)

# El robot: sitio, giro, cuello, cajón y manos.
R0 = (-1.72, -0.48)
_RSITIO = pista((1, R0), (33, R0), (35, suma(R0, (-0.14, -0.05))), (38, R0), (155, R0), (157, suma(R0, (-0.17, -0.04))),
                (159, suma(R0, (-0.12, -0.02))))
_RGIRO = pista((1, 4.0), (12, 4.0), (17, 26.0))
_RALTO = pista((1, 0.0), (13, 0.0), (15, 0.12), (17, 0.0), (33, 0.0), (35, 0.06), (37, 0.0),
               (110, 0.0), (112, 0.13), (114, 0.0))
CUELLO = pista((1, 0.0), (19, 0.0), (20, -0.02), (23, 0.42), (27, 0.0), (31, 0.0),
               (33, -0.04), (38, 0.16), (42, 0.0), (77, 0.0), (80, 0.14), (83, 0.0), (139, 0.0), (141, 0.16),
               (144, 0.0))
CAJON = pista((1, 0.0), (3, 0.0), (7, 0.42), (9, 0.38), (11, 0.38), (14, 0.0), (30, 0.0), (31, 0.38), (34, 0.38),
              (38, 0.0))
RCABEZA = pista((1, (0, 0, 0)), (3, (-8, 0, 0)), (7, (20, 0, 0)), (11, (20, 0, 0)), (15, (0, 0, 6)), (18, (-4, 0, 10)),
                (20, (-4, 0, 10)), (23, (10, 0, 10)), (27, (-10, 0, 14)), (30, (-10, 0, 14)), (31, (12, 0, 0)),
                (34, (12, 0, 0)), (38, (-12, 0, 16)), (71, (-12, 0, 16)), (74, (20, 0, 26)), (77, (20, 0, 26)),
                (80, (-12, 0, 16)), (152, (-12, 0, 16)), (157, (14, 0, 22)))
# Cuánto va cada mano a su sitio: el cajón, el timbre, arriba al lanzar la tarjeta y a recibirla de vuelta.
_KCAJON = pista((1, 0.0), (3, 1.0), (14, 1.0), (17, 0.0))
_KTIMBRE = pista((1, 0.0), (19, 0.0), (21, 0.8), (22, 1.0), (24, 1.0), (27, 0.4), (30, 0.4), (31, 0.0))
_KALZA = pista((1, 0.0), (30, 0.0), (31, 0.7), (33, 0.5), (36, 1.0), (39, 0.7), (42, 0.0), (110, 0.0), (112, 0.9),
               (114, 0.0))
_KCOGE = pista((1, 0.0), (153, 0.0), (157, 1.0))
_DEDO = pista((1, 0.3), (21, 0.3), (23, 0.0), (25, 0.16))


def en_robot(p, f):
    x, y = _RSITIO(f)
    dx, dy = gira((p[0] * ROBOT_K, p[1] * ROBOT_K), _RGIRO(f))
    return x + dx, y + dy, S + _RALTO(f) + p[2] * ROBOT_K


def mano_robot(lado, f):
    p = en_robot((lado * 0.58, -0.1, 0.5), f)
    p = mezcla(p, en_robot((lado * 0.52, -0.42, 1.2), f), _KALZA(f))
    if lado < 0:
        return mezcla(p, en_robot((-0.3, -0.41 - CAJON(f), 0.4), f), _KCAJON(f))
    p = mezcla(p, (*TIMBRE, MESA + 0.25 + _DEDO(f)), _KTIMBRE(f))
    c = carta(f)[0]
    dx, dy = gira((-LARGO / 2 - 0.08, 0.0), GIRO)
    return mezcla(p, (c[0] + dx, c[1] + dy, MESA + 0.62), _KCOGE(f))


BARRA = tramo(valores_gesto(116, 123, 0.0, -80.0, 0.0, 0.12))


def barrera(f):
    """Giro del brazo de la barrera: bajada salvo desde 116 hasta el final de «acepta»."""
    return BARRA(f) if f <= ACCIONES["acepta"][1] else 0.0


def en_tarjeta(p, x=0.0):
    """Un punto de la tarjeta plantada, en la escena. `x`, lo que ha resbalado."""
    dx, dy = gira(p[:2], GIRO)
    return SITIO[0] + dx + x, SITIO[1] + dy, SITIO[2] + p[2]


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara = gira((0, -0.24), ENCARGADO.rumbo(FIN))
    escena = dict(
        tarjeta=en_tarjeta((-0.52, -0.07, 0.82)),
        nombre=en_tarjeta((FICHA_X, -0.1, NOMBRE_Z)),
        clave=en_tarjeta((0.0, -0.1, CLAVE_Z)),
        robot=en_robot((0.0, -0.3, 1.2), 100),
        encargado=(E[0] + cara[0], E[1] + cara[1], S + 0.2 + 1.12 * ESCALA),
        barrera=(BARRERA[0], BARRERA[1] - 0.08, S + 0.66),
        pregunta=(*TIMBRE, MESA + 0.14),
        presenta=en_tarjeta((0.52, -0.07, 0.82)),
        camino=en_tarjeta((FICHA_X + FICHA_R + 2.5 * PASO, -0.1, NOMBRE_Z)),
        acepta=en_tarjeta(SELLO),
        rechaza=en_tarjeta(SELLO, VUELTA),
        foco=(0.82, 0.0, MESA + 0.42),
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


def tiembla(ob, *sacudidas):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro cero, con sus claves en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, "rotation_euler", Z)
    for inicio, fin, grados in sacudidas:
        sacude(ob, inicio, fin, grados)


# Tarjeta ---------------------------------------------------------------------------------------------


def hacer_ficha(par, color, borde, r=FICHA_R):
    """Ficha redonda con una silueta de persona en relieve; mira a -y."""
    cyl(par, Z, r, 0.05, color, 0.014, FRONT, n=48)
    ring(par, (0, -0.026, 0), r - 0.018, 0.012, borde, rot=FRONT)
    ball(par, (0, -0.03, r * 0.3), (r * 0.3, 0.025, r * 0.32), PORCELANA, n=20)
    ball(par, (0, -0.03, -r * 0.35), (r * 0.52, 0.025, r * 0.34), PORCELANA, n=20)


def hacer_nombre(par, color, borde, abre=None):
    """Nombre distinguido: la ficha y, detrás, su cadena de cuatro eslabones. El origen, en el centro de la casilla."""
    f_ = group("Ficha", par, (FICHA_X, -0.02, 0))
    hacer_ficha(f_, color, borde)
    eje, x = f_, FICHA_R
    for i in range(4):
        e = group("Eslabón", eje, (x, 0.012 if i == 0 else 0, 0))
        a = group("Aro", e, (PASO / 2, 0, 0), (deg(90 if i % 2 == 0 else 38), 0, 0), (1, 0.66, 1))
        ring(a, Z, 0.098, 0.021, color)
        if abre:
            graba(e, "rotation_euler", lambda f, i=i: (0, deg(abre[i](f)), 0))
        eje, x = e, PASO


def hacer_tira(par):
    """Contraseña: tira marfil con cinco cuentas ámbar."""
    box(par, (0, 0, 0), (1.0, 0.035, 0.27), MARFIL, 0.014)
    for i in range(5):
        ball(par, (-0.38 + i * 0.19, -0.035, 0), (0.08, 0.055, 0.08), lit(amber, 0.7), n=24)


def hacer_sello(par, bien):
    """Disco grande con visto o aspa y un marco del mismo color alrededor de la tarjeta entera."""
    cyl(par, Z, 0.4, 0.09, lit(mint if bien else coral, 0.8), 0.025, FRONT, n=64)
    ring(par, (0, -0.045, 0), 0.355, 0.018, PORCELANA, rot=FRONT)
    if bien:
        line(par, [(-0.18, -0.06, 0.0), (-0.05, -0.06, -0.14), (0.2, -0.06, 0.16)], 0.042, PORCELANA)
    else:
        for a in (45, -45):
            box(par, (0, -0.055, 0), (0.48, 0.04, 0.09), PORCELANA, 0.018, (0, deg(a), 0))


def hacer_tarjeta(escena):
    """La tarjeta y todo lo que cae en ella."""
    ve = group("Tarjeta a la vista", escena)
    visible(ve, (31, FIN))
    g = group("Tarjeta", ve)
    for i, campo in enumerate(("location", "rotation_euler", "scale")):
        graba(g, campo, lambda f, i=i: carta(f)[i])
    box(g, (0, 0.012, ALTO / 2), (LARGO, 0.07, ALTO), brass(), 0.03)
    box(g, (0, -0.01, ALTO / 2), (LARGO - 0.05, 0.08, ALTO - 0.05), MARFIL, 0.03)
    for z, h in ((NOMBRE_Z, 0.46), (CLAVE_Z, 0.38)):
        box(g, (0, -0.046, z), (1.08, 0.014, h), CARA, 0.005)
        for s in (-1, 1):
            box(g, (s * 0.545, -0.062, z), (0.03, 0.04, h + 0.03), brass(), 0.01)
            box(g, (0, -0.062, z + s * h / 2), (1.12, 0.04, 0.03), brass(), 0.01)
    box(g, (0, -0.052, 0.8), (0.5, 0.01, 0.03), MOSTAZA, 0.004)

    def cayendo(nombre, inicio, toca, x, z, *tramos):
        v = group(nombre + " a la vista", g)
        visible(v, *tramos)
        h = group(nombre, v)
        graba(h, "location", lambda f: suma(cae_en(f, inicio, toca, x, z), (0, -0.075, 0)))
        graba(h, "scale", lambda f: (aparece(f, inicio),) * 3)
        return h

    hacer_ficha(cayendo("Ficha cian", 44, 47, FICHA_X, NOMBRE_Z, (44, 62)), CIAN, PORCELANA)
    hacer_nombre(cayendo("Nombre rosa", 77, 80, 0, NOMBRE_Z, (77, 130)), ROSA, ROSA_2, ESLABONES)
    hacer_nombre(cayendo("Nombre crema", 1, 2, 0, NOMBRE_Z, (131, FIN)), CREMA, MOSTAZA_2)
    hacer_tira(cayendo("Clave", 53, 56, 0, CLAVE_Z, (53, FIN)))

    v = group("Usuario a la vista", g)
    visible(v, (63, 96))
    u = group("Usuario", v)
    hacer_ficha(u, CIAN, PORCELANA, 0.15)
    graba(u, "location", lambda f: suma(suelta(f)[0], (0, -0.09 if f <= 71 else 0, 0)))
    graba(u, "rotation_euler", lambda f: suelta(f)[1])

    for bien, inicio, toca, fin in ((True, 107, 110, 130), (False, 148, 151, FIN)):
        v = group("Sello a la vista", g)
        visible(v, (inicio, fin))
        s = group("Visto" if bien else "Aspa", v)
        hacer_sello(s, bien)
        camino = tramo(valores_lanza(inicio, toca, suma(SELLO, (0.55, -1.1, 0.1)), SELLO, 0.12))
        graba(s, "location", camino)
        graba(s, "scale", lambda f, inicio=inicio: (aparece(f, inicio),) * 3)
        m = group("Marco del veredicto", g)
        visible(m, (toca, fin))
        color = lit(mint if bien else coral, 0.8)
        for q in (-1, 1):
            box(m, (q * (LARGO / 2 + 0.01), -0.02, ALTO / 2), (0.05, 0.11, ALTO + 0.05), color, 0.018)
        box(m, (0, -0.02, ALTO + 0.01), (LARGO + 0.06, 0.11, 0.05), color, 0.018)


# Mobiliario ------------------------------------------------------------------------------------------


def hacer_sala(escena):
    """Tarima, pared azul gris y mueble de cajones. Devuelve el cajón que el encargado tiene abierto."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, "#9fb0bb", 0.004, n=112)
    ring(escena, (0, 0, S + 0.002), 2.5, 0.01, brass())
    box(escena, (0, 1.9, 1.8), (4.4, 0.2, 2.88), AZUL_GRIS, 0.03)
    for x in (-2.1, 1.42, 1.78, 2.1):
        box(escena, (x, 1.795, 1.86), (0.03, 0.025, 2.6), AZUL_GRIS_2, 0.008)
    box(escena, (0, 1.88, 3.27), (4.5, 0.3, 0.08), AZUL_GRIS_2, 0.025)
    x0, y0 = -0.35, 1.52
    box(escena, (x0, y0, 1.7), (3.2, 0.5, 2.66), NOGAL_3, 0.03)
    box(escena, (x0, y0 - 0.02, 3.05), (3.32, 0.6, 0.1), NOGAL_2, 0.03)
    box(escena, (x0, y0 - 0.02, S + 0.07), (3.26, 0.54, 0.14), NOGAL_2, 0.02)
    suelto = None
    for i in range(4):
        for j in range(4):
            c = group("Cajón", escena, (x0 - 1.17 + i * 0.78, y0 - 0.26, 0.83 + j * 0.615))
            box(c, Z, (0.72, 0.05, 0.55), NOGAL, 0.02)
            box(c, (0, -0.03, 0.1), (0.3, 0.012, 0.13), CREMA, 0.005)
            cyl(c, (0, -0.05, -0.1), 0.045, 0.06, brass(), 0.012, FRONT, n=20)
            if (i, j) == (3, 2):
                suelto = c
                box(c, (0, 0.12, -0.04), (0.64, 0.22, 0.4), CREMA, 0.01)
    return suelto


def hacer_mostrador(escena):
    """Mostrador de nogal con frente mostaza, y molduras de latón. La tapa está en `MESA`."""
    x, w = 0.3, 2.5
    box(escena, (x, 0, S + 0.33), (w - 0.06, 0.76, 0.66), NOGAL, 0.025)
    for i in range(3):
        px = x + (i - 1) * 0.8
        box(escena, (px, -0.385, S + 0.37), (0.72, 0.03, 0.46), MOSTAZA, 0.014)
        box(escena, (px, -0.402, S + 0.37), (0.56, 0.015, 0.3), MOSTAZA_2, 0.006)
    box(escena, (x, 0, MESA - 0.035), (w, 0.86, 0.07), NOGAL_2, 0.025)
    box(escena, (x, -0.425, MESA - 0.035), (w - 0.06, 0.02, 0.022), brass(), 0.006)


def hacer_timbre(escena):
    """Timbre de recepción; al tocarlo se hunde el botón, tiembla y salen ondas ámbar."""
    g = group("Timbre", escena, (*TIMBRE, MESA))
    cyl(g, (0, 0, 0.02), 0.16, 0.04, NOGAL_3, 0.01, n=40)
    campana = group("Campana", g, (0, 0, 0.04))
    ball(campana, Z, (0.14, 0.14, 0.12), brass(), n=36)
    boton = group("Botón", g)
    cyl(boton, (0, 0, 0.165), 0.026, 0.05, brass(rims), 0.008, n=18)
    graba(boton, "location", lambda f: (0, 0, -0.022 if f == 23 else 0))
    tiembla(campana, (23, 27, (6, 12, 0)), (38, 42, (4, 8, 0)))
    for i in range(2):
        o = group("Onda", g, (0, 0, 0.2), (0, 0, deg(GIRO)))
        for s in (-1, 1):
            medio = 0 if s > 0 else pi
            ring(o, Z, 0.27 + 0.1 * i, 0.018, lit(amber, 1.2), a0=medio - 0.5, a1=medio + 0.5, rot=FRONT)
        visible(o, (23 + i, 23 + i), (25 + i, 25 + i))


def hacer_libro(escena):
    """Libro gordo de tapas mostaza: la tapa gira sobre el lomo y lleva detrás una hoja que también pasa."""
    g = group("Libro", escena, LIBRO)
    box(g, (0.19, 0, 0.01), (0.4, 0.5, 0.02), MOSTAZA_2, 0.006)
    box(g, (0.18, 0, 0.055), (0.35, 0.45, 0.07), MARFIL, 0.01)
    cyl(g, (0, 0, 0.05), 0.045, 0.5, MOSTAZA_2, 0.012, FRONT, n=20)
    for i in range(3):
        box(g, (0.18, 0.12 - 0.11 * i, 0.093), (0.24, 0.03, 0.006), AZUL_GRIS, 0.002)
    tapa, hoja = group("Tapa", g, (0, 0, 0.105)), group("Hoja", g, (0, 0, 0.098))
    box(tapa, (0.2, 0, 0), (0.4, 0.5, 0.022), MOSTAZA, 0.004)
    box(hoja, (0.17, 0, 0), (0.34, 0.44, 0.01), PORCELANA, 0.004)
    graba(tapa, "rotation_euler", lambda f: (0, deg(TAPA(f)), 0))
    graba(hoja, "rotation_euler", lambda f: (0, deg(HOJA_G(f)), 0))


def hacer_barrera(escena):
    """Barrera baja: poste con piloto, brazo de latón a rayas y horquilla que lo recibe."""
    x, y = BARRERA
    for px, h in ((x, 0.72), (x + BRAZO_B + 0.02, 0.5)):
        cyl(escena, (px, y, S + 0.025), 0.13, 0.05, NOGAL_3, 0.012, n=36)
        cyl(escena, (px, y, S + h / 2), 0.055, h, brass(), 0.012, n=28)
    ring(escena, (x + BRAZO_B + 0.02, y, S + 0.6), 0.075, 0.02, brass(), a0=pi, a1=2 * pi, rot=FRONT)
    b = group("Brazo de la barrera", escena, (x, y - 0.09, S + 0.62))
    cyl(b, Z, 0.085, 0.09, brass(rims), 0.016, FRONT, n=32)
    cyl(b, (BRAZO_B / 2, 0, 0), 0.05, BRAZO_B, brass(), 0.012, (0, pi / 2, 0), n=24)
    for i in range(3):
        cyl(b, (0.28 + i * 0.27, 0, 0), 0.056, 0.12, MARFIL, 0.008, (0, pi / 2, 0), n=24)
    graba(b, "rotation_euler", lambda f: (0, deg(barrera(f)), 0))
    ball(escena, (x, y, S + 0.76), 0.075, AZUL_GRIS, n=24)
    for color, tramo_ in ((mint, (117, 130)), (coral, (151, FIN))):
        luz = group("Piloto", escena, (x, y, S + 0.76))
        ball(luz, Z, 0.088, lit(color, 1.6), n=24)
        visible(luz, tramo_)


def hacer_planta(escena):
    m = group("Planta", escena, (-2.28, 0.78, S))
    cyl(m, (0, 0, 0.18), 0.16, 0.36, MOSTAZA, 0.03, top=0.21)
    mata = group("Mata", m, (0, 0, 0.35))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.2), (80, 16, 0.95), (160, 14, 1.05), (240, 17, 0.8))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.12, 0.23), HOJA if i % 2 else HOJA_2, n=16)
    tiembla(mata, (14, 18, (3, 5, 0)), (37, 42, (3, 6, 0)), (110, 114, (3, 5, 0)), (154, 159, (3, 5, 0)))


# Robot y personas ------------------------------------------------------------------------------------


def hacer_robot(escena):
    """La aplicación: quiosco de porcelana con ruedas, cajón vacío, calendario de latón, cuello y techo petróleo."""
    raiz = group("Robot", escena, Z, Z, ROBOT_K)
    graba(raiz, "location", lambda f: (*_RSITIO(f), S + _RALTO(f)))
    graba(raiz, "rotation_euler", lambda f: (0, 0, deg(_RGIRO(f))))
    box(raiz, (0, 0, 0.17), (0.78, 0.6, 0.1), CARA, 0.03)
    for s in (-1, 1):
        for y in (-0.2, 0.2):
            cyl(raiz, (s * 0.36, y, 0.1), 0.1, 0.09, ink, 0.025, (0, pi / 2, 0), n=28)
            cyl(raiz, (s * 0.41, y, 0.1), 0.045, 0.02, brass(), 0.006, (0, pi / 2, 0), n=20)
        cyl(raiz, (s * 0.45, 0, 0.84), 0.075, 0.08, CARA, 0.02, (0, pi / 2, 0), n=24)
    box(raiz, (0, 0, 0.6), (0.86, 0.66, 0.78), PORCELANA, 0.09)
    box(raiz, (0, -0.325, 0.4), (0.64, 0.02, 0.27), ink, 0.008)
    # Cajón de la barriga: bandeja de fondo oscuro, sin nada dentro.
    c = group("Cajón de la barriga", raiz, (0, -0.33, 0.4))
    graba(c, "location", lambda f: (0, -0.33 - CAJON(f), 0.4 - 0.12 * CAJON(f)))
    graba(c, "rotation_euler", lambda f: (deg(48 * CAJON(f)), 0, 0))
    box(c, (0, -0.02, -0.02), (0.66, 0.04, 0.24), NIEBLA, 0.018)
    box(c, (0, -0.05, 0.0), (0.22, 0.03, 0.035), brass(), 0.012)
    box(c, (0, 0.2, -0.11), (0.58, 0.4, 0.02), CARA, 0.006)
    for s in (-1, 1):
        box(c, (s * 0.29, 0.2, -0.04), (0.025, 0.4, 0.16), NIEBLA, 0.008)
    # Emblema de calendario.
    box(raiz, (0, -0.335, 0.76), (0.34, 0.03, 0.3), PETROLEO, 0.014)
    for i in range(6):
        box(raiz, (-0.09 + 0.09 * (i % 3), -0.355, 0.78 - 0.09 * (i // 3)), (0.062, 0.02, 0.062), brass(), 0.008)
    box(raiz, (0, -0.355, 0.87), (0.3, 0.02, 0.04), brass(), 0.008)
    cuello = group("Cuello", raiz, (0, 0, 0.98))
    graba(cuello, "location", lambda f: (0, 0, 0.98 + CUELLO(f)))
    cyl(cuello, (0, 0, -0.2), 0.12, 0.46, brass(rims), 0.012, n=32)
    h = group("Cabeza", cuello, (0, 0, 0.02))
    graba(h, "rotation_euler", lambda f: tuple(deg(v) for v in RCABEZA(f)))
    box(h, (0, 0, 0.21), (0.68, 0.5, 0.38), PORCELANA, 0.08)
    box(h, (0, -0.245, 0.21), (0.54, 0.03, 0.26), CARA, 0.04)
    for s in (-1, 1):
        ball(h, (s * 0.12, -0.262, 0.23), (0.042, 0.015, 0.055), lit(co, 1.5), n=20)
    ring(h, (0, -0.264, 0.16), 0.06, 0.011, lit(co, 1.3), a0=pi * 1.15, a1=pi * 1.85, rot=FRONT)
    box(h, (0, -0.02, 0.43), (0.88, 0.72, 0.07), PETROLEO, 0.028)
    box(h, (0, -0.01, 0.49), (0.6, 0.48, 0.07), PETROLEO, 0.028)
    ball(h, (0, 0, 0.55), 0.05, brass(), n=20)
    for s in (-1, 1):
        def hombro(f, s=s):
            return en_robot((s * 0.49, 0, 0.84), f)

        def d(f, s=s, hombro=hombro):
            return tuple(q - p for p, q in zip(hombro(f), mano_robot(s, f)))
        b = group("Brazo del robot", escena)
        cyl(b, (0, 0, -0.5), 0.05, 1.0, brass(rims), 0.01, n=20)
        graba(b, "location", hombro)
        graba(b, "rotation_euler", lambda f, d=d: apunta(d(f)))
        graba(b, "scale", lambda f, d=d: (1, 1, hypot(*d(f))))
        m = group("Mano del robot", escena)
        ball(m, Z, 0.088, PETROLEO, n=24)
        graba(m, "location", lambda f, s=s: mano_robot(s, f))


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel):
    """Persona articulada que sigue su guion. Devuelve (cuerpo, cabeza)."""
    ve = group(nombre, escena)
    visible(ve, guion.tramo)
    c = group("Cuerpo", ve, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        if guion.anda:
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(c, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return c, n


def hacer_personas(escena):
    c, n = hacer_persona(escena, ENCARGADO, "Encargado", SALVIA, MARFIL, "#a9adb0", "#e3b08c")
    box(escena, (E[0], E[1] + 0.06, S + 0.09), (0.9, 0.52, 0.18), NOGAL_2, 0.025)  # su escalón
    for s in (-1, 1):  # bigote y pajarita
        ball(n, (s * 0.055, -0.195, 0.075), (0.07, 0.035, 0.032), "#8d9296", n=20)
        box(c, (s * 0.07, -0.175, 0.86), (0.08, 0.05, 0.03), PETROLEO, 0.01, (deg(20), deg(18 * s), 0))
    for i in range(3):
        ball(c, (0, -0.205 - 0.006 * i, 0.76 - 0.1 * i), 0.017, brass(), n=12)
    gafas = group("Gafas", n)
    for s in (-1, 1):
        ring(gafas, (s * 0.08, -0.2, 0.15), 0.062, 0.011, brass(), rot=FRONT)
        box(gafas, (s * 0.165, -0.11, 0.155), (0.012, 0.17, 0.014), brass(), 0.004)
    graba(gafas, "location", pista((1, Z), (52, Z), (54, (0, -0.012, -0.035)), (56, (0, -0.012, -0.035)),
                                   (57, (0, 0, 0.012)), (59, Z)))

    c, n = hacer_persona(escena, ANA, "Ana", ROSA, ROSA, "#5a3425", "#e0a67c")
    ball(n, (0, 0.12, 0.03), (0.19, 0.11, 0.24), "#5a3425", n=28)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    ring(c, (0, 0, 0.5), 0.215, 0.024, ROSA_2)

    c, _ = hacer_persona(escena, CREMA_G, "Persona crema", CREMA, CREMA, "#4b4d55", "#be7556")
    ring(c, (0, 0, 0.905), 0.1, 0.026, AZUL_GRIS)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cajon = hacer_sala(escena)
    abre = pista((1, 0.2), (23, 0.2), (26, 0.0))
    graba(cajon, "location", lambda f: (0.82, 1.26 - abre(f), 2.06))
    hacer_mostrador(escena)
    hacer_timbre(escena)
    hacer_libro(escena)
    hacer_barrera(escena)
    hacer_planta(escena)
    hacer_robot(escena)
    hacer_tarjeta(escena)
    hacer_personas(escena)
    return dict(ACCIONES)
