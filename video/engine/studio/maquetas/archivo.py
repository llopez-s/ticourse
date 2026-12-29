"""El archivo: nadie pasa a las estanterías; todo se pide en la ventanilla y cada petición se mira con la misma lupa.

Un mostrador marfil largo con reja de latón y ventanilla; detrás, tres estanterías de nogal llenas de legajos crema
de lomo burdeos. Un cordón cierra el paso de la izquierda y una puertecilla el de la derecha. En el mostrador, la lupa
en su vaso, el libro de normas en su atril y la campanilla. Delante, una casita (quien llega de fuera) y, al fondo, una
planta. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  pide    1 el visitante va hacia el paso; la archivera corre y baja el cordón (9); él frena en seco     reposo 11-12
         13 él se vuelve, va a la ventanilla y deja la papeleta (21); ella regresa a su sitio            reposo 21-22
         23 ella levanta la papeleta y trae la lupa desde su vaso hasta ponerla delante                  reposo 30-34
  trae   35 ella asiente, va a la estantería y agarra un legajo                                          reposo 44-45
         46 lo saca (el vecino se inclina hacia el hueco), lo tumba y lo trae a la ventanilla            reposo 55-56
         57 lo alza y lo deja caer (golpea en 62): salta el disco menta, vuela la papeleta, él apoya     reposo 65-68
  otro   69 él deja otra papeleta sobre el legajo; ella lo saluda con la mano y un saltito               reposo 78-79
         80 ella coge la lupa, la pone sobre la papeleta y abre el libro de normas de un golpe           reposo 89-90
         91 repasa un renglón con el dedo (crece en ámbar); suena la campanilla y él da un respingo      reposo 99-102
  igual 103 la de la mochila viene de la casita a la ventanilla; el de la acreditación, a la puertecilla reposo 112-113
        114 él toma impulso y empuja (117): la puertecilla no cede, él rebota y va a la ventanilla       reposo 123-124
        125 los dos dejan su papeleta; la lupa pasa por la primera (129) y por la segunda (132)          reposo 132-136
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, ring

CAMERA = (7.2, 1.55, -18, 14)
ACCIONES = dict(pide=[1, 34], trae=[35, 68], otro=[69, 102], igual=[103, 136])
# El visitante frena ante el cordón, la lupa en lo alto de su arco, el tirón del legajo, el legajo alzado, el disco
# pasado de altura, el saludo, la tapa del libro pasada, el respingo, la puertecilla vencida y el rebote.
EXTREMOS = [9, 27, 48, 59, 64, 74, 88, 97, 117, 118]
# El cordón, bajado; el visitante, en la ventanilla; el hueco; el legajo, posado; el libro, abierto; el otro visitante.
LATE_ANCHORS = {"pide": 9, "visitante": 20, "trae": 50, "legajo": 62, "otro": 89, "igual": 123}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "mostrador": (-1.1, -0.2, 0.7),  # frente del mostrador, a la izquierda (siempre)
    "estanteria": (1.28, 1.6, 2.55),  # la estantería de la derecha (siempre)
    "legajo": (0.16, -0.02, 1.2),  # el legajo, tumbado en la ventanilla (62-102)
    "archivera": (-0.25, 0.25, 1.3614),  # su frente, tras la ventanilla (1-3, 17-38, 69-82 y 103-129)
    "visitante": (0.35, -0.47, 1.2614),  # su cabeza, ante la ventanilla (20-102; en `igual`, la de la mochila)
    "puertecilla": (1.46, -0.03, 0.72),  # la puertecilla lateral (siempre)
    "pide": (-1.99, 0.0, 1.0),  # el cordón, bajado (9-136)
    "trae": (-0.42, 1.63, 1.33),  # el hueco de la estantería (50-102)
    "otro": (1.238, -0.027, 1.3546),  # la tapa del libro de normas, abierta (89-102); antes, el aire sobre el libro
    "igual": (0.74, -0.47, 1.2614),  # la cabeza del de la acreditación, ya en la ventanilla (123-136)
    "foco": (0.0, 0.9, 1.9),  # entre la ventanilla y las estanterías
}

S = 0.36  # suelo: las losas, sobre la tapa de la peana
FIN = ACCIONES["igual"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (11, 12, 21, 22, 30, 34, 44, 45, 55, 56, 65, 68, 78, 79, 89, 90, 99, 102, 112, 113, 123, 124, 132, 136)
GIRA = "rotation_euler"
MIRA = CAMERA[2]  # giro de lo que mira a la cámara; `build` lo cambia si la escena pide otro ángulo

NOGAL, NOGAL_2, NOGAL_3 = "#6b4a32", "#4f3523", "#8a6444"
CREMA, MARFIL, MARFIL_2 = "#efe3cb", "#f7efdc", "#e4d6b8"
BURDEOS, CIRUELA = "#7a2f3a", "#6d3b5e"
PIEDRA, SALVIA = "#ddd5c6", "#9db3a8"
AZUL_GRIS, LILA, AZUL = "#7f93ad", "#b9a7d6", "#3f6fb5"
BARRO, HOJA, HOJA_2 = "#c9775a", "#3f8f6c", "#63b184"

# Mostrador, ventanilla y repisa de latón.
CX, TOP, VX = -0.15, S + 0.57, -0.1
REP = TOP + 0.026
REJA = -0.1
# Estanterías: baldas y el legajo que sale (origen en su base; el lomo mira a -y).
BALDAS = (1.08, 1.66, 2.24, 2.82)
HX = -0.42
SLOT, FUERA = (HX, 1.78, BALDAS[0]), (HX, 1.42, BALDAS[0] + 0.02)
POSADO = (VX + 0.14, -0.02, REP)
ALTO, ALTO2 = (POSADO[0], -0.02, 1.0), (POSADO[0], -0.02, 1.32)
# Cordón, puertecilla, lupa, libro y campanilla.
POSTE, POSTE_2, CORDON_Z, ALZADO = -1.56, -2.42, 1.0, 72.0
BISAGRA = (1.745, 0.0)
VASO = (VX - 0.62, 0.07, TOP + 0.46)
LIBRO, INCLINA, ABIERTO = (VX + 1.05, 0.12, TOP + 0.17), 30.0, 108.0
# Papeletas: sobre la repisa, sobre el legajo y en alto ante la lupa.
SILL1, SILL_L = (VX + 0.05, -0.07, REP + 0.008), (VX - 0.25, -0.1, REP + 0.008)
ENCIMA = (VX + 0.14, -0.07, REP + 0.248)
SILL_A, SILL_B = (VX - 0.1, -0.18, REP + 0.008), (VX + 0.24, -0.18, REP + 0.008)
EN_ALTO = (VX + 0.03, 0.13, 1.32)
# Personas (miden 1,05) y sus sitios.
ESCALA = 0.78
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
CARGA, LLEVA = (0.2, -0.36, 0.82), (0.0, -0.5, 0.8)
A_V, A_C, A_E, A_E2 = (VX - 0.15, 0.37), (-1.64, 0.34), (-0.1, 1.3), (-0.1, 1.05)
A_D, A_L, A_L2 = (POSADO[0], 0.37), (VX + 0.7, 0.37), (VX + 0.15, 0.37)
V0, V_C, V_V = (-2.2, -1.7), (-2.0, -0.5), (VX + 0.45, -0.47)
M0, M_V = (-1.0, -1.85), (VX + 0.43, -0.47)
B0, B_P, B_R, B_V = (2.35, -1.25), (1.28, -0.5), (1.4, -0.85), (VX + 0.84, -0.47)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * min(1, max(0, t)))) / 2


def mezcla(a, b, t):
    if t >= 1:
        return b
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


def con(fondo, *gestos):
    """`fondo(f)`, salvo en las poses que dictan los gestos de `maquetas.gestos` [(pose, valor)]."""
    tabla = {f: v for lista in gestos for f, v in lista}
    return lambda f: tabla[f] if f in tabla else fondo(f)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def deja(lleva, sitio, a, b, alto, f):
    """De la mano (`lleva`) al sitio entre las poses a y b, con un pequeño arco."""
    t = (f - a) / (b - a)
    if t <= 0 or t >= 1:
        return sitio if t >= 1 else lleva
    x, y, z = mezcla(lleva, sitio, suave(t))
    return x, y, z + 4 * alto * t * (1 - t)


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo. Con rumbo 0 mira a -y, y su lado +1 queda hacia +x."""

    def __init__(self, tramo, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.tramo, self.anda, self.manos = tramo, anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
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
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.5) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


