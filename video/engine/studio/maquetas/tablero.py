"""El tablero: una mesa de mando para las direcciones de toda la red (IPAM), con lo que junta, planea y guarda.

Una mesa de nogal oscuro, inclinada hacia la cámara, con tres huecos. Detrás, una pantalla; a la derecha, un mueble de
rollos; a la izquierda, el técnico. En los huecos encajan tres losetas: una rejilla de bloques menta (las redes), un
surtidor cian con etiquetas (el reparto) y una agenda lila con pestañas (los nombres). No hay letras ni cifras.

- `junta`: las tres losetas caen en cadena y encajan, un marco de latón las abraza y se enciende la pantalla.
- `planea`: la mesa es un mapa de seis parcelas con una ocupada; un bloque ámbar baja sobre ella, choca, aparece un aro
  coral, y el bloque salta en arco a una parcela libre. Piloto menta.
- `guarda`: se abre un cajón de la mesa y está vacío (un contorno de trazos); el técnico se asoma, se rasca la cabeza y
  se vuelve hacia el mueble, del que sale un rollo de papel lleno de renglones.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  junta     1 caen las losetas: redes (golpea en 6), reparto (9) y nombres (12)                    reposo 14
           15 el marco de latón entra por los dos lados y las abraza                               reposo 21
           22 se enciende la pantalla del fondo, con una columna por loseta                        reposo 27-30
  planea   31 baja el bloque ámbar, choca con el ocupado (36) y aparece el aro coral               reposo 41
           42 el bloque se aparta en arco y cae en la parcela libre (49)                           reposo 52
           53 se encienden el contorno de la parcela y el piloto menta                             reposo 57-60
  guarda   61 se abre el cajón: dentro solo hay un contorno de trazos                              reposo 71
           72 el técnico se asoma y se rasca la cabeza                                             reposo 80
           81 se vuelve hacia el mueble y sale el rollo con sus renglones                          reposo 87-90

La escena está girada `ESC` grados: la cámara ve la mesa un poco desde su izquierda, y el cajón abierto se nota.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, lit, mint, ring, violet

CAMERA = (7.0, 1.1, -20, 26)
ACCIONES = dict(junta=[1, 30], planea=[31, 60], guarda=[61, 90])
# La tercera loseta en el aire, el marco pasado de largo, el bloque en lo alto del arco, el cajón pasado de largo.
EXTREMOS = [8, 19, 33, 46, 67, 85]
# Losetas encajadas, marco cerrado, bloque posado sobre el otro, aro entero, cajón abierto, técnico asomado y rollo.
LATE_ANCHORS = {"redes": 8, "reparto": 11, "nombres": 14, "junta": 21, "ocupado": 31, "libre": 31, "nuevo": 41,
                "planea": 38, "cajon": 71, "guarda": 75, "rollo": 87}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "redes": (-1.239, 0.1654, 1.7461),  # sobre la loseta menta (8-30, 61-90)
    "reparto": (-0.0727, 0.2015, 2.1375),  # frente del surtidor, por arriba (11-30, 61-90)
    "nombres": (1.0414, -0.1344, 1.6897),  # sobre la agenda (14-30, 61-90)
    "ocupado": (-1.2729, -0.5786, 1.3273),  # frente del bloque cian (31-60)
    "nuevo": (-1.26, -0.4865, 1.8613),  # el bloque ámbar posado sobre el ocupado (37-42)
    "libre": (1.0295, 0.284, 1.6377),  # la parcela vacía; desde la 49, el bloque ámbar (31-60)
    "cajon": (-1.1328, -1.2344, 0.652),  # el fondo vacío del cajón abierto (69-90)
    "rollo": (2.2079, -0.4705, 1.312),  # los renglones del pliego (87-90)
    "junta": (-0.2159, -0.8177, 1.252),  # el cierre del marco, abajo (21-30)
    "planea": (-0.6317, -0.4712, 1.5793),  # el borde derecho del aro coral (38-43)
    "guarda": (-2.1557, -1.1902, 1.532),  # la cara del técnico, asomado al cajón (75-81)
    "foco": (-0.099, 0.0139, 1.43),  # centro de la tapa
}

S = 0.362  # suelo: la tapa que cubre la peana
FIN = ACCIONES["guarda"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -8  # giro de la escena en el mundo; la cámara queda 12 grados a su izquierda

SUELO = "#47435f"
NOGAL, NOGAL_2, NOGAL_3 = "#5b3826", "#744a32", "#3c241a"
FIELTRO = "#1c2430"
MENTA_2, CIAN_2, LILA_2 = "#1f8f7d", "#1f9fb0", "#6a4fc0"
MAPA, PARCELA, LINDE = "#dfe9e4", "#bcd3cb", "#7fa79b"
PAPEL, PAPEL_2, MADERA = "#f6ecd2", "#e3d3ad", "#a8683f"
APAGADA, ENCENDIDA = "#26333f", "#1b5876"
PIEL, PELO, CAMISA = "#be7556", "#332435", "#e6eef0"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Mesa: centro de la tapa, inclinación, medidas y sitio de las losetas sobre ella.
MX, MZ, INCLINA = -0.1, 1.43, 20.0
TAPA = (3.6, 2.2, 0.22)
LOSETAS = (-1.15, 0.0, 1.15)
CAIDAS = ((2, 8), (5, 11), (8, 14))
ALTURA = 1.45  # desde donde caen, medido sobre la tapa
MARCO = (1.755, 0.85)
# Mapa: seis parcelas; el bloque ocupado y la libre a la que va el nuevo.
COLUMNAS, FILAS = (-1.08, 0.0, 1.08), (-0.47, 0.47)
OCUPADA, LIBRE = (-1.08, -0.47), (1.08, 0.47)
BLOQUE, PLACA = (0.74, 0.54, 0.3), 0.03
CAJON, SALE = (-0.95, -0.98), 0.85
MUEBLE, GIRO_MUEBLE = (2.36, 0.35), -12.0
BOCA = 1.5  # altura del rollo en el mueble
PLIEGO = 1.05
TECNICO, ESCALA = (-2.3, -1.22), 1.1
MIRA, VUELTO = 52.0, 100.0  # rumbo del técnico: hacia el cajón y hacia el mueble
CADERA, HOMBRO, BRAZO = 0.46, (0.24, -0.02, 0.86), 0.43
HOLGADA = {s: (s * 0.3, -0.12, 0.47) for s in (-1, 1)}


# Geometría y pistas, sin Blender ---------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


class Pista(dict):
    """El valor de algo en cada pose: un reposo por acción y, encima, los gestos en orden."""

    def __init__(self, reposo, **otros):
        for nombre, (a, b) in ACCIONES.items():
            self.update(dict.fromkeys(range(a, b + 1), otros.get(nombre, reposo)))

    def pon(self, valores):
        """Escribe [(pose, valor)] y mantiene el último hasta el final de su acción."""
        valores = list(valores)
        self.update(valores)
        f, v = valores[-1]
        fin = next(b for a, b in ACCIONES.values() if a <= f <= b)
        self.update(dict.fromkeys(range(f, fin + 1), v))
        return self

    def hitos(self, *puntos_):
        """Pasa por [(pose, valor)]; sale y llega parada en cada uno."""
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            self.pon([(f, a if a == b else mezcla(a, b, (1 - cos(pi * (f - f0) / (f1 - f0))) / 2))
                      for f in range(f0, f1 + 1)])
        return self

    def va(self, inicio, fin, hasta, previo=0.08, pasa=0.06):
        """Un `gesto` desde el valor que ya tenía."""
        return self.pon(valores_gesto(inicio, fin, self[inicio], hasta, previo, pasa))


def graba(ob, campo, pista):
    """Claves en las poses que cambian y siempre en la primera y la última de cada acción."""
    for f in range(1, FIN + 1):
        v = pista[f]
        if f in BORDES or v != pista[f - 1] or v != pista[f + 1]:
            key(ob, f, campo, v)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", {f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3
                        for f in range(1, FIN + 1)})


def brota(ob, *poses, siempre=()):
    """Aparece creciendo y se asienta en tres poses; dura hasta el final de la acción. En `siempre`, está puesto."""
    p = Pista((HIDE,) * 3, **{n: (1, 1, 1) for n in siempre})
    for f in poses:
        p.pon([(f, (0.55,) * 3), (f + 1, (1.22,) * 3), (f + 2, (1, 1, 1))])
    graba(ob, "scale", p)


def en_tapa(p):
    """De la tapa inclinada (a la derecha, hacia el fondo, por encima) a la escena."""
    y, z = gira(p[1:], INCLINA)
    return MX + p[0], y, MZ + z


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y = TECNICO
    dx, dy = gira((0.0, -0.42), MIRA)  # la cara, con el torso inclinado
    papel = gira((0.0, -0.52), GIRO_MUEBLE)
    escena = dict(
        redes=en_tapa((LOSETAS[0], 0.1, 0.3)),
        reparto=en_tapa((LOSETAS[1], 0.42, 0.6)),
        nombres=en_tapa((LOSETAS[2], 0.1, 0.24)),
        ocupado=en_tapa((OCUPADA[0], OCUPADA[1] - 0.27, 0.16)),
        nuevo=en_tapa((*OCUPADA, 2 * BLOQUE[2] + PLACA)),
        libre=en_tapa((*LIBRE, 0.05)),
        cajon=(CAJON[0], CAJON[1] - SALE + 0.45, S + 0.29),
        rollo=(MUEBLE[0] + papel[0], MUEBLE[1] + papel[1], S + BOCA - 0.55),
        junta=en_tapa((0.0, -MARCO[1], 0.12)),
        planea=en_tapa((OCUPADA[0] + 0.62, OCUPADA[1], BLOQUE[2] + PLACA)),
        guarda=(x + dx, y + dy, S + 1.17),
        foco=en_tapa((0.0, 0.0, 0.0)),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# El técnico ------------------------------------------------------------------------------------------


class Tecnico:
    """Persona articulada. Cada mano va a un punto medido en el cuerpo, y el brazo se estira lo justo para llegar."""

    def __init__(self, parent, sitio, giro):
        self.sitio, self.giro = sitio, giro
        self.cabeza, self.inclina = Pista((0.0, 0.0, 0.0)), Pista(0.0)
        self.mano = {s: Pista(HOLGADA[s]) for s in (-1, 1)}
        c = self.cuerpo = group("Técnico", parent, (*sitio, S), (0, 0, deg(giro)), ESCALA)
        for s in (-1, 1):
            cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
            box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
        t = self.torso = group("Torso", c, (0, 0, CADERA))
        cyl(t, (0, 0, 0.21), 0.2, 0.46, CAMISA, 0.07, top=0.165)
        for s in (-1, 1):  # el chaleco, abierto por delante
            box(t, (s * 0.115, -0.045, 0.2), (0.17, 0.33, 0.44), co, 0.07, (0, deg(-4 * s), 0))
            box(t, (s * 0.12, -0.215, 0.12), (0.1, 0.02, 0.09), CIAN_2, 0.008)
        self.brazos = {}
        for s in (-1, 1):
            b = self.brazos[s] = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
            ball(b, Z, 0.078, co)
            cyl(b, (0, 0, -0.185), 0.058, 0.37, CAMISA, 0.02, top=0.07)
            ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        cyl(t, (0, 0, 0.48), 0.075, 0.1, PIEL)
        n = self.cuello = group("Cabeza", t, (0, 0, 0.52))
        ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
        ball(n, (0, 0.05, 0.215), (0.208, 0.175, 0.185), PELO)
        for s in (-1, 1):
            ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
            ball(n, (s * 0.2, 0, 0.14), (0.03, 0.045, 0.055), PIEL)

    def llega(self, lado, f):
        """Entre dos gestos la mano da un rodeo, para que el brazo no se encoja."""
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(a - b for a, b in zip(self.mano[lado][f], hombro))
        falta = max(1, 0.85 * BRAZO / hypot(*d))
        return tuple(a + b * falta for a, b in zip(hombro, d))

    def graba(self):
        poses = range(1, FIN + 1)
        graba(self.torso, "rotation_euler", {f: (deg(self.inclina[f]), 0, 0) for f in poses})
        graba(self.cuello, "rotation_euler", {f: tuple(deg(v) for v in self.cabeza[f]) for f in poses})
        for s, b in self.brazos.items():
            giros, tallas = {}, {}
            for f in poses:
                x, y, z = (a - b for a, b in zip(self.llega(s, f), (s * HOMBRO[0], *HOMBRO[1:])))
                largo = hypot(x, y, z)
                giros[f] = (asin(y / largo), atan2(-x, -z), 0)
                tallas[f] = (1, 1, largo / BRAZO)
            graba(b, "rotation_euler", giros)
            graba(b, "scale", tallas)


# La mesa ---------------------------------------------------------------------------------------------


def hacer_mesa(escena):
    """Mesa de nogal: cuerpo escalonado bajo la tapa inclinada, zócalo y un cajón fijo. Devuelve la mesa y la tapa."""
    m = group("Mesa", escena)
    sube = sin(deg(INCLINA)) / cos(deg(INCLINA))
    canto = TAPA[2] / cos(deg(INCLINA))
    for i in range(5):  # cada escalón acaba escondido dentro del grueso de la tapa
        y0 = -0.95 + i * 0.4
        alto = MZ + y0 * sube - canto * 0.45 - S
        box(m, (MX, (y0 + 0.95) / 2, S + alto / 2), (3.36 - i * 0.004, 0.95 - y0, alto), NOGAL, 0.02)
    box(m, (MX, 0, S + 0.05), (3.48, 2.02, 0.1), NOGAL_3, 0.025)
    for x in (-1.72, 1.52):
        box(m, (x, -0.93, S + 0.27), (0.12, 0.12, 0.54), NOGAL_3, 0.025)
    box(m, (0.72, -0.97, S + 0.26), (1.36, 0.06, 0.32), NOGAL_2, 0.016)
    box(m, (0.72, -1.01, S + 0.27), (0.34, 0.05, 0.045), brass(), 0.014)
    box(m, (CAJON[0], -0.955, S + 0.26), (1.32, 0.02, 0.28), ink, 0.006)  # el hueco que deja el cajón
    t = group("Tapa", m, (MX, 0, MZ), (deg(INCLINA), 0, 0))
    box(t, (0, 0, -TAPA[2] / 2), TAPA, NOGAL_2, 0.045)
    for v in (-1.0, 1.0):
        box(t, (0, v, 0.004), (3.4, 0.025, 0.014), brass(), 0.004)
    cyl(t, (0, -0.97, 0.012), 0.12, 0.03, CARA, 0.01, n=36)
    ring(t, (0, -0.97, 0.026), 0.12, 0.016, brass())
    return m, t


def hacer_huecos(par):
    """Los tres huecos: fondo oscuro con una guía por loseta y listones de nogal alrededor."""
    for u, color in zip(LOSETAS, (MENTA_2, CIAN_2, LILA_2)):
        box(par, (u, 0, 0.006), (1.09, 1.52, 0.014), FIELTRO, 0.004)
        for v in (-0.6, 0.6):
            box(par, (u, v, 0.016), (0.7, 0.05, 0.01), color, 0.003)
    for u in (-1.725, -0.575, 0.575, 1.725):
        box(par, (u, 0, 0.025), (0.05, 1.62, 0.05), NOGAL_3, 0.012)
    for v in (-0.785, 0.785):
        box(par, (0, v, 0.025), (3.5, 0.045, 0.05), NOGAL_3, 0.012)


def placa(par, color, canto):
    box(par, (0, 0, 0.05), (1.07, 1.49, 0.1), canto, 0.035)
    box(par, (0, 0, 0.1), (0.97, 1.39, 0.03), color, 0.012)


def loseta_redes(par):
    """Rejilla de nueve bloques de distinta altura sobre una placa menta."""
    placa(par, mint, MENTA_2)
    for i in range(9):
        u, v, alto = (i % 3 - 1) * 0.31, (i // 3 - 1) * 0.43, (0.2, 0.12, 0.27, 0.12, 0.3, 0.16, 0.24, 0.14, 0.2)[i]
        box(par, (u, v, 0.11 + alto / 2), (0.25, 0.35, alto), PORCELANA if i % 2 else MENTA_2, 0.03)
        if not i % 2:
            box(par, (u, v, 0.115 + alto), (0.15, 0.05, 0.014), PORCELANA, 0.004)


def loseta_reparto(par):
    """Surtidor con su ranura y su rodillo, y tres etiquetas con cuentas en abanico."""
    placa(par, co, CIAN_2)
    box(par, (0, 0.36, 0.36), (0.68, 0.46, 0.5), PORCELANA, 0.06)
    box(par, (0, 0.36, 0.62), (0.74, 0.52, 0.06), CIAN_2, 0.025)
    box(par, (0, 0.125, 0.4), (0.52, 0.02, 0.2), CARA, 0.008)
    cyl(par, (0, 0.11, 0.33), 0.035, 0.5, brass(), 0.01, (0, pi / 2, 0), n=20)
    for giro in (28, -28, 0):  # la del centro, encima y saliendo de la ranura
        g = group("Etiqueta", par, (-0.011 * giro, -0.06, 0.13 if giro else 0.15), (0, 0, deg(giro)))
        box(g, (0, -0.28, 0), (0.27, 0.5, 0.03), PAPEL, 0.012)
        ring(g, (0, -0.1, 0.016), 0.04, 0.012, brass())
        for i in range(3):
            ball(g, (0, -0.24 - i * 0.1, 0.018), 0.034, CIAN_2, n=14)


def loseta_nombres(par):
    """Agenda abierta: dos hojas, el lomo, las anillas y pestañas de color en el canto."""
    placa(par, violet, LILA_2)
    box(par, (0, 0, 0.13), (0.92, 1.12, 0.03), LILA_2, 0.012)
    for s in (-1, 1):
        h = group("Hoja de la agenda", par, (s * 0.02, 0, 0.16), (0, deg(-6 * s), 0))
        box(h, (s * 0.21, 0, 0.02), (0.42, 1.04, 0.05), PAPEL, 0.014)
        for i in range(4):
            box(h, (s * 0.21, 0.33 - i * 0.2, 0.048), (0.28 - 0.06 * (i % 2), 0.05, 0.01), LILA_2, 0.003)
    for v in (-0.3, 0, 0.3):
        ring(par, (0, v, 0.19), 0.05, 0.013, brass(), rot=FRONT)
    for i, color in enumerate((mint, co, violet, PORCELANA)):
        box(par, (0.47, 0.38 - i * 0.25, 0.18), (0.12, 0.19, 0.04), color, 0.012)


def hacer_marco(par, lado):
    """Media abrazadera de latón: un larguero y medio travesaño arriba y abajo, con cierre y tornillos."""
    g = group("Marco", par)
    u, v = MARCO
    box(g, (lado * u, 0, 0.09), (0.1, 2 * v + 0.1, 0.15), brass(), 0.03)
    for s in (-1, 1):
        box(g, (lado * u / 2, s * v, 0.09), (u, 0.1, 0.15), brass(), 0.03)
        cyl(g, (lado * u, s * v, 0.17), 0.045, 0.03, NOGAL_3, 0.008, n=20)
        box(g, (lado * 0.075, s * v, 0.12), (0.15, 0.15, 0.16), brass("#f0c070"), 0.025)
    return g


def hacer_mapa(par):
    """El mapa de seis parcelas, con caminos entre ellas."""
    box(par, (0, 0, 0.012), (3.42, 1.86, 0.03), MAPA, 0.012)
    for u in (-0.54, 0.54):
        box(par, (u, 0, 0.029), (0.045, 1.8, 0.008), CELESTE, 0.003)
    box(par, (0, 0, 0.029), (3.36, 0.045, 0.008), CELESTE, 0.003)
    for u in COLUMNAS:
        for v in FILAS:
            box(par, (u, v, 0.029), (0.92, 0.74, 0.01), LINDE, 0.004)
            box(par, (u, v, 0.032), (0.84, 0.66, 0.01), PARCELA, 0.004)


def hacer_bloque(par, color, canto):
    """Un bloque de direcciones: caja con tapa clara y cuatro cuentas."""
    a, b, c = BLOQUE
    box(par, (0, 0, c / 2), BLOQUE, color, 0.045)
    box(par, (0, 0, 0.03), (a + 0.03, b + 0.03, 0.05), canto, 0.016)
    box(par, (0, 0, c), (a - 0.14, b - 0.14, 0.016), PORCELANA, 0.006)
    for i in range(4):
        ball(par, ((i - 1.5) * 0.14, 0, c + 0.012), 0.045, canto, n=16)
        box(par, ((i - 1.5) * 0.17, -b / 2 - 0.003, c * 0.56), (0.08, 0.014, 0.11), canto, 0.005)


def hacer_cajon(par):
    """Cajón poco hondo: frente con tirador, suelo de fieltro y paredes. Devuelve el cajón y el contorno vacío."""
    g = group("Cajón", par, (*CAJON, S))
    box(g, (0, 0, 0.26), (1.36, 0.06, 0.32), NOGAL_2, 0.016)
    box(g, (0, -0.045, 0.27), (0.34, 0.05, 0.045), brass(), 0.014)
    box(g, (0, 0.46, 0.26), (1.24, 0.9, 0.03), FIELTRO, 0.008)
    for s in (-1, 1):
        box(g, (s * 0.62, 0.46, 0.31), (0.035, 0.9, 0.13), MADERA, 0.01)
    box(g, (0, 0.9, 0.31), (1.24, 0.035, 0.13), MADERA, 0.01)
    trazos = group("Contorno vacío", g, (0, 0.47, 0.285))
    ancho, hondo = 0.94, 0.58
    for i in range(5):
        for s in (-1, 1):
            box(trazos, (-ancho / 2 + (i + 0.5) * ancho / 5, s * hondo / 2, 0), (0.12, 0.04, 0.02), NIEBLA, 0.006)
    for i in range(3):
        for s in (-1, 1):
            box(trazos, (s * ancho / 2, -hondo / 2 + (i + 0.5) * hondo / 3, 0), (0.04, 0.12, 0.02), NIEBLA, 0.006)
    return g, trazos


# Lo que la rodea -------------------------------------------------------------------------------------


def hacer_pantalla(escena):
    """Pantalla ancha sobre dos patas. Devuelve la luz y sus tres columnas (rejilla, etiqueta y renglones)."""
    g = group("Pantalla", escena, (MX, 1.72, S))
    for x in (-0.95, 0.95):
        cyl(g, (x, 0.02, 0.75), 0.045, 1.46, brass(), 0.012, n=24)
        box(g, (x, 0.02, 0.03), (0.34, 0.4, 0.06), NOGAL_3, 0.02)
    box(g, (0, 0, 1.9), (2.72, 0.1, 1.08), PORCELANA, 0.05)
    box(g, (0, -0.052, 1.9), (2.54, 0.014, 0.9), APAGADA, 0.006)
    cyl(g, (1.2, -0.056, 1.405), 0.022, 0.016, brass(), 0.004, FRONT, n=14)
    luz = group("Pantalla encendida", g, (0, -0.062, 1.9))
    box(luz, Z, (2.54, 0.014, 0.9), lit(ENCENDIDA, 0.9), 0.006)
    columnas = []
    for x, color in zip((-0.8, 0.0, 0.8), (mint, co, violet)):
        c = group("Columna", luz, (x, -0.014, 0))
        for i in range(3):
            box(c, (0.02 - 0.05 * i, 0, -0.18 - i * 0.09), (0.56 - 0.1 * i, 0.012, 0.045), lit(PORCELANA, 0.7), 0.004)
        columnas.append(c)
        if color == mint:
            for i in range(4):
                box(c, ((i % 2 - 0.5) * 0.24, 0, 0.1 + (i // 2) * 0.17), (0.2, 0.014, 0.13), lit(color, 1.2), 0.005)
        elif color == co:
            box(c, (0, 0, 0.18), (0.26, 0.014, 0.36), lit(color, 1.2), 0.006)
            cyl(c, (0, -0.01, 0.29), 0.035, 0.012, CARA, 0.003, FRONT, n=16)
        else:
            for s in (-1, 1):
                box(c, (s * 0.14, 0, 0.18), (0.25, 0.014, 0.34), lit(color, 1.2), 0.006)
    return luz, columnas


def hacer_mueble(escena):
    """Mueble de rollos con casillas redondas. Devuelve el rollo que sale, el pliego, su canuto y la taza de encima."""
    m = group("Mueble de rollos", escena, (*MUEBLE, S), (0, 0, deg(GIRO_MUEBLE)))
    box(m, (0, 0, 0.9), (0.86, 0.56, 1.72), NOGAL, 0.03)
    box(m, (0, 0, 0.04), (0.92, 0.62, 0.08), NOGAL_3, 0.02)
    box(m, (0, 0, 1.78), (0.94, 0.64, 0.06), NOGAL_2, 0.02)
    box(m, (0, -0.282, 0.68), (0.76, 0.02, 1.1), PAPEL_2, 0.008)
    box(m, (0, -0.282, BOCA), (0.76, 0.02, 0.34), ink, 0.008)
    for i in range(6):
        x, z = (i % 2 - 0.5) * 0.36, 0.33 + (i // 2) * 0.35
        cyl(m, (x, -0.29, z), 0.145, 0.02, NOGAL_3, 0.006, FRONT, n=32)
        cyl(m, (x, -0.32, z), 0.1, 0.08, (mint, PORCELANA, co, PORCELANA, violet, PORCELANA)[i], 0.012, FRONT, n=28)
        cyl(m, (x, -0.362, z), 0.035, 0.01, ink, 0.003, FRONT, n=14)
    rollo = group("Rollo", m, (0, 0, BOCA))
    cyl(rollo, Z, 0.125, 0.64, PAPEL, 0.012, (0, pi / 2, 0), n=36)
    for s in (-1, 1):
        cyl(rollo, (s * 0.33, 0, 0), 0.05, 0.05, brass(), 0.012, (0, pi / 2, 0), n=20)
    pliego = group("Pliego", rollo, (0, -0.125, 0))
    box(pliego, (0, 0, -PLIEGO / 2), (0.62, 0.016, PLIEGO), PAPEL, 0.005)
    for i in range(6):
        w, z = (0.34, 0.26, 0.38, 0.3, 0.36, 0.22)[i], -0.2 - i * 0.14
        box(pliego, (-0.21, -0.012, z), (0.07, 0.012, 0.07), (co, violet, mint)[i % 3], 0.004)
        box(pliego, (-0.13 + w / 2, -0.012, z), (w, 0.012, 0.045), CARA, 0.004)
    canuto = group("Canuto", rollo, (0, -0.15, 0))
    cyl(canuto, Z, 0.05, 0.64, PAPEL_2, 0.01, (0, pi / 2, 0), n=24)
    taza = group("Taza", m, (0.2, -0.05, 1.81))
    cyl(taza, (0, 0, 0.09), 0.08, 0.18, PORCELANA, 0.015, n=32, top=0.09)
    cyl(taza, (0, 0, 0.178), 0.07, 0.01, NOGAL_3, 0.002, n=24)
    ring(taza, (0.1, 0, 0.09), 0.05, 0.016, PORCELANA, rot=FRONT)
    return rollo, pliego, canuto, taza


def hacer_planta(escena):
    m = group("Planta", escena, (-2.2, 1.2, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, PORCELANA, 0.03, top=0.23)
    ring(m, (0, 0, 0.29), 0.217, 0.014, brass())
    cyl(m, (0, 0, 0.375), 0.19, 0.02, MADERA, 0.004)
    mata = group("Mata", m, (0, 0, 0.38))
    for i, (giro, incl, alto) in enumerate(((10, 14, 1.0), (75, 28, 0.8), (150, 20, 0.9), (225, 24, 0.7),
                                            (290, 26, 0.76))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.11, 0.21), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_junta(tapa, pantalla):
    """Las losetas, el marco y la pantalla. En `guarda` siguen puestos; en `planea` los sustituye el mapa."""
    pieles = group("Mesa con losetas", tapa)
    visible(pieles, tuple(ACCIONES["junta"]), tuple(ACCIONES["guarda"]))
    hacer_huecos(pieles)
    for u, hacer, (a, b) in zip(LOSETAS, (loseta_redes, loseta_reparto, loseta_nombres), CAIDAS):
        ve = group("Loseta a la vista", pieles)
        g = group("Loseta", ve)
        hacer(g)
        sitio = (u, 0, 0.012)
        lugares, formas = valores_cae(a, b, (u, 0, ALTURA), sitio, 0.1)
        graba(g, "location", Pista(sitio).pon([(1, (u, 0, ALTURA))] + lugares))
        graba(g, "scale", Pista((1, 1, 1)).pon(formas))
        visible(ve, (a, ACCIONES["junta"][1]), tuple(ACCIONES["guarda"]))
    for lado in (-1, 1):
        g = hacer_marco(pieles, lado)
        lejos = (lado * 0.5, 0, 0.5)
        graba(g, "location", Pista(Z, junta=lejos).va(15, 21, Z, 0.06, 0.04))
        p = Pista((1, 1, 1), junta=(HIDE,) * 3)
        graba(g, "scale", p.pon([(15, (0.9,) * 3), (16, (1, 1, 1))]))
    luz, columnas = pantalla
    visible(luz, (23, FIN))
    for i, c in enumerate(columnas):
        brota(c, 23 + i, siempre=("planea", "guarda"))


def anima_planea(tapa):
    """El mapa, el bloque ocupado, el que llega y las tres luces: aro coral, contorno menta y piloto."""
    accion = tuple(ACCIONES["planea"])
    mapa = group("Mesa como mapa", tapa)
    visible(mapa, accion)
    hacer_mapa(mapa)
    fijo = group("Bloque ocupado", mapa, (*OCUPADA, PLACA))
    hacer_bloque(fijo, co, CIAN_2)
    toca = golpe(32, 38)
    chafa = [(1.07, 1.07, 0.8), (1.03, 1.03, 0.92), (0.99, 0.99, 1.04), (1, 1, 1)]
    graba(fijo, "scale", Pista((1, 1, 1)).pon([(toca + i, v) for i, v in enumerate(chafa)]))

    ve = group("Bloque nuevo a la vista", mapa)
    visible(ve, (32, accion[1]))
    nuevo = group("Bloque nuevo", ve)
    hacer_bloque(nuevo, amber, "#cf7f1c")
    encima, aire = (*OCUPADA, PLACA + BLOQUE[2] + 0.03), (*OCUPADA, 1.75)
    destino = (*LIBRE, PLACA)
    lugares, formas = valores_cae(32, 38, aire, encima, 0.14)
    sitio, talla, giro = Pista(aire), Pista((1, 1, 1)), Pista((0.0, 0.0, 0.0))
    sitio.pon(lugares).pon(valores_lanza(43, 49, encima, destino, 0.8))
    talla.pon(formas).pon([
        (42, (1.05, 1.05, 0.88)), (43, (1.05, 1.05, 0.86)), (44, (0.97, 0.97, 1.08)), (45, (1, 1, 1))])
    talla.pon([(49 + i, v) for i, v in enumerate(chafa)])
    giro.pon(valores_sacude(toca, 41, (4, 7, 0)))
    giro.pon([(43 + i, (0.0, 20 * sin(pi * i / 6) if i % 6 else 0.0, -180 * i / 6)) for i in range(7)])
    graba(nuevo, "location", sitio)
    graba(nuevo, "scale", talla)
    graba(nuevo, "rotation_euler", {f: tuple(deg(v) for v in g) for f, g in giro.items()})

    aro = group("Aro coral", mapa, (*OCUPADA, PLACA + BLOQUE[2] + 0.02))
    ring(aro, Z, 0.6, 0.045, lit(coral, 1.6))
    p = Pista((HIDE,) * 3).pon([(toca, (0.6,) * 3), (toca + 1, (1.15,) * 3), (toca + 2, (1, 1, 1))])
    graba(aro, "scale", p.pon([(44, (HIDE,) * 3)]))
    alerta = group("Piloto coral", mapa, (0, -0.97, 0.03))
    ball(alerta, Z, (0.105, 0.105, 0.07), lit(coral, 1.8), n=24)
    visible(alerta, (toca, 48))
    contorno = group("Contorno menta", mapa, (*LIBRE, PLACA))
    for s in (-1, 1):
        box(contorno, (0, s * 0.35, 0.03), (0.94, 0.05, 0.06), lit(mint, 1.3), 0.015)
        box(contorno, (s * 0.445, 0, 0.03), (0.05, 0.74, 0.06), lit(mint, 1.3), 0.015)
    brota(contorno, 53)
    piloto = group("Piloto menta", mapa, (0, -0.97, 0.03))
    ball(piloto, Z, (0.105, 0.105, 0.07), lit(mint, 1.8), n=24)
    ring(piloto, Z, 0.19, 0.018, lit(mint, 1.3))
    brota(piloto, 55)


def anima_guarda(mesa, mueble):
    """El cajón vacío y el rollo que sale del mueble."""
    cajon, trazos = hacer_cajon(mesa)
    dentro = (*CAJON, S)
    graba(cajon, "location", Pista(dentro).va(62, 69, (CAJON[0], CAJON[1] - SALE, S), 0.03, 0.05))
    brota(trazos, 69)
    rollo, pliego, canuto, _ = mueble
    graba(rollo, "location", Pista((0, -0.1, BOCA)).va(81, 85, (0, -0.37, BOCA), 0.05, 0.12))
    baja = Pista(0.0).pon(valores_gesto(83, 87, 0.0, 1.0, 0, 0))
    graba(pliego, "scale", {f: (1, 1, v) if v else (HIDE,) * 3 for f, v in baja.items()})
    graba(canuto, "location", {f: (0, -0.15, -PLIEGO * v) for f, v in baja.items()})
    graba(canuto, "scale", {f: (1, 1, 1) if v else (HIDE,) * 3 for f, v in baja.items()})


def anima_tecnico(t):
    """Sigue las piezas, se echa atrás con el choque, busca en el cajón y se vuelve al mueble."""
    rumbo, bote = Pista(MIRA), Pista(0.0)
    arriba, mesa, pantalla = (-20, 0, 26), (6, 0, 34), (-14, 0, 58)
    for toca in (golpe(*c) for c in CAIDAS):
        bote.pon([(toca, 0.0), (toca + 1, 0.05), (toca + 2, 0.0)])
    t.cabeza.hitos((1, mesa), (3, arriba), (8, arriba), (13, mesa), (22, mesa), (25, pantalla), (30, pantalla))
    alza, asienta = (0.48, -0.2, 1.24), (0.48, -0.2, 1.18)
    t.mano[1].hitos((23, HOLGADA[1]), (26, alza), (27, asienta))
    # planea
    t.cabeza.hitos((31, mesa), (33, arriba), (37, (2, 0, 28)), (42, (2, 0, 28)), (46, (-12, 0, 46)), (50, (0, 0, 50)),
                   (60, (0, 0, 50)))
    t.inclina.hitos((35, 0.0), (38, -13.0), (41, -8.0), (42, -8.0), (47, 0.0))
    susto = {s: (s * 0.42, -0.3, 1.0) for s in (-1, 1)}
    for s in (-1, 1):
        t.mano[s].hitos((35, HOLGADA[s]), (38, susto[s]), (42, susto[s]), (47, HOLGADA[s]))
    t.mano[1].hitos((53, HOLGADA[1]), (56, alza), (57, asienta))
    # guarda
    cajon = (24, 0, 10)
    t.cabeza.hitos((61, mesa), (65, cajon), (74, cajon), (76, (20, 10, 10)), (78, (22, -4, 10)), (80, (20, 6, 10)),
                   (82, (20, 6, 10)), (85, (-4, 0, 6)), (90, (-4, 0, 6)))
    t.inclina.hitos((72, 0.0), (75, 27.0), (76, 25.0), (81, 25.0), (85, 0.0))
    nuca, rasca = (-0.2, 0.02, 1.4), (-0.27, -0.06, 1.34)
    t.mano[-1].hitos((72, HOLGADA[-1]), (75, nuca), (76, rasca), (77, nuca), (78, rasca), (79, nuca), (81, nuca),
                     (85, (-0.28, -0.52, 1.02)), (87, (-0.28, -0.52, 0.96)))
    t.mano[1].hitos((67, HOLGADA[1]), (70, (0.46, -0.3, 0.86)), (72, (0.46, -0.3, 0.86)), (75, (0.32, -0.36, 0.62)),
                    (81, (0.32, -0.36, 0.62)), (85, HOLGADA[1]))
    rumbo.va(81, 86, VUELTO, 0.08, 0.06)
    bote.hitos((82, 0.0), (83, 0.06), (85, 0.0))
    graba(t.cuerpo, "rotation_euler", {f: (0, 0, deg(r)) for f, r in rumbo.items()})
    graba(t.cuerpo, "location", {f: (*TECNICO, S + z) for f, z in bote.items()})
    t.graba()


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    cyl(parent, (0, 0, S - 0.006), 2.7, 0.012, SUELO, 0.004, n=112)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    mesa, tapa = hacer_mesa(escena)
    anima_junta(tapa, hacer_pantalla(escena))
    anima_planea(tapa)
    mueble = hacer_mueble(escena)
    anima_guarda(mesa, mueble)
    anima_tecnico(Tecnico(escena, TECNICO, MIRA))
    # Los golpes sacuden la mesa, la taza y la planta.
    golpes = [golpe(*c) for c in CAIDAS] + [golpe(32, 38), 49]
    tiembla, salta, mece = Pista(Z), Pista((0.2, -0.05, 1.81)), Pista(Z)
    for f, g in zip(golpes, (0.8, 0.8, 0.8, 1.1, 0.8)):
        libre = 3 if f < 12 else 5
        tiembla.pon([(f + i, tuple(deg(v) for v in (g * (0.7, -0.4, 0.15, 0, 0, 0)[i], 0, 0))) for i in range(libre)])
        salta.pon([(f + i, (0.2, -0.05, 1.81 + h)) for i, h in enumerate((0, 0.07, 0.0))])
    for f in (6, 16, 36, 49, 63, 82):
        mece.pon([(p, (deg(v), deg(v), 0)) for p, v in valores_sacude(f, f + 5, 4)])
    graba(mesa, "rotation_euler", tiembla)
    graba(mueble[3], "location", salta)
    graba(hacer_planta(escena), "rotation_euler", mece)
    return dict(ACCIONES)
