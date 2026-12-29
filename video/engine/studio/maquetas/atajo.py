"""Mientras quede un camino directo: el atajo que rodea la torre, y cómo se le cierra el paso.

Un jardín de baldosas crema entre setos y cipreses verde oscuro. Del arco de entrada, a la izquierda, salen dos caminos
hasta dos servidores, a la derecha: el ancho, de losas, pasa por la torre turquesa del centro y se bifurca; el atajo,
de piedras redondas, la rodea por delante. La planta está girada el ángulo de la cámara, así que la torre y los
servidores la miran de frente. Fuera de los caminos, una regadera y un arbolito en su maceta. Sin letras.

- `rodea`: el intruso entra por el arco, mira la torre (cuya linterna vigila el otro lado), toma el atajo de puntillas
  y pincha con su llave coral el servidor de banda ámbar, que bota y pasa a piloto coral.
- `cierra`: del atajo brotan tres verjas de latón; sobre cada servidor baja una compuerta, un cerco de barrotes cuyo
  único hueco mira a la torre; las losas del camino ancho se levantan en cadena y la linterna se vuelve al frente.
- `prueba`: la persona de Informática toma el atajo a propósito, choca con la primera verja y rebota; la empuja con la
  mano, lo apunta en su tablilla y sobre la verja salta un disco menta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  rodea   1 entra por el arco hasta el cruce (5) y vuelve la cabeza hacia la torre (7); la linterna barre  reposo 9-10
         11 de puntillas por el atajo hasta delante de la torre (17); la linterna barre al otro lado       reposo 19-20
         21 sigue de puntillas (25), toma impulso (26) y pincha el servidor (27): bota, piloto coral (28)  reposo 31-34
  cierra 35 tres verjas brotan en cadena (35, 37 y 39; se pasan de altas en 38, 40 y 42)                   reposo 43-44
         45 las dos compuertas caen sobre los servidores (golpes en 49 y 50), que dan un respingo          reposo 52-54
         55 las losas del camino ancho saltan en cadena (55-62) y la linterna gira al frente (56-62)       reposo 64-68
  prueba 69 Informática anda por el atajo (70-73), choca con la verja (74) y rebota de espaldas (77)       reposo 79-80
         81 se acerca (83), empuja la verja, que tiembla, levanta la tablilla (86) y apunta (86-88)        reposo 89-90
         91 el disco menta salta sobre la verja (95); ella lo mira y levanta el brazo; otra verja vibra    reposo 96-100
"""

from bisect import bisect_right
from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, golpe, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.6, 1.25, -22, 28)
ACCIONES = dict(rodea=[1, 34], cierra=[35, 68], prueba=[69, 100])
# El bote del servidor y la llave en alto; las tres verjas pasadas de altas; las compuertas en el aire; la ola de
# losas; lo alto del rebote; la verja empujada y el disco pasado de alto.
EXTREMOS = [28, 30, 38, 40, 42, 46, 57, 75, 84, 94]
# La verja del medio y la primera, ya brotadas; la compuerta del servidor ámbar, ya en el suelo.
LATE_ANCHORS = {"verja": 41, "cierra": 52, "prueba": 39}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "arco": (-1.6376, 1.6862, 2.06),  # el hueco del arco de entrada (siempre)
    "torre": (0.0482, 0.5198, 3.02),  # la linterna de la torre (siempre; gira en 3-27, 56-62 y 71-76)
    "camino": (0.8549, 0.1939, 0.46),  # losa del camino ancho al salir de la torre, donde se bifurca (salta en 57-59)
    "verja": (-1.2494, -0.9693, 1.26),  # remate de la verja del medio (37-100)
    "servidor": (1.7057, -1.5175, 1.72),  # banda ámbar del servidor al que llega el atajo (siempre; bota en 28)
    "rodea": (-0.6003, -1.7528, 1.11),  # el atajo, delante de la torre, a la altura del pecho (el intruso, en 17-21)
    "cierra": (1.3889, -1.1004, 1.06),  # el hueco de la compuerta del servidor ámbar, hacia la torre (52-100)
    "prueba": (-1.5575, -0.0266, 1.26),  # remate de la primera verja (35-100; choque en 74 y disco encima en 91-100)
    "foco": (-0.1765, -0.0365, 1.56),  # frente de la torre, sobre la puerta
}

