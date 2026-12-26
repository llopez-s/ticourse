"""El ajuste de cifrar: una palanca que a media altura se cae sola y que, arriba, se queda fija.

Un panel enorme amarillo crema con bisel verde militar. De un eje de latón sale una palanca gigante. Debajo la sostiene
un muelle flojo; arriba la espera un tope y, a su derecha, un pasador de acero con su candadito de latón. Encima del
panel, un candado cian grande, abierto o cerrado según la palanca. A la derecha, el `probador` (chaleco cian, camisa
clara). A la izquierda, una caja de herramientas con su aceitera; detrás, una planta. No hay letras ni cifras.

- `titubea`: la palanca tiembla a media altura, el muelle cede y cae; el candado grande se abre, se enciende el piloto
  ámbar y el probador se echa atrás.
- `fija`: el probador la empuja hasta arriba con todo el cuerpo, el pasador entra de golpe, el candado grande se cierra
  con un rebote y se enciende el piloto menta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  titubea  1 la palanca tiembla a media altura sobre el muelle; el probador se asoma             reposo 9-10
          11 el muelle cede, la palanca cae y golpea (16); salta la caja de herramientas         reposo 21-22
          23 salta el arco del candado grande, piloto ámbar (24); el probador se echa atrás      reposo 27-30
  fija    31 el probador se acerca, se agacha y agarra el travesaño                              reposo 40-41
          42 empuja, resbala un poco (47) y llega arriba (50); el pasador entra de golpe (52)    reposo 56-57
          58 el candado grande se cierra con un rebote, piloto menta (59); él levanta el puño    reposo 61-64

La escena está girada `ESC` grados: la cámara ve el panel casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tan

from maquetas.gestos import valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.0, 1.45, -30, 18)
ACCIONES = dict(titubea=[1, 30], fija=[31, 64])
# Palanca caída y rebotando, arco y brazos abiertos de más, el resbalón, palanca pasada y el puño en lo alto.
EXTREMOS = [16, 17, 25, 47, 50, 59]
# La palanca, ya caída; el pasador, dentro.
LATE_ANCHORS = {"titubea": 19, "fija": 54}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "palanca": (-1.0654, -0.0429, 1.42),  # el eje de latón (siempre)
    "pasador": (0.8208, -0.6452, 1.93),  # la caja del pasador (siempre)
    "candado": (-0.1256, 0.2931, 2.73),  # el cuerpo del candado grande (siempre)
    "persona": (1.128, -1.1236, 1.3),  # el pecho del probador (1-36 y 61-64)
    "titubea": (0.2906, -0.4519, 0.7896),  # el pomo, con la palanca caída (19-41)
    "fija": (-0.0264, -0.2753, 1.93),  # la punta del pasador, bajo la palanca (54-64)
    "foco": (-0.4898, -0.0512, 1.72),  # en medio del recorrido de la palanca
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["fija"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -18  # giro de la escena en el mundo; la cámara queda 12 grados a su izquierda

CREMA, CREMA_2, CREMA_3 = "#f4dc8c", "#e6c86c", "#c9a94e"
VERDE, VERDE_2, VERDE_3 = "#56693f", "#435331", "#2e3a22"
ACERO, ACERO_2, ACERO_3 = "#d3dee6", "#aebcc6", "#7d8f9c"
MARFIL, CIAN, CIAN_2, GRIS = "#f7efdc", "#27bfd2", "#1996a8", "#8a949b"
PIEL, PELO = "#be7556", "#332435"
MADERA, MADERA_2 = "#b98246", "#8f5f2e"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# Panel: cara de delante, centro, ancho y altura de abajo y de arriba.
CARA_P, PX, PW, P0, P1 = 0.25, -0.21, 3.02, 0.42, 2.5
EJE = (-1.0, -0.2, 1.42)  # eje de la palanca, por delante del panel
POMO, MANGO = 1.55, 1.42  # del eje al centro del pomo y al travesaño del que se empuja
GRUESO = 0.21
BAJA, MEDIA, ALTA = -24.0, 6.0, 36.0  # la palanca, en grados sobre la horizontal
MUELLE_X, ASIENTO, SUELTO = -0.25, 0.62, 0.9  # dónde apoya el muelle y lo que mide suelto
PASADOR_Z, SACADO = 1.93, 0.7  # altura del pasador y lo que se retira
CANDADO = (PX, 0.42, P1)
CUERPO_C, RADIO_C = 0.46, 0.25  # alto del cuerpo del candado grande y radio de su arco
ESCALA = 1.25
CADERA, HOMBRO, BRAZO = 0.46, (0.24, -0.02, 0.4), 0.43  # el hombro, medido desde la cadera
FILA = -0.72  # y del probador
GIRO = CAMERA[2] - ESC


# Movimiento, sin Blender -----------------------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return hitos[-1][1]
    return valor


def curva(*valores):
    """Une listas [(pose, valor)] de `gestos` en una función de la pose; entre dos, se queda en el último valor."""
    tabla = {f: v for lista in valores for f, v in lista}
    poses = sorted(tabla)
    return lambda f: tabla[max((p for p in poses if p <= f), default=poses[0])]


def gira(a, b, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return a * c - b * s, a * s + b * c


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# Palanca: tiembla, cae acelerando y rebota; después sube a empujones, se pasa del tope y se asienta.
PALANCA = curva([(1, MEDIA), (2, 8.5), (3, 3.0), (4, 8.0), (5, 2.5), (6, 6.5), (7, 2.0), (8, 4.5), (9, 3.0)],
                [(11, 4.5), (12, 5.0), (13, 2.0), (14, -5.0), (15, -14.5), (16, BAJA - 1.5), (17, -16.5), (18, -19.0),
                 (19, BAJA)],
                [(31, BAJA)],
                [(f, pista((41, BAJA), (43, BAJA - 1.5), (46, 10.0), (47, 5.0), (50, ALTA + 2.0), (52, ALTA))(f))
                 for f in range(41, 53)])


def en_palanca(d, f):
    """(x, z) de un punto de la palanca a distancia `d` de su eje."""
    a = deg(PALANCA(f))
    return EJE[0] + d * cos(a), EJE[2] + d * sin(a)


VIBRA = curva([(1, 0.0)], valores_sacude(48, 56, 0.09))
COMBA = curva([(1, 0.0)], valores_sacude(1, 9, 5), valores_sacude(12, 19, 9), valores_sacude(48, 56, 13))


def muelle(f):
    """Lo que mide el muelle: hasta la palanca, o suelto si ella está más arriba."""
    a = deg(PALANCA(f))
    toca = EJE[2] + (MUELLE_X - EJE[0]) * tan(a) - GRUESO / 2 / cos(a) - ASIENTO
    return min(SUELTO + VIBRA(f), toca)


PASADOR = curva([(1, SACADO)], [(49, SACADO + 0.05), (50, SACADO + 0.08), (51, 0.32), (52, 0.0), (53, 0.06), (54, 0.0)])
PENDE = curva([(1, 0.0)], valores_sacude(16, 21, 8), valores_sacude(52, 56, 24))  # candadito del pasador
TIEMBLA = curva([(1, 0.0)], valores_sacude(16, 21, 1.4), valores_sacude(52, 56, 2.0))  # panel
# Candado grande: arco cerrado (0) o abierto (1), balanceo y aplastado.
ARCO = pista((1, 0.0), (22, 0.0), (23, -0.08), (25, 1.2), (27, 1.0), (57, 1.0), (58, 1.14), (59, -0.12), (61, 0.0))
BOTE = pista((1, 0.0), (22, 0.0), (23, -0.09), (25, 0.07), (27, 0.0), (57, 0.0), (58, 0.05), (59, -0.12), (60, 0.05),
             (61, 0.0))
LADEO = curva([(1, 0.0)], valores_sacude(16, 21, 3), valores_sacude(22, 27, 5), valores_sacude(57, 61, 5))
CAJA_Z = pista((1, 0.0), (16, 0.0), (17, 0.1), (19, 0.0), (52, 0.0), (53, 0.07), (55, 0.0))
TAPA_G = curva([(1, 0.0)], [(16, 0.0), (17, -16.0), (18, -22.0), (19, -8.0), (20, 0.0)],
               [(52, 0.0), (53, -14.0), (54, -7.0), (55, 0.0)])
PLANTA_G = curva([(1, 0.0)], valores_sacude(16, 21, 6), valores_sacude(22, 27, 3), valores_sacude(52, 56, 7))


# El probador: x del cuerpo, hacia dónde mira, inclinación, separación de las piernas, altura, cabeza y manos.
X_P = pista((1, 1.35), (5, 1.24), (13, 1.24), (17, 1.36), (22, 1.36), (26, 1.68), (30, 1.68), (31, 1.35), (33, 1.35),
            (38, 1.0), (41, 1.0), (43, 1.03), (46, 0.9), (47, 0.92), (50, 0.46), (52, 0.42), (57, 0.42), (61, 1.36))
RUMBO = pista((1, -58), (22, -58), (26, -40), (30, -40), (31, -66), (35, -90), (57, -90), (61, -22))
INCLINA = pista((1, 0), (5, 14), (9, 12), (12, 12), (16, -8), (20, 0), (22, 0), (25, -20), (27, -13), (30, -13),
                (31, 0), (35, 8), (38, 53), (40, 50), (41, 50), (43, 56), (46, 22), (47, 28), (50, 8), (52, 10),
                (57, 10), (59, -8), (61, 0))
ZANCADA = pista((1, 0), (5, 9), (13, 9), (17, 0), (22, 0), (24, 24), (26, 14), (30, 14), (31, 0), (36, 0), (39, 32),
                (41, 32), (43, 34), (46, 30), (47, 33), (50, 20), (52, 16), (57, 16), (61, 0))
SUBE = pista((1, 0.0), (15, 0.0), (17, 0.08), (19, 0.0), (47, 0.0), (50, 0.12), (57, 0.12), (58, -0.03), (59, 0.12),
             (61, 0.0))
CABEZA = pista((1, (0, 0, -6)), (5, (14, 0, -6)), (9, (12, 0, -6)), (12, (12, 0, -6)), (16, (-14, 0, -8)),
               (20, (6, 0, -8)), (22, (6, 0, -8)), (25, (-24, 0, -20)), (27, (-14, 0, -20)), (30, (-14, 0, -20)),
               (31, (4, 0, 0)), (39, (-28, 0, 0)), (41, (-28, 0, 0)), (43, (-12, 0, 0)), (46, (-30, 0, 0)),
               (50, (-40, 0, 0)), (52, (-30, 0, 0)), (57, (-30, 0, 0)), (59, (-14, 8, -22)), (61, (-10, 8, -22)))
CUELGA = {s: (s * 0.3, -0.1, 0.0) for s in (-1, 1)}  # la mano, junto al cuerpo
ALZA = {s: (s * 0.5, -0.34, 0.62) for s in (-1, 1)}  # las palmas, en alto
MENTON = (0.16, -0.36, 0.42)


def agarre(lado):
    return lambda f: (en_palanca(MANGO, f)[0] + 0.02, FILA - 0.15 * lado, en_palanca(MANGO, f)[1] - 0.06)


MANOS = {
    -1: ((1, "c", CUELGA[-1]), (13, "c", CUELGA[-1]), (16, "c", (-0.44, -0.24, 0.3)), (19, "c", CUELGA[-1]),
         (22, "c", CUELGA[-1]), (25, "c", suma(ALZA[-1], (0, 0, 0.08))), (27, "c", ALZA[-1]), (30, "c", ALZA[-1]),
         (31, "c", CUELGA[-1]), (34, "c", CUELGA[-1]), (38, "e", agarre(-1)), (57, "e", agarre(-1)),
         (60, "c", CUELGA[-1]), (64, "c", CUELGA[-1])),
    1: ((1, "c", CUELGA[1]), (5, "c", MENTON), (13, "c", MENTON), (16, "c", (0.44, -0.26, 0.4)), (19, "c", CUELGA[1]),
        (22, "c", CUELGA[1]), (25, "c", suma(ALZA[1], (0, 0, 0.08))), (27, "c", ALZA[1]), (30, "c", ALZA[1]),
        (31, "c", CUELGA[1]), (34, "c", CUELGA[1]), (38, "e", agarre(1)), (57, "e", agarre(1)),
        (59, "c", (0.36, -0.2, 0.98)), (61, "c", (0.36, -0.22, 0.88)), (64, "c", (0.36, -0.22, 0.88))),
}
PASOS = ((22, 26), (33, 38), (57, 61))


def marcha(f):
    """Apertura de las piernas al andar, en grados. Empieza y acaba con los pies juntos."""
    for a, b in PASOS:
        if a < f < b:
            return 22 * sin(pi * (f - a) / 2.5) * min(1, (f - a) / 2, (b - f) / 2)
    return 0.0


def pierna(lado, f):
    return lado * (marcha(f) + ZANCADA(f))


def suelo(f):
    """Altura de los pies: baja lo que se pierde al separar las piernas."""
    return S + SUBE(f) - 0.44 * ESCALA * (1 - cos(deg(abs(marcha(f)) + ZANCADA(f))))


def al_tronco(p, f):
    """Un punto de la escena, medido desde la cadera del probador, con el tronco inclinado."""
    x, y = gira(p[0] - X_P(f), p[1] - FILA, -RUMBO(f))
    y, z = gira(y / ESCALA, (p[2] - suelo(f)) / ESCALA - CADERA, -INCLINA(f))
    return x / ESCALA, y, z


def del_tronco(p, f):
    y, z = gira(p[1], p[2], INCLINA(f))
    x, y = gira(p[0] * ESCALA, y * ESCALA, RUMBO(f))
    return X_P(f) + x, FILA + y, suelo(f) + (z + CADERA) * ESCALA


def tramo_mano(lado, f):
    filas = MANOS[lado]
    return next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1],) * 2)


def mano(lado, f):
    """Dónde está la mano, medido en el tronco."""
    def sitio(fila):
        return al_tronco(fila[2](f), f) if fila[1] == "e" else fila[2]
    a, b = tramo_mano(lado, f)
    p = sitio(a) if a[1] == b[1] == "e" else mezcla(sitio(a), sitio(b), suave((f - a[0]) / max(1, b[0] - a[0])))
    # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = tuple(q - h for q, h in zip(p, hombro))
    falta = max(1, 0.55 * BRAZO / hypot(*d))
    return tuple(h + q * falta for h, q in zip(hombro, d))


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = tuple(q - h for q, h in zip(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, hypot(*d) / BRAZO)


def contactos():
    """Avisos de las poses en que una mano no llega al travesaño o el brazo se estira demasiado."""
    salida = []
    for lado in (-1, 1):
        for f in range(38, 58):
            falta = hypot(*(p - q for p, q in zip(del_tronco(mano(lado, f), f), agarre(lado)(f))))
            estira = brazo(lado, f)[1][2]
            if falta > 0.03 or estira > 1.45:
                salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, z = EJE
    pomo = x + POMO * cos(deg(BAJA)), z + POMO * sin(deg(BAJA))
    escena = dict(
        palanca=(x, y - 0.17, z),  # el eje de latón (siempre)
        pasador=(0.98, y - 0.16, PASADOR_Z),  # la caja del pasador (siempre)
        candado=(CANDADO[0], CANDADO[1] - 0.18, P1 + CUERPO_C / 2),  # el cuerpo del candado grande (siempre)
        persona=(1.42, FILA, 1.3),  # el pecho del probador (1-36 y 61-64)
        titubea=(pomo[0], y - 0.14, pomo[1]),  # el pomo, con la palanca caída (19-41)
        fija=(0.06, y - 0.07, PASADOR_Z),  # la punta del pasador, bajo la palanca (54-64)
        foco=(-0.45, y, 1.72),  # en medio del recorrido de la palanca
    )
    return {k: tuple(round(v, 4) for v in (*gira(p[0], p[1], ESC), p[2])) for k, p in escena.items()}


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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def ladea(ob, valor, eje=1):
    """Gira `ob` alrededor de un eje los grados que diga `valor`."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(valor(f)) if i == eje else 0 for i in range(3)))


