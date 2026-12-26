"""La impresora antigua: no sabe contestar a 802.1X, y hay que decidir qué se hace con ella.

Una impresora enorme de los noventa, beis amarillento, sobre un mueble verde agua: rodillo con pomos, papel continuo de
bandas, rejillas, bandeja y dos botones. Un cable la une a un conmutador pequeño que pregunta con un megáfono de latón.
Al fondo a la derecha, la puerta de la red, siempre cerrada con su barra; en la hoja hay una portezuela. No hay letras.

- `calla`: el conmutador le lanza dos fichas cian, espaciadas; se quedan apoyadas en el mueble. Ella solo saca un trozo
  de papel en blanco y se encoge; piloto coral.
- `reconoce`: un lector baja por su raíl y lee la placa del costado; aparece un aro ámbar y se abre la portezuela ámbar.
- `invitados`: el cable que sale del conmutador gira de la red a una salita aparte, que se enciende en lila.
- `apunta`: una libreta grande se abre con tres columnas; caen tres fichas y dos vallas estrechan el paso a la red.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  calla       1 el megáfono se echa atrás y lanza la primera ficha, que se apoya en el mueble     reposo 11-12
             12 lanza la segunda                                                                  reposo 22
             22 sale el papel en blanco, la impresora se encoge y se enciende el piloto coral     reposo 27-30
  reconoce   31 baja el lector hasta la placa                                                     reposo 40-42
             42 el haz recorre las barras; aro y piloto ámbar                                     reposo 52
             52 se abre la portezuela ámbar de la red                                             reposo 57-60
  invitados  61 el cable se levanta, gira hacia la salita y se posa                               reposo 70-71
             71 la salita se enciende en lila; la silla salta y se vuelve                         reposo 79-80
             80 un pulso va de la impresora a la salita; la impresora escribe                     reposo 87-90
  apunta     91 la tapa de la libreta pasa por encima y queda detrás, de pie                      reposo 99-100
            101 caen las tres fichas, una por columna (golpes en 105, 107 y 109)                  reposo 111
            111 las dos vallas giran y dejan un paso estrecho hacia la portezuela                 reposo 117-120

La impresora mira a -y y la cámara la ve desde su derecha, a 32 grados: el costado de la placa es el de +x.
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import (Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, key, line, lit, mint, rims,
                   ring)

CAMERA = (6.6, 1.25, 32, 16)
ACCIONES = dict(calla=[1, 30], reconoce=[31, 60], invitados=[61, 90], apunta=[91, 120])
# Las dos fichas en lo alto; el lector arriba; la portezuela pasada; el cable en alto; el salto de la silla y de la
# impresora; la tapa en vertical; las fichas en el aire; las vallas pasadas.
EXTREMOS = [7, 18, 33, 56, 66, 74, 83, 94, 102, 115]
# La segunda ficha, apoyada; el aro, encendido; el cable, posado; la salita, encendida; las fichas; las vallas.
LATE_ANCHORS = {"calla": 22, "reconoce": 57, "invitados": 70, "salita": 71, "libreta": 99, "apunta": 117}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "impresora": (-1.5, -0.35, 1.65),  # frente de la impresora, sobre la ranura (siempre)
    "placa": (0.08, 0.45, 1.31),  # la placa del costado (siempre)
    "conmutador": (0.9578, -1.6037, 0.55),  # frente del conmutador (siempre)
    "salita": (2.4, -0.5, 0.69),  # asiento de la silla (61-90; en lila desde la 72)
    "libreta": (-0.6457, -1.7972, 1.1948),  # la página abierta, columna del centro (99-120)
    "calla": (-0.98, -0.62, 0.568),  # la segunda ficha, apoyada en el mueble (22-30)
    "reconoce": (1.6106, 1.3136, 0.95),  # hueco de la portezuela (57-60)
    "invitados": (1.9958, -0.7515, 0.53),  # punta del cable, en la entrada de la salita (70-90)
    "apunta": (1.671, 0.8649, 0.67),  # el paso entre las dos vallas (117-120)
    "foco": (-0.75, -0.35, 1.35),  # centro de la impresora (siempre)
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["apunta"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

BEIS, BEIS_2, BEIS_3 = "#e2d09a", "#cdb87c", "#a8935c"
AGUA, AGUA_2, AGUA_3 = "#63bfb0", "#3f9a8d", "#24665f"
MARFIL, CREMA = "#f8f1dc", "#e6dbbd"
TINTA = "#2c2a2e"
LILA, LILA_2, GRIS, GRIS_2 = "#b79cff", "#8d78c9", "#9aa3ab", "#646d76"
HOJA, HOJA_2, BARRO = "#3f8f78", "#57ab8b", "#b9694a"
LADO = (0, pi / 2, 0)  # cilindros y aros de cara a +x

# Impresora: centro de su base, sobre el mueble. Ancho, fondo y alto del cuerpo.
SITIO = (-1.05, 0.45, S + 0.3)
W, H, ALTO = 2.2, 1.6, 1.24
PLACA_Z, RANURA_Z = 0.66, 0.62
FICHAS = (-1.8, -0.98)  # x donde se apoya cada ficha
APOYO = (-0.59, S + 0.218)  # (y, z) de una ficha a 60 grados que toca el suelo y el canto del mueble
# Conmutador, y el eje del cable que sale de él.
CONMUTA, GIRO_C = (0.848, -1.357), 24
MEGA = (0.8, -1.33, S + 0.62)
RUMBO_M, ALZA_M = 28, 20
EJE, LARGO = (1.47, -1.08, S + 0.12), 0.62
SALITA, RADIO_S = (2.4, -0.5), 0.6
# Puerta de la red.
PUERTA, GIRO_P = (1.55, 1.35), 14
RAIL = (0.72, 1.02)
LECTOR = (2.72, SITIO[2] + PLACA_Z)
VALLA, VALLA_CIERRA = 0.62, 62.0
# Libreta: en el plano de la pantalla (x a la derecha, y hacia el fondo).
LIBRETA, RECUESTA = (-1.5, -1.56), -30
COLUMNAS = (-0.49, 0.0, 0.49)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def frente(p, giro=CAMERA[2]):
    """Del plano de la pantalla (x a la derecha, y hacia el fondo) al mundo."""
    return (*gira(p, giro), *p[2:])


def en_puerta(p):
    x, y = gira(p, GIRO_P)
    return PUERTA[0] + x, PUERTA[1] + y, S + p[2]


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def tiembla(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)], en grados."""
    valores = {}
    for a, b, g in tramos:
        valores.update(valores_sacude(a, b, g))
    return lambda f: valores.get(f, 0)