S = 0.36  # suelo: el césped, sobre la tapa de la peana
FIN = ACCIONES["prueba"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"
MIRA = CAMERA[2]  # la planta entera está girada este ángulo: su eje -y mira a la cámara

CESPED, ORLA, BALDOSA, PIEDRA = "#8fb893", "#6f9c78", "#f3e8cc", "#e3d3ad"
SETO, SETO_2, BARRO, MADERA = "#2f5d4a", "#3f7a5c", "#c9775a", "#c99f68"
TURQUESA, TURQUESA_2, TINTA, MARFIL = "#1f7a78", "#175f5e", "#2f4f8f", "#f7efdc"
CARBON, CARBON_2, SOMBRA = "#3a3f4a", "#2b2f38", "#1d2027"
OCRE, MONO, PIEL = "#c98f3a", "#5a3425", "#e0a67c"

# Planta, en el sistema de la escena: x a la derecha de la imagen, y hacia el fondo.
ARCO, PASO = (-2.15, 0.95), (0.6, -0.8)  # centro del arco y dirección en que se cruza
CRUCE = (-1.75, 0.417)  # donde el atajo se separa del camino ancho
TORRE = (-0.15, 0.5)
SITIO = dict(menta=(1.75, 1.2), ambar=(2.15, -0.5))
BANDA = dict(menta=mint, ambar=amber)
ATAJO = (CRUCE, (-1.6, -0.3), (-1.25, -0.95), (-0.65, -1.5), (0.1, -1.85), (0.85, -1.9), (1.4, -1.65), (1.88, -1.15))
PIEDRAS, PRIMERA, CADA_PIEDRA, VERJA_TRAS = 14, 0.58, 0.335, (1, 4, 12)  # cada verja brota entre dos piedras
BROTAN, CRECE = cadena(3, 35, 2), 4
CAEN, CAIDA, MEDIA = dict(menta=45, ambar=46), 6, 0.45  # compuertas: arranque, duración y media anchura
OLA, TOQUE, SALE = 54, 27, 91  # primera losa que salta; la llave toca el servidor; sale el disco

ESCALA = 0.76  # las personas miden 1.05
HOMBRO, BRAZO, LLAVE = (0.24, -0.02, 0.86), 0.43, 0.5
CAIDA_MANO = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
SETOS = (56, 68, 80, 92, 104, 116, 128, 140, 178, 189)  # ángulo de cada tramo de seto, a 2.68 del centro
CIPRESES = ((60, 2.35, 0.22), (74, 3.0, 0.27), (114.4, 3.0, 0.27), (130, 2.35, 0.22))  # ángulo, alto y radio
MACETA = (-2.3, -1.0)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def polar(r, grados):
    return r * cos(deg(grados)), r * sin(deg(grados))


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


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


def tabla(inicios, *tramos):
    """Función de la pose: en cada corte vale `inicios` (un valor, o uno por acción); cada tramo [(pose, valor)] manda
    en sus poses y su último valor aguanta hasta el tramo siguiente o hasta el corte."""
    v = {a: inicios[n] if isinstance(inicios, dict) else inicios for n, (a, _) in ACCIONES.items()}
    for tramo in tramos:
        v.update(dict(tramo))
    poses = sorted(v)
    return lambda f: v[poses[bisect_right(poses, f) - 1]]


def temblor(*tramos):
    """Función de la pose: giro añadido, en radianes, por las sacudidas [(inicio, fin, (gx, gy, gz))]."""
    v = {}
    for a, b, grados in tramos:
        v.update({f: tuple(deg(g) for g in giro) for f, giro in valores_sacude(a, b, grados)})
    return lambda f: v.get(f, Z)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def mira(a, b):
    """Rumbo, en grados, de quien está en `a` y mira hacia `b`."""
    return degrees(atan2(b[0] - a[0], a[1] - b[1]))


def cotas(ruta):
    """Distancia recorrida al llegar a cada punto de una ruta."""
    total = [0.0]
    for a, b in zip(ruta, ruta[1:]):
        total.append(total[-1] + hypot(*resta(b, a)))
    return total


def en_ruta(ruta, s):
    """Punto de la ruta a la distancia `s` de su principio."""
    for a, b in zip(ruta, ruta[1:]):
        d = hypot(*resta(b, a))
        if s <= d:
            return mezcla(a, b, max(0.0, s) / d)
        s -= d
    return ruta[-1]


def rumbo_ruta(ruta, s):
    """Rumbo de quien recorre la ruta, suavizado en las esquinas."""
    return mira(en_ruta(ruta, s - 0.25), en_ruta(ruta, s + 0.25))


def frente(nombre, lado, alto, fuera=0.268):
    """Punto del frente de un servidor: `lado` a lo ancho y `alto` sobre el suelo."""
    x, y = SITIO[nombre]
    return x + lado, y - fuera, S + alto


def _verja(k):
    """(x, y, giro) de la verja que brota tras la piedra k: cruzada en el atajo."""
    s = PRIMERA + CADA_PIEDRA * (k + 0.5)
    return (*en_ruta(ATAJO, s), mira(en_ruta(ATAJO, s - 0.1), en_ruta(ATAJO, s + 0.1)))


VERJAS = [_verja(k) for k in VERJA_TRAS]
# Camino ancho: (x, y, giro, forma, turno en la ola). Del arco al cruce, a la torre, y de la torre a cada servidor.
LOSAS = [(ARCO[0] + 0.05 * PASO[0], ARCO[1] + 0.05 * PASO[1], -53.13, "portal", 0), (*CRUCE, 0, "rotonda", 1),
         (-1.2, 0.46, 0, "losa", 2), (-0.95, 0.49, 0, "losa", 3), (0.72, 0.5, 0, "umbral", 5)]
LOSAS += [(*mezcla((1.05, 0.92), (1.2, 1.12), i), 53.13, "rama", 6 + i) for i in range(2)]
LOSAS += [(*mezcla((1.1, 0.14), (1.6, -0.4), i / 3), -47, "rama", 6 + i) for i in range(4)]
FORMAS = dict(portal=(0.28, 0.66, 0.04), losa=(0.24, 0.7, 0.04), rama=(0.24, 0.44, 0.04), umbral=(0.36, 0.7, 0.05))
ROTONDA = 0.42


def salta_losa(turno):
    """Función de la pose: (altura, cabeceo en grados) de una losa del camino ancho en la ola de `cierra`."""
    f0 = OLA + (turno + 1) // 2
    v = {f0 + 1: (0.24, 10.0), f0 + 2: (0.09, -5.0)}
    return lambda f: v.get(f, (0.0, 0.0))


def vida(nombre):
    """Función de la pose: (altura, forma) de un servidor. Lo que no está apuntado es reposo."""
    llega = OLA + (max(t for *_, forma, t in LOSAS if forma == "rama") + 1) // 2 + 2 - (nombre == "menta")
    toca = golpe(CAEN[nombre], CAEN[nombre] + CAIDA) + 1
    v = {toca: (0.09, (1, 1, 1)), llega: (0.1, (1, 1, 1)), llega + 1: (0.0, (1.05, 1.05, 0.93))}
    if nombre == "ambar":  # bote al pincharlo la llave
        v.update({TOQUE + 1: (0.2, (1, 1, 1)), TOQUE + 2: (0.0, (1.05, 1.05, 0.92))})
    return lambda f: v.get(f, (0.0, (1, 1, 1)))


class Guion:
    """El papel de una persona: dónde está, a dónde mira, cuánto se inclina y a dónde van sus manos en cada pose.

    Todo son funciones de la pose. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función
    de la pose); el brazo apunta hacia él y se estira lo justo para tocarlo."""

    def __init__(self, tramos, cuerpo, rumbo, sube, talla, tumba, cabeza, anda, salta, manos, paso=3):
        self.tramos, self.anda, self.salta, self.manos, self.paso = tramos, anda, salta, manos, paso
        self.cuerpo, self.rumbo, self.sube, self.talla, self.tumba = cuerpo, rumbo, sube, talla, tumba
        self.cabeza = cabeza

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Un paso cada `paso` poses; en un salto, una zancada en el aire."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / self.paso, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
        for a, b in self.salta:
            if a < f < b:
                return 30 * sin(pi * (f - a) / (b - a)), 0.0
        return 0.0, 0.0

    def suelo(self, f):
        """Altura de los pies: al inclinarse o dar la zancada sube lo justo para no hundir la puntera."""
        a = deg(abs(self.marcha(f)[0]))
        puntera = 0.165 * abs(sin(deg(self.tumba(f)))) + max(0.0, 0.165 * sin(a) - 0.48 * (1 - cos(a)))
        return S + self.sube(f) + self.marcha(f)[1] + ESCALA * puntera

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        dy, dz = gira((dy, p[2] - self.suelo(f)), -self.tumba(f))
        return dx / ESCALA, dy / ESCALA, dz / ESCALA / self.talla(f)

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        py, pz = gira((p[1] * ESCALA, p[2] * ESCALA * self.talla(f)), self.tumba(f))
        dx, dy = gira((p[0] * ESCALA, py), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + pz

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
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)

    def en_mano(self, lado, f):
        return self.a_la_escena(self.mano(lado, f), f)


# El intruso: del arco al cruce, de puntillas por el atajo hasta delante de la torre y luego hasta el servidor ámbar.
RUTA = ((ARCO[0] - 0.45 * PASO[0], ARCO[1] - 0.45 * PASO[1]), *ATAJO[:-2], (1.2, -1.74), (1.43, -1.49))
COTA = cotas(RUTA)
AVANCE = pista((1, 0.0), (5, COTA[1]), (11, COTA[1]), (17, COTA[5]), (21, COTA[5]), (25, COTA[-1]))
DIANA = frente("ambar", -0.15, 0.72)
ENCARA = pista((25, rumbo_ruta(RUTA, COTA[-1])), (26, mira(RUTA[-1], DIANA)))
PORTA, ALZA, UP = (0.3, -0.22, 0.8), (0.36, -0.12, 1.28), (0.05, 0.0, 1.0)
SIGILO = {1: (0.26, -0.3, 0.95), -1: (-0.3, -0.26, 0.9)}  # las manos recogidas delante, de puntillas


def _pica(f):
    """La mano del intruso cuando la punta de la llave toca la diana: en la recta del hombro a la diana."""
    d = resta(DIANA, INTRUSO.a_la_escena(HOMBRO, TOQUE))
    return tuple(t - LLAVE * c / hypot(*d) for t, c in zip(DIANA, d))


INTRUSO = Guion(
    ((1, 34),),
    cuerpo=lambda f: en_ruta(RUTA, AVANCE(f)),
    rumbo=lambda f: ENCARA(f) if f >= 25 else rumbo_ruta(RUTA, AVANCE(f)),
    sube=lambda f: 0.0,
    talla=pista((1, 1.0), (5, 1.0), (7, 0.92), (17, 0.92), (18, 0.86), (19, 0.92), (25, 0.92), (26, 0.86), (27, 1.03),
                (29, 1.0)),
    tumba=pista((1, 6.0), (5, 6.0), (7, 12.0), (17, 12.0), (18, 4.0), (19, 12.0), (25, 12.0), (26, -8.0), (27, 12.0),
                (29, 0.0)),
    # Mira al frente, vuelve la cabeza hacia la torre en el cruce y otra vez al pasarle por delante, y al final arriba.
    cabeza=pista((1, (0, 0, 0)), (5, (0, 0, 0)), (7, (-8, 0, 58)), (11, (-8, 0, 58)), (12, (0, 0, 0)), (13, (0, 0, 0)),
                 (15, (-10, 0, 62)), (17, (0, 0, 0)), (18, (0, 0, -42)), (19, (0, 0, 0)), (25, (0, 0, 0)),
                 (27, (6, 0, 0)), (30, (-14, 0, 0))),
    anda=((1, 5), (11, 17), (21, 25)),
    salta=(),
    manos={
        1: ((1, "c", PORTA), (5, "c", PORTA), (7, "c", SIGILO[1]), (25, "c", SIGILO[1]), (26, "c", (0.36, 0.12, 0.92)),
            (27, "e", _pica), (28, "e", _pica), (30, "c", ALZA)),
        -1: ((1, "c", CAIDA_MANO[-1]), (5, "c", CAIDA_MANO[-1]), (7, "c", SIGILO[-1]), (11, "c", SIGILO[-1]),
             (14, "c", (-0.42, -0.1, 1.0)),
             (17, "c", SIGILO[-1]), (25, "c", SIGILO[-1]), (27, "c", (-0.44, 0.2, 0.7)), (30, "c", CAIDA_MANO[-1])),
    },
    paso=2,
)
_LLAVE = ((1, UP), (26, UP), (27, None), (28, None), (30, UP))


def llave(f):
    """Hacia dónde apunta la llave: arriba cuando la lleva y, al pinchar, de la mano a la diana."""
    def rumbo(v, g):
        return resta(DIANA, INTRUSO.en_mano(1, g)) if v is None else v
    for (f0, a), (f1, b) in zip(_LLAVE, _LLAVE[1:]):
        if f0 <= f <= f1:
            d0, d1 = rumbo(a, f0), rumbo(b, f1)
            return d0 if f == f0 else d1 if f == f1 else mezcla(d0, d1, suave((f - f0) / (f1 - f0)))
    return rumbo(_LLAVE[-1][1], _LLAVE[-1][0])


# Informática. Sale del cruce (H0), choca ante la primera verja (H1), rebota hasta H2 y vuelve a acercarse (H3).
V1, RUMBO_1 = VERJAS[0][:2], VERJAS[0][2]
H0, (H1, H2, H3) = CRUCE, (tuple(v - d * c for v, c in zip(V1, gira((0, -1), RUMBO_1))) for d in (0.25, 0.66, 0.36))
BOTE = valores_lanza(74, 77, (*H1, 0.0), (*H2, 0.0), 0.2)
# La tablilla va en la mano izquierda, casi tumbada; la derecha empuja la verja y luego apunta sobre el papel.
LLEVA, ESCRIBE = (-0.26, -0.18, 0.56), (-0.14, -0.3, 0.7)
PLUMA = ((0.1, -0.44, 0.82), (0.0, -0.4, 0.8), (0.1, -0.36, 0.82))


def _baranda(f):
    """El larguero de arriba de la primera verja, por el lado de quien llega."""
    return (*mezcla(V1, H1, 0.24), S + 0.81)


INFORMATICA = Guion(
    ((69, FIN),),
    cuerpo=pista((69, H0), (70, H0), (73, H1), *[(f, p[:2]) for f, p in BOTE], (81, H2), (83, H3)),
    rumbo=pista((69, mira(H0, H1)), (72, mira(H0, H1)), (74, RUMBO_1), (84, RUMBO_1), (86, RUMBO_1 - 14),
                (91, RUMBO_1 - 14), (93, RUMBO_1)),
    sube=pista((69, 0.0), *[(f, p[2]) for f, p in BOTE]),
    talla=pista((69, 1.0), (73, 1.0), (74, 0.94), (75, 1.03), (77, 0.9), (79, 1.0)),
    tumba=pista((69, 0.0), (70, 6.0), (73, 10.0), (74, 16.0), (75, -14.0), (76, -18.0), (77, -8.0), (79, 0.0),
                (81, 0.0), (83, 8.0), (85, 0.0)),
    # Mira la verja, da un respingo, mira la tablilla mientras apunta y al final levanta la vista al disco.
    cabeza=pista((69, (0, 0, 0)), (73, (4, 0, 0)), (74, (10, 0, 0)), (76, (-16, 0, 0)), (79, (0, 0, 0)),
                 (81, (0, 0, 0)), (83, (6, 0, 0)), (86, (16, 0, 0)), (88, (16, 0, 0)), (89, (0, 0, 0)), (91, (0, 0, 0)),
                 (93, (-20, 0, 0))),
    anda=((70, 74), (81, 83)),
    salta=((74, 77),),
    manos={
        1: ((69, "c", CAIDA_MANO[1]), (73, "c", CAIDA_MANO[1]), (74, "c", (0.4, -0.3, 0.9)),
            (76, "c", (0.5, -0.2, 1.1)), (78, "c", CAIDA_MANO[1]), (81, "c", CAIDA_MANO[1]), (83, "e", _baranda),
            (86, "c", PLUMA[0]),
            (87, "c", PLUMA[1]), (88, "c", PLUMA[2]), (92, "c", PLUMA[2]), (95, "c", ALZA)),
        -1: ((69, "c", LLEVA), (73, "c", LLEVA), (74, "c", (-0.42, -0.26, 0.8)), (76, "c", (-0.5, -0.15, 0.95)),
             (78, "c", LLEVA), (84, "c", LLEVA), (86, "c", ESCRIBE), (92, "c", ESCRIBE), (95, "c", LLEVA)),
    },
)


def puntos():
    """Las anclas calculadas desde la geometría, giradas al mundo; ANCHORS es su copia literal."""
    escena = dict(
        arco=(*ARCO, S + 1.7),
        torre=(*TORRE, S + 2.66),
        camino=(*LOSAS[4][:2], S + 0.1),
        verja=(*VERJAS[1][:2], S + 0.9),
        servidor=frente("ambar", 0, 1.36),
        rodea=(*ATAJO[4], S + 0.75),
        cierra=(SITIO["ambar"][0] - MEDIA, SITIO["ambar"][1], S + 0.7),
        prueba=(*V1, S + 0.9),
        foco=(TORRE[0], TORRE[1] - 0.6, S + 1.2),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, MIRA), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: tuple(round(c, 5) for c in valor(f)) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos, talla=(1, 1, 1)):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala `talla` y no anima la escala de otro modo."""
    graba(ob, "scale", lambda f: talla if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def mece(ob, *tramos, reposo=Z):
    """Sacude `ob` alrededor de su giro de reposo (radianes) en los tramos [(inicio, fin, (gx, gy, gz))]."""
    t = temblor(*tramos)
    graba(ob, GIRO, lambda f: tuple(r + g for r, g in zip(reposo, t(f))))


# Piezas ----------------------------------------------------------------------------------------------


def hacer_jardin(escena):
    """Césped con su orla, las piedras del atajo y el seto del fondo, en tramos de dos alturas."""
    cyl(escena, (0, 0, S - 0.006), 2.85, 0.012, CESPED, 0.004, n=112)
    ring(escena, (0, 0, S + 0.002), 2.76, 0.014, ORLA)
    for k in range(PIEDRAS):
        x, y = en_ruta(ATAJO, PRIMERA + CADA_PIEDRA * k)
        cyl(escena, (x, y, S + 0.009), 0.135 if k % 2 else 0.115, 0.028, PIEDRA, 0.01, n=28)
    for i, a in enumerate(SETOS):
        alto = 0.62 if i % 2 else 0.54
        box(escena, (*polar(2.68, a), S + alto / 2 - 0.01), (0.6, 0.26, alto), SETO, 0.07, (0, 0, deg(a + 90)))


def hacer_losa(escena, x, y, giro, forma):
    """Una losa del camino ancho, con el origen en el suelo. La del cruce es redonda."""
    g = group("Losa", escena, (x, y, S - 0.003), (0, 0, deg(giro)))
    if forma == "rotonda":
        cyl(g, (0, 0, 0.025), ROTONDA, 0.05, BALDOSA, 0.014, n=48)
    else:
        box(g, (0, 0, FORMAS[forma][2] / 2), FORMAS[forma], BALDOSA, 0.014)
    return g


def hacer_cipres(escena, grados, alto, radio):
    """Ciprés, delante del seto. Devuelve el grupo, con el origen en el suelo, para mecerlo."""
    g = group("Ciprés", escena, (*polar(2.26, grados), S - 0.004))
    cyl(g, (0, 0, alto / 2), radio, alto, SETO, 0.03, n=28, top=0.025)
    return g


def hacer_arco(escena):
    """Arco de jardín: dos pilares con basa y capitel de latón, el medio punto y su remate. Devuelve el farol."""
    g = group("Arco", escena, (*ARCO, S - 0.004), (0, 0, atan2(PASO[0], -PASO[1])))
    for s in (-1, 1):
        box(g, (s * 0.47, 0, 0.06), (0.26, 0.28, 0.12), brass(), 0.03)
        box(g, (s * 0.47, 0, 0.94), (0.2, 0.22, 1.68), PORCELANA, 0.04)
        box(g, (s * 0.47, 0, 1.8), (0.28, 0.3, 0.08), brass(), 0.025)
    ring(g, (0, 0, 1.82), 0.47, 0.1, PORCELANA, a0=0, a1=pi, rot=FRONT)
    ring(g, (0, -0.1, 1.82), 0.47, 0.024, SETO_2, a0=0.12, a1=pi - 0.12, rot=FRONT)
    box(g, (0, 0, 2.32), (0.17, 0.27, 0.24), brass(), 0.04)
    ball(g, (0, 0, 2.52), 0.085, brass(), n=20)
    farol = group("Farol", g, (0, 0, 2.2))
    cyl(farol, (0, 0, -0.08), 0.012, 0.16, brass(rims), 0.003, n=10)
    cyl(farol, (0, 0, -0.19), 0.05, 0.08, brass(), 0.01, n=20, top=0.11)
    cyl(farol, (0, 0, -0.33), 0.1, 0.2, lit(amber, 1.3), 0.02, n=24, top=0.08)
    cyl(farol, (0, 0, -0.45), 0.085, 0.035, brass(), 0.01, n=20)
    return farol


def hacer_torre(escena):
    """La torre-garita del vocabulario común: cuerpo turquesa de 1.2 × 1.2 × 2.2 con zócalo, cuatro almenas claras
    por lado, puerta de arco delante y, a los lados, los dos porches por donde pasa el camino. Devuelve la linterna
    de latón con cristal ámbar, que gira: su ojo mira hacia -y."""
    g = group("Torre", escena, (*TORRE, S - 0.004))
    box(g, (0, 0, 0.07), (1.32, 1.32, 0.14), TURQUESA_2, 0.03)
    box(g, (0, 0, 1.1), (1.2, 1.2, 2.2), TURQUESA, 0.05)
    box(g, (0, 0, 1.95), (1.226, 1.226, 0.07), brass(), 0.02)
    box(g, (0, 0, 2.23), (1.3, 1.3, 0.12), PORCELANA, 0.03)
    borde = (-0.545, -0.18, 0.18, 0.545)
    for x, y in {(a, b) for a in borde for b in borde if 0.545 in (abs(a), abs(b))}:
        box(g, (x, y, 2.4), (0.2, 0.2, 0.26), PORCELANA, 0.03)
    # La puerta: hoja oscura con su medio punto, jambas y arco claros, pomo y escalón.
    box(g, (0, -0.598, 0.36), (0.44, 0.03, 0.72), CARA, 0.008)
    cyl(g, (0, -0.594, 0.72), 0.22, 0.03, CARA, 0.006, FRONT, n=40)
    for s in (-1, 1):
        box(g, (s * 0.265, -0.62, 0.36), (0.09, 0.07, 0.72), PORCELANA, 0.02)
        box(g, (s * 0.3, -0.598, 1.48), (0.07, 0.03, 0.3), CARA, 0.01)
        box(g, (s * 0.73, 0, 0.9), (0.3, 0.94, 0.06), PORCELANA, 0.02)
        for y in (-0.42, 0.42):
            cyl(g, (s * 0.85, y, 0.44), 0.025, 0.88, brass(), 0.008, n=12)
    ring(g, (0, -0.62, 0.72), 0.265, 0.045, PORCELANA, a0=0, a1=pi, rot=FRONT)
    ball(g, (0.12, -0.625, 0.38), 0.035, brass(), n=16)
    box(g, (0, -0.73, 0.03), (0.7, 0.2, 0.06), BALDOSA, 0.02)
    cyl(g, (0, 0, 2.35), 0.24, 0.14, brass(), 0.03, n=32)
    ojo = group("Linterna", g, (0, 0, 2.42))
    cyl(ojo, (0, 0, 0.03), 0.19, 0.06, brass(), 0.015, n=32)
    cyl(ojo, (0, 0, 0.24), 0.16, 0.37, lit(amber, 1.3), 0.02, n=32)
    for x, y in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        cyl(ojo, (x * 0.115, y * 0.115, 0.24), 0.018, 0.37, brass(), 0.005, n=10)
    cyl(ojo, (0, 0, 0.52), 0.25, 0.2, brass(), 0.02, n=32, top=0.05)
    ball(ojo, (0, 0, 0.66), 0.05, brass(), n=16)
    cyl(ojo, (0, -0.2, 0.24), 0.12, 0.14, brass(), 0.02, FRONT, n=28)
    ball(ojo, (0, -0.268, 0.24), (0.09, 0.025, 0.09), lit(PORCELANA, 0.9), n=20)
    ball(ojo, (0, -0.29, 0.24), (0.045, 0.014, 0.045), ink, n=16)
    return ojo


def hacer_servidor(escena, nombre, vuelta):
    """Torre de porcelana con zócalo, frente azul tinta, tres ranuras, piloto grande, banda y rejilla en la tapa.
    Devuelve el grupo, con el origen en el suelo."""
    g = group("Servidor " + nombre, escena, (*SITIO[nombre], S), (0, 0, vuelta))
    box(g, (0, 0, 0.03), (0.47, 0.42, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.775), (0.55, 0.5, 1.45), PORCELANA, 0.05)
    box(g, (0, -0.253, 0.72), (0.43, 0.03, 1.02), TINTA, 0.012)
    for i in range(3):
        box(g, (0, -0.27, 0.42 + i * 0.2), (0.31, 0.014, 0.07), CARA, 0.005)
    box(g, (0, 0, 1.36), (0.57, 0.52, 0.17), BANDA[nombre], 0.03)
    box(g, (0, 0.02, 1.503), (0.34, 0.28, 0.024), NIEBLA, 0.006)
    cyl(g, (0, -0.272, 1.1), 0.1, 0.03, brass(rims), 0.01, FRONT, n=32)
    normal, alarma = (0.075, 0.04, 0.075), (0.085, 0.05, 0.085)
    piloto = ball(g, (0, -0.287, 1.1), normal, lit(co, 1.5), n=24)
    if nombre == "ambar":  # dos pilotos que se alternan
        visible(piloto, (1, TOQUE), (ACCIONES["cierra"][0], FIN), talla=normal)
        aviso = ball(g, (0, -0.287, 1.1), alarma, lit(coral, 2.0), n=24)
        visible(aviso, (TOQUE + 1, ACCIONES["rodea"][1]), talla=alarma)
    return g


def hacer_compuerta(escena):
    """Cerco de barrotes de latón con un solo hueco, el del lado de la torre (-x), entre dos postes altos con bola
    menta. Devuelve el grupo que la esconde y el que cae, con el origen en el suelo."""
    ve = group("Compuerta a la vista", escena)
    g = group("Compuerta", ve)
    for y in (-MEDIA, MEDIA):
        box(g, (0, y, 0.7), (0.84, 0.05, 0.05), brass(), 0.015)
        cyl(g, (MEDIA, y, 0.4), 0.035, 0.8, brass(), 0.012, n=16)
        cyl(g, (-MEDIA, y, 0.5), 0.042, 1.0, brass(), 0.012, n=16)
        ball(g, (-MEDIA, y, 1.04), 0.07, lit(mint, 1.0), n=16)
        for t in (-0.15, 0.15):
            cyl(g, (t, y, 0.35), 0.016, 0.7, brass(rims), 0.004, n=10)
    box(g, (MEDIA, 0, 0.7), (0.05, 0.84, 0.05), brass(), 0.015)
    for t in (-0.15, 0.15):
        cyl(g, (MEDIA, t, 0.35), 0.016, 0.7, brass(rims), 0.004, n=10)
    return ve, g


def hacer_verja(escena, sitio, giro):
    """Verja de latón cruzada en el atajo: dos postes con bola, dos largueros y tres lanzas. Devuelve el grupo que la
    esconde y el que crece, con el origen en el suelo; su eje x va de poste a poste."""
    ve = group("Verja a la vista", escena)
    g = group("Verja", ve, sitio, (0, 0, deg(giro)))
    for s in (-1, 1):
        box(g, (s * 0.37, 0, 0.43), (0.07, 0.07, 0.86), brass(), 0.02)
        ball(g, (s * 0.37, 0, 0.9), 0.06, brass(), n=16)
    box(g, (0, 0, 0.77), (0.68, 0.04, 0.05), brass(), 0.012)
    box(g, (0, 0, 0.14), (0.68, 0.04, 0.04), brass(), 0.012)
    for x in (-0.18, 0.0, 0.18):
        cyl(g, (x, 0, 0.49), 0.016, 0.78, brass(rims), 0.004, n=10)
        cyl(g, (x, 0, 0.93), 0.036, 0.1, brass(), 0.004, n=12, top=0.005)
    return ve, g


def hacer_persona(escena, guion, nombre, torso, manga, piel, mano, aire):
    """Persona articulada que sigue su guion, con el origen en los pies."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, mano)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    aire(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRO, lambda f: (deg(guion.tumba(f)), 0, deg(guion.rumbo(f))))
    graba(c, "scale", lambda f: (ESCALA, ESCALA, ESCALA * guion.talla(f)))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    visible(ve, *guion.tramos)


