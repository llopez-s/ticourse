"""La zona de confianza: un cercado que se fía de todo lo que ya está dentro, y lo que pasa cuando se encoge.

Un cercado redondo enorme (doce postes de latón y una cuerda ámbar) sobre una alfombra menta pálido, con cinco
servidores dentro: el de banda menta en el centro, el de banda ámbar detrás a la derecha y tres de banda marfil. La
única entrada es un arco alto, al fondo, con su farol. Fuera quedan una planta y un velador con una taza. Sin letras.

- `fia`: el intruso, ya dentro, salta de servidor en servidor con su llave coral. Cada uno bota y su piloto pasa a
  coral.
- `encoge`: la cuerda cierra la entrada y los postes caminan hacia dentro, primero media valla y luego la otra media,
  hasta rodear solo el servidor del centro. Los otros cuatro saltan la cuerda, quedan fuera y reciben un aro propio.
- `cero`: el intruso choca con un aro y rebota. La técnica enseña su resguardo ante el aro del centro: el portillo se
  abre, ella entra y el portillo se cierra detrás.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  fia     1 se agacha, mira y salta de la entrada al servidor ámbar (lo toca en 6); bota y piloto coral    reposo 9-10
         11 salta al servidor menta (16); bota y piloto coral (17)                                        reposo 19-20
         21 cruza por delante hasta el tercero (27); bota, piloto coral (28) y levanta la llave           reposo 30-32
  encoge 33 la cuerda cierra la entrada (35-37); seis postes caminan en cadena y dos servidores la saltan  reposo 43-44
         45 caminan los otros seis; saltan los otros dos servidores y el portillo se cierra (53-55)       reposo 55-56
         57 cuatro aros caen en cadena sobre los servidores de fuera (golpes en 60, 61, 62 y 63)          reposo 65-68
  cero   69 el intruso corre hacia un aro, choca (73), salta el disco coral y rebota de espaldas (76)      reposo 77-78
         79 la técnica camina hasta el portillo (84) y levanta el resguardo (86)                          reposo 86-87
         88 el portillo se abre (91) y salta el disco menta; ella entra (94) y el portillo se cierra (97) reposo 97-100
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, cae, gesto, golpe, sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.6, 1.3, 10, 26)
ACCIONES = dict(fia=[1, 32], encoge=[33, 68], cero=[69, 100])
# Lo alto de los tres saltos del intruso, los cuatro servidores sobre la cuerda, el rebote y el portillo pasado de
# abierto.
EXTREMOS = [5, 15, 25, 36, 40, 49, 52, 75, 90]
# El cercado pequeño, con media valla ya en el centro; el portillo, puesto y cerrado.
LATE_ANCHORS = {"encoge": 43, "cero": 55}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cercado": (1.7678, -1.7678, 1.39),  # poste de delante a la derecha del cercado grande (1-45)
    "entrada": (0.0, 2.78, 1.9),  # el hueco del arco (siempre)
    "servidor": (0.0465, -0.2639, 1.72),  # banda menta del servidor del centro (siempre)
    "otro": (1.9665, -0.2639, 1.72),  # banda de un servidor de fuera, a la derecha (siempre; salta en 48-51)
    "fia": (1.0065, 1.3988, 1.46),  # piloto del servidor ámbar, el primero que pasa a coral (coral en 7-32)
    "encoge": (-0.4241, -0.9056, 1.39),  # poste de delante del cercado pequeño (38-100)
    "cero": (0.754, -0.528, 1.22),  # el portillo del aro del centro (53-100; abierto en 89-96)
    "foco": (0.0, 0.0, 1.2),  # frente del servidor del centro
}

S = 0.36  # suelo: la alfombra, sobre la tapa de la peana
FIN = ACCIONES["cero"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"
MIRA = CAMERA[2]  # los frentes miran a la cámara

ALFOMBRA, CENEFA = "#cfe6dc", "#9cc7b6"
CUERDA, TINTA, MARFIL = "#f0a73c", "#2f4f8f", "#f7efdc"
CARBON, CARBON_2, SOMBRA = "#3a3f4a", "#2b2f38", "#1d2027"
MOSTAZA, COLETA, PIEL = "#d9a441", "#2b2330", "#c98d6b"
HOJA, HOJA_2, BARRO, MADERA = "#3f8f6c", "#63b184", "#c9775a", "#c99f68"

# Cercado: doce postes que pasan del radio R0 al R1. El tramo i de cuerda va del poste i al i+1.
N, R0, R1 = 12, 2.5, 1.0
ALTO_CUERDA, ABERTURA = 0.86, 46.0  # la abertura es el ángulo que ocupa el portillo en el cercado pequeño
A0 = [15 + 30 * k for k in range(N)]
A1 = [348 + (360 - ABERTURA) / (N - 1) * ((k + 1) % N) for k in range(N)]
ENTRADA, PORTILLO = 2, 10  # tramos sin cuerda: el del arco (hasta que se cierra) y el del portillo (desde que sale)
SALE_PORTILLO = 53
# Orden de marcha, de delante atrás: primero la mitad izquierda y luego la derecha.
ARRANCA = {**dict(zip((8, 7, 6, 5, 4, 3), cadena(6, 33, 1))), **dict(zip((9, 10, 11, 0, 1, 2), cadena(6, 45, 1)))}
PASEO = 5
AVANCE = [v for _, v in valores_gesto(0, PASEO, 0.0, 1.0, 0.06, 0.05)]  # se echa atrás, va, se pasa y se asienta
INCLINA = (0, 8, -10, -10, 5, 0)
ARCO_Y = 2.78

# Servidores: ángulo, distancia al centro y banda. Los de fuera están a medio camino entre dos postes.
DIST, BRINCO, RADIO_ARO = 1.92, 1.2, 0.47
SERVIDORES = dict(centro=(0, 0.0, mint), ambar=(60, DIST, amber), norte=(120, DIST, MARFIL),
                  oeste=(210, DIST, MARFIL), este=(0, DIST, MARFIL))
TOQUES = dict(ambar=6, centro=16, oeste=27)  # fia: pose en que la llave toca cada servidor
AROS = dict(zip(("oeste", "norte", "ambar", "este"), cadena(4, 57, 1)))  # encoge: pose en que empieza a caer su aro
CAIDA_ARO = 5

ESCALA = 0.76  # las personas miden 1.05
HOMBRO, BRAZO, LLAVE = (0.24, -0.02, 0.86), 0.43, 0.5
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo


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


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def mira(a, b):
    """Rumbo, en grados, de quien está en `a` y mira hacia `b`."""
    return degrees(atan2(b[0] - a[0], a[1] - b[1]))


SITIO = {n: polar(d, a) for n, (a, d, _) in SERVIDORES.items()}
# encoge: cada servidor de fuera salta cuando arranca el primero de los dos postes que lo flanquean.
BRINCOS = {n: min(ARRANCA[(a // 30 - 1) % N], ARRANCA[a // 30 % N]) for n, (a, d, _) in SERVIDORES.items() if d}


def frente(nombre, lado, alto, fuera=0.268):
    """Punto del frente de un servidor: `lado` a lo ancho y `alto` sobre el suelo."""
    x, y = SITIO[nombre]
    dx, dy = gira((lado, -fuera), MIRA)
    return x + dx, y + dy, S + alto


def poste(k, f):
    """(x, y, bote, inclinación hacia fuera) del poste k: anda en dos botes desde su sitio en el cercado grande."""
    i = min(PASEO, max(0, f - ARRANCA[k]))
    x, y = mezcla(polar(R0, A0[k]), polar(R1, A1[k]), AVANCE[i])
    canto = 0.13 * abs(sin(deg(INCLINA[i])))  # inclinado, se apoya en el canto de la peana
    return x, y, round(0.12 * sin(pi * (i - 1) / 2) ** 2 + canto, 4) if i else 0.0, INCLINA[i]


def amarre(k, f):
    """Donde la cuerda se ata al poste k."""
    x, y, z, t = poste(k, f)
    h, a = ALTO_CUERDA * sin(deg(t)), deg(A0[k])
    return x + h * cos(a), y + h * sin(a), S + z + ALTO_CUERDA * cos(deg(t))


CIERRA = pista((34, 0.0), (35, 0.4), (36, 0.85), (37, 1.0))  # la cuerda cruza la entrada antes de que se vaya su poste


def cuerda(i, f):
    """Extremos y centro, con su comba, del tramo de cuerda i; None si en esa pose no existe."""
    a, b = amarre(i, f), amarre((i + 1) % N, f)
    if i == ENTRADA:
        if CIERRA(f) <= 0:
            return None
        a, b = b, mezcla(b, a, CIERRA(f))
    if i == PORTILLO and f >= SALE_PORTILLO:
        return None
    largo = hypot(*resta(b, a))
    comba = 0.075 * min(largo, 1.3) * max(0.15, min(1.0, (1.9 - largo) / 0.5))
    m = mezcla(a, b, 0.5)
    return a, (m[0], m[1], m[2] - comba), b


def vida(nombre):
    """Función de la pose: (altura, forma) de un servidor. Lo que no está apuntado es reposo."""
    v = {}
    if nombre in TOQUES:  # bote al tocarlo la llave
        f = TOQUES[nombre]
        v.update({f + 1: (0.2, (1, 1, 1)), f + 2: (0.0, (1.05, 1.05, 0.92))})
    if nombre in BRINCOS:  # salto por encima de la cuerda: se aplasta, vuela y cae
        f = BRINCOS[nombre]
        v[f] = (0.0, (1.06, 1.06, 0.9))
        v.update({g: (p[2], (0.97, 0.97, 1.05)) for g, p in valores_lanza(f, f + 5, Z, Z, BRINCO)[1:-1]})
        v[f + 5] = (0.0, (1.08, 1.08, 0.86))
    if nombre in AROS:  # respingo cuando su aro golpea el suelo
        v[golpe(AROS[nombre], AROS[nombre] + CAIDA_ARO) + 1] = (0.09, (1, 1, 1))
    return lambda f: v.get(f, (0.0, (1, 1, 1)))


class Guion:
    """El papel de una persona: dónde está, a dónde mira, cuánto se inclina y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo
    apunta hacia él y se estira lo justo para tocarlo."""

    def __init__(self, tramos, cuerpo, rumbo, sube, talla, tumba, cabeza, anda, salta, manos):
        self.tramos, self.anda, self.salta, self.manos = tramos, anda, salta, manos
        self.cuerpo, self.rumbo, self.sube, self.talla = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*talla)
        self.tumba, self.cabeza = pista(*tumba), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; en un salto, una zancada en el aire."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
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


# El intruso. fia: de la entrada (P0) a tres paradas, una ante cada servidor. cero: carrera, choque y rebote.
P0, PARADAS = (0.15, 2.05), ((0.56, 0.66), (0.62, -0.85), (-0.87, -1.66))
DIANAS = (frente("ambar", -0.15, 0.72), frente("centro", 0.15, 0.72), frente("oeste", 0.15, 0.72))
SALTOS = ((1, 3, 6, 0.5), (11, 13, 16, 0.65), (21, 23, 27, 0.85))  # se agacha, despega, toca; altura del arco
Q0, Q1, Q2 = (-0.75, -2.5), (-1.327, -1.585), (-0.926, -2.22)
REBOTE = (73, 76)
PORTA, ALZA, UP = (0.3, -0.22, 0.8), (0.36, -0.12, 1.28), (0.05, 0.0, 1.0)


def _pica(i):
    """La mano del intruso cuando la punta de la llave toca la diana i: en la recta del hombro a la diana."""
    def mano(f):
        hombro = INTRUSO.a_la_escena(HOMBRO, SALTOS[i][2])
        d = resta(DIANAS[i], hombro)
        return tuple(t - LLAVE * c / hypot(*d) for t, c in zip(DIANAS[i], d))
    return mano


def _ruta():
    """Pistas del intruso que salen de sus saltos: sitio, altura, talla, rumbo, inclinación, manos y llave."""
    xy, z, talla, rumbo, tumba = [(1, P0)], [(1, 0.0)], [(1, 1.0)], [(1, 20.0)], [(1, 0.0)]
    manos, llave = {-1: [(1, "c", CAIDA[-1])], 1: [(1, "c", PORTA)]}, [(1, UP)]
    desde = P0
    for i, ((prepara, a, b, alto), hasta) in enumerate(zip(SALTOS, PARADAS)):
        vuelo = valores_lanza(a, b, (*desde, 0.0), (*hasta, 0.0), alto)
        xy += [(prepara, desde)] + [(f, p[:2]) for f, p in vuelo]
        z += [(f, p[2]) for f, p in vuelo]
        talla += [(prepara, 1.0), (a, 0.88), (a + 1, 1.04), (b, 1.0), (b + 1, 0.9), (b + 3, 1.0)]
        rumbo += [(prepara, rumbo[-1][1]), (a, mira(desde, hasta)), (b, mira(hasta, DIANAS[i]))]
        tumba += [(prepara, 0.0), (a, 12.0), (b, -4.0), (b + 2, 0.0)]
        medio, fin = (a + b) // 2, ALZA if i == 2 else PORTA
        manos[1] += [(a, "c", PORTA), (medio, "c", (0.34, 0.05, 1.1)), (b, "e", _pica(i)), (b + 1, "e", _pica(i)),
                     (b + 3, "c", fin)]
        manos[-1] += [(prepara, "c", CAIDA[-1]), (a, "c", (-0.34, 0.14, 0.5)), (medio, "c", (-0.5, -0.05, 1.0)),
                      (b, "c", (-0.42, -0.3, 0.75)), (b + 3, "c", CAIDA[-1])]
        llave += [(medio, UP), (b, i), (b + 1, i), (b + 3, UP)]
        desde = hasta
    return xy, z, talla, rumbo, tumba, manos, llave


def _intruso():
    xy, z, talla, rumbo, tumba, manos, llave = _ruta()
    choque = valores_lanza(*REBOTE, (*Q1, 0.0), (*Q2, 0.0), 0.28)
    atras = mezcla(Q0, Q1, -0.08)
    xy += [(32, PARADAS[-1]), (33, Q0), (69, Q0), (70, atras), (71, mezcla(atras, Q1, 0.3)),
           (72, mezcla(atras, Q1, 0.66))]
    xy += [(f, p[:2]) for f, p in choque]
    z += [(33, 0.0)] + [(f, p[2]) for f, p in choque]
    talla += [(33, 1.0), (69, 1.0), (70, 0.92), (71, 1.0), (75, 1.0), (76, 0.9), (77, 1.0)]
    rumbo += [(32, rumbo[-1][1]), (33, mira(Q0, Q1))]
    tumba += [(32, 0.0), (33, 5.0), (69, 5.0), (70, -8.0), (71, 16.0), (72, 16.0), (73, 2.0), (74, -26.0), (75, -32.0),
              (76, -18.0), (77, -8.0)]
    manos[1] += [(32, "c", ALZA), (33, "c", PORTA), (72, "c", PORTA), (74, "c", (0.52, -0.25, 1.15)),
                 (76, "c", (0.45, -0.1, 0.85)), (77, "c", (0.4, -0.2, 0.72))]
    manos[-1] += [(33, "c", CAIDA[-1]), (69, "c", CAIDA[-1]), (70, "c", (-0.34, 0.14, 0.5)),
                  (72, "c", (-0.36, -0.3, 0.7)), (74, "c", (-0.55, -0.2, 1.1)), (76, "c", (-0.5, -0.05, 0.8)),
                  (77, "c", (-0.42, -0.1, 0.6))]
    llave += [(33, UP), (73, UP), (74, (0.3, 0.4, 1.0)), (75, (-0.2, 0.5, 1.0)), (77, (0.15, 0.1, 1.0))]
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza = ((1, (0, 0, 0)), (2, (8, 0, 30)), (3, (10, 0, 0)), (6, (0, 0, 0)), (9, (-6, 0, 0)), (11, (-6, 0, 0)),
              (12, (0, 0, -40)), (13, (8, 0, 0)), (16, (0, 0, 0)), (19, (-6, 0, 0)), (21, (-6, 0, 0)), (22, (0, 0, 40)),
              (23, (8, 0, 0)), (27, (0, 0, 0)), (30, (-14, 0, 0)), (32, (-14, 0, 0)), (33, (4, 0, 0)), (73, (4, 0, 0)),
              (74, (-20, 0, 0)), (76, (10, 0, 0)), (77, (0, 12, -20)))
    saltos = tuple((a, b) for _, a, b, _ in SALTOS) + (REBOTE,)
    return Guion(((1, 32), (69, FIN)), xy, rumbo, z, talla, tumba, cabeza, ((70, 73),), saltos, manos), llave


INTRUSO, _LLAVE = _intruso()


def llave(f):
    """Hacia dónde apunta la llave: arriba cuando la lleva y, al picar, de la mano a la diana."""
    def rumbo(v, g):
        return resta(DIANAS[v], INTRUSO.en_mano(1, g)) if isinstance(v, int) else v
    for (f0, a), (f1, b) in zip(_LLAVE, _LLAVE[1:]):
        if f0 <= f <= f1:
            d0, d1 = rumbo(a, f0), rumbo(b, f1)
            return d0 if f == f0 else d1 if f == f1 else mezcla(d0, d1, suave((f - f0) / (f1 - f0)))
    return rumbo(_LLAVE[-1][1], _LLAVE[-1][0])


# La técnica. Espera delante a la derecha (W0), va ante el portillo (W1) y entra junto al servidor del centro (W2).
W0, W1, W2 = (1.65, -1.95), (1.1, -1.5), (0.6, -0.28)
BISAGRA, PESTILLO = polar(R1, A1[11]), polar(R1, A1[10])
CERRADO = degrees(atan2(PESTILLO[1] - BISAGRA[1], PESTILLO[0] - BISAGRA[0]))
ABIERTO = CERRADO + 95
# El resguardo va en la mano del lado de fuera (-1), para que no roce el servidor al entrar.
LLEVA, ENSENA, ALTA = (-0.2, -0.36, 0.72), (-0.24, -0.38, 1.2), (-0.3, -0.2, 1.25)


def _toca(f):
    """El costado del servidor del centro, donde la técnica apoya la mano."""
    return frente("centro", 0.325, 0.66, 0.08)


TECNICA = Guion(
    ((69, FIN),),
    cuerpo=((69, W0), (80, W0), (84, W1), (90, W1), (94, W2)),
    rumbo=((69, -130.0), (81, -130.0), (84, mira(W1, W2)), (94, mira(W1, W2)), (96, -140.0)),
    sube=((69, 0.0),),
    talla=((69, 1.0), (73, 1.0), (75, 0.95), (77, 1.0)),
    tumba=((69, 0.0), (73, 0.0), (75, -7.0), (77, 0.0)),
    # Mira al intruso, da un respingo, vuelve al frente, levanta la vista al portillo y al disco, y mira al servidor.
    cabeza=((69, (0, 0, 30)), (73, (0, 0, 32)), (75, (-8, 0, 44)), (77, (0, 0, 32)), (79, (0, 0, 32)), (81, (0, 0, 0)),
            (84, (-6, 0, 0)), (86, (-12, 0, 0)), (88, (-12, 0, 0)), (91, (-14, 0, -22)), (94, (0, 0, 0)),
            (97, (-6, 0, 18))),
    anda=((80, 84), (90, 94)),
    salta=(),
    manos={
        1: ((69, "c", CAIDA[1]), (73, "c", CAIDA[1]), (75, "c", (0.42, -0.22, 0.72)), (77, "c", CAIDA[1]),
            (94, "c", CAIDA[1]), (96, "e", _toca)),
        -1: ((69, "c", LLEVA), (84, "c", LLEVA), (86, "c", ENSENA), (91, "c", ENSENA), (94, "c", ALTA)),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que toca."""
    salida = []
    for guion in (INTRUSO, TECNICA):
        for lado in (-1, 1):
            for a, b in guion.tramos:
                for f in range(a, b + 1):
                    p, q = guion.tramo_mano(lado, f)
                    if p[1:] == q[1:] and p[1] == "e":
                        falta = hypot(*resta(guion.en_mano(lado, f), p[2](f)))
                        estira = guion.brazo(lado, f)[1][2]
                        if falta > 0.02 or estira > 1.45:
                            salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        cercado=(*polar(R0, A0[10]), S + 1.03),
        entrada=(0.0, ARCO_Y, 1.9),
        servidor=frente("centro", 0, 1.36),
        otro=frente("este", 0, 1.36),
        fia=frente("ambar", 0, 1.1),
        encoge=(*polar(R1, A1[8]), S + 1.03),
        cero=(*mezcla(BISAGRA, PESTILLO, 0.5), S + ALTO_CUERDA),
        foco=(0.0, 0.0, 1.2),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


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


