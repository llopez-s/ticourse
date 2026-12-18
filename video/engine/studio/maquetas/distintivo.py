"""El distintivo y la certificación en porcelana: la web informativa y la máquina de nóminas.

A la izquierda, la página web como un panel marfil enorme, con un hueco redondo en el pie. A la derecha, la máquina de
nóminas: consola inclinada con un hueco cuadrado, piloto, rodillo de papel y cajón de monedas. La persona del Consorcio
trabaja en el paso que queda entre las dos, para no tapar la web.

- `luce`: la medalla ámbar redonda encaja en el pie de la web; el aro y los bloques de la página se encienden.
- `rechaza`: la web conserva su medalla encendida. Otra igual, que brota del suelo en un soporte, no entra en el
  hueco cuadrado de las nóminas; rebota, cae y rueda hasta la maceta.
- `certifica`: una persona de fuera baja la prensa, deja una placa cuadrada y la máquina saca su hoja. La medalla
  redonda sigue en la web, que es su sitio; el soporte está vacío.

ETAPAS (pose en que empieza cada una; todas acaban quietas, en la pose anterior a la siguiente)
  luce       1 alza la medalla · 13 la encaja y se enciende el aro (contacto en 21) · 29 bloques en cadena, 46 reposo
  rechaza   47 brota otra medalla y la coge (52) · 57 arco y choque contra el hueco cuadrado (contacto en 63, coral)
            69 insiste, rebota y cae al suelo (golpe en 72, suelo en 76) · 81 rueda y queda en la maceta (91), 96 reposo
  certifica 97 la prensa enseña la placa cuadrada y se coloca · 109 baja y aprieta (contacto en 116)
            123 se retira: placa a la vista, piloto menta (127) · 135 el rodillo saca la hoja, 150 reposo

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, hypot, pi, sin, sqrt, radians as deg
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring
from props import rims, shade, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.0, 1.0, 22, 18)
ACCIONES = dict(luce=[1, 46], rechaza=[47, 96], certifica=[97, 150])
# La placa cuadrada queda a la vista cuando la prensa se aparta.
LATE_ANCHORS = {"certifica": 128}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "web": (-1.2545, -0.075, 2.07),
    "pie": (-0.2498, 0.4201, 1.14),
    "nominas": (1.819, 1.0033, 1.7351),
    "luce": (-0.4847, 0.2555, 1.424),
    "rechaza": (0.87, 0.8028, 1.7798),
    "certifica": (1.2323, 0.6853, 1.5072),
    "foco": (0.3531, -0.0731, 1.3),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["certifica"][1]
BORDES = {f for par in ACCIONES.values() for f in par}
MARFIL = "#f0dfb8"
CUERO = "#8a5a35"

# La web: sitio y giro del panel, y centro del hueco redondo en sus coordenadas.
WEB, WEB_GIRO = (-1.2, 0.5, S), 5
PIE = (1.12, -0.115, 0.79)
ARO = 0.4
# La máquina: sitio y giro, consola inclinada y centro del hueco cuadrado en coordenadas de la consola.
MAQ, MAQ_GIRO = (1.72, 0.38, S), -10
CONSOLA, CONSOLA_INCL = (0, -0.4, 0.7), -28
HUECO = (-0.28, -0.02, 0.47)
LADO = 0.6  # la medalla mide 0,70: no cabe
# La medalla: radio y distancia de su centro al fondo donde apoya.
R, APOYO = 0.35, 0.1
# La prensa: hombro del brazo, largo de cada tramo y distancia de la muñeca a la cara de la placa.
HOMBRO, TRAMO, CABEZAL = (2.45, -0.7, 2.3), 0.78, 0.4
PALANCA, PALANCA_L = (2.36, -0.76, 1.5), 0.52
# Dónde cae la medalla y dónde se para: una vuelta exacta sin deslizar, para que el visto acabe derecho.
RUMBO = 7
CAE = (0.95, -1.36, S + R)
PARA = (CAE[0] - 2 * pi * R * cos(deg(RUMBO)), CAE[1] - 2 * pi * R * sin(deg(RUMBO)), S + R)
RECUESTA = -17
MACETA = (PARA[0] - 0.02, PARA[1] + 0.5, S)
SOPORTE, SOPORTE_INCL = (0.25, -1.0, S + 0.05), -10  # donde se apoya la otra medalla, delante de la web
CASA = (0.62, -0.02)  # la persona del Consorcio, en el paso entre la web y la máquina
FUERA = (2.26, -1.34)  # la persona de fuera, junto a la palanca
E = 1.12  # escala de las personas


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def desgira(v, r):
    """La inversa de `gira` cuando no hay giro en y."""
    return gira(gira(v, (0, 0, -r[2])), (-r[0], 0, 0))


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
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


# Sacudidas de la web (cuando encaja la medalla) y de la máquina (dos golpes y el apretón de la prensa), en grados.
web_tiembla = temblor((21, -1.8))
maq_tiembla = temblor((63, -2.2), (72, -4.5), (116, -2.8))


def web_sube(f):
    """Lo que sube la web al inclinarse: se apoya en el canto de los pies y no se hunde."""
    return 0.34 * abs(sin(deg(web_tiembla(f))))


def maq_sube(f):
    """Lo mismo para la máquina, sobre sus patas."""
    return 0.37 * abs(sin(deg(maq_tiembla(f))))


def en_web(p, f=1):
    return suma(suma(WEB, (0, 0, web_sube(f))), gira(p, (deg(web_tiembla(f)), 0, deg(WEB_GIRO))))


def en_consola(p, f=1):
    q = suma(CONSOLA, gira(p, (deg(CONSOLA_INCL), 0, 0)))
    return suma(suma(MAQ, (0, 0, maq_sube(f))), gira(q, (deg(maq_tiembla(f)), 0, deg(MAQ_GIRO))))


NORMAL = gira((0, -1, 0), (deg(CONSOLA_INCL), 0, deg(MAQ_GIRO)))  # hacia fuera de la consola


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    web: centro de la página. pie: centro del hueco redondo. nominas: pantalla de la consola. luce: borde
    alto izquierdo del aro (se enciende en 21). rechaza: esquina del hueco cuadrado donde choca (63).
    certifica: centro de la placa, a la vista desde 128."""
    x, y, z = HUECO
    escena = dict(
        web=en_web((0, -0.1, 1.72)),
        pie=en_web(PIE),
        nominas=en_consola((0.36, -0.03, 0.76)),
        luce=en_web((PIE[0] - 0.71 * ARO, PIE[1] - 0.04, PIE[2] + 0.71 * ARO)),
        rechaza=en_consola((x - 0.33, -0.05, z + 0.33)),
        certifica=en_consola((x, -0.09, z)),
        foco=(0.3, -0.2, 1.3),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Trayectorias ----------------------------------------------------------------------------------------


def _tramo_luce():
    asiento = suma(PIE, (0, -APOYO, 0))
    libre = curva(
        (1, (0.36, -0.52, 1.2)), (4, (0.33, -0.54, 1.08)), (9, (0.2, -0.36, 1.97), "d"), (11, (0.2, -0.36, 1.9)),
        (12, (0.2, -0.36, 1.9)), (14, (0.22, -0.4, 1.96)), (18, (-0.08, -0.08, 1.5)),
        (21, en_web(suma(asiento, (0, -0.05, 0))), "a"),
    )
    hondo = curva((21, -0.05), (22, 0.02), (24, 0))
    return asiento, libre, hondo


ASIENTO, _libre_luce, _hondo = _tramo_luce()
CHOQUE = (HUECO[0], -0.05 - 0.045, HUECO[2])  # centro de la medalla apoyada en el marco cuadrado (consola)
LLEVA = (0.53, -0.62, 1.2)
ESPERA = suma(SOPORTE, gira((0, 0, R), (deg(SOPORTE_INCL), 0, 0)))
_arco = curva((56, LLEVA), (58, (0.46, -0.62, 1.08)), (60, (0.66, -0.88, 1.96), "l"), (62, (1.16, -0.56, 1.9), "l"))
_empuje = curva((63, 0), (64, 0.14, "d"), (65, 0.03, "a"), (66, 0), (68, 0), (70, 0.34), (72, 0, "a"))


def brote(f):
    """Tamaño de la otra medalla y su soporte: nada hasta la 47, y salen del suelo con un pequeño sobrepaso."""
    return curva((47, HIDE), (48, 0.4, "l"), (49, 0.85, "l"), (50, 1.1, "l"), (51, 1, "l"))(f)


def medalla_web(f):
    """La medalla de la web: centro, rotación del conjunto, giro del disco, y giro y pliegue de la cinta, por pose.
    Desde que encaja (21) no se mueve de su sitio."""
    if f < 21:
        e = curva((14, 0), (20, 1))(f)
        cabeceo = curva((1, 0), (4, 9), (9, -10), (11, 0))(f)
        vaiven = curva((1, 0), (4, 10), (8, -14), (9, 8), (11, 0), (12, 0), (15, -8), (18, 12), (21, 0))(f)
        return _libre_luce(f), (deg(cabeceo), 0, deg(WEB_GIRO) * e), vaiven * 0.6, vaiven * 1.6, 0
    frente = (deg(web_tiembla(f)), 0, deg(WEB_GIRO))
    cinta = curva((21, 0), (22, 16), (24, -10), (26, 4), (27, 0))(f)
    return en_web(suma(ASIENTO, (0, _hondo(f), 0)), f), frente, 0, cinta, 0


def medalla_prueba(f):
    """La otra medalla, la que se prueba en las nóminas, con los mismos datos. Brota
    del suelo con su soporte (47-51) y allí espera hasta la 52."""
    frente_maq = (deg(CONSOLA_INCL + maq_tiembla(f)), 0, deg(MAQ_GIRO))
    if f <= 56 or f >= ACCIONES["certifica"][0]:
        f = min(f, 56) if f <= 56 else 1
        suelo = (SOPORTE[0], SOPORTE[1], S)
        if f < 52:
            return mezcla(suelo, ESPERA, brote(f)), (deg(SOPORTE_INCL), 0, 0), 0, 0, -72
        sale = curva((52, ESPERA), (53, suma(ESPERA, (0.06, 0.04, 0.3)), "l"), (54, suma(LLEVA, (0, 0, 0.07)), "l"),
                     (55, LLEVA))
        cabeceo = curva((52, SOPORTE_INCL), (53, 8), (55, 0))(f)
        cinta = curva((52, 0), (53, 14), (54, -12), (55, 0))(f)
        return sale(f), (deg(cabeceo), 0, 0), 0, cinta, curva((52, -72), (53, -20), (54, 0))(f)
    if f <= 62:
        e = curva((58, 0), (62, 1))(f)
        vuelta = curva((56, 0), (58, 10), (60, -20), (63, 0))(f)
        return _arco(f), (deg(CONSOLA_INCL) * e, 0, deg(MAQ_GIRO) * e), vuelta, -2.2 * vuelta, 0
    if f <= 72:
        cinta = curva((63, -20), (64, 22), (66, -8), (67, 0), (68, 0), (70, 10), (72, 0))(f)
        return en_consola(suma(CHOQUE, (0, -_empuje(f), 0)), f), frente_maq, 0, cinta, 0
    if f <= 80:
        # Vuelo hasta el suelo, un bote y quieta de canto; la cinta se tiende hacia delante antes de tocar.
        sale = en_consola(CHOQUE)
        bote = (1.06, -1.2, S + R)
        if f <= 76:
            t = (f - 72) / 4
            p = mezcla(sale, bote, t)
            p = (p[0], p[1], p[2] + 4 * 0.42 * t * (1 - t))
        elif f <= 79:
            t = (f - 76) / 3
            p = mezcla(bote, CAE, t)
            p = (p[0], p[1], p[2] + 4 * 0.2 * t * (1 - t))
        else:
            p = CAE
        rx = curva((72, CONSOLA_INCL), (74, 16), (76, 0), (77, -10), (79, 0))(f)
        rz = curva((72, MAQ_GIRO), (79, RUMBO))(f)
        vuelta = curva((72, 0), (74, 24), (76, -4), (79, 0))(f)
        return p, (deg(rx), 0, deg(rz)), vuelta, curva((72, 0), (74, -60), (76, 0))(f), curva((73, 0), (75, -84))(f)
    # Rueda sin deslizar hasta la maceta y se recuesta en ella.
    avance = curva((80, 0), (82, -0.03), (91, 1, "l"))(f)
    x, y, _ = mezcla(CAE, PARA, avance)
    rx = curva((90, 0), (92, RECUESTA - 4), (93, RECUESTA + 5), (94, RECUESTA))(f)
    rot = (deg(rx), 0, deg(RUMBO))
    centro = suma((x, y, S), gira((0, 0, R), rot))
    cinta = curva((80, 0), (83, -95), (90, -100), (93, 0))(f)
    pliegue = curva((80, -84), (81, -90), (83, -80), (85, 0), (89, 0), (91, -80), (93, -76), (94, -66))(f)
    return centro, rot, -360 * avance, cinta, pliegue


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    n = largo(v)
    return (acos(max(-1, min(1, v[2] / n))), 0, atan2(v[0], -v[1]))


PLACA_C = suma(HUECO, (0, -0.045, 0))  # centro de la placa ya puesta, en la consola


def _muneca(d, f=1):
    """La muñeca cuando la cara de la placa queda a `d` del fondo del hueco, por la normal de la consola."""
    return suma(en_consola(HUECO, f), NORMAL, CABEZAL + d)


def prensa(f):
    """Muñeca y rotación del cabezal en cada pose."""
    ensena, lejos, recogida = (2.22, -0.84, 2.5), _muneca(0.5), (2.5, -0.98, 2.58)
    if f <= 108:
        p = curva((97, ensena), (98, ensena), (101, suma(ensena, (0.04, 0, 0.12))),
                  (106, suma(lejos, (-0.03, 0, 0.05))),
                  (107, lejos))(f)
        e = curva((101, 0), (106, 1))(f)
        return p, (deg(mezcla(15, CONSOLA_INCL, e)), 0, deg(MAQ_GIRO + 180 * (1 - e)))
    rot = (deg(CONSOLA_INCL + (maq_tiembla(f) if 116 <= f <= 122 else 0)), 0, deg(MAQ_GIRO))
    if f <= 122:
        return _muneca(curva((108, 0.5), (111, 0.6), (116, 0.01, "a"), (117, -0.01), (119, 0.01))(f), f), rot
    cerca = _muneca(0.01)
    p = curva((123, cerca), (126, _muneca(0.5), "a"), (130, suma(recogida, (0.04, 0, 0.07))), (132, recogida))(f)
    return p, rot


def codo(p):
    """Codo del brazo de dos tramos iguales, siempre hacia arriba."""
    d = suma(p, HOMBRO, -1)
    n = largo(d)
    u = tuple(c / n for c in d)
    arriba = suma((0, 0, 1), u, -u[2])
    arriba = tuple(c / largo(arriba) for c in arriba)
    return suma(suma(HOMBRO, d, 0.5), arriba, sqrt(max(TRAMO**2 - n * n / 4, 0)))


# Palanca: inclinación en grados (+ arriba). Baja con la prensa y vuelve al retirarla.
palanca = curva((97, 12), (99, 12), (105, 34), (107, 30), (109, 30), (111, 38), (116, -34, "a"), (117, -38), (119, -34),
                (123, -34), (130, 34), (132, 30))
PALANCA_GIRO = -36  # hacia la persona de fuera


def pomo(f):
    return suma(PALANCA, gira((0, -PALANCA_L, 0), (-deg(palanca(f)), 0, deg(PALANCA_GIRO))))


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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: 1 if any(a <= f <= b for a, b in tramos) else HIDE)


