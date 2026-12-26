"""Los tres papeles de 802.1X: el portátil que se identifica, el conmutador que pregunta y el servidor que contesta.

En fila, sobre suelo verde petróleo: el portátil del Consorcio en su atril, el conmutador con un farol de latón y el
servidor RADIUS, una torre con libro de credenciales y dos ventanillas, una sobre otra. Dos pasarelas distintas: una
corta y cian entre portátil y conmutador, y otra larga, de latón y con barandilla, entre conmutador y servidor. Nada
une el portátil con el servidor. Detrás miran el técnico y una planta.

- `pide`: el conmutador se estira, sube el farol y lanza una ficha cian; el portátil se abre y levanta su credencial.
- `pregunta`: la credencial salta a la bandeja del conmutador y cruza la pasarela de latón; el libro se abre.
- `tramos`: una ficha cian va y vuelve por la pasarela corta; después, una cápsula de latón, por la larga.
- `contabilidad`: una cápsula entra por la ventanilla de arriba y otra por la de abajo, que devuelve una tira de papel
  con dos muescas: menta al principio y ámbar al final.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  pide           1 el conmutador se encoge y se estira; sube el farol y se enciende (8)             reposo 10-11
                12 el farol coge impulso y lanza la ficha, que cae en el atril (17); este bota      reposo 21-22
                23 se abre la tapa y asoma la credencial, en alto                                   reposo 29-32
  pregunta      33 la credencial salta a la bandeja (cae en 40); el brazo que la sostenía baja      reposo 43-45
                45 la bandeja cruza la pasarela de latón y llega al servidor (52)                   reposo 54-55
                55 se abre el libro, pasan tres hojas y se enciende el piloto ámbar (58)            reposo 61-64
  tramos        65 la ficha cian va al conmutador (71) y vuelve al portátil (76)                    reposo 78-79
                79 la cápsula de latón va al servidor (85)                                          reposo 87-88
                88 la cápsula vuelve al conmutador (92)                                             reposo 93-96
  contabilidad  97 una cápsula entra por la ventanilla de arriba, que se cierra                     reposo 108-109
               109 otra entra por la de abajo, que se entorna                                       reposo 117-118
               119 sale la tira hacia la izquierda y caen las dos muescas: menta (123), ámbar (125) reposo 125-128

Pantalla: gris con la tapa cerrada; ámbar (sin red todavía) mientras se identifica; menta en `contabilidad`, con la sesión
abierta. Piloto del servidor: apagado, ámbar al consultar el libro (aún sin decidir) y menta en `contabilidad`.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.6, 1.15, 0, 20)
ACCIONES = dict(pide=[1, 32], pregunta=[33, 64], tramos=[65, 96], contabilidad=[97, 128])
# El farol en lo alto, la ficha y la credencial en vuelo, la bandeja a medias, el libro, las muescas en el aire.
EXTREMOS = [8, 16, 28, 38, 49, 57, 101, 120]
# La tapa, abierta; la credencial, en alto; la credencial, ante el servidor; la tira, con sus dos muescas.
LATE_ANCHORS = {"portatil": 27, "pide": 29, "pregunta": 53, "contabilidad": 125}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portatil": (-2.28, 0.2, 1.55),  # pantalla, con la tapa ya abierta (27-128)
    "conmutador": (-0.25, -0.66, 0.76),  # frente, bajo los pilotos (siempre)
    "servidor": (2.175, 0.0, 3.0),  # cornisa, al pie del piloto (siempre)
    "libro": (2.175, -0.1, 2.5),  # libro de credenciales (siempre; abierto, 61-64)
    "tramo1": (-1.35, -0.56, 0.95),  # canto de la pasarela corta (siempre)
    "tramo2": (0.95, -0.6, 0.95),  # canto de la pasarela larga (siempre)
    "ventanilla1": (2.175, -0.03, 1.9),  # la de arriba (siempre)
    "ventanilla2": (2.175, -0.03, 1.32),  # la de abajo (siempre)
    "pide": (-2.28, 0.44, 2.36),  # la credencial en alto (29-37)
    "pregunta": (1.66, -0.34, 1.48),  # la credencial ante el servidor (53-64)
    "tramos": (0.2, -0.34, 1.24),  # la cápsula en reposo, entre las dos pasarelas (65-79 y 93-96)
    "contabilidad": (1.37, -0.66, 1.22),  # la tira de papel, entre las dos muescas (125-128)
    "foco": (0.0, 0.0, 1.5),  # centro de la fila
}

S = 0.36  # suelo: el disco verde petróleo sobre la tapa de la peana
FIN = ACCIONES["contabilidad"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

PETROLEO, PETROLEO_2 = "#0f565c", "#1b6f74"
MARFIL, CREMA, PAPEL = "#f6ecd2", "#e8dcc0", "#fbf6e6"
TINTA, LUZ_FAROL = "#8fb3c9", "#ffe3a1"
LIBRO, LIBRO_2 = "#2d4f93", "#223c72"
HOJA, HOJA_2, TIERRA = "#3f8f78", "#57ab8b", "#5f3519"
PIEL, PELO, CAMISA = "#be7556", "#332435", "#dfeaf0"
GRIS = "#5b6b7a"

NIVEL = 0.98  # las pasarelas, la tapa del conmutador y la repisa del servidor van a la misma altura
PASO = -0.34  # fondo por el que se cruza
# Portátil: centro, alto del atril, inclinación, tapa abierta.
PORT, ATRIL, INCLINA, ABRE = (-2.28, -0.25), 0.5, 16.0, 116.0
PW, PD = 1.3, 0.84
# Conmutador y servidor: centro y medidas.
CONM, CW, CD = (-0.25, -0.3), 1.6, 0.68
SERV, SW, SD, SH = (2.175, 0.45), 1.35, 0.9, 2.62
FAROL, SUBE = (-0.74, -0.2), 0.52
TARJETA = (0.8, 0.5)
ALTA, BAJA = 1.9, 1.32  # altura de las dos ventanillas
VW, VH = 0.84, 0.36
RC = 0.13  # radio de la cápsula
RF = 0.18  # radio de la ficha
LIBRO_Z = 2.5
TIRA = (0.42, 2.32, 1.22, 0.42)  # x de sus dos puntas, altura del centro y ancho del papel
TIRA_Y = -0.66


# Movimiento, sin Blender -----------------------------------------------------------------------------


def guion(valor, *pasos):
    """Un valor por pose. Pasos en orden: (pose, valor) es un corte; (a, b, hasta), un gesto con peso; con un cuarto
    dato, un número es la altura de un arco y un dict, las fases del gesto."""
    v, f = {}, 1
    for paso in pasos:
        while f < paso[0]:
            v[f] = valor
            f += 1
        if len(paso) == 2:
            valor = paso[1]
            continue
        a, b, hasta = paso[:3]
        extra = paso[3] if len(paso) > 3 else {}
        if isinstance(extra, dict):
            v.update(valores_gesto(a, b, valor, hasta, **extra))
        else:
            v.update(valores_lanza(a, b, valor, hasta, extra))
        valor, f = hasta, b + 1
    v.update((g, valor) for g in range(f, FIN + 1))
    return v


SECO = dict(previo=0, pasa=0)  # sin preparación ni sobrepaso
LLANO = dict(previo=0, pasa=0.05)


def graba(ob, campo, v):
    """Escribe las poses que cambian y siempre la primera y la última de cada acción."""
    for f in range(1, FIN + 1):
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no lleva otra animación de escala."""
    v = {f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3 for f in range(1, FIN + 1)}
    graba(ob, "scale", v)