def aire_intruso(c, n):
    """Capucha con pico, el hueco oscuro donde iría la cara y el cinturón."""
    ball(n, (0, 0.03, 0.17), (0.225, 0.215, 0.23), CARBON_2)
    cyl(n, (0, 0.13, 0.39), 0.09, 0.17, CARBON_2, 0.02, (deg(-35), 0, 0), n=20, top=0.02)
    ball(n, (0, -0.165, 0.14), (0.13, 0.05, 0.15), SOMBRA, n=20)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, SOMBRA, 0.012)


def aire_informatica(c, n):
    """Pelo castaño con moño, ojos, el cuello de la camisa sobre el chaleco ocre y el cinturón."""
    ball(n, (0, 0.05, 0.2), (0.212, 0.18, 0.2), MONO)
    ball(n, (0, 0.13, 0.41), 0.095, MONO, n=18)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    line(c, [(-0.1, -0.16, 0.9), (0, -0.215, 0.72), (0.1, -0.16, 0.9)], 0.014, MARFIL)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)


def hacer_adornos(escena):
    """Regadera y arbolito en su maceta, fuera de los caminos. Devuelve la copa, que se mece."""
    g = group("Regadera", escena, (-0.9, -2.35, S - 0.003), (0, 0, deg(-25)))
    cyl(g, (0, 0, 0.13), 0.13, 0.26, CELESTE, 0.03, n=28)
    line(g, [(0.11, 0, 0.08), (0.3, 0, 0.26), (0.36, 0, 0.3)], 0.024, CELESTE)
    ball(g, (0.37, 0, 0.31), (0.03, 0.055, 0.055), brass(), n=14)
    ring(g, (-0.13, 0, 0.16), 0.085, 0.016, brass(rims), a0=pi / 2, a1=3 * pi / 2, rot=FRONT)
    m = group("Maceta", escena, (*MACETA, S - 0.004))
    cyl(m, (0, 0, 0.14), 0.12, 0.28, BARRO, 0.03, top=0.16)
    copa = group("Copa", m, (0, 0, 0.27))
    cyl(copa, (0, 0, 0.12), 0.022, 0.24, MADERA, 0.005, n=10)
    ball(copa, (0, 0, 0.42), (0.24, 0.24, 0.22), SETO)
    ball(copa, (0.08, -0.13, 0.5), 0.1, SETO_2, n=14)
    return copa