def enciende(ob, *tramos, eje=None):
    """Como `visible`, pero al encenderse crece y se asienta. Con `eje="x"` crece a lo largo, desde su arranque."""
    salto = (0.35, 0.8, 1.14, 0.96, 1)

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                e = salto[f - a] if con_salto and f - a < len(salto) else 1
                return (e, 1, 1) if eje == "x" else (e, e, e)
        return (HIDE,) * 3

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, brazos y cuello articulados. Los brazos apuntan
    a un punto de la escena en cada pose, así la mano toca lo que lleva."""

    BRAZO = 0.42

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
        for s in (-1, 1):
            b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, -0.18), 0.066, 0.36, chaqueta, 0.03)
            ball(b, (0, 0, -self.BRAZO), 0.074, piel)
            self.brazos.append(b)
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)
        self.manos = [None, None]

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0):
        """sitio (x, y), giro e inclinación del cuerpo, mirada (cabeceo, lado) y apertura de piernas, por pose."""
        self.sitio, self.giro, self.inclina = sitio, giro, inclina
        self.paso = paso
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", lambda f: (deg(inclina(f)), 0, deg(giro(f))))
        graba(self.cabeza, "rotation_euler", lambda f: (deg(mira(f)[0]), 0, deg(mira(f)[1])))
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48)
        return suma((*self.sitio(f), S + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en la escena."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def hombro(self, i, f):
        return self.punto(((-0.24, 0.24)[i], -0.02, 0.86), f)

    def mano(self, i, destino):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x)."""

        def brazo(f):
            d = desgira(suma(destino(f), self.hombro(i, f), -1), self.vuelta(f))
            n = max(largo(d), 1e-6)
            return (-acos(max(-1, min(1, -d[2] / n))), 0, atan2(d[0], -d[1])), n / E / self.BRAZO

        graba(self.brazos[i], "rotation_euler", lambda f: brazo(f)[0])
        graba(self.brazos[i], "scale", lambda f: (1, 1, min(max(brazo(f)[1], 0.42), 1.4)))