# El cordón (grados sobre la horizontal), la puertecilla (giro en z) y la campanilla.
CORDON = pista((1, ALZADO), (6, ALZADO), (7, ALZADO + 5), (9, 0.0), (10, 7.0), (11, 0.0))
PUERTA = con(pista((115, 0.0), (117, -11.0), (119, 0.0)), valores_sacude(119, 123, 5.0))
CAMPANA = con(lambda f: 0.0, valores_sacude(94, 99, 38.0))


def _cuerda(f):
    a = deg(CORDON(f))
    return POSTE - 0.22 * cos(a), 0.0, CORDON_Z + 0.03 + 0.22 * sin(a)


def _puerta(f):
    return (*suma(BISAGRA, gira((-0.3, -0.03), PUERTA(f))), S + 0.5)


# La lupa: (centro del aro, vuelco hacia atrás). El mango cuelga del aro y la mano lo coge a 0,34 del centro.
MIRA1, MIRA2 = (VX, 0.0, 1.34, 25.0), (ENCIMA[0], ENCIMA[1] - 0.02, 1.33, 55.0)
MIRA3A, MIRA3B = (SILL_A[0], SILL_A[1], 1.2, 50.0), (SILL_B[0], SILL_B[1], 1.2, 50.0)
CASA = (*VASO, 0.0)
_LUPA = pista((1, CASA), (25, CASA), (27, (VX - 0.4, 0.05, 1.5, 12.0)), (29, MIRA1), (34, MIRA1), (35, CASA),
              (82, CASA), (84, (VX - 0.08, 0.12, 1.4, 30.0)), (86, MIRA2), (91, MIRA2),
              (93, suma(MIRA2, (-0.1, 0, 0.02, 0))), (95, MIRA2), (102, MIRA2), (103, CASA), (127, CASA),
              (128, (VX - 0.25, 0.1, 1.42, 20.0)), (129, MIRA3A), (130, MIRA3A),
              (131, suma(MIRA3A, (0.17, 0, 0.1, 0))), (132, MIRA3B), (136, MIRA3B))


def _lupa(f):
    centro, vuelco = _LUPA(f)[:3], _LUPA(f)[3]
    y, z = 0.34 * sin(deg(vuelco)), -0.34 * cos(deg(vuelco))
    return suma(centro, (*gira((0, y), MIRA), z))


# El libro de normas: puntos de su plano inclinado, la tapa (bisagra a la derecha) y el renglón que se repasa.
TAPA = con(pista((1, 0.0), (84, 0.0), (102, ABIERTO), (103, 0.0)), valores_gesto(84, 89, 0.0, ABIERTO, 0.05, 0.1),
           [(f, ABIERTO) for f in range(89, 103)])
RENGLON = pista((1, 0.0), (91, 0.0), (96, 1.0), (102, 1.0), (103, 0.0))