def segun(calla, reconoce, invitados, apunta):
    """Una función (o un valor fijo) por acción: cada una arranca de su propia situación."""
    partes = list(zip((fin for _, fin in ACCIONES.values()), (calla, reconoce, invitados, apunta)))

    def valor(f):
        parte = next(p for fin, p in partes if f <= fin)
        return parte(f) if callable(parte) else parte
    return valor


HACIA_RED = 86.0  # rumbo del cable en el mundo: hacia la puerta y hacia la salita
HACIA_SALITA = 32.0
rumbo_cable = segun(HACIA_RED, HACIA_RED, curva(62, 70, HACIA_RED, HACIA_SALITA, previo=0.14, pasa=0.1), HACIA_RED)
lector = segun(LECTOR[0], curva(31, 40, *LECTOR, previo=0.06, pasa=0.05), LECTOR[0], LECTOR[0])
abre = segun(0.0, curva(52, 57, 0.0, -112.0, previo=0, pasa=0.1), 0.0, 0.0)
valla = segun(0.0, 0.0, 0.0, curva(111, 117, 0.0, VALLA_CIERRA, previo=0.1, pasa=0.1))
tapa = segun(0.0, 0.0, 0.0, curva(91, 99, 0.0, -305.0, previo=0, pasa=0.02))
hoja = segun(curva(22, 27, 0.0, 1.0, previo=0, pasa=0.08), 0.0, curva(80, 87, 0.0, 1.0, previo=0, pasa=0.05), 0.0)
SALEN = (4, 15)  # pose en que cada ficha deja el megáfono; vuela cinco poses y se apoya en dos
CAEN = (101, 103, 105)


def boca():
    """Boca del megáfono, de donde salen las fichas."""
    x, y = gira((-0.5 * cos(deg(ALZA_M)), 0), RUMBO_M)
    return MEGA[0] + x, MEGA[1] + y, MEGA[2] + 0.5 * sin(deg(ALZA_M))


def en_libreta(p):
    """Un punto de la página (recostada, de pie sobre su base) en el mundo."""
    y, z = gira(p[1:], RECUESTA)
    x, y = frente((LIBRETA[0] + p[0], LIBRETA[1] + y))
    return x, y, S + 0.07 + z


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, z = SITIO
    punta = gira((LARGO, 0), HACIA_SALITA)
    sitios = dict(
        impresora=(x - 0.45, y - H / 2, z + 1.0),
        placa=(x + W / 2 + 0.03, y, z + PLACA_Z),
        conmutador=(*gira((0, -0.27), GIRO_C), S + 0.2),
        salita=(SALITA[0], SALITA[1], S + 0.34),
        libreta=en_libreta((0, -0.06, 0.86)),
        calla=(FICHAS[1], APOYO[0] - 0.03, APOYO[1]),
        reconoce=en_puerta((0.05, -0.05, 0.6)),
        invitados=(EJE[0] + punta[0], EJE[1] + punta[1], EJE[2] + 0.06),
        apunta=en_puerta((0, -0.5, 0.32)),
        foco=(x + 0.3, y - H / 2, z + 0.7),
    )
    sitios["conmutador"] = tuple(a + b for a, b in zip(sitios["conmutador"], (*CONMUTA, 0)))
    return {k: tuple(round(v, 4) for v in p) for k, p in sitios.items()}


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
    return ob


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    return graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# La impresora ----------------------------------------------------------------------------------------


def hacer_mueble(parent):
    """Mueble bajo verde agua con dos cajones y zócalo."""
    m = group("Mueble", parent, (SITIO[0], SITIO[1], S))
    box(m, (0, 0, 0.03), (2.44, 1.74, 0.06), AGUA_3, 0.012)
    box(m, (0, 0, 0.16), (2.6, 1.9, 0.22), AGUA, 0.035)
    box(m, (0, 0, 0.285), (2.62, 1.92, 0.03), PORCELANA, 0.01)
    for sx in (-1, 1):
        box(m, (sx * 0.64, -0.952, 0.155), (1.2, 0.02, 0.16), AGUA_2, 0.012)
        box(m, (sx * 0.64, -0.972, 0.165), (0.26, 0.03, 0.03), brass(), 0.01)


