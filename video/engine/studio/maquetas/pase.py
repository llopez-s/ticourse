"""El pase: el resguardo abre la puerta menta y no la ámbar; una llave maestra abriría las dos.

Un pasillo de pared lila grisáceo con dos puertas grandes, una menta y otra ámbar. Delante de cada una, un lector de pie
con su torno de latón; encima, una ventanilla de postigos y, sobre la cornisa, un reloj de arena. Detrás de cada puerta
espera su servidor (banda menta o ámbar). La técnica, de mostaza, lleva un resguardo enorme. A la izquierda, una planta;
delante, un banco con una taza. No hay letras ni cifras.

- `uno`: la técnica presenta el resguardo en el lector de la puerta menta, que se inclina a mirarlo y enciende su piloto
  en menta; la puerta se abre, ella llega al umbral y el reloj de arena de esa puerta da media vuelta.
- `segundo`: (corte: ella en el pasillo, puerta menta abierta) presenta el mismo resguardo en la puerta ámbar: el lector
  dice que no, el resguardo rebota, se abre la ventanilla, asoma una campana y cae un disco coral con aspa.
- `maestro`: (corte: pasillo vacío, puertas cerradas) baja una llave maestra gigante, da un cuarto de vuelta y las dos
  puertas se abren a la vez; sobre la pared sube una sirena coral que gira.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  uno      1 mira al lector, da dos pasos y levanta el resguardo ante él (8)                    reposo 9-10
          11 el lector se echa atrás y se inclina (15): piloto en menta; gira el torno          reposo 19-20
          21 la puerta menta se abre (pasa en 24), ella entra al umbral y el reloj se voltea    reposo 29-32
  segundo 33 cruza el pasillo hasta el lector ámbar y levanta el resguardo (41)                 reposo 42-43
          44 el lector se inclina, se endereza y niega (piloto coral en 48); el resguardo rebota  reposo 53-54
          55 se abren los postigos, asoma la campana y se balancea; cae el disco (golpe en 60)  reposo 63-66
  maestro 67 baja la llave maestra (aparece en 68); los lectores se vuelven a mirarla           reposo 76-77
          78 la llave da un cuarto de vuelta y las dos puertas se abren a la vez (pasan en 84)  reposo 87-88
          89 sube la sirena coral y da una vuelta; tiemblan la llave y los relojes              reposo 95-98

La escena está girada `ESC` grados: la cámara ve la pared casi de frente, 14 grados desde la derecha. Las puertas tienen
las bisagras a la izquierda y abren hacia el pasillo, así que abiertas dejan ver el servidor.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tau

from maquetas.gestos import valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.45, 30, 15)
ACCIONES = dict(uno=[1, 32], segundo=[33, 66], maestro=[67, 98])
# El resguardo y el lector pasados, la puerta y el reloj de más, el resguardo otra vez, el rebote, los postigos, la
# campana en lo alto, la llave arriba y pasada, su giro de más, las puertas de más y la sirena en lo más alto.
EXTREMOS = [7, 15, 24, 27, 40, 49, 57, 59, 68, 73, 82, 84, 92]
# La campana, fuera de la ventanilla; el disco coral, posado; la llave maestra, abajo.
LATE_ANCHORS = {"ventanilla": 58, "segundo": 60, "maestro": 75}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "puerta1": (-1.4074, 0.8448, 1.96),  # la hoja menta, arriba (cerrada 1-20 y 67-79)
    "puerta2": (0.7458, 1.4622, 1.96),  # la hoja ámbar, arriba (cerrada 1-79)
    "lector": (-0.0355, -0.239, 1.354),  # la cabeza del lector de la puerta menta (siempre)
    "resguardo": (-1.2695, -1.4208, 0.984),  # el resguardo, en la mano de la técnica al empezar (1-3)
    "tecnica": (-1.3129, -1.2017, 1.2554),  # la cara de la técnica, en la salida (1-3)
    "ventanilla": (0.8285, 1.1738, 2.68),  # la campana, fuera de la ventanilla de la puerta ámbar (58-66)
    "uno": (-1.5516, 0.8035, 0.994),  # el umbral de la puerta menta, donde acaba la técnica (28-32)
    "segundo": (1.0609, 0.9076, 0.784),  # el disco coral, ante la puerta ámbar (60-66)
    "maestro": (0.2705, 0.1088, 2.1),  # la llave maestra, en el aire (75-98)
    "foco": (-0.0417, 0.5082, 1.35),  # entre las dos puertas
}

S = 0.36  # suelo: la losa, sobre la tapa de la peana
PISO = S + 0.014  # la alfombra del pasillo
FELPUDO = PISO + 0.01
FIN = ACCIONES["maestro"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 16  # giro de la escena en el mundo; la cámara queda 14 grados a su derecha
GIRA = "rotation_euler"

LILA, LILA_2, LILA_3, MORADO = "#b9b3d1", "#d0cbe3", "#8a83b0", "#77709f"
FONDO, FONDO_2, LOSA = "#5d5785", "#46416b", "#e9e5f1"
MENTA_2, MENTA_3, AMBAR_2, AMBAR_3 = "#8fe6d6", "#c9efe6", "#ffd08f", "#ffe3b3"
MOSTAZA, COLETA, PIEL = "#d9a441", "#2b2330", "#c98d6b"
MARFIL, GRIS, TINTA, ARENA = "#f7efdc", "#8e96a6", "#2f4f8f", "#e3b565"
MADERA, MADERA_2, BARRO, HOJA_1, HOJA_2 = "#e2c08e", "#a87a47", "#c9775a", "#3f8f6c", "#63b184"

# Pared: plano de delante, grosor y alto. Puertas: centros; bisagra a la izquierda, abren hacia fuera.
W, G, TECHO = 1.2, 0.24, 2.9
D = (-1.12, 1.12)
ABRE = 86.0
LECTOR = tuple((d + 1.02, -0.05) for d in D)
# La técnica: escala, hombro, brazo y sus sitios (salida, ante cada lector, umbral, corte y tras el rebote).
E, HOMBRO, BRAZO = 0.78, (0.24, -0.02, 0.86), 0.43
P0, P1, T1 = (-1.62, -0.72), (LECTOR[0][0] - 1.12, -0.13), (D[0] - 0.15, W + 0.08)
Q0, P2, P2B = (0.6, -0.62), (LECTOR[1][0] - 1.12, -0.13), (0.66, -0.2)
# Manos, medidas en el cuerpo (su derecha es -x): caída, enseñando, presentando, llevando, rebotada y baja.
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
MUESTRA, PRESENTA, LLEVA = (-0.12, -0.36, 0.5), (-0.2, -0.38, 1.12), (-0.38, -0.1, 0.55)
REBOTE, BAJA, ALEGRE = (-0.3, 0.05, 1.2), (-0.46, -0.2, 0.42), (0.42, -0.2, 0.95)
# Campana, disco, llave y sirena.
VENTANA = 2.6875
DENTRO, FUERA = W + 0.42, W - 0.3
DISCO = (D[1] + 0.15, W - 0.62)
ALTA, FLOTA = (0.29, 0.03, 2.72), (0.29, 0.03, 2.1)
SIRENA_XY, ABAJO, ARRIBA = (-0.16, W + 0.66), 2.2, 2.92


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


# La técnica: sitio, rumbo (0 mira a -y), altura, cabeza (cabeceo + abajo, ladeo, giro + a su izquierda) y manos.
CUERPO, RUMBO, SUBE, CABEZA = Pista(P0), Pista(20.0), Pista(0.0), Pista((0.0, 0.0, 0.0))
MANO = {-1: Pista(MUESTRA), 1: Pista(CAIDA[1])}
VUELTA = Pista(0.0)  # giro del resguardo hacia el lector
ANDA = ((3, 8), (22, 28), (34, 40), (47, 51))
# Lectores (inclinación hacia quien presenta, giro de la cabeza y torno), hojas, relojes y lo demás.
INCLINA, VUELVE, TORNO = [Pista(0.0), Pista(0.0)], [Pista(0.0), Pista(0.0)], [Pista(0.0), Pista(0.0)]
HOJA, RELOJ = [Pista(0.0), Pista(0.0)], [Pista(0.0), Pista(0.0)]
POSTIGO, CAMPANA, BADAJO = Pista(0.0), Pista(DENTRO), Pista(0.0)
LLAVE, LLAVE_G, SIRENA, SIRENA_G = Pista(ALTA), Pista(0.0), Pista(ABAJO), Pista(0.0)
MATA, TAZA = Pista((0.0, 0.0, 0.0)), Pista(0.0)
_sitios, _formas = valores_cae(56, 62, (*DISCO, 2.7), (*DISCO, FELPUDO))
DISCO_P, DISCO_F = Pista((*DISCO, 2.7)).pon(_sitios), Pista((1.0, 1.0, 1.0)).pon(_formas)

# uno · 1: mira al lector, anda y presenta el resguardo.
SUBE.pon([(2, -0.03), (3, 0.0)])
CABEZA.va(1, 3, (0.0, 0.0, 35.0)).va(5, 8, (-14.0, 0.0, 0.0))
RUMBO.va(2, 5, 105.0).va(6, 8, 82.0)
CUERPO.va(3, 8, P1)
MANO[-1].va(4, 8, PRESENTA, 0, 0.12)
VUELTA.va(5, 8, 30.0)
# uno · 11: el lector lo mira y acepta.
INCLINA[0].va(11, 16, 30.0, 0.2, 0.12)
TORNO[0].va(13, 18, 120.0, 0.08, 0.1)
SUBE.salta(15, 18, 0.11)
CABEZA.va(15, 18, (8.0, 0.0, 0.0))
MANO[1].va(15, 18, ALEGRE, 0, 0.1)
# uno · 21: la puerta se abre, ella entra y el reloj se voltea.
HOJA[0].va(21, 25, ABRE, 0.06, 0.08)
INCLINA[0].va(21, 24, 0.0)
VUELVE[0].va(22, 26, -54.0, 0, 0.1)
MANO[-1].va(21, 24, LLEVA)
MANO[1].va(21, 23, CAIDA[1])
VUELTA.va(21, 24, 0.0)
RUMBO.va(21, 24, 170.0)
CUERPO.va(22, 28, T1)
CABEZA.va(24, 28, (-24.0, 0.0, 10.0))
RELOJ[0].va(23, 28, 180.0, 0.06, 0.08)
MATA.tiembla(23, 28, (3.0, 5.0, 0.0))
# segundo · 33: corte; cruza hasta el lector ámbar.
for _pista, _valor in ((CUERPO, Q0), (RUMBO, 50.0), (CABEZA, (0.0, 0.0, 0.0)), (MANO[-1], MUESTRA), (VUELVE[0], 0.0),
                       (TORNO[0], 0.0)):
    _pista.corta(33, _valor)
CABEZA.va(33, 35, (0.0, 0.0, 30.0)).va(36, 40, (-14.0, 0.0, 0.0))
RUMBO.va(34, 37, 96.0).va(38, 40, 82.0)
CUERPO.va(34, 40, P2)
MANO[-1].va(37, 41, PRESENTA, 0, 0.12)
VUELTA.va(38, 41, 30.0)
# segundo · 44: el lector lo rechaza y el resguardo rebota.
INCLINA[1].va(44, 47, 30.0, 0.2, 0).va(47, 50, -8.0).va(50, 52, 0.0)
VUELVE[1].tiembla(47, 52, 34.0)
TORNO[1].tiembla(47, 52, 16.0)
MANO[-1].va(47, 49, REBOTE).va(49, 52, BAJA)
MANO[1].va(47, 49, (0.5, -0.1, 0.95)).va(49, 52, CAIDA[1])
VUELTA.va(47, 50, 0.0)
CUERPO.va(47, 51, P2B)
SUBE.salta(47, 51, 0.1)
RUMBO.va(49, 52, 68.0)
CABEZA.va(47, 49, (-14.0, 0.0, 0.0)).va(49, 52, (6.0, 8.0, 0.0))
# segundo · 55: ventanilla, campana y disco coral.
POSTIGO.va(55, 58, 112.0, 0, 0.1)
CAMPANA.va(56, 59, FUERA, 0, 0.1)
BADAJO.tiembla(58, 62, 30.0)
CABEZA.va(55, 58, (-26.0, 0.0, -6.0))
INCLINA[1].va(56, 59, -14.0)
RELOJ[1].tiembla(58, 62, 9.0)
SUBE.salta(60, 62, 0.07)
TAZA.salta(60, 62, 0.07)
# maestro · 67: corte; baja la llave y los lectores la miran.
for _pista, _valor in ((HOJA[0], 0.0), (RELOJ[0], 0.0), (INCLINA[1], 0.0), (POSTIGO, 0.0), (CAMPANA, DENTRO)):
    _pista.corta(67, _valor)
LLAVE.va(68, 75, FLOTA, 0, 0.1)
VUELVE[0].va(69, 73, 150.0, 0, 0.08)
INCLINA[0].va(69, 73, -16.0)
INCLINA[1].va(70, 74, -18.0)
MATA.tiembla(70, 75, (3.0, 5.0, 0.0))
# maestro · 78: la llave gira y las dos puertas se abren.
LLAVE_G.va(78, 84, -90.0, 0.12, 0.1)
for _i in (0, 1):
    HOJA[_i].va(80, 86, ABRE, 0.05, 0.08)
    TORNO[_i].va(81, 86, 120.0, 0, 0.1)
    INCLINA[_i].va(82, 86, 0.0)
    VUELVE[_i].va(82, 86, -54.0, 0, 0.1 * _i)
# maestro · 89: la sirena.
SIRENA.va(89, 93, ARRIBA, 0, 0.1)
SIRENA_G.va(89, 94, 360.0)
LLAVE_G.tiembla(90, 94, 9.0)
TAZA.salta(90, 92, 0.07)
for _i in (0, 1):
    RELOJ[_i].tiembla(90, 94, 10.0)
    INCLINA[_i].va(90, 93, -20.0)


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
    return 0.0, 0.0


def a_la_escena(p, f):
    """Un punto del cuerpo de la técnica, en la escena."""
    x, y = CUERPO(f)
    dx, dy = gira((p[0] * E, p[1] * E), RUMBO(f))
    return x + dx, y + dy, PISO + SUBE(f) + marcha(f)[1] + p[2] * E


def mano(lado, f):
    """Dónde está la mano, medida en el cuerpo: el brazo ni se encoge ni se estira de más."""
    p = MANO[lado](f)
    if lado > 0:  # el brazo libre se balancea al andar
        p = (p[0], p[1] + 0.2 * sin(deg(marcha(f)[0]) * 1.6), p[2])
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(q - h for q, h in zip(p, hombro))
    k = min(1.32, max(0.8, hypot(*d) / BRAZO)) * BRAZO / hypot(*d)
    return tuple(h + q * k for h, q in zip(hombro, d))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
    d = tuple(q - h for q, h in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, hypot(*d) / BRAZO)


def resguardo(f):
    """El borde de abajo del resguardo: va en la mano derecha."""
    return a_la_escena(mano(-1, f), f)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        puerta1=(D[0], W, S + 1.6),
        puerta2=(D[1], W, S + 1.6),
        lector=(LECTOR[0][0], LECTOR[0][1] - 0.17, PISO + 0.98),
        resguardo=suma(resguardo(1), (0, 0, 0.22)),
        tecnica=a_la_escena((0, -0.1, 1.13), 1),
        ventanilla=(D[1], FUERA, 2.68),
        uno=(T1[0], W, PISO + 0.62),
        segundo=(*DISCO, FELPUDO + 0.4),
        maestro=FLOTA,
        foco=(0.1, 0.5, 1.35),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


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


def hacer_suelo(escena):
    """Losa clara, alfombra del pasillo con su cenefa y un felpudo ante cada puerta."""
    cyl(escena, (0, 0, S - 0.006), 2.92, 0.012, LOSA, 0.004, n=112)
    box(escena, (0, 0.05, S + 0.007), (4.5, 2.4, 0.014), MORADO, 0.006)
    box(escena, (0, -1.03, PISO), (4.3, 0.05, 0.006), LILA_2, 0.002)
    for d, color in zip(D, (MENTA_3, AMBAR_3)):
        box(escena, (d, W - 0.5, PISO + 0.004), (0.9, 0.56, 0.012), color, 0.005)


def hacer_muro(escena):
    """Tres machones con rodapié y cuarterón, cornisa, marcos, umbrales, dinteles y un aplique de latón."""
    alto, medio = TECHO - S, W + G / 2
    for x, w in ((-2.0, 0.62), (0.0, 1.1), (2.0, 0.62)):
        box(escena, (x, medio, S + alto / 2), (w, G, alto), LILA, 0.02)
        box(escena, (x, W - 0.012, S + 0.1), (w - 0.03, 0.03, 0.18), LILA_3, 0.01)
        box(escena, (x, W - 0.008, S + 1.32), (w - 0.22, 0.02, 1.5), LILA_2, 0.012)
    box(escena, (0, medio + 0.03, TECHO + 0.03), (4.74, G + 0.18, 0.07), PORCELANA, 0.02)
    for i, d in enumerate(D):
        for s in (-1, 1):
            box(escena, (d + s * 0.54, medio, S + 1.02), (0.08, G + 0.04, 2.04), PORCELANA, 0.015)
            box(escena, (d + s * 0.47, medio, 2.685), (0.24, G - 0.024, 0.43), LILA, 0.01)
        box(escena, (d, medio, S + 2.075), (1.2, G + 0.05, 0.09), PORCELANA, 0.02)
        box(escena, (d, medio, S + 0.008), (1.0, G + 0.06, 0.016), brass(), 0.004)
        if i:  # el nicho de la campana, detrás del hueco de la ventanilla
            box(escena, (d - 0.1, W + 0.82, 2.46), (0.96, 0.04, 0.52), CARA, 0.01)
        else:
            box(escena, (d, medio, 2.685), (0.72, G - 0.05, 0.43), LILA, 0.01)
        # La sala de detrás: suelo, costado y fondo.
        box(escena, (d - 0.05, W + 0.66, S + 0.007), (1.24, 0.84, 0.014), FONDO_2, 0.004)
        box(escena, (d - 0.66, W + 0.66, S + 1.1), (0.04, 0.84, 2.2), FONDO, 0.01)
        box(escena, (d - 0.05, W + 1.06, S + 1.1), (1.26, 0.04, 2.2), FONDO, 0.01)
    cyl(escena, (0, W - 0.015, 2.62), 0.1, 0.03, brass(), 0.01, FRONT, n=28)
    cyl(escena, (0, W - 0.09, 2.62), 0.025, 0.14, brass(), 0.006, FRONT, n=14)
    ball(escena, (0, W - 0.2, 2.62), 0.1, lit(amber, 1.0), n=24)


def hacer_puerta(escena, i, color, claro):
    """Hoja con dos cuarterones, ojo de buey, zócalo de latón, pomo y bisagras. El origen está en la bisagra."""
    h = group("Hoja", escena, (D[i] - 0.495, W + 0.03, PISO + 0.016))
    box(h, (0.49, 0.05, 0.985), (0.97, 0.08, 1.95), color, 0.03)
    for z, a in ((1.38, 0.86), (0.52, 0.56)):
        box(h, (0.49, 0.003, z), (0.66, 0.02, a), claro, 0.02)
    box(h, (0.49, 0.004, 0.11), (0.8, 0.014, 0.12), brass(), 0.006)
    cyl(h, (0.49, -0.006, 1.5), 0.15, 0.016, CARA, 0.004, FRONT, n=40)
    ring(h, (0.49, -0.012, 1.5), 0.15, 0.022, brass(), rot=FRONT)
    cyl(h, (0.89, 0.0, 0.95), 0.055, 0.03, brass(), 0.008, FRONT, n=24)
    ball(h, (0.89, -0.045, 0.95), 0.045, brass(), n=20)
    for z in (0.35, 1.6):
        cyl(h, (0, 0, z), 0.03, 0.18, brass(), 0.008, n=16)
    return h


def hacer_servidor(escena, i, banda):
    """Torre de porcelana con frente azul tinta, tres ranuras, piloto y la banda de su color."""
    g = group("Servidor", escena, (D[i] + 0.02, W + 0.68, PISO))
    box(g, (0, 0, 0.75), (0.55, 0.5, 1.5), PORCELANA, 0.05)
    box(g, (0, -0.252, 0.62), (0.45, 0.02, 1.0), TINTA, 0.012)
    for k in range(3):
        box(g, (0, -0.264, 0.3 + k * 0.2), (0.34, 0.012, 0.07), CARA, 0.004)
    cyl(g, (0, -0.265, 0.95), 0.06, 0.02, lit(mint, 1.4), 0.006, FRONT, n=20)
    box(g, (0, 0, 1.3), (0.57, 0.52, 0.2), banda, 0.02)


def hacer_reloj(escena, i):
    """Reloj de arena sobre la cornisa, en un eje de latón. Devuelve el grupo que se voltea."""
    x, y, z = D[i], W + G / 2, TECHO + 0.375
    cyl(escena, (x, y + 0.21, z - 0.15), 0.025, 0.34, brass(), 0.008, n=16)
    cyl(escena, (x, y + 0.1, z), 0.02, 0.24, brass(), 0.006, FRONT, n=14)
    g = group("Reloj de arena", escena, (x, y, z))
    for s in (-1, 1):
        cyl(g, (0, 0, s * 0.22), 0.16, 0.04, brass(), 0.012, n=36)
    for k in range(3):
        a = k * tau / 3 + 0.5
        cyl(g, (0.135 * cos(a), 0.135 * sin(a), 0), 0.014, 0.42, brass(), 0.004, n=10)
    cyl(g, (0, 0, 0.105), 0.03, 0.19, NIEBLA, 0.004, n=28, top=0.125)
    cyl(g, (0, 0, -0.105), 0.125, 0.19, ARENA, 0.004, n=28, top=0.03)
    ring(g, Z, 0.04, 0.014, brass())
    return g


def hacer_lector(escena, i, color):
    """Lector de pie: peana, fuste, torno de tres brazos y cabeza con ojo, ranura y piloto.
    Devuelve la cabeza, el torno y los dos pilotos (apagado y encendido)."""
    g = group("Lector", escena, (*LECTOR[i], PISO))
    cyl(g, (0, 0, 0.03), 0.22, 0.06, brass(), 0.02, n=40)
    cyl(g, (0, 0, 0.35), 0.07, 0.6, PORCELANA, 0.02, n=28)
    for z in (0.12, 0.58):
        cyl(g, (0, 0, z), 0.085, 0.05, brass(), 0.012, n=28)
    t = group("Torno", g, (0, 0, 0.4))
    cyl(t, Z, 0.11, 0.12, brass(), 0.03, n=32)
    for k in range(3):
        a = k * tau / 3 + 0.5
        cyl(t, (0.23 * cos(a), 0.23 * sin(a), 0), 0.028, 0.3, brass(), 0.012, (0, pi / 2, a), n=16)
    c = group("Cabeza", g, (0, 0, 0.65))
    cyl(c, (0, 0, 0.05), 0.09, 0.1, brass(), 0.02, n=28)
    box(c, (0, 0, 0.33), (0.46, 0.32, 0.46), PORCELANA, 0.08)
    box(c, (-0.232, 0, 0.35), (0.02, 0.24, 0.32), CARA, 0.008)
    ring(c, (-0.246, 0, 0.4), 0.075, 0.02, lit(CELESTE, 0.8), rot=(0, pi / 2, 0))
    box(c, (-0.246, 0, 0.25), (0.02, 0.2, 0.035), brass(), 0.006)
    box(c, (0.02, -0.162, 0.33), (0.3, 0.012, 0.09), CELESTE, 0.006)
    for x in (-0.09, 0.13):
        cyl(c, (x, -0.17, 0.33), 0.022, 0.014, brass(), 0.004, FRONT, n=14)
    cyl(c, (0, 0, 0.575), 0.14, 0.05, brass(rims), 0.015, n=32)
    apagado = group("Piloto apagado", c, (0, 0, 0.6))
    ball(apagado, Z, (0.12, 0.12, 0.11), GRIS, n=24)
    luz = group("Piloto encendido", c, (0, 0, 0.6))
    ball(luz, Z, (0.126, 0.126, 0.116), lit(color, 1.8), n=24)
    ring(luz, Z, 0.2, 0.016, lit(color, 1.4))
    return c, t, apagado, luz


def hacer_ventanilla(escena, i):
    """Marco de latón y dos postigos con lamas sobre el dintel. Devuelve los postigos (izquierdo y derecho)."""
    g = group("Ventanilla", escena, (D[i], W, VENTANA))
    postigos = []
    for s in (-1, 1):
        box(g, (s * 0.37, -0.012, 0), (0.05, 0.05, 0.44), brass(), 0.012)
        box(g, (0, -0.008, s * 0.1875), (0.72, 0.04, 0.04), brass(), 0.01)
        p = group("Postigo", g, (s * 0.345, -0.03, 0))
        box(p, (-s * 0.17, 0, 0), (0.335, 0.028, 0.33), PORCELANA, 0.01)
        for z in (-0.09, 0.0, 0.09):
            box(p, (-s * 0.17, -0.016, z), (0.26, 0.012, 0.045), LILA_3, 0.004)
        ball(p, (-s * 0.3, -0.03, 0), 0.025, brass(), n=14)
        postigos.append(p)
    return postigos


def hacer_campana(escena):
    """Campana de latón colgada de una barra que sale del nicho. Devuelve la barra y la campana."""
    g = group("Barra", escena, (D[1], DENTRO, 2.82))
    cyl(g, (0, 0.14, 0), 0.02, 0.3, brass(), 0.006, FRONT, n=14)
    c = group("Campana", g)
    ball(c, (0, 0, -0.04), 0.05, brass(), n=16)
    cyl(c, (0, 0, -0.15), 0.15, 0.2, brass(), 0.02, n=36, top=0.06)
    ring(c, (0, 0, -0.245), 0.15, 0.02, brass())
    ball(c, (0, 0, -0.25), 0.04, ink, n=14)
    return g, c


def hacer_resguardo(escena, giro):
    """Tarjeta marfil con banda menta, dos renglones y un ojal de latón. El origen está en su borde de abajo."""
    ve = group("Resguardo", escena)
    g = group("En la mano", ve)
    box(g, (0, 0, 0.22), (0.6, 0.03, 0.4), MARFIL, 0.02)
    box(g, (0, -0.012, 0.35), (0.54, 0.014, 0.09), mint, 0.006)
    for x, z, w in ((-0.06, 0.22, 0.36), (-0.11, 0.15, 0.26)):
        box(g, (x, -0.014, z), (w, 0.008, 0.03), GRIS, 0.003)
    cyl(g, (0.2, -0.014, 0.12), 0.04, 0.012, brass(), 0.004, FRONT, n=20)
    graba(g, "location", resguardo)
    graba(g, GIRA, lambda f: (0, 0, deg(giro + VUELTA(f))))
    visible(ve, (1, 66))


def hacer_disco(escena, giro):
    """El «no»: disco coral con aspa en relieve sobre un pie de latón. El origen está en su base."""
    ve = group("No", escena)
    g = group("Cae", ve, Z, (0, 0, deg(giro)))
    box(g, (0, 0, 0.03), (0.3, 0.16, 0.06), brass(), 0.015)
    cyl(g, (0, 0, 0.39), 0.34, 0.09, coral, 0.02, FRONT, n=56)
    ring(g, (0, -0.05, 0.39), 0.3, 0.018, PORCELANA, rot=FRONT)
    for k, a in enumerate((45, -45)):
        box(g, (0, -0.05 - 0.004 * k, 0.39), (0.4, 0.02, 0.075), PORCELANA, 0.008, (0, deg(a), 0))
    graba(g, "location", DISCO_P)
    graba(g, "scale", DISCO_F)
    visible(ve, (56, 66))


def hacer_llave(escena, giro):
    """Llave maestra de latón: anilla, tija con dos collares y paletón de dos dientes. Mira a la cámara."""
    ve = group("Llave maestra", escena)
    g = group("Baja", ve, ALTA, (0, 0, deg(giro)))
    k = group("Gira", g)
    cyl(k, (0, 0, -0.14), 0.06, 0.96, brass(), 0.02, n=28)
    ring(k, (0, 0, 0.52), 0.24, 0.065, brass(), rot=FRONT)
    ball(k, (0, 0, 0.52), (0.07, 0.05, 0.07), brass(), n=18)
    for z in (0.1, 0.22):
        cyl(k, (0, 0, z), 0.095, 0.05, brass(), 0.015, n=28)
    box(k, (0.17, 0, -0.5), (0.28, 0.08, 0.18), brass(), 0.02)
    box(k, (0.21, 0, -0.36), (0.16, 0.07, 0.12), brass(), 0.02)
    ball(k, (0, 0, -0.63), 0.07, brass(), n=20)
    graba(g, "location", LLAVE)
    graba(k, GIRA, grados(LLAVE_G, 1))
    visible(ve, (68, FIN))


def hacer_sirena(escena):
    """Sirena coral sobre un mástil de latón, detrás de la pared: cúpula y dos bocinas que giran."""
    ve = group("Sirena", escena)
    g = group("Sube", ve, (*SIRENA_XY, ABAJO))
    cyl(g, (0, 0, -0.87), 0.05, 1.8, brass(rims), 0.01, n=20)
    cyl(g, (0, 0, 0.03), 0.3, 0.06, brass(), 0.02, n=40)
    r = group("Gira", g, (0, 0, 0.06))
    cyl(r, (0, 0, 0.15), 0.27, 0.3, lit(coral, 1.0), 0.03, n=40, top=0.2)
    ball(r, (0, 0, 0.32), (0.2, 0.2, 0.18), lit(coral, 1.4), n=28)
    ring(r, (0, 0, 0.03), 0.275, 0.025, brass())
    for s in (-1, 1):
        cyl(r, (s * 0.37, 0, 0.17), 0.07, 0.26, lit(coral, 1.0), 0.015, (0, s * pi / 2, 0), n=24, top=0.14)
    graba(g, "location", lambda f: (*SIRENA_XY, SIRENA(f)))
    graba(r, GIRA, grados(SIRENA_G, 2))
    visible(ve, (89, FIN))


def hacer_tecnica(escena):
    """La técnica de la empresa: chaqueta mostaza, coleta negra, articulada como en `sala`."""
    ve = group("Técnica", escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, E)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRA, lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, MOSTAZA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, MOSTAZA, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, MARFIL, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        graba(b, GIRA, lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, MOSTAZA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)
    line(c, [(-0.1, -0.16, 0.9), (0, -0.215, 0.7), (0.1, -0.16, 0.9)], 0.012, MARFIL)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), COLETA)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    ball(n, (0, 0.24, 0.2), 0.08, COLETA, n=18)
    ball(n, (0, 0.29, 0.06), (0.06, 0.055, 0.15), COLETA, n=18)
    ring(n, (0, 0.21, 0.2), 0.05, 0.016, brass(), rot=FRONT)
    graba(raiz, "location", lambda f: a_la_escena(Z, f))
    graba(c, GIRA, grados(RUMBO, 2))
    graba(n, GIRA, lambda f: tuple(deg(v) for v in CABEZA(f)))
    visible(ve, (1, 66))


def hacer_planta(escena):
    """Planta alta junto a la pared. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (-2.5, 0.3, S))
    cyl(m, (0, 0, 0.17), 0.15, 0.34, BARRO, 0.03, top=0.2)
    ring(m, (0, 0, 0.32), 0.2, 0.022, BARRO)
    cyl(m, (0, 0, 0.325), 0.175, 0.02, MADERA_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.0), (75, 17, 0.8), (150, 14, 0.88), (225, 15, 0.7),
                                            (290, 19, 0.76), (30, 26, 0.5))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA_1, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA_1 if i % 2 else HOJA_2, n=16)
    return mata


