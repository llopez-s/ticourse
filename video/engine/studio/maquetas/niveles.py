"""El medidor del ENS en porcelana: cinco columnas C, I, T, A, D, un atril para las fichas y la torre de categoría.

Cada columna es un zócalo con su letra y un carril donde caen hasta tres bloques: BAJO (cian) abajo, MEDIO
(ámbar) y ALTO (coral) arriba. El zócalo tiene tres caras: apagado (placa oscura), encendido (placa y luz
blancas) y «hueco» de sin nivel (placa gris con una raya). Delante, un atril inclinado recibe las fichas, una por
fila, con una celda por columna en la misma x que su columna. A la derecha, la torre: BÁSICA, MEDIA y ALTA,
apagadas en reposo, cada una con una repisa que sale al encenderse; el testigo sube por su poste y el sello,
que espera en la azotea, cae sobre la repisa del piso que toca.

Solo se animan transformaciones (posición, giro, escala y visibilidad por escala), y cada movimiento empieza
con su valor anterior en el primer fotograma de la etapa, de modo que las esperas son poses idénticas.
"""

from math import cos, sin, tau, radians as deg
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, lit, move, ring, rims, shade, spin, text3, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA, alterna

CAMERA = (7.2, 0.65, 10, 24)
# Puntos de la pose de reposo (fotograma 1), en coordenadas del mundo con la maqueta en el origen.
# C…D: la letra de cada zócalo. fichas: el centro del atril. basica, media, alta: la boca de cada piso.
# torre: la azotea. sello: el sello aparcado en la azotea. alta es también el nombre de la acción.
ANCHORS = {
    "C": (-1.9, 0.285, 0.47),
    "I": (-1.25, 0.285, 0.47),
    "T": (-0.6, 0.285, 0.47),
    "A": (0.05, 0.285, 0.47),
    "D": (0.7, 0.285, 0.47),
    "fichas": (-0.6, -1.5843, 0.7116),
    "basica": (2.1, 0.13, 0.675),
    "media": (2.1, 0.13, 1.115),
    "alta": (2.1, 0.13, 1.555),
    "torre": (2.1, 0.55, 1.89),
    "sello": (2.38, 0.35, 1.985),
    "foco": (0.1, -0.3, 0.95),
}
ACCIONES = dict(
    encender=[1, 36], escalon=[37, 61], vaciar=[62, 77], nomina=[78, 200], categoria=[201, 219], alta=[220, 263], web=[264, 298], perfil=[299, 322]
)