def borde_cercano(p, f):
    """Punto más cercano a `p` en el canto de la medalla que se maneja en la pose `f`."""
    centro, rot, *_ = medalla_web(f) if f <= ACCIONES["luce"][1] else medalla_prueba(f)
    x, _, z = desgira(suma(p, centro, -1), rot)
    n = max(hypot(x, z), 1e-6)
    return suma(centro, gira((x / n * (R + 0.03), 0, z / n * (R + 0.03)), rot))


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (hypot(dx, dz) + ancho * 0.8, fondo, ancho), color, 0.012,
        (0, -atan2(dz, dx), 0))


def visto(par, y, k, color, ancho=0.075, fondo=0.03):
    """Marca de visto de frente, centrada."""
    a, b, c = (-0.17 * k, 0.0), (-0.05 * k, -0.12 * k), (0.18 * k, 0.14 * k)
    barra(par, a, b, y, ancho * k, fondo, color)
    barra(par, b, c, y, ancho * k, fondo, color)


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def renglones(par, x, y, z, anchos, paso, alto, color):
    """Renglones alineados a la izquierda en `x`; devuelve un grupo con pivote en ese borde."""
    g = group("Renglones", par, (x, y, z))
    for i, w in enumerate(anchos):
        box(g, (w / 2, 0, -i * paso), (w, 0.018, alto), color, 0.007)
    return g