# Montaje ---------------------------------------------------------------------------------------------


def anima_losas(escena):
    """Las losas del camino ancho saltan en cadena, del arco a los servidores, en la última etapa de `cierra`."""
    for x, y, giro, forma, turno in LOSAS:
        g, salto = hacer_losa(escena, x, y, giro, forma), salta_losa(turno)
        graba(g, "location", lambda f, x=x, y=y, salto=salto: (x, y, S - 0.003 + salto(f)[0]))
        graba(g, GIRO, lambda f, giro=giro, salto=salto: (0, deg(salto(f)[1]), deg(giro)))


def anima_servidores(escena, vuelta):
    for nombre, (x, y) in SITIO.items():
        g = hacer_servidor(escena, nombre, vuelta)
        graba(g, "location", lambda f, x=x, y=y, v=vida(nombre): (x, y, S + v(f)[0]))
        graba(g, "scale", lambda f, v=vida(nombre): v(f)[1])


def anima_compuertas(escena):
    """Esperan en el aire desde su pose y caen una detrás de otra; en `prueba` ya están puestas."""
    for nombre, inicio in CAEN.items():
        ve, g = hacer_compuerta(escena)
        arriba, abajo = (*SITIO[nombre], S + 2.0), (*SITIO[nombre], S - 0.003)
        sitios, formas = valores_cae(inicio, inicio + CAIDA, arriba, abajo)
        graba(g, "location", tabla(dict(rodea=arriba, cierra=arriba, prueba=abajo), sitios))
        graba(g, "scale", tabla((1, 1, 1), formas))
        visible(ve, (inicio, FIN))


