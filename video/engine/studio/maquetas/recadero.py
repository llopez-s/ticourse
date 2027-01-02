"""El recadero: pide por el cliente, y la tienda solo lo ve a él. En su local filtra, apunta y guarda copia.

Una plaza de adoquín rosa. Un recadero de chaleco y gorra turquesa con una bicicleta de carga; a la izquierda, el portal
del cliente, de jersey crema; a la derecha, la tienda de toldo violeta con su tendera. Detrás, el local del recadero, un
cobertizo turquesa que en `local` pasa a primer plano. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  encargo    1 el recadero llega en la bici, frena (10) y el cliente sale a su encuentro              reposo 12
            13 el cliente le tiende la nota (17), él la coge, asiente (20) y la guarda en el cajón (23)  reposo 24
            25 la bici da la vuelta a la plaza, recoge el paquete (30), vuelve (33) y el cliente lo alza  reposo 36
  tienda    37 la tendera sale al mostrador, se inclina y se baja las gafas a los ojos (45)           reposo 46-47
            48 cae un aro cian alrededor del recadero (53); ella mira a los lados; el cliente se esconde  reposo 57
            58 ella coge el paquete del estante (60) y se lo pasa por el aire; él lo atrapa (65)      reposo 67-68
  local     69 mira la nota con la lupa (72-75), la tira al cubo (78) y sale un disco coral (80)      reposo 80
            81 pasa la hoja del libro enorme y escribe dos renglones con el lápiz (86-91)             reposo 92
            93 coge el paquete (95), lo deja en la estantería (99) y saca otro igual (101)            reposo 103-104
  precinto 105 la caja de acero va de las manos del cliente al cajón de la bici (112)                 reposo 115
           116 una cinta cian cae a lo alto (120) y otra alrededor (121), y se aprietan (124)         reposo 125-126
           127 cae la etiqueta violeta (130); él asiente, monta (133) y pedalea hasta la tienda (137)   reposo 138
"""

from functools import lru_cache
from math import asin, atan2, ceil, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, PORCELANA
from props import D, Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, link, lit, material, rims, ring

CAMERA = (7.6, 1.45, -26, 18)
ACCIONES = dict(encargo=[1, 36], tienda=[37, 68], local=[69, 104], precinto=[105, 138])
# La bici al entrar y al frenar, en los cuatro lados de la vuelta, el paquete en alto, el aro arriba, el paquete y la
# nota en el aire, la hoja de canto, los dos paquetes, la caja en lo alto, las cintas y la etiqueta al caer, el salto.
EXTREMOS = [2, 9, 17, 28, 29, 30, 31, 35, 48, 60, 63, 73, 77, 84, 95, 98, 101, 110, 117, 119, 128, 132, 135]
# El paquete, en alto; el aro, en el suelo; la caja, en el cajón; la etiqueta, con la bici ya ante la tienda.
LATE_ANCHORS = {"encargo": 35, "tienda": 53, "precinto": 112, "etiqueta": 137}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "repartidor": (0.2547, -0.7275, 1.3496),  # la cara del recadero, ante el mostrador (37-60)
    "etiqueta": (0.4335, -1.7802, 0.952),  # la etiqueta, con la bici ante la tienda (137-138)
    "mostrador": (1.7298, -0.8103, 0.752),  # frente del mostrador (1-68 y 105-138)
    "encargo": (-1.4144, 0.1113, 1.63),  # el paquete que alza el cliente (35-36)
    "tienda": (-0.012, -1.0511, 0.442),  # el aro cian, por delante (53-68)
    "local": (-0.5232, -1.0157, 1.6885),  # la hoja en la que escribe (69-104)
    "precinto": (-0.633, -1.1154, 0.992),  # el cruce de las cintas, con la bici parada (112-133)
    "foco": (-0.3551, -0.2718, 1.8),  # centro de la plaza (siempre)
}