def hacer_web(escena):
    """El panel de la página. Devuelve el grupo que se sacude, el aro y los bloques encendidos, por orden."""
    sitio = group("Web", escena, WEB, (0, 0, deg(WEB_GIRO)))
    g = group("Panel", sitio)
    # Soporte: dos pies con montante y travesaño de latón.
    for s in (-1, 1):
        box(g, (s * 1.15, 0.02, 0.045), (0.34, 0.72, 0.09), CELESTE, 0.03)
        box(g, (s * 1.15, 0.02, 0.17), (0.16, 0.14, 0.2), CARA, 0.02)
        box(g, (s * 1.15, 0.2, 0.85), (0.1, 0.1, 1.5), rims, 0.02, (deg(-7), 0, 0))
        for y in (-0.26, 0.3):
            cyl(g, (s * 1.15, y, 0.095), 0.035, 0.02, brass(rims), 0.006, n=20)
    box(g, (0, 0.06, 0.17), (2.16, 0.05, 0.05), brass(gold), 0.015)
    # Cuerpo marfil, filete de latón y superficie clara.
    box(g, (0, 0, 1.6), (3.3, 0.16, 2.72), MARFIL, 0.07)
    box(g, (0, 0.085, 1.6), (3.0, 0.03, 2.42), CARA, 0.012)
    marco(g, 0, -0.078, 1.6, 3.14, 2.55, 0.025, brass(gold), 0.02)
    box(g, (0, -0.083, 1.6), (3.1, 0.02, 2.51), PORCELANA, 0.008)
    for x in (-1.61, 1.61):
        for z in (0.28, 2.92):
            cyl(g, (x, -0.085, z), 0.026, 0.02, brass(gold), 0.005, FRONT, n=20)
    # Barra del navegador: pestaña, tres pilotos, dirección con candado y botón de menú.
    box(g, (0, -0.098, 2.7), (3.1, 0.03, 0.3), CARA, 0.012)
    for i, c in enumerate((ice, CELESTE, co)):
        cyl(g, (-1.42 + i * 0.15, -0.12, 2.7), 0.052, 0.025, c, 0.008, FRONT, n=28)
    box(g, (0.1, -0.118, 2.7), (2.2, 0.025, 0.18), NIEBLA, 0.011)
    box(g, (-0.88, -0.135, 2.685), (0.08, 0.02, 0.065), brass(gold), 0.008)
    ring(g, (-0.88, -0.135, 2.72), 0.027, 0.009, brass(gold), a0=0, a1=pi, rot=FRONT)
    box(g, (-0.36, -0.134, 2.7), (0.84, 0.014, 0.045), shade, 0.006)
    for i in range(3):
        box(g, (1.39, -0.118, 2.645 + i * 0.055), (0.16, 0.02, 0.025), ice, 0.007)
    # Imagen: la fachada de la sede sobre un cielo azul.
    im = group("Imagen", g, (-0.68, -0.1, 1.9), Z, (1.17, 1, 1.35))
    box(im, Z, (1.4, 0.025, 0.8), PANTALLA, 0.011)
    cyl(im, (0.5, -0.016, 0.22), 0.09, 0.015, MARFIL, 0.005, FRONT, n=32)
    box(im, (0, -0.018, -0.35), (1.4, 0.018, 0.1), CELESTE, 0.007)
    box(im, (0, -0.02, -0.12), (0.84, 0.016, 0.36), NIEBLA, 0.006)
    for i in range(5):
        box(im, (-0.34 + i * 0.17, -0.034, -0.13), (0.06, 0.024, 0.32), PORCELANA, 0.01)
    box(im, (0, -0.036, 0.075), (0.96, 0.03, 0.07), PORCELANA, 0.01)
    box(im, (0, -0.036, -0.3), (0.96, 0.03, 0.05), PORCELANA, 0.01)
    for s in (-1, 1):
        box(im, (s * 0.235, -0.036, 0.19), (0.53, 0.03, 0.055), PORCELANA, 0.01, (0, deg(s * 22), 0))
    cyl(im, (0, -0.03, 0.17), 0.05, 0.02, CELESTE, 0.006, FRONT, n=24)
    # Titular, renglones y botón; debajo, el pie oscuro con dos columnas.
    box(g, (0.87, -0.1, 2.36), (1.2, 0.022, 0.16), CARA, 0.01)
    anchos = (1.2, 1.08, 1.2, 0.86)
    renglones(g, 0.27, -0.1, 2.15, anchos, 0.135, 0.055, rims)
    box(g, (0.56, -0.1, 1.51), (0.58, 0.026, 0.19), CELESTE, 0.012)
    box(g, (0, -0.1, 0.79), (3.1, 0.03, 0.9), CARA, 0.013)
    box(g, (0, -0.112, 1.25), (3.1, 0.03, 0.035), brass(gold), 0.01)
    col = (0.7, 0.56, 0.74, 0.48)
    for x in (-1.42, -0.46):
        box(g, (x + 0.2, -0.12, 1.08), (0.4, 0.016, 0.075), CELESTE, 0.007)
        renglones(g, x, -0.12, 0.92, col, 0.135, 0.05, rims)
    # El hueco redondo: fondo, escalón y aro apagado.
    px, py, pz = PIE
    cyl(g, (px, py + 0.008, pz), 0.385, 0.02, shade, 0.005, FRONT, n=64)
    cyl(g, (px, py + 0.004, pz), 0.35, 0.02, ink, 0.005, FRONT, n=64)
    ring(g, (px, py, pz), ARO, 0.034, rims, rot=FRONT)
    for i in range(4):
        a = deg(45 + 90 * i)
        cyl(g, (px + ARO * cos(a), py - 0.032, pz + ARO * sin(a)), 0.02, 0.016, brass(gold), 0.004, FRONT, n=16)
    aro = group("Aro encendido", g, (px, py - 0.004, pz))
    ring(aro, Z, ARO, 0.046, lit(mint, 2.2), rot=FRONT)

    luces = []
    for x in (-0.46, -1.42):
        b = renglones(g, x, -0.134, 0.92, col, 0.135, 0.06, lit(mint, 1.3))
        box(b, (0.2, 0, 0.16), (0.4, 0.016, 0.085), lit(co, 1.2), 0.007)
        luces.append((b, "x"))
    b = renglones(g, 0.27, -0.115, 2.15, anchos, 0.135, 0.065, lit(mint, 1.2))
    box(b, (0.29, 0, -0.64), (0.6, 0.03, 0.21), lit(mint, 1.7), 0.013)
    luces.append((b, "x"))
    b = group("Titular encendido", g, (0.27, -0.115, 2.36))
    box(b, (0.6, 0, 0), (1.22, 0.024, 0.17), lit(co, 1.3), 0.01)
    luces.append((b, "x"))
    b = group("Imagen encendida", im, (0, -0.015, 0))
    marco(b, 0, 0, 0, 1.42, 0.82, 0.06, lit(mint, 1.7))
    cyl(b, (0.5, -0.02, 0.22), 0.105, 0.02, lit(amber, 2), 0.006, FRONT, n=32)
    for i in range(4):
        box(b, (-0.255 + i * 0.17, -0.012, -0.13), (0.075, 0.016, 0.26), lit(amber, 1.1), 0.006)
    luces.append((b, None))
    b = group("Dirección encendida", g, (-1.0, -0.13, 2.7))
    marco(b, 1.1, 0, 0, 2.2, 0.18, 0.03, lit(mint, 1.7), 0.02)
    luces.append((b, "x"))
    return g, aro, luces