def hacer_papel(par):
    """Papel continuo que sube del rodillo: tres hojas en zigzag, de bandas verde agua y con agujeros de arrastre."""
    p = group("Papel continuo", par, (0, 0.52, 1.34))
    padre, base_z = p, 0
    for i, giro in enumerate((9, -20, 22)):
        padre = group("Hoja del rollo", padre, (0, 0, base_z), (deg(-giro), 0, 0))
        base_z = 0.32
        box(padre, (0, 0, 0.16), (1.5, 0.02, 0.325), MARFIL, 0.004)
        for z in (0.08, 0.24):
            box(padre, (0, 0, z), (1.2, 0.026, 0.075), "#b9e2d6", 0.003)
        for sx in (-1, 1):
            for z in (0.055, 0.16, 0.265):
                cyl(padre, (sx * 0.69, 0, z), 0.02, 0.026, GRIS_2, 0.002, FRONT, n=12)
    return p


def hacer_hoja(par):
    """La hoja que sale por la ranura: tres tramos articulados. Devuelve los tramos y los renglones impresos."""
    tramos, padre = [], par
    renglones = []
    for i in range(3):
        padre = group("Tramo de hoja", padre, (0, 0.14, RANURA_Z) if i == 0 else (0, -0.3, 0))
        tramos.append(padre)
        box(padre, (0, -0.15, 0), (1.3, 0.305, 0.014), MARFIL, 0.003)
        if i:
            for sx in (-1, 1):
                for y in (-0.08, -0.22):
                    cyl(padre, (sx * 0.59, y, 0), 0.018, 0.02, GRIS_2, 0.002, n=12)
            r = group("Renglones", padre, (0, 0, 0.01))
            for y, w in ((-0.07, 0.9), (-0.15, 0.7), (-0.23, 0.82)):
                box(r, ((w - 0.9) / 2, y, 0), (w, 0.03, 0.006), AGUA_3, 0.002)
            renglones.append(r)
    return tramos, renglones


def hacer_impresora(parent):
    """La protagonista. Origen: el centro de su base. Devuelve el grupo, el papel, la hoja y los pilotos."""
    g = group("Impresora", parent, SITIO)
    box(g, (0, 0, ALTO / 2), (W, H, ALTO), BEIS, 0.09)
    box(g, (0, 0, 0.05), (W + 0.02, H + 0.02, 0.07), BEIS_3, 0.02)
    box(g, (0, -0.02, 0.835), (W + 0.012, H + 0.012, 0.022), BEIS_3, 0.004)  # junta entre las dos carcasas
    # Tapa ahumada, rodillo con pomos y barra sujetapapel.
    box(g, (0, -0.2, 1.27), (1.9, 0.86, 0.1), BEIS_2, 0.04)
    box(g, (0, -0.2, 1.325), (1.56, 0.6, 0.03), AGUA_2, 0.012)
    cyl(g, (0, 0.45, 1.29), 0.13, 1.96, TINTA, 0.02, LADO, n=40)
    for s in (-1, 1):
        cyl(g, (s * 1.09, 0.45, 1.29), 0.17, 0.16, AGUA, 0.03, LADO, n=36)
        cyl(g, (s * 1.175, 0.45, 1.29), 0.08, 0.02, brass(), 0.006, LADO, n=24)
    cyl(g, (0, 0.33, 1.42), 0.022, 1.7, brass(rims), 0.006, LADO, n=14)
    # Frente: ranura, bandeja, franjas, rejilla y panel con dos botones y el piloto.
    y = -H / 2
    box(g, (0, y - 0.005, RANURA_Z), (1.5, 0.03, 0.12), TINTA, 0.012)
    box(g, (0, y - 0.03, RANURA_Z + 0.085), (1.56, 0.07, 0.04), BEIS_2, 0.014)
    box(g, (0, y - 0.17, 0.36), (1.5, 0.38, 0.04), BEIS_2, 0.014, (deg(6), 0, 0))
    for s in (-1, 1):
        box(g, (s * 0.76, y - 0.16, 0.4), (0.04, 0.36, 0.13), BEIS_2, 0.014, (deg(6), 0, 0))
    for z in (0.93, 0.985):
        box(g, (-0.42, y - 0.004, z), (1.1, 0.014, 0.026), AGUA_2, 0.004)
    for i in range(7):
        box(g, (-0.9 + i * 0.1, y - 0.004, 0.19), (0.05, 0.014, 0.14), TINTA, 0.006)
    box(g, (0.66, y - 0.01, 1.0), (0.66, 0.035, 0.27), AGUA_3, 0.016)
    for x, c in ((0.46, AGUA), (0.66, brass())):
        cyl(g, (x, y - 0.045, 1.0), 0.075, 0.06, c, 0.016, FRONT, n=28)
    cyl(g, (0.87, y - 0.03, 1.0), 0.07, 0.03, brass(rims), 0.008, FRONT, n=28)
    ball(g, (0.87, y - 0.045, 1.0), (0.05, 0.035, 0.05), GRIS_2, n=20)
    luces = {}
    for nombre, c in (("coral", coral), ("ambar", amber), ("lila", LILA)):
        luces[nombre] = group("Piloto " + nombre, g, (0.87, y - 0.05, 1.0))
        ball(luces[nombre], Z, (0.075, 0.055, 0.075), lit(c, 2.0), n=20)
        ring(luces[nombre], Z, 0.11, 0.014, lit(c, 1.4), rot=FRONT)
    # Costado: rejillas y placa de latón con barras de distinto grosor.
    x = W / 2
    for dy in (-0.68, 0.68):
        for i in range(5):
            box(g, (x + 0.003, dy, 0.28 + i * 0.1), (0.014, 0.13, 0.04), TINTA, 0.006)
    box(g, (x + 0.012, 0, PLACA_Z), (0.035, 0.96, 0.52), brass(), 0.014)
    box(g, (x + 0.028, 0, PLACA_Z), (0.02, 0.8, 0.38), MARFIL, 0.006)
    dy = -0.34
    for grueso in (0.03, 0.08, 0.03, 0.05, 0.1, 0.03, 0.07, 0.03):
        box(g, (x + 0.036, dy + grueso / 2, PLACA_Z), (0.014, grueso, 0.3), TINTA, 0.003, name="Barra de la placa")
        dy += grueso + 0.037
    for sy in (-1, 1):
        cyl(g, (x + 0.032, sy * 0.44, PLACA_Z), 0.025, 0.016, brass(rims), 0.004, LADO, n=14)
    aro = group("Aro de la placa", g, (x + 0.05, 0, PLACA_Z))
    latido = group("Latido", aro)
    ring(latido, Z, 0.57, 0.034, lit(amber, 1.5), rot=LADO)
    papel = hacer_papel(g)
    tramos, renglones = hacer_hoja(g)
    # Taza sobre la carcasa.
    cyl(g, (-0.84, -0.52, 1.31), 0.085, 0.16, AGUA, 0.016, n=32, top=0.1)
    cyl(g, (-0.84, -0.52, 1.385), 0.08, 0.012, "#5a3a26", 0.003, n=28)
    ring(g, (-0.95, -0.52, 1.315), 0.05, 0.014, AGUA, rot=FRONT)
    return g, papel, tramos, renglones, luces, aro, latido