def limites(ob, campo, reposo, despues=None, desde=FIN + 1):
    """El valor de reposo en los extremos de cada acción; desde la pose `desde`, el reposo es `despues`."""
    for f in BORDES:
        key(ob, f, campo, reposo if f < desde else despues)


def visible(ob, *tramos, talla=(1, 1, 1)):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala `talla` y no anima la escala de otro modo."""
    graba(ob, "scale", lambda f: talla if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Alfombra menta pálido con cenefa y la huella del cercado grande."""
    cyl(escena, (0, 0, S - 0.006), 2.8, 0.012, ALFOMBRA, 0.004, n=112)
    ring(escena, (0, 0, S + 0.002), 2.7, 0.014, CENEFA)
    ring(escena, (0, 0, S), R0, 0.022, CENEFA)
    ring(escena, (0, 0, S), R1, 0.014, CENEFA)


def hacer_arco(escena):
    """La entrada: dos pilares con basa y capitel de latón, el arco con su filete ámbar y el remate.
    Devuelve el farol, que cuelga de la clave."""
    g = group("Arco", escena, (0, ARCO_Y, S))
    for s in (-1, 1):
        box(g, (s * 0.47, 0, 0.06), (0.26, 0.28, 0.12), brass(), 0.03)
        box(g, (s * 0.47, 0, 1.08), (0.2, 0.22, 1.96), PORCELANA, 0.04)
        box(g, (s * 0.47, 0, 2.08), (0.28, 0.3, 0.08), brass(), 0.025)
    ring(g, (0, 0, 2.1), 0.47, 0.1, PORCELANA, a0=0, a1=pi, rot=FRONT)
    ring(g, (0, -0.1, 2.1), 0.47, 0.024, CUERDA, a0=0.12, a1=pi - 0.12, rot=FRONT)
    box(g, (0, 0, 2.6), (0.17, 0.27, 0.24), brass(), 0.04)
    cyl(g, (0, 0, 2.8), 0.03, 0.2, brass(), 0.008, n=16)
    ball(g, (0, 0, 2.94), 0.075, brass(), n=20)
    farol = group("Farol", g, (0, 0, 2.47))
    cyl(farol, (0, 0, -0.08), 0.012, 0.16, brass(rims), 0.003, n=10)
    cyl(farol, (0, 0, -0.19), 0.05, 0.08, brass(), 0.01, n=20, top=0.11)
    cyl(farol, (0, 0, -0.33), 0.1, 0.2, lit(amber, 1.3), 0.02, n=24, top=0.08)
    cyl(farol, (0, 0, -0.45), 0.085, 0.035, brass(), 0.01, n=20)
    return farol