def hacer_maquina(escena):
    """La máquina de nóminas. Devuelve sus partes animables."""
    sitio = group("Nóminas", escena, MAQ, (0, 0, deg(MAQ_GIRO)))
    g = group("Mueble", sitio)
    for x in (-0.62, 0.62):
        for y in (-0.3, 0.3):
            cyl(g, (x, y, 0.03), 0.07, 0.06, ink, 0.015, n=24)
    box(g, (0, 0, 0.1), (1.5, 0.84, 0.09), CARA, 0.02)
    box(g, (0, 0, 0.43), (1.52, 0.86, 0.6), PORCELANA, 0.06)
    box(g, (0, -0.005, 0.715), (1.56, 0.89, 0.045), CELESTE, 0.018)
    for i in range(5):  # rejilla del costado
        box(g, (0.765, 0.16, 0.28 + i * 0.07), (0.02, 0.3, 0.03), CARA, 0.008)
    # Cajón abierto, con monedas en cuatro compartimentos.
    box(g, (0, -0.432, 0.42), (1.24, 0.02, 0.42), CARA, 0.008)
    cajon = group("Cajón", g)
    box(cajon, (0, -0.28, 0.26), (1.1, 0.36, 0.03), NIEBLA, 0.01)
    for x in (-0.55, 0.55):
        box(cajon, (x, -0.28, 0.36), (0.03, 0.36, 0.2), NIEBLA, 0.01)
    box(cajon, (0, -0.46, 0.37), (1.2, 0.05, 0.26), PORCELANA, 0.02)
    box(cajon, (0, -0.49, 0.37), (0.4, 0.04, 0.05), brass(gold), 0.015)
    for x in (-0.16, 0.16):
        box(cajon, (x, -0.485, 0.37), (0.03, 0.05, 0.03), brass(gold), 0.008)
    monedas = []
    for i, n in enumerate((7, 9, 6, 8)):
        m = group("Monedas", cajon, (-0.4 + i * 0.265, -0.33, 0.28))
        for k in range(n):
            cyl(m, (0.008 * (k % 3 - 1), 0.006 * (k % 2), 0.022 + k * 0.044), 0.098, 0.038,
                brass(gold if k % 2 else amber),
                0.01, n=32)
        monedas.append(m)
    # Consola inclinada: marco cuadrado, pantalla y teclado.
    c = group("Consola", g, CONSOLA, (deg(CONSOLA_INCL), 0, 0))
    box(c, (0, 0.275, 0.475), (1.48, 0.55, 0.95), PORCELANA, 0.06)
    box(c, (0, 0.275, 0.475), (1.5, 0.4, 0.6), NIEBLA, 0.04)
    hx, _, hz = HUECO
    box(c, (hx, -0.006, hz), (0.8, 0.02, 0.8), CELESTE, 0.008)
    box(c, (hx, -0.012, hz), (LADO, 0.016, LADO), ink, 0.004)
    box(c, (hx, -0.018, hz), (LADO - 0.14, 0.008, LADO - 0.14), CARA, 0.003)
    marco(c, hx, -0.03, hz, LADO + 0.07, LADO + 0.07, 0.07, rims, 0.045)
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl(c, (hx + sx * 0.335, -0.055, hz + sz * 0.335), 0.022, 0.014, brass(gold), 0.004, FRONT, n=16)
    cuadro = {}
    for nombre, color, fuerza in (("coral", coral, 2.3), ("menta", mint, 2.1)):
        q = group("Marco " + nombre, c, (hx, -0.034, hz))
        marco(q, 0, 0, 0, LADO + 0.07, LADO + 0.07, 0.08, lit(color, fuerza), 0.05)
        cuadro[nombre] = q
    box(c, (0.42, -0.006, 0.76), (0.46, 0.03, 0.24), CARA, 0.012)
    box(c, (0.42, -0.022, 0.76), (0.4, 0.012, 0.18), PANTALLA, 0.005)
    for i, w in enumerate((0.3, 0.2, 0.26)):
        box(c, (0.25 + w / 2, -0.03, 0.81 - i * 0.05), (w, 0.008, 0.022), lit(co, 0.9), 0.003)
    for i in range(3):
        for j in range(3):
            box(c, (0.28 + i * 0.14, -0.018, 0.5 - j * 0.14), (0.11, 0.05, 0.1), NIEBLA if i < 2 else CELESTE, 0.018)
    # Rodillo de papel entre dos soportes, con su pomo, y la ranura por donde sale la hoja.
    ry, rz = 0.14, 1.67
    for x in (-0.43, 0.43):
        box(g, (x, ry, 1.6), (0.05, 0.16, 0.36), CARA, 0.018)
    box(g, (0, 0.31, 1.49), (0.8, 0.12, 0.2), CARA, 0.025)
    rodillo = group("Rodillo", g, (0, ry, rz))
    lado = (0, pi / 2, 0)
    cyl(rodillo, Z, 0.13, 0.8, PORCELANA, 0.012, lado, n=40)
    for x in (-0.37, 0.37):
        cyl(rodillo, (x, 0, 0), 0.136, 0.04, CELESTE, 0.01, lado, n=40)
    for k in range(3):  # marcas que delatan el giro
        a = 2 * pi * k / 3
        box(rodillo, (0, 0.128 * cos(a), 0.128 * sin(a)), (0.66, 0.02, 0.02), CELESTE, 0.006, (a, 0, 0))
    cyl(rodillo, (0.53, 0, 0), 0.035, 0.12, brass(gold), 0.01, lado, n=20)
    cyl(rodillo, (0.61, 0, 0), 0.11, 0.07, CARA, 0.02, lado, n=32)
    for k in range(4):
        a = pi * k / 2
        ball(rodillo, (0.63, 0.085 * cos(a), 0.085 * sin(a)), 0.03, brass(gold), n=12)
    # La hoja espera dentro del mueble y sube por detrás del rodillo.
    hoja = group("Hoja", g, (0, 0.31, 0))
    box(hoja, (0, 0, 1.15), (0.66, 0.014, 0.8), PORCELANA, 0.005)
    box(hoja, (-0.12, -0.01, 1.46), (0.32, 0.008, 0.05), CARA, 0.003)
    box(hoja, (0.21, -0.01, 1.44), (0.14, 0.01, 0.14), lit(mint, 1.3), 0.004)
    for i, w in enumerate((0.54, 0.46, 0.54, 0.36)):
        box(hoja, (-0.27 + w / 2, -0.01, 1.34 - i * 0.075), (w, 0.008, 0.032), rims, 0.003)
    # Piloto en un mástil, a la izquierda del rodillo.
    cyl(g, (-0.6, 0.12, 1.66), 0.03, 0.42, rims, 0.008, n=20)
    cyl(g, (-0.6, 0.12, 1.87), 0.105, 0.05, CARA, 0.015, n=32)
    ball(g, (-0.6, 0.12, 1.96), 0.11, NIEBLA)
    piloto = {}
    for nombre, color, fuerza in (("coral", coral, 2.6), ("menta", mint, 2.4)):
        p = group("Piloto " + nombre, g, (-0.6, 0.12, 1.96))
        ball(p, Z, 0.135, lit(color, fuerza))
        piloto[nombre] = p
    # La placa cuadrada ya puesta.
    puesta = group("Placa puesta", c, PLACA_C)
    hacer_placa(puesta)
    return dict(mueble=g, cajon=cajon, monedas=monedas, cuadro=cuadro, piloto=piloto, rodillo=rodillo, hoja=hoja,
                placa=puesta)


