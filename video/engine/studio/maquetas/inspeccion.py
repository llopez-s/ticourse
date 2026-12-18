"""La inspección del sistema de nóminas en porcelana: un armario enorme, de marfil, con las puertas abiertas.

Dentro hay tres baldas con módulos (tirador, rejilla y piloto), una columna de cables peinados y un candado por
balda. Delante caben dos personas: a la izquierda trabaja quien inspecciona y a la derecha espera el carro.

- `autoevalua`: quien administra el sistema señala con un puntero tres módulos, uno por balda. Cada módulo asoma,
  parpadea y deja un visto menta en la tabla grande que sostiene en la otra mano.
- `audita`: (corte) entra una persona de fuera, deja el maletín en el suelo y pasa una lupa gigante por las tres
  baldas, que se encienden en menta a su paso.
- `modulo`: (corte) el módulo grande del centro sale y cae al suelo; otro ámbar y más alto salta desde el carro a su
  hueco. Los candados vecinos se sacuden, sus baldas pasan a ámbar y la lupa vuelve a mirar.

El cuerpo, los brazos, la tabla y la lupa se calculan pose a pose (la mano siempre toca lo que lleva); todo se
mueve por transformaciones de objetos y las esperas son poses idénticas.
"""

from math import acos, asin, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (Z, amber, ball, base, blue, bolt, box, brass, co, cyl, gold, group, ice, ink, line, lit, mint, move,
                   rims, ring, shade, spin, violet, zoom)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA, candado

CAMERA = (6.8, 1.15, 30, 16)
ACCIONES = dict(autoevalua=[1, 48], audita=[49, 102], modulo=[103, 150])

# ETAPAS (cada una empieza en la pose indicada y acaba en reposo)
# autoevalua  1: repasa la tabla, levanta el puntero y señala el módulo de arriba (toca en 8; visto en 9; reposo 13-14)
#            14: señala el módulo de la balda central (toca en 19; visto en 20; reposo 24-26)
#            26: señala el módulo de abajo (toca en 31; visto en 32; reposo 36-38)
#            38: baja el puntero, alza la tabla completa hacia la cámara y asiente (reposo 45-48)
# audita     49: entra andando con el maletín y la lupa en alto (llega en 61; reposo 63-65)
#            65: se inclina y deja el maletín (toca el suelo en 70; reposo 76-77)
#            77: toma impulso y pasa la lupa por la balda alta (menta en 82; reposo 86-88)
#            88: barre la balda central (menta en 90) y la de abajo (menta en 95); la lupa se asienta (reposo 99-102)
# modulo    103: el módulo central se desencaja, sale y cae al suelo (toca en 112; reposo 114-115)
#           115: el módulo ámbar salta desde el carro y entra en el hueco (golpe en 123; reposo 125-126)
#           126: se sacuden los candados vecinos; balda alta en ámbar en 127 y baja en 129 (reposo 134-136)
#           136: vuelve la persona de fuera y la lupa se queda sobre el módulo nuevo (asienta en 146; reposo 147-150)

# Coordenadas del mundo con la maqueta en el origen. Las calcula `puntos_reposo()`: si cambia la geometría, repítelo.
ANCHORS = {
    "armario": (0.1712, 0.4912, 3.02),  # la cornisa, sobre el hueco de las puertas (siempre)
    "lista": (-1.4501, -2.0776, 1.2271),  # el centro de la tabla (autoevalua, pose 13)
    "autoevalua": (-0.65, 0.3442, 2.3766),  # el primer módulo que señala, en la balda alta (poses 8-13)
    "audita": (0.2664, 0.0764, 2.6507),  # la lupa ante la balda alta (pose 87)
    "lupa": (0.6509, 0.1866, 1.0807),  # la lupa asentada ante la balda baja (pose 99)
    "modulo": (-0.1185, 0.4133, 1.6633),  # el frente del módulo nuevo, en su hueco (pose 125)
    "foco": (0.2, 0.1, 1.45),
}
# La lupa solo está ahí, y el módulo nuevo solo existe, desde estas poses.
LATE_ANCHORS = {"audita": 87, "lupa": 99, "modulo": 125}

S = 0.35  # suelo: la tapa de la peana
TURNO = 16  # la escena entera gira hacia la cámara: el armario se ve casi de frente, en tres cuartos
MARFIL = "#f0e2c4"
HOJA = "#3f9478"
BORDES = sorted(f for ab in ACCIONES.values() for f in ab)
TODAS = range(1, BORDES[-1] + 1)

# Armario, en coordenadas de la escena: centro de su base en ARM, boca hacia -y.
ARM = (0.3, 0.85, S)
ANCHO, FONDO, ALTO, PATA, CHAPA = 2.4, 0.85, 2.55, 0.12, 0.09
BOCA = -FONDO / 2
PASO_BALDA = 0.7833
FRENTE = BOCA + 0.085  # cara de los módulos, algo metida
MODULOS = ((0.4, 0.36, 0.74), (0.4, 0.7, 0.4), (0.5, 0.5, 0.5))  # anchos por balda, de abajo arriba
ALTO_MODULO = 0.54
ALTO_NUEVO = 0.68
CANDADO_X = 0.91

ESCALA = 1.2
PUNTERO = 1.42  # del hombro a la punta del puntero
CADERA, HOMBRO, BRAZO = 0.48, (0.25, 0.38), 0.4
MANGO = 1.4  # de la mano al centro de la lente
RADIO = 0.475

ADMIN = (-1.2, -0.95)
PUERTA = (-2.2, -1.55)  # por donde entra la persona de fuera
MIRADOR = (-1.05, -0.85)  # desde donde pasa la lupa
ESPERA = (-2.13, -1.45)  # donde aguarda en `modulo`
CARRO = (2.2, -1.1)
SENALADOS = ((2, 0), (1, 1), (0, 2))  # (balda, módulo) que se señalan en `autoevalua`: uno por balda
TOCA = (8, 19, 31)  # y en qué pose
TRES_CUARTOS = 35  # giro de quien trabaja: mira hacia la derecha y a la cámara


