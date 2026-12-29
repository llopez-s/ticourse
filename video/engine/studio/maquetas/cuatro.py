"""Cuatro personas y una cuenta: la tarjeta compartida se cambia por una para cada uno, y la de quien se va se corta.

Un taller de pared verde agua con un banco de madera al fondo. Cuatro técnicos iguales, en fila: chaqueta mostaza y la
misma gorra gris. Sobre ellos, de un carril de latón, cuelga una tarjeta de cuenta azul enorme con una silueta en
relieve. A la derecha, el servidor de banda menta, con una llave inglesa clavada y dos bolas de humo. Delante, una
papelera de varillas. No hay letras ni cifras.

- `comparten`: la tarjeta baja colgada de su cable; los cuatro, en cadena, levantan el brazo y la señalan; la tarjeta se
  balancea y el servidor suelta otra bola de humo.
- `reparte`: (corte: tarjeta única arriba, brazos abajo) la tarjeta grande sube, gira y desaparece; bajan cuatro
  tarjetas pequeñas (menta, ámbar, violeta y celeste), una a cada técnico; cada uno la agarra y su gorra toma ese color.
- `baja`: (corte: cada uno con su tarjeta) el cuarto saluda y se va con una caja hasta el borde de la peana; su tarjeta
  se queda en el aire, unas tijeras de latón enormes la cortan en dos y los trozos caen en la papelera.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  comparten  1 los cuatro miran arriba y la tarjeta baja de su carro (pasa en 7)                reposo 10-11
            12 uno tras otro (12, 14, 16 y 18) dan un bote y la señalan; la tarjeta se mece     reposo 22-24
            25 la tarjeta se balancea fuerte; el servidor tiembla y suelta la tercera bola      reposo 30-34
  reparte   35 la tarjeta grande toma impulso (36), sube girando y encoge hasta desaparecer     reposo 41-42
            43 bajan las cuatro tarjetas pequeñas, en cadena (43, 45, 47 y 49)                  reposo 53-54
            55 cada uno salta (55, 57, 59 y 61), agarra la suya y tira de ella; cambia la gorra  reposo 64-68
  baja      69 el cuarto suelta su tarjeta, que se mece, da un bote y saluda; los demás lo miran  reposo 77-78
            79 se vuelve y anda con la caja hasta el borde; bajan las tijeras, abiertas         reposo 86-88
            89 las tijeras se abren más (90) y cortan (91); los trozos caen en la papelera (94 y 95),
               que se aplasta; el hilo salta y el cuarto se vuelve con un bote                  reposo 96-100

Los técnicos miran a -y; las tarjetas, las tijeras y el servidor se giran hacia la cámara.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.75, 1.55, -12, 13)
ACCIONES = dict(comparten=[1, 34], reparte=[35, 68], baja=[69, 100])
# La tarjeta pasada, los brazos pasados, el balanceo mayor, el humo en lo alto, el impulso de la tarjeta, las pequeñas
# pasadas, los botes, la tarjeta suelta, el saludo, el paso largo, las tijeras pasadas y abiertas, los trozos en arco
# y el hilo suelto en lo más alto.
EXTREMOS = [7, 15, 21, 26, 29, 36, 46, 52, 57, 63, 72, 74, 83, 84, 90, 93, 94]
# La tarjeta del tercero, ya abajo; las tijeras, en su sitio ante la tarjeta del cuarto.
LATE_ANCHORS = {"reparte": 51, "baja": 86}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "tarjeta": (-0.75, -0.3, 2.12),  # el centro de la tarjeta grande, ya abajo (9-40)
    "tecnicos": (-0.8, -0.15, 1.0),  # el centro de la fila, a la altura de los hombros (siempre)
    "tecnico4": (0.55, -0.225, 1.2135),  # la cara del cuarto técnico, en la fila (1-79)
    "servidor": (1.9459, 0.4457, 1.366),  # el frente del servidor, bajo la banda menta (siempre)
    "papelera": (-0.04, -0.8, 0.826),  # la boca de la papelera (siempre)
    "comparten": (-0.75, -0.3, 1.72),  # el borde de abajo de la tarjeta grande, adonde señalan (9-34)
    "reparte": (-0.05, -0.3, 1.64),  # la tarjeta pequeña del tercer técnico (51-100)
    "baja": (0.85, -0.3, 1.57),  # la tarjeta del cuarto, donde cortan las tijeras (86-100)
    "foco": (-0.3, 0.2, 1.75),  # sobre la fila
}

S = 0.36  # la tapa de la peana, con margen
SUELO = S + 0.006  # la losa del taller
FIN = ACCIONES["baja"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRA = "rotation_euler"

AGUA, AGUA_2, AGUA_3, LOSA, RAYA = "#9fc9bd", "#b9dad0", "#6f9f93", "#e9eee4", "#bfd3c8"
MADERA, MADERA_2, TABLERO, BARRO, HOJA_1, HOJA_2 = "#c99a62", "#8f6238", "#e2c08e", "#c9775a", "#3f8f6c", "#63b184"
AZUL, AZUL_2, AZUL_3, VIOLETA = "#3f6fb5", "#a9c4ea", "#2f558f", "#7a62c9"
MOSTAZA, PIEL, PELO, GORRA, GORRA_2 = "#d9a441", "#c98d6b", "#2b2330", "#8e96a6", "#6b7384"
MARFIL, TINTA, GRAFITO, CARTON, CARTON_2 = "#f7efdc", "#2f4f8f", "#4a4f5c", "#c69a5d", "#a87a47"
HUMO_1, HUMO_2, LATON_2 = "#9aa1ad", "#c3c8d1", "#e6c37a"
COLORES = (mint, amber, VIOLETA, CELESTE)

# Pared (plano de delante y alto), carril y fila de técnicos (escala, hombro, brazo y sitios).
W, TECHO = 1.5, 3.5
RAIL_Y, RAIL_Z = -0.3, 3.4
E, HOMBRO, BRAZO = 0.75, (0.24, -0.02, 0.86), 0.43
X, FILA, BORDE = (-2.15, -1.25, -0.35, 0.55), -0.15, (2.05, -1.3)
# Tarjeta grande: sitio, eje del que cuelga y largo del cable arriba y abajo. Su centro queda 0.53 bajo la pinza.
XC, PG, L_ALTA, L_BAJA = -0.75, RAIL_Z - 0.09, 0.04, 0.66
# Tarjetas pequeñas: sitio, eje, largo del hilo recogido y suelto, altura del centro y pose en que aparece cada una.
KX, PK, L_TOPE, ZK, KW, KH = tuple(x + 0.3 for x in X), RAIL_Z - 0.06, 0.05, 1.57, 0.56, 0.36
L_K, TIRON, BOTE = PK - ZK - KH / 2 - 0.05, 0.14, 0.16  # hilo suelto, lo que tira de ella quien la agarra y su bote
LLEGA = cadena(4, 43, 2)
COGE = [a + 3 for a in cadena(4, 55, 2)]  # pose en que cada gorra cambia de color
# Tijeras (medidas desde el centro de la cuarta tarjeta): eje arriba y en su sitio, junto al hilo, y apertura.
T_ALTA, T_BAJA, ABIERTA = (0.07, 0.0, 1.12), (0.07, 0.0, KH / 2 + 0.22), 24.0
# Papelera y trozos de la tarjeta: (centro, ancho, pose en que cae, sitio dentro de la papelera, vuelco final).
CESTO = (-0.04, -0.8)
TROZOS = ((0.175, 0.21, 91, (CESTO[0] + 0.04, CESTO[1] + 0.045, SUELO + 0.235), 14.0),
          (-0.105, 0.35, 92, (CESTO[0], CESTO[1] - 0.045, SUELO + 0.23), -6.0))
# Servidor, las dos bolas de humo (sitio y radio) y la tercera: de dónde brota y dónde se posa.
SERVIDOR = (2.0, 0.7)
NUBES = (((2.17, 0.7, SUELO + 1.84), 0.16), ((2.33, 0.74, SUELO + 2.24), 0.2))
BROTA, POSA = (2.12, 0.68, SUELO + 1.46), (2.12, 0.68, SUELO + 1.67)
# Manos, medidas en el cuerpo (su derecha es -x): caída, en la tarjeta, señalando, saludando y en la caja.
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
AGARRA = (0.3 / E, (RAIL_Y - FILA) / E, (ZK - KH / 2 - SUELO) / E)
ALCANZA = (*AGARRA[:2], AGARRA[2] + (TIRON - BOTE) / E)  # en lo alto del bote, con la tarjeta aún sin bajar del todo
SENALA = [((XC - x) / E, (RAIL_Y - FILA) / E, (PG - L_BAJA - 0.98 - SUELO) / E) for x in X]
SALUDA, CAJA = (0.56, -0.02, 1.2), {s: (s * 0.24, -0.38, 0.6) for s in (-1, 1)}
LADO, MIRA = (1, 1, -1, -1), (26.0, 12.0, -12.0, -26.0)  # brazo que señala y giro de la cabeza hacia la tarjeta


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


class Pista:
    """El valor de una pieza en cada pose: queda quieta hasta el gesto siguiente. Los gestos se piden por orden."""

    def __init__(self, valor):
        self.v = [valor] * (FIN + 2)

    def __call__(self, f):
        return self.v[min(FIN + 1, max(0, f))]

    def pon(self, valores):
        valores = list(valores)
        for f, x in valores:
            self.v[f] = x
        f, x = valores[-1]
        self.v[f + 1:] = [x] * (FIN + 1 - f)
        return self

    def corta(self, f, valor):
        return self.pon([(f, valor)])

    def va(self, a, b, hasta, previo=0, pasa=0):
        """Gesto con peso desde el valor que tiene en `a`."""
        return self.pon(valores_gesto(a, b, self.v[a], hasta, previo, pasa))

    def tiembla(self, a, b, grados):
        r = self.v[a]
        mas = (lambda d: suma(r, d)) if isinstance(r, tuple) else (lambda d: r + d)
        return self.pon((f, r if f in (a, b) else mas(d)) for f, d in valores_sacude(a, b, grados))

    def salta(self, a, b, alto):
        r = self.v[a]
        return self.pon((f, r + alto * 4 * (f - a) * (b - f) / (b - a) ** 2) for f in range(a, b + 1))


class Tecnico:
    """Pistas de un técnico: sitio, rumbo (0 mira a -y), bote, cabeza (cabeceo + abajo, ladeo, giro + a su
    izquierda), manos y tramos en que anda."""

    def __init__(self, i):
        self.sitio, self.rumbo, self.sube = Pista((X[i], FILA)), Pista(0.0), Pista(0.0)
        self.cabeza, self.mano, self.anda = Pista((0.0, 0.0, 0.0)), {s: Pista(CAIDA[s]) for s in (-1, 1)}, ()


T = [Tecnico(i) for i in range(4)]
T4 = T[3]
T4.anda = ((80, 86),)
# Tarjeta grande: largo del cable, balanceo, giro y tamaño. Pequeñas: largo del hilo y balanceo.
CUELGA, BALANCEO, GIRO_K, TALLA_K = Pista(L_ALTA), Pista(0.0), Pista(0.0), Pista(1.0)
BAJA, MECE = [Pista(L_TOPE) for _ in X], [Pista(0.0) for _ in X]
# Tijeras (sitio y apertura), papelera, humo, servidor, llave inglesa, mata y taza.
TIJERA, FILO, PAPELERA = Pista(T_ALTA), Pista(ABIERTA), Pista(0.0)
HUMO, HUMO3, TALLA3 = [Pista(0.0), Pista(0.0)], Pista(BROTA), Pista(0.3)
TIEMBLA, LLAVE, MATA, TAZA = Pista(0.0), Pista(0.0), Pista((0.0, 0.0, 0.0)), Pista(0.0)

# comparten · 1: miran arriba y la tarjeta baja.
for _t, _m in zip(T, MIRA):
    _t.cabeza.va(1, 4, (-20.0, 0.0, _m))
CUELGA.va(2, 9, L_BAJA, 0, 0.1)
BALANCEO.tiembla(4, 10, 5.0)
MATA.tiembla(5, 10, (3.0, 5.0, 0.0))
# comparten · 12: la señalan en cadena.
for _t, _s, _a, _p in zip(T, LADO, cadena(4, 12, 2), SENALA):
    _t.mano[_s].va(_a, _a + 4, _p, 0.1, 0.1)
    _t.sube.salta(_a + 1, _a + 4, 0.07)
BALANCEO.tiembla(15, 22, 4.0)
HUMO[0].salta(14, 19, 0.1)
HUMO[1].salta(16, 22, 0.12)
# comparten · 25: la tarjeta se balancea y el servidor suelta otra bola de humo.
BALANCEO.tiembla(25, 30, 15.0)
HUMO3.va(25, 30, POSA, 0, 0.1)
TALLA3.va(25, 28, 1.0)
HUMO[0].va(26, 30, 0.22, 0, 0.15)
HUMO[1].va(27, 30, 0.22, 0, 0.15)
TIEMBLA.tiembla(25, 30, 4.0)
LLAVE.tiembla(25, 30, 9.0)
TAZA.salta(26, 29, 0.07)
for _t, _m in zip(T, (40.0, 44.0, 50.0, 62.0)):
    _t.cabeza.va(26, 30, (-8.0, 0.0, _m))
# reparte · 35: corte; la tarjeta grande sube, gira y desaparece.
for _t, _s, _m in zip(T, LADO, MIRA):
    _t.mano[_s].corta(35, CAIDA[_s])
    _t.cabeza.corta(35, (0.0, 0.0, 0.0)).va(35, 38, (-24.0, 0.0, _m))
for _p in HUMO:
    _p.corta(35, 0.0)
CUELGA.va(35, 40, L_ALTA, 0.1, 0)
GIRO_K.va(36, 40, 90.0)
TALLA_K.va(38, 40, 0.1)
MATA.tiembla(36, 41, (3.0, 5.0, 0.0))
HUMO[0].salta(37, 41, 0.08)
# reparte · 43: bajan las cuatro pequeñas.
for _t, _a, _hilo in zip(T, LLEGA, BAJA):
    _hilo.va(_a, _a + 4, L_K - TIRON, 0, 0.08)
    _t.cabeza.va(_a + 1, _a + 4, (-16.0, 0.0, 22.0))
HUMO[1].salta(45, 51, 0.1)
# reparte · 55: cada uno agarra la suya y cambia la gorra.
for _t, _a, _hilo in zip(T, cadena(4, 55, 2), BAJA):
    _t.mano[1].va(_a, _a + 2, ALCANZA).va(_a + 2, _a + 3, AGARRA)
    _t.sube.salta(_a + 1, _a + 3, BOTE)
    _hilo.va(_a + 2, _a + 3, L_K)
    _t.cabeza.va(_a + 1, _a + 3, (0.0, 0.0, 0.0))
MATA.tiembla(57, 63, (3.0, 5.0, 0.0))
TAZA.salta(58, 61, 0.06)
# baja · 69: corte (la caja, en las manos del cuarto); suelta la tarjeta y saluda.
T4.mano[-1].corta(69, CAJA[-1])
T4.sube.pon([(70, -0.03), (71, 0.0)]).salta(71, 73, 0.08)  # bota con la tarjeta lejos: se mece hacia +x
T4.rumbo.va(69, 72, -30.0)
T4.cabeza.va(69, 72, (0.0, 0.0, -14.0))
T4.mano[1].va(70, 73, SALUDA).pon([(74, suma(SALUDA, (0.16, 0, 0))), (75, suma(SALUDA, (-0.14, 0, 0.03))),
                                   (76, suma(SALUDA, (0.12, 0, 0))), (77, SALUDA)])
MECE[3].tiembla(71, 77, -13.0)
for _t, _a, _m in zip(T, (73, 72, 71), (26.0, 32.0, 40.0)):
    _t.cabeza.va(_a, _a + 3, (0.0, 0.0, _m))
HUMO[0].salta(72, 76, 0.08)
# baja · 79: se va con la caja y bajan las tijeras.
T4.rumbo.va(79, 82, 52.5)
T4.cabeza.va(79, 81, (0.0, 0.0, 0.0))
T4.mano[1].va(79, 82, CAJA[1])
T4.sitio.va(80, 86, BORDE)
TIJERA.va(80, 86, T_BAJA, 0, 0.08)
for _t, _a, _m in zip(T, (83, 82, 81), (40.0, 48.0, 58.0)):
    _t.cabeza.va(_a, _a + 3, (0.0, 0.0, _m))
MATA.tiembla(81, 86, (3.0, 5.0, 0.0))
# baja · 89: las tijeras cortan y las mitades caen en la papelera.
FILO.va(89, 91, 0.0, 0.25, 0).va(92, 95, 16.0)
TIJERA.va(92, 95, suma(T_BAJA, (0.0, 0.0, 0.14)))
BAJA[3].va(92, 95, L_K - 0.2, 0, 0.12)
MECE[3].va(92, 94, 9.0).va(94, 96, 0.0)  # el hilo, ya suelto, se aparta del eje de las tijeras y vuelve
PAPELERA.pon([(94, 0.0), (95, 0.16), (96, 0.0)])
TAZA.salta(91, 93, 0.06)
HUMO[1].salta(91, 95, 0.08)
T4.rumbo.va(90, 94, 8.0)
T4.sube.salta(91, 94, 0.1)
T4.cabeza.va(90, 93, (4.0, 0.0, -40.0))
for _t, _a, _m in zip(T, (92, 91, 90), (58.0, 50.0, 24.0)):
    _t.cabeza.va(_a, _a + 3, (12.0, 0.0, _m))


def marcha(t, f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in t.anda:
        if a < f < b:
            paso, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(paso) * junta, 0.04 * abs(cos(paso)) * junta
    return 0.0, 0.0


def a_la_escena(t, p, f):
    """Un punto del cuerpo de un técnico, en el mundo."""
    x, y = t.sitio(f)
    dx, dy = gira((p[0] * E, p[1] * E), t.rumbo(f))
    return x + dx, y + dy, SUELO + t.sube(f) + marcha(t, f)[1] + p[2] * E


def brazo(t, lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro: ni se encoge ni se estira de más."""
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(q - h for q, h in zip(t.mano[lado](f), hombro))
    return apunta(d), (1, 1, min(1.32, max(0.8, hypot(*d) / BRAZO)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    frente = gira((0, -0.26), CAMERA[2])
    sitios = dict(
        tarjeta=(XC, RAIL_Y, PG - L_BAJA - 0.53),
        tecnicos=((X[1] + X[2]) / 2, FILA, 1.0),
        tecnico4=a_la_escena(T4, (0, -0.1, 1.13), 1),
        servidor=(SERVIDOR[0] + frente[0], SERVIDOR[1] + frente[1], SUELO + 1.0),
        papelera=(*CESTO, SUELO + 0.46),
        comparten=(XC, RAIL_Y, PG - L_BAJA - 0.93),
        reparte=(KX[2], RAIL_Y, ZK + TIRON / 2),
        baja=(KX[3], RAIL_Y, ZK),
        foco=(-0.3, 0.2, 1.75),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in sitios.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(0, FIN + 2)}
    for f in range(1, FIN + 1):
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def grados(pista, eje, signo=1):
    """Función de la pose: el giro de `pista` (en grados) alrededor de un eje."""
    return lambda f: tuple(deg(signo * pista(f)) if i == eje else 0 for i in range(3))


# Piezas ----------------------------------------------------------------------------------------------


def hacer_taller(p):
    """Losa con una raya, pared verde agua con zócalo, cuarterón y cornisa, balda con tarros y tablero con
    herramientas (martillo, llave fija y un rollo de cable)."""
    cyl(p, (0, 0, S), 2.92, 0.012, LOSA, 0.004, n=112)
    box(p, (-0.2, -1.5, SUELO), (3.6, 0.06, 0.012), RAYA, 0.004)
    alto = TECHO - 0.31
    box(p, (0, W + 0.11, 0.31 + alto / 2), (4.9, 0.22, alto), AGUA, 0.02)
    box(p, (0, W - 0.012, S + 0.11), (4.86, 0.03, 0.2), AGUA_3, 0.01)
    box(p, (0, W - 0.006, 2.4), (4.5, 0.02, 1.7), AGUA_2, 0.012)
    box(p, (0, W + 0.13, TECHO + 0.03), (5.0, 0.3, 0.07), PORCELANA, 0.02)
    box(p, (-1.9, W - 0.13, 2.62), (0.9, 0.26, 0.04), MADERA, 0.012)
    for x, r, h, color in ((-2.15, 0.08, 0.22, CELESTE), (-1.9, 0.07, 0.16, MARFIL), (-1.65, 0.09, 0.26, NIEBLA)):
        cyl(p, (x, W - 0.14, 2.64 + h / 2), r, h, color, 0.02, n=24)
    box(p, (1.3, W - 0.02, 2.5), (1.3, 0.04, 0.9), TABLERO, 0.015)
    cyl(p, (0.9, W - 0.065, 2.42), 0.025, 0.5, MADERA_2, 0.008, n=14)
    box(p, (0.9, W - 0.07, 2.7), (0.26, 0.07, 0.1), GRAFITO, 0.02)
    box(p, (1.3, W - 0.055, 2.42), (0.07, 0.025, 0.5), brass(rims), 0.01)
    ring(p, (1.3, W - 0.055, 2.74), 0.07, 0.025, brass(rims), rot=FRONT)
    ring(p, (1.7, W - 0.07, 2.5), 0.16, 0.03, GRAFITO, rot=FRONT)


def hacer_banco(p):
    """Banco de madera con tornillo de banco, caja de herramientas, taza y una planta. Devuelve la mata y la taza."""
    g = group("Banco", p, (-0.55, 1.12, S))
    box(g, (0, 0, 0.78), (3.5, 0.62, 0.08), MADERA, 0.02)
    box(g, (0, -0.27, 0.68), (3.36, 0.03, 0.12), MADERA_2, 0.01)
    box(g, (0, 0, 0.2), (3.3, 0.5, 0.04), MADERA, 0.012)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * 1.62, sy * 0.22, 0.37), (0.1, 0.1, 0.74), MADERA_2, 0.015)
    box(g, (0.75, -0.1, 0.86), (0.22, 0.2, 0.08), GRAFITO, 0.02)
    box(g, (0.75, -0.1, 0.97), (0.26, 0.08, 0.16), CELESTE, 0.02)
    cyl(g, (0.75, -0.26, 0.96), 0.02, 0.3, brass(), 0.006, FRONT, n=12)
    box(g, (1.4, 0.02, 0.93), (0.5, 0.26, 0.22), CELESTE, 0.03)
    box(g, (1.4, 0.02, 1.055), (0.52, 0.28, 0.04), AZUL_3, 0.012)
    box(g, (1.4, 0.02, 1.095), (0.2, 0.04, 0.05), brass(), 0.012)
    taza = group("Taza", g, (-1.0, -0.12, 0.82))
    cyl(taza, (0, 0, 0.07), 0.06, 0.14, MARFIL, 0.018, n=24, top=0.07)
    ring(taza, (0.08, 0, 0.07), 0.035, 0.012, MARFIL, rot=FRONT)
    cyl(g, (-1.5, 0, 0.92), 0.11, 0.2, BARRO, 0.025, n=28, top=0.14)
    mata = group("Mata", g, (-1.5, 0, 1.02))
    for i, (giro, incl, alto) in enumerate(((20, 8, 0.5), (140, 20, 0.42), (255, 18, 0.46))):
        rama = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(rama, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA_1, 0.003, n=10)
        ball(rama, (0, 0, alto), (0.035, 0.1, 0.17), HOJA_1 if i % 2 else HOJA_2, n=16)
    return mata, taza