def en_libro(p):
    y, z = gira(p[1:], INCLINA)
    return suma(LIBRO, (p[0], y, z))


def _tapa(f):
    a = deg(min(TAPA(f), 30))
    return en_libro((0.22 - 0.42 * cos(a), 0.08, 0.11 + 0.42 * sin(a)))


def _renglon(f):
    return en_libro((-0.15 + 0.3 * RENGLON(f), 0.0, 0.125))


def legajo(f):
    """(sitio, vuelco, rumbo, talla) del legajo que sale: en su balda, llevado tumbado o posado en la ventanilla."""
    if not _LEGAJO:
        tira = dict(valores_gesto(46, 49, SLOT, FUERA, 0.1, 0.05))
        caida, formas = (dict(v) for v in valores_cae(59, 64, ALTO2, POSADO))
        alza = pista((55, ALTO), (57, ALTO), (59, ALTO2))
        for g in range(1, FIN + 1):
            talla = (1, 1, 1)
            if g <= 46 or g >= 103:
                v = SLOT, 0.0, 0.0
            elif g <= 49:
                v = tira[g], 0.0, 0.0
            elif g < 59:
                k, en_mano = suave((g - 49) / 2), ARCHIVERA.a_la_escena(LLEVA, g)
                sitio = mezcla(FUERA, en_mano, k) if g < 53 else mezcla(en_mano, ALTO, suave((g - 53) / 2))
                v = (alza(g) if g >= 55 else sitio), 90.0 * k, (ARCHIVERA.rumbo(g) - 180) * k
            elif g <= 64:
                v, talla = (caida[g], 90.0, -180.0), formas[g]
            else:
                v = POSADO, 90.0, -180.0
            _LEGAJO[g] = (*v, talla)
    return _LEGAJO[f]


_LEGAJO = {}
_sobre_legajo = lambda f: suma(POSADO, (0.17, -0.13, 0.29))  # la mano del visitante, encima
VECINO = pista((1, 0.0), (49, 0.0), (51, -12.0), (52, -8.0), (102, -8.0), (103, 0.0))


def en_legajo(p, f):
    """Un punto del legajo (medido de pie) en la escena."""
    sitio, vuelco, rumbo, _ = legajo(f)
    c, s, k = cos(deg(vuelco)), sin(deg(vuelco)), vuelco / 90
    x, z = p[0] * c + p[2] * s - 0.25 * k, -p[0] * s + p[2] * c + 0.12 * k
    return suma(sitio, (*gira((x, p[1]), rumbo), z))


def _asa(lado):
    """La mano en el lomo: una en el centro mientras está de pie; las dos, repartidas, cuando va tumbado."""
    return lambda f: en_legajo((0, -0.17, 0.25 - lado * 0.17 * legajo(f)[1] / 90), f)


def papeleta1(f):
    """(sitio, vuelco, rumbo) de la primera papeleta."""
    if f <= 34:
        en_mano, k = VISITANTE.a_la_escena(CARGA, f), suave((f - 24) / 3)
        if f <= 24:
            rumbo = mezcla(VISITANTE.rumbo(f) - 180, 8.0, suave((f - 19) / 2))
            return deja(en_mano, SILL1, 19, 21, 0.06, f), 0.0, rumbo
        return mezcla(SILL1, EN_ALTO, k), 90 * k, mezcla(8.0, MIRA, k)
    if f <= 68:
        return dict(valores_lanza(61, 64, SILL1, SILL_L, 0.24)).get(f, SILL1 if f < 61 else SILL_L), 0.0, 8.0
    if f <= 102:
        return deja(VISITANTE.a_la_escena(CARGA, f), ENCIMA, 69, 73, 0.07, f), 0.0, 20 - 14 * suave((f - 69) / 4)
    return deja(MOCHILA.a_la_escena(CARGA, f), SILL_A, 125, 127, 0.06, f), 0.0, MOCHILA.rumbo(f) - 180


def papeleta2(f):
    return deja(ACREDITADO.a_la_escena(CARGA, f), SILL_B, 126, 128, 0.06, f), 0.0, ACREDITADO.rumbo(f) - 180


def _coge(papeleta):
    """La mano del visitante, en la esquina de su papeleta."""
    return lambda f: suma(papeleta(f)[0], (0.09, -0.07, 0.012))


_p1, _p2 = _coge(papeleta1), _coge(papeleta2)


def _p1_canto(f):
    """El canto por donde la coge la archivera: el de atrás, tumbada; el de abajo, de pie."""
    sitio, vuelco, _ = papeleta1(f)
    return suma(sitio, (0, 0.08 * cos(deg(vuelco)), 0.012 - 0.1 * sin(deg(vuelco))))


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo
SUSTO = {s: (s * 0.5, -0.3, 1.0) for s in (-1, 1)}
HOLA, HOLA_2 = (0.46, -0.18, 1.3), (0.28, -0.18, 1.36)
CORREA = (-0.2, -0.19, 0.8)

