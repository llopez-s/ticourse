"""El mostrador de triaje en porcelana (analogía, «imagen · no es el Consorcio»).

A la izquierda, el mostrador con su enfermera de chaqueta celeste y una pantalla que repite las luces de la ficha.
El paciente lleva en alto una ficha de cinco luces, siempre de cara a la cámara aunque él gire al andar.
A la derecha, tres zonas de espera en el suelo, cada una con su alfombra, su banco y su farol: verde al fondo,
ámbar en medio y roja delante. La zona ocupada se enciende.

- `clasificar`: el paciente cruza hasta el mostrador, la enfermera levanta la vista, las luces se encienden una a
  una (cuatro verdes y, tras una pausa, una roja), la enfermera señala y él camina hasta la zona roja.
- `rasguno`: en la zona roja levanta una mano (la de la izquierda en pantalla); aparece una tirita en el dedo y
  un destello verde.
- `reclasificar`: (corte) espera en la zona ámbar con la quinta luz en ámbar; esa luz pasa a roja, la enfermera
  levanta la vista y él camina a la zona roja.
"""

from math import atan2, cos, degrees, radians as deg, sin
from props import Z, amber, ball, base, box, coral, cyl, group, ice, ink, line, lit, mint, move, ring, rims, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.0, 0.85, 16, 26)
ACCIONES = dict(clasificar=[1, 108], rasguno=[109, 142], reclasificar=[143, 200])
# La mano alzada solo está en su sitio desde la pose 120 de «rasguno».
LATE_ANCHORS = {"rasguno": 120}

# Puntos de la pose de reposo en coordenadas del mundo (maqueta en el origen, escala 1): la cabeza de cada persona,
# el centro de la ficha y de cada alfombra, el borde del mostrador. `rasguno` es la mano alzada en la zona roja
# (donde ocurre esa acción); en reposo ese punto está vacío, a la izquierda de la cabeza del paciente ya llegado.
ANCHORS = {
    "mostrador": (-1.45, 0.3, 1.25),
    "enfermera": (-1.6048, 0.9752, 1.5737),
    "paciente": (-2.15, -1.45, 1.593),
    "ficha": (-1.5882, -1.4138, 2.05),
    "verde": (0.55, 1.6, 0.42),
    "ambar": (1.45, 0.4, 0.42),
    "roja": (1.85, -0.75, 0.42),
    "rasguno": (1.4991, -0.9651, 1.6926),
    "foco": (0.0, 0.0, 1.0),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]  # la ficha y el paciente en las zonas miran a la cámara
ESCALA = 1.1  # las dos personas, un poco mayores que en las otras maquetas para leerse a 480 px

MOSTRADOR = (-1.45, 0.55, S)
ENFERMERA = (-1.55, 1.03, S)  # detrás del mostrador, en su mitad izquierda
INICIO = (-2.15, -1.45)  # el paciente entra por delante a la izquierda
VENTANILLA = (-0.75, -0.05)  # delante del mostrador, a la derecha de la enfermera
ZONAS = dict(verde=((0.55, 1.6), mint), ambar=((1.45, 0.4), amber), roja=((1.85, -0.75), coral))

# La ficha va en una varilla, a la derecha del paciente y un poco hacia la cámara, en alto.
_DER = (cos(deg(GIRO)), sin(deg(GIRO)))
_CAM = (sin(deg(GIRO)), -cos(deg(GIRO)))
FICHA = (0.55 * _DER[0] + 0.12 * _CAM[0], 0.55 * _DER[1] + 0.12 * _CAM[1], 1.7)
MANO = (0.3 * _DER[0] + 0.1 * _CAM[0], 0.3 * _DER[1] + 0.1 * _CAM[1], 0.6)

BOTE = 0.045  # cuánto sube el cuerpo a media zancada
PASO = 26  # apertura de las piernas en grados
LUCES = (("verde", mint, 1.8), ("ambar", amber, 1.9), ("roja", coral, 2.2))