def hacer_carril(p):
    """Carril de latón sobre dos pescantes con tornapunta, el carro de la tarjeta grande y cuatro casquillos."""
    cyl(p, (-0.25, RAIL_Y, RAIL_Z), 0.035, 4.5, brass(), 0.01, (0, pi / 2, 0), n=20)
    for x in (-2.5, 2.0):
        ball(p, (x, RAIL_Y, RAIL_Z), 0.06, brass(), n=16)
    for x in (-2.25, 1.85):
        box(p, (x, 0.55, RAIL_Z + 0.085), (0.1, 1.9, 0.1), MADERA_2, 0.02)
        box(p, (x, RAIL_Y, RAIL_Z + 0.01), (0.14, 0.12, 0.12), brass(rims), 0.02)
        line(p, [(x, W - 0.02, 2.9), (x, 0.45, RAIL_Z + 0.04)], 0.028, brass(rims))
        box(p, (x, W - 0.014, 3.1), (0.22, 0.03, 0.62), AGUA_3, 0.01)
    box(p, (XC, RAIL_Y, RAIL_Z - 0.02), (0.24, 0.13, 0.14), GRAFITO, 0.03)
    for s in (-1, 1):
        cyl(p, (XC + s * 0.07, RAIL_Y, RAIL_Z + 0.06), 0.05, 0.05, brass(), 0.01, FRONT, n=20)
    for x in KX:
        cyl(p, (x, RAIL_Y, RAIL_Z), 0.06, 0.12, brass(rims), 0.012, (0, pi / 2, 0), n=20)


