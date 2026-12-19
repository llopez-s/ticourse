"""Una reforma de cocina en teja, madera y azulejo marfil (analogía, «imagen · no es el Consorcio»).

La dueña decide cómo será la cocina; el albañil, de peto azul, la monta siguiendo el plano; la fontanera, de verde,
llega después y solo entra cuando hay permiso por escrito. A la izquierda, la mesa inclinada y la pared de ladrillo
donde acaba el plano; en el centro, la encimera y, encima, los huecos de los dos muebles altos, marcados a trazos; a la
derecha, la puerta de casa, con un cristal grande, una campana y un piloto. El mueble naranja, que nadie ha pedido,
espera sobre la encimera desde el principio.

- `decide`: la dueña desenrolla el plano, elige una puerta de mueble y clava el plano en la pared: ella decide.
- `planos`: (sigue) el albañil coloca el mueble que pide el plano; prueba con el naranja, ella niega y lo devuelve.
- `llama`: (sigue) la fontanera llama al cristal. El albañil va a abrir, la dueña alza la mano y la puerta no se mueve.
- `permiso`: (sigue) el albañil lleva un papel a la dueña, ella lo lee y lo firma; el piloto pasa a menta y entra la
  fontanera.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  decide      1 el rollo corre por la mesa y deja el plano abierto (10)
             14 el albañil sube dos puertas de mueble y las sopesa; ella señala la azul petróleo (21), que gana
             27 lleva el plano a la pared, lo clava de una palmada (34) y se enciende el aro; él apoya las puertas
  planos     41 ella señala el plano (45) y la pared (49); él asiente
             55 él recoge de la tarima el mueble azul petróleo (59) y lo trae al centro (65)
             67 lo acerca al plano: su dibujo se enciende (69), lo sube y lo encaja (74)
             79 coge el naranja y lo enseña (81); ella niega; vuelve a la encimera (85) y él se aparta
  llama      91 la fontanera llega tras el cristal y llama tres veces (96, 98, 100); la campana suena
            106 él alarga la mano hacia el pomo (109), ella alza la suya, el piloto se pone coral y él se retira
  permiso   121 él coge el papel de la tarima (125) y se lo lleva (129); lo leen entre los dos
            135 ella firma (139); piloto en menta (140), la puerta se abre y entra la fontanera con su caja (147)

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, amber, ball, base, box, brass, coral, cyl, gold, group, ice, ink, lit, mint, move, ring, rims, spin, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (7.0, 1.1, -28, 18)
ACCIONES = dict(decide=[1, 40], planos=[41, 90], llama=[91, 120], permiso=[121, 150])
# Cada punto solo existe desde su pose.
LATE_ANCHORS = {"plano": 34, "decide": 37, "mueble": 74, "planos": 85, "llama": 96, "papel": 130, "permiso": 147}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "plano": (-1.1634, 1.3265, 1.725),
    "decide": (-2.135, 1.0457, 1.791),
    "mueble": (-0.4482, 0.6098, 2.077),
    "planos": (0.2602, 0.2082, 1.615),
    "puerta": (1.4422, -0.1462, 2.539),
    "llama": (1.4841, -0.0439, 1.527),
    "papel": (-0.8097, -1.0543, 1.351),
    "permiso": (0.8481, -1.0761, 1.285),
    "foco": (-0.1849, 0.1209, 1.56),
}

S = 0.35  # la tapa de la peana
SF = S + 0.04  # la tarima de la cocina
GIRO = CAMERA[2]
FIN = ACCIONES["permiso"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

TEJA, TEJA_2, JUNTA = "#c0674a", "#d07d5c", "#e8b79a"
MADERA, MADERA_2, NOGAL = "#c98f57", "#b57a45", "#6f4529"
MARFIL, MARFIL_2 = "#f3ead6", "#e6d8bb"
PETROLEO, PETROLEO_2 = "#1f7f8a", "#17616b"
NARANJA, NARANJA_2 = "#ff8a1f", "#d96c0c"
AZULON, COBRE = "#2459b0", "#c9713f"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel

# Pared: su cara es el plano y = PY. Cocina de X0 a X1 y, desde ahí, el tramo de la puerta.
PY, X0, X1, X2, ALTO = 0.8, -2.5, 0.72, 2.0, 2.62
# Encimera: de CX0 a CX1, borde delantero y altura.
CX0, CX1, CY, CZ = -1.02, 0.5, 0.44, 1.12
# Muebles altos: medidas (ancho, fondo, alto), los dos huecos y su altura.
MW, MD, MH = 0.62, 0.3, 0.56
HUECO_A, HUECO_B, MZ = -0.62, 0.12, 1.92
NARANJA_CASA = (0.22, PY - MD / 2 - 0.02, CZ + MH / 2)
# Plano: medidas, centro en la mesa inclinada y en la pared, y radio del aro.
PW, PH, MESA, TILT = 0.96, 0.68, (-1.5, -0.86, 1.04), 35
PARED, ARO = (-1.66, PY - 0.02, 1.62), 0.64
# Tarima con el mueble y la carpeta: centro, medidas y altura de su tapa.
TX, TY, TZ = 0.95, -1.16, SF + 0.12
CAJA_X, CAJA_Z = 1.32, TZ + 0.3  # la caja en la que espera la carpeta
MUEBLE_CASA = (0.67, TY + 0.02, TZ + MH / 2)
# Puerta de casa: vano, bisagra a la derecha, alto, pomo y cristal.
VX0, VX1, VZ = 0.9, 1.82, 2.16
POMO = (VX0 + 0.1, PY - 0.08, 1.2)
CRISTAL = (1.15, PY + 0.06, 1.42)
PAPEL_W, PAPEL_H = 0.5, 0.62
PAPEL_FIRMA = (-0.2, -0.98, 1.2)
E = 1.1  # escala de las personas
# Todo el decorado va en «Escena», algo ampliado desde el suelo y adelantado.
K, AVANZA = 1.1, -0.2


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


def por_accion(*partes):
    """Una función de la pose por acción, en orden: en cada corte se salta de una a otra. Admite claves o un valor."""
    fs = [curva(*p) if isinstance(p, list) else p if callable(p) else (lambda f, p=p: p) for p in partes]
    finales = [b for _, b in ACCIONES.values()]
    return lambda f: fs[next(i for i, b in enumerate(finales) if f <= b)](f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def mundo(p):
    """De la escena (girada como la cámara, ampliada y adelantada) al mundo."""
    return gira((p[0] * K, p[1] * K + AVANZA, S + (p[2] - S) * K), (0, 0, deg(GIRO)))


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


def enciende(ob, *tramos, salto=(0.7, 1.1, 1)):
    """Solo se ve en los tramos [(primera pose, última, con salto)]. Con salto, al aparecer crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto del grupo en el que está la persona, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel="#be7556", suelo=S, camisa=ice):
        self.raiz, self.suelo = group(nombre, parent), suelo
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), camisa, 0.012)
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

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0, salta=lambda f: 0, niega=lambda f: 0):
        """Por pose: sitio (x, y), giro e inclinación, punto al que mira, apertura de piernas, salto y giro añadido
        de la cabeza (para negar)."""
        self.sitio, self.giro, self.inclina, self.paso, self.salta = sitio, giro, inclina, paso, salta
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-70, min(70, degrees(atan2(x, -y)))) + niega(f)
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
        return suma((*self.sitio(f), self.suelo + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en su grupo."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def dentro(self, p, f):
        """La inversa de `punto`."""
        r = self.vuelta(f)
        v = gira(gira(suma(p, self.apoyo(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return tuple(c / E for c in v)

    def mano(self, i, gesto, objeto=None, toca=lambda f: 0):
        """La mano `i` (0, la de -x; 1, la de +x) hace su `gesto(f)`, en el cuerpo y con x hacia fuera, o va al punto
        `objeto(f)` de la escena, según `toca(f)` (de 0 a 1)."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            x, y, z = gesto(f)
            t = toca(f)
            destino = (s * x, y, z) if t == 0 else mezcla((s * x, y, z), self.dentro(objeto(f), f), t)
            d = suma(destino, hombro, -1)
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


def frente(giro, d):
    """Desplazamiento (x, y) de `d` hacia donde mira quien tiene ese giro."""
    return d * sin(deg(giro)), -d * cos(deg(giro))


# Sitios de las tres personas (x, y).
MESA_D, PLANO_D, CENTRO_D, FIRMA_D = (-1.5, -0.2), (-2.16, 0.31), (-0.85, -0.1), (-0.68, -0.7)
MUESTRA_A, APOYA_A, TARIMA_A = (-0.15, -0.6), (-0.6, -0.02), (0.67, -0.65)
CARGA_A, ENCAJA_A, NARANJA_A = (-0.08, -0.02), (-0.14, 0.08), (0.22, 0.1)
APARTE_A, PUERTA_A, FIRMA_A = (0.68, -0.3), (0.74, 0.34), (0.28, -0.66)
FUERA_F, DENTRO_F = (1.36, 1.26), (1.14, -0.1)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    plano: el plano clavado (desde 34). decide: la cabeza de la dueña, junto al plano (37-90). mueble: el mueble en su
    hueco (desde 74). planos: el naranja, otra vez en la encimera (desde 85; también 1-78). puerta: el piloto de la
    puerta (siempre; coral 110-139, menta 140-150). llama: el cristal donde golpean los nudillos (desde 96). papel: la
    hoja entre los dos (desde 130). permiso: la fontanera, ya dentro (desde 147)."""
    escena = dict(
        plano=(PARED[0] + 0.16, PARED[1] - 0.03, PARED[2] - 0.02),
        decide=(PLANO_D[0], PLANO_D[1] - 0.2, 1.66),
        mueble=(HUECO_A, PY - MD - 0.02, MZ),
        planos=(NARANJA_CASA[0] - 0.1, PY - MD - 0.04, NARANJA_CASA[2] + 0.1),
        puerta=(1.22, PY - 0.12, 2.34),
        llama=(CRISTAL[0] + 0.06, PY - 0.02, CRISTAL[2]),
        papel=(PAPEL_FIRMA[0], PAPEL_FIRMA[1] - 0.03, PAPEL_FIRMA[2] + 0.06),
        permiso=(DENTRO_F[0], DENTRO_F[1] - 0.22, 1.2),
        foco=(-0.2, 0.2, 1.45),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


# Trayectorias ----------------------------------------------------------------------------------------

# El rollo del plano: su x sobre el papel. Lo que deja a la izquierda ya está abierto.
rollo = curva((1, -0.36), (2, -0.38), (9, PW / 2), (10, PW / 2 + 0.03, "d"), (11, PW / 2))
TUMBADO = -(90 - TILT)
_plano = curva(
    (28, (*MESA, TUMBADO)), (30, (-1.32, -0.44, 1.42, -18)), (31, (-1.2, -0.12, 1.56, 0)),
    (33, (-1.6, PY - 0.26, 1.68, 0)), (34, (*PARED, 0), "a"),
)

# El mueble azul petróleo: en la tarima, en brazos y en su hueco. Siempre da la cara a quien mira.
_mueble = curva(
    (66, (CARGA_A[0] - 0.64, CARGA_A[1], 1.3)), (67, (CARGA_A[0] - 0.64, CARGA_A[1], 1.27)),
    (69, (-0.85, 0.2, 1.62)), (70, (-0.85, 0.2, 1.62)), (71, (-0.8, 0.18, 1.5)), (73, (HUECO_A, 0.44, MZ + 0.03)),
    (74, (HUECO_A, PY - MD / 2, MZ), "a"),
)
_lleva = curva((59, TARIMA_A[1] - MUEBLE_CASA[1]), (62, 0.52), (65, 0.64))  # a qué distancia lo lleva
_alza = curva((59, MUEBLE_CASA[2]), (60, MUEBLE_CASA[2] + 0.06), (62, 1.28), (65, 1.3))


def mueble(a, f):
    if f <= 59:
        return MUEBLE_CASA
    if f >= 66:
        return _mueble(f)
    dx, dy = frente(a.giro(f), _lleva(f))
    return suma((*a.sitio(f), 0), (dx, dy, _alza(f)))


def naranja(a, f):
    """Centro y giro del mueble que nadie ha pedido. En brazos va unido al cuerpo del albañil; por detrás es igual."""
    if f <= 78 or f >= 85:
        return NARANJA_CASA, 0.0
    alto = curva((79, NARANJA_CASA[2]), (80, 1.5, "d"), (81, 1.36), (83, 1.36), (84, 1.5),
    (85, NARANJA_CASA[2], "a"))(f)
    d = curva((79, NARANJA_CASA[1] - NARANJA_A[1]), (81, 0.5), (83, 0.5), (85, NARANJA_CASA[1] - NARANJA_A[1]))(f)
    dx, dy = frente(a.giro(f), d)
    return suma((*a.sitio(f), 0), (dx, dy, alto)), a.giro(f) + 180


abre = curva((140, 0), (141, 10, "a"), (143, 78, "l"), (144, 104, "d"), (145, 97), (146, 100))


def hoja_puerta(x, y, z, f):
    """Punto de la hoja (x desde la bisagra, hacia la izquierda) en la escena."""
    return suma((VX1, PY, 0), gira((-x, y, z), (0, 0, deg(abre(f)))))


_papel = curva(
    (124, (CAJA_X, TY, CAJA_Z + 0.16, -60)), (125, (CAJA_X, TY - 0.06, CAJA_Z + 0.22, -50)),
    (127, (0.72, -0.98, 1.16, -8)),
    (129, (*PAPEL_FIRMA, 0)), (130, (PAPEL_FIRMA[0], PAPEL_FIRMA[1], PAPEL_FIRMA[2] - 0.03, 0)),
    (131, (*PAPEL_FIRMA, 0)),
    (139, (*PAPEL_FIRMA, 0)), (140, (PAPEL_FIRMA[0], PAPEL_FIRMA[1], PAPEL_FIRMA[2] + 0.07, 0), "d"),
    (141, (*PAPEL_FIRMA, 0), "a"),
)


def en(pose, punto_):
    """Función que da, por pose, un punto (fijo o por pose) de un objeto con `pose(f)` = (centro, rotación)."""

    def sitio(f):
        c, r = pose(f)
        return suma(c, gira(punto_(f) if callable(punto_) else punto_, r))

    return sitio


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.7, fondo, ancho), color,
        0.008, (0, -atan2(dz, dx), 0))


def trazo(par, pts, y, ancho, color):
    for a, b in zip(pts, pts[1:]):
        barra(par, a, b, y, ancho, 0.012, color)


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def a_trazos(par, x, y, z, w, h, color, n=5):
    """Contorno discontinuo."""
    for s in (-1, 1):
        for k in range(n):
            box(par, (x - w / 2 + w * (k + 0.5) / n, y, z + s * h / 2), (w / n * 0.62, 0.014, 0.026), color, 0.005)
            box(par, (x + s * w / 2, y, z - h / 2 + h * (k + 0.5) / n), (0.026, 0.014, h / n * 0.62), color, 0.005)


def hacer_mueble(par, nombre, color, oscuro, doble=False):
    """Mueble alto de dos puertas con tiradores de latón; el origen es su centro."""
    g = group(nombre, par)
    box(g, Z, (MW, MD - 0.04, MH), oscuro, 0.015)
    for cara in (-1, 1) if doble else (-1,):
        for s in (-1, 1):
            x, y = s * MW / 4, cara * (MD / 2 - 0.012)
            box(g, (x, y, 0), (MW / 2 - 0.014, 0.024, MH - 0.02), color, 0.012)
            box(g, (x, y + cara * 0.01, 0), (MW / 2 - 0.1, 0.014, MH - 0.12), oscuro, 0.01)
            box(g, (x, y + cara * 0.014, 0), (MW / 2 - 0.12, 0.014, MH - 0.14), color, 0.01)
            box(g, (s * 0.05, y + cara * 0.028, 0.0), (0.022, 0.022, 0.16), brass(gold), 0.008)
    box(g, (0, 0, MH / 2 + 0.012), (MW + 0.03, MD, 0.028), oscuro, 0.01)
    return g


def hacer_suelo(escena):
    """Tarima de lamas, recortada en redondo, y el descansillo de fuera."""
    n, y0, y1 = 14, -2.1, 0.86
    paso = (y1 - y0) / n
    for i in range(n):
        y = y0 + paso * (i + 0.5)
        w = (sqrt(2.93 ** 2 - (max(abs((y + s * paso / 2) * K + AVANZA) for s in (-1, 1))) ** 2)) / K
        x0, x1 = max(-w, X0), min(w, X2)
        corte = x0 + (x1 - x0) * (0.3, 0.62, 0.45, 0.78)[i % 4]
        for a, b, k in ((x0, corte, i), (corte, x1, i + 1)):
            box(escena, ((a + b) / 2, y, S + 0.02), (b - a - 0.012, paso - 0.01, 0.04),
                (MADERA, MADERA_2)[k % 2], 0.006)
    box(escena, (1.4, 1.27, S + 0.02), (1.2, 0.78, 0.04), NIEBLA, 0.015)
    box(escena, (1.36, 1.2, S + 0.045), (0.7, 0.4, 0.02), TEJA, 0.008)


def hacer_pared(escena):
    """La pared en corte: ladrillo a la izquierda, azulejo marfil a medio poner sobre la encimera y el tramo de la
    puerta. Devuelve la silueta del hueco que se ocupa."""
    g = group("Pared", escena)
    t, yc = 0.1, PY + 0.05
    for x0, x1, z0, z1 in ((X0, VX0, SF, ALTO), (VX1, X2, SF, ALTO), (VX0, VX1, VZ, ALTO)):
        c = TEJA if x0 == X0 else MARFIL
        box(g, ((x0 + x1) / 2, yc, (z0 + z1) / 2), (x1 - x0, t, z1 - z0), c, 0.01)
    box(g, ((X0 + X2) / 2, yc, ALTO + 0.035), (X2 - X0 + 0.06, 0.18, 0.08), NOGAL, 0.02)
    # Ladrillo: juntas e hiladas con algún ladrillo más claro.
    alto, largo_ = 0.155, 0.36
    for i in range(14):
        z = SF + alto * (i + 0.5)
        box(g, ((X0 - 1.0) / 2, PY - 0.002, z + alto / 2), (-1.0 - X0 - 0.02, 0.012, 0.014), JUNTA, 0.003)
        for k in range(5):
            x = X0 + largo_ * (k + (0.5 if i % 2 else 1.0))
            if x < -1.04:
                box(g, (x, PY - 0.002, z), (0.014, 0.012, alto), JUNTA, 0.003)
            if (3 * i + 2 * k) % 7 == 0 and x + largo_ < -1.04:
                box(g, (x + largo_ / 2, PY - 0.006, z), (largo_ - 0.03, 0.016, alto - 0.03), TEJA_2, 0.008)
    # Azulejo: faltan los últimos, en escalera.
    lado = 0.215
    for i in range(8):
        for k in range(7):
            x, z = X1 - lado * (i + 0.5) - 0.0, CZ + 0.02 + lado * (k + 0.5)
            if i + max(0, k - 3) > 8 or z > ALTO - 0.06:
                continue
            box(g, (x, PY - 0.012, z), (lado - 0.014, 0.03, lado - 0.014), (MARFIL, MARFIL_2)[(i + k) % 2], 0.012)
    # Los huecos de los dos muebles, marcados a trazos.
    siluetas = []
    for x in (HUECO_A, HUECO_B):
        s = group("Hueco marcado", g)
        a_trazos(s, x, PY - 0.036, MZ, MW - 0.03, MH - 0.03, PETROLEO_2)
        siluetas.append(s)
    # Tomas de cobre a la espera de la fontanería, bajo el plano.
    for x, z in ((-1.82, 0.78), (-1.5, 0.78)):
        cyl(g, (x, PY - 0.05, z), 0.03, 0.12, brass(COBRE), 0.006, FRONT, n=20)
        cyl(g, (x, PY - 0.012, z), 0.06, 0.02, brass(rims), 0.005, FRONT, n=24)
        ball(g, (x, PY - 0.11, z), 0.04, brass(COBRE), n=16)
        cyl(g, (x, PY - 0.11, z + 0.09), 0.028, 0.18, brass(COBRE), 0.006, n=20)
        cyl(g, (x, PY - 0.11, z + 0.19), 0.04, 0.04, ice, 0.008, n=20)
    return siluetas[0]


def hacer_encimera(escena):
    """Los muebles bajos de nogal, la encimera clara, el fregadero sin conectar, el nivel y la taza."""
    g = group("Encimera", escena)
    w, d = CX1 - CX0, PY - CY
    xc, yc = (CX0 + CX1) / 2, (PY + CY) / 2
    box(g, (xc, yc + 0.03, SF + 0.05), (w - 0.04, d - 0.08, 0.1), ink, 0.01)
    box(g, (xc, yc, (SF + 0.1 + CZ - 0.06) / 2), (w, d - 0.02, CZ - SF - 0.16), NOGAL, 0.015)
    for k in range(4):
        x = CX0 + w * (k + 0.5) / 4
        box(g, (x, CY + 0.002, 0.76), (w / 4 - 0.03, 0.02, 0.5), MADERA, 0.012)
        box(g, (x, CY - 0.01, 0.76), (w / 4 - 0.12, 0.014, 0.38), MADERA_2, 0.01)
        box(g, (x, CY - 0.02, 0.97), (0.12, 0.02, 0.022), brass(gold), 0.007)
    box(g, (xc, yc - 0.02, CZ - 0.03), (w + 0.06, d + 0.04, 0.06), PORCELANA, 0.018)
    box(g, (-0.72, yc, CZ + 0.002), (0.4, 0.22, 0.012), rims, 0.005)
    box(g, (-0.72, yc, CZ + 0.008), (0.34, 0.17, 0.008), CARA, 0.004)
    cyl(g, (-0.72, PY - 0.08, CZ + 0.12), 0.02, 0.24, brass(rims), 0.005, n=16)
    cyl(g, (-0.72, PY - 0.14, CZ + 0.24), 0.018, 0.14, brass(rims), 0.005, FRONT, n=16)
    nivel = group("Nivel", g, (-0.32, CY + 0.09, CZ + 0.035))
    box(nivel, Z, (0.34, 0.05, 0.07), amber, 0.012)
    box(nivel, (0, -0.024, 0.005), (0.1, 0.01, 0.035), CARA, 0.004)
    burbuja = group("Burbuja", nivel, (0, -0.03, 0.005))
    ball(burbuja, Z, (0.022, 0.008, 0.014), lit(mint, 1.6), n=14)
    taza = group("Taza", g, (-0.96, CY + 0.1, CZ))
    cyl(taza, (0, 0, 0.06), 0.055, 0.12, CELESTE, 0.01, n=28)
    cyl(taza, (0, 0, 0.118), 0.044, 0.01, NOGAL, 0.002, n=24)
    ring(taza, (0.07, 0, 0.06), 0.034, 0.011, CELESTE, rot=FRONT)
    return burbuja, taza


def hacer_puerta(escena):
    """La puerta de casa, con su cristal a cuarterones (un vano, para ver quién llama), el piloto y la campana."""
    g = group("Entrada", escena)
    zc = (SF + VZ) / 2
    for s, x in ((-1, VX0), (1, VX1)):
        box(g, (x + s * 0.03, PY + 0.03, zc), (0.07, 0.17, VZ - SF + 0.04), NOGAL, 0.015)
    box(g, ((VX0 + VX1) / 2, PY + 0.03, VZ + 0.04), (VX1 - VX0 + 0.2, 0.18, 0.09), NOGAL, 0.018)
    box(g, ((VX0 + VX1) / 2, PY + 0.03, SF + 0.012), (VX1 - VX0, 0.16, 0.024), brass(gold), 0.006)
    hoja = group("Hoja de la puerta", escena, (VX1, PY, 0))
    w, z0, z1 = VX1 - VX0 - 0.02, SF + 0.04, VZ - 0.01
    v0, v1 = 1.08, 2.0  # vano del cristal
    for x, a, z, b in (
        (-w + 0.055, 0.11, (z0 + z1) / 2, z1 - z0), (-0.065, 0.11, (z0 + z1) / 2, z1 - z0),
        (-w / 2, w - 0.02, (z0 + v0) / 2, v0 - z0), (-w / 2, w - 0.02, (v1 + z1) / 2, z1 - v1),
    ):
        box(hoja, (x, 0, z), (a, 0.06, b), CELESTE, 0.012)
    box(hoja, (-w / 2, -0.032, (z0 + v0) / 2), (w - 0.3, 0.016, v0 - z0 - 0.16), NIEBLA, 0.015)
    box(hoja, (-w / 2, 0.0, (v0 + v1) / 2), (0.026, 0.04, v1 - v0), CELESTE, 0.006)
    box(hoja, (-w / 2, 0.0, 1.7), (w - 0.2, 0.04, 0.026), CELESTE, 0.006)
    for x, z in ((-0.26, 1.84), (-0.32, 1.84), (-0.7, 1.26), (-0.76, 1.26)):  # reflejos
        box(hoja, (x, 0.0, z), (0.016, 0.012, 0.2), ice, 0.003, (0, deg(24), 0))
    pomo = group("Pomo", hoja, (POMO[0] - VX1, -0.05, POMO[2]))
    box(pomo, (0, 0.012, 0), (0.07, 0.02, 0.2), brass(gold), 0.01)
    cyl(pomo, (0, -0.03, 0), 0.018, 0.06, brass(gold), 0.004, FRONT, n=16)
    box(pomo, (0.06, -0.06, 0), (0.16, 0.026, 0.032), brass(gold), 0.01)
    # Piloto y campana, encima del marco.
    x, y, z = 1.22, PY - 0.03, 2.4
    cyl(g, (x, y, z), 0.12, 0.06, CARA, 0.015, FRONT, n=40)
    cyl(g, (x, y - 0.03, z), 0.085, 0.04, rims, 0.01, FRONT, n=36)
    pilotos = []
    for color in (coral, mint):
        p = group("Piloto", g, (x, y - 0.045, z))
        ball(p, Z, (0.1, 0.06, 0.1), lit(color, 2.4))
        ring(p, (0, 0.0, 0), 0.135, 0.018, lit(color, 2.2), rot=FRONT)
        pilotos.append(p)
    box(g, (1.58, PY - 0.05, 2.52), (0.1, 0.12, 0.04), brass(gold), 0.01)
    campana = group("Campana", g, (1.58, PY - 0.09, 2.5))
    cyl(campana, (0, 0, -0.09), 0.09, 0.14, brass(gold), 0.015, n=32, top=0.045)
    cyl(campana, (0, 0, -0.165), 0.105, 0.025, brass(gold), 0.008, n=32)
    ball(campana, (0, 0, -0.19), 0.03, CARA, n=16)
    return hoja, pomo, pilotos, campana


def hacer_mesa(escena):
    """Mesa de dibujo inclinada, sobre caballetes."""
    g = group("Mesa", escena, (MESA[0], MESA[1], 0))
    t = group("Tablero", g, (0, 0.02, MESA[2] - 0.035), (deg(TILT), 0, 0))
    box(t, Z, (1.12, 0.82, 0.05), MADERA, 0.015)
    box(t, (0, -0.385, 0.04), (1.0, 0.03, 0.05), NOGAL, 0.01)
    for s in (-1, 1):
        box(g, (s * 0.42, -0.2, (SF + 0.8) / 2 - 0.0), (0.06, 0.06, 0.8 - SF), MADERA_2, 0.012)
        box(g, (s * 0.42, 0.24, (SF + 1.1) / 2), (0.06, 0.06, 1.1 - SF), MADERA_2, 0.012)
        box(g, (s * 0.42, 0.02, 0.56), (0.05, 0.42, 0.05), NOGAL, 0.01)
    box(g, (0, 0.24, 0.56), (0.8, 0.05, 0.05), NOGAL, 0.01)
    # Sobre el tablero, lo que tapa el plano: un cartabón y un lápiz.
    trazo_ = group("Cartabón", t, (0.1, 0, 0.034), (-pi / 2, 0, 0))
    trazo(trazo_, [(-0.25, -0.14), (0.2, -0.14), (0.2, 0.16), (-0.25, -0.14)], 0, 0.035, amber)
    cyl(t, (-0.36, 0.0, 0.04), 0.014, 0.3, coral, 0.003, (pi / 2, 0, deg(12)), n=12)
    return t


def hacer_plano(escena):
    """El plano, de papel azul y de frente; el origen es su centro. Cada trazo aparece cuando el rollo lo ha pasado."""
    g = group("Plano", escena)
    hoja = group("Hoja del plano", g, (-PW / 2, 0, 0))
    box(hoja, (PW / 2, 0, 0), (PW, 0.014, PH), AZULON, 0.004)

    def pieza(x, z, w, h, color=ice, y=-0.011):
        p = group("Trazo", g)
        box(p, (x, y, z), (w, 0.01, h), color, 0.003)
        pose = next((f for f in range(1, 14) if rollo(f) >= x + w / 2 - 0.005), 1)
        enciende(p, *([(1, FIN, False)] if pose == 1 else [(pose, FIN, False)]))

    n = 8
    for k in range(n):  # borde y suelo, a tramos
        x = -PW / 2 + 0.04 + (PW - 0.08) * (k + 0.5) / n
        for z, t in ((PH / 2 - 0.035, 0.012), (-PH / 2 + 0.035, 0.012), (-0.22, 0.02)):
            pieza(x, z, (PW - 0.08) / n + 0.004, t)
    for s in (-1, 1):
        pieza(s * (PW / 2 - 0.04), 0, 0.012, PH - 0.07)
    for x in (-0.2, 0.14):  # los dos muebles altos, del mismo color que el que hay que poner
        pieza(x, 0.13, 0.27, 0.23)
        pieza(x, 0.13, 0.235, 0.195, "#35aab5", -0.015)
        pieza(x, 0.13, 0.012, 0.195, ice, -0.02)
    for k in range(4):  # los bajos
        pieza(-0.27 + k * 0.16, -0.12, 0.15, 0.17)
        pieza(-0.27 + k * 0.16, -0.12, 0.12, 0.14, AZULON, -0.015)
    for z, w in ((0.2, 0.1), (0.14, 0.07), (0.08, 0.1)):
        pieza(0.38, z, w, 0.016)
    r = group("Rollo", g)
    cyl(r, Z, 0.055, PH + 0.02, CELESTE, 0.008, n=32)
    for s in (-1, 1):
        cyl(r, (0, 0, s * (PH / 2 + 0.008)), 0.034, 0.016, ice, 0.004, n=24)
    chinchetas = []
    for s in (-1, 1):
        c = group("Chincheta", g, (s * (PW / 2 - 0.07), -0.03, PH / 2 - 0.06))
        cyl(c, Z, 0.045, 0.035, amber, 0.01, FRONT, n=24)
        cyl(c, (0, -0.026, 0), 0.03, 0.03, amber, 0.008, FRONT, n=24)
        chinchetas.append(c)
    luz = group("Mueble encendido en el plano", g)
    marco(luz, -0.2, -0.026, 0.13, 0.27, 0.23, 0.035, lit(mint, 2.4), 0.02)
    return g, hoja, r, chinchetas, luz


def hacer_papel(escena):
    """El permiso, en su carpeta: una gota en la cabecera, renglones y la línea de la firma."""
    g = group("Permiso", escena)
    w, h = PAPEL_W, PAPEL_H
    box(g, (0, 0.016, 0), (w + 0.05, 0.022, h + 0.06), NOGAL, 0.015)
    box(g, Z, (w, 0.014, h), PORCELANA, 0.005)
    box(g, (0, -0.014, h / 2 + 0.012), (0.18, 0.03, 0.06), brass(gold), 0.012)
    ball(g, (-0.14, -0.012, 0.17), (0.055, 0.012, 0.055), PETROLEO, n=20)
    cyl(g, (-0.14, -0.012, 0.235), 0.045, 0.09, PETROLEO, 0.004, n=20, top=0.002)
    for x, z, a in ((0.07, 0.21, 0.24), (0.04, 0.155, 0.18), (0, 0.06, 0.4), (-0.03, 0.005, 0.34), (0, -0.05, 0.4)):
        box(g, (x, -0.01, z), (a, 0.008, 0.024), rims, 0.003)
    box(g, (0, -0.01, -0.25), (0.4, 0.008, 0.012), CARA, 0.002)
    firma = [(-0.2, -0.2), (-0.16, -0.11), (-0.13, -0.23), (-0.08, -0.12), (-0.05, -0.22), (0.0, -0.16), (0.03, -0.2)]
    trazos = []
    for a, b in zip(firma, firma[1:]):
        t = group("Trazo de la firma", g)
        barra(t, a, b, -0.014, 0.026, 0.012, CARA)
        trazos.append(t)
    sello = group("Visto", g, (0.13, -0.022, -0.16))
    trazo(sello, [(-0.07, 0.0), (-0.02, -0.055), (0.08, 0.07)], 0, 0.04, OSCURO)
    halo = group("Permiso firmado", g, (0, 0.016, 0))
    marco(halo, 0, 0, 0, w + 0.08, h + 0.09, 0.04, lit(mint, 2.2), 0.03)
    return g, firma, trazos, sello, halo


def hacer_contexto(escena):
    """La tarima de carga, el cubo con la paleta y la pila de azulejos."""
    g = group("Tarima", escena, (TX, TY, SF))
    for y in (-0.2, 0, 0.2):
        box(g, (0, y, 0.035), (1.22, 0.08, 0.07), MADERA_2, 0.008)
    for k in range(6):
        box(g, (-0.51 + k * 0.204, 0, 0.095), (0.17, 0.54, 0.05), MADERA, 0.008)
    caja = group("Caja de azulejos", g, (CAJA_X - TX, 0, TZ - SF))
    box(caja, (0, 0, 0.1), (0.46, 0.42, 0.2), MADERA_2, 0.012)
    for z in (0.05, 0.15):
        box(caja, (0, -0.212, z), (0.44, 0.012, 0.075), MADERA, 0.006)
    for k in range(4):
        box(caja, (-0.15 + k * 0.1, 0.06, 0.2), (0.03, 0.2, 0.18), (MARFIL, MARFIL_2)[k % 2], 0.006)
    cubo = group("Cubo", escena, (-0.42, -1.5, SF))
    cyl(cubo, (0, 0, 0.14), 0.12, 0.28, rims, 0.015, n=36, top=0.17)
    cyl(cubo, (0, 0, 0.275), 0.175, 0.025, CARA, 0.008, n=36)
    cyl(cubo, (0, 0, 0.285), 0.15, 0.02, NIEBLA, 0.005, n=32)
    paleta = group("Paleta", cubo, (0.04, 0, 0.27), (0, deg(24), 0))
    box(paleta, (0, 0, 0.08), (0.09, 0.014, 0.16), rims, 0.006)
    cyl(paleta, (0, 0, 0.24), 0.026, 0.16, MADERA, 0.01, n=16)
    pila = group("Azulejos", escena, (0.12, -1.62, SF), (0, 0, deg(12)))
    for k in range(5):
        box(pila, (0.01 * (k % 2), 0, 0.02 + k * 0.036), (0.215, 0.215, 0.03), (MARFIL, MARFIL_2)[k % 2], 0.008,
            (0, 0, deg((3, -4, 2, -2, 5)[k])))
    return paleta


# Gestos ----------------------------------------------------------------------------------------------

ABAJO, CADERA, PECHO = (0.27, -0.1, 0.47), (0.28, -0.12, 0.56), (0.12, -0.28, 0.72)


def hacer_personas(escena):
    d = Persona(escena, "Dueña", "#b2558f", "#33221f", "#d39a76", SF)
    ball(d.cabeza, (0, 0.16, 0.3), 0.11, "#33221f")
    for s in (-1, 1):
        ball(d.cabeza, (s * 0.17, 0.04, 0.1), (0.055, 0.09, 0.13), "#33221f")
    a = Persona(escena, "Albañil", MARFIL, "#8a4f2a", "#e2b08c", SF, AZULON)
    cyl(a.cuerpo, (0, 0, 0.58), 0.228, 0.2, AZULON, 0.03, top=0.215)
    box(a.cuerpo, (0, -0.2, 0.72), (0.24, 0.035, 0.22), AZULON, 0.02)
    box(a.cuerpo, (0, -0.222, 0.71), (0.12, 0.014, 0.09), CELESTE, 0.008)
    for s in (-1, 1):
        box(a.cuerpo, (s * 0.11, -0.185, 0.86), (0.045, 0.03, 0.12), AZULON, 0.01, (deg(-14), 0, 0))
        cyl(a.cuerpo, (s * 0.095, -0.222, 0.8), 0.016, 0.014, brass(gold), 0.003, FRONT, n=12)
    cyl(a.cabeza, (-0.2, -0.06, 0.2), 0.014, 0.18, amber, 0.003, (pi / 2, 0, 0), n=10)  # lápiz en la oreja
    f = Persona(escena, "Fontanera", "#6f9a45", "#c9803a", "#a8684a", SF)
    cyl(f.cabeza, (0, 0.02, 0.31), 0.2, 0.1, "#4f7330", 0.04, n=32, top=0.16)
    box(f.cabeza, (0, -0.2, 0.275), (0.22, 0.16, 0.025), "#4f7330", 0.01)
    ball(f.cabeza, (0, 0.22, 0.12), (0.07, 0.07, 0.13), "#c9803a")  # coleta
    return d, a, f


def anima_cuerpos(d, a, f):
    """Dónde está, hacia dónde mira y cómo anda cada cual."""
    lejos = (0.0, -6.0, 1.5)
    pared, hueco = (PARED[0], PY, 1.65), (HUECO_A, PY, 1.9)
    mesa, muestra = (MESA[0], MESA[1], 1.05), (-0.5, -0.8, 1.3)
    puerta, hoja_ = (1.35, 1.0, 1.6), (PAPEL_FIRMA[0], PAPEL_FIRMA[1], 1.15)
    cara_a, cara_d = (0.5, 0.0, 1.6), (-2.1, 0.2, 1.6)

    d.anda(
        sitio=por_accion(
            [(1, (-1.74, -0.2)), (3, (-1.74, -0.2)), (9, MESA_D), (28, MESA_D), (31, (-1.92, 0.04)), (33, PLANO_D)],
            PLANO_D,
            [(99, PLANO_D), (104, CENTRO_D)],
            [(123, CENTRO_D), (128, FIRMA_D)],
        ),
        giro=por_accion(
            [(1, -10), (9, 6), (14, 6), (17, 40), (26, 40), (28, 12), (30, 80), (33, 140), (34, 140), (37, 62)],
            [(41, 62), (44, 110), (50, 110), (52, 70), (78, 70), (81, 88), (84, 88), (87, 70)],
            [(91, 70), (97, 70), (99, 84), (104, 92)],
            [(121, 92), (124, 60), (128, 34), (134, 34), (136, 58), (139, 58), (141, 34)],
        ),
        inclina=por_accion(
            [(1, 12), (2, 15), (9, 9), (11, 0), (19, 0), (21, 7), (24, 2), (27, 2), (28, 12), (30, -4), (32, -7),
             (34, 13, "a"), (35, 4), (37, 0)],
            [(41, 0), (43, -4), (45, 8), (47, 4), (49, 8), (52, 0), (73, 0), (75, -5), (77, 0), (79, 0), (82, 9),
             (84, 5), (87, 0)],
            [(91, 0), (99, 0), (101, 6), (104, 0), (107, 0), (108, -3), (110, 9, "a"), (112, 4), (115, 4)],
            [(121, 4), (124, 5), (128, 0), (130, 5), (135, 5), (136, 10), (139, 10), (141, 0)],
        ),
        mira=por_accion(
            [(1, mesa), (13, mesa), (15, muestra), (27, muestra), (28, mesa), (31, pared), (35, pared), (37, lejos)],
            [(41, lejos), (44, pared), (47, pared), (49, hueco), (51, cara_a), (68, cara_a), (72, hueco), (78, hueco),
             (80, (0.3, 0.0, 1.5)), (87, (0.5, -0.2, 1.5))],
            [(91, (0.5, -0.2, 1.5)), (97, (0.5, -0.2, 1.5)), (99, puerta), (105, puerta), (109, (0.8, 0.4, 1.5))],
            [(121, (0.8, 0.4, 1.5)), (124, (0.9, -0.6, 1.4)), (129, hoja_), (140, hoja_), (143, puerta),
             (146, (1.1, 0, 1.6))],
        ),
        paso=por_accion(
            [(3, 0), (4, 9), (6, -9), (8, 7), (9, 0), (28, 0), (29, 18), (31, -20), (33, 0)],
            0,
            [(99, 0), (100, 20), (102, -22), (103, 16), (104, 0)],
            [(123, 0), (124, 16), (126, -18), (128, 0)],
        ),
        salta=por_accion([(32, 0), (33, 0.08, "d"), (34, 0, "a")], 0, 0, 0),
        niega=por_accion(0, [(80, 0), (81, 26), (82, -26), (83, 26), (84, -18), (85, 0)], 0, 0),
    )

    a.anda(
        sitio=por_accion(
            [(26, MUESTRA_A), (30, APOYA_A), (34, APOYA_A), (37, (-0.28, -0.12))],
            [(55, (-0.28, -0.12)), (58, TARIMA_A), (60, TARIMA_A), (65, CARGA_A), (67, CARGA_A), (69, (-0.22, 0.0)),
             (71, (-0.2, -0.02)), (74, ENCAJA_A), (76, (-0.04, -0.16)), (77, NARANJA_A), (79, NARANJA_A),
             (81, (0.14, -0.22)), (83, (0.14, -0.22)), (85, NARANJA_A), (87, APARTE_A)],
            [(106, APARTE_A), (109, PUERTA_A, "d"), (111, PUERTA_A), (114, (0.66, 0.16))],
            [(121, (0.66, 0.16)), (124, (CAJA_X, -0.65)), (125, (CAJA_X, -0.65)), (129, FIRMA_A)],
        ),
        giro=por_accion(
            [(1, -34), (13, -34), (15, -14), (26, -14), (31, 0), (34, -14), (37, -52)],
            [(41, -52), (50, -52), (55, -52), (58, 0), (60, 0), (65, -90), (67, -90), (69, -84), (71, -90), (74, -128),
             (75, -128), (77, -180), (79, -180), (81, -30), (83, -30), (85, -180), (87, -82)],
            [(91, -82), (98, -82), (101, -130), (106, -130), (107, -150), (109, -232), (111, -232), (114, -262)],
            [(121, -262), (124, -360), (125, -360), (129, -396)],
        ),
        inclina=por_accion(
            [(14, 0), (15, 4), (17, -3), (20, 0), (22, -4), (25, 0), (26, 0), (29, 4), (31, -12), (34, 0)],
            [(41, 0), (46, 0), (47, 6), (48, 0), (50, 6), (51, 0), (56, 0), (59, 20), (60, 20), (62, -7), (64, -4),
             (67, -4),
             (70, 4), (71, 8), (73, -4), (74, 14, "a"), (76, 0), (78, 0), (79, 10), (80, -2), (81, -3), (83, 0),
             (85, 12, "a"), (87, 0)],
            [(106, 0), (107, -4), (109, 13), (110, 13), (112, -7), (114, 0)],
            [(121, 0), (123, 4), (124, 16), (125, 14), (127, 2), (129, 0), (141, 0)],
        ),
        mira=por_accion(
            [(1, mesa), (14, mesa), (16, (-1.5, -0.2, 1.6)), (26, (-1.5, -0.2, 1.6)), (30, (-0.6, -0.6, 0.8)),
             (33, pared), (39, pared)],
            [(41, pared), (46, pared), (50, hueco), (54, hueco), (57, MUEBLE_CASA), (61, MUEBLE_CASA), (65, pared),
             (67, pared), (68, (-0.85, 0.2, 1.6)), (69, pared), (71, hueco), (75, hueco), (77, NARANJA_CASA),
             (80, NARANJA_CASA), (81, cara_d), (83, cara_d), (85, NARANJA_CASA), (87, cara_d)],
            [(91, cara_d), (97, cara_d), (99, puerta), (109, puerta), (111, (-0.85, -0.1, 1.6))],
            [(121, (-0.85, -0.1, 1.6)), (123, (CAJA_X, TY, 0.9)), (125, (CAJA_X, TY, 0.9)), (128, (-0.7, -0.7, 1.6)),
             (132, hoja_), (140, hoja_), (143, puerta), (146, (1.1, 0, 1.6))],
        ),
        paso=por_accion(
            [(26, 0), (27, -14), (29, 16), (31, 0), (34, 0), (35, 14), (36, -10), (37, 0)],
            [(55, 0), (56, 22), (57, -22), (58, 0), (60, 0), (61, 14), (63, -20), (64, 16), (65, 0), (75, 0), (76, 14),
             (77, 0), (79, 0), (80, 12), (81, 0), (83, 0), (84, -12), (85, 0), (86, 18), (87, 0)],
            [(106, 0), (107, 20), (108, -18), (109, 0), (111, 0), (112, -14), (114, 0)],
            [(121, 0), (122, 22), (123, -20), (124, 0), (125, 0), (126, 20), (128, -20), (129, 0)],
        ),
        salta=por_accion(0, [(72, 0), (73, 0.09, "d"), (74, 0, "a"), (80, 0), (81, 0.05, "d"), (82, 0, "a")], 0, 0),
    )

    camina = [(91, (1.98, 1.4)), (95, FUERA_F, "d")]
    f.anda(
        sitio=por_accion(camina[0][1], camina[0][1], camina + [(108, FUERA_F), (112, (1.42, 1.36))],
                         [(121, (1.42, 1.36)), (138, (1.42, 1.36)), (140, (1.36, 1.2)), (141, (1.34, 1.12)),
                          (146, DENTRO_F, "d")]),
        giro=por_accion(-80, -80, [(91, -80), (93, -70), (95, 0), (110, 0), (113, 14)],
                        [(121, 14), (138, 14), (140, 0), (144, -10), (147, -24)]),
        inclina=por_accion(0, 0, [(91, 5), (94, 5), (96, 4), (97, 0), (98, 4), (99, 0), (100, 5), (102, 0)],
                           [(138, 0), (140, 7), (142, 6), (145, 4), (146, -3), (147, 0)]),
        mira=por_accion(lejos, lejos, [(91, (0.6, 1.2, 1.5)), (95, (0.4, -0.6, 1.5)), (107, (0.4, -0.6, 1.5)),
                                       (114, (-0.8, 0, 1.6))],
                        [(121, (-0.8, 0, 1.6)), (135, (-0.8, 0, 1.6)), (138, (-0.4, -0.8, 1.5)),
                         (146, (-0.6, -1.2, 1.6))]),
        paso=por_accion(0, 0, [(91, 18), (93, -20), (94, 14), (95, 0), (108, 0), (110, -10), (112, 0)],
                        [(138, 0), (139, 12), (140, 0), (141, 0), (142, 20), (144, -22), (145, 18), (146, 0)]),
        salta=por_accion(0, 0, 0, [(146, 0)]),
    )
    enciende(f.raiz, (91, FIN, False))


def anima_plano(escena, d):
    """El plano: se desenrolla, viaja y queda clavado. Las manos de la dueña van con él."""
    g, hoja, r, chinchetas, luz = hacer_plano(escena)

    def pose(f):
        x, y, z, a = _plano(f)
        return (x, y, z), (deg(a), 0, 0)

    graba(g, "location", lambda f: pose(f)[0])
    graba(g, "rotation_euler", lambda f: pose(f)[1])
    graba(hoja, "scale", lambda f: (min(1, (rollo(f) + PW / 2) / PW), 1, 1))
    graba(r, "location", lambda f: (rollo(f), -0.05, 0))
    gordo = curva((1, 1.35), (10, 0.5))
    graba(r, "scale", lambda f: HIDE if f > 11 else (gordo(f), gordo(f), 1))
    for k, c in enumerate(chinchetas):
        enciende(c, (34 + k, FIN, True))
    enciende(luz, (69, FIN, True))
    aro = group("Aro", escena, (PARED[0], PY - 0.05, PARED[2]))
    ring(aro, Z, ARO, 0.028, lit(amber, 2.4), rot=FRONT)
    enciende(aro, (34, FIN, True), salto=(0.6, 1.08, 1))
    return pose


def anima_manos(d, a, f, plano, papel, boli, muestras):
    """Cada mano hace su gesto o va al punto que le toca del objeto que lleva."""
    borde, alto = PW / 2, PH / 2
    stop, senala = (0.16, -0.45, 1.0), (0.22, -0.43, 0.98)
    # La dueña. Mano 0: sujeta el plano, señala y da la palmada. Mano 1: empuja el rollo.
    plano_0 = curva((1, (-borde + 0.05, -0.02, 0.2)), (28, (-borde + 0.05, -0.02, 0.2)), (30, (-borde, -0.03, -0.2)),
                    (32, (-borde, -0.03, -0.1)), (33, (-0.3, -0.16, -0.02)), (34, (-0.3, -0.05, -0.02)))
    plano_1 = lambda q: (rollo(q) - 0.02, -0.07, 0.22) if q <= 13 else curva(
        (27, (-0.1, -0.02, alto)), (30, (-borde, -0.02, 0.08)), (34, (-borde, -0.02, -0.12)))(q)
    firma = boli
    d.mano(
        0,
        por_accion(
            [(1, CADERA), (33, CADERA), (35, (0.3, -0.36, 0.9)), (37, CADERA)],
            [(41, CADERA), (43, (0.26, -0.2, 0.7)), (45, senala, "d"), (46, (0.22, -0.4, 0.96)),
             (47, (0.22, -0.4, 0.96)),
             (49, (0.1, -0.42, 1.06), "d"), (50, (0.1, -0.41, 1.04)), (52, CADERA), (79, CADERA), (81, stop, "d"),
             (82, (0.3, -0.44, 1.02)), (83, (0.08, -0.44, 1.02)), (84, (0.26, -0.42, 1.0)), (87, CADERA)],
            [(91, CADERA), (99, ABAJO), (104, CADERA), (107, CADERA), (108, (0.26, -0.18, 0.66)), (110, stop, "d"),
             (111, (0.16, -0.43, 0.99)), (112, (0.16, -0.45, 1.0))],
            [(121, (0.16, -0.45, 1.0)), (124, ABAJO), (128, PECHO), (134, PECHO), (140, PECHO), (143, CADERA)],
        ),
        por_accion(en(plano, plano_0), en(plano, plano_0), firma, firma),
        por_accion([(1, 1), (10, 1), (12, 0), (27, 0), (28, 1), (34, 1), (36, 0)], 0, 0,
                   [(134, 0), (136, 1), (139, 1), (141, 0)]),
    )
    orilla = lambda s, z: en(papel, (s * (PAPEL_W / 2 + 0.03), 0.02, z))
    d.mano(
        1,
        por_accion(
            [(1, ABAJO), (10, ABAJO), (12, CADERA), (16, CADERA), (19, (0.2, -0.3, 0.8)),
             (21, (0.12, -0.47, 0.92), "d"), (24, (0.12, -0.44, 0.91)),
             (26, (0.12, -0.44, 0.91)), (28, CADERA), (34, CADERA), (37, (0.3, -0.12, 0.58))],
            (0.3, -0.12, 0.58),
            [(91, (0.3, -0.12, 0.58)), (99, ABAJO), (104, ABAJO)],
            ABAJO,
        ),
        por_accion(en(plano, plano_1), en(plano, plano_1), orilla(-1, 0.0), orilla(-1, 0.0)),
        por_accion([(1, 1), (10, 1), (12, 0), (30, 0), (32, 1), (34, 1), (36, 0)], 0, 0, [(127, 0), (129, 1)]),
    )

    # El albañil. El mueble y el naranja se cogen por los costados; en alto, por debajo.
    def en_mueble(p0, p1):
        local = curva((58, p0), (61, p0), (64, p1))
        return lambda q: suma(mueble(a, q), local(q))

    def en_naranja(s):
        return en(lambda q: (naranja(a, q)[0], (0, 0, deg(naranja(a, q)[1]))), (s * (MW / 2 + 0.03), -0.02, -0.06))

    carga = [(56, 0), (59, 1), (74, 1), (76, 0), (78, 0), (79, 1), (85, 1), (86, 0)]
    pulgar = [(41, ABAJO), (49, ABAJO), (51, (0.26, -0.36, 0.86), "d"), (55, (0.26, -0.36, 0.86)), (56, ABAJO),
              (74, ABAJO), (77, CADERA)]
    coge = lambda s, p0, p1: (lambda q: en_mueble(p0, p1)(q) if q <= 76 else en_naranja(s)(q))
    a.mano(
        0,
        por_accion(
            [(1, ABAJO), (34, ABAJO), (37, CADERA)], [(41, CADERA), (55, CADERA), (57, ABAJO), (87, ABAJO)],
            [(91, ABAJO), (107, ABAJO), (108, (0.2, -0.3, 0.7)), (109, (0.14, -0.5, 0.78)), (110, (0.14, -0.5, 0.78)),
             (112, (0.24, -0.26, 1.0)), (114, (0.26, -0.3, 0.94))],
            [(121, (0.26, -0.3, 0.94)), (123, ABAJO)],
        ),
        por_accion(muestras(0), coge(1, (-MW / 2 - 0.03, 0, -0.06), (0.2, 0.1, -MH / 2 - 0.03)), lambda q: POMO,
                   orilla(-1, -0.16)),
        por_accion([(1, 1), (32, 1), (34, 0)], carga, 0, [(122, 0), (124, 1), (127, 1), (129, 0)]),
    )
    a.mano(
        1,
        por_accion(
            [(1, ABAJO), (34, ABAJO), (37, ABAJO)], pulgar[:6] + [(87, ABAJO)],
            [(91, ABAJO), (111, ABAJO), (113, (0.24, -0.26, 1.0)), (114, (0.26, -0.3, 0.94))],
            [(121, (0.26, -0.3, 0.94)), (123, ABAJO)],
        ),
        por_accion(muestras(1), coge(-1, (MW / 2 + 0.03, 0, -0.06), (0.2, -0.14, -MH / 2 - 0.03)), lambda q: POMO,
                   orilla(1, 0.0)),
        por_accion([(1, 1), (32, 1), (34, 0)], carga, 0, [(122, 0), (124, 1)]),
    )

    # La fontanera. Mano 0: nudillos y empujón. Mano 1: la caja.
    golpe = curva((94, 0.12), (95, 0.16), (96, 0, "a"), (97, 0.12, "d"), (98, 0, "a"), (99, 0.12, "d"), (100, 0, "a"),
                  (101, 0.1, "d"))
    f.mano(
        0,
        por_accion(ABAJO, ABAJO, [(91, ABAJO), (106, ABAJO), (112, ABAJO)], [(121, ABAJO), (144, ABAJO),
                                                                             (147, CADERA)]),
        por_accion(lambda q: CRISTAL, lambda q: CRISTAL,
                   lambda q: suma(CRISTAL, (0, 0.05 + golpe(q), 0.04 * golpe(q) / 0.12)),
                   lambda q: hoja_puerta(0.72, 0.1, 1.16, q)),
        por_accion(0, 0, [(93, 0), (95, 1), (101, 1), (104, 0)], [(138, 0), (140, 1), (141, 1), (143, 0)]),
    )
    f.mano(1, lambda q: (0.31, -0.06, 0.47))


def build(parent, cfg):
    base(parent, 3.1, accent=amber)
    escena = group("Escena", parent, gira((0, AVANZA, S * (1 - K)), (0, 0, deg(GIRO))), (0, 0, deg(GIRO)), K)
    hacer_suelo(escena)
    silueta = hacer_pared(escena)
    enciende(silueta, (1, 73, False))
    burbuja, taza = hacer_encimera(escena)
    hoja, pomo, pilotos, campana = hacer_puerta(escena)
    hacer_mesa(escena)
    paleta = hacer_contexto(escena)

    d, a, f = hacer_personas(escena)
    anima_cuerpos(d, a, f)
    plano = anima_plano(escena, d)

    # Los dos muebles.
    m = hacer_mueble(escena, "Mueble del plano", PETROLEO, PETROLEO_2)
    graba(m, "location", lambda q: mueble(a, q))
    encaja = group("Mueble en su sitio", m)
    marco(encaja, 0, -MD / 2 - 0.012, 0, MW - 0.01, MH - 0.01, 0.035, lit(mint, 2.2), 0.03)
    enciende(encaja, (74, 78, True))
    n = hacer_mueble(escena, "Mueble naranja", NARANJA, NARANJA_2, True)
    graba(n, "location", lambda q: naranja(a, q)[0])
    graba(n, "rotation_euler", lambda q: (0, 0, deg(naranja(a, q)[1])))
    no = group("Mueble que nadie ha pedido", n)
    for cara in (-1, 1):
        marco(no, 0, cara * (MD / 2 + 0.012), 0, MW - 0.01, MH - 0.01, 0.035, lit(coral, 2.2), 0.03)
    enciende(no, (82, 86, True))

    # Las dos puertas de muestra: en las manos del albañil y, después, apoyadas en los muebles bajos.
    sube = (curva((14, 0.5), (16, 0.76, "d"), (18, 0.92), (20, 0.68), (21, 0.76), (23, 1.0, "d"), (24, 0.95),
                  (26, 0.95)),
            curva((14, 0.5), (16, 0.76, "d"), (18, 0.64), (20, 0.9), (21, 0.8), (23, 0.5), (24, 0.52), (26, 0.52)))
    poses = []
    for i, (s, color, oscuro, x) in enumerate(((-1, PETROLEO, PETROLEO_2, -0.8), (1, MADERA, NOGAL, -0.42))):

        def pose(q, i=i, s=s, x=x):
            llevada = a.punto((s * 0.4, -0.22, sube[i](q)), q), (0.0, 0.0, deg(a.giro(q)))
            apoyada = (x, CY - 0.075, SF + 0.262), (deg(-9), 0.0, 0.0)
            t, u = curva((27, 0), (31, 1))(q), curva((29, 0), (33, 1))(q)  # rodean al albañil y se juntan detrás
            (_, y, z), x0 = mezcla(llevada[0], apoyada[0], t), llevada[0][0] + s * 0.1 * min(1, 2 * t)
            return (mezcla(x0, x, u), y, z), mezcla(llevada[1], apoyada[1], t)

        g = group("Puerta de muestra", escena)
        box(g, Z, (0.36, 0.035, 0.52), oscuro, 0.012)
        box(g, (0, -0.016, 0), (0.33, 0.02, 0.49), color, 0.01)
        if i == 0:
            box(g, (0, -0.026, 0), (0.22, 0.012, 0.36), oscuro, 0.008)
            box(g, (0, -0.03, 0), (0.19, 0.012, 0.33), color, 0.008)
            box(g, (0.12, -0.04, 0), (0.02, 0.02, 0.14), brass(gold), 0.007)
            elegida = group("Puerta elegida", g)
            marco(elegida, 0, -0.012, 0, 0.37, 0.53, 0.035, lit(mint, 2.2), 0.05)
            enciende(elegida, (22, 33, True))
        else:
            for k in range(5):
                box(g, (-0.13 + k * 0.065, -0.028, 0), (0.02, 0.01, 0.46), oscuro, 0.004)
            ball(g, (-0.13, -0.045, 0), 0.024, ice, n=14)
        graba(g, "location", lambda q, p=pose: p(q)[0])
        graba(g, "rotation_euler", lambda q, p=pose: p(q)[1])
        poses.append(pose)
    agarre = curva((26, (0, 0.06, 0)), (30, (0, 0.04, 0.24)))

    # El permiso y el bolígrafo.
    hoja_p, firma, trazos, sello, halo = hacer_papel(escena)

    def papel(q):
        x, y, z, r = _papel(q)
        return (x, y, z), (deg(r), 0, 0)

    graba(hoja_p, "location", lambda q: papel(q)[0])
    graba(hoja_p, "rotation_euler", lambda q: papel(q)[1])
    for k, t in enumerate(trazos):
        enciende(t, (137 + k // 2, FIN, False))
    enciende(sello, (140, FIN, True))
    enciende(halo, (140, FIN, True))
    punta = curva((134, firma[0]), (136, firma[0]), (137, firma[2], "l"), (138, firma[4], "l"), (139, firma[6], "l"))
    aparta = curva((134, 0.16), (136, 0.01), (139, 0.01), (141, 0.14))

    def boli(q):
        """La mano que firma va detrás de la punta."""
        x, z = punta(q)
        return suma(papel(q)[0], (x - 0.03, -0.1 - aparta(q), z - 0.02))

    pluma = group("Bolígrafo", escena)
    cyl(pluma, (0, 0, 0.0), 0.02, 0.2, AZULON, 0.005, n=16)
    cyl(pluma, (0, 0, -0.115), 0.004, 0.04, brass(gold), 0.001, n=16, top=0.018)
    graba(pluma, "location", lambda q: suma(boli(q), (0.01, 0.02, 0.03)))
    graba(pluma, "rotation_euler", lambda q: (deg(38), deg(-12), 0))
    enciende(pluma, (136, 139, False))

    anima_manos(d, a, f, plano, papel, boli, lambda i: en(poses[i], agarre))

    # La caja de herramientas, en la mano de la fontanera.
    caja = group("Caja de herramientas", f.cuerpo, (0.34, -0.06, 0.27))
    box(caja, Z, (0.17, 0.4, 0.2), AZULON, 0.02)
    box(caja, (0, 0, 0.055), (0.18, 0.41, 0.02), CELESTE, 0.008)
    for s in (-1, 1):
        box(caja, (0.088, s * 0.11, 0.05), (0.014, 0.05, 0.07), brass(gold), 0.006)
        cyl(caja, (0, s * 0.09, 0.14), 0.014, 0.1, CARA, 0.004, n=12)
    cyl(caja, (0, 0, 0.19), 0.018, 0.21, CARA, 0.005, FRONT, n=14)

    # Puerta, pomo, piloto y campana.
    vibra = temblor((96, 1.0), (98, 1.0), (100, 1.2))
    graba(hoja, "rotation_euler", lambda q: (0, 0, deg(abre(q) + 0.5 * max(0, vibra(q)))))
    graba(pomo, "rotation_euler", lambda q: (0, deg(curva((139, 0), (140, 38, "a"), (143, 38), (145, 0))(q)), 0))
    toque = group("Golpe en el cristal", escena, (CRISTAL[0], PY - 0.06, CRISTAL[2]))
    for r in (0.13, 0.2):
        for k in range(3):
            c = pi / 2 + 2 * pi * k / 3
            ring(toque, Z, r, 0.016, lit(amber, 2.6), a0=c - 0.5, a1=c + 0.5, rot=FRONT)
    enciende(toque, *[(q, q, False) for q in (96, 98, 100)], (101, 101, False))
    enciende(pilotos[0], (110, 139, True))
    enciende(pilotos[1], (140, FIN, True))
    suena = temblor((96, 24), (98, -22), (100, 26), (142, 14))
    graba(campana, "rotation_euler", lambda q: (0, deg(suena(q)), 0))

    # Ecos del golpe en lo que hay alrededor.
    eco = curva((33, 0), (34, 1), (35, -0.5), (36, 0.2), (37, 0), (73, 0), (74, 1.2), (75, -0.5), (76, 0.2), (77, 0),
                (84, 0), (85, 1), (86, -0.4), (87, 0))
    graba(taza, "location", lambda q: (-0.96, CY + 0.1, CZ + 0.02 * max(0, eco(q))))
    graba(burbuja, "location", lambda q: (0.028 * eco(q), -0.03, 0.005))
    graba(paleta, "rotation_euler", lambda q: (0, deg(24 + 7 * eco(q)), 0))
    return dict(ACCIONES)
