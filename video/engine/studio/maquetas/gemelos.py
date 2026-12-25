"""Los dos controladores gemelos: se escribe en cualquiera y se copia al otro (valor del fabricante: Microsoft).

Dos torres de porcelana enormes con el directorio, un libro de tapas cian, abierto en el frente. Entre ellas, una
pasarela cobalto por la que cruza todo lo que se dicen. A los lados, en sus taburetes, el técnico (chaleco cian) y la
técnica (mono ámbar). Suelo cobalto, una canaleta, una caja de herramientas y una planta. No hay letras ni cifras.

- `copia`: el técnico pega una nota ámbar en el libro izquierdo; se vuelve un renglón, un pulso cruza la pasarela y el
  mismo renglón aparece en el derecho. Los dos pilotos menta se rodean de un aro.
- `choca`: (corte) una nota celeste en un libro y, un instante después, una ámbar en el otro. Chocan en la pasarela; la
  ámbar, la última, queda escrita en los dos libros y la celeste cae al suelo.
- `pregunta`: (corte) llega una llave al controlador derecho, que no la reconoce y se echa atrás en ámbar. Pregunta con
  un sobre; el izquierdo repasa su libro, contesta con un sello menta y el derecho la acepta.
- `apaga`: (corte) el izquierdo tiembla, cierra el libro, se apaga y se queda vencido; el derecho sigue en menta. Al
  técnico se le cae la llave inglesa delante del apagado.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  copia     1 el técnico pega la nota en el libro izquierdo (toca en 9)                          reposo 10-11
           11 la nota corre a su sitio y se vuelve renglón (16); aro, visto; la torre se mece     reposo 20
           21 el pulso cruza (21-27); el mismo renglón aparece en el derecho, con aro y visto     reposo 31-34
  choca    35 se pegan la nota celeste (40) y la ámbar (44)                                       reposo 46-47
           47 toman impulso, chocan en la pasarela (52) y rebotan                                 reposo 56-57
           57 la ámbar se dobla en dos y entra en los dos libros (63); la celeste cae             reposo 67-70
  pregunta 71 la llave vuela a la cerradura (77); el derecho se echa atrás, piloto ámbar          reposo 81
           82 el sobre cruza (82-87); el izquierdo se asoma, repasa su libro y lo encuentra (89)  reposo 90-91
           92 vuelve el sobre con sello (92-97); el derecho se endereza y se pone en menta        reposo 101-104
  apaga   105 el izquierdo tiembla y su piloto parpadea                                           reposo 114-115
          115 el libro se cierra (121), se apaga la torre y se vence                              reposo 124-125
          125 cae la llave inglesa (129) y rebota; el aro menta marca al derecho                  reposo 133-136

La escena está girada `ESC` grados: con la cámara de la ficha, x va a la derecha de la pantalla e y hacia el fondo.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tan

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, group, ice, ink, key, line, lit, mint, rims, ring, shade

CAMERA = (6.6, 1.35, -8, 15)
ACCIONES = dict(copia=[1, 34], choca=[35, 70], pregunta=[71, 104], apaga=[105, 136])
# La nota atrás, el pulso, la torre al mecerse, el choque, las notas en vuelo, las torres al mecerse, la derecha
# echada atrás, el libro a medio cerrar, la torre vencida del todo y la llave inglesa cayendo.
EXTREMOS = [4, 24, 28, 52, 60, 64, 79, 118, 122, 128]
# El renglón ya copiado; las notas, juntas; la torre derecha, echada atrás; la izquierda, apagada y vencida.
LATE_ANCHORS = {"copia": 31, "choca": 52, "pregunta": 81, "apaga": 125}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "dc1": (-2.198, 0.1724, 2.98),
    "dc2": (2.1604, -0.4401, 2.98),
    "libro1": (-1.5647, 0.0781, 2.22),
    "libro2": (1.5256, -0.3562, 2.22),
    "pasarela": (0.3237, -0.5706, 1.5),
    "copia": (1.75, -0.5624, 1.9),
    "choca": (-0.0445, -0.3169, 2.0),
    "pregunta": (1.774, -0.3163, 2.8735),
    "apaga": (-1.7666, 0.1876, 2.868),
    "foco": (-0.0139, -0.099, 1.1),
}

S = 0.38  # suelo: la tarima cobalto que cubre la tapa de la peana
FIN = ACCIONES["apaga"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]

COBALTO, COBALTO_2, COBALTO_3 = "#1d4fbf", "#16398f", "#3f78e0"
CIAN, CIAN_2 = "#22b9d6", "#1590ab"
MARFIL, CREMA = "#f6ecd2", "#dfd0ab"
TINTA = "#6d9fcf"
MENTA = "#18c79c"
CAMISA, NARANJA = "#e9eef2", "#e79a2d"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Controlador, en su propio sistema: origen en el centro de la base y frente hacia -y.
TW, TD = 1.44, 1.0  # y 2.7 de alto
LOMO = (0, -0.6, 1.6)  # el eje del libro
VUELO = 10  # cuánto se adelanta el canto de cada hoja, en grados
PILOTO = (0, -0.53, 2.44)
# Las dos torres: centro y giro hacia el centro de la escena.
TORRE = {-1: (-1.72, 0.5), 1: (1.72, 0.5)}
GIRA = {-1: 14, 1: -14}
SITIO = (0.31, -0.115, -0.08)  # el renglón que cambia, en la hoja derecha
PASARELA_Z, NOTA_Z = 1.62, 1.8  # tapa de la pasarela y centro de una nota apoyada en ella
CERRADURA = (0, -0.62, 0.24)
CANAL = (-1.31, 0.16)  # frente y alto de la canaleta, donde se apoya lo que cae
ESCALON = 0.4
GENTE = 2.42


# Movimiento, sin Blender -----------------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(*ps):
    return tuple(sum(v) for v in zip(*ps))


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def curva(valores):
    """Los valores de un gesto (`valores_gesto`, `valores_lanza`) como función de la pose."""
    d, a, b = dict(valores), valores[0], valores[-1]
    return lambda f: a[1] if f < a[0] else b[1] if f > b[0] else d[f]


def temblor(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)], quieta fuera de ellas."""
    d = {}
    for a, b, grados in tramos:
        d.update(valores_sacude(a, b, grados))
    return lambda f: d.get(f, 0)


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


