"""El buzón-máquina de correos (analogía): lo que cabe por la ranura y lo que no.

Un buzón ámbar de tapa abombada, con una boca enmarcada en latón que limita el ancho. Tiene dos salidas: a la derecha,
una rampa rápida que acaba en una bandeja; delante, una cinta entre dos torres con un brazo telescópico cada una y un
atril encima, para la carta que entra (izquierda) y la que sale (derecha). A la izquierda, una persona de correos.

- `cabe`: lanza una postal a la repisa, entra por la ranura, la máquina traga y la dispara por la rampa.
- `recorta`: la carta larga mide el doble que la boca: choca con el marco. La guillotina corta lo que sobra, que queda
  colgando; la mitad corta sale por la rampa con una esquina ámbar.
- `certifica`: las torres se dan la mano; la carta entera viaja en cuatro cajitas con precinto y se vuelve a unir.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cabe        1 toma impulso y lanza la postal, que cae en la repisa (10)                   reposo 13-14
             14 la postal entra por la ranura (18) y la máquina traga (18-23)               reposo 23-24
             24 se encoge y la dispara por la rampa; llega en 32, piloto menta              reposo 37-40
  recorta    41 empuja la carta larga, que sube por la repisa y choca con el marco (51)     reposo 55-56
             56 sube y cae la guillotina: corta en 61; lo que sobra se descuelga            reposo 68-69
             69 la mitad corta entra, la máquina traga y sale con la esquina ámbar (80)     reposo 84-86
  certifica  87 las torres alargan el brazo (94) y se dan la mano                           reposo 100-101
            101 se sueltan; salen cuatro cajitas y cada cuarto de la carta entra en una     reposo 118-119
            119 las cajitas cruzan la cinta en cadena                                       reposo 131
            131 se abren y los cuartos se unen en el atril derecho (138); piloto menta      reposo 138-142

Todo cuelga de «Escena», girada 18° respecto a la cámara: se ven de frente la ranura, la rampa y la cinta, y también
el costado por donde sale la rampa. En la escena, x va a la derecha y -y viene hacia quien mira.
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, line, link, lit, material, move, rims
from props import ring, spin, violet, zoom

CAMERA = (7.0, 1.0, -36, 26)
ACCIONES = dict(cabe=[1, 40], recorta=[41, 86], certifica=[87, 142])
# El impulso y lo alto de cada lanzamiento, la máquina aplastada y estirada, la persona en el aire, la guillotina
# arriba, lo que cuelga pasado de largo, los brazos pasados y los cuartos de la carta en el aire.
EXTREMOS = [2, 7, 20, 28, 33, 44, 58, 66, 77, 92, 96, 107, 113, 134, 136]
# La postal en la bandeja; la mitad corta en la bandeja; lo que cuelga; el apretón; la carta ya unida.
LATE_ANCHORS = {"cabe": 32, "recorta": 80, "trozo": 68, "certifica": 94, "entera": 138}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "ranura": (-0.5768, 0.4462, 1.679),  # el hueco del marco (siempre)
    "rampa": (1.0133, -0.5759, 1.4045),  # el centro de la rampa (siempre)
    "cinta": (-1.5776, -1.1462, 0.565),  # el borde de delante de la cinta (siempre)
    "trozo": (-0.286, -0.7266, 1.1347),  # lo que sobra, colgando (68-86)
    "entera": (-0.1583, -1.9938, 1.32),  # la carta unida, en el atril derecho (138-142)
    "cabe": (1.5456, -1.4728, 1.0285),  # la postal en la bandeja (32-40)
    "recorta": (1.941, -1.7417, 1.1461),  # la esquina ámbar, en la bandeja (80-86)
    "certifica": (-1.4967, -1.0874, 1.14),  # el apretón de manos (94-101)
    "foco": (-0.2427, -0.1763, 1.2),  # entre la boca y la cinta
}

S = 0.38  # el suelo de porcelana gris
FIN = ACCIONES["certifica"][1]
GIRO = CAMERA[2] - 18  # giro de «Escena»

AMBAR_CUERPO, AMBAR_CANTO = "#f2a22c", "#d9851c"
# Con luz propia, el ámbar y la menta de la marca salen casi blancos: estos dan ese color ya encendidos.
AMBAR, MENTA, CORAL = "#ffbf1f", "#18c79c", "#f4565d"
MARFIL, RENGLON, GRIS, GRIS_2 = "#f6ead0", "#7fb4dc", "#c3ced6", "#8fa1ad"
CARTON, CARTON_2, LINO, LINO_2 = "#c99a66", "#a97b4b", "#d9cba8", "#bba981"
UNIFORME, PELO, PIEL = "#2f5fa8", "#8a3b1e", "#f0bf98"
TONOS = (CELESTE, "#3b74c4", violet, "#5f49bf")  # la banda de cada cuarto de la carta: en orden, se ve entera

MAQ = (-0.45, 0.7, S)  # centro de la máquina, en el suelo
# Boca: centro del marco (desde la máquina), inclinación de la repisa y medio ancho de la ranura.
BOCA, CUESTA, HUECO = (-0.25, -0.72, 1.245), 35, 0.52
CUARTO, ALTO = 0.51, 0.6  # un cuarto de la carta larga: ancho y alto
TOPE = -0.42  # centro de los papeles, medido por la repisa, cuando tocan el marco
CORTE = 0.535  # dónde baja la hoja
# Rampa: arranque, caída, ladeo hacia quien mira y largo. Bandeja: centro e inclinación.
RAMPA, CAE, LADEO, LARGO = (0.6, 0.5, 1.6), 27, 28, 1.15
BANDEJA, ATRIL = (2.15, 0.42, 0.98), 36
# Cinta (eje y altura), torres (centro y cara de dentro) y separación de los listones.
CINTA_Y, CINTA_Z, TORRE, CARA_T, PASO = -1.75, 0.565, 2.0, 1.77, 0.28
BRAZO_Z, SALE = 1.14, 1.31  # altura de los brazos y cuánto se alargan
CAJA, VIAJE = 0.34, 1.54
CAJAS = (-1.4, -0.98, -0.56, -0.14)  # x de cada cajita al cargar; al llegar, + VIAJE
REPISA_X, REPISA_Y, REPISA_Z, TUMBA = 1.52, -1.3, 1.0, 80  # los atriles de la carta entera
PERSONA, MIRA, TALLA = (-1.68, -0.42), 58, 1.1


# Geometría pura --------------------------------------------------------------------------------------


def en_boca(x, y, z=0.05):
    """Un punto de la repisa (x, cuesta arriba, separación) en coordenadas de la máquina."""
    c, s = cos(deg(CUESTA)), sin(deg(CUESTA))
    return BOCA[0] + x, BOCA[1] + y * c - z * s, BOCA[2] + y * s + z * c


def en_rampa(s, z=0.05):
    """Un punto del eje de la rampa, a `s` del arranque y separado `z` de la chapa."""
    a, b = deg(CAE), deg(LADEO)
    return (
        RAMPA[0] + s * cos(a) + z * cos(b) * sin(a),
        RAMPA[1] - z * sin(b),
        RAMPA[2] - s * sin(a) + z * cos(b) * cos(a),
    )


def en_bandeja(x=0.0, y=0.0, z=0.035):
    a = deg(ATRIL)
    return BANDEJA[0] + x, BANDEJA[1] + y * cos(a) - z * sin(a), BANDEJA[2] + y * sin(a) + z * cos(a)


def en_atril(lado, i):
    """Centro del cuarto `i` de la carta en el atril izquierdo (-1) o derecho (1)."""
    a = deg(TUMBA)
    x = lado * REPISA_X + (i - 1.5) * CUARTO
    return x, REPISA_Y + ALTO / 2 * cos(a), REPISA_Z + 0.03 + ALTO / 2 * sin(a)


def mano(rx, rz):
    """La mano del brazo que lanza, en la escena, con el brazo subido `rx` y girado `rz` grados."""
    x, y, z = 0.01, -0.08, -0.38
    a, b, g = deg(rx), deg(rz), deg(MIRA)
    y, z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
    x, y = x * cos(b) - y * sin(b) + 0.24, x * sin(b) + y * cos(b) - 0.02
    return (
        PERSONA[0] + TALLA * (x * cos(g) - y * sin(g)),
        PERSONA[1] + TALLA * (x * sin(g) + y * cos(g)),
        S + TALLA * (z + 0.86),
    )


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    pivote = en_boca(CORTE + 0.005, -0.72)
    t = deg(42)
    escena = dict(
        ranura=tuple(a + b for a, b in zip(en_boca(0, -0.12, 0.15), MAQ)),
        rampa=en_rampa(0.5, 0.04),
        cinta=(0.0, CINTA_Y - 0.2, CINTA_Z),
        trozo=(  # el centro de lo que cuelga
            MAQ[0] + pivote[0] + CUARTO * cos(t) + ALTO / 2 * sin(t),
            MAQ[1] + pivote[1] - 0.02,
            MAQ[2] + pivote[2] - CUARTO * sin(t) + ALTO / 2 * cos(t),
        ),
        entera=(REPISA_X, REPISA_Y, REPISA_Z + 0.32),
        cabe=en_bandeja(-0.05, 0.0, 0.06),
        recorta=en_bandeja(0.4, 0.2, 0.06),
        certifica=(0.0, CINTA_Y - 0.1, BRAZO_Z),
        foco=(0.0, -0.3, 1.2),
    )
    c, s = cos(deg(GIRO)), sin(deg(GIRO))
    return {k: (round(x * c - y * s, 4), round(x * s + y * c, 4), round(z, 4)) for k, (x, y, z) in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


class Claves:
    """Claves por objeto y canal, con los gestos de `maquetas.gestos`. Al aplicarlas, lo que no se mueve aguanta quieto:
    cada espera lleva clave en sus dos extremos y en la primera y la última pose de cada acción."""

    def __init__(self):
        self.d = {}

    def pon(self, ob, campo, *claves):
        self.d.setdefault((ob, campo), {}).update(claves)
        return ob

    def gesto(self, ob, campo, a, b, desde, hasta, previo=0.08, pasa=0.06):
        return self.pon(ob, campo, *valores_gesto(a, b, desde, hasta, previo, pasa))

    def gira(self, ob, a, b, desde, hasta, previo=0.08, pasa=0.06):
        """Como `gesto`, para un giro en grados."""
        desde, hasta = tuple(map(deg, desde)), tuple(map(deg, hasta))
        return self.gesto(ob, "rotation_euler", a, b, desde, hasta, previo, pasa)

    def lanza(self, ob, a, b, desde, hasta, altura):
        return self.pon(ob, "location", *valores_lanza(a, b, desde, hasta, altura))

    def sacude(self, ob, a, b, grados, reposo=Z):
        for f, v in valores_sacude(a, b, grados):
            self.pon(ob, "rotation_euler", (f, tuple(r + deg(g) for r, g in zip(reposo, v))))
        return ob

    def ve(self, ob, *tramos):
        """`ob` (un grupo sin otra escala animada) solo se ve en los intervalos [(primera, última)]."""
        for f in range(1, FIN + 1):
            self.pon(ob, "scale", (f, (1 if any(a <= f <= b for a, b in tramos) else HIDE,) * 3))
        return ob

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        bordes = {f for tramo in ACCIONES.values() for f in tramo}
        for (ob, campo), claves in self.d.items():
            valor, serie = claves[min(claves)], {}
            for f in range(1, FIN + 1):
                valor = serie[f] = claves.get(f, valor)
            # Sobran las poses iguales a sus dos vecinas, salvo los bordes de cada acción.
            hacer[campo](ob, *[
                (f, v) for f, v in serie.items()
                if f in bordes or v != serie.get(f - 1) or v != serie.get(f + 1)
            ])


# Papeles ---------------------------------------------------------------------------------------------


def chapa(par, contorno, grueso, color, pos=Z, nombre="Papel"):
    """Lámina plana recortada en el plano (x, y)."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = grueso / 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, y) in zip(sp.points, contorno):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos)