def anima_verjas(escena):
    """Brotan del suelo en cadena y se pasan de altas. La primera tiembla con el choque y con el empujón; la del
    medio, cuando salta el disco."""
    tiemblan = (((74, 79, (14, 0, 0)), (83, 88, (8, 0, 0))), ((SALE, SALE + 5, (7, 0, 0)),), ())
    for brota, (x, y, giro), sacudidas in zip(BROTAN, VERJAS, tiemblan):
        ve, g = hacer_verja(escena, (x, y, S - 0.003), giro)
        crece = valores_gesto(brota, brota + CRECE, (1, 1, HIDE), (1, 1, 1), 0, 0.16)
        graba(g, "scale", tabla(dict(rodea=(1, 1, HIDE), cierra=(1, 1, HIDE), prueba=(1, 1, 1)), crece))
        mece(g, *sacudidas, reposo=(0, 0, deg(giro)))
        visible(ve, (brota + 1, FIN))


def anima_disco(escena, vuelta):
    """El sí: disco menta con un visto en relieve, que salta sobre la primera verja de cara a la cámara."""
    ve = group("Disco a la vista", escena)
    g = group("Disco", ve, Z, (0, 0, vuelta))
    cyl(g, Z, 0.2, 0.06, lit(mint, 0.8), 0.02, FRONT, n=40)
    line(g, [(-0.09, -0.04, 0.0), (-0.03, -0.04, -0.07), (0.1, -0.04, 0.08)], 0.026, PORCELANA)
    abajo, arriba = (*V1, S + 1.26), (*V1, S + 1.62)
    graba(g, "location", tabla(abajo, valores_gesto(SALE, SALE + 4, abajo, arriba)))
    visible(ve, (SALE, FIN))