BROTE = (0.5, 1.28, 1.12, 0.97)


def visible(ob, *tramos):
    """Solo se ve en los tramos (primera, última[, brota]). Con `brota`, crece, se pasa y se asienta en cuatro poses."""
    def talla(f):
        for a, b, *brota in tramos:
            if a <= f <= b:
                k = BROTE[f - a] if brota and f - a < len(BROTE) else 1
                return (k, k, k)
        return (HIDE,) * 3
    graba(ob, "scale", talla)


# Las torres ------------------------------------------------------------------------------------------
# Inclinación de cada torre en grados, + hacia +x. Se apoya en el canto de su base, nunca se hunde.

_mece = temblor((16, 20, 2.2), (63, 67, 2.2), (106, 114, 4.5))
_mira = pista((83, 0), (87, 3.6), (93, 3.6), (98, 0))
_vence = pista((115, 0), (117, 0.8), (122, -5.6), (124, -4.4))
_bota = temblor((27, 31, 2.2), (63, 67, 2.2))
_duda = pista((76, 0), (79, 6.4), (81, 5), (96, 5), (99, -1.2), (101, 0))
INCLINA = {-1: lambda f: _mece(f) + _mira(f) + _vence(f), 1: lambda f: _bota(f) + _duda(f)}


def apoyo(lado, f):
    """Posición y giro de una torre en la pose `f`."""
    a = deg(INCLINA[lado](f))
    k = TW / 2 if a > 0 else -TW / 2
    dx, dy = gira((k * (1 - cos(a)), 0), GIRA[lado])
    x, y = TORRE[lado]
    return (x + dx, y + dy, S + k * sin(a)), (0, a, deg(GIRA[lado]))


def en_torre(lado, p, f):
    """Un punto de la torre, en la escena."""
    (x, y, z), (_, a, _) = apoyo(lado, f)
    dx, dy = gira((p[0] * cos(a) + p[2] * sin(a), p[1]), GIRA[lado])
    return x + dx, y + dy, z - p[0] * sin(a) + p[2] * cos(a)


def en_libro(lado, hoja, p, f):
    """Un punto de una hoja abierta (-1 izquierda, 1 derecha), medido desde el lomo, en la escena."""
    return en_torre(lado, suma((*gira(p, -hoja * VUELO), p[2]), LOMO), f)


# Lo que viaja ----------------------------------------------------------------------------------------


def pega(lado):
    """Donde cada uno pega su nota: la hoja de fuera."""
    return en_libro(lado, lado, (lado * 0.36, -0.13, 0), 10)


def renglon(lado, f=10):
    return en_libro(lado, 1, SITIO, f)


def espejo(p, lado):
    return -lado * p[0], *p[1:]


_L, _R = renglon(-1), renglon(1)
nota_copia = pista((1, (-1.98, -1.02, 1.74)), (4, (-2.06, -1.08, 1.6)), (9, pega(-1)))
_corre = curva(valores_gesto(11, 15, pega(-1), _L, 0.1, 0.05))


def camino_copia(f):
    return nota_copia(f) if f < 11 else _corre(f)


def camino_choque(lado):
    """De la mano al libro y del libro al centro de la pasarela, donde choca en 52, rebota y se posa."""
    toca = 40 if lado < 0 else 44
    lejos = espejo((-1.98, -1.02, 1.74), lado)
    mano = pista((35, lejos), (toca - 3, suma(lejos, (lado * 0.08, -0.06, -0.14))), (toca, pega(lado)))
    atras = suma(pega(lado), (lado * 0.1, -0.12, 0.05))
    va = curva(valores_lanza(49, 52, atras, (lado * 0.21, -0.32, NOTA_Z + 0.1), 0.16))
    bota = curva(valores_lanza(52, 56, (lado * 0.21, -0.32, NOTA_Z + 0.1), (lado * 0.56, -0.22, NOTA_Z), 0.2))
    recula = pista((47, pega(lado)), (49, atras))
    return lambda f: mano(f) if f < 47 else recula(f) if f < 49 else va(f) if f < 52 else bota(f)


CHOQUE = {lado: camino_choque(lado) for lado in (-1, 1)}
_posada = (0.56, -0.22, NOTA_Z)
_salta = pista((57, _posada), (58, suma(_posada, (0, 0, 0.12))))
_dobla = {lado: curva(valores_lanza(58, 62, suma(_posada, (0, 0, 0.12)), renglon(lado), 0.32 if lado < 0 else 0.2))
          for lado in (-1, 1)}
# La celeste salta por delante y queda apoyada en la canaleta.
CAIDA = -52


def yace(largo, x):
    """Centro de una pieza de `largo` tumbada contra la canaleta, con el pie en el suelo."""
    a = deg(-CAIDA)
    pie = CANAL[0] - 0.02 - (CANAL[1] + 0.02) * tan(a)
    return x, pie + largo / 2 * sin(a), S + 0.02 + largo / 2 * cos(a)


_cae = curva(valores_lanza(57, 62, (-0.56, -0.22, NOTA_Z), yace(0.34, -0.62), 0.22))


def camino_ambar(lado):
    return lambda f: CHOQUE[1](f) if f <= 56 else _salta(f) if f <= 58 else _dobla[lado](f)


def camino_celeste(f):
    return CHOQUE[-1](f) if f <= 56 else _cae(f)


def ida(f):
    """El sobre: del libro derecho al izquierdo entre 82 y 87, en dos saltos."""
    a, b = (en_libro(lado, -lado, (-lado * 0.3, -0.2, 0), 10) for lado in (1, -1))
    t = min(1, max(0, (f - 82) / 5))
    x, y, z = mezcla(a, b, t)
    return x, y - 0.25 * sin(pi * t), z + 0.24 * abs(sin(2 * pi * t))


def vuelta(f):
    return ida(82 + 97 - f)


