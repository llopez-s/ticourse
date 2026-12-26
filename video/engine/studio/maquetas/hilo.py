"""Una conversación, una identidad: dos teléfonos antiguos unidos por un cable rizado con un solo gancho.

A la izquierda, el teléfono de la aplicación (tejado verde petróleo y calendario de latón); a la derecha, el del
directorio (tejado y pie de nogal, con un cajón). Los dos son rojo teja. Del centro del cable cuelga un gancho grande de
latón donde solo cabe una placa: la violeta (cuenta de consulta) o la rosa (Ana). No hay letras ni cifras.

- `una`: se descuelgan los auriculares, el cable se tensa y la placa violeta cae en el gancho. Una cuenta clara recorre
  el cable; el teléfono del directorio asiente y entreabre su cajón.
- `sustituye`: la placa rosa golpea a la violeta y ocupa el gancho. El directorio cierra el cajón con cadena y candado.
- `vuelve`: la violeta recupera el gancho y la cadena se suelta; después se tiende un segundo cable, con su gancho, y la
  rosa se cuelga en él.
- `cierra`: los auriculares cuelgan de golpe, saltan las clavijas, el cable cae enrollado con la placa violeta y los dos
  pilotos se apagan.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  una       1 suben los auriculares, el cable se tensa y se encienden los pilotos              reposo 8-9
           10 la placa violeta sale de la aplicación, cae en el gancho (14) y se balancea      reposo 18-19
           20 la cuenta recorre el cable (20-24); el directorio asiente y abre el cajón        reposo 27-30
  sustituye 31 la rosa llega en arco y golpea (38) a la violeta, que rueda hasta el suelo      reposo 44-45
           46 el cajón se cierra (48) y la cadenita lo cruza eslabón a eslabón                 reposo 52-53
           54 cae el candado coral (57) y se cierra; los dos teléfonos se estremecen           reposo 61-64
  vuelve   65 la violeta sube, desplaza a la rosa (71) y la cadena cae: primera solución       reposo 77-78
           79 suben dos mástiles y se tiende el segundo cable con su gancho                    reposo 85
           86 la rosa sube al segundo gancho (91) y se balancea: segunda solución              reposo 95-98
  cierra   99 los auriculares toman impulso y cuelgan de golpe (105)                           reposo 109
          110 saltan las clavijas (111 y 113) y el cable cae enrollado con la placa            reposo 121
          122 los teléfonos se vencen y sus pilotos se apagan (124 y 126)                      reposo 128-132

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from functools import lru_cache
from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, cae, golpe, sacude, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, PORCELANA
from props import (Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, link, lit, mint, rims,
                   ring)

CAMERA = (7.4, 1.35, 26, 15)
ACCIONES = dict(una=[1, 30], sustituye=[31, 64], vuelve=[65, 98], cierra=[99, 132])
# El auricular que se pasa, las placas en lo alto de cada arco, el candado en el aire, el cable a medio tender, el
# impulso antes de colgar y el cable en el aire.
EXTREMOS = [6, 12, 35, 40, 54, 69, 73, 82, 84, 89, 102, 115]
# La placa, ya colgada; el segundo gancho, tendido; la rosa, en él; el cable, en el suelo.
LATE_ANCHORS = {"placa": 18, "gancho2": 85, "vuelve": 95, "cierra": 120}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "gancho": (0.0274, -0.0752, 1.9),  # abrazadera del gancho, en reposo (1-110)
    "gancho2": (-0.3831, 1.0525, 3.28),  # abrazadera del segundo gancho (85-98)
    "placa": (-0.0188, 0.0517, 0.94),  # centro de la placa colgada: violeta (18-37, 76-110) o rosa (44-70)
    "telefono1": (-1.8263, -1.1223, 1.62),  # disco del teléfono de la aplicación (siempre)
    "telefono2": (2.1204, 0.3142, 1.62),  # disco del teléfono del directorio (siempre)
    "cable": (-0.58, -0.3069, 1.9189),  # primer cuarto del cable tenso (6-110)
    "una": (0.7356, 0.1719, 1.9252),  # llegada de la cuenta clara al directorio (23)
    "sustituye": (1.8625, 0.1458, 0.78),  # candado y cadena del cajón (57-71)
    "vuelve": (-0.4292, 1.1793, 2.32),  # centro de la placa rosa en el segundo gancho (95-98)
    "cierra": (-0.5182, -0.0383, 0.77),  # cable enrollado en la tarima (120-132)
    "foco": (-0.0171, 0.047, 1.44),  # anilla de la placa, en el centro del cable
}

S = 0.36  # suelo, sobre la tapa de la peana
FIN = ACCIONES["cierra"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 20

TEJA, TEJA_2, TEJA_3 = "#b5533c", "#8f3d2b", "#c96a50"
CREMA, MARFIL = "#efe0c0", "#f7efdc"
AGUA, AGUA_2, AGUA_3 = "#a5d8c8", "#7fbfae", "#5fa595"
PETROLEO, PETROLEO_2 = "#0f6b6b", "#0a5050"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#5e3720", "#93603c"
VIOLETA, VIOLETA_2 = "#7a62c9", "#9a86dc"
ROSA, ROSA_2 = "#e79ab0", "#f2bccb"
CASTANA, PIEL = "#5a3425", "#e0a67c"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Teléfonos: centro, base del aparato (encima del pie) y boca de la clavija, medida en el aparato.
TX, TY, TZ = 2.1, 0.1, 1.18
TOMA_X, TOMA_Z = 0.6, 0.79
CLAVIJA = 0.25
SUBE = 0.42  # recorrido de la horquilla
# Cable: vueltas, radio del rizo, grosor y paso de una vuelta.
VUELTAS, RIZO, HILO, PASO = 15, 0.19, 0.058, 0.17
VUELTAS_2 = 18
GANCHO = 0.48  # del centro del cable al fondo del gancho
# Placa: origen en la anilla; canto de abajo y medio grueso.
BAJO, CANTO = 0.84, 0.045
# Tarima central, donde se apoya la placa que cae.
TARIMA = (1.9, 2.05, 0.12)
BORDE = -0.95
RECUESTA = 60.0
MASTIL = (1.72, 1.3, 3.33)
SALIDA = (-TX, -0.62, 1.12)  # de donde salen las placas, delante del pie de la aplicación


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def corta(t):
    return max(0.0, min(1.0, t))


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    n = max(hypot(*d), 1e-6)
    return asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


# Los auriculares: 0 colgado, 1 descolgado.
ALTO = {
    s: pista((1, 0.0), *valores_gesto(2 + d, 7 + d, 0.0, 1.0, 0.0, 0.14), (98, 1.0), (99, 1.0), (102, 1.16),
             (105 + d, 0.0), (106 + d, 0.13), (107 + d, 0.0), (132, 0.0))
    for s, d in ((-1, 0), (1, 1))
}
# Giro de cada aparato sobre su pie, en grados: cabeceo (+ hacia la cámara) y ladeo.
QUIETO = (0.0, 0.0)
CABECEO = {
    -1: pista((1, QUIETO), (2, (4.0, 0.0)), (4, (-3.0, 0.0)), (6, QUIETO), (10, QUIETO), (11, (-6.0, 0.0)),
              (13, (6.0, 0.0)), (15, QUIETO), (19, QUIETO), (20, (0.0, -4.0)), (22, (0.0, 3.0)), (24, QUIETO),
              (31, QUIETO), (33, (-7.0, 0.0)), (35, (6.0, 0.0)), (37, QUIETO),
              *valores_sacude(57, 61, (0.0, -4.0)),
              *valores_sacude(81, 85, (0.0, 3.0)), *valores_sacude(105, 109, (2.0, 5.0)),
              (111, QUIETO), (112, (0.0, -5.0)), (114, QUIETO), (122, QUIETO), (125, (9.0, 0.0)), (126, (6.0, 0.0)),
              (132, (6.0, 0.0))),
    1: pista((1, QUIETO), (3, (4.0, 0.0)), (5, (-3.0, 0.0)), (7, QUIETO), (22, QUIETO), (23, (-4.0, 0.0)),
             (25, (13.0, 0.0)), (26, (-2.0, 0.0)), (27, QUIETO), *valores_sacude(57, 61, (3.0, 5.0)),
             *valores_sacude(81, 85, (0.0, -3.0)), *valores_sacude(105, 109, (2.0, -5.0)),
             (113, QUIETO), (114, (0.0, 5.0)), (116, QUIETO), (124, QUIETO), (127, (9.0, 0.0)), (128, (6.0, 0.0)),
             (132, (6.0, 0.0))),
}
DISCO = pista((1, 0.0), (4, 115.0), (8, 0.0), (104, 0.0), (106, -30.0), (108, 0.0), (132, 0.0))
CAJON = pista((1, 0.0), (24, 0.0), (26, 0.3), (27, 0.27), (30, 0.27), (31, 0.27), (46, 0.27), (47, 0.31), (48, 0.0),
              (64, 0.0), (74, 0.0), (76, 0.3), (77, 0.27), (98, 0.27), (99, 0.27), (104, 0.27), (106, 0.0), (132, 0.0))
# Comba del cable: floja con el gancho vacío; tensa después, con un tirón en cada golpe.
COMBA = pista((1, 0.6), (3, 0.66), (6, 0.03), (7, 0.1), (8, 0.07), (14, 0.07), (15, 0.15), (16, 0.04), (17, 0.07),
              (38, 0.07), (39, 0.15), (40, 0.03), (42, 0.07), (71, 0.07), (72, 0.15), (73, 0.03), (75, 0.07),
              (105, 0.07), (106, 0.15), (107, 0.03), (109, 0.07), (132, 0.07))


def en_aparato(s, p, f):
    """Un punto del aparato `s` (-1 aplicación, 1 directorio), con su cabeceo, en la escena."""
    x, y, z = p
    a, b = CABECEO[s](f)
    y, z = gira((y, z), a)
    z, x = gira((z, x), b)
    return x + s * TX, y + TY, z + TZ


def recostada(x):
    """Sitio de la anilla de una placa caída: el canto en el suelo y la espalda en el borde de la tarima."""
    c, s = cos(deg(RECUESTA)), sin(deg(RECUESTA))
    z = S + CANTO * s + BAJO * c
    t = (S + TARIMA[2] - z + CANTO * s) / c
    return x, BORDE - CANTO * c - t * s, z


# El cable en el suelo: una vuelta y pico sobre la tarima; el gancho queda delante y llega a la anilla de la placa.
SUELO_Z = S + TARIMA[2] + RIZO + 0.02
CAIDA = recostada(0.0)
_DZ = CAIDA[2] - SUELO_Z
FRENTE = CAIDA[1] + (GANCHO ** 2 - _DZ ** 2) ** 0.5
VUELCO = atan2(CAIDA[1] - FRENTE, -_DZ)  # giro final del gancho
SUELTA = (111, 113)  # saltan las clavijas
CAE = 6


def en_suelo(t):
    a = deg(-90 + (t - 0.5) * 360 * 1.15)
    r = 0.94 + 0.12 * t
    return 0.6 * r * cos(a), FRENTE + 0.38 + 0.38 * r * sin(a), SUELO_Z + 0.27 * suave(corta((t - 0.8) / 0.14))


def caido(t, f):
    """(parte de la caída, avance del tiempo) de un punto del cable."""
    u = corta((f - SUELTA[0] - (SUELTA[1] - SUELTA[0]) * t) / CAE)
    return u * u, u


def en_cable(t, f):
    a, b = (en_aparato(s, (-s * (TOMA_X + CLAVIJA), 0.0, TOMA_Z), f) for s in (-1, 1))
    x, y, z = mezcla(a, b, t)
    p = x, y, z - 4 * COMBA(f) * t * (1 - t)
    k, u = caido(t, f) if f > SUELTA[0] else (0, 0)
    if not k:
        return p
    x, y, z = mezcla(p, en_suelo(t), k)
    return x, y - 0.5 * (2 * t - 1) ** 2 * u * (1 - u), z + 1.6 * (2 * t - 1) ** 2 * u * (1 - u)


# Los mástiles y el segundo cable.
CRECE = pista((1, 0.2), (79, 0.2), (81, 1.01), (82, 1.0), (98, 1.0))
TIENDE = (80, 83)
COMBA_2 = pista((79, 0.0), (81, 0.5), (83, 0.3), (84, 0.0), (85, 0.05), (91, 0.05), (92, 0.13), (93, 0.01),
                (95, 0.05), (98, 0.05))


def punta_mastil(s, f):
    x, y, z = MASTIL
    return s * x, y, S + (z - S) * CRECE(f)


def en_segundo(t, f):
    a = punta_mastil(-1, f)
    i, j = TIENDE
    u = corta((f - i) / (j - i))
    b = mezcla(a, punta_mastil(1, f), suave(u))
    x, y, z = mezcla(a, b, t)
    return x, y - 0.8 * t * u * (1 - u), z - 4 * COMBA_2(f) * u * t * (1 - t)


def fondo(f):
    """Fondo del gancho: de ahí cuelga la placa."""
    a = giro_gancho(f)
    return suma(en_cable(0.5, f), (0, GANCHO * sin(a), -GANCHO * cos(a)))


def giro_gancho(f):
    return VUELCO * caido(0.5, f)[0] if f > SUELTA[0] else 0.0


def fondo_2(f):
    return suma(en_segundo(0.5, f), (0, 0, -GANCHO))


# Las placas: (sitio de la anilla, (vuelco, balanceo) en grados, tamaño).
LADO_V, LADO_R = 0.3, -0.36


def bamboleo(inicio, fin, grados):
    valores = dict(valores_sacude(inicio, fin, grados))
    return lambda f: valores.get(f, 0.0)


_V1, _V2, _V3 = bamboleo(14, 18, 17), bamboleo(71, 76, 17), bamboleo(105, 109, 9)
_R1, _R2 = bamboleo(38, 44, 18), bamboleo(91, 95, 15)
_GOLPE_V, _GOLPE_R = bamboleo(57, 61, 5), bamboleo(57, 61, 5)


def vuelo(inicio, fin, desde, hasta, altura):
    puntos_ = dict(valores_lanza(inicio, fin, desde, hasta, altura))
    return lambda f: puntos_[max(inicio, min(fin, f))]


_SALE_V = vuelo(11, 14, SALIDA, fondo(14), 1.15)
_SALE_R = vuelo(33, 38, SALIDA, fondo(38), 1.15)
_CAE_V = vuelo(38, 42, fondo(38), recostada(LADO_V), 0.35)
_SUBE_V = vuelo(67, 71, recostada(LADO_V), fondo(71), 0.7)
_CAE_R = vuelo(71, 75, fondo(71), recostada(LADO_R), 0.35)


def _sube_r(f):
    """La rosa sube por delante del primer cable y pasa por encima de él hasta el segundo gancho."""
    return cubica(recostada(LADO_R), (-0.4, -0.6, 3.0), (0.0, 0.2, 3.9), fondo_2(91), corta((f - 87) / 4))


# Asiento en el suelo y tanteo antes de subir, sobre el ángulo recostado.
_TUMBA_V = pista((38, 0.0), (42, -RECUESTA - 7), (43, -RECUESTA + 5), (44, -RECUESTA), (65, -RECUESTA),
                 (66, -RECUESTA + 14), (67, -RECUESTA), (71, 0.0))
_TUMBA_R = pista((71, 0.0), (75, -RECUESTA - 7), (76, -RECUESTA + 5), (77, -RECUESTA), (86, -RECUESTA),
                 (87, -RECUESTA + 12), (91, 0.0))


def violeta(f):
    if f <= 14:
        return _SALE_V(f), (0.0, _V1(f)), 0.3 + 0.7 * corta((f - 11) / 2)
    if f <= 38:
        return fondo(f), (0.0, _V1(f)), 1.0
    if f <= 67:
        vuelta = -360 * suave(corta((f - 38) / 3))
        return _CAE_V(f), (_TUMBA_V(f), 0.0 if vuelta == -360 else vuelta), 1.0
    if f < 71:
        return _SUBE_V(f), (_TUMBA_V(f), 0.0), 1.0
    if f <= 98:
        return fondo(f), (0.0, _V2(f)), 1.0
    return fondo(f), (-RECUESTA * caido(0.5, f)[0] if f > SUELTA[0] else 0.0, _V3(f)), 1.0


def rosa(f):
    if f <= 38:
        return _SALE_R(f), (0.0, 0.0), 0.3 + 0.7 * corta((f - 33) / 3)
    if f <= 71:
        return fondo(f), (0.0, _R1(f) + _GOLPE_R(f)), 1.0
    if f <= 87:
        vuelta = 360 * suave(corta((f - 71) / 3))
        return _CAE_R(f), (_TUMBA_R(f), 0.0 if vuelta == 360 else vuelta), 1.0
    if f < 91:
        return _sube_r(f), (_TUMBA_R(f), 0.0), 1.0
    return fondo_2(f), (0.0, _R2(f)), 1.0


PULSO = (20, 24)
CENTRO_PLACA = (0.0, -CANTO, -0.48)
CIERRE = (TX, TY - 0.6, 0.62)  # el candado, delante del cajón


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        gancho=suma(en_cable(0.5, 30), (0, -0.18, 0)),
        gancho2=suma(en_segundo(0.5, 85), (0, -0.18, 0)),
        placa=suma(fondo(30), CENTRO_PLACA),
        telefono1=(-TX, TY - 0.53, TZ + 0.44),
        telefono2=(TX, TY - 0.53, TZ + 0.44),
        cable=suma(en_cable(0.24, 30), (0, -RIZO, 0)),
        una=suma(en_cable(0.8, 30), (0, -RIZO, 0)),
        sustituye=(CIERRE[0] - 0.3, CIERRE[1], CIERRE[2] + 0.16),
        vuelve=suma(fondo_2(98), CENTRO_PLACA),
        cierra=suma(en_cable(0.36, 132), (0, -0.05, 0.08)),
        foco=suma(fondo(30), (0, -0.05, 0.02)),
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


# Piezas ----------------------------------------------------------------------------------------------


def hacer_disco(t):
    """Disco de marcar sin cifras: aro de latón, plato marfil con diez agujeros y tope. Devuelve lo que gira."""
    g = group("Marcador", t, (0, -0.475, 0.44), (deg(-9.5), 0, 0))
    cyl(g, (0, -0.005, 0), 0.345, 0.05, brass(), 0.014, FRONT, n=56)
    cyl(g, (0, -0.03, 0), 0.3, 0.02, TEJA_2, 0.006, FRONT, n=56)
    plato = group("Plato", g)
    cyl(plato, (0, -0.05, 0), 0.31, 0.03, MARFIL, 0.01, FRONT, n=56)
    for i in range(10):
        a = deg(-20 + i * 30)
        cyl(plato, (0.225 * cos(a), -0.067, 0.225 * sin(a)), 0.05, 0.012, ink, 0.003, FRONT, n=20)
    cyl(plato, (0, -0.07, 0), 0.115, 0.03, TEJA_3, 0.01, FRONT, n=36)
    box(plato, (0, -0.088, 0.055), (0.03, 0.012, 0.07), MARFIL, 0.004)
    box(g, (0.2, -0.08, -0.22), (0.11, 0.03, 0.035), brass(), 0.01, (0, deg(45), 0))
    return plato


def hacer_auricular(t, s):
    """Vástago, horquilla y auricular. Devuelve el grupo que sube y el que se ladea."""
    g = group("Horquilla", t, (0, 0, 1.13))
    cyl(g, (0, 0, -0.2), 0.075, 0.5, brass(), 0.012, n=28)
    box(g, (0, 0, 0.05), (0.56, 0.2, 0.07), TEJA_2, 0.025)
    for x in (-0.24, 0.24):
        box(g, (x, 0, 0.1), (0.05, 0.2, 0.12), brass(), 0.014)
    a = group("Auricular", g, (0, 0, 0.15))
    box(a, (0, 0, 0.04), (0.98, 0.13, 0.13), TEJA, 0.05)
    box(a, (0, -0.068, 0.045), (0.5, 0.012, 0.03), brass(), 0.004)
    for x in (-0.5, 0.5):
        cyl(a, (x, 0, 0.01), 0.17, 0.17, TEJA, 0.045, n=40, top=0.12)
        cyl(a, (x, 0, -0.085), 0.178, 0.035, brass(), 0.01, n=40)
        cyl(a, (x, 0, -0.105), 0.14, 0.02, ink, 0.005, n=36)
    graba(g, "location", lambda f: (0, 0, 1.13 + SUBE * ALTO[s](f)))
    graba(a, "rotation_euler", lambda f: (0, deg(-s * 15 * ALTO[s](f)), 0))
    return g


def hacer_cordon(t, s):
    """Cordón del auricular a la espalda del aparato, en eslabones que lo siguen."""
    def punto(u, f):
        k = ALTO[s](f)
        x, z = 0.5 * cos(deg(15 * k)), 0.5 * sin(deg(15 * k))
        a = (s * (x + 0.13), 0.03, 1.3 + SUBE * k + z)
        return cubica(a, suma(a, (s * 0.2, 0.05, -0.35)), (s * 0.78, 0.2, 0.3), (s * 0.5, 0.2, 0.2), u)
    eslabones(t, 6, punto, lambda par: line(par, [Z, (0, 0, -1)], 0.026, TEJA_2), 1.0)


def hacer_telefono(escena, s):
    """Pie, aparato en tronco de pirámide con su tejado, disco, piloto, boca de la clavija y auricular."""
    casa, casa_2 = (PETROLEO, PETROLEO_2) if s < 0 else (NOGAL, NOGAL_2)
    h = TZ - S
    p = group("Pie de la aplicación" if s < 0 else "Pie del directorio", escena, (s * TX, TY, S))
    box(p, (0, 0, 0.05), (1.24, 1.04, 0.1), casa_2, 0.03)
    box(p, (0, 0, h / 2), (1.14, 0.94, h - 0.08), casa, 0.045)
    box(p, (0, 0, h - 0.035), (1.24, 1.04, 0.07), casa_2, 0.025)
    box(p, (0, 0, h - 0.085), (1.19, 0.99, 0.025), brass(), 0.008)
    t = group("Teléfono", escena, (s * TX, TY, TZ))
    diag = 2 ** 0.5
    box(t, (0, 0, 0.06), (1.12, 0.98, 0.12), TEJA_2, 0.045)
    cyl(t, (0, 0, 0.5), 0.52 * diag, 0.8, TEJA, 0.06, (0, 0, pi / 4), n=4, top=0.39 * diag)
    box(t, (0, 0, 0.905), (1.06, 1.06, 0.035), brass(), 0.012)
    cyl(t, (0, 0, 1.01), 0.55 * diag, 0.19, casa, 0.03, (0, 0, pi / 4), n=4, top=0.26 * diag)
    cyl(t, (0, 0, 1.115), 0.13, 0.04, brass(), 0.012, n=32)
    plato = hacer_disco(t)
    graba(plato, "rotation_euler", lambda f: (0, deg(DISCO(f)), 0))
    luz = group("Piloto", t, (0, -0.45, 0.985))
    ball(luz, Z, (0.115, 0.1, 0.1), brass(), n=28)
    ball(luz, (0, -0.045, 0.02), (0.08, 0.075, 0.075), PETROLEO_2 if s < 0 else NOGAL_2, n=24)
    viva = group("Piloto encendido", luz)
    ball(viva, (0, -0.05, 0.022), (0.092, 0.085, 0.088), lit(mint, 1.9), n=28)
    ring(viva, (0, -0.03, 0.0), 0.15, 0.016, lit(mint, 1.4), rot=FRONT)
    visible(viva, (5 + (s > 0), 123 if s < 0 else 125))
    # Boca de la clavija, en el costado de dentro.
    x = -s * TOMA_X
    box(t, (x + s * 0.12, 0, TOMA_Z), (0.24, 0.42, 0.36), casa, 0.04)
    cyl(t, (x + s * 0.005, 0, TOMA_Z), 0.15, 0.05, brass(), 0.014, (0, pi / 2, 0), n=36)
    cyl(t, (x - s * 0.018, 0, TOMA_Z), 0.1, 0.02, ink, 0.004, (0, pi / 2, 0), n=28)
    hacer_auricular(t, s)
    hacer_cordon(t, s)
    graba(t, "rotation_euler", lambda f: (*(deg(v) for v in CABECEO[s](f)), 0))
    return p


def hacer_calendario(p):
    """Emblema de la aplicación: calendario de latón en el frente del pie, y la ranura de las placas."""
    g = group("Calendario", p, (0, -0.48, 0.4))
    box(g, Z, (0.62, 0.03, 0.46), brass(), 0.012)
    box(g, (0, -0.012, -0.035), (0.56, 0.03, 0.33), PETROLEO_2, 0.01)
    for i in range(1, 4):
        box(g, (-0.28 + i * 0.14, -0.026, -0.035), (0.02, 0.02, 0.33), brass(), 0.005)
    for i in range(1, 3):
        box(g, (0, -0.026, -0.2 + i * 0.11), (0.56, 0.02, 0.02), brass(), 0.005)
    box(g, (0.07, -0.03, -0.035), (0.1, 0.02, 0.075), MARFIL, 0.006)
    for x in (-0.17, 0.17):
        cyl(g, (x, -0.02, 0.24), 0.026, 0.1, brass(), 0.01, n=16)


def hacer_cajon(p):
    """El cajón del directorio, con su tirador y dos argollas para la cadena."""
    box(p, (0, -0.474, 0.4), (0.98, 0.02, 0.52), ink, 0.006)
    g = group("Cajón", p)
    box(g, (0, -0.5, 0.4), (0.94, 0.05, 0.48), NOGAL_3, 0.02)
    box(g, (0, -0.528, 0.4), (0.8, 0.012, 0.34), NOGAL, 0.004)
    box(g, (0, -0.26, 0.3), (0.86, 0.44, 0.2), NOGAL_2, 0.015)
    for i in range(3):  # fichas
        box(g, (0, -0.16 - i * 0.1, 0.42), (0.74, 0.02, 0.26), MARFIL if i % 2 else CREMA, 0.006)
    line(g, [(-0.14, -0.53, 0.44), (-0.12, -0.6, 0.41), (0.12, -0.6, 0.41), (0.14, -0.53, 0.44)], 0.022, brass())
    graba(g, "location", lambda f: (0, -CAJON(f), 0))
    for x in (-0.52, 0.52):
        cyl(p, (x, -0.49, 0.5), 0.05, 0.06, brass(), 0.014, FRONT, n=24)


CADENA = (47, 51)


def hacer_cadena(escena):
    """Cadenita que cruza el cajón y candado coral. Cuando vuelve la cuenta de consulta, cae entera al suelo."""
    ve = group("Cadena a la vista", escena)
    g = group("Cadena", ve, (TX, TY - 0.57, S + 0.03))
    n = CADENA[1] - CADENA[0] + 1
    modelo = None
    for i, inicio in enumerate(cadena(n, CADENA[0], 1)):
        # Medio eslabón a cada lado del centro: la cadena cuelga entre las dos argollas.
        t = (i + 0.5) / n
        x, z = -0.52 + 1.04 * t, 0.49 - 0.62 * t * (1 - t)
        caida = deg(0.62 * (1 - 2 * t) * 52)
        e = group("Eslabón a la vista", g)
        m = group("Eslabón", e, (x, -0.03, z), (0, caida, 0))
        if modelo is None:
            curva = [(0.115 * cos(a * pi / 12), 0, 0.058 * sin(a * pi / 12)) for a in range(24)]
            modelo = line(m, curva, 0.021, "#aab7c0", closed=True)
        else:
            link("Eslabón", modelo.data, m, Z, (deg(35 if i % 2 else 0), 0, 0))
        alto = pista((1, 0.35), (inicio, 0.35), (inicio + 1, 0.0), (64, 0.0))
        graba(m, "location", lambda f, x=x, z=z, alto=alto: (x, -0.03, z + (alto(f) if 46 < f < 64 else 0.0)))
        visible(e, (inicio, 98))
    c = group("Candado a la vista", g)
    k = group("Candado", c, (0, -0.07, 0.06))
    box(k, (0, 0, 0.13), (0.34, 0.13, 0.27), lit(coral, 0.35), 0.045)
    box(k, (0, -0.066, 0.13), (0.24, 0.012, 0.17), "#d8434b", 0.004)
    cyl(k, (0, -0.075, 0.155), 0.036, 0.016, ink, 0.004, FRONT, n=20)
    box(k, (0, -0.075, 0.105), (0.026, 0.016, 0.07), ink, 0.004)
    arco = group("Arco", k, (0, 0, 0.26))
    line(arco, [(-0.1, 0, -0.06)] + [(-0.1 * cos(a * pi / 8), 0, 0.07 + 0.1 * sin(a * pi / 8)) for a in range(9)]
         + [(0.1, 0, -0.06)], 0.027, rims)
    cae(k, 54, 59, (0, -0.07, 0.95), (0, -0.07, 0.06))
    limites(k, "scale", (1, 1, 1))
    for f in BORDES:
        key(k, f, "location", (0, -0.07, 0.95 if f < 54 else 0.06))
    clic = golpe(54, 59)
    graba(arco, "location", pista((1, (0, 0, 0.36)), (31, (0, 0, 0.36)), (clic, (0, 0, 0.36)),
                                  (clic + 1, (0, 0, 0.26)), (132, (0, 0, 0.26))))
    visible(c, (54, 98))
    # La cadena suelta: cae hacia delante y queda tumbada en el suelo.
    graba(g, "location", pista((1, (TX, TY - 0.57, S + 0.03)), (71, (TX, TY - 0.57, S + 0.03)),
                               (72, (TX, TY - 0.62, S + 0.12)), (74, (TX, TY - 1.12, S + 0.05)),
                               (98, (TX, TY - 1.12, S + 0.05)), (99, (TX, TY - 0.57, S + 0.03))))
    graba(g, "rotation_euler", pista((1, Z), (71, Z), (72, (deg(-12), 0, 0)), (74, (deg(-88), 0, 0)),
                                     (98, (deg(-88), 0, 0)), (99, Z)))
    visible(ve, (47, 98))


def eslabones(par, n, punto, molde, paso):
    """Cable flexible de `n` piezas iguales; `punto(t, f)` da la curva y `molde` crea una pieza de largo `paso`."""
    punto = lru_cache(maxsize=None)(punto)
    datos = None
    for i in range(n):
        if datos is None:
            g = molde(par)
            datos = g.data
        else:
            g = link("Vuelta", datos, par)

        def tramo(f, i=i):
            return tuple(q - p for p, q in zip(punto(i / n, f), punto((i + 1) / n, f)))

        graba(g, "location", lambda f, i=i: punto(i / n, f))
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(tramo(f)))
        graba(g, "scale", lambda f, tramo=tramo: (1, 1, max(0.05, hypot(*tramo(f)) / paso * 1.03)))


def vuelta_de_cable(par):
    """Una vuelta del rizo, hacia -z."""
    m = 16
    return line(par, [(RIZO * cos(2 * pi * i / m), RIZO * sin(2 * pi * i / m), -PASO * i / m) for i in range(m + 1)],
                HILO, CREMA)


def hacer_gancho(par, nombre):
    """Abrazadera de latón y gancho en jota; el fondo queda a GANCHO por debajo del centro del cable."""
    g = group(nombre, par)
    cyl(g, Z, 0.25, 0.26, brass(), 0.03, (0, pi / 2, 0), n=44)
    for x in (-0.11, 0.11):
        cyl(g, (x, 0, 0), 0.272, 0.05, brass(rims), 0.012, (0, pi / 2, 0), n=44)
    cyl(g, (0, 0, -0.25), 0.075, 0.07, brass(), 0.02, n=28)
    r = 0.105
    ring(g, (0, 0, r - GANCHO + 0.02), r, 0.038, brass(), a0=pi / 2, a1=2 * pi + 0.45, rot=FRONT)
    ball(g, (r * cos(0.45), 0, r - GANCHO + 0.02 + r * sin(0.45)), 0.05, brass(), n=20)
    return g


def hacer_placa(par, nombre, color, claro, emblema):
    """Placa colgante con el origen en la anilla: marco, remaches y emblema en relieve."""
    ve = group(nombre + " a la vista", par)
    g = group(nombre, ve)
    ring(g, Z, 0.085, 0.024, brass(), rot=FRONT)
    box(g, (0, 0, -0.13), (0.26, 0.075, 0.09), brass(), 0.022)
    box(g, (0, 0, -0.485), (0.92, 2 * CANTO, 2 * (BAJO - 0.485)), color, 0.04)
    box(g, (0, -0.045, -0.485), (0.8, 0.014, 0.59), claro, 0.006)
    box(g, (0, -0.05, -0.485), (0.75, 0.014, 0.54), color, 0.006)
    for x in (-0.41, 0.41):
        for z in (-0.18, -0.79):
            cyl(g, (x, -0.048, z), 0.024, 0.02, brass(), 0.006, FRONT, n=16)
    emblema(g)
    return ve, g


def lupa(g):
    """Emblema de la cuenta de consulta: una lupa de latón."""
    cyl(g, (-0.06, -0.06, -0.43), 0.155, 0.02, CELESTE, 0.004, FRONT, n=44)
    box(g, (-0.11, -0.073, -0.38), (0.1, 0.01, 0.024), PORCELANA, 0.004, (0, deg(-45), 0))
    ring(g, (-0.06, -0.07, -0.43), 0.165, 0.034, brass(), rot=FRONT)
    m = group("Mango", g, (0.06, -0.07, -0.55), (0, deg(45), 0))
    box(m, (0.115, 0, 0), (0.21, 0.055, 0.07), brass(), 0.022)


def ana(g):
    """Emblema de Ana: su cabeza castaña y su jersey rosa sobre un disco marfil."""
    cyl(g, (0, -0.06, -0.485), 0.255, 0.02, MARFIL, 0.006, FRONT, n=52)
    ring(g, (0, -0.066, -0.485), 0.255, 0.018, brass(), rot=FRONT)
    ball(g, (0, -0.07, -0.44), (0.125, 0.03, 0.145), CASTANA, n=28)
    ball(g, (0, -0.07, -0.665), (0.155, 0.045, 0.1), "#d67d97", n=28)
    ball(g, (0, -0.085, -0.455), (0.083, 0.04, 0.1), PIEL, n=28)
    ball(g, (0, -0.095, -0.37), (0.1, 0.038, 0.05), CASTANA, n=24)


def hacer_mastiles(escena):
    """Dos mástiles telescópicos detrás de los teléfonos: sostienen el segundo cable."""
    for s in (-1, 1):
        x, y, z = MASTIL
        ve = group("Mástil a la vista", escena)
        g = group("Mástil", ve, (s * x, y, S))
        alto = z - S
        cyl(g, (0, 0, alto / 2), 0.055, alto, brass(), 0.012, n=28)
        graba(g, "scale", lambda f: (1, 1, CRECE(f)))
        k = group("Remate", ve)
        ball(k, Z, 0.12, brass(), n=28)
        cyl(k, (0, 0, -0.13), 0.085, 0.06, CREMA, 0.015, n=28)
        graba(k, "location", lambda f, s=s: punta_mastil(s, f))
        visible(ve, (79, 98))


def hacer_clavijas(escena):
    """Clavijas de los extremos del cable. Van con el aparato hasta que saltan."""
    for s in (-1, 1):
        g = group("Clavija", escena)
        cyl(g, (s * 0.075, 0, 0), 0.115, 0.17, CREMA, 0.03, (0, s * pi / 2, 0), n=32, top=0.135)
        cyl(g, (s * 0.165, 0, 0), 0.14, 0.03, brass(), 0.01, (0, pi / 2, 0), n=32)
        for y in (-0.05, 0.05):
            cyl(g, (s * 0.235, y, 0), 0.026, 0.13, brass(), 0.008, (0, pi / 2, 0), n=16)
        t = (s + 1) / 2

        def rumbo(f, s=s, t=t):
            a, b = CABECEO[s](f)
            k, u = caido(t, f) if f > SUELTA[0] else (0, 0)
            fin = deg(-s * 20)
            return (0, 0, fin) if u == 1 else (deg(a) * (1 - k), deg(b * (1 - k) + s * 360 * u), fin * k)
        graba(g, "location", lambda f, t=t: en_cable(t, f))
        graba(g, "rotation_euler", rumbo)


def marcas_de_golpe(par, sitio, *tramos):
    """Rayitas claras alrededor de un golpe."""
    g = group("Golpe", par, sitio)
    for a in (25, 60, 120, 155, 205, 335):
        c, d = cos(deg(a)), sin(deg(a))
        box(g, (0.42 * c, 0, 0.42 * d), (0.17, 0.03, 0.045), lit(amber, 0.9), 0.012, (0, -deg(a), 0))
    visible(g, *tramos)


def hacer_planta(escena):
    """Planta al fondo. Devuelve la mata, que se mece con los golpes."""
    m = group("Planta", escena, (-0.85, 2.05, S))
    cyl(m, (0, 0, 0.17), 0.17, 0.34, CREMA, 0.03, top=0.23)
    ring(m, (0, 0, 0.32), 0.225, 0.024, brass())
    mata = group("Mata", m, (0, 0, 0.33))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.0), (80, 20, 0.85), (150, 14, 0.9), (225, 17, 0.72),
                                            (290, 22, 0.8))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.21), HOJA if i % 2 else HOJA_2, n=16)
    return mata


def hacer_taburete(escena):
    """Taburete con una taza y una libreta de renglones, delante."""
    g = group("Taburete", escena, (-1.05, -2.05, S))
    cyl(g, (0, 0, 0.36), 0.34, 0.06, NOGAL_3, 0.02, n=52)
    for a in (90, 210, 330):
        cyl(g, (0.22 * cos(deg(a)), 0.22 * sin(deg(a)), 0.17), 0.03, 0.34, NOGAL, 0.008, n=16)
    box(g, (-0.1, -0.06, 0.4), (0.26, 0.3, 0.025), MARFIL, 0.008, (0, 0, deg(12)))
    for i in range(3):
        box(g, (-0.1 + i * 0.012, 0.0 - i * 0.06, 0.415), (0.17, 0.018, 0.006), AGUA_3, 0.002, (0, 0, deg(12)))
    t = group("Taza", g, (0.15, 0.05, 0.39))
    cyl(t, (0, 0, 0.085), 0.07, 0.17, PETROLEO, 0.02, n=32, top=0.088)
    cyl(t, (0, 0, 0.167), 0.073, 0.012, "#5a3524", 0.004, n=28)
    ring(t, (0.1, 0, 0.085), 0.05, 0.016, PETROLEO, rot=FRONT)
    return t


# Montaje ---------------------------------------------------------------------------------------------


def anima_placa(par, nombre, color, claro, emblema, papel, *tramos):
    ve, g = hacer_placa(par, nombre, color, claro, emblema)
    graba(g, "location", lambda f: papel(f)[0])
    graba(g, "rotation_euler", lambda f: (deg(papel(f)[1][0]), deg(papel(f)[1][1]), 0))
    graba(g, "scale", lambda f: (papel(f)[2],) * 3)
    visible(ve, *tramos)


def anima_pulso(escena):
    """Cuenta clara que abraza el cable, con dos estelas."""
    a, b = PULSO
    for i, r in enumerate((0.3, 0.26, 0.23)):
        ve = group("Pulso a la vista", escena)
        g = group("Pulso", ve)
        ball(g, Z, r, lit("#fff3c9", 1.5 - i * 0.4), n=32)
        graba(g, "location", lambda f, i=i: en_cable(0.04 + 0.92 * corta((f - i * 0.6 - a) / (b - a)), f))
        visible(ve, (a + (i > 0), b - 1 + (i > 0)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, AGUA, 0.004, n=112)
    for r in (2.3, 1.62):
        ring(escena, (0, 0, S), r, 0.012, AGUA_2)
    w, d, h = TARIMA
    box(escena, (0, BORDE + d / 2, S + h / 2), (w, d, h), AGUA_2, 0.025)
    box(escena, (0, BORDE + d / 2, S + h), (w - 0.2, d - 0.2, 0.008), AGUA_3, 0.003)
    hacer_calendario(hacer_telefono(escena, -1))
    hacer_cajon(hacer_telefono(escena, 1))
    hacer_cadena(escena)
    eslabones(escena, VUELTAS, en_cable, vuelta_de_cable, PASO)
    hacer_clavijas(escena)
    g = hacer_gancho(escena, "Gancho")
    graba(g, "location", lambda f: en_cable(0.5, f))
    graba(g, "rotation_euler", lambda f: (giro_gancho(f), 0, 0))
    hacer_mastiles(escena)
    segundo = group("Segundo cable", escena)
    eslabones(segundo, VUELTAS_2, en_segundo, vuelta_de_cable, PASO)
    g = hacer_gancho(segundo, "Segundo gancho")
    graba(g, "location", lambda f: en_segundo(0.5, f))
    visible(segundo, (80, 98))
    anima_placa(escena, "Placa violeta", VIOLETA, VIOLETA_2, lupa, violeta, (12, 132))
    anima_placa(escena, "Placa rosa", ROSA, ROSA_2, ana, rosa, (34, 98))
    anima_pulso(escena)
    marcas_de_golpe(escena, suma(fondo(1), (0, -0.12, 0.53)), (38, 39), (71, 72))
    # Reacciones de alrededor: la planta y la taza notan los golpes.
    mata, taza = hacer_planta(escena), hacer_taburete(escena)
    for tramo in ((38, 44), (71, 76), (105, 109), (113, 120)):
        sacude(mata, *tramo, (4, 6, 0))
    limites(mata, "rotation_euler", Z)
    for tramo in ((57, 61), (105, 109), (116, 120)):
        sacude(taza, *tramo, (0, 7, 0))
    limites(taza, "rotation_euler", Z)
    return dict(ACCIONES)
