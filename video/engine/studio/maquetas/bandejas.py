"""Dos tareas y dos ventanillas en porcelana: el archivador del informe anual y el buzón de urgencia.

Un mueble clasificador ancho con dos puestos que no se parecen. A la izquierda, el archivador violeta: bajo y cuadrado,
con cajón, calendario de anillas y una ranura ancha y horizontal. A la derecha, el buzón ámbar: redondo, con sirena,
teléfono y una ranura estrecha y vertical. Delante, una mesa con una cuña del color de cada puesto, donde esperan el
tomo grueso (violeta) y el sobre (banda ámbar).

- `informe`: el tomo entra en la ranura ancha; el cajón se cierra, el calendario pasa dos hojas y el piloto va a menta.
- `incidente`: el sobre entra en la ranura estrecha; gira la sirena, salta el teléfono y el piloto va a menta.
- `cruce`: (corte) cada cosa está en la cuña del otro. El sobre entra en el archivador y se cae sin que nada reaccione;
  el tomo choca con la ranura estrecha y rebota. Pilotos en coral; la persona niega y cambia cada cosa a su cuña.

ETAPAS (pose en que empieza cada una; todas acaban quietas, en la pose anterior a la siguiente)
  informe     1 coge el tomo y lo alza, 14 reposo · 15 lo lleva y lo encaja (contacto en 26), 31 reposo
             32 el cajón se cierra (36), pasan las hojas (37-46) y piloto menta (42), 50 reposo
  incidente  51 va por el sobre y lo alza, 65 reposo · 66 lo echa en la ranura estrecha (contacto en 77), 82 reposo
             83 gira la sirena, salta el teléfono (86, 89, 92) y piloto menta (91), 100 reposo
  cruce     101 el sobre entra en el archivador (110, coral en 111) y se cae (115), 118 reposo
            119 el tomo choca con la ranura estrecha (127, coral) y rebota a la mesa (131), 134 reposo
            135 niega con la cabeza y cruza las dos cosas (a medio camino en 141, posadas en 144), 150 reposo

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, hypot, pi, sin, sqrt, radians as deg
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring
from props import rims, shade, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (6.8, 1.0, 16, 22)
ACCIONES = dict(informe=[1, 50], incidente=[51, 100], cruce=[101, 150])
# El cruce de las dos cosas sobre la mesa ocurre en la 141; antes, ese punto está vacío.
LATE_ANCHORS = {"cruce": 141}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "anual": (-1.2515, 0.1925, 2.33),
    "urgente": (0.7167, 0.7274, 2.6),
    "tomo": (-0.2741, -1.874, 1.2963),
    "sobre": (1.2171, -1.4146, 1.08),
    "informe": (-0.9999, -0.1411, 1.48),
    "incidente": (0.5654, 0.4173, 1.52),
    "cruce": (0.4465, -1.5572, 1.3),
    "foco": (0.0756, -0.0823, 1.35),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["cruce"][1]
BORDES = {f for par in ACCIONES.values() for f in par}
MADERA = "#c08a58"
LAVANDA = "#cdbffa"
MORADO = "#5f45b8"

# El archivador: centro de su planta, medidas y centro de la ranura ancha en sus coordenadas (origen en el suelo).
ARCH, ARCH_W, ARCH_D, ARCH_H = (-1.05, 0.63, S), 1.8, 0.96, 1.5
RANURA = (0.05, -0.49, 1.13)
RANURA_W, RANURA_H = 1.36, 0.4
ABIERTO = 0.4  # lo que sale el cajón
# El buzón: centro de su planta, radio, giro y centro de la ranura estrecha en sus coordenadas.
BUZON, BUZON_R, BUZON_GIRO = (1.05, 0.68, S), 0.52, -42
ESTRECHA = (0, -0.585, 1.17)
ESTRECHA_W, ESTRECHA_H = 0.15, 0.88
# Tomo y sobre: largo, grueso y alto, tumbados con el lomo (o el borde de abajo) hacia quien mira.
TOMO = (1.1, 0.28, 0.74)
SOBRE = (0.92, 0.07, 0.62)
# La mesa y sus dos cuñas: la violeta, delante del archivador; la ámbar, delante del buzón.
MESA = S + 0.45
CUNA_X, CUNA_Y, CUNA_INCL = 0.78, -1.95, -66
# Calendario: centro de su planta en el archivador, altura del eje de las anillas y alto de cada hoja.
CAL, EJE, HOJA = (-0.1, 0.0), 2.4, 0.78
TELEFONO = (1.88, 0.4, S + 1.02)
PILOTO_URGENTE = (2.04, 0.95, 2.12)
E = 1.12  # escala de la persona


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def modulo(v):
    return sqrt(sum(c * c for c in v))


def _rx(v, a):
    return (v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a))


def _ry(v, a):
    return (v[0] * cos(a) + v[2] * sin(a), v[1], -v[0] * sin(a) + v[2] * cos(a))


def _rz(v, a):
    return (v[0] * cos(a) - v[1] * sin(a), v[0] * sin(a) + v[1] * cos(a), v[2])


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r`, en grados."""
    return _rz(_ry(_rx(v, deg(r[0])), deg(r[1])), deg(r[2]))


def desgira(v, r):
    """La inversa de `gira`."""
    return _rx(_ry(_rz(v, -deg(r[2])), -deg(r[1])), -deg(r[0]))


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


# Sacudidas en grados: el archivador, cuando entra el tomo y cuando se cierra el cajón; el buzón, cuando entra el sobre
# y cuando choca el tomo. Con el sobre equivocado, el archivador no se mueve.
arch_tiembla = temblor((26, -2.4), (36, -2))
buzon_tiembla = temblor((77, -2.4), (127, -5.5))


def arch_sitio(f):
    """Origen del archivador: sube lo justo para girar sobre el canto y no hundirse."""
    return suma(ARCH, (0, 0, ARCH_D / 2 * abs(sin(deg(arch_tiembla(f))))))


def buzon_sitio(f):
    return suma(BUZON, (0, 0, (BUZON_R + 0.05) * abs(sin(deg(buzon_tiembla(f))))))


def en_arch(p, f=1):
    return suma(arch_sitio(f), gira(p, (arch_tiembla(f), 0, 0)))


def en_buzon(p, f=1):
    return suma(buzon_sitio(f), gira(p, (buzon_tiembla(f), 0, BUZON_GIRO)))