ARCHIVERA = Guion(
    (1, FIN),
    cuerpo=((1, A_V), (3, A_V), (7, A_C), (13, A_C), (17, A_V), (38, A_V), (42, A_E), (47, A_E), (49, A_E2),
            (50, A_E2), (54, A_D), (68, A_D), (69, A_V), (82, A_V), (86, A_L), (102, A_L), (103, A_V), (130, A_V),
            (132, A_L2), (136, A_L2)),
    rumbo=((1, 0), (3, -15), (4, -80), (6, -80), (8, -20), (12, -20), (13, 60), (16, 70), (18, 0), (38, 0), (40, 150),
           (42, 180), (49, 180), (51, 100), (53, 20), (54, 0), (136, 0)),
    sube=((1, 0.0), (57, 0.0), (59, 0.04), (62, -0.03), (64, 0.0), (72, 0.0), (73, 0.06), (74, 0.0), (75, 0.06),
          (76, 0.0), (117, 0.0), (118, 0.04), (119, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (3, (-4, 0, -50)), (7, (0, 0, -10)), (10, (10, 0, -10)), (11, (0, 0, -15)),
            (13, (0, 0, -15)), (15, (0, 0, 0)), (17, (0, 0, 0)), (21, (6, 0, 20)), (23, (6, 0, 20)), (27, (10, 0, 0)),
            (29, (16, 8, -6)), (30, (14, 8, -6)), (34, (14, 8, -6)), (35, (0, 0, 10)), (36, (-10, 0, 10)),
            (37, (20, 0, 10)), (38, (0, 0, 0)), (42, (-4, 0, 0)), (44, (-2, 0, 25)), (46, (-2, 0, 25)),
            (47, (6, 0, 25)), (49, (-8, 0, 15)), (51, (8, 0, 0)), (55, (10, 0, 0)), (57, (10, 0, 0)), (59, (-6, 0, 0)),
            (62, (18, 0, 8)), (65, (4, 0, 20)), (68, (4, 0, 20)), (69, (0, 0, 20)), (71, (-6, 10, 20)),
            (74, (-6, -10, 20)), (77, (-4, 6, 20)), (78, (0, 0, 20)), (80, (0, 0, 20)), (82, (8, 0, -30)),
            (86, (16, 0, 0)), (88, (10, 0, 35)), (91, (10, 0, 35)), (96, (16, 0, 45)), (98, (-10, 0, 30)),
            (102, (-10, 0, 30)), (103, (0, 0, 0)), (106, (0, 0, -40)), (110, (0, 0, -40)), (112, (0, 0, 40)),
            (114, (0, 0, 40)), (117, (-6, 0, 60)), (118, (-6, -14, 60)), (119, (-6, 14, 60)), (120, (-6, -14, 60)),
            (121, (0, 0, 50)), (123, (0, 0, 25)), (125, (0, 0, 25)), (127, (10, 0, -25)), (129, (18, 0, 0)),
            (130, (18, 0, 0)), (132, (18, 0, 20)), (136, (18, 0, 20))),
    anda=((3, 7), (13, 17), (38, 42), (50, 54), (82, 86), (130, 132)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (23, "c", CAIDA[-1]), (25, "e", _lupa), (34, "e", _lupa), (35, "c", CAIDA[-1]),
             (49, "c", CAIDA[-1]), (51, "e", _asa(-1)), (62, "e", _asa(-1)), (65, "c", CAIDA[-1]), (80, "c", CAIDA[-1]),
             (82, "e", _lupa), (102, "e", _lupa), (103, "c", CAIDA[-1]), (125, "c", CAIDA[-1]), (127, "e", _lupa),
             (136, "e", _lupa)),
        1: ((1, "c", CAIDA[1]), (5, "c", CAIDA[1]), (7, "e", _cuerda), (10, "e", _cuerda), (11, "c", CAIDA[1]),
            (22, "c", CAIDA[1]), (24, "e", _p1_canto), (34, "e", _p1_canto), (35, "c", CAIDA[1]), (41, "c", CAIDA[1]),
            (43, "e", _asa(1)), (62, "e", _asa(1)), (65, "c", CAIDA[1]), (70, "c", CAIDA[1]), (72, "c", HOLA),
            (73, "c", HOLA_2), (74, "c", HOLA), (75, "c", HOLA_2), (76, "c", HOLA), (78, "c", CAIDA[1]),
            (82, "c", CAIDA[1]), (84, "e", _tapa), (85, "e", _tapa), (88, "e", _renglon), (102, "e", _renglon),
            (103, "c", CAIDA[1]), (117, "c", CAIDA[1]), (118, "c", (0.4, -0.32, 1.0)), (119, "c", (0.2, -0.36, 1.0)),
            (120, "c", (0.4, -0.32, 1.0)), (122, "c", CAIDA[1]), (136, "c", CAIDA[1])),
    },
)