def colgada(p, sitio, giro, grosor, largo, balanceo):
    """Eje, péndulo e hilo de una tarjeta que cuelga. Devuelve (el eje, que se esconde, y el grupo que baja)."""
    eje = group("Colgada", p, sitio, (0, 0, deg(giro)))
    pend = group("Péndulo", eje)
    hilo = cyl(pend, Z, grosor, 1.0, GRAFITO, 0.003, n=10)
    baja = group("Cuelga", pend)
    graba(pend, GIRA, grados(balanceo, 1))
    graba(hilo, "location", lambda f: (0, 0, -largo(f) / 2))
    graba(hilo, "scale", lambda f: (1, 1, largo(f)))
    graba(baja, "location", lambda f: (0, 0, -largo(f)))
    return eje, baja


def hacer_tarjeta(p, giro):
    """La tarjeta de cuenta: azul, con pinza de latón, banda, silueta en relieve, chip y tres renglones."""
    ve, baja = colgada(p, (XC, RAIL_Y, PG), giro, 0.014, CUELGA, BALANCEO)
    t = group("Tarjeta de cuenta", baja)
    box(t, (0, 0, -0.04), (0.26, 0.08, 0.1), brass(), 0.02)
    box(t, (0, 0, -0.53), (1.4, 0.04, 0.9), AZUL, 0.05)
    box(t, (0, -0.014, -0.2), (1.3, 0.02, 0.12), AZUL_3, 0.008)
    ball(t, (-0.38, -0.022, -0.47), (0.14, 0.035, 0.14), AZUL_2)
    ball(t, (-0.38, -0.022, -0.78), (0.25, 0.03, 0.17), AZUL_2)
    box(t, (0.1, -0.022, -0.4), (0.2, 0.014, 0.14), brass(), 0.006)
    for z, ancho in ((-0.58, 0.56), (-0.7, 0.56), (-0.82, 0.36)):
        box(t, (0.36 - (0.56 - ancho) / 2, -0.022, z), (ancho, 0.012, 0.055), AZUL_2, 0.005)
    graba(t, GIRA, grados(GIRO_K, 2))
    graba(t, "scale", lambda f: (TALLA_K(f),) * 3)
    visible(ve, (1, 40))