def hacer_cercado(escena):
    """Los doce postes de latón, con su peana, su collarín y su bola, y la cuerda ámbar en tramos con comba."""
    for k in range(N):
        g = group("Poste", escena)
        cyl(g, (0, 0, 0.02), 0.13, 0.04, brass(), 0.012, n=32)
        cyl(g, (0, 0, 0.5), 0.04, 0.95, brass(), 0.01, n=20)
        cyl(g, (0, 0, ALTO_CUERDA), 0.062, 0.08, brass(rims), 0.014, n=24)
        ball(g, (0, 0, 1.03), 0.08, brass(), n=20)
        graba(g, "location", lambda f, k=k: (*poste(k, f)[:2], S + poste(k, f)[2]))
        graba(g, GIRO, lambda f, k=k: (0, deg(poste(k, f)[3]), deg(A0[k])))
    for i in range(N):
        for mitad in (0, 1):  # cada media cuerda es un cilindro de largo 1 centrado, que se estira entre sus dos cabos
            g = cyl(escena, Z, 0.036, 1.0, CUERDA, 0.012, n=14)

            def pose(f, i=i, mitad=mitad):
                c = cuerda(i, f)
                if not c:
                    return (0.0, 0.0, S), Z, (HIDE,) * 3
                d = resta(c[mitad + 1], c[mitad])
                return mezcla(c[mitad], c[mitad + 1], 0.5), apunta(d), (1, 1, hypot(*d) + 0.03)
            for n, campo in enumerate(("location", GIRO, "scale")):
                graba(g, campo, lambda f, n=n, pose=pose: pose(f)[n])


