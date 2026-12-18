"""Los dos avisos en porcelana: una consola de correo neumático con un tubo para cada organismo.

A la izquierda, la consola: un indicador de aguja con seis zonas (las tres últimas, en ámbar), dos bocas con tapa y una
palanca. Salen de ella dos tubos de aros, abiertos, por los que se ve pasar la cápsula: el primero va al edificio de la
antena y el escudo; el segundo, al de las columnas y la carpeta con candado. Delante, el panel de la web y, tapado por
él, el cajón de fichas. La persona del Consorcio trabaja en las bocas.

- `ataque`: algo golpea la web, que cae de espaldas; detrás queda el cajón, que se abre y enseña carpetas de personas.
- `ccn`: (sigue) la aguja pasa el umbral y salta la tapa de la boca 1; la cápsula ámbar llega al edificio de la antena.
- `agencia`: (corte) la aguja cae a la primera zona y, aun así, la persona abre a mano la boca 2 y envía la violeta. Los
  dos edificios quedan encendidos.

ETAPAS (pose en que empieza cada una; todas acaban quietas, en la pose anterior a la siguiente)
  ataque    1 el golpe (contacto en 7): la web se apaga y queda torcida, 13 reposo
           15 resbala y cae de espaldas (suelo en 21), 26 reposo
           28 el cajón se abre y asoman tres carpetas (abierto en 35), 39 reposo
           41 manos a la cabeza y baliza coral, 47 reposo
  ccn      51 la aguja pasa el umbral (58) y se para en la cuarta zona; salta la tapa 1 y asoma la cápsula, 64 reposo
           66 coge la cápsula ámbar y la mete en la boca 1 (73), 75 reposo
           77 va a la palanca y tira (83); la tapa se cierra, 84 reposo
           86 la cápsula recorre el tubo 1 (87-93) y se enciende el edificio de la antena, 97 reposo
  agencia 101 la aguja cae a la primera zona (107) y el ámbar se apaga, 109 reposo
          111 abre a mano la boca 2 (112-116) y mete la cápsula violeta (123), 125 reposo
          127 tira de la palanca (133), 134 reposo
          136 la cápsula recorre el tubo 2 (137-143) y se enciende el edificio de columnas, 147 reposo

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims, shade,
    spin, violet, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.2, 1.05, 24, 20)
ACCIONES = dict(ataque=[1, 50], ccn=[51, 100], agencia=[101, 150])

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "web": (-0.7411, -1.6545, 0.99),
    "datos": (-0.8835, -1.3347, 1.3),
    "nivel": (-1.4781, -0.4173, 1.86),
    "organismo1": (1.4388, 1.4397, 1.87),
    "organismo2": (2.1371, 0.24, 1.7),
    "ataque": (-0.6639, -1.8281, 0.51),
    "ccn": (0.189, 1.1344, 3.3),
    "agencia": (1.1776, 0.3054, 1.88),
    "foco": (0.0813, -0.1827, 1.4),
}
# La web ya en el suelo, las carpetas fuera y cada cápsula a la altura de su punto del tubo.
LATE_ANCHORS = {"ataque": 25, "datos": 37, "ccn": 90, "agencia": 141}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["agencia"][1]
BORDES = {f for par in ACCIONES.values() for f in par}
FICHA = "#ffd08a"
HOJA = "#2f9c85"

# Consola: centro en x, ancho, cara delantera, repisa y alturas.
CX, ANCHO, CARA_Y, REPISA, TECHO = -0.7, 3.3, 0.35, 1.08, 2.62
DIAL, DIAL_R = (-1.52, CARA_Y - 0.03, 1.86), 0.76
BOCAS = (-0.45, 0.15)
BOCA_Z, BISAGRA_Z = 1.6, 1.86
PALANCA, PALANCA_L = (0.7, 0.27, 1.38), 0.54
# La web: base del panel de pie y tumbada. Detrás, el cajón de fichas.
WEB_X, WEB_Y, WEB_CAE = -1.35, -1.15, -2.0
WEB_W, WEB_H = 1.34, 1.2
ARCHIVO = (-1.35, -0.26)
# Edificios: centro de la planta.
ORG1, ORG1_BASE = (1.9, 1.15), 1.25
ORG2 = (2.05, -0.55)
E = 1.12  # escala de la persona
CODO_BAJO = (-0.2, 0.5, -0.8)  # hacia dónde dobla el codo al tirar de la palanca, en el cuerpo


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def unidad(v):
    n = max(largo(v), 1e-9)
    return tuple(c / n for c in v)


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    x, y, z = unidad(v)
    return (acos(max(-1, min(1, z))), 0.0, atan2(x, -y) if x * x + y * y > 1e-9 else 0.0)


def curva(*claves):
    """Valor por pose a partir de [(pose, valor, llegada)]. Llegada: "s" suave, "a" acelera, "d" frena, "l" recta."""
    formas = dict(s=lambda t: t * t * (3 - 2 * t), a=lambda t: t * t, d=lambda t: t * (2 - t), l=lambda t: t)

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a, *_), (f1, b, *forma) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(a, b, formas[forma[0] if forma else "s"]((f - f0) / (f1 - f0)))
        return claves[-1][1]

    return valor


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 5 poses."""
    forma = (0.6, 1, -0.7, 0.4, -0.15, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 5)


def redondea(puntos_, radio):
    """Línea quebrada con los codos en curva: muchos puntos seguidos."""
    sale = [puntos_[0]]
    for a, b, c in zip(puntos_, puntos_[1:], puntos_[2:]):
        u, v = suma(a, b, -1), suma(c, b, -1)
        r = min(radio, largo(u) * 0.49, largo(v) * 0.49)
        p, q = suma(b, unidad(u), r), suma(b, unidad(v), r)
        sale += [mezcla(mezcla(p, b, t / 10), mezcla(b, q, t / 10), t / 10) for t in range(11)]
    return sale + [puntos_[-1]]


def por_la_ruta(ruta, t):
    """Punto y dirección a una fracción `t` del largo de la ruta."""
    tramos = [largo(suma(b, a, -1)) for a, b in zip(ruta, ruta[1:])]
    falta = max(0.0, min(1.0, t)) * sum(tramos)
    for a, b, n in zip(ruta, ruta[1:], tramos):
        if falta <= n and n > 1e-9:
            return mezcla(a, b, falta / n), unidad(suma(b, a, -1))
        falta -= n
    return ruta[-1], unidad(suma(ruta[-1], ruta[-2], -1))