def anclas(cfg):
    """Las anclas a la escala de la maqueta (`scale` multiplica los puntos, como en `puntos.py`)."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# ---------------------------------------------------------------- geometría

def mas(a, b, k=1.0):
    return tuple(x + y * k for x, y in zip(a, b))


def punto(a, b):
    return sum(x * y for x, y in zip(a, b))


def unidad(a):
    n = sqrt(punto(a, a))
    return tuple(x / n for x in a)


def cruz(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def por(m, v):
    return tuple(punto(fila, v) for fila in m)


def veces(a, b):
    return tuple(tuple(punto(fila, col) for col in zip(*b)) for fila in a)


def rx(a):
    c, s = cos(deg(a)), sin(deg(a))
    return ((1, 0, 0), (0, c, -s), (0, s, c))


def ry(a):
    c, s = cos(deg(a)), sin(deg(a))
    return ((c, 0, s), (0, 1, 0), (-s, 0, c))


def rz(a):
    c, s = cos(deg(a)), sin(deg(a))
    return ((c, -s, 0), (s, c, 0), (0, 0, 1))


def euler(m):
    """Ángulos XYZ de Blender (Rz · Ry · Rx) de una matriz de giro."""
    return (atan2(m[2][1], m[2][2]), asin(max(-1, min(1, -m[2][0]))), atan2(m[1][0], m[0][0]))


def curva(puntos_, f):
    """Valor en la pose f de una curva suave por (pose, valor). Se detiene en los extremos y en las esperas, no en los
    puntos de paso, y no rebasa los valores dados: los sobrepasos se escriben."""
    if f <= puntos_[0][0]:
        return puntos_[0][1]
    if f >= puntos_[-1][0]:
        return puntos_[-1][1]
    i = next(k for k in range(len(puntos_) - 1) if f <= puntos_[k + 1][0])
    if f == puntos_[i + 1][0]:
        return puntos_[i + 1][1]
    suelto = not isinstance(puntos_[0][1], tuple)
    ps = [(p, (v,) if suelto else v) for p, v in puntos_]

    def pendiente(k, c):
        if k in (0, len(ps) - 1):
            return 0
        (f0, a), (f1, b), (f2, d) = ps[k - 1:k + 2]
        m0, m1 = (b[c] - a[c]) / (f1 - f0), (d[c] - b[c]) / (f2 - f1)
        return 2 * m0 * m1 / (m0 + m1) if m0 * m1 > 0 else 0

    (f0, a), (f1, b) = ps[i], ps[i + 1]
    n, t = f1 - f0, (f - f0) / (f1 - f0)
    h = (2 * t**3 - 3 * t * t + 1, (t**3 - 2 * t * t + t) * n, 3 * t * t - 2 * t**3, (t**3 - t * t) * n)
    v = tuple(a[c] * h[0] + pendiente(i, c) * h[1] + b[c] * h[2] + pendiente(i + 1, c) * h[3] for c in range(len(a)))
    return v[0] if suelto else v


class Claves:
    """Claves por objeto y canal, calculadas pose a pose. Al escribirlas se quitan las de en medio de cada espera y
    quedan siempre la primera y la última pose de cada acción."""

    def __init__(self):
        self.d = {}

    def __call__(self, ob, campo, f, v):
        self.d.setdefault((ob, campo), {})[f] = tuple(round(c, 5) for c in v) if isinstance(v, tuple) else round(v, 5)

    def todas(self, ob, campo, valor):
        for f in TODAS:
            self(ob, campo, f, valor(f))

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        for (ob, campo), d in self.d.items():
            quedan = [(f, v) for f, v in sorted(d.items()) if f in BORDES or not d.get(f - 1) == v == d.get(f + 1)]
            hacer[campo](ob, *quedan)


def visible(clave, ob, *tramos, salto=False):
    """El objeto solo se ve en los tramos (primera pose, última). Con `salto` aparece grande y se asienta."""
    def escala(f):
        for a, b in tramos:
            if a <= f <= b:
                return (1.45, 1.6, 1.2, 1)[min(f - a, 3)] if salto else 1
        return HIDE
    clave.todas(ob, "scale", escala)


def balda(k):
    """Cota del suelo de la balda k (0 abajo, 2 arriba), en el armario."""
    return PATA + 0.1 + PASO_BALDA * k


def centro_x(k, i):
    """Centro del módulo i de la balda k, en el armario."""
    anchos = MODULOS[k]
    return -1.08 + sum(anchos[:i]) + 0.03 * i + anchos[i] / 2


def en_escena(p):
    """Del armario a la escena."""
    return mas(p, ARM)


def rumbo(a, b):
    """Giro en z para que una persona (que mira hacia -y) camine de a hacia b, en grados."""
    return degrees(atan2(b[0] - a[0], -(b[1] - a[1])))


def hacia_camara(angulo):
    """Dirección hacia la cámara desde la escena."""
    a, e = deg(angulo - TURNO), deg(CAMERA[3])
    return (sin(a) * cos(e), -cos(a) * cos(e), sin(e))


def ante(x, z):
    """Centro de la lente para que, desde la cámara de la maqueta, se vea a través de ella el punto (x, z) del frente
    de los módulos. La lupa pasa siempre por el mismo plano, por delante de los candados."""
    c = hacia_camara(CAMERA[2])
    t = (ARM[1] + FRENTE) / -c[1]
    return (x + c[0] * t, 0.0, z + c[2] * t)


# ---------------------------------------------------------------- personas

class Persona:
    """Persona articulada: cadera, tronco, brazos rectos con pivote en el hombro y cabeza que mira a un punto."""

    def __init__(self, clave, parent, nombre, chaqueta, pelo, piel):
        self.clave = clave
        self.raiz = group(nombre, parent)
        self.cuerpo = group("Cuerpo", self.raiz, Z, Z, ESCALA)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", self.cuerpo, (s * 0.1, 0, CADERA))
            cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
            pie = group("Pie", p, (0, 0, -0.42))
            box(pie, (0, -0.04, -0.02), (0.15, 0.25, 0.08), ink, 0.035)
            self.piernas.append((p, pie))
        t = self.tronco = group("Tronco", self.cuerpo, (0, 0, CADERA))
        cyl(t, (0, 0, 0.2), 0.215, 0.48, chaqueta, 0.08, top=0.185)
        cyl(t, (0, 0, -0.01), 0.205, 0.07, CARA, 0.02)
        box(t, (0, -0.19, 0.31), (0.12, 0.05, 0.2), ice, 0.02, (deg(-4), 0, 0))
        for s in (-1, 1):
            box(t, (s * 0.075, -0.2, 0.31), (0.04, 0.045, 0.24), chaqueta, 0.015, (deg(-4), 0, deg(s * 14)))
            b = group("Brazo", t, (s * HOMBRO[0], 0, HOMBRO[1]))
            ball(b, Z, 0.085, chaqueta)
            cyl(b, (0, 0, -0.17), 0.06, 0.34, chaqueta, 0.025, top=0.078)
            cyl(b, (0, 0, -0.335), 0.064, 0.04, ice, 0.012)
            ball(b, (0, 0, -BRAZO), 0.072, piel)
            self.brazos.append(b)
        cyl(t, (0, 0, 0.46), 0.08, 0.1, piel)
        c = self.cabeza = group("Cabeza", t, (0, 0, 0.5))
        ball(c, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(c, (0, 0.06, 0.21), (0.215, 0.175, 0.2), pelo)
        ball(c, (0, -0.19, 0.12), (0.028, 0.035, 0.03), piel)
        for s in (-1, 1):
            ball(c, (s * 0.075, -0.18, 0.16), (0.022, 0.014, 0.03), ink)
            ball(c, (s * 0.2, 0.0, 0.14), (0.03, 0.045, 0.055), piel)

    def en(self, f, sitio, giro, zancada=0.0, inclina=0.0, ladea=0.0):
        """Coloca el cuerpo en la pose f. Con las piernas abiertas la cadera baja, para no despegar los pies."""
        bote = -0.42 * ESCALA * (1 - cos(deg(zancada)))
        self.f, self.rg = f, rz(giro)
        self.rt = veces(self.rg, veces(ry(ladea), rx(inclina)))
        self.cad = (sitio[0], sitio[1], S + bote + CADERA * ESCALA)
        self.clave(self.raiz, "location", f, (sitio[0], sitio[1], S + bote))
        self.clave(self.cuerpo, "rotation_euler", f, (0.0, 0.0, deg(giro)))
        self.clave(self.tronco, "rotation_euler", f, (deg(inclina), deg(ladea), 0.0))
        for (p, pie), s in zip(self.piernas, (-1, 1)):  # el pie deshace el giro de la pierna y pisa plano
            self.clave(p, "rotation_euler", f, (deg(s * zancada), 0.0, 0.0))
            self.clave(pie, "rotation_euler", f, (deg(-s * zancada), 0.0, 0.0))

    def del_cuerpo(self, v):
        """Dirección en la escena de un vector dado desde la persona: hacia su brazo de +x, hacia su espalda, arriba."""
        return por(self.rg, v)

    def hombro(self, lado):
        return mas(self.cad, por(self.rt, (lado * HOMBRO[0], 0, HOMBRO[1])), ESCALA)

    def brazo(self, lado, d):
        """Apunta el brazo en la dirección d de la escena y devuelve dónde queda la mano."""
        d = unidad(d)
        x, y, z = por(tuple(zip(*self.rt)), d)
        plano = atan2(y, x) if x * x + y * y > 1e-8 else 0.0
        self.clave(self.brazos[(lado + 1) // 2], "rotation_euler", self.f, (0.0, -acos(max(-1, min(1, -z))), plano))
        return mas(self.hombro(lado), d, BRAZO * ESCALA)

    def cuelga(self, lado, balanceo=0.0):
        return self.brazo(lado, self.del_cuerpo((lado * 0.16, -0.1 - sin(deg(balanceo)), -1)))

    def mira(self, p, cabeceo=0.0):
        """Vuelve la cabeza hacia el punto p, hasta donde da el cuello."""
        ojos = mas(self.cad, por(self.rt, (0, 0, 0.65)), ESCALA)
        x, y, z = por(tuple(zip(*self.rt)), unidad(mas(p, ojos, -1)))
        lado = max(-68, min(68, degrees(atan2(x, -y))))
        baja = max(-24, min(26, degrees(-asin(z)))) + cabeceo
        self.clave(self.cabeza, "rotation_euler", self.f, (deg(baja), 0.0, deg(lado)))


def andando(f, f0, f1, a, b, pasos):
    """Sitio y zancada en la pose f de un paseo de a a b: de pie en los dos extremos."""
    t = max(0.0, min(1.0, (f - f0) / (f1 - f0)))
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), 27 * sin(pi * pasos * t)


# ---------------------------------------------------------------- armario

def caja(parent, pos, w, tipo):
    """Módulo claro con marco, tirador, rejilla, tornillos y piloto. El origen es el pie de su cara delantera.
    Devuelve el grupo y sus luces menta y ámbar (piloto y raya inferior)."""
    h = ALTO_MODULO
    g = group("Módulo", parent, pos)
    box(g, (0, 0.25, h / 2), (w, 0.5, h), PORCELANA, 0.03)
    box(g, (0, -0.006, h / 2), (w - 0.05, 0.02, h - 0.05), NIEBLA, 0.012)
    ancho = w - 0.24
    for i in range(4 if tipo else 3):
        box(g, (-0.07, -0.02, h - 0.1 - i * 0.052), (ancho, 0.016, 0.026), CARA, 0.006)
    if tipo == 2:  # el grande del centro: un cajón bajo la rejilla
        box(g, (0, -0.02, 0.2), (w - 0.12, 0.02, 0.14), CELESTE, 0.012)
    m, z = w * 0.28, 0.19
    line(g, [(-m, -0.01, z), (-m, -0.085, z), (m, -0.085, z), (m, -0.01, z)], 0.021, brass(gold))
    for x in (-1, 1):
        for zz in (0.05, h - 0.05):
            cyl(g, (x * (w / 2 - 0.05), -0.02, zz), 0.014, 0.012, brass(rims), 0.003, FRONT, n=12)
    px, pz = w / 2 - 0.1, h - 0.15
    cyl(g, (px, -0.02, pz), 0.062, 0.02, brass(rims), 0.005, FRONT, n=24)
    cyl(g, (px, -0.032, pz), 0.046, 0.02, PANTALLA, 0.005, FRONT, n=24)
    box(g, (0, -0.02, 0.085), (w - 0.16, 0.014, 0.03), shade, 0.006)
    luces = []
    for tono in (mint, amber):
        e = group("Piloto", g, (px, -0.036, pz))
        cyl(e, Z, 0.056, 0.026, lit(tono, 2.6), 0.008, FRONT, n=24)
        box(e, (-px, 0.008, 0.085 - pz), (w - 0.15, 0.018, 0.036), lit(tono, 1.8), 0.006)
        luces.append(e)
    return g, luces


def modulo_nuevo(parent):
    """El módulo que llega: ámbar, más alto, con un tambor redondo al frente, asas laterales y aletas arriba."""
    g = group("Módulo nuevo", parent)
    h = ALTO_NUEVO
    box(g, (0, 0.25, h / 2 - 0.03), (0.69, 0.5, h - 0.06), amber, 0.09)
    for i in range(5):
        box(g, (-0.2 + i * 0.1, 0.25, h - 0.045), (0.045, 0.4, 0.09), brass(gold), 0.012)
    cyl(g, (0, -0.03, 0.31), 0.225, 0.09, CARA, 0.03, FRONT, n=48)
    ring(g, (0, -0.075, 0.31), 0.2, 0.02, brass(gold), rot=FRONT)
    cyl(g, (0, -0.08, 0.31), 0.085, 0.04, lit(amber, 2.2), 0.015, FRONT, n=32)
    for i in range(6):
        a = i * pi / 3 + pi / 6
        box(g, (0.14 * cos(a), -0.078, 0.31 + 0.14 * sin(a)), (0.05, 0.014, 0.02), ice, 0.004, (0, -a, 0))
    for s in (-1, 1):
        x = s * 0.28
        line(g, [(x, 0, 0.18), (x, -0.09, 0.18), (x, -0.09, 0.44), (x, 0, 0.44)], 0.021, CARA)
        for z in (0.07, 0.56):
            cyl(g, (x, -0.006, z), 0.018, 0.014, brass(rims), 0.004, FRONT, n=12)
    return g


def puerta(parent, lado):
    """Puerta abierta, vista por dentro: marco, panel hundido, falleba, rejilla y, en la derecha, una funda con su
    hoja. `lado` es -1 para la izquierda. Gira en su bisagra."""
    g = group("Puerta", parent, (lado * ANCHO / 2, BOCA, PATA))
    m, w = -lado, 1.17
    cx, h = m * w / 2, ALTO
    box(g, (cx, 0, h / 2), (w, 0.07, h), MARFIL, 0.025)
    box(g, (cx, 0.036, h / 2), (w - 0.18, 0.014, h - 0.18), NIEBLA, 0.006)
    for z in (h / 3, 2 * h / 3):
        box(g, (cx, 0.048, z), (w - 0.18, 0.03, 0.07), MARFIL, 0.012)
    for i in range(6):
        box(g, (cx, 0.046, h - 0.27 - i * 0.075), (0.6, 0.014, 0.035), CARA, 0.008)
    fx = m * (w - 0.15)
    cyl(g, (fx, 0.085, h / 2), 0.02, h - 0.3, brass(gold), 0.006, n=16)
    for z in (0.3, h / 2, h - 0.3):
        box(g, (fx, 0.07, z), (0.09, 0.06, 0.1), brass(rims), 0.012)
    box(g, (fx - m * 0.07, 0.12, h / 2), (0.24, 0.04, 0.06), brass(gold), 0.015)
    for z in (0.3, h / 2, h - 0.3):
        cyl(g, (0, 0.0, z), 0.05, 0.22, brass(rims), 0.012, n=20)
    if lado > 0:
        box(g, (cx, 0.055, 1.27), (0.62, 0.03, 0.56), CELESTE, 0.02)
        box(g, (cx, 0.075, 1.33), (0.5, 0.012, 0.56), ice, 0.005)
        for i in range(4):
            corto = i % 2
            box(g, (cx + 0.04 * corto, 0.084, 1.52 - i * 0.085), (0.36 - 0.08 * corto, 0.008, 0.026), CELESTE, 0.003)
        box(g, (cx, 0.09, 1.1), (0.62, 0.02, 0.2), CELESTE, 0.012)
    else:
        for i in range(3):  # ganchos con latiguillos de repuesto
            x = cx + (i - 1) * 0.24
            cyl(g, (x, 0.08, 1.5), 0.02, 0.1, brass(gold), 0.005, FRONT, n=12)
            ring(g, (x, 0.09, 1.36), 0.1, 0.022, (CELESTE, violet, co)[i], rot=FRONT)
    for z in (0.34, 0.6):
        box(g, (cx, 0.048, z), (0.66, 0.012, 0.03), rims, 0.004)
    return g


def armario(parent):
    """El armario de nóminas: cuerpo, tres baldas con sus barras de luz, módulos, cables, candados y puertas."""
    g = group("Armario", parent, ARM)
    medio = PATA + ALTO / 2
    for x in (-1.05, 1.05):
        for y in (-0.3, 0.3):
            cyl(g, (x, y, 0.06), 0.075, 0.12, CARA, 0.02, n=24)
    box(g, (0, FONDO / 2 - 0.04, medio), (ANCHO, 0.08, ALTO), MARFIL, 0.03)
    box(g, (0, FONDO / 2 - 0.09, medio), (ANCHO - 0.16, 0.02, ALTO - 0.16), CARA, 0.006)
    for x in (-1, 1):
        box(g, (x * (ANCHO - CHAPA) / 2, 0, medio), (CHAPA, FONDO, ALTO), MARFIL, 0.03)
    box(g, (0, 0, PATA + 0.05), (ANCHO, FONDO, 0.1), MARFIL, 0.03)
    box(g, (0, 0, PATA + ALTO - 0.04), (ANCHO, FONDO, 0.08), MARFIL, 0.03)
    for k in (1, 2):
        box(g, (0, 0.02, balda(k) - 0.025), (ANCHO - 0.16, FONDO - 0.06, 0.05), MARFIL, 0.012)
    # Cornisa, rejilla del techo y copete con el emblema: una hoja de nómina y sus monedas.
    alto = PATA + ALTO
    box(g, (0, 0, alto + 0.045), (ANCHO + 0.16, FONDO + 0.12, 0.09), MARFIL, 0.035)
    box(g, (0, BOCA - 0.065, alto + 0.045), (ANCHO + 0.06, 0.016, 0.03), mint, 0.006)
    for i in range(7):
        box(g, (-0.9 + i * 0.3, 0.2, alto + 0.1), (0.16, 0.34, 0.03), CARA, 0.01)
    c = group("Copete", g, (0, BOCA + 0.06, alto + 0.09))
    box(c, (0, 0, 0.16), (1.05, 0.12, 0.32), CELESTE, 0.05)
    box(c, (0, -0.062, 0.16), (0.95, 0.014, 0.24), CARA, 0.02)
    box(c, (-0.2, -0.074, 0.16), (0.34, 0.014, 0.19), ice, 0.008)
    for i, (x, w) in enumerate(((-0.2, 0.24), (-0.2, 0.24), (-0.23, 0.18))):
        box(c, (x, -0.084, 0.215 - i * 0.052), (w, 0.008, 0.02), CELESTE, 0.003)
    for i in range(3):
        cyl(c, (0.13 + i * 0.105, -0.078 - i * 0.012, 0.16), 0.08, 0.02, brass(gold), 0.006, FRONT, n=32)
    ring(c, (0.34, -0.115, 0.16), 0.055, 0.007, ice, rot=FRONT)
    for x in (-1.151, 1.151):
        for k in range(4):
            cyl(g, (x, BOCA - 0.003, PATA + 0.2 + k * 0.72), 0.02, 0.014, brass(rims), 0.004, FRONT, n=12)

    modulos, barras, candados = {}, [], []
    for k in range(3):
        z = balda(k)
        box(g, (0, BOCA - 0.004, z - 0.03), (ANCHO - 0.16, 0.03, 0.085), shade, 0.01)
        luces = []
        for tono in (mint, amber):
            e = group("Balda encendida", g, (0, 0, z))
            box(e, (0, BOCA - 0.018, -0.03), (ANCHO - 0.18, 0.03, 0.08), lit(tono, 2.0), 0.01)
            fondo = (ANCHO - 0.2, 0.012, PASO_BALDA - 0.1)
            box(e, (0, FONDO / 2 - 0.105, PASO_BALDA / 2), fondo, lit(tono, 0.9), 0.004)
            luces.append(e)
        barras.append(luces)
        for i, w in enumerate(MODULOS[k]):
            pos = (centro_x(k, i), FRENTE, z)
            dentro = (k, i) != (1, 1)  # el grande del centro sale: va suelto en la escena
            modulos[k, i] = caja(g if dentro else parent, pos if dentro else en_escena(pos), w, 1 if dentro else 2)
        # Candado colgado de su armella, por delante del marco.
        box(g, (CANDADO_X, BOCA - 0.03, z + 0.6), (0.2, 0.05, 0.13), brass(rims), 0.015)
        cyl(g, (CANDADO_X, BOCA - 0.09, z + 0.6), 0.024, 0.14, brass(gold), 0.006, FRONT, n=16)
        pivote = group("Candado colgado", g, (CANDADO_X, BOCA - 0.1, z + 0.6))
        candado(pivote, (0, 0, -0.385), 0, 0.36, CELESTE, gold)
        candados.append(pivote)
    # Cables peinados: cinco verticales con sus peines y una derivación por cable en cada balda.
    tonos = (CELESTE, violet, ice, co, blue)
    for j, tono in enumerate(tonos):
        x = 0.54 + j * 0.042
        line(g, [(x, -0.22, balda(0) + 0.01), (x, -0.22, alto - 0.1)], 0.016, tono)
    for k in range(3):
        for dz in (0.12, 0.6):
            box(g, (0.624, -0.235, balda(k) + dz), (0.25, 0.06, 0.045), PORCELANA, 0.012)
        for j in range(3):
            x, z = 0.54 + j * 0.042, balda(k) + 0.24 + j * 0.1
            line(g, [(x, -0.24, z + 0.07), (x - 0.01, -0.27, z + 0.01), (0.44, -0.27, z)], 0.014, tonos[j], soft=True)
    puertas = [puerta(g, -1), puerta(g, 1)]
    return g, modulos, barras, candados, puertas


# ---------------------------------------------------------------- utensilios y contexto

def tabla(parent):
    """Tabla de comprobación grande, de cara a la cámara: pinza, tres filas con casilla y sus vistos apagados.
    El origen es su borde derecho, por donde la sujeta la mano."""
    g = group("Tabla", parent)
    t = group("Hoja", g, (-0.4, 0, 0.1))
    box(t, Z, (0.88, 0.05, 1.12), CARA, 0.035)
    box(t, (0, -0.03, -0.03), (0.78, 0.016, 0.98), ice, 0.008)
    box(t, (0, -0.045, 0.52), (0.34, 0.05, 0.11), brass(gold), 0.02)
    cyl(t, (0, -0.06, 0.585), 0.05, 0.05, brass(gold), 0.012, FRONT, n=24)
    box(t, (-0.02, -0.04, 0.37), (0.6, 0.012, 0.075), CELESTE, 0.008)
    vistos = []
    for i in range(3):
        z = 0.17 - i * 0.28
        box(t, (-0.24, -0.04, z), (0.23, 0.014, 0.23), CARA, 0.02)
        box(t, (-0.24, -0.049, z), (0.18, 0.012, 0.18), PORCELANA, 0.012)
        box(t, (0.13, -0.04, z + 0.05), (0.4, 0.01, 0.045), rims, 0.006)
        box(t, (0.07, -0.04, z - 0.045), (0.28, 0.01, 0.035), NIEBLA, 0.006)
        v = group("Visto", t, (-0.24, -0.075, z))
        line(v, [(-0.1, 0, 0.01), (-0.025, 0, -0.075), (0.14, 0, 0.12)], 0.034, lit("#17b795", 0.9))
        ball(v, (-0.025, 0, -0.075), 0.034, lit("#17b795", 0.9))
        vistos.append(v)
    return g, vistos


def lupa(parent):
    """Lupa gigante con el origen en el puño: el mango sube por +z y la lente mira hacia -y. Sin cristal, para que se
    vea lo que hay detrás. Devuelve sus aros de luz menta y ámbar."""
    g = group("Lupa", parent)
    fin = MANGO - RADIO
    cyl(g, (0, 0, 0.12), 0.055, 0.62, violet, 0.03, n=32, top=0.048)
    ball(g, (0, 0, -0.2), 0.065, brass(gold))
    for z in (-0.06, 0.06, 0.18, 0.3):
        cyl(g, (0, 0, z), 0.06, 0.025, CARA, 0.008, n=32)
    cyl(g, (0, 0, 0.45), 0.062, 0.07, brass(gold), 0.015, n=32)
    cyl(g, (0, 0, (0.45 + fin) / 2), 0.034, fin - 0.42, brass(rims), 0.008, n=24)
    cyl(g, (0, 0, fin - 0.05), 0.06, 0.1, brass(gold), 0.02, n=32)
    ring(g, (0, 0, MANGO), RADIO, 0.05, CARA, rot=FRONT)
    ring(g, (0, -0.035, MANGO), RADIO - 0.045, 0.02, brass(gold), rot=FRONT)
    for a0, a1 in ((1.9, 2.7), (2.95, 3.15)):  # dos reflejos que sugieren el cristal
        ring(g, (0, 0, MANGO), 0.35, 0.014, lit(ice, 0.8), a0=a0, a1=a1, rot=FRONT)
    halos = []
    for tono in (mint, amber):
        h = group("Aro encendido", g, (0, -0.045, MANGO))
        ring(h, Z, RADIO - 0.04, 0.026, lit(tono, 2.2), rot=FRONT)
        halos.append(h)
    return g, halos


def maletin(parent):
    """Maletín con asa, cierres y cantoneras. El origen es el asa, por donde lo lleva la mano."""
    g = group("Maletín", parent)
    ring(g, (0, 0, -0.07), 0.09, 0.022, CARA, a0=0, a1=pi, rot=FRONT)
    box(g, (0, 0, -0.24), (0.52, 0.17, 0.34), "#7a4b33", 0.05)
    box(g, (0, 0, -0.19), (0.532, 0.182, 0.025), gold, 0.006)
    for x in (-0.17, 0.17):
        box(g, (x, -0.092, -0.19), (0.09, 0.02, 0.085), brass(gold), 0.01)
    for x in (-0.235, 0.235):
        for z in (-0.1, -0.38):
            box(g, (x, 0, z), (0.07, 0.185, 0.07), brass(gold), 0.02)
    return g


def carro(parent):
    """Carro de herramientas con dos bandejas, cajones, ruedas y asidero. La caja de encima se aparta en `modulo`."""
    g = group("Carro", parent, (CARRO[0], CARRO[1], S))
    for x in (-0.31, 0.31):
        for y in (-0.19, 0.19):
            cyl(g, (x, y, 0.06), 0.06, 0.045, ink, 0.012, (0, pi / 2, 0), n=24)
            cyl(g, (x, y, 0.06), 0.025, 0.055, brass(rims), 0.006, (0, pi / 2, 0), n=16)
            cyl(g, (x, y, 0.36), 0.022, 0.52, brass(rims), 0.006, n=16)
    box(g, (0, 0, 0.16), (0.76, 0.5, 0.06), CELESTE, 0.02)
    box(g, (0, 0, 0.45), (0.72, 0.44, 0.24), PORCELANA, 0.03)
    for z in (0.39, 0.51):
        box(g, (0, -0.225, z), (0.64, 0.02, 0.095), NIEBLA, 0.012)
        box(g, (0, -0.245, z), (0.26, 0.025, 0.026), brass(gold), 0.008)
    box(g, (0, 0, 0.59), (0.78, 0.52, 0.06), CELESTE, 0.02)
    line(g, [(0.38, -0.2, 0.58), (0.47, -0.2, 0.74), (0.47, 0.2, 0.74), (0.38, 0.2, 0.58)], 0.02, brass(rims))
    cyl(g, (-0.18, 0, 0.26), 0.075, 0.15, violet, 0.015, n=24)
    ring(g, (0.16, 0, 0.215), 0.1, 0.028, co)
    h = group("Caja de herramientas", g, (0, 0, 0.62))
    box(h, (0, 0, 0.11), (0.52, 0.28, 0.2), blue, 0.03)
    box(h, (0, 0, 0.225), (0.54, 0.3, 0.05), CELESTE, 0.02)
    for x in (-0.15, 0.15):
        box(h, (x, -0.15, 0.2), (0.06, 0.02, 0.07), brass(gold), 0.008)
        cyl(h, (x, 0, 0.29), 0.016, 0.1, brass(rims), 0.004, n=12)
    cyl(h, (0, 0, 0.34), 0.026, 0.36, CARA, 0.008, (0, pi / 2, 0), n=16)
    return g, h


def planta(parent):
    """Planta alta en su maceta, al fondo a la izquierda."""
    g = group("Planta", parent, (-2.35, 0.45, S))
    cyl(g, (0, 0, 0.18), 0.17, 0.36, PORCELANA, 0.03, top=0.23, n=40)
    cyl(g, (0, 0, 0.35), 0.245, 0.05, CELESTE, 0.015, n=40)
    cyl(g, (0, 0, 0.375), 0.2, 0.02, ink, 0.005, n=32)
    mata = group("Mata", g, (0, 0, 0.37))
    hojas = ((0, 0, 1.15, 8), (40, 34, 0.95, 30), (110, 28, 1.05, 26), (165, 38, 0.85, 34), (215, 32, 1.0, 30),
             (285, 36, 0.9, 32), (330, 22, 1.1, 20), (75, 52, 0.62, 50), (195, 54, 0.6, 52), (310, 52, 0.62, 50))
    for giro, abre, largo, cae in hojas:
        r = group("Rama", mata, Z, (0, deg(abre * 0.45), deg(giro)))
        cyl(r, (0, 0, largo * 0.4), 0.014, largo * 0.8, HOJA, 0.003, n=10)
        h = group("Hoja", r, (0, 0, largo * 0.78), (0, deg(cae * 0.6), 0))
        ball(h, (0, 0, 0.17), (0.035, 0.115, 0.22), HOJA if giro % 2 else "#57ab8b")
    return mata


# ---------------------------------------------------------------- movimiento

def brazo_y_mango(s, c, guia):
    """Con el hombro en s y la lente en c, coloca la mano: brazo y mango forman un codo hacia `guia`. Si la lente queda
    lejos, se acerca. Devuelve la dirección del brazo, la mano y la dirección del mango."""
    a = BRAZO * ESCALA
    v = mas(c, s, -1)
    largo = sqrt(punto(v, v))
    w = unidad(v)
    largo = max(MANGO - a + 0.01, min(MANGO + a - 0.01, largo))
    c = mas(s, w, largo)
    p = unidad(mas(guia, w, -punto(guia, w)))
    x = (largo**2 + a * a - MANGO**2) / (2 * largo)
    mano = mas(mas(s, w, x), p, sqrt(max(0, a * a - x * x)))
    return unidad(mas(mano, s, -1)), mano, unidad(mas(c, mano, -1))


def anima_autoevalua(clave, quien, tab, vistos, modulos, angulo):
    a, b = ACCIONES["autoevalua"]
    frentes = [en_escena((centro_x(k, i), FRENTE, balda(k) + 0.24)) for k, i in SENALADOS]

    def apunta(p, inclina, vence):
        """Dirección del brazo para que la punta, vista desde la cámara de la maqueta, caiga sobre el punto p."""
        quien.en(a, ADMIN, TRES_CUARTOS, 0, inclina, vence)
        c, v = hacia_camara(CAMERA[2]), mas(p, quien.hombro(1), -1)
        m = punto(v, c)
        t = -m - sqrt(max(0, m * m - punto(v, v) + PUNTERO**2))
        return unidad(mas(v, c, max(0, t)))

    d1, d2, d3 = (apunta(p, *gesto) for p, gesto in zip(frentes, ((2, 3), (4, 5), (8, 5))))
    bajo, alto = unidad((0.5, -0.8, -0.5)), unidad((0.1, -0.75, 0.75))

    def pasa(d, desde, k=0.16):  # sobrepaso: un poco más allá, en el sentido del gesto
        return unidad(mas(d, mas(d, desde, -1), k))

    puntero = [(1, bajo), (2, bajo), (5, alto), (8, pasa(d1, alto)), (10, d1), (14, d1),
               (16, mas(d1, (-0.15, -0.5, 0.1))), (19, pasa(d2, d1)), (21, d2), (26, d2),
               (28, mas(d2, (0.15, -0.4, 0.45))), (31, pasa(d3, d2)), (33, d3), (38, d3),
               (40, mas(d3, (0.0, -0.5, 0.3))), (43, mas(bajo, (0, 0, -0.08))), (45, bajo)]
    # Altura de la mano que sostiene la tabla: se alza al preparar, se hunde con cada visto y se muestra al final.
    sube = [(1, 0.0), (2, 0.0), (5, 0.16), (8, 0.14), (10, -0.1), (12, 0.0), (14, 0.0), (17, 0.1), (19, 0.1),
            (21, -0.1), (23, 0.0), (26, 0.0), (29, 0.1), (31, 0.1), (33, -0.1), (35, 0.0), (38, 0.0), (40, -0.1),
            (43, 0.5), (45, 0.42)]
    ladea = [(1, 0), (2, 0), (5, -5), (8, 3), (10, 6), (12, 0), (14, 0), (19, 2), (21, 6), (23, 0), (26, 0), (31, 2),
             (33, 6), (35, 0), (38, 0), (40, 6), (43, -5), (45, 0)]
    inclina = [(1, 4), (2, 4), (5, -5), (8, 5), (10, 2), (14, 2), (16, -4), (19, 7), (21, 4), (26, 4), (28, -3),
               (31, 10), (33, 8), (38, 8), (41, -5), (44, 0)]
    vence = [(1, 0), (5, -4), (8, 3), (14, 3), (19, 5), (40, 5), (44, 0)]
    papel, camara = (-2.1, -1.6, 1.1), mas((ADMIN[0], ADMIN[1], 1.9), hacia_camara(angulo), 6)
    mirada = [(1, papel), (3, papel), (6, frentes[0]), (9, frentes[0]), (12, papel), (14, papel), (17, frentes[1]),
              (20, frentes[1]), (23, papel), (26, papel), (29, frentes[2]), (32, frentes[2]), (35, papel), (39, papel),
              (42, camara)]
    asiente = [(1, 0), (42, 0), (43, 16), (45, 0)]
    for f in TODAS:
        g = min(b, f)  # fuera de su acción espera, escondida, en la última pose
        quien.en(f, ADMIN, TRES_CUARTOS, 0, curva(inclina, g), curva(vence, g))
        quien.brazo(1, curva(puntero, g))
        mano = quien.brazo(-1, (-0.3, -0.62, -0.5 + curva(sube, g)))
        clave(tab, "location", f, mas(mano, hacia_camara(angulo), 0.05))
        clave(tab, "rotation_euler", f, (deg(-10), deg(curva(ladea, g)), deg(angulo - TURNO)))
        quien.mira(curva(mirada, g), curva(asiente, g))
    for v, t in zip(vistos, TOCA):
        visible(clave, v, (t + 1, b), salto=True)
    for (k, i), t in zip(SENALADOS, TOCA):  # el módulo señalado asoma y vuelve a su sitio
        if (k, i) != (1, 1):  # el grande del centro lo mueve `anima_modulos`
            sitio = (centro_x(k, i), FRENTE, balda(k))
            clave.todas(modulos[k, i][0], "location", lambda f, p=sitio, t=t: mas(p, asoma(f, t)))


def asoma(f, t):
    """Cuánto sale un módulo señalado en la pose t."""
    return (0.0, -curva([(t, 0.0), (t + 1, 0.13), (t + 2, 0.11), (t + 4, -0.03), (t + 5, 0.0)], f), 0.0)


def anima_fuera(clave, quien, lup, male, angulo):
    """La persona de fuera en `audita` y `modulo`, con su lupa y su maletín."""
    a0, a1 = ACCIONES["audita"]
    m0, _ = ACCIONES["modulo"]
    camara = hacia_camara(angulo)
    entra, vuelve = rumbo(PUERTA, MIRADOR), rumbo(ESPERA, MIRADOR)
    asa = S + 0.415  # cota del asa con el maletín en el suelo
    # Cuánto hay que inclinarse para que el brazo, a plomo, deje el maletín en el suelo.
    de_pie = S + ESCALA * (CADERA + HOMBRO[1] - BRAZO)
    agacha = degrees(acos(1 - (de_pie - asa) / (HOMBRO[1] * ESCALA)))

    giro_a = [(a0, entra), (60, entra), (63, TRES_CUARTOS)]
    inclina_a = [(a0, 0), (50, -4), (53, 7), (60, 5), (63, 0), (65, 0), (67, -5), (70, agacha), (71, agacha), (74, -4),
                 (76, 0), (77, 0), (79, -9), (84, 9), (86, 6), (88, 6), (91, 8), (96, 13), (98, 10), (99, 10)]
    ladea_a = [(a0, 0), (77, 0), (79, -7), (84, 6), (86, 4), (88, 4), (91, 8), (93, 0), (97, 7), (99, 5)]
    # La lente: de la balda alta a la baja en una ese, con sobrepaso al final de cada pasada.
    camino_a = [(79, (-0.8, -0.45, 2.7)), (81, (-0.36, -0.1, 2.7)), (84, ante(0.22, 2.48)), (86, ante(0.15, 2.5)),
                (88, ante(0.15, 2.5)), (90, ante(0.62, 1.8)), (92, ante(0.0, 1.7)), (93, ante(-0.1, 1.35)),
                (94, ante(0.06, 0.98)), (97, ante(0.68, 0.9)), (99, ante(0.55, 0.93))]
    mezcla_a = [(a0, 0.0), (77, 0.0), (80, 1.0)]
    aparte = TRES_CUARTOS + 25
    giro_m = [(m0, aparte), (136, aparte), (138, vuelve), (143, vuelve), (146, TRES_CUARTOS)]
    inclina_m = [(m0, 0), (104, 0), (107, 6), (112, 8), (114, 0), (115, 0), (118, -3), (122, 0), (123, -10), (125, 0),
                 (126, 0), (128, -7), (131, 2), (133, 0), (136, 0), (138, 7), (143, 5), (145, 8), (147, 6)]
    camino_m = [(140, (-0.75, -0.55, 2.35)), (144, ante(0.12, 1.66)), (146, ante(0.0, 1.74))]
    mezcla_m = [(m0, 0.0), (138, 0.0), (142, 1.0)]
    medio, alta, baja = (en_escena(p) for p in ((-0.3, FRENTE, 1.4), (0.5, BOCA, 2.5), (0.5, BOCA, 0.9)))
    caido = (0.75, -1.4, 0.6)
    mirada_m = [(m0, medio), (107, medio), (112, caido), (115, caido), (117, (2.2, -1.2, 1.2)), (120, (0.9, -0.9, 2.1)),
                (123, medio), (126, medio), (128, alta), (131, baja), (134, medio)]
    brazo_a = [(70, 0), (73, 20), (76, 0), (77, 0), (79, 25), (84, -25), (86, -18)]
    tumba = [(a0, 0), (52, 5), (55, -5), (58, 4), (61, -2), (63, 0), (70, 0), (71, 4), (73, -2), (74, 0)]
    for f in TODAS:
        g = max(a0, f)
        audita = g <= a1
        if audita:
            sitio, zancada = andando(g, 50, 61, PUERTA, MIRADOR, 3)
            quien.en(f, sitio, curva(giro_a, g), zancada, curva(inclina_a, g), curva(ladea_a, g))
            camino, mezcla = camino_a, curva(mezcla_a, g)
        else:
            sitio, zancada = andando(g, 137, 144, ESPERA, MIRADOR, 3)
            quien.en(f, sitio, curva(giro_m, g), zancada, curva(inclina_m, g))
            camino, mezcla = camino_m, curva(mezcla_m, g)
        # La lupa en alto, por delante, para no rozar la puerta; luego sigue su camino ante las baldas.
        s = quien.hombro(1)
        al_hombro = mas(s, quien.del_cuerpo((0.05, -0.55, 1.15)))
        lente = mas(al_hombro, mas(curva(camino, g), al_hombro, -1), mezcla)
        d, mano, u = brazo_y_mango(s, lente, quien.del_cuerpo((0.25, -0.6, -0.8)))
        quien.brazo(1, d)
        n = unidad(mas(camara, u, -punto(camara, u)))  # la lente mira a la cámara todo lo que deja el mango
        y = tuple(-c for c in n)
        clave(lup, "location", f, mano)
        clave(lup, "rotation_euler", f, euler(tuple(zip(cruz(y, u), y, u))))
        # El otro brazo lleva el maletín hasta el suelo; luego acompaña.
        if g <= 70:
            posado = quien.brazo(-1, (0, 0, -1))
        else:
            quien.cuelga(-1, curva(brazo_a, g) if audita else zancada)
        clave(male, "location", f, posado)
        gira_caja = curva([(a0, entra - 90), (60, entra - 90), (63, angulo - TURNO)], g)
        clave(male, "rotation_euler", f, (deg(curva(tumba, g)), 0.0, deg(gira_caja)))
        if audita:
            frente = mas(mas(s, quien.del_cuerpo((0, -2, 0))), (0, 0, 0.3))
            al_suelo = curva([(65, 0.0), (67, 1.0), (72, 1.0), (75, 0.0)], g)
            mirada = mas(frente, mas(mas(posado, (0, 0, -0.2)), frente, -1), al_suelo)
            a_la_lupa = curva([(77, 0.0), (80, 1.0)], g)
        else:
            mirada, a_la_lupa = curva(mirada_m, g), curva([(138, 0.0), (142, 1.0)], g)
        quien.mira(mas(mirada, mas(lente, mirada, -1), a_la_lupa))


def anima_modulos(clave, viejo, nuevo, arm, candados, puertas, carr, mata):
    """El relevo del módulo central y todo lo que se mueve con él."""
    m0, m1 = ACCIONES["modulo"]
    x, y, z = hueco = en_escena((centro_x(1, 1), FRENTE, balda(1)))
    ido = (0.78, -1.5, S)
    sale = [(m0, hueco), (104, hueco), (105, (x, y + 0.06, z)), (109, (x, -0.36, z + 0.04)),
            (110, (x + 0.24, -0.75, z - 0.1)), (112, ido), (113, mas(ido, (0.03, -0.02, 0.1))),
            (114, mas(ido, (0.04, -0.02, 0)))]
    vuelca = [(m0, Z), (106, Z), (109, (6.0, 0.0, 0.0)), (110, (12.0, 4.0, 4.0)), (112, (0.0, 0.0, 12.0)),
              (113, (-3.0, -3.0, 15.0)), (114, (0.0, 0.0, 16.0))]
    clave.todas(viejo, "location", lambda f: mas(curva(sale, f), asoma(f, TOCA[SENALADOS.index((1, 1))])))
    clave.todas(viejo, "rotation_euler", lambda f: tuple(deg(c) for c in curva(vuelca, f)))
    # El nuevo se apoya en el carro, se encoge y salta; entra por el hueco, pasa un poco y se asienta.
    espera = (CARRO[0], CARRO[1] - 0.25, S + 0.62)
    entra = [(115, espera), (117, mas(espera, (-0.12, 0, 0))), (119, (1.25, -1.15, 2.1)), (121, (x, -0.72, z + 0.03)),
             (123, (x, y + 0.06, z)), (124, (x, y - 0.03, z)), (125, hueco)]
    gira = [(115, 0.0), (117, -5.0), (119, 24.0), (121, 0.0)]
    clave.todas(nuevo, "location", lambda f: mas(curva(entra, f), ARM, -1))
    clave.todas(nuevo, "rotation_euler", lambda f: (0.0, deg(curva(gira, f)), 0.0))
    visible(clave, nuevo, (m0, m1))
    rueda = [(115, Z), (117, (-0.12, 0.0, 0.0)), (119, (0.11, 0.0, 0.0)), (122, (-0.03, 0.0, 0.0)), (124, Z)]
    clave.todas(carr, "location", lambda f: mas((CARRO[0], CARRO[1], S), curva(rueda, f)))
    # El golpe: el armario cabecea, las puertas baten y la planta se mece; otra vez, con los candados.
    golpe = [(122, 0.0), (123, -1.6), (124, 0.8), (125, 0.0)]
    clave.todas(arm, "rotation_euler", lambda f: (deg(curva(golpe, f)), 0.0, 0.0))
    bate = [(122, 0.0), (123, 8.0), (124, -3.0), (125, 0.0), (126, 0.0), (128, 6.0), (131, -3.0), (133, 0.0)]
    for p, abierta, lado in zip(puertas, (-135, 150), (-1, 1)):
        clave.todas(p, "rotation_euler", lambda f, a=abierta, s=lado: (0.0, 0.0, deg(a + s * curva(bate, f))))
    mece = [(122, 0.0), (123, -5.0), (125, 0.0), (126, 0.0), (128, -6.0), (131, 4.0), (134, 0.0)]
    clave.todas(mata, "rotation_euler", lambda f: (0.0, deg(curva(mece, f)), 0.0))
    # Los candados vecinos se sacuden, el de arriba antes que el de abajo.
    for k, f0 in ((2, 127), (0, 128)):
        sacude = [(126, 0.0), (f0, 27.0), (f0 + 2, -25.0), (f0 + 4, 16.0), (f0 + 5, -6.0), (134, 0.0)]
        clave.todas(candados[k], "rotation_euler", lambda f, c=sacude: (0.0, deg(curva(c, f)), 0.0))


def build(parent, cfg):
    clave = Claves()
    angulo = cfg.get("angle", CAMERA[2])
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(TURNO)))
    for x, y in ((-0.2, -2.7), (1.6, -2.1)):
        bolt(escena, x, y, S + 0.002, 0.045)
    arm, modulos, barras, candados, puertas = armario(escena)
    nuevo = modulo_nuevo(arm)
    carr, herramientas = carro(escena)
    mata = planta(escena)

    admin = Persona(clave, escena, "Administra el sistema", co, "#332435", "#be7556")
    punta = admin.brazos[1]  # el puntero prolonga el brazo
    cyl(punta, (0, 0, -0.43), 0.034, 0.2, CARA, 0.012, n=20)
    fin = PUNTERO / ESCALA
    cyl(punta, (0, 0, -(0.5 + fin) / 2), 0.02, fin - 0.5, ice, 0.006, n=16)
    ball(punta, (0, 0, -fin), 0.05, lit(co, 1.8))
    box(admin.tronco, (0.09, -0.212, 0.16), (0.09, 0.015, 0.12), ice, 0.008)  # acreditación
    tab, vistos = tabla(escena)
    fuera = Persona(clave, escena, "Persona de fuera", violet, "#b9b4c4", "#d99a78")
    ball(fuera.cabeza, (0, 0.17, 0.36), 0.095, "#b9b4c4")  # moño
    for s in (-1, 1):  # gafas
        ring(fuera.cabeza, (s * 0.078, -0.2, 0.16), 0.052, 0.01, CARA, rot=FRONT)
    lup, halos = lupa(escena)
    male = maletin(escena)

    anima_autoevalua(clave, admin, tab, vistos, modulos, angulo)
    anima_fuera(clave, fuera, lup, male, angulo)
    anima_modulos(clave, modulos[1, 1][0], nuevo, arm, candados, puertas, carr, mata)

    (e0, e1), (a0, a1), (m0, m1) = ACCIONES.values()
    for ob in (admin.raiz, tab):
        visible(clave, ob, (e0, e1))
    for ob in (fuera.raiz, lup, male):
        visible(clave, ob, (a0, m1))
    visible(clave, herramientas, (e0, a1))
    visible(clave, halos[0], (81, a1))
    visible(clave, halos[1], (144, m1))

    # Luces. En `audita`, cada balda se enciende al pasar la lupa; en `modulo` empiezan todas en menta, la central se
    # apaga al salir su módulo y las vecinas pasan a ámbar.
    pasa = {2: 82, 1: 90, 0: 95}
    cambia = {2: 127, 0: 129}
    for k, (menta, ambar) in enumerate(barras):
        visible(clave, menta, (pasa[k], a1), (m0, cambia.get(k, 108) - 1))
        visible(clave, ambar, *([(cambia[k], m1)] if k in cambia else []))
    for (k, i), (_, (menta, ambar)) in modulos.items():
        t = dict(zip(SENALADOS, TOCA)).get((k, i))
        tramos = [(t, t), (t + 2, t + 2), (t + 4, e1)] if t else []  # parpadea y se queda
        fin = 106 if (k, i) == (1, 1) else cambia.get(k, m1 + 1) - 1
        visible(clave, menta, *tramos, (pasa[k], a1), (m0, fin))
        visible(clave, ambar, *([(cambia[k], m1)] if k in cambia else []))

    clave.aplica()
    return dict(ACCIONES)


def puntos_reposo():
    """Las anclas calculadas desde la geometría, en coordenadas del mundo (para revisar ANCHORS)."""
    def mundo(p):
        return tuple(round(c, 4) for c in por(rz(TURNO), p))
    return dict(
        armario=mundo(en_escena((0.0, BOCA, PATA + ALTO))),
        autoevalua=mundo(en_escena((centro_x(2, 0), FRENTE, balda(2) + 0.24))),
        audita=mundo(ante(0.15, 2.5)),
        lupa=mundo(ante(0.55, 0.93)),
        modulo=mundo(en_escena((centro_x(1, 1), FRENTE - 0.08, balda(1) + 0.31))),
    )