def hacer_servidor(escena, nombre, giro):
    """Torre de porcelana con zócalo, frente azul tinta, tres ranuras, piloto grande, banda y rejilla en la tapa.
    Devuelve el grupo, con el origen en el suelo."""
    g = group("Servidor " + nombre, escena, (*SITIO[nombre], S), (0, 0, deg(giro)))
    box(g, (0, 0, 0.03), (0.47, 0.42, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.775), (0.55, 0.5, 1.45), PORCELANA, 0.05)
    box(g, (0, -0.253, 0.72), (0.43, 0.03, 1.02), TINTA, 0.012)
    for i in range(3):
        box(g, (0, -0.27, 0.42 + i * 0.2), (0.31, 0.014, 0.07), CARA, 0.005)
    box(g, (0, 0, 1.36), (0.57, 0.52, 0.17), SERVIDORES[nombre][2], 0.03)
    box(g, (0, 0.02, 1.503), (0.34, 0.28, 0.024), NIEBLA, 0.006)
    cyl(g, (0, -0.272, 1.1), 0.1, 0.03, brass(rims), 0.01, FRONT, n=32)
    normal, alarma = (0.075, 0.04, 0.075), (0.085, 0.05, 0.085)
    piloto = ball(g, (0, -0.287, 1.1), normal, lit(co, 1.5), n=24)
    if nombre in TOQUES:  # dos pilotos que se alternan
        visible(piloto, (1, TOQUES[nombre]), (33, FIN), talla=normal)
        visible(ball(g, (0, -0.287, 1.1), alarma, lit(coral, 2.0), n=24), (TOQUES[nombre] + 1, 32), talla=alarma)
    return g