def escrito(par, i, x=0.0):
    """Lo escrito en el cuarto `i` de la carta: banda de color, renglones, y el sello o la firma en las puntas."""
    g = group("Escrito", par, (x, 0, 0.012))
    box(g, (0, 0.215, 0), (CUARTO - 0.02, 0.1, 0.014), TONOS[i], 0.004)
    corre = {0: 0.1, 3: -0.09}.get(i, 0)
    for n, y in enumerate((0.09, -0.03, -0.15)):
        corto = corre and n < 2
        box(g, (corre if corto else 0, y, 0), (0.2 if corto else CUARTO - 0.09, 0.045, 0.01), RENGLON, 0.003)
    if i == 0:
        box(g, (-0.13, 0.03, 0), (0.17, 0.2, 0.012), CARA, 0.004)
        box(g, (-0.13, 0.03, 0.004), (0.12, 0.15, 0.012), AMBAR_CUERPO, 0.004)
    if i == 3:
        cyl(g, (0.13, 0.03, 0.002), 0.095, 0.016, TONOS[3], 0.004, n=28)
        cyl(g, (0.13, 0.03, 0.008), 0.055, 0.016, MARFIL, 0.004, n=24)
    return g


def mitad(par, derecha=False, esquina=False):
    """Media carta, con el borde del corte en zigzag. `esquina`: la marca ámbar de que está recortada."""
    g = group("Media carta", par)
    w, h, n = CUARTO, ALTO / 2, 8
    lado = 1 if derecha else -1  # hacia dónde queda el papel desde el corte
    corte = [(-lado * w + lado * 0.05 * (j % 2), -h + 2 * h * j / n) for j in range(n + 1)]
    chapa(g, corte + [(lado * w, h), (lado * w, -h)], 0.022, MARFIL)
    for j in (0, 1):
        escrito(g, j + (2 if derecha else 0), (j - 0.5) * CUARTO * 0.96 + lado * 0.015)
    if esquina:
        a = 0.36
        chapa(g, [(w - a, h + 0.01), (w + 0.01, h + 0.01), (w + 0.01, h - a)], 0.03, lit(AMBAR, 0.75), (0, 0, 0.032),
              "Esquina ámbar")
        line(g, [(w - a - 0.01, h, 0.05), (w, h - a - 0.01, 0.05)], 0.012, AMBAR_CANTO, "Doblez")
    return g