# Piezas ----------------------------------------------------------------------------------------------


def tornillo(par, x, y, z, r=0.05):
    cyl(par, (x, y, z), r, 0.03, brass(), 0.008, FRONT, n=24)
    box(par, (x, y - 0.017, z), (1.3 * r, 0.008, 0.3 * r), VERDE_3, 0.002, (0, 0.7, 0))


def hacer_panel(esc):
    """Panel con bisel, sector graduado, rejilla y dos emblemas. Origen en el suelo. Devuelve lo que tiembla."""
    g = group("Panel", esc, (PX, CARA_P, S))
    alto, medio = P1 - P0, (P0 + P1) / 2 - S
    box(g, (0, 0.18, medio), (PW, 0.34, alto), VERDE_2, 0.05)
    box(g, (0, 0.0, medio), (PW - 0.2, 0.06, alto - 0.2), CREMA, 0.025)
    for z in (P0 - S + 0.06, P1 - S - 0.06):
        box(g, (0, -0.02, z), (PW, 0.12, 0.13), VERDE, 0.035)
    for x in (-PW / 2 + 0.065, PW / 2 - 0.065):
        box(g, (x, -0.02, medio), (0.13, 0.12, alto), VERDE, 0.035)
        for z in (P0 - S + 0.065, P1 - S - 0.065):
            tornillo(g, x, -0.09, z)
        box(esc, (PX + x * 0.86, CARA_P + 0.16, S + 0.05), (0.34, 0.62, 0.1), VERDE_3, 0.03)
    box(g, (0, -0.036, medio), (PW - 0.36, 0.012, alto - 0.36), CREMA_2, 0.005)
    box(g, (0, -0.044, medio), (PW - 0.42, 0.012, alto - 0.42), CREMA, 0.005)
    # Sector por el que corre la palanca, con nueve muescas de latón.
    s = group("Sector", g, (EJE[0] - PX, -0.055, EJE[2] - S))
    ring(s, Z, 1.2, 0.045, VERDE_3, a0=deg(BAJA - 3), a1=deg(ALTA + 3), rot=FRONT)
    ring(s, Z, 1.36, 0.012, brass(), a0=deg(BAJA - 3), a1=deg(ALTA + 3), rot=FRONT)
    for i in range(9):
        a = deg(BAJA + (ALTA - BAJA) * i / 8)
        largo = 0.13 if i in (0, 4, 8) else 0.08
        box(s, (1.42 * cos(a), 0, 1.42 * sin(a)), (largo, 0.025, 0.03), brass(), 0.008, (0, -a, 0))
    # Emblemas: arriba, el candado cian; abajo, el muelle.
    for z, color in ((2.2, CIAN), (0.8, MARFIL)):
        box(g, (1.13, -0.06, z - S), (0.36, 0.03, 0.32), color, 0.03)
    box(g, (1.13, -0.085, 2.16 - S), (0.17, 0.03, 0.12), MARFIL, 0.015)
    ring(g, (1.13, -0.085, 2.22 - S), 0.055, 0.016, MARFIL, a0=0, a1=pi, rot=FRONT)
    line(g, [(1.13 + (0.09 if i % 2 else -0.09), -0.085, 0.7 - S + 0.04 * i) for i in range(6)], 0.014, GRIS)
    # Rejilla de ventilación y tope de la palanca, arriba.
    for i in range(4):
        box(g, (-0.6 + 0.13 * i, -0.055, 0.72 - S), (0.05, 0.02, 0.22), VERDE_3, 0.01)
    x, z = gira(0.95, GRUESO / 2 + 0.12, ALTA)
    for dy, dims, color in ((0.0, (0.5, 0.42, 0.11), VERDE_2), (-0.22, (0.56, 0.05, 0.17), brass())):
        box(g, (x + EJE[0] - PX, (EJE[1] - CARA_P) / 2 - 0.03 + dy, z + EJE[2] - S), dims, color, 0.02,
            (0, deg(-ALTA), 0))
    ladea(g, TIEMBLA)
    return g


