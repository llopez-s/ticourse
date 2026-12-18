"""La gotera, en porcelana, marfil y azul agua (analogía, «imagen · no es el Consorcio»).

Un edificio en corte. Arriba, un piso entero: el libro de la comunidad en su atril, la tubería que gotea sobre un vaso,
el teléfono de pared y el hueco de la escalera. Abajo, a la izquierda, el salón de la vecina y, a la derecha, la
portería con su mostrador, los buzones y el administrador; entre los dos, la puerta de la vecina, vista de canto.

- `avisa`: el vaso rebosa y el charco crece; la persona descuelga el teléfono y la llamada baja por el cable hasta la
  portería, que se enciende. El administrador sale con su maletín.
- `gota`: (corte) una gota suelta y un vaso puesto a tiempo: no sale de ahí. No se llama a nadie (el teléfono sigue
  colgado), pero se apunta en el libro.
- `vecina`: (corte) el agua cala el forjado, mancha el techo de abajo y moja el sofá. La persona baja, llama a la
  puerta y la vecina se protege: aparta el sofá y abre un paraguas.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  avisa    1 caen tres gotas (4, 7 y 10) y el charco se ensancha; la persona salta hacia atrás      reposo 14-15
          16 va al teléfono, descuelga (21) y se lo lleva al oído (25)                              reposo 29-30
          31 baja la señal (31-33) y se enciende la portería (34); sale el administrador (36-42)    reposo 43-45
  gota    46 se hincha una gota; la persona pone el vaso debajo (51)                                reposo 57-58
          59 la gota cae en el vaso (63), el agua sube y se calma                                   reposo 71-72
          73 mira el teléfono y niega (77); lo apunta en el libro (79-81)                           reposo 83-85
  vecina  86 el agua cala el canto del forjado (89) y mancha el techo (92); gotea en el sofá (95);
             la persona echa a correr y baja por la escalera                                         reposo 99-100
         101 aparece en la portería, llama tres veces (106, 108, 110) y la vecina le abre (113)     reposo 114-115
         116 la vecina aparta el sofá (117-119), coge el paraguas (120) y lo abre (123)             reposo 127-130

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira. La
cámara mira desde arriba y nunca ve la cara de abajo de un techo: por eso la mancha sale en el canto del forjado y en
la pared.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, ball, base, box, brass, co, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims, spin, violet, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (7.1, 1.25, -14, 11)
ACCIONES = dict(avisa=[1, 45], gota=[46, 85], vecina=[86, 130])

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "tuberia": (-0.5773, 0.1646, 3.07),
    "administrador": (1.0926, -1.8183, 1.07),
    "libro": (-1.7676, 0.4167, 2.7185),
    "techo": (-1.0217, 1.0277, 1.52),
    "avisa": (0.7228, -0.0772, 2.99),
    "gota": (-0.6064, 0.0481, 2.28),
    "vecina": (-0.6936, -0.1363, 1.7),
    "foco": (-0.0242, -0.097, 1.95),
}
# El administrador ya fuera, la mancha entera, el teléfono al oído, el vaso en su sitio y el paraguas abierto.
LATE_ANCHORS = {"administrador": 42, "techo": 95, "avisa": 25, "gota": 51, "vecina": 123}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["vecina"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

MARFIL, MARFIL_2 = "#f1e4c6", "#e2cfa4"
PARED_1, PARED_0, RODAPIE = "#e9d6ab", "#a9c3ba", "#f6efe0"
CANTO = "#2b5f7c"  # el corte de muros y forjados
PARED_P, PARED_P_LUZ = "#34506a", "#ffe0a3"  # la portería, apagada y encendida
MADERA, MADERA_2, NOGAL = "#b98350", "#a3703f", "#7a4a28"
AGUA, AGUA_2, AGUA_3 = "#2f9fe6", "#7fd0ff", "#1c6fae"
OCRE = "#dd9a1f"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel
HOJA = "#3f8f78"

# Edificio: contorno, plantas y tabique de la vecina.
X0, X1, FRENTE, FONDO = -2.42, 2.42, -0.6, 0.8
P0, TECHO_0, P1, TECHO_1, TAPA = 0.45, 1.9, 2.04, 3.42, 3.52
CUBIERTA = 0.36  # la cubierta, cortada: empieza detrás de las cabezas
TABIQUE, PUERTA_Y, PUERTA_W, PUERTA_H = 0.86, 0.5, 0.56, 1.2
ESCALERA = (1.6, 2.2)  # vano de la escalera, igual en las dos plantas
# La gotera y lo que hay alrededor.
GX, GY, BOCA_Z = -0.6, 0.1, 2.93
VASO_R, VASO_H = 0.2, 0.44
LIBRO = (-1.82, 0.0, P1 + 0.66)
TELEFONO = (1.02, FONDO - 0.07, 2.86)
MOSTRADOR = (2.0, -0.22)
SOFA, SOFA_W = (GX, 0.27), 1.1
EMPUJE = -0.95  # lo que se aparta el sofá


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


def por_accion(avisa, gota, vecina):
    """Una función de la pose por acción: en cada corte se salta de una a otra. Admite listas de claves o un valor."""
    partes = [curva(*p) if isinstance(p, list) else (lambda f, p=p: p) for p in (avisa, gota, vecina)]
    return lambda f: partes[(f > ACCIONES["avisa"][1]) + (f > ACCIONES["gota"][1])](f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


LIBRO_R = (deg(52), 0, deg(10))


def en_libro(p):
    """Punto de las páginas (x, y a lo largo, z perpendicular) en la escena."""
    return suma(LIBRO, gira(p, LIBRO_R))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    escena = dict(
        tuberia=(GX, GY - 0.08, BOCA_Z + 0.14),  # la boca que gotea (siempre)
        administrador=(FUERA[0], FUERA[1] - 0.2, S + 0.72),  # ya en la calle, con su maletín (42-45)
        libro=en_libro((0.0, 0.0, 0.03)),  # las páginas (siempre)
        techo=(GX - 0.64, FONDO - 0.05, TECHO_0 - 0.38),  # la mancha, a la izquierda del paraguas (95-130)
        avisa=(0.72, 0.1, P1 + 0.95),  # el teléfono en el oído (25-45)
        gota=(GX, GY - VASO_R, P1 + 0.24),  # el vaso (51-85)
        vecina=(GX - 0.04, -0.3, 1.7),  # el paraguas abierto (123-130)
        foco=(0.0, -0.1, 1.95),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


FUERA = (1.5, -1.3)  # donde se para el administrador al salir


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


def enciende(ob, desde, hasta, salto=(0.5, 0.9, 1.12, 0.98, 1)):
    """Aparece en la pose `desde` con un salto que se asienta, y sigue encendido hasta `hasta`."""
    graba(ob, "scale", lambda f: salto[min(f - desde, len(salto) - 1)] if desde <= f <= hasta else HIDE)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto de la escena, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel, talla, detalle=ice):
        self.talla = talla
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, talla)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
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
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso, suelo, salta=lambda f: 0):
        """Por pose: sitio (x, y), giro e inclinación, punto de la escena al que mira, apertura de piernas, altura del
        suelo que pisa y salto."""
        self.sitio, self.giro, self.inclina = sitio, giro, inclina
        self.paso, self.suelo, self.salta = paso, suelo, salta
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
        cadera = (0, 0, 0.48 * self.talla)
        pie = self.talla * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48) + self.salta(f)
        return suma((*self.sitio(f), self.suelo(f) + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en la escena."""
        return suma(self.apoyo(f), gira(tuple(self.talla * c for c in p), self.vuelta(f)))

    def dentro(self, p, f):
        """Punto de la escena en el cuerpo (sin escalar): la inversa de `punto`."""
        r = self.vuelta(f)
        v = gira(gira(suma(p, self.apoyo(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return tuple(c / self.talla for c in v)

    def manos(self, gestos, tocan, objetos):
        """Por mano: gesto libre (en el cuerpo, con x hacia fuera), cuánto toca su objeto (0-1) y dónde está este."""
        for i in (0, 1):

            def destino(f, i=i):
                x, y, z = gestos[i](f)
                libre = self.punto((x * (-1, 1)[i], y, z), f)
                t = tocan[i](f)
                return mezcla(libre, objetos[i](f), t) if t else libre

            self.mano(i, destino)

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


def barra(par, a, b, ancho, color, y=0.0, fondo=0.012):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.8, fondo, ancho), color,
        0.005, (0, -atan2(dz, dx), 0))


def hacer_edificio(escena):
    """Plintos, forjados, muros en corte, paredes de fondo, suelos y cornisa. Devuelve la portería iluminada."""
    g = group("Edificio", escena)
    w, cy = X1 - X0, (FRENTE + FONDO) / 2
    d = FONDO - FRENTE
    box(g, (0, cy + 0.02, S + 0.035), (w + 0.16, d + 0.16, 0.07), CARA, 0.02)
    ea, eb = ESCALERA
    for z0, z1, pared in ((P0, TECHO_0, None), (P1, TECHO_1, PARED_1)):
        # Pared del fondo a los lados del vano de la escalera y sobre él.
        tramos = [(X0 + 0.1, ea, z0, z1), (eb, X1 - 0.1, z0, z1), (ea, eb, z0 + 1.2, z1)]
        for a, b, p, q in tramos:
            if pared:
                box(g, ((a + b) / 2, FONDO + 0.04, (p + q) / 2), (b - a, 0.08, q - p), pared, 0.004)
            else:
                for u, v, color in ((a, min(b, TABIQUE), PARED_0), (max(a, TABIQUE), b, PARED_P)):
                    if v > u:
                        box(g, ((u + v) / 2, FONDO + 0.04, (p + q) / 2), (v - u, 0.08, q - p), color, 0.004)
        # Hueco de la escalera: fondo oscuro, peldaños y cerco.
        cx = (ea + eb) / 2
        box(g, (cx, 1.5, (z0 + z1) / 2), (eb - ea + 0.2, 0.05, z1 - z0), CARA, 0.01)
        for s in (-1, 1):
            box(g, (cx + s * 0.35, 1.18, (z0 + z1) / 2), (0.05, 0.66, z1 - z0), CANTO, 0.01)
            box(g, (cx + s * 0.315, FONDO - 0.012, z0 + 0.6), (0.05, 0.05, 1.2), NOGAL, 0.012)
        box(g, (cx, FONDO - 0.012, z0 + 1.22), (0.69, 0.05, 0.05), NOGAL, 0.012)
        for k in range(4):
            box(g, (cx + 0.06, 1.42 - k * 0.02, z0 + 0.08 + k * 0.13), (0.5, 0.2 - k * 0.04, 0.05), MARFIL_2, 0.01)
    # Suelos de tabla y forjados con el corte a la vista.
    for z, cols in ((P0, (MADERA_2, MADERA)), (P1, (MADERA, "#c8935e"))):
        for i in range(6):
            y = FRENTE + d * (i + 0.5) / 6
            box(g, (0, y, z - 0.012), (w - 0.16, d / 6 - 0.008, 0.024), cols[i % 2], 0.005)
    box(g, ((TABIQUE + X1) / 2, cy, P0 + 0.004), (X1 - TABIQUE - 0.16, d - 0.02, 0.012), NIEBLA, 0.004)  # losa clara
    for k in range(4):
        box(g, (TABIQUE + 0.3 + k * 0.34, cy, P0 + 0.011), (0.014, d - 0.04, 0.004), rims, 0.001)
    box(g, (0, cy + 0.04, (TECHO_0 + P1) / 2 - 0.012), (w, d + 0.08, P1 - TECHO_0 - 0.024), MARFIL, 0.02)
    box(g, (0, FRENTE - 0.005, (TECHO_0 + P1) / 2 - 0.012), (w - 0.06, 0.02, 0.075), CANTO, 0.01)
    hondo, cz = FONDO + 0.12 - CUBIERTA, (TECHO_1 + TAPA) / 2
    box(g, (0, CUBIERTA + hondo / 2, cz), (w + 0.14, hondo, TAPA - TECHO_1), MARFIL, 0.025)
    box(g, (0, CUBIERTA - 0.006, cz), (w - 0.02, 0.02, 0.045), CANTO, 0.008)
    box(g, (0, CUBIERTA + hondo / 2 + 0.03, TAPA + 0.016), (w - 0.1, hondo - 0.12, 0.04), CELESTE, 0.012)
    # Muros de los lados: en el corte, porcelana con alma oscura.
    for s, x in ((-1, X0 + 0.05), (1, X1 - 0.05)):
        box(g, (x, cy + 0.04, (P0 + TECHO_1) / 2), (0.1, d + 0.08, TECHO_1 - P0), MARFIL, 0.014)
        box(g, (x, FRENTE - 0.005, (P0 + TECHO_1) / 2), (0.05, 0.02, TECHO_1 - P0 - 0.1), CANTO, 0.008)
    for a, b, z in ((X0 + 0.1, ea - 0.03, P1), (X0 + 0.1, TABIQUE - 0.05, P0), (TABIQUE + 0.05, ea - 0.03, P0)):
        box(g, ((a + b) / 2, FONDO - 0.015, z + 0.05), (b - a, 0.03, 0.09), RODAPIE, 0.01)
    # Tabique de la vecina: solo la parte del fondo y el dintel; la puerta queda en medio.
    box(g, (TABIQUE, (PUERTA_Y + FONDO) / 2 + 0.01, (P0 + TECHO_0) / 2), (0.1, FONDO - PUERTA_Y + 0.02, TECHO_0 - P0),
        MARFIL, 0.01)
    box(g, (TABIQUE, PUERTA_Y - PUERTA_W / 2 - 0.02, (P0 + PUERTA_H + 0.03 + TECHO_0) / 2),
        (0.1, PUERTA_W + 0.06, TECHO_0 - P0 - PUERTA_H - 0.03), MARFIL, 0.01)
    box(g, (TABIQUE, PUERTA_Y - PUERTA_W / 2, P0 + 0.008), (0.14, PUERTA_W, 0.016), brass(gold), 0.005)
    luz = group("Portería encendida", g)
    for a, b, p, q in ((TABIQUE + 0.05, ea - 0.035, P0 + 0.1, TECHO_0), (eb + 0.035, X1 - 0.1, P0, TECHO_0),
                       (ea - 0.035, eb + 0.035, P0 + 1.25, TECHO_0)):
        box(luz, ((a + b) / 2, FONDO - 0.004, (p + q) / 2), (b - a, 0.012, q - p), lit(PARED_P_LUZ, 0.75), 0.003)
    return luz


def hacer_puerta(escena):
    """La hoja de la puerta de la vecina, con cuarterones, pomos y mirilla por las dos caras. Origen en la bisagra."""
    p = group("Puerta de la vecina", escena, (TABIQUE, PUERTA_Y, P0 + 0.02))
    w, h = PUERTA_W, PUERTA_H
    box(p, (0, -w / 2, h / 2), (0.06, w - 0.01, h - 0.02), NOGAL, 0.014)
    for s in (-1, 1):
        for z, alto in ((0.3, 0.42), (0.85, 0.46)):
            box(p, (s * 0.03, -w / 2, z), (0.014, w - 0.16, alto), MADERA, 0.006)
            box(p, (s * 0.037, -w / 2, z), (0.012, w - 0.26, alto - 0.12), NOGAL, 0.005)
        ball(p, (s * 0.075, -w + 0.08, 0.58), 0.042, brass(gold), n=16)
        cyl(p, (s * 0.044, -w / 2, 0.92), 0.028, 0.02, brass(gold), 0.005, (0, pi / 2, 0), n=16)
    return p


def hacer_tuberia(escena):
    """Tubería a lo largo de la pared, con abrazaderas, y un ramal que viene hacia delante con su llave y su boca."""
    g = group("Tubería", escena)
    y, z = FONDO - 0.11, 3.16
    a, b = X0 + 0.1, ESCALERA[0] - 0.12
    cyl(g, ((a + b) / 2, y, z), 0.07, b - a, CELESTE, 0.015, (0, pi / 2, 0), n=32)
    for x in (-2.0, -1.2, 0.1, 0.8, 1.3):
        box(g, (x, FONDO - 0.04, z), (0.07, 0.09, 0.2), brass(gold), 0.012)
        cyl(g, (x, y, z), 0.085, 0.06, brass(gold), 0.012, (0, pi / 2, 0), n=28)
    r = group("Ramal", g, (GX, GY, BOCA_Z))
    hondo = y - GY
    cyl(r, (0, hondo, z - BOCA_Z), 0.1, 0.2, PORCELANA, 0.02, (0, pi / 2, 0), n=32)
    cyl(r, (0, hondo / 2 + 0.02, z - BOCA_Z), 0.07, hondo, CELESTE, 0.015, FRONT, n=32)
    cyl(r, (0, 0.16, z - BOCA_Z), 0.1, 0.07, brass(gold), 0.015, FRONT, n=6)  # tuerca
    ball(r, (0, 0, z - BOCA_Z), 0.085, CELESTE)
    cyl(r, (0, 0, 0.12), 0.07, 0.2, CELESTE, 0.015, n=32)
    cyl(r, (0, 0, 0.035), 0.095, 0.07, brass(gold), 0.015, n=6)
    cyl(r, (0, 0, 0.0), 0.055, 0.02, CARA, 0.004, n=24)
    cyl(r, (0, -0.1, z - BOCA_Z), 0.024, 0.1, brass(gold), 0.006, FRONT, n=16)
    rueda = group("Llave de paso", r, (0, -0.16, z - BOCA_Z))
    ring(rueda, Z, 0.095, 0.02, violet, rot=FRONT)
    for k in range(3):
        box(rueda, Z, (0.18, 0.018, 0.024), violet, 0.006, (0, pi * k / 3, 0))
    return r


def hacer_gota(escena, nombre="Gota"):
    """Una gota con su punta hacia arriba; el origen es esa punta."""
    g = group(nombre, escena)
    ball(g, (0, 0, -0.13), 0.085, lit(AGUA, 0.7), n=24)
    cyl(g, (0, 0, -0.055), 0.074, 0.11, lit(AGUA, 0.7), 0.004, n=24, top=0.006)
    ball(g, (-0.03, -0.07, -0.11), 0.022, lit(ice, 1.4), n=12)
    return g


def cae_gota(g, *viajes):
    """Cada viaje: (nace, se suelta, llega, desde, hasta). Con `llega` = None se queda colgando hasta `se suelta`."""

    def estado(f):
        for nace, suelta, llega, desde, hasta in viajes:
            if llega is None and nace <= f <= suelta:
                return desde, curva((nace, 0.35), (nace + 2, 0.7))(f)
            if llega is not None and nace <= f <= suelta:
                return desde, curva((nace, 0.3), (max(nace + 1, suelta - 3), 1.0))(f)
            if llega is not None and suelta < f <= llega:
                t = (f - suelta) / (llega - suelta)
                return mezcla(desde, suma(hasta, (0, 0, 0.16)), t * t), 1
        return viajes[0][3], HIDE

    graba(g, "location", lambda f: estado(f)[0])
    graba(g, "scale", lambda f: estado(f)[1])


def salpica(escena, *golpes):
    """Seis gotitas que saltan en arco en cada golpe (pose, punto, fuerza) y desaparecen a las cuatro poses."""
    for i in range(6):
        g = group("Salpicadura", escena)
        ball(g, Z, 0.036, lit(AGUA_2, 0.9), n=14)
        a = 2 * pi * i / 6 + 0.4

        def estado(f, a=a, i=i):
            for pose, p, k in golpes:
                if pose <= f <= pose + 3:
                    t = (f - pose + 0.6) / 3.8
                    r = k * (0.12 + 0.34 * t)
                    alto = k * (1.5 - 0.15 * (i % 2)) * t * (1 - t)
                    return (p[0] + r * cos(a), p[1] + 0.5 * r * sin(a), p[2] + alto), 1 - 0.5 * t
            return golpes[0][1], HIDE

        graba(g, "location", lambda f, e=estado: e(f)[0])
        graba(g, "scale", lambda f, e=estado: e(f)[1])


def hacer_charco(escena):
    """Charco macizo de lóbulos, con borde claro y brillos. Se agranda con la escala."""
    g = group("Charco", escena, (GX, GY, P1 + 0.002))
    for x, y, r in ((0, 0, 0.62), (-0.45, 0.06, 0.42), (0.46, -0.04, 0.42), (0.2, 0.1, 0.5), (-0.22, -0.08, 0.52)):
        p = group("Lóbulo", g, (x, y, 0), Z, (1, 0.74, 1))
        cyl(p, (0, 0, 0.014), r, 0.028, lit(AGUA_2, 0.5), 0.012, n=56)
        cyl(p, (0, 0, 0.024), r - 0.05, 0.034, lit(AGUA, 0.45), 0.012, n=56)
    for x, y, r in ((-0.35, -0.2, 0.13), (0.42, -0.16, 0.1), (0.1, 0.22, 0.12)):
        p = group("Brillo", g, (x, y, 0.042), Z, (1, 0.35, 1))
        cyl(p, Z, r, 0.006, lit(ice, 0.9), 0.002, n=32)
    return g


def hacer_vaso(escena):
    """Vaso de varillas y aros, para que se vea el agua dentro. Devuelve el vaso, el agua y su onda."""
    g = group("Vaso", escena)
    r, h = VASO_R, VASO_H
    cyl(g, (0, 0, 0.02), r, 0.04, PORCELANA, 0.012, n=48)
    for z, b in ((h, 0.018), (0.05, 0.014), (h * 0.5, 0.008)):
        ring(g, (0, 0, z), r, b, PORCELANA)
    for k in range(10):
        a = 2 * pi * (k + 0.5) / 10
        cyl(g, (r * cos(a), r * sin(a), h / 2), 0.009, h, PORCELANA, 0.003, n=12)
    agua = group("Agua del vaso", g, (0, 0, 0.04))
    cyl(agua, (0, 0, 0.5), r - 0.022, 1.0, lit(AGUA, 0.5), 0.0, n=48)
    onda = group("Onda", g)
    ring(onda, Z, 0.11, 0.012, lit(AGUA_2, 1.2))
    cyl(onda, (0, 0, -0.004), r - 0.024, 0.012, lit(AGUA_2, 0.7), 0.003, n=48)
    return g, agua, onda


def hacer_libro(escena):
    """El libro de la comunidad, abierto en un atril alto vuelto hacia la cámara. Devuelve los renglones y el visto."""
    x, y, z = LIBRO
    box(escena, (x, y + 0.12, P1 + 0.025), (0.42, 0.34, 0.05), NOGAL, 0.016)
    box(escena, (x, y + 0.14, (P1 + z) / 2 - 0.05), (0.09, 0.09, z - P1 - 0.05), NOGAL, 0.02)
    cyl(escena, (x, y + 0.14, P1 + 0.3), 0.07, 0.04, brass(gold), 0.01, n=24)
    g = group("Libro de la comunidad", escena, LIBRO, LIBRO_R)
    box(g, (0, 0, -0.065), (0.82, 0.58, 0.05), NOGAL, 0.016)
    box(g, (0, -0.28, -0.02), (0.8, 0.04, 0.08), brass(gold), 0.01)
    box(g, (0, 0.01, -0.03), (0.78, 0.5, 0.025), violet, 0.01)
    for s in (-1, 1):
        box(g, (s * 0.185, 0.01, -0.002), (0.36, 0.45, 0.034), ice, 0.012, (0, deg(-s * 4), 0))
        for k in range(5 if s < 0 else 2):
            box(g, (s * 0.185, 0.17 - k * 0.075, 0.02 + 0.0), (0.26 - 0.05 * (k % 2), 0.022, 0.006), rims, 0.002,
                (0, deg(-s * 4), 0))
    box(g, (0.0, -0.02, 0.016), (0.026, 0.5, 0.01), violet, 0.003)
    renglones = []
    for k, ancho in enumerate((0.26, 0.2)):
        r = group("Renglón", g, (0.06, 0.02 - k * 0.075, 0.025))
        box(r, (ancho / 2, 0, 0.004), (ancho, 0.034, 0.012), CARA, 0.003)
        renglones.append(r)
    visto = group("Visto", g, (0.2, -0.14, 0.034), (deg(-90), 0, 0))
    barra(visto, (-0.07, 0.01), (-0.02, -0.04), 0.038, OSCURO)
    barra(visto, (-0.02, -0.04), (0.09, 0.07), 0.038, OSCURO)
    return renglones, visto


def hacer_telefono(escena):
    """Teléfono de pared con disco, auricular a un lado y cable rizado. Devuelve el auricular, el cable y el piloto."""
    g = group("Teléfono", escena, TELEFONO)
    box(g, (0.06, 0.02, 0), (0.46, 0.1, 0.58), PORCELANA, 0.03)
    box(g, (0.12, -0.05, 0), (0.3, 0.1, 0.5), "#17507a", 0.035)
    cyl(g, (0.12, -0.11, 0.06), 0.125, 0.03, ice, 0.008, FRONT, n=44)
    cyl(g, (0.12, -0.13, 0.06), 0.05, 0.03, brass(gold), 0.008, FRONT, n=28)
    for k in range(9):
        a = deg(60 + k * 34)
        cyl(g, (0.12 + 0.088 * cos(a), -0.126, 0.06 + 0.088 * sin(a)), 0.016, 0.01, CARA, 0.002, FRONT, n=12)
    for k in range(3):
        box(g, (0.12, -0.102, -0.14 - k * 0.04), (0.18, 0.012, 0.018), ice, 0.004)
    for s in (-1, 1):
        box(g, (-0.11, -0.05, s * 0.1), (0.1, 0.12, 0.04), brass(gold), 0.01)
    piloto = group("Piloto del teléfono", g, (0.12, -0.11, 0.22))
    box(piloto, Z, (0.16, 0.02, 0.035), lit(co, 2.4), 0.008)
    a = group("Auricular", escena)
    cyl(a, (0, 0.02, 0), 0.034, 0.3, violet, 0.012, n=24)
    for s in (-1, 1):
        cyl(a, (0, -0.02, s * 0.15), 0.062, 0.09, violet, 0.02, FRONT, n=28, top=0.05)
    cable = group("Cable rizado", escena)  # de largo 1: se estira y se orienta entre sus dos extremos
    vueltas = 11
    hilo = [(0.03 * cos(pi * k / 3), 0.03 * sin(pi * k / 3), k / (6 * vueltas)) for k in range(6 * vueltas + 1)]
    line(cable, hilo, 0.009, CARA)
    return a, cable, piloto


AURICULAR = suma(TELEFONO, (-0.11, -0.15, 0))  # colgado


def hacer_porteria(escena):
    """Mostrador, buzones, lámpara, timbre y el cable del teléfono. Devuelve lo que se enciende o se mueve."""
    g = group("Portería", escena)
    x, y = MOSTRADOR
    box(g, (x, y, P0 + 0.27), (0.62, 0.26, 0.54), NOGAL, 0.025)
    for k in (-1, 0, 1):
        box(g, (x + k * 0.19, y - 0.135, P0 + 0.27), (0.15, 0.016, 0.4), MADERA, 0.008)
    box(g, (x, y - 0.01, P0 + 0.56), (0.7, 0.34, 0.05), MARFIL, 0.016)
    box(g, (x, y - 0.185, P0 + 0.56), (0.68, 0.014, 0.022), brass(gold), 0.005)
    cyl(g, (x + 0.2, y - 0.05, P0 + 0.6), 0.06, 0.025, brass(gold), 0.008, n=28)
    ball(g, (x + 0.2, y - 0.05, P0 + 0.615), (0.05, 0.05, 0.04), brass(gold), n=18)
    # Buzones.
    b = group("Buzones", g, (1.23, FONDO - 0.05, P0 + 0.66))
    box(b, (0, 0.0, 0), (0.56, 0.1, 0.52), CELESTE, 0.02)
    for i in range(3):
        for k in range(3):
            px, pz = -0.17 + i * 0.17, 0.15 - k * 0.15
            box(b, (px, -0.055, pz), (0.145, 0.02, 0.125), brass(gold) if (i, k) != (1, 1) else PORCELANA, 0.008)
            box(b, (px, -0.068, pz + 0.03), (0.09, 0.01, 0.018), CARA, 0.003)
    # Cable de la pared: oscuro y, encima, los tramos de la señal.
    cx = TELEFONO[0] + 0.06
    senales = []
    for a, c in ((TELEFONO[2] - 0.3, P1 + 0.02), (TECHO_0, P0 + 1.1)):
        barra(g, (cx, a), (cx, c), 0.026, CARA, FONDO - 0.02)
        s = group("Señal", g)
        barra(s, (cx, a), (cx, c), 0.05, lit(co, 2.2), FONDO - 0.035, 0.03)
        senales.append(s)
    timbre = group("Timbre", g, (cx, FONDO - 0.03, P0 + 1.05))
    cyl(timbre, Z, 0.085, 0.05, brass(gold), 0.012, FRONT, n=36, top=0.05)
    ball(timbre, (0, -0.035, 0), 0.026, CARA, n=14)
    s = group("Señal", timbre, (0, -0.01, 0))
    ring(s, Z, 0.11, 0.016, lit(co, 2.4), rot=FRONT)
    senales.append(s)
    lampara = group("Lámpara", g, (1.23, 0.48, TECHO_0))
    cyl(lampara, (0, 0, -0.1), 0.012, 0.2, CARA, 0.003, n=12)
    cyl(lampara, (0, 0, -0.23), 0.15, 0.1, CARA, 0.012, n=40, top=0.05)
    ball(lampara, (0, 0, -0.28), 0.07, MARFIL_2, n=20)
    bombilla = group("Lámpara encendida", lampara, (0, 0, -0.28))
    ball(bombilla, Z, 0.085, lit("#ffd27a", 3.2), n=20)
    ring(bombilla, (0, 0, 0.0), 0.16, 0.014, lit("#ffd27a", 1.8))
    return senales, timbre, lampara, bombilla


def hacer_salon(escena):
    """El salón de la vecina: alfombra, cuadro, estantería baja y el sofá, con su paño mojado. Devuelve el sofá."""
    g = group("Salón", escena)
    cyl(group("Alfombra", g, (GX, 0.02, P0 + 0.008), Z, (1, 0.5, 1)), Z, 0.82, 0.016, "#e8c48e", 0.005, n=64)
    ring(group("Cenefa", g, (GX, 0.02, P0 + 0.017), Z, (1, 0.5, 1)), Z, 0.68, 0.014, violet)
    cuadro = group("Cuadro", g, (-1.97, FONDO - 0.02, 1.36))
    marco(cuadro, 0, 0, 0, 0.56, 0.4, 0.05, NOGAL, 0.04)
    box(cuadro, (0, 0.005, 0), (0.54, 0.02, 0.38), "#cfe6f2", 0.005)
    cyl(cuadro, (0.13, -0.01, 0.07), 0.055, 0.012, "#ffd57a", 0.003, FRONT, n=28)
    for x, k, color in ((-0.12, 1.0, HOJA), (0.08, 0.75, "#2b7561")):
        box(cuadro, (x, -0.012, -0.045), (0.2 * k, 0.012, 0.2 * k), color, 0.005, (0, deg(45), 0))
    box(cuadro, (0, -0.02, -0.125), (0.5, 0.014, 0.13), HOJA, 0.004)
    planta = group("Planta", g, (0.14, 0.64, P0))
    cyl(planta, (0, 0, 0.11), 0.085, 0.22, PORCELANA, 0.015, n=32, top=0.11)
    cyl(planta, (0, 0, 0.222), 0.094, 0.01, NOGAL, 0.003, n=28)
    for k in range(7):
        a = 2 * pi * k / 7
        h = group("Hoja", planta, (0, 0, 0.2), (deg(24 + 8 * (k % 2)), 0, a))
        ball(h, (0, 0, 0.24), (0.05, 0.022, 0.22), (HOJA, "#2b7561")[k % 2], n=16)
    s = group("Sofá", escena, (*SOFA, P0))
    w = SOFA_W
    for x in (-w / 2 + 0.1, w / 2 - 0.1):
        for y in (-0.2, 0.2):
            ball(s, (x, y, 0.035), 0.04, brass(gold), n=14)  # ruedas
    box(s, (0, 0, 0.16), (w, 0.52, 0.17), violet, 0.05)
    for x in (-0.23, 0.23):
        box(s, (x, -0.03, 0.29), (0.44, 0.44, 0.13), "#b29cf6", 0.05)
        box(s, (x, 0.17, 0.5), (0.44, 0.15, 0.34), "#b29cf6", 0.06)
    box(s, (0, 0.23, 0.42), (w, 0.12, 0.5), violet, 0.05)
    for x in (-w / 2 + 0.06, w / 2 - 0.06):
        box(s, (x, 0, 0.3), (0.13, 0.54, 0.36), violet, 0.055)
    mojado = group("Mancha del sofá", s, (0, -0.06, 0.36))
    for x, r in ((0, 0.15), (-0.13, 0.09), (0.12, 0.1)):
        cyl(mojado, (x, 0, 0), r, 0.016, lit(AGUA, 0.5), 0.005, n=32)
    return s, mojado, cuadro


# Perfil de la cúpula: radio y caída desde la punta.
PERFIL = ((0.02, 0.0), (0.16, -0.03), (0.3, -0.09), (0.42, -0.17), (0.5, -0.27))
VARA = 0.64  # de la empuñadura a la punta


def hacer_paraguas(escena):
    """Paraguas con el origen en la empuñadura. Se pliega al estrechar y alargar la cúpula desde la punta."""
    g = group("Paraguas", escena)
    cyl(g, (0, 0, VARA / 2), 0.016, VARA, rims, 0.004, n=20)
    cyl(g, (0, 0, 0.0), 0.03, 0.14, NOGAL, 0.01, n=24)
    ring(g, (0.05, 0, -0.07), 0.05, 0.02, NOGAL, a0=pi, a1=2 * pi, rot=FRONT)
    cyl(g, (0, 0, VARA + 0.0), 0.016, 0.05, brass(gold), 0.005, n=16, top=0.006)
    c = group("Cúpula", g, (0, 0, VARA - 0.02))
    for k, ((r0, z0), (r1, z1)) in enumerate(zip(PERFIL, PERFIL[1:])):
        cyl(c, (0, 0, (z0 + z1) / 2), r1, z0 - z1 + 0.004, PORCELANA if k == 2 else mint, 0.003, n=48, top=r0)
    for k in range(8):
        a = 2 * pi * (k + 0.5) / 8
        line(c, [((r + 0.004) * cos(a), (r + 0.004) * sin(a), z + 0.006) for r, z in PERFIL], 0.011, OSCURO, soft=True)
        r, z = PERFIL[-1]
        ball(c, (r * cos(a), r * sin(a), z), 0.02, brass(gold), n=10)
    return g, c


def hacer_mancha(escena):
    """El agua que cala: franja en el canto del forjado, chorretones por fuera, y mancha con goterones en la pared."""
    canto = group("Agua en el forjado", escena, (GX, FRENTE - 0.02, TECHO_0 + 0.06))
    box(canto, Z, (1.7, 0.03, 0.135), lit(AGUA, 0.55), 0.012)
    for x, h in ((-0.62, 0.05), (-0.3, 0.1), (0.05, 0.07), (0.38, 0.12), (0.68, 0.05)):
        cyl(canto, (x, -0.004, -0.06 - h / 2), 0.032, h, lit(AGUA, 0.55), 0.01, n=20)
        ball(canto, (x, -0.004, -0.06 - h), 0.036, lit(AGUA, 0.55), n=14)
    pared = group("Mancha del techo", escena, (GX, FONDO - 0.01, TECHO_0))
    lobulos = ((-0.8, 0.2, -0.22), (-0.43, 0.3, -0.32), (0, 0.35, -0.4), (0.44, 0.29, -0.33), (0.8, 0.19, -0.21))
    for tono, crece, y in ((AGUA_3, 0.035, 0.0), (AGUA, 0.0, -0.012)):
        box(pared, (0, y, -0.14), (1.72 + 2 * crece, 0.012, 0.28), lit(tono, 0.35), 0.004)
        for x, r, z in lobulos:
            cyl(pared, (x, y, z), r + crece, 0.012, lit(tono, 0.35), 0.004, FRONT, n=56)
    goterones = []
    for x, h in ((-0.62, 0.62), (-0.3, 0.78), (0.18, 0.84), (0.56, 0.72)):
        t = group("Goterón", escena, (GX + x, FONDO - 0.03, TECHO_0 - 0.1))
        cyl(t, (0, 0, -h / 2), 0.028, h, lit(AGUA, 0.45), 0.008, n=18)
        ball(t, (0, 0, -h), 0.04, lit(AGUA, 0.45), n=14)
        goterones.append(t)
    return canto, pared, goterones


def hacer_maletin(escena):
    """Maletín que cuelga de su asa, que es el origen."""
    g = group("Maletín", escena)
    box(g, (0, 0, -0.17), (0.14, 0.4, 0.26), "#8a5530", 0.03)
    for s in (-1, 1):
        box(g, (s * 0.075, 0, -0.14), (0.014, 0.38, 0.03), brass(gold), 0.005)
        for y in (-0.1, 0.1):
            box(g, (s * 0.08, y, -0.14), (0.02, 0.05, 0.06), brass(gold), 0.008)
        cyl(g, (0, s * 0.06, -0.025), 0.013, 0.06, CARA, 0.004, n=12)
    cyl(g, Z, 0.018, 0.16, CARA, 0.006, FRONT, n=16)
    return g


def hacer_calle(escena):
    """Delante del edificio: losas hasta la portería, jardinera y un gato que mira hacia arriba."""
    for k in range(3):
        box(escena, (1.45 + 0.03 * k, -0.86 - k * 0.36, S + 0.012), (0.66, 0.3, 0.03), NIEBLA, 0.012)
    j = group("Jardinera", escena, (-1.75, -1.2, S))
    box(j, (0, 0, 0.1), (1.0, 0.28, 0.2), MARFIL, 0.03)
    box(j, (0, 0, 0.2), (1.06, 0.33, 0.05), CELESTE, 0.015)
    matas = []
    for k in range(5):
        m = group("Mata", j, (-0.4 + k * 0.2, 0, 0.21))
        ball(m, (0, 0, 0.05), (0.12, 0.12, 0.1), (HOJA, "#2b7561")[k % 2], n=16)
        ball(m, (0.02, -0.07, 0.12), 0.034, (violet, ice)[k % 2], n=12)
        matas.append(m)
    g = group("Gato", escena, (-0.35, -1.45, S), (0, 0, deg(18)))
    ball(g, (0, 0.05, 0.13), (0.12, 0.15, 0.14), "#4d5a66", n=20)
    ball(g, (0, -0.06, 0.1), (0.07, 0.06, 0.1), ice, n=16)
    cola = group("Cola", g, (0.06, 0.18, 0.05))
    line(cola, [(0, 0, 0), (0.12, 0.06, 0.02), (0.2, 0.02, 0.14), (0.16, 0.0, 0.26)], 0.026, "#4d5a66", soft=True)
    c = group("Cabeza del gato", g, (0, -0.06, 0.27))
    ball(c, Z, (0.1, 0.09, 0.085), "#4d5a66", n=20)
    for s in (-1, 1):
        cyl(c, (s * 0.06, 0, 0.085), 0.036, 0.07, "#4d5a66", 0.004, (0, deg(s * 14), 0), n=12, top=0.004)
        ball(c, (s * 0.038, -0.082, 0.015), (0.017, 0.012, 0.02), lit("#ffd57a", 1.2), n=10)
    return matas, c, cola


# Gestos ----------------------------------------------------------------------------------------------

BAJA, CADERA, SUSTO = (0.29, -0.12, 0.47), (0.27, -0.12, 0.56), (0.48, -0.22, 1.1)
SIEN, SENALA, ABRE = (0.22, -0.08, 1.16), (0.32, -0.36, 1.16), (0.46, -0.22, 0.84)
PECHO = (0.08, -0.27, 0.78)


def zancada(a, b, abre=22):
    """Claves de la apertura de piernas para andar entre dos poses, un paso cada dos poses."""
    claves, s = [(a, 0)], 1
    for f in range(a + 1, b, 2):
        claves.append((f, s * abre))
        s = -s
    return claves + [(b, 0)]


def anima_agua(escena):
    """La tubería, las gotas, el vaso, el charco y lo que cala abajo."""
    ramal = hacer_tuberia(escena)
    tos = temblor((1, 5), (5, 5), (8, 5), (46, 6), (59, 5), (86, 6))
    graba(ramal, "rotation_euler", lambda f: (0, deg(tos(f)), 0))
    boca = (GX, GY, BOCA_Z - 0.01)
    lleno = (GX, GY, P1 + VASO_H)
    cae_gota(
        hacer_gota(escena),
        (1, 1, 4, boca, lleno), (4, 5, 7, boca, lleno), (7, 8, 10, boca, lleno), (11, 17, None, boca, None),
        (18, 19, 22, boca, lleno), (23, 33, None, boca, None), (34, 35, 38, boca, lleno), (39, 45, None, boca, None),
        (46, 59, 63, boca, (GX, GY, P1 + 0.2)),
        (86, 87, 90, boca, lleno), (91, 92, 95, boca, lleno), (96, 130, None, boca, None),
    )
    arriba = suma(lleno, (0, 0, 0.02))
    salpica(escena, *[(f, arriba, k) for f, k in ((4, 0.8), (7, 1), (10, 1.1), (22, 0.8), (38, 0.8), (90, 1), (95, 1))],
            (63, (GX, GY, P1 + 0.24), 0.55))
    charco = hacer_charco(escena)
    ancho = por_accion(
        [(1, 0.34), (4, 0.36), (5, 0.66, "d"), (6, 0.62), (7, 0.63), (8, 0.86, "d"), (10, 0.84), (12, 1.03, "d"),
         (13, 1.0),
         (22, 1.0), (23, 1.03), (25, 1.0), (38, 1.0), (39, 1.03), (41, 1.0)],
        HIDE,
        [(86, 0.98), (87, 0.98), (91, 1.1, "d"), (95, 1.1), (97, 1.13), (98, 1.12)],
    )
    graba(charco, "scale", lambda f: (ancho(f), min(ancho(f), 1.02), 1) if ancho(f) > 0.01 else HIDE)

    vaso, agua, onda = hacer_vaso(escena)
    sitio = (GX, GY, P1)
    en_mano = (-0.98, -0.16, P1 + 0.42)
    viaje = curva((46, en_mano), (48, suma(en_mano, (-0.06, 0, 0.08))), (51, sitio, "a"),
                  (52, suma(sitio, (0, 0, 0.02))),
                  (53, sitio))
    ladea = curva((46, -10), (48, -14), (51, 0))
    baila = temblor((4, 3), (7, 3), (10, 3), (63, 7), (90, 3))
    graba(vaso, "location", lambda f: viaje(f) if 46 <= f <= 85 else sitio)
    graba(vaso, "rotation_euler", lambda f: (0, deg((ladea(f) if 46 <= f <= 85 else 0) + baila(f)), 0))
    tope = VASO_H - 0.045
    nivel = por_accion(tope, [(46, 0.05), (63, 0.05), (65, 0.25, "d"), (67, 0.18), (69, 0.21), (70, 0.2)], tope)
    graba(agua, "scale", lambda f: (1, 1, nivel(f)))
    late = temblor((4, 0.3), (7, 0.3), (10, 0.3), (22, 0.3), (38, 0.3), (63, 0.35), (66, 0.2), (90, 0.3), (95, 0.3))
    graba(onda, "location", lambda f: (0, 0, 0.045 + nivel(f)))
    graba(onda, "scale", lambda f: (1 + 0.1 * late(f), 1 + 0.1 * late(f), 1 + late(f)))

    canto, pared, goterones = hacer_mancha(escena)
    cala = curva((87, 0.1), (89, 0.45, "l"), (93, 1.06, "d"), (95, 1))
    graba(canto, "scale", lambda f: (cala(f), 1, 1) if f >= 88 else HIDE)
    mancha = curva((89, 0.15), (94, 1.07, "d"), (96, 1))
    graba(pared, "scale", lambda f: (mancha(f), 1, mancha(f)) if f >= 90 else HIDE)
    for k, t in enumerate(goterones):
        baja = curva((91 + k % 2, 0.1), (97 + k % 2, 1, "d"))
        graba(t, "scale", lambda f, b=baja, k=k: (1, 1, b(f)) if f >= 92 + k % 2 else HIDE)


def anima_telefono(escena, oido):
    """El auricular va de su horquilla al oído (`oido(f)`) en `avisa`; el resto del tiempo sigue colgado."""
    auricular, cable, piloto = hacer_telefono(escena)
    lleva = curva((21, 0), (25, 1))
    asoma = curva((20, 0), (21, 0.05), (22, 0.12), (25, 0))

    def sitio(f):
        if f > 45:
            return AURICULAR
        p = mezcla(AURICULAR, oido(f), lleva(f))
        return suma(p, (0, -asoma(f), 0))

    def postura(f):
        return (0, deg(mezcla(0, -14, lleva(f))), deg(mezcla(0, 74, lleva(f)))) if f <= 45 else Z

    graba(auricular, "location", sitio)
    graba(auricular, "rotation_euler", postura)
    raiz = suma(TELEFONO, (-0.06, -0.06, -0.27))
    graba(cable, "location", lambda f: raiz)

    def tramo(f):
        return suma(suma(sitio(f), gira((0, 0, -0.17), postura(f))), raiz, -1)

    graba(cable, "rotation_euler", lambda f: rumbo_a(tramo(f)))
    graba(cable, "scale", lambda f: (1, 1, largo(tramo(f))))
    visible(piloto, (23, 45))
    return sitio


def anima_vecino(escena):
    """La persona del piso de arriba: teléfono, vaso y libro, y la carrera escalera abajo."""
    p = Persona(escena, "Persona del piso", co, "#332435", "#be7556", 0.86)
    ball(p.cabeza, (0, 0.2, 0.22), 0.1, "#332435")  # moño
    charco, boca = (GX, -1.2, 2.1), (GX, -1.0, 3.1)
    tras_1, tras_0 = (1.9, 1.18), (1.9, 1.18)
    junto = (0.6, 0.22)
    ante_puerta = (1.24, 0.14)
    correr = [(91, (0.62, 0.1)), (93, (0.66, 0.08)), (97, (1.75, 0.5), "l"), (99, tras_1, "l"), (100, tras_1)]
    p.anda(
        sitio=por_accion(
            [(1, (0.3, 0.0)), (4, (0.3, 0.0)), (7, (0.52, 0.06), "d"), (16, (0.52, 0.06)), (20, junto)],
            [(46, (-1.22, 0.02)), (48, (-1.26, 0.02)), (51, (-1.08, 0.02)), (54, (-1.08, 0.02)), (57, (-1.14, 0.04)),
             (73, (-1.14, 0.04)), (78, (-1.24, 0.02)), (81, (-1.24, 0.02)), (83, (-1.0, 0.04))],
            correr + [(101, tras_0, "l"), (103, (1.72, 0.52), "l"), (105, ante_puerta, "l")],
        ),
        giro=por_accion(
            [(1, -48), (7, -30), (16, -30), (20, 62), (30, 62), (33, 34), (45, 34)],
            [(46, 46), (54, 46), (57, 30), (73, 30), (75, 44), (77, 40), (79, -26)],
            [(86, -40), (90, -20), (93, 60), (96, 110), (99, 180), (100, 180), (101, 0, "l"), (103, -30), (105, -72),
             (112, -72), (116, -72), (119, -50)],
        ),
        inclina=por_accion(
            [(1, 4), (3, 7), (6, -12, "d"), (9, 4), (12, 0), (16, 0), (18, 6), (20, 0), (21, 6), (25, -4), (28, 0),
             (33, 0), (36, 5), (39, 0)],
            [(46, -4), (48, -8), (51, 26, "a"), (53, 24), (56, 0), (60, 0), (62, 5), (65, -5), (68, 2), (70, 0),
             (73, 0),
             (76, -3), (79, 9), (81, 9), (83, 2)],
            [(86, 4), (88, 8), (91, -10, "d"), (93, 2), (94, 10), (99, 8), (100, 8), (101, 8, "l"), (104, 8), (105, 2),
             (106, 5), (107, 0), (108, 5), (109, 0), (110, 5), (112, 0), (116, 0), (119, -5), (122, 0)],
        ),
        mira=por_accion(
            [(1, charco), (15, charco), (18, (1.1, -0.6, 2.9)), (24, (1.1, -0.8, 2.9)), (28, (0.6, -3, 2.8)),
             (30, (0.6, -3, 2.8)), (33, (1.4, -2.4, 1.4)), (40, (1.6, -2.4, 1.0))],
            [(46, boca), (49, charco), (53, charco), (56, boca), (59, boca), (63, (GX, -0.9, 2.4)),
             (72, (GX, -0.9, 2.4)),
             (74, (1.0, -1.1, 2.8)), (75, (0.2, -1.4, 2.8)), (76, (1.4, -0.9, 2.8)), (77, (0.6, -1.3, 2.8)),
             (79, (-1.7, -0.5, 2.6)), (81, (-1.7, -0.5, 2.6)), (83, (-0.9, -3, 2.9))],
            [(86, charco), (91, charco), (94, (1.8, -0.2, 2.8)), (99, (1.8, 2, 2.8)), (100, (1.8, 2, 2.8)),
             (101, (1.6, -1.5, 1.3), "l"),
             (105, (0.6, -0.5, 1.4)), (113, (0.4, -0.7, 1.4)), (116, (0.4, -0.7, 1.4)), (119, (0.4, -1.2, 2.2)),
             (122, (-0.2, -1.4, 1.4))],
        ),
        paso=por_accion(
            [(3, 0), (5, -16), (7, 0)] + zancada(16, 20, 20),
            [(46, 0), (48, -8), (51, 16), (54, 0), (73, 0), (75, 0), (77, -14), (79, 0), (81, 0), (82, 14), (83, 0)],
            [(88, 0), (90, -12), (92, 0)] + zancada(93, 99, 26) + [(100, 0), (101, 22, "l"), (103, -24), (105, 0)],
        ),
        suelo=por_accion(P1, P1, [(96, P1), (99, P1 - 0.62, "a"), (100, P1 - 0.62), (101, P0, "l")]),
        salta=por_accion([(3, 0), (5, 0.07, "d"), (7, 0, "a")], 0, [(88, 0), (90, 0.05, "d"), (92, 0, "a")]),
    )

    def oido(f):
        return p.punto((0.265, -0.07, 1.12), f)

    auricular = anima_telefono(escena, oido)

    # El bolígrafo del libro, atado a su atril hasta que la mano lo usa.
    boli = group("Bolígrafo", escena)
    cyl(boli, (0, 0, 0.025), 0.004, 0.05, brass(gold), 0.001, n=12, top=0.02)
    cyl(boli, (0, 0, 0.14), 0.02, 0.18, OCRE, 0.005, n=18)
    reposo = (en_libro((0.12, -0.235, 0.05)), (deg(80), 0, deg(98)))
    escribe = curva((78, 0), (79, 1), (81, 1), (83, 0))
    renglon = curva((79, (0.06, 0.02, 0.03)), (80, (0.32, 0.02, 0.03), "l"), (80.2, (0.06, -0.055, 0.03)),
                    (81, (0.26, -0.055, 0.03), "l"))
    en_mano = (deg(40), deg(20), 0)

    def punta(f):
        return mezcla(reposo[0], en_libro(renglon(f)), escribe(f)) if 46 <= f <= 85 else reposo[0]

    def postura(f):
        return mezcla(reposo[1], en_mano, escribe(f)) if 46 <= f <= 85 else reposo[1]

    graba(boli, "location", punta)
    graba(boli, "rotation_euler", postura)

    def pluma(f):
        return suma(punta(f), gira((0, 0, 0.15), postura(f)))

    viaje = curva((46, (-0.98, -0.16, P1 + 0.42)), (48, (-1.04, -0.16, P1 + 0.5)), (51, (GX, GY, P1), "a"))

    def asa_vaso(f):
        return suma(viaje(f), (-VASO_R - 0.02, -0.04, VASO_H - 0.03))

    def nudillos(f):
        toque = curva((105, 0.3), (106, 0.0, "a"), (107, 0.16, "d"), (108, 0.0, "a"), (109, 0.16, "d"), (110, 0.0, "a"),
                      (112, 0.24, "d"))(f)
        return (TABIQUE + 0.1 + toque, 0.1, P0 + 0.86)

    vaiven = (suma(BAJA, (0, -0.2, 0.06)), suma(BAJA, (0, 0.2, 0.06)))
    corre = [(93, BAJA), (94, vaiven[0]), (96, vaiven[1]), (98, vaiven[0]), (99, BAJA)]
    corre_2 = [(93, BAJA), (94, vaiven[1]), (96, vaiven[0]), (98, vaiven[1]), (99, BAJA)]
    p.manos(
        gestos=(
            por_accion(
                [(1, CADERA), (3, CADERA), (6, SUSTO, "d"), (9, ABRE), (12, CADERA), (16, CADERA), (18, BAJA),
                 (27, BAJA),
                 (29, CADERA), (33, CADERA), (36, ABRE), (38, suma(ABRE, (0, 0, -0.08))), (40, ABRE), (42, CADERA)],
                [(46, SIEN), (49, CADERA), (59, CADERA), (63, PECHO), (77, PECHO)],
                [(86, CADERA), (88, CADERA), (91, SIEN, "d")] + corre + [(100, BAJA), (101, vaiven[0], "l"),
                                                                         (103, vaiven[1]), (105, BAJA),
                                                                         (116, BAJA), (119, SENALA),
                                                                         (121, suma(SENALA, (0, 0, -0.06))),
                                                                         (123, SENALA)],
            ),
            por_accion(
                [(1, BAJA), (3, BAJA), (6, SUSTO, "d"), (9, ABRE), (12, BAJA)],
                [(46, BAJA), (56, CADERA), (74, CADERA), (75, (0.36, -0.36, 0.9)), (76, (0.52, -0.3, 0.9)),
                 (77, (0.34, -0.36, 0.9)),
                 (79, CADERA)],
                [(86, BAJA), (88, BAJA), (91, SIEN, "d")] + corre_2 + [(100, BAJA), (101, vaiven[1], "l"),
                                                                       (103, vaiven[0]), (105, PECHO),
                                                                       (112, PECHO), (114, BAJA)],
            ),
        ),
        tocan=(
            por_accion(0, [(76, 0), (78, 1), (81, 1), (83, 0)], [(104, 0), (106, 1), (110, 1), (113, 0)]),
            por_accion([(18, 0), (21, 1)], [(46, 1), (52, 1), (55, 0)], 0),
        ),
        objetos=(
            lambda f: nudillos(f) if f > 85 else pluma(f),
            lambda f: suma(auricular(f), (0.0, -0.03, -0.02)) if f <= 45 else asa_vaso(f),
        ),
    )


def anima_administrador(escena):
    p = Persona(escena, "Administrador", "#3b4a7a", "#8d8f96", "#e0ab86", 0.88, brass(gold))
    for s in (-1, 1):
        ring(p.cabeza, (s * 0.078, -0.195, 0.15), 0.05, 0.01, CARA, rot=FRONT)  # gafas
    ball(p.cabeza, (0, -0.19, 0.07), (0.08, 0.03, 0.028), "#8d8f96", n=16)  # bigote
    tras, esquina, umbral = (2.02, 0.14), (1.46, 0.08), (1.46, -0.5)
    lee = (2.0, -0.6, 1.0)
    p.anda(
        sitio=por_accion([(35, tras), (37, esquina, "l"), (39, umbral, "l"), (42, FUERA, "l")], tras, tras),
        giro=por_accion([(1, -8), (33, -8), (35, -40), (36, -70), (38, -20), (40, 4), (42, 4), (43, 8)], -8, -8),
        inclina=por_accion([(1, 6), (31, 6), (33, -5, "d"), (34, 8), (37, 7), (41, 7), (42, -3), (43, 0)], 6, 4),
        mira=por_accion([(1, lee), (30, lee), (33, (1.4, -1.0, 2.0)), (35, (1.3, -0.8, 1.2)), (38, (1.4, -3, 1.2)),
                         (41, (1.4, -3, 1.4)), (43, (0.9, -3.4, 2.4))],
                        [(46, lee), (63, lee), (65, (1.6, -1.2, 1.7)), (68, lee)],
                        [(86, lee), (100, lee), (103, (0.6, -0.8, 1.5)), (113, (0.4, -0.8, 1.5)),
                         (115, (0.4, -0.8, 1.5)), (117, (0.2, -1, 1.5)),
                         (120, (-0.4, -1.2, 1.5))]),
        paso=por_accion([(34, 0)] + zancada(35, 42, 24), 0, 0),
        suelo=por_accion([(39, P0), (40, S, "a")], P0, P0),
    )
    maletin = hacer_maletin(escena)
    sobre = (MOSTRADOR[0] - 0.16, MOSTRADOR[1] + 0.0, P0 + 0.585 + 0.3)
    coge = curva((33, 0), (35, 0), (37, 1))
    alza = curva((34, 0), (35, 0.06), (36, 0.1), (37, 0))
    mano = (0.31, -0.06, 0.44)

    def asa(f):
        return suma(mezcla(sobre, p.punto(mano, f), coge(f)), (0, 0, alza(f))) if f <= 45 else sobre

    rumbo = por_accion([(34, 84), (38, -20), (40, 4), (42, 4), (43, 8)], 84, 84)
    mece = curva((37, 0), (39, 12), (41, -12), (43, 0))
    graba(maletin, "location", asa)
    graba(maletin, "rotation_euler", lambda f: (deg(mece(f)), 0, deg(rumbo(f))))
    apoya = (0.2, -0.3, 0.62)
    p.manos(
        gestos=(
            por_accion([(1, apoya), (32, apoya), (34, BAJA), (40, BAJA), (43, CADERA)], apoya, apoya),
            por_accion([(1, apoya), (32, apoya)], apoya, apoya),
        ),
        tocan=(lambda f: 0, por_accion([(32, 0), (34, 1)], 0, 0)),
        objetos=(asa, asa),
    )


def anima_vecina(escena, sofa, mojado, pomo):
    """La vecina de abajo: se sobresalta, abre la puerta (`pomo(f)`), aparta el sofá y abre el paraguas."""
    p = Persona(escena, "Vecina", OCRE, "#c9ccd2", "#c98a62", 0.82, MARFIL)
    ball(p.cabeza, (0, 0.12, 0.36), 0.1, "#c9ccd2")  # moño alto
    empuja = curva((117, 0), (119, EMPUJE - 0.04, "d"), (120, EMPUJE))
    graba(sofa, "location", lambda f: (SOFA[0] + empuja(f), SOFA[1], P0))
    frena = temblor((119, 2))
    graba(sofa, "rotation_euler", lambda f: (0, 0, deg(frena(f))))
    moja = curva((94, 0.3), (96, 1.15, "d"), (98, 1))
    graba(mojado, "scale", lambda f: (moja(f), moja(f), 1) if f >= 95 else HIDE)
    quieta, aparta, empieza = (0.05, -0.34), (0.22, -0.34), (SOFA[0] + SOFA_W / 2 + 0.36, 0.16)
    junto_sofa, junto_puerta, atras = (0.2, -0.2), (0.48, -0.32), (0.16, -0.22)
    final = (GX + 0.22, -0.08)
    boca_techo, puerta = (GX, -1.0, 2.1), (1.1, -0.8, 1.2)
    lee = (-0.1, -2.6, 0.9)
    p.anda(
        sitio=por_accion(quieta, quieta, [(95, quieta), (98, aparta, "d"), (100, aparta), (102, junto_sofa),
                                          (103, junto_sofa),
                                          (106, junto_puerta), (110, junto_puerta), (113, atras),
                                          (115, atras), (117, empieza), (119, suma(empieza, (EMPUJE - 0.04, 0)), "d"),
                                          (120, suma(empieza, (EMPUJE, 0))), (123, final)]),
        giro=por_accion([(1, 8), (33, 8), (36, 34), (45, 34)], 8,
                        [(86, 8), (95, 8), (98, -28), (100, -28), (102, -50), (103, -50), (106, 72), (110, 72),
                         (113, 56), (115, 56), (117, -76),
                         (120, -80), (123, -14)]),
        inclina=por_accion(4, 4, [(86, 4), (94, 4), (97, -13, "d"), (99, 0), (100, 0), (102, 8), (103, 8), (105, 0),
                                  (108, 0),
                                  (110, 8), (112, -6), (114, 0), (115, 0), (117, 20), (119, 18),
                                  (121, 4), (123, -6), (125, 0)]),
        mira=por_accion([(1, lee), (32, lee), (36, (1.5, -2, 1.3))], [(46, lee), (60, lee), (64, (GX, -1.6, 1.9)),
                                                                      (68, lee)],
                        [(86, lee), (93, lee), (97, boca_techo), (104, boca_techo), (107, puerta), (115, puerta),
                         (117, (-0.9, -0.6, 1.0)), (120, (-0.9, -0.6, 1.0)), (123, (GX - 0.3, -1.4, 2.0)),
                         (126, (-0.7, -2.4, 1.6))]),
        paso=por_accion(0, 0, [(95, 0), (97, -14), (99, 0), (100, 0), (101, 12), (102, 0), (103, 0), (104, 18),
                               (105, -18), (106, 0), (110, 0), (111, -14), (112, 14), (113, 0), (115, 0), (116, 18),
                               (117, -24),
                               (118, 24), (119, -20), (120, 0), (121, 0), (122, 12), (123, 0)]),
        suelo=lambda f: P0,
        salta=por_accion(0, 0, [(95, 0), (97, 0.08, "d"), (99, 0, "a")]),
    )
    # El paraguas cuelga del respaldo, por fuera, hasta que lo coge.
    paraguas, cupula = hacer_paraguas(escena)
    colgado = (SOFA_W / 2 + 0.06, 0.16, 0.0)
    en_alto = (GX - 0.04, 0.02, P0 + 0.75)
    coge = curva((120, 0), (123, 1))

    def empunadura(f):
        cuelga = (SOFA[0] + empuja(f) + colgado[0], SOFA[1] + colgado[1], P0 + VARA + 0.06)
        arco = 0.1 * 4 * coge(f) * (1 - coge(f))
        return suma(mezcla(cuelga, en_alto, coge(f)), (0, -arco, 0.0))

    graba(paraguas, "location", empunadura)
    graba(paraguas, "rotation_euler", lambda f: (0, deg(180 + 180 * coge(f)), 0))
    abre = curva((121, 0), (122, -0.04), (123, 1.06, "a"), (124, 0.97), (125, 1))
    graba(cupula, "scale", lambda f: mezcla((0.12, 0.12, 1.9), (1, 1, 1), abre(f)))

    def brazo_sofa(y):
        return lambda f: (SOFA[0] + empuja(f) + SOFA_W / 2 + 0.05, SOFA[1] + y, P0 + 0.5)

    taza = group("Taza", escena)
    cyl(taza, (0, 0, 0.0), 0.05, 0.11, PORCELANA, 0.01, n=28)
    ring(taza, (0.055, 0, 0), 0.03, 0.01, PORCELANA, rot=FRONT)
    cyl(taza, (0, 0, 0.052), 0.04, 0.008, "#6b4327", 0.003, n=24)
    # La taza de la tarde: en la mano, y al brazo del sofá cuando hay que moverse.
    deja = curva((100, 0), (103, 1))

    def sitio_taza(f):
        mano = p.punto((0.1, -0.33, 0.8), f)
        brazo = (SOFA[0] + empuja(f) + SOFA_W / 2 - 0.07, SOFA[1] - 0.2, P0 + 0.535)
        return mezcla(mano, brazo, deja(f)) if f > 85 else mano

    graba(taza, "location", sitio_taza)
    sujeta = (0.02, -0.31, 0.76)
    p.manos(
        gestos=(
            por_accion(CADERA, CADERA, [(86, CADERA), (94, CADERA), (97, SUSTO, "d"), (99, ABRE), (100, ABRE),
                                        (104, CADERA),
                                        (115, CADERA)]),
            por_accion(sujeta, sujeta, [(86, sujeta), (100, sujeta), (103, BAJA), (108, BAJA), (113, ABRE),
                                        (114, ABRE), (115, ABRE),
                                        (123, CADERA), (126, CADERA)]),
        ),
        tocan=(por_accion(0, 0, [(100, 0), (101, 1), (103, 1), (105, 0), (115, 0), (117, 1)]),
               por_accion(0, 0, [(107, 0), (109, 1), (111, 1), (112, 0), (115, 0), (117, 1), (120, 1), (122, 0)])),
        objetos=(
            lambda f: suma(sitio_taza(f), (0.02, -0.07, 0)) if f < 110 else (
                mezcla(brazo_sofa(0.14)(f), empunadura(f), curva((119, 0), (120, 1))(f))),
            lambda f: pomo(f) if f < 114 else brazo_sofa(-0.2)(f),
        ),
    )
    # El agua de abajo: dos gotas en el sofá y otra que ya da en el paraguas.
    techo = (GX, 0.14, TECHO_0 - 0.02)
    asiento = (GX, 0.2, P0 + 0.36)
    cae_gota(hacer_gota(escena, "Gota de abajo"), (90, 92, 95, techo, asiento), (97, 106, None, techo, None),
             (107, 107, 110, techo, asiento), (111, 119, None, techo, None))
    cima = (en_alto[0], en_alto[1] - 0.2, en_alto[2] + VARA - 0.02)
    salpica(escena, (95, suma(asiento, (0, 0, 0.02)), 0.8), (110, suma(asiento, (0, 0, 0.02)), 0.6), (123, cima, 0.7))


def anima_porteria(escena, luz):
    senales, timbre, lampara, bombilla = hacer_porteria(escena)
    suena = temblor((33, 22), (34, 16))
    graba(timbre, "rotation_euler", lambda f: (0, deg(suena(f)), 0))
    for s, a in zip(senales, (31, 32, 33)):
        visible(s, (a, 45), (86, FIN))
    visible(luz, (34, 34), (36, 45), (86, FIN))
    graba(bombilla, "scale", lambda f: 1 if f in (34,) or 36 <= f <= 45 or f >= 86 else HIDE)
    mece = temblor((34, 12), (106, 5), (110, 5))
    graba(lampara, "rotation_euler", lambda f: (0, deg(mece(f)), 0))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    luz = hacer_edificio(escena)
    anima_agua(escena)
    renglones, visto = hacer_libro(escena)
    for r, a in zip(renglones, (79, 80)):
        graba(r, "scale", lambda f, a=a: (min(1, f - a), 1, 1) if a < f <= 85 else HIDE)
    enciende(visto, 82, 85, salto=(1.4, 1))
    anima_vecino(escena)
    anima_porteria(escena, luz)
    anima_administrador(escena)
    puerta = hacer_puerta(escena)
    abre = curva((110, 0), (111, -20), (113, -97, "d"), (114, -90))
    golpes = temblor((106, 2.5), (108, 2.5), (110, 2.5))

    def hoja(f):
        return (0, 0, deg(abre(f) + (golpes(f) if f < 111 else 0)))

    graba(puerta, "rotation_euler", hoja)
    sofa, mojado, cuadro = hacer_salon(escena)
    anima_vecina(
        escena, sofa, mojado,
        lambda f: suma((TABIQUE, PUERTA_Y, P0 + 0.02), gira((-0.1, -PUERTA_W + 0.08, 0.58), hoja(f))),
    )
    baila = temblor((108, 4), (119, 5))
    graba(cuadro, "rotation_euler", lambda f: (0, deg(baila(f)), 0))
    matas, gato, cola = hacer_calle(escena)
    brisa = temblor((9, 8), (39, 9), (63, 6), (109, 6))
    for k, m in enumerate(matas):
        graba(m, "rotation_euler", lambda f, s=(-1) ** k: (0, deg(s * brisa(f)), 0))
    sigue = por_accion([(1, (10, 0)), (3, (-22, 10)), (34, (-22, 10)), (38, (0, 46)), (42, (-6, 50))],
                       [(46, (-22, 10)), (60, (-22, 10)), (63, (-8, 10)), (67, (-20, 10)), (74, (-20, 10)),
                        (77, (-20, -24))],
                       [(86, (-22, 10)), (92, (-12, 6)), (102, (-12, 6)), (106, (-6, 38)), (116, (-6, 38)),
                        (120, (-8, -6))])
    graba(gato, "rotation_euler", lambda f: (deg(sigue(f)[0]), 0, deg(sigue(f)[1])))
    menea = curva((1, 0), (5, 18), (9, -10), (12, 0), (46, 0), (50, 16), (54, 0), (64, 0), (67, -14), (69, 0), (88, 0),
                  (92, 18), (96, 0), (117, 0), (121, 14), (125, 0))
    graba(cola, "rotation_euler", lambda f: (0, 0, deg(menea(f))))
    return dict(ACCIONES)