def silueta(g, x=-0.1):
    """Cabeza y hombros en relieve sobre una tarjeta pequeña."""
    ball(g, (x, -0.017, 0.055), (0.055, 0.012, 0.055), MARFIL, n=16)
    ball(g, (x, -0.017, -0.085), (0.1, 0.012, 0.065), MARFIL, n=16)


def hacer_tarjetita(p, i, giro):
    """Tarjeta pequeña de un color, con pinza y silueta, colgada de su hilo. La cuarta se esconde al cortarla."""
    ve, baja = colgada(p, (KX[i], RAIL_Y, PK), giro, 0.01, BAJA[i], MECE[i])
    box(baja, (0, 0, -0.03), (0.12, 0.055, 0.07), brass(), 0.015)
    cuerpo = group("Entera", baja, (0, 0, -0.05 - KH / 2))
    box(cuerpo, Z, (KW, 0.03, KH), COLORES[i], 0.02)
    silueta(cuerpo)
    visible(ve, (LLEGA[i], FIN))
    if i == 3:
        visible(cuerpo, (1, 90))


def hacer_trozos(p, giro):
    """Los dos trozos de la cuarta tarjeta: aparecen al cortarla y caen en arco, uno tras otro, en la papelera."""
    marco = group("Trozos", p, (KX[3], RAIL_Y, ZK), (0, 0, deg(giro)))
    for x, ancho, a, fin, vuelco in TROZOS:
        g = group("Trozo", marco, (x, 0, 0))
        box(g, Z, (ancho, 0.03, KH), COLORES[3], 0.02)
        if x < 0:
            silueta(g, -0.1 - x)
        fin = (*gira((fin[0] - KX[3], fin[1] - RAIL_Y), -giro), fin[2] - ZK)
        graba(g, "location", Pista((x, 0.0, 0.0)).pon(valores_lanza(a, a + 3, (x, 0.0, 0.0), fin, 0.15)))
        graba(g, GIRA, grados(Pista(0.0).va(a, a + 3, vuelco), 1))
        visible(g, (91, FIN))