S = 0.392  # suelo de adoquín
FIN = ACCIONES["precinto"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
CORTES = [tramo[0] for tramo in ACCIONES.values()]
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"
PLAZA = ((1, 68), (105, 138))  # cuándo se ven el portal, la tienda y su gente
DENTRO = ((69, 104),)

ROSA, ROSA_2, ROSA_3 = "#e3c3b8", "#d3aa9e", "#b88c82"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f9a94", "#16756f", "#6cc4bb"
VIOLETA, VIOLETA_2, LILA = "#7a5cc0", "#5b41a0", "#d9cff0"
MARFIL, CREMA, CIAN = "#f1e7d0", "#f7efdc", "#16c3dc"
JERSEY, JERSEY_2, FACHADA, FACHADA_2, PIZARRA = "#f3dfb6", "#d9bd88", "#c3d3e0", "#9db2c6", "#5f7690"
MADERA, MADERA_2, MADERA_3, ACERO, ACERO_2 = "#d3a56e", "#a8763f", "#7b532c", "#9dabb8", "#6a7a89"
HOJA, HOJA_2, AZUL = "#4f9070", "#74b08c", "#4d6384"
PELO, PELO_2, CASTANO = "#1f1b22", "#7a3b2c", "#6b4630"
PIEL_R, PIEL_C, PIEL_T = "#8f5b3e", "#e0a67c", "#c98a63"

HOMBRO, BRAZO, CADERA = (0.3, -0.02, 0.86), 0.58, 0.48
# Bicicleta: el morro mira a +x, con el origen en el suelo.
SILLA, ASIENTO, MANILLAR = (-0.28, 0.0), 0.6, (0.12, 0.22, 0.9)
CAJON, CAJON_L, CAJON_F, SUELO_CAJON = 0.5, 0.72, 0.68, 0.32
TRASERA, DELANTERA = (-0.58, 0.27), (0.5, 0.2)  # (x, radio)
# Plaza.
PORTAL, TIENDA, MOSTRADOR = (-1.98, 0.43), (1.75, 0.3), (1.81, 0.22, 0.66)
DINTEL = 1.27
LOCAL_LEJOS, LOCAL_CERCA = ((-0.2, 1.95, S), 0.55), ((0.0, 0.65, S), 1.0)
LUPA_LOCAL, FONDO_LOCAL = 1.25, 0.1  # en `local`, el cobertizo y el recadero se ven más grandes
# Dentro del local.
MESA, MESA_L, TABLERO = (-0.68, -0.97), 2.06, S + 0.55
LIBRO, LIBRO_X = (-0.3, -1.13, TABLERO + 0.05), 62.0
CUBO, TABURETE = (-1.95, -0.95), (1.3, -1.1)
ESTANTE = (1.3, 0.4, S + 0.8)
PAQ = (0.42, 0.34, 0.32)
CAJA = (0.6, 0.46, 0.5)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def vuela(f, a, b, desde, hasta, alto):
    """Punto de un arco entre las poses `a` y `b`. El destino puede moverse: se mide en cada pose."""
    if f <= a or f >= b:
        return desde if f <= a else hasta
    return dict(valores_lanza(a, b, desde, hasta, alto))[f]


def temblor(*tramos):
    """Vaivén que se apaga: 1 como mucho, y cero fuera de los tramos [(primera, última)]."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                t = (f - a) / (b - a)
                return sin(3 * pi * t) * (1 - t)
        return 0.0
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def unitario(d):
    return tuple(v / hypot(*d) for v in d)


# La bicicleta ----------------------------------------------------------------------------------------

PARADA, ANTE_PORTAL = (-0.35, -0.95), (-0.5, -1.0)
VUELTA_B, VUELTA_I, VUELTA_D = 0.45, 0.5, 1.35  # medio fondo de la vuelta; lo que se abre a la izquierda y a la derecha
_LLEGA = pista((1, (1.3, -1.25)), (8, (-0.42, -0.94)), (10, PARADA))
_VUELTA = pista((25, 0.0), (26, -5.0), (33, 360.0))
_PARTE = pista((105, ANTE_PORTAL), (133, ANTE_PORTAL), (134, (-0.56, -1.0)), (137, (0.5, -1.0)))
_RUMBO = pista((1, -191.0), (8, -180.0))
CABECEO = pista((1, 0.0), (3, -5.0), (6, 0.0), (7, 0.0), (9, 9.0), (11, -2.5), (12, 0.0), (25, 0.0), (26, 4.0),
                (28, -4.0), (31, 0.0), (33, 8.0), (35, -2.0), (36, 0.0), (111, 0.0), (113, 4.0), (115, 0.0), (131, 0.0),
                (133, -3.0), (134, 2.0), (135, -5.0), (136, 0.0), (137, 5.0), (138, 0.0))


@lru_cache(None)
def bici(f):
    """((x, y, z), rumbo) de la bici. Con rumbo 0, el morro mira a la derecha de la imagen."""
    if f <= 24:
        sitio, rumbo = _LLEGA(f), _RUMBO(f)
    elif f <= 36:
        v = _VUELTA(f)
        ancho = VUELTA_I if 0 < v < 180 else VUELTA_D
        s, c = sin(deg(v)), cos(deg(v))
        sitio = PARADA[0] - ancho * s, PARADA[1] - VUELTA_B * (1 - c)
        giro = atan2(VUELTA_B * s, ancho * c) * 180 / pi
        rumbo = -180 + (360 if v >= 360 else giro + 360 if v > 180 and giro < 0 else giro)
    elif f <= 68:
        sitio, rumbo = (-0.72, -1.3), -3.0
    else:
        sitio, rumbo = _PARTE(f), 0.0
    p = CABECEO(f)  # gira sobre la rueda que queda en el suelo
    return (*sitio, S + abs(sin(deg(p))) * (DELANTERA[0] if p > 0 else -TRASERA[0])), rumbo


def en_bici(p, f):
    """Un punto de la bici, en la escena."""
    sitio, rumbo = bici(f)
    z, x = gira((p[2], p[0]), CABECEO(f))
    return suma((*gira((x, p[1]), rumbo), z), sitio)


@lru_cache(None)
def rodado(f):
    """Lo que ha avanzado la bici desde el principio de la acción."""
    if f in CORTES:
        return 0.0
    (x1, y1, _), rumbo = bici(f)
    x0, y0, _ = bici(f - 1)[0]
    return rodado(f - 1) + (x1 - x0) * cos(deg(rumbo)) + (y1 - y0) * sin(deg(rumbo))


def pedal(f):
    """Giro de los pedales, en radianes."""
    return 0.9 + rodado(f) / 0.17


# Las personas ----------------------------------------------------------------------------------------


class Guion:
    """Papel de una persona: funciones de la pose para el sitio, el rumbo, el alto, el tronco, la cabeza y las manos.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, talla, cuerpo, rumbo, sube, tronco, cabeza, anda, manos):
        self.talla, self.anda, self.manos = talla, anda, manos
        self.cuerpo, self.rumbo, self.sube = lru_cache(None)(cuerpo), rumbo, sube
        self.tronco, self.cabeza = tronco, cabeza

    def pierna(self, f):
        """Apertura de las piernas en grados: con los pies juntos al empezar y al acabar cada paseo."""
        for a, b in self.anda:
            if a < f < b:
                return 24 * sin(2 * pi * max(1, (b - a) // 4) * (f - a) / (b - a))
        return 0.0

    def suelo(self, f):
        return S + self.sube(f) + 0.06 * self.talla * abs(sin(deg(self.pierna(f))))

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / self.talla, y / self.talla, (p[2] - self.suelo(f)) / self.talla - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, baja = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * self.talla, y * self.talla), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * self.talla

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el tronco."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        largo = max(hypot(*d), 0.6 * BRAZO)  # entre dos gestos, el brazo no se encoge: la mano da un rodeo
        if a[1:] != b[1:]:  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.3 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def c(lado, x, y, z):
    return lado * x, y, z


CAE = {s: c(s, 0.4, -0.08, 0.31) for s in (-1, 1)}
ALTO = {s: c(s, 0.5, -0.3, 1.24) for s in (-1, 1)}
SUELTA = {s: c(s, 0.42, -0.42, 0.88) for s in (-1, 1)}
JARRA = {s: c(s, 0.5, -0.1, 0.5) for s in (-1, 1)}


def asa(pieza, quien, lado, medio, alto):
    """La mano, en el costado de una pieza que se lleva con las dos: a la derecha o a la izquierda de quien la lleva."""
    def valor(f):
        r = globals()[quien].rumbo(f)
        return suma(pieza(f)[0], (*gira((lado * medio, 0.07), r), alto))
    return valor


# El recadero.
PIE_MONTA = (-0.3, -0.32)
MONTA = (131, 133)
_SITIO_R = pista((37, (0.45, -0.45)), (64, (0.45, -0.45)), (66, (0.38, -0.5)), (68, (0.4, -0.48)),
                 (69, (-1.3, -0.38)), (81, (-1.3, -0.38)), (85, (0.47, -0.55)), (93, (0.47, -0.55)),
                 (95, (1.05, -0.45)),
                 (96, (1.05, -0.45)), (98, (0.98, -0.25)), (100, (0.98, -0.25)), (103, (0.88, -0.55)),
                 (104, (0.88, -0.55)),
                 (105, PIE_MONTA))
_RUMBO_R = pista((37, 100), (47, 100), (50, 42), (56, 42), (60, 74), (65, 74), (68, 48), (69, 0), (73, 0), (77, -22),
                 (80, -10), (81, 40), (82, 70), (84, 30), (85, -30), (92, -30), (95, 26), (96, 26), (98, 148),
                 (100, 148), (103, 34), (104, 34), (105, -34), (109, -24), (113, 18), (125, 18), (130, 14))
_SUBE_R = pista((37, 0.0), (51, 0.0), (53, 0.07), (55, 0.0), (64, 0.0), (67, 0.0), (76, 0.0), (77, 0.09),
                (78, 0.0), (101, 0.0), (102, 0.05), (104, 0.0), (105, 0.0))


def _sitio_r(f):
    silla = en_bici((*SILLA, ASIENTO), f)[:2]
    if f <= 36 or f >= MONTA[1]:
        return silla
    return mezcla(PIE_MONTA, silla, suave((f - MONTA[0]) / 2)) if f > MONTA[0] else _SITIO_R(f)


def _sube_r(f):
    sentado = en_bici((*SILLA, ASIENTO), f)[2] - S - 0.37
    if f <= 36 or f >= MONTA[1]:
        return sentado
    return mezcla(0.0, sentado, suave((f - MONTA[0]) / 2)) + 0.14 if f > MONTA[0] else _SUBE_R(f)


def _rumbo_r(f):
    if f <= 36 or f >= MONTA[1]:
        return bici(f)[1] + 90
    return mezcla(14.0, 90.0, 0.5) if f > MONTA[0] else _RUMBO_R(f)


def _manillar(lado):
    return lambda f: en_bici((MANILLAR[0], lado * MANILLAR[1], MANILLAR[2]), f)


def _mano_nota(f):
    return suma(nota(f)[0], (0.16, 0.03, -0.1))


def _mano_nota_2(f):
    return suma(nota(f)[0], (-0.17, 0.03, -0.04))


def _mano_lapiz(f):
    return suma(lapiz(f)[0], tuple(0.34 * v for v in lapiz(f)[1]))


def _canto_caja(lado):
    return lambda f: suma(caja(f)[0], (lado * 0.2, 0.26, CAJA[2] - 0.05))


def _mano_cinta(f):
    return suma(caja(f)[0], (-0.08, 0.06, CAJA[2] + 0.06))


def _paquete(f):
    return paquete(f)


def _copia(f):
    return copia(f)


def _r(pieza, lado):
    return asa(pieza, "RECADERO", lado, 0.215, 0.13)


def _brazos_r(lado):
    barra, llega = _manillar(lado), lado == -1
    filas = [(1, "e", barra), (14, "e", barra)]
    if llega:  # el brazo del lado del cliente coge la nota y el paquete
        filas += [(17, "e", _mano_nota), (21, "e", _mano_nota), (23, "c", SUELTA[lado]), (25, "e", barra),
                  (30, "e", barra),
                  (32, "e", _r(_paquete, lado)), (33, "e", _r(_paquete, lado)), (35, "c", ALTO[lado]),
                  (36, "c", ALTO[lado])]
    else:
        filas += [(36, "e", barra)]
    filas += [(37, "c", CAE[lado]), (43, "c", CAE[lado]), (50, "c", JARRA[lado]), (59, "c", JARRA[lado]),
              (62, "c", SUELTA[lado]), (64, "c", SUELTA[lado]), (65, "e", _r(_paquete, lado)),
              (68, "e", _r(_paquete, lado))]
    if llega:
        filas += [(69, "c", CAE[lado]), (71, "e", _mano_nota_2), (76, "e", _mano_nota_2),
                  (78, "c", c(lado, 0.72, -0.2, 0.9)),
                  (80, "c", c(lado, 0.6, -0.2, 0.7)), (81, "c", CAE[lado]), (85, "c", JARRA[lado]),
                  (92, "c", JARRA[lado])]
    else:
        filas += [(69, "e", en_mango), (80, "e", en_mango), (82, "c", SUELTA[lado]), (84, "c", SUELTA[lado]),
                  (86, "e", _mano_lapiz), (93, "e", _mano_lapiz)]
    filas += [(95, "e", _r(_paquete, lado)), (99, "e", _r(_paquete, lado)), (100, "e", _r(_copia, lado)),
              (104, "e", _r(_copia, lado)), (105, "c", SUELTA[lado]), (108, "c", SUELTA[lado]),
              (111, "e", _canto_caja(lado)), (114, "e", _canto_caja(lado))]
    if llega:
        filas += [(118, "c", ALTO[lado]), (121, "c", SUELTA[lado]), (126, "c", SUELTA[lado]), (131, "c", JARRA[lado])]
    else:
        filas += [(117, "c", ALTO[lado]), (120, "e", _mano_cinta), (124, "e", _mano_cinta),
                  (126, "c", SUELTA[lado]), (128, "c", ALTO[lado]), (131, "c", SUELTA[lado])]
    return tuple(filas + [(133, "e", barra), (138, "e", barra)])


_TRONCO_R = pista(
    (1, (14, 0, 0)), (7, (14, 0, 0)), (9, (-8, 0, 0)), (11, (4, 0, 0)), (12, (2, 0, 0)), (15, (-5, -8, 0)),
    (17, (10, -8, 0)), (19, (2, 0, 0)), (24, (2, 0, 0)), (26, (20, 0, 0)), (30, (16, 0, 0)), (31, (18, 0, 0)),
    (32, (24, 0, 0)),
    (33, (22, 0, 0)), (35, (-8, 0, 0)), (36, (-3, 0, 0)),
    (37, (0, 0, 0)), (40, (8, 0, 0)), (46, (8, 0, 0)), (49, (-6, 0, 0)), (52, (0, -7, 0)), (55, (0, 4, 0)),
    (57, (0, 0, 0)),
    (61, (12, 0, 0)), (64, (4, 0, 0)), (65, (12, 0, 0.06)), (67, (-5, 0, 0)), (68, (-3, 0, 0)),
    (69, (0, 0, 0)), (72, (6, 0, 0)), (74, (10, 0, 0)), (75, (-4, 10, 0)), (77, (8, -14, 0)), (80, (0, 0, 0)),
    (81, (0, 0, 0)), (83, (10, 0, 0)), (85, (10, -6, 0)), (86, (17, -12, 0)), (88, (14, 4, 0)), (89, (17, -12, 0)),
    (91, (16, 4, 0)), (92, (14, 3, 0)), (93, (6, 0, 0)), (95, (24, 0, 0)), (96, (4, 0, 0)), (98, (8, 0, 0)),
    (99, (14, 0, 0)), (101, (-6, 0, 0)), (103, (-4, 0, 0)), (104, (-3, 0, 0)),
    (105, (0, 0, 0)), (108, (4, -8, 0)), (110, (4, 0, 0)), (112, (22, 6, 0)), (114, (20, 6, 0)), (117, (-7, 0, 0)),
    (120, (18, 6, 0)), (122, (20, 6, 0.03)), (124, (14, 4, 0)), (126, (0, 0, 0)), (129, (12, 8, 0)), (131, (0, 0, 0)),
    (133, (4, 0, 0)), (134, (-4, 0, 0)), (136, (20, 0, 0)), (137, (2, 0, 0)), (138, (4, 0, 0)))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen, de frente).
_CABEZA_R = pista(
    (1, (-10, 0, 10)), (7, (-6, 0, 20)), (12, (0, 0, 16)), (15, (4, 0, -20)), (17, (10, 0, -14)), (19, (22, 0, 20)),
    (20, (-8, 0, 20)), (21, (24, 0, 20)), (22, (0, 0, 20)), (24, (2, 0, 20)), (26, (-14, 0, 0)), (31, (-12, 0, 0)),
    (33, (10, 0, 0)), (35, (-14, 0, 8)), (36, (-10, 0, 8)),
    (37, (0, 0, -14)), (41, (-8, 0, 6)), (47, (-6, 0, 6)), (50, (12, 0, -30)), (53, (20, 0, -20)), (57, (2, 0, 4)),
    (61, (-10, 0, 20)), (65, (14, 0, 6)), (68, (8, 0, 0)),
    (69, (0, 0, -10)), (72, (2, 0, -6)), (74, (7, 8, -6)), (75, (4, -8, 0)), (78, (14, 0, -40)), (80, (6, 0, -30)),
    (81, (0, 0, 0)), (85, (14, 0, -20)), (88, (18, 0, -4)), (89, (18, 0, -20)), (91, (18, 0, -4)), (92, (16, 0, -4)),
    (95, (22, 0, 0)), (98, (-4, 0, 0)), (100, (8, 0, -14)), (102, (-8, 0, -14)), (104, (-4, 0, -14)),
    (105, (4, 0, -28)), (109, (-6, 0, -14)), (113, (22, 0, 10)), (117, (-22, 0, 10)), (121, (24, 0, 10)),
    (126, (4, 0, 0)),
    (128, (-10, 0, 20)), (130, (28, 0, 20)), (131, (-4, 0, 16)), (132, (22, 0, 0)), (133, (0, 0, 0)),
    (136, (-16, 0, -10)),
    (138, (-6, 0, -20)))


# El cliente, de jersey crema.
def _mano_cliente_nota(f):
    return suma(nota(f)[0], (-0.17, 0.03, -0.06))


def _lado_caja(lado):
    """La caja, cogida por su cara izquierda: la mano derecha va detrás."""
    return lambda f: suma(caja(f)[0], (-CAJA[0] / 2 - 0.03, lado * 0.18, 0.2))