def hacer_aro(escena, nombre, giro):
    """Aro pequeño de un servidor: cuerda ámbar sobre cuatro postecillos y un cerco de latón en el suelo."""
    ve = group("Aro a la vista", escena)
    g = group("Aro", ve, (*SITIO[nombre], S))
    ring(g, (0, 0, 0.42), RADIO_ARO, 0.034, CUERDA)
    ring(g, (0, 0, 0.018), RADIO_ARO, 0.018, brass())
    for k in range(4):
        x, y = polar(RADIO_ARO, giro + 45 + 90 * k)
        cyl(g, (x, y, 0.28), 0.03, 0.56, brass(), 0.014, n=16)
    return ve, g


def hacer_portillo(escena):
    """Portillo del aro del centro: hoja de latón con barra ámbar y cerradura, que gira en su poste."""
    ve = group("Portillo a la vista", escena)
    g = group("Portillo", ve, (*BISAGRA, S), (0, 0, deg(CERRADO)))
    box(g, (0.38, 0, ALTO_CUERDA), (0.62, 0.07, 0.07), CUERDA, 0.03)
    box(g, (0.38, 0, 0.22), (0.62, 0.04, 0.04), brass(), 0.015)
    for x in (0.1, 0.66):
        box(g, (x, 0, 0.53), (0.05, 0.05, 0.72), brass(), 0.018)
    box(g, (0.38, 0, 0.54), (0.03, 0.03, 0.64), brass(rims), 0.01)
    cyl(g, (0.38, 0.02, 0.56), 0.11, 0.05, brass(), 0.012, FRONT, n=28)
    ball(g, (0.38, 0.05, 0.56), (0.045, 0.02, 0.045), lit(mint, 1.2), n=16)
    return ve, g