def hacer_tijeras(p, giro):
    """Tijeras de latón enormes, de punta: una hoja pasa por delante de la tarjeta y la otra por detrás; el eje
    queda junto al hilo, sin tocarlo."""
    ve = group("Tijeras", p, (KX[3], RAIL_Y, ZK), (0, 0, deg(giro)))
    g = group("Bajan", ve, T_ALTA)
    for s in (-1, 1):  # la de delante abre la punta hacia -x; la de atrás, hacia +x
        h = group("Hoja", g, (0, s * 0.055, 0))
        box(h, (0, 0, -0.37), (0.1, 0.026, 0.74), brass(LATON_2), 0.012)
        box(h, (-s * 0.045, 0, 0.17), (0.06, 0.026, 0.3), brass(), 0.012)
        ring(h, (-s * 0.12, 0, 0.42), 0.11, 0.028, brass(), rot=FRONT)
        graba(h, GIRA, grados(FILO, 1, -s))
    cyl(g, Z, 0.05, 0.15, brass(rims), 0.01, FRONT, n=20)
    graba(g, "location", TIJERA)
    visible(ve, (80, FIN))


def hacer_papelera(p):
    """Papelera de varillas: fondo, dos aros y seis varillas. Deja ver los trozos dentro. Se aplasta al recibirlos."""
    g = group("Papelera", p, (*CESTO, SUELO))
    cyl(g, (0, 0, 0.015), 0.21, 0.03, GRAFITO, 0.008, n=32)
    ring(g, (0, 0, 0.34), 0.26, 0.02, brass(rims))
    ring(g, (0, 0, 0.18), 0.23, 0.012, brass(rims))
    for k in range(6):
        c, s = cos(k * pi / 3), sin(k * pi / 3)
        line(g, [(0.2 * c, 0.2 * s, 0.03), (0.26 * c, 0.26 * s, 0.34)], 0.012, GORRA)
    graba(g, "scale", lambda f: (1 + PAPELERA(f) / 2, 1 + PAPELERA(f) / 2, 1 - PAPELERA(f)))


