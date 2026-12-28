"""El equipo antiguo: el ordenador de las nóminas no admite el antivirus, y hay que protegerlo de otra manera.

Un ordenador verde salvia, con dos disqueteras y monitor de tubo, sobre una mesa blanca ante una pared crema baja. Un
cable de red grueso y azul lo une a una roseta. A la izquierda, un equipo moderno pequeño con un arco de escáner. No
hay letras.

- `rechaza`: el escudo cian del antivirus intenta encajar dos veces; la pantalla pasa a coral y el escudo sale rebotado.
- `nota`: una nota adhesiva cae en el monitor; dos bichos trepan sin inmutarse y la nota se despega y cae.
- `aisla`: el cable se suelta y se enrosca, baja una campana de cristal y una ficha pasa antes por el escáner, que le
  quita un bicho.
- `tarde`: un bicho grande se mete en el ordenador; la copia de seguridad llega rodando cuando ya no sirve.
- `visto`: con la campana puesta, el equipo trabaja; llega la hoja con la pieza ámbar y recibe el sello menta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  rechaza   1 llega volando el escudo y se para delante                                       reposo 10-11
           12 empuja (15), vuelve a empujar (19) y la pantalla pasa a coral                   reposo 22
           23 sale rebotado y cae de pie, apoyado en el costado (29); sube el humo            reposo 31-34
  nota     35 la nota cae en el monitor (41), que cabecea                                     reposo 44
           45 los dos bichos cruzan la mesa y trepan por el costado                           reposo 53
           54 se despega una esquina, la nota cae a la mesa (60) y ellos dan un bote          reposo 61-64
  aisla    65 el cable se tensa, se suelta (68) y se enrosca                                  reposo 76-77
           78 se abre la campana en lo alto y baja hasta la mesa (87)                         reposo 90
           91 la ficha cruza el arco (94), el bicho sale despedido y ella cae en la bandeja   reposo 102-104
  tarde   105 el bicho grande salta al monitor (112), que se pone coral y se vence            reposo 115
          116 llega rodando la caja de copia y frena                                          reposo 122
          123 la caja salta y vuelve a caer; el bicho se balancea                             reposo 129-132
  visto   133 la pantalla parpadea y trabaja; entra y sale un disquete                        reposo 140
          141 cae la hoja con la pieza ámbar (146)                                            reposo 149
          150 el sello la golpea (153) y la campana se cimbrea                                reposo 157-160
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import D, Z, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, link, lit, material, mint
from props import rims, ring

CAMERA = (6.0, 1.45, 20, 13)
ACCIONES = dict(rechaza=[1, 34], nota=[35, 64], aisla=[65, 104], tarde=[105, 132], visto=[133, 160])
# El escudo al llegar y en el rebote, la nota cayendo dos veces, los bichos a medias, el cable suelto, la campana al
# abrirse, al bajar y al mecerse, el bicho despedido, el salto del bicho grande, la caja de canto, la hoja y el sello
# en el aire.
EXTREMOS = [4, 26, 36, 49, 58, 71, 82, 84, 96, 99, 111, 119, 143, 151, 154]
# El escudo, delante; la nota, pegada; la campana, apoyada; la ficha, en la bandeja; el bicho, dentro; el sello, puesto.
LATE_ANCHORS = {"rechaza": 10, "nota": 41, "campana": 87, "aisla": 99, "tarde": 113, "visto": 153}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "ordenador": (-0.1, -0.42, 1.21),  # el frente de la torre, junto a la rejilla (siempre)
    "pantalla": (0.6, -0.47, 2.33),  # el centro de la pantalla (siempre)
    "roseta": (1.76, 1.34, 1.77),  # la roseta de la pared (siempre)
    "campana": (0.5, -0.07, 3.42),  # el pomo de la campana (87-104 y 133-160)
    "escaner": (-1.55, -0.5, 1.83),  # el dintel del arco (siempre)
    "rechaza": (0.52, -0.5, 1.44),  # donde el escudo intenta encajar (10-22)
    "nota": (0.14, -0.51, 2.6),  # la nota, pegada al monitor (41-54)
    "aisla": (-0.6738, -1.2438, 1.03),  # la ficha limpia, en la bandeja de la campana (99-104 y 133-160)
    "tarde": (0.3, -0.05, 3.04),  # el bicho grande, asomado al monitor (113-132)
    "visto": (1.9475, -1.1123, 1.15),  # el sello menta de la hoja (153-160)
    "foco": (0.92, -0.47, 1.75),  # los mandos del monitor (siempre)
}

S = 0.35
T = 0.85  # tablero de la mesa
RADIO = 2.75  # la peana: con esta cámara, una mayor se saldría del cuadro
FIN = ACCIONES["visto"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
CAM = CAMERA[2]

SALVIA, SALVIA_2, SALVIA_3 = "#7d968c", "#9bb1a7", "#5d746b"
VIDRIO, FOSFORO = "#12352b", "#b9f2c4"
CREMA, CREMA_2 = "#ecdfc4", "#d8c7a4"
BLANCO, BLANCO_2 = "#f3f6f5", "#d9e3e6"
MARFIL, RENGLON = "#f7efdc", "#a9a08f"
AZUL, AZUL_2 = "#2f6fd0", "#1f4f9a"
COPIA, COPIA_2 = "#3f6fb5", "#2c5391"
CIAN = "#27bfd2"
AMBAR, AMBAR_2 = "#f0a73c", "#c98420"
BICHO, BICHO_2 = coral, "#b9353f"
CIRUELA = "#8a5478"
MADERA = "#a87a47"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

X0, Y0 = 0.5, 0.15  # centro del ordenador
TORRE = (2.0, 1.1, 0.62)
TAPA = T + 0.05 + TORRE[2]
FRENTE = Y0 - TORRE[1] / 2
MONITOR = (1.5, 1.28)
CUELLO = 0.14  # aire bajo el monitor, para que pueda vencerse
MZ = CUELLO + 0.67  # centro de la pantalla sobre la tapa de la torre
CRISTAL = -0.56  # y de la pantalla en el monitor
MURO = 1.42
ROSETA = (1.76, MURO, 1.6)
CAMPANA, RC, ALTO = (X0, -0.07), 1.39, 2.51
ARCO, MIRA = (-1.55, -0.5), 45.0  # sitio y giro del arco: se cruza hacia delante y a la derecha
MINI = (-1.86, 0.6)
BANDEJA = (CAMPANA[0] + (RC + 0.27) * cos(deg(-135)), CAMPANA[1] + (RC + 0.27) * sin(deg(-135)))
PAPEL = (1.78, -1.12, T)


def suave(t):
    return (1 - cos(pi * max(0, min(1, t)))) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def grados(v):
    return tuple(deg(q) for q in v)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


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


def sigue(*tramos):
    """Función de la pose: une listas [(pose, valor)] y, entre una y otra, se queda en el último valor."""
    d = {f: v for tramo in tramos for f, v in tramo}
    claves = sorted(d)
    return lambda f: d[max((k for k in claves if k <= f), default=claves[0])]


def sacudidas(*filas):
    """Temblores [(primera, última, grados)] alrededor de cero."""
    return sigue([(1, 0.0)], *(valores_sacude(*fila) for fila in filas))


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


# Temblores. La torre gira un poco sobre la mesa; el monitor cabecea y se vence sobre su rótula.
TORRE_G = sacudidas((14, 18, 3), (18, 22, 5), (68, 74, 3), (86, 90, 3), (111, 115, 5), (134, 140, 1.5))
SALTA = sigue([(1, 0.0)], *([(a, 0.03), (a + 1, 0.07), (a + 2, 0.02), (a + 3, 0.0)]
                           for a in (16, 20, 88, 113, 135, 138)))
_VENCE = sigue([(1, 0.0)], valores_gesto(111, 115, 0.0, -10.0, 0.1, 0.3), [(133, 0.0)])
_CABECEA = sacudidas((14, 18, 4), (18, 22, 7), (40, 44, 6), (86, 90, 4), (122, 128, 5))
PLANTA = sacudidas((19, 26, 9), (40, 44, 5), (68, 76, 9), (86, 90, 7), (111, 115, 8), (153, 157, 8))


def monitor_g(f):
    return _VENCE(f) + _CABECEA(f)


# El escudo: (centro) y giro. Se apoya en el costado derecho de la torre.
ESCUDO = 0.9
DELANTE = (X0 + 0.02, -1.16, 1.5)
APOYO, LADEA = (2.1, -0.28), -13.0
CAIDO = (APOYO[0] + ESCUDO / 2 * sin(deg(LADEA)), APOYO[1], T + ESCUDO / 2 * cos(deg(LADEA)) + 0.03)


def en_y(y, z=1.5):
    return DELANTE[0], y, z


_LLEGA = pista((1, (-1.8, -0.9, 2.8)), (3, (-1.86, -0.95, 2.84)), (9, suma(DELANTE, (0.1, 0.06, 0.0))), (10, DELANTE),
               (11, DELANTE), (13, en_y(-1.36, 1.54)), (15, en_y(-0.5)), (17, en_y(-1.0, 1.56)), (19, en_y(-0.49)),
               (21, en_y(-0.86, 1.52)), (22, en_y(-0.86, 1.52)), (23, en_y(-0.7, 1.5)))
_REBOTE = dict(valores_lanza(23, 29, en_y(-0.7, 1.5), CAIDO, 0.75))


def escudo(f):
    return _LLEGA(f) if f < 23 else _REBOTE[min(f, 29)]


ESCUDO_G = pista((1, (0.0, -34.0, 30.0)), (3, (0.0, -40.0, 30.0)), (10, (0.0, 0.0, 0.0)), (13, (10.0, 0.0, 0.0)),
                 (15, (-4.0, 0.0, 0.0)), (17, (6.0, 12.0, 0.0)), (19, (-4.0, 0.0, 0.0)), (21, (4.0, -8.0, 0.0)),
                 (23, (4.0, -8.0, 0.0)), (29, (0.0, 360 + LADEA, 8.0)), (30, (0.0, 367 + LADEA, 8.0)),
                 (31, (0.0, 360 + LADEA, 8.0)))


# La nota: pegada al monitor por su esquina de arriba a la izquierda; cae y queda tumbada en la mesa.
LADO = 0.78
PEGADA = (X0 - 0.36, Y0 + CRISTAL - 0.1, TAPA + MZ + 0.27)
EN_MESA = (-0.84, -1.0, T + 0.016)
_NOTA = dict(valores_cae(36, 44, suma(PEGADA, (-0.55, -0.6, 0.42)), PEGADA)[0])


def nota(f):
    """(centro, giro en grados) de la nota."""
    if f <= 44:
        f = max(f, 36)
        t = min(1, (f - 36) / 5)
        return _NOTA[f], (50 * (1 - t) - 2, -30 * (1 - t) ** 2 + 4, 24 * (1 - t))
    cuelga = pista((53, 4.0), (56, 58.0))
    m = LADO / 2
    esquina = suma(PEGADA, (-m, 0, m))
    if f <= 56:
        x, z = gira((m, -m), -cuelga(f) + 4)
        return suma(esquina, (x, -0.1 * max(0, f - 54) / 2, z)), (-2.0 - 8 * max(0, f - 54), cuelga(f), 0.0)
    sale = nota(56)
    t = min(1, (f - 56) / 4)
    vaiven = 0.24 * sin(2 * pi * t)
    p = mezcla(sale[0], EN_MESA, t)
    baja = sale[0][2] + (EN_MESA[2] - sale[0][2]) * t ** 1.5
    return (p[0] - vaiven, p[1] - 0.25 * sin(pi * t), baja), mezcla(sale[1], (-90.0, 0.0, 16.0), t)


# Los bichos: (sitio, giro en grados). En el costado, la barriga mira a la torre y la cabeza, arriba.
TREPA = (-90.0, 0.0, -90.0)
COSTADO, CANTO = X0 + TORRE[0] / 2 + 0.01, X0 + MONITOR[0] / 2 + 0.01
BICHO_A = pista((35, (1.98, -0.62, T)), (45, (1.98, -0.62, T)), (47, (1.72, -0.12, T + 0.02)),
                (48, (COSTADO, -0.08, T + 0.26)), (50, (COSTADO, -0.08, T + 0.58)),
                (51, (CANTO + 0.08, -0.14, T + 1.0)), (53, (CANTO, -0.14, T + 1.62)), (57, (CANTO, -0.14, T + 1.62)),
                (59, (CANTO + 0.16, -0.14, T + 1.7)), (61, (CANTO, -0.14, T + 1.62)))
BICHO_B = pista((35, (1.78, -1.16, T)), (46, (1.78, -1.16, T)), (49, (1.74, -0.12, T + 0.02)),
                (50, (COSTADO, -0.1, T + 0.2)), (53, (COSTADO, -0.1, T + 0.36)), (57, (COSTADO, -0.1, T + 0.36)),
                (59, (COSTADO + 0.16, -0.1, T + 0.42)), (61, (COSTADO, -0.1, T + 0.36)))
BICHO_AG = pista((35, (0.0, 0.0, -8.0)), (45, (0.0, 0.0, -8.0)), (47, (-20.0, 0.0, -90.0)), (48, TREPA), (64, TREPA))
BICHO_BG = pista((35, (0.0, 0.0, 26.0)), (46, (0.0, 0.0, 26.0)), (48, (0.0, 0.0, -180.0)), (49, (-20.0, 0.0, -90.0)),
                 (50, TREPA), (64, TREPA))


def patalea(f, *tramos):
    """Balanceo del bicho al andar, en grados."""
    return next((12 * (-1) ** f for a, b in tramos if a < f < b), 0)


# El cable: de la trasera de la torre a la roseta, o enroscado junto al frente. `ROLLO` es el centro de las vueltas.
SALE = (COSTADO, 0.42, T + 0.34)
CLAVADO = (ROSETA[0], MURO - 0.3, ROSETA[2] - 0.04)
ROLLO, VUELTA = (1.36, -0.66, T + 0.335), 0.27
SUELTO = 68


def _puesto(t, tira=0.0):
    return cubica(SALE, (2.05, 0.42, 1.0 + tira), (1.9, 0.62, 0.86 + 1.4 * tira), CLAVADO, t)


def _rollo(t):
    entra = suma(ROLLO, (VUELTA * cos(deg(CAM)), VUELTA * sin(deg(CAM)), 0))
    if t < 0.2:
        return cubica(SALE, (1.86, 0.4, T + 0.34), (1.86, -0.3, T + 0.3), entra, t / 0.2)
    a = 2 * pi * 1.75 * (t - 0.2) / 0.8
    r, fuera = VUELTA - 0.05 * a / (2 * pi), -0.075 * a / (2 * pi)
    dx, dy = gira((r * cos(a), fuera), CAM)
    return ROLLO[0] + dx, ROLLO[1] + dy, ROLLO[2] - r * sin(a)


def en_cable(t, f):
    """Punto del cable: la punta se suelta primero y arrastra al resto."""
    if f <= SUELTO or 105 <= f <= 132:
        return _puesto(t, {66: 0.05, 67: 0.1, 68: 0.13}.get(f, 0.0))
    s = suave((f - SUELTO - (1 - t) * 2) / 6) if f < 78 else 1.0
    x, y, z = mezcla(_puesto(t), _rollo(t), s)
    fuera = 4 * s * (1 - s) * t
    return x + 0.3 * fuera, y, z + 0.4 * fuera


# La campana: se abre en lo alto y despliega sus nervios hacia abajo.
CIMA = T + ALTO
_ABRE = sigue([(1, 1.0), (78, HIDE)], valores_gesto(78, 82, HIDE, 1.0, 0, 0.0), [(105, 1.0)])
_BAJA = sigue([(1, 1.0), (78, 0.04), (82, 0.05), (83, 0.12), (84, 0.26), (85, 0.48), (86, 0.76), (87, 1.0), (88, 0.955),
               (89, 0.985), (90, 1.0)])
CAMPANA_G = sacudidas((98, 102, 2), (153, 157, 3))


def mece(f, x=0.0):
    """Altura que gana al mecerse, sobre el borde del aro, un punto que está a `x` del centro."""
    a = sin(deg(CAMPANA_G(f)))
    return RC * abs(a) - x * a


def filo(z):
    """Radio de la campana a la altura `z` (0, la mesa; 1, la cima)."""
    return RC * (1 - z ** 3) ** (1 / 3)


# La ficha y el bicho que lleva pegado.
FICHA_SALE = (MINI[0] + 0.02, MINI[1] - 0.32, T + 0.62)
FICHA_ARCO = (*ARCO, T + 0.42)
FICHA_FIN = (*BANDEJA, T + 0.12)
_VUELO = dict(valores_lanza(94, 99, FICHA_ARCO, FICHA_FIN, 0.5))
FICHA_G = pista((91, (0.0, 0.0, CAM)), (94, (0.0, 0.0, MIRA)),
                (99, (-72.0, 0.0, CAM)), (FIN, (-72.0, 0.0, CAM)))
_EXPULSA = dict(valores_lanza(94, 99, suma(FICHA_ARCO, (0.06, -0.13, 0.0)), (-2.0, -1.0, T + 0.14), 0.85))


def ficha(f):
    if f <= 94:
        a = suave((f - 91) / 3)
        return mezcla(FICHA_SALE, FICHA_ARCO, a)
    return suma(_VUELO[min(f, 99)], (0, 0, mece(f, BANDEJA[0] - CAMPANA[0]) if f > 98 else 0))


# El bicho grande y la caja de copia.
GRANDE = (1.86, -1.0, T)
DENTRO = (0.05, -0.06, MONITOR[1] + CUELLO)  # en el monitor
# Sube por delante del monitor y entra desde arriba.
_BRINCO = {107: GRANDE, 108: (1.72, -0.98, 1.62), 109: (1.5, -0.86, 2.36), 110: (1.2, -0.62, 2.9),
           111: (0.8, -0.2, 3.05)}
ASOMA = sigue([(1, 0.0), (112, 0.0)], valores_sacude(111, 115, 12), valores_sacude(116, 121, 9),
              valores_sacude(123, 129, 20))
CAJA = (0.56, 0.42, 0.31)
RUEDA = 2 * (CAJA[0] + CAJA[2]) * 0.78


def caja(f):
    """(centro, giro en grados) de la caja de copia: da una vuelta entera y salta en el sitio."""
    t = (0.0 if f <= 116 else 1.0 if f >= 121 else (f - 116) / 5)
    t = 1 - (1 - t) ** 1.6
    a = 360 * t
    alto = abs(sin(deg(a))) * CAJA[0] / 2 + abs(cos(deg(a))) * CAJA[2] / 2
    freno = {121: 6.0}.get(f, 0.0)
    salto = {124: 0.2, 125: 0.32, 126: 0.2, 128: 0.05}.get(f, 0.0)
    vira = {124: -14.0, 125: -18.0, 126: -8.0}.get(f, 0.0)
    sube = sin(deg(abs(freno))) * CAJA[0] / 2
    return (-0.56 - RUEDA * (1 - t), -1.24, T + alto + salto + sube), a % 360 + freno + vira


# La hoja y su sello.
_HOJA_Z, _HOJA_F = (sigue([(1, v[0][1])], v) for v in valores_cae(141, 149, suma(PAPEL, (0, -0.1, 1.35)), PAPEL))
HOJA_G = sacudidas((153, 157, -7))
SELLO_EN = (0.16, -0.05, 0.3)


def en_hoja(p, angulo=CAM):
    dx, dy = gira(p[:2], angulo)
    return PAPEL[0] + dx, PAPEL[1] + dy, PAPEL[2] + p[2]


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    p = dict(
        ordenador=(X0 - 0.6, FRENTE - 0.02, T + 0.36), pantalla=(X0 + 0.1, Y0 + CRISTAL - 0.06, TAPA + MZ),
        roseta=(ROSETA[0], MURO - 0.08, ROSETA[2] + 0.17), campana=(*CAMPANA, CIMA + 0.06),
        escaner=(*ARCO, T + 0.98), rechaza=(X0 + 0.02, FRENTE - 0.1, TAPA - 0.08), nota=PEGADA,
        aisla=suma(FICHA_FIN, (0, 0, 0.06)), tarde=(X0 - 0.2, Y0 - 0.2, TAPA + DENTRO[2] + 0.1),
        visto=en_hoja(SELLO_EN), foco=(X0 + 0.42, Y0 + CRISTAL - 0.06, TAPA + CUELLO + 0.09),
    )
    return {k: tuple(round(v, 4) for v in q) for k, q in p.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def hacer_sala(parent):
    """Mesa blanca de canto celeste con dos cajoneras, y la pared crema baja con zócalo y remate de madera."""
    box(parent, (0, -0.14, T - 0.05), (4.4, 2.76, 0.1), BLANCO, 0.04)
    box(parent, (0, -0.14, T - 0.115), (4.3, 2.66, 0.04), CELESTE, 0.012)
    for x in (-1.45, 1.45):
        box(parent, (x, -0.16, S + 0.18), (1.2, 2.3, 0.33), BLANCO_2, 0.025)
        box(parent, (x, -1.32, S + 0.185), (1.06, 0.04, 0.24), BLANCO, 0.018)
        box(parent, (x, -1.35, S + 0.2), (0.4, 0.04, 0.045), brass(), 0.012)
    box(parent, (0, 0.5, S + 0.18), (1.8, 0.05, 0.33), BLANCO_2, 0.012)
    box(parent, (0, MURO + 0.07, S + 0.93), (4.1, 0.14, 1.86), CREMA, 0.03)
    box(parent, (0, MURO - 0.006, S + 0.98), (4.0, 0.02, 0.06), CREMA_2, 0.008)  # moldura
    box(parent, (0, MURO + 0.05, S + 1.88), (4.16, 0.24, 0.07), MADERA, 0.022)
    t = group("Taza", parent, (-1.12, 0.62, T))
    cyl(t, (0, 0, 0.12), 0.09, 0.23, CIAN, 0.022, n=32, top=0.115)
    cyl(t, (0, 0, 0.233), 0.095, 0.016, "#5a3524", 0.004, n=28)
    ring(t, (-0.13, 0, 0.12), 0.06, 0.02, CIAN, rot=FRONT)
    m = group("Planta", parent, (-1.98, 1.02, T))
    cyl(m, (0, 0, 0.13), 0.13, 0.26, BARRO, 0.025, n=36, top=0.17)
    mata = group("Mata", m, (0, 0, 0.25))
    ramas = ((10, 6, 0.8), (100, 22, 0.66), (190, 20, 0.7), (280, 24, 0.62), (50, 34, 0.5))
    for i, (giro, incl, largo) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, largo * 0.45), 0.012, largo * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, largo), (0.03, 0.09, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    graba(mata, "rotation_euler", lambda f: (0, deg(PLANTA(f)), 0))


def hacer_ordenador(parent):
    """Torre baja con dos disqueteras y rejilla, teclado grueso y monitor de tubo. Devuelve el grupo del monitor."""
    g = group("Ordenador", parent)
    graba(g, "location", lambda f: (X0, Y0, T + SALTA(f)))
    graba(g, "rotation_euler", lambda f: (0, 0, deg(TORRE_G(f))))
    w, d, h = TORRE
    for x in (-0.8, 0.8):
        for y in (-0.4, 0.4):
            cyl(g, (x, y, 0.03), 0.08, 0.06, ink, 0.01, n=20)
    box(g, (0, 0, 0.05 + h / 2), TORRE, SALVIA, 0.05)
    box(g, (0, -d / 2 - 0.004, 0.05 + h / 2), (w - 0.1, 0.03, h - 0.1), SALVIA_2, 0.014)
    y = -d / 2 - 0.024
    for z in (0.23, 0.48):  # disqueteras
        box(g, (0.45, y, z), (0.86, 0.02, 0.2), SALVIA_3, 0.01)
        box(g, (0.45, y - 0.012, z + 0.015), (0.76, 0.012, 0.035), ink, 0.004)
        box(g, (0.45, y - 0.02, z - 0.005), (0.16, 0.03, 0.09), SALVIA, 0.01)
        cyl(g, (0.8, y - 0.014, z - 0.055), 0.022, 0.02, lit(FOSFORO, 0.9), 0.004, FRONT, n=14)
    for i in range(6):  # rejilla
        box(g, (-0.78 + i * 0.1, y, 0.36), (0.045, 0.022, 0.4), SALVIA_3, 0.01)
    box(g, (-0.12, y, 0.5), (0.18, 0.02, 0.09), brass(), 0.01)
    box(g, (0, 0, TAPA - T + 0.004), (w - 0.16, d - 0.14, 0.012), SALVIA_2, 0.005)
    # Disquete que asoma y entra en `visto`.
    q = group("Disquete", g)
    box(q, Z, (0.6, 0.6, 0.024), CARA, 0.008)
    box(q, (0, -0.16, 0.013), (0.4, 0.22, 0.008), MARFIL, 0.003)
    box(q, (0, 0.22, 0.013), (0.24, 0.14, 0.01), brass(rims), 0.003)
    sale = pista((133, 0.0), (135, 0.42), (136, 0.4), (139, 0.0), (FIN, 0.0))
    graba(q, "location", lambda f: (0.45, -0.22 - sale(f), 0.495))

    k = group("Teclado", parent, (X0 - 0.1, -0.84, T), (deg(3), 0, 0))
    box(k, (0, 0, 0.055), (1.3, 0.44, 0.1), SALVIA, 0.035)
    box(k, (0, 0, 0.105), (1.2, 0.35, 0.016), SALVIA_3, 0.006)
    for r in range(3):
        for i in range(5):
            box(k, (-0.48 + i * 0.24, 0.11 - r * 0.108, 0.128), (0.21, 0.088, 0.05), BLANCO_2 if i else SALVIA_2, 0.016)

    m = group("Monitor", g, (0, 0, TAPA - T))
    cyl(m, (0, 0, 0.03), 0.44, 0.06, SALVIA_3, 0.02, n=48, top=0.4)
    cyl(m, (0, 0, 0.11), 0.3, 0.12, SALVIA_3, 0.02, n=40)
    mw, mh = MONITOR
    zc = CUELLO + mh / 2
    box(m, (0, -0.1, zc), (mw - 0.06, 0.66, mh - 0.06), SALVIA, 0.07)
    box(m, (0, 0.36, zc - 0.02), (mw - 0.36, 0.34, mh - 0.32), SALVIA_3, 0.08)
    for i in range(5):  # rejilla de arriba
        box(m, (0, -0.24 + i * 0.1, zc + mh / 2 - 0.028), (0.9, 0.045, 0.014), SALVIA_3, 0.005)
    y = CRISTAL + 0.06
    lados = (((mw - 0.18) / 2, 0, 0.17, mh - 0.01, 0.19), (-(mw - 0.18) / 2, 0, 0.17, mh - 0.01, 0.19),
             (0, mh / 2 - 0.075, mw, 0.15, 0.2), (0, -mh / 2 + 0.1, mw, 0.2, 0.2))
    for x, z, a, b, c in lados:  # marco: los costados, un pelo metidos para no enrasar con los travesaños
        box(m, (x, y, zc + z), (a, c, b), SALVIA_2, 0.045)
    for i in range(3):  # mandos
        cyl(m, (0.3 + i * 0.13, y - 0.11, zc - mh / 2 + 0.09), 0.036, 0.04, SALVIA_3, 0.01, FRONT, n=20)
    graba(m, "rotation_euler", lambda f: (deg(0.35 * _CABECEA(f)), deg(monitor_g(f)), 0))
    return m


def hacer_pantallas(m):
    """Tres pantallas abombadas que se alternan: en espera, coral con aspa y trabajando."""
    ancho, alto = 1.18, 0.96

    def cristal(nombre, color):
        p = group("Pantalla " + nombre, m, (0, CRISTAL, MZ))
        box(p, (0, 0.03, 0), (ancho, 0.05, alto), color, 0.02)
        ball(p, (0, 0.045, 0), (0.62, 0.09, 0.5), color, n=40)
        return p
    p = cristal("en espera", VIDRIO)
    for i, w in enumerate((0.72, 0.5, 0.62)):
        box(p, (-0.38 + w / 2, -0.045, 0.2 - 0.19 * i), (w, 0.012, 0.07), lit(FOSFORO, 0.8), 0.005)
    visible(p, (1, 18), (35, 111), (133, 133), (135, 135), (137, 137))
    p = cristal("coral", lit(coral, 0.85))
    for a, y in ((45, -0.055), (-45, -0.051)):
        box(p, (0, y, 0), (0.86, 0.035, 0.15), PORCELANA, 0.014, (0, deg(a), 0))
    visible(p, (19, 34), (112, 132))
    p = cristal("trabajando", lit("#1f7a58", 0.45))
    for i in range(3):
        z = 0.22 - 0.21 * i
        cyl(p, (-0.36, -0.05, z), 0.055, 0.014, lit(mint, 1.3), 0.004, FRONT, n=20)
        va = pista((133, 0.25), (136 + i, 0.25), (139 + i // 2, 1.0), (FIN, 1.0))
        b = group("Barra", p, (-0.24, -0.052, z))
        box(b, (0.32, 0, 0), (0.64, 0.014, 0.09), lit(FOSFORO, 1.1), 0.006)
        graba(b, "scale", lambda f, va=va: (va(f), 1, 1))
    visible(p, (134, 134), (136, 136), (138, FIN))


def chapa(par, borde, fondo, color, canto):
    """Chapa de frente con el contorno (x, z) de una pieza."""
    datos = D.curves.new("Chapa", "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 3
    sp = datos.splines.new("POLY")
    sp.points.add(len(borde) - 1)
    for p, (x, z) in zip(sp.points, borde):
        p.co = (x, z, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link("Chapa", datos, par, Z, FRONT)


def hacer_escudo(parent):
    """El antivirus: escudo cian de canto claro con un visto en relieve."""
    ve = group("Escudo a la vista", parent)
    g = group("Escudo", ve)
    for y, k, color in ((0.03, 1.0, PORCELANA), (-0.03, 0.86, CIAN)):
        h = group("Capa", g, (0, y, 0), Z, (k * ESCUDO / 0.9, 1, k * ESCUDO / 0.9))
        # De una pieza: con dos cajas enrasadas, Cycles saca una mancha oscura donde se pisan.
        chapa(h, [(-0.41, 0.42), (-0.41, 0.026), (0, -0.384), (0.41, 0.026), (0.41, 0.42)], 0.08, color, 0.02)
    line(g, [(-0.2, -0.085, 0.1), (-0.05, -0.085, -0.07), (0.24, -0.085, 0.24)], 0.042, PORCELANA)
    box(g, (0, -0.076, 0.36), (0.5, 0.016, 0.04), "#8be6f0", 0.006)
    graba(g, "location", escudo)
    graba(g, "rotation_euler", lambda f: grados(ESCUDO_G(f)))
    visible(ve, (1, 34))
    # Humo: tres bolas grises que suben del monitor y se hinchan.
    for i, (x, r, z) in enumerate(((-0.2, 0.15, 0.2), (0.06, 0.19, 0.36), (0.36, 0.13, 0.3))):
        ve = group("Humo a la vista", parent)
        h = group("Humo", ve)
        ball(h, Z, r, "#aeb6bb", n=24)
        ball(h, (r * 0.8, 0, -r * 0.3), r * 0.62, "#c8ced1", n=20)
        a = 22 + 2 * i
        sube = pista((a, (X0 + x * 0.4, Y0, TAPA + 1.24)), (a + 5, (X0 + x, Y0 - 0.05, TAPA + 1.4 + z)))
        talla = pista((a, 0.3), (a + 4, 1.12), (a + 5, 1.0), (FIN, 1.0))
        graba(h, "location", sube)
        graba(h, "scale", lambda f, talla=talla: (talla(f),) * 3)
        visible(ve, (a, 34))


def hacer_nota(parent):
    """Nota adhesiva ámbar con la banda de goma, tres garabatos y una esquina doblada."""
    ve = group("Nota a la vista", parent)
    g = group("Nota", ve)
    box(g, (0, 0, 0), (LADO, 0.022, LADO), AMBAR, 0.006)
    box(g, (0, -0.012, LADO / 2 - 0.07), (LADO, 0.012, 0.14), AMBAR_2, 0.004)
    for z, w in ((0.12, 0.5), (-0.03, 0.4), (-0.18, 0.46)):
        puntos_ = [(-0.26 + w * i / 6, -0.02, z + 0.022 * (-1) ** i) for i in range(7)]
        line(g, puntos_, 0.016, "#6b4630")
    box(g, (LADO / 2 - 0.09, -0.02, -LADO / 2 + 0.09), (0.17, 0.014, 0.17), "#ffd08a", 0.005, (deg(-10), 0, deg(10)))
    graba(g, "location", lambda f: nota(f)[0])
    graba(g, "rotation_euler", lambda f: grados(nota(f)[1]))
    visible(ve, (36, 64))


def hacer_bicho(par, talla=1.0):
    """Programa malicioso: cuerpo redondo coral, cabeza, seis patas y antenas. Se apoya en z = 0 y mira a -y."""
    g = group("Bicho", par, Z, Z, talla)
    ball(g, (0, 0.03, 0.15), (0.17, 0.19, 0.13), BICHO, n=28)
    ball(g, (0, -0.17, 0.14), (0.11, 0.09, 0.09), BICHO_2, n=22)
    line(g, [(0, 0.2, 0.17), (0, 0.1, 0.268), (0, -0.05, 0.272), (0, -0.12, 0.23)], 0.012, BICHO_2)
    for s in (-1, 1):
        ball(g, (s * 0.055, -0.24, 0.17), (0.036, 0.024, 0.04), PORCELANA, n=14)
        ball(g, (s * 0.055, -0.26, 0.17), (0.016, 0.012, 0.02), ink, n=10)
        line(g, [(s * 0.05, -0.2, 0.2), (s * 0.09, -0.26, 0.31), (s * 0.14, -0.3, 0.33)], 0.012, BICHO_2)
        ball(g, (s * 0.14, -0.3, 0.33), 0.026, BICHO, n=12)
    for y, abre in ((-0.09, -0.07), (0.03, 0.0), (0.15, 0.08)):
        line(g, [(-0.27, y + abre, 0.012), (-0.2, y + abre * 0.6, 0.16), (0, y, 0.12), (0.2, y + abre * 0.6, 0.16),
                 (0.27, y + abre, 0.012)], 0.02, BICHO_2)
    return g


def anima_trepadores(parent):
    for sitio, giro, tramos in ((BICHO_A, BICHO_AG, ((45, 53), (57, 61))), (BICHO_B, BICHO_BG, ((46, 53), (57, 61)))):
        ve = group("Bicho a la vista", parent)
        g = group("Trepador", ve)
        m = group("Meneo", g)
        hacer_bicho(m, 0.92)
        graba(g, "location", sitio)
        graba(g, "rotation_euler", lambda f, giro=giro: grados(giro(f)))
        graba(m, "rotation_euler", lambda f, tr=tramos: (0, 0, deg(patalea(f, *tr))))
        visible(ve, (35, 64))


def hacer_red(parent):
    """Roseta grande de porcelana y cable grueso azul con su clavija."""
    r = group("Roseta", parent, ROSETA)
    box(r, (0, -0.025, 0), (0.62, 0.05, 0.62), brass(), 0.02)
    box(r, (0, -0.06, 0), (0.56, 0.06, 0.56), PORCELANA, 0.03)
    box(r, (0, -0.095, -0.04), (0.3, 0.03, 0.28), CELESTE, 0.012)
    box(r, (0, -0.105, -0.04), (0.22, 0.02, 0.2), ink, 0.008)
    graba(r, "rotation_euler", lambda f, g=sacudidas((68, 74, 9)): (0, deg(g(f)), 0))
    n = 26
    for i in range(n):
        g = cyl(parent, Z, 0.056, 1.0, AZUL if i % 5 else AZUL_2, 0.001, n=16)

        def rumbo(f, i=i):
            return tuple(q - p for p, q in zip(en_cable(i / n, f), en_cable((i + 1) / n, f)))
        graba(g, "location", lambda f, i=i: en_cable((i + 0.5) / n, f))
        graba(g, "rotation_euler", lambda f, rumbo=rumbo: apunta(rumbo(f)))
        graba(g, "scale", lambda f, rumbo=rumbo: (1, 1, 1.12 * hypot(*rumbo(f))))
    c = group("Clavija", parent)
    box(c, (0, 0, -0.06), (0.19, 0.17, 0.2), AZUL_2, 0.03)
    box(c, (0, 0, -0.19), (0.15, 0.13, 0.12), PORCELANA, 0.014)
    graba(c, "location", lambda f: en_cable(1.0, f))

    def punta(f):  # enchufada, recta a la pared; suelta, según el cable
        d = tuple(q - p for p, q in zip(en_cable(0.955, f), en_cable(1.0, f)))
        return apunta((0.0, 1.0, 0.0) if f <= SUELTO or 105 <= f <= 132 else d)
    graba(c, "rotation_euler", punta)


def hacer_campana(parent):
    """Campana de cristal: aro de latón, cuatro nervios, cerco de porcelana y pomo; en el aro, la bandeja de entrada."""
    ve = group("Campana a la vista", parent)
    g = group("Campana", ve, (*CAMPANA, T))
    graba(g, "location", lambda f: (*CAMPANA, T + mece(f)))
    graba(g, "rotation_euler", lambda f: (0, deg(CAMPANA_G(f)), 0))
    aro = group("Aro", g)
    ring(aro, (0, 0, 0.045), RC, 0.045, brass())
    dx, dy = BANDEJA[0] - CAMPANA[0], BANDEJA[1] - CAMPANA[1]
    b = group("Bandeja", aro, (dx, dy, 0), (0, 0, deg(-45)))
    box(b, (0, 0, 0.03), (0.6, 0.52, 0.05), PORCELANA, 0.018)
    for x, y, w, d in ((0, -0.25, 0.62, 0.04), (-0.3, 0, 0.04, 0.52), (0.3, 0, 0.04, 0.52)):
        box(b, (x, y, 0.07), (w, d, 0.1), brass(), 0.012)
    nervios = group("Nervios", g, (0, 0, ALTO))
    alturas = [sin(pi / 32 * i) ** (2 / 3) for i in range(17)]
    for a in (-115, -25, 65, 155):
        pts = [(filo(z) * cos(deg(a)), filo(z) * sin(deg(a)), (z - 1) * ALTO) for z in alturas]
        line(nervios, pts, 0.028, brass())
        ball(aro, (RC * cos(deg(a)), RC * sin(deg(a)), 0.06), 0.075, brass(), n=20)
    ring(nervios, (0, 0, -0.7 * ALTO), filo(0.3), 0.02, PORCELANA)
    pomo = group("Pomo", g, (0, 0, ALTO))
    cyl(pomo, (0, 0, 0.0), 0.17, 0.05, brass(), 0.014, n=36)
    ball(pomo, (0, 0, 0.07), 0.085, brass(), n=24)
    graba(aro, "location", lambda f: (0, 0, ALTO * (1 - _BAJA(f))))
    graba(aro, "scale", lambda f: (_ABRE(f), _ABRE(f), 1) if _ABRE(f) > 0.01 else (HIDE,) * 3)
    graba(nervios, "scale", lambda f: (_ABRE(f), _ABRE(f), _BAJA(f)) if _ABRE(f) > 0.01 else (HIDE,) * 3)
    visible(ve, (78, 104), (133, FIN))


def hacer_escaner(parent):
    """Equipo moderno pequeño, apagado, y el arco de escáner que tiene delante. Se encienden al pasar la ficha."""
    g = group("Equipo moderno", parent, (*MINI, T), (0, 0, deg(CAM)))
    box(g, (0, 0.02, 0.02), (0.4, 0.26, 0.04), BLANCO_2, 0.014)
    box(g, (0, 0.05, 0.2), (0.07, 0.05, 0.36), BLANCO_2, 0.014)
    box(g, (0, 0, 0.6), (0.92, 0.05, 0.6), BLANCO, 0.022)
    box(g, (0, -0.028, 0.61), (0.84, 0.012, 0.5), CARA, 0.006)
    luz = group("Pantalla encendida", g, (0, -0.036, 0.61))
    box(luz, Z, (0.84, 0.012, 0.5), lit(CELESTE, 0.7), 0.005)
    line(luz, [(-0.14, -0.014, 0.0), (-0.03, -0.014, -0.11), (0.17, -0.014, 0.12)], 0.03, PORCELANA)
    visible(luz, (93, 104))
    a = group("Arco", parent, (*ARCO, T), (0, 0, deg(MIRA)))
    graba(a, "rotation_euler", lambda f, s=sacudidas((94, 98, 5)): (0, deg(s(f)), deg(MIRA)))
    box(a, (0, 0, 0.025), (1.0, 0.36, 0.05), BLANCO_2, 0.02)
    for x in (-0.42, 0.42):
        box(a, (x, 0, 0.45), (0.13, 0.26, 0.84), BLANCO, 0.035)
        box(a, (x, -0.13, 0.45), (0.05, 0.02, 0.6), CARA, 0.008)
    box(a, (0, 0, 0.9), (0.99, 0.28, 0.15), BLANCO, 0.045)
    luz = group("Arco encendido", a)
    for x in (-0.42, 0.42):
        box(luz, (x, -0.138, 0.45), (0.07, 0.024, 0.62), lit(co, 1.4), 0.008)
    box(luz, (0, -0.146, 0.9), (0.62, 0.024, 0.07), lit(co, 1.4), 0.008)
    visible(luz, (93, 104))


def anima_ficha(parent):
    """La ficha cian sale del equipo moderno con un bicho encima, cruza el arco y llega limpia a la bandeja."""
    ve = group("Ficha a la vista", parent)
    g = group("Ficha", ve)
    cyl(g, Z, 0.25, 0.08, lit(CIAN, 0.45), 0.022, FRONT, n=48)
    ring(g, (0, -0.042, 0), 0.205, 0.018, PORCELANA, rot=FRONT)
    for z, w in ((0.06, 0.22), (-0.05, 0.16)):
        box(g, (0, -0.046, z), (w, 0.014, 0.045), PORCELANA, 0.005)
    crece = pista((90, 0.15), (92, 1.1), (93, 1.0), (FIN, 1.0))
    graba(g, "location", ficha)
    graba(g, "rotation_euler", lambda f: grados(FICHA_G(f)))
    graba(g, "scale", lambda f: (crece(f),) * 3)
    visible(ve, (91, 104), (133, FIN))
    ve = group("Polizón a la vista", parent)
    b = group("Polizón", ve)
    hacer_bicho(b, 0.86)

    def sitio(f):
        return suma(ficha(f), (0.06, -0.13, 0.0)) if f < 94 else _EXPULSA[min(f, 99)]
    vuelca = pista((94, (0.0, 0.0, CAM)), (99, (0.0, -540.0, CAM)), (100, (0.0, -552.0, CAM)),
                   (101, (0.0, -540.0, CAM)))
    graba(b, "location", lambda f: suma(sitio(f), (0, 0, 0.13 * suave((f - 96) / 3))))
    graba(b, "rotation_euler", lambda f: grados(vuelca(f)))
    graba(b, "scale", lambda f: (crece(f),) * 3)
    visible(ve, (91, 104))


def anima_grande(parent, monitor):
    """El bicho grande: salta desde la mesa y se queda asomado por un agujero del monitor."""
    ve = group("Bicho grande a la vista", parent)
    g = group("Bicho grande", ve)
    hacer_bicho(g, 1.55)
    chafa = pista((105, 1.0), (107, 0.68), (108, 1.18), (110, 1.0), (111, 1.0))
    graba(g, "location", lambda f: _BRINCO[max(107, min(111, f))])
    graba(g, "scale", lambda f: (2 - chafa(f), 2 - chafa(f), chafa(f)) if chafa(f) < 1 else (1, 1, chafa(f)))
    vuelo = pista((107, (0.0, 0.0, -50.0)), (109, (-34.0, 0.0, -30.0)), (111, (20.0, 0.0, 10.0)))
    graba(g, "rotation_euler", lambda f: grados(vuelo(f)))
    visible(ve, (105, 111))
    ve = group("Asomado a la vista", monitor, DENTRO)
    cyl(ve, (0, 0.02, -0.004), 0.44, 0.03, ink, 0.008, n=40)
    ring(ve, (0, 0.02, 0.012), 0.44, 0.03, SALVIA_3)
    d = group("Asomado", ve, (0, 0.05, -0.12))
    hacer_bicho(d, 1.55)
    graba(d, "rotation_euler", lambda f: (deg(4), deg(ASOMA(f)), deg(CAM - 6)))
    visible(ve, (112, 132))


def hacer_copia(parent):
    """La copia de seguridad: caja azul con asa clara, junta de la tapa y ventana con su disco de latón."""
    ve = group("Copia a la vista", parent)
    g = group("Copia", ve)
    w, d, h = CAJA
    box(g, (0, 0, -0.03), (w, d, h - 0.06), COPIA, 0.035)
    box(g, (0, 0, h / 2 - 0.035), (w + 0.012, d + 0.012, 0.065), COPIA_2, 0.02)
    box(g, (0, -d / 2 - 0.002, -0.04), (0.3, 0.016, 0.17), PORCELANA, 0.012)
    cyl(g, (0, -d / 2 - 0.012, -0.04), 0.07, 0.012, brass(), 0.004, FRONT, n=32)
    box(g, (0, 0, h / 2 + 0.004), (0.3, 0.06, 0.03), PORCELANA, 0.012)
    graba(g, "location", lambda f: caja(f)[0])
    graba(g, "rotation_euler", lambda f: (0, deg(caja(f)[1]), 0))
    visible(ve, (105, 132))


def hacer_papel(parent, angulo):
    """La hoja con la medida que se cambia: pieza ámbar y, al final, sello redondo menta."""
    ve = group("Hoja a la vista", parent)
    g = group("Hoja", ve, PAPEL, (0, 0, deg(angulo)))
    graba(g, "location", _HOJA_Z)
    graba(g, "scale", _HOJA_F)
    t = group("Respaldo", g)
    box(t, (0, 0.03, 0.03), (0.62, 0.24, 0.06), MADERA, 0.018)
    box(t, (0, 0.01, 0.54), (0.84, 0.04, 1.04), CIRUELA, 0.018)
    box(t, (0, -0.016, 0.54), (0.76, 0.018, 0.96), MARFIL, 0.006)
    for z, w in ((0.93, 0.54), (0.83, 0.4)):
        box(t, (-0.27 + w / 2, -0.028, z), (w, 0.01, 0.045), RENGLON, 0.004)
    cyl(t, (-0.1, -0.06, 0.57), 0.2, 0.08, AMBAR, 0.026, (pi / 2, deg(30), 0), n=6)
    cyl(t, (-0.1, -0.103, 0.57), 0.125, 0.018, "#ffd08a", 0.006, (pi / 2, deg(30), 0), n=6)
    graba(t, "rotation_euler", lambda f: (0, deg(HOJA_G(f)), 0))
    visible(ve, (141, FIN))
    vuelo = dict(valores_lanza(150, 153, en_hoja((0.34, -0.5, 1.42), angulo), en_hoja(SELLO_EN, angulo), 0.12))
    # El sello vuela suelto y, desde el golpe, va pegado a la hoja.
    for pegado in (False, True):
        ve = group("Sello a la vista", t if pegado else parent)
        s = group("Sello", ve, SELLO_EN if pegado else Z, (pi / 2, 0, 0 if pegado else deg(angulo)))
        cyl(s, Z, 0.19, 0.036, lit(mint, 0.45), 0.01, n=48)
        ring(s, (0, 0, 0.018), 0.158, 0.012, PORCELANA)
        line(s, [(-0.08, 0.004, 0.024), (-0.02, -0.06, 0.024), (0.088, 0.07, 0.024)], 0.019, PORCELANA)
        if not pegado:
            graba(s, "location", lambda f: vuelo[max(150, min(153, f))])
        visible(ve, (153, FIN) if pegado else (150, 152))


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    hacer_sala(parent)
    monitor = hacer_ordenador(parent)
    hacer_pantallas(monitor)
    hacer_red(parent)
    hacer_escaner(parent)
    hacer_escudo(parent)
    hacer_nota(parent)
    anima_trepadores(parent)
    hacer_campana(parent)
    anima_ficha(parent)
    anima_grande(parent, monitor)
    hacer_copia(parent)
    hacer_papel(parent, cfg.get("angle", CAM))
    return dict(ACCIONES)
