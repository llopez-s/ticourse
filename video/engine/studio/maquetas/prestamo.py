"""La dirección prestada y su historial: una dirección no es un equipo, se presta y vuelve.

Un mostrador de madera de cereza con un arco del que cuelga una etiqueta de llave ámbar gigante, con ojal de latón y
ocho cuentas en relieve: la dirección. A los lados, dos portátiles, uno de canto cian y otro de canto lila, cada uno con
una pinza de latón en la tapa y un cuadrado de su color. En el centro, un reloj de arena marca el plazo del préstamo.
Detrás espera un libro de registro grande. Alrededor, una planta, una taza, un timbre y una pluma en su tintero.

- `presta`: la etiqueta vuela al portátil cian; se acaba la arena, el reloj se da la vuelta y la etiqueta vuelve al
  gancho; después vuela al portátil lila.
- `historial`: el libro pasa bajo el arco hasta el atril de delante, se abre y la pluma escribe dos renglones: un
  cuadrado con el color del equipo y una barra entre dos muescas, desde y hasta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  presta      1 la etiqueta toma impulso y vuela a la pinza del cian (llega en 9), que se enciende    reposo 12-13
             13 el reloj da la vuelta (19) y la etiqueta vuelve al gancho (22)                        reposo 24-25
             25 vuela a la pinza del lila (llega en 32), que se enciende                              reposo 33-36
  historial  37 el libro se agacha y salta bajo el arco hasta el atril (llega en 45)                  reposo 47-48
             48 se abre la tapa, pasa una hoja y la pluma sale del tintero                            reposo 57
             57 primer renglón: cuadrado cian (58), desde (60), barra y hasta (62)                    reposo 63-64
             64 segundo renglón: cuadrado lila (65), desde (67), barra y hasta (69)                   reposo 69-72
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, group, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.35, 10, 17)
ACCIONES = dict(presta=[1, 36], historial=[37, 72])
# La etiqueta en lo alto de cada vuelo, el libro en el aire y la tapa a medio abrir.
EXTREMOS = [6, 16, 18, 29, 41, 51]
# La etiqueta, en el lila; el libro, abierto; los renglones, escritos.
LATE_ANCHORS = {"presta": 32, "libro": 57, "historial": 69}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "etiqueta": (0.0, -0.2, 2.28),  # entre las cuentas, colgada del gancho (1-3 y 22-26)
    "gancho": (0.0, -0.18, 3.2),  # el gancho del arco (siempre)
    "equipo1": (-1.5866, 0.3682, 1.36),  # pantalla del cian (siempre)
    "equipo2": (1.5426, 0.3605, 1.36),  # pantalla del lila (siempre)
    "arena": (0.0, -0.36, 1.28),  # cuello del reloj (siempre)
    "libro": (-0.72, -1.2324, 1.0199),  # página izquierda, entre los dos cuadrados (55-72)
    "presta": (1.5082, 0.4384, 2.443),  # la etiqueta en el portátil lila (32-72)
    "historial": (0.74, -1.2324, 1.0199),  # página derecha, entre las dos barras (69-72)
    "foco": (0.0, -0.1, 1.85),  # el canto de abajo de la etiqueta colgada
}

S = 0.35  # suelo: la tapa de la peana
FIN = 72
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
PRESTA = ACCIONES["presta"]

CEREZA, CEREZA_2, CEREZA_3 = "#8f2c36", "#6b1f2a", "#a5434a"
AMBAR, AMBAR_2 = "#f0a02c", "#d27f1c"
LILA, LILA_2 = "#a98bf2", "#7a5cd0"
CIAN = co
PAPEL, PAPEL_2, RAYA = "#f8efd9", "#e6d8b8", "#d3c4a2"
TAPA, TINTA = "#1f4d4a", "#3b2530"
ARENA = "#f2c66b"
GRIS = "#5d7186"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"
TIERRA = "#5f3519"
PLUMA_1, PLUMA_2 = "#2f9488", "#4fb5a5"

MESA = 0.9  # tapa del mostrador
GANCHO = (0.0, -0.14, 3.08)  # donde cuelga el ojal
BAJO = 1.3  # del ojal al canto de abajo de la etiqueta
LX, LY = 1.62, 0.05  # portátiles
GIROS = {-1: -6.0, 1: 14.0}  # cada uno mira un poco hacia el centro de la escena
TAPA_L, INCL_L = 0.74, 12.0
RELOJ = (0.0, -0.36)
RELOJ_H = 0.76
# Libro: ancho y alto de una página, grueso de cada mitad e inclinación atrás y en el atril.
PW, PH, PG = 1.46, 1.3, 0.1
ATRAS, ATRIL = 80.0, 50.0
LIBRO_0 = (-PW / 2, 0.98, MESA + 0.03)
LIBRO_1 = (0.0, -1.58, 0.45)
RENGLON = (0.9, 0.42)  # alto de cada renglón en la página
TRAMOS = ((0.16, 0.66), (0.82, 1.32))  # desde y hasta de cada préstamo: el segundo empieza después
TINTERO = (0.92, -0.52, MESA)


# Movimiento, sin Blender -----------------------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def curva(*valores):
    """Une listas [(pose, valor)] de `gestos` en una función de la pose; entre dos, se queda en el último valor."""
    tabla = {f: v for lista in valores for f, v in lista}
    poses = sorted(tabla)
    return lambda f: tabla[max((p for p in poses if p <= f), default=poses[0])]


def gira(x, y, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return x * c - y * s, x * s + y * c


def en_portatil(lado, x, y, z):
    dx, dy = gira(x, y, GIROS[lado])
    return lado * LX + dx, LY + dy, MESA + z


def pinza(lado):
    """Fondo de la pinza de la tapa, donde se apoya la etiqueta."""
    a = deg(INCL_L)
    return en_portatil(lado, 0, 0.3 + (TAPA_L + 0.04) * sin(a), 0.08 + (TAPA_L + 0.04) * cos(a))


def en_libro(x, y, z):
    """Un punto del libro ya posado y abierto (x hacia la página derecha, y hacia arriba, z hacia quien lee)."""
    a = deg(ATRIL)
    return LIBRO_1[0] + x, LIBRO_1[1] + y * cos(a) - z * sin(a), LIBRO_1[2] + y * sin(a) + z * cos(a)


# Vuelos de la etiqueta: (salida, llegada, de dónde, a dónde). El sitio es el del ojal.
POSADA = {lado: (*pinza(lado)[:2], pinza(lado)[2] + BAJO) for lado in (-1, 1)}
VUELOS = ((3, 9, GANCHO, POSADA[-1]), (15, 22, POSADA[-1], GANCHO), (26, 32, GANCHO, POSADA[1]))


def _vuelo(a, b, p, q):
    """En arco hacia la cámara, por delante de los postes del arco, con un poco de altura."""
    salida = []
    for f in range(a, b + 1):
        t = suave((f - a) / (b - a))
        x, y, z = mezcla(p, q, t)
        k = 4 * t * (1 - t)
        salida.append((f, (x, y - 0.62 * k, z + 0.16 * k)))
    return salida


OJAL = curva([(1, GANCHO)], *(_vuelo(*v) for v in VUELOS))
# Ladeo: impulso, vuelo con el pie rezagado y asiento. En la pinza pivota por abajo; en el gancho, por el ojal.
LADEA = curva([(1, 0.0), (2, -7.0), (3, -10.0), (4, -18.0), (5, -26.0), (6, -22.0), (7, -10.0), (8, 4.0)],
              valores_sacude(9, 13, 6),
              [(14, -4.0), (15, -6.0), (16, 8.0), (17, 20.0), (18, 26.0), (19, 18.0), (20, 6.0), (21, -6.0),
               (22, -12.0), (23, 5.0), (24, 0.0)],
              [(25, 5.0), (26, 10.0), (27, 18.0), (28, 26.0), (29, 23.0), (30, 12.0), (31, -4.0), (32, 0.0)])
# El gancho cede cuando la etiqueta se va y cuando vuelve.
CEDE = curva([(1, 0.0)], [(2, 1.5), (3, 2.5)], valores_sacude(4, 9, 4),
             [(22, 3.5), (23, -1.5), (24, 0.0)], [(25, 1.5), (26, 2.5)], valores_sacude(27, 32, 4))
GUINA = pista((1, 0.0), (3, 0.0), (6, 28.0), (9, GIROS[-1]), (15, GIROS[-1]), (18, -28.0), (22, 0.0), (26, 0.0),
              (29, -28.0), (32, GIROS[1]))
APOYADA = [(9, 15), (32, 36)]


def etiqueta(f):
    """(sitio del ojal, ladeo, guiñada). En `historial` sigue en el portátil lila."""
    if f > PRESTA[1]:
        return POSADA[1], 0.0, GIROS[1]
    x, y, z = OJAL(f)
    a = LADEA(f)
    if any(p <= f <= q for p, q in APOYADA):  # el canto de abajo no se mueve de la pinza
        dx, dy = gira(-BAJO * sin(deg(-a)), 0, GUINA(f))
        x, y, z = x + dx, y + dy, z - BAJO * (1 - cos(deg(a)))
    return (x, y, z), a, GUINA(f)


# Libro: bisagra (canto de abajo del lomo), inclinación, tapa y hoja suelta.
ATRAS_L = (LIBRO_0[0], LIBRO_0[1] + 0.05, LIBRO_0[2])
LIBRO = curva([(37, LIBRO_0), (38, (LIBRO_0[0], LIBRO_0[1] + 0.03, LIBRO_0[2])), (39, ATRAS_L)],
              valores_lanza(39, 45, ATRAS_L, (LIBRO_0[0], *LIBRO_1[1:]), 1.02),
              [(f, (LIBRO_0[0] * (1 - suave((f - 48) / 6)), *LIBRO_1[1:])) for f in range(48, 55)])
INCLINA = pista((37, ATRAS), (39, ATRAS + 7), (42, 63.0), (45, ATRIL - 4), (46, ATRIL + 2), (47, ATRIL))
CUBIERTA = pista((37, 180.0), (48, 180.0), (49, 186.0), (54, -4.0), (55, 0.0))
HOJA_S = pista((37, 0.0), (51, 0.0), (56, 180.0), (57, 180.0))

# Reloj de arena.
VUELTA = curva([(1, 0.0)], valores_gesto(13, 20, 0.0, 180.0, previo=0.05, pasa=0.07), [(37, 0.0)])
SALTA = pista((1, 0.0), (13, 0.0), (14, -0.03), (16, 0.17), (18, 0.17), (20, 0.0), (44, 0.0), (45, 0.0), (46, 0.06),
              (47, 0.0))

# Pluma: (punta, inclinación). Descansa en el tintero y sigue cada trazo.
REPOSO = (TINTERO[0], TINTERO[1], MESA + 0.16)


def _traza(x, fila, alza=0.02):
    return en_libro(x, RENGLON[fila], PG + alza)


PLUMA = pista((37, REPOSO), (50, REPOSO), (53, (0.7, -0.95, 1.75)), (56, _traza(-0.72, 0, 0.25)),
              (57, _traza(-0.72, 0, 0.25)), (58, _traza(-0.72, 0)), (60, _traza(TRAMOS[0][0], 0)),
              (62, _traza(TRAMOS[0][1], 0)),
              (63, _traza(TRAMOS[0][1] + 0.1, 0, 0.22)), (64, _traza(TRAMOS[0][1] + 0.1, 0, 0.22)),
              (65, _traza(-0.72, 1)), (67, _traza(TRAMOS[1][0], 1)), (69, _traza(1.4, 1, 0.12)))
TUMBA = pista((37, (0, 8)), (50, (0, 8)), (53, (-18, 34)), (57, (-14, 30)), (58, (-14, 22)), (60, (-14, 36)),
              (62, (-14, 26)), (63, (-14, 32)), (64, (-14, 32)), (65, (-14, 20)), (67, (-14, 36)), (69, (-14, 30)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, z = GANCHO
    lx, ly, lz = POSADA[1]
    sitios = dict(
        etiqueta=(x, y - 0.06, z - 0.8),  # entre las cuentas, colgada del gancho (1-3 y 22-26)
        gancho=(x, y - 0.04, z + 0.12),  # el gancho del arco (siempre)
        equipo1=en_portatil(-1, 0, 0.32, 0.46),  # pantalla del cian (siempre)
        equipo2=en_portatil(1, 0, 0.32, 0.46),  # pantalla del lila (siempre)
        arena=(*RELOJ, MESA + RELOJ_H / 2),  # cuello del reloj (siempre)
        libro=en_libro(-0.72, 0.66, PG),  # página izquierda, entre los dos cuadrados (55-72)
        presta=(lx, ly - 0.06, lz - 0.6),  # la etiqueta en el portátil lila (32-72)
        historial=en_libro(0.74, 0.66, PG),  # página derecha, entre las dos barras (69-72)
        foco=(0.0, -0.1, 1.85),  # el canto de abajo de la etiqueta colgada
    )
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def llena(ob, nivel):
    """Escala un montón de arena con su nivel (0-1); vacío, se esconde."""
    graba(ob, "scale", lambda f: (nivel(f),) * 3 if nivel(f) > 0.04 else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_mostrador(esc):
    """Mostrador de cereza con plafones, cajones con tirador, zócalo de latón y atril inclinado delante."""
    alto = MESA - S
    box(esc, (0, 0, S + 0.04), (4.44, 1.5, 0.08), CEREZA_2, 0.02)
    box(esc, (0, 0, S + 0.095), (4.42, 1.48, 0.03), brass(), 0.01)
    box(esc, (0, 0, S + alto / 2), (4.36, 1.42, alto - 0.08), CEREZA, 0.03)
    box(esc, (0, 0, MESA - 0.035), (4.6, 1.62, 0.07), CEREZA_3, 0.028)
    box(esc, (0, -0.815, MESA - 0.035), (4.5, 0.02, 0.022), brass(), 0.006)
    for x in (-1.92, 1.92):
        box(esc, (x, -0.72, S + 0.29), (0.42, 0.03, 0.34), CEREZA_2, 0.02)
        box(esc, (x, -0.735, S + 0.29), (0.34, 0.03, 0.26), CEREZA_3, 0.018)
        ball(esc, (x, -0.77, S + 0.29), 0.035, brass(), n=16)
    for z in (S + 0.2, S + 0.39):  # cajones del costado visible
        box(esc, (2.19, 0, z), (0.03, 1.1, 0.15), CEREZA_3, 0.012)
        box(esc, (2.215, 0, z), (0.03, 0.3, 0.03), brass(), 0.01)
    # Atril: tablero inclinado con labio de latón y dos patas.
    g = group("Atril", esc, LIBRO_1, (deg(ATRIL), 0, 0))
    box(g, (0, 0.36, -0.06), (3.1, 0.8, 0.07), CEREZA_2, 0.02)
    box(g, (0, 0.38, -0.022), (2.7, 0.6, 0.014), brass(), 0.004)  # vade verde con filo de latón
    box(g, (0, 0.38, -0.018), (2.64, 0.54, 0.016), TAPA, 0.004)
    box(g, (0, -0.03, 0.0), (3.1, 0.05, 0.19), brass(), 0.016)
    for x in (-1.2, 1.2):
        box(esc, (x, -1.05, S + 0.17), (0.12, 0.62, 0.34), CEREZA_2, 0.025)
    # Atril de atrás, donde espera el libro.
    box(esc, (0, 1.02, S + 0.28), (1.7, 0.4, 0.56), CEREZA_2, 0.03)
    box(esc, (0, 1.02, MESA + 0.005), (1.76, 0.46, 0.04), brass(), 0.012)


def hacer_arco(esc):
    """Arco de cereza con remates, zapatas y el gancho de latón. Devuelve el gancho, que cede con el peso."""
    y = 0.3
    for s in (-1, 1):
        box(esc, (s * 0.9, y, (MESA + 3.3) / 2), (0.13, 0.13, 3.3 - MESA), CEREZA, 0.03)
        box(esc, (s * 0.9, y, MESA + 0.05), (0.24, 0.24, 0.1), brass(), 0.025)
        box(esc, (s * 0.9, y - 0.072, 2.1), (0.035, 0.02, 1.9), CEREZA_3, 0.006)
        line(esc, [(s * 0.84, y, 2.92), (s * 0.7, y, 3.14), (s * 0.5, y, 3.26)], 0.035, CEREZA_2, soft=True)
        ball(esc, (s * 0.9, y, 3.49), 0.065, brass(), n=20)
    box(esc, (0, y, 3.36), (2.1, 0.2, 0.14), CEREZA, 0.035)
    box(esc, (0, y, 3.435), (1.9, 0.16, 0.03), brass(), 0.01)
    g = group("Gancho", esc, (0, 0, 3.36))
    box(g, (0, y - 0.11, 0), (0.24, 0.03, 0.12), brass(), 0.014)
    x, gy, gz = 0, GANCHO[1], GANCHO[2] - 3.36
    line(g, [(x, y - 0.1, 0.0), (x, gy + 0.14, 0.0), (x, gy + 0.09, gz + 0.05), (x, gy + 0.03, gz - 0.055),
             (x, gy - 0.06, gz - 0.05), (x, gy - 0.11, gz + 0.04)], 0.026, brass(rims), soft=True)
    ball(g, (x, gy - 0.11, gz + 0.055), 0.036, brass(), n=16)
    return g


def hacer_etiqueta(esc):
    """La etiqueta de llave: dos capas de ámbar, ojal de latón, cordel y ocho cuentas en cuatro parejas."""
    g = group("Etiqueta", esc, GANCHO)
    cuerpo, pico = 1.0, 0.64
    box(g, (0, 0, -BAJO + cuerpo / 2), (0.9, 0.1, cuerpo), AMBAR_2, 0.045)
    box(g, (0, 0, -0.27), (pico, 0.096, pico), AMBAR_2, 0.05, (0, pi / 4, 0))
    for s in (-1, 1):  # las dos caras: vuela y gira
        box(g, (0, s * 0.03, -BAJO + cuerpo / 2 + 0.02), (0.8, 0.07, cuerpo - 0.12), AMBAR, 0.03)
        box(g, (0, s * 0.03, -0.29), (pico - 0.08, 0.066, pico - 0.08), AMBAR, 0.03, (0, pi / 4, 0))
        ring(g, (0, s * 0.06, 0), 0.105, 0.032, brass(), rot=FRONT)
    cyl(g, (0, 0, 0.0), 0.085, 0.108, TINTA, 0.004, FRONT, n=28)
    for i in range(8):
        x, z = -0.19 + 0.38 * (i % 2), -0.41 - 0.225 * (i // 2)
        cyl(g, (x, -0.066, z), 0.098, 0.02, brass(), 0.006, FRONT, n=28)
        ball(g, (x, -0.08, z), (0.078, 0.055, 0.078), PORCELANA, n=20)
    for k in range(3):
        box(g, (0, -0.067, -0.5225 - 0.225 * k), (0.62, 0.014, 0.018), AMBAR_2, 0.005)
    return g


def hacer_portatil(esc, lado):
    """Portátil de porcelana con el canto de su color, pinza de latón en la tapa y un cuadrado de su color.
    Devuelve el que se mece y las pantallas."""
    color, oscuro = (CIAN, "#238e9c") if lado < 0 else (LILA, LILA_2)
    g = group("Portátil", esc, (lado * LX, LY, MESA), (0, 0, deg(GIROS[lado])))
    box(g, (0, -0.02, 0.018), (1.16, 0.74, 0.035), color, 0.014)
    box(g, (0, -0.02, 0.055), (1.12, 0.7, 0.05), PORCELANA, 0.02)
    for f in range(3):
        box(g, (0, 0.14 - f * 0.11, 0.085), (0.92, 0.08, 0.014), oscuro, 0.004)
    box(g, (0, -0.25, 0.083), (0.28, 0.13, 0.01), rims, 0.004)
    for x in (-0.36, 0.36):
        cyl(g, (x, 0.3, 0.08), 0.03, 0.2, brass(rims), 0.008, (0, pi / 2, 0), n=16)
    t = group("Tapa del portátil", g, (0, 0.3, 0.08), (deg(-INCL_L), 0, 0))
    box(t, (0, 0.012, TAPA_L / 2), (1.18, 0.055, TAPA_L), color, 0.03)
    box(t, (0, -0.018, TAPA_L / 2), (1.06, 0.03, TAPA_L - 0.1), PORCELANA, 0.018)
    pantallas = {}
    for nombre, tono in (("gris", GRIS), ("menta", lit(mint, 0.85))):
        p = group("Pantalla " + nombre, t)
        box(p, (0, -0.036, TAPA_L / 2), (0.98, 0.014, TAPA_L - 0.17), tono, 0.016)
        pantallas[nombre] = p
    box(t, (0, -0.048, TAPA_L / 2), (0.32, 0.016, 0.32), PORCELANA, 0.03)
    box(t, (0, -0.058, TAPA_L / 2), (0.24, 0.016, 0.24), lit(color, 0.5), 0.022)
    # Pinza: dos mordazas y un fondo.
    for y in (-0.085, 0.085):
        box(t, (0, y, TAPA_L + 0.055), (0.4, 0.03, 0.13), brass(), 0.012)
    box(t, (0, 0, TAPA_L + 0.012), (0.4, 0.17, 0.035), brass(), 0.012)
    return g, pantallas


def hacer_reloj(esc):
    """Reloj de arena sin vidrio: los cantos claros dibujan las ampollas. Gira por su centro.
    Devuelve (quien salta, quien gira, montones y colgantes de cada ampolla, hilo)."""
    va = group("Reloj de arena", esc, (*RELOJ, MESA))
    r = group("Reloj que gira", va, (0, 0, RELOJ_H / 2))
    m = RELOJ_H / 2
    for s in (-1, 1):
        cyl(r, (0, 0, s * (m - 0.03)), 0.29, 0.06, brass(), 0.018, n=44)
        cyl(r, (0, 0, s * (m - 0.068)), 0.25, 0.02, CEREZA_2, 0.006, n=44)
        ring(r, (0, 0, s * 0.2), 0.205, 0.01, PORCELANA)
    perfil = [(0.17, 0.31), (0.205, 0.22), (0.16, 0.11), (0.05, 0.02), (0.05, -0.02), (0.16, -0.11), (0.205, -0.22),
              (0.17, -0.31)]
    for a in (0, 90, 180, 270):
        c, d = cos(deg(a + 20)), sin(deg(a + 20))
        line(r, [(q * c, q * d, z) for q, z in perfil], 0.011, PORCELANA, soft=True)
    for a in (55, 145, 235, 325):
        cyl(r, (0.245 * cos(deg(a)), 0.245 * sin(deg(a)), 0), 0.018, RELOJ_H - 0.1, brass(), 0.005, n=14)
    ring(r, Z, 0.045, 0.018, brass())
    color, arena = lit(ARENA, 0.4), {}
    for s in (-1, 1):  # el montón se apoya en la tapa; el colgante, en el cuello
        monton = group("Montón de arena", r, (0, 0, s * (m - 0.08)))
        cyl(monton, (0, 0, -s * 0.12), 0.18, 0.24, color, 0.02, Z if s < 0 else (pi, 0, 0), n=32, top=0.05)
        cuelga = group("Arena que baja", r, (0, 0, s * 0.03))
        cyl(cuelga, (0, 0, s * 0.12), 0.18, 0.24, color, 0.02, Z if s < 0 else (pi, 0, 0), n=32, top=0.03)
        arena[s] = (monton, cuelga)
    hilo = group("Hilo de arena", r)
    cyl(hilo, Z, 0.013, 0.42, color, 0.002, n=10)
    return va, r, arena, hilo


def hacer_libro(esc):
    """Libro de registro. Origen en el canto de abajo del lomo; x hacia la página derecha, z hacia quien lee.
    Devuelve (libro, tapa con la mitad izquierda, hoja suelta)."""
    g = group("Libro", esc, LIBRO_0, (deg(ATRAS), 0, 0))
    box(g, (PW / 2 + 0.02, PH / 2, 0.012), (PW + 0.08, PH + 0.08, 0.03), TAPA, 0.012)
    box(g, (PW / 2, PH / 2, 0.06), (PW, PH, 0.07), PAPEL_2, 0.012)
    box(g, (PW / 2, PH / 2, PG - 0.003), (PW - 0.03, PH - 0.03, 0.012), PAPEL, 0.004)
    box(g, (0, PH / 2, 0.02), (0.14, PH + 0.08, 0.05), CEREZA_2, 0.02)
    izq = group("Mitad izquierda", g, (0, 0, PG + 0.008), (0, pi, 0))
    box(izq, (-PW / 2 - 0.02, PH / 2, -PG + 0.004), (PW + 0.08, PH + 0.08, 0.03), TAPA, 0.012)
    box(izq, (-PW / 2, PH / 2, -0.048), (PW, PH, 0.07), PAPEL_2, 0.012)
    box(izq, (-PW / 2, PH / 2, -0.011), (PW - 0.03, PH - 0.03, 0.012), PAPEL, 0.004)
    # Cubierta: marco, medallón con la silueta de una etiqueta y cantoneras.
    y = PH / 2
    box(izq, (-PW / 2, y, -PG - 0.016), (1.02, 0.86, 0.014), brass(), 0.004)
    box(izq, (-PW / 2, y, -PG - 0.022), (0.96, 0.8, 0.014), TAPA, 0.004)
    box(izq, (-PW / 2, y - 0.06, -PG - 0.034), (0.3, 0.36, 0.02), AMBAR, 0.02)
    box(izq, (-PW / 2, y + 0.12, -PG - 0.034), (0.212, 0.212, 0.019), AMBAR, 0.02, (0, 0, pi / 4))
    cyl(izq, (-PW / 2, y + 0.17, -PG - 0.046), 0.032, 0.012, TINTA, 0.003, n=18)
    for sx in (-0.07, 0.07):
        for sy in (-0.16, -0.05):
            ball(izq, (-PW / 2 + sx, y + sy, -PG - 0.046), 0.026, PORCELANA, n=12)
    for x in (-0.1, -PW + 0.05):
        for yy in (0.06, PH - 0.06):
            box(izq, (x, yy, -PG - 0.014), (0.17, 0.17, 0.02), brass(), 0.006)
    # Rayado de las dos páginas y cabeceras de columna, sin letras.
    for par, s, z in ((g, 1, PG + 0.005), (izq, -1, -0.004)):
        box(par, (s * PW / 2, PH - 0.13, z), (PW - 0.24, 0.05, 0.006), CEREZA_3, 0.002)
        for yy in (0.66, 0.18):
            box(par, (s * PW / 2, yy, z), (PW - 0.2, 0.012, 0.004), RAYA, 0.001)
    hoja = group("Hoja suelta", g, (0, 0, PG + 0.012))
    box(hoja, (PW / 2, PH / 2, 0), (PW - 0.05, PH - 0.05, 0.006), PAPEL, 0.002)
    for y in (0.66, 0.18):  # el mismo rayado que la página, por las dos caras
        for s in (-1, 1):
            box(hoja, (PW / 2, y, s * 0.004), (PW - 0.2, 0.012, 0.004), RAYA, 0.001)
    return g, izq, hoja


def hacer_renglones(libro):
    """Los dos préstamos escritos sobre el libro abierto. Devuelve [(cuadrado, desde, barra, hasta)] por renglón."""
    z, filas = PG + 0.022, []
    for y, (x0, x1), color in zip(RENGLON, TRAMOS, (CIAN, LILA)):
        cuadro = group("Equipo", libro, (-0.72, y, z))
        box(cuadro, Z, (0.36, 0.36, 0.03), TINTA, 0.03)
        box(cuadro, (0, 0, 0.012), (0.29, 0.29, 0.03), lit(color, 0.55), 0.024)
        muescas = []
        for x in (x0, x1):
            m = group("Muesca", libro, (x, y, z))
            box(m, Z, (0.075, 0.36, 0.045), TINTA, 0.02)
            for s in (-1, 1):
                box(m, (0, s * 0.18, 0.004), (0.15, 0.045, 0.045), brass(), 0.014)
            muescas.append(m)
        barra = group("Préstamo", libro, (x0, y, z))
        box(barra, ((x1 - x0) / 2, 0, 0), (x1 - x0, 0.17, 0.026), lit(color, 0.55), 0.01)
        filas.append((cuadro, muescas[0], barra, muescas[1]))
    return filas


def hacer_pluma(esc):
    """Tintero de latón y pluma con el origen en la punta. Devuelve la pluma."""
    x, y, z = TINTERO
    cyl(esc, (x, y, z + 0.02), 0.15, 0.04, CEREZA_2, 0.012, n=32)
    cyl(esc, (x, y, z + 0.1), 0.115, 0.13, TAPA, 0.03, n=32, top=0.08)
    ring(esc, (x, y, z + 0.17), 0.065, 0.016, brass())
    p = group("Pluma", esc, REPOSO)
    cyl(p, (0, 0, 0.06), 0.006, 0.12, brass(), 0.002, n=12, top=0.028)
    cyl(p, (0, 0, 0.36), 0.026, 0.5, CEREZA_2, 0.006, n=16, top=0.018)
    for i in range(5):  # barbas
        k = 0.2 - 0.022 * i
        box(p, (0.055, 0, 0.42 + i * 0.09), (k, 0.02, 0.085), PLUMA_1 if i % 2 else PLUMA_2, 0.012, (0, deg(-28), 0))
    return p


def hacer_contexto(esc):
    """Planta en el suelo, taza y timbre en el mostrador. Devuelve la mata y el pulsador del timbre."""
    m = group("Planta", esc, (-2.5, 1.0, S))
    cyl(m, (0, 0, 0.2), 0.16, 0.4, PORCELANA, 0.03, top=0.23, n=36)
    ring(m, (0, 0, 0.3), 0.212, 0.014, brass())
    cyl(m, (0, 0, 0.395), 0.19, 0.02, TIERRA, 0.004, n=30)
    mata = group("Mata", m, (0, 0, 0.4))
    for i, (giro, incl, alto) in enumerate(((10, 12, 0.95), (80, 28, 0.75), (155, 22, 0.85), (230, 27, 0.66),
                                            (300, 30, 0.72))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    t = group("Taza", esc, (-0.72, -0.56, MESA))
    cyl(t, (0, 0, 0.1), 0.09, 0.2, PORCELANA, 0.02, top=0.105, n=28)
    cyl(t, (0, 0, 0.195), 0.088, 0.012, TIERRA, 0.003, n=24)
    ring(t, (-0.12, 0, 0.1), 0.055, 0.016, PORCELANA, rot=FRONT)
    b = group("Timbre", esc, (0.5, -0.58, MESA))
    cyl(b, (0, 0, 0.018), 0.14, 0.036, CEREZA_2, 0.01, n=32)
    cyl(b, (0, 0, 0.07), 0.12, 0.07, brass(), 0.02, n=36, top=0.05)
    pulsa = group("Pulsador", b, (0, 0, 0.1))
    cyl(pulsa, (0, 0, 0.02), 0.022, 0.05, brass(rims), 0.008, n=16)
    ball(pulsa, (0, 0, 0.05), 0.026, brass(rims), n=14)
    return mata, pulsa


# Montaje ---------------------------------------------------------------------------------------------


def anima_etiqueta(esc):
    gancho = hacer_arco(esc)
    graba(gancho, "rotation_euler", lambda f: (deg(CEDE(f)), 0, 0))
    g = hacer_etiqueta(esc)
    graba(g, "location", lambda f: etiqueta(f)[0])
    graba(g, "rotation_euler", lambda f: (0, deg(etiqueta(f)[1]), deg(etiqueta(f)[2])))


def anima_portatiles(esc):
    for lado, tramos, llega in ((-1, ((9, 14),), 9), (1, ((32, FIN),), 32)):
        g, pantallas = hacer_portatil(esc, lado)
        # Se hunde un poco al recibir la etiqueta; el lila, también cuando pasa el libro.
        cede = pista((1, 1.0), (llega - 1, 1.0), (llega, 0.93), (llega + 1, 1.0), (45, 1.0),
                     (46, 1.02), (47, 1.0))
        graba(g, "scale", lambda f, c=cede: (2 - c(f), 2 - c(f), 1.0))
        visible(pantallas["menta"], *tramos)
        apagada = [(1, tramos[0][0] - 1)] + ([(tramos[0][1] + 1, FIN)] if tramos[0][1] < FIN else [])
        visible(pantallas["gris"], *apagada)


def anima_reloj(esc):
    va, r, arena, hilo = hacer_reloj(esc)
    graba(va, "location", lambda f: (*RELOJ, MESA + SALTA(f)))
    graba(r, "rotation_euler", lambda f: (0, deg(VUELTA(f)), 0))
    # Al principio la arena está arriba (1) y baja a -1; tras la vuelta, -1 queda arriba y vuelve a bajar.
    cae_1 = pista((1, 0.0), (4, 0.3), (12, 1.0))
    cae_2 = pista((1, 0.0), (24, 0.0), (33, 0.6), (36, 0.6))
    corte = 16  # a media vuelta, el montón pasa a colgar del cuello: tienen el mismo tamaño
    fin = PRESTA[1]
    llena(arena[1][1], lambda f: 1 - cae_1(f) if f < corte else 0)
    llena(arena[-1][0], lambda f: cae_1(f) if f < corte else 1.0 if f > fin else 0)
    llena(arena[-1][1], lambda f: 1 - cae_2(f) if corte <= f <= fin else 0)
    llena(arena[1][0], lambda f: cae_2(f) if corte <= f <= fin else 0)
    visible(hilo, (2, 11), (25, 32))


def anima_libro(esc):
    g, izq, hoja = hacer_libro(esc)
    graba(g, "location", LIBRO)
    graba(g, "rotation_euler", lambda f: (deg(INCLINA(f)), 0, 0))
    graba(izq, "rotation_euler", lambda f: (0, deg(CUBIERTA(f)), 0))
    # La hoja va de la página derecha a la izquierda por delante de quien lee.
    graba(hoja, "rotation_euler", lambda f: (0, deg(-HOJA_S(f)), 0))
    for fila, inicio in zip(hacer_renglones(g), (58, 65)):
        cuadro, desde, barra, hasta = fila
        for ob, f0 in ((cuadro, inicio), (desde, inicio + 2), (hasta, inicio + 4)):
            graba(ob, "scale", lambda f, a=f0: (HIDE,) * 3 if f < a else
                  {a: (1.3,) * 3, a + 1: (0.94,) * 3}.get(f, (1.0,) * 3) if a < 69 else (1.0,) * 3)
        graba(barra, "scale", lambda f, a=inicio: (HIDE,) * 3 if f < a + 3 else (0.55 if f == a + 3 else 1.0, 1, 1))


def anima_pluma(esc):
    p = hacer_pluma(esc)
    graba(p, "location", PLUMA)
    graba(p, "rotation_euler", lambda f: (deg(TUMBA(f)[0]), deg(TUMBA(f)[1]), 0))


def build(parent, cfg):
    base(parent, 3.1)
    esc = group("Préstamo de direcciones", parent)
    hacer_mostrador(esc)
    anima_etiqueta(esc)
    anima_portatiles(esc)
    anima_reloj(esc)
    anima_libro(esc)
    anima_pluma(esc)
    mata, pulsa = hacer_contexto(esc)
    mece = curva([(1, 0.0)], valores_sacude(5, 12, 4), valores_sacude(17, 23, 4), valores_sacude(41, 47, 5))
    graba(mata, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    # El timbre suena cuando la dirección cambia de manos y cuando se posa el libro.
    toque = pista((1, 0.1), (8, 0.1), (9, 0.065), (11, 0.1), (31, 0.1), (32, 0.065), (33, 0.1), (44, 0.1), (45, 0.065),
                  (47, 0.1))
    graba(pulsa, "location", lambda f: (0, 0, toque(f)))
    return dict(ACCIONES)