def hacer_placa(par, dorso=False):
    """Placa cuadrada celeste y menta con su visto; la cara mira a -y, o a +y si va en el cabezal."""
    g = group("Placa", par, Z, (0, 0, pi if dorso else 0))
    box(g, Z, (0.55, 0.06, 0.55), CELESTE, 0.02)
    box(g, (0, -0.032, 0), (0.44, 0.02, 0.44), lit(mint, 0.8), 0.008)
    visto(g, -0.062, 1.05, CARA, 0.09, 0.05)  # azul marino y en relieve: se lee sobre la menta
    for x in (-0.245, 0.245):
        for z in (-0.245, 0.245):
            cyl(g, (x, -0.034, z), 0.016, 0.014, brass(gold), 0.004, FRONT, n=14)


def hacer_medalla(escena):
    """Medalla ámbar con canto dorado, visto y cinta celeste de dos cabos. La cinta gira y se pliega por su cuenta."""
    m = group("Medalla", escena)
    d = group("Disco", m)
    cyl(d, Z, 0.335, 0.08, amber, 0.02, FRONT, n=64)
    ring(d, Z, 0.318, 0.032, brass(gold), rot=FRONT)
    cyl(d, (0, -0.042, 0), 0.25, 0.014, "#ffd58c", 0.005, FRONT, n=56)
    ring(d, (0, -0.045, 0), 0.25, 0.011, brass(gold), rot=FRONT)
    for i in range(12):
        a = 2 * pi * i / 12
        ball(d, (0.285 * cos(a), -0.042, 0.285 * sin(a)), 0.015, brass(gold), n=12)
    visto(d, -0.06, 1.0, CARA, 0.085)
    cyl(d, (0, 0.065, 0), 0.24, 0.07, brass(gold), 0.012, FRONT, n=48)
    cinta = group("Cinta", m)
    pliegue = group("Pliegue", cinta, (0, 0, -0.28))
    for s in (-1, 1):
        t = group("Cabo", pliegue, (s * 0.07, 0.01 * s, 0), (0, deg(-s * 15), 0))
        box(t, (0, 0, -0.17), (0.15, 0.016, 0.34), CELESTE, 0.006)
        box(t, (0, -0.002, -0.17), (0.05, 0.018, 0.34), ice, 0.006)
    return m, d, cinta, pliegue


def hacer_prensa(escena):
    """Prensa de pie: columna, palanca, brazo de dos tramos y cabezal cuadrado. Devuelve sus partes."""
    g = group("Prensa", escena)
    x, y, z = HOMBRO
    cyl(g, (x, y, S + 0.04), 0.27, 0.08, CARA, 0.03, n=56)
    cyl(g, (x, y, S + 0.1), 0.16, 0.06, violet, 0.02, n=48)
    for k in range(4):
        a = deg(45 + 90 * k)
        cyl(g, (x + 0.21 * cos(a), y + 0.21 * sin(a), S + 0.085), 0.026, 0.022, brass(gold), 0.006, n=16)
    cyl(g, (x, y, (S + z) / 2), 0.07, z - S, PORCELANA, 0.015, n=40)
    for h in (0.75, 1.22, 1.78):
        cyl(g, (x, y, h + 0.1), 0.085, 0.07, violet, 0.015, n=40)
    box(g, ((x + PALANCA[0]) / 2, (y + PALANCA[1]) / 2, PALANCA[2]), (0.2, 0.2, 0.2), CARA, 0.04)
    ball(g, HOMBRO, 0.125, violet)
    brazo = group("Brazo inferior", g, HOMBRO)
    cyl(brazo, (0, 0, TRAMO / 2), 0.06, TRAMO, PORCELANA, 0.015, n=32)
    cyl(brazo, (0, 0, TRAMO * 0.45), 0.08, 0.3, violet, 0.02, n=32)
    ante = group("Brazo superior", g)
    ball(ante, Z, 0.115, violet)
    cyl(ante, (0, 0, TRAMO / 2), 0.052, TRAMO, PORCELANA, 0.015, n=32)
    cyl(ante, (0, 0, TRAMO * 0.3), 0.066, 0.05, brass(gold), 0.012, n=32)
    cyl(ante, (0, 0, TRAMO * 0.7), 0.066, 0.05, brass(gold), 0.012, n=32)
    cab = group("Cabezal", g)
    ball(cab, Z, 0.1, violet)
    cyl(cab, (0, 0.11, 0), 0.06, 0.2, brass(rims), 0.012, FRONT, n=32)
    box(cab, (0, 0.21, 0), (0.4, 0.06, 0.4), CARA, 0.02)
    box(cab, (0, 0.28, 0), (0.64, 0.1, 0.64), violet, 0.03)
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl(cab, (sx * 0.25, 0.225, sz * 0.25), 0.028, 0.02, brass(gold), 0.006, FRONT, n=16)
    carga = group("Placa en el cabezal", cab, (0, CABEZAL - 0.035, 0))
    hacer_placa(carga, dorso=True)
    pal = group("Palanca", g, PALANCA)
    cyl(pal, Z, 0.075, 0.1, brass(gold), 0.015, (0, pi / 2, 0), n=32)
    cyl(pal, (0, -PALANCA_L / 2, 0), 0.028, PALANCA_L, rims, 0.008, FRONT, n=24)
    ball(pal, (0, -PALANCA_L, 0), 0.085, amber)
    return dict(todo=g, brazo=brazo, ante=ante, cabezal=cab, carga=carga, palanca=pal)