def postal(par):
    """Postal pequeña: marco marfil, cielo, mar, sol y monte."""
    g = group("Postal", par)
    box(g, Z, (0.68, 0.48, 0.024), MARFIL, 0.008)
    box(g, (0, 0, 0.012), (0.58, 0.38, 0.012), CELESTE, 0.004)
    box(g, (0, -0.13, 0.017), (0.58, 0.12, 0.012), TONOS[1], 0.004)
    chapa(g, [(-0.24, -0.075), (0.16, -0.075), (-0.05, 0.1)], 0.012, violet, (0, 0, 0.019), "Monte")
    cyl(g, (0.17, 0.09, 0.017), 0.065, 0.014, AMBAR_CUERPO, 0.004, n=28)
    return g


# Piezas ----------------------------------------------------------------------------------------------


def piloto(par, pos, r, color):
    """Un piloto apagado con su gemelo encendido encima. Devuelve el encendido."""
    ball(par, pos, r, GRIS, n=28)
    e = group("Piloto encendido", par, pos)
    ball(e, Z, r * 1.08, lit(color, 0.85), n=28)
    for a in (25, 65, 115, 155):  # rayos
        box(e, (r * 1.9 * cos(deg(a)), 0, r * 1.9 * sin(deg(a))), (r * 0.75, 0.035, 0.035), lit(color, 0.85), 0.012,
            (0, -deg(a), 0))
    return e


def hacer_boca(m):
    """Capota, marco que limita el ancho, repisa en cuesta y guillotina. Devuelve la hoja y el marco encendido."""
    b = group("Boca", m, BOCA, (deg(CUESTA), 0, 0))
    box(b, (0, 0.24, 0.13), (1.36, 0.54, 0.56), AMBAR_CANTO, 0.05)
    box(b, (0, -0.036, 0.13), (1.08, 0.02, 0.32), ink, 0.004)
    for s in (-1, 1):
        box(b, (s * (HUECO + 0.07), -0.07, 0.13), (0.13, 0.1, 0.44), brass(), 0.025)
        for z in (0.0, 0.26):
            cyl(b, (s * (HUECO + 0.07), -0.125, z), 0.027, 0.02, brass(rims), 0.005, FRONT, n=16)
        box(b, (s * 0.6, -0.39, -0.02), (0.045, 0.58, 0.07), brass(), 0.014)
    box(b, (0, -0.07, 0.33), (1.31, 0.1, 0.1), brass(), 0.025)
    box(b, (0, -0.39, -0.045), (1.2, 0.58, 0.05), PORCELANA, 0.015)
    for y in (-0.6, -0.44, -0.28):
        cyl(b, (0, y, -0.018), 0.022, 1.1, brass(rims), 0.005, (0, pi / 2, 0), n=16)
    coral = group("Marco encendido", b)
    for s in (-1, 1):
        box(coral, (s * (HUECO + 0.07), -0.13, 0.15), (0.12, 0.03, 0.48), lit(CORAL, 0.8), 0.01)
    box(coral, (0, -0.13, 0.34), (1.3, 0.03, 0.12), lit(CORAL, 0.8), 0.01)
    # Guillotina en voladizo: así la carta pasa por debajo.
    box(b, (0.72, 0.0, 0.45), (0.12, 0.12, 0.86), brass(rims), 0.02)
    box(b, (0.68, -0.38, 0.87), (0.15, 0.86, 0.09), CARA, 0.025)
    line(b, [(0.72, -0.05, 0.62), (0.7, -0.32, 0.83)], 0.022, brass(), "Tirante")
    ball(b, (0.68, -0.79, 0.87), 0.06, brass(), n=20)
    hoja = group("Hoja", b, (CORTE, -0.41, 0.38))
    box(hoja, (0, 0, 0.12), (0.026, 0.64, 0.24), "#e8f1f5", 0.006)
    box(hoja, (0.055, 0, 0.3), (0.17, 0.66, 0.14), brass(), 0.03)
    for y in (-0.2, 0.2):
        cyl(hoja, (0.145, y, 0.3), 0.035, 0.02, brass(rims), 0.006, (0, pi / 2, 0), n=16)
    return hoja, coral