def hacer_pilotos(g):
    """Dos pilotos grandes: arriba el menta y abajo el ámbar. Devuelve los encendidos."""
    luces = []
    for z, color in ((2.12, mint), (0.84, amber)):
        p = group("Piloto", g, (-1.4 - PX, -0.06, z - S))
        cyl(p, Z, 0.17, 0.05, brass(rims), 0.014, FRONT, n=40)
        ball(p, (0, -0.03, 0), (0.125, 0.07, 0.125), VERDE_2, n=28)
        luz = group("Piloto encendido", p, (0, -0.035, 0))
        ball(luz, Z, (0.14, 0.09, 0.14), lit(color, 1.8), n=28)
        ring(luz, Z, 0.215, 0.02, lit(color, 1.4), rot=FRONT)
        luces.append(luz)
    return luces


def hacer_palanca(esc):
    """La palanca: eje de latón, barra de acero que se afina, pomo y travesaño para empujar con las dos manos."""
    x, y, z = EJE
    cyl(esc, (x, (y + CARA_P) / 2, z), 0.13, CARA_P - y, ACERO_3, 0.02, FRONT, n=36)
    cyl(esc, (x, CARA_P - 0.07, z), 0.3, 0.07, VERDE, 0.02, FRONT, n=48)
    g = group("Palanca", esc, EJE)
    cyl(g, Z, 0.28, 0.19, brass(), 0.03, FRONT, n=52)
    cyl(g, (0, -0.105, 0), 0.13, 0.03, VERDE_3, 0.01, FRONT, n=36)
    ball(g, (0, -0.12, 0), 0.05, brass(rims), n=18)
    box(g, (0.72, 0, 0), (1.36, 0.15, GRUESO), ACERO, 0.04)
    box(g, (0.73, -0.078, 0), (0.7, 0.02, 0.07), VERDE_2, 0.01)
    for d in (0.3, 1.16):
        cyl(g, (d, 0, 0), 0.125, 0.05, brass(), 0.012, (0, pi / 2, 0), n=32)
    ball(g, (POMO, 0, 0), 0.19, VERDE, n=36)
    cyl(g, (POMO - 0.17, 0, 0), 0.125, 0.06, brass(), 0.014, (0, pi / 2, 0), n=32)
    cyl(g, (MANGO - 0.04, -0.41, 0), 0.05, 0.86, ACERO_2, 0.014, FRONT, n=24)
    cyl(g, (MANGO - 0.04, -0.52, 0), 0.066, 0.56, VERDE_3, 0.02, FRONT, n=28)
    cyl(g, (1.2, 0.2, 0), 0.035, 0.36, ACERO_3, 0.008, FRONT, n=18)  # guía que corre por el sector
    ladea(g, lambda f: -PALANCA(f))


