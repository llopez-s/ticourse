"""La oficina comarcal sin conexión: los controladores están sanos, pero nadie llega hasta ellos.

Un valle verde con río. A la izquierda, la oficina en corte (paredes blancas, tejado sin el faldón de delante) con dos
puestos, la administrativa y un compañero con móvil. A la derecha, el CPD: dos controladores en una caseta celeste, con
el piloto menta siempre encendido. En medio, dos líneas gruesas: un cable alto y, de respaldo, un tubo por el suelo.

- `corta`: por las dos líneas viajan pulsos; se parte el cable con un latigazo y después el tubo. Las pantallas pasan a
  coral; los controladores siguen en menta.
- `intenta`: (corte) un sobre con candado sale de un puesto, llega al borde del corte, se asoma, se balancea y vuelve.
  El compañero mira el móvil y se encoge de hombros.
- `instala`: (corte) una grúa posa un tercer controlador en la oficina; de él salen dos cables a los puestos y sus
  pantallas pasan a menta. Las líneas siguen partidas.
- `cerca`: (corte, sin ese controlador) brota una valla alrededor de la oficina. Dentro, su sitio sigue vacío, con
  contorno de trazos, y las pantallas siguen en coral.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  corta     1 un pulso va por el cable (1-6) y otro vuelve por el tubo (6-11)                     reposo 11
           12 otro pulso sube y el cable se parte en 15; latigazo y chispa; el pájaro huye        reposo 22
           23 el tubo se parte en 25 y su trozo salta; pantallas en coral (25 y 27)               reposo 31-34
  intenta  35 el sobre sale del puesto y frena al borde del corte (45)                            reposo 45
           46 se asoma al vacío, se balancea y recula                                             reposo 56-57
           57 vuelve y cae al pie de la mesa (61); el del móvil hace «nada»                       reposo 65-68
  instala  69 la grúa gira con el controlador colgado, que se mece al frenar                      reposo 80
           81 baja y se posa (87); se enciende su piloto; el gancho sube                          reposo 92
           93 salen los dos cables (93-96); las pantallas, en menta (96 y 97)                     reposo 101-104
  cerca   105 brota la valla en cadena por la izquierda y por delante                             reposo 116
          117 se cierra por la derecha; travesaño y banderín (122)                                reposo 126
          127 se dibuja el hueco del controlador (127-130); las pantallas insisten en coral       reposo 134-138

La escena está girada `ESC` grados: la cámara la ve 14 grados desde su derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, valores_cae, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, group, ice, ink, key, line, lit, mint, rims, ring, shade

CAMERA = (7.6, 1.05, 30, 24)
ACCIONES = dict(corta=[1, 34], intenta=[35, 68], instala=[69, 104], cerca=[105, 138])
# El latigazo arriba y abajo, el trozo de tubo en el aire, el sobre asomado, la grúa pasada, la carga a media bajada,
# el salto de los dos y la valla a medio brotar.
EXTREMOS = [16, 19, 27, 50, 77, 84, 98, 112]
# El cable partido; las mitades colgando; el sobre en el borde; el controlador posado; las pantallas en menta; la valla
# cerrada; el contorno entero.
LATE_ANCHORS = {"corta": 15, "corte": 22, "intenta": 45, "nuevo": 88, "instala": 97, "cerca": 116, "hueco": 131}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "oficina": (-1.9603, 0.1245, 1.86),
    "cpd": (1.9158, 0.3933, 1.98),
    "corte": (0.0147, 0.3683, 1.6008),
    "respaldo": (1.0703, -0.2861, 0.62),
    "puesto": (-1.9291, -0.8548, 1.1),
    "nuevo": (-1.4501, -0.4574, 1.5236),
    "hueco": (-1.4556, -0.4382, 0.75),
    "corta": (0.4226, 0.4853, 2.07),
    "intenta": (0.0382, 0.2294, 2.35),
    "instala": (-0.8333, -0.5406, 1.1),
    "cerca": (-1.5783, -1.3888, 0.64),
    "foco": (0.0, 0.0, 1.05),
}

S = 0.38  # suelo: el campo que cubre la tapa de la peana
FIN = ACCIONES["cerca"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 16

TEJA, TEJA_2, TEJA_3 = "#b0622f", "#8a4722", "#c98046"
CAMPO, CAMPO_2, CAMPO_3 = "#4c7f3f", "#3d6a34", "#6a9c50"
CIAN, CIAN_2 = "#22b9d6", "#1590ab"
MARFIL, CREMA, MADERA = "#f6ecd2", "#dfd0ab", "#a5754a"
ESTACA = "#f3e6c8"
TINTA = "#6d9fcf"
MENTA = "#18c79c"
AZUL_JERSEY, AZUL_CABLE = "#4a5fa5", "#3f7fc0"

# Oficina: centro, medio ancho y medio fondo; el suelo de dentro. Los puestos y el hueco, medidos desde su centro.
OFI, ANCHO, FONDO = (-1.55, 0.1), 1.25, 0.8
PISO = S + 0.07
MESAS = (-0.54, 0.6)
MESA_Y, PANTALLA_Z = -0.34, 1.1
NUEVO, TALLA = (0.03, 0.1), 0.44  # el controlador de la oficina: sitio y escala
CPD, TALLA_CPD = (1.95, 0.35), 0.46
# Línea principal: los dos postes. Respaldo: el tubo, sus extremos y el trozo que salta.
POSTES, LINEA_Y, LINEA_Z = (-0.02, 1.1), 0.35, 2.15
TUBO_Y, TUBO_Z, TUBO, ROTO = -0.5, S + 0.12, (-0.28, 1.28), (0.34, 0.66)
MEDIO = (sum(POSTES) / 2, LINEA_Y, LINEA_Z - 0.08)
# Grúa: su pie, la altura de la pluma y su alcance justo hasta el hueco.
GRUA, PLUMA_Z = (-0.12, 1.4), 3.24
LEJOS = (OFI[0] + NUEVO[0] - GRUA[0], OFI[1] + NUEVO[1] - GRUA[1])
ALCANCE, META = hypot(*LEJOS), atan2(LEJOS[1], LEJOS[0]) * 180 / pi
ALTA = 1.74  # altura a la que viaja la carga

# Controlador, en su propio sistema: origen en el centro de la base y frente hacia -y.
TW, TD, TH = 1.44, 1.0, 2.7
LOMO = (0, -0.6, 1.6)  # el eje del libro
VUELO = 10  # cuánto se adelanta el canto de cada hoja, en grados
PILOTO = (0, -0.53, 2.44)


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
    """Los valores de un gesto (`valores_lanza`) como función de la pose."""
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


def en_oficina(p):
    return (OFI[0] + p[0], OFI[1] + p[1], *p[2:])


# Las líneas y lo que viaja ---------------------------------------------------------------------------

latigo = pista((14, 0.0), (16, -16.0), (19, 104.0), (21, 58.0), (22, 68.0))  # giro de cada medio cable
levanta = pista((24, 0.0), (26, 21.0), (28, 10.0), (30, 13.0))  # y de cada medio tubo
MEDIO_CABLE = (POSTES[1] - POSTES[0]) / 2


def punta(lado, f):
    """Extremo suelto del medio cable que cuelga de cada poste (0 izquierdo, 1 derecho)."""
    s = -1 if lado else 1
    a, x, z = deg(s * latigo(f)), s * MEDIO_CABLE, -0.08
    return POSTES[lado] + x * cos(a) + z * sin(a), LINEA_Y, LINEA_Z - x * sin(a) + z * cos(a)


ACOMETIDA = ((-0.42, 0.72, 1.72), (POSTES[0], LINEA_Y, LINEA_Z))
LLEGADA = ((POSTES[1], LINEA_Y, LINEA_Z), (1.42, 0.3, 1.99))
POR_CABLE = (*ACOMETIDA, MEDIO, *LLEGADA)
POR_TUBO = ((1.5, -0.12, TUBO_Z), (TUBO[1], TUBO_Y, TUBO_Z), (0.5, TUBO_Y, TUBO_Z), (TUBO[0], TUBO_Y, TUBO_Z),
            (-0.4, TUBO_Y, TUBO_Z))


def recorre(por, f0, f1, hasta=1.0):
    """Avanza por la ruta entre dos poses, a paso constante, hasta la parte `hasta`."""
    tramos = [hypot(*(a - b for a, b in zip(p, q))) for p, q in zip(por, por[1:])]

    def sitio(f):
        d = sum(tramos) * hasta * min(1, max(0, (f - f0) / (f1 - f0)))
        for p, q, largo in zip(por, por[1:], tramos):
            if d <= largo:
                return mezcla(p, q, d / largo)
            d -= largo
        return por[-1]
    return sitio


_trozo = ((sum(ROTO) / 2, TUBO_Y, TUBO_Z), (0.74, -1.42, S + 0.1))
_salta = curva(valores_lanza(25, 29, *_trozo, 0.75))
_bota = curva(valores_lanza(29, 31, _trozo[1], _trozo[1], 0.09))


def camino_trozo(f):
    return _salta(f) if f < 29 else _bota(f)


SALE = en_oficina((MESAS[1], MESA_Y - 0.14, PANTALLA_Z + 0.1))
BORDE = (0.1, LINEA_Y - 0.14, LINEA_Z + 0.2)
CAE_AL_PIE = en_oficina((MESAS[1] - 0.04, MESA_Y - 0.36, PISO + 0.16))
_prepara = pista((35, SALE), (38, suma(SALE, (0.02, -0.06, 0.16))))
_sube = curva(valores_lanza(38, 43, suma(SALE, (0.02, -0.06, 0.16)), suma(BORDE, (0.14, 0, 0)), 0.25))
_asoma = pista((43, suma(BORDE, (0.14, 0, 0))), (45, BORDE), (47, BORDE), (50, suma(BORDE, (0.36, 0, 0.05))),
               (53, suma(BORDE, (-0.1, 0, 0.02))), (56, BORDE))
_vuelve = curva(valores_lanza(57, 61, BORDE, CAE_AL_PIE, 0.3))


def camino_sobre(f):
    return _prepara(f) if f < 38 else _sube(f) if f < 43 else _asoma(f) if f < 57 else _vuelve(f)


# La grúa: primero gira, después baja la carga y se retira.
pluma = pista((69, -84.0), (71, -80.0), (77, META - 2.5), (80, META), (93, META), (100, META + 34))
_baja = pista((69, ALTA), (81, ALTA), (83, ALTA + 0.08), (87, PISO))
gancho = pista((69, 0.0), (89, 0.0), (92, 1.15))


def extremo(f):
    """Punta de la pluma, en planta."""
    a = deg(pluma(f))
    return GRUA[0] + ALCANCE * cos(a), GRUA[1] + ALCANCE * sin(a)


def carga(f):
    x, y = extremo(f) if f < 80 else en_oficina((*NUEVO, 0))[:2]
    return x, y, _baja(f)


ALTO_DC = (TH + 0.08) * TALLA  # del suelo del controlador al gancho


def alto_gancho(f):
    return _baja(f) + ALTO_DC + 0.12 + gancho(f)


# Anclas ----------------------------------------------------------------------------------------------


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        oficina=en_oficina((-0.3, 0.56, 1.86)),  # el tejado
        cpd=(CPD[0], CPD[1] - 0.5, 1.98),  # el alero de la caseta
        corte=punta(0, 22),
        respaldo=(0.95, TUBO_Y - 0.07, TUBO_Z + 0.12),  # el tubo, en la mitad que llega al CPD
        puesto=en_oficina((MESAS[0], MESA_Y - 0.05, PANTALLA_Z)),
        nuevo=en_oficina((NUEVO[0], NUEVO[1] - 0.24, PISO + PILOTO[2] * TALLA)),
        hueco=en_oficina((NUEVO[0], NUEVO[1] - 0.22, PISO + 0.3)),
        corta=MEDIO,
        intenta=BORDE,
        instala=en_oficina((MESAS[1], MESA_Y - 0.05, PANTALLA_Z)),
        cerca=(OFI[0] - 0.35, VALLA_Y, S + 0.26),
        foco=(0, 0, 1.05),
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
    """La torre de `gemelos` en pequeño, con menos piezas: puerta oscura, banda celeste y el libro de tapas cian.
    Devuelve la torre, el piloto menta y las demás luces."""
    g = group(nombre, par)
    box(g, (0, 0, 0.05), (1.36, 0.92, 0.1), CARA, 0.02)
    box(g, (0, 0, 1.33), (TW, TD, 2.5), PORCELANA, 0.09)
    box(g, (0, 0, 2.44), (TW + 0.03, TD + 0.03, 0.27), CELESTE, 0.05)
    box(g, (0, 0, 2.64), (1.3, 0.86, 0.12), NIEBLA, 0.04)
    box(g, (0, -TD / 2 - 0.01, 1.2), (1.24, 0.05, 2.06), CARA, 0.03)
    luces = group("Luces", g)
    for z in (0.34, 0.6):
        box(g, (0, -TD / 2 - 0.045, z), (1.0, 0.03, 0.2), shade, 0.02)
        box(luces, (-0.3, -TD / 2 - 0.07, z), (0.24, 0.016, 0.07), lit(co, 1.3), 0.006)
    cyl(g, (0, -TD / 2 - 0.02, PILOTO[2]), 0.165, 0.05, CARA, 0.012, FRONT, n=40)
    piloto = group("Piloto menta", g, PILOTO)
    ball(piloto, Z, (0.125, 0.07, 0.125), lit(MENTA, 1.7))
    box(g, (0, -0.64, LOMO[2] - 0.57), (1.26, 0.26, 0.05), brass(), 0.016)
    for s in (-1, 1):
        h = group("Hoja", g, LOMO, (0, 0, deg(-s * VUELO)))
        box(h, (s * 0.33, 0, 0), (0.66, 0.04, 1.08), CIAN, 0.016)
        box(h, (s * 0.3, -0.05, 0), (0.6, 0.07, 0.98), MARFIL, 0.012)
        for z in (-0.3, -0.06) if s < 0 else (-0.3, 0.02, 0.34):
            box(h, (s * 0.31, -0.09, z), (0.42, 0.014, 0.07), TINTA, 0.005)
        if s < 0:  # el retrato
            cyl(h, (-0.31, -0.09, 0.35), 0.09, 0.014, TINTA, 0.004, FRONT, n=24)
            ball(h, (-0.31, -0.088, 0.15), (0.16, 0.012, 0.11), TINTA)
    return dict(torre=g, piloto=piloto, luces=luces)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_oficina(par):
    """La oficina en corte: suelo, dos paredes, ventanas y el tejado, del que falta el faldón de delante."""
    g = group("Oficina", par, (*OFI, 0))
    box(g, (0, 0, S + 0.02), (2 * ANCHO + 0.1, 2 * FONDO + 0.1, 0.05), TEJA_2, 0.015)
    box(g, (0, 0, S + 0.045), (2 * ANCHO, 2 * FONDO, 0.05), CREMA, 0.012)
    box(g, (0, FONDO - 0.035, PISO + 0.6), (2 * ANCHO, 0.07, 1.2), PORCELANA, 0.012)
    box(g, (-ANCHO + 0.035, 0.32, PISO + 0.6), (0.07, 0.96, 1.2), PORCELANA, 0.012)
    box(g, (-ANCHO + 0.035, -0.48, PISO + 0.2), (0.07, 0.64, 0.4), PORCELANA, 0.012)
    box(g, (ANCHO - 0.035, 0.42, PISO + 0.12), (0.07, 0.76, 0.24), PORCELANA, 0.012)
    box(g, (0, FONDO - 0.078, PISO + 0.05), (2 * ANCHO - 0.14, 0.02, 0.09), TEJA_3, 0.006)
    for x in (-0.72, 0.82):  # ventanas al campo
        box(g, (x, FONDO - 0.08, PISO + 0.66), (0.46, 0.03, 0.42), TEJA_2, 0.012)
        box(g, (x, FONDO - 0.1, PISO + 0.66), (0.38, 0.02, 0.34), "#a9d8e8", 0.008)
    # Faldón de tejas, hacia la cámara; la cumbrera y un poco del de atrás.
    f = group("Tejado", g, (0, 0.66, 1.9), (deg(42), 0, 0))
    box(f, Z, (2 * ANCHO + 0.16, 0.74, 0.06), TEJA, 0.02)
    for i in range(8):
        cyl(f, (-1.19 + i * 0.34, 0, 0.032), 0.05, 0.72, TEJA_3 if i % 2 else TEJA, 0.012, FRONT, n=14)
    box(g, (0, 0.93, 2.06), (2 * ANCHO + 0.16, 0.2, 0.05), TEJA_2, 0.015, (deg(-42), 0, 0))
    cyl(g, (0, 0.88, 2.15), 0.055, 2 * ANCHO + 0.2, TEJA_2, 0.012, (0, pi / 2, 0), n=16)
    box(g, (-0.85, 0.8, 2.26), (0.2, 0.2, 0.44), PORCELANA, 0.02)
    box(g, (-0.85, 0.8, 2.5), (0.26, 0.26, 0.05), TEJA_2, 0.012)
    return g


def hacer_puesto(ofi, x, giro):
    """Mesa con pantalla y teclado. Devuelve el monitor, que tiembla, y sus tres caras: cian, coral y menta."""
    m = group("Mesa", ofi, (x, MESA_Y, PISO))
    box(m, (0, 0.02, 0.42), (0.6, 0.4, 0.045), MADERA, 0.012)
    for s in (-0.26, 0.26):
        box(m, (s, 0.02, 0.2), (0.04, 0.34, 0.4), PORCELANA, 0.01)
    box(m, (0.02, -0.11, 0.45), (0.32, 0.1, 0.02), NIEBLA, 0.006)
    t = group("Monitor", m, (0, 0.08, 0.46), (0, 0, deg(giro)))
    box(t, (0, 0.02, 0.06), (0.05, 0.03, 0.12), PORCELANA, 0.008)
    box(t, (0, 0, 0.27), (0.56, 0.05, 0.4), PORCELANA, 0.022)
    caras = {}
    for nombre, color, fuerza in (("cian", CIAN, 0.5), ("coral", coral, 0.9), ("menta", MENTA, 0.9)):
        c = group("Pantalla " + nombre, t, (0, -0.03, 0.27))
        box(c, Z, (0.5, 0.016, 0.34), lit(color, fuerza), 0.008)
        if nombre == "cian":
            for z, w in ((0.05, 0.36), (-0.05, 0.26)):
                box(c, (-0.18 + w / 2, -0.012, z), (w, 0.01, 0.032), ice, 0.003)
        elif nombre == "coral":
            for a in (45, -45):
                box(c, (0, -0.012, 0), (0.24, 0.012, 0.045), ice, 0.006, (0, deg(a), 0))
        else:
            line(c, [(-0.1, -0.014, 0.0), (-0.02, -0.014, -0.08), (0.12, -0.014, 0.09)], 0.022, ice)
        caras[nombre] = c
    return t, caras


def hacer_cpd(par):
    """Caseta celeste con los dos controladores. Sus pilotos no llevan ninguna clave: nunca se apagan."""
    g = group("CPD", par, (*CPD, 0))
    box(g, (0, 0, S + 0.035), (1.56, 0.96, 0.07), CIAN_2, 0.02)
    box(g, (0, 0.44, 1.16), (1.5, 0.06, 1.42), CELESTE, 0.015)
    for x in (-0.73, 0.73):
        box(g, (x, 0.2, 1.16), (0.05, 0.5, 1.42), CELESTE, 0.012)
    box(g, (0, 0, 1.91), (1.64, 1.06, 0.1), CELESTE, 0.035)
    box(g, (0, -0.53, 1.91), (1.5, 0.02, 0.035), lit(co, 1.0), 0.006)
    box(g, (0.32, 0.12, 2.03), (0.5, 0.44, 0.16), PORCELANA, 0.03)  # la climatización
    cyl(g, (0.32, 0.12, 2.12), 0.16, 0.03, CARA, 0.008, n=32)
    aros = []
    for i, x in enumerate((-0.36, 0.36)):
        sitio = group("Sitio", g, (x, 0.02, PISO), Z, TALLA_CPD)
        dc = controlador(sitio, f"Controlador del CPD {i + 1}")
        aro = group("Aro del CPD", dc["torre"], PILOTO)
        ring(aro, Z, 0.22, 0.03, lit(mint, 1.6), rot=FRONT)
        aros.append(aro)
    return aros


def hacer_campo(par):
    """Río, lomas, árboles y matas. Devuelve las copas, que se mecen."""
    rio = line(par, [(0.95, 2.7, 0), (0.62, 1.7, 0), (0.66, 0.6, 0), (0.42, -0.5, 0), (0.5, -1.6, 0), (0.2, -2.85, 0)],
               0.2, "#3f8fd0", soft=True)
    rio.location, rio.scale = (0, 0, S), (1, 1, 0.09)
    for x, y, talla, color in ((-0.75, 2.05, (0.95, 0.6, 0.62), CAMPO_3), (1.55, 1.95, (0.75, 0.5, 0.5), CAMPO_3),
                               (0.25, 2.35, (0.6, 0.4, 0.36), CAMPO_2)):
        ball(par, (x, y, S - 0.06), talla, color, n=32)
    copas = []
    for x, y, k in ((-1.9, 1.75, 1.0), (1.75, -1.95, 0.95), (-1.0, -2.3, 0.7)):
        a = group("Árbol", par, (x, y, S), Z, k)
        cyl(a, (0, 0, 0.16), 0.045, 0.32, MADERA, 0.01, n=14)
        c = group("Copa", a, (0, 0, 0.28))
        cyl(c, (0, 0, 0.22), 0.25, 0.44, CAMPO_2, 0.03, n=20, top=0.09)
        cyl(c, (0, 0, 0.5), 0.18, 0.4, CAMPO_3, 0.02, n=20, top=0.02)
        copas.append(c)
    for x, y in ((-1.9, -1.75), (0.9, -2.45)):
        ball(par, (x, y, S + 0.03), (0.15, 0.11, 0.1), CAMPO_3, n=16)
    return copas


def pulso(par, camino, tramo):
    ve = group("Pulso", par)
    ball(ve, Z, 0.135, lit(co, 2.2))
    graba(ve, "location", camino)
    visible(ve, tramo)


def chispa(par, sitio, tramo, giro):
    g = group("Chispa", par, sitio, (0, 0, deg(giro)))
    for i in range(6):
        a = i * pi / 3 + 0.3
        box(g, (0.25 * cos(a), 0, 0.25 * sin(a)), (0.2, 0.03, 0.045), lit(coral, 1.5), 0.012, (0, -a, 0))
    visible(g, tramo)


# Montaje ---------------------------------------------------------------------------------------------


def anima_lineas(escena, giro):
    """El cable y el tubo, que se parten en `corta` y siguen partidos en las otras tres acciones."""
    for i, x in enumerate(POSTES):
        p = group("Poste", escena, (x, LINEA_Y, S))
        cyl(p, (0, 0, 0.9), 0.055, 1.8, MADERA, 0.014, n=18, top=0.045)
        box(p, (0, 0, 1.62), (0.36, 0.06, 0.06), MADERA, 0.012)
        cyl(p, (0, 0, 1.76), 0.05, 0.09, PORCELANA, 0.012, n=18)
        s = -1 if i else 1
        tiembla = temblor((15, 21, 5 * s))
        graba(p, "rotation_euler", lambda f, t=tiembla: (0, deg(t(f)), 0))
        a, b = LLEGADA if i else ACOMETIDA
        line(escena, [a, suma(mezcla(a, b, 0.5), (0, 0, -0.07)), b], 0.05, AZUL_CABLE, soft=True)
        # Medio cable, con su hilo de luz mientras está entero; partido, asoman los hilos y un aro coral.
        c = group("Medio cable", escena, (x, LINEA_Y, LINEA_Z))
        w = s * MEDIO_CABLE
        line(c, [(0, 0, 0), (w * 0.5, 0, -0.06), (w, 0, -0.08)], 0.06, AZUL_CABLE, soft=True)
        graba(c, "rotation_euler", lambda f, s=s: (0, deg(s * latigo(f)), 0))
        vivo = group("Hilo de luz", c)
        line(vivo, [(0, -0.04, 0.05), (w * 0.5, -0.04, -0.01), (w, -0.04, -0.03)], 0.024, lit(co, 1.3), soft=True)
        visible(vivo, (1, 14))
        roto = group("Cable partido", c, (w, 0, -0.08))
        for dz in (-0.05, 0.05):
            line(roto, [(0, 0, 0), (s * 0.07, 0, dz * 0.5), (s * 0.13, 0, dz * 1.4)], 0.014, brass())
        ring(roto, Z, 0.07, 0.026, lit(coral, 1.3), rot=(0, pi / 2, 0))
        visible(roto, (15, FIN))
        # Medio tubo, con bridas; la boca rota lleva también su aro coral.
        x0, x1 = TUBO[i], ROTO[i]
        t = group("Medio tubo", escena, (x0, TUBO_Y, TUBO_Z))
        cyl(t, ((x1 - x0) / 2, 0, 0), 0.095, abs(x1 - x0), NIEBLA, 0.012, (0, pi / 2, 0), n=28)
        for q in (0.05, 0.55):
            cyl(t, ((x1 - x0) * q, 0, 0), 0.125, 0.06, brass(), 0.014, (0, pi / 2, 0), n=28)
        graba(t, "rotation_euler", lambda f, s=s: (0, deg(-s * levanta(f)), 0))
        boca = group("Tubo partido", t, (x1 - x0, 0, 0))
        ring(boca, Z, 0.095, 0.024, lit(coral, 1.3), rot=(0, pi / 2, 0))
        cyl(boca, Z, 0.08, 0.012, ink, 0.003, (0, pi / 2, 0), n=24)
        visible(boca, (25, FIN))
        box(escena, (x0, TUBO_Y, S + 0.02), (0.14, 0.26, 0.05), CARA, 0.012)
    line(escena, [POR_TUBO[0], (1.45, -0.34, TUBO_Z), (TUBO[1], TUBO_Y, TUBO_Z)], 0.09, NIEBLA, soft=True)
    trozo = group("Trozo de tubo", escena)
    cyl(trozo, Z, 0.095, ROTO[1] - ROTO[0], NIEBLA, 0.012, (0, pi / 2, 0), n=28)
    cyl(trozo, Z, 0.125, 0.06, brass(), 0.014, (0, pi / 2, 0), n=28)
    graba(trozo, "location", camino_trozo)
    rueda = pista((25, (0, 0, 0)), (27, (0, 160, 20)), (29, (0, 360, 34)), (31, (0, 360, 38)))
    graba(trozo, "rotation_euler", lambda f: tuple(deg(v) for v in rueda(f)))
    pulso(escena, recorre(POR_CABLE, 1, 6), (1, 6))
    pulso(escena, recorre(POR_TUBO, 6, 11), (6, 11))
    pulso(escena, recorre(POR_CABLE, 12, 15, 0.52), (13, 15))
    pulso(escena, recorre(POR_TUBO, 22, 25, 0.5), (23, 25))
    chispa(escena, suma(MEDIO, (0, -0.12, 0.02)), (15, 18, 1), giro)
    chispa(escena, (0.5, TUBO_Y - 0.2, TUBO_Z + 0.12), (25, 28, 1), giro)
    # Un pájaro en el segundo poste: huye con el latigazo a la caseta y allí se queda.
    ave = group("Pájaro", escena)
    ball(ave, (0, 0, 0.07), (0.09, 0.055, 0.065), MARFIL, n=16)
    ball(ave, (-0.07, 0, 0.13), 0.045, MARFIL, n=16)
    cyl(ave, (-0.125, 0, 0.125), 0.018, 0.05, brass(), 0.003, (0, deg(-90), 0), n=8, top=0.003)
    box(ave, (0.11, 0, 0.09), (0.11, 0.04, 0.02), MARFIL, 0.006, (0, deg(-20), 0))
    rama, alero = (POSTES[1], LINEA_Y, LINEA_Z + 0.09), (CPD[0] - 0.4, CPD[1] - 0.2, 1.96)
    vuela = curva(valores_lanza(15, 21, rama, alero, 0.55))
    picotea = temblor((6, 11, 24))
    graba(ave, "location", vuela)
    graba(ave, "rotation_euler", lambda f: (0, deg(picotea(f)), deg(pista((15, 0), (17, 150), (20, 150), (22, 20))(f))))


def anima_sobre(escena, giro):
    ve = group("Sobre", escena)
    s = group("Papel", ve)
    box(s, Z, (0.5, 0.05, 0.33), ice, 0.016)
    line(s, [(-0.23, -0.03, 0.145), (0, -0.034, -0.02), (0.23, -0.03, 0.145)], 0.015, CELESTE)
    box(s, (0, -0.05, -0.04), (0.17, 0.05, 0.13), brass(), 0.02)
    ring(s, (0, -0.05, 0.025), 0.05, 0.016, brass(rims), a0=0, a1=pi, rot=FRONT)
    graba(s, "location", camino_sobre)
    ladea = pista((35, 0), (38, -12), (41, 16), (45, 0), (47, 0), (50, 26), (53, -14), (56, 0))
    asienta = temblor((61, 65, 10))
    reclina = pista((57, 0), (61, -14))
    graba(s, "rotation_euler", lambda f: (deg(reclina(f)), deg(ladea(f) + asienta(f)), deg(giro)))
    visible(ve, tuple(ACCIONES["intenta"]))


def anima_instala(escena, ofi):
    """La grúa, el controlador nuevo y los dos cables que van a los puestos."""
    ve = group("Grúa", escena, (*GRUA, 0))
    acero = brass("#e8b04a")
    box(ve, (0, 0, S + 0.05), (0.5, 0.5, 0.1), CARA, 0.02)
    for x in (-0.1, 0.1):
        box(ve, (x, 0, (S + PLUMA_Z) / 2), (0.045, 0.14, PLUMA_Z - S), acero, 0.01)
    for i in range(5):  # la parte que asoma sobre el tejado
        box(ve, (0, -0.05, 1.75 + i * 0.3), (0.25, 0.02, 0.035), acero, 0.006, (0, deg(48 if i % 2 else -48), 0))
    p = group("Pluma", ve, (0, 0, PLUMA_Z))
    box(p, (ALCANCE / 2, 0, 0), (ALCANCE + 0.12, 0.1, 0.07), acero, 0.014)
    box(p, (ALCANCE / 2 - 0.1, 0, 0.16), (ALCANCE - 0.3, 0.03, 0.03), acero, 0.008)
    for i in range(5):
        box(p, (0.18 + i * 0.31, 0, 0.08), (0.24, 0.02, 0.025), acero, 0.006, (0, deg(35 if i % 2 else -35), 0))
    box(p, (-0.38, 0, 0), (0.7, 0.1, 0.07), acero, 0.014)
    box(p, (-0.6, 0, -0.08), (0.26, 0.24, 0.22), CARA, 0.03)
    box(p, (0.05, -0.12, -0.1), (0.2, 0.18, 0.2), PORCELANA, 0.03)
    graba(p, "rotation_euler", lambda f: (0, 0, deg(pluma(f))))
    hilo = group("Cable de la grúa", p, (ALCANCE, 0, 0))
    cyl(hilo, (0, 0, -0.5), 0.017, 1.0, ink, 0.002, n=10)
    graba(hilo, "scale", lambda f: (1, 1, PLUMA_Z - alto_gancho(f)))
    g = group("Gancho", p)
    box(g, (0, 0, 0.0), (0.12, 0.09, 0.09), TEJA_3, 0.02)
    ring(g, (0, 0, -0.08), 0.04, 0.016, brass(rims), a0=deg(-200), a1=deg(60), rot=FRONT)
    graba(g, "location", lambda f: (ALCANCE, 0, alto_gancho(f) - PLUMA_Z))
    visible(ve, tuple(ACCIONES["instala"]))

    nuevo = group("Controlador nuevo", escena)
    mece = group("Balanceo", nuevo, (0, 0, ALTO_DC))  # cuelga del gancho
    cuerpo = group("Talla", mece, (0, 0, -ALTO_DC), Z, TALLA)
    dc = controlador(cuerpo, "Controlador de la oficina")
    for x in (-0.4, 0.4):
        cyl(cuerpo, (x / 2, 0, 2.86), 0.03, 0.5, brass(rims), 0.006, (0, deg(-52 if x > 0 else 52), 0), n=12)
    graba(nuevo, "location", carga)
    cuelga = pista((69, 0), (72, 9), (76, -10), (78, 7), (80, 0))
    graba(mece, "rotation_euler", lambda f: (0, deg(cuelga(f)), 0))
    _, forma = valores_cae(81, 91, (0, 0, 1), (0, 0, 0), 0.1)  # se aplasta al posarse (87) y se recompone
    graba(cuerpo, "scale", lambda f: tuple(TALLA * v for v in dict(forma).get(f, (1, 1, 1))))
    visible(nuevo, tuple(ACCIONES["instala"]))
    visible(dc["piloto"], (88, 104, 1))
    visible(dc["luces"], (88, 104))
    aro = group("Aro del nuevo", dc["torre"], PILOTO)
    ring(aro, Z, 0.22, 0.03, lit(mint, 1.6), rot=FRONT)
    visible(aro, (88, 104, 1))
    # Polvo al posarse.
    for x in (-0.4, 0.4):
        polvo = group("Polvo", ofi, (NUEVO[0] + x, NUEVO[1] - 0.24, PISO + 0.05))
        ball(polvo, Z, (0.1, 0.07, 0.06), CREMA, n=14)
        visible(polvo, (87, 90, 1))
    # Los dos cables, en cuatro tramos cada uno.
    for x in MESAS:
        s = 1 if x > NUEVO[0] else -1
        a = (NUEVO[0] + s * 0.29, NUEVO[1], PISO + 0.98)
        b = (x - s * 0.06, MESA_Y + 0.12, PISO + 0.94)
        por = [suma(mezcla(a, b, i / 4), (0, 0, 0.2 * sin(pi * i / 4))) for i in range(5)]
        for i, f in enumerate(cadena(4, 93, 1)):
            visible(line(ofi, [por[i], por[i + 1]], 0.032, lit(co, 1.2), "Cable nuevo"), (f, 104))


VALLA_Y = OFI[1] - FONDO - 0.2


def anima_cerca(escena, ofi):
    """La valla de estacas, sus travesaños, el banderín y el hueco del controlador."""
    x0, x1 = OFI[0] - ANCHO - 0.09, OFI[0] + ANCHO + 0.12
    izquierda = [(x0, 0.76 - i * 0.26) for i in range(6)]
    delante = [(x0 + 0.05 + i * (x1 - x0 - 0.05) / 11, VALLA_Y) for i in range(12)]
    derecha = [(x1, y) for y in (-0.72, -0.28, -0.04, 0.2, 0.44, 0.68, 0.92)]
    alto = 0.4
    estacas = [(p, 105 + i * 7 // 17) for i, p in enumerate(izquierda + delante[:-1])]
    estacas += [(p, 117 + i // 2) for i, p in enumerate(delante[-1:] + derecha)]
    crece = (0.35, 0.8, 1.16, 1.06, 0.97)
    for (x, y), f0 in estacas:
        e = cyl(escena, (x, y, S + alto / 2), 0.062, alto, ESTACA, 0.008, name="Estaca", n=8, top=0.03)

        def k(f, f0=f0):
            return HIDE if f < f0 else crece[f - f0] if f - f0 < len(crece) else 1
        graba(e, "scale", lambda f, k=k: (HIDE,) * 3 if k(f) == HIDE else (1, 1, k(f)))
        graba(e, "location", lambda f, k=k, x=x, y=y: (x, y, S + alto / 2 * (1 if k(f) == HIDE else k(f))))
    # Travesaños: izquierda y delante cierran la primera etapa; derecha, la segunda.
    xm, ym = (x0 + x1) / 2, 0.11
    for sitio, dims, tramo in (((x0, ym, S + 0.25), (0.03, 1.4, 0.05), (113, FIN)),
                               ((xm, VALLA_Y, S + 0.25), (x1 - x0, 0.03, 0.05), (113, FIN)),
                               ((x1, 0.14, S + 0.25), (0.03, 1.9, 0.05), (121, FIN))):
        t = group("Travesaño", escena, sitio)
        box(t, Z, dims, TEJA_3, 0.01)
        visible(t, tramo)
    b = group("Banderín", escena, (x0, VALLA_Y, S))
    ve = group("Asta", b)
    cyl(ve, (0, 0, 0.5), 0.026, 1.0, MADERA, 0.006, n=12)
    cyl(ve, (0.1, 0, 0.82), 0.18, 0.03, CELESTE, 0.005, FRONT, n=3)
    visible(ve, (122, FIN, 1))
    ondea = temblor((127, 133, 16))
    graba(b, "rotation_euler", lambda f: (0, 0, deg(ondea(f))))

    # El hueco: la silueta de trazos de un controlador que no está.
    h = group("Hueco", ofi, (NUEVO[0], NUEVO[1], PISO))
    w, d, alt = TW * TALLA, TD * TALLA, TH * TALLA
    trazos = []
    for y, z, n in ((-d / 2, 0.02, 3), (-d / 2, alt, 3), (d / 2, 0.02, 2)):
        trazos += [((-w / 2 + (i + 0.5) * w / n, y, z), (w / n * 0.62, 0.035, 0.035)) for i in range(n)]
    for s in (-1, 1):
        trazos += [((s * w / 2, -d / 2, (i + 0.5) * alt / 4), (0.035, 0.035, alt / 4 * 0.62)) for i in range(4)]
        trazos.append(((s * w / 2, 0, 0.02), (0.035, d * 0.5, 0.035)))
    for i, (sitio, dims) in enumerate(trazos):
        t = box(h, sitio, dims, lit(coral, 1.2), 0.01, name="Trazo")
        visible(t, (127 + i * 4 // len(trazos), FIN))


def anima_puestos(ofi, giro):
    """Pantallas: cian hasta el corte, coral sin controlador al que llegar y menta solo con el de la oficina."""
    for i, x in enumerate(MESAS):
        monitor, caras = hacer_puesto(ofi, x, giro * 0.8)
        cae_en = 25 + 2 * i
        vuelve = 96 + i
        visible(caras["cian"], (1, cae_en - 1))
        visible(caras["coral"], (cae_en, 34, 1), (35, vuelve - 1), (105, FIN))
        visible(caras["menta"], (vuelve, 104, 1))
        t = temblor((cae_en, cae_en + 4, 7), (61, 65, 4), (vuelve, vuelve + 4, 6), (129 + i, 133 + i, 7))
        graba(monitor, "rotation_euler", lambda f, t=t: (0, deg(t(f)), deg(giro * 0.8)))


def anima_gente(escena):
    """La administrativa, a la izquierda de su puesto, y el compañero del móvil, a la derecha del suyo."""
    a, b = (-0.3, -0.12, 0.47), (0.3, -0.12, 0.47)
    teclea = en_oficina((MESAS[0] - 0.17, MESA_Y - 0.1, PISO + 0.5))

    def teclas(f):
        return suma(teclea, (0, 0, 0.05 * abs(sin(f * 1.3)))) if f < 10 or 12 < f < 21 else teclea
    admin = Actor(
        en_oficina((-1.01, -0.36)),
        pista((1, 62), (13, 62), (17, 70), (22, 62), (28, 40), (34, 40), (35, 62), (41, 88), (57, 88), (63, 50),
              (68, 50), (69, 60), (76, 96), (92, 96), (98, 40), (104, 40), (105, 40), (111, 10), (116, 10),
              (117, 10), (123, 60), (127, 60), (131, 84), (138, 84)),
        pista((1, (12, 0, 0)), (6, (6, 0, 0)), (11, (12, 0, 0)), (12, (12, 0, 0)), (17, (-8, 0, 10)),
              (22, (-8, 0, 10)), (27, (12, 0, 0)), (31, (-4, 8, 0)), (34, (-4, 8, 0)), (35, (6, 0, 0)),
              (40, (-14, 0, 0)), (57, (-14, 0, 0)), (62, (14, 0, 0)), (68, (14, 0, 0)), (69, (-10, 0, 0)),
              (75, (-22, 0, 0)), (81, (-22, 0, 0)), (87, (4, 0, 0)), (93, (4, 0, 0)), (98, (-6, 0, 0)),
              (104, (-6, 0, 0)), (105, (0, 0, 0)), (110, (14, 0, -20)), (116, (14, 0, -20)), (117, (14, 0, -20)),
              (123, (0, 0, 0)), (127, (0, 0, 0)), (131, (6, 10, 0)), (138, (6, 10, 0))),
        {-1: ((1, "e", teclas), (24, "e", teclas), (30, "c", (-0.2, -0.16, 1.3)), (34, "c", (-0.2, -0.16, 1.3)),
              (35, "e", teclas), (41, "c", (-0.3, -0.36, 1.05)), (45, "c", a), (68, "c", a), (69, "c", a),
              (95, "c", a), (98, "c", (-0.32, -0.12, 1.36)), (101, "c", (-0.32, -0.14, 1.28)),
              (104, "c", (-0.32, -0.14, 1.28)), (105, "c", a), (127, "c", a), (131, "c", (-0.2, -0.46, 0.94)),
              (138, "c", (-0.2, -0.46, 0.94))),
         1: ((1, "c", (0.2, -0.4, 0.62)), (24, "c", (0.2, -0.4, 0.62)), (30, "c", (0.2, -0.16, 1.3)),
             (34, "c", (0.2, -0.16, 1.3)), (35, "c", b), (95, "c", b), (98, "c", (0.32, -0.12, 1.36)),
             (101, "c", (0.32, -0.14, 1.28)), (104, "c", (0.32, -0.14, 1.28)), (105, "c", b), (138, "c", b))},
        PISO, 0.78, pista((95, 0.0), (98, 0.1), (101, 0.0)))
    movil, oreja = (-0.16, -0.36, 0.86), (-0.25, -0.12, 1.12)
    companero = Actor(
        en_oficina((1.13, -0.34)),
        pista((1, -30), (12, -30), (17, 88), (30, 88), (31, 88), (34, 88), (35, 20), (39, 70), (57, 70), (61, 12),
              (68, 12), (69, 40), (75, -20), (81, -20), (87, -60), (93, -60), (98, -10), (104, -10), (105, 12),
              (109, 50), (116, 50), (117, 50), (121, 80), (127, 80), (131, 12), (138, 12)),
        pista((1, (14, 0, 0)), (7, (8, 0, 10)), (11, (14, 0, 0)), (12, (14, 0, 0)), (16, (-16, 0, 0)),
              (22, (-10, 0, 0)), (26, (14, 0, 0)), (31, (4, 0, 0)), (34, (4, 0, 0)), (35, (12, 0, 0)),
              (39, (-20, 0, 0)), (46, (-20, 0, 0)), (50, (-24, 0, 0)), (56, (-20, 0, 0)), (57, (-20, 0, 0)),
              (59, (6, 0, 24)), (61, (0, 0, -24)), (63, (0, 0, 14)), (64, (0, 12, 0)), (68, (0, 12, 0)),
              (69, (0, 0, 0)), (75, (-26, 0, 0)), (81, (-26, 0, 0)), (87, (4, 0, 0)), (93, (4, 0, 0)),
              (98, (-8, 0, 0)), (104, (-8, 0, 0)), (105, (10, 0, 0)), (110, (12, 0, 0)), (127, (12, 0, 0)),
              (129, (0, 0, 20)), (131, (0, 0, -20)), (134, (0, 12, 0)), (138, (0, 12, 0))),
        {-1: ((1, "c", movil), (12, "c", movil), (16, "c", a), (34, "c", a), (35, "c", movil), (39, "c", oreja),
              (57, "c", oreja), (61, "c", (-0.5, -0.24, 0.96)), (64, "c", (-0.5, -0.24, 0.9)),
              (68, "c", (-0.5, -0.24, 0.9)), (69, "c", a), (95, "c", a), (99, "c", (-0.34, -0.16, 1.32)),
              (101, "c", (-0.34, -0.18, 1.26)), (104, "c", (-0.34, -0.18, 1.26)), (105, "c", movil),
              (127, "c", movil), (131, "c", (-0.5, -0.24, 0.96)), (134, "c", (-0.5, -0.24, 0.9)),
              (138, "c", (-0.5, -0.24, 0.9))),
         1: ((1, "c", b), (57, "c", b), (61, "c", (0.5, -0.24, 0.96)), (64, "c", (0.5, -0.24, 0.9)),
             (68, "c", (0.5, -0.24, 0.9)), (69, "c", b), (71, "c", b), (76, "c", (0.16, -0.36, 1.12)),
             (81, "c", (0.16, -0.36, 1.12)), (87, "c", b), (104, "c", b), (105, "c", b), (127, "c", b),
             (131, "c", (0.5, -0.24, 0.96)), (134, "c", (0.5, -0.24, 0.9)), (138, "c", (0.5, -0.24, 0.9)))},
        PISO, 0.78, pista((14, 0.0), (16, 0.07), (18, 0.0), (95, 0.0), (98, 0.09), (101, 0.0)))

    ella = figura(escena, "Administrativa", "#36a88a", "#36a88a", CARA, "#e0a67c", "#c9ced6")
    box(ella[1], (0, -0.2, 0.72), (0.12, 0.05, 0.34), ice, 0.015)
    ball(ella[3], (0, 0.1, 0.42), 0.1, "#c9ced6", n=20)  # el moño
    ring(ella[3], (0, 0.09, 0.355), 0.075, 0.016, MENTA)
    el = figura(escena, "Compañero", AZUL_JERSEY, AZUL_JERSEY, "#5a4636", "#be7556", "#2b2430")
    cyl(el[1], (0, 0, 0.9), 0.12, 0.05, ice, 0.012, n=24)
    m = group("Móvil", el[2][-1], (0.02, -0.07, -BRAZO - 0.05), (deg(20), 0, 0))
    box(m, Z, (0.11, 0.03, 0.19), ink, 0.012)
    box(m, (0, -0.018, 0), (0.09, 0.008, 0.15), lit(co, 1.0), 0.004)
    for quien, partes in ((admin, ella), (companero, el)):
        partes[1].scale = (quien.escala,) * 3
        quien.anima(partes)


def build(parent, cfg):
    base(parent, 3.1, CAMPO_2, accent=CAMPO_3)
    cyl(parent, (0, 0, 0.36), 3.03, 0.04, CAMPO, 0.012, n=112)  # el campo, tapa en z = 0.38
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    copas = hacer_campo(escena)
    ofi = hacer_oficina(escena)
    aros = hacer_cpd(escena)
    # Los del CPD siguen sanos: un aro menta lo recuerda cuando todo lo demás ha caído.
    for aro in aros:
        visible(aro, (27, 34, 1), (35, FIN))
    anima_lineas(escena, giro)
    anima_puestos(ofi, giro)
    anima_sobre(escena, giro)
    anima_instala(escena, ofi)
    anima_cerca(escena, ofi)
    anima_gente(escena)
    # Los árboles se mecen con el latigazo, el tubo, la grúa y el golpe del controlador.
    for i, copa in enumerate(copas):
        t = temblor((3 + i, 8 + i, 4), (15, 21, 7), (26, 31, 5), (38, 44, 4), (47, 55, 4), (72, 79, 5), (87, 92, 6),
                    (106 + i, 115, 4), (118, 125, 4))
        graba(copa, "rotation_euler", lambda f, t=t: (0, deg(t(f)), 0))
    return dict(ACCIONES)