def temblores(ob, *golpes):
    """Sacudidas [(inicio, fin, grados)] alrededor del giro que tiene `ob` en reposo."""
    reposo = tuple(ob.rotation_euler)
    for a, b, g in golpes:
        sacude(ob, a, b, g)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


def en_atril(p):
    """Un punto del portátil (desde el centro de su base) en el mundo."""
    a, (x, y, z) = deg(INCLINA), p
    return PORT[0] + x, PORT[1] + y * cos(a) - z * sin(a), S + ATRIL + 0.06 + y * sin(a) + z * cos(a)


# Recorridos: dónde descansa cada cosa que viaja.
FICHA_CAE = (PORT[0], -0.86, S + 0.25 + RF)  # en la repisa delantera del atril
FICHA_PORT = (-1.86, PASO - 0.08, en_atril((0, -0.17, 0.035))[2] + RF)
FICHA_CONM = (-0.72, PASO - 0.08, NIVEL + RF)
CRED_BAJA = (PORT[0], 0.44, 1.5)
CRED_ALTA = (PORT[0], 0.44, 2.36)
BANDEJA = (0.14, PASO, NIVEL)
BANDEJA_SERV = (1.78, PASO, NIVEL)
CAPSULA = (0.2, PASO, NIVEL + RC)
CAPSULA_SERV = (1.95, PASO, NIVEL + RC)