def _c(lado):
    return asa(_paquete, "CLIENTE", lado, 0.2, 0.03)


def _brazos_c(lado):
    filas = [(1, "c", CAE[lado]), (4, "c", ALTO[lado]), (9, "c", CAE[lado]), (30, "c", CAE[lado])]
    if lado == -1:
        filas = [(1, "e", _mano_cliente_nota), (18, "e", _mano_cliente_nota), (22, "c", CAE[lado]),
                 (30, "c", CAE[lado])]
    filas += [(33, "c", ALTO[lado]), (35, "e", _c(lado)), (36, "e", _c(lado)), (37, "c", CAE[lado]),
              (48, "c", CAE[lado]), (51, "c", c(lado, 0.34, -0.3, 0.9)), (57, "c", c(lado, 0.34, -0.3, 0.9)),
              (61, "c", CAE[lado]), (68, "c", CAE[lado]), (105, "e", _lado_caja(lado)), (108, "e", _lado_caja(lado)),
              (112, "c", SUELTA[lado]), (115, "c", CAE[lado]), (118, "c", c(lado, 0.1, -0.5, 0.9)),
              (120, "c", c(lado, 0.36, -0.46, 0.95)), (122, "c", c(lado, 0.1, -0.5, 0.9)), (125, "c", CAE[lado])]
    fin = ALTO[lado] if lado == 1 else CAE[lado]
    return tuple(filas + [(132, "c", CAE[lado]), (135, "c", fin), (138, "c", fin)])


ENTREGA_C = (-1.32, -0.35)
_SITIO_C = pista((1, (-1.84, 0.1)), (3, (-1.88, 0.14)), (9, ENTREGA_C), (36, ENTREGA_C), (37, (-1.86, 0.62)),
                 (41, (-1.78, 0.56)), (47, (-1.78, 0.56)), (51, (-1.98, 0.74)), (58, (-1.98, 0.74)),
                 (62, (-1.86, 0.62)),
                 (68, (-1.86, 0.62)), (105, (-1.5, -0.5)), (110, (-1.44, -0.5)), (114, (-1.52, -0.42)))
CLIENTE = Guion(
    0.76, _SITIO_C,
    rumbo=pista((1, 50), (3, 50), (6, 54), (10, 60), (24, 50), (28, 20), (32, 44), (36, 30), (37, 46), (68, 46),
                (105, 90), (110, 90), (114, 58), (130, 58), (134, 72)),
    sube=pista((1, 0.0), (34, 0.0), (35, 0.06), (36, 0.0), (48, 0.0), (49, 0.05), (51, 0.0), (106, 0.0), (107, 0.0),
               (109, 0.05), (111, 0.0), (121, 0.0), (123, 0.06), (125, 0.0), (134, 0.0), (135, 0.06), (137, 0.0)),
    tronco=pista((1, (0, 0, 0)), (13, (0, 0, 0)), (14, (-5, 0, 0)), (17, (14, 0, 0)), (20, (4, 0, 0)), (24, (0, 0, 0)),
                 (29, (0, 10, 0)), (33, (0, 0, 0.03)), (35, (-5, 0, 0)), (36, (-3, 0, 0)), (37, (4, 4, 0)),
                 (41, (12, 14, 0)), (47, (12, 14, 0)), (50, (-4, -6, 0)), (57, (0, -2, 0)), (62, (10, 12, 0)),
                 (68, (10, 12, 0)), (105, (0, 0, 0)), (107, (-7, 0, 0.05)), (109, (12, 0, 0)), (113, (0, 0, 0)),
                 (122, (6, 0, 0)), (126, (0, 0, 0)), (138, (0, 0, 0))),
    cabeza=pista((1, (0, 0, 10)), (5, (-6, 0, 10)), (12, (4, 0, 0)), (17, (8, 0, 0)), (21, (-4, 0, 0)), (24, (4, 0, 0)),
                 (29, (0, 0, 50)), (33, (0, 0, 10)), (35, (-22, 0, 0)), (36, (-16, 0, 0)), (37, (0, 0, 20)),
                 (47, (0, 10, 30)), (50, (6, 0, 0)), (57, (4, 0, 10)), (62, (0, 10, 26)), (68, (0, 10, 26)),
                 (105, (8, 0, 0)), (109, (-6, 0, 0)), (114, (10, 0, 0)), (118, (-10, 0, 0)), (122, (12, 0, 0)),
                 (128, (-12, 0, 6)), (131, (10, 0, 6)), (138, (0, 0, 4))),
    anda=((3, 9), (37, 41), (47, 51), (58, 62), (109, 114)),
    manos={s: _brazos_c(s) for s in (-1, 1)},
)


# La tendera.
def _t(lado):
    return asa(_paquete, "TENDERA", lado, 0.215, 0.13)


def _brazos_t(lado):
    ojos = c(lado, 0.15, -0.3, 1.2)
    filas = [(1, "c", SUELTA[lado])]
    if lado == -1:
        filas += [(6, "c", ALTO[lado]), (10, "c", SUELTA[lado])]
    filas += [(25, "c", SUELTA[lado]), (26, "e", _t(lado)), (28, "e", _t(lado)), (31, "c", ALTO[lado]),
              (36, "c", SUELTA[lado]), (37, "c", CAE[lado]), (40, "c", SUELTA[lado]),
              (42, "c", c(lado, 0.15, -0.22, 1.38)),
              (45, "c", ojos), (48, "c", SUELTA[lado]), (57, "c", SUELTA[lado]), (59, "e", _t(lado)),
              (62, "e", _t(lado)), (65, "c", c(lado, 0.5, -0.45, 1.0)), (68, "c", SUELTA[lado]),
              (105, "c", SUELTA[lado]),
              (132, "c", SUELTA[lado])]
    fin = ALTO[lado] if lado == -1 else SUELTA[lado]
    return tuple(filas + [(136, "c", fin), (138, "c", fin)])


TENDERA = Guion(
    0.76, pista((1, (1.5, 0.72)), (36, (1.5, 0.72)), (37, (2.1, 0.76)), (41, (1.44, 0.7)), (57, (1.44, 0.7)),
                (59, (1.86, 0.72)), (62, (1.46, 0.7)), (68, (1.46, 0.7)), (105, (1.5, 0.72)), (138, (1.5, 0.72))),
    rumbo=pista((1, -20), (22, -20), (26, 22), (30, -20), (36, -30), (37, -70), (40, -60), (43, -34), (48, -34),
                (51, 24), (54, -44), (57, -34), (59, 130), (62, -36), (68, -36), (105, -30), (128, -30), (133, -18)),
    sube=pista((1, 0.1), (28, 0.1), (29, 0.15), (31, 0.1), (37, 0.1), (53, 0.1), (54, 0.16), (56, 0.1), (134, 0.1),
               (135, 0.16), (137, 0.1)),
    tronco=pista((1, (4, 0, 0)), (20, (4, 0, 0)), (25, (-4, 0, 0)), (27, (16, 0, 0)), (31, (0, 0, 0)), (37, (0, 0, 0)),
                 (41, (20, 0, 0)), (44, (24, 0, 0)), (47, (18, 0, 0)), (51, (8, 8, 0)), (54, (8, -8, 0)),
                 (57, (6, 0, 0)),
                 (59, (8, 0, 0)), (61, (-6, 0, 0)), (63, (18, 0, 0)), (66, (4, 0, 0)), (105, (4, 0, 0)),
                 (120, (10, -6, 0)),
                 (128, (4, 0, 0)), (136, (10, 0, 0)), (138, (8, 0, 0))),
    cabeza=pista((1, (4, 0, -10)), (8, (0, 0, -24)), (13, (0, 0, -24)), (18, (6, 0, -10)), (27, (8, 0, 0)),
                 (31, (-4, 0, -10)), (36, (0, 0, -20)), (37, (0, 0, 0)), (41, (-10, 0, -4)), (44, (4, 0, -4)),
                 (47, (-6, 8, -4)), (51, (-2, 0, 46)), (54, (-2, 0, -44)), (57, (4, 0, -8)), (59, (0, 0, 0)),
                 (64, (-6, 0, -10)), (68, (2, 0, -10)), (105, (0, 0, -16)), (120, (0, 8, -20)), (130, (0, 0, -16)),
                 (135, (-10, 0, -6)), (138, (-4, 0, -6))),
    anda=((37, 41), (57, 59), (59, 62)),
    manos={s: _brazos_t(s) for s in (-1, 1)},
)


# Lo que pasa de mano en mano: cada función da (sitio, giros en grados) -------------------------------

CAMBIO = (-0.76, -0.64, 1.24)  # donde la nota cambia de manos
LEE, GUARDA = (-0.56, -0.9, 1.2), (0.79, 0.0, 0.55)
NOTA_MESA, NOTA_MIRA = (-1.38, -0.92, TABLERO + 0.045), (-1.4, -0.82, TABLERO + 0.17)
NOTA_CUBO = (CUBO[0], CUBO[1], S + 0.6)
_NOTA = pista((13, 0.0), (14, -0.1), (17, 1.0))


@lru_cache(None)
def nota(f):
    """La nota marfil: de pie, con la cara hacia -y. En `encargo` acaba en el cajón; en `local`, en el cubo."""
    if f <= 18:
        lleva = CLIENTE.a_la_escena((-0.3, -0.5, 0.7), f)
        k = _NOTA(f)
        return (suma(lleva, (0, 0, 0.5 * k)) if k < 0 else mezcla(lleva, CAMBIO, k)), (0.0, 0.0, 12.0)
    if f <= 24:
        dentro = en_bici(GUARDA, f)
        sitio = mezcla(CAMBIO, LEE, suave((f - 18) / 2)) if f <= 20 else LEE if f <= 21 else vuela(f, 21, 23, LEE,
                                                                                                   dentro, 0.25)
        k = 0 if f <= 21 else min(1, (f - 21) / 2)
        return sitio, (0.0, 0.0, 12.0 + 78.0 * k)
    if f <= 68:
        return en_bici(GUARDA, f), (0.0, 0.0, bici(f)[1] + 270.0)
    if f <= 75:
        k = suave(max(0, min(1, (f - 70) / 2)))
        return mezcla(NOTA_MESA, NOTA_MIRA, k), (-90.0 + 80.0 * k, 0.0, 8.0 * (1 - k))
    if f <= 104:
        k = max(0, min(1, (f - 75) / 3))
        bota = 0.1 if f == 79 else 0.0
        return suma(vuela(f, 75, 78, NOTA_MIRA, NOTA_CUBO, 0.55), (0, 0, bota)), (-10.0 * (1 - k), -340.0 * k, 0.0)
    return NOTA_CUBO, (0.0, -340.0, 0.0)


EN_MOSTRADOR, EN_TIENDA = (1.84, 0.22, S + MOSTRADOR[2]), (2.12, 0.94, S + 0.86)
EN_CAJON, EN_TABURETE = (CAJON - 0.05, 0.0, SUELO_CAJON + 0.01), (*TABURETE, S + 0.44)
SOBRE_MOSTRADOR, EN_ALTO = (1.32, 0.24, S + 0.86), (*ENTREGA_C, 1.47)