def hacer_contexto(escena):
    """Maceta donde acaba la otra medalla, su soporte, y taburete con taza y carpetas. Devuelve planta y soporte."""
    x, y, z = MACETA
    cyl(escena, (x, y, z + 0.2), 0.17, 0.4, CELESTE, 0.03, n=48, top=0.23)
    cyl(escena, (x, y, z + 0.39), 0.25, 0.07, PORCELANA, 0.02, n=48)
    cyl(escena, (x, y, z + 0.42), 0.2, 0.03, "#5a3d2b", 0.008, n=40)
    planta = group("Planta", escena, (x, y, z + 0.42))
    for i in range(7):
        a = 2 * pi * i / 7
        h = group("Hoja verde", planta, Z, (deg(24 if i else 0), 0, a))
        ball(h, (0, 0, 0.19), (0.065, 0.03, 0.2), ("#2f9c85", "#257a6b")[i % 2])
    tx, ty = -2.2, -0.62
    cyl(escena, (tx, ty, S + 0.4), 0.28, 0.06, NIEBLA, 0.02, n=48)
    cyl(escena, (tx, ty, S + 0.2), 0.05, 0.36, rims, 0.012, n=24)
    cyl(escena, (tx, ty, S + 0.025), 0.2, 0.05, CARA, 0.015, n=40)
    box(escena, (tx - 0.05, ty + 0.04, S + 0.45), (0.3, 0.22, 0.035), violet, 0.01, (0, 0, deg(14)))
    box(escena, (tx - 0.05, ty + 0.04, S + 0.48), (0.28, 0.2, 0.025), PORCELANA, 0.008, (0, 0, deg(6)))
    cyl(escena, (tx + 0.1, ty - 0.12, S + 0.505), 0.065, 0.15, PORCELANA, 0.014, n=32)
    cyl(escena, (tx + 0.1, ty - 0.12, S + 0.575), 0.053, 0.015, CUERO, 0.004, n=28)
    ring(escena, (tx + 0.17, ty - 0.12, S + 0.51), 0.042, 0.013, PORCELANA, rot=FRONT)
    # Soporte bajo de la otra medalla: bandeja con topes y respaldo inclinado.
    soporte = t = group("Soporte", escena, (SOPORTE[0], SOPORTE[1], S))
    box(t, (0, 0.03, 0.025), (0.62, 0.34, 0.05), CELESTE, 0.02)
    for s in (-1, 1):
        cyl(t, (s * 0.24, -0.04, 0.085), 0.03, 0.09, brass(gold), 0.01, n=24)
        cyl(t, (s * 0.27, -0.1, 0.053), 0.018, 0.012, brass(gold), 0.004, n=16)
    r = group("Respaldo", t, (0, 0.135, 0.04), (deg(SOPORTE_INCL), 0, 0))
    box(r, (0, 0.02, 0.18), (0.09, 0.03, 0.36), rims, 0.012)
    cyl(r, (0, 0.01, 0.36), 0.2, 0.035, CARA, 0.01, FRONT, n=48)
    ring(r, (0, -0.008, 0.36), 0.2, 0.022, brass(gold), rot=FRONT)
    # Cable de la web, por detrás y hasta el borde de la peana.
    line(escena, [(-1.6, 0.85, S + 0.5), (-1.65, 1.15, S + 0.05), (-1.3, 1.6, S + 0.03), (-0.7, 1.9, S + 0.03)], 0.028,
         ink,
         soft=True)
    return planta, soporte