def sobre_bandeja(p):
    return p[0], p[1], p[2] + 0.05 + TARJETA[1] / 2


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    frente = SERV[1] - SD / 2
    escena = dict(
        portatil=(PORT[0], 0.2, 1.55),
        conmutador=(CONM[0], CONM[1] - CD / 2 - 0.02, 0.76),
        servidor=(SERV[0], frente, S + SH + 0.02),
        libro=(SERV[0], frente - 0.1, LIBRO_Z),
        tramo1=(-1.35, PASO - 0.22, NIVEL - 0.03),
        tramo2=(0.95, PASO - 0.26, NIVEL - 0.03),
        ventanilla1=(SERV[0], frente - 0.03, ALTA),
        ventanilla2=(SERV[0], frente - 0.03, BAJA),
        pide=CRED_ALTA,
        pregunta=(BANDEJA_SERV[0] - 0.12, PASO, sobre_bandeja(BANDEJA_SERV)[2] + 0.2),
        tramos=(CAPSULA[0], PASO, NIVEL + 2 * RC),
        contabilidad=(TIRA[0] + 0.95, TIRA_Y, TIRA[2]),
        foco=(0, 0, 1.5),
    )
    return {k: tuple(round(float(v), 4) for v in p) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def escudo(par, pos, talla, color, rot=Z, grueso=0.03):
    """Escudo en relieve, de cara a -y: bloque de arriba y punta en rombo."""
    g = group("Escudo", par, pos, rot, talla)
    box(g, (0, 0, 0.14), (0.62, grueso / talla, 0.42), color, 0.05)
    box(g, (0, 0, -0.07), (0.4384, grueso / talla, 0.4384), color, 0.04, (0, deg(45), 0))
    return g


def hacer_ficha(par, nombre="Ficha"):
    """Trama de identificación: disco cian de canto claro, de cara a la cámara. Origen en el centro."""
    g = group(nombre, par)
    cyl(g, Z, RF, 0.07, PORCELANA, 0.02, FRONT, n=40)
    cyl(g, (0, -0.012, 0), RF * 0.86, 0.066, lit(co, 0.8), 0.012, FRONT, n=40)
    for x, w in ((0.045, 0.16), (-0.025, 0.1)):  # dos renglones, para ver que rueda
        box(g, (0, -0.05, x), (w, 0.012, 0.03), CARA, 0.004)
    return g


def hacer_capsula(par, banda, nombre="Cápsula"):
    """Cápsula de latón tumbada a lo largo de x, con dos aros y una banda de color."""
    g = group(nombre, par)
    cyl(g, Z, RC, 0.34, brass(), 0.01, (0, pi / 2, 0), n=36)
    for s in (-1, 1):
        ball(g, (s * 0.17, 0, 0), (0.08, RC * 0.98, RC * 0.98), brass(), n=24)
        ring(g, (s * 0.13, 0, 0), RC, 0.014, brass(rims), rot=(0, pi / 2, 0))
    cyl(g, Z, RC + 0.006, 0.1, banda, 0.004, (0, pi / 2, 0), n=36)
    return g


def hacer_credencial(par):
    """Tarjeta marfil con escudo cian, retrato y dos renglones. Origen en el centro, de cara a -y."""
    g = group("Credencial", par)
    w, h = TARJETA
    box(g, Z, (w, 0.04, h), MARFIL, 0.018)
    box(g, (0, -0.018, h / 2 - 0.035), (w - 0.03, 0.014, 0.04), lit(co, 0.5), 0.006)
    box(g, (-0.24, -0.022, -0.02), (0.22, 0.012, 0.32), NIEBLA, 0.006)
    ball(g, (-0.24, -0.03, 0.04), (0.055, 0.014, 0.06), GRIS, n=20)
    ball(g, (-0.24, -0.028, -0.1), (0.088, 0.013, 0.065), GRIS, n=20)
    escudo(g, (0.13, -0.022, 0.05), 0.3, co, grueso=0.022)
    for z, largo in ((-0.11, 0.38), (-0.18, 0.27)):
        box(g, (0.13 - (0.38 - largo) / 2, -0.022, z), (largo, 0.012, 0.035), TINTA, 0.005)
    return g


def hacer_portatil(par):
    """El portátil en su atril inclinado. Devuelve el que bota, la tapa y las pantallas."""
    mueble = group("Atril", par, (*PORT, S))
    box(mueble, (0, 0.02, 0.04), (1.24, 0.92, 0.08), CARA, 0.025)
    box(mueble, (0, 0.04, 0.24), (1.06, 0.78, 0.36), NIEBLA, 0.05)
    box(mueble, (0, -0.36, 0.3), (0.9, 0.02, 0.2), PETROLEO_2, 0.008)
    for x in (-0.4, 0.4):
        cyl(mueble, (x, -0.37, 0.3), 0.022, 0.02, brass(), 0.005, FRONT, n=16)
    box(mueble, (0, -0.59, 0.225), (0.7, 0.36, 0.05), PORCELANA, 0.02)  # repisa donde cae la ficha
    box(mueble, (0, -0.765, 0.255), (0.7, 0.02, 0.05), brass(), 0.008)
    for x in (-0.26, 0.26):
        box(mueble, (x, -0.5, 0.15), (0.05, 0.26, 0.1), brass(), 0.012)
    bota = group("Portátil", par, (*PORT, S + ATRIL + 0.06), (deg(INCLINA), 0, 0))
    g = group("Bota", bota)
    box(g, (0, 0, -0.07), (1.12, 0.74, 0.08), brass(), 0.02)
    box(g, Z, (PW, PD, 0.07), PORCELANA, 0.028)
    box(g, (0, 0.1, 0.037), (1.12, 0.4, 0.012), CARA, 0.005)
    for fila in range(3):
        box(g, (0, 0.22 - fila * 0.12, 0.046), (1.04, 0.075, 0.012), NIEBLA, 0.005)
    box(g, (0, -0.26, 0.038), (0.36, 0.2, 0.01), NIEBLA, 0.005)
    tapa = group("Tapa", g, (0, PD / 2 - 0.01, 0.05))
    for x in (-0.42, 0.42):
        cyl(g, (x, PD / 2 - 0.01, 0.045), 0.03, 0.2, brass(rims), 0.008, (0, pi / 2, 0), n=20)
    m = -PD / 2 + 0.01
    box(tapa, (0, m, 0.03), (PW, PD, 0.05), co, 0.022)
    box(tapa, (0, m, 0.004), (PW - 0.03, PD - 0.03, 0.02), PORCELANA, 0.008)
    escudo(tapa, (0, m, 0.055), 0.52, PORCELANA, (deg(-90), 0, 0))
    escudo(tapa, (0, m, 0.068), 0.36, "#1aa9b4", (deg(-90), 0, 0))
    pantallas = {}
    for nombre, color in (("gris", GRIS), ("ámbar", lit(amber, 0.7)), ("menta", lit(mint, 0.8))):
        ve = group("Pantalla " + nombre, tapa, (0, m, -0.008))
        box(ve, Z, (PW - 0.14, PD - 0.14, 0.012), color, 0.005)
        pantallas[nombre] = ve
        if nombre != "gris":  # ventana clara con dos renglones
            box(ve, (0, 0.02, -0.008), (0.62, 0.36, 0.01), PORCELANA, 0.004)
            box(ve, (0, 0.1, -0.015), (0.62, 0.08, 0.01), CARA, 0.004)
            for y, w in ((0.0, 0.44), (-0.08, 0.3)):
                box(ve, ((w - 0.44) / 2, y, -0.015), (w, 0.04, 0.01), TINTA, 0.004)
    return g, tapa, pantallas


def hacer_conmutador(par):
    """Caja baja y ancha con seis bocas y un piloto sobre cada una. Origen en su base: se estira desde ahí."""
    box(par, (CONM[0], CONM[1], S + 0.03), (CW + 0.16, CD + 0.16, 0.06), CARA, 0.022)
    for x in (-0.6, 0.6):
        box(par, (CONM[0] + x, CONM[1], S + 0.12), (0.2, CD - 0.1, 0.14), brass(), 0.03)
    g = group("Conmutador", par, (*CONM, S + 0.18))
    alto = NIVEL - S - 0.18
    box(g, (0, 0, alto / 2), (CW, CD, alto), PORCELANA, 0.06)
    box(g, (0, -CD / 2 - 0.004, alto / 2 - 0.01), (CW - 0.12, 0.02, alto - 0.1), CARA, 0.009)
    for i in range(6):
        x = -0.6 + i * 0.24
        box(g, (x, -CD / 2 - 0.018, 0.16), (0.18, 0.02, 0.15), rims, 0.008)
        box(g, (x, -CD / 2 - 0.028, 0.155), (0.13, 0.016, 0.105), ink, 0.006)
        box(g, (x, -CD / 2 - 0.036, 0.118), (0.06, 0.014, 0.024), brass(), 0.004)
        cyl(g, (x, -CD / 2 - 0.018, 0.285), 0.032, 0.024, lit(CELESTE, 1.0), 0.006, FRONT, n=20)
    box(g, (0, 0, alto - 0.004), (CW - 0.1, CD - 0.1, 0.03), CELESTE, 0.012)
    for s in (-1, 1):
        box(g, (s * (CW / 2 + 0.015), 0, alto / 2), (0.03, 0.34, 0.16), rims, 0.012)
    # Dos cables de los demás puestos, que salen de sus bocas y se pierden por el suelo.
    for x, lejos in ((-0.12, -0.55), (0.12, 0.35)):
        x += CONM[0]
        y = CONM[1] - CD / 2
        line(par, [(x, y - 0.02, S + 0.33), (x, y - 0.2, S + 0.26), (x + lejos * 0.3, y - 0.4, S + 0.03),
                   (x + lejos, y - 1.3, S + 0.025)], 0.024, NIEBLA, soft=True)
    return g


def hacer_farol(par):
    """Farol de latón sobre una varilla que se guarda en el conmutador. Origen en su pie. Devuelve el que se inclina
    y la llama encendida."""
    g = group("Farol", par, (*FAROL, NIVEL))
    cyl(g, (0, 0, -0.27), 0.034, 0.6, brass(rims), 0.008, n=20)
    v = group("Farol que se inclina", g)
    cyl(v, (0, 0, 0.035), 0.17, 0.07, brass(), 0.02, n=36, top=0.14)
    cyl(v, (0, 0, 0.095), 0.2, 0.05, brass(), 0.014, n=36)
    cyl(v, (0, 0, 0.3), 0.15, 0.38, CREMA, 0.02, n=32)
    luz = group("Farol encendido", v, (0, 0, 0.3))
    cyl(luz, Z, 0.158, 0.375, lit(LUZ_FAROL, 1.7), 0.02, n=32)
    for a in (45, 135, 225, 315):
        cyl(v, (0.17 * cos(deg(a)), 0.17 * sin(deg(a)), 0.3), 0.016, 0.4, brass(), 0.004, n=12)
    cyl(v, (0, 0, 0.51), 0.21, 0.05, brass(), 0.014, n=36)
    cyl(v, (0, 0, 0.6), 0.19, 0.14, brass(), 0.012, n=36, top=0.06)
    ring(v, (0, 0, 0.72), 0.062, 0.016, brass(), rot=FRONT)
    return g, v, luz


def hacer_pasarelas(par):
    """La corta, cian y lisa; la larga, de latón, con tablas y barandilla. Devuelve los dos tableros, que se mueven."""
    for x, y0, y1 in ((-1.52, -0.14, 0.14), (0.68, -0.2, 0.2), (1.28, -0.2, 0.2)):
        color = lit(co, 0.3) if x < 0 else brass()
        for y in (y0, y1):
            cyl(par, (x, PASO + y, (S + NIVEL) / 2 - 0.06), 0.035, NIVEL - S - 0.12, color, 0.01, n=18)
            cyl(par, (x, PASO + y, S + 0.015), 0.07, 0.03, CARA, 0.008, n=20)
    corta = group("Pasarela corta", par, (-1.33, PASO, NIVEL))
    box(corta, (0, 0, -0.035), (0.58, 0.44, 0.07), lit(co, 0.45), 0.025)
    for y in (-0.19, 0.19):
        box(corta, (0, y, 0.012), (0.56, 0.035, 0.035), PORCELANA, 0.012)
    for x in (-0.16, 0.0, 0.16):
        box(corta, (x, 0, 0.003), (0.03, 0.32, 0.012), CARA, 0.004)
    larga = group("Pasarela larga", par, (0.985, PASO, NIVEL))
    box(larga, (0, 0, -0.055), (0.9, 0.46, 0.05), brass(), 0.018)
    for i in range(7):
        box(larga, (-0.39 + i * 0.13, 0, -0.016), (0.11, 0.5, 0.03), brass("#c08436"), 0.009)
    for y, alto in ((-0.23, 0.17), (0.23, 0.34)):  # la barandilla de delante, más baja, deja ver lo que cruza
        for x in (-0.42, 0, 0.42):
            cyl(larga, (x, y, alto / 2), 0.02, alto, brass(), 0.006, n=14)
            ball(larga, (x, y, alto), 0.032, brass(), n=14)
        cyl(larga, (0, y, alto - 0.02), 0.014, 0.84, brass(), 0.004, (0, pi / 2, 0), n=12)
    return corta, larga


def hacer_ventanilla(par, z):
    """Ventanilla con marco de latón, hueco oscuro, alféizar y trampilla abatible. Devuelve la trampilla."""
    f = -SD / 2
    box(par, (0, f - 0.018, z), (VW + 0.1, 0.03, VH + 0.1), brass(), 0.012)
    box(par, (0, f - 0.03, z), (VW, 0.024, VH), ink, 0.01)
    box(par, (0, f - 0.07, z - VH / 2 - 0.035), (VW + 0.12, 0.14, 0.04), PORCELANA, 0.014)
    t = group("Trampilla", par, (0, f - 0.055, z + VH / 2))
    box(t, (0, 0, -VH / 2 + 0.01), (VW - 0.02, 0.026, VH - 0.02), PETROLEO_2, 0.011)
    box(t, (0, -0.018, -VH / 2 + 0.01), (VW - 0.14, 0.014, VH - 0.14), PORCELANA, 0.006)
    box(t, (0, -0.035, -VH + 0.06), (0.2, 0.03, 0.03), brass(), 0.01)
    cyl(t, Z, 0.02, VW, brass(rims), 0.006, (0, pi / 2, 0), n=16)
    return t


def hacer_libro(par):
    """Libro de credenciales con cierre de latón. Cerrado ocupa la mitad derecha del frente; abierto, todo el ancho.
    Devuelve la tapa y las tres hojas, que giran por el lomo."""
    ancho, alto = 0.58, 0.66
    g = group("Libro", par, (0, -SD / 2 - 0.09, LIBRO_Z - S))
    box(g, (ancho / 2, 0.045, 0), (ancho + 0.02, 0.03, alto + 0.04), LIBRO, 0.012)
    box(g, (ancho / 2 - 0.01, 0.012, 0), (ancho - 0.03, 0.04, alto - 0.03), PAPEL, 0.01)
    cyl(g, (0, 0.03, 0), 0.036, alto + 0.04, LIBRO_2, 0.012, n=24)
    for z in (0.16, 0.05, -0.06, -0.17):
        box(g, (ancho / 2, -0.01, z), (0.38, 0.008, 0.035), TINTA, 0.003)
    hojas = []
    for i in range(3):
        h = group("Hoja", g, (0, -0.012 - 0.004 * i, 0))
        box(h, (ancho / 2 - 0.01, 0, 0), (ancho - 0.04, 0.006, alto - 0.05), PAPEL, 0.002)
        for lado in (-1,) if i else (-1, 1):  # el dorso solo se ve en la última que pasa
            for z in (0.18, 0.09, 0.0, -0.09, -0.18):
                box(h, (ancho / 2, lado * 0.005, z), (0.4, 0.005, 0.03), TINTA, 0.002)
        hojas.append(h)
    tapa = group("Tapa del libro", g, (0, -0.026, 0))
    box(tapa, (ancho / 2, -0.014, 0), (ancho + 0.02, 0.028, alto + 0.04), LIBRO, 0.012)
    escudo(tapa, (ancho / 2 - 0.02, -0.032, 0.03), 0.42, brass(), grueso=0.02)
    escudo(tapa, (ancho / 2 - 0.02, -0.042, 0.03), 0.28, co, grueso=0.02)
    for z in (-0.29, 0.29):
        box(tapa, (ancho - 0.03, -0.03, z), (0.1, 0.016, 0.1), brass(), 0.006)
    box(tapa, (ancho - 0.02, -0.035, 0.02), (0.14, 0.03, 0.14), brass(), 0.012)  # el cierre
    cyl(tapa, (ancho - 0.02, -0.054, 0.02), 0.026, 0.016, ink, 0.004, FRONT, n=16)
    return tapa, hojas


def hacer_servidor(par):
    """Torre de porcelana con puerta oscura, dos ventanillas, repisa y piloto. Devuelve el grupo, las trampillas,
    la tapa y las hojas del libro y los pilotos encendidos."""
    g = group("Servidor", par, (*SERV, S))
    f = -SD / 2
    for x in (-0.54, 0.54):
        for y in (-0.33, 0.33):
            cyl(g, (x, y, 0.03), 0.07, 0.06, CARA, 0.015, n=20)
    box(g, (0, 0, SH / 2 + 0.03), (SW, SD, SH - 0.06), PORCELANA, 0.07)
    box(g, (0, f - 0.002, SH / 2 + 0.03), (SW - 0.14, 0.03, SH - 0.2), CARA, 0.012)
    for z in (0.2, 0.28, 0.36):
        box(g, (0, f - 0.02, z), (0.9, 0.02, 0.035), rims, 0.008)
    for z in (LIBRO_Z - S + d for d in (-0.2, -0.1, 0.0, 0.1, 0.2)):  # rejilla, al lado del libro cerrado
        box(g, (-0.32, f - 0.02, z), (0.4, 0.02, 0.04), PETROLEO_2, 0.008)
    box(g, (0, 0, SH + 0.01), (SW + 0.08, SD + 0.08, 0.06), CELESTE, 0.024)
    # Repisa a la altura de la pasarela, con escuadras.
    r = NIVEL - S
    box(g, (0, f - 0.31, r - 0.035), (SW, 0.62, 0.07), PORCELANA, 0.025)
    box(g, (0, f - 0.625, r - 0.035), (SW, 0.02, 0.05), brass(), 0.008)
    for x in (-0.45, 0.45):
        box(g, (x, f - 0.2, r - 0.17), (0.06, 0.4, 0.05), brass(), 0.012, (deg(-38), 0, 0))
    trampillas = [hacer_ventanilla(g, z - S) for z in (ALTA, BAJA)]
    tapa, hojas = hacer_libro(g)
    # Piloto grande arriba: apagado, ámbar o menta.
    cyl(g, (0, -0.1, SH + 0.07), 0.19, 0.07, brass(), 0.018, n=36)
    ball(g, (0, -0.1, SH + 0.1), (0.15, 0.15, 0.17), GRIS, n=28)
    luces = []
    for nombre, color in (("ámbar", amber), ("menta", mint)):
        ve = group("Piloto " + nombre, g, (0, -0.1, SH + 0.1))
        ball(ve, Z, (0.158, 0.158, 0.178), lit(color, 1.7), n=28)
        ring(ve, (0, 0, 0.03), 0.215, 0.014, lit(color, 1.2), rot=FRONT)
        luces.append(ve)
    return g, trampillas, tapa, hojas, luces


HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


def hacer_tecnico(par):
    """El técnico, detrás del conmutador: chaleco cian sobre camisa clara. Devuelve cabeza y brazos."""
    c = group("Técnico", par, (-1.2, 1.15, S), (0, 0, deg(4)), 1.22)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.215, 0.46, CAMISA, 0.08, top=0.175)
    cyl(c, (0, 0, 0.67), 0.228, 0.4, "#2bb8c2", 0.05, top=0.192)
    box(c, (0, -0.2, 0.74), (0.1, 0.05, 0.3), CAMISA, 0.015, (deg(-6), 0, 0))
    box(c, (0.12, -0.2, 0.7), (0.09, 0.03, 0.07), PORCELANA, 0.01, (0, 0, deg(28)))
    brazos = {}
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, CAMISA, n=20)
        cyl(b, (0, 0, -0.185), 0.058, 0.37, CAMISA, 0.02, top=0.07, n=28)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL, n=20)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL, n=24)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.205), (0.209, 0.175, 0.185), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
        ball(n, (s * 0.2, 0.0, 0.14), (0.03, 0.04, 0.05), PIEL, n=12)
    return n, brazos