VISITANTE = Guion(
    (1, 102),
    cuerpo=((1, V0), (2, V0), (8, V_C), (9, (-2.0, -0.44)), (11, (-2.0, -0.58)), (13, (-2.0, -0.58)), (19, V_V),
            (70, V_V), (72, (V_V[0], -0.44)), (74, V_V), (95, V_V), (97, (V_V[0] + 0.06, -0.66)),
            (99, (V_V[0] + 0.05, -0.6)), (102, (V_V[0] + 0.05, -0.6))),
    rumbo=((1, 165), (8, 172), (9, 180), (12, 180), (14, 95), (18, 95), (20, 200), (38, 200), (41, 185), (53, 185),
           (55, 200), (102, 200)),
    sube=((1, 0.0), (9, 0.0), (10, 0.05), (11, 0.0), (62, 0.0), (63, 0.05), (65, 0.0), (73, 0.0), (75, 0.04),
          (77, 0.0), (95, 0.0), (97, 0.09), (99, 0.0)),
    cabeza=((1, (-12, 0, 0)), (8, (-12, 0, 0)), (10, (10, 0, -30)), (11, (0, 0, -30)), (13, (0, 0, -30)),
            (15, (0, 0, 0)), (19, (4, 0, 0)), (21, (14, 0, 10)), (23, (14, 0, 10)), (27, (-4, 0, 25)),
            (30, (-4, 8, 30)), (34, (-4, 8, 30)), (35, (0, 0, 20)), (37, (-4, 0, 20)), (39, (0, 0, 20)),
            (43, (-8, 0, 10)), (46, (-8, 0, 10)), (49, (-10, 6, 10)), (53, (-4, 0, 20)), (55, (0, 0, 25)),
            (57, (0, 0, 25)), (59, (-8, 0, 25)), (62, (14, 0, 22)), (65, (10, 0, 22)), (68, (10, 0, 22)),
            (69, (10, 0, 15)), (73, (12, 0, 15)), (75, (-4, 0, 25)), (76, (4, 0, 25)), (77, (-4, 0, 25)),
            (78, (0, 0, 25)), (80, (0, 0, 25)), (84, (4, 0, 30)), (87, (0, -8, -25)), (91, (0, -8, -25)),
            (95, (4, -8, -25)),
            (97, (-16, 0, -5)), (99, (-12, 0, -5)), (102, (-12, 0, -5))),
    anda=((2, 9), (13, 19), (95, 99)),
    manos={
        -1: ((1, "c", CAIDA[-1]), (8, "c", CAIDA[-1]), (10, "c", SUSTO[-1]), (11, "c", CAIDA[-1]), (95, "c", CAIDA[-1]),
             (97, "c", SUSTO[-1]), (99, "c", CAIDA[-1]), (102, "c", CAIDA[-1])),
        1: ((1, "e", _p1), (22, "e", _p1), (24, "c", CAIDA[1]), (61, "c", CAIDA[1]), (64, "e", _sobre_legajo),
            (68, "e", _sobre_legajo), (69, "e", _p1), (73, "e", _p1), (76, "e", _sobre_legajo),
            (95, "e", _sobre_legajo), (97, "c", SUSTO[1]), (99, "c", CAIDA[1]), (102, "c", CAIDA[1])),
    },
)

MOCHILA = Guion(
    (103, FIN),
    cuerpo=((103, M0), (104, M0), (111, M_V), (136, M_V)),
    rumbo=((103, 136), (109, 136), (112, 200), (136, 200)),
    sube=((103, 0.0), (117, 0.0), (118, 0.04), (119, 0.0)),
    cabeza=((103, (0, 0, 0)), (108, (-6, 0, 0)), (112, (0, 0, 15)), (114, (0, 0, 15)), (118, (-4, 0, -70)),
            (121, (0, 0, -70)), (123, (0, 0, -30)), (125, (0, 0, -30)), (127, (12, 0, 10)), (129, (10, 0, 25)),
            (132, (8, 0, 5)), (136, (8, 0, 5))),
    anda=((104, 111),),
    manos={-1: ((103, "c", CORREA), (136, "c", CORREA)),
           1: ((103, "e", _p1), (127, "e", _p1), (129, "c", CAIDA[1]), (136, "c", CAIDA[1]))},
)