def anclas(cfg):
    """Las anclas a la escala de la maqueta (`scale` multiplica los puntos, como en `puntos.py`)."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def rumbo(a, b):
    """Giro en z para que una persona (que mira hacia -y) camine de a hacia b, en grados."""
    return degrees(atan2(b[0] - a[0], -(b[1] - a[1])))


class Claves:
    """Claves por objeto y canal, escritas al final y en orden. Cada espera lleva clave en sus dos extremos."""

    def __init__(self):
        self.d = {}

    def __call__(self, ob, campo, f, v):
        self.d.setdefault((ob, campo), {})[f] = v

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        for (ob, campo), puntos_ in self.d.items():
            hacer[campo](ob, *sorted(puntos_.items()))


def figura(parent, nombre, pos, giro, chaqueta, pelo, piel="#be7556"):
    """Persona con las proporciones de `piezas.persona`, pero articulada: piernas y brazos con pivote en cadera y
    hombro, y la cabeza con pivote en el cuello. Devuelve el soporte (se traslada), el cuerpo (gira) y sus partes."""
    raiz = group(nombre, parent, pos)
    cuerpo = group("Cuerpo", raiz, Z, (0, 0, deg(giro)), ESCALA)
    piernas, brazos = [], []
    for s in (-1, 1):
        p = group("Pierna", cuerpo, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
        piernas.append(p)
    cyl(cuerpo, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
    for s in (-1, 1):
        b = group("Brazo", cuerpo, (s * 0.24, -0.02, 0.86))
        cyl(b, (0, -0.02, -0.18), 0.065, 0.38, chaqueta, 0.03, (deg(-14), deg(-8 * s), 0))
        ball(b, (s * 0.01, -0.08, -0.38), 0.07, piel)
        brazos.append(b)
    cyl(cuerpo, (0, 0, 0.94), 0.08, 0.1, piel)
    cabeza = group("Cabeza", cuerpo, (0, 0, 0.98))
    ball(cabeza, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(cabeza, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
    for s in (-1, 1):
        ball(cabeza, (s * 0.075, -0.18, 0.15), (0.02, 0.012, 0.028), ink)
    return dict(raiz=raiz, cuerpo=cuerpo, piernas=piernas, brazos=brazos, cabeza=cabeza)


def luz(clave, ob, *eventos):
    """Encender y apagar un grupo: [(fotograma, encendida, salto)]. Al encenderse con salto crece y se asienta."""
    clave(ob, "scale", 1, HIDE)
    antes = False
    for f, on, salto in eventos:
        if on == antes:
            continue
        if f > 1:
            clave(ob, "scale", f - 1, 1 if antes else HIDE)
        if on and salto:
            clave(ob, "scale", f, 1.5)
            clave(ob, "scale", f + 3, 1)
        else:
            clave(ob, "scale", f, 1 if on else HIDE)
        antes = on


def estados(clave, grupos, *eventos):
    """Una luz de varios colores: [(fotograma, color o None, salto)]. Solo se ve un color cada vez."""
    for nombre, g in grupos.items():
        luz(clave, g, *[(f, c == nombre, salto) for f, c, salto in eventos])


def mostrador(parent):
    """Mostrador claro con banda celeste y cruz, papeles y una pantalla girada hacia la enfermera y la cámara.
    La pantalla tiene sus cinco puntos, que repiten las luces de la ficha."""
    g = group("Mostrador", parent, MOSTRADOR)
    box(g, (0, 0, 0.42), (1.6, 0.5, 0.84), PORCELANA, 0.05)
    box(g, (0, -0.255, 0.6), (1.62, 0.03, 0.14), CELESTE, 0.012)
    box(g, (0, 0.02, 0.87), (1.72, 0.62, 0.06), NIEBLA, 0.02)
    box(g, (-0.5, -0.262, 0.3), (0.3, 0.02, 0.3), CELESTE, 0.02)
    box(g, (-0.5, -0.276, 0.3), (0.2, 0.012, 0.06), ice, 0.005)
    box(g, (-0.5, -0.276, 0.3), (0.06, 0.012, 0.2), ice, 0.005)
    box(g, (0.35, 0.05, 0.91), (0.26, 0.2, 0.02), ice, 0.005)
    box(g, (0.42, 0.1, 0.93), (0.26, 0.2, 0.02), NIEBLA, 0.005, (0, 0, deg(12)))
    m = group("Pantalla", g, (-0.62, 0.08, 0.9), (0, 0, deg(60)))
    box(m, (0, 0, 0.02), (0.22, 0.14, 0.04), PORCELANA, 0.015)
    box(m, (0, 0.02, 0.14), (0.05, 0.04, 0.22), PORCELANA, 0.015)
    box(m, (0, 0, 0.38), (0.62, 0.05, 0.4), PORCELANA, 0.03)
    box(m, (0, -0.028, 0.38), (0.54, 0.012, 0.32), PANTALLA, 0.008)
    box(m, (-0.08, -0.036, 0.49), (0.34, 0.008, 0.04), lit(CELESTE, 0.9), 0.004)
    puntos_ = []
    for i in range(5):
        x = (i - 2) * 0.1
        box(m, (x, -0.036, 0.35), (0.07, 0.008, 0.07), NIEBLA, 0.006)
        color = {}
        for nombre, tono, fuerza in LUCES:
            e = group("Punto " + nombre, m, (x, -0.042, 0.35))
            box(e, Z, (0.075, 0.008, 0.075), lit(tono, fuerza), 0.006)
            color[nombre] = e
        puntos_.append(color)
    return puntos_


def zona(parent, centro, color):
    """Zona de espera: alfombra de color con borde oscuro, banco a la derecha y farol al fondo. Al ocuparse se
    encienden la alfombra y el farol."""
    g = group("Zona", parent, (centro[0], centro[1], S))
    box(g, (0, 0, 0.015), (1.04, 0.8, 0.03), CARA, 0.012)
    box(g, (0, 0, 0.032), (0.96, 0.72, 0.03), color, 0.012)
    brillo = group("Alfombra encendida", g, (0, 0, 0.05))
    box(brillo, Z, (0.9, 0.66, 0.012), lit(color, 1.1), 0.005)
    box(g, (0.66, 0, 0.26), (0.26, 0.7, 0.06), PORCELANA, 0.02)
    for y in (-0.28, 0.28):
        box(g, (0.66, y, 0.12), (0.2, 0.06, 0.24), rims, 0.01)
    box(g, (0.78, 0, 0.44), (0.05, 0.7, 0.3), NIEBLA, 0.02)
    cyl(g, (0.4, 0.42, 0.48), 0.025, 0.96, rims, 0.008, n=16)
    cyl(g, (0.4, 0.42, 0.02), 0.09, 0.04, CARA, 0.01, n=24)
    ball(g, (0.4, 0.42, 1.0), 0.1, color)
    faro = group("Farol encendido", g, (0.4, 0.42, 1.0))
    ball(faro, Z, 0.118, lit(color, 2.4))
    ring(faro, Z, 0.18, 0.014, lit(color, 1.4), rot=(deg(90), 0, deg(GIRO)))
    return brillo, faro


def ficha(raiz):
    """La ficha: placa clara con cara oscura y cinco huecos en fila, en una varilla que sale de la mano derecha.
    Cada hueco tiene una luz por color, apagadas en reposo."""
    x, y, z = FICHA
    line(raiz, [MANO, (x, y, z - 0.15)], 0.018, rims)
    g = group("Ficha", raiz, FICHA, (deg(-15), 0, deg(GIRO)))
    box(g, Z, (0.88, 0.05, 0.3), PORCELANA, 0.03)
    box(g, (0, -0.028, 0), (0.82, 0.012, 0.24), CARA, 0.01)
    luces = []
    for i in range(5):
        lx = (i - 2) * 0.155
        cyl(g, (lx, -0.036, 0), 0.066, 0.012, NIEBLA, 0.004, FRONT, n=32)
        color = {}
        for nombre, tono, fuerza in LUCES:
            e = group("Luz " + nombre, g, (lx, -0.048, 0))
            cyl(e, Z, 0.072, 0.02, lit(tono, fuerza), 0.006, FRONT, n=32)
            color[nombre] = e
        luces.append(color)
    return luces


def build(parent, cfg):
    clave = Claves()
    base(parent, 3.1)
    pantalla = mostrador(parent)
    zonas = {n: zona(parent, c, col) for n, (c, col) in ZONAS.items()}

    enf = figura(parent, "Enfermera", ENFERMERA, 0, CELESTE, "#4a2f2a")
    gorro = group("Gorro", enf["cabeza"], (0, 0.01, 0.36))
    box(gorro, Z, (0.26, 0.2, 0.08), ice, 0.03)
    box(gorro, (0, -0.101, 0), (0.08, 0.008, 0.05), CELESTE, 0.004)

    pac = figura(parent, "Paciente", (INICIO[0], INICIO[1], S), rumbo(INICIO, VENTANILLA), violet, "#332435")
    luces = ficha(pac["raiz"])
    alzada = pac["brazos"][0]  # la de la izquierda en pantalla cuando mira a la cámara
    tirita = group("Tirita", alzada, (-0.01, -0.08, -0.45))
    box(tirita, Z, (0.17, 0.11, 0.07), "#ffd9a8", 0.025)
    box(tirita, (0, -0.056, 0), (0.07, 0.01, 0.05), "#e9b98a", 0.008)

    raiz, cuerpo, cabeza_p = pac["raiz"], pac["cuerpo"], pac["cabeza"]
    pierna_i, pierna_d = pac["piernas"]

    def pose(f, sitio, giro, bote=0.0, zancada=0.0, balanceo=0.0, brazo=True):
        """Una pose del paciente: posición, giro, bote y apertura de piernas (+ la de -x adelante). El brazo libre
        se balancea al revés que su pierna; el otro sujeta la varilla de la ficha."""
        clave(raiz, "location", f, (sitio[0], sitio[1], S + bote))
        clave(cuerpo, "rotation_euler", f, (0, deg(balanceo), deg(giro)))
        clave(pierna_i, "rotation_euler", f, (deg(-zancada), 0, 0))
        clave(pierna_d, "rotation_euler", f, (deg(zancada), 0, 0))
        if brazo:
            clave(alzada, "rotation_euler", f, (deg(zancada * 0.8), 0, 0))

    def andar(f0, f1, a, b):
        """Andar de a a b entre f0 y f1 a medias zancadas de 3 fotogramas: apoyo con las piernas abiertas y paso
        con el cuerpo arriba. Empieza y acaba de pie."""
        giro = rumbo(a, b)
        n = (f1 - f0) // 3
        for i in range(n + 1):
            f = f1 if i == n else f0 + 3 * i
            t = (f - f0) / (f1 - f0)
            sitio = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            if i in (0, n):
                pose(f, sitio, giro)
            elif i % 2:
                pose(f, sitio, giro, BOTE)
            else:
                lado = 1 if (i // 2) % 2 else -1
                pose(f, sitio, giro, 0, PASO * lado, 3 * lado)
        return giro

    def cabeza(ob, f, cabeceo, lado=0):
        """Cabeceo: + abajo, - arriba. Lado: + hacia la derecha de la pantalla (+x), - hacia la izquierda."""
        clave(ob, "rotation_euler", f, (deg(cabeceo), 0, deg(lado)))

    nc, nd = enf["cabeza"], enf["brazos"][1]  # el brazo de +x, el que señala hacia las zonas
    pantalla_mira = (28, -45)  # la enfermera mira la pantalla
    al_paciente = (-6, 22)
    a_la_ambar = (-8, 42)

    def brazo_enf(f, arriba):
        clave(nd, "rotation_euler", f, (0, deg(-100), deg(-20)) if arriba else Z)

    # ---- clasificar [1, 108] ----
    g0 = rumbo(INICIO, VENTANILLA)
    pose(1, INICIO, g0)
    pose(3, INICIO, g0)
    andar(3, 21, INICIO, VENTANILLA)  # 18 fotogramas, tres zancadas
    pose(24, VENTANILLA, 180)  # gira hacia la enfermera
    pose(68, VENTANILLA, 180)
    cabeza(nc, 1, *pantalla_mira)
    cabeza(nc, 18, *pantalla_mira)
    cabeza(nc, 23, *al_paciente)  # levanta la vista cuando llega
    # Las cuatro verdes en 28, 34, 40 y 46 (cada una se asienta en 3 fotogramas y espera 3); pausa más larga; la
    # roja en 54. La pantalla las repite.
    encendidas = (28, 34, 40, 46, 54)
    # La enfermera mira hacia la zona roja y la señala (60-66); él gira (68-72) y camina hasta ella (72-102).
    cabeza(nc, 60, *al_paciente)
    cabeza(nc, 65, -4, 48)
    clave(nd, "rotation_euler", 1, Z)
    brazo_enf(60, False)
    brazo_enf(66, True)
    g1 = rumbo(VENTANILLA, ZONAS["roja"][0])
    pose(72, VENTANILLA, g1)
    andar(72, 102, VENTANILLA, ZONAS["roja"][0])  # 30 fotogramas, cinco zancadas
    brazo_enf(84, True)
    brazo_enf(90, False)
    cabeza(nc, 87, -4, 48)
    cabeza(nc, 94, *pantalla_mira)  # vuelve a su pantalla
    roja = ZONAS["roja"][0]
    pose(106, roja, GIRO)  # se vuelve hacia la cámara
    pose(108, roja, GIRO)

    # ---- rasguno [109, 142] ----
    pose(112, roja, GIRO)
    clave(alzada, "rotation_euler", 117, (deg(-10), deg(170), 0))  # sube de más y se asienta
    clave(alzada, "rotation_euler", 120, (0, deg(160), 0))
    clave(alzada, "rotation_euler", 142, (0, deg(160), 0))
    cabeza(cabeza_p, 112, 0, 0)
    cabeza(cabeza_p, 118, -12, -18)  # se mira la mano
    cabeza(cabeza_p, 142, -12, -18)
    destello = group("Destello", raiz, (-0.56, -0.28, 1.44))  # a la izquierda de la mano alzada y algo más alto
    ball(destello, Z, 0.07, lit(mint, 2.6))
    ring(destello, Z, 0.17, 0.02, lit(mint, 2.2), rot=(deg(90), 0, deg(GIRO)))
    # La tirita aparece en 122; el destello estalla en 125 y se queda como marca verde hasta el corte.
    for f, s in ((1, HIDE), (124, HIDE), (125, 0.45), (128, 1.45), (131, 1), (142, 1), (143, HIDE)):
        clave(destello, "scale", f, s)
    pose(142, roja, GIRO, brazo=False)

    # ---- reclasificar [143, 200] (corte) ----
    corte = ACCIONES["reclasificar"][0]
    ambar = ZONAS["ambar"][0]
    pose(corte, ambar, GIRO)
    cabeza(cabeza_p, corte, 0, 0)
    luz(clave, tirita, (122, True, True), (corte, False, False))
    pose(149, ambar, GIRO)
    cabeza(nc, corte, *pantalla_mira)
    cabeza(nc, 154, *pantalla_mira)
    cabeza(nc, 160, *a_la_ambar)  # levanta la vista
    g2 = rumbo(ambar, roja)
    pose(164, ambar, GIRO)
    pose(166, ambar, g2)
    andar(166, 184, ambar, roja)  # 18 fotogramas, tres zancadas
    pose(187, roja, GIRO)
    pose(200, roja, GIRO)
    cabeza(nc, 200, *a_la_ambar)
    clave(nd, "rotation_euler", 200, Z)
    cabeza(cabeza_p, 200, 0, 0)

    # Luces de la ficha y de la pantalla: cuatro verdes; la quinta roja, ámbar tras el corte y otra vez roja en 150.
    for i in range(4):
        eventos = [(encendidas[i], "verde", True)]
        estados(clave, luces[i], *eventos)
        estados(clave, pantalla[i], *eventos)
    quinta = [(encendidas[4], "roja", True), (corte, "ambar", False), (150, "roja", True)]
    estados(clave, luces[4], *quinta)
    estados(clave, pantalla[4], *quinta)

    # Zonas: se encienden al llegar el paciente y se apagan cuando se va (o en el corte).
    brillo, faro = zonas["roja"]
    luz(clave, brillo, (103, True, False), (corte, False, False), (185, True, False))
    luz(clave, faro, (103, True, True), (corte, False, False), (185, True, True))
    brillo, faro = zonas["ambar"]
    for ob in (brillo, faro):
        luz(clave, ob, (corte, True, False), (168, False, False))
    for ob in zonas["verde"]:
        luz(clave, ob, (1, False, False))

    clave.aplica()
    return dict(ACCIONES)