def anima_impresora(parent):
    hacer_mueble(parent)
    g, papel, tramos, renglones, luces, aro, latido = hacer_impresora(parent)
    # Se encoge en `calla`; en las demás da un respingo cuando algo la toca o la aprueba.
    talla = segun(pista((21, (1, 1, 1)), (23, (0.98, 0.98, 1.05)), (26, (1.05, 1.05, 0.84)), (27, (1.04, 1.04, 0.88))),
                  pista((37, (1, 1, 1)), (39, (1.02, 1.02, 0.95)), (41, (1, 1, 1))),
                  pista((79, (1, 1, 1)), (81, (1.03, 1.03, 0.92)), (83, (0.98, 0.98, 1.06)), (85, (1.02, 1.02, 0.96)),
                        (87, (1, 1, 1))),
                  pista((111, (1, 1, 1)), (113, (0.98, 0.98, 1.05)), (115, (1.03, 1.03, 0.94)), (117, (1, 1, 1))))
    graba(g, "scale", talla)
    ladeo = tiembla((8, 14, 1.2), (19, 24, 1.2), (50, 56, 1.4), (80, 87, 1.6), (104, 110, 1.2))
    graba(g, "rotation_euler", lambda f: (0, deg(ladeo(f)), 0))
    mece = tiembla((8, 14, 5), (19, 26, 7), (38, 46, 6), (80, 87, 8), (104, 112, 5))
    graba(papel, "rotation_euler", lambda f: (deg(mece(f)), 0, 0))
    # La hoja avanza y, según salen, sus tramos se vencen sobre la bandeja.
    graba(tramos[0], "location", lambda f: (0, 0.14 - 0.62 * hoja(f), RANURA_Z))
    for tramo, vence in zip(tramos[1:], (14, 26)):
        graba(tramo, "rotation_euler", lambda f, v=vence: (deg(v * max(0, hoja(f) - 0.45) / 0.55), 0, 0))
    for r in renglones:
        visible(r, (61, 90))
    visible(luces["coral"], (25, 30))
    visible(luces["ambar"], (49, 60), (107, 120))
    visible(luces["lila"], (81, 90))
    visible(aro, (48, 60))
    bombeo = segun(1.0, pista((48, 0.7), (50, 1.08), (52, 1.0)), 1.0, 1.0)
    graba(latido, "scale", lambda f: (bombeo(f),) * 3)


# El conmutador y sus fichas --------------------------------------------------------------------------