def anima_llave(escena):
    """La llave coral del intruso, en su mano: el ojo, la caña y dos dientes. La punta está a LLAVE de la mano."""
    ve = group("Llave a la vista", escena)
    g = group("Llave", ve)
    color = lit(coral, 0.6)
    ring(g, (0, 0, 0.1), 0.1, 0.03, color, rot=FRONT)
    cyl(g, (0, 0, -LLAVE / 2), 0.032, LLAVE, color, 0.01, n=16)
    for z in (-0.36, -0.46):
        box(g, (0.07, 0, z), (0.12, 0.05, 0.06), color, 0.012)
    graba(g, "location", lambda f: INTRUSO.en_mano(1, f))
    graba(g, GIRO, lambda f: apunta(llave(f)))
    visible(ve, *INTRUSO.tramos)


def anima_tablilla(escena):
    """La tablilla de Informática, en su mano izquierda y casi tumbada: tabla de madera, pinza de latón y una hoja
    con tres renglones."""
    ve = group("Tablilla a la vista", escena)
    g = group("Tablilla", ve)
    box(g, (0.12, -0.08, 0.03), (0.28, 0.36, 0.02), MADERA, 0.008)
    box(g, (0.12, -0.09, 0.043), (0.23, 0.3, 0.008), MARFIL, 0.003)
    box(g, (0.12, 0.07, 0.052), (0.12, 0.04, 0.02), brass(), 0.006)
    for i in range(3):
        box(g, (0.11, -0.03 - 0.07 * i, 0.048), (0.16 - 0.03 * i, 0.016, 0.006), TINTA, 0.002)
    graba(g, "location", lambda f: INFORMATICA.en_mano(-1, f))
    graba(g, GIRO, lambda f: (deg(-15), 0, deg(INFORMATICA.rumbo(f))))
    visible(ve, *INFORMATICA.tramos)