def hacer_maquina(escena):
    """El buzón: cuerpo ámbar abombado sobre zócalo de porcelana, con dos pilotos y un banderín."""
    m = group("Máquina", escena, MAQ)
    for x in (-0.82, 0.82):
        for y in (-0.52, 0.52):
            cyl(m, (x, y, 0.05), 0.1, 0.1, brass(), 0.02, n=28)
    box(m, (0, 0, 0.2), (2.08, 1.46, 0.24), PORCELANA, 0.05)
    box(m, (0, 0, 0.335), (2.04, 1.42, 0.04), brass(), 0.012)
    box(m, (0, 0, 0.93), (2.0, 1.4, 1.18), AMBAR_CUERPO, 0.03)
    cyl(m, (0, 0, 1.5), 0.7, 2.0, AMBAR_CUERPO, 0.03, (0, pi / 2, 0), n=96)
    for x in (-0.985, 0.985):  # cantos de los costados
        ring(m, (x, 0, 1.5), 0.7, 0.028, brass(), a0=0, a1=pi, rot=(pi / 2, 0, pi / 2))
        for y in (-0.7, 0.7):
            cyl(m, (x, y, 0.93), 0.028, 1.16, brass(), 0.006, n=16)
    box(m, (0, 0, 1.5), (2.02, 1.41, 0.035), AMBAR_CANTO, 0.01)
    # Frente: puerta de recogida con un sobre dibujado, tirador y bisagras; rejilla.
    box(m, (0.42, -0.705, 0.72), (0.98, 0.04, 0.58), AMBAR_CANTO, 0.02)
    box(m, (0.42, -0.722, 0.72), (0.9, 0.04, 0.5), PORCELANA, 0.025)
    box(m, (0.42, -0.745, 0.74), (0.42, 0.02, 0.28), CARA, 0.012)
    box(m, (0.42, -0.755, 0.74), (0.37, 0.02, 0.23), MARFIL, 0.01)
    line(m, [(0.25, -0.77, 0.84), (0.42, -0.77, 0.72), (0.59, -0.77, 0.84)], 0.013, CARA, "Solapa")
    cyl(m, (0.79, -0.76, 0.72), 0.045, 0.05, brass(), 0.012, FRONT, n=24)
    for z in (0.55, 0.89):
        cyl(m, (-0.05, -0.745, z), 0.03, 0.12, brass(), 0.008, n=16)
    for n in range(4):
        box(m, (-0.55, -0.705, 0.55 + n * 0.09), (0.56, 0.025, 0.04), CARA, 0.01)
    # Salida de la rampa, en el costado derecho.
    y = RAMPA[1] - MAQ[1]
    box(m, (1.0, y, 1.27), (0.06, 0.92, 0.5), brass(), 0.03)
    box(m, (1.025, y, 1.27), (0.03, 0.8, 0.38), ink, 0.02)
    hoja, coral = hacer_boca(m)
    # Remate: dos pilotos y el banderín del costado.
    box(m, (0.32, 0, 2.21), (0.86, 0.34, 0.09), brass(), 0.03)
    menta = piloto(m, (0.1, 0, 2.38), 0.14, MENTA)
    ambar = piloto(m, (0.56, 0, 2.38), 0.14, AMBAR)
    bandera = group("Banderín", m, (-1.05, -0.1, 1.55))
    cyl(bandera, Z, 0.06, 0.08, brass(), 0.012, (0, pi / 2, 0), n=24)
    box(bandera, (-0.01, 0, 0.32), (0.035, 0.05, 0.64), brass(rims), 0.01)
    box(bandera, (-0.01, -0.15, 0.55), (0.035, 0.3, 0.2), CELESTE, 0.012)
    return m, hoja, coral, menta, ambar, bandera


def hacer_rampa(escena):
    """La rampa, ladeada hacia quien mira, y su bandeja. Devuelve la bandeja."""
    r = group("Rampa", escena, RAMPA, (deg(LADEO), deg(CAE), 0))
    box(r, (LARGO / 2, 0, -0.02), (LARGO, 0.78, 0.05), PORCELANA, 0.015)
    for y in (-0.4, 0.4):
        box(r, (LARGO / 2, y, 0.02), (LARGO + 0.04, 0.05, 0.13), brass(), 0.018)
    for x in (0.22, 0.55, 0.88):  # flechas de bajada
        for s in (-1, 1):
            box(r, (x, s * 0.075, 0.008), (0.24, 0.06, 0.012), AMBAR_CUERPO, 0.004, (0, 0, -s * deg(45)))
    x, y, z = en_rampa(0.75, -0.06)
    cyl(escena, (x, y, (z + S) / 2), 0.045, z - S, brass(rims), 0.01, n=20)
    cyl(escena, (x, y, S + 0.02), 0.13, 0.04, GRIS_2, 0.012, n=32)
    x, y, z = BANDEJA
    cyl(escena, (x, y + 0.05, (z + S) / 2 - 0.025), 0.06, z - S - 0.05, brass(rims), 0.01, n=20)
    cyl(escena, (x, y + 0.05, S + 0.025), 0.24, 0.05, GRIS_2, 0.015, n=40)
    b = group("Bandeja", escena, BANDEJA, (deg(ATRIL), 0, 0))
    box(b, (0, 0, -0.02), (1.24, 0.78, 0.05), PORCELANA, 0.02)
    box(b, (0, 0, 0.004), (1.1, 0.64, 0.012), GRIS, 0.004)
    box(b, (0, -0.4, 0.03), (1.28, 0.05, 0.15), brass(), 0.018)
    box(b, (0, 0.4, 0.02), (1.28, 0.05, 0.12), brass(), 0.018)
    box(b, (0.63, 0, 0.03), (0.05, 0.8, 0.15), brass(), 0.018)
    return b


