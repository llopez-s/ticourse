"""El portátil perdido, en porcelana, nogal y celeste (caso de la lección, en una oficina comarcal).

Una mesa de nogal enorme. A la izquierda, la caja de archivo con la copia del registro; en el centro, el portátil
cerrado en su soporte, unido a ella por un cable; a la derecha, un cronómetro de pie con la esfera en tres tercios, uno
por día, y el cuaderno. Detrás, una mampara con cuatro láminas de calendario sin números (al levantar una entra la
luz de ese día) y el armarito de las llaves.

- `desaparece`: se levanta la primera lámina y entra la luz; parpadea y el portátil ya no está, y con otro parpadeo
  tampoco la caja. Quedan sus huecos en coral, el cable colgando y dos fichas de personas. No se ve a nadie.
- `cuenta`: pasan dos láminas más y el cronómetro sigue vencido; llega la persona, ve el hueco y da un respingo, y
  solo entonces se endereza y avanza. La lámina de la pérdida se cierra, se apaga y se descuelga de la fila.
- `cifrado`: (corte) del hueco sale el disco, que se abre como una caja: dentro solo hay cubos revueltos. La llave sigue
  en su armarito y la persona lo apunta todo en el cuaderno.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  desaparece   1 la lámina 1 se levanta (3-9) y entra la luz (6)                               reposo 12-13
              14 la luz se va (15, 17-18) y al volver (19) el portátil no está: hueco coral    reposo 28-29
              30 otro parpadeo (31-32): tampoco la caja; el cable cuelga y caen dos fichas     reposo 42-45
  cuenta      46 se levantan las láminas 2 (46-54) y 3 (51-59); el cronómetro cabecea dormido  reposo 59-60
              61 lámina 4 y llega la persona (71); respingo (74), el cronómetro despierta (75-81) reposo 82-83
              84 la lámina 1 se cierra (88), se apaga y se descuelga (92); segundo tercio (94) reposo 97-100
  cifrado    101 el disco sale del hueco (103), se posa (108) y se abre (111)                  reposo 111-112
             113 los cubos saltan, se mezclan y caen revueltos (121)                           reposo 123-124
             125 se abre el armarito (129) y la llave se enciende en menta (130)               reposo 136-137
             138 la persona coge el bolígrafo (140), escribe tres renglones y marca el visto   reposo 147-150

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims, spin, violet,
    zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (6.8, 1.0, 12, 26)
ACCIONES = dict(desaparece=[1, 45], cuenta=[46, 100], cifrado=[101, 150])

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portatil": (-0.6099, -0.5455, 1.5348),
    "copia": (-1.6566, -1.2007, 1.43),
    "cronometro": (1.1034, -0.0926, 2.05),
    "perdida": (-2.2254, 0.7538, 2.32),
    "llave": (1.0219, 1.3009, 2.72),
    "cuaderno": (1.5749, -0.6728, 1.2692),
    "desaparece": (0.2641, -0.8097, 1.2643),
    "cuenta": (1.3968, -0.0302, 2.27),
    "cifrado": (-0.0218, -0.6668, 1.6389),
    "foco": (0.0624, -0.2934, 1.75),
}
# El hueco ya en coral, el cronómetro en pie y los cubos a la vista.
LATE_ANCHORS = {"desaparece": 19, "cuenta": 78, "cifrado": 111}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["cifrado"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

NOGAL, NOGAL_2, NOGAL_3 = "#8a5530", "#774626", "#5b341b"
NOCHE, DIA = "#2a4c69", "#5b94ba"  # la mampara sin luz y con ella
SOL, CIELO = "#ffd57a", "#ffeec6"
GRIS, GRIS_2 = "#8c99a6", "#6c7884"
ALUMINIO, ALUMINIO_2 = "#c3d1dc", "#8fa4b5"
MARFIL = "#f3e6c8"
HOJA = "#3f8f78"

# Mesa: tapa y contorno.
T = 1.13
MESA_X, MESA_Y = (-2.36, 1.8), (-1.1, 0.6)
# Soporte inclinado del portátil: centro de su apoyo en la mesa e inclinación hacia la cámara.
SOPORTE, INCL = (-0.36, -0.26), 17
PORT_W, PORT_D, PORT_H = 1.5, 1.04, 0.13
CAJA, CAJA_W, CAJA_D, CAJA_H = (-1.87, -0.22), 0.7, 0.62, 0.56
CLIP = (-1.12, -1.13, T + 0.02)  # pinza del cable, en el canto de la mesa
RELOJ, RELOJ_R, RELOJ_Z = (1.06, 0.12), 0.62, 0.82  # pie, radio y altura del centro sobre la rótula
ROTULA = T + 0.1
CUADERNO = (1.4, -0.68)
TAZA = (0.7, -0.86)
MURO_Y, MURO_X, MURO_Z = 1.6, (-2.4, 1.72), 3.46
LAMINA_X, LAMINA_PASO, BISAGRA = -2.02, 0.67, 2.72
LAMINA_W, LAMINA_H = 0.58, 0.64
LLAVERO = (1.27, MURO_Y - 0.14, 2.76)
ADELANTO = -0.3  # toda la escena se acerca a quien mira: deja aire arriba
E = 1.24  # escala de la persona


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


def azar(i, k):
    """Número fijo entre -1 y 1 para cada pieza `i` y uso `k`: el desorden sale siempre igual."""
    v = sin(12.9898 * (i + 1) + 78.233 * (k + 1)) * 43758.5453
    return 2 * (v - int(v // 1)) - 1


def mundo(p):
    """De la escena (adelantada y girada como la cámara) al mundo."""
    return gira(suma(p, (0, ADELANTO, 0)), (0, 0, deg(GIRO)))


APOYO_R = (deg(INCL), 0, 0)
APOYO_Z = T + 0.07 + PORT_D / 2 * sin(deg(INCL))  # centro de la cara inclinada del soporte


def en_soporte(p):
    """Punto de la cara inclinada del soporte (x, y a lo largo, z perpendicular) en la escena."""
    return suma((*SOPORTE, APOYO_Z), gira(p, APOYO_R))


CUADERNO_R = (deg(16), 0, deg(6))
CUADERNO_Z = T + 0.12


def en_cuaderno(p):
    return suma((*CUADERNO, CUADERNO_Z), gira(p, CUADERNO_R))


def lamina_x(i):
    return LAMINA_X + i * LAMINA_PASO


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    escena = dict(
        portatil=en_soporte((-0.35, 0.2, PORT_H)),  # la tapa, hacia atrás (1-14); después, su hueco
        copia=(CAJA[0], CAJA[1] - CAJA_D / 2, T + 0.3),  # frente de la caja (1-30); después, sobre su hueco
        cronometro=(RELOJ[0], RELOJ[1] - 0.14, ROTULA + RELOJ_Z),  # centro de la esfera, en pie (desde 78)
        perdida=(lamina_x(0), MURO_Y - 0.1, BISAGRA - 0.4),  # la lámina del día de la pérdida (siempre)
        llave=suma(LLAVERO, (0, -0.1, -0.04)),  # la llave en su gancho (siempre)
        cuaderno=en_cuaderno((0, 0, 0.02)),  # las páginas (siempre)
        desaparece=en_soporte((0.45, -0.3, 0.0)),  # el hueco coral del portátil (19-100)
        cuenta=(RELOJ[0] + 0.3, RELOJ[1] - 0.14, ROTULA + RELOJ_Z + 0.22),  # primer tercio, encendido (desde 78)
        cifrado=en_soporte((0.2, 0.0, 0.3)),  # los cubos del disco abierto (111-150)
        foco=(0.0, 0.0, 1.75),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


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


def enciende(ob, desde, hasta=FIN, salto=(0.5, 0.9, 1.14, 0.97, 1)):
    """Aparece en la pose `desde` con un salto que se asienta, y sigue encendido hasta `hasta`."""
    graba(ob, "scale", lambda f: salto[min(f - desde, len(salto) - 1)] if desde <= f <= hasta else HIDE)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto de la escena, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel):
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
        for s in (-1, 1):
            ball(h, (s * 0.16, 0.1, 0.1), (0.06, 0.09, 0.13), pelo)  # media melena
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

    def mano(self, i, destino):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x). El codo abre hacia
        fuera y abajo."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            d = suma(self.dentro(destino(f), f), hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = (s * 0.8, 0.25, -0.55)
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
    """Marco de frente."""
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def marco_plano(par, x, y, z, w, d, grosor, color, alto=0.025):
    """Marco tumbado sobre una superficie."""
    for s in (-1, 1):
        box(par, (x, y + s * d / 2, z), (w + grosor, grosor, alto), color, 0.008)
        box(par, (x + s * w / 2, y, z), (grosor, d - grosor, alto), color, 0.008)


def barra(par, a, b, ancho, color, y=0.0, fondo=0.012):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.8, fondo, ancho), color,
        0.005, (0, -atan2(dz, dx), 0))


def silueta(par, pos, k, color):
    """Silueta de persona en plano: cabeza y hombros."""
    g = group("Silueta", par, pos, Z, (k, 1, k))
    cyl(g, (0, 0, 0.13), 0.075, 0.012, color, 0.004, FRONT, n=28)
    cyl(g, (0, 0, -0.04), 0.13, 0.012, color, 0.004, FRONT, n=32)
    box(g, (0, 0, -0.11), (0.26, 0.012, 0.14), color, 0.005)


def hacer_mesa(escena):
    g = group("Mesa", escena)
    (x0, x1), (y0, y1) = MESA_X, MESA_Y
    w, d, cx, cy = x1 - x0, y1 - y0, (x0 + x1) / 2, (y0 + y1) / 2
    box(g, (cx, cy, T - 0.05), (w, d, 0.1), NOGAL, 0.03)
    for i in range(5):  # tablas con veta
        y = y0 + d * (i + 0.5) / 5
        box(g, (cx, y, T - 0.004), (w - 0.07, d / 5 - 0.012, 0.012), (NOGAL, "#93603a")[i % 2], 0.004)
        for k in range(3):
            box(g, (x0 + 0.7 + k * 1.3 + 0.35 * azar(i, k), y + 0.05 * azar(k, i), T + 0.003), (0.75, 0.014, 0.003),
                NOGAL_2, 0.001)
    box(g, (cx, y0 - 0.002, T - 0.05), (w - 0.08, 0.016, 0.024), brass(gold), 0.005)
    box(g, (cx, y0 + 0.1, T - 0.17), (w - 0.2, 0.05, 0.16), NOGAL_2, 0.015)
    box(g, (cx, y1 - 0.1, T - 0.17), (w - 0.2, 0.05, 0.16), NOGAL_3, 0.015)
    for y in (y0 + 0.12, y1 - 0.12):  # patas del lado izquierdo, con pie de latón
        cyl(g, (x0 + 0.14, y, (S + T - 0.1) / 2), 0.05, T - 0.1 - S, NOGAL_2, 0.012, n=28, top=0.075)
        cyl(g, (x0 + 0.14, y, S + 0.04), 0.058, 0.08, brass(gold), 0.012, n=28)
    # Cajonera a la derecha.
    c = group("Cajonera", g, (x1 - 0.43, cy, 0))
    box(c, (0, 0, (S + 0.06 + T - 0.1) / 2), (0.72, d - 0.16, T - 0.16 - S), NOGAL_2, 0.03)
    box(c, (0, 0, S + 0.03), (0.62, d - 0.26, 0.06), CARA, 0.012)
    for k in range(3):
        z = S + 0.17 + k * 0.205
        box(c, (0, -d / 2 + 0.072, z), (0.62, 0.03, 0.185), NOGAL, 0.012)
        box(c, (0, -d / 2 + 0.045, z + 0.02), (0.2, 0.04, 0.03), brass(gold), 0.01)


def hacer_soporte(escena):
    """Cuña oscura con tope de latón: inclina el portátil hacia la cámara y, al faltar, enseña su hueco."""
    g = group("Soporte", escena, (*SOPORTE, APOYO_Z), APOYO_R)
    box(g, (0, 0, -0.025), (PORT_W + 0.08, PORT_D + 0.04, 0.05), CARA, 0.02)
    box(g, (0, 0, 0.001), (PORT_W - 0.06, PORT_D - 0.08, 0.006), "#1b3a5e", 0.002)
    for s in (-1, 1):
        box(g, (s * 0.5, -PORT_D / 2 - 0.005, 0.03), (0.22, 0.035, 0.1), brass(gold), 0.012)
    c = group("Cuña", escena, (*SOPORTE, T))
    alto = PORT_D * sin(deg(INCL))
    for s in (-1, 1):
        for k in range(4):  # costillas escalonadas bajo la cara inclinada
            y = (k - 1.2) * 0.24
            h = 0.04 + alto * (y / PORT_D + 0.5)
            box(c, (s * 0.6, y, h / 2), (0.09, 0.2, h), rims, 0.012)
    return g


def plancha(par, z, w, d, h, r, color, canto=0.012):
    """Placa con las esquinas redondas en planta."""
    box(par, (0, 0, z), (w - 2 * r, d, h), color, canto)
    box(par, (0, 0, z), (w, d - 2 * r, h), color, canto)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(par, (sx * (w / 2 - r), sy * (d / 2 - r), z), r, h, color, canto, n=32)


def hacer_portatil(soporte):
    """Portátil cerrado: base, ranura, tapa lisa, bisagras y un piloto. Cuelga del soporte."""
    g = group("Portátil", soporte)
    w, d, h = PORT_W, PORT_D, PORT_H
    plancha(g, 0.034, w, d, 0.056, 0.1, ALUMINIO_2)
    plancha(g, 0.066, w - 0.04, d - 0.04, 0.014, 0.09, ink, 0.004)
    plancha(g, h - 0.026, w, d, 0.052, 0.1, ALUMINIO, 0.016)
    box(g, (0, -d / 2 + 0.004, 0.056), (0.26, 0.022, 0.03), CARA, 0.008)  # muesca para abrirlo
    box(g, (0, d / 2 - 0.02, h - 0.012), (w - 0.34, 0.07, 0.03), CARA, 0.012)  # bisagra corrida
    for s in (-1, 1):
        cyl(g, (s * 0.5, d / 2 - 0.02, h - 0.01), 0.04, 0.26, rims, 0.012, (0, pi / 2, 0), n=24)
    for k in range(3):
        box(g, (-w / 2 - 0.002, -0.05 + k * 0.12, 0.034), (0.01, 0.07, 0.026), ink, 0.003)
    piloto = group("Piloto", g, (w / 2 - 0.2, -d / 2 - 0.004, 0.036))
    box(piloto, Z, (0.12, 0.014, 0.024), lit(co, 2.2), 0.005)
    return g, piloto


def hacer_hueco_portatil(soporte):
    """El contorno del portátil en coral, con las esquinas marcadas, el teclado y la almohadilla."""
    g = group("Hueco del portátil", soporte, (0, 0, 0.012))
    marco_plano(g, 0, 0, 0, PORT_W - 0.08, PORT_D - 0.1, 0.042, lit(coral, 1.7))
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * (PORT_W / 2 - 0.13), sy * (PORT_D / 2 - 0.05), 0.012), (0.24, 0.07, 0.05), lit(coral, 1.9),
                0.01)
            box(g, (sx * (PORT_W / 2 - 0.04), sy * (PORT_D / 2 - 0.13), 0.012), (0.07, 0.2, 0.05), lit(coral, 1.9),
                0.01)
    for fila in range(3):  # teclado y almohadilla, para que se lea qué falta
        for k in range(8):
            box(g, (-0.49 + k * 0.14, 0.3 - fila * 0.14, -0.004), (0.1, 0.085, 0.014), lit(coral, 0.75), 0.005)
    marco_plano(g, 0, -0.27, -0.002, 0.42, 0.2, 0.026, lit(coral, 1.0), 0.016)
    return g


def hacer_caja(escena):
    """Caja de archivo celeste con su etiqueta, tirador de aro y las fichas asomando. Y su hueco."""
    x, y = CAJA
    box(escena, (x, y, T + 0.008), (CAJA_W + 0.12, CAJA_D + 0.12, 0.016), CARA, 0.006)  # tapete
    g = group("Caja de archivo", escena, (x, y, T + 0.016))
    w, d, h = CAJA_W, CAJA_D, CAJA_H
    box(g, (0, 0, 0.02), (w, d, 0.04), CELESTE, 0.012)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.02), 0, h / 2), (0.04, d, h), CELESTE, 0.014)
        box(g, (0, s * (d / 2 - 0.02), h / 2), (w, 0.04, h), CELESTE, 0.014)
        box(g, (s * (w / 2 - 0.05), -d / 2 - 0.006, h / 2), (0.07, 0.02, h - 0.06), PORCELANA, 0.008)
    box(g, (0, -d / 2 - 0.006, h - 0.03), (w - 0.02, 0.02, 0.035), PORCELANA, 0.008)
    box(g, (0, -d / 2 - 0.01, 0.36), (0.36, 0.02, 0.18), brass(gold), 0.008)
    box(g, (0, -d / 2 - 0.02, 0.36), (0.31, 0.012, 0.13), PORCELANA, 0.004)
    for k, ancho in enumerate((0.23, 0.15)):
        box(g, (-0.115 + ancho / 2, -d / 2 - 0.028, 0.385 - k * 0.05), (ancho, 0.006, 0.022), CARA, 0.002)
    ring(g, (0, -d / 2 - 0.025, 0.15), 0.07, 0.018, brass(gold), rot=FRONT)
    fichas = []
    for k in range(5):
        f = group("Ficha", g, (0, -0.2 + k * 0.1, 0.06))
        box(f, (0, 0, 0.27), (w - 0.12, 0.022, 0.5), (MARFIL, PORCELANA)[k % 2], 0.006)
        box(f, (-0.2 + k * 0.1, 0, 0.55), (0.16, 0.022, 0.09), (violet, rims, CELESTE, violet, rims)[k], 0.006)
        fichas.append(f)
    hueco = group("Hueco de la caja", escena, (x, y, T + 0.028))
    marco_plano(hueco, 0, 0, 0, w - 0.02, d - 0.02, 0.04, lit(coral, 1.7))
    for sx in (-1, 1):
        for sy in (-1, 1):  # esquinas en pie
            box(hueco, (sx * (w / 2 - 0.01), sy * (d / 2 - 0.01), 0.07), (0.055, 0.055, 0.16), lit(coral, 1.9), 0.012)
    return g, fichas, hueco


def clavija(par, pos, rot, color):
    g = group("Clavija", par, pos, rot)
    cyl(g, (0, 0, 0.05), 0.04, 0.1, CARA, 0.01, n=20)
    box(g, (0, 0, 0.125), (0.05, 0.03, 0.06), color, 0.006)


def hacer_cable(escena):
    """El cable, sujeto por una pinza en el canto de la mesa: un tramo al portátil y otro a la caja. Cada uno tiene dos
    versiones: enchufado y suelto (el del portátil, caído en la mesa; el de la caja, colgando del borde)."""
    x, y, z = CLIP
    box(escena, (x, y + 0.02, z - 0.02), (0.13, 0.09, 0.1), brass(gold), 0.02)
    cyl(escena, (x, y - 0.03, z - 0.02), 0.028, 0.02, CARA, 0.005, FRONT, n=20)
    a = group("Cable del portátil", escena, (x, y + 0.04, T + 0.03))
    px, py, pz = suma(en_soporte((-PORT_W / 2 - 0.1, 0.06, 0.05)), (x, y + 0.04, T + 0.03), -1)
    line(a, [(0, 0, 0), (-0.02, 0.14, 0), (-0.14, 0.34, 0.0), (-0.22, 0.6, 0.06), (px - 0.1, py, pz)], 0.026, co,
         soft=True)
    clavija(a, (px - 0.12, py, pz), (0, pi / 2, 0), brass(rims))
    s = group("Cable suelto", escena, (x, y + 0.04, T + 0.03))
    line(s, [(0, 0, 0), (-0.02, 0.14, 0), (-0.14, 0.34, 0), (-0.2, 0.52, 0), (-0.1, 0.66, 0)], 0.026, co, soft=True)
    clavija(s, (-0.11, 0.65, 0.012), (deg(-90), 0, deg(-40)), lit(coral, 2.0))
    b = group("Cable de la caja", escena, (x, y + 0.04, T + 0.03))
    qx, qy = CAJA[0] + CAJA_W / 2 - x, CAJA[1] - y - 0.04
    line(b, [(0, 0, 0), (-0.08, 0.1, 0), (-0.22, 0.3, 0.0), (-0.12, 0.6, 0.04), (qx + 0.12, qy, 0.2)], 0.026, co,
         soft=True)
    clavija(b, (qx + 0.14, qy, 0.2), (0, -pi / 2, 0), brass(rims))
    c = group("Cable colgando", escena, (x, y - 0.035, T - 0.02))
    line(c, [(0, 0.05, 0.02), (0, -0.02, -0.04), (0.02, -0.03, -0.2), (-0.02, -0.03, -0.38), (0, -0.03, -0.5)], 0.028,
         co, soft=True)
    clavija(c, (0, -0.03, -0.48), (pi, 0, 0), lit(coral, 2.0))
    return a, s, b, c


def hacer_ficha_persona(escena):
    """Ficha suelta de la copia, tumbada: silueta de persona y renglones."""
    g = group("Ficha suelta", escena)
    v = group("Cara", g, Z, (deg(-90), 0, 0))
    box(v, Z, (0.42, 0.014, 0.3), PORCELANA, 0.005)
    box(v, (0, -0.008, 0.125), (0.4, 0.008, 0.045), violet, 0.003)
    silueta(v, (-0.11, -0.01, -0.03), 0.75, CARA)
    for k, w in enumerate((0.17, 0.12, 0.17)):
        box(v, (0.02 + w / 2, -0.009, 0.05 - k * 0.06), (w, 0.006, 0.026), CARA, 0.002)
    return g


def hacer_mampara(escena):
    """La pared de la oficina: panel oscuro con su gemelo iluminado, listones, zócalo y remate."""
    g = group("Mampara", escena)
    (x0, x1), cx, w = MURO_X, sum(MURO_X) / 2, MURO_X[1] - MURO_X[0]
    alto = MURO_Z - S - 0.1
    box(g, (cx, MURO_Y + 0.05, S + 0.05), (w - 0.1, 0.22, 0.1), CARA, 0.02)
    box(g, (cx, MURO_Y + 0.05, S + 0.1 + alto / 2), (w, 0.1, alto), NOCHE, 0.02)
    clara = group("Mampara iluminada", g, (cx, MURO_Y - 0.006, S + 0.1 + alto / 2))
    box(clara, Z, (w - 0.1, 0.014, alto - 0.08), lit(DIA, 0.28), 0.004)
    for i in range(10):
        box(clara, (-w / 2 + 0.24 + i * (w - 0.48) / 9, -0.01, 0), (0.022, 0.008, alto - 0.1), lit("#8fbfdb", 0.3),
            0.003)
    for x in (x0 + 0.03, x1 - 0.03):
        box(g, (x, MURO_Y + 0.04, S + 0.1 + alto / 2), (0.08, 0.15, alto), PORCELANA, 0.02)
    box(g, (cx, MURO_Y + 0.04, MURO_Z - 0.02), (w + 0.04, 0.17, 0.08), PORCELANA, 0.025)
    box(g, (cx, MURO_Y - 0.03, S + 0.22), (w - 0.12, 0.05, 0.18), PORCELANA, 0.014)
    # Riel de latón bajo las láminas: el tramo que lleva al cronómetro se enciende al empezar la cuenta.
    z = BISAGRA - LAMINA_H - 0.12
    box(g, ((lamina_x(0) + RELOJ[0]) / 2 - 0.15, MURO_Y - 0.03, z), (RELOJ[0] - lamina_x(0) + 0.3, 0.04, 0.035),
        brass(gold), 0.01)
    a, b = lamina_x(3) - LAMINA_W / 2, RELOJ[0] + 0.1
    luz = group("Riel encendido", g, (a, MURO_Y - 0.055, z))
    box(luz, ((b - a) / 2, 0, 0), (b - a, 0.04, 0.055), lit(co, 2.2), 0.012)
    return clara, luz


def hacer_lamina(escena, i):
    """Un día del calendario: tablero con cabecera y anillas, ventana al día (apagada y encendida) y la lámina, que
    se levanta por la bisagra. El origen es la anilla izquierda, de la que puede quedar colgando."""
    w, h = LAMINA_W, LAMINA_H
    g = group("Día", escena, (lamina_x(i) - w * 0.3, MURO_Y - 0.06, BISAGRA))
    cx = w * 0.3
    box(g, (cx, 0.02, -h / 2 - 0.01), (w + 0.04, 0.05, h + 0.06), PORCELANA, 0.02)
    box(g, (cx, -0.012, -h / 2 - 0.02), (w - 0.06, 0.016, h - 0.06), PANTALLA, 0.005)
    dia = group("Luz del día", g, (cx, -0.022, -h / 2 - 0.02))
    box(dia, Z, (w - 0.07, 0.014, h - 0.07), lit(CIELO, 0.9), 0.005)
    alto = -0.04 + 0.05 * i
    cyl(dia, (0, -0.012, alto), 0.12, 0.014, lit(SOL, 1.6), 0.004, FRONT, n=36)
    for k in range(8):
        a = pi * k / 4
        box(dia, (0.18 * cos(a), -0.012, alto + 0.18 * sin(a)), (0.06, 0.012, 0.024), lit(SOL, 1.6), 0.004, (0, -a, 0))
    hoja = group("Lámina", g, (cx, -0.05, 0))
    box(hoja, (0, 0, -h / 2), (w, 0.018, h), PORCELANA, 0.008)
    box(hoja, (0, -0.01, -0.09), (w - 0.04, 0.01, 0.12), CELESTE, 0.004)
    for fila in range(3):
        for k in range(4):
            fuerte = fila * 4 + k == 2 + 2 * i
            box(hoja, (-0.18 + k * 0.12, -0.011, -0.24 - fila * 0.13), (0.075, 0.01, 0.075),
                violet if fuerte else NIEBLA, 0.004)
    box(hoja, (0, 0.01, -h / 2), (w - 0.06, 0.01, h - 0.06), CELESTE, 0.004)  # el dorso, a la vista al levantarla
    cyl(hoja, (0, 0.017, -h / 2), 0.1, 0.01, NIEBLA, 0.003, FRONT, n=32)
    marca = apagada = None
    if i == 0:  # el día de la pérdida: primero con marca coral, después gris
        marca = group("Marca de la pérdida", g, (cx, -0.035, -h / 2 - 0.02))
        marco(marca, 0, 0, 0, w - 0.06, h - 0.06, 0.06, lit(coral, 1.8), 0.03)
        apagada = group("Lámina apagada", hoja, (0, -0.016, -h / 2))
        box(apagada, Z, (w + 0.01, 0.012, h + 0.01), GRIS, 0.005)
        box(apagada, (0, -0.006, h / 2 - 0.09), (w - 0.04, 0.01, 0.12), GRIS_2, 0.004)
        for fila in range(3):
            for k in range(4):
                box(apagada, (-0.18 + k * 0.12, -0.007, h / 2 - 0.24 - fila * 0.13), (0.075, 0.01, 0.075), GRIS_2,
                    0.004)
    for s in (-1, 1):
        ring(g, (cx + s * w * 0.3, -0.05, 0), 0.045, 0.014, brass(gold), rot=(0, pi / 2, 0))
    return g, dia, hoja, marca, apagada


def hacer_reloj(escena):
    """Cronómetro de pie: peana, rótula y caja con la esfera en tres tercios de cuatro pasos. Devuelve la caja (que
    cabecea), la aguja, los doce pasos, la esfera despierta y el pulsador."""
    x, y = RELOJ
    g = group("Pie del cronómetro", escena, (x, y, T))
    cyl(g, (0, 0, 0.025), 0.36, 0.05, CARA, 0.015, n=56)
    cyl(g, (0, 0, 0.06), 0.27, 0.04, brass(gold), 0.012, n=48)
    ball(g, (0, 0, 0.1), 0.11, rims)
    c = group("Cronómetro", escena, (x, y, ROTULA))
    cyl(c, (0, 0, 0.11), 0.055, 0.16, brass(gold), 0.012, n=28)
    d = group("Caja", c, (0, 0, RELOJ_Z))
    r = RELOJ_R
    cyl(d, (0, 0.03, 0), r + 0.04, 0.2, PORCELANA, 0.05, FRONT, n=80)
    ring(d, (0, -0.07, 0), r, 0.04, brass(gold), rot=FRONT)
    cyl(d, (0, -0.066, 0), r - 0.02, 0.02, CARA, 0.005, FRONT, n=80)
    viva = group("Esfera despierta", d, (0, -0.08, 0))
    cyl(viva, Z, r - 0.045, 0.012, lit("#1d5f8c", 0.5), 0.004, FRONT, n=80)
    pasos = []
    for i in range(12):
        a1 = deg(90 - 30 * i - (5 if i % 4 == 0 else 1.5))
        a0 = deg(90 - 30 * (i + 1) + (5 if i % 4 == 3 else 1.5))
        apagado = group("Paso", d, (0, -0.088, 0), Z, (1, 0.22, 1))
        ring(apagado, Z, 0.4, 0.085, rims, a0=a0, a1=a1, rot=FRONT)
        vivo = group("Paso encendido", d, (0, -0.1, 0))
        ring(group("Arco", vivo, Z, Z, (1, 0.26, 1)), Z, 0.4, 0.1, lit(co, 1.7), a0=a0, a1=a1, rot=FRONT)
        pasos.append(vivo)
    for i in range(3):  # las tres rayas que separan los días
        a = deg(90 - 120 * i)
        box(d, (0.43 * cos(a), -0.115, 0.43 * sin(a)), (0.22, 0.035, 0.03), brass(gold), 0.01, (0, -a, 0))
    ag = group("Aguja", d, (0, -0.15, 0))
    box(ag, (0, 0, 0.17), (0.06, 0.024, 0.46), ice, 0.012)
    box(ag, (0, 0, 0.42), (0.032, 0.024, 0.12), ice, 0.01)
    box(ag, (0, 0, -0.11), (0.1, 0.024, 0.12), ice, 0.018)
    cyl(ag, (0, -0.012, 0), 0.075, 0.05, brass(gold), 0.012, FRONT, n=32)
    cyl(d, (0, 0.03, r + 0.07), 0.075, 0.1, brass(gold), 0.015, n=32)
    pulsador = group("Pulsador", d, (0, 0.03, r + 0.15))
    cyl(pulsador, Z, 0.11, 0.08, violet, 0.02, n=36)
    for s in (-1, 1):
        a = deg(90 + s * 38)
        cyl(d, ((r + 0.075) * cos(a), 0.03, (r + 0.075) * sin(a)), 0.045, 0.1, brass(gold), 0.012,
            (0, deg(-s * 38), 0), n=24)
    return c, ag, pasos, viva, pulsador


def hacer_llave(par, color, k=1.0):
    """Llave que cuelga de su ojo (el origen)."""
    g = group("Llave", par, Z, Z, k)
    ring(g, (0, 0, -0.08), 0.085, 0.03, color, rot=FRONT)
    cyl(g, (0, 0, -0.33), 0.026, 0.34, color, 0.008, n=20)
    for z, w in ((-0.37, 0.1), (-0.46, 0.13)):
        box(g, (w / 2, 0, z), (w, 0.035, 0.05), color, 0.008)
    return g


def hacer_llavero(escena):
    """Armarito de llaves: caja de nogal, fondo oscuro, ganchos y una puerta con marco. Devuelve sus partes."""
    g = group("Armarito", escena, LLAVERO)
    w, h = 0.74, 0.86
    box(g, (0, 0.06, 0), (w, 0.1, h), NOGAL_2, 0.02)
    box(g, (0, 0.006, 0), (w - 0.1, 0.012, h - 0.1), CARA, 0.004)
    marco(g, 0, -0.01, 0, w - 0.05, h - 0.05, 0.05, NOGAL, 0.14)
    box(g, (0, -0.01, h / 2 + 0.02), (w + 0.08, 0.2, 0.05), NOGAL_3, 0.015)
    for k in (-0.25, 0.25):
        box(g, (k, -0.02, 0.3), (0.03, 0.06, 0.03), brass(gold), 0.008)
        hacer_llave(group("Gancho", g, (k, -0.03, 0.29)), brass(rims), 0.55)
    box(g, (0, -0.03, 0.31), (0.04, 0.08, 0.04), brass(gold), 0.01)
    llave = group("Llave de la clave", g, (0, -0.05, 0.31))
    hacer_llave(llave, brass(gold), 1.16)
    viva = group("Llave encendida", llave, (0, -0.02, 0))
    hacer_llave(viva, lit(mint, 1.7), 1.2)
    aro = group("Aro menta", g, (0, 0.0, -0.02))
    marco(aro, 0, -0.085, 0.02, w - 0.02, h - 0.02, 0.05, lit(mint, 1.9), 0.03)
    puerta = group("Puerta", g, (w / 2, -0.09, 0))
    marco(puerta, -w / 2, 0, 0, w - 0.06, h - 0.06, 0.07, NOGAL, 0.04)
    box(puerta, (-w / 2, 0, -h / 2 + 0.1), (w - 0.1, 0.02, 0.08), NOGAL, 0.008)
    ball(puerta, (-w + 0.04, -0.04, 0), 0.035, brass(gold), n=16)
    for s in (-1, 1):
        cyl(puerta, (0, 0, s * 0.3), 0.022, 0.1, brass(gold), 0.006, n=16)
    return puerta, llave, viva, aro


CUBO = 0.15
DISCO_W, DISCO_D, DISCO_H = 1.2, 0.84, 0.27


def cubo_sitio(i):
    """Casilla del cubo `i` (5 por fila, 3 filas) en el disco, ya desordenada."""
    x, y = (i % 5 - 2) * 0.205, (i // 5 - 1) * 0.21
    return (x + 0.018 * azar(i, 0), y + 0.018 * azar(i, 1), 0.14 + 0.01 * azar(i, 2))


def cubo_giro(i, k):
    return tuple(deg(38 * azar(i, 10 * k + j)) for j in (3, 4, 5))


def hacer_disco(escena):
    """El disco del portátil: caja metálica con tornillos; la tapa lleva en relieve el plato y el brazo lector, y por
    dentro hay quince cubos de colores."""
    g = group("Disco", escena)
    w, d, h = DISCO_W, DISCO_D, DISCO_H
    box(g, (0, 0, 0.02), (w, d, 0.04), rims, 0.015)
    box(g, (0, 0, 0.044), (w - 0.06, d - 0.06, 0.012), CARA, 0.004)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.025), 0, h / 2), (0.05, d, h), ALUMINIO_2, 0.014)
        box(g, (0, s * (d / 2 - 0.025), h / 2), (w, 0.05, h), ALUMINIO_2, 0.014)
        for x in (-0.42, 0.0, 0.42):
            cyl(g, (x, -d / 2 - 0.003, h / 2) if s < 0 else (s * (w / 2 + 0.003), x * 0.6, h / 2), 0.026, 0.014,
                brass(gold), 0.004, FRONT if s < 0 else (0, pi / 2, 0), n=16)
    tapa = group("Tapa del disco", g, (0, d / 2 - 0.01, h + 0.005))
    t = group("Plancha", tapa, (0, -d / 2 + 0.01, 0))
    box(t, (0, 0, 0.02), (w, d, 0.04), ALUMINIO, 0.016)
    box(t, (0, 0, -0.004), (w - 0.1, d - 0.1, 0.01), CARA, 0.003)
    dentro = group("Candado", t, (0, 0, -0.012), (pi, 0, 0))  # por dentro: un candado cerrado
    box(dentro, (0, -0.07, 0.012), (0.3, 0.22, 0.03), brass(gold), 0.012)
    ring(dentro, (0, 0.05, 0.012), 0.09, 0.024, brass(rims), a0=0, a1=pi)
    cyl(dentro, (0, -0.05, 0.03), 0.032, 0.014, CARA, 0.004, n=24)
    box(dentro, (0, -0.1, 0.03), (0.026, 0.07, 0.014), CARA, 0.004)
    cyl(t, (-0.14, 0.0, 0.05), 0.33, 0.025, rims, 0.008, n=64)
    cyl(t, (-0.14, 0.0, 0.066), 0.29, 0.012, ice, 0.004, n=64)
    cyl(t, (-0.14, 0.0, 0.078), 0.08, 0.03, CARA, 0.008, n=32)
    box(t, (0.2, -0.17, 0.085), (0.42, 0.05, 0.02), brass(gold), 0.008, (0, 0, deg(-38)))
    cyl(t, (0.38, -0.3, 0.07), 0.07, 0.05, CARA, 0.012, n=28)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(t, (sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), 0.043), 0.03, 0.014, brass(gold), 0.004, n=16)
    cubos = []
    for i in range(15):
        c = group("Cubo", g, cubo_sitio(i), cubo_giro(i, 0))
        box(c, Z, (CUBO,) * 3, lit((ice, co, violet, CELESTE, "#3d7fc4")[(i * 3 + i // 5) % 5], 0.25), 0.02)
        cubos.append(c)
    return g, tapa, cubos


def hacer_cuaderno(escena):
    """Cuaderno abierto en su atril bajo. Devuelve los tres renglones escritos y el visto."""
    g = group("Cuaderno", escena, (*CUADERNO, CUADERNO_Z), CUADERNO_R)
    box(g, (0, 0, -0.03), (0.74, 0.54, 0.03), CELESTE, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.172, 0, -0.002), (0.335, 0.48, 0.03), MARFIL, 0.01)
        box(escena, (CUADERNO[0] + s * 0.25, CUADERNO[1] + 0.12, T + 0.06), (0.06, 0.16, 0.12), NOGAL_3, 0.012)
    for k in range(6):
        ring(g, (0, -0.19 + k * 0.076, 0.015), 0.024, 0.008, brass(gold), rot=FRONT)
    for k in range(5):  # la página ya usada y la pauta de la otra
        box(g, (-0.172 - 0.02 * (k % 2), 0.17 - k * 0.075, 0.015), (0.25 - 0.04 * (k % 2), 0.02, 0.004), rims, 0.001)
    renglones = []
    for k, w in enumerate(RENGLONES):
        r = group("Renglón", g, (0.045, RENGLON_Y[k], 0.018))
        box(r, (w / 2, 0, 0), (w, 0.034, 0.008), CARA, 0.002)
        renglones.append(r)
    visto = group("Visto", g, (0.2, -0.16, 0.022), (deg(-90), 0, 0))
    barra(visto, (-0.075, 0.01), (-0.02, -0.045), 0.036, "#08615a")
    barra(visto, (-0.02, -0.045), (0.09, 0.07), 0.036, "#08615a")
    return renglones, visto


RENGLONES, RENGLON_Y = (0.25, 0.2, 0.25), (0.16, 0.08, 0.0)


def hacer_boligrafo(escena):
    """Bolígrafo con la punta en el origen."""
    g = group("Bolígrafo", escena)
    cyl(g, (0, 0, 0.025), 0.004, 0.05, brass(gold), 0.001, n=16, top=0.02)
    cyl(g, (0, 0, 0.16), 0.022, 0.22, violet, 0.006, n=20)
    cyl(g, (0, 0, 0.285), 0.018, 0.04, brass(gold), 0.005, n=16)
    return g


def hacer_contexto(escena):
    """Planta y taza en la mesa; papelera en el suelo."""
    x, y = -2.1, 0.38
    cyl(escena, (x, y, T + 0.1), 0.1, 0.2, PORCELANA, 0.02, n=40, top=0.13)
    cyl(escena, (x, y, T + 0.195), 0.11, 0.015, "#5a3d2b", 0.004, n=32)
    planta = group("Planta", escena, (x, y, T + 0.2))
    for i in range(8):
        h = group("Hoja", planta, Z, (deg(28 if i else 0), 0, 2 * pi * i / 7))
        ball(h, (0, 0, 0.17), (0.05, 0.025, 0.18), (HOJA, "#2b7561")[i % 2])
    taza = group("Taza", escena, (*TAZA, T))
    cyl(taza, (0, 0, 0.085), 0.08, 0.17, violet, 0.014, n=32)
    cyl(taza, (0, 0, 0.165), 0.065, 0.012, "#6b4327", 0.004, n=28)
    ring(taza, (0.09, 0, 0.09), 0.045, 0.014, violet, rot=FRONT)
    p = group("Papelera", escena, (0.45, -2.0, S))
    cyl(p, (0, 0, 0.17), 0.17, 0.34, PORCELANA, 0.02, n=44, top=0.22)
    ring(p, (0, 0, 0.34), 0.22, 0.02, CELESTE)
    cyl(p, (0, 0, 0.335), 0.2, 0.012, CARA, 0.004, n=40)
    ring(p, (0, 0, 0.1), 0.19, 0.012, CELESTE)
    for dx, dy, r in ((-0.07, 0.03, 0.09), (0.08, -0.02, 0.075)):
        ball(p, (dx, dy, 0.35), (r, r * 0.9, r * 0.85), MARFIL, n=12)
    return planta, taza


# Gestos ----------------------------------------------------------------------------------------------

SUSTO = 74  # el respingo, que despierta al cronómetro
ESCRIBE = (141, 145)  # primera y última pose del trazo de los tres renglones
APAGONES = ((15, 15), (17, 18), (31, 32))


def con_luz(desde):
    """Tramos encendidos desde la pose `desde`, descontando los apagones."""
    tramos, a = [], desde
    for x, y in APAGONES:
        tramos.append((a, x - 1))
        a = y + 1
    return tramos + [(a, FIN)]


def anima_mampara(clara, riel, laminas):
    visible(clara, *con_luz(6))
    # El riel crece desde la lámina 4 hasta el cronómetro.
    crece = curva((62, HIDE), (68, 0.45, "l"), (74, 0.45), (77, 1.0, "d"))
    graba(riel, "scale", lambda f: (crece(f), 1, 1) if f >= 63 else HIDE)
    abre = (3, 46, 51, 61)
    for i, (dia_, luz, hoja, marca, apagada) in enumerate(laminas):
        a = abre[i]
        vuelo = [(a, 0), (a + 2, 10), (a + 5, -186, "a"), (a + 7, -168), (a + 8, -172)]
        if i == 0:  # la de la pérdida: parpadeos, golpe de aire y cierre en 84
            vuelo += [(18, -172), (20, -154), (22, -178), (24, -172), (31, -172), (33, -160), (35, -176), (37, -172),
                      (84, -172), (85, -180), (88, 6, "a"), (90, -14), (91, 0, "a")]
        giro = curva(*vuelo)
        graba(hoja, "rotation_euler", lambda f, g=giro: (deg(g(f)), 0, 0))
        if i == 0:
            visible(luz, *[(x, min(y, 87)) for x, y in con_luz(5)])
            enciende(marca, 19, 87, salto=(0.8, 1.0, 1.08, 1))
            visible(apagada, (88, FIN))
            cuelga = curva((90, 0), (91, -5), (92, 2), (94, 34, "a"), (95, 17), (96, 25), (97, 22))
            cae = curva((90, 0), (94, -0.06, "a"), (97, -0.05))
            x, y, z = dia_.location
            graba(dia_, "rotation_euler", lambda f: (0, deg(cuelga(f)), 0))
            graba(dia_, "location", lambda f: (x, y, z + cae(f)))
        else:
            visible(luz, (a + 3, FIN))


def anima_desaparece(piezas):
    """Todo lo que pasa en la mesa entre las poses 14 y 45, y la recuperación de cada pieza en su sitio."""
    visible(piezas["portatil"], (1, 16))
    enciende(piezas["piloto"], 8, 16)
    enciende(piezas["hueco_p"], 19, salto=(0.86, 1.0, 1.05, 0.99, 1, 1, 1.04, 1))
    visible(piezas["caja"], (1, 30))
    bote = curva((5, 0), (7, 0.03, "d"), (9, 0, "a"), (18, 0), (20, 0.04, "d"), (22, 0, "a"))
    graba(piezas["caja"], "location", lambda f: (*CAJA, T + 0.016 + bote(f)))
    for k, ficha in enumerate(piezas["fichas"]):
        salta = curva((5 + k // 2, 0), (8 + k // 2, 0.12, "d"), (11, 0), (19, 0), (21, 0.16 - 0.02 * k, "d"),
                      (24, 0, "a"))
        graba(ficha, "location", lambda f, k=k, s=salta: (0, -0.2 + k * 0.1, 0.06 + s(f)))
    enciende(piezas["hueco_c"], 33, salto=(0.7, 1.0, 1.1, 0.97, 1))
    cable_p, caido, cable_c, suelto = piezas["cables"]
    visible(cable_p, (1, 16))
    visible(caido, (19, FIN))
    tira = curva((18, -14), (20, 20, "d"), (22, -8), (24, 5), (26, 0))
    sube = curva((18, 16), (20, 8), (22, 0, "a"), (23, 4), (24, 0))
    graba(caido, "rotation_euler", lambda f: (deg(sube(f)), 0, deg(tira(f))))
    visible(cable_c, (1, 30))
    visible(suelto, (31, FIN))
    pendulo = curva((32, 82), (34, -46, "a"), (36, 34), (38, -20), (40, 9), (41, -2), (42, 0), (101, 0))
    graba(suelto, "rotation_euler", lambda f: (0, deg(pendulo(f)), 0))
    # Las dos fichas de la copia caen planeando: una en la mesa y otra en el suelo.
    caidas = (
        ((-2.06, -0.82, T + 0.012), 18, 38, 1), ((-1.72, -1.78, S + 0.02), -16, 40, -1),
    )
    for ficha, (fin, rz, llega, s) in zip(piezas["sueltas"], caidas):
        visible(ficha, (33, FIN))
        ini = (CAJA[0] + s * 0.12, CAJA[1] - 0.1, T + 0.62)
        cumbre = suma(mezcla(ini, fin, 0.25), (s * -0.22, 0, 0.5))
        casi = suma(mezcla(cumbre, fin, 0.75), (s * 0.2, 0, 0))
        x = curva((33, ini), (35, cumbre, "d"), (llega - 2, casi), (llega, fin))
        vaiven = curva((33, 0), (35, 26 * s), (llega - 2, -24 * s), (llega, 0))
        cabeceo = curva((33, 62), (35, 20), (llega - 2, 26), (llega, 0))
        graba(ficha, "location", x)
        graba(ficha, "rotation_euler", lambda f, v=vaiven, c=cabeceo, r=rz: (deg(c(f)), deg(v(f)), deg(r)))


def anima_reloj(caja, aguja, pasos, viva, pulsador):
    """Vencido a un lado hasta el respingo; entonces se endereza y cuenta: un tercio en `cuenta` y otro en la etapa de
    la lámina perdida."""
    golpe = temblor((19, 4), (33, 4))
    ladea = curva((1, 13), (46, 13), (48, 18), (51, 12), (54, 18), (57, 12), (59, 13), (SUSTO, 13), (SUSTO + 1, 17),
                  (SUSTO + 4, -9, "a"), (SUSTO + 6, 4), (SUSTO + 7, 0))
    graba(caja, "rotation_euler", lambda f: (0, deg(ladea(f) + golpe(f)), 0))
    marcha = [(SUSTO + 1, 0)]
    for k in range(4):  # a saltos, como una aguja de verdad
        marcha += [(SUSTO + 2 + 1.25 * k, 30 * k + 4), (SUSTO + 3 + 1.25 * k, 30 * (k + 1), "d")]
    marcha += [(86, 120)]
    for k in range(4):
        marcha += [(88 + 2 * k, 120 + 30 * k), (89 + 2 * k, 150 + 30 * k, "d")]
    cuenta = curva(*marcha)
    graba(aguja, "rotation_euler", lambda f: (0, deg(cuenta(f)), 0))
    for i, p in enumerate(pasos):
        llega = next((f for f in range(1, FIN + 1) if cuenta(f) >= 30 * (i + 1) - 1), None)
        if llega:
            visible(p, (llega, FIN))
        else:
            visible(p)
    visible(viva, (SUSTO + 1, FIN))
    pulsa = curva((SUSTO, 0), (SUSTO + 1, -0.07, "a"), (SUSTO + 3, 0.02), (SUSTO + 4, 0))
    x, y, z = pulsador.location
    graba(pulsador, "location", lambda f: (x, y, z + pulsa(f)))


def anima_disco(disco, tapa, cubos):
    visible(disco, (103, FIN))
    crece = curva((102, 0.15), (105, 1.06, "d"), (107, 1))
    graba(disco, "scale", lambda f: crece(f) if f >= 103 else HIDE)
    sube = curva((102, 0.02), (105, 0.62, "d"), (106, 0.6), (108, 0.0, "a"), (109, 0.05), (110, 0))
    ladeo = curva((102, 0), (105, 24), (106, 22), (108, 0, "a"))
    vuelta = curva((102, -50), (105, 8), (108, 0))
    graba(disco, "location", lambda f: suma(en_soporte((0, 0, 0.03)), (0, 0, sube(f))))
    graba(disco, "rotation_euler", lambda f: (deg(INCL + ladeo(f)), 0, deg(vuelta(f))))
    abre = curva((107, 0), (108, 4), (110, -118, "a"), (111, -104), (113, -104), (116, -112), (118, -102), (120, -104))
    graba(tapa, "rotation_euler", lambda f: (deg(abre(f)), 0, 0))
    # Cada cubo salta dos veces y acaba en la casilla de otro: revueltos antes y revueltos después.
    orden = [(i * 7 + 3) % 15 for i in range(15)]
    for i, c in enumerate(cubos):
        sale = 113 + i % 3
        a, b = cubo_sitio(i), suma(cubo_sitio(orden[i]), (0, 0, 0.07 + 0.04 * azar(i, 6)))
        alto = 0.46 + 0.16 * azar(i, 7)
        viaje = curva((sale, a), (sale + 6, b))
        salto = curva((sale, 0), (sale + 3, alto, "d"), (sale + 6, 0, "a"), (sale + 7, 0.04), (sale + 8, 0))
        trompo = curva((sale, 0), (sale + 6, 1))
        r0, r1 = cubo_giro(i, 0), suma(cubo_giro(i, 1), (pi, pi * (1 - 2 * (i % 2)), pi / 2))
        graba(c, "location", lambda f, v=viaje, s=salto: suma(v(f), (0, 0, s(f))))
        graba(c, "rotation_euler", lambda f, t=trompo, a=r0, b=r1: mezcla(a, b, t(f)))


def anima_llavero(puerta, llave, viva, aro):
    abre = curva((125, 0), (126, -6), (129, 138, "a"), (131, 118), (133, 124))
    graba(puerta, "rotation_euler", lambda f: (0, 0, deg(abre(f))))
    mece = curva((127, 0), (129, 26), (131, -20), (133, 11), (134, -5), (135, 0))
    graba(llave, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    enciende(viva, 130)
    enciende(aro, 130, salto=(0.7, 1.0, 1.08, 0.98, 1))


def anima_persona(p):
    atras, esquina, paso_, puesto, escritorio = (1.3, 2.05), (1.95, 1.9), (2.35, 0.9), (2.24, -0.5), (2.12, -0.76)
    # Las miradas apuntan algo por delante de cada cosa: así la cara se ve de tres cuartos y no de perfil.
    hueco, lamina, reloj = (SOPORTE[0], -1.5, 1.2), (lamina_x(0), -0.9, 2.9), (RELOJ[0], -1.0, 2.3)
    llave, pagina = (LLAVERO[0], -0.4, 3.0), (CUADERNO[0], CUADERNO[1] - 0.35, 1.0)
    visible(p.raiz, (61, FIN))
    p.anda(
        sitio=curva((61, atras), (64, esquina, "l"), (67, paso_, "l"), (71, puesto, "l"), (100, puesto),
                    (101, escritorio, "l")),
        giro=curva((61, 84), (63, 70), (65, 24), (68, -6), (70, -14), (72, -46), (83, -46), (86, -58), (95, -58),
                   (97, -46), (100, -46), (101, -50, "l"), (113, -50), (124, -50), (127, -84), (137, -84), (139, -62)),
        inclina=curva((61, 6), (69, 8), (71, -4), (72, 8), (73, 12), (75, -14, "d"), (78, 2), (80, 0), (84, 0),
                      (86, -6), (88, 5), (91, 0), (101, 0), (103, 6), (105, -10, "d"), (108, -2), (109, 5), (111, 4),
                      (113, 4), (116, -8), (119, 2), (122, 0), (126, 0), (128, -6), (131, 0), (138, 0), (140, 12),
                      (145, 12), (147, 4)),
        mira=curva((61, (2.2, 0, 1.4)), (66, (2.2, -1, 1.4)), (70, hueco), (77, hueco), (79, reloj), (84, reloj),
                   (87, lamina), (95, lamina), (97, reloj), (100, reloj), (101, hueco, "l"),
                   (104, (SOPORTE[0], -1.4, 2.1)), (108, hueco), (114, hueco), (116, (SOPORTE[0], -1.4, 2.0)),
                   (120, hueco), (125, hueco), (128, llave), (137, llave), (139, pagina),
                   (145, pagina), (147, (CUADERNO[0], -4, 1.5))),
        paso=curva((61, 20), (63, -22), (65, 22), (67, -22), (69, 20), (71, 0), (73, 0), (75, 16), (77, 0), (101, 0),
                   (104, -12), (107, 0)),
        salta=curva((73, 0), (75, 0.17, "d"), (77, 0, "a"), (103, 0), (105, 0.06, "d"), (107, 0, "a")),
    )
    # Gestos en coordenadas del cuerpo, con x hacia fuera; se reflejan en cada lado.
    baja, susto, boca = (0.29, -0.12, 0.47), (0.5, -0.22, 1.16), (0.07, -0.27, 1.02)
    senala, cadera, duda = (0.34, -0.36, 1.2), (0.27, -0.12, 0.56), (0.46, -0.26, 0.82)
    adelante, detras = suma(baja, (0, -0.18, 0.05)), suma(baja, (0, 0.18, 0.05))
    gesto = (
        curva((61, adelante), (63, detras), (65, adelante), (67, detras), (69, adelante), (71, baja), (73, baja),
              (75, susto, "d"), (77, susto), (80, cadera), (84, cadera), (87, senala),
              (90, suma(senala, (0, 0.05, -0.06))), (92, senala), (95, senala), (97, cadera), (103, cadera),
              (105, duda, "d"), (109, cadera), (114, cadera), (117, duda), (120, duda), (123, cadera),
              (125, cadera), (129, senala), (137, senala), (139, cadera)),
        curva((61, detras), (63, adelante), (65, detras), (67, adelante), (69, detras), (71, baja), (73, baja),
              (75, susto, "d"), (77, susto), (80, boca), (83, boca), (87, baja), (103, baja), (105, duda, "d"),
              (109, baja), (114, baja), (117, duda), (120, duda), (123, baja)),
    )
    # El bolígrafo: sobre el cuaderno hasta que la mano lo coge, y luego de renglón en renglón.
    tumbado = (en_cuaderno((-0.02, -0.21, 0.035)), (deg(90), 0, deg(96)))
    tramo = (ESCRIBE[1] - ESCRIBE[0]) / 3

    def trazo(f):
        """Punta en la página: tres renglones y el visto."""
        t = max(0.0, min(2.999, (f - ESCRIBE[0]) / tramo))
        k = int(t)
        return (0.045 + RENGLONES[k] * (t - k), RENGLON_Y[k], 0.03)

    coge = curva((139, 0), (141, 1))
    en_mano = (deg(-24), deg(22), 0)
    fin = en_cuaderno((0.33, 0.02, 0.06))
    acaba = curva((145, 0), (147, 1))

    def punta(f):
        alza = curva((139, 0), (140, 0.12), (141, 0))(f)
        return suma(mezcla(mezcla(tumbado[0], en_cuaderno(trazo(f)), coge(f)), fin, acaba(f)), (0, 0, alza))

    def postura(f):
        return mezcla(tumbado[1], en_mano, coge(f))

    boli = hacer_boligrafo(p.raiz.parent)
    graba(boli, "location", punta)
    graba(boli, "rotation_euler", postura)
    toca = curva((138, 0), (139, 1))

    def agarra(f):
        return suma(punta(f), gira((0, 0, 0.16), postura(f)))

    for i in (0, 1):

        def destino(f, i=i):
            x, y, z = gesto[i](f)
            libre = p.punto((x * (-1, 1)[i], y, z), f)
            return mezcla(libre, (1.72, -1.04, T + 0.06) if i else agarra(f), toca(f))  # la otra se apoya en la mesa

        p.mano(i, destino)
    return tramo


def anima_cuaderno(renglones, visto, tramo):
    for k, r in enumerate(renglones):
        a = ESCRIBE[0] + k * tramo
        crece = curva((a, HIDE), (a + tramo, 1, "l"))
        graba(r, "scale", lambda f, c=crece, a=a: (max(c(f), HIDE), 1, 1) if f > a else HIDE)
    enciende(visto, 145, salto=(1.5, 1.15, 1))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, mundo(Z), (0, 0, deg(GIRO)))
    clara, riel = hacer_mampara(escena)
    anima_mampara(clara, riel, [hacer_lamina(escena, i) for i in range(4)])
    hacer_mesa(escena)
    soporte = hacer_soporte(escena)
    portatil, piloto = hacer_portatil(soporte)
    caja, fichas, hueco_c = hacer_caja(escena)
    anima_desaparece(dict(
        portatil=portatil, piloto=piloto, hueco_p=hacer_hueco_portatil(soporte), caja=caja, fichas=fichas,
        hueco_c=hueco_c, cables=hacer_cable(escena), sueltas=[hacer_ficha_persona(escena) for _ in (0, 1)],
    ))
    anima_reloj(*hacer_reloj(escena))
    anima_llavero(*hacer_llavero(escena))
    anima_disco(*hacer_disco(escena))
    renglones, visto = hacer_cuaderno(escena)
    tramo = anima_persona(Persona(escena, "Persona de la oficina", co, "#3a2230", "#c98a62"))
    anima_cuaderno(renglones, visto, tramo)
    planta, taza = hacer_contexto(escena)
    golpes = temblor((19, 7), (33, 9), (76, 8))
    bandazo = curva((107, 0), (108, 9), (109, -7), (110, 3), (111, 0))
    graba(planta, "rotation_euler", lambda f: (0, deg(golpes(f) + bandazo(f)), 0))
    bota = curva((107, 0), (108, 0.05, "d"), (110, 0, "a"))
    graba(taza, "location", lambda f: (*TAZA, T + bota(f)))
    return dict(ACCIONES)