def hacer_muelle(esc):
    """Muelle flojo sobre su repisa: se encoge con la palanca y, suelto, se bambolea."""
    x, y = MUELLE_X, EJE[1]
    box(esc, (x, (y - 0.24 + CARA_P) / 2, ASIENTO - 0.05), (0.5, CARA_P - y + 0.24, 0.08), VERDE, 0.025)
    box(esc, (x, CARA_P - 0.12, ASIENTO - 0.13), (0.12, 0.2, 0.14), VERDE_2, 0.03)
    cyl(esc, (x, y, ASIENTO - 0.005), 0.2, 0.03, brass(), 0.01, n=40)
    g = group("Muelle", esc, (x, y, ASIENTO))
    n, vueltas = 84, 7
    line(g, [(0.145 * cos(2 * pi * vueltas * i / n), 0.145 * sin(2 * pi * vueltas * i / n), 0.02 + 0.95 * i / n)
             for i in range(n + 1)], 0.03, ACERO_2)
    graba(g, "scale", lambda f: (1, 1, muelle(f)))
    ladea(g, COMBA)


def hacer_pasador(esc):
    """Caja del pasador en un soporte del panel, barra de acero con tirador y un candadito de latón colgado."""
    y, z = EJE[1], PASADOR_Z
    box(esc, (0.98, (y + CARA_P) / 2 + 0.02, z), (0.34, CARA_P - y - 0.1, 0.16), VERDE_2, 0.03)
    box(esc, (0.98, y, z), (0.44, 0.24, 0.26), VERDE, 0.04)
    for x in (0.8, 1.16):
        box(esc, (x, y, z), (0.06, 0.27, 0.29), brass(), 0.016)
    p = group("Pasador", esc, (0, y, z))
    cyl(p, (0.62, 0, 0), 0.07, 1.24, ACERO, 0.02, (0, pi / 2, 0), n=32)
    ball(p, (0.012, 0, 0), (0.045, 0.066, 0.066), brass(), n=24)
    ball(p, (1.3, 0, 0), 0.11, brass(), n=28)
    graba(p, "location", lambda f: (PASADOR(f), y, z))
    c = group("Candadito", esc, (0.98, y - 0.14, z - 0.1))
    ring(c, (0, 0, -0.06), 0.06, 0.018, brass(rims), rot=FRONT)
    box(c, (0, 0, -0.2), (0.2, 0.09, 0.17), brass(), 0.025)
    cyl(c, (0, -0.05, -0.19), 0.022, 0.01, ink, 0.003, FRONT, n=16)
    ladea(c, PENDE)