def hacer_conmutador(parent):
    """Conmutador pequeño: caja baja de porcelana, cinco bocas oscuras con su piloto y el megáfono encima."""
    g = group("Conmutador", parent, (*CONMUTA, S), (0, 0, deg(GIRO_C)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(g, (sx * 0.44, sy * 0.16, 0.025), 0.045, 0.05, ink, 0.01, n=16)
    box(g, (0, 0, 0.2), (1.1, 0.5, 0.3), PORCELANA, 0.045)
    box(g, (0, -0.252, 0.19), (1.0, 0.02, 0.22), CARA, 0.012)
    for i in range(5):
        x = -0.38 + i * 0.19
        box(g, (x, -0.266, 0.155), (0.13, 0.02, 0.11), ink, 0.008)
        box(g, (x, -0.268, 0.255), (0.06, 0.016, 0.026), lit(mint if i in (1, 4) else CELESTE, 1.2), 0.005)
    box(g, (0, 0, 0.355), (1.02, 0.42, 0.02), CELESTE, 0.008)
    cyl(parent, (MEGA[0], MEGA[1], (S + 0.36 + MEGA[2]) / 2), 0.04, MEGA[2] - S - 0.36, brass(), 0.01, n=20)
    cyl(parent, (MEGA[0], MEGA[1], S + 0.375), 0.1, 0.03, brass(), 0.01, n=28)
    m = group("Megáfono", parent, MEGA)
    a = (0, -pi / 2, 0)  # de z a -x
    cyl(m, (-0.2, 0, 0), 0.075, 0.44, brass(), 0.01, a, n=48, top=0.2)
    cyl(m, (-0.45, 0, 0), 0.2, 0.08, brass(), 0.008, a, n=48, top=0.27)
    cyl(m, (-0.487, 0, 0), 0.235, 0.012, TINTA, 0.003, a, n=48)
    ring(m, (-0.49, 0, 0), 0.265, 0.02, brass(), rot=LADO)
    cyl(m, (0.07, 0, 0), 0.1, 0.13, AGUA_2, 0.02, a, n=32)
    box(m, (0.03, 0, -0.12), (0.07, 0.06, 0.2), AGUA_3, 0.018, (0, deg(12), 0))
    ondas = group("Ondas", m, (-0.52, 0, 0))
    for d, r in ((0.08, 0.2), (0.17, 0.27)):
        ring(ondas, (-d, 0, 0), r, 0.014, lit(ice, 1.0), rot=LADO)
    return m, ondas


def hacer_ficha(parent):
    """Ficha cian de identificación: disco con canto claro y un escudo pequeño en relieve."""
    ve = group("Ficha a la vista", parent)
    g = group("Ficha", ve)
    cyl(g, Z, 0.23, 0.07, lit(co, 0.6), 0.016, n=48)
    ring(g, (0, 0, 0.036), 0.185, 0.012, ice)
    box(g, (0, 0.025, 0.045), (0.15, 0.1, 0.03), CARA, 0.012)
    box(g, (0, -0.025, 0.045), (0.106, 0.106, 0.028), CARA, 0.01, (0, 0, pi / 4))
    return ve, g


def anima_conmutador(parent):
    m, ondas = hacer_conmutador(parent)
    alza = segun(pista((1, 0), (3, 16), (5, -14), (7, 5), (9, 0), (12, 0), (14, 16), (16, -14), (18, 5), (20, 0)),
                 tiembla((50, 56, 6)), tiembla((80, 86, 8)), tiembla((104, 110, 6)))
    graba(m, "rotation_euler", lambda f: (0, deg(ALZA_M + alza(f)), deg(RUMBO_M)))
    visible(ondas, (4, 7), (15, 18))
    salida, fin = boca(), ACCIONES["calla"][1]
    for x, sale in zip(FICHAS, SALEN):
        ve, ficha = hacer_ficha(parent)
        visible(ve, (sale, fin))
        toca, para = (x + 0.06, APOYO[0] - 0.3, S + 0.1), (x, *APOYO)
        vuelo = dict(valores_lanza(sale, sale + 5, salida, toca, 0.75))
        posa = pista((sale + 5, toca), (sale + 6, (x + 0.02, para[1] - 0.1, S + 0.25)), (sale + 7, para))

        def sitio(f, a=salida, v=vuelo, p=posa, s=sale):
            return a if f < s or f > fin else v[f] if f <= s + 5 else p(f)
        graba(ficha, "location", sitio)
        vuelta = segun(pista((sale, 60.0), (sale + 4, 400.0), (sale + 5, 372.0), (sale + 6, 426.0), (sale + 7, 420.0)),
                       60.0, 60.0, 60.0)
        graba(ficha, "rotation_euler", lambda f, v=vuelta: (deg(v(f)), 0, 0))
    # El cable de la impresora al conmutador, siempre puesto.
    line(parent, [(0.0, -0.18, S + 0.45), (0.33, -0.3, S + 0.42), (0.5, -0.66, S + 0.07), (0.75, -0.95, S + 0.08),
                  (0.76, -1.16, S + 0.2)], 0.036, TINTA, soft=True)


# La red, el lector y la salita -----------------------------------------------------------------------


def hacer_puerta(parent):
    """Puerta de la red: marco de porcelana, hoja verde agua con barra de latón y una portezuela en la hoja.
    Devuelve la portezuela ámbar, su versión cerrada del color de la hoja y las dos vallas."""
    g = group("Puerta de la red", parent, (*PUERTA, S), (0, 0, deg(GIRO_P)))
    box(g, (0, -0.06, 0.03), (1.62, 0.5, 0.06), CARA, 0.014)
    for s in (-1, 1):
        box(g, (s * 0.71, 0, 1.03), (0.16, 0.28, 2.02), PORCELANA, 0.04)
        box(g, (s * 0.465, 0, 1.0), (0.33, 0.1, 1.88), AGUA_2, 0.012)
    box(g, (0, 0, 1.485), (0.62, 0.1, 0.91), AGUA_2, 0.012)
    box(g, (0, 0, 2.09), (1.66, 0.34, 0.15), CELESTE, 0.045)
    # Lo que se ve al abrir: luz cian y tres cables.
    box(g, (0, 0.07, 0.55), (0.64, 0.03, 0.98), lit(co, 0.7), 0.006)
    for x in (-0.16, 0.0, 0.16):
        cyl(g, (x, 0.04, 0.55), 0.024, 0.94, CARA, 0.006, n=16)
    # Molduras, barra atravesada con sus soportes y dos tiradores.
    for s in (-1, 1):
        box(g, (s * 0.31, -0.056, 1.62), (0.5, 0.02, 0.46), AGUA, 0.012)
        box(g, (s * 0.52, -0.085, 1.22), (0.08, 0.08, 0.2), brass(), 0.016)
    box(g, (0, -0.105, 1.22), (1.24, 0.05, 0.1), brass(), 0.018)
    # Remate: tres nodos unidos.
    line(g, [(-0.28, 0, 2.23), (0, 0, 2.42), (0.28, 0, 2.23)], 0.022, brass())
    for x, z in ((-0.28, 2.24), (0, 2.42), (0.28, 2.24)):
        ball(g, (x, 0, z), 0.075, CELESTE, n=20)
    hojas = []
    for nombre, c in (("Portezuela ámbar", lit(amber, 0.5)), ("Portezuela", AGUA)):
        ve = group(nombre + " a la vista", g, (-0.3, -0.04, 0))
        h = group(nombre, ve)
        box(h, (0.3, 0, 0.55), (0.58, 0.06, 0.92), c, 0.02)
        ring(h, (0.48, -0.045, 0.55), 0.05, 0.014, brass(), rot=FRONT)
        for z in (0.28, 0.82):
            cyl(h, (0, -0.03, z), 0.026, 0.14, brass(), 0.006, n=16)
        hojas.append((ve, h))
    vallas = []
    ve = group("Vallas", g)
    visible(ve, tuple(ACCIONES["apunta"]))
    for s in (-1, 1):
        v = group("Valla", ve, (s * 0.72, -0.24, 0.0))
        cyl(v, (0, 0, 0.31), 0.045, 0.62, brass(), 0.01, n=20)
        cyl(v, (0, -VALLA + 0.03, 0.31), 0.035, 0.6, PORCELANA, 0.01, n=18)
        for z, c in ((0.2, PORCELANA), (0.52, amber)):
            box(v, (0, -VALLA / 2, z), (0.045, VALLA - 0.04, 0.07), c, 0.012)
        for i in range(3):
            box(v, (0, -0.16 - i * 0.15, 0.35), (0.03, 0.05, 0.36), PORCELANA, 0.01)
        vallas.append((s, v))
    return hojas, vallas


def anima_red(parent):
    ((ve_ambar, portezuela), (ve_agua, _)), vallas = hacer_puerta(parent)
    visible(ve_ambar, tuple(ACCIONES["reconoce"]), tuple(ACCIONES["apunta"]))
    visible(ve_agua, tuple(ACCIONES["calla"]), tuple(ACCIONES["invitados"]))
    graba(portezuela, "rotation_euler", lambda f: (0, 0, deg(abre(f))))
    for s, v in vallas:
        graba(v, "rotation_euler", lambda f, s=s: (0, 0, deg(-s * valla(f))))
    # El cable que sale del conmutador, sobre su eje, y el tramo fijo que llega a la puerta.
    red = gira((LARGO + 0.06, 0), HACIA_RED)
    a, b = (EJE[0] + red[0], EJE[1] + red[1]), en_puerta((0, -0.3, 0))
    line(parent, [(*a, S + 0.07), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, S + 0.06), (b[0], b[1], S + 0.08)], 0.036,
         CELESTE, soft=True)
    box(parent, (*a, S + 0.07), (0.17, 0.12, 0.14), CARA, 0.02, (0, 0, deg(HACIA_RED - 90)))
    cyl(parent, (EJE[0], EJE[1], S + 0.05), 0.12, 0.1, CARA, 0.016, n=32)
    c = group("Cable giratorio", parent, EJE)
    cyl(c, (0, 0, 0.0), 0.085, 0.09, brass(), 0.014, n=28)
    line(c, [Z, (0.18, 0, 0.09), (0.36, 0, 0.09), (LARGO - 0.14, 0, 0.02)], 0.055, CELESTE, soft=True)
    box(c, (LARGO - 0.09, 0, 0.0), (0.18, 0.15, 0.13), PORCELANA, 0.018)
    box(c, (LARGO - 0.015, 0, 0.0), (0.04, 0.08, 0.06), brass(), 0.008)
    sube = pista((62, 0), (66, 30), (69, -3), (70, 0))
    graba(c, "rotation_euler", lambda f: (0, deg(-sube(f)), deg(rumbo_cable(f))))
    # El pulso lila recorre los dos cables.
    ve = group("Pulso a la vista", parent)
    pulso = group("Pulso", ve)
    ball(pulso, Z, 0.09, lit(LILA, 2.2), n=20)
    ring(pulso, Z, 0.13, 0.014, ice, rot=(FRONT[0], 0, deg(CAMERA[2])))
    fin = gira((LARGO, 0), HACIA_SALITA)
    ruta = pista((80, (0.12, -0.2, S + 0.55)), (81, (0.36, -0.36, S + 0.4)), (82, (0.62, -0.85, S + 0.2)),
                 (83, (0.9, -1.2, S + 0.5)), (84, (EJE[0], EJE[1], S + 0.32)),
                 (86, (EJE[0] + fin[0], EJE[1] + fin[1], S + 0.2)))
    graba(pulso, "location", ruta)
    visible(ve, (80, 85))


def anima_lector(parent):
    """Lector que baja por un raíl de latón y barre la placa. Solo está en `reconoce`."""
    ve = group("Lector a la vista", parent)
    visible(ve, tuple(ACCIONES["reconoce"]))
    cyl(ve, (*RAIL, S + 0.03), 0.17, 0.06, CARA, 0.016, n=36)
    cyl(ve, (*RAIL, S + 1.35), 0.038, 2.66, brass(), 0.01, n=24)
    ball(ve, (*RAIL, S + 2.72), 0.06, brass(), n=20)
    g = group("Lector", ve, (*RAIL, LECTOR[0]))
    cyl(g, Z, 0.08, 0.2, CARA, 0.016, n=28)
    y = SITIO[1] - RAIL[1]
    box(g, (0, y / 2, 0), (0.08, -y, 0.08), brass(rims), 0.014)
    box(g, (0, y, 0), (0.26, 0.36, 0.38), PORCELANA, 0.05)
    box(g, (0, y, 0.2), (0.2, 0.28, 0.04), amber, 0.014)
    box(g, (-0.132, y, 0), (0.02, 0.28, 0.28), TINTA, 0.008)
    box(g, (0.04, y - 0.185, 0.04), (0.12, 0.02, 0.06), CELESTE, 0.008)
    graba(g, "location", lambda f: (*RAIL, lector(f)))
    haz = group("Haz a la vista", g, (0, y, 0))
    visible(haz, (43, 48))
    barre = group("Haz", haz)
    pared = SITIO[0] + W / 2 + 0.055 - RAIL[0]
    for dy in (-0.38, 0, 0.38):
        line(barre, [(-0.15, dy * 0.25, 0), (pared, dy, 0)], 0.009, lit(amber, 1.6))
    box(barre, (pared, 0, 0), (0.014, 0.8, 0.035), lit(amber, 2.2), 0.005)
    graba(barre, "location", segun(Z, pista((43, (0, 0, 0.14)), (46, (0, 0, -0.14)), (48, (0, 0, 0.1))), Z, Z))


def anima_salita(parent):
    """Salita aparte: tarima redonda, valla baja con un hueco para el cable, silla y farola. Solo en `invitados`."""
    ve = group("Salita", parent, (*SALITA, S))
    visible(ve, tuple(ACCIONES["invitados"]))
    cyl(ve, (0, 0, 0.03), RADIO_S, 0.06, GRIS_2, 0.016, n=72)
    apagada = group("Suelo apagado", ve)
    cyl(apagada, (0, 0, 0.065), RADIO_S - 0.05, 0.02, GRIS, 0.004, n=72)
    encendida = group("Suelo lila", ve)
    cyl(encendida, (0, 0, 0.068), RADIO_S - 0.05, 0.026, lit(LILA, 0.8), 0.004, n=72)
    hueco = deg(HACIA_SALITA + 180)
    a0, a1 = hueco + deg(26), hueco + deg(334)
    for z in (0.2, 0.36):
        ring(ve, (0, 0, z), RADIO_S - 0.03, 0.018, PORCELANA, a0=a0, a1=a1)
    for i in range(9):
        t = a0 + (a1 - a0) * i / 8
        cyl(ve, ((RADIO_S - 0.03) * cos(t), (RADIO_S - 0.03) * sin(t), 0.22), 0.024, 0.36, PORCELANA, 0.008, n=14)
    # Farola con globo gris y su gemelo lila.
    x, y = gira((0.0, 0.42), CAMERA[2] - 16)
    cyl(ve, (x, y, 0.5), 0.022, 0.88, brass(), 0.006, n=16)
    ball(ve, (x, y, 1.02), 0.1, GRIS, n=24)
    globo = group("Globo lila", ve, (x, y, 1.02))
    ball(globo, Z, 0.115, lit(LILA, 2.0), n=24)
    for luz in (encendida, globo):
        visible(luz, (72, 90))
    silla = group("Silla", ve, (0, -0.02, 0.08))
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(silla, (sx * 0.13, sy * 0.12, 0.13), 0.02, 0.26, brass(rims), 0.005, n=12)
        cyl(silla, (sx * 0.13, 0.14, 0.44), 0.018, 0.36, brass(rims), 0.005, n=12)
    box(silla, (0, 0, 0.28), (0.36, 0.34, 0.05), LILA_2, 0.02)
    box(silla, (0, 0.14, 0.54), (0.36, 0.045, 0.22), LILA_2, 0.02)
    salto = pista((71, 0), (74, 0.2), (76, 0), (77, 0.05), (78, 0))
    gira_silla = curva(71, 79, -50.0, 28.0, previo=0.08, pasa=0.1)
    graba(silla, "location", segun((0, -0.02, 0.08), (0, -0.02, 0.08), lambda f: (0, -0.02, 0.08 + salto(f)),
                                   (0, -0.02, 0.08)))
    graba(silla, "rotation_euler", segun(Z, Z, lambda f: (0, 0, deg(gira_silla(f))), Z))


# La libreta ------------------------------------------------------------------------------------------


def hacer_apunte(par, cual):
    """Ficha marfil con su dibujo: una impresora, una interrogación o una cinta estrecha. Origen: su canto de abajo."""
    box(par, (0, 0, 0.23), (0.42, 0.04, 0.46), PORCELANA, 0.018)
    if cual == 0:
        box(par, (0, -0.03, 0.22), (0.3, 0.03, 0.15), BEIS_2, 0.012)
        box(par, (0, -0.03, 0.335), (0.19, 0.02, 0.11), AGUA, 0.004)
        box(par, (0, -0.048, 0.21), (0.21, 0.012, 0.03), TINTA, 0.003)
        box(par, (0, -0.04, 0.12), (0.19, 0.02, 0.09), AGUA, 0.004)
    elif cual == 1:
        ring(par, (0, -0.035, 0.3), 0.078, 0.022, AGUA_3, a0=-pi / 2, a1=pi * 0.95, rot=FRONT)
        box(par, (0, -0.035, 0.195), (0.044, 0.04, 0.07), AGUA_3, 0.012)
        ball(par, (0, -0.035, 0.1), 0.031, AGUA_3, n=16)
    else:
        box(par, (0, -0.03, 0.23), (0.075, 0.03, 0.4), lit(amber, 0.5), 0.01)
        for s in (-1, 1):
            box(par, (s * 0.11, -0.028, 0.23), (0.022, 0.02, 0.36), GRIS, 0.004)


def anima_libreta(parent, giro):
    ve = group("Libreta a la vista", parent, (*frente(LIBRETA), S + 0.07), (0, 0, deg(giro)))
    visible(ve, tuple(ACCIONES["apunta"]))
    box(ve, (0, 0.42, 0.24), (0.6, 0.05, 0.6), AGUA_3, 0.016)  # pie trasero
    recostada = (deg(RECUESTA), 0, 0)
    g = group("Libreta", ve, Z, recostada)
    golpes = [golpe(a, a + 6) for a in CAEN]
    vibra = tiembla((97, 101, 2.5), (golpes[0], golpes[0] + 4, 2), (golpes[2], golpes[2] + 4, 2))
    graba(g, "rotation_euler", lambda f: (deg(RECUESTA + abs(vibra(f))), 0, 0))
    box(g, (0, 0.03, 0.55), (1.58, 0.05, 1.16), AGUA_3, 0.02)
    box(g, (0, -0.02, 0.55), (1.48, 0.06, 1.08), MARFIL, 0.012)
    box(g, (0, -0.08, -0.02), (1.58, 0.18, 0.05), AGUA_3, 0.016)
    for x in (-0.245, 0.245):
        box(g, (x, -0.054, 0.5), (0.018, 0.012, 0.92), AGUA_2, 0.003)
    for x in COLUMNAS:
        box(g, (x, -0.054, 0.88), (0.36, 0.014, 0.09), AGUA, 0.005)
        for z in (0.12, 0.2):
            box(g, (x, -0.053, z), (0.34, 0.01, 0.016), CREMA, 0.003)
    for i in range(8):
        ring(g, (-0.63 + i * 0.18, -0.01, 1.12), 0.055, 0.013, brass(), rot=LADO)
    t = group("Tapa de la libreta", g, (0, -0.07, 1.12))
    box(t, (0, 0, -0.54), (1.5, 0.035, 1.06), AGUA_2, 0.014)
    box(t, (0, -0.022, -0.5), (0.8, 0.02, 0.34), MARFIL, 0.01)
    for z, w in ((-0.44, 0.56), (-0.55, 0.4)):
        box(t, (0, -0.036, z), (w, 0.012, 0.04), AGUA_3, 0.004)
    graba(t, "rotation_euler", lambda f: (deg(tapa(f)), 0, 0))
    for i, (x, sale) in enumerate(zip(COLUMNAS, CAEN)):
        fuera = group("Apunte a la vista", g)
        visible(fuera, (sale, FIN))
        a = group("Apunte", fuera)
        hacer_apunte(a, i)
        aire, sitio = (x, -0.34, 1.9), (x, -0.085, 0.26)
        sitios, formas = (dict(v) for v in valores_cae(sale, sale + 6, aire, sitio))
        graba(a, "location", lambda f, v=sitios, s=sale, a=aire, b=sitio: a if f < s else v.get(f, b))
        graba(a, "scale", lambda f, v=formas: v.get(f, (1, 1, 1)))


def anima_planta(parent):
    """Planta a la izquierda, que se mueve con cada golpe."""
    m = group("Planta", parent, (-2.45, -1.15, S))
    cyl(m, (0, 0, 0.17), 0.14, 0.34, BARRO, 0.025, top=0.2)
    ring(m, (0, 0, 0.32), 0.2, 0.018, BARRO)
    cyl(m, (0, 0, 0.33), 0.17, 0.02, "#4b3226", 0.004)
    mata = group("Mata", m, (0, 0, 0.33))
    ramas = ((100, 8, 0.85), (200, 20, 0.7), (20, 16, 0.66), (260, 26, 0.5), (310, 18, 0.76), (150, 12, 0.6))
    for i, (g, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.18), HOJA if i % 2 else HOJA_2, n=16)
    aire = tiembla((9, 15, 5), (20, 27, 5), (38, 45, 4), (66, 73, 4), (80, 87, 4), (93, 101, 7), (104, 110, 4))
    graba(mata, "rotation_euler", lambda f: (deg(aire(f)), deg(aire(f) * 0.6), 0))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    anima_impresora(parent)
    anima_conmutador(parent)
    anima_red(parent)
    anima_lector(parent)
    anima_salita(parent)
    anima_libreta(parent, cfg.get("angle", CAMERA[2]))
    anima_planta(parent)
    return dict(ACCIONES)
