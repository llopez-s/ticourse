"""Las tres estaciones: primero quién eres, después a qué red vas y por último qué dirección te dan.

Tres arcos blancos en fila sobre una pasarela, entre dos andenes menta pálido. Cada arco lleva encima un medallón con su
emblema: una credencial, un cruce de dos cintas (la red) y una etiqueta con cuentas (la dirección). Por la vía rueda un
carrito con un portátil del Consorcio. Del tercer arco cuelga, en un brazo de latón, la etiqueta que se entrega. Detrás,
un técnico lo sigue todo con la mirada; hay un banco, una planta y una maleta.

- `recorre`: el carrito cruza los arcos uno a uno. En cada uno se enciende el medallón, que salta, y la luz del arco. Al
  pasar el tercero, la etiqueta cae y queda colgada del asa; la pantalla pasa de coral (sin red) a menta.
- `revisa`: con el carrito parado antes del primer arco, sin etiqueta y en coral, una lupa enorme baja al primer arco y
  se enciende un aro ámbar; va al tercero, donde no se enciende nada, y vuelve al primero.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  recorre  1 el carrito toma impulso y cruza el arco 1; medallón y luz en 5                       reposo 10-11
          12 cruza el arco 2; medallón y luz en 16                                                reposo 21-22
          23 cruza el arco 3 (26); la etiqueta cae y se cuelga (29); pantalla menta (30)          reposo 33-36
  revisa  37 la lupa toma impulso y baja al arco 1; aro ámbar en 44                               reposo 47-48
          49 va en arco al 3 y lo mira; no se enciende nada                                       reposo 59-60
          61 vuelve al 1 y el aro ámbar da un latido                                              reposo 69-72

La escena está girada `ESC` grados: la vía viene del fondo, a la izquierda, hacia quien mira, a la derecha. Los
medallones, la lupa, la etiqueta y la pantalla miran a la cámara.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.1, -10, 18)
ACCIONES = dict(recorre=[1, 36], revisa=[37, 72])
# El carrito atrás, los medallones en lo alto de su salto, la lupa en lo más alto y sus dos viajes a medio camino.
EXTREMOS = [3, 8, 18, 28, 39, 53, 65]
# La etiqueta, ya colgada del carrito; la lupa, ya en el primer arco; el aro ámbar, ya encendido.
LATE_ANCHORS = {"recorre": 33, "lupa": 47, "revisa": 47}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "arco1": (-1.0427, 0.9268, 2.7),  # el medallón de la credencial (siempre)
    "arco2": (0.0887, -0.2045, 2.7),  # el medallón del cruce de cintas (siempre)
    "arco3": (1.2201, -1.3359, 2.7),  # el medallón de la etiqueta (siempre)
    "carrito": (-1.7253, 1.8102, 1.03),  # la pantalla, antes del primer arco (1 y 37-72)
    "lupa": (-1.199, 0.0405, 2.07),  # el centro de la lente, en el primer arco (47-48 y 69-72)
    "recorre": (1.3968, -1.5127, 1.092),  # la etiqueta, colgada del asa del carrito (33-36)
    "revisa": (-1.0427, 0.9268, 3.2),  # lo alto del aro ámbar del primer arco (47-72)
    "foco": (0.1061, -0.1061, 1.45),  # bajo el arco de en medio
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["revisa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -45  # giro de la escena en el mundo; la cámara queda 35 grados a su derecha
VISTA = CAMERA[2] - ESC

BLANCO, BLANCO_2 = "#f6faf7", "#dcebe6"
MENTA_P, MENTA_2, MENTA_3 = "#c4ebdd", "#94d3bf", "#5fa892"
APAGADO, LUZ = "#a9c4bc", "#fff3d6"
MARFIL, TINTA = "#f6ecd2", "#8fb3c9"
CUERO, CUERO_2, TIERRA = "#a8683f", "#7d4a2b", "#6b4630"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Vía a lo largo de x. Arcos: sitio, alto de la pasarela, arranque de la curva y radio medio.
PISO = 0.45
ARCOS = (-1.45, 0.15, 1.75)
ARRANQUE, RADIO, GRUESO, FONDO = 1.35, 0.735, 0.23, 0.3
MEDALLA = 2.7  # altura del centro de los medallones
SALTO = 0.28
# Paradas del carrito y piezas medidas desde su centro.
PARADAS = (-2.5, -0.9, 0.65, 2.45)
RODADA, RUEDA = PISO + 0.012, 0.1
ASA = (-0.45, 0.9)
CRUCES = (5, 16, 26)  # pose en que el carrito pasa bajo cada arco
CAE = (26, 31)
TOCA = golpe(*CAE)
COLGADA = 2.03  # altura de la etiqueta en el brazo
# Lupa: distancia al plano del arco hacia la cámara, altura al mirar y radio de la lente.
CERCA, MIRA, LENTE = 1.0, 2.07, 0.56
TECNICO, ESC_T, RUMBO_T = (1.72, 1.42, S + 0.2), 0.95, 8
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def temblor(*sacudidas):
    """Grados de varias sacudidas [(inicio, fin, grados)] que no se pisan; cero entre ellas."""
    valores = {f: v for tramo in sacudidas for f, v in valores_sacude(*tramo)}
    return lambda f: valores.get(f, 0.0)


def hacia_camara(x, y, d):
    """El punto (x, y) de la escena, `d` más cerca de la cámara."""
    return x + d * sin(deg(VISTA)), y - d * cos(deg(VISTA))


FASES = dict(previo=0.04, pasa=0.03)
TRAMOS = [curva(a, b, x0, x1, **FASES) for (a, b), x0, x1 in zip(((1, 9), (12, 20), (23, 29)), PARADAS, PARADAS[1:])]


def carro(f):
    """Dónde está el carrito en la vía."""
    if f > ACCIONES["recorre"][1]:
        return PARADAS[0]
    return TRAMOS[0 if f < 12 else 1 if f < 23 else 2](f)


SALTOS = [dict(valores_lanza(f0, f0 + 5, Z, Z, SALTO)) for f0 in CRUCES]


def salta(i, f):
    return SALTOS[i][f][2] if f in SALTOS[i] else 0.0


CAIDA = dict(valores_cae(*CAE, COLGADA, RODADA + ASA[1])[0])


def etiqueta_en(f):
    """La etiqueta: en su brazo, cayendo o colgada del asa, un poco por delante de ella."""
    if f > ACCIONES["recorre"][1]:
        f = 1
    alto = COLGADA if f < CAE[0] else CAIDA.get(f, RODADA + ASA[1])
    x = PARADAS[3] if f < TOCA else carro(f)
    return (*hacia_camara(x + ASA[0], 0.0, 0.07), alto)


# La lupa, por el arco que mira (x) y su altura.
IDA, VUELTA = (49, 57), (61, 68)
lupa_x = (curva(37, 45, -0.5, ARCOS[0], previo=0.1, pasa=0.05),
          curva(*IDA, ARCOS[0], ARCOS[2], previo=0.04, pasa=0.03),
          curva(*VUELTA, ARCOS[2], ARCOS[0], previo=0.04, pasa=0.03))
lupa_z = curva(37, 45, 2.88, MIRA, previo=0.06, pasa=0.07)


def lupa_en(f):
    if f < IDA[0]:
        x, z = lupa_x[0](f), lupa_z(f)
    else:
        (a, b), x, alto = (IDA, lupa_x[1](f), 0.55) if f < VUELTA[0] else (VUELTA, lupa_x[2](f), 0.35)
        z = MIRA + alto * sin(pi * min(1, max(0, (f - a) / (b - a))))
    return (*hacia_camara(x, 0.0, CERCA), z)


ladea = pista((37, 14.0), (39, 20.0), (44, -6.0), (46, 4.0), (47, 0.0), (49, 0.0), (52, 16.0), (56, -8.0), (58, 7.0),
              (59, 0.0), (61, 0.0), (64, -14.0), (67, 6.0), (69, 0.0))
latido = pista((44, 1.35), (46, 0.95), (47, 1.0), (65, 1.0), (67, 1.16), (69, 1.0))

# El técnico: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda, la derecha de la pantalla).
cabeza_t = pista((1, (4, 0, -50)), (3, (4, 0, -54)), (9, (10, 0, -36)), (12, (10, 0, -36)), (19, (12, 0, -20)),
                 (23, (12, 0, -20)), (29, (16, 0, 14)), (31, (0, 8, 22)), (36, (0, 8, 22)), (37, (-8, 0, -30)),
                 (39, (-14, 0, -30)), (45, (4, 0, -50)), (49, (4, 0, -50)), (57, (-4, 0, 6)), (61, (-4, 0, 6)),
                 (68, (4, 0, -50)), (72, (4, 0, -50)))
BAJA = {s: (s * 0.3, -0.12, 0.46) for s in (-1, 1)}
MANOS = {
    -1: pista((1, BAJA[-1]), (36, BAJA[-1]), (37, BAJA[-1]), (49, BAJA[-1]), (53, (-0.2, -0.36, 0.7)),
              (61, (-0.2, -0.36, 0.7)), (65, BAJA[-1])),
    1: pista((1, BAJA[1]), (26, BAJA[1]), (30, (0.44, -0.24, 1.2)), (32, (0.44, -0.24, 1.13)),
             (36, (0.44, -0.24, 1.13)), (37, BAJA[1]), (61, BAJA[1]), (66, (0.5, -0.28, 1.02)),
             (68, (0.5, -0.28, 0.96))),
}


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(a - b for a, b in zip(MANOS[lado](f), hombro))
    falta = max(1, 0.8 * BRAZO / hypot(*d))
    x, y, z = (v * falta for v in d)
    largo = hypot(x, y, z)
    return (asin(y / largo), atan2(-x, -z), 0), (1, 1, largo / BRAZO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    medallas = {f"arco{i + 1}": (*hacia_camara(x, 0.0, 0.1), MEDALLA) for i, x in enumerate(ARCOS)}
    x, y, z = etiqueta_en(ACCIONES["recorre"][1])
    escena = dict(
        **medallas,
        carrito=(PARADAS[0], 0.06, 1.03),
        lupa=lupa_en(FIN),
        recorre=(*hacia_camara(x, y, 0.03), z - 0.27),
        revisa=(*hacia_camara(ARCOS[0], 0.0, 0.1), MEDALLA + 0.5),
        foco=(ARCOS[1], 0.0, 1.45),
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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------
# Las que miran a la cámara se dibujan de cara a -y.


def escudo(par, pos, escala, color=co):
    e = group("Escudo", par, pos, Z, escala)
    box(e, (0, 0, 0.12), (0.5, 0.1, 0.3), color, 0.04)
    box(e, (0, 0, -0.03), (0.354, 0.098, 0.354), color, 0.03, (0, deg(45), 0))
    return e


def credencial(par):
    """Tarjeta marfil con escudo, retrato y dos renglones."""
    box(par, Z, (0.6, 0.05, 0.42), MARFIL, 0.03)
    box(par, (0, -0.005, 0.18), (0.6, 0.05, 0.06), brass(), 0.012)
    escudo(par, (0.16, -0.03, 0.02), 0.3)
    box(par, (-0.15, -0.025, -0.02), (0.22, 0.02, 0.26), CELESTE, 0.02)
    ball(par, (-0.15, -0.04, 0.03), (0.052, 0.02, 0.058), CARA, n=16)
    ball(par, (-0.15, -0.036, -0.1), (0.088, 0.02, 0.06), CARA, n=16)
    for z, w in ((-0.09, 0.2), (-0.145, 0.14)):
        box(par, (0.16, -0.03, z), (w, 0.014, 0.028), TINTA, 0.005)


def cruce(par):
    """Dos cintas que se cruzan, una por encima de la otra, con un nudo de latón en cada punta."""
    for i, (color, giro) in enumerate(((amber, 45), (co, -45))):
        c = group("Cinta", par, (0, -0.045 * i, 0), (0, deg(giro), 0))
        box(c, Z, (0.7, 0.045, 0.15), color, 0.016)
        box(c, (0, -0.02, 0), (0.62, 0.02, 0.022), PORCELANA, 0.006)
        for x in (-0.33, 0.33):
            ball(c, (x, -0.012, 0), 0.05, brass(), n=16)


def etiqueta(par):
    """Etiqueta ámbar con ojal y seis cuentas en dos filas; el origen, en lo alto del cordel."""
    box(par, (0, 0, -0.29), (0.34, 0.045, 0.4), amber, 0.03)
    box(par, (0, 0, -0.1), (0.2, 0.043, 0.09), amber, 0.03)
    ring(par, (0, -0.024, -0.12), 0.036, 0.013, brass(), rot=FRONT)
    line(par, [(0, 0, 0), (-0.03, -0.01, -0.05), (0, -0.02, -0.11), (0.03, -0.01, -0.05), (0, 0, 0)], 0.009, ink,
         "Cordel")
    for z in (-0.24, -0.36):
        for x in (-0.095, 0, 0.095):
            ball(par, (x, -0.03, z), (0.036, 0.02, 0.036), MARFIL if z > -0.3 else CARA, n=14)


def hacer_suelo(escena):
    """Pasarela con vía, dos andenes con su bordillo y sus baldosas."""
    box(escena, (0, 0, (S + PISO) / 2), (5.76, 1.9, PISO - S), BLANCO_2, 0.03)
    for y in (-0.2, 0.2):
        box(escena, (0, y, PISO), (5.7, 0.045, 0.024), brass(), 0.006)
    for i in range(15):
        box(escena, (-2.66 + i * 0.38, 0, PISO + 0.002), (0.1, 0.62, 0.012), MENTA_2, 0.004)
    for s, alto in ((-1, 0.1), (1, 0.2)):
        box(escena, (0, s * 1.43, S + alto / 2), (4.3, 0.9, alto), MENTA_P, 0.035)
        box(escena, (0, s * 1.05, S + alto + 0.002), (4.24, 0.07, 0.016), BLANCO, 0.006)
        box(escena, (0, s * 1.86, S + alto + 0.002), (4.2, 0.02, 0.014), brass(), 0.004)
        for i in range(5):
            box(escena, (-1.44 + i * 0.72, s * 1.46, S + alto + 0.001), (0.014, 0.74, 0.008), MENTA_2, 0.002)


def hacer_arco(escena, i, vista):
    """Arco de nueve dovelas con basas, capiteles y clave de latón. Devuelve el medallón y las luces."""
    x = ARCOS[i]
    a = group("Arco", escena, (x, 0, 0))
    for s in (-1, 1):
        box(a, (0, s * RADIO, (PISO + ARRANQUE) / 2), (FONDO, GRUESO, ARRANQUE - PISO), BLANCO, 0.03)
        box(a, (0, s * RADIO, PISO + 0.06), (FONDO + 0.08, GRUESO + 0.08, 0.12), MENTA_2, 0.025)
        box(a, (0, s * RADIO, ARRANQUE - 0.02), (FONDO + 0.05, GRUESO + 0.05, 0.05), brass(), 0.014)
    for k in range(9):
        t = (k + 0.5) * 20
        clave = k == 4
        box(a, (0, -RADIO * cos(deg(t)), ARRANQUE + RADIO * sin(deg(t))),
            (FONDO + (0.05 if clave else 0), 0.262, GRUESO + (0.05 if clave else 0)),
            brass() if clave else BLANCO if k % 2 else BLANCO_2, 0.022, (deg(90 - t), 0, 0), "Dovela")
    luces = {}
    for nombre, color in (("menta", mint), ("ámbar", amber))[:2 if i == 0 else 1]:
        g = group("Luz " + nombre, a)
        ring(g, (0.13, 0, ARRANQUE), RADIO - GRUESO / 2 - 0.02, 0.026, lit(color, 1.7), a0=0, a1=pi,
             rot=(pi / 2, 0, pi / 2))
        for s in (-1, 1):
            cyl(g, (0.13, s * (RADIO - GRUESO / 2 - 0.02), ARRANQUE - 0.25), 0.026, 0.5, lit(color, 1.7), 0.006, n=12)
        luces[nombre] = g
    # Medallón: el vástago se hunde en la clave y asoma al saltar.
    m = group("Medallón", a, (0, 0, MEDALLA), (0, 0, deg(vista)))
    cyl(m, (0, 0, -0.56), 0.04, 0.36, brass(rims), 0.008, n=16)
    cyl(m, (0, 0.03, 0), 0.43, 0.07, APAGADO, 0.02, FRONT, n=56)
    ring(m, (0, 0.02, 0), 0.44, 0.035, BLANCO, rot=FRONT)
    encendido = group("Medallón encendido", m)
    cyl(encendido, (0, 0.022, 0), 0.41, 0.07, lit(LUZ, 0.75), 0.02, FRONT, n=56)
    ring(encendido, (0, 0.0, 0), 0.44, 0.045, lit(mint, 1.6), rot=FRONT)
    emblema = group("Emblema", m, (0, -0.06, 0), Z, 1.08)
    if i == 0:
        credencial(emblema)
    elif i == 1:
        cruce(emblema)
    else:
        etiqueta(group("Etiqueta del emblema", emblema, (0.07, 0, 0.28), (0, deg(16), 0), 1.12))
    return m, encendido, luces


def hacer_carrito(escena, vista):
    """Carrito con asa, cuatro ruedas y el portátil. Devuelve el carrito, las ruedas, la tapa y las pantallas."""
    c = group("Carrito", escena, (PARADAS[0], 0, RODADA))
    box(c, (0, 0, 0.3), (0.95, 0.5, 0.055), BLANCO, 0.02)
    box(c, (0, 0, 0.255), (0.88, 0.44, 0.05), CARA, 0.014)
    box(c, (0.02, -0.255, 0.27), (0.6, 0.03, 0.15), NIEBLA, 0.014)
    escudo(c, (0.02, -0.268, 0.262), 0.21)
    ruedas = []
    for x in (-0.33, 0.33):
        for y in (-0.2, 0.2):
            box(c, (x, y, 0.18), (0.05, 0.07, 0.12), brass(rims), 0.01)
            r = group("Rueda", c, (x, y * 1.18, RUEDA))
            cyl(r, Z, RUEDA, 0.05, ink, 0.012, FRONT, n=28)
            box(r, (0, -0.02 if y < 0 else 0.02, 0), (0.15, 0.022, 0.03), brass(), 0.006)
            ruedas.append(r)
    line(c, [(ASA[0], -0.2, 0.31), (ASA[0], -0.2, ASA[1] - 0.04), (ASA[0], -0.16, ASA[1]), (ASA[0], 0.16, ASA[1]),
             (ASA[0], 0.2, ASA[1] - 0.04), (ASA[0], 0.2, 0.31)], 0.022, brass(), "Asa")
    cyl(c, (ASA[0], 0, ASA[1]), 0.034, 0.2, CUERO, 0.01, FRONT, n=16)
    p = group("Portátil", c, (0.0, 0.0, 0.33), (0, 0, deg(vista)))
    box(p, (0, 0, 0.018), (0.58, 0.38, 0.034), PORCELANA, 0.014)
    box(p, (0, 0.04, 0.037), (0.48, 0.19, 0.008), CARA, 0.003)
    box(p, (0, -0.12, 0.037), (0.16, 0.08, 0.006), NIEBLA, 0.003)
    tapa = group("Tapa", p, (0, 0.18, 0.034), (deg(-14), 0, 0))
    box(tapa, (0, 0.012, 0.21), (0.6, 0.026, 0.42), co, 0.012)
    box(tapa, (0, -0.004, 0.21), (0.57, 0.02, 0.39), PORCELANA, 0.01)
    escudo(tapa, (0, 0.024, 0.2), 0.3)
    pantallas = []
    for color in (coral, mint):
        g = group("Pantalla", tapa, (0, -0.016, 0.215))
        box(g, Z, (0.51, 0.012, 0.32), lit(color, 1.15), 0.008)
        for z, w in ((0.07, 0.3), (0.0, 0.36), (-0.07, 0.22)):
            box(g, (-(0.36 - w) / 2, -0.008, z), (w, 0.008, 0.032), PORCELANA, 0.003)
        pantallas.append(g)
    return c, ruedas, tapa, pantallas


def hacer_lupa(escena, vista):
    """Lupa enorme sin cristal: aro de latón con forro oscuro, dos brillos y mango con virolas."""
    ve = group("Lupa a la vista", escena)
    g = group("Lupa", ve, lupa_en(37), (0, 0, deg(vista)))
    ring(g, Z, LENTE, 0.055, brass(), rot=FRONT)
    ring(g, (0, -0.015, 0), LENTE - 0.045, 0.02, CARA, rot=FRONT)
    for r, a0, a1 in ((LENTE - 0.11, 1.9, 2.7), (LENTE - 0.17, 2.1, 2.5)):
        ring(g, Z, r, 0.014, lit(PORCELANA, 0.8), a0=a0, a1=a1, rot=FRONT)
    m = group("Mango", g, Z, (0, deg(-16), 0))
    cyl(m, (0, 0, -LENTE - 0.1), 0.048, 0.16, brass(rims), 0.012, n=24)
    cyl(m, (0, 0, -LENTE - 0.43), 0.07, 0.52, CUERO_2, 0.03, n=28, top=0.058)
    for z in (0.19, 0.67):
        cyl(m, (0, 0, -LENTE - z), 0.076, 0.05, brass(), 0.012, n=28)
    return ve, g


def hacer_tecnico(escena):
    """El técnico: chaleco cian sobre camisa clara, pelo corto oscuro. Devuelve los brazos y la cabeza."""
    piel = "#be7556"
    c = group("Técnico", escena, TECNICO, (0, 0, deg(RUMBO_T)), ESC_T)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.215, 0.46, PORCELANA, 0.08, top=0.175)
    cyl(c, (0, 0.012, 0.67), 0.232, 0.4, co, 0.05, top=0.196)
    box(c, (0, -0.2, 0.69), (0.075, 0.05, 0.36), PORCELANA, 0.012, (deg(-6), 0, 0))
    brazos = {}
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, PORCELANA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, PORCELANA, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.06, 0.21), (0.21, 0.17, 0.2), "#332435")
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    return brazos, n


def hacer_contexto(escena):
    """Banco y planta en el andén del fondo; maleta en el de delante. Devuelve la mata y la maleta."""
    b = group("Banco", escena, (0.1, 1.5, S + 0.2))
    for y in (-0.1, 0.0, 0.1):
        box(b, (0, y, 0.27), (0.8, 0.08, 0.035), CUERO, 0.01)
    for z in (0.42, 0.53):
        box(b, (0, 0.16, z), (0.8, 0.03, 0.08), CUERO, 0.01)
    for x in (-0.32, 0.32):
        box(b, (x, 0.02, 0.125), (0.05, 0.28, 0.25), MENTA_3, 0.012)
        box(b, (x, 0.18, 0.36), (0.045, 0.03, 0.44), MENTA_3, 0.01)
    m = group("Planta", escena, (-1.72, 1.45, S + 0.2))
    cyl(m, (0, 0, 0.16), 0.13, 0.32, BLANCO, 0.025, top=0.19)
    ring(m, (0, 0, 0.27), 0.18, 0.014, brass())
    cyl(m, (0, 0, 0.312), 0.165, 0.02, TIERRA, 0.004)
    mata = group("Mata", m, (0, 0, 0.32))
    for i, (giro, incl, alto) in enumerate(((10, 10, 0.72), (80, 28, 0.56), (160, 22, 0.64), (235, 28, 0.5),
                                            (305, 24, 0.6))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=8)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    v = group("Maleta", escena, (-1.25, -1.5, S + 0.1), (0, 0, deg(VISTA - 14)))
    box(v, (0, 0, 0.23), (0.52, 0.2, 0.38), CUERO, 0.05)
    for x in (-0.15, 0.15):
        box(v, (x, 0, 0.23), (0.045, 0.212, 0.392), CUERO_2, 0.012)
        box(v, (x, -0.108, 0.3), (0.06, 0.02, 0.05), brass(), 0.008)
    line(v, [(-0.09, 0, 0.41), (-0.08, 0, 0.49), (0.08, 0, 0.49), (0.09, 0, 0.41)], 0.017, CUERO_2, "Asa de la maleta")
    return mata, v


# Montaje ---------------------------------------------------------------------------------------------


def anima_arcos(escena, vista):
    fin = ACCIONES["recorre"][1]
    for i in range(3):
        medalla, encendido, luces = hacer_arco(escena, i, vista)
        f0 = CRUCES[i]
        graba(medalla, "location", lambda f, i=i: (0, 0, MEDALLA + salta(i, f)))
        mece = temblor((f0, f0 + 5, 9.0))
        graba(medalla, "rotation_euler", lambda f, m=mece: (0, deg(m(f)), deg(vista)))
        visible(encendido, (f0, fin))
        visible(luces["menta"], (f0, fin))
        if i == 0:
            aro = group("Aro ámbar", medalla)
            ring(aro, (0, -0.03, 0), 0.47, 0.055, lit(amber, 1.8), rot=FRONT)
            graba(aro, "scale", lambda f: (latido(f),) * 3 if f >= 44 else (HIDE,) * 3)
            visible(luces["ámbar"], (44, FIN))


def anima_carrito(escena, vista):
    carrito, ruedas, tapa, (sin_red, con_red) = hacer_carrito(escena, vista)
    graba(carrito, "location", lambda f: (carro(f), 0, RODADA))
    for r in ruedas:
        graba(r, "rotation_euler", lambda f: (0, (carro(f) - PARADAS[0]) / RUEDA, 0))
    # La tapa cabecea con cada arranque y cada parada, y al colgarse la etiqueta.
    bate = temblor((4, 10, 5.0), (15, 21, 5.0), (TOCA, 33, 6.0), (42, 47, 5.0))
    graba(tapa, "rotation_euler", lambda f: (deg(-14 + bate(f)), 0, 0))
    visible(sin_red, (1, TOCA), (ACCIONES["revisa"][0], FIN))
    visible(con_red, (TOCA + 1, ACCIONES["recorre"][1]))
    # Brazo del tercer arco y la etiqueta que se entrega.
    x, y = hacia_camara(PARADAS[3] + ASA[0], 0.0, 0.07)
    line(escena, [(ARCOS[2] + 0.1, 0, COLGADA + 0.06), (x, 0, COLGADA + 0.06), (x, y, COLGADA + 0.05), (x, y, COLGADA)],
         0.02, brass(), "Brazo de la etiqueta")
    e = group("Etiqueta", escena, etiqueta_en(1), (0, 0, deg(vista)))
    etiqueta(e)
    graba(e, "location", etiqueta_en)
    pendula = temblor((TOCA, 33, 24.0), (54, 59, 14.0))
    graba(e, "rotation_euler", lambda f: (0, deg(pendula(f)), deg(vista)))


def build(parent, cfg):
    base(parent, 3.1, accent=mint)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    vista = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(escena)
    anima_arcos(escena, vista)
    anima_carrito(escena, vista)

    ve, lupa = hacer_lupa(escena, vista)
    visible(ve, tuple(ACCIONES["revisa"]))
    graba(lupa, "location", lambda f: lupa_en(max(f, ACCIONES["revisa"][0])))
    graba(lupa, "rotation_euler", lambda f: (0, deg(ladea(f)), deg(vista)))

    brazos, cabeza = hacer_tecnico(escena)
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in cabeza_t(f)))
    for s, b in brazos.items():
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])

    # El aire del carrito y de la lupa mueve la planta; la maleta se balancea al arrancar.
    mata, maleta = hacer_contexto(escena)
    aire = temblor((5, 10, 5.0), (26, 33, 9.0), (52, 58, 8.0), (62, 68, 6.0))
    graba(mata, "rotation_euler", lambda f: (deg(0.6 * aire(f)), deg(aire(f)), 0))
    vaiven = temblor((3, 9, 4.0), (40, 46, 4.0))
    graba(maleta, "rotation_euler", lambda f: (0, deg(vaiven(f)), deg(VISTA - 14)))
    return dict(ACCIONES)