def hacer_servidor(p, giro):
    """Torre de porcelana con frente azul tinta, tres ranuras, piloto ámbar y banda menta; arriba, una grieta con la
    llave inglesa clavada. Tiembla al soltar humo."""
    g = group("Servidor", p, (*SERVIDOR, SUELO), (0, 0, deg(giro)))
    box(g, (0, 0, 0.75), (0.55, 0.5, 1.5), PORCELANA, 0.05)
    box(g, (0, -0.252, 0.62), (0.45, 0.02, 1.0), TINTA, 0.012)
    for k in range(3):
        box(g, (0, -0.264, 0.3 + k * 0.2), (0.34, 0.012, 0.07), CARA, 0.004)
    cyl(g, (0, -0.265, 0.95), 0.06, 0.02, lit(amber, 1.4), 0.006, FRONT, n=20)
    box(g, (0, 0, 1.3), (0.57, 0.52, 0.2), mint, 0.02)
    box(g, (-0.12, -0.03, 1.5), (0.24, 0.13, 0.012), CARA, 0.004)
    llave = group("Llave inglesa", g, (-0.12, -0.03, 1.44), (0, deg(-14), 0))
    box(llave, (0, 0, 0.36), (0.1, 0.04, 0.72), brass(), 0.015)
    box(llave, (0, 0, 0.76), (0.28, 0.045, 0.1), brass(), 0.02)
    for s in (-1, 1):
        box(llave, (s * 0.1, 0, 0.87), (0.08, 0.05, 0.16), brass(), 0.02)
    graba(g, GIRA, lambda f: (0, deg(TIEMBLA(f)), deg(giro)))
    graba(llave, GIRA, lambda f: (0, deg(-14 + LLAVE(f)), 0))