def hacer_disco(escena, sitio, color, giro, bien):
    """Disco de sí (menta, con un visto) o de no (coral, con un aspa), de cara a la cámara."""
    ve = group("Disco a la vista", escena)
    g = group("Disco", ve, sitio, (0, 0, deg(giro)))
    cyl(g, Z, 0.2, 0.06, lit(color, 0.8), 0.02, FRONT, n=40)
    if bien:
        line(g, [(-0.09, -0.04, 0.0), (-0.03, -0.04, -0.07), (0.1, -0.04, 0.08)], 0.026, PORCELANA)
    else:
        for a in (45, -45):
            box(g, (0, -0.036, 0), (0.25, 0.02, 0.05), PORCELANA, 0.008, (0, deg(a), 0))
    return ve, g


def hacer_persona(escena, guion, nombre, torso, piel, mano, aire):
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
        ball(b, Z, 0.078, torso)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, torso, 0.02, top=0.072)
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


def aire_tecnica(c, n):
    """Pelo con coleta y su goma, ojos, solapas y cinturón."""
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), COLETA)
    ball(n, (0, 0.27, 0.12), (0.07, 0.09, 0.17), COLETA, n=18)
    ring(n, (0, 0.2, 0.22), 0.05, 0.016, CUERDA, rot=FRONT)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    line(c, [(-0.1, -0.16, 0.9), (0, -0.215, 0.7), (0.1, -0.16, 0.9)], 0.012, MARFIL)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)