def anclas(cfg):
    """Las anclas literales, escaladas como la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# ---------------------------------------------------------------- disposición

Z0 = 0.355  # cara de la peana
LETRAS = ("C", "I", "T", "A", "D")
COL_X = (-1.9, -1.25, -0.6, 0.05, 0.7)
COL_Y = 0.55
ZOCALO = 0.26  # alto del zócalo
LETRA_Y, LETRA_Z = -0.265, 0.115  # letra en la cara del zócalo (local)
CARRIL = 1.285  # alto del carril sobre la peana (local)
BLOQUE = 0.3
HUECOS = tuple(Z0 + ZOCALO + 0.025 + BLOQUE / 2 + 0.32 * k for k in range(3))  # centros BAJO, MEDIO, ALTO
ARRIBA = 2.05  # de donde caen los bloques
NIVEL = (co, amber, coral)  # BAJO, MEDIO, ALTO
APAGADO = ("#245a66", "#6a5232", "#6a3038")  # el mismo color, sin luz

# Atril: origen en su borde delantero, inclinado 30° hacia la cámara. Filas de fondo (ficha 1) a frente (ficha 4).
ATRIL = (-0.6, -1.95, Z0 + 0.03)
INCLINA = deg(30)
FILAS = (0.84, 0.6, 0.36, 0.12)

# Torre de categoría.
TX, TY = 2.1, 0.55
TZ0 = Z0 + 0.1
PISO = 0.44
PISOS = ("BASICA", "MEDIA", "ALTA")
POSTE = (1.47, 0.13)
TESTIGO_Z = 0.47
SELLO_X, SELLO_Y, SELLO_R = TX + 0.28, TY - 0.47, 0.15
AZOTEA = (SELLO_X, TY - 0.2, 1.985)
PAQUETE_SALE = (3.05, -0.9, 2.55)  # aparece pequeño en lo alto a la derecha

FICHAS = (
    ("datos de nómina", (2, 2, 1, 1, 0)),
    ("tablas salariales", (0, 1, 0, 0, 0)),
    ("cálculo y pago mensual", (0, 0, 1, 2, 1)),
    ("consulta de recibos", (0, 0, 1, 1, 1)),
)
NUEVA = ("información nueva", (3, 0, 0, 0, 0))


def centro_piso(i):
    return TZ0 + PISO * i + PISO / 2


def sello_en(i):
    """Centro del sello de pie sobre la repisa del piso i."""
    return (SELLO_X, SELLO_Y, TZ0 + PISO * i + 0.05 + SELLO_R)


def en_atril(p):
    """Punto local del atril en coordenadas del mundo."""
    x, y, z = p
    c, s = cos(INCLINA), sin(INCLINA)
    return (ATRIL[0] + x, round(ATRIL[1] + y * c - z * s, 4), round(ATRIL[2] + y * s + z * c, 4))


# ---------------------------------------------------------------- calendario

# Cada etapa termina asentada y con al menos un fotograma de espera, para que una marca (actionCue) nunca congele
# un movimiento a medias. Una caída dura 6 fotogramas (rebote en +4/+5, asiento en +6).
# encender: cada zócalo se enciende en su fotograma (C, I, T, A, D): 4 de movimiento y 3 de espera.
ENCIENDE = (3, 10, 17, 24, 31)
# escalon: BAJO, MEDIO y ALTO caen en C, uno a uno, y se quedan apilados.
ESCALON = (38, 46, 54)
# vaciar: los tres bajan y se hunden en el zócalo; C se queda en «hueco».
HUNDE = 63
HUECO_C = 71  # tras el último fotograma de los bloques hundidos
# nomina: entran las cuatro fichas; la banda recorre las columnas y cada una sube a su mayor; las fichas se
# retiran; el testigo sube a MEDIA y la enciende; cae el sello.
ENTRA = (79, 87, 95, 103)
COLUMNA = (111, 128, 145, 160, 177)
APARTA = 192
TESTIGO_MEDIA = 201
SELLO_MEDIA = 211
# alta: cae la ficha nueva, C sube a ALTO, el testigo pasa a ALTA y el sello salta allí.
NUEVA_CAE = 221
BANDA_ALTA = 229
TESTIGO_ALTA = 244
SELLO_ALTA = 254
# web (corte al empezar): T se apaga, C a «hueco», I, A y D a BAJO, el testigo enciende BÁSICA.
WEB = 264
APAGA_T = 266
HUECO_WEB = 274
BAJO_WEB = 281
TESTIGO_BASICA = 289
# perfil (corte al empezar): el paquete de fichas vuela y encaja en MEDIA, que se enciende.
PERFIL = 299
PAQUETE = 301
DELANTE = (0, -0.35, 0.3)  # donde aparece (y adonde vuelve) una ficha, delante del atril


# ---------------------------------------------------------------- pistas

class Pista:
    """Claves de un canal de un objeto. Cada tramo fija antes el valor anterior en su primer fotograma menos
    uno, así ninguna interpolación deriva durante una espera."""

    def __init__(self, ob, canal, inicial):
        self.ob, self.canal, self.claves = ob, canal, [(1, inicial)]

    def ahora(self):
        return self.claves[-1][1]

    def __call__(self, f0, *pasos):
        primero = f0 + pasos[0][0]
        ultimo, valor = self.claves[-1]
        assert primero >= ultimo, (self.canal, primero, ultimo)
        if primero == ultimo:
            self.claves.pop()
        elif primero - 1 > ultimo:
            self.claves.append((primero - 1, valor))
        for d, v in pasos:
            assert not self.claves or f0 + d > self.claves[-1][0]
            self.claves.append((f0 + d, v))
        return self

    def aplica(self):
        dict(loc=move, rot=spin, esc=zoom)[self.canal](self.ob, *self.claves)


class Vista:
    """Visibilidad por escala (piezas.alterna) en un grupo que no se anima de otro modo."""

    def __init__(self, ob, inicial):
        self.ob, self.puntos = ob, [(1, inicial)]

    def __call__(self, f, on):
        assert f >= self.puntos[-1][0]
        if f == self.puntos[-1][0]:
            self.puntos.pop()
        if not self.puntos or self.puntos[-1][1] != on:
            self.puntos.append((f, on))
        return self

    @property
    def on(self):
        return self.puntos[-1][1]

    def aplica(self):
        alterna(self.ob, *self.puntos)


PISTAS = []


def pista(ob, canal, inicial):
    p = Pista(ob, canal, inicial)
    PISTAS.append(p)
    return p


def vista(ob, inicial):
    v = Vista(ob, inicial)
    PISTAS.append(v)
    return v


def animable(nombre, parent, pos, rot=Z, visible=True):
    """Grupo de visibilidad y, dentro, el grupo que se mueve. Devuelve (vista, interior)."""
    fuera = group(nombre, parent, pos, rot)
    dentro = group(nombre + " · movimiento", fuera)
    return vista(fuera, visible), dentro


# ---------------------------------------------------------------- piezas

def cuerpo_columna(g, letra, fantasma=False):
    """Zócalo con letra, placa apagada, carril con fondo oscuro y marcas de nivel."""
    zocalo, cara, letra_c, fondo, poste = (
        ("#2a4660", ink, "#4d6780", ink, shade) if fantasma else (PORCELANA, CARA, ice, CARA, rims)
    )
    alto = CARRIL * (0.6 if fantasma else 1)
    box(g, (0, 0, ZOCALO / 2), (0.56, 0.5, ZOCALO), zocalo, 0.04)
    box(g, (0, -0.252, LETRA_Z), (0.46, 0.02, 0.17), cara, 0.01)
    text3(g, (0, LETRA_Y, LETRA_Z), letra, 0.2, letra_c, FRONT, 0.012)
    box(g, (0, 0, ZOCALO + 0.01), (0.48, 0.42, 0.02), CARA, 0.008)
    box(g, (0, 0.23, (ZOCALO + alto) / 2), (0.5, 0.04, alto - ZOCALO), fondo, 0.012)
    box(g, (0, 0.23, alto + 0.02), (0.56, 0.08, 0.04), zocalo, 0.015)
    for s in (-1, 1):
        box(g, (s * 0.27, -0.23, (ZOCALO + alto) / 2), (0.035, 0.035, alto - ZOCALO), poste, 0.01)
        ball(g, (s * 0.27, -0.23, alto + 0.02), 0.03, poste)
    box(g, (0, -0.23, alto), (0.575, 0.03, 0.03), poste, 0.01)
    if not fantasma:
        # Marcas tenues de los tres huecos, para leer abajo-BAJO, arriba-ALTO aunque estén vacíos.
        for k, z in enumerate(HUECOS):
            box(g, (0, 0.205, z - Z0), (0.42, 0.012, 0.04), APAGADO[k], 0.004)


class Columna:
    """Una columna: su cuerpo, los tres estados del zócalo, el destello y sus tres bloques."""

    def __init__(self, parent, i):
        self.i, self.x, self.letra = i, COL_X[i], LETRAS[i]
        self.vista, self.cuerpo = animable("Columna " + self.letra, parent, (self.x, COL_Y, Z0))
        self.escala = pista(self.cuerpo, "esc", 1.0)
        cuerpo_columna(self.cuerpo, self.letra)
        # Encendido: placa blanca que se abre desde el centro y luz en el canto del zócalo.
        self.on, placa = animable("Encendido", self.cuerpo, (0, 0, ZOCALO + 0.022), visible=False)
        box(placa, Z, (0.44, 0.38, 0.024), lit(ice, 1.1), 0.008)
        self.on_esc = pista(placa, "esc", 1.0)
        luz = group("Luz del zócalo", self.cuerpo, (0, -0.258, ZOCALO - 0.03))
        box(luz, Z, (0.4, 0.016, 0.03), lit(ice, 1.8), 0.006)
        self.led = vista(luz, False)
        # Hueco: placa gris rehundida con una raya, y el canto en gris.
        self.hueco, placa = animable("Hueco", self.cuerpo, (0, 0, ZOCALO + 0.024), visible=False)
        box(placa, Z, (0.38, 0.32, 0.028), NIEBLA, 0.008)
        box(placa, (0, 0, 0.018), (0.2, 0.05, 0.012), CARA, 0.004)
        self.hueco_esc = pista(placa, "esc", 1.0)
        gris = group("Canto gris", self.cuerpo, (0, -0.258, ZOCALO - 0.03))
        box(gris, Z, (0.4, 0.016, 0.03), NIEBLA, 0.006)
        self.led_hueco = vista(gris, False)
        # Destello al encenderse: un aro que se abre y desaparece.
        self.destello, aro = animable("Destello", self.cuerpo, (0, 0, ZOCALO + 0.04), visible=False)
        ring(aro, Z, 0.3, 0.018, lit(ice, 2.0))
        self.destello_esc = pista(aro, "esc", 0.5)
        self.bloques = [Bloque(parent, self.x, k) for k in range(3)]
        self.estado = "apagado"

    # Estados del zócalo ------------------------------------------------

    def enciende(self, f, corte=False):
        if corte:
            self.on(f, True), self.led(f, True), self.led_hueco(f, False), self.hueco(f, False)
            self.on_esc(f, (0, 1.0))
        else:
            self.on(f, True), self.led(f, True)
            self.on_esc(f, (0, 0.05), (2, 1.18), (4, 1.0))
            if self.estado == "hueco":
                self.hueco_esc(f, (0, 1.0), (2, 0.05))
                self.hueco(f + 3, False), self.led_hueco(f, False)
            if self.estado == "apagado":
                self.destello(f, True), self.destello(f + 4, False)
                self.destello_esc(f, (0, 0.5), (3, 1.6))
        self.estado = "encendido"

    def a_hueco(self, f):
        self.on_esc(f, (0, 1.0), (2, 0.05))
        self.on(f + 3, False), self.led(f + 1, False)
        self.hueco(f + 1, True), self.led_hueco(f + 1, True)
        self.hueco_esc(f + 1, (0, 0.05), (2, 1.2), (4, 1.0))
        self.estado = "hueco"

    def apaga(self, f):
        self.on(f, False), self.led(f, False), self.hueco(f, False), self.led_hueco(f, False)
        self.on_esc(f, (0, 1.0)), self.hueco_esc(f, (0, 1.0))
        self.estado = "apagado"

    def sube(self, f, nivel, paso=2):
        """Caen los bloques hasta `nivel` (1 BAJO … 3 ALTO) que falten, cada uno `paso` fotogramas después."""
        faltan = [b for b in self.bloques[:nivel] if not b.vista.on]
        for n, b in enumerate(faltan):
            b.cae(f + n * paso)

    def vacia(self, f):
        for b in self.bloques:
            if b.vista.on:
                b.vista(f, False)


class Bloque:
    """Bloque de nivel: cuerpo del color con poca luz y franja frontal viva. Cae con rebote y se aplasta."""

    def __init__(self, parent, x, k):
        self.k, self.z = k, HUECOS[k]
        self.vista, g = animable("Bloque " + ("BAJO", "MEDIO", "ALTO")[k], parent, (x, COL_Y, 0), visible=False)
        color = NIVEL[k]
        box(g, Z, (0.44, 0.38, BLOQUE), lit(color, 0.35), 0.035)
        box(g, (0, -0.195, 0), (0.36, 0.02, 0.08), lit(color, 1.7), 0.008)
        box(g, (0, 0, BLOQUE / 2 + 0.006), (0.34, 0.28, 0.012), lit(color, 0.9), 0.004)
        self.loc = pista(g, "loc", (0, 0, ARRIBA))
        self.esc = pista(g, "esc", 1.0)

    def cae(self, f):
        z, h = self.z, ARRIBA - 0.3 * (ARRIBA - self.z)
        self.vista(f, True)
        self.loc(f, (0, (0, 0, ARRIBA)), (2, (0, 0, h)), (4, (0, 0, z - 0.05)), (5, (0, 0, z + 0.03)), (6, (0, 0, z)))
        self.esc(f, (0, 0.45), (2, 1.0), (4, (1.07, 1.07, 0.85)), (6, 1.0))

    def hunde(self, f):
        z = self.z
        self.loc(f, (0, (0, 0, z)), (1, (0, 0, z + 0.05)), (6, (0, 0, z - 1.0)))
        self.vista(f + 7, False)


def ficha(atril, nombre, valores, fila):
    """Bandeja fina con una celda por columna: color vivo con nivel, gris con raya sin él."""
    vis, g = animable("Ficha · " + nombre, atril, Z, visible=False)
    box(g, (0, 0, 0.045), (3.1, 0.21, 0.04), PORCELANA, 0.015)
    box(g, (-1.62, 0, 0.05), (0.1, 0.17, 0.05), CELESTE, 0.012)
    celdas = []
    for i, v in enumerate(valores):
        c = group("Celda " + LETRAS[i], g, (COL_X[i] - ATRIL[0], 0, 0.075))
        if v:
            box(c, Z, (0.5, 0.15, 0.026), lit(NIVEL[v - 1], 1.1), 0.008)
        else:
            box(c, Z, (0.5, 0.15, 0.02), NIEBLA, 0.006)
            box(c, (0, 0, 0.012), (0.16, 0.028, 0.008), CARA, 0.003)
        celdas.append(pista(c, "esc", 1.0))
    loc = pista(g, "loc", DELANTE)
    giro = pista(g, "rot", (0, 0, 0.14))
    esc = pista(g, "esc", 0.3)
    return vis, loc, giro, esc, celdas


def banda(atril):
    """Marco de luz que abarca una columna de celdas en las cuatro filas."""
    vis, g = animable("Banda", atril, Z, visible=False)
    for s in (-1, 1):
        box(g, (s * 0.3, 0, 0), (0.035, 1.02, 0.03), lit(ice, 1.8), 0.008)
        box(g, (0, s * 0.5, 0), (0.635, 0.035, 0.03), lit(ice, 1.8), 0.008)
    return vis, pista(g, "loc", (COL_X[0] - ATRIL[0], 0.48, 0.13)), pista(g, "esc", 1.0)


def ficha_paquete(parent):
    """Taco de cinco fichas de medidas, la de arriba con líneas escritas."""
    vis, g = animable("Paquete de medidas", parent, Z, visible=False)
    for j in range(5):
        dx, dy, giro = ((0.0, 0.0, 0), (0.02, -0.015, 4), (-0.015, 0.01, -3), (0.01, 0.02, 2), (0.0, 0.0, 0))[j]
        box(g, (dx, dy, -0.072 + 0.036 * j), (0.56, 0.42, 0.03), PORCELANA if j % 2 else NIEBLA, 0.01, (0, 0, deg(giro)))
    for k, ancho in enumerate((0.34, 0.42, 0.28)):
        box(g, (-0.06 + (ancho - 0.42) / 2, 0.1 - k * 0.09, 0.08), (ancho, 0.03, 0.006), CARA, 0.003)
    box(g, (0.2, -0.13, 0.08), (0.08, 0.08, 0.008), lit(amber, 1.2), 0.003)
    return vis, pista(g, "loc", PAQUETE_SALE), pista(g, "rot", (0.9, 0.5, 1.6)), pista(g, "esc", 0.35)


def ficha_token(parent, color, inicio):
    """Ficha de luz que sale de la celda ganadora y vuela a lo alto de su columna."""
    vis, g = animable("Mayor", parent, Z, visible=False)
    ball(g, Z, 0.1, lit(color, 2.2))
    ring(g, Z, 0.14, 0.016, ice)
    return vis, pista(g, "loc", inicio), pista(g, "esc", 0.2)


class Torre:
    """Tres pisos abiertos por delante, poste del testigo y repisas que salen al encender."""

    def __init__(self, parent):
        box(parent, (TX, TY, Z0 + 0.05), (1.1, 0.94, 0.1), CARA, 0.03)
        self.luces, self.repisas = [], []
        for i in range(3):
            zb = TZ0 + PISO * i
            box(parent, (TX, TY, zb + 0.025), (0.96, 0.8, 0.05), PORCELANA, 0.015)
            for s in (-1, 1):
                box(parent, (TX + s * 0.45, TY, zb + 0.245), (0.06, 0.8, 0.39), PORCELANA, 0.02)
            box(parent, (TX, TY + 0.38, zb + 0.245), (0.84, 0.04, 0.39), CARA, 0.012)
            box(parent, (TX, TY + 0.355, zb + 0.245), (0.78, 0.012, 0.3), APAGADO[i], 0.004)
            box(parent, (TX, TY - 0.39, zb + 0.41), (0.84, 0.03, 0.05), APAGADO[i], 0.008)
            # Luz del piso: fondo, dintel y suelo, que se abren desde el centro.
            vis, g = animable("Luz " + PISOS[i], parent, (TX, TY, zb + 0.245), visible=False)
            box(g, (0, 0.345, 0), (0.78, 0.012, 0.3), lit(NIVEL[i], 1.3), 0.004)
            box(g, (0, -0.405, 0.165), (0.84, 0.03, 0.05), lit(NIVEL[i], 1.9), 0.008)
            box(g, (0, 0, -0.19), (0.8, 0.7, 0.006), lit(NIVEL[i], 0.6), 0.002)
            self.luces.append((vis, pista(g, "esc", (0.04, 1, 1))))
            # Repisa del sello: escondida dentro de la losa, sale por delante.
            r = group("Repisa " + PISOS[i], parent, (SELLO_X, TY - 0.3, zb + 0.035))
            box(r, Z, (0.3, 0.14, 0.03), rims, 0.008)
            self.repisas.append(pista(r, "loc", (SELLO_X, TY - 0.3, zb + 0.035)))
        z3 = TZ0 + PISO * 3
        box(parent, (TX, TY, z3 + 0.03), (1.0, 0.84, 0.06), PORCELANA, 0.02)
        box(parent, (TX - 0.12, TY + 0.08, z3 + 0.085), (0.6, 0.44, 0.05), CELESTE, 0.015)
        # Poste del testigo con una marca tenue a la altura de cada piso.
        px, py = POSTE
        cyl(parent, (px, py, (Z0 + 1.9) / 2), 0.03, 1.9 - Z0, rims, 0.01, n=16)
        ball(parent, (px, py, 1.9), 0.045, rims)
        for i in range(3):
            cyl(parent, (px, py, centro_piso(i)), 0.055, 0.025, APAGADO[i], 0.008, n=20)
        g = group("Testigo", parent, (px, py, TESTIGO_Z))
        ring(g, Z, 0.075, 0.025, ice)
        box(g, (0, -0.07, 0), (0.03, 0.08, 0.03), rims, 0.008)
        self.testigo = pista(g, "loc", (px, py, TESTIGO_Z))
        self.color = {}
        for nombre, mat in (("neutro", NIEBLA), ("BASICA", lit(co, 2.0)), ("MEDIA", lit(amber, 2.0)), ("ALTA", lit(coral, 2.0))):
            b = group("Testigo · " + nombre, g, (0, -0.12, 0))
            ball(b, Z, 0.1, mat)
            self.color[nombre] = vista(b, nombre == "neutro")
        # Sello: placa dorada con su marca, de cara a la cámara. Espera en la azotea.
        vis, s = animable("Sello", parent, Z)
        cara = group("Cara del sello", s, Z, FRONT)
        cyl(cara, Z, SELLO_R, 0.05, brass(gold), 0.015, n=40)
        cyl(cara, (0, 0, 0.012), SELLO_R * 0.74, 0.05, CARA, 0.01, n=40)
        box(cara, (-0.035, -0.012, 0.04), (0.075, 0.024, 0.012), brass(gold), 0.004, (0, 0, deg(-45)))
        box(cara, (0.025, 0.018, 0.04), (0.13, 0.024, 0.012), brass(gold), 0.004, (0, 0, deg(52)))
        self.sello_vis = vis
        self.sello = pista(s, "loc", AZOTEA)
        self.sello_giro = pista(s, "rot", (0, 0, 0))
        self.sello_esc = pista(s, "esc", 1.0)

    def enciende(self, i, f):
        vis, esc = self.luces[i]
        vis(f, True)
        esc(f, (0, (0.04, 1, 1)), (2, (1.08, 1, 1)), (3, (1, 1, 1)))
        self.repisas[i](f, (0, self.repisas[i].ahora()), (3, (SELLO_X, SELLO_Y, TZ0 + PISO * i + 0.035)))

    def apaga(self, i, f, repisa=True):
        vis, esc = self.luces[i]
        esc(f, (0, (1, 1, 1)), (2, (0.04, 1, 1)))
        vis(f + 3, False)
        if repisa:
            self.recoge(i, f)

    def recoge(self, i, f):
        self.repisas[i](f, (0, self.repisas[i].ahora()), (3, (SELLO_X, TY - 0.3, TZ0 + PISO * i + 0.035)))

    def reposo(self, f):
        """Corte: pisos apagados, repisas dentro, testigo abajo y neutro, sello en la azotea."""
        for i, (vis, esc) in enumerate(self.luces):
            vis(f, False)
            esc(f, (0, (0.04, 1, 1)))
            self.repisas[i](f, (0, (SELLO_X, TY - 0.3, TZ0 + PISO * i + 0.035)))
        self.testigo(f, (0, (POSTE[0], POSTE[1], TESTIGO_Z)))
        self.tinte(f, "neutro")
        self.sello_vis(f, True)
        self.sello(f, (0, AZOTEA))
        self.sello_giro(f, (0, (0, 0, 0)))

    def tinte(self, f, nombre):
        for k, v in self.color.items():
            v(f, k == nombre)

    def sube(self, f, i, desde):
        """El testigo sube del alto `desde` al piso i: arranque, rebase, asiento. Toma el color al llegar."""
        px, py = POSTE
        z = centro_piso(i)
        self.testigo(f, (0, (px, py, desde)), (1, (px, py, desde - 0.03)), (5, (px, py, z + 0.07)), (7, (px, py, z - 0.02)), (8, (px, py, z)))
        self.tinte(f + 5, PISOS[i])


# ---------------------------------------------------------------- montaje

def build(parent, cfg):
    PISTAS.clear()
    base(parent, 3.2)
    columnas = [Columna(parent, i) for i in range(5)]
    # T en penumbra: un cuerpo oscuro y más bajo, escondido dentro del normal hasta «web».
    t = columnas[2]
    sombra_vis, sombra = animable("Columna T · apagada", parent, (t.x, COL_Y, Z0), visible=False)
    zoom(sombra, (1, 0.97))
    cuerpo_columna(sombra, "T", fantasma=True)

    atril = group("Atril", parent, ATRIL, (INCLINA, 0, 0))
    box(atril, (0, 0.48, -0.03), (3.3, 1.0, 0.05), CARA, 0.02)
    box(atril, (0, -0.01, 0.0), (3.3, 0.04, 0.06), rims, 0.012)
    for y in FILAS:
        box(atril, (0, y - 0.12, 0.0), (3.1, 0.012, 0.008), shade, 0.003)
    atras = en_atril((0, 0.98, -0.05))
    for s in (-1, 1):
        box(parent, (ATRIL[0] + s * 1.45, atras[1], (atras[2] + Z0) / 2), (0.08, 0.08, atras[2] - Z0), rims, 0.02)

    fichas = [ficha(atril, nombre, valores, k) for k, (nombre, valores) in enumerate(FICHAS)]
    nueva = ficha(atril, NUEVA[0], NUEVA[1], 0)
    banda_vis, banda_loc, banda_esc = banda(atril)
    torre = Torre(parent)
    paquete_vis, paquete_loc, paquete_rot, paquete_esc = ficha_paquete(parent)

    def banda_en(i):
        return (COL_X[i] - ATRIL[0], 0.48, 0.13)

    def mayor(f, i, celda, color, fila):
        """Etapa de una columna a partir de f: la banda llega (f+3), la celda late y su ficha vuela a lo alto de la
        columna (f+3…f+7), donde se convierte en los bloques que caen desde f+7."""
        cx = COL_X[i] - ATRIL[0]
        sale = en_atril((cx, FILAS[fila], 0.14))
        cima = (COL_X[i], COL_Y, ARRIBA)
        medio = ((sale[0] + cima[0]) / 2, (sale[1] + cima[1]) / 2, max(sale[2], ARRIBA) + 0.35)
        vis, loc, esc = ficha_token(parent, color, sale)
        vis(f + 3, True), vis(f + 8, False)
        esc(f + 3, (0, 0.2), (1, 1.25), (2, 1.0))
        loc(f + 4, (0, sale), (2, medio), (3, cima))
        celda(f + 3, (0, 1.0), (1, 1.3), (3, 1.0))

    # encender ----------------------------------------------------------
    for c, f in zip(columnas, ENCIENDE):
        c.enciende(f)

    # escalon -----------------------------------------------------------
    cC = columnas[0]
    for b, f in zip(cC.bloques, ESCALON):
        b.cae(f)

    # vaciar ------------------------------------------------------------
    for b in cC.bloques:
        b.hunde(HUNDE)
    cC.a_hueco(HUECO_C)

    # nomina ------------------------------------------------------------
    for (vis, loc, giro, esc, _), f, y in zip(fichas, ENTRA, FILAS):
        # Aparece delante del atril, crece y sube por él hasta su fila, con un pequeño rebase.
        vis(f, True)
        loc(f, (0, DELANTE), (2, (0, 0.25 * y, 0.22)), (5, (0, y + 0.05, 0.04)), (6, (0, y, 0)))
        giro(f, (0, (0, 0, 0.14)), (5, (0, 0, -0.03)), (6, (0, 0, 0)))
        esc(f, (0, 0.3), (2, 1.0))
    resultado = [max(v[i] for _, v in FICHAS) for i in range(5)]
    for i, f in enumerate(COLUMNA):
        if i == 0:
            banda_vis(f, True)
            banda_loc(f, (0, banda_en(0)))
            banda_esc(f, (0, 0.6), (2, 1.08), (3, 1.0))
        else:
            banda_loc(f, (0, banda_en(i - 1)), (3, banda_en(i)))
        fila = next(k for k, (_, v) in enumerate(FICHAS) if v[i] == resultado[i])
        mayor(f, i, fichas[fila][4][i], NIVEL[resultado[i] - 1], fila)
        if columnas[i].estado == "hueco":
            columnas[i].enciende(f + 7)
        columnas[i].sube(f + 7, resultado[i])
    banda_esc(APARTA, (0, 1.0), (2, 0.5))
    banda_vis(APARTA + 3, False)
    # Se retiran de delante hacia atrás: bajan por el atril, encogen y desaparecen.
    for k, (vis, loc, giro, esc, _) in enumerate(fichas):
        f, y = APARTA + 3 - k, FILAS[k]
        loc(f, (0, (0, y, 0)), (1, (0, y + 0.04, 0.04)), (4, DELANTE))
        giro(f, (0, (0, 0, 0)), (4, (0, 0, -0.12)))
        esc(f, (0, 1.0), (1, 1.0), (4, 0.3))
        vis(f + 5, False)
    torre.sube(TESTIGO_MEDIA, 1, TESTIGO_Z)
    torre.enciende(1, TESTIGO_MEDIA + 5)
    sM = sello_en(1)
    torre.sello(SELLO_MEDIA, (0, AZOTEA), (1, (SELLO_X, AZOTEA[1], AZOTEA[2] + 0.04)), (3, (SELLO_X, SELLO_Y - 0.05, AZOTEA[2] + 0.3)),
                (5, (SELLO_X, SELLO_Y, sM[2] - 0.03)), (6, (SELLO_X, SELLO_Y, sM[2] + 0.05)), (7, sM))
    torre.sello_giro(SELLO_MEDIA, (1, (0, 0, 0)), (5, (0, -tau, 0)))
    torre.sello_esc(SELLO_MEDIA, (0, 1.0), (1, (1.1, 1.1, 0.9)), (3, 1.0), (5, (1.12, 1.12, 0.88)), (7, 1.0))

    # alta --------------------------------------------------------------
    vis, loc, giro, esc, celdas = nueva
    y0 = FILAS[0]
    vis(NUEVA_CAE, True)
    loc(NUEVA_CAE, (0, (0, y0, 1.3)), (3, (0, y0, 0.35)), (4, (0, y0, -0.02)), (5, (0, y0, 0.04)), (6, (0, y0, 0)))
    giro(NUEVA_CAE, (0, (0, 0, 0.3)), (4, (0, 0, 0)))
    esc(NUEVA_CAE, (0, 0.4), (2, 1.0))
    banda_vis(BANDA_ALTA, True)
    banda_loc(BANDA_ALTA, (0, banda_en(0)))
    banda_esc(BANDA_ALTA, (0, 0.6), (2, 1.08), (3, 1.0))
    mayor(BANDA_ALTA, 0, celdas[0], coral, 0)
    cC.sube(BANDA_ALTA + 7, 3)
    banda_esc(TESTIGO_ALTA, (0, 1.0), (2, 0.5))
    banda_vis(TESTIGO_ALTA + 3, False)
    torre.apaga(1, TESTIGO_ALTA, repisa=False)
    torre.sube(TESTIGO_ALTA, 2, centro_piso(1))
    torre.enciende(2, TESTIGO_ALTA + 5)
    sA = sello_en(2)
    torre.sello(SELLO_ALTA, (0, sM), (1, (SELLO_X, SELLO_Y - 0.15, sM[2] + 0.05)), (3, (SELLO_X, SELLO_Y - 0.35, 1.95)),
                (5, (SELLO_X, SELLO_Y - 0.1, sA[2] + 0.3)), (6, (SELLO_X, SELLO_Y, sA[2] - 0.03)), (7, (SELLO_X, SELLO_Y, sA[2] + 0.04)), (8, sA))
    torre.sello_giro(SELLO_ALTA, (1, (0, -tau, 0)), (6, (0, -2 * tau, 0)))
    torre.sello_esc(SELLO_ALTA, (0, 1.0), (6, (1.12, 1.12, 0.88)), (8, 1.0))
    torre.recoge(1, SELLO_ALTA + 2)

    # web (corte) -------------------------------------------------------
    for c in columnas:
        c.vacia(WEB)
        c.enciende(WEB, corte=True)
    nueva[0](WEB, False)
    torre.reposo(WEB)
    t.escala(APAGA_T, (0, 1.0), (6, (1, 1, 0.02)))
    sombra_vis(APAGA_T, True)
    t.vista(APAGA_T + 7, False)
    columnas[0].a_hueco(HUECO_WEB)
    for i in (1, 3, 4):
        columnas[i].sube(BAJO_WEB, 1)
    torre.sube(TESTIGO_BASICA, 0, TESTIGO_Z)
    torre.enciende(0, TESTIGO_BASICA + 5)

    # perfil (corte) ----------------------------------------------------
    for c in columnas:
        c.vacia(PERFIL)
        c.apaga(PERFIL)
    t.vista(PERFIL, True)
    t.escala(PERFIL, (0, 1.0))
    sombra_vis(PERFIL, False)
    torre.reposo(PERFIL)
    f = PAQUETE
    dentro = (TX, TY, TZ0 + PISO + 0.05 + 0.09)
    delante = (TX, -0.72, dentro[2])
    paquete_vis(f, True)
    paquete_esc(f, (0, 0.35), (4, 1.0))
    paquete_loc(f, (0, PAQUETE_SALE), (5, (2.75, -1.0, 1.85)), (9, (TX + 0.1, -0.8, dentro[2] + 0.12)), (11, delante),
                (13, delante), (16, (TX, TY + 0.06, dentro[2])), (17, dentro))
    paquete_rot(f, (0, (0.9, 0.5, 1.6)), (5, (0.35, 0.2, 0.6)), (9, (0.05, 0, 0.08)), (11, (0, 0, 0)))
    torre.enciende(1, f + 17)

    for p in PISTAS:
        p.aplica()
    return dict(ACCIONES)