def _en_brazos(f, alza=0.0):
    """Un paquete, delante del pecho del recadero."""
    return RECADERO.a_la_escena((0, -0.47, 0.6), f)[:2] + (RECADERO.a_la_escena((0, -0.02, 0.6), f)[2] + alza,)


@lru_cache(None)
def paquete(f):
    """El paquete marfil, con el origen en el centro de su base."""
    r = RECADERO.rumbo(f)
    if f <= 31:
        k = max(0, min(1, (f - 28) / 3))
        return vuela(f, 28, 31, EN_MOSTRADOR, en_bici(EN_CAJON, f), 0.45), (0, 0, bici(f)[1] * k)
    if f <= 36:
        saca = (-0.72, -0.8, 1.16)
        if f <= 33:
            return mezcla(en_bici(EN_CAJON, f), saca, (f - 32) * 1.0), (0, 0, 180.0)
        return suma(vuela(f, 33, 35, saca, EN_ALTO, 0.2), (0, 0, 0.05 if f == 35 else 0)), (0, 0, 180.0)
    if f <= 68:
        if f <= 62:
            return vuela(f, 59, 62, EN_TIENDA, SOBRE_MOSTRADOR, 0.12), (0, 0, 0.0)
        return vuela(f, 62, 65, SOBRE_MOSTRADOR, _en_brazos(f), 0.5), (0, 0, r * max(0, min(1, (f - 62) / 3)))
    if f <= 95:
        return EN_TABURETE, (0, 0, 0.0)
    if f <= 98:
        k = suave((f - 95) / 1) if f < 97 else 1
        return mezcla(EN_TABURETE, _en_brazos(f), k), (0, 0, r)
    return ESTANTE, (0, 0, 180.0)


@lru_cache(None)
def copia(f):
    """El segundo paquete: sale del que se queda en la estantería."""
    r = RECADERO.rumbo(f)
    k = suave(max(0, min(1, (f - 99) / 2)))
    return mezcla(ESTANTE, _en_brazos(f), k), (0, 0, mezcla(180.0, float(r), k))


# La lupa: el mango gira en el plano de la lente.
VUELCO = 90.0 - CAMERA[3]
LENTE = pista((69, (-0.82, -0.5, 1.36)), (70, (-0.8, -0.5, 1.42)), (72, (-1.4, -0.94, TABLERO + 0.2)),
              (74, (-1.32, -0.95, TABLERO + 0.22)), (75, (-1.4, -0.94, TABLERO + 0.2)),
              (77, (-1.3, -0.84, TABLERO + 0.2)),
              (79, (-1.3, -0.92, TABLERO + 0.06)))
MANGO_G = pista((69, -100.0), (70, -100.0), (72, -6.0), (75, -6.0), (79, -22.0))
TUMBA = pista((69, VUELCO), (76, VUELCO), (79, 0.0))


def en_mango(f, h=0.42):
    a, v = deg(MANGO_G(f)), deg(TUMBA(f))
    return suma(LENTE(f), (h * cos(a), h * sin(a) * cos(v), h * sin(a) * sin(v)))


def en_libro(u, w, n):
    y, z = gira((w, n), LIBRO_X)
    return suma(LIBRO, (u, y, z))


RENGLONES = ((0.5, 86, 88), (0.33, 89, 91))  # (altura en la hoja, pose en que empieza, pose en que acaba)
U0, U1, HOJA_N = 0.12, 0.48, 0.085
ECHADO, ESCRIBE = (1.0, 0.0, 0.0), unitario((0.78, -0.42, -0.42))
_PUNTA = pista((69, en_libro(-0.38, 0.06, 0.13)), (84, en_libro(-0.38, 0.06, 0.13)),
               (86, en_libro(U0, 0.5, HOJA_N)), (88, en_libro(U1, 0.5, HOJA_N)), (89, en_libro(U0, 0.33, HOJA_N)),
               (91, en_libro(U1, 0.33, HOJA_N)), (92, en_libro(U1, 0.33, HOJA_N)), (93, en_libro(U1, 0.4, 0.15)),
               (95, en_libro(-0.38, 0.06, 0.13)))
_EJE = pista((84, 0.0), (86, 1.0), (92, 1.0), (95, 0.0))


@lru_cache(None)
def lapiz(f):
    """(punta, dirección hacia la goma) del lápiz."""
    return _PUNTA(f), unitario(mezcla(ECHADO, ESCRIBE, _EJE(f)))


CAJA_MANOS = (-0.87, -0.5, S + 0.56)


@lru_cache(None)
def caja(f):
    """La caja de acero, con el origen en el centro de su base."""
    dentro = en_bici((CAJON, 0.0, SUELO_CAJON + 0.03), f)
    if f <= 108:
        alza = pista((105, 0.0), (107, -0.07), (108, 0.02))(f)
        return suma(CAJA_MANOS, (0, 0, alza)), (0, 0, 0)
    return vuela(f, 108, 112, suma(CAJA_MANOS, (0, 0, 0.02)), dentro, 0.62), (0, CABECEO(f), 0)


RECADERO = Guion(0.84, _sitio_r, _rumbo_r, _sube_r, _TRONCO_R, _CABEZA_R, ((81, 85), (93, 95), (96, 98), (100, 103)),
                 {s: _brazos_r(s) for s in (-1, 1)})


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for quien, guion in (("recadero", RECADERO), ("cliente", CLIENTE), ("tendera", TENDERA)):
        for lado in (-1, 1):
            for f in range(1, FIN + 1):
                a, b = guion.tramo_mano(lado, f)
                if a[1:] == b[1:] and a[1] == "e" or f in (a[0], b[0]) and "e" in (a if f == a[0] else b)[1]:
                    punto = (a if f == a[0] else b)[2](f)
                    falta = hypot(*resta(guion.a_la_escena(guion.mano(lado, f), f), punto))
                    estira = guion.brazo(lado, f)[1][2]
                    if falta > 0.03 or estira > 1.5:
                        salida.append(f"{quien}, pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


ARO_R, ETIQUETA = 0.5, (0.17, -0.31, CAJA[2] - 0.05)


def en_local(p):
    return p[0] * LUPA_LOCAL, p[1] * LUPA_LOCAL + FONDO_LOCAL, S + (p[2] - S) * LUPA_LOCAL


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y = _SITIO_R(53)
    en_caja = en_bici((CAJON, 0, SUELO_CAJON + 0.03), 138)
    escena = dict(
        repartidor=RECADERO.a_la_escena((0, -0.16, 1.14), 57),
        etiqueta=suma(en_caja, (ETIQUETA[0], ETIQUETA[1] - 0.1, ETIQUETA[2] - 0.24)),
        mostrador=(MOSTRADOR[0] + 0.1, 0.03, S + 0.36),
        encargo=suma(paquete(36)[0], (0, -PAQ[1] / 2, PAQ[2] / 2)),
        tienda=(x, y - ARO_R, S + 0.05),
        local=en_local(en_libro(0.28, 0.45, HOJA_N)),
        precinto=suma(caja(120)[0], (-0.08, -CAJA[1] / 2 - 0.05, 0.25)),
        foco=(-0.2, -0.4, 1.8),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(v * s, 4) for v in p) for k, p in ANCHORS.items()}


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


def sigue(ob, pieza):
    """`ob` va a donde diga `pieza(f)`: (sitio, giros en grados)."""
    graba(ob, "location", lambda f: pieza(f)[0])
    graba(ob, GIRO, lambda f: tuple(deg(v) for v in pieza(f)[1]))


# Piezas ----------------------------------------------------------------------------------------------

EJE_X = (0, pi / 2, 0)
PERFIL = (pi / 2, 0, pi / 2)  # una chapa en el plano (y, z)