def hacer_brazo(escena, lado):
    """Brazo telescópico de una torre. Devuelve (hombro, tramos, mano); la mano apunta al centro."""
    hombro = group("Hombro", escena, (lado * CARA_T, CINTA_Y, BRAZO_Z), (0, 0, pi if lado > 0 else 0))
    cyl(hombro, (0.03, 0, 0), 0.125, 0.1, brass(), 0.02, (0, pi / 2, 0), n=32)
    cyl(hombro, (0.1, 0, 0), 0.1, 0.16, CELESTE, 0.015, (0, pi / 2, 0), n=32)
    tramos = []
    for n, r in enumerate((0.1, 0.088, 0.076, 0.064)):
        t = group("Tramo", hombro, (-0.04, 0, 0))
        cyl(t, Z, r, 0.42, CELESTE if n % 2 else "#8cc0f0", 0.01, (0, pi / 2, 0), n=28)
        cyl(t, (0.19, 0, 0), r + 0.012, 0.04, brass(), 0.01, (0, pi / 2, 0), n=28)
        tramos.append(t)
    m = group("Mano", hombro, (0.15, -0.055, 0))
    cyl(m, (0.02, 0.03, 0), 0.105, 0.1, brass(), 0.02, (0, pi / 2, 0), n=28)
    box(m, (0.16, 0, 0), (0.22, 0.1, 0.28), PORCELANA, 0.045)
    for n in range(4):
        box(m, (0.33, 0.012, 0.099 - n * 0.066), (0.2, 0.075, 0.06), PORCELANA, 0.026)
    box(m, (0.2, 0, 0.17), (0.17, 0.085, 0.07), PORCELANA, 0.03, (0, deg(-28), 0))
    return hombro, tramos, m


def hacer_torre(escena, lado):
    """Torre con su piloto y, detrás, el atril de la carta entera. Devuelve las luces celeste y menta."""
    t = group("Torre", escena, (lado * TORRE, CINTA_Y, S))
    box(t, (0, 0, 0.05), (0.54, 0.52, 0.1), CARA, 0.025)
    box(t, (0, 0, 0.51), (0.46, 0.46, 0.88), PORCELANA, 0.045)
    box(t, (0, 0, 0.97), (0.52, 0.52, 0.07), brass(), 0.022)
    box(t, (0, 0, 1.03), (0.4, 0.4, 0.07), AMBAR_CUERPO, 0.025)
    cyl(t, (0, -0.235, 0.52), 0.145, 0.03, brass(), 0.01, FRONT, n=40)
    cyl(t, (0, -0.25, 0.52), 0.115, 0.03, GRIS_2, 0.01, FRONT, n=36)
    for n in range(3):
        box(t, (0, -0.232, 0.17 + n * 0.06), (0.26, 0.02, 0.03), CARA, 0.008)
    luces = []
    for color in (CELESTE, MENTA):
        e = group("Luz de la torre", t, (0, -0.262, 0.52))
        cyl(e, Z, 0.118, 0.03, lit(color, 0.85), 0.01, FRONT, n=36)
        luces.append(e)
    # Atril: labio, tope y dos patas que siguen por detrás como respaldo.
    x, y, z = lado * REPISA_X, REPISA_Y, REPISA_Z
    box(escena, (x, y - 0.01, z), (2.12, 0.12, 0.04), brass(), 0.014)
    box(escena, (x, y - 0.06, z + 0.03), (2.12, 0.02, 0.06), brass(), 0.008)
    for px in (x - 0.8, x + 0.8):
        line(escena, [(px, y + 0.16, S), (px, y + 0.06, z), (px, y + 0.13, z + 0.3)], 0.026, brass(rims), "Pata")
    return luces


def hacer_cinta(escena):
    """La cinta con sus listones y el tubo que trae el correo de la máquina. Devuelve los listones."""
    box(escena, (0, CINTA_Y, CINTA_Z - 0.065), (3.6, 0.46, 0.11), ink, 0.02)
    for s in (-1, 1):
        box(escena, (0, CINTA_Y + s * 0.255, CINTA_Z - 0.075), (3.6, 0.05, 0.17), AMBAR_CUERPO, 0.018)
        box(escena, (s * 0.9, CINTA_Y, S + 0.03), (0.16, 0.44, 0.08), GRIS_2, 0.015)
    for n in range(9):
        cyl(escena, (-1.6 + n * 0.4, CINTA_Y - 0.285, CINTA_Z - 0.075), 0.045, 0.02, brass(rims), 0.006, FRONT, n=20)
    listones = group("Listones", escena, (0, CINTA_Y, CINTA_Z - 0.008))
    for n in range(14):  # el primero espera dentro de la torre
        box(listones, (-1.96 + n * PASO, 0, 0), (0.075, 0.45, 0.014), "#4b6a80", 0.004)
    line(escena, [(-1.2, 0.1, 0.62), (-1.2, -0.35, 0.62), (-1.55, -0.95, 0.66), (-2.0, -1.2, 0.66),
                  (-2.0, -1.55, 0.66)], 0.07, CELESTE, "Tubo", soft=True)
    return listones


def cajita(par, i):
    """Cajita de cartón con precinto celeste y tantos puntos como su orden. Devuelve (caja, tapa)."""
    g = group("Cajita", par)
    c = CAJA
    box(g, (0, 0, c / 2 - 0.01), (c, c, c - 0.02), CARTON, 0.02)
    box(g, (0, 0, c - 0.021), (c - 0.06, c - 0.06, 0.012), ink, 0.004)
    box(g, (0, -c / 2 - 0.002, c - 0.09), (0.085, 0.012, 0.14), CELESTE, 0.004)
    for n in range(i + 1):
        ball(g, ((n - i / 2) * 0.072, -c / 2 - 0.004, 0.08), 0.026, CARA, n=14)
    tapa = group("Tapa", g, (0, c / 2, c - 0.01))
    box(tapa, (0, -c / 2, 0.012), (c + 0.02, c + 0.02, 0.03), CARTON_2, 0.01)
    box(tapa, (0, -c / 2 - 0.004, 0.03), (0.085, c + 0.03, 0.012), CELESTE, 0.004)
    return g, tapa