def hacer_candado(esc):
    """Candado cian grande encima del panel. El arco gira sobre su pata derecha."""
    box(esc, (CANDADO[0], CANDADO[1], P1 + 0.01), (1.1, 0.42, 0.05), brass(), 0.018)
    g = group("Candado grande", esc, (CANDADO[0], CANDADO[1], P1 + 0.03))
    box(g, (0, 0, CUERPO_C / 2), (0.92, 0.32, CUERPO_C), CIAN, 0.07)
    box(g, (0, -0.165, CUERPO_C / 2), (0.74, 0.016, CUERPO_C - 0.14), co, 0.007)
    for z in (0.05, CUERPO_C - 0.05):
        box(g, (0, 0, z), (0.94, 0.335, 0.035), CIAN_2, 0.012)
    cyl(g, (0, -0.178, 0.26), 0.075, 0.016, ink, 0.005, FRONT, n=28)
    box(g, (0, -0.178, 0.17), (0.046, 0.016, 0.14), ink, 0.006)
    a = group("Arco grande", g, (RADIO_C, 0, CUERPO_C))
    ring(a, (-RADIO_C, 0, 0.08), RADIO_C, 0.062, brass(rims), a0=0, a1=pi, rot=FRONT)
    for x in (0, -2 * RADIO_C):
        cyl(a, (x, 0, 0.02), 0.062, 0.14, brass(rims), 0.01, n=24)
    graba(a, "rotation_euler", lambda f: (0, deg(24 * ARCO(f)), 0))
    graba(a, "location", lambda f: (RADIO_C, 0, CUERPO_C + 0.02 * max(0, ARCO(f))))
    graba(g, "scale", lambda f: (1 - BOTE(f) / 2, 1 - BOTE(f) / 2, 1 + BOTE(f)))
    ladea(g, LADEO)