ACREDITADO = Guion(
    (103, FIN),
    cuerpo=((103, B0), (104, B0), (109, B_P), (114, B_P), (115, (1.28, -0.57)), (117, (1.28, -0.38)), (119, B_R),
            (123, B_V), (136, B_V)),
    rumbo=((103, 227), (108, 227), (110, 180), (118, 180), (120, 244), (122, 244), (123, 195), (136, 195)),
    sube=((103, 0.0), (117, 0.0), (118, 0.07), (119, 0.0)),
    cabeza=((103, (0, 0, 0)), (109, (8, 0, 0)), (114, (8, 0, 0)), (115, (-6, 0, 0)), (117, (12, 0, 0)),
            (118, (-16, 0, 0)), (119, (0, 0, 30)), (123, (0, 0, 10)), (125, (0, 0, 10)), (127, (12, 0, 15)),
            (130, (10, 0, 25)), (132, (12, 0, 5)), (136, (12, 0, 5))),
    anda=((104, 109), (119, 123)),
    manos={-1: ((103, "c", CAIDA[-1]), (114, "c", CAIDA[-1]), (116, "e", _puerta), (117, "e", _puerta),
                (119, "c", SUSTO[-1]), (121, "c", CAIDA[-1]), (136, "c", CAIDA[-1])),
           1: ((103, "e", _p2), (128, "e", _p2), (130, "c", CAIDA[1]), (136, "c", CAIDA[1]))},
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cara = S + 1.13 * ESCALA
    escena = dict(
        mostrador=(-1.1, -0.2, 0.7), estanteria=(1.28, 1.6, 2.55), legajo=suma(POSADO, (0.12, 0, 0.244)),
        archivera=(A_V[0], A_V[1] - 0.12, cara + 0.12), visitante=(*V_V, cara + 0.02), puertecilla=(1.46, -0.03, 0.72),
        pide=((POSTE + POSTE_2) / 2, 0.0, CORDON_Z), trae=(HX, 1.63, BALDAS[0] + 0.25),
        otro=en_libro((0.288, 0, 0.294)), igual=(*B_V, cara + 0.02), foco=(0.0, 0.9, 1.9),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Losas claras y una alfombra salvia con dos listas marfil delante del mostrador."""
    cyl(escena, (0, 0, S - 0.006), 2.74, 0.012, PIEDRA, 0.004, n=112)
    box(escena, (CX, -0.8, S + 0.004), (2.9, 0.92, 0.008), SALVIA, 0.003)
    for y in (-0.46, -1.14):
        box(escena, (CX, y, S + 0.008), (2.8, 0.05, 0.008), MARFIL, 0.003)


def hacer_legajo(par, alto, suelto=False):
    """Legajo de pie con el origen en su base: papel crema y lomo burdeos; el suelto lleva cintas y tejuelo."""
    box(par, (0, 0.02, alto / 2), (0.2, 0.26, alto - 0.03), CREMA, 0.012)
    box(par, (0, -0.125, alto / 2), (0.24, 0.05, alto), BURDEOS, 0.018)
    if suelto:
        for z in (0.12, alto - 0.12):
            box(par, (0, 0.02, z), (0.212, 0.272, 0.045), BURDEOS, 0.008)
        box(par, (0, -0.154, alto * 0.62), (0.13, 0.012, 0.1), brass(), 0.004)


def hacer_estanterias(escena):
    """Tres cuerpos de nogal con armario bajo, cuatro baldas y cornisa. Devuelve el legajo que sale y su vecino."""
    box(escena, (0, 2.1, 1.9), (3.9, 0.04, 3.0), NOGAL_2, 0.01)
    box(escena, (0, 1.86, S + 0.34), (3.8, 0.5, 0.68), NOGAL, 0.02)
    for x in (-1.93, -0.64, 0.64, 1.93):
        box(escena, (x, 1.85, S + 1.52), (0.07, 0.54, 3.04), NOGAL, 0.015)
    for z in BALDAS:
        box(escena, (0, 1.86, z - 0.025), (3.82, 0.5, 0.05), NOGAL_3, 0.012)
    box(escena, (0, 1.85, 3.44), (4.0, 0.6, 0.08), NOGAL, 0.025)
    box(escena, (0, 1.85, 3.5), (3.88, 0.5, 0.04), NOGAL_3, 0.012)
    suelto = vecino = None
    for u, cx in enumerate((-1.28, 0.0, 1.28)):
        box(escena, (cx, 1.602, S + 0.36), (1.06, 0.02, 0.5), NOGAL_3, 0.012)
        cyl(escena, (cx + 0.4, 1.58, S + 0.4), 0.035, 0.04, brass(), 0.01, FRONT, n=20)
        for r, z in enumerate(BALDAS):
            unidos = (u, r) != (1, 0)
            if unidos:  # el papel de la fila, de una pieza; delante, un lomo por legajo
                box(escena, (cx, 1.8, z + 0.2), (1.04, 0.26, 0.4), CREMA, 0.012)
            for i in range(4):
                x, alto = cx - 0.42 + i * 0.28, (0.5, 0.46, 0.48, 0.44, 0.5, 0.47)[(i + 2 * r + u) % 6]
                if unidos:
                    box(escena, (x, 1.655, z + alto / 2), (0.24, 0.05, alto), BURDEOS, 0.018)
                elif i == 0:
                    suelto = group("Legajo que sale", escena, SLOT)
                elif i == 1:  # gira sobre su canto izquierdo, hacia el hueco
                    vecino = group("Vecino", escena, (x - 0.12, 1.78, z))
                    hacer_legajo(group("Legajo", vecino, (0.12, 0, 0)), 0.48)
                else:
                    hacer_legajo(group("Legajo", escena, (x, 1.78, z)), alto)
    tumbado = group("Tumbado", suelto)
    hacer_legajo(tumbado, 0.5, True)
    return suelto, tumbado, vecino


def hacer_mostrador(escena):
    """Mostrador marfil con cuarterones y tapa de nogal; reja a la izquierda, ventanilla con arco y repisa."""
    box(escena, (CX, 0, S + 0.04), (2.56, 0.32, 0.08), NOGAL, 0.015)
    box(escena, (CX, 0, S + 0.3), (2.6, 0.36, 0.46), MARFIL, 0.03)
    box(escena, (CX, 0, TOP - 0.0225), (2.68, 0.44, 0.045), NOGAL_3, 0.015)
    for i in range(5):
        box(escena, (CX - 1.0 + i * 0.5, -0.184, S + 0.3), (0.4, 0.014, 0.3), MARFIL_2, 0.01)
    box(escena, (VX, -0.085, TOP + 0.013), (0.78, 0.41, 0.026), brass(), 0.008)
    for s in (-1, 1):
        box(escena, (VX + s * 0.42, REJA, TOP + 0.33), (0.05, 0.05, 0.66), brass(), 0.012)
    box(escena, (VX, REJA, TOP + 0.68), (0.96, 0.07, 0.06), brass(), 0.015)
    ring(escena, (VX, REJA, TOP + 0.71), 0.3, 0.022, brass(), a0=0, a1=pi, rot=FRONT)
    for x in (-1.38, -1.2, -1.02):
        cyl(escena, (x, REJA, TOP + 0.29), 0.013, 0.58, brass(), 0.003, n=14)
    box(escena, (-0.975, REJA, TOP + 0.595), (0.87, 0.03, 0.03), brass(), 0.008)
    ball(escena, (-1.4, REJA, TOP + 0.64), 0.035, brass(), n=16)
    cyl(escena, (VASO[0], VASO[1], TOP + 0.05), 0.05, 0.1, brass(), 0.012, n=24)


def hacer_campanilla(escena):
    """Brazo de latón sobre el dintel y la campanilla, que cuelga de él. Devuelve lo que se balancea."""
    box(escena, (VX + 0.53, REJA, TOP + 0.725), (0.26, 0.03, 0.03), brass(), 0.008)
    g = group("Campanilla", escena, (VX + 0.62, REJA, TOP + 0.71))
    ball(g, (0, 0, -0.03), 0.03, brass(), n=14)
    cyl(g, (0, 0, -0.13), 0.11, 0.16, brass(), 0.02, n=32, top=0.045)
    ball(g, (0, 0, -0.23), 0.035, NOGAL_2, n=14)
    return g


def hacer_disco(escena):
    """Disco menta con un visto en relieve, de cara a la cámara. Devuelve (a la vista, lo que salta)."""
    ve = group("Disco a la vista", escena, (VX, REJA - 0.07, 0), (0, 0, deg(MIRA)))
    g = group("Disco", ve)
    cyl(g, Z, 0.19, 0.05, lit(mint, 0.6), 0.015, FRONT, n=48)
    ring(g, (0, -0.026, 0), 0.165, 0.012, PORCELANA, rot=FRONT)
    line(g, [(-0.09, -0.032, 0.0), (-0.03, -0.032, -0.07), (0.1, -0.032, 0.08)], 0.022, PORCELANA)
    return ve, g


def hacer_cordon(escena):
    """Dos postes de latón y el cordón burdeos, que gira en el poste del mostrador. Devuelve el cordón."""
    for x in (POSTE, POSTE_2):
        cyl(escena, (x, 0, S + 0.02), 0.1, 0.04, brass(), 0.012, n=28)
        cyl(escena, (x, 0, S + 0.33), 0.03, 0.6, brass(), 0.008, n=20)
        ball(escena, (x, 0, CORDON_Z - 0.03), 0.05, brass(), n=18)
    g = group("Cordón", escena, (POSTE, 0, CORDON_Z))
    for i, (z, a) in enumerate(((-0.025, -10), (-0.05, 0), (-0.025, 10))):  # tres tramos, con un poco de panza
        cyl(g, (-0.16 - i * 0.27, 0, z), 0.03, 0.3, BURDEOS, 0.012, (0, deg(90 + a), 0), n=16)
    ring(g, (-0.82, 0, 0.02), 0.05, 0.014, brass(), rot=FRONT)
    return g


def hacer_puertecilla(escena):
    """Poste de nogal y puertecilla con tres barras de latón y cerrojo. Devuelve la hoja, que gira en el poste."""
    box(escena, (1.79, 0, S + 0.3), (0.07, 0.07, 0.6), NOGAL, 0.015)
    ball(escena, (1.79, 0, S + 0.63), 0.045, brass(), n=16)
    g = group("Puertecilla", escena, (*BISAGRA, S))
    box(g, (-0.28, 0, 0.3), (0.54, 0.04, 0.44), NOGAL_3, 0.015)
    for i in range(3):
        box(g, (-0.44 + i * 0.16, -0.024, 0.3), (0.04, 0.012, 0.34), brass(), 0.005)
    box(g, (-0.5, -0.026, 0.47), (0.1, 0.016, 0.04), brass(), 0.006)
    return g


def hacer_lupa(escena):
    """Lupa grande de latón: aro doble y mango de nogal con virola."""
    g = group("Lupa", escena)
    ring(g, Z, 0.2, 0.022, brass(), rot=FRONT)
    cyl(g, (0, 0, -0.245), 0.024, 0.05, brass(), 0.006, n=16)
    cyl(g, (0, 0, -0.34), 0.03, 0.16, NOGAL, 0.012, n=18, top=0.022)
    graba(g, "location", lambda f: _LUPA(f)[:3])
    graba(g, GIRA, lambda f: (deg(_LUPA(f)[3]), 0, deg(MIRA)))


def hacer_libro(escena):
    """Atril bajo con el libro de normas, inclinado hacia la sala. Devuelve la tapa y el renglón que crece."""
    x, y, z = LIBRO
    box(escena, (x, y, TOP + 0.06), (0.36, 0.2, 0.12), NOGAL, 0.015)
    cyl(escena, (x, y + 0.1, TOP + 0.11), 0.016, 0.22, brass(), 0.004, n=14)
    g = group("Libro", escena, LIBRO, (deg(INCLINA), 0, 0))
    box(g, (0, 0, 0.035), (0.44, 0.3, 0.07), CIRUELA, 0.012)
    box(g, (-0.004, 0, 0.04), (0.42, 0.28, 0.072), MARFIL, 0.006)
    for dy in (0.08, -0.08):
        box(g, (0, dy, 0.0785), (0.3, 0.018, 0.006), NIEBLA, 0.002)
    crece = group("Renglón", g, (-0.15, 0, 0.0795))
    box(crece, (0.15, 0, 0), (0.3, 0.022, 0.006), lit(amber, 0.5), 0.002)
    tapa = group("Tapa", g, (0.22, 0, 0.084))
    box(tapa, (-0.222, 0, 0.008), (0.45, 0.31, 0.016), CIRUELA, 0.006)
    box(tapa, (-0.222, 0, 0.018), (0.2, 0.12, 0.006), brass(), 0.002)
    return tapa, crece


def hacer_papeleta(escena, sello, estado):
    """Papeleta marfil con dos renglones y un cuadro de color; sigue su `estado(f)`."""
    g = group("Papeleta", escena)
    box(g, Z, (0.26, 0.18, 0.012), MARFIL, 0.004)
    for y, ancho in ((0.035, 0.16), (-0.01, 0.12)):
        box(g, (-0.03, y, 0.008), (ancho, 0.02, 0.006), CARA, 0.002)
    box(g, (0.08, -0.045, 0.008), (0.05, 0.05, 0.006), sello, 0.002)
    graba(g, "location", lambda f: tuple(estado(f)[0]))
    graba(g, GIRA, lambda f: (deg(estado(f)[1]), 0, deg(estado(f)[2])))
    return g


def hacer_contexto(escena):
    """La casita de quien llega de fuera y la planta del fondo. Devuelve la mata, que se mece."""
    c = group("Casita", escena, (-1.55, -2.0, S), (0, 0, deg(MIRA)))
    box(c, (0, 0, 0.21), (0.54, 0.44, 0.42), PORCELANA, 0.03)
    for s in (-1, 1):
        box(c, (0, s * 0.14, 0.5), (0.62, 0.36, 0.05), BARRO, 0.018, (-s * deg(34), 0, 0))
    box(c, (-0.12, -0.226, 0.17), (0.14, 0.014, 0.28), CARA, 0.008)
    box(c, (0.12, -0.226, 0.25), (0.14, 0.014, 0.12), lit(amber, 0.8), 0.008)
    m = group("Planta", escena, (2.4, 0.9, S))
    cyl(m, (0, 0, 0.17), 0.16, 0.34, BARRO, 0.03, top=0.21)
    ring(m, (0, 0, 0.33), 0.205, 0.022, BARRO)
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.2), (80, 16, 0.95), (160, 13, 1.05), (235, 15, 0.85),
                                            (300, 19, 0.9))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_persona(escena, guion, nombre, torso, pantalon, pelo, piel, extra):
    """Persona articulada que sigue su guion: piernas, brazos que llegan a su punto, cuello y cabeza."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pantalon, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRA, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, torso)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, torso, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, GIRA, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, GIRA, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, GIRA, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    if guion.tramo != (1, FIN):
        visible(ve, guion.tramo)


def aire_archivera(c, n):
    """Gafas de latón y cuello marfil de la blusa."""
    for s in (-1, 1):
        ring(n, (s * 0.075, -0.192, 0.15), 0.05, 0.009, brass(), rot=FRONT)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)


def aire_mochila(c, n):
    """Coleta, mochila verde a la espalda y su correa."""
    ball(n, (0, 0.25, 0.12), (0.07, 0.07, 0.13), "#2b2330", n=16)
    box(c, (0, 0.25, 0.7), (0.3, 0.16, 0.36), "#4f8f8b", 0.05)
    box(c, (0, 0.34, 0.63), (0.2, 0.03, 0.14), "#3d7672", 0.02)
    line(c, [(-0.15, 0.17, 0.86), (-0.17, -0.1, 0.9), (-0.19, -0.19, 0.74)], 0.018, "#3d7672")


def aire_acreditado(c, n):
    """La cinta al cuello y la acreditación azul sobre el pecho."""
    line(c, [(-0.1, -0.15, 0.9), (0, -0.215, 0.72), (0.1, -0.15, 0.9)], 0.011, AZUL)
    box(c, (0, -0.234, 0.64), (0.15, 0.02, 0.19), AZUL, 0.012)
    box(c, (0, -0.248, 0.67), (0.07, 0.01, 0.07), PORCELANA, 0.004)


# Montaje ---------------------------------------------------------------------------------------------


def anima_legajo(suelto, tumbado, vecino):
    """El legajo sale de su balda, se tumba, viaja con la archivera y cae en la ventanilla; el vecino se inclina."""
    graba(suelto, "location", lambda f: tuple(legajo(f)[0]))
    graba(suelto, GIRA, lambda f: (0, 0, deg(legajo(f)[2])))
    graba(suelto, "scale", lambda f: tuple(legajo(f)[3]))
    graba(tumbado, "location", lambda f: (-0.25 * legajo(f)[1] / 90, 0, 0.12 * legajo(f)[1] / 90))
    graba(tumbado, GIRA, lambda f: (0, deg(legajo(f)[1]), 0))
    graba(vecino, GIRA, lambda f: (0, deg(VECINO(f)), 0))


def build(parent, cfg):
    global MIRA
    MIRA = cfg.get("angle", CAMERA[2])
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    hacer_suelo(escena)
    anima_legajo(*hacer_estanterias(escena))
    hacer_mostrador(escena)
    cordon, puerta, campana = hacer_cordon(escena), hacer_puertecilla(escena), hacer_campanilla(escena)
    graba(cordon, GIRA, lambda f: (0, deg(CORDON(f)), 0))
    graba(puerta, GIRA, lambda f: (0, 0, deg(PUERTA(f))))
    graba(campana, GIRA, lambda f: (0, deg(CAMPANA(f)), 0))
    hacer_lupa(escena)
    tapa, crece = hacer_libro(escena)
    graba(tapa, GIRA, lambda f: (0, deg(TAPA(f)), 0))
    graba(crece, "scale", lambda f: (max(HIDE, RENGLON(f)), 1, 1))
    ve, disco = hacer_disco(escena)
    salto = dict(valores_gesto(62, 65, (0, 0, 1.72), (0, 0, 1.98), 0.0, 0.14))
    graba(disco, "location", lambda f: salto.get(f, (0, 0, 1.72 if f < 62 else 1.98)))
    visible(ve, (62, 68))
    hacer_papeleta(escena, BURDEOS, papeleta1)
    visible(hacer_papeleta(group("Segunda papeleta", escena), CELESTE, papeleta2).parent, (103, FIN))
    hacer_persona(escena, ARCHIVERA, "Archivera", BURDEOS, CARA, "#c9ccd2", "#be7556", aire_archivera)
    hacer_persona(escena, VISITANTE, "Visitante", AZUL_GRIS, "#4a505b", "#4b3a2f", "#e0a67c",
                  lambda c, n: ring(c, (0, 0, 0.905), 0.1, 0.028, "#64788f"))
    hacer_persona(escena, MOCHILA, "Visitante con mochila", LILA, CARA, "#2b2330", "#d9a184", aire_mochila)
    hacer_persona(escena, ACREDITADO, "Visitante con acreditación", CREMA, "#6d5a48", "#7a5a3a", "#e0a67c",
                  aire_acreditado)
    # Reacciones: la planta se mece con el cordón, con el golpe del legajo, con la campanilla y con la puertecilla.
    vaiven = {f: v for a, b in ((7, 11), (61, 65), (94, 99), (117, 122)) for f, v in valores_sacude(a, b, (3, 5, 0))}
    graba(hacer_contexto(escena), GIRA, lambda f: tuple(deg(g) for g in vaiven.get(f, Z)))
    return dict(ACCIONES)