def bola_de_humo(p, sitio, r):
    g = group("Humo", p, sitio)
    ball(g, Z, r, HUMO_1)
    ball(g, (-0.6 * r, 0.08, -0.2 * r), 0.62 * r, HUMO_2)
    ball(g, (0.55 * r, -0.06, 0.3 * r), 0.5 * r, HUMO_2)
    return g


def hacer_humo(p):
    """Dos bolas de humo sobre el servidor, que se mecen, y la tercera, que brota de la grieta en `comparten`."""
    for (sitio, r), pista in zip(NUBES, HUMO):
        graba(bola_de_humo(p, sitio, r), "location", lambda f, s=sitio, pista=pista: suma(s, (0, 0, pista(f))))
    ve = group("Humo nuevo", p)
    g = bola_de_humo(ve, BROTA, 0.15)
    graba(g, "location", HUMO3)
    graba(g, "scale", lambda f: (TALLA3(f),) * 3)
    visible(ve, (25, 34))


def hacer_tecnico(p, i):
    """Técnico de chaqueta mostaza, articulado como en `sala`, con dos gorras que se alternan: gris y de su color.
    El cuarto anda y lleva una caja en `baja`."""
    t = T[i]
    c = group("Técnico", p, Z, Z, E)
    for s in (-1, 1):
        pierna = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(pierna, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(pierna, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        if t.anda:
            graba(pierna, GIRA, lambda f, s=s: (deg(s * marcha(t, f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, MOSTAZA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, MOSTAZA, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        graba(b, GIRA, lambda f, s=s: brazo(t, s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(t, s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, MOSTAZA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.13), (0.205, 0.17, 0.17), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    for copa, visera, tramo in ((GORRA, GORRA_2, (1, COGE[i] - 1)), (COLORES[i], COLORES[i], (COGE[i], FIN))):
        gorra = group("Gorra", n)
        ball(gorra, (0, 0.005, 0.25), (0.214, 0.208, 0.135), copa)
        box(gorra, (0, -0.24, 0.235), (0.3, 0.2, 0.03), visera, 0.014)
        visible(gorra, tramo)
    if t.anda:
        ve = group("Caja", c)
        box(ve, (0, -0.38, 0.6), (0.42, 0.3, 0.28), CARTON, 0.02)
        box(ve, (0, -0.38, 0.75), (0.45, 0.33, 0.04), CARTON_2, 0.012)
        box(ve, (0, -0.534, 0.6), (0.09, 0.012, 0.2), MARFIL, 0.004)
        visible(ve, (69, FIN))
    graba(c, "location", lambda f: a_la_escena(t, Z, f))
    graba(c, GIRA, grados(t.rumbo, 2))
    graba(n, GIRA, lambda f: tuple(deg(v) for v in t.cabeza(f)))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=CELESTE)
    giro = cfg.get("angle", CAMERA[2])
    hacer_taller(parent)
    mata, taza = hacer_banco(parent)
    graba(mata, GIRA, lambda f: tuple(deg(v) for v in MATA(f)))
    graba(taza, "location", lambda f: (-1.0, -0.12, 0.82 + TAZA(f)))
    hacer_carril(parent)
    hacer_tarjeta(parent, giro)
    for i in range(4):
        hacer_tarjetita(parent, i, giro)
        hacer_tecnico(parent, i)
    hacer_trozos(parent, giro)
    hacer_tijeras(parent, giro)
    hacer_papelera(parent)
    hacer_servidor(parent, giro)
    hacer_humo(parent)
    return dict(ACCIONES)