def alza(ob, s, v):
    """Lleva la mano a los puntos de `v` (medidos en el cuerpo): el brazo cuelga hacia -z y apunta hacia ella."""
    giro, talla = {}, {}
    for f, p in v.items():
        d = tuple(a - b for a, b in zip(p, (s * HOMBRO[0], *HOMBRO[1:])))
        largo = hypot(*d)
        giro[f] = (asin(d[1] / largo), atan2(-d[0], -d[2]), 0)
        talla[f] = (1, 1, largo / BRAZO)
    graba(ob, "rotation_euler", giro)
    graba(ob, "scale", talla)


def hacer_contexto(par):
    """Planta detrás de la pasarela larga y caja de herramientas delante. Devuelve la mata, que se mece."""
    m = group("Planta", par, (1.02, 1.35, S))
    cyl(m, (0, 0, 0.22), 0.19, 0.44, PORCELANA, 0.03, top=0.26)
    ring(m, (0, 0, 0.33), 0.245, 0.014, brass())
    cyl(m, (0, 0, 0.435), 0.22, 0.02, TIERRA, 0.004)
    mata = group("Mata", m, (0, 0, 0.44))
    for i, (giro, incl, alto) in enumerate(((10, 10, 1.0), (75, 28, 0.78), (150, 20, 0.86), (225, 26, 0.68),
                                            (290, 30, 0.74), (30, 42, 0.46))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.032, 0.11, 0.21), HOJA if i % 2 else HOJA_2, n=16)
    c = group("Caja de herramientas", par, (1.35, -1.75, S), (0, 0, deg(-14)))
    box(c, (0, 0, 0.12), (0.52, 0.26, 0.24), PETROLEO_2, 0.03)
    box(c, (0, 0, 0.255), (0.54, 0.28, 0.05), NIEBLA, 0.018)
    for x in (-0.14, 0.14):
        box(c, (x, -0.14, 0.23), (0.06, 0.02, 0.09), brass(), 0.008)
        cyl(c, (x * 0.8, 0, 0.32), 0.014, 0.1, brass(rims), 0.004, n=12)
    cyl(c, (0, 0, 0.37), 0.024, 0.3, CARA, 0.008, (0, pi / 2, 0), n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def monta_portatil(par):
    bota, tapa, pantallas = hacer_portatil(par)
    abierta = (deg(-ABRE), 0, 0)
    graba(tapa, "rotation_euler", guion(Z, (22, 27, abierta, dict(previo=0.02, pasa=0.06))))
    visible(pantallas["gris"], (1, 23))
    visible(pantallas["ámbar"], (24, 96))
    visible(pantallas["menta"], (97, FIN))
    # Bota cuando cae la ficha, cuando salta la credencial y cuando la ficha vuelve.
    temblores(bota, (17, 21, (3, 2.5, 0)), (35, 40, (2, 0, 0)), (74, 78, (2, 1.5, 0)))


ALZADA = 0.1
CORTA = guion(0.0, (65, 68, ALZADA, SECO), (74, 77, 0.0, SECO))
LARGA = guion(0.0, (45, 48, ALZADA, SECO), (50, 53, 0.0, SECO), (79, 82, ALZADA, SECO), (84, 87, 0.0, SECO),
              (88, 90, ALZADA, SECO), (91, 93, 0.0, SECO))


def con_vuelo(p, f):
    """Sube el punto lo que se levanta la pasarela que tiene debajo, con una entrada suave en sus puntas."""
    for alto, x0, x1 in ((CORTA[f], -1.62, -1.04), (LARGA[f], 0.53, 1.44)):
        if x0 - 0.15 < p[0] < x1 + 0.15:
            return p[0], p[1], p[2] + alto * min(1, (p[0] - x0 + 0.15) / 0.3, (x1 + 0.15 - p[0]) / 0.3)
    return p


def monta_credencial(par, giro):
    """La tarjeta, el brazo que la levanta por detrás de la tapa y la bandeja en la que cruza."""
    alza_ = (25, 29, CRED_ALTA, dict(previo=0, pasa=0.1))
    ve = group("Brazo a la vista", par)
    brazo = group("Brazo de la credencial", ve, CRED_BAJA)
    cyl(brazo, (0, 0.05, -0.42), 0.026, 0.72, brass(rims), 0.006, n=16)
    box(brazo, (0, 0.02, -TARJETA[1] / 2 - 0.02), (0.22, 0.09, 0.07), brass(), 0.016)
    graba(brazo, "location", guion(CRED_BAJA, alza_, (37, 42, CRED_BAJA, SECO)))
    visible(ve, (25, 42))
    ve = group("Credencial a la vista", par)
    cred = hacer_credencial(ve)
    cred.rotation_euler = (0, 0, deg(giro))  # siempre de cara a la cámara
    agacha = (*CRED_ALTA[:2], CRED_ALTA[2] - 0.07)
    v = guion(CRED_BAJA, alza_, (33, 35, agacha, SECO), (35, 40, sobre_bandeja(BANDEJA), 0.32),
              (45, 52, sobre_bandeja(BANDEJA_SERV), LLANO), (65, CRED_BAJA))
    graba(cred, "location", {f: con_vuelo(p, f) if 45 <= f <= 54 else p for f, p in v.items()})
    temblores(cred, (39, 43, 7), (50, 54, 5))
    visible(ve, (25, 64))
    ve = group("Bandeja a la vista", par)
    b = group("Bandeja", ve, BANDEJA)
    box(b, (0, 0, 0.018), (0.88, 0.34, 0.036), brass(), 0.012)
    for y in (-0.16, 0.16):
        box(b, (0, y, 0.05), (0.88, 0.03, 0.07), brass(), 0.01)
    for x in (-0.46, 0.46):
        ring(b, (x, 0, 0.05), 0.07, 0.014, brass(rims))
    v = guion(BANDEJA, (45, 52, BANDEJA_SERV, LLANO), (65, BANDEJA))
    graba(b, "location", {f: con_vuelo(p, f) for f, p in v.items()})
    visible(ve, (1, 64))


def monta_viajeros(par, giro):
    """La ficha cian, las dos cápsulas y las pasarelas que pisan."""
    for tablero, v in zip(hacer_pasarelas(par), (CORTA, LARGA)):
        x, y, z = tablero.location
        graba(tablero, "location", {f: (x, y, z + a) for f, a in v.items()})

    ve = group("Ficha a la vista", par)
    sale = (FAROL[0] - 0.05, FAROL[1] - 0.28, NIVEL + SUBE + 0.32)
    v = guion(sale, (13, 17, FICHA_CAE, 0.35), (33, FICHA_PORT), (65, 71, FICHA_CONM, dict(previo=0.05, pasa=0.05)),
              (72, 76, FICHA_PORT, LLANO))
    sitio = group("Ficha en marcha", ve, Z, (0, 0, deg(giro)))
    graba(sitio, "location", {f: con_vuelo(p, f) if f > 64 else p for f, p in v.items()})
    # Rueda lo que avanza; en el aire da una vuelta.
    aire = guion(0.0, (13, 17, -2 * pi, SECO), (33, 0.0))
    graba(hacer_ficha(sitio), "rotation_euler",
          {f: (0, aire[f] if f < 33 else (v[f][0] - FICHA_PORT[0]) / RF, 0) for f in v})
    visible(ve, (13, 32), (65, 96))

    ve = group("Cápsula a la vista", par)
    c = hacer_capsula(ve, CREMA)
    boca = (SERV[0], -0.32, BAJA)
    v = guion(CAPSULA, (79, 85, CAPSULA_SERV, dict(previo=0.05, pasa=0.04)), (88, 92, CAPSULA, LLANO),
              (109, 113, boca, dict(previo=0.05, pasa=0)), (113, 115, (boca[0], 0.26, BAJA), SECO))
    graba(c, "location", {f: con_vuelo(p, f) for f, p in v.items()})
    visible(ve, (65, 115))
    ve = group("Otra cápsula a la vista", par)
    c = hacer_capsula(ve, CELESTE, "Otra cápsula")
    sitio, boca = (1.0, PASO, NIVEL + RC), (SERV[0], -0.32, ALTA)
    graba(c, "location", guion(sitio, (97, 99, (0.9, PASO, NIVEL + RC), SECO), (99, 104, boca, 0.3),
                               (104, 106, (boca[0], 0.26, ALTA), SECO)))
    visible(ve, (97, 106))


def monta_conmutador(par):
    g = hacer_conmutador(par)
    uno, golpe_ = (1, 1, 1), dict(previo=0, pasa=0.2)
    graba(g, "scale", guion(uno, (1, 4, (1.03, 1.03, 0.86), SECO), (4, 10, (0.98, 0.98, 1.16), golpe_),
                            (13, 17, uno, golpe_)))
    farol, inclina, luz = hacer_farol(par)
    bajo, alto = (*FAROL, NIVEL), (*FAROL, NIVEL + SUBE)
    graba(farol, "location", guion(bajo, (1, 10, alto, dict(previo=0.1, pasa=0.12)), (33, bajo)))
    visible(luz, (8, 32))
    # Echa el farol atrás y lo descarga hacia el portátil; después tiembla con cada llegada.
    v = guion(0.0, (11, 13, 16.0, SECO), (13, 16, -26.0, SECO), (16, 21, 0.0, dict(previo=0, pasa=0.15)))
    graba(inclina, "rotation_euler", {f: (0, deg(x), 0) for f, x in v.items()})
    for a, b, grados in ((39, 43, 6), (70, 75, 7), (89, 93, 5)):
        sacude(inclina, a, b, grados)


def monta_servidor(par):
    g, trampillas, tapa, hojas, (ambar, menta) = hacer_servidor(par)
    temblores(g, (50, 54, 1.3), (83, 87, 1.3), (104, 108, 1.4), (113, 117, 1.4))
    # Las trampillas se abren hacia fuera; la de abajo queda entornada para dejar salir el papel.
    for t, abre, cierra in zip(trampillas, ((97, 101), (109, 113)), ((105, 108, 0.0, LLANO), (114, 117, -20.0, LLANO))):
        v = guion(0.0, (*abre, -105.0, dict(previo=0, pasa=0.06)), cierra)
        graba(t, "rotation_euler", {f: (deg(x), 0, 0) for f, x in v.items()})
    for i, h in enumerate([tapa, *hojas[::-1]]):
        v = guion(0.0, (55 + i, 58 + i, -176.0 + 4 * i, LLANO), (65, 0.0))
        graba(h, "rotation_euler", {f: (0, 0, deg(x)) for f, x in v.items()})
    visible(ambar, (58, 64))
    visible(menta, (97, FIN))


def monta_tira(par):
    """La tira sale por la ventanilla de abajo, dobla en un rodillo y se extiende hacia la izquierda."""
    a, b, z, ancho = TIRA
    ve = group("Tira a la vista", par)
    visible(ve, (119, FIN))
    fondo = SERV[1] - SD / 2 - 0.05
    box(ve, (b, (TIRA_Y + fondo) / 2, z), (0.02, fondo - TIRA_Y, ancho), PAPEL, 0.004)
    cyl(ve, (b, TIRA_Y + 0.02, z), 0.04, ancho + 0.12, brass(), 0.01, n=20)
    papel = group("Papel", ve, (b, TIRA_Y, z))
    largo = b - a
    box(papel, (-largo / 2, 0, 0), (largo, 0.024, ancho), PAPEL, 0.006)
    for s in (-1, 1):
        box(papel, (-largo / 2, -0.012, s * (ancho / 2 - 0.035)), (largo, 0.012, 0.025), CREMA, 0.003)
    for i in range(6):  # el tiempo que pasa entre las dos muescas
        box(papel, (-0.52 - i * 0.176, -0.014, 0), (0.035, 0.012, 0.13), TINTA, 0.004)
    graba(papel, "scale", {f: (x, 1, 1) for f, x in guion(0.04, (119, 123, 1.0, SECO)).items()})
    for x, f, color in ((a + 0.2, 119, mint), (b - 0.22, 121, amber)):
        m = group("Muesca a la vista", ve)
        visible(m, (f, FIN))
        marca = group("Muesca", m)
        box(marca, (0, -0.02, 0), (0.2, 0.05, ancho + 0.1), lit(color, 0.9), 0.02)
        cyl(marca, (0, -0.02, ancho / 2 + 0.1), 0.13, 0.06, lit(color, 0.9), 0.018, FRONT, n=32)
        abajo = (x, TIRA_Y - 0.01, z)
        graba(marca, "location", guion((x, TIRA_Y - 0.01, z + 0.75), (f, f + 4, abajo, dict(previo=0, pasa=0.07))))


def monta_tecnico(par):
    cabeza, brazos = hacer_tecnico(par)
    mira = dict(previo=0, pasa=0.08)
    v = guion((0, 0, 12), (2, 9, (-12, 0, 28), mira), (13, 18, (14, 0, -34), mira), (23, 28, (-10, 0, -30), mira),
              (36, 41, (10, 0, 26), mira), (46, 52, (6, 0, 48), mira), (56, 60, (-10, 0, 48), mira),
              (65, (12, 0, -20)), (66, 71, (14, 0, 16), mira), (72, 76, (12, 0, -20), mira), (80, 85, (6, 0, 48), mira),
              (88, 92, (10, 0, 26), mira), (97, (4, 0, 40)), (99, 104, (-10, 0, 50), mira),
              (110, 115, (4, 0, 50), mira), (120, 124, (14, 0, 40), mira))
    graba(cabeza, "rotation_euler", {f: tuple(deg(x) for x in p) for f, p in v.items()})
    codo = {s: (s * 0.31, -0.14, 0.48) for s in (-1, 1)}
    alza(brazos[-1], -1, guion(codo[-1], (23, 28, (-0.52, -0.22, 1.0), mira), (37, 42, codo[-1], mira)))
    alza(brazos[1], 1, guion(codo[1], (45, 51, (0.52, -0.22, 0.95), mira), (65, codo[1]),
                             (119, 124, (0.5, -0.24, 1.08), mira)))


def build(parent, cfg):
    giro = cfg.get("angle", CAMERA[2])
    base(parent, 3.1, PETROLEO, gold)
    cyl(parent, (0, 0, S - 0.012), 2.63, 0.024, PETROLEO, 0.006, n=112)
    ring(parent, (0, 0, S), 2.5, 0.01, PETROLEO_2)
    monta_portatil(parent)
    monta_credencial(parent, giro)
    monta_conmutador(parent)
    monta_servidor(parent)
    monta_viajeros(parent, giro)
    monta_tira(parent)
    monta_tecnico(parent)
    temblores(hacer_contexto(parent), (4, 10, (2, 4, 0)), (50, 54, (2, 4, 0)), (83, 87, (2, 4, 0)),
              (102, 107, (2, 4, 0)), (113, 117, (2, 3, 0)))
    return dict(ACCIONES)
