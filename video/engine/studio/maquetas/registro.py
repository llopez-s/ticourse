"""El registro: el libro donde queda apuntado cada acceso, y lo que se puede sacar de él.

Un libro de tapas verde inglés, enorme y abierto, con cantoneras de latón, inclinado en un atril de roble con tres
cajones. Cada renglón cruza las dos páginas y tiene cuatro casillas. Detrás asoma una campana de latón en su espadaña; a
la derecha, tres servidores pequeños y la archivera; delante, una planta y unos libros viejos con una taza. No hay
letras ni cifras: los renglones son trazos y las casillas llevan piezas en relieve.

- `busca`: una lupa enorme baja, recorre los renglones y se para en el que tiene la casilla coral. Ese renglón se
  levanta como una tira y su casilla coral crece.
- `rellena`: página en blanco. La pluma escribe un renglón y en sus casillas caen una silueta, una llave con su ficha
  violeta, una casita y dos relojes.
- `fallos`: tres discos coral con aspa caen en los tres renglones de debajo; al tercero, campanazo y bote del libro.
- `alcance`: del renglón salen tres cintas de latón que crecen hasta los servidores; cada uno bota al llegar la suya.
- `guarda`: el libro se cierra de golpe, baja a su lado un reloj de arena que da media vuelta y una hoja con un disco
  menta se clava en el atril con una chincheta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  busca     1 la lupa baja (3-9) y se planta sobre el primer renglón; la archivera se vuelve a mirar    reposo 11-12
           13 recorre dos tramos: al segundo renglón (16) y al tercero, el de la casilla coral (21)    reposo 23
           24 la tira se levanta (28), su casilla coral crece (29) y la lupa se aparta; toque de campana  reposo 31-34
  rellena  35 la pluma escribe el renglón de lado a lado (37-40) y cae la silueta (golpea en 41)       reposo 43
           44 la pluma marca la segunda casilla (46) y cae la llave con su ficha violeta (48)          reposo 50-51
           52 marca la tercera (54) y cae la casita (56)                                               reposo 58-59
           60 marca la cuarta (61), caen los dos relojes (63) y la pluma vuelve al tintero (66)        reposo 67-70
  fallos   71 la archivera levanta la vista; cae el primer disco coral (75) y la campana se mueve      reposo 80
           81 cae el segundo (85); la campana se balancea más                                          reposo 90
           91 cae el tercero (94): campanazo, el libro da un bote y la archivera salta                 reposo 99-102
  alcance 103 sale la primera cinta (104-109) hasta el servidor de banda ámbar, que bota               reposo 112
          113 la segunda (114-119), hasta el de banda menta                                            reposo 122
          123 la tercera (123-128), hasta el de banda marfil; la archivera los señala                  reposo 131-134
  guarda  135 la tapa tantea (136-138) y el libro se cierra de un golpe (142); bota y suena la campana reposo 145
          146 baja el reloj de arena dando media vuelta y se posa junto al libro (150)                 reposo 153-154
          155 llega la hoja del disco menta (159) y la chincheta la clava (161)                        reposo 163-166
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.7, 14, 24)
ACCIONES = dict(busca=[1, 34], rellena=[35, 70], fallos=[71, 102], alcance=[103, 134], guarda=[135, 166])
# La lupa en lo alto y en sus dos barridos, la tira pasada, la pluma en el aire, las piezas y los discos al asomar, el
# campanazo, las cintas en lo alto de su arco, la tapa de canto, el reloj de arena al asomar y de lado, y la hoja.
EXTREMOS = [3, 9, 16, 28, 36, 38, 45, 53, 60, 64, 72, 82, 91, 95, 107, 117, 126, 140, 141, 146, 148, 155, 157]
# La lupa, apartada y quieta; la casilla coral, crecida; el tercer disco, puesto; el libro, cerrado; el reloj, posado.
LATE_ANCHORS = {"lupa": 30, "busca": 30, "fallos": 94, "guarda": 142, "arena": 150}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "libro": (-0.55, -0.4669, 1.4998),  # el centro del libro, abajo, entre las dos páginas (abierto, 1-141)
    "renglon": (0.25, 0.2652, 2.3011),  # el primer renglón, en la página derecha (1-141)
    "lupa": (0.75, -0.9298, 2.0858),  # el centro del aro, apartada sobre la página derecha (30-34)
    "campana": (-0.55, 0.74, 2.98),  # la copa de la campana, en reposo (siempre)
    "servidores": (2.6, -0.45, 1.2),  # lo alto del servidor de banda menta, el del medio (siempre)
    "arena": (-1.8, -1.11, 1.32),  # el cuello del reloj de arena, posado junto al libro (150-166)
    "busca": (-1.055, -0.6415, 1.9812),  # la casilla coral, crecida sobre la tira levantada (30-34)
    "rellena": (-1.35, 0.2652, 2.3011),  # el primer renglón, en la página izquierda (43-141)
    "fallos": (-1.055, -0.687, 1.3439),  # el tercer disco coral, en el último renglón (94-102)
    "alcance": (0.92, 0.2652, 2.3011),  # el canto de la página de donde salen las tres cintas (104-134)
    "guarda": (0.27, -0.3126, 1.9763),  # el centro de la tapa del libro cerrado (142-166)
    "foco": (-0.55, -0.2312, 2.1757),  # sobre el libro, entre las dos páginas
}

S = 0.35
RADIO = 3.0  # la peana, para dejar aire a los lados con esta cámara
FIN = ACCIONES["guarda"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"

VERDE, VERDE_2 = "#1f5a44", "#174536"
ROBLE, ROBLE_2, ROBLE_3 = "#b98f5c", "#9c7444", "#7a5a32"
MARFIL, MARFIL_2, TIRA_C = "#f7efdc", "#e6d9bb", "#fffaf0"
TINTA, VIOLETA, AZUL = "#2c4470", "#7a62c9", "#2f4f8f"
ARENA, VIDRIO = "#e2b56a", "#d9eef2"
PIEDRA, ALFOMBRA, ALFOMBRA_2 = "#ddd6c6", "#8196ab", "#a9b9c9"
BURDEOS, CANO, PIEL = "#7a2f3a", "#c9ccd2", "#be7556"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# El atril: un escritorio con el tablero inclinado. El libro va en el tablero: x a lo ancho, y cuesta arriba (de -1 a 1)
# y z hacia fuera de la página.
CX, MESA, INCLINA = -0.55, 0.86, 46.0
BISAGRA = (CX, -0.8, MESA + 0.03)  # el canto bajo del tablero
CENTRO, HOLGURA = 1.12, 0.024  # centro del libro, cuesta arriba, y lo que lo levantan sus cantoneras
LOMO, TAPA, HOJAS = 0.14, 0.05, 0.11  # medio lomo, grosor de una tapa y de un taco de hojas
PAGINA = 1.45 - LOMO - 0.03  # ancho de un taco de hojas
PZ = TAPA + HOJAS  # la cara de las páginas
FILAS = (0.67, 0.22, -0.23, -0.68)  # los cuatro renglones; cada uno cruza las dos páginas
COLS = (-1.105, -0.505, 0.505, 1.105)  # sus cuatro casillas, dos por página
CASILLA, BAJO, RENGLON = (0.54, 0.32), -0.035, 0.185  # la casilla, su centro y el trazo, medidos desde el renglón
LARGOS = ((1.1, 0.7), (0.8, 1.05), (1.14, 0.9), (0.95, 0.6))  # trazos antiguos: página izquierda y derecha
CAMPANA = (CX, 1.0, 3.38)
TINTERO = (CX + 1.6, -1.15, MESA)
RELOJ = (CX - 1.25, -1.11, MESA)  # donde se posa el reloj de arena
SERVIDORES = ((2.25, -1.45), (2.6, -0.45), (2.15, 0.6))
ALTO_S = 0.8
ARCHIVERA, TALLA = (1.82, -0.8), 0.75
C, SN = cos(deg(INCLINA)), sin(deg(INCLINA))


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def atril(p):
    """Un punto del tablero (a lo ancho, cuesta arriba desde el canto bajo, hacia fuera), en la maqueta."""
    return BISAGRA[0] + p[0], BISAGRA[1] + p[1] * C - p[2] * SN, BISAGRA[2] + p[1] * SN + p[2] * C


def mundo(p):
    """Un punto del libro, en la maqueta."""
    return atril((p[0], p[1] + CENTRO, p[2] + HOLGURA))


def local(d):
    """Un desplazamiento del mundo, medido en el libro."""
    return d[0], d[1] * C + d[2] * SN, -d[1] * SN + d[2] * C


def eje(d):
    """Giro que lleva el eje +z a la dirección `d`."""
    return -asin(d[1] / hypot(*d)), atan2(d[0], d[2]), 0


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return eje(tuple(-v for v in d))


def tiende(a, b):
    """Giro que lleva el eje +x de `a` hacia `b`, con la pieza plana (sin alabeo)."""
    d = tuple(q - p for p, q in zip(a, b))
    return 0, -asin(d[2] / hypot(*d)), atan2(d[1], d[0])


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


def bote(f, golpes):
    """Salto tras cada golpe {pose: (alto, poses que dura)}: vale cero en el golpe y desde que acaba."""
    for a, (alto, n) in golpes.items():
        if 0 < f - a < n:
            return alto * sin(pi * (f - a) / n)
    return 0.0


def onda(f, golpes):
    """Vaivén que se apaga tras cada golpe [(pose, poses que dura, tamaño)]."""
    for a, n, grados in golpes:
        if 0 < f - a < n:
            t = (f - a) / n
            return grados * sin(2 * pi * max(1, round(n / 4)) * t) * (1 - t)
    return 0.0


def caida(a, b, hasta, alto=0.9, ultima=FIN):
    """(sitio, forma) de una pieza plana que cae sobre la página entre `a` y `b`. Solo se ve de `a` a `ultima`."""
    desde = suma(hasta, local((0, 0.1, alto)))
    sitios, formas = (dict(v) for v in valores_cae(a, b, desde, hasta))

    def forma(f):
        if not a <= f <= ultima:
            return (HIDE,) * 3
        ancho, _, aplasta = formas.get(f, (1, 1, 1))
        return ancho, aplasta, 1
    return (lambda f: sitios.get(f, desde if f < a else hasta)), forma


def casilla(k, fila, alto=0.0, dx=0.0, dy=0.0):
    return COLS[k] + dx, FILAS[fila] + BAJO + dy, PZ + alto


# Golpes: lo que cae en la página, el libro al cerrarse y el reloj de arena al posarse.
GOLPES_LIBRO = {41: (0.02, 2), 48: (0.02, 2), 56: (0.02, 2), 63: (0.02, 2), 75: (0.035, 3), 85: (0.05, 3),
                94: (0.12, 4), 142: (0.09, 3), 150: (0.03, 2), 161: (0.02, 2)}
GOLPES_MESA = {94: (0.05, 3), 142: (0.09, 3), 150: (0.07, 3)}
GOLPES_SUELO = {94: (0.05, 3), 142: (0.07, 3)}
CAMPANADAS = ((27, 4, 12.0), (63, 4, 10.0), (75, 5, 20.0), (85, 5, 30.0), (94, 5, 46.0), (142, 3, 18.0))
VAIVEN = ((27, 4, 5.0), (94, 5, 7.0), (142, 3, 7.0), (150, 3, 5.0))

# La lupa: el centro del aro, medido en el libro; el mango sale hacia abajo a la derecha y gira sobre el aro.
L0, LF = (0.9, 0.85, 0.9), (1.3, -0.35, 0.9)
LUPA = pista((1, L0), (3, suma(L0, (0.05, 0.06, 0.08))), (9, casilla(0, 0, 0.2, -0.05, -0.04)),
             (11, casilla(0, 0, 0.3)), (12, casilla(0, 0, 0.3)), (16, casilla(3, 1, 0.3, 0.07)),
             (17, casilla(3, 1, 0.3)), (21, casilla(1, 2, 0.24, -0.09)), (23, casilla(1, 2, 0.3)),
             (25, casilla(1, 2, 0.7, 0.1, 0.05)), (30, LF))
LUPA_G = pista((1, -22.0), (9, 8.0), (11, 0.0), (12, 0.0), (16, 16.0), (17, 10.0), (21, -14.0), (23, -6.0), (30, 50.0))
# La tira del tercer renglón (altura sobre la página) y su casilla coral (tamaño).
TIRA = sigue([(1, 0.0)], valores_gesto(24, 29, 0.0, 0.36, 0, 0.14))
CORAL = sigue([(1, 1.0)], valores_gesto(26, 30, 1.0, 1.5, 0, 0.2))

# La pluma: la punta, en el mundo. Escribe el renglón de lado a lado y marca cada casilla por su derecha.
PUNTA = suma(TINTERO, (0, 0, 0.06))
EJE_TINTERO, EJE_ESCRIBE = (0.25, -0.1, 1.0), (0.6, -0.04, 0.71)
ANCHO_R = 2.72  # largo del renglón, de página a página


def al_renglon(t, alto=0.012):
    return mundo((-ANCHO_R / 2 + ANCHO_R * t, FILAS[0] + RENGLON, PZ + alto))


def junto(k, alto=0.14):
    return mundo(casilla(k, 0, alto, 0.33, -0.095))


PLUMA = pista((35, al_renglon(0, 0.3)), (36, suma(al_renglon(0, 0.38), (-0.06, 0, 0))), (37, al_renglon(0)),
              (38, al_renglon(1 / 3)), (39, al_renglon(2 / 3)), (40, al_renglon(1)), (42, al_renglon(1, 0.3)),
              (43, al_renglon(1, 0.3)), (45, junto(1)), (46, junto(1, 0.012)), (47, junto(1)), (52, junto(1)),
              (53, junto(2)), (54, junto(2, 0.012)), (55, junto(2)), (59, junto(2)), (60, junto(3)),
              (61, junto(3, 0.012)))
VUELVE = dict(valores_lanza(61, 66, junto(3, 0.012), PUNTA, 0.45))
CAEN = ((38, 43), (45, 50), (53, 58), (60, 65))  # las cuatro piezas del renglón
ASPAS = ((72, 77), (82, 87), (91, 96))  # los tres discos coral


def trazo(f):
    """Parte del renglón ya escrita (0 a 1)."""
    return 0.0 if f < 37 else min(1.0, (f - 37) / 3)


def pluma(f):
    """(punta, eje) de la pluma: escribe en `rellena` y el resto del tiempo descansa en el tintero."""
    if 35 <= f <= 61:
        return PLUMA(f), suma(EJE_ESCRIBE, (0.1 * (-1) ** f if 37 <= f <= 40 else 0.0, 0, 0))
    if 61 < f < 66:
        return VUELVE[f], mezcla(EJE_ESCRIBE, EJE_TINTERO, suave((f - 61) / 5))
    return suma(PUNTA, (0, 0, bote(f, GOLPES_MESA))), EJE_TINTERO


# El libro al cerrarse: giro del lomo; la mitad izquierda gira otro tanto sobre él y acaba encima de la derecha.
CIERRA = sigue([(1, 0.0), (136, 3.0), (137, 7.0), (138, 5.0), (139, 20.0), (140, 46.0), (141, 74.0), (142, 90.0),
                (143, 85.0), (144, 88.5), (145, 90.0)])

# Las cintas: del final del renglón a lo alto de cada servidor, en seis tramos que asoman uno por pose.
CINTAS, TRAMOS = (104, 114, 123), 6
ORIGEN = mundo((1.47, FILAS[0] + BAJO, PZ + 0.03))


def cinta(k, t):
    """Un punto de la cinta `k` (0 a 1): sube desde el renglón y baja al servidor."""
    fin = (*SERVIDORES[k], S + ALTO_S + 0.1)
    medio = suma(mezcla(ORIGEN, fin, 0.5), (0.2, 0, 1.2 - 0.2 * k))
    return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(ORIGEN, medio, fin))


def llega(k):
    """Pose en que la cinta `k` toca su servidor."""
    return CINTAS[k] + TRAMOS - 1


def salto(k, f):
    return bote(f, {llega(k): (0.14, 3)})


# El reloj de arena (su base) y la hoja del disco menta (en el libro, sobre el tablero libre de la izquierda).
ARENA_CAE = tuple(dict(v) for v in valores_cae(146, 152, suma(RELOJ, (0, 0, 1.55)), RELOJ))
VUELTA = pista((146, 0.0), (150, 180.0))
HOJA_FIN = (-0.85, 0.38, 0.004 - HOLGURA)
HOJA_VUELA = dict(valores_lanza(155, 159, suma(HOJA_FIN, local((-0.5, -0.5, 0.95))), HOJA_FIN, 0.25))
HOJA_G = pista((155, (-20.0, 10.0, 26.0)), (159, (0.0, 0.0, 0.0)))
CLAVA = sigue([(1, 0.9), (159, 0.9), (160, 0.5), (161, 0.0)])

# La archivera: rumbo del cuerpo, cabeza (cabeceo + abajo, ladeo, giro + a su izquierda), brazos y sustos.
FRENTE, AL_LIBRO, A_LOS_SERVIDORES = -30.0, -62.0, 10.0
RUMBO = pista((1, FRENTE), (2, FRENTE), (7, AL_LIBRO), (104, AL_LIBRO), (108, FRENTE), (113, FRENTE),
              (117, A_LOS_SERVIDORES), (134, A_LOS_SERVIDORES), (135, AL_LIBRO), (158, AL_LIBRO), (163, FRENTE))
MIRA = pista((1, (0, 0, 0)), (2, (0, 0, 0)), (7, (-16, 0, -14)), (12, (-16, 0, -14)), (16, (-12, 0, 6)),
             (17, (-12, 0, 6)), (21, (-8, 0, -20)), (23, (-8, 0, -20)), (26, (-14, 8, -20)), (30, (-10, 0, -20)),
             (34, (-10, 0, -20)), (35, (-12, 0, -24)), (43, (-12, 0, -24)), (46, (-12, 0, -18)), (51, (-12, 0, -18)),
             (54, (-12, 0, -8)), (59, (-12, 0, -8)), (61, (-12, 0, -2)), (62, (-12, 0, -2)), (66, (10, 0, -7)),
             (70, (10, 0, -7)), (71, (-12, 0, -18)), (73, (-18, 0, -20)), (102, (-18, 0, -20)), (103, (-12, 0, -18)),
             (104, (-12, 0, -18)), (108, (-8, 0, 24)), (113, (-8, 0, 24)), (117, (-4, 0, 14)), (122, (-4, 0, 14)),
             (126, (-2, 0, 20)), (134, (-2, 0, 20)), (135, (-12, 0, -18)), (146, (-12, 0, -18)), (150, (4, 0, -30)),
             (155, (4, 0, -30)), (158, (-14, 0, -24)), (159, (-14, 0, -24)), (163, (0, 0, 6)))
CABECEOS = {41: (1, 2), 48: (1, 2), 56: (1, 2), 63: (1, 2), 143: (-0.6, 2), 160: (1, 2)}
SUSTOS = {75: (0.5, 3), 85: (0.7, 3), 94: (1.0, 4)}
SALTOS = {95: (0.1, 3), 143: (0.08, 2)}
SENALA = {-1: (-0.58, -0.71, 0.39), 1: (0.93, 0.1, 0.25)}  # a la casilla coral y a los servidores
GESTO = {-1: pista((24, 0.0), (28, 1.0), (34, 1.0), (35, 0.0)),
         1: pista((123, 0.0), (127, 1.0), (134, 1.0), (135, 0.0))}


def cabeza(f):
    cabeceo, ladeo, giro = MIRA(f)
    return deg(cabeceo + 16 * bote(f, CABECEOS) - 12 * bote(f, SUSTOS)), deg(ladeo), deg(giro)


def brazo(lado, f):
    """Giro del brazo, que cuelga hacia -z: en reposo, señalando o levantado por el susto."""
    d = mezcla((lado * 0.1, -0.06, -1.0), SENALA[lado], GESTO[lado](f))
    return apunta(mezcla(d, (lado * 0.8, -0.35, 0.5), bote(f, SUSTOS)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        libro=mundo((0, -0.45, PZ)),
        renglon=mundo((0.8, FILAS[0] + BAJO, PZ + 0.03)),
        lupa=mundo(LF),
        campana=(CAMPANA[0], CAMPANA[1] - 0.26, CAMPANA[2] - 0.4),
        servidores=(SERVIDORES[1][0], SERVIDORES[1][1], S + ALTO_S + 0.05),
        arena=suma(RELOJ, (0, 0, 0.46)),
        busca=mundo(casilla(1, 2, 0.46, 0, 0.04)),
        rellena=mundo((-0.8, FILAS[0] + BAJO, PZ + 0.03)),
        fallos=mundo(casilla(1, 3, 0.05)),
        alcance=ORIGEN,
        guarda=mundo((0.82, 0.0, 2 * TAPA + 2 * LOMO)),
        foco=mundo((0, 0.2, PZ + 0.3)),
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


def hacer_suelo(parent):
    """Losa clara con un filete de latón y una alfombra azul gris bajo el atril."""
    cyl(parent, (0, 0, S - 0.006), 2.8, 0.03, PIEDRA, 0.006, n=96)
    ring(parent, (0, 0, S + 0.012), 2.62, 0.012, brass())
    cyl(parent, (CX + 0.25, -0.45, S + 0.008), 2.15, 0.024, ALFOMBRA, 0.008, n=80)
    ring(parent, (CX + 0.25, -0.45, S + 0.022), 1.98, 0.01, ALFOMBRA_2)


def hacer_escritorio(parent):
    """Escritorio de roble con tres cajones y el tablero inclinado, apoyado atrás en una barra sobre dos postes.
    Devuelve el grupo del tablero: x a lo ancho, y cuesta arriba desde el canto bajo y z hacia fuera."""
    x, y = CX, -0.3
    box(parent, (x, y, S + 0.04), (3.6, 1.9, 0.09), ROBLE_3, 0.02)
    box(parent, (x, y, S + 0.26), (3.7, 2.0, 0.4), ROBLE, 0.04)
    box(parent, (x, y, MESA - 0.035), (3.84, 2.14, 0.07), ROBLE_2, 0.025)
    for i in (-1, 0, 1):  # cajones con su tirador
        box(parent, (x + i * 1.18, y - 1.005, S + 0.27), (1.06, 0.04, 0.28), ROBLE_2, 0.015)
        cyl(parent, (x + i * 1.18, y - 1.045, S + 0.29), 0.045, 0.05, brass(), 0.012, FRONT, n=24)
    _, barra_y, barra_z = atril((0, 1.75, -0.17))
    for s in (-1, 1):
        cyl(parent, (x + s * 1.5, barra_y, (MESA + barra_z) / 2), 0.07, barra_z - MESA, ROBLE_3, 0.015, n=20)
        ball(parent, (x + s * 1.69, barra_y, barra_z), 0.09, brass(), n=16)
    cyl(parent, (x, barra_y, barra_z), 0.07, 3.36, ROBLE_2, 0.015, (0, pi / 2, 0), n=24)
    t = group("Tablero", parent, BISAGRA, (deg(INCLINA), 0, 0))
    box(t, (0, 1.1, -0.05), (3.5, 2.2, 0.1), ROBLE_2, 0.03)
    box(t, (0, 0.05, 0.068), (3.3, 0.1, 0.15), ROBLE_3, 0.025)  # el listón que sujeta el libro
    box(t, (0, 0.05, 0.146), (3.1, 0.06, 0.014), brass(), 0.005)
    return t


def hacer_campana(parent):
    """Espadaña de latón detrás del atril, con la campana y su badajo."""
    x, y, z = CAMPANA
    for s in (-1, 1):
        cyl(parent, (x + s * 0.8, y, S + 0.025), 0.13, 0.05, brass(), 0.015, n=28)
        cyl(parent, (x + s * 0.8, y, (S + z + 0.1) / 2), 0.04, z + 0.1 - S, brass(), 0.01, n=16)
        ball(parent, (x + s * 0.8, y, z + 0.12), 0.065, brass(), n=16)
    cyl(parent, (x, y, z), 0.035, 1.6, brass(), 0.01, (0, pi / 2, 0), n=16)
    g = group("Campana", parent, CAMPANA)
    ring(g, (0, 0, -0.04), 0.06, 0.018, brass(rims), rot=FRONT)
    ball(g, (0, 0, -0.2), (0.15, 0.15, 0.08), brass(), n=24)
    cyl(g, (0, 0, -0.39), 0.3, 0.4, brass(), 0.03, n=40, top=0.14)
    ring(g, (0, 0, -0.58), 0.3, 0.028, brass())
    b = group("Badajo", g, (0, 0, -0.22))
    cyl(b, (0, 0, -0.2), 0.012, 0.4, brass(rims), 0.004, n=10)
    ball(b, (0, 0, -0.44), 0.06, brass(rims), n=16)
    graba(g, GIRO, lambda f: (0, deg(onda(f, CAMPANADAS)), 0))
    graba(b, GIRO, lambda f: (0, deg(-0.45 * onda(f, CAMPANADAS)), 0))


def hacer_libro(tablero):
    """Libro abierto: dos tapas verdes con cantoneras, el lomo entre ellas, los tacos de hojas y la cinta azul.
    Devuelve el libro y la mitad izquierda, que al cerrarse gira con el lomo y acaba encima de la derecha."""
    libro = group("Libro", tablero)
    graba(libro, "location", lambda f: (0, CENTRO, HOLGURA + bote(f, GOLPES_LIBRO)))
    ancho = 1.5 - LOMO
    lomo = group("Lomo", libro, (LOMO, 0, TAPA))
    box(lomo, (-LOMO, 0, -TAPA / 2), (2 * LOMO, 2.0, TAPA), VERDE_2, 0.02)
    box(lomo, (-LOMO, 0, 0.004), (2 * LOMO - 0.06, 1.86, 0.016), MARFIL_2, 0.006)
    box(lomo, (-LOMO, -0.03, 0.018), (0.07, 1.9, 0.008), TINTA, 0.003)  # la cinta que marca la página
    mitad = group("Mitad", lomo, (-2 * LOMO, 0, 0))
    for g in (lomo, mitad):
        graba(g, GIRO, lambda f: (0, deg(CIERRA(f)), 0))
    for par, lado, z in ((libro, 1, TAPA), (mitad, -1, 0.0)):
        x0 = LOMO if lado > 0 else 0.0
        box(par, (x0 + lado * ancho / 2, 0, z - TAPA / 2), (ancho, 2.0, TAPA), VERDE, 0.02)
        x = x0 + lado * (0.03 + PAGINA / 2)
        box(par, (x + lado * 0.012, 0, z + HOJAS * 0.3), (PAGINA + 0.03, 1.9, HOJAS * 0.6), MARFIL_2, 0.02)
        box(par, (x, 0, z + HOJAS / 2), (PAGINA, 1.86, HOJAS), MARFIL, 0.03)
        for sy in (-1, 1):  # cantoneras: sobresalen por las dos caras y hacen de pies
            box(par, (x0 + lado * (ancho - 0.1), sy * 0.892, z - TAPA / 2), (0.24, 0.24, TAPA + 0.04), brass(), 0.02)
    # La cara de fuera de la tapa izquierda, que queda arriba al cerrar: filete, placa y dos trazos grabados.
    for sy in (-1, 1):
        box(mitad, (-ancho / 2, sy * 0.84, -TAPA), (ancho - 0.3, 0.03, 0.02), brass(), 0.006)
        box(mitad, (-ancho / 2 + sy * (ancho / 2 - 0.165), 0, -TAPA), (0.03, 1.65, 0.02), brass(), 0.006)
    box(mitad, (-ancho / 2, 0.28, -TAPA), (0.6, 0.36, 0.024), brass(), 0.01)
    for i, w in enumerate((0.4, 0.28)):
        box(mitad, (-ancho / 2, 0.33 - 0.1 * i, -TAPA - 0.012), (w, 0.035, 0.01), VERDE_2, 0.003)
    return libro, mitad


def en_pagina(libro, mitad, p):
    """(padre, sitio) de un punto del libro: lo de la página izquierda cuelga de la mitad que se cierra."""
    return (mitad, (p[0] + LOMO, p[1], p[2] - TAPA)) if p[0] < 0 else (libro, p)


def hacer_pautas(libro, mitad):
    """Las casillas impresas: cuatro por renglón, dos en cada página."""
    for fila in range(4):
        for k in range(4):
            par, p = en_pagina(libro, mitad, casilla(k, fila, 0.002))
            box(par, p, (*CASILLA, 0.012), MARFIL_2, 0.005)


def marca(par, k, p):
    """Apunte antiguo de una casilla: quién, con qué llave, desde dónde y cuándo, en pequeño."""
    if k == 0:
        ball(par, p, (0.09, 0.09, 0.022), TINTA, n=20)
    elif k == 1:
        box(par, suma(p, (0, 0, 0.01)), (0.3, 0.07, 0.02), brass(), 0.008)
    elif k == 2:
        box(par, suma(p, (0, 0, 0.01)), (0.17, 0.17, 0.02), CELESTE, 0.008)
    else:
        ring(par, suma(p, (0, 0, 0.01)), 0.085, 0.018, TINTA)


def hacer_antiguo(libro):
    """Lo ya escrito en `busca`: tres renglones en la página y el tercero en su tira, con la casilla coral.
    Devuelve el grupo de todo, la tira y la casilla coral."""
    todo = group("Escrito", libro)
    tira = group("Tira", todo)
    box(tira, (0, -0.005, 0.006), (2.78, 0.52, 0.012), TIRA_C, 0.005)
    coral_ = group("Casilla coral", tira)
    box(coral_, (0, 0, 0.008), (*CASILLA, 0.016), lit(coral, 0.5), 0.006)
    for i, a in enumerate((45, -45)):
        box(coral_, (0, 0, 0.02 + 0.004 * i), (0.22, 0.05, 0.012), PORCELANA, 0.004, (0, 0, deg(a)))
    for fila in range(4):
        par, z, y = (tira, 0.014, 0.0) if fila == 2 else (todo, PZ, FILAS[fila])
        for lado, largo in zip((-1, 1), LARGOS[fila]):
            x = -ANCHO_R / 2 + largo / 2 if lado < 0 else 0.22 + largo / 2
            box(par, (x, y + RENGLON, z + 0.004), (largo, 0.04, 0.014), TINTA, 0.005)
        for k in range(4):
            if fila == 2 and k != 1:
                box(par, (COLS[k], y + BAJO, z), (*CASILLA, 0.014), MARFIL_2, 0.005)
            if fila != 2 or k != 1:
                marca(par, k, (COLS[k], y + BAJO, z + 0.011))
    return todo, tira, coral_


def silueta(g):
    ball(g, (0, 0.085, 0), (0.08, 0.08, 0.036), TINTA, n=24)
    ball(g, (0, -0.07, 0), (0.15, 0.09, 0.03), TINTA, n=24)


def llave(g):
    """Llave de latón con su ficha violeta, la del segundo factor, con una muesca."""
    ring(g, (-0.17, 0.03, 0.015), 0.06, 0.02, brass())
    box(g, (0.0, 0.03, 0.015), (0.26, 0.04, 0.03), brass(), 0.01)
    box(g, (0.09, -0.01, 0.012), (0.07, 0.07, 0.024), brass(), 0.008)
    cyl(g, (0.17, -0.07, 0.02), 0.09, 0.04, VIOLETA, 0.01, n=32)
    box(g, (0.17, 0.005, 0.023), (0.04, 0.05, 0.046), CARA, 0.006)


def casita(g):
    box(g, (0, -0.07, 0.015), (0.26, 0.16, 0.03), PORCELANA, 0.01)
    cyl(g, (0, 0.055, 0.018), 0.17, 0.036, CELESTE, 0.008, (0, 0, pi / 2), n=3)
    box(g, (0, -0.1, 0.018), (0.07, 0.1, 0.036), CARA, 0.008)


def relojes(g):
    """Dos relojes juntos: cuándo empezó y cuándo acabó."""
    for s, hora in ((-1, 40), (1, -110)):
        cyl(g, (s * 0.125, 0, 0.014), 0.115, 0.028, brass(), 0.008, n=36)
        cyl(g, (s * 0.125, 0, 0.02), 0.09, 0.03, PORCELANA, 0.006, n=32)
        box(g, (s * 0.125, 0.03, 0.038), (0.018, 0.075, 0.008), CARA, 0.003)
        box(g, (s * 0.125 + 0.024 * cos(deg(hora)), 0.024 * sin(deg(hora)), 0.042), (0.062, 0.018, 0.008), CARA, 0.003,
            (0, 0, deg(hora)))


def hacer_renglon(libro, mitad):
    """El renglón nuevo: el trazo, que crece con la pluma, y las cuatro piezas, que caen en sus casillas."""
    for lado in (-1, 1):
        par, p = en_pagina(libro, mitad, (lado * 0.2 - (1 - lado) * 0.58, FILAS[0] + RENGLON, PZ + 0.004))
        g = group("Trazo", par, p)
        box(g, (0.58, 0, 0), (1.16, 0.045, 0.014), TINTA, 0.005)

        def largo(f, lado=lado):
            escrito = min(1.0, max(0.0, (ANCHO_R * trazo(f) - (0.0 if lado < 0 else ANCHO_R / 2 + 0.2)) / 1.16))
            return (escrito, 1, 1) if escrito > 0 else (HIDE,) * 3
        graba(g, "scale", largo)
    for k, (hacer, (a, b)) in enumerate(zip((silueta, llave, casita, relojes), CAEN)):
        sitio, forma = caida(a, b, casilla(k, 0, 0.011), ultima=141)  # al cerrar el libro quedan dentro
        par = en_pagina(libro, mitad, casilla(k, 0))[0]
        g = group("Pieza", par)
        hacer(g)
        graba(g, "location", lambda f, sitio=sitio: en_pagina(libro, mitad, sitio(f))[1])
        graba(g, "scale", forma)


def hacer_aspas(libro):
    """Los tres discos coral con aspa de `fallos`, en la casilla de la llave de los renglones de debajo."""
    for i, (a, b) in enumerate(ASPAS):
        sitio, forma = caida(a, b, casilla(1, i + 1, 0.011), 1.0, ACCIONES["fallos"][1])
        g = group("No", libro)
        cyl(g, (0, 0, 0.0175), 0.2, 0.035, lit(coral, 0.5), 0.01, n=40)
        for j, giro in enumerate((45, -45)):
            box(g, (0, 0, 0.036 + 0.004 * j), (0.25, 0.055, 0.018), PORCELANA, 0.006, (0, 0, deg(giro)))
        graba(g, "location", sitio)
        graba(g, "scale", forma)


def hacer_lupa(plano):
    """Lupa de latón: aro grueso, bisel claro, dos brillos y mango de madera con virola."""
    ve = group("Lupa", plano)
    g = group("Aro", ve)
    ring(g, Z, 0.42, 0.045, brass())
    ring(g, Z, 0.365, 0.012, NIEBLA)
    ring(g, Z, 0.26, 0.014, PORCELANA, a0=1.9, a1=2.7)
    a = deg(-30)
    for d, r, h, color in ((0.52, 0.07, 0.12, brass()), (0.84, 0.055, 0.56, ROBLE_3), (1.13, 0.065, 0.05, brass())):
        cyl(g, (d * cos(a), d * sin(a), 0), r, h, color, 0.015, (0, pi / 2, a), n=20)
    graba(ve, "location", LUPA)
    graba(g, GIRO, lambda f: (0, 0, deg(LUPA_G(f))))
    visible(ve, ACCIONES["busca"])


def anima_tira(tira, coral_):
    graba(tira, "location", lambda f: (0, FILAS[2] + 0.11 * TIRA(f), PZ + 0.012 + TIRA(f)))
    graba(tira, GIRO, lambda f: (deg(39 * TIRA(f)), 0, 0))
    graba(coral_, "location", lambda f: (COLS[1], BAJO, 0.007 + 0.14 * (CORAL(f) - 1)))
    graba(coral_, "scale", lambda f: (CORAL(f),) * 3)


def hacer_pluma(parent):
    """Tintero en la repisa y pluma de ave con plumín de latón; el origen de la pluma es su punta."""
    t = group("Tintero", parent)
    cyl(t, (0, 0, 0.068), 0.13, 0.14, PORCELANA, 0.03, n=32, top=0.1)
    ring(t, (0, 0, 0.138), 0.1, 0.016, brass())
    cyl(t, (0, 0, 0.137), 0.085, 0.012, TINTA, 0.003, n=24)
    graba(t, "location", lambda f: suma(TINTERO, (0, 0, bote(f, GOLPES_MESA))))
    g = group("Pluma", parent)
    cyl(g, (0, 0, 0.07), 0.006, 0.14, brass(), 0.002, n=16, top=0.03)
    cyl(g, (0, 0, 0.37), 0.03, 0.46, MARFIL, 0.01, n=16, top=0.02)
    ball(g, (0, 0, 0.72), (0.11, 0.018, 0.3), PORCELANA, n=20)
    ball(g, (0.035, 0, 0.64), (0.07, 0.022, 0.2), NIEBLA, n=16)
    cyl(g, (0, 0, 0.76), 0.012, 0.5, TINTA, 0.004, n=8)
    graba(g, "location", lambda f: pluma(f)[0])
    graba(g, GIRO, lambda f: eje(pluma(f)[1]))


def hacer_servidores(parent, giro):
    """Tres torres pequeñas de porcelana con frente azul tinta, tres ranuras, piloto y banda: ámbar, menta y marfil."""
    for k, ((x, y), banda) in enumerate(zip(SERVIDORES, (lit(amber, 0.4), lit(mint, 0.4), MARFIL))):
        g = group("Servidor", parent, Z, (0, 0, deg(giro)), ALTO_S / 1.5)
        box(g, (0, 0, 0.75), (0.55, 0.5, 1.5), PORCELANA, 0.05)
        box(g, (0, -0.252, 0.72), (0.43, 0.03, 1.0), AZUL, 0.012)
        for i in range(3):
            box(g, (0, -0.27, 0.42 + 0.2 * i), (0.3, 0.02, 0.07), CARA, 0.008)
        luces = [cyl(g, (0, -0.272, 1.08), 0.07, 0.03, lit(color, fuerza), 0.008, FRONT, n=24)
                 for color, fuerza in ((CELESTE, 1.0), (amber, 2.0))]
        box(g, (0, 0, 1.36), (0.575, 0.525, 0.14), banda, 0.02)
        graba(g, "location", lambda f, k=k, x=x, y=y: (x, y, S + salto(k, f)))
        visible(luces[1], (llega(k), ACCIONES["alcance"][1]))
        graba(luces[0], "scale", lambda f, k=k: (HIDE,) * 3 if llega(k) <= f <= ACCIONES["alcance"][1] else (1, 1, 1))


def hacer_cintas(parent):
    """Tres cintas de latón del renglón a los servidores, con su broche en la punta y la grapa de donde salen."""
    fin = ACCIONES["alcance"][1]
    g = group("Grapa", parent, ORIGEN, (deg(INCLINA), 0, 0))
    box(g, Z, (0.1, 0.24, 0.05), brass(), 0.015)
    visible(g, ACCIONES["alcance"])
    for k, asoma in enumerate(CINTAS):
        for i in range(TRAMOS):
            a, b = cinta(k, i / TRAMOS), cinta(k, (i + 1) / TRAMOS)
            largo = hypot(*(q - p for p, q in zip(a, b)))
            tramo = box(parent, mezcla(a, b, 0.5), (largo * 1.02, 0.1, 0.018), brass(), 0.006, tiende(a, b))
            visible(tramo, (asoma + i, fin))
        broche = group("Broche", parent)
        ball(broche, Z, 0.09, brass(), n=20)
        ring(broche, Z, 0.12, 0.014, brass(rims))
        graba(broche, "location", lambda f, k=k, asoma=asoma: suma(
            cinta(k, min(1.0, max(0.0, (f - asoma + 1) / TRAMOS))), (0, 0, salto(k, f))))
        visible(broche, (asoma, fin))


def hacer_reloj(parent):
    """Reloj de arena grande: dos tapas de latón, tres varillas y dos ampollas, una llena de arena. Cae girando."""
    ve = group("Reloj de arena", parent)
    g = group("Ampollas", ve, (0, 0, 0.46))
    for s in (-1, 1):
        cyl(g, (0, 0, s * 0.43), 0.19, 0.06, brass(), 0.02, n=40)
    for x, y in ((-0.155, 0), (0.155, 0), (0, 0.155)):
        cyl(g, (x, y, 0), 0.016, 0.82, brass(rims), 0.004, n=12)
    cyl(g, (0, 0, 0.2), 0.035, 0.38, VIDRIO, 0.01, n=32, top=0.15)
    cyl(g, (0, 0, -0.2), 0.15, 0.38, ARENA, 0.01, n=32, top=0.035)  # la arena: abajo al llegar, arriba tras la vuelta
    ring(g, Z, 0.045, 0.02, brass())
    sitios, formas = ARENA_CAE
    primero, ultimo = sitios[146], sitios[152]
    graba(ve, "location", lambda f: suma(sitios.get(f, primero if f < 146 else ultimo), (0, 0, -0.003)))
    graba(ve, "scale", lambda f: (HIDE,) * 3 if f < 146 else formas.get(f, (1, 1, 1)))
    graba(g, GIRO, lambda f: (0, deg(VUELTA(f)), 0))


def hacer_hoja(plano):
    """Hoja con dos renglones y el disco menta del visto, y la chincheta de latón que la clava en el tablero."""
    ve = group("Hoja", plano)
    box(ve, (0, 0, 0.006), (0.66, 0.84, 0.012), MARFIL, 0.004)
    for i, w in enumerate((0.42, 0.3)):
        box(ve, (-0.06 - 0.06 * i, 0.2 - 0.09 * i, 0.012), (w, 0.03, 0.01), TINTA, 0.003)
    cyl(ve, (0, -0.13, 0.022), 0.18, 0.03, lit(mint, 0.6), 0.008, n=40)
    line(ve, [(-0.09, -0.13, 0.045), (-0.02, -0.2, 0.045), (0.1, -0.05, 0.045)], 0.022, PORCELANA)
    graba(ve, "location", lambda f: HOJA_VUELA.get(f, HOJA_FIN))
    graba(ve, GIRO, lambda f: tuple(deg(v) for v in HOJA_G(f)))
    graba(ve, "scale", lambda f: (HIDE,) * 3 if f < 155 else (1.06, 1.06, 1) if f == 161 else (1, 1, 1))
    pin = group("Chincheta", plano)
    cyl(pin, (0, 0, 0.005), 0.012, 0.05, brass(rims), 0.003, n=10)
    cyl(pin, (0, 0, 0.03), 0.075, 0.022, brass(), 0.008, n=28)
    ball(pin, (0, 0, 0.041), (0.055, 0.055, 0.03), brass(), n=20)
    graba(pin, "location", lambda f: suma(HOJA_FIN, (0, 0.33, 0.012 + CLAVA(f))))
    visible(pin, (159, FIN))


def hacer_archivera(parent, giro):
    """La archivera: chaqueta burdeos, pelo corto cano y gafas de latón. Mira lo que pasa, señala y se asusta."""
    raiz = group("Archivera", parent)
    c = group("Cuerpo", raiz, Z, Z, TALLA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), "#3a2a2e", 0.035)
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.078, BURDEOS)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, BURDEOS, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, MARFIL, 0.008)
        ball(b, (0, 0, -0.43), 0.07, PIEL)
        graba(b, GIRO, lambda f, s=s: brazo(s, f))
    cyl(c, (0, 0, 0.68), 0.22, 0.46, BURDEOS, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.225, 0.05, "#3a2a2e", 0.012)
    box(c, (0, -0.2, 0.72), (0.03, 0.03, 0.3), MARFIL, 0.008, (deg(5), 0, 0))
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.045, 0.21), (0.212, 0.185, 0.185), CANO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), CARA)
        ring(n, (s * 0.078, -0.192, 0.15), 0.052, 0.01, brass(), rot=FRONT)
    box(n, (0, -0.196, 0.155), (0.06, 0.012, 0.012), brass(), 0.004)
    graba(raiz, "location", lambda f: (*ARCHIVERA, S + bote(f, SALTOS)))
    graba(c, GIRO, lambda f: (0, 0, deg(RUMBO(f) + giro - CAMERA[2])))
    graba(n, GIRO, cabeza)


def hacer_contexto(parent):
    """Planta y dos libros viejos con una taza. La planta se mece con los golpes y lo demás bota."""
    m = group("Planta", parent, (-1.95, -1.7, S))
    cyl(m, (0, 0, 0.15), 0.15, 0.3, BARRO, 0.03, n=32, top=0.2)
    ring(m, (0, 0, 0.29), 0.2, 0.022, BARRO)
    mata = group("Mata", m, (0, 0, 0.29))
    for i, (giro, incl, alto) in enumerate(((20, 6, 0.78), (110, 15, 0.6), (200, 12, 0.7), (290, 16, 0.58))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=8)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    graba(mata, GIRO, lambda f: (deg(0.6 * onda(f, VAIVEN)), deg(onda(f, VAIVEN)), 0))
    pila = group("Libros viejos", parent, (-0.6, -2.15, S), (0, 0, deg(-12)))
    for i, (color, giro) in enumerate((("#6f8aa3", 0), ("#8c7fa8", 7))):
        g = group("Libro viejo", pila, Z, (0, 0, deg(giro)))
        box(g, (0, 0, 0.06), (0.8, 0.56, 0.12), color, 0.02)
        box(g, (0.04, -0.04, 0.06), (0.74, 0.5, 0.085), MARFIL, 0.012)
        graba(g, "location", lambda f, i=i: (0, 0, 0.123 * i + (i + 1) * 0.4 * bote(f, GOLPES_SUELO)))
    t = group("Taza", pila)
    cyl(t, (0, 0, 0.012), 0.15, 0.024, MARFIL, 0.008, n=32)
    cyl(t, (0, 0, 0.11), 0.075, 0.17, PORCELANA, 0.02, n=32, top=0.09)
    cyl(t, (0, 0, 0.19), 0.075, 0.014, "#5a3524", 0.004, n=28)
    ring(t, (0.105, 0, 0.11), 0.05, 0.016, PORCELANA, rot=FRONT)
    graba(t, "location", lambda f: (0.1, 0.02, 0.247 + 1.6 * bote(f, GOLPES_SUELO)))


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    giro = cfg.get("angle", CAMERA[2])
    hacer_suelo(parent)
    tablero = hacer_escritorio(parent)
    hacer_campana(parent)
    libro, mitad = hacer_libro(tablero)
    hacer_pautas(libro, mitad)
    antiguo, tira, coral_ = hacer_antiguo(libro)
    anima_tira(tira, coral_)
    visible(antiguo, ACCIONES["busca"])
    hacer_renglon(libro, mitad)
    hacer_aspas(libro)
    plano = group("Plano del libro", tablero, (0, CENTRO, HOLGURA))  # lo que se mueve sobre el libro sin botar con él
    hacer_lupa(plano)
    hacer_hoja(plano)
    hacer_pluma(parent)
    hacer_servidores(parent, giro)
    hacer_cintas(parent)
    hacer_reloj(parent)
    hacer_archivera(parent, giro)
    hacer_contexto(parent)
    return dict(ACCIONES)