def hacer_probador(esc):
    """El probador: chaleco cian sobre camisa clara y pelo corto. Sus manos siguen el travesaño."""
    raiz = group("Probador", esc)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        ladea(p, lambda f, s=s: pierna(s, f), 0)
    t = group("Tronco", c, (0, 0, CADERA))
    cyl(t, (0, 0, 0.22), 0.22, 0.46, CIAN, 0.08, top=0.18)
    cyl(t, (0, 0, 0.0), 0.2, 0.08, CARA, 0.03, n=36)
    cyl(t, (0, 0, 0.48), 0.08, 0.1, PIEL)
    ring(t, (0, 0, 0.445), 0.1, 0.026, MARFIL)
    box(t, (0, -0.205, 0.24), (0.022, 0.03, 0.34), PORCELANA, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.1, -0.198, 0.12), (0.1, 0.03, 0.1), CIAN_2, 0.012, (0, 0, deg(24 * s)))
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, MARFIL)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, MARFIL, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(rims), 0.008)
        ball(b, (0, 0, -BRAZO), 0.074, PIEL)
        graba(b, "rotation_euler", lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.98 - CADERA))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (X_P(f), FILA, suelo(f)))
    ladea(c, RUMBO, 2)
    ladea(t, INCLINA, 0)
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))