def hacer_persona(escena):
    """Persona de correos: uniforme azul y gorra con visera. Los brazos giran en el hombro."""
    raiz = group("Persona de correos", escena, (*PERSONA, S))
    g = group("Cuerpo", raiz, Z, (0, 0, deg(MIRA)), TALLA)
    for s in (-1, 1):
        cyl(g, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(g, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
    cyl(g, (0, 0, 0.68), 0.22, 0.46, UNIFORME, 0.08, top=0.18)
    ring(g, (0, 0, 0.55), 0.212, 0.018, AMBAR_CUERPO)
    brazos = []
    for s in (-1, 1):
        b = group("Brazo", g, (s * 0.24, -0.02, 0.86))
        cyl(b, (0, -0.02, -0.18), 0.065, 0.38, UNIFORME, 0.03, (deg(-14), deg(-8 * s), 0))
        ball(b, (s * 0.01, -0.08, -0.38), 0.075, PIEL)
        brazos.append(b)
    cyl(g, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", g, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.17), (0.212, 0.175, 0.19), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.13), (0.024, 0.014, 0.034), ink)
    cyl(n, (0, 0.03, 0.34), 0.19, 0.12, UNIFORME, 0.03, (deg(-8), 0, 0), n=40, top=0.225)
    cyl(n, (0, 0.03, 0.295), 0.196, 0.04, AMBAR_CUERPO, 0.01, (deg(-8), 0, 0), n=40)
    cyl(n, (0, -0.1, 0.29), 0.14, 0.022, CARA, 0.008, (deg(-8), 0, 0), n=32)
    ball(n, (0, -0.18, 0.36), 0.032, brass(), n=16)
    return raiz, brazos, n


def hacer_entorno(escena):
    """Báscula con paquete, dos sacas y un rollo de precinto. Devuelve la aguja y las sacas."""
    b = group("Báscula", escena, (1.35, 1.75, S))
    box(b, (0, 0, 0.14), (0.62, 0.5, 0.28), GRIS_2, 0.05)
    cyl(b, (0, 0, 0.62), 0.045, 0.74, brass(rims), 0.01, n=20)
    cyl(b, (0, -0.02, 1.0), 0.27, 0.12, PORCELANA, 0.03, FRONT, n=56)
    ring(b, (0, -0.085, 1.0), 0.25, 0.022, brass(), rot=FRONT)
    for n in range(7):
        a = deg(-30 + n * 40)
        box(b, (0.19 * cos(a), -0.085, 1.0 + 0.19 * sin(a)), (0.05, 0.01, 0.016), CARA, 0.003, (0, -a, 0))
    aguja = group("Aguja", b, (0, -0.1, 1.0))
    box(aguja, (0, 0, 0.07), (0.026, 0.014, 0.19), CARA, 0.005)
    cyl(aguja, Z, 0.035, 0.03, brass(), 0.008, FRONT, n=20)
    cyl(b, (0, 0, 1.27), 0.03, 0.1, brass(rims), 0.006, n=16)
    cyl(b, (0, 0, 1.33), 0.31, 0.045, brass(), 0.015, n=56)
    box(b, (0, 0, 1.465), (0.36, 0.3, 0.22), CARTON, 0.02, (0, 0, deg(14)))
    box(b, (0, 0, 1.468), (0.065, 0.306, 0.226), CELESTE, 0.01, (0, 0, deg(14)))
    sacas = []
    for x, y, r, h in ((-2.2, 0.95, 0.36, 0.72), (-1.75, 1.6, 0.4, 0.85)):
        s = group("Saca", escena, (x, y, S))
        cyl(s, (0, 0, h * 0.42), r, h * 0.84, LINO, 0.12, n=40, top=r * 0.84)
        cyl(s, (0, 0, h * 0.93), r * 0.5, h * 0.22, LINO, 0.03, n=36, top=r * 0.72)
        ring(s, (0, 0, h * 0.85), r * 0.55, 0.026, brass())
        box(s, (0, -r * 0.93, h * 0.42), (r * 0.8, 0.03, r * 0.55), LINO_2, 0.012)
        box(s, (0.03, 0, h * 1.08), (0.3, 0.03, 0.26), MARFIL, 0.008, (0, deg(16), deg(10)))
        box(s, (-0.08, 0.05, h * 1.06), (0.28, 0.03, 0.24), CELESTE, 0.008, (0, deg(-14), 0))
        sacas.append(s)
    p = group("Precinto", escena, (2.55, -0.55, S + 0.2), (0, 0, deg(20)))
    cyl(p, Z, 0.2, 0.12, CELESTE, 0.012, FRONT, n=48)
    cyl(p, Z, 0.125, 0.132, CARTON, 0.008, FRONT, n=40)
    cyl(p, Z, 0.095, 0.14, ink, 0.006, FRONT, n=36)
    box(p, (0.12, 0, -0.193), (0.24, 0.115, 0.012), CELESTE, 0.004)
    return aguja, sacas


# Movimiento ------------------------------------------------------------------------------------------


def traga(k, m, a, b, fuerza=0.12):
    """La máquina se aplasta (a + 2), se estira (a + 4) y se asienta en `b`."""
    chata, alta = (1 + fuerza / 2, 1 + fuerza / 3, 1 - fuerza), (1 - fuerza / 5, 1 - fuerza / 5, 1 + fuerza / 3)
    for f0, f1, v0, v1 in ((a, a + 2, (1, 1, 1), chata), (a + 2, a + 4, chata, alta), (a + 4, b, alta, (1, 1, 1))):
        k.gesto(m, "scale", f0, f1, v0, v1, 0, 0)


def dispara(k, ob, a, b, desde):
    """`ob` sale de la máquina, baja la rampa acelerando, en `b` cae en la bandeja y da un botecito."""
    n = b - 1 - a
    for i in range(n + 1):
        k.pon(ob, "location", (a + i, en_rampa(desde + (LARGO - 0.25 - desde) * (i / n) ** 1.4)))
    k.pon(ob, "location", (b, en_bandeja()), (b + 1, en_bandeja(0, 0.02, 0.11)), (b + 2, en_bandeja()))
    k.pon(ob, "rotation_euler", (a, (deg(LADEO), deg(CAE), 0)), (b, (deg(ATRIL), 0, 0)))


def lanzamiento(k, brazo, papel, a, suelta, llega, medio, destino):
    """El brazo echa atrás el `papel`, cogido por su punta izquierda, y lo lanza: en `llega` está en la repisa."""
    for f, v in valores_gesto(a, a + 6, (-112, 0, 14), (-78, 0, 14), 0.75, 0.3):
        k.pon(brazo, "rotation_euler", (f, tuple(map(deg, v))))
        if f <= suelta:
            x, y, z = mano(v[0], v[2])
            sitio = (x + medio - MAQ[0], y - 0.08 - MAQ[1], z + 0.06 - MAQ[2])
            k.pon(papel, "location", (f, sitio))
    k.lanza(papel, suelta, llega, sitio, destino, 0.22)
    k.gira(papel, suelta, llega, (72, 0, 0), (CUESTA, 0, 0), 0, 0)


def empuja(k, raiz, brazo, papel, claves):
    """La persona lleva la carta larga por su punta izquierda: en cada pose, la mano está donde está la punta."""
    for f, y in claves:
        sitio = en_boca(CUARTO, y)
        k.pon(papel, "location", (f, sitio))
        meta = (sitio[0] - 2 * CUARTO - 0.05 + MAQ[0], sitio[1] + MAQ[1], sitio[2] + MAQ[2])
        sube = min(range(-120, -39), key=lambda g: abs(mano(g, 14)[2] - meta[2]))
        x, y, _ = mano(sube, 14)
        salto = 0.03 * (f % 2) if 44 < f < 51 else 0  # pasitos
        k.pon(brazo, "rotation_euler", (f, (deg(sube), 0, deg(14))))
        k.pon(raiz, "location", (f, (PERSONA[0] + meta[0] - x, PERSONA[1] + meta[1] - y, S + salto)))
    return k.d[raiz, "location"][f], k.d[brazo, "rotation_euler"][f]


def build(parent, cfg):
    k = Claves()
    base(parent, 3.1, "#33475a", AMBAR_CUERPO)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    cyl(escena, (0, 0, S - 0.02), 2.62, 0.04, GRIS, 0.012, n=128, name="Suelo")
    ring(escena, (0, 0, S + 0.001), 2.52, 0.012, brass(gold))
    m, hoja, coral, menta, ambar, bandera = hacer_maquina(escena)
    bandeja = hacer_rampa(escena)
    listones = hacer_cinta(escena)
    luces = [hacer_torre(escena, s) for s in (-1, 1)]
    brazos = [hacer_brazo(escena, s) for s in (-1, 1)]
    raiz, (libre, lanza), cabeza = hacer_persona(escena)
    aguja, sacas = hacer_entorno(escena)
    pie, quieto = (*PERSONA, S), (0, 0, 0)
    al_papel, a_la_boca = (-8, 0, 6), (6, 0, 14)

    def tiembla(a):
        """Lo que se mueve alrededor cuando la máquina traga."""
        k.sacude(bandera, a, a + 5, (14, 0, 0))
        k.sacude(aguja, a, a + 5, (0, 38, 0))
        for s, g in zip(sacas, (3, -3)):
            k.sacude(s, a, a + 5, (0, g, 0))

    # ---- cabe: la postal entra y sale disparada ----
    ida = postal(k.ve(group("Postal de ida", m), (1, 18)))
    lanzamiento(k, lanza, ida, 1, 4, 10, 0.31, en_boca(0, TOPE))
    k.pon(ida, "location", (11, en_boca(0, TOPE + 0.03, 0.09)), (12, en_boca(0, TOPE)))
    k.gesto(ida, "location", 14, 18, en_boca(0, TOPE), en_boca(0, 0.42), 0.12, 0)
    k.gira(lanza, 8, 13, (-78, 0, 14), quieto, 0, 0.08)
    k.gira(cabeza, 1, 7, al_papel, a_la_boca, 0, 0.1)
    traga(k, m, 18, 23)
    tiembla(18)
    traga(k, m, 24, 31, 0.14)
    dispara(k, postal(k.ve(group("Postal de salida", escena), (28, 40))), 28, 32, -0.4)
    k.sacude(bandeja, 32, 37, (3, 0, 0), (deg(ATRIL), 0, 0))
    k.gira(cabeza, 27, 32, a_la_boca, (-4, 0, 34), 0, 0.1)
    k.gira(libre, 30, 36, quieto, (-160, 0, -10), 0.05, 0.08)
    k.lanza(raiz, 31, 35, pie, pie, 0.1)

    # ---- recorta: la carta larga no cabe ----
    k.pon(libre, "rotation_euler", (41, Z))
    k.pon(cabeza, "rotation_euler", (41, tuple(map(deg, al_papel))))
    carta = group("Carta larga", k.ve(group("Carta visible", m), (41, 60)), Z, (deg(CUESTA), 0, 0))
    box(carta, Z, (4 * CUARTO, ALTO, 0.022), MARFIL, 0.006)
    for i in range(4):
        escrito(carta, i, (i - 1.5) * CUARTO)
    # Centrada en `CUARTO`, su primera mitad queda justo delante del hueco y la otra, fuera del marco. Pasa por debajo
    # de la guillotina: toma impulso hacia atrás, sube por la repisa, choca, rebota y se queda contra el marco.
    carrera = [(41, -1.02), (42, -1.05), (43, -1.1), (44, -1.12)]
    carrera += [(44 + n, -1.12 + (TOPE + 1.12) * (n / 7) ** 1.6) for n in range(1, 8)]
    carrera += [(52, -0.54), (53, -0.58), (54, -0.48), (55, TOPE)]
    cerca, brazo_en = empuja(k, raiz, lanza, carta, carrera)
    k.gira(cabeza, 42, 48, al_papel, a_la_boca, 0, 0.1)
    k.gesto(raiz, "location", 56, 61, cerca, pie, 0, 0)
    k.gesto(lanza, "rotation_euler", 56, 61, brazo_en, quieto, 0, 0.08)
    k.ve(coral, (51, 60))
    k.sacude(m, 51, 55, (-1.6, 0, 0))
    k.sacude(bandera, 51, 55, (12, 0, 0))
    # La guillotina toma altura, cae (corta en 61) y vuelve a subir.
    alta, tope, corte = ((CORTE, -0.41, z) for z in (0.38, 0.46, 0.0))
    k.gesto(hoja, "location", 56, 58, alta, tope, 0, 0)
    k.pon(hoja, "location", (59, (CORTE, -0.41, 0.4)), (60, (CORTE, -0.41, 0.23)), (61, corte), (62, corte))
    k.gesto(hoja, "location", 63, 68, corte, alta, 0, 0.06)
    k.gira(cabeza, 56, 60, a_la_boca, (-10, 0, 26), 0, 0.1)
    k.gira(libre, 57, 62, quieto, (-150, 0, 28), 0.05, 0.06)  # se lleva la mano a la gorra
    # Lo que sobra gira por su esquina, cogido por una pinza, y queda colgando a la vista.
    x, y, z = pivote = en_boca(CORTE + 0.005, -0.72)
    pinza = k.ve(group("Pinza", m, (x + 0.03, y - 0.03, z)), (61, 86))
    box(pinza, Z, (0.13, 0.1, 0.13), brass(), 0.025)
    caida = group("Caída", k.ve(group("Trozo que sobra", m, pivote), (61, 86)))
    plano = group("Plano", caida)
    mitad(group("Desde la esquina", plano, (CUARTO, ALTO / 2, 0)), derecha=True)
    k.gira(plano, 61, 65, (CUESTA, 0, 0), (90, 0, 0), 0, 0)
    k.gira(caida, 61, 68, quieto, (0, 42, 0), 0, 0.3)
    # La mitad que cabe entra, y sale con la esquina ámbar.
    corta = mitad(k.ve(group("Mitad que cabe", m), (61, 73)))
    corta.rotation_euler = (deg(CUESTA), 0, 0)
    k.gesto(corta, "location", 69, 73, en_boca(0, TOPE), en_boca(0, 0.42), 0.1, 0)
    traga(k, m, 73, 79)
    tiembla(73)
    k.sacude(caida, 73, 80, (0, 7, 0), (0, deg(42), 0))
    dispara(k, mitad(k.ve(group("Mitad recortada", escena), (76, 86)), esquina=True), 76, 80, -0.6)
    k.sacude(bandeja, 80, 84, (3, 0, 0), (deg(ATRIL), 0, 0))
    k.gira(cabeza, 75, 80, (-10, 0, 26), (-2, 0, 36), 0, 0.1)
    k.ve(menta, (32, 40), (138, FIN))
    k.ve(ambar, (80, 86))

    # ---- certifica: el apretón de manos y las cuatro cajitas ----
    k.pon(cabeza, "rotation_euler", (87, (0, 0, deg(-42))))
    k.pon(libre, "rotation_euler", (87, Z))
    for lado, (hombro, tramos, mano_) in zip((-1, 1), brazos):
        partes = [(t, (-0.04, 0, 0), SALE * (n + 1) / 4) for n, t in enumerate(tramos)]
        partes.append((mano_, (0.15, -0.055, 0), SALE))
        for ob, dentro, tira in partes:
            fuera = (dentro[0] + tira, *dentro[1:])
            k.gesto(ob, "location", 87, 94, dentro, fuera, 0.03, 0.04)
            k.gesto(ob, "location", 101, 107, fuera, dentro, 0.02, 0)
        k.gesto(mano_, "scale", 87, 94, (0.7, 0.7, 0.7), (1.3, 1.3, 1.3), 0, 0.04)  # recogida, estorba menos
        k.gesto(mano_, "scale", 101, 107, (1.3, 1.3, 1.3), (0.7, 0.7, 0.7), 0, 0)
        # Cada hombro gira en su propio eje: como miran en sentido contrario, las manos suben y bajan juntas.
        k.sacude(hombro, 94, 100, (0, 5, 0), (0, 0, pi if lado > 0 else 0))
    for celeste, verde in luces:
        k.ve(celeste, (94, 137))
        k.ve(verde, (138, FIN))
    k.sacude(bandera, 95, 100, (14, 0, 0))
    for turno, i in enumerate((3, 2, 1, 0)):  # abre la fila la cajita de la derecha
        xi, xd = CAJAS[i], CAJAS[i] + VIAJE
        brota, mete, viaja, saca = 101 + turno, 105 + 2 * turno, 119 + turno, 131 + turno
        g, tapa = cajita(k.ve(group("Cajita visible", escena), (brota, FIN)), i)
        k.gesto(g, "scale", brota, brota + 4, (0.3, 0.3, 0.3), (1, 1, 1), 0, 0.12)
        k.gesto(g, "location", viaja, viaja + 9, (xi, CINTA_Y, CINTA_Z), (xd, CINTA_Y, CINTA_Z), 0.02, 0.02)
        k.gira(tapa, mete + 3, mete + 7, (-150, 0, 0), quieto, 0, 0)
        k.gira(tapa, saca - 1, saca + 2, quieto, (-150, 0, 0), 0, 0)
        # El cuarto de carta: atril izquierdo, dentro de su cajita y atril derecho.
        h = group("Cuarto", k.ve(group("Cuarto visible", escena), (87, mete + 4), (saca, FIN)), Z, (deg(TUMBA), 0, 0))
        box(h, Z, (CUARTO, ALTO, 0.022), MARFIL, 0.004)
        escrito(h, i)
        chico, grande, hondo = (0.5, 0.5, 0.5), (1, 1, 1), CINTA_Z + 0.17
        k.lanza(h, mete, mete + 4, en_atril(-1, i), (xi, CINTA_Y, hondo), 0.45)
        k.gesto(h, "scale", mete, mete + 3, grande, chico, 0, 0)
        k.lanza(h, saca, saca + 4, (xd, CINTA_Y, hondo), en_atril(1, i), 0.45)
        k.gesto(h, "scale", saca, saca + 4, chico, grande, 0, 0)
    for f, v in valores_gesto(119, 131, 0.0, VIAJE, 0, 0):
        k.pon(listones, "location", (f, (v % PASO, CINTA_Y, CINTA_Z - 0.008)))
    k.gira(cabeza, 119, 130, (0, 0, -42), (0, 0, 14), 0, 0.05)
    k.gira(libre, 131, 137, quieto, (-165, 0, -10), 0.05, 0.08)
    k.gira(lanza, 131, 137, quieto, (-165, 0, 10), 0.05, 0.08)
    k.lanza(raiz, 133, 138, pie, pie, 0.13)

    k.aplica()
    return dict(ACCIONES)