def hacer_planta(escena):
    """Planta fuera del cercado, entre dos postes. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (*polar(2.78, 150), S))
    cyl(m, (0, 0, 0.17), 0.12, 0.34, BARRO, 0.03, top=0.16)
    ring(m, (0, 0, 0.33), 0.16, 0.02, BARRO)
    mata = group("Mata", m, (0, 0, 0.33))
    ramas = ((20, 5, 0.95), (110, 9, 0.72), (200, 8, 0.84), (290, 10, 0.62), (330, 16, 0.5))
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_velador(escena):
    """Velador de madera con una taza y un cuaderno, fuera del cercado."""
    g = group("Velador", escena, (*polar(2.8, 30), S))
    cyl(g, (0, 0, 0.015), 0.14, 0.03, MADERA, 0.01, n=28)
    cyl(g, (0, 0, 0.29), 0.03, 0.54, MADERA, 0.008, n=16)
    cyl(g, (0, 0, 0.58), 0.2, 0.04, MADERA, 0.014, n=36)
    cyl(g, (0.06, -0.03, 0.66), 0.05, 0.12, TINTA, 0.015, n=24, top=0.06)
    ring(g, (0.13, -0.03, 0.66), 0.035, 0.012, TINTA, rot=FRONT)
    box(g, (-0.08, 0.04, 0.612), (0.14, 0.18, 0.025), MARFIL, 0.006, (0, 0, deg(20)))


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


def anima_resguardo(escena):
    """El resguardo de la técnica, en su mano: tarjeta marfil con banda menta y dos renglones por las dos caras."""
    ve = group("Resguardo a la vista", escena)
    g = group("Resguardo", ve)
    box(g, (0, -0.03, 0.2), (0.45, 0.02, 0.3), MARFIL, 0.008)
    box(g, (0, -0.03, 0.29), (0.458, 0.03, 0.08), mint, 0.008)
    for z in (0.11, 0.18):
        box(g, (-0.05, -0.03, z), (0.26, 0.028, 0.024), NIEBLA, 0.004)
    graba(g, "location", lambda f: TECNICA.en_mano(-1, f))
    graba(g, GIRO, lambda f: (0, 0, deg(TECNICA.rumbo(f))))
    visible(ve, *TECNICA.tramos)


# Montaje ---------------------------------------------------------------------------------------------


def anima_servidores(escena, giro):
    for nombre in SERVIDORES:
        g = hacer_servidor(escena, nombre, giro)
        x, y = SITIO[nombre]
        graba(g, "location", lambda f, x=x, y=y, v=vida(nombre): (x, y, S + v(f)[0]))
        graba(g, "scale", lambda f, v=vida(nombre): v(f)[1])


def anima_aros(escena, giro):
    """Los cuatro aros esperan en el aire desde 57 y caen en cadena; el del oeste tiembla cuando choca el intruso."""
    for nombre, inicio in AROS.items():
        ve, g = hacer_aro(escena, nombre, giro)
        arriba, abajo = (*SITIO[nombre], S + 2.0), (*SITIO[nombre], S)
        cae(g, inicio, inicio + CAIDA_ARO, arriba, abajo)
        limites(g, "location", arriba, abajo, ACCIONES["encoge"][1])
        limites(g, "scale", (1, 1, 1))
        if nombre == "oeste":
            sacude(g, REBOTE[0], REBOTE[0] + 4, (0, 0, 10))
            limites(g, GIRO, Z)
        visible(ve, (min(AROS.values()), FIN))


def anima_portillo(escena):
    """Sale entornado y se cierra al acabar de encogerse el cercado; en `cero` se abre hacia fuera y se cierra."""
    ve, g = hacer_portillo(escena)
    cerrado, abierto, entornado = (0, 0, deg(CERRADO)), (0, 0, deg(ABIERTO)), (0, 0, deg(CERRADO + 35))
    gesto(g, GIRO, SALE_PORTILLO - 1, 55, entornado, cerrado)
    gesto(g, GIRO, 88, 91, cerrado, abierto, previo=0.04)
    gesto(g, GIRO, 94, 97, abierto, cerrado, previo=0.04)
    limites(g, GIRO, entornado, cerrado, ACCIONES["encoge"][1])
    visible(ve, (SALE_PORTILLO, FIN))


def anima_discos(escena, giro):
    """El no sube sobre el servidor del oeste cuando el intruso choca; el sí, sobre el portillo cuando se abre."""
    x, y = SITIO["oeste"]
    for sitio, color, bien, tramo in (((x, y, 2.12), coral, False, (73, 76)),
                                      ((*mezcla(BISAGRA, PESTILLO, 0.5), 1.62), mint, True, (89, 92))):
        ve, g = hacer_disco(escena, sitio, color, giro, bien)
        arriba = (*sitio[:2], sitio[2] + 0.34)
        gesto(g, "location", *tramo, sitio, arriba)
        limites(g, "location", sitio, arriba, FIN)
        visible(ve, (tramo[0], FIN))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent)
    giro = cfg.get("angle", CAMERA[2])
    hacer_suelo(escena)
    farol = hacer_arco(escena)
    mata = hacer_planta(escena)
    hacer_velador(escena)
    hacer_cercado(escena)
    anima_servidores(escena, giro)
    anima_aros(escena, giro)
    anima_portillo(escena)
    anima_discos(escena, giro)
    hacer_persona(escena, INTRUSO, "Intruso", CARBON, CARBON, CARBON_2, aire_intruso)
    hacer_persona(escena, TECNICA, "Técnica", MOSTAZA, PIEL, PIEL, aire_tecnica)
    anima_llave(escena)
    anima_resguardo(escena)
    # Reacciones: el farol se mece con cada salto, con cada media valla y con el choque; la planta, con los postes.
    for tramo in ((3, 8), (13, 18), (23, 28), (36, 42), (48, 54), (59, 64), (73, 77), (90, 96)):
        sacude(farol, *tramo, 14)
    limites(farol, GIRO, Z)
    for tramo in ((24, 29), (37, 43), (49, 55), (60, 65), (73, 77), (91, 97)):
        sacude(mata, *tramo, (3, 5, 0))
    limites(mata, GIRO, Z)
    return dict(ACCIONES)