def en_eje(d, f=1):
    """Punto a distancia `d` por fuera de la ranura estrecha, en perpendicular a su placa."""
    return en_buzon(suma(ESTRECHA, (0, -d, 0)), f)


def en_cuna(lado, pieza):
    """Centro de una pieza apoyada en la cuña izquierda (-1) o derecha (1)."""
    arriba, fuera = gira((0, 0, 1), (CUNA_INCL, 0, 0)), gira((0, -1, 0), (CUNA_INCL, 0, 0))
    p = (lado * CUNA_X, CUNA_Y, MESA + 0.09)
    return suma(suma(p, arriba, pieza[2] / 2), fuera, pieza[1] / 2)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    anual: la hoja del calendario. urgente: la sirena. informe: centro de la ranura ancha. incidente: centro de la
    ranura estrecha. tomo: su cubierta en la cuña violeta (poses 1-2 y 146-150). sobre: su cara en la cuña ámbar
    (poses 1-58 y 146-150). cruce: sobre la mesa, entre las dos cuñas, donde se cruzan las dos cosas (141)."""
    fuera = gira((0, -1, 0), (CUNA_INCL, 0, 0))
    escena = dict(
        anual=en_arch((CAL[0], -0.1, EJE - 0.42)),
        urgente=en_buzon((0, -0.24, 2.25)),
        tomo=suma(en_cuna(-1, TOMO), fuera, TOMO[1] / 2),
        sobre=suma(en_cuna(1, SOBRE), fuera, SOBRE[1] / 2),
        informe=en_arch(RANURA),
        incidente=en_buzon(ESTRECHA),
        cruce=(0, -1.62, 1.3),
        foco=(0.05, -0.1, 1.35),
    )
    return {k: tuple(round(c, 4) for c in gira(p, (0, 0, GIRO))) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Trayectorias ----------------------------------------------------------------------------------------

TUMBADO = (CUNA_INCL, 0, 0)  # en una cuña
LLANO = (-90, 0, 0)  # en la ranura ancha
DE_CANTO = (0, 0, 90 + BUZON_GIRO)  # en la ranura estrecha, con la cara hacia quien mira

# Dónde está el centro de cada pieza cuando ha entrado; las dos asoman un poco.
TOMO_DENTRO = suma(RANURA, (0, TOMO[2] / 2 - 0.07, 0))
SOBRE_DENTRO = 0.16 - SOBRE[0] / 2
SOBRE_EQUIVOCADO = suma(RANURA, (0.1, SOBRE[2] / 2 - 0.2, -0.06))
CHOQUE = TOMO[0] / 2 + 0.03

_tomo_bien = curva(
    (2, en_cuna(-1, TOMO)), (5, suma(en_cuna(-1, TOMO), (0, 0.03, 0.04))), (10, (-0.66, -1.2, 2.12), "d"),
    (12, (-0.66, -1.2, 2.03)), (16, (-0.66, -1.2, 2.03)), (17, (-0.66, -1.2, 2.1)),
    (22, en_arch(suma(TOMO_DENTRO, (0.04, -0.86, 0)))), (24, en_arch(suma(TOMO_DENTRO, (0.04, -0.94, 0.01)))),
    (26, en_arch(TOMO_DENTRO), "a"),
)
_tomo_bien_giro = curva(
    (2, TUMBADO), (5, (CUNA_INCL - 5, 0, 0)), (10, (-24, 0, 0)), (12, (-30, 0, 0)), (16, (-30, 0, 0)),
    (17, (-24, 0, 0)), (22, LLANO),
)
_tomo_hunde = curva((26, 0), (27, 0.04), (28, 0))
_tomo_mal = curva(
    (121, en_cuna(1, TOMO)), (122, suma(en_cuna(1, TOMO), (0, 0.02, 0.04))), (125, suma(en_eje(0.88), (0, 0, 0.08))),
    (127, en_eje(CHOQUE), "a"),
)
_tomo_mal_giro = curva(
    (121, TUMBADO), (122, (CUNA_INCL - 4, 0, 0)), (124, (0, 0, DE_CANTO[2] - 10)), (125, (6, 0, DE_CANTO[2])),
    (127, DE_CANTO),
)
_cruza = curva((137, 0), (138, -0.03), (144, 1))


def tomo(f):
    """Centro y rotación del tomo en cada pose."""
    if f <= ACCIONES["incidente"][1]:
        if f >= 26:
            return en_arch(suma(TOMO_DENTRO, (0, _tomo_hunde(f), 0)), f), (-90 + arch_tiembla(f), 0, 0)
        return _tomo_bien(f), _tomo_bien_giro(f)
    if f <= 127:
        return _tomo_mal(f), _tomo_mal_giro(f)
    cuna = en_cuna(1, TOMO)
    if f <= 134:  # sale rebotado y cae en la cuña de donde venía
        t = min((f - 127) / 4, 1)
        x, y, z = mezcla(en_eje(CHOQUE), cuna, t)
        bote = curva((131, 0), (132, 0.06), (133, 0))(f)
        return (x, y, z + 4 * 0.34 * t * (1 - t) + bote), mezcla(DE_CANTO, TUMBADO, curva((127, 0), (131, 1))(f))
    e = _cruza(f)
    x, y, z = mezcla(cuna, en_cuna(-1, TOMO), e)
    e = max(e, 0)
    alza = 4 * 0.16 * e * (1 - e) + curva((144, 0), (145, 0.04), (146, 0))(f)
    return (x, y, z + alza), suma(TUMBADO, (0, 7 * sin(2 * pi * e), 0))


_sobre_bien = curva(
    (58, en_cuna(1, SOBRE)), (60, suma(en_cuna(1, SOBRE), (0, 0.02, 0.03))), (63, (1.02, -1.22, 1.98), "d"),
    (64, (1.02, -1.22, 1.9)), (66, (1.02, -1.22, 1.9)), (68, (1.06, -1.26, 2.0)), (72, en_eje(0.56)),
    (73, en_eje(0.56)), (75, en_eje(0.76)), (77, en_eje(SOBRE_DENTRO + 0.02), "a"),
)
_sobre_bien_giro = curva(
    (58, TUMBADO), (60, (CUNA_INCL - 6, 0, 0)), (63, (-8, 16, 0)), (64, (-12, 8, 0)), (66, (-12, 8, 0)),
    (68, (-6, 18, 0)), (72, DE_CANTO),
)
_sobre_asienta = curva((77, 0.02), (78, -0.03), (79, 0))
_sobre_mal = curva(
    (102, en_cuna(-1, SOBRE)), (104, suma(en_cuna(-1, SOBRE), (0, 0.02, 0.03))),
    (106, (-0.92, -1.06, 1.68), "d"), (108, en_arch(suma(SOBRE_EQUIVOCADO, (0, -0.62, 0.1)))),
    (110, en_arch(SOBRE_EQUIVOCADO), "a"), (111, en_arch(SOBRE_EQUIVOCADO)),
    (112, en_arch(suma(SOBRE_EQUIVOCADO, (0, -0.2, -0.01))), "a"),
)
_sobre_mal_giro = curva(
    (102, TUMBADO), (104, (CUNA_INCL - 6, 0, 0)), (106, (-58, -10, 0)), (108, LLANO), (111, LLANO),
    (112, (-78, 0, 0)),
)


def sobre(f):
    """Centro y rotación del sobre en cada pose."""
    if f <= ACCIONES["incidente"][1]:
        if f >= 77:
            return en_eje(SOBRE_DENTRO + _sobre_asienta(f), f), (0, 0, DE_CANTO[2])
        return _sobre_bien(f), _sobre_bien_giro(f)
    if f <= 112:
        return _sobre_mal(f), _sobre_mal_giro(f)
    cuna = en_cuna(-1, SOBRE)
    if f <= 118:  # se escurre de la ranura, aletea y cae en la cuña de donde venía
        t = min((f - 112) / 3, 1)
        x, y, z = mezcla(_sobre_mal(112), cuna, t)
        bote = curva((115, 0), (116, 0.09, "d"), (117, 0, "a"))(f)
        giro = suma(mezcla(_sobre_mal_giro(112), TUMBADO, t), (34 * sin(pi * t), 24 * sin(2 * pi * t) + 60 * bote, 0))
        return (x, y, z + 4 * 0.1 * t * (1 - t) + bote), giro
    e = _cruza(f)
    x, y, z = mezcla(cuna, en_cuna(1, SOBRE), e)
    e = max(e, 0)
    alza = 4 * 0.8 * e * (1 - e) + curva((144, 0), (145, 0.06), (146, 0))(f)
    return (x, y, z + alza), suma(TUMBADO, (12 * sin(pi * e), -8 * sin(2 * pi * e), 0))


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada acción. Los
    giros van en grados."""
    def limpio(v):
        if campo == "rotation_euler":
            v = tuple(deg(c) for c in v)
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [limpio(valor(f)) for f in range(1, FIN + 1)]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def enciende(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última, con salto)]; con salto, crece y se asienta."""
    salto = (0.35, 0.8, 1.14, 0.96, 1)

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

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
        box(c, (0.1, -0.2, 0.66), (0.09, 0.02, 0.12), PORCELANA, 0.01, (deg(-5), 0, deg(26)))  # acreditación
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

    def anda(self, sitio, giro, inclina, mira, paso):
        """sitio (x, y), giro e inclinación del cuerpo, mirada (cabeceo, lado) y apertura de piernas, por pose."""
        self.sitio, self.giro, self.inclina, self.paso = sitio, giro, inclina, paso
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)
        graba(self.cabeza, "rotation_euler", lambda f: (mira(f)[0], 0, mira(f)[1]))
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (s * paso(f) - inclina(f), 0, 0))

    def vuelta(self, f):
        return (self.inclina(f), 0, self.giro(f))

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
            n = max(modulo(d), 1e-6)
            giro = (-acos(max(-1, min(1, -d[2] / n))) / deg(1), 0, atan2(d[0], -d[1]) / deg(1))
            return giro, n / E / self.BRAZO

        graba(self.brazos[i], "rotation_euler", lambda f: brazo(f)[0])
        graba(self.brazos[i], "scale", lambda f: (1, 1, min(max(brazo(f)[1], 0.42), 1.4)))


def agarre(hombro, pieza, medidas):
    """Dónde coge la mano una pieza: el punto de su superficie más cercano al hombro, llevado hacia los lados."""
    centro, rot = pieza
    q = desgira(suma(hombro, centro, -1), rot)
    q = (q[0] * 2.2, q[1], q[2])
    tope = [m / 2 + 0.035 for m in medidas]
    return suma(centro, gira(tuple(max(-t, min(t, c)) for c, t in zip(q, tope)), rot))


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (hypot(dx, dz) + ancho * 0.8, fondo, ancho), color, 0.012,
        (0, -atan2(dz, dx), 0))


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def hacer_pilotos(par, pos, cuadro):
    """Piloto grande en su casquillo y marco de la ranura, apagados; devuelve sus luces por color."""
    x, y, z = pos
    cyl(par, (x, y, z - 0.17), 0.13, 0.07, CARA, 0.018, n=32)
    ball(par, pos, 0.155, NIEBLA)
    luces = {}
    for nombre, color in (("menta", mint), ("coral", coral)):
        p = group("Piloto " + nombre, par, pos)
        ball(p, Z, 0.185, lit(color, 2.4))
        c = group("Ranura " + nombre, par, cuadro[0])
        marco(c, 0, 0, 0, cuadro[1], cuadro[2], 0.075, lit(color, 2.1), 0.05)
        luces[nombre] = (p, c)
    return luces


def hacer_hoja(par, k):
    """Una hoja del calendario en dos mitades con bisagra: cabecera y tres filas de cuatro meses."""
    tono = (violet, "#b184f2", MORADO)[k]
    marcado = ((0, 0), (2, 1), (3, 2))[k]
    g = group("Hoja %d" % k, par)
    baja = group("Media hoja", g, (0, 0, -HOJA / 2))
    for t in (g, baja):
        box(t, (0, 0, -HOJA / 4), (1.24, 0.012, HOJA / 2 + 0.004), PORCELANA, 0.002)
    box(g, (0, -0.008, -0.1), (1.24, 0.012, 0.17), tono, 0.003)
    box(g, (0, -0.016, -0.1), ((0.5, 0.36, 0.62)[k], 0.01, 0.055), ice, 0.003)
    for fila in range(3):
        t, z = ((g, -0.285), (baja, -0.5 + HOJA / 2), (baja, -0.685 + HOJA / 2))[fila]
        for c in range(4):
            es = (c, fila) == marcado
            x = -0.45 + c * 0.3
            box(t, (x, -0.009, z), (0.25, 0.012, 0.145), tono if es else LAVANDA, 0.003)
            box(t, (x - 0.03, -0.016, z + 0.035), (0.13, 0.008, 0.026), ice if es else MORADO, 0.002)
    return g, baja


def hacer_calendario(par):
    """Calendario de sobremesa: pie, tablero, anillas de latón y tres hojas; las dos primeras pasan."""
    x, y = CAL
    c = group("Calendario", par, (x, y, EJE))
    box(c, (0, 0.06, ARCH_H - EJE + 0.06), (1.2, 0.5, 0.06), CARA, 0.02)
    box(c, (0, 0, -0.41), (1.36, 0.07, 0.9), violet, 0.03)
    for s in (-1, 1):
        box(c, (s * 0.5, 0.17, -0.45), (0.07, 0.05, 0.84), rims, 0.015, (deg(14), 0, 0))
        cyl(c, (s * 0.64, -0.04, -0.82), 0.02, 0.014, brass(gold), 0.004, FRONT, n=16)
    hojas = [hacer_hoja(c, k) for k in range(3)]
    for i in range(6):
        ring(c, (-0.5 + i * 0.2, -0.005, 0.005), 0.1, 0.016, brass(gold), rot=(0, pi / 2, 0))
    return hojas


def hacer_archivador(escena):
    """El puesto del informe anual. Devuelve sus partes animables."""
    g = group("Archivador", escena, ARCH)
    frente = -ARCH_D / 2
    for x in (-0.78, 0.78):
        for y in (-0.36, 0.36):
            cyl(g, (x, y, 0.1), 0.07, 0.1, ink, 0.015, n=24)
    box(g, (0, 0, 0.82), (ARCH_W, ARCH_D, 1.36), PORCELANA, 0.05)
    box(g, (0, -0.005, ARCH_H), (ARCH_W + 0.08, ARCH_D + 0.07, 0.08), violet, 0.03)
    box(g, (0, -0.005, 0.17), (ARCH_W + 0.04, ARCH_D + 0.04, 0.07), violet, 0.02)
    box(g, (0, -0.008, ARCH_H - 0.055), (ARCH_W + 0.02, ARCH_D + 0.02, 0.02), brass(gold), 0.006)
    for s in (-1, 1):  # costados con rejilla
        for i in range(5):
            box(g, (s * (ARCH_W / 2), 0.1, 0.5 + i * 0.09), (0.02, 0.5, 0.035), CARA, 0.008)
    # Dos gavetas bajas, fijas, con tirador.
    for s in (-1, 1):
        box(g, (s * 0.43, frente - 0.012, 0.325), (0.8, 0.03, 0.2), NIEBLA, 0.012)
        box(g, (s * 0.43, frente - 0.04, 0.325), (0.2, 0.03, 0.035), brass(gold), 0.01)
    # Hueco y cajón grande, con sus carpetas colgantes.
    box(g, (0, frente - 0.004, 0.655), (1.5, 0.02, 0.4), ink, 0.006)
    cajon = group("Cajón", g)
    box(cajon, (0, frente + 0.2, 0.49), (1.4, 0.42, 0.025), rims, 0.008)
    for s in (-1, 1):
        box(cajon, (s * 0.7, frente + 0.2, 0.62), (0.025, 0.42, 0.28), rims, 0.008)
    for i in range(4):
        color = (LAVANDA, CELESTE, violet, NIEBLA)[i]
        y = frente + 0.08 + i * 0.09
        box(cajon, (0, y, 0.63), (1.3, 0.03, 0.24), color, 0.008)
        box(cajon, (-0.45 + i * 0.28, y, 0.77), (0.22, 0.03, 0.06), color, 0.008)
    box(cajon, (0, frente - 0.02, 0.655), (1.56, 0.05, 0.42), violet, 0.02)
    marco(cajon, 0, frente - 0.05, 0.655, 1.42, 0.29, 0.018, MORADO, 0.014)
    box(cajon, (0, frente - 0.085, 0.6), (0.46, 0.04, 0.05), brass(gold), 0.015)
    for s in (-1, 1):
        box(cajon, (s * 0.18, frente - 0.065, 0.6), (0.035, 0.05, 0.035), brass(gold), 0.008)
    box(cajon, (0, frente - 0.05, 0.75), (0.42, 0.016, 0.11), PORCELANA, 0.006)
    box(cajon, (-0.04, frente - 0.06, 0.75), (0.26, 0.01, 0.03), MORADO, 0.003)
    # La ranura ancha: placa, fondo oscuro, marco y tornillos.
    x, y, z = RANURA
    box(g, (x, y, z), (RANURA_W + 0.16, 0.02, RANURA_H + 0.16), LAVANDA, 0.008)
    box(g, (x, y - 0.008, z), (RANURA_W, 0.02, RANURA_H), ink, 0.006)
    marco(g, x, y - 0.016, z, RANURA_W + 0.06, RANURA_H + 0.06, 0.06, rims, 0.04)
    for s in (-1, 1):
        for t in (-1, 1):
            cyl(g, (x + s * (RANURA_W / 2 + 0.03), y - 0.042, z + t * (RANURA_H / 2 + 0.03)), 0.02, 0.014,
                brass(gold), 0.004, FRONT, n=16)
    luces = hacer_pilotos(g, (0.74, -0.12, ARCH_H + 0.24), ((x, y - 0.02, z), RANURA_W + 0.06, RANURA_H + 0.06))
    return dict(mueble=g, cajon=cajon, luces=luces, hojas=hacer_calendario(g))


def hacer_buzon(escena):
    """El puesto de la urgencia: buzón de columna con placa y sirena. Devuelve sus partes animables."""
    g = group("Buzón", escena, BUZON, (0, 0, deg(BUZON_GIRO)))
    r = BUZON_R
    cyl(g, (0, 0, 0.2), r + 0.05, 0.16, CARA, 0.03, n=72)
    cyl(g, (0, 0, 0.98), r, 1.5, amber, 0.03, n=72)
    for z in (0.33, 1.66):
        cyl(g, (0, 0, z), r + 0.02, 0.07, PORCELANA, 0.02, n=72)
    cyl(g, (0, 0, 1.75), r + 0.06, 0.09, amber, 0.035, n=72)
    ball(g, (0, 0, 1.79), (r, r, 0.2), amber, n=40)
    for i in range(10):
        a = 2 * pi * i / 10
        ball(g, ((r + 0.02) * cos(a), (r + 0.02) * sin(a), 0.33), 0.02, brass(gold), n=12)
    # Placa con la ranura estrecha y vertical y, debajo, la señal de aviso.
    box(g, (0, -0.45, 1.02), (0.7, 0.24, 1.36), PORCELANA, 0.045)
    marco(g, 0, -0.572, 1.02, 0.62, 1.27, 0.016, brass(gold), 0.014)
    x, y, z = ESTRECHA
    box(g, (x, y + 0.012, z), (ESTRECHA_W + 0.17, 0.02, ESTRECHA_H + 0.17), NIEBLA, 0.008)
    box(g, (x, y + 0.004, z), (ESTRECHA_W, 0.02, ESTRECHA_H), ink, 0.005)
    marco(g, x, y - 0.004, z, ESTRECHA_W + 0.06, ESTRECHA_H + 0.06, 0.06, rims, 0.04)
    cyl(g, (0, -0.58, 0.5), 0.17, 0.03, amber, 0.008, (pi / 2, pi / 2, 0), n=3)
    box(g, (0, -0.6, 0.52), (0.032, 0.016, 0.1), CARA, 0.006)
    ball(g, (0, -0.602, 0.44), (0.02, 0.01, 0.02), CARA, n=12)
    # Sirena: zócalo, cúpula y, dentro de «Giro», dos haces opuestos.
    q = group("Sirena", g, (0, 0, 1.95), Z, 1.3)
    cyl(q, (0, 0, 0.03), 0.25, 0.1, CARA, 0.025, n=48)
    cyl(q, (0, 0, 0.09), 0.22, 0.05, PORCELANA, 0.015, n=48)
    cyl(q, (0, 0, 0.2), 0.18, 0.2, amber, 0.02, n=40)
    ball(q, (0, 0, 0.3), (0.18, 0.18, 0.13), amber)
    for i in range(6):
        a = 2 * pi * i / 6
        cyl(q, (0.195 * cos(a), 0.195 * sin(a), 0.2), 0.012, 0.22, brass(rims), 0.003, n=12)
    viva = group("Sirena encendida", q, (0, 0, 0.21))
    cyl(viva, Z, 0.187, 0.2, lit(amber, 2.6), 0.02, n=40)
    ball(viva, (0, 0, 0.1), (0.187, 0.187, 0.135), lit(amber, 2.6))
    vueltas = group("Giro", viva)
    for s in (-1, 1):
        cyl(vueltas, (s * 0.44, 0, 0.05), 0.06, 0.48, lit("#ffd58c", 1.5), 0.01, (0, s * pi / 2, 0), n=32, top=0.18)
    return dict(mueble=g, viva=viva, vueltas=vueltas)


def hacer_telefono(escena):
    """Teléfono de sobremesa en su columna. Devuelve cuerpo, auricular y ondas."""
    x, y, z = TELEFONO
    cyl(escena, (x, y + 0.05, (S + 0.12 + z) / 2), 0.075, z - S - 0.12, PORCELANA, 0.015, n=32)
    cyl(escena, (x, y + 0.05, S + 0.17), 0.17, 0.09, amber, 0.02, n=40)
    cyl(escena, (x, y + 0.05, z - 0.16), 0.095, 0.05, brass(gold), 0.012, n=32)
    box(escena, (x, y, z - 0.03), (0.64, 0.5, 0.06), CARA, 0.02)
    t = group("Teléfono", escena, TELEFONO, (0, 0, deg(-8)), 1.2)
    box(t, (0, 0.02, 0.06), (0.48, 0.36, 0.12), PORCELANA, 0.035)
    cara = group("Teclado", t, (0, -0.05, 0.13), (deg(24), 0, 0))
    box(cara, Z, (0.44, 0.27, 0.06), PORCELANA, 0.02)
    for i in range(3):
        for j in range(3):
            box(cara, (-0.09 + i * 0.09, -0.08 + j * 0.075, 0.035), (0.065, 0.05, 0.02), CELESTE, 0.008)
    for s in (-1, 1):
        box(t, (s * 0.16, 0.12, 0.18), (0.07, 0.1, 0.12), PORCELANA, 0.02)
    a = group("Auricular", t)
    box(a, (0, 0.12, 0.29), (0.46, 0.09, 0.075), amber, 0.03)
    for s in (-1, 1):
        cyl(a, (s * 0.2, 0.12, 0.235), 0.075, 0.09, amber, 0.02, n=32)
        cyl(a, (s * 0.2, 0.12, 0.187), 0.06, 0.015, CARA, 0.004, n=28)
    line(t, [(-0.24, 0.08, 0.06), (-0.31, 0.02, 0.0), (-0.33, 0.0, -0.18), (-0.3, 0.03, -0.3), (-0.22, 0.06, -0.2)],
         0.017, ink, soft=True)
    ondas = group("Ondas", escena, (x, y - 0.05, z + 0.34))
    for s in (-1, 1):
        for r in (0.4, 0.51):
            mitad = 0 if s > 0 else pi
            ring(ondas, Z, r, 0.018, lit(amber, 2), a0=mitad - 0.5, a1=mitad + 0.5, rot=FRONT)
    return t, a, ondas


def hacer_casillero(escena):
    """Lo que une los dos puestos: zócalo común, casillero con papeles entre los dos y mástil del piloto."""
    box(escena, (0.08, 0.62, S + 0.06), (4.16, 1.14, 0.12), CARA, 0.035)
    box(escena, (0.08, 0.045, S + 0.06), (3.9, 0.02, 0.03), lit(co, 0.9), 0.008)
    g = group("Casillero", escena, (0.2, 0.86, S + 0.12))
    box(g, (0, 0.1, 0.72), (0.78, 0.4, 1.44), NIEBLA, 0.03)
    box(g, (0, 0.08, 1.47), (0.86, 0.48, 0.06), CELESTE, 0.02)
    for i in range(4):
        for s in (-1, 1):
            x, z = s * 0.17, 0.24 + i * 0.33
            box(g, (x, -0.1, z), (0.27, 0.02, 0.26), CARA, 0.01)
            box(g, (x, -0.115, z - 0.085), (0.22, 0.03, 0.05), (PORCELANA, LAVANDA, ice)[i % 3], 0.008)
            if (i + s) % 2:
                box(g, (x + 0.02, -0.115, z - 0.035), (0.2, 0.03, 0.04), NIEBLA, 0.008)
    x, y, z = PILOTO_URGENTE
    cyl(escena, (x, y, (S + 0.12 + z - 0.18) / 2), 0.035, z - 0.18 - S - 0.12, rims, 0.01, n=24)


def hacer_mesa(escena):
    """Mesa baja de madera con una cuña violeta, otra ámbar, una taza y un bolígrafo."""
    box(escena, (0, -1.6, MESA - 0.035), (2.96, 0.84, 0.07), MADERA, 0.025)
    box(escena, (0, -1.6, MESA - 0.09), (2.7, 0.66, 0.05), shade, 0.015)
    for x in (-1.3, 1.3):
        for y in (-1.88, -1.32):
            cyl(escena, (x, y, S + 0.17), 0.04, 0.34, rims, 0.01, n=24)
            cyl(escena, (x, y, S + 0.015), 0.055, 0.03, ink, 0.008, n=24)
    for lado, color, filete in ((-1, violet, LAVANDA), (1, amber, "#ffe0ae")):
        c = group("Cuña", escena, (lado * CUNA_X, CUNA_Y, MESA + 0.09), (deg(CUNA_INCL), 0, 0))
        box(c, (0, 0.03, 0.31), (1.0, 0.05, 0.66), color, 0.018)
        box(c, (0, -0.03, -0.025), (1.0, 0.16, 0.045), color, 0.016)
        marco(c, 0, 0.003, 0.32, 0.84, 0.48, 0.025, filete, 0.014)
        for x in (-0.42, 0.42):
            box(escena, (lado * CUNA_X + x, -1.48, MESA + 0.11), (0.06, 0.24, 0.2), color, 0.015)
    cyl(escena, (1.4, -1.3, MESA + 0.075), 0.065, 0.15, PORCELANA, 0.014, n=32)
    cyl(escena, (1.4, -1.3, MESA + 0.146), 0.053, 0.015, "#8a5a35", 0.004, n=28)
    ring(escena, (1.47, -1.3, MESA + 0.08), 0.04, 0.012, PORCELANA, rot=FRONT)
    cyl(escena, (0.0, -1.86, MESA + 0.018), 0.018, 0.3, violet, 0.005, (0, pi / 2, deg(12)), n=16)


def hacer_tomo(escena):
    """El informe anual: tapas violetas, canto de páginas, lomo con nervios de latón y, en la tapa, un calendario."""
    ancho, grueso, alto = TOMO
    g = group("Tomo", escena)
    box(g, (0.01, 0, 0.015), (ancho - 0.06, grueso - 0.07, alto - 0.05), "#f3e9d2", 0.012)
    for i in range(4):  # hojas en el canto
        box(g, (0.012, -0.075 + i * 0.05, 0.018), (ancho - 0.052, 0.008, alto - 0.042), "#cdbf9f", 0.002)
    for s in (-1, 1):
        box(g, (0, s * (grueso / 2 - 0.0175), 0), (ancho, 0.035, alto), violet, 0.014)
    box(g, (0, 0, -alto / 2 + 0.02), (ancho, grueso, 0.04), violet, 0.016)
    for x in (-0.44, -0.3, 0.3, 0.44):
        box(g, (x, 0, -alto / 2 + 0.016), (0.035, grueso + 0.012, 0.046), brass(gold), 0.01)
    box(g, (0, 0, -alto / 2 - 0.002), (0.42, 0.13, 0.012), PORCELANA, 0.004)
    box(g, (0, 0, -alto / 2 - 0.009), (0.3, 0.035, 0.008), MORADO, 0.002)
    y = -grueso / 2
    marco(g, 0, y - 0.002, 0.02, ancho - 0.12, alto - 0.14, 0.014, brass(gold), 0.01)
    box(g, (-0.2, y - 0.004, 0.03), (0.44, 0.014, 0.44), PORCELANA, 0.005)
    box(g, (-0.2, y - 0.012, 0.2), (0.44, 0.012, 0.1), MORADO, 0.004)
    for f in range(3):
        for c in range(4):
            box(g, (-0.35 + c * 0.1, y - 0.013, 0.095 - f * 0.1), (0.07, 0.01, 0.065),
                MORADO if (c, f) == (3, 2) else LAVANDA, 0.003)
    for i, w in enumerate((0.34, 0.26, 0.34, 0.2)):
        box(g, (0.12 + w / 2, y - 0.004, 0.2 - i * 0.11), (w, 0.012, 0.045), LAVANDA, 0.004)
    for sx in (-1, 1):
        for sz in (-1, 1):
            box(g, (sx * (ancho / 2 - 0.03), y - 0.002, sz * (alto / 2 - 0.03)), (0.075, 0.02, 0.075), brass(gold),
                0.008)
    box(g, (0.36, 0, alto / 2 + 0.02), (0.06, 0.012, 0.12), amber, 0.004)  # cinta de lectura
    return g


def hacer_sobre(escena):
    """El aviso urgente: sobre claro con solapa, banda ámbar ancha y lacre con señal."""
    _, grueso, alto = SOBRE
    g = group("Sobre", escena)
    box(g, Z, SOBRE, PORCELANA, 0.02)
    for s in (-1, 1):
        y = s * (grueso / 2 + 0.002)
        box(g, (-0.3, y, 0), (0.17, 0.01, alto - 0.01), amber, 0.003)
        barra(g, (-0.19, alto / 2 - 0.03), (0.12, -0.02), y, 0.022, 0.012, rims)
        barra(g, (0.43, alto / 2 - 0.03), (0.12, -0.02), y, 0.022, 0.012, rims)
        for i, w in enumerate((0.3, 0.2)):
            box(g, (-0.1 + w / 2, y, -0.15 - i * 0.07), (w, 0.01, 0.03), shade, 0.003)
        cyl(g, (0.12, y, 0.0), 0.11, 0.024, amber, 0.008, FRONT, n=36)
        box(g, (0.12, y + s * 0.014, 0.022), (0.026, 0.012, 0.075), CARA, 0.005)
        ball(g, (0.12, y + s * 0.016, -0.045), (0.016, 0.008, 0.016), CARA, n=12)
    return g


def hacer_contexto(escena):
    """Planta a la izquierda y papelera a la derecha. Devuelve la mata, que se agita con los golpes."""
    x, y = -2.45, -0.72
    cyl(escena, (x, y, S + 0.17), 0.16, 0.34, PORCELANA, 0.03, n=48, top=0.22)
    cyl(escena, (x, y, S + 0.33), 0.24, 0.06, CELESTE, 0.02, n=48)
    cyl(escena, (x, y, S + 0.355), 0.19, 0.03, "#5a3d2b", 0.008, n=40)
    planta = group("Planta", escena, (x, y, S + 0.36))
    for i in range(9):
        h = group("Hoja verde", planta, Z, (deg(30 if i < 8 else 0), 0, pi * i / 4))
        ball(h, (0, 0, 0.23), (0.075, 0.03, 0.24), ("#2f9c85", "#257a6b")[i % 2])
    x, y = 2.45, -0.62
    cyl(escena, (x, y, S + 0.2), 0.16, 0.4, rims, 0.02, n=40, top=0.2)
    cyl(escena, (x, y, S + 0.4), 0.21, 0.035, CARA, 0.012, n=40)
    for dx, dy, r in ((-0.07, 0.02, 0.09), (0.08, -0.03, 0.08), (0.01, 0.08, 0.085)):
        ball(escena, (x + dx, y + dy, S + 0.42), r, PORCELANA, n=8)
    return planta


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    hacer_casillero(escena)
    arch = hacer_archivador(escena)
    buz = hacer_buzon(escena)
    tel, auricular, ondas = hacer_telefono(escena)
    hacer_mesa(escena)
    planta = hacer_contexto(escena)
    i1 = ACCIONES["informe"][1]
    u0, u1 = ACCIONES["incidente"]
    c0, c1 = ACCIONES["cruce"]

    # ---- el archivador: sacudidas, cajón, calendario y pilotos ----
    graba(arch["mueble"], "rotation_euler", lambda f: (arch_tiembla(f), 0, 0))
    graba(arch["mueble"], "location", arch_sitio)
    cajon = curva((32, ABIERTO), (33, ABIERTO + 0.06), (36, 0, "a"), (37, 0.05), (38, 0))
    graba(arch["cajon"], "location", lambda f: (0, -ABIERTO if f >= c0 else -cajon(f), 0))
    for k, (g, baja) in enumerate(arch["hojas"]):
        if k == 2:  # la última se queda
            graba(g, "location", lambda f: (0, -0.043, 0))
            continue
        a = 37 + 2 * k  # cada hoja sube por delante, pasa sobre las anillas y cae detrás
        vuelta = curva((a, 0), (a + 1, 8), (a + 4, -180, "a"), (a + 7, -360, "d"))
        atras = curva((a + 3, 0), (a + 5, 1, "l"))
        arrastra = curva((a, 0), (a + 2, 46), (a + 4, 38), (a + 6, -20), (a + 7, 0))
        delante, detras = -0.075 + 0.016 * k, 0.065 + 0.016 * k
        graba(g, "location", lambda f, d=delante, t=detras, e=atras: (0, d if f >= c0 else mezcla(d, t, e(f)), 0))
        graba(g, "rotation_euler", lambda f, v=vuelta: (0 if f >= c0 else v(f), 0, 0))
        graba(baja, "rotation_euler", lambda f, v=arrastra: (0 if f >= c0 else v(f), 0, 0))
    for luz in arch["luces"]["menta"]:
        enciende(luz, (42, i1, True), (u0, u1, False))
    for luz in arch["luces"]["coral"]:
        enciende(luz, (111, c1, True))

    # ---- el buzón: sacudidas, sirena, teléfono y pilotos ----
    graba(buz["mueble"], "rotation_euler", lambda f: (buzon_tiembla(f), 0, BUZON_GIRO))
    graba(buz["mueble"], "location", buzon_sitio)
    enciende(buz["viva"], (84, u1, True))
    rueda = curva((83, 0), (85, 40, "a"), (94, 680, "l"), (96, 775, "d"))  # acaba con los haces a los lados
    graba(buz["vueltas"], "rotation_euler", lambda f: (0, 0, rueda(f) if f <= u1 else 0))
    timbre = ((86, 0.1), (89, 0.12), (92, 0.08))

    def salto(f, k):
        return sum(k * h * (0, 1, 0.55, 0)[f - a + 1] for a, h in timbre if -1 <= f - a <= 2)

    ladeo = curva((85, 0), (86, 9), (87, -8), (88, 7), (89, -10), (90, 9), (91, -7), (92, 8), (93, -5),
                  (94, 2), (95, 0))
    x, y, z = TELEFONO
    graba(tel, "location", lambda f: (x, y, z + salto(f, 0.8)))
    graba(tel, "rotation_euler", lambda f: (0, 0.4 * ladeo(f), -8 + ladeo(f)))
    graba(auricular, "location", lambda f: (0, 0, salto(f, 2.6)))
    graba(auricular, "rotation_euler", lambda f: (0, -1.3 * ladeo(f), 0))
    tam = curva((85, HIDE), (86, 1.15), (88, 0.8), (89, 1.2), (91, 0.8), (92, 1.15), (94, 0.95), (95, 1))
    graba(ondas, "scale", lambda f: tam(f) if f <= u1 else HIDE)
    luces = hacer_pilotos(escena, PILOTO_URGENTE, (en_eje(0.012), ESTRECHA_W + 0.06, ESTRECHA_H + 0.06))
    for nombre, tramo in (("menta", (91, u1, True)), ("coral", (127, c1, True))):
        piloto, cuadro = luces[nombre]
        enciende(piloto, tramo)
        enciende(cuadro, tramo)
        graba(cuadro, "location", lambda f: en_eje(0.012, f))
        graba(cuadro, "rotation_euler", lambda f: (buzon_tiembla(f), 0, BUZON_GIRO))

    # ---- el tomo y el sobre ----
    for ob, datos in ((hacer_tomo(escena), tomo), (hacer_sobre(escena), sobre)):
        graba(ob, "location", lambda f, d=datos: d(f)[0])
        graba(ob, "rotation_euler", lambda f, d=datos: d(f)[1])

    hojas = temblor((26, 8), (36, 6), (127, 9))
    graba(planta, "rotation_euler", lambda f: (-hojas(f), 0.6 * hojas(f), 0))

    # ---- la persona del Consorcio ----
    p = Persona(escena, "Consorcio", co, "#332435")
    izq, der, medio = (-0.62, -0.82), (0.4, -0.84), (0.0, -0.84)
    p.anda(
        sitio=curva((1, izq), (16, izq), (20, (-0.04, -0.6)), (24, (-0.06, -0.54)), (26, (-0.06, -0.5)),
                    (31, (-0.06, -0.5)), (36, (0.06, -0.62)), (51, (0.06, -0.62)), (57, der), (66, der),
                    (71, (-0.36, -0.88)), (73, (-0.36, -0.88)), (75, (-0.48, -0.96)), (77, (-0.02, -0.5), "a"),
                    (83, (-0.02, -0.5)), (88, (-0.14, -0.84)), (u1, (-0.14, -0.84)), (c0, izq), (103, izq),
                    (106, (-0.1, -0.62)), (110, (-0.12, -0.54)), (111, (-0.12, -0.54)), (114, (-0.02, -0.66)),
                    (118, (-0.02, -0.66)), (121, der), (122, der), (124, (-0.56, -0.96)), (125, (-0.6, -0.96)),
                    (127, (-0.45, -0.84), "a"), (130, (-0.56, -0.92)), (134, (-0.56, -0.92)), (137, medio)),
        giro=curva((1, 0), (16, 0), (21, -110), (23, -118), (31, -118), (37, -70), (51, -70), (57, 0), (66, 0),
                   (68, -12), (71, 130), (72, 136), (82, 136), (88, 62), (u1, 62), (c0, 0), (104, 0), (108, -118),
                   (111, -118), (115, -50), (118, -50), (121, 0), (122, 0), (125, 134), (127, 134), (131, 74),
                   (134, 74), (137, 0)),
        inclina=curva((1, 14), (2, 14), (4, 18), (6, -2), (10, -8), (12, -3), (16, -3), (18, -8), (22, 4), (24, -5),
                      (26, 13), (29, 8), (31, 8), (35, -8), (38, 0), (43, 0), (45, -7), (47, -4), (51, -4), (57, 14),
                      (60, 16), (62, -4), (63, -7), (64, -3), (66, -3), (68, -8), (72, 2), (75, -6), (77, 16), (79, 9),
                      (82, 9), (85, 0), (86, -12), (89, -3), (92, -9), (95, -4), (u1, -4), (c0, 14), (102, 14),
                      (103, 18), (105, -5), (110, 7), (111, 7), (113, -9), (116, 0), (118, 0), (121, 14), (122, 18),
                      (124, -4), (125, -9), (127, 5), (129, -15), (132, 0), (134, 0), (137, 14), (138, 18), (141, -2),
                      (144, 16), (146, 11)),
        mira=curva((1, (8, 0)), (5, (12, 0)), (10, (-26, 0)), (16, (-26, 0)), (23, (2, -6)), (31, (2, -6)),
                   (36, (14, -14)), (39, (-20, -40)), (51, (-20, -40)), (57, (8, 8)), (60, (12, 8)), (63, (-18, 24)),
                   (66, (-18, 24)), (72, (2, 4)), (82, (2, 4)), (86, (-16, 10)), (90, (-18, 32)), (94, (-14, 26)),
                   (u1, (-14, 26)), (c0, (8, 0)), (104, (12, 0)), (108, (2, -6)), (111, (2, -6)), (115, (20, -8)),
                   (118, (20, -8)), (121, (8, 0)), (125, (0, 4)), (127, (2, 4)), (131, (18, -10)), (134, (18, -10)),
                   (136, (-2, -28)), (138, (-2, 28)), (140, (-2, -28)), (142, (-2, 28)), (144, (0, -24)),
                   (146, (2, 14)), (147, (2, 0))),
        paso=curva((16, 0), (17, 18), (19, -18), (20, 0), (24, 0), (26, 8), (31, 8), (33, -12), (36, 0), (51, 0),
                   (53, 20), (55, -20), (57, 0), (66, 0), (68, 20), (70, -16), (71, 0), (75, 0), (76, 24), (77, 12),
                   (79, 0), (83, 0), (85, 16), (88, 0),
                   (103, 0), (104, 18), (106, 0), (111, 0), (113, 10), (115, 0), (118, 0), (119, 16), (121, 0),
                   (122, 0), (123, 24), (125, 0), (127, 14), (129, 0), (134, 0), (135, 14), (137, 0)),
    )
    # Cada mano: cuánto toca lo que lleva (0 a 1) y su gesto libre, en coordenadas del cuerpo.
    abajo = [(s * 0.3, -0.1, 0.46) for s in (-1, 1)]
    cintura = [(s * 0.36, -0.2, 0.62) for s in (-1, 1)]
    lejos = [(s * 0.5, -0.16, 1.16) for s in (-1, 1)]
    toca = (
        curva((1, 1), (27, 1), (30, 0), (54, 0), (57, 1), (60, 1), (62, 0), (70, 0), (72, 1), (77, 1), (79, 0), (u1, 0),
              (c0, 1), (110, 1), (112, 0), (119, 0), (121, 1), (127, 1), (128, 0), (134, 0), (137, 1)),
        curva((1, 1), (26, 1), (29, 0), (54, 0), (57, 1), (77, 1), (78, 0), (u1, 0), (c0, 1), (110, 1), (111, 0),
              (119, 0), (121, 1), (127, 1), (128, 0), (134, 0), (137, 1)),
    )
    gesto = (
        curva((30, abajo[0]), (36, abajo[0]), (41, lejos[0]), (44, (-0.5, -0.2, 1.1)), (51, (-0.5, -0.2, 1.1)),
              (57, abajo[0]), (60, abajo[0]), (64, cintura[0]), (83, cintura[0]), (87, lejos[0]),
              (94, (-0.42, -0.3, 0.98)), (u1, (-0.42, -0.3, 0.98)), (c0, abajo[0]), (111, cintura[0]),
              (115, lejos[0]), (117, cintura[0]), (127, cintura[0]), (130, lejos[0]), (132, cintura[0])),
        curva((30, abajo[1]), (36, abajo[1]), (41, cintura[1]), (51, cintura[1]), (57, abajo[1]), (77, cintura[1]),
              (83, cintura[1]), (87, lejos[1]), (94, (0.46, -0.24, 1.06)), (u1, (0.46, -0.24, 1.06)), (c0, abajo[1]),
              (111, cintura[1]), (115, lejos[1]), (117, cintura[1]), (127, cintura[1]), (130, lejos[1]),
              (132, cintura[1])),
    )
    # En el cambio de cuñas, cada mano lleva una cosa hasta el centro y vuelve con la otra.
    releva = curva((140, 0), (142, 1, "l"))

    def coge(i, f):
        h = p.hombro(i, f)
        con_tomo, con_sobre = agarre(h, tomo(f), TOMO), agarre(h, sobre(f), SOBRE)
        if f <= i1:
            return con_tomo
        if f < 119:
            return con_sobre
        if f <= 134:
            return con_tomo
        return mezcla(con_sobre, con_tomo, releva(f) if i == 0 else 1 - releva(f))

    for i in (0, 1):

        def destino(f, i=i):
            libre, t = p.punto(gesto[i](f), f), toca[i](f)
            return libre if t == 0 else mezcla(libre, coge(i, f), t)

        p.mano(i, destino)
    return dict(ACCIONES)