def anima_linterna(ojo):
    """La linterna vigila el lado contrario mientras el intruso rodea la torre, se vuelve al frente cuando el camino
    ancho queda como único paso y en `prueba` sigue a Informática y asiente."""
    giro = tabla(dict(rodea=150.0, cierra=150.0, prueba=0.0), valores_gesto(3, 8, 150.0, 205.0),
                 valores_gesto(12, 18, 205.0, 140.0), valores_gesto(22, 27, 140.0, 200.0),
                 valores_gesto(56, 62, 150.0, 0.0), valores_gesto(71, 76, 0.0, -60.0))
    asiente = pista((84, 0.0), (85, 12.0), (87, 0.0), (92, 0.0), (93, 14.0), (94, -4.0), (95, 0.0))
    graba(ojo, GIRO, lambda f: (deg(asiente(f)), 0, deg(giro(f))))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(MIRA)))
    vuelta = deg(cfg.get("angle", MIRA) - MIRA)  # los frentes siguen a la cámara; la planta no se mueve
    hacer_jardin(escena)
    farol = hacer_arco(escena)
    copa = hacer_adornos(escena)
    cipreses = [hacer_cipres(escena, *c) for c in CIPRESES]
    anima_linterna(hacer_torre(escena))
    anima_losas(escena)
    anima_servidores(escena, vuelta)
    anima_compuertas(escena)
    anima_verjas(escena)
    anima_disco(escena, vuelta)
    hacer_persona(escena, INTRUSO, "Intruso", CARBON, CARBON, CARBON, CARBON_2, aire_intruso)
    hacer_persona(escena, INFORMATICA, "Informática", OCRE, MARFIL, PIEL, PIEL, aire_informatica)
    anima_llave(escena)
    anima_tablilla(escena)
    # Reacciones: el farol se mece cuando alguien cruza el arco y con cada golpe; la copa del arbolito, con quien
    # pasa a su lado; los cipreses, con el bote del servidor, las verjas, las compuertas, la ola y el choque.
    mece(farol, (1, 6, (0, 14, 0)), (12, 17, (0, 8, 0)), (36, 41, (0, 10, 0)), (47, 52, (0, 12, 0)),
         (56, 61, (0, 10, 0)), (70, 75, (0, 12, 0)), (83, 88, (0, 8, 0)), (SALE, SALE + 5, (0, 10, 0)))
    mece(copa, (12, 17, (4, 6, 0)), (22, 27, (3, 4, 0)), (37, 42, (4, 6, 0)), (47, 52, (3, 5, 0)),
         (56, 61, (3, 5, 0)), (74, 79, (4, 7, 0)), (83, 88, (3, 4, 0)), (SALE, SALE + 5, (4, 6, 0)))
    for i, cipres in enumerate(cipreses):
        lado = 3.0 if i % 2 else -3.0
        mece(cipres, (3, 8, (0, lado / 2, 0)), (13, 18, (0, lado / 2, 0)), (TOQUE - 1, TOQUE + 3, (0, lado, 0)),
             (38, 42, (0, lado, 0)), (47, 52, (0, lado, 0)), (57, 62, (0, lado, 0)), (74, 79, (0, lado, 0)),
             (84, 88, (0, lado / 2, 0)), (SALE + 1, SALE + 5, (0, lado, 0)))
    return dict(ACCIONES)