def hacer_maletin(par):
    """Maletín de cuero de la persona de fuera, de pie en el suelo."""
    g = group("Maletín", par, (1.5, -1.92, S), (0, 0, deg(-14)))
    box(g, (0, 0, 0.2), (0.56, 0.17, 0.38), CUERO, 0.04)
    box(g, (0, 0, 0.28), (0.575, 0.185, 0.025), CARA, 0.008)
    for x in (-0.16, 0.16):
        box(g, (x, -0.095, 0.27), (0.07, 0.02, 0.08), brass(gold), 0.008)
    ring(g, (0, 0, 0.385), 0.09, 0.02, CARA, a0=0, a1=pi, rot=FRONT)
    for x in (-0.26, 0.26):
        for y in (-0.06, 0.06):
            ball(g, (x, y, 0.03), 0.028, brass(gold), n=12)


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    panel, aro, luces = hacer_web(escena)
    maq = hacer_maquina(escena)
    planta, soporte = hacer_contexto(escena)
    l0, l1 = ACCIONES["luce"]
    r0, r1 = ACCIONES["rechaza"]
    c0, c1 = ACCIONES["certifica"]

    # ---- la web: se sacude al encajar su medalla; aro y bloques, encendidos desde entonces ----
    graba(panel, "rotation_euler", lambda f: (deg(web_tiembla(f)), 0, 0))
    graba(panel, "location", lambda f: (0, 0, web_sube(f)))
    enciende(aro, (21, l1, True), (r0, c1, False))
    for i, (b, eje) in enumerate(luces):  # en cadena, del aro hacia fuera
        enciende(b, (29 + 2 * i, l1, True), (r0, c1, False), eje=eje)

    # ---- las dos medallas: la de la web y la que se prueba en las nóminas (no está en `certifica`) ----
    graba(soporte, "scale", brote)
    for datos in (medalla_web, medalla_prueba):
        med, disco, cinta, pliegue = hacer_medalla(escena)
        if datos is medalla_prueba:
            graba(med, "scale", lambda f: brote(f) if f <= r1 else HIDE)
        graba(med, "location", lambda f, d=datos: d(f)[0])
        graba(med, "rotation_euler", lambda f, d=datos: d(f)[1])
        graba(disco, "rotation_euler", lambda f, d=datos: (0, deg(d(f)[2]), 0))
        graba(cinta, "rotation_euler", lambda f, d=datos: (0, deg(d(f)[3]), 0))
        graba(pliegue, "rotation_euler", lambda f, d=datos: (deg(d(f)[4]), 0, 0))

    # ---- la máquina: golpes en 63 y 72, prensa en 116, hoja desde 136 ----
    graba(maq["mueble"], "rotation_euler", lambda f: (deg(maq_tiembla(f)), 0, 0))
    graba(maq["mueble"], "location", lambda f: (0, 0, maq_sube(f)))
    cajon = curva((62, 0), (64, -0.1), (67, 0), (71, 0), (74, -0.17), (78, -0.06), (r1, -0.06), (c0, 0), (115, 0),
                  (117, -0.08), (120, 0), (140, 0), (144, -0.18), (146, -0.14))
    graba(maq["cajon"], "location", lambda f: (0, cajon(f) - 0.16, 0))
    for i, m in enumerate(maq["monedas"]):
        x, y, z = -0.4 + i * 0.265, -0.33, 0.28
        salto = curva((63, 0), (64 + i % 2, 0.07, "d"), (66, 0, "a"), (72, 0), (74 + i % 2, 0.16, "d"), (77, 0, "a"),
                      (116, 0), (117 + i % 2, 0.06, "d"), (119, 0, "a"), (140, 0), (142 + i % 2, 0.1, "d"),
                      (145, 0, "a"))
        graba(m, "location", lambda f, s=salto, p=(x, y, z): (p[0], p[1], p[2] + s(f)))
    enciende(maq["piloto"]["coral"], (63, r1, True))
    enciende(maq["cuadro"]["coral"], (63, r1, True))
    enciende(maq["piloto"]["menta"], (127, c1, True))
    enciende(maq["cuadro"]["menta"], (125, c1, True))
    visible(maq["placa"], (117, c1))
    sube = curva((135, 0), (139, 0.3), (140, 0.28), (143, 0.6), (144, 0.58), (146, 0.78), (147, 0.76))
    graba(maq["hoja"], "location", lambda f: (0, 0.31, sube(f)))
    vuelta = curva((135, 0), (136, 14), (139, -130), (140, -122), (143, -265), (144, -255), (146, -348), (147, -340))
    graba(maq["rodillo"], "rotation_euler", lambda f: (deg(vuelta(f)), 0, 0))

    # ---- la planta se agita cuando la medalla llega a la maceta ----
    hojas = temblor((89, 9))
    graba(planta, "rotation_euler", lambda f: (deg(-hojas(f)), deg(hojas(f - 1)), 0))

    # ---- la persona del Consorcio ----
    p = Persona(escena, "Consorcio", co, "#332435")
    cerca = (0.75, -0.48)
    p.anda(
        sitio=curva((1, CASA), (r0, CASA), (50, (0.62, -0.3)), (52, (0.62, -0.3)), (55, (0.72, -0.12)),
                    (57, (0.72, -0.12)), (62, cerca), (72, cerca), (75, (0.72, -0.44)), (r1, (0.72, -0.44)),
                    (c0, CASA)),
        giro=curva((1, -50), (9, -40), (12, -40), (20, -58), (28, -58), (34, -18), (l1, -18), (r0, -18), (52, -24),
                   (55, -12), (56, -12), (58, -24), (63, 78), (72, 78), (77, 40), (80, 40), (90, -30), (r1, -30),
                   (c0, 52), (136, 52), (142, 24)),
        inclina=curva((1, 4), (4, 9), (9, -7), (11, -3), (12, -3), (21, 8), (24, 3), (27, 0), (28, 0), (31, 4),
                      (35, -7), (38, -4), (l1, -4), (r0, 0), (51, 35), (52, 33), (54, -4), (55, -2), (56, -2),
                      (58, -6), (63, 9), (65, 7), (68, 7), (70, 0), (72, 12), (74, -10), (78, 0), (r1, 0), (c0, 0),
                      (116, 0), (118, -5), (121, 0), (137, 0), (139, 5), (143, -7), (146, -4)),
        mira=curva((1, (12, -8)), (4, (18, -8)), (9, (-22, -14)), (12, (-22, -14)), (20, (10, -10)), (27, (6, -14)),
                   (28, (6, -14)), (34, (-12, -38)), (l1, (-12, -38)), (r0, (12, -8)), (52, (4, -4)), (55, (10, -8)),
                   (58, (10, -8)), (60, (-16, 0)), (63, (4, 18)), (72, (4, 18)), (75, (-6, 0)), (77, (18, -20)),
                   (81, (18, -20)), (91, (16, -36)), (r1, (16, -36)), (c0, (-4, 18)), (106, (-8, 18)),
                   (109, (-8, 18)), (116, (6, 18)), (122, (6, 18)), (130, (-4, 18)), (134, (-4, 18)),
                   (138, (-4, 22)), (143, (-16, 34)), (c1, (-16, 34))),
        paso=curva((r0, 0), (48, 14), (50, 0), (52, 0), (53, -12), (55, 0), (57, 0), (59, 20), (60, -20), (62, 0),
                   (72, 0), (73, -16), (75, 0)),
    )
    baja = [(s * 0.3, -0.1, 0.46) for s in (-1, 1)]
    alta = [(s * 0.46, -0.14, 1.2) for s in (-1, 1)]
    # Cuánto toca cada mano la medalla (1) o cuánto hace su gesto (0), y el gesto entre brazos abajo y arriba.
    toca = (
        curva((1, 1), (24, 1), (27, 0), (r0, 0), (49, 0), (52, 1), (59, 1), (61, 0)),
        curva((1, 1), (14, 1), (17, 0), (r0, 0), (49, 0), (52, 1), (72, 1), (73, 0)),
    )
    toca_corte = lambda i, f: 0 if f >= c0 else toca[i](f)
    gesto = (
        curva((28, 0), (30, -0.1), (35, 1.1), (38, 1), (l1, 1), (r0, 0), (63, 0), (65, 0.35), (67, 0.3), (72, 0.3),
              (75, 1.05), (78, 0.8), (80, 0.8), (90, 0.1), (r1, 0.1), (c0, 0), (137, 0), (139, -0.1), (143, 1.12),
              (146, 1)),
        curva((14, 0), (28, 0), (31, -0.1), (36, 0.45), (39, 0.35), (l1, 0.35), (r0, 0), (72, 0), (75, 1.1), (78, 0.85),
              (80, 0.85), (90, 0.1), (r1, 0.1), (c0, 0), (138, 0), (140, -0.1), (144, 1.1), (146, 1)),
    )
    for i in (0, 1):

        def destino(f, i=i):
            libre = p.punto(mezcla(baja[i], alta[i], gesto[i](f)), f)
            t = toca_corte(i, f)
            return libre if t == 0 else mezcla(libre, borde_cercano(p.hombro(i, f), f), t)

        p.mano(i, destino)

    # ---- la prensa y la persona de fuera, solo en `certifica` ----
    visita = group("Visita", escena)
    visible(visita, (c0, c1))
    pr = hacer_prensa(visita)
    hacer_maletin(visita)
    en = lambda fun: lambda f: fun(max(f, c0))  # fuera de su acción están quietas en la primera pose
    graba(pr["cabezal"], "location", en(lambda f: prensa(f)[0]))
    graba(pr["cabezal"], "rotation_euler", en(lambda f: prensa(f)[1]))
    graba(pr["brazo"], "rotation_euler", en(lambda f: rumbo_a(suma(codo(prensa(f)[0]), HOMBRO, -1))))
    graba(pr["ante"], "location", en(lambda f: codo(prensa(f)[0])))
    graba(pr["ante"], "rotation_euler", en(lambda f: rumbo_a(suma(prensa(f)[0], codo(prensa(f)[0]), -1))))
    graba(pr["palanca"], "rotation_euler", en(lambda f: (-deg(palanca(f)), 0, deg(PALANCA_GIRO))))
    visible(pr["carga"], (1, 116))
    v = Persona(visita, "Persona de fuera", violet, "#7b5138", "#d9a07c")
    v.anda(
        sitio=curva((1, FUERA), (c1, FUERA)),
        giro=curva((c0, -62), (109, -62), (116, -72), (123, -72), (131, -56), (138, -56), (143, -48)),
        inclina=curva((c0, 0), (100, 4), (105, -5), (107, -3), (109, -3), (111, -7), (116, 13), (119, 10), (123, 10),
                      (130, -3), (132, 0), (139, 0), (141, 6), (144, 0)),
        mira=curva((c0, (-4, 10)), (100, (-4, 10)), (106, (-6, -20)), (109, (-6, -20)), (111, (-8, -20)),
                   (116, (12, -24)), (123, (12, -24)),
                   (131, (-6, -26)), (134, (-6, -26)), (138, (-8, -26)), (141, (14, 0)), (144, (-4, 6)), (146, (0, 6))),
    )
    v.mano(0, en(pomo))
    saluda = curva((c0, 0), (137, 0), (139, -0.1), (143, 0.95), (146, 0.85))
    v.mano(1, lambda f: v.punto(mezcla(baja[1], (0.4, -0.18, 1.0), saluda(f)), f))
    return dict(ACCIONES)