# Los dos tubos, desde dentro de la consola hasta dentro de su edificio.
TUBOS = (
    redondea([(BOCAS[0], 0.75, 2.3), (BOCAS[0], 0.75, 3.3), (1.62, 1.15, 3.3), (1.62, 1.15, 2.2)], 0.42),
    redondea([(BOCAS[1], 0.7, 2.3), (BOCAS[1], 0.7, 2.95), (1.2, -0.2, 2.95), (1.2, -0.2, 0.9), (1.7, -0.5, 0.9)],
             0.34),
)
TUBO_R = 0.17
VIAJES = ((87, 93), (137, 143))  # primera y última pose de cada cápsula en su tubo


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    web: centro del panel de pie (poses 1-14). ataque: centro del panel ya tumbado (desde 25). datos: las carpetas
    fuera del cajón (desde 37). nivel: eje de la aguja. organismo1 y organismo2: el escudo y la carpeta del candado.
    ccn y agencia: el tramo a la vista de cada tubo, por donde pasa su cápsula en 90 y 141."""
    escena = dict(
        web=(WEB_X, WEB_Y - 0.06, S + 0.64),
        datos=(ARCHIVO[0], ARCHIVO[1] - 0.6, 1.3),
        nivel=(DIAL[0], DIAL[1] - 0.1, DIAL[2]),
        organismo1=(ORG1[0], ORG1[1] - 0.42, ORG1_BASE + 0.62),
        organismo2=(ORG2[0], ORG2[1] - 0.1, 1.7),
        ataque=(WEB_X, WEB_CAE + 0.6, S + 0.16),
        ccn=por_la_ruta(TUBOS[0], 0.5)[0],
        agencia=(1.2, -0.2, 1.88),
        foco=(0.0, -0.2, 1.4),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Trayectorias ----------------------------------------------------------------------------------------

# La web: resbala hacia delante mientras cae de espaldas, bota una vez y queda boca arriba.
_web_cabeceo = curva((6, 0), (8, -14, "d"), (10, 5), (12, -5), (13, -4), (15, -4), (17, 7), (21, -90, "a"),
                     (23, -78, "d"), (25, -91, "a"))
_web_ladeo = curva((6, 0), (8, 5), (10, 9), (12, 6), (15, 6), (17, 8), (21, 0))
_web_vuelta = curva((6, 0), (9, -7), (12, -4), (16, -4), (21, 5), (25, 6))
_web_y = curva((6, WEB_Y), (9, WEB_Y + 0.05), (12, WEB_Y), (15, WEB_Y), (16, WEB_Y + 0.02),
               (21, WEB_CAE + 0.03, "a"), (25, WEB_CAE))
_WEB_ESQUINAS = [
    (x * WEB_W / 2, y, z) for x in (-1, 1) for y, z in ((-0.1, 0), (0.1, 0), (0.05, WEB_H), (-0.05, WEB_H))
]


def web_giro(f):
    return (deg(_web_cabeceo(f)), deg(_web_ladeo(f)), deg(_web_vuelta(f)))


def web_sitio(f):
    """Pie del panel, a la altura justa para que su punto más bajo toque el suelo."""
    baja = min(gira(p, web_giro(f))[2] for p in _WEB_ESQUINAS)
    return (WEB_X, _web_y(f), S - baja)


# La aguja, en grados desde el eje x: seis zonas, como los niveles de impacto, y el umbral arriba del todo.
ZONAS = 6
ZONA = 220 / ZONAS
aguja = curva((1, 178), (41, 178), (43, 160), (44, 188), (45, 168), (46, 178), (51, 178), (53, 190), (58, 88, "a"),
              (60, 50, "d"), (62, 82), (64, 72), (101, 72), (103, 60), (107, 192, "a"), (108, 168, "d"), (109, 178))
UMBRAL, VUELVE = 58, 105  # poses en que cruza el umbral al subir y al bajar

# Las tapas de las bocas (grados; 0 cerrada, negativo abierta hacia fuera) y la palanca (grados, + arriba).
TAPAS = (
    curva((59, 0), (61, -165, "d"), (63, -132), (64, -140), (82, -140), (84, 0, "a")),
    curva((112, 0), (114, -78, "l"), (116, -158, "d"), (118, -140), (132, -140), (134, 0, "a")),
)


def _tiron(a):
    """La palanca: un poco más arriba, el tirón, el rebote; suelta, vuelve sola a su sitio."""
    return ((a, 42), (a + 1, 54), (a + 4, -42, "a"), (a + 5, -35), (a + 12, -35), (a + 14, 52), (a + 15, 42))


palanca = curva(*_tiron(79), *_tiron(129))


def pomo(f):
    return suma(PALANCA, gira((0, -PALANCA_L, 0), (-deg(palanca(f)), 0, 0)))


def asa_tapa(i, f):
    """El tirador del borde bajo de la tapa `i`."""
    return suma((BOCAS[i], CARA_Y - 0.05, BISAGRA_Z), gira((0, -0.07, -0.42), (deg(TAPAS[i](f)), 0, 0)))


CUNA = REPISA + 0.155  # altura del eje de la cápsula en su cuna
COGE, METE = (67, 118), (73, 123)  # poses en que la mano coge cada cápsula y la empuja dentro


def _viaje_mano(i):
    x, a, b = BOCAS[i], COGE[i], METE[i]
    centro = curva((a, (x, 0.165, CUNA)), (a + 2, (x + (0, 0.06)[i], -0.16, CUNA + 0.2)), (b - 2, (x, -0.16, BOCA_Z)),
                   (b, (x, 0.42, BOCA_Z), "a"), (b + 1, (x, 0.62, BOCA_Z)))
    return centro, curva((a, 90), (a + 2, 170), (b - 2, 180))


_MANO = (_viaje_mano(0), _viaje_mano(1))  # centro y rumbo (grados) de cada cápsula, de su cuna a la boca
_asoma = curva((59, HIDE), (60, 0.4, "l"), (62, 1.25, "l"), (64, 1))
_bota = curva((59, -0.12), (61, 0.16), (63, 0, "a"))


def capsula(i, f):
    """Centro, rotación y tamaño de la cápsula `i` en toda la maqueta."""
    sale, llega = VIAJES[i]
    if f < sale:
        centro, rumbo = _MANO[i]
        p = centro(f)
        if i == 0 and f < COGE[0]:
            p = suma(p, (0, 0, _bota(f)))
        tam = _asoma(f) if i == 0 else (1 if f >= 101 else HIDE)
        return p, (pi / 2, 0.0, deg(rumbo(f))), tam if f <= METE[i] else HIDE
    p, d = por_la_ruta(TUBOS[i], curva((sale, 0.1), (sale + 1, 0.2, "l"), (llega, 0.97, "l"))(f))
    return p, rumbo_a(d), 1 if f <= llega else HIDE


def mano_capsula(i, f):
    """Dónde la sujeta la mano: por delante al cogerla y por detrás al empujarla, sin entrar en la boca."""
    centro, rumbo = _MANO[i]
    p = suma(centro(f), (0, -mezcla(0.15, 0.25, (rumbo(f) - 90) / 90), 0))
    return (p[0], min(p[1], CARA_Y - 0.1), p[2])


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada acción."""
    def limpio(v):
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [limpio(valor(f)) for f in range(1, FIN + 1)]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def enciende(ob, *tramos, salto=(0.4, 0.85, 1.16, 0.96, 1)):
    """Solo se ve en los tramos [(primera pose, última, con salto)]. Con salto, al encenderse crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto de la escena, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel="#be7556"):
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), ice, 0.012)  # camisa
        box(c, (0.11, -0.2, 0.68), (0.08, 0.02, 0.1), ice, 0.008)  # acreditación
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        ball(h, (0, 0.2, 0.22), 0.1, pelo)  # moño
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso, salta):
        """Por pose: sitio (x, y), giro e inclinación, punto de la escena al que mira, apertura de piernas y salto."""
        self.sitio, self.giro, self.inclina, self.paso, self.salta = sitio, giro, inclina, paso, salta
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-65, min(65, degrees(atan2(x, -y))))
            return (deg(max(-28, min(28, degrees(atan2(1.13 - z, sqrt(x * x + y * y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48) + self.salta(f)
        return suma((*self.sitio(f), S + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en la escena."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def dentro(self, p, f):
        """Punto de la escena en el cuerpo (sin escalar): la inversa de `punto`."""
        r = self.vuelta(f)
        v = gira(gira(suma(p, self.apoyo(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return tuple(c / E for c in v)

    def mano(self, i, destino, baja_codo=lambda f: 0):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x). El codo abre
        hacia fuera o, con `baja_codo(f)` = 1, cae hacia atrás, lejos de lo que toca."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            d = suma(self.dentro(destino(f), f), hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = mezcla((s * 0.8, 0.25, -0.55), CODO_BAJO, baja_codo(f))
            fuera = unidad(suma(fuera, u, -sum(a * b for a, b in zip(fuera, u))))
            codo = suma(suma(hombro, u, n / 2), fuera, sqrt(max(h * h - n * n / 4, 0)))
            return codo, rumbo_a(suma(codo, hombro, -1)), rumbo_a(suma(suma(hombro, u, n), codo, -1)), k

        brazo, ante = self.brazos[i]
        graba(brazo, "rotation_euler", lambda f: huesos(f)[1])
        graba(brazo, "scale", lambda f: (1, 1, huesos(f)[3]))
        graba(ante, "location", lambda f: huesos(f)[0])
        graba(ante, "rotation_euler", lambda f: huesos(f)[2])
        graba(ante, "scale", lambda f: (1, 1, huesos(f)[3]))


# Piezas ----------------------------------------------------------------------------------------------


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def tornillos(par, y, sitios, r=0.024):
    for x, z in sitios:
        cyl(par, (x, y, z), r, 0.018, brass(gold), 0.005, FRONT, n=16)


def silueta(par, pos, k, color):
    """Silueta de persona en plano: cabeza y hombros."""
    g = group("Silueta", par, pos, Z, (k, 1, k))
    cyl(g, (0, 0, 0.13), 0.075, 0.016, color, 0.004, FRONT, n=28)
    cyl(g, (0, 0, -0.04), 0.13, 0.016, color, 0.004, FRONT, n=32)
    box(g, (0, 0, -0.11), (0.26, 0.016, 0.14), color, 0.006)


def hacer_dial(g):
    """El indicador: esfera oscura, seis zonas en arco, umbral claro y aguja. Devuelve aguja, zonas y pilotos."""
    d = group("Indicador", g, DIAL)
    cyl(d, (0, 0.01, 0), DIAL_R + 0.07, 0.07, CELESTE, 0.02, FRONT, n=72)
    cyl(d, (0, -0.02, 0), DIAL_R, 0.06, CARA, 0.012, FRONT, n=72)
    ring(d, (0, -0.045, 0), DIAL_R, 0.026, brass(gold), rot=FRONT)
    zonas = []
    for i in range(ZONAS):
        a1 = deg(200 - ZONA * i - 2.5)
        a0 = a1 - deg(ZONA - 5)
        apagada = group("Zona", d, (0, -0.055, 0), Z, (1, 0.3, 1))
        ring(apagada, Z, 0.57, 0.1, (NIEBLA, CELESTE, CELESTE, *["#b9803a"] * 3)[i], a0=a0, a1=a1, rot=FRONT)
        viva = group("Zona encendida", d, (0, -0.062, 0))
        plana = group("Arco", viva, Z, Z, (1, 0.34, 1))
        ring(plana, Z, 0.57, 0.112, lit(co, 1.5) if i < 3 else lit(amber, 2.0), a0=a0, a1=a1, rot=FRONT)
        zonas.append(viva)
    a = deg(200 - 3 * ZONA)  # umbral entre la tercera y la cuarta zona
    box(d, (0.57 * cos(a), -0.1, 0.57 * sin(a)), (0.3, 0.05, 0.035), ice, 0.01, (0, -a, 0))
    for i in range(2 * ZONAS + 1):
        a = deg(200 - ZONA / 2 * i)
        box(d, (0.41 * cos(a), -0.058, 0.41 * sin(a)), (0.06 if i % 2 else 0.09, 0.012, 0.018), rims, 0.004, (0, -a, 0))
    box(d, (0, -0.06, -0.48), (0.5, 0.02, 0.2), PANTALLA, 0.01)
    luces = []
    for i in range(3):
        x = -0.15 + i * 0.15
        cyl(d, (x, -0.075, -0.48), 0.052, 0.02, shade, 0.005, FRONT, n=24)
        luces.append({})
        for nombre, color in (("coral", coral), ("ambar", amber), ("celeste", co)):
            p = group("Piloto " + nombre, d, (x, -0.088, -0.48))
            cyl(p, Z, 0.056, 0.026, lit(color, 2.2), 0.008, FRONT, n=24)
            luces[i][nombre] = p
    ag = group("Aguja", d, (0, -0.13, 0))
    box(ag, (0, 0, 0.2), (0.075, 0.03, 0.52), ice, 0.012)
    box(ag, (0, 0, 0.5), (0.04, 0.03, 0.2), ice, 0.012)
    box(ag, (0, 0, -0.13), (0.12, 0.03, 0.16), ice, 0.02)
    cyl(ag, (0, -0.02, 0), 0.1, 0.06, brass(gold), 0.015, FRONT, n=36)
    return ag, zonas, luces


def galones(par, y, color, grosor):
    """Tres galones que apuntan hacia arriba, al tubo."""
    for k in range(3):
        for s in (-1, 1):
            box(par, (s * 0.043, y, -0.17 + k * 0.17), (0.13, 0.016, grosor), color, 0.005, (0, deg(s * 40), 0))


def hacer_boca(g, i):
    """Boca redonda con aro, fondo oscuro y tapa con bisagra arriba. Encima, el canal que lleva al tubo."""
    x, color = BOCAS[i], (amber, violet)[i]
    cyl(g, (x, CARA_Y - 0.01, BOCA_Z), 0.275, 0.06, CELESTE, 0.015, FRONT, n=56)
    cyl(g, (x, CARA_Y - 0.035, BOCA_Z), 0.2, 0.03, ink, 0.006, FRONT, n=48)
    ring(g, (x, CARA_Y - 0.045, BOCA_Z), 0.225, 0.035, brass(gold), rot=FRONT)
    box(g, (x, CARA_Y - 0.01, 2.25), (0.24, 0.04, 0.6), CARA, 0.015)
    galones(group("Canal", g, (x, CARA_Y - 0.034, 2.25)), 0, rims, 0.032)
    canal = group("Canal encendido", g, (x, CARA_Y - 0.045, 2.25))
    galones(canal, 0, lit(color, 2.2), 0.055)
    t = group("Tapa", g, (x, CARA_Y - 0.05, BISAGRA_Z))
    cyl(t, (0, -0.03, -0.26), 0.245, 0.05, PORCELANA, 0.015, FRONT, n=48)
    ring(t, (0, -0.05, -0.26), 0.19, 0.016, color, rot=FRONT)
    cyl(t, (0, -0.06, -0.26), 0.07, 0.03, color, 0.01, FRONT, n=28)
    cyl(t, (0, 0.002, -0.26), 0.2, 0.02, lit(color, 0.8), 0.005, FRONT, n=40)  # por dentro
    box(t, (0, -0.07, -0.43), (0.16, 0.05, 0.045), brass(gold), 0.015)
    cyl(g, (x, CARA_Y - 0.05, BISAGRA_Z), 0.035, 0.3, brass(gold), 0.01, (0, pi / 2, 0), n=20)
    for s in (-1, 1):  # cuna de la cápsula, en la repisa
        box(g, (x + s * 0.15, 0.18, REPISA + 0.005), (0.05, 0.2, 0.03), brass(gold), 0.012)
    aro = group("Boca encendida", g, (x, CARA_Y - 0.06, BOCA_Z))
    ring(aro, Z, 0.265, 0.03, lit(color, 2.2), rot=FRONT)
    return t, canal, aro


def hacer_consola(escena):
    """La consola de correo neumático. Devuelve sus partes animables."""
    g = group("Consola", escena)
    yc = CARA_Y + 0.4
    box(g, (CX, yc + 0.02, S + 0.04), (ANCHO - 0.1, 0.7, 0.08), ink, 0.02)
    box(g, (CX, yc, 0.72), (ANCHO, 0.8, 0.6), CELESTE, 0.05)
    for i in range(4):  # puertas del mueble bajo
        x = CX - ANCHO / 2 + 0.43 + i * 0.815
        box(g, (x, CARA_Y - 0.006, 0.71), (0.74, 0.03, 0.47), PORCELANA, 0.014)
        if i in (1, 2):
            for k in range(4):
                box(g, (x, CARA_Y - 0.026, 0.83 - k * 0.075), (0.52, 0.016, 0.034), CARA, 0.007)
        else:
            box(g, (x, CARA_Y - 0.04, 0.84), (0.26, 0.05, 0.035), brass(gold), 0.012)
        tornillos(g, CARA_Y - 0.026, [(x + s * 0.32, 0.71 + t * 0.19) for s in (-1, 1) for t in (-1, 1)], 0.018)
    box(g, (CX, yc - 0.13, REPISA - 0.04), (ANCHO + 0.1, 1.08, 0.08), NIEBLA, 0.025)
    box(g, (CX, yc - 0.675, REPISA - 0.04), (ANCHO + 0.06, 0.02, 0.03), brass(gold), 0.008)
    alto = TECHO - REPISA
    box(g, (CX, yc, REPISA + alto / 2), (ANCHO - 0.06, 0.8, alto), PORCELANA, 0.07)
    marco(g, CX, CARA_Y - 0.002, REPISA + alto / 2, ANCHO - 0.2, alto - 0.13, 0.022, brass(gold), 0.016)
    box(g, (CX, yc, TECHO + 0.045), (ANCHO + 0.06, 0.88, 0.1), CELESTE, 0.035)
    for k in range(6):  # rejilla del costado y del techo
        box(g, (CX + ANCHO / 2 - 0.025, yc + 0.1, 1.45 + k * 0.1), (0.02, 0.4, 0.04), CARA, 0.008)
        box(g, (-1.78 + k * 0.12, yc + 0.05, TECHO + 0.1), (0.06, 0.5, 0.02), CARA, 0.006)
    tornillos(g, CARA_Y - 0.008, [(x, z) for x in (-2.2, 0.8) for z in (1.22, 2.47)], 0.026)
    ag, zonas, luces = hacer_dial(g)
    bocas = [hacer_boca(g, i) for i in (0, 1)]
    # Palanca: placa con ranura y brazo con pomo ámbar.
    x, y, z = PALANCA
    box(g, (x, CARA_Y - 0.012, z + 0.02), (0.26, 0.05, 0.56), CELESTE, 0.018)
    box(g, (x, CARA_Y - 0.04, z + 0.02), (0.1, 0.02, 0.46), ink, 0.008)
    tornillos(g, CARA_Y - 0.042, [(x + s * 0.09, z + 0.02 + t * 0.23) for s in (-1, 1) for t in (-1, 1)], 0.018)
    pal = group("Palanca", g, PALANCA)
    cyl(pal, Z, 0.07, 0.13, brass(gold), 0.015, (0, pi / 2, 0), n=32)
    cyl(pal, (0, -PALANCA_L / 2, 0), 0.034, PALANCA_L, rims, 0.01, FRONT, n=24)
    cyl(pal, (0, -0.16, 0), 0.05, 0.05, brass(gold), 0.012, FRONT, n=24)
    ball(pal, (0, -PALANCA_L, 0), 0.115, amber)
    # Manómetro pequeño: su aguja salta con la presión.
    mano = group("Manómetro", g, (0.68, CARA_Y - 0.02, 2.2))
    cyl(mano, Z, 0.21, 0.07, brass(gold), 0.015, FRONT, n=48)
    cyl(mano, (0, -0.03, 0), 0.18, 0.03, PORCELANA, 0.006, FRONT, n=48)
    for k in range(7):
        a = deg(210 - 40 * k)
        box(mano, (0.14 * cos(a), -0.048, 0.14 * sin(a)), (0.04, 0.008, 0.014), CARA, 0.003, (0, -a, 0))
    presion = group("Presión", mano, (0, -0.062, 0))
    box(presion, (0, 0, 0.05), (0.026, 0.014, 0.16), violet, 0.005)
    cyl(presion, Z, 0.032, 0.026, CARA, 0.006, FRONT, n=20)
    # Baliza del techo y taza en la repisa.
    cyl(g, (-2.0, yc - 0.1, TECHO + 0.14), 0.13, 0.1, CARA, 0.02, n=36)
    ball(g, (-2.0, yc - 0.1, TECHO + 0.25), (0.115, 0.115, 0.13), NIEBLA)
    baliza = {}
    for nombre, color in (("coral", coral), ("ambar", amber)):
        p = group("Baliza " + nombre, g, (-2.0, yc - 0.1, TECHO + 0.25))
        ball(p, Z, (0.14, 0.14, 0.155), lit(color, 2.6))
        baliza[nombre] = p
    taza = group("Taza", g, (-0.93, 0.17, REPISA))
    cyl(taza, (0, 0, 0.075), 0.07, 0.15, violet, 0.014, n=32)
    cyl(taza, (0, 0, 0.145), 0.056, 0.016, "#6b4327", 0.004, n=28)
    ring(taza, (0.08, 0, 0.08), 0.04, 0.013, violet, rot=FRONT)
    return dict(aguja=ag, zonas=zonas, luces=luces, bocas=bocas, palanca=pal, presion=presion, baliza=baliza, taza=taza)


def hacer_tubo(escena, i):
    """Tubo abierto de aros gruesos con cuatro guías, para que la cápsula se vea pasar, y una brida en cada punta."""
    ruta = TUBOS[i]
    g = group("Tubo", escena)
    total = sum(largo(suma(b, a, -1)) for a, b in zip(ruta, ruta[1:]))
    guias, u = [[], [], [], []], (1.0, 0.0, 0.0)
    for k in range(61):  # `u` se arrastra por la ruta: así las guías no se retuercen en los codos
        p, d = por_la_ruta(ruta, k / 60)
        u = unidad(suma(u, d, -sum(a * b for a, b in zip(u, d))))
        v = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
        for lado, guia in enumerate(guias):
            a = pi / 4 + lado * pi / 2
            guia.append(suma(suma(p, u, TUBO_R * cos(a)), v, TUBO_R * sin(a)))
    for guia in guias:
        line(g, guia, 0.014, rims)
    n = round(total / 0.2)
    for k in range(n + 1):
        p, d = por_la_ruta(ruta, k / n)
        ring(g, p, TUBO_R, 0.026, (CELESTE, PORCELANA)[k % 4 == 0], rot=rumbo_a(d))
    brida = (ruta[0][0], ruta[0][1], TECHO + 0.14)
    cyl(g, brida, 0.25, 0.1, brass(gold), 0.02, n=48)
    cyl(g, suma(brida, (0, 0, 0.055)), 0.17, 0.02, ink, 0.005, n=40)
    p, d = por_la_ruta(ruta, (0.955, 0.965)[i])  # entrada en el edificio
    cyl(g, p, 0.22, 0.07, brass(gold), 0.02, rumbo_a(d), n=48)


def hacer_web(escena):
    """El panel de la web, con su barra, imagen y renglones. Devuelve el grupo, la página viva, la caída y el piloto."""
    g = group("Web", escena)
    for s in (-1, 1):
        box(g, (s * 0.42, 0, 0.03), (0.2, 0.2, 0.06), CARA, 0.015)
        box(g, (s * 0.42, 0.04, 0.12), (0.07, 0.05, 0.16), brass(rims), 0.012)
    zc = 0.06 + (WEB_H - 0.06) / 2
    box(g, (0, 0, zc), (WEB_W, 0.09, WEB_H - 0.06), PORCELANA, 0.035)
    box(g, (0, 0.046, zc), (WEB_W - 0.2, 0.012, WEB_H - 0.26), CARA, 0.005)
    box(g, (0, -0.045, zc), (WEB_W - 0.1, 0.014, WEB_H - 0.16), PANTALLA, 0.006)
    box(g, (0, -0.054, WEB_H - 0.12), (WEB_W - 0.1, 0.018, 0.13), CARA, 0.007)
    for i, c in enumerate((ice, CELESTE, co)):
        cyl(g, (-0.54 + i * 0.085, -0.066, WEB_H - 0.12), 0.03, 0.016, c, 0.004, FRONT, n=20)
    box(g, (0.12, -0.065, WEB_H - 0.12), (0.78, 0.014, 0.065), NIEBLA, 0.006)
    viva = group("Página", g, (0, -0.056, 0.54))
    box(viva, Z, (WEB_W - 0.12, 0.012, 0.8), PORCELANA, 0.005)
    box(viva, (-0.28, -0.012, 0.13), (0.56, 0.016, 0.44), CELESTE, 0.007)
    box(viva, (-0.28, -0.024, 0.0), (0.34, 0.014, 0.16), ice, 0.006)  # la sede
    for s in (-1, 1):
        box(viva, (-0.28 + s * 0.095, -0.024, 0.125), (0.22, 0.014, 0.035), ice, 0.006, (0, deg(s * 24), 0))
    cyl(viva, (-0.08, -0.024, 0.27), 0.05, 0.014, lit(amber, 1.2), 0.004, FRONT, n=24)
    box(viva, (0.32, -0.012, 0.29), (0.5, 0.014, 0.09), CARA, 0.006)
    for i, w in enumerate((0.5, 0.42, 0.48)):
        box(viva, (0.07 + w / 2, -0.012, 0.16 - i * 0.09), (w, 0.012, 0.038), rims, 0.005)
    for i in range(3):
        box(viva, (-0.4 + i * 0.4, -0.012, -0.24), (0.34, 0.014, 0.2), (NIEBLA, CELESTE, NIEBLA)[i], 0.006)
    rota = group("Página caída", g, (0, -0.058, 0.54))
    box(rota, Z, (WEB_W - 0.12, 0.012, 0.8), CARA, 0.005)
    marco(rota, 0, -0.008, 0, WEB_W - 0.2, 0.74, 0.06, lit(coral, 1.8), 0.02)
    for s in (-1, 1):
        box(rota, (0, -0.016, 0), (0.62, 0.026, 0.12), lit(coral, 2.2), 0.01, (0, deg(s * 45), 0))
    line(rota, [(0.2, -0.012, 0.4), (0.34, -0.012, 0.22), (0.26, -0.012, 0.1), (0.46, -0.012, -0.08)], 0.014, ice)
    piloto = group("Piloto de la web", g, (WEB_W / 2 - 0.13, -0.07, WEB_H - 0.12))
    cyl(piloto, Z, 0.045, 0.026, lit(coral, 2.6), 0.008, FRONT, n=24)
    return g, viva, rota, piloto


def hacer_archivo(escena):
    """Cajón de fichas: mueble bajo, cajón que sale hacia delante y tres carpetas con silueta de persona."""
    x, y = ARCHIVO
    g = group("Archivo", escena, (x, y, S))
    for sx in (-0.46, 0.46):
        for sy in (-0.22, 0.22):
            cyl(g, (sx, sy, 0.08), 0.045, 0.16, brass(gold), 0.01, n=20)
    box(g, (0, 0, 0.46), (1.16, 0.62, 0.62), PORCELANA, 0.045)
    box(g, (0, 0, 0.79), (1.22, 0.68, 0.06), CELESTE, 0.022)
    box(g, (0, -0.311, 0.45), (1.02, 0.014, 0.5), ink, 0.006)
    for s in (-1, 1):
        for k in range(4):
            box(g, (s * 0.585, 0.05, 0.3 + k * 0.09), (0.014, 0.34, 0.035), CARA, 0.006)
    c = group("Cajón", g)
    box(c, (0, -0.34, 0.45), (1.06, 0.05, 0.5), CELESTE, 0.02)
    box(c, (0, -0.05, 0.23), (0.96, 0.56, 0.03), NIEBLA, 0.01)
    for s in (-1, 1):
        box(c, (s * 0.48, -0.05, 0.36), (0.03, 0.56, 0.28), NIEBLA, 0.01)
    box(c, (0, -0.372, 0.56), (0.46, 0.02, 0.15), brass(gold), 0.008)
    box(c, (0, -0.384, 0.56), (0.38, 0.012, 0.09), ice, 0.005)
    box(c, (0, -0.392, 0.56), (0.26, 0.008, 0.025), CARA, 0.003)
    box(c, (0, -0.395, 0.35), (0.34, 0.06, 0.05), brass(gold), 0.018)
    luz = group("Cajón en coral", c, (0, -0.37, 0.45))
    marco(luz, 0, 0, 0, 1.0, 0.44, 0.045, lit(coral, 2.2), 0.02)
    carpetas = []
    for i in range(3):
        h = group("Carpeta", c)
        dx, pest = (-0.1, 0.1, -0.06)[i], (-0.22, 0.05, 0.24)[i]
        box(h, (dx, 0, 0.24), (0.78, 0.035, 0.46), FICHA, 0.012)
        box(h, (dx + pest, 0, 0.49), (0.26, 0.035, 0.08), FICHA, 0.012)
        box(h, (dx + pest, -0.02, 0.495), (0.18, 0.01, 0.035), (CELESTE, violet, co)[i], 0.004)
        silueta(h, (dx - 0.2, -0.026, 0.27), 1.15, CARA)
        for k, w in enumerate((0.34, 0.26)):
            box(h, (dx + 0.02 + w / 2, -0.022, 0.36 - k * 0.1), (w, 0.01, 0.04), CARA, 0.004)
        carpetas.append(h)
    return g, c, carpetas, luz


CARPETA_Y = (-0.22, -0.06, 0.1)
CARPETA_SUBE = (0.17, 0.31, 0.44)


def escudo(par, color, k, y):
    e = group("Escudo", par, (0, y, 0), Z, (k, 1, k))
    box(e, (0, 0, 0.1), (0.4, 0.05, 0.26), color, 0.02)
    box(e, (0, 0, -0.03), (0.283, 0.05, 0.283), color, 0.02, (0, deg(45), 0))


def hacer_antena(escena):
    """El primer organismo: torre sobre un podio, fachada oscura con ventanas y escudo, y una antena en el tejado."""
    g = group("Organismo de la antena", escena, (ORG1[0], ORG1[1], 0))
    b = ORG1_BASE
    box(g, (0, 0, S + 0.05), (1.14, 0.84, 0.1), CARA, 0.025)
    box(g, (0, 0, (S + b) / 2), (1.02, 0.74, b - S - 0.06), NIEBLA, 0.04)
    for z in (0.62, 0.98):
        box(g, (0, 0, z), (1.05, 0.77, 0.05), CELESTE, 0.015)
    t = group("Torre", g, (0, 0, b))
    box(t, Z, (1.1, 0.82, 0.08), CELESTE, 0.025)
    box(t, (0, 0, 0.55), (0.98, 0.7, 1.06), PORCELANA, 0.045)
    box(t, (0, -0.35, 0.54), (0.88, 0.02, 0.9), CARA, 0.008)
    sitios = [(s * 0.335, z) for s in (-1, 1) for z in (0.22, 0.43, 0.64, 0.85)]
    for x, z in sitios:
        box(t, (x, -0.366, z), (0.15, 0.02, 0.13), PANTALLA, 0.008)
    for k in range(4):
        box(t, (0.495, 0, 0.22 + k * 0.21), (0.016, 0.44, 0.12), PANTALLA, 0.006)
    box(t, (0, 0, 1.11), (1.06, 0.78, 0.07), CELESTE, 0.025)
    fijo = group("Emblema", t, (0, -0.38, 0.6))
    escudo(fijo, CELESTE, 1, 0)
    escudo(fijo, ice, 0.62, -0.02)
    # Antena: mástil, travesaños, plato y bola.
    mx = 0.3
    cyl(t, (mx, 0, 1.17), 0.09, 0.06, CARA, 0.015, n=32)
    cyl(t, (mx, 0, 1.52), 0.026, 0.74, rims, 0.008, n=20)
    for z, w in ((1.42, 0.36), (1.56, 0.27), (1.7, 0.18)):
        box(t, (mx, 0, z), (w, 0.025, 0.025), rims, 0.008)
    plato = group("Plato", t, (mx - 0.02, -0.1, 1.3), (deg(62), 0, deg(-24)))
    cyl(plato, Z, 0.05, 0.07, PORCELANA, 0.008, n=40, top=0.17)
    ball(plato, (0, 0, 0.12), 0.03, brass(gold))
    ball(t, (mx, 0, 1.92), 0.06, NIEBLA)
    v = group("Ventanas encendidas", t, (0, -0.372, 0.54))
    for x, z in sitios:
        box(v, (x, 0, z - 0.54), (0.16, 0.024, 0.14), lit(mint, 2.0), 0.008)
    e = group("Escudo encendido", t, (0, -0.4, 0.6))
    escudo(e, lit(mint, 2.0), 1.12, 0)
    escudo(e, CARA, 0.74, -0.02)
    c = group("Cornisa encendida", t, (0, -0.4, 1.11))
    box(c, Z, (1.06, 0.03, 0.05), lit(mint, 1.8), 0.01)
    o = group("Ondas", t, (mx, 0, 1.92))
    ball(o, Z, 0.08, lit(mint, 2.6))
    for r in (0.16, 0.26):
        for s in (0, pi):
            ring(o, Z, r, 0.02, lit(mint, 2.0), a0=s - 0.7, a1=s + 0.7, rot=FRONT)
    return t, (v, e, c, o)


def hacer_columnas(escena):
    """El segundo organismo: gradas, cuatro columnas, frontón y, en lo alto, una carpeta violeta con candado."""
    x, y = ORG2
    g = group("Organismo de las columnas", escena, (x, y, S))
    for k, (w, d) in enumerate(((1.24, 0.84), (1.14, 0.74), (1.04, 0.66))):
        box(g, (0, 0, 0.03 + k * 0.055), (w, d, 0.06), (CARA, NIEBLA, PORCELANA)[k], 0.015)
    t = group("Templo", g, (0, 0, 0.17))
    box(t, (0, 0.08, 0.31), (0.88, 0.42, 0.62), CARA, 0.02)
    for i in range(4):
        cx = -0.39 + i * 0.26
        cyl(t, (cx, -0.23, 0.3), 0.058, 0.54, PORCELANA, 0.01, n=28, top=0.05)
        for z in (0.02, 0.59):
            box(t, (cx, -0.23, z), (0.15, 0.15, 0.045), NIEBLA, 0.01)
    box(t, (0, 0, 0.66), (1.08, 0.68, 0.1), PORCELANA, 0.025)
    for k, w in enumerate((0.92, 0.66, 0.4)):  # relleno del frontón
        box(t, (0, 0, 0.735 + k * 0.055), (w, 0.5, 0.06), NIEBLA, 0.01)
    for s in (-1, 1):
        box(t, (s * 0.265, 0, 0.82), (0.6, 0.7, 0.05), CELESTE, 0.018, (0, deg(s * 22), 0))
        cyl(t, (s * 0.16, 0, 0.94), 0.025, 0.22, brass(gold), 0.008, n=16)
    f = group("Carpeta con candado", t, (0, 0, 1.17))
    box(f, Z, (0.7, 0.08, 0.42), violet, 0.03)
    box(f, (-0.2, 0, 0.23), (0.27, 0.08, 0.09), violet, 0.025)
    box(f, (0.0, -0.045, -0.02), (0.6, 0.012, 0.32), "#b7a2f5", 0.005)
    box(f, (0, -0.07, -0.06), (0.22, 0.07, 0.18), brass(gold), 0.025)
    cyl(f, (0, -0.108, -0.05), 0.03, 0.014, CARA, 0.003, FRONT, n=20)
    arco = group("Arco", f, (-0.07, -0.07, 0.03))
    ring(arco, (0.07, 0, 0.03), 0.07, 0.02, brass(rims), a0=0, a1=pi, rot=FRONT)
    for dx in (0, 0.14):
        cyl(arco, (dx, 0, 0.01), 0.02, 0.06, brass(rims), 0.004, n=16)
    n = group("Nave encendida", t, (0, -0.136, 0.31))
    box(n, Z, (0.84, 0.016, 0.52), lit(mint, 1.7), 0.006)
    h = group("Friso encendido", t, (0, -0.345, 0.66))
    box(h, Z, (1.06, 0.02, 0.06), lit(mint, 2.0), 0.008)
    m = group("Carpeta encendida", f, (0, -0.03, 0))
    marco(m, 0, 0, 0, 0.7, 0.42, 0.055, lit(mint, 2.2), 0.05)
    return t, arco, (n, h, m)


def hacer_capsula(escena, i):
    """Cápsula del correo: cuerpo de color, dos tapas con fieltro y una banda de luz."""
    color = (amber, violet)[i]
    g = group("Cápsula", escena)
    cyl(g, Z, 0.12, 0.3, lit(color, 1.5), 0.02, n=36)
    for s in (-1, 1):
        cyl(g, (0, 0, s * 0.17), 0.135, 0.06, CARA, 0.015, n=36)
        cyl(g, (0, 0, s * 0.215), 0.085, 0.04, brass(gold), 0.012, n=28)
    cyl(g, Z, 0.126, 0.05, lit(ice, 1.6), 0.005, n=36)
    return g


CESTA = (1.1, -1.75)


def hacer_contexto(escena):
    """Planta a la izquierda y cesta con cápsulas vacías delante."""
    x, y = -2.5, -0.35
    cyl(escena, (x, y, S + 0.17), 0.15, 0.34, CELESTE, 0.025, n=44, top=0.2)
    cyl(escena, (x, y, S + 0.33), 0.22, 0.06, PORCELANA, 0.018, n=44)
    cyl(escena, (x, y, S + 0.36), 0.17, 0.02, "#5a3d2b", 0.005, n=36)
    planta = group("Planta", escena, (x, y, S + 0.36))
    for i in range(8):
        h = group("Hoja verde", planta, Z, (deg(26 if i else 0), 0, 2 * pi * i / 7))
        ball(h, (0, 0, 0.2), (0.06, 0.028, 0.22), (HOJA, "#257a6b")[i % 2])
    cesta = group("Cesta", escena, (*CESTA, S))
    cyl(cesta, (0, 0, 0.16), 0.25, 0.32, brass("#c48a4a"), 0.03, n=48, top=0.31)
    for z in (0.09, 0.17, 0.25):
        ring(cesta, (0, 0, z), 0.262 + z * 0.17, 0.013, "#8a5a35")
    cyl(cesta, (0, 0, 0.315), 0.28, 0.02, ink, 0.005, n=40)
    for dx, dy, rx, rz, color in ((-0.1, 0.04, 24, 70, CELESTE), (0.1, 0.08, 20, -60, PORCELANA),
                                  (0.02, -0.1, 18, 10, NIEBLA)):
        s = group("Cápsula vacía", cesta, (dx, dy, 0.38), (deg(rx), 0, deg(rz)))
        cyl(s, Z, 0.075, 0.26, color, 0.015, n=28)
        cyl(s, (0, 0, 0.14), 0.088, 0.05, CARA, 0.012, n=28)
    return planta, cesta


def hacer_golpe(escena):
    """Lo que golpea la web: una bola coral con púas. No se ve quién la lanza."""
    g = group("Golpe", escena)
    ball(g, Z, 0.16, lit(coral, 1.8))
    for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (1, -1, 1), (-1, -1, 1), (1, -1, -1),
              (-1, -1, -1)):
        u = unidad(d)
        cyl(g, suma(Z, u, 0.2), 0.05, 0.14, coral, 0.006, rumbo_a(u), n=16, top=0.012)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def anima_consola(c):
    """Aguja, zonas, pilotos, tapas, canales, palanca y manómetro."""
    graba(c["aguja"], "rotation_euler", lambda f: (0, deg(90 - aguja(f)), 0))
    late = (1.12, 1.16, 1.06, 1)  # el arco crece desde el eje: un latido corto, sin encogerse
    enciende(c["zonas"][0], (1, 54, False), (VUELVE + 1, FIN, True), salto=late)
    enciende(c["zonas"][1], (55, UMBRAL - 2, False))
    enciende(c["zonas"][2], (UMBRAL - 1, UMBRAL - 1, False), (VUELVE, VUELVE, False))
    for i in (3, 4, 5):
        enciende(c["zonas"][i], (UMBRAL + i - 3, 100, True), (101, VUELVE - 1, False), salto=late)
    for i, p in enumerate(c["luces"]):
        enciende(p["coral"], (31 + 2 * i, 50, True), (51, UMBRAL, False))
        enciende(p["ambar"], (UMBRAL + 1, 100, False), (101, VUELVE, False))
        enciende(p["celeste"], (1, 30 + 2 * i, False), (VUELVE + 1, FIN, False))
    enciende(c["baliza"]["coral"], (42, 50, True), (51, UMBRAL, False))
    enciende(c["baliza"]["ambar"], (UMBRAL + 1, 100, True), (101, VUELVE, False))
    for i, (tapa, canal, aro) in enumerate(c["bocas"]):
        graba(tapa, "rotation_euler", lambda f, i=i: (deg(TAPAS[i](f)), 0, 0))
        sale, llega = VIAJES[i]
        enciende(canal, (sale - 1, llega + 2, True))
        enciende(aro, ((60, 113)[i], sale - 4, True))
    graba(c["palanca"], "rotation_euler", lambda f: (-deg(palanca(f)), 0, 0))
    presion = curva(*[k for a in (82, 132) for k in (
        (a, -110), (a + 2, 95, "d"), (a + 4, 95), (a + 6, 55), (a + 8, 85), (a + 12, -120), (a + 13, -110))])
    graba(c["presion"], "rotation_euler", lambda f: (0, deg(presion(f)), 0))
    salto = curva((82, 0), (83, 0.06, "d"), (84, 0, "a"), (132, 0), (133, 0.06, "d"), (134, 0, "a"))
    graba(c["taza"], "location", lambda f: (-0.93, 0.17, REPISA + salto(f)))  # el tirón sacude la taza


def anima_ataque(web, archivo, golpe):
    panel, viva, rota, piloto = web
    graba(panel, "location", web_sitio)
    graba(panel, "rotation_euler", web_giro)
    enciende(viva, (1, 6, False))
    enciende(rota, (7, FIN, False))
    enciende(piloto, (8, 50, True), (51, FIN, False))
    choque = (WEB_X + 0.2, WEB_Y - 0.24, S + 0.85)
    vuelo = curva((1, (-2.2, -1.4, 2.85)), (3, (-2.25, -1.42, 2.95)), (7, choque, "a"),
                  (9, (-0.75, -1.85, 1.65), "d"), (12, (-0.3, -2.3, 0.6), "a"))
    graba(golpe, "location", vuelo)
    graba(golpe, "scale", curva((1, HIDE), (2, 0.8, "l"), (3, 1.15, "l"), (4, 1, "l"), (9, 0.9, "l"), (12, HIDE, "l")))
    graba(golpe, "rotation_euler", lambda f: (deg(35 * min(f, 12)), deg(22 * min(f, 12)), 0))
    mueble, cajon, carpetas, luz = archivo
    sacude = temblor((21, 2.5), (28, -2.0))
    graba(mueble, "rotation_euler", lambda f: (0, deg(sacude(f)), 0))
    graba(mueble, "location", lambda f: (ARCHIVO[0], ARCHIVO[1], S + 0.5 * abs(sin(deg(sacude(f))))))
    fuera = curva((29, 0), (30, 0.02), (34, -0.62, "a"), (36, -0.52), (38, -0.56))
    graba(cajon, "location", lambda f: (0, fuera(f), 0))
    for i, (h, y, z) in enumerate(zip(carpetas, CARPETA_Y, CARPETA_SUBE)):
        sube = curva((32 + i, 0), (35 + i, z + 0.1, "d"), (37 + i, z))
        graba(h, "location", lambda f, y=y, s=sube: (0, y, 0.22 + s(f)))
        cae = curva((32 + i, 0), (35 + i, 9), (37 + i, 0), (43, 0), (44, -5 + 5 * i), (45, 4 - 4 * i), (46, 0))
        graba(h, "rotation_euler", lambda f, c=cae: (0, deg(c(f)), 0))
    enciende(luz, (32, 50, False), (51, FIN, False))


def anima_persona(p):
    lejos, boca1, boca2, tira, mira_desde = (0.5, -0.64), (-0.04, -0.37), (-0.28, -0.37), (0.3, -0.34), (0.2, -0.57)
    pantalla, carpetas = (WEB_X, WEB_Y, 0.9), (ARCHIVO[0], -0.9, 1.2)
    dial, cap = (DIAL[0], -0.75, 2.0), [(-0.75, -0.5, 1.35), (0.5, -0.5, 1.35)]
    torre, templo = (ORG1[0], -0.8, 2.5), (ORG2[0], -1.2, 1.6)
    mando = (PALANCA[0] + 0.1, -0.5, 1.5)
    p.anda(
        sitio=curva((7, lejos), (10, (0.66, -0.68), "d"), (13, (0.62, -0.68)), (21, (0.62, -0.68)),
                    (24, (0.5, -0.72)), (28, (0.5, -0.72)), (33, (0.32, -0.76)), (40, (0.32, -0.76)),
                    (44, (0.46, -0.74)), (51, (0.46, -0.74)), (59, boca1), (76, boca1), (79, tira), (85, tira),
                    (90, mira_desde), (100, mira_desde), (101, boca2, "l"), (126, boca2), (129, tira), (135, tira),
                    (140, mira_desde)),
        giro=curva((1, -42), (7, -42), (10, -58), (28, -58), (33, -50), (40, -50), (44, -22), (51, -22), (54, -60),
                   (59, -88), (76, -88), (79, 66), (85, 66), (90, 34), (94, 42), (100, 42), (101, -40, "l"),
                   (110, -40), (113, 84), (126, 84), (129, 66), (135, 66), (141, 22), (145, 28)),
        inclina=curva((1, 0), (5, 3), (7, 3), (9, -13, "d"), (13, -4), (15, -4), (19, -2), (22, -12), (25, 0),
                      (28, 0), (30, -4), (34, 10), (38, 7), (40, 7), (42, 12), (45, -9), (47, -6), (51, -6), (55, 5),
                      (59, 0), (65, 0), (67, 8), (70, -6), (73, 5), (75, 2), (77, 2), (80, -6), (83, 13, "a"),
                      (84, 8), (85, 8), (90, -6), (94, 0), (101, 0), (103, -8), (107, 6), (109, 0), (110, 0),
                      (112, 6), (114, 9), (118, 8), (121, -6), (123, 5), (125, 2), (126, 2), (130, -6),
                      (133, 13, "a"), (134, 8), (135, 8), (140, -8), (145, -3)),
        mira=curva((1, pantalla), (28, pantalla), (32, carpetas), (41, carpetas), (44, (0.4, -6, 2.4)),
                   (45, (-2.4, -5, 1.4)), (47, (-0.4, -6, 2.2)), (51, (-0.4, -6, 2.2)), (54, dial), (65, dial),
                   (67, cap[0]), (76, cap[0]), (79, mando), (85, mando), (88, (0.4, -0.9, 2.8)), (93, torre),
                   (100, torre), (101, dial, "l"), (110, dial), (112, cap[1]), (126, cap[1]), (129, mando),
                   (135, mando), (138, (1.2, -1.0, 2.8)), (143, templo), (147, templo)),
        paso=curva((7, 0), (8, -16), (10, 0), (22, 0), (23, 12), (24, 0), (28, 0), (30, 18), (33, 0), (40, 0),
                   (42, -16), (44, 0), (51, 0), (53, 22), (55, -22), (57, 22), (59, 0), (76, 0), (77, -20), (79, 0),
                   (85, 0), (87, 14), (90, 0), (126, 0), (127, 20), (129, 0)),
        salta=curva((7, 0), (9, 0.1, "d"), (11, 0, "a"), (21, 0), (22, 0.06, "d"), (24, 0, "a"), (138, 0),
                    (140, 0.1, "d"), (142, 0, "a")),
    )
    # Gestos en coordenadas del cuerpo, con x hacia fuera; se reflejan en cada lado.
    baja, susto, cabeza = (0.29, -0.12, 0.47), (0.5, -0.24, 1.0), (0.215, -0.07, 1.2)
    cadera, abre, senala = (0.27, -0.12, 0.56), (0.47, -0.18, 1.18), (0.36, -0.36, 0.98)
    arriba, recoge = (0.44, -0.14, 1.21), (0.3, -0.2, 0.42)
    gesto = (
        curva((1, cadera), (7, cadera), (9, susto, "d"), (13, (0.4, -0.25, 0.8)), (21, (0.4, -0.25, 0.8)),
              (23, susto, "d"), (26, baja), (28, baja), (33, senala), (40, senala), (42, baja), (45, cabeza),
              (51, cabeza), (56, baja), (88, baja), (93, (0.34, -0.2, 0.72)), (100, (0.34, -0.2, 0.72)),
              (101, cadera, "l"), (110, cadera), (113, baja), (136, baja), (141, recoge), (145, arriba), (147, abre)),
        curva((1, baja), (7, baja), (9, susto, "d"), (13, (0.36, -0.3, 0.9)), (21, (0.36, -0.3, 0.9)),
              (23, susto, "d"), (26, baja), (41, baja), (45, cabeza), (51, cabeza), (56, baja), (92, baja),
              (95, abre), (97, (0.48, -0.2, 1.14)), (100, (0.48, -0.2, 1.14)), (101, baja, "l"), (136, baja),
              (141, recoge), (145, arriba), (147, abre)),
    )
    # Cuánto toca cada mano su objeto (1) o cuánto hace su gesto (0).
    toca = (
        curva((65, 0), (67, 1), (73, 1), (75, 0)),
        curva((76, 0), (79, 1), (85, 1), (88, 0), (110, 0), (112, 1), (113, 1), (115, 0), (118, 1), (123, 1),
              (125, 0), (126, 0), (129, 1), (135, 1), (138, 0)),
    )

    def objeto(i, f):
        if i == 0:
            return mano_capsula(0, f)
        if 110 <= f <= 116:
            return suma(asa_tapa(1, min(f, 113)), (-0.06, -0.12, -0.02))
        return mano_capsula(1, f) if 116 < f < 126 else suma(pomo(f), (-0.1, -0.11, 0.05))

    tira_codo = curva((76, 0), (79, 1), (88, 1), (91, 0), (126, 0), (129, 1), (138, 1), (141, 0))
    for i in (0, 1):

        def destino(f, i=i):
            x, y, z = gesto[i](f)
            return mezcla(p.punto((x * (-1, 1)[i], y, z), f), objeto(i, f), toca[i](f))

        p.mano(i, destino, tira_codo if i else lambda f: 0)


def anima_edificio(cuerpo, base_, llega, luces, orden):
    """Al llegar la cápsula, el edificio da un bote y se encienden sus luces en cadena; luego quedan encendidas."""
    bote = curva((llega - 1, 0), (llega, -0.02), (llega + 1, 0.07, "d"), (llega + 3, 0, "a"))
    graba(cuerpo, "location", lambda f: (0, 0, base_ + bote(f)))
    fin = next(b for a, b in ACCIONES.values() if a <= llega <= b)
    for k, luz in zip(orden, luces):
        enciende(luz, (llega + k, fin, True), (fin + 1, FIN, False), salto=(0.5, 1.15, 1))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    consola = hacer_consola(escena)
    for i in (0, 1):
        hacer_tubo(escena, i)
    anima_consola(consola)
    anima_ataque(hacer_web(escena), hacer_archivo(escena), hacer_golpe(escena))
    torre, luces = hacer_antena(escena)
    anima_edificio(torre, ORG1_BASE, VIAJES[0][1], luces, (0, 1, 2, 2))
    templo, arco, luces = hacer_columnas(escena)
    llega = VIAJES[1][1]
    anima_edificio(templo, 0.17, llega, luces, (0, 1, 2))
    # El candado espera abierto y se cierra con la llegada del segundo aviso.
    cierra = curva((llega, 0.07), (llega + 1, 0.09), (llega + 3, 0, "a"))
    graba(arco, "location", lambda f: (-0.07, -0.07, 0.03 + cierra(f)))
    graba(arco, "rotation_euler", lambda f: (0, 0, deg(-380 * cierra(f))))
    for i in (0, 1):
        c = hacer_capsula(escena, i)
        for k, campo in enumerate(("location", "rotation_euler", "scale")):
            graba(c, campo, lambda f, i=i, k=k: capsula(i, f)[k])
    planta, cesta = hacer_contexto(escena)
    mece = temblor((8, 5), (20, 10), (92, 6), (142, 6))
    graba(planta, "rotation_euler", lambda f: (deg(-mece(f)), deg(0.6 * mece(f)), 0))
    vibra = temblor((21, 4))
    graba(cesta, "rotation_euler", lambda f: (deg(vibra(f)), 0, 0))
    graba(cesta, "location", lambda f: (*CESTA, S + 0.26 * abs(sin(deg(vibra(f))))))
    anima_persona(Persona(escena, "Consorcio", co, "#332435"))
    return dict(ACCIONES)