ESPERA, DENTRO = suma(CERRADURA, (0, 0, 0.16)), suma(CERRADURA, (0, 0, 0.04))
_vuela = curva(valores_lanza(73, 77, (2.0, -1.0, 1.32), en_torre(1, ESPERA, 77), 0.25))
_mano_llave = pista((71, (2.0, -1.0, 1.46)), (73, (2.0, -1.0, 1.32)))
_encaja = pista((77, ESPERA), (97, ESPERA), (101, DENTRO))


def camino_llave(f):
    return _mano_llave(f) if f < 73 else _vuela(f) if f < 77 else en_torre(1, _encaja(f), f)


INGLESA, AUMENTA = 0.95, 1.28  # largo de la llave inglesa
_en_mano = pista((105, (-1.98, -1.0, 1.72)), (109, (-2.06, -1.06, 1.86)), (114, (-2.0, -1.0, 1.72)),
                 (121, (-2.0, -1.0, 1.72)), (124, (-1.98, -1.02, 1.8)))
_pie = suma(yace(INGLESA, -1.12), (0, 0, 0.02))
_suelta = curva(valores_lanza(125, 129, (-1.98, -1.02, 1.8), _pie, 0.12))
_rebota = curva(valores_lanza(129, 133, _pie, _pie, 0.1))


def camino_inglesa(f):
    return _en_mano(f) if f < 125 else _suelta(f) if f < 129 else _rebota(f)


# Anclas ----------------------------------------------------------------------------------------------


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        dc1=en_torre(-1, (-0.62, -0.5, 2.6), 1),  # el canto de arriba, a un lado del piloto
        dc2=en_torre(1, (0.62, -0.5, 2.6), 1),
        libro1=en_torre(-1, suma(LOMO, (0, -0.06, 0.24)), 1),
        libro2=en_torre(1, suma(LOMO, (0, -0.06, 0.24)), 1),
        pasarela=(0.4, -0.52, 1.5),
        copia=renglon(1, 31),
        choca=(0, -0.32, NOTA_Z + 0.2),
        pregunta=en_torre(1, PILOTO, 81),
        apaga=en_torre(-1, PILOTO, 125),
        foco=(0, -0.1, 1.1),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Las personas ----------------------------------------------------------------------------------------
# Todo se calcula pose a pose. Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e»), que puede
# ser una función de la pose; el brazo apunta hacia él y se estira lo justo para tocarlo.

HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