def hacer_contexto(esc):
    """Alfombrilla de goma, caja de herramientas con su aceitera y una planta: las dos últimas notan los golpes."""
    cyl(esc, (0.98, FILA, S + 0.012), 0.92, 0.024, VERDE_3, 0.008, n=72)
    ring(esc, (0.98, FILA, S + 0.026), 0.84, 0.012, CREMA_3)
    caja = group("Caja de herramientas", esc, (-1.42, -0.98, S), (0, 0, deg(14)))
    m = group("Caja", caja)
    box(m, (0, 0, 0.17), (0.74, 0.36, 0.32), MADERA, 0.035)
    box(m, (0, -0.185, 0.17), (0.6, 0.02, 0.16), MADERA_2, 0.01)
    box(m, (0, -0.2, 0.27), (0.12, 0.03, 0.09), brass(), 0.012)
    t = group("Tapa de la caja", m, (0, 0.18, 0.335))
    box(t, (0, -0.18, 0.03), (0.78, 0.4, 0.06), VERDE, 0.024)
    line(t, [(-0.16, -0.18, 0.05), (-0.13, -0.18, 0.13), (0.13, -0.18, 0.13), (0.16, -0.18, 0.05)], 0.022, brass(rims))
    ladea(t, TAPA_G, 0)
    graba(m, "location", lambda f: (0, 0, CAJA_Z(f)))
    a = group("Aceitera", esc, (-0.72, -1.3, S))
    cyl(a, (0, 0, 0.12), 0.14, 0.24, CREMA_2, 0.03, n=36, top=0.1)
    cyl(a, (0, 0, 0.05), 0.145, 0.04, VERDE, 0.01, n=36)
    line(a, [(0, 0, 0.23), (0.05, 0, 0.36), (0.24, 0, 0.47)], 0.02, brass())
    ring(a, (-0.14, 0, 0.14), 0.07, 0.016, brass(), rot=FRONT)
    p = group("Planta", esc, (1.82, 0.82, S))
    cyl(p, (0, 0, 0.19), 0.17, 0.38, BARRO, 0.03, top=0.23)
    ring(p, (0, 0, 0.36), 0.225, 0.024, BARRO)
    mata = group("Mata", p, (0, 0, 0.36))
    ramas = (10, 6, 1.1), (75, 18, 0.86), (150, 15, 0.95), (225, 16, 0.72), (290, 20, 0.8)
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.12, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    ladea(mata, PLANTA_G)


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 2.95, accent=gold)
    esc = group("Escena", parent, Z, (0, 0, deg(ESC)))
    panel = hacer_panel(esc)
    menta, ambar = hacer_pilotos(panel)
    visible(menta, (59, FIN))
    visible(ambar, (24, 51))
    hacer_muelle(esc)
    hacer_pasador(esc)
    hacer_palanca(esc)
    hacer_candado(esc)
    hacer_probador(esc)
    hacer_contexto(esc)
    return dict(ACCIONES)