def hacer_banco(escena, giro):
    """Banco de madera delante, con una taza. Devuelve la taza, que da un bote con los golpes."""
    g = group("Banco", escena, (-0.3, -2.0, S), (0, 0, deg(giro)))
    box(g, (0, 0, 0.4), (0.8, 0.34, 0.06), MADERA, 0.02)
    box(g, (0, 0, 0.345), (0.66, 0.22, 0.06), MADERA_2, 0.015)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * 0.32, sy * 0.11, 0.185), 0.03, 0.37, MADERA_2, 0.008, n=14)
    t = group("Taza", g, (0.2, 0, 0.43))
    cyl(t, (0, 0, 0.01), 0.11, 0.02, MARFIL, 0.006, n=28)
    cyl(t, (0, 0, 0.09), 0.06, 0.14, LILA_3, 0.018, n=28, top=0.075)
    ring(t, (0.085, 0, 0.09), 0.04, 0.014, LILA_3, rot=FRONT)
    return t


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(escena)
    hacer_muro(escena)
    encendido = ((15, 66), (48, 66))
    for i, (color, claro, luz) in enumerate(((mint, MENTA_2, mint), (amber, AMBAR_2, coral))):
        graba(hacer_puerta(escena, i, color, claro), GIRA, grados(HOJA[i], 2, -1))
        hacer_servidor(escena, i, color)
        graba(hacer_reloj(escena, i), GIRA, grados(RELOJ[i], 1))
        cabeza, torno, apagado, piloto = hacer_lector(escena, i, luz)
        graba(cabeza, GIRA, lambda f, i=i: (0, -deg(INCLINA[i](f)), deg(VUELVE[i](f))))
        graba(torno, GIRA, grados(TORNO[i], 2))
        visible(piloto, encendido[i])
        visible(apagado, (1, encendido[i][0] - 1), (67, FIN))
        for s, postigo in zip((-1, 1), hacer_ventanilla(escena, i)):
            if i:
                graba(postigo, GIRA, grados(POSTIGO, 2, s))
    barra, campana = hacer_campana(escena)
    graba(barra, "location", lambda f: (D[1], CAMPANA(f), 2.82))
    graba(campana, GIRA, grados(BADAJO, 1))
    hacer_tecnica(escena)
    hacer_resguardo(escena, giro)
    hacer_disco(escena, giro)
    hacer_llave(escena, giro)
    hacer_sirena(escena)
    graba(hacer_planta(escena), GIRA, lambda f: tuple(deg(v) for v in MATA(f)))
    taza = hacer_banco(escena, giro)
    graba(taza, "location", lambda f: (0.2, 0, 0.43 + TAZA(f)))
    return dict(ACCIONES)