def chapa(par, contornos, fondo, color, pos=Z, rot=Z, nombre="Chapa", canto=0.012):
    """Pieza plana de contornos (x, y): los de dentro son huecos. El canto redondeado crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, y) in zip(sp.points, contorno):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def arco(r, a0=0.0, a1=360.0, n=48, x=0.0, y=0.0):
    """Puntos de un arco; el círculo entero no repite el primero."""
    total = n if abs(a1 - a0) >= 360 else n - 1
    return [(x + r * cos(deg(a0 + (a1 - a0) * i / total)),
             y + r * sin(deg(a0 + (a1 - a0) * i / total))) for i in range(n)]


def rect(ancho, alto, x=0.0, y=0.0, r=0.0):
    """Rectángulo centrado en (x, y), con las esquinas redondeadas si `r`."""
    a, b = ancho / 2, alto / 2
    if not r:
        return [(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]
    esquinas = ((a - r, b - r, 0), (r - a, b - r, 90), (r - a, r - b, 180), (a - r, r - b, 270))
    return [p for dx, dy, g in esquinas for p in arco(r, g, g + 90, 5, x + dx, y + dy)]


def renglones(par, filas, grueso, color, pos=Z, rot=Z):
    """Renglones de un color en una sola pieza: [(x inicial, y, largo)]."""
    g = grueso - 0.006
    return chapa(par, [rect(w, g, x + w / 2, y) for x, y, w in filas], 0.012, color, pos, rot, "Renglones", 0.003)


def disco(par, pos, r, color, rueda=0.0):
    """Disco de aviso con un aspa de porcelana, de cara a la cámara."""
    g = group("Disco", par, pos)
    cyl(g, Z, r, 0.07, lit(color, 0.8), 0.02, FRONT, n=64)
    ring(g, (0, -0.034, 0), r - 0.045, 0.012, PORCELANA, rot=FRONT)
    for s in (-1, 1):
        box(g, (0, -0.046 - 0.004 * s, 0), (r * 1.15, 0.03, 0.065), PORCELANA, 0.014, (0, deg(45 * s + rueda), 0))
    return g


def hacer_suelo(e):
    """Plaza de adoquines en anillos, de dos tonos, sobre una junta más oscura."""
    cyl(e, (0, 0, 0.361), 2.9, 0.036, ROSA_3, 0.008, n=112)
    claros, oscuros = [], [arco(0.27, n=32)]
    for anillo in range(9):
        r0, r1 = 0.3 + anillo * 0.284, 0.3 + anillo * 0.284 + 0.256
        n = ceil(2 * pi * r1 / 0.44)
        for i in range(n):
            a0 = 360 * (i + 0.5 * (anillo % 2)) / n
            a1, j = a0 + 360 / n, 0.9 / r0
            bloque = arco(r0 + 0.008, a0 + j, a1 - j, 4) + arco(r1 - 0.008, a1 - j, a0 + j, 4)
            (oscuros if (i * 7 + anillo * 3) % 5 == 0 or anillo == 7 else claros).append(bloque)
    for bloques, color in ((claros, ROSA), (oscuros, ROSA_2)):
        chapa(e, bloques, 0.026, color, (0, 0, S - 0.013), nombre="Adoquines", canto=0.008)


def hacer_portal(p):
    """Casa del cliente: fachada de una pieza con el hueco de la puerta, la hoja de madera, balcón y tejado."""
    x, y = PORTAL
    g = group("Portal", p, (x, y, S))
    ancho, alto, hueco = 1.24, 2.3, 0.62
    fachada = [(-ancho / 2, 0), (-hueco / 2, 0), (-hueco / 2, DINTEL), (hueco / 2, DINTEL), (hueco / 2, 0),
               (ancho / 2, 0), (ancho / 2, alto), (-ancho / 2, alto)]
    chapa(g, [fachada], 0.64, FACHADA, (0, 0.32, 0.012), FRONT, "Fachada", 0.014)
    box(g, (0, 0.62, 0.66), (hueco + 0.1, 0.05, 1.3), CARA, 0.01)
    box(g, (0, 0.585, 0.95), (0.4, 0.03, 0.42), lit("#ffdca0", 0.5), 0.01)
    box(g, (0, 0.28, 0.014), (hueco + 0.02, 0.6, 0.028), MADERA_2, 0.006)
    marco = [(-0.37, 0), (-0.322, 0), (-0.322, DINTEL + 0.012), (0.322, DINTEL + 0.012), (0.322, 0), (0.37, 0),
             (0.37, DINTEL + 0.065), (-0.37, DINTEL + 0.065)]
    chapa(g, [marco], 0.05, CREMA, (0, -0.012, 0.016), FRONT, "Marco", 0.01)
    for s in (-1, 1):
        box(g, (s * 0.5, -0.012, 0.15), (0.2, 0.05, 0.28), FACHADA_2, 0.014)
    puerta = group("Hoja de la puerta", g, (-hueco / 2 + 0.01, -0.045, 0.03))
    box(puerta, (0.3, 0, 0.61), (0.59, 0.05, 1.2), MADERA_2, 0.014)
    for z, h in ((0.33, 0.46), (0.9, 0.46)):
        box(puerta, (0.3, -0.026, z), (0.42, 0.02, h), MADERA_3, 0.008)
        box(puerta, (0.3, -0.036, z), (0.34, 0.02, h - 0.1), MADERA_2, 0.008)
    for s in (-1, 1):
        ball(puerta, (0.535, s * 0.055, 0.6), 0.034, brass(), n=16)
    abre = pista((1, 92.0), (4, 104.0), (9, 98.0), (36, 98.0), (37, 46.0), (41, 54.0), (47, 54.0), (49, 26.0),
                 (52, 40.0),
                 (54, 36.0), (58, 36.0), (62, 56.0), (65, 50.0), (68, 50.0), (69, 98.0), (105, 98.0), (111, 98.0),
                 (114, 82.0), (118, 98.0))
    graba(puerta, GIRO, lambda f: (0, 0, -deg(abre(f))))
    box(g, (0, -0.02, 1.86), (0.52, 0.05, 0.6), CREMA, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.115, -0.042, 1.86), (0.2, 0.02, 0.5), lit("#ffdca0", 0.5) if s > 0 else CARA, 0.008)
        box(g, (s * 0.37, -0.028, 1.86), (0.19, 0.04, 0.62), PIZARRA, 0.012)
    box(g, (0, -0.12, 1.52), (0.84, 0.2, 0.05), CREMA, 0.014)
    box(g, (0, -0.13, 1.6), (0.64, 0.14, 0.11), MADERA_2, 0.014)
    for i in range(3):
        ball(g, (-0.2 + i * 0.2, -0.14, 1.69), (0.12, 0.08, 0.075), HOJA if i % 2 else HOJA_2, n=16)
        ball(g, (-0.2 + i * 0.2, -0.2, 1.73), 0.034, "#f0a9b8", n=12)
    box(g, (0, 0.3, alto + 0.045), (ancho + 0.14, 0.78, 0.07), CREMA, 0.02)
    chapa(g, [[(-0.66, 0), (0.66, 0), (0.2, 0.3), (-0.2, 0.3)]], 0.7, PIZARRA, (0, 0.3, alto + 0.09), FRONT, "Tejado",
          0.02)
    cyl(g, (0.5, -0.1, 1.2), 0.05, 0.03, brass(), 0.008, n=20)
    ball(g, (0.5, -0.1, 1.12), 0.07, lit("#ffdca0", 0.8), n=18)
    box(g, (0.5, -0.05, 1.215), (0.03, 0.12, 0.03), brass(), 0.006)


def hacer_tienda(p, viento):
    """Tienda abierta de toldo violeta: mostrador con caja registradora, género detrás y un bolso en la azotea."""
    x, y = TIENDA
    g = group("Tienda", p, (x, y, S))
    box(g, (0, 0.44, 0.02), (1.58, 0.86, 0.04), FACHADA_2, 0.01)
    box(g, (0, 0.85, 1.12), (1.5, 0.08, 2.18), LILA, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.76, 0.45, 1.13), (0.08, 0.88, 2.2), PORCELANA, 0.018)
        box(g, (s * 0.76, 0.0, 1.13), (0.11, 0.05, 2.2), VIOLETA_2, 0.012)
    box(g, (0, 0.43, 2.27), (1.68, 0.96, 0.09), PORCELANA, 0.022)
    box(g, (0, -0.02, 2.17), (1.54, 0.07, 0.15), VIOLETA_2, 0.014)
    for z in (0.84, 1.36):  # baldas con género
        box(g, (0, 0.68, z), (1.42, 0.27, 0.04), PORCELANA, 0.01)
    for dx, z, w, h, color in ((-0.58, 1.38, 0.2, 0.26, VIOLETA), (-0.32, 1.38, 0.24, 0.17, CREMA),
                               (-0.05, 1.38, 0.17, 0.3, "#e9a9b6"), (0.22, 1.38, 0.26, 0.2, TURQUESA_3),
                               (0.53, 1.38, 0.22, 0.28, VIOLETA), (-0.56, 0.86, 0.24, 0.22, CREMA),
                               (-0.24, 0.86, 0.2, 0.28, "#e9a9b6")):
        box(g, (dx, 0.66, z + h / 2), (w, 0.18, h), color, 0.016)
    m = group("Mostrador", p, (MOSTRADOR[0], MOSTRADOR[1], S))
    box(m, (0, 0.01, 0.03), (1.34, 0.28, 0.06), CARA, 0.012)
    box(m, (0, 0, 0.33), (1.4, 0.32, 0.56), PORCELANA, 0.02)
    for j, color in enumerate((LILA, VIOLETA)):
        chapa(m, [rect(0.264, 0.4, -0.51 + i * 0.34) for i in (j, j + 2)], 0.02, color, (0, -0.162, 0.33), FRONT,
              "Paneles", 0.008)
    box(m, (0, -0.01, 0.635), (1.46, 0.42, 0.05), MADERA, 0.016)
    box(m, (0, -0.218, 0.635), (1.42, 0.02, 0.022), brass(), 0.006)
    r = group("Caja registradora", m, (0.5, 0.0, 0.662))
    box(r, (0, 0, 0.07), (0.32, 0.26, 0.14), VIOLETA_2, 0.02)
    box(r, (0, 0.05, 0.2), (0.26, 0.13, 0.16), VIOLETA, 0.022, (deg(-14), 0, 0))
    box(r, (0, -0.02, 0.215), (0.19, 0.02, 0.08), CREMA, 0.006, (deg(-14), 0, 0))
    box(r, (0, -0.135, 0.065), (0.2, 0.02, 0.05), brass(), 0.006)
    salto = temblor((26, 33), (41, 47), (62, 67), (133, 138))
    graba(r, GIRO, lambda f: (0, 0, deg(9 * salto(f))))
    # El toldo: franjas de un solo contorno cada color y un faldón de ondas.
    t = group("Toldo", p, (x, y - 0.03, S + 2.1))
    paso = 1.72 / 7
    for color, pares in ((VIOLETA, (0, 2, 4, 6)), (CREMA, (1, 3, 5))):
        centros = [-0.86 + paso * (i + 0.5) for i in pares]
        chapa(t, [rect(paso - 0.02, 0.68, cx, 0.35) for cx in centros], 0.03, color, Z, (deg(218), 0, 0), "Lona", 0.008)
        ondas = [[(cx - paso / 2 + 0.01, 0.0), *arco(paso / 2 - 0.01, 180, 360, 9, cx, -0.03),
                  (cx + paso / 2 - 0.01, 0.0)]
                 for cx in centros]
        chapa(t, ondas, 0.024, color, (0, -0.552, -0.43), FRONT, "Faldón", 0.008)
    cyl(t, (0, -0.545, -0.418), 0.018, 1.72, brass(), 0.005, EJE_X, n=16)
    graba(t, GIRO, lambda f: (deg(5 * viento(f)), 0, 0))
    b = group("Bolso", p, (x, y + 0.3, S + 2.33))
    box(b, (0, 0, 0.02), (0.6, 0.24, 0.05), brass(), 0.012)
    chapa(b, [[(-0.27, 0), (0.27, 0), (0.21, 0.4), (-0.21, 0.4)]], 0.17, VIOLETA, (0, 0, 0.06), FRONT, "Bolso", 0.02)
    ring(b, (0, -0.02, 0.46), 0.115, 0.022, brass(), a0=0, a1=pi, rot=FRONT)
    box(b, (0, -0.096, 0.36), (0.36, 0.02, 0.05), LILA, 0.008)
    graba(b, GIRO, lambda f: (0, deg(7 * viento(f)), 0))


def hacer_guirnalda(p, viento):
    """Banderines entre el portal y la tienda."""
    g = group("Guirnalda", p, (-0.2, 0.5, S + 2.28))

    def cuelga(x):
        return -0.36 * (1 - (x / 1.15) ** 2)
    line(g, [(-1.15 + i * 0.23, 0, cuelga(-1.15 + i * 0.23)) for i in range(11)], 0.011, CARA, soft=True)
    for j, color in enumerate((CREMA, TURQUESA_3, "#e9a9b6")):
        sitios = [-0.96 + i * 0.24 for i in range(9) if i % 3 == j]
        chapa(g, [[(x - 0.085, cuelga(x) - 0.02), (x, cuelga(x) - 0.2), (x + 0.085, cuelga(x) - 0.02)] for x in sitios],
              0.018, color, Z, FRONT, "Banderines", 0.005)
    graba(g, GIRO, lambda f: (deg(24 * viento(f)), 0, 0))


def radios(r, llanta, buje, n):
    """Contornos de una rueda de una pieza: la llanta, `n` radios y el buje."""
    huecos = []
    for i in range(n):
        a = 360 * i / n
        m0, m1 = 9 * 0.25 / r, 24 * 0.06 / buje
        huecos.append(arco(r - llanta, a + m0 * 0.5, a + 360 / n - m0 * 0.5, 7)
                      + arco(buje, a + 360 / n - m1 * 0.9, a + m1 * 0.9, 3))
    return [arco(r, n=48), *huecos]


def hacer_rueda(par, x, y, r):
    g = group("Rueda", par, (x, y, r))
    chapa(g, [arco(r - 0.012), arco(r - 0.044)], 0.06, ink, Z, FRONT, "Cubierta", 0.014)
    chapa(g, radios(r - 0.046, 0.026, 0.05, 6), 0.03, CREMA, Z, FRONT, "Radios", 0.006)
    cyl(g, Z, 0.034, 0.072, brass(), 0.008, FRONT, n=24)
    graba(g, GIRO, lambda f: (0, rodado(f) / r, 0))


def hacer_bici(e):
    """Bicicleta de carga: cajón turquesa delante, entre dos ruedas, sillín, manillar y pedales que giran."""
    ve = group("Bicicleta a la vista", e)
    visible(ve, *PLAZA)
    g = group("Bicicleta", ve)
    graba(g, "location", lambda f: bici(f)[0])
    graba(g, GIRO, lambda f: (0, deg(CABECEO(f)), deg(bici(f)[1])))
    for x, y, r in ((TRASERA[0], 0, TRASERA[1]), (DELANTERA[0], -0.405, DELANTERA[1]),
                    (DELANTERA[0], 0.405, DELANTERA[1])):
        hacer_rueda(g, x, y, r)
    cyl(g, (DELANTERA[0], 0, DELANTERA[1]), 0.024, 0.78, ACERO_2, 0.006, FRONT, n=20)
    # Cajón: fondo, paredes de un solo contorno, canto de latón, banda clara y cantoneras.
    box(g, (CAJON, 0, 0.285), (CAJON_L - 0.05, CAJON_F - 0.05, 0.06), MADERA_2, 0.014)
    largo, fondo, pared = CAJON_L - 0.024, CAJON_F - 0.024, 0.032
    chapa(g, [rect(largo, fondo, r=0.03), rect(largo - 2 * pared, fondo - 2 * pared)], 0.25, TURQUESA,
          (CAJON, 0, 0.387),
          nombre="Cajón")
    chapa(g, [rect(largo + 0.03, fondo + 0.03, r=0.03), rect(largo - 2 * pared - 0.006, fondo - 2 * pared - 0.006)],
          0.026,
          brass(), (CAJON, 0, 0.519), nombre="Canto", canto=0.006)
    chapa(g, [rect(largo + 0.02, fondo + 0.02, r=0.03), rect(largo - 0.04, fondo - 0.04)], 0.07, CREMA,
          (CAJON, 0, 0.44),
          nombre="Banda", canto=0.006)
    cyl(g, (CAJON + CAJON_L / 2 + 0.03, 0, 0.36), 0.055, 0.06, brass(), 0.012, EJE_X, n=24)
    ball(g, (CAJON + CAJON_L / 2 + 0.06, 0, 0.36), 0.045, lit("#ffe7b0", 1.0), n=18)
    # Cuadro.
    for tramo, r in ((((0.2, 0, 0.28), (-0.22, 0, 0.25), (-0.5, 0, 0.27)), 0.026),
                     (((-0.22, 0, 0.25), (-0.285, 0, 0.54)), 0.024),
                     (((-0.26, 0, 0.45), (0.11, 0, 0.58)), 0.024), (((0.1, 0, 0.3), (0.12, 0, 0.89)), 0.026)):
        line(g, tramo, r, TURQUESA_2, "Cuadro")
    for s in (-1, 1):
        line(g, ((-0.3, s * 0.02, 0.5), (-0.44, s * 0.05, 0.42), (TRASERA[0], s * 0.05, 0.27)), 0.013, TURQUESA_2,
             "Tirante")
        cyl(g, (0.12, s * 0.225, 0.89), 0.03, 0.11, MADERA_3, 0.01, FRONT, n=20)
    cyl(g, (0.12, 0, 0.89), 0.018, 0.5, brass(rims), 0.005, FRONT, n=20)
    ball(g, (0.15, -0.09, 0.93), 0.036, brass(), n=18)
    box(g, (-0.29, 0, 0.562), (0.27, 0.15, 0.06), MADERA_3, 0.026)
    ring(g, (TRASERA[0], 0, 0.27), 0.305, 0.017, TURQUESA, "Guardabarros", 0.1 * pi, 0.95 * pi, FRONT)
    p = group("Pedales", g, (-0.22, 0, 0.25))
    cyl(p, Z, 0.07, 0.03, brass(), 0.008, FRONT, n=28)
    for s in (-1, 1):
        box(p, (0, s * 0.04, s * 0.04), (0.026, 0.02, 0.1), ACERO_2, 0.006)
        cyl(p, (0, s * 0.1, s * 0.08), 0.02, 0.12, ink, 0.006, FRONT, n=14)
    graba(p, GIRO, lambda f: (0, pedal(f), 0))


def hacer_persona(e, guion, nombre, ropa, manga, pantalon, piel, pelo):
    """Persona articulada que sigue su guion. Devuelve la raíz, el tronco y la cabeza para añadirles lo suyo."""
    raiz = group(nombre, e)
    c_ = group("Cuerpo", raiz, Z, Z, guion.talla)

    def zancada(f):
        en_silla = guion is RECADERO and (f <= 36 or f >= MONTA[1])
        return -20 * sin(pedal(f)) if en_silla else guion.pierna(f)
    for s in (-1, 1):
        p = group("Pierna", c_, (s * 0.12, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.092, 0.46, pantalon, 0.04, top=0.112)
        box(p, (0, -0.04, -0.435), (0.17, 0.28, 0.09), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * zancada(f)), 0, 0))
    t = group("Tronco", c_)
    cyl(t, (0, 0, 0.21), 0.245, 0.5, ropa, 0.09, top=0.225)
    cyl(t, (0, 0, 0.48), 0.088, 0.09, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.105, manga)
        cyl(b, (0, 0, -0.24), 0.076, 0.48, manga, 0.02, top=0.1)
        cyl(b, (0, 0, -0.47), 0.084, 0.05, ropa, 0.014)
        ball(b, (0, 0, -BRAZO), 0.088, piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.205), piel)
    ball(n, (0, 0.05, 0.18), (0.211, 0.175, 0.2), pelo)
    ball(n, (0, -0.195, 0.115), (0.03, 0.028, 0.032), piel, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.155), (0.021, 0.013, 0.029), ink, n=14)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c_, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - guion.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(guion.tronco(f)[0]), deg(guion.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return raiz, t, n


def hacer_recadero(e):
    """Chaleco turquesa con botones de latón, camisa clara, gorra de visera y bandolera."""
    _, t, n = hacer_persona(e, RECADERO, "Recadero", TURQUESA, CREMA, AZUL, PIEL_R, PELO)
    cyl(t, (0, 0, 0.0), 0.256, 0.065, MADERA_3, 0.016)
    box(t, (0, -0.256, 0.0), (0.09, 0.025, 0.06), brass(), 0.008)
    chapa(t, [[(-0.085, 0.13), (0.085, 0.13), (0.0, -0.1)]], 0.03, CREMA, (0, -0.222, 0.31), (deg(86), 0, 0), "Pechera",
          0.008)
    cyl(t, (0, 0, 0.44), 0.125, 0.06, CREMA, 0.02)
    for z in (0.07, 0.15):
        ball(t, (0, -0.243, z), 0.02, brass(), n=12)
    for s in (-1, 1):
        box(t, (s * 0.13, -0.214, 0.1), (0.11, 0.03, 0.09), TURQUESA_2, 0.012, (0, 0, deg(30 * s)))
    ball(n, (0, 0.02, 0.255), (0.222, 0.205, 0.13), TURQUESA)
    cyl(n, (0, 0.02, 0.25), 0.22, 0.035, brass(), 0.01)
    box(n, (0, -0.21, 0.255), (0.25, 0.14, 0.03), TURQUESA_2, 0.014, (deg(-10), 0, 0))
    ball(n, (0, 0.02, 0.385), 0.026, brass(), n=14)
    for s in (-1, 1):  # bigote
        ball(n, (s * 0.045, -0.184, 0.078), (0.056, 0.022, 0.022), PELO, n=14)


def hacer_cliente(e):
    """Jersey crema de cuello vuelto, con dos franjas, y pelo castaño con flequillo."""
    raiz, t, n = hacer_persona(e, CLIENTE, "Cliente", JERSEY, JERSEY, PIZARRA, PIEL_C, CASTANO)
    cyl(t, (0, 0, 0.45), 0.13, 0.085, JERSEY_2, 0.03)
    for z, r in ((0.0, 0.252), (0.25, 0.243)):
        cyl(t, (0, 0, z), r, 0.055, JERSEY_2, 0.016)
    ball(n, (0.05, -0.085, 0.3), (0.15, 0.1, 0.065), CASTANO, n=18)
    ball(n, (-0.09, -0.07, 0.29), (0.1, 0.09, 0.06), CASTANO, n=18)
    visible(raiz, *PLAZA)


def hacer_tendera(e):
    """Blusa clara, delantal violeta, moño y unas gafas grandes que bajan del pelo a los ojos."""
    raiz, t, n = hacer_persona(e, TENDERA, "Tendera", CREMA, CREMA, VIOLETA_2, PIEL_T, PELO_2)
    chapa(t, [[(-0.17, 0), (0.17, 0), (0.12, 0.4), (-0.12, 0.4)]], 0.05, VIOLETA, (0, -0.232, -0.02), (deg(88), 0, 0),
          "Delantal", 0.014)
    cyl(t, (0, 0, 0.1), 0.254, 0.04, VIOLETA_2, 0.01)
    ball(n, (0, 0.13, 0.36), 0.105, PELO_2, n=20)
    ring(n, (0, 0.11, 0.3), 0.07, 0.018, VIOLETA, rot=(deg(-30), 0, 0))
    for s in (-1, 1):
        ball(n, (s * 0.1, -0.09, 0.275), (0.12, 0.1, 0.065), PELO_2, n=18)
    g = group("Gafas", n)
    for s in (-1, 1):
        ring(g, (s * 0.088, 0, 0), 0.072, 0.014, VIOLETA_2, rot=FRONT)
        line(g, [(s * 0.155, 0.004, 0.02), (s * 0.208, 0.07, 0.03), (s * 0.212, 0.16, 0.02)], 0.01, VIOLETA_2,
             "Patilla")
    line(g, [(-0.02, 0, 0.012), (0.02, 0, 0.012)], 0.012, brass(), "Puente")
    baja = pista((1, 1.0), (36, 1.0), (37, 0.0), (42, 0.0), (44, 1.06), (46, 1.0))
    graba(g, "location", lambda f: mezcla((0.0, -0.15, 0.37), (0.0, -0.212, 0.155), baja(f)))
    graba(g, GIRO, lambda f: (deg(-38 * (1 - min(1, baja(f)))), 0, 0))
    visible(raiz, *PLAZA)


def hacer_paquete(par, nombre):
    """Paquete marfil con cinta turquesa, lazo y una solapa marcada."""
    g = group(nombre, par)
    w, f, h = PAQ
    box(g, (0, 0, h / 2), (w, f, h), MARFIL, 0.022)
    for dims in ((0.05, f + 0.01, h + 0.006), (w + 0.01, 0.05, h + 0.012)):
        box(g, (0, 0, dims[2] / 2), dims, TURQUESA if dims[0] < 0.1 else TURQUESA_2, 0.01)
    for s in (-1, 1):
        ball(g, (s * 0.062, 0, h + 0.03), (0.066, 0.038, 0.03), TURQUESA, n=16)
    ball(g, (0, 0, h + 0.032), 0.028, brass(), n=14)
    return g


def hoja(par, nombre, pos=Z, rot=Z):
    """Nota marfil grande, de pie: canto cian, tres renglones y un sello."""
    g = group(nombre, par, pos, rot)
    box(g, Z, (0.4, 0.014, 0.3), MARFIL, 0.006)
    chapa(g, [rect(0.396, 0.296, r=0.02), rect(0.37, 0.27, r=0.02)], 0.022, CIAN, Z, FRONT, "Canto", 0.004)
    renglones(g, ((-0.15, 0.075, 0.26), (-0.15, 0.01, 0.2), (-0.15, -0.055, 0.24)), 0.024, AZUL, (0, -0.008, 0), FRONT)
    cyl(g, (0.12, -0.008, -0.07), 0.04, 0.012, VIOLETA, 0.003, FRONT, n=24)
    return g


def hacer_cosas(e):
    """La nota, el paquete y su copia."""
    n = hoja(e, "Nota")
    sigue(n, nota)
    visible(n, (1, 36), (69, 104))
    p = hacer_paquete(e, "Paquete")
    sigue(p, paquete)
    visible(p, (1, 104))
    q = hacer_paquete(e, "Copia")
    sigue(q, copia)
    visible(q, (100, 104))


def hacer_aro(e):
    """Aro cian que cae alrededor del recadero."""
    x, y = _SITIO_R(53)
    g = group("Aro", e)
    ring(g, Z, ARO_R, 0.045, lit(CIAN, 0.9))
    ring(g, (0, 0, 0.034), ARO_R, 0.014, PORCELANA)
    cae = pista((48, 1.95), (49, 1.8), (53, 0.045), (54, 0.2), (56, 0.045))
    graba(g, "location", lambda f: (x, y, S + cae(f)))
    visible(g, (48, 68))


def hacer_local(e, viento):
    """El cobertizo del recadero: abierto por delante, con pizarra, estantería y una rueda de latón por emblema."""
    g = group("Local", e)
    cerca = {f: 69 <= f <= 104 for f in range(1, FIN + 1)}
    graba(g, "location", lambda f: (LOCAL_CERCA if cerca[f] else LOCAL_LEJOS)[0])
    graba(g, "scale", lambda f: ((LOCAL_CERCA if cerca[f] else LOCAL_LEJOS)[1],) * 3)
    box(g, (0, 0.02, 0.03), (3.66, 1.42, 0.06), MADERA_3, 0.014)
    chapa(g, [rect(3.58, 0.25, 0, -0.56 + i * 0.28) for i in range(5)], 0.022, MADERA_2, (0, 0, 0.058), nombre="Tablas",
          canto=0.006)
    box(g, (0, 0.69, 1.07), (3.52, 0.07, 2.02), "#e8dbc0", 0.014)
    chapa(g, [rect(0.012, 1.98, -1.5 + i * 0.5) for i in range(7)], 0.02, "#cdbb97", (0, 0.651, 1.07), FRONT, "Juntas",
          0.005)
    caida = sin(deg(12)) / cos(deg(12))
    for s in (-1, 1):  # costados, con el borde de arriba siguiendo el tejado
        lado = [(-0.28, 0.0), (0.71, 0.0), (0.71, 2.07 - 0.71 * caida), (-0.28, 2.07 + 0.28 * caida)]
        chapa(g, [lado], 0.08, TURQUESA, (s * 1.79, 0, 0.07), PERFIL, "Costado", 0.014)
        box(g, (s * 1.77, -0.6, 1.16), (0.1, 0.1, 2.2), TURQUESA, 0.02)
        box(g, (s * 1.77, -0.6, 0.12), (0.16, 0.16, 0.12), brass(), 0.02)
        line(g, [(s * 1.74, -0.6, 1.86), (s * 1.42, -0.6, 2.22)], 0.03, TURQUESA_2, "Tornapunta")
    techo = group("Tejado", g, (0, -0.06, 2.21), (deg(-12), 0, 0))
    box(techo, Z, (3.84, 1.6, 0.08), TURQUESA_2, 0.022)
    chapa(techo, [rect(0.04, 1.54, -1.68 + i * 0.48) for i in range(8)], 0.05, TURQUESA, (0, 0, 0.045),
          nombre="Listones", canto=0.01)
    box(techo, (0, -0.815, -0.02), (3.9, 0.06, 0.2), TURQUESA, 0.018)
    box(techo, (0, -0.85, -0.02), (3.7, 0.02, 0.035), brass(), 0.006)
    emblema = group("Emblema", g, (0, -0.95, 2.34))
    chapa(emblema, radios(0.19, 0.04, 0.055, 6), 0.06, brass(), Z, FRONT, "Rueda", 0.012)
    graba(emblema, GIRO, lambda f: (0, deg(60 * viento(f)), 0))
    # Pizarra con marcas abstractas.
    box(g, (-0.92, 0.63, 1.38), (1.4, 0.05, 0.68), MADERA_2, 0.018)
    box(g, (-0.92, 0.603, 1.38), (1.28, 0.02, 0.56), "#2c4a47", 0.006)
    renglones(g, ((-1.3, 1.55, 0.56), (-1.3, 1.23, 0.5)), 0.045, CREMA, (0, 0.591, 0), FRONT)
    renglones(g, ((-1.3, 1.39, 0.42),), 0.045, TURQUESA_3, (0, 0.591, 0), FRONT)
    chapa(g, [arco(r, n=20, x=-1.43, y=1.55 - i * 0.16) for i in range(3) for r in (0.046, 0.028)], 0.012, CREMA,
          (0, 0.591, 0),
          FRONT, "Casillas", 0.003)
    ring(g, (-0.54, 0.592, 1.38), 0.17, 0.016, TURQUESA_3, rot=FRONT)
    box(g, (-0.92, 0.57, 1.02), (0.9, 0.1, 0.04), MADERA_3, 0.01)
    # Estantería, con otros paquetes guardados.
    k = group("Estantería", g, (1.28, -0.25, 0.07))
    for s in (-1, 1):
        box(k, (s * 0.44, 0, 0.94), (0.06, 0.42, 1.88), MADERA_3, 0.014)
    box(k, (0, 0.2, 0.94), (0.86, 0.03, 1.82), MADERA_2, 0.008)
    for z in (0.1, 0.705, 1.31, 1.85):
        box(k, (0, -0.006, z), (0.84, 0.41, 0.05), MADERA, 0.012)
        box(k, (0, -0.214, z), (0.82, 0.016, 0.026), brass(), 0.005)
    for x, z, w, h, color in ((-0.2, 0.127, 0.34, 0.3, MARFIL), (0.2, 0.127, 0.3, 0.38, TURQUESA_3),
                              (-0.22, 1.337, 0.3, 0.34, TURQUESA_3), (0.17, 1.337, 0.36, 0.26, MARFIL)):
        box(k, (x, 0.0, z + h / 2), (w, 0.3, h), color, 0.02)
        box(k, (x, -0.003, z + h / 2 + 0.004), (0.05, 0.308, h + 0.006), TURQUESA_2, 0.008)
    lampara = group("Lámpara", g, (0.3, -0.1, 2.17))
    cyl(lampara, (0, 0, -0.17), 0.01, 0.34, CARA, 0.002, n=12)
    cyl(lampara, (0, 0, -0.4), 0.17, 0.15, TURQUESA_2, 0.02, n=36, top=0.06)
    ball(lampara, (0, 0, -0.48), 0.075, lit("#ffe7b0", 1.1), n=20)
    graba(lampara, GIRO, lambda f: (0, deg(16 * viento(f)), 0))


def hacer_interior(e):
    """Lo que solo se ve con el local en grande: mesa, libro con su lápiz, lupa, cubo y taburete."""
    g = group("Interior", e)
    x, y = MESA
    box(g, (x, y, TABLERO - 0.03), (MESA_L, 0.54, 0.06), MADERA, 0.016)
    box(g, (x, y, TABLERO - 0.1), (MESA_L - 0.14, 0.44, 0.09), MADERA_2, 0.014)
    for s in (-1, 1):
        for d in (-1, 1):
            box(g, (x + s * (MESA_L / 2 - 0.1), y + d * 0.19, S + 0.21), (0.08, 0.08, 0.42), MADERA_2, 0.014)
    for i, (dx, dy, a) in enumerate(((-0.07, 0.02, 14.0), (0.06, -0.01, -10.0))):  # las otras dos notas
        hoja(g, "Nota en espera", (-1.47 + dx, -0.95 + dy, TABLERO + 0.009 + 0.018 * i), (deg(-90), 0, deg(a)))
    # Libro enorme en su atril.
    libro = group("Libro", g, LIBRO, (deg(LIBRO_X), 0, 0))
    box(libro, (0, 0.36, 0.0), (1.2, 0.76, 0.035), TURQUESA_2, 0.014)
    box(libro, (0, -0.02, 0.05), (1.24, 0.045, 0.14), MADERA_2, 0.014)
    for s in (-1, 1):
        box(libro, (s * 0.28, 0.37, 0.045), (0.54, 0.69, 0.045), CREMA, 0.014)
        box(libro, (s * 0.583, 0.37, 0.022), (0.03, 0.74, 0.03), brass(), 0.008)
    cyl(libro, (0, 0.37, 0.03), 0.032, 0.74, TURQUESA, 0.01, FRONT, n=20)
    renglones(libro, ((-0.47, 0.58, 0.36), (-0.47, 0.44, 0.3), (-0.47, 0.3, 0.38)), 0.03, AZUL, (0, 0, 0.068))
    line(g, [en_libro(0, 0.6, -0.03), (LIBRO[0], LIBRO[1] + 0.42, TABLERO + 0.012)], 0.026, MADERA_3, "Pata del atril")
    pagina = group("Página que pasa", libro, (0, 0.37, 0.078))
    box(pagina, (0.27, 0, 0), (0.51, 0.66, 0.01), MARFIL, 0.004)
    for lado in (-1, 1):
        renglones(pagina, ((0.1, 0.2, 0.36), (0.1, 0.06, 0.28), (0.1, -0.08, 0.34)), 0.03, AZUL, (0, 0, lado * 0.004))
    pasa = pista((69, 0.0), (82, 0.0), (86, 180.0), (93, 180.0))
    graba(pagina, GIRO, lambda f: (0, -deg(pasa(f)), 0))
    for w, a, b in RENGLONES:
        r = group("Renglón", libro, (U0, w, 0.072))
        box(r, ((U1 - U0) / 2, 0, 0), (U1 - U0, 0.045, 0.012), AZUL, 0.005)
        crece = pista((a, 0.0), (b, 1.0))
        graba(r, "scale", lambda f, c_=crece: (max(HIDE, c_(f)), 1, 1) if c_(f) else (HIDE,) * 3)
    # Lápiz: la punta, en el origen; el cuerpo, hacia -z.
    p = group("Lápiz", g)
    cyl(p, (0, 0, -0.06), 0.044, 0.12, CREMA, 0.002, n=12, top=0.004)
    cyl(p, (0, 0, -0.016), 0.014, 0.032, ink, 0.001, n=12, top=0.002)
    cyl(p, (0, 0, -0.41), 0.046, 0.58, TURQUESA, 0.006, n=8)
    cyl(p, (0, 0, -0.72), 0.048, 0.05, brass(), 0.008, n=24)
    cyl(p, (0, 0, -0.77), 0.042, 0.06, "#e9a9b6", 0.016, n=24)
    graba(p, "location", lambda f: lapiz(f)[0])
    graba(p, GIRO, lambda f: apunta(lapiz(f)[1]))
    # Lupa.
    lupa = group("Lupa", g)
    ring(lupa, Z, 0.2, 0.028, brass())
    ring(lupa, (0, 0, 0.012), 0.168, 0.01, PORCELANA)
    mango = group("Mango", lupa)
    cyl(mango, (0.25, 0, 0), 0.026, 0.08, brass(), 0.006, EJE_X, n=20)
    cyl(mango, (0.4, 0, 0), 0.036, 0.24, MADERA_3, 0.014, EJE_X, n=24)
    graba(lupa, "location", LENTE)
    graba(lupa, GIRO, lambda f: (deg(TUMBA(f)), 0, 0))
    graba(mango, GIRO, lambda f: (0, 0, deg(MANGO_G(f))))
    # Cubo, con el disco de rechazo detrás.
    cubo = group("Cubo", g, (*CUBO, S))
    cyl(cubo, (0, 0, 0.25), 0.22, 0.5, ACERO, 0.016, n=48, top=0.27)
    ring(cubo, (0, 0, 0.3), 0.252, 0.014, ACERO_2)
    ring(cubo, (0, 0, 0.5), 0.262, 0.022, brass(rims))
    cyl(cubo, (0, 0, 0.497), 0.24, 0.012, ink, 0.003, n=40)
    golpe = temblor((78, 86))
    graba(cubo, GIRO, lambda f: (0, deg(15 * golpe(f)), 0))
    d = group("Rechazo", g, (CUBO[0] - 0.02, CUBO[1] + 0.42, S))
    cyl(d, (0, 0, 0.5), 0.022, 1.0, brass(), 0.006, n=16)
    disco(d, (0, -0.02, 1.16), 0.27, coral)
    sale = pista((69, HIDE), (77, HIDE), (79, 1.12), (80, 1.0), (82, 1.0), (85, HIDE))
    graba(d, "scale", lambda f: (sale(f),) * 3)
    t = group("Taburete", g, (*TABURETE, S))
    cyl(t, (0, 0, 0.41), 0.25, 0.06, MADERA, 0.016, n=40)
    for a in (30, 150, 270):
        cyl(t, (0.15 * cos(deg(a)), 0.15 * sin(deg(a)), 0.195), 0.026, 0.39, MADERA_3, 0.006, n=16)
    ring(t, (0, 0, 0.16), 0.17, 0.014, brass())
    meneo = temblor((95, 102))
    graba(t, GIRO, lambda f: (0, deg(6 * meneo(f)), 0))
    visible(g, *DENTRO)


def hacer_caja(e):
    """Caja de acero con su candado, las dos cintas cian y la etiqueta violeta: todo viaja con la caja."""
    ve = group("Precinto a la vista", e)
    g = group("Caja de acero", ve)
    sigue(g, caja)
    visible(ve, (105, 138))
    w, f, h = CAJA
    cara = -f / 2
    box(g, (0, 0, h / 2 + 0.01), (w, f, h - 0.02), ACERO, 0.024)
    box(g, (0, 0, 0.395), (w + 0.012, f + 0.012, 0.022), ACERO_2, 0.006)
    for s in (-1, 1):
        for d in (-1, 1):
            box(g, (s * (w / 2 - 0.022), d * (f / 2 - 0.022), h / 2 + 0.01), (0.064, 0.064, h - 0.006), ACERO_2, 0.014)
    chapa(g, [arco(0.026, n=14, x=s * 0.24, y=d * 0.17) for s in (-1, 1) for d in (-1, 1)], 0.03, ink, (0, 0, 0.011),
          nombre="Patas", canto=0.005)
    box(g, (-0.21, cara - 0.02, 0.343), (0.17, 0.03, 0.19), brass(), 0.012)
    candado = group("Candado", g, (-0.21, cara - 0.06, 0.34))
    box(candado, (0, 0, -0.01), (0.15, 0.06, 0.13), lit(CIAN, 0.6), 0.02)
    ring(candado, (0, 0, 0.055), 0.045, 0.014, brass(rims), a0=0, a1=pi, rot=FRONT)
    cyl(candado, (0, -0.032, -0.008), 0.02, 0.012, CARA, 0.003, FRONT, n=18)
    cuelga = temblor((108, 117), (120, 127), (134, 138))
    graba(candado, GIRO, lambda q: (0, deg(22 * cuelga(q)), 0))
    # La primera cinta es una U boca abajo; la segunda, un cerco que cae abierto y se cierra.
    a, b = f / 2 + 0.01, f / 2 + 0.022
    u = group("Cinta de alto a bajo", g)
    perfil = [(-b, 0.06), (-a, 0.06), (-a, h + 0.01), (a, h + 0.01), (a, 0.06), (b, 0.06), (b, h + 0.024),
              (-b, h + 0.024)]
    chapa(u, [perfil], 0.07, lit(CIAN, 0.55), (-0.08, 0, 0), PERFIL, "Cinta", 0.004)
    box(u, (-0.08, 0, h + 0.035), (0.12, 0.09, 0.03), brass(), 0.008)
    baja = pista((116, 1.3), (117, 1.36), (120, 0.0), (121, 0.07), (122, 0.0))
    graba(u, "location", lambda q: (0, 0, baja(q)))
    visible(u, (116, 138))
    cerco = group("Cinta alrededor", g)
    lazo = [rect(w + 0.072, f + 0.096, r=0.02), rect(w + 0.046, f + 0.068, r=0.01)]
    chapa(cerco, lazo, 0.08, lit(CIAN, 0.55), nombre="Cinta", canto=0.004)
    cinta = pista((117, 1.25), (118, 1.3), (121, 0.25), (122, 0.25))
    graba(cerco, "location", lambda q: (0, 0, cinta(q)))
    aprieta = pista((117, 1.5), (120, 1.5), (123, 1.0))
    graba(cerco, "scale", lambda q: (HIDE,) * 3 if q < 117 else (aprieta(q), aprieta(q), 1))
    etiqueta = group("Etiqueta", g)
    hacer_etiqueta(group("Silueta", etiqueta, Z, Z, 1.35))
    cae = pista((127, 1.55), (130, 0.0), (131, 0.08), (132, 0.0))
    graba(etiqueta, "location", lambda q: suma(ETIQUETA, (0, 0, cae(q))))
    meneo = temblor((129, 138))
    graba(etiqueta, GIRO, lambda q: (deg(-19), deg(30 * meneo(q)), 0))
    visible(etiqueta, (127, 138))


def hacer_etiqueta(g):
    """Una tienda en miniatura: cuerpo violeta, toldo de ondas, puerta y escaparate. Cuelga de un cordón."""
    cuerpo = [(-0.125, -0.36), (0.125, -0.36), (0.125, -0.16), (0.15, -0.16), (0.11, -0.05), (0.03, 0.005),
              (-0.03, 0.005),
              (-0.11, -0.05), (-0.15, -0.16), (-0.125, -0.16)]
    chapa(g, [cuerpo, arco(0.016, n=14, y=-0.028)], 0.026, VIOLETA, Z, FRONT, "Etiqueta", 0.007)
    paso = 0.3 / 4
    ondas = [[(-0.15 + i * paso + 0.004, -0.1), *arco(paso / 2 - 0.004, 180, 360, 7, -0.15 + (i + 0.5) * paso, -0.16),
              (-0.15 + (i + 1) * paso - 0.004, -0.1)] for i in range(4)]
    for j, color in enumerate((CREMA, LILA)):
        chapa(g, ondas[j::2], 0.016, color, (0, -0.017, 0), FRONT, "Ondas", 0.003)
    box(g, (-0.055, -0.014, -0.295), (0.075, 0.016, 0.125), CREMA, 0.005)
    box(g, (0.055, -0.014, -0.275), (0.085, 0.016, 0.075), LILA, 0.005)
    line(g, [(-0.012, 0, -0.022), (-0.03, 0.055, 0.1)], 0.008, CREMA, "Cordón")
    line(g, [(0.012, 0, -0.022), (0.03, 0.055, 0.1)], 0.008, CREMA, "Cordón")


def hacer_plantas(e, viento):
    """Dos árboles detrás, una jardinera y una maceta delante."""
    for x, y, tronco, copa in (
        (-0.95, 2.42, 1.9, ((0, 0, 2.2, 0.44, HOJA), (-0.3, -0.03, 2.0, 0.29, HOJA_2), (0.31, -0.05, 2.06, 0.3, HOJA_2),
                            (0.08, -0.12, 2.56, 0.33, HOJA_2))),
        (0.72, 2.42, 1.7, ((0, 0, 1.95, 0.34, HOJA_2), (0.2, -0.05, 1.75, 0.25, HOJA), (-0.2, -0.05, 1.8, 0.24, HOJA),
                           (0.02, -0.08, 2.24, 0.26, HOJA)))):
        g = group("Árbol", e, (x, y, S))
        cyl(g, (0, 0, tronco / 2), 0.07, tronco, MADERA_3, 0.014, n=20, top=0.045)
        ring(g, (0, 0, 0.012), 0.16, 0.018, CREMA)
        for bx, by, bz, r, color in copa:
            ball(g, (bx, by, bz), r, color, n=28)
        graba(g, GIRO, lambda f: (0, deg(4.5 * viento(f)), 0))
    j = group("Jardinera", e, (-1.7, -1.95, S), (0, 0, deg(-40)))
    box(j, (0, 0, 0.11), (0.74, 0.3, 0.22), TURQUESA_3, 0.03)
    box(j, (0, 0, 0.205), (0.78, 0.34, 0.05), CREMA, 0.014)
    box(j, (0, 0, 0.226), (0.68, 0.24, 0.02), MADERA_3, 0.005)
    m = group("Maceta", e, (1.6, -2.18, S))
    cyl(m, (0, 0, 0.13), 0.12, 0.26, VIOLETA, 0.02, n=36, top=0.165)
    cyl(m, (0, 0, 0.25), 0.18, 0.05, LILA, 0.014, n=36)
    for par, n, paso, z in ((j, 3, 0.22, 0.23), (m, 2, 0.13, 0.27)):
        flores = group("Flores", par, (0, 0, z))
        for i in range(n):
            x, h = (i - (n - 1) / 2) * paso, 0.14 + 0.05 * (i % 2)
            ball(flores, (x, 0.01, h * 0.6), (0.1, 0.1, h * 0.72), HOJA if i % 2 else HOJA_2, n=18)
            ball(flores, (x, -0.04, h * 1.25), 0.045, ("#f0a9b8", CREMA)[i % 2], n=14)
        graba(flores, GIRO, lambda f: (0, deg(9 * viento(f)), 0))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    viento = temblor((1, 8), (8, 13), (13, 19), (19, 25), (25, 36), (37, 46), (48, 57), (57, 68), (69, 80), (81, 92),
                     (92, 104), (105, 116), (116, 126), (127, 138))
    hacer_suelo(e)
    hacer_plantas(e, viento)
    plaza = group("Plaza", e)
    hacer_portal(plaza)
    hacer_tienda(plaza, viento)
    hacer_guirnalda(plaza, viento)
    visible(plaza, *PLAZA)
    cerca = group("Recadero y local", e)
    graba(cerca, "scale", lambda f: (LUPA_LOCAL if 69 <= f <= 104 else 1,) * 3)
    graba(cerca, "location", lambda f: (0, FONDO_LOCAL, S * (1 - LUPA_LOCAL)) if 69 <= f <= 104 else Z)
    hacer_local(cerca, viento)
    hacer_interior(cerca)
    hacer_recadero(cerca)
    hacer_cosas(cerca)
    hacer_bici(e)
    hacer_cliente(e)
    hacer_tendera(e)
    hacer_aro(e)
    hacer_caja(e)
    return dict(ACCIONES)