class Actor:
    """Persona articulada: sitio (x, y), rumbo en grados (0 mira a -y), salto, cabeza (cabeceo, ladeo, giro) y manos
    {-1: derecha, 1: izquierda}, cada una con sus filas (pose, «c» o «e», punto)."""

    def __init__(self, sitio, rumbo, cabeza, manos, suelo, escala=1.0, bote=lambda f: 0.0):
        self.sitio, self.rumbo, self.cabeza, self.manos = sitio, rumbo, cabeza, manos
        self.suelo, self.escala, self.bote = suelo, escala, bote

    def al_cuerpo(self, p, f):
        dx, dy = gira((p[0] - self.sitio[0], p[1] - self.sitio[1]), -self.rumbo(f))
        e = self.escala
        return dx / e, dy / e, (p[2] - self.suelo - self.bote(f)) / e

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def punto(fila):
            p = fila[2](f) if callable(fila[2]) else fila[2]
            return self.al_cuerpo(p, f) if fila[1] == "e" else p
        filas = self.manos[lado]
        p = punto(filas[-1]) if f >= filas[-1][0] else punto(filas[0])
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f < b[0]:
                p = punto(a) if a[1:] == b[1:] else mezcla(punto(a), punto(b), suave((f - a[0]) / (b[0] - a[0])))
                break
        # Entre dos gestos el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(a - b for a, b in zip(p, hombro))
        falta = max(1, 0.75 * BRAZO / max(hypot(*d), 0.01))
        return tuple(a + b * falta for a, b in zip(hombro, d))

    def brazo(self, lado, f):
        """Giro y escala del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(a - b for a, b in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        largo = hypot(*d)
        return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)

    def anima(self, partes):
        raiz, cuerpo, brazos, cabeza = partes
        graba(raiz, "location", lambda f: (*self.sitio, self.suelo + self.bote(f)))
        graba(cuerpo, "rotation_euler", lambda f: (0, 0, deg(self.rumbo(f))))
        for s, b in brazos.items():
            graba(b, "rotation_euler", lambda f, s=s: self.brazo(s, f)[0])
            graba(b, "scale", lambda f, s=s: self.brazo(s, f)[1])
        graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in self.cabeza(f)))


def figura(par, nombre, torso, mangas, piernas, piel, pelo, escala=1.0):
    """Persona de cabeza grande. Devuelve lo que se anima (raíz, cuerpo, brazos y cabeza)."""
    raiz = group(nombre, par)
    c = group("Cuerpo", raiz, Z, Z, escala)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, piernas, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.5), 0.224, 0.045, ink, 0.012)
    brazos = {}
    for s in (-1, 1):
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, mangas)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, mangas, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        brazos[s] = b
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.05, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink)
    box(n, (0, -0.187, 0.06), (0.07, 0.02, 0.014), "#8d4a3c", 0.006)
    return raiz, c, brazos, n


# El controlador de dominio ---------------------------------------------------------------------------


def controlador(par, nombre):
    """Torre de porcelana con puerta oscura, banda celeste y, en el frente, un libro de tapas cian: el directorio.
    Devuelve la torre, las dos hojas del libro, el piloto menta y las demás luces."""
    g = group(nombre, par)
    box(g, (0, 0, 0.05), (1.36, 0.92, 0.1), CARA, 0.02)
    box(g, (0, 0, 1.33), (TW, TD, 2.5), PORCELANA, 0.09)
    box(g, (0, 0, 2.44), (TW + 0.03, TD + 0.03, 0.27), CELESTE, 0.05)
    box(g, (0, 0, 2.64), (1.3, 0.86, 0.12), NIEBLA, 0.04)
    for x in (-0.3, 0.3):
        box(g, (x, 0, 2.695), (0.34, 0.6, 0.02), CARA, 0.006)
    box(g, (0, -TD / 2 - 0.01, 1.2), (1.24, 0.05, 2.06), CARA, 0.03)
    for z in (0.36, 2.06):
        cyl(g, (-0.64, -TD / 2 - 0.03, z), 0.03, 0.18, brass(), 0.008, n=16)
    box(g, (0.55, -TD / 2 - 0.05, 0.86), (0.045, 0.05, 0.24), brass(), 0.014)
    luces = group("Luces", g)
    for z in (0.34, 0.56):  # dos módulos con rejilla y testigos
        box(g, (0, -TD / 2 - 0.045, z), (1.0, 0.03, 0.17), shade, 0.02)
        box(g, (0.05, -TD / 2 - 0.063, z), (0.36, 0.012, 0.08), ink, 0.004)
        for x, color in ((-0.4, co), (-0.3, mint)):
            cyl(luces, (x, -TD / 2 - 0.07, z), 0.03, 0.014, lit(color, 1.4), 0.004, FRONT, n=16)
    # Piloto: apagado es una lente oscura; encendido, otra pieza menta encima.
    cyl(g, (0, -TD / 2 - 0.02, PILOTO[2]), 0.155, 0.04, CARA, 0.012, FRONT, n=40)
    ring(g, (0, -TD / 2 - 0.045, PILOTO[2]), 0.14, 0.017, brass(), rot=FRONT)
    ball(g, (0, -TD / 2 - 0.04, PILOTO[2]), (0.1, 0.045, 0.1), "#28405c")
    piloto = group("Piloto menta", g, PILOTO)
    ball(piloto, Z, (0.112, 0.06, 0.112), lit(MENTA, 1.7))
    # El libro, en su atril.
    box(g, (0, -0.64, LOMO[2] - 0.57), (1.26, 0.26, 0.05), brass(), 0.016)
    cyl(g, LOMO, 0.045, 1.08, CIAN_2, 0.012, n=20)
    hojas = {}
    for s in (-1, 1):
        h = group("Hoja", g, LOMO, (0, 0, deg(-s * VUELO)))
        box(h, (s * 0.33, 0, 0), (0.66, 0.04, 1.08), CIAN, 0.016)
        box(h, (s * 0.31, -0.035, 0), (0.61, 0.04, 1.0), CREMA, 0.012)
        box(h, (s * 0.3, -0.07, 0), (0.59, 0.04, 0.97), MARFIL, 0.012)
        box(h, (s * 0.645, 0.002, 0), (0.05, 0.055, 0.34), brass(), 0.014)
        hojas[s] = h
    izq, der = hojas[-1], hojas[1]
    cyl(izq, (-0.31, -0.092, 0.34), 0.085, 0.014, TINTA, 0.004, FRONT, n=28)  # el retrato
    ball(izq, (-0.31, -0.09, 0.15), (0.15, 0.012, 0.11), TINTA)
    for z, w in ((-0.04, 0.44), (-0.17, 0.36), (-0.3, 0.44)):
        box(izq, (-0.53 + w / 2, -0.093, z), (w, 0.014, 0.05), TINTA, 0.005)
    for z, w in ((0.34, 0.44), (0.17, 0.36), (-0.33, 0.4)):
        box(der, (0.09 + w / 2, -0.093, z), (w, 0.014, 0.05), TINTA, 0.005)
    return dict(torre=g, hojas=hojas, piloto=piloto, luces=luces)


# Piezas ----------------------------------------------------------------------------------------------


def visto(par, pos, r):
    """Sello menta con su marca de visto, de cara a -y."""
    g = group("Visto", par, pos)
    cyl(g, Z, r, 0.022, lit(MENTA, 0.9), 0.006, FRONT, n=32)
    line(g, [(-r * 0.5, -0.02, 0), (-r * 0.12, -0.02, -r * 0.4), (r * 0.55, -0.02, r * 0.42)], r * 0.13, ice)
    return g


def nota(par, nombre, color):
    """Nota de papel grueso con dos renglones y su cinta de latón. Origen en el centro."""
    ve = group(nombre, par)
    n = group("Papel", ve)
    box(n, Z, (0.44, 0.035, 0.34), color, 0.012)
    for z, w in ((0.045, 0.3), (-0.045, 0.21)):
        box(n, (-0.15 + w / 2, -0.022, z), (w, 0.012, 0.04), CARA, 0.004)
    box(n, (0, -0.022, 0.145), (0.16, 0.014, 0.05), brass(), 0.005)
    return ve, n


def sobre(par, nombre):
    """Sobre de porcelana con solapa celeste. Origen en el centro."""
    ve = group(nombre, par)
    box(ve, Z, (0.54, 0.05, 0.36), ice, 0.016)
    line(ve, [(-0.25, -0.03, 0.16), (0, -0.034, -0.02), (0.25, -0.03, 0.16)], 0.016, CELESTE)
    box(ve, (0, -0.02, -0.165), (0.5, 0.03, 0.03), CELESTE, 0.008)
    return ve


def llave(par, pos, escala, metal):
    """Llave de pie con el anillo arriba y los dientes abajo. Origen en la punta."""
    g = group("Forma de llave", par, pos, Z, escala)
    ring(g, (0, 0, 0.46), 0.105, 0.036, metal, rot=FRONT)
    cyl(g, (0, 0, 0.18), 0.036, 0.37, metal, 0.01, n=20)
    cyl(g, (0, 0, 0.34), 0.055, 0.03, metal, 0.008, n=20)
    for z, w in ((0.04, 0.12), (0.12, 0.09)):
        box(g, (w / 2, 0, z), (w, 0.045, 0.045), metal, 0.008)
    return g


def llave_inglesa(par):
    """Llave inglesa de acero, vertical, con el mango cobalto. Origen en el centro."""
    acero = brass("#dbe8ef")
    box(par, (0, 0, -0.06), (0.1, 0.05, 0.44), acero, 0.018)
    box(par, (0, 0, -0.1), (0.12, 0.066, 0.26), COBALTO_3, 0.022)
    ring(par, (0, 0, -0.3), 0.062, 0.022, acero, rot=FRONT)
    ring(par, (0, 0, 0.23), 0.1, 0.036, acero, a0=deg(125), a1=deg(415), rot=FRONT)
    cyl(par, (0, -0.02, 0.13), 0.032, 0.07, brass(), 0.008, FRONT, n=16)


def hacer_pasarela(par):
    """Puente cobalto con rodillos, arco de latón, barandilla detrás y dos flechas opuestas en el canto.
    Devuelve el tablero, que tiembla, y la tira de luz."""
    g = group("Pasarela", par, (0, -0.2, 0))
    for x in (-0.6, 0.6):
        box(g, (x, 0, S + 0.05), (0.36, 0.5, 0.1), COBALTO_2, 0.03)
        box(g, (x, 0, (S + PASARELA_Z) / 2), (0.2, 0.34, PASARELA_Z - S - 0.2), PORCELANA, 0.03)
        box(g, (x, -0.175, 1.0), (0.05, 0.015, 0.7), CELESTE, 0.006)
    for y in (-0.12, 0.12):
        ring(g, (0, y, 1.0), 0.49, 0.026, brass(), a0=0, a1=pi, rot=FRONT)
    t = group("Tablero", g, (0, 0, PASARELA_Z))
    box(t, (0, 0, -0.08), (1.68, 0.58, 0.1), COBALTO, 0.03)
    box(t, (0, -0.3, -0.12), (1.7, 0.05, 0.24), COBALTO, 0.02)
    for i in range(7):
        cyl(t, (-0.66 + i * 0.22, 0, -0.028), 0.028, 0.5, brass(rims), 0.006, FRONT, n=14)
    for x in (-0.8, 0.8):
        box(t, (x, 0.02, -0.015), (0.07, 0.56, 0.035), brass(), 0.01)
    for x in (-0.78, 0, 0.78):
        cyl(t, (x, 0.27, 0.12), 0.018, 0.3, brass(), 0.005, n=12)
    line(t, [(-0.8, 0.27, 0.27), (0.8, 0.27, 0.27)], 0.026, CIAN)
    for s in (-1, 1):  # una flecha a cada lado: se escribe en cualquiera de los dos
        x = s * 0.4
        box(t, (x - s * 0.08, -0.332, -0.12), (0.34, 0.02, 0.05), ice, 0.008)
        cyl(t, (x + s * 0.14, -0.332, -0.12), 0.085, 0.02, ice, 0.004, (pi / 2, 0 if s > 0 else pi, 0), n=3)
    luz = group("Tira encendida", t)
    box(luz, (0, -0.332, -0.225), (1.6, 0.02, 0.028), lit(co, 1.5), 0.006)
    return t, luz


def hacer_contexto(par):
    """Taburetes, canaleta con cables, caja de herramientas y planta. Devuelve la caja y la mata."""
    for s in (-1, 1):
        t = group("Taburete", par, (s * GENTE, -0.55, S))
        box(t, (0, 0, ESCALON - 0.035), (0.52, 0.44, 0.07), COBALTO_3, 0.02)
        for x in (-0.2, 0.2):
            box(t, (x, 0, 0.17), (0.05, 0.36, 0.34), brass(rims), 0.012)
        box(t, (0, -0.17, 0.14), (0.4, 0.04, 0.04), brass(), 0.01)
    y, h = CANAL
    box(par, (0, y + 0.11, S + h / 2), (3.0, 0.22, h), COBALTO_3, 0.03)
    for x in (-1.46, 1.46):
        box(par, (x, y + 0.11, S + h / 2), (0.05, 0.24, h + 0.015), brass(), 0.01)
    for s in (-1, 1):
        line(par, [(s * 1.3, y + 0.2, S + 0.08), (s * 1.25, -0.6, S + 0.03), (s * 1.42, -0.2, S + 0.04),
                   (s * 1.5, 0.1, S + 0.1)], 0.035, CIAN_2, soft=True)
    caja = group("Caja de herramientas", par, (-2.1, -1.55, S), (0, 0, deg(16)))
    box(caja, (0, 0, 0.12), (0.52, 0.28, 0.24), COBALTO, 0.03)
    box(caja, (0, 0, 0.25), (0.54, 0.3, 0.05), COBALTO_3, 0.018)
    box(caja, (0, -0.147, 0.21), (0.1, 0.02, 0.08), brass(), 0.008)
    line(caja, [(-0.13, 0, 0.27), (-0.1, 0, 0.36), (0.1, 0, 0.36), (0.13, 0, 0.27)], 0.02, brass(rims))
    m = group("Planta", par, (2.12, -1.5, S))
    cyl(m, (0, 0, 0.12), 0.13, 0.24, PORCELANA, 0.03, top=0.17)
    ring(m, (0, 0, 0.18), 0.158, 0.012, CIAN)
    mata = group("Mata", m, (0, 0, 0.23))
    for i, (giro, incl, alto) in enumerate(((0, 12, 0.4), (80, 34, 0.32), (170, 28, 0.36), (260, 32, 0.32))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        ball(r, (0, 0, alto * 0.62), (0.03, 0.075, alto * 0.5), HOJA if i % 2 else HOJA_2, n=16)
    return caja, mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_torres(escena):
    """Las dos torres, sus luces, el libro que se cierra y los renglones que cambian."""
    for s in (-1, 1):
        dc = controlador(escena, "Controlador izquierdo" if s < 0 else "Controlador derecho")
        torre, der = dc["torre"], dc["hojas"][1]
        graba(torre, "location", lambda f, s=s: apoyo(s, f)[0])
        graba(torre, "rotation_euler", lambda f, s=s: apoyo(s, f)[1])
        # Aro menta alrededor del piloto: «copiado» o «correcto».
        aro = group("Aro menta", torre, PILOTO)
        ring(aro, Z, 0.2, 0.02, lit(mint, 1.6), rot=FRONT)
        # El renglón que cambia: hueco de trazos, el de antes (celeste) o el nuevo (ámbar).
        nuevo = 16 if s < 0 else 27
        sitio = (SITIO[0], -0.095, SITIO[2])
        vacio, antes, ahora = (group(n, der, sitio) for n in ("Renglón vacío", "Renglón de antes", "Renglón nuevo"))
        for z in (-0.07, 0.07):
            for x in (-0.15, 0, 0.15):
                box(vacio, (x, 0, z), (0.1, 0.012, 0.016), TINTA, 0.004)
        box(antes, Z, (0.46, 0.016, 0.1), CELESTE, 0.008)
        box(ahora, Z, (0.48, 0.034, 0.12), lit(amber, 0.55), 0.012)
        for ob in (antes, ahora):
            box(ob, (-0.03, -0.02, 0), (0.32, 0.012, 0.034), CARA, 0.004)
        visible(vacio, (1, nuevo - 1))
        bien = visto(der, (0.52, -0.115, -0.2), 0.085)
        if s < 0:
            visible(aro, (16, 34, 1), (63, 70, 1), (89, 104))
            visible(antes, (35, 62), (105, FIN))
            visible(ahora, (16, 34, 1), (63, 70, 1), (71, 104))  # en `pregunta`, la contraseña recién cambiada
            visible(dc["piloto"], (1, 107), (110, 111), (114, 120))
            visible(dc["luces"], (1, 107), (110, 120))
            # Al cerrarse, la hoja derecha pasa por delante y queda sobre la izquierda, con la tapa a la vista.
            cierra = curva(valores_gesto(115, 121, 0.0, 1.0, 0.05, 0))
            graba(der, "rotation_euler", lambda f: (0, 0, deg(-VUELO - 164 * cierra(f))))
            graba(der, "location", lambda f: suma(LOMO, (0, -0.13 * cierra(f), 0)))
            graba(dc["hojas"][-1], "rotation_euler", lambda f: (0, 0, deg(VUELO - 8 * cierra(f))))
            cyl(der, (0.33, 0.026, 0), 0.17, 0.02, brass(), 0.006, FRONT, n=40)
            cyl(der, (0.33, 0.036, 0.055), 0.055, 0.02, CIAN_2, 0.004, FRONT, n=24)
            ball(der, (0.33, 0.036, -0.06), (0.095, 0.014, 0.06), CIAN_2)
            # Repasa los renglones con un marco, que se para en el que cambió.
            baja = pista((87, 0.34), (88, 0.17), (89, SITIO[2]))
            lee = group("Marco que lee", der)
            graba(lee, "location", lambda f: (0.31, -0.13, baja(f)))
            for n, color, tramo in (("Marco", brass(), (87, 88)), ("Marco menta", lit(MENTA, 1.2), (89, 104))):
                m = group(n, lee)
                line(m, [(-0.28, 0, -0.085), (0.28, 0, -0.085), (0.28, 0, 0.085), (-0.28, 0, 0.085)], 0.018, color,
                     closed=True)
                visible(m, tramo)
        else:
            visible(aro, (27, 34, 1), (63, 70, 1), (97, 104, 1), (128, FIN, 1))
            visible(antes, (35, 62), (71, FIN))
            visible(ahora, (27, 34, 1), (63, 70, 1))
            visible(dc["piloto"], (1, 76), (97, FIN))
            duda = group("Piloto ámbar", torre, PILOTO)
            ball(duda, Z, (0.112, 0.06, 0.112), lit(amber, 2.0))
            ring(duda, Z, 0.2, 0.02, lit(amber, 1.4), rot=FRONT)
            visible(duda, (77, 96, 1))
            # La cerradura, con su testigo.
            box(torre, (0, -0.6, 0.28), (0.36, 0.16, 0.26), brass(), 0.03)
            box(torre, (0, -0.6, 0.412), (0.2, 0.07, 0.012), ink, 0.004)
            cyl(torre, (0, -0.685, 0.28), 0.05, 0.016, CARA, 0.004, FRONT, n=24)
            for n, color, tramos in (("Testigo ámbar", amber, ((77, 96),)), ("Testigo menta", MENTA, ((97, 104, 1),))):
                t = group(n, torre, (0, -0.695, 0.28))
                ball(t, Z, (0.042, 0.02, 0.042), lit(color, 1.8))
                visible(t, *tramos)
        visible(bien, (16 if s < 0 else 27, 34, 1), (63, 70, 1))


def anima_notas(escena, giro):
    """La nota de `copia`, el pulso y las tres de `choca` (la ámbar se dobla en dos para entrar en los dos libros)."""
    def viaja(nombre, color, camino, tramo, giro, aplasta=None, vuelco=lambda f: 0.0):
        ve, papel = nota(escena, nombre, color)
        visible(ve, tramo)
        graba(papel, "location", camino)
        graba(papel, "rotation_euler", lambda f: (deg(vuelco(f)), 0, deg(giro(f))))
        if aplasta:
            graba(papel, "scale", lambda f: (1, 1, aplasta(f)))

    viaja("Nota de copia", lit(amber, 0.3), camino_copia, (1, 15), pista((1, 0), (4, -8), (9, 24), (11, 24), (15, 4)),
          pista((13, 1.0), (15, 0.42)))
    ladea = temblor((52, 56, 16))
    giro_a = pista((35, 0), (44, -24), (47, -24), (52, 0))
    for s in (-1, 1):
        fin = pista((58, 0), (62, 4 if s < 0 else -24))
        viaja("Nota ámbar", lit(amber, 0.3), camino_ambar(s), (35 if s > 0 else 58, 62),
              lambda f, fin=fin: giro_a(f) - ladea(f) + fin(f), pista((60, 1.0), (62, 0.42)))
    viaja("Nota celeste", lit(CELESTE, 0.3), camino_celeste, (35, 70),
          lambda f: pista((35, 0), (40, 24), (47, 24), (52, 0))(f) + ladea(f), None,
          lambda f: pista((57, 0), (59, 25), (62, CAIDA))(f) + temblor((62, 67, 14))(f))

    chispa = group("Chispa", escena, (0, -0.42, NOTA_Z + 0.22), (0, 0, deg(giro)))
    for i in range(6):
        a = i * pi / 3
        box(chispa, (0.27 * cos(a), 0, 0.27 * sin(a)), (0.17, 0.03, 0.036), lit(ice, 1.4), 0.01, (0, -a, 0))
    visible(chispa, (52, 54, 1))

    # El pulso, con su estela, del renglón izquierdo al derecho.
    por = (_L, (-0.75, -0.45, 1.9), (0.0, -0.4, 2.02), (0.75, -0.45, 1.9), _R)
    pulso = group("Pulso", escena)
    for i, r in enumerate((0.13, 0.095, 0.065)):
        ball(pulso, (-0.2 * i, 0, 0), r, lit(amber, 2.2 - 0.4 * i))
    ring(pulso, Z, 0.18, 0.016, ice, rot=FRONT)

    def cruza(f):
        t = min(1, max(0, (f - 21) / 6)) * 4
        i = min(3, int(t))
        return mezcla(por[i], por[i + 1], t - i)
    graba(pulso, "location", cruza)
    visible(pulso, (21, 26))


def anima_pregunta(escena, giro):
    """La llave que llega a la cerradura y los dos sobres."""
    ve = group("Llave que llega", escena)
    k = group("Llave", ve)
    llave(k, Z, 1.0, brass("#ffd27a"))
    graba(k, "location", camino_llave)
    prueba = temblor((77, 81, 13))
    vuelo = pista((71, -20), (73, -34), (77, 0))
    graba(k, "rotation_euler", lambda f: (0, deg(vuelo(f) + prueba(f) + (INCLINA[1](f) if f >= 77 else 0)), deg(giro)))
    visible(ve, tuple(ACCIONES["pregunta"]))
    for nombre, camino, tramo in (("Sobre pregunta", ida, (82, 87, 1)), ("Sobre respuesta", vuelta, (92, 97, 1))):
        viaje = group(nombre, escena)
        s = sobre(viaje, "Sobre")
        a = tramo[0]
        cabecea = temblor((a, a + 5, 9))
        graba(viaje, "location", camino)
        graba(viaje, "rotation_euler", lambda f, c=cabecea: (0, deg(c(f)), deg(giro)))
        visible(s, tramo)
        if camino is ida:
            llave(s, (0, -0.045, -0.13), 0.42, brass())
        else:
            visto(s, (0, -0.045, -0.03), 0.12)


def anima_gente(escena):
    """El técnico, a la izquierda, y la técnica, a la derecha, cada uno junto a su controlador."""
    quieta = {-1: (-0.3, -0.12, 0.47), 1: (0.3, -0.12, 0.47)}

    def coge(camino, lado, dz=-0.13):
        return lambda f: suma(camino(f), (lado * 0.16, -0.03, dz))

    celeste, ambar = coge(CHOQUE[-1], -1), coge(CHOQUE[1], 1)
    copia, inglesa, lleva = coge(camino_copia, -1), coge(camino_inglesa, 0, -0.14), coge(camino_llave, 0, 0.42)
    a, b = quieta[-1], quieta[1]
    tecnico = Actor(
        (-GENTE, -0.55),
        pista((1, 92), (4, 80), (9, 116), (11, 116), (16, 72), (34, 72), (35, 92), (40, 116), (42, 116), (46, 78),
              (70, 78), (71, 62), (84, 62), (88, 96), (92, 96), (97, 70), (104, 70), (105, 96), (109, 70),
              (114, 84), (125, 84), (128, 40), (136, 40)),
        pista((1, (0, 0, 10)), (4, (-8, 0, 20)), (9, (-6, 0, 0)), (11, (-6, 0, 0)), (17, (4, 0, 20)),
              (21, (4, 0, 20)), (26, (-4, 0, -6)), (34, (-4, 0, -6)), (35, (0, 0, 0)), (40, (-6, 0, 0)),
              (46, (-4, 0, 0)), (49, (-4, 0, 0)), (52, (-14, 0, 0)), (56, (4, 0, -10)), (57, (4, 0, -10)),
              (62, (18, 0, -20)), (70, (18, 0, -20)), (71, (0, 0, 0)), (76, (-4, 0, 0)), (84, (-4, 0, 0)),
              (88, (-8, 0, 0)), (92, (-8, 0, 0)), (98, (-4, 8, 0)), (104, (-4, 8, 0)), (105, (-6, 0, 0)),
              (109, (-12, 10, 10)), (114, (-6, 0, 10)), (117, (-6, 0, 10)), (122, (-16, -8, 10)),
              (125, (-16, -8, 10)), (129, (26, 0, 20)), (133, (18, 0, 20)), (136, (18, 0, 20))),
        {-1: ((1, "e", copia), (11, "e", copia), (15, "c", a), (26, "c", a), (29, "c", (-0.34, -0.22, 1.25)),
              (31, "c", (-0.34, -0.22, 1.18)), (34, "c", (-0.34, -0.22, 1.18)), (35, "e", celeste),
              (41, "e", celeste), (45, "c", a), (52, "c", a), (54, "c", (-0.36, -0.3, 0.95)), (56, "c", a),
              (104, "c", a), (105, "e", inglesa), (125, "e", inglesa), (126, "c", (-0.3, -0.36, 0.76)),
              (129, "c", (-0.42, -0.3, 0.85)), (132, "c", (-0.36, -0.26, 0.7)), (136, "c", (-0.36, -0.26, 0.7))),
         1: ((1, "c", b), (105, "c", b), (106, "c", b), (110, "c", (0.4, -0.3, 0.8)), (114, "c", b), (117, "c", b),
             (122, "c", (0.2, -0.16, 1.3)), (136, "c", (0.2, -0.16, 1.3)))},
        S + ESCALON,
        bote=pista((26, 0.0), (28, 0.09), (31, 0.0), (120, 0.0), (122, 0.05), (124, 0.0)))
    tecnica = Actor(
        (GENTE, -0.55),
        pista((1, -62), (20, -62), (27, -92), (34, -92), (35, -92), (40, -80), (44, -116), (46, -78), (70, -78),
              (71, -88), (73, -80), (77, -104), (81, -104), (86, -70), (92, -70), (98, -96), (104, -96),
              (105, -66), (136, -66)),
        pista((1, (0, 0, 0)), (5, (-6, 0, 0)), (11, (-6, 0, 0)), (20, (-4, 0, 0)), (27, (-8, 0, 0)),
              (34, (-8, 0, 0)), (35, (0, 0, 0)), (40, (4, 0, 14)), (44, (-6, 0, 0)), (47, (-6, 0, 0)),
              (52, (-14, 0, 0)), (56, (2, 0, 0)), (57, (2, 0, 0)), (62, (-8, 0, -10)), (70, (-8, 0, -10)),
              (71, (0, 0, 0)), (77, (14, 0, 0)), (79, (-10, 0, 0)), (81, (-8, 8, 0)), (86, (-4, 0, 0)),
              (92, (-4, 0, 0)), (99, (-8, 0, 0)), (104, (-8, 0, 0)), (105, (0, 0, 0)), (109, (-8, 0, 0)),
              (115, (-8, 0, 0)), (121, (-4, 12, 0)), (125, (-4, 12, 0)), (129, (14, 0, 0)), (133, (8, 0, 0)),
              (136, (8, 0, 0))),
        {1: ((1, "c", b), (34, "c", b), (35, "e", ambar), (44, "e", ambar), (46, "c", b), (62, "c", b),
             (65, "c", (0.34, -0.22, 1.22)), (67, "c", (0.34, -0.22, 1.16)), (70, "c", (0.34, -0.22, 1.16)),
             (71, "e", lleva), (73, "e", lleva), (77, "c", (0.3, -0.42, 0.8)), (81, "c", (0.3, -0.3, 0.62)),
             (97, "c", (0.3, -0.3, 0.62)), (100, "c", (0.34, -0.22, 1.24)), (101, "c", (0.34, -0.22, 1.18)),
             (104, "c", (0.34, -0.22, 1.18)), (105, "c", b), (115, "c", b), (121, "c", (0.12, -0.24, 0.98)),
             (136, "c", (0.12, -0.24, 0.98))),
         -1: ((1, "c", a), (26, "c", a), (29, "c", (-0.34, -0.22, 1.25)), (31, "c", (-0.34, -0.22, 1.18)),
              (34, "c", (-0.34, -0.22, 1.18)), (35, "c", a), (77, "c", a), (80, "c", (-0.4, -0.3, 0.9)),
              (81, "c", (-0.4, -0.3, 0.86)), (92, "c", (-0.4, -0.3, 0.86)), (97, "c", a), (136, "c", a))},
        S + ESCALON,
        bote=pista((26, 0.0), (28, 0.08), (31, 0.0), (62, 0.0), (64, 0.08), (67, 0.0), (97, 0.0), (99, 0.09),
                   (101, 0.0)))

    el = figura(escena, "Técnico", CAMISA, CAMISA, CARA, "#be7556", "#332435")
    chaleco = el[1]
    cyl(chaleco, (0, 0, 0.69), 0.232, 0.36, CIAN, 0.05, top=0.2)
    box(chaleco, (0, -0.212, 0.7), (0.05, 0.04, 0.32), CAMISA, 0.012)
    box(chaleco, (-0.12, -0.196, 0.63), (0.09, 0.03, 0.07), CIAN_2, 0.01)
    ball(el[3], (0, -0.09, 0.31), (0.15, 0.1, 0.06), "#332435")  # flequillo corto
    ella = figura(escena, "Técnica", NARANJA, NARANJA, NARANJA, "#e0a67c", "#7a4a2a")
    box(ella[1], (0, -0.2, 0.75), (0.16, 0.05, 0.15), "#c97f1d", 0.02)
    for s in (-1, 1):
        box(ella[1], (s * 0.11, -0.175, 0.87), (0.045, 0.06, 0.12), "#c97f1d", 0.012)
    ring(ella[3], (0, 0.2, 0.26), 0.05, 0.02, CIAN, rot=FRONT)
    ball(ella[3], (0, 0.26, 0.2), (0.07, 0.07, 0.09), "#7a4a2a")
    ball(ella[3], (0, 0.29, 0.06), (0.06, 0.06, 0.13), "#7a4a2a")
    tecnico.anima(el)
    tecnica.anima(ella)

    # La llave inglesa: de la mano al suelo, contra la canaleta.
    ve = group("Llave inglesa", escena)
    k = group("Caída", ve)
    llave_inglesa(group("Llave", k, Z, Z, AUMENTA))
    graba(k, "location", camino_inglesa)
    vuelco = pista((125, 0), (129, CAIDA))
    vira = pista((105, 14), (109, 30), (114, 14), (125, 14), (127, 50), (129, 0))
    golpea = temblor((129, 133, 7))
    graba(k, "rotation_euler", lambda f: (deg(vuelco(f)), deg(vira(f) + golpea(f)), 0))
    visible(ve, tuple(ACCIONES["apaga"]))


def build(parent, cfg):
    base(parent, 3.1, COBALTO_2)
    cyl(parent, (0, 0, 0.36), 3.0, 0.04, COBALTO_2, 0.012, n=112)  # tarima, tapa en z = 0.38
    ring(parent, (0, 0, 0.38), 2.9, 0.014, lit(co, 0.8))
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    anima_torres(escena)
    tablero, luz = hacer_pasarela(escena)
    caja, mata = hacer_contexto(escena)
    # La pasarela acusa el pulso y el choque; se queda sin luz cuando cae el izquierdo.
    hunde = pista((21, 0.0), (24, -0.035), (27, 0.0), (51, 0.0), (52, -0.05), (54, 0.025), (56, 0.0))
    graba(tablero, "location", lambda f: (0, 0, PASARELA_Z + hunde(f)))
    visible(luz, (1, 107), (110, 120))
    anima_notas(escena, giro)
    anima_pregunta(escena, giro)
    anima_gente(escena)
    # La planta y la caja se mueven con los golpes.
    for ob, tramos, reposo in ((mata, ((27, 31, 6), (42, 46, 5), (77, 81, 7), (107, 113, 5)), 0),
                               (caja, ((62, 66, 3), (106, 112, 4), (129, 133, 4)), 16)):
        t = temblor(*tramos)
        graba(ob, "rotation_euler", lambda f, t=t, r=reposo: (0, deg(t(f)), deg(r)))
    return dict(ACCIONES)
