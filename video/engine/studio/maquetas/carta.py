"""La carta: la petición de la empresa llega por la ranura, se lee, se contesta y la respuesta sale por donde vino.

Un pupitre de nogal con tapete verde botella, inclinado hacia la cámara, y encima una carta enorme: sobre kraft y hoja
marfil de tres tercios. Al fondo, un murete de porcelana con una ranura de buzón de latón y su tapa abatible. A la
derecha, en la parte llana del escritorio, el tintero con la pluma gigante, una taza, el flexo y una planta. No hay
letras ni cifras: los papeles llevan renglones y las fichas, cuentas de latón.

- `llega`: el sobre asoma por la ranura, cae al tapete y bota; se abre la solapa, la carta plegada sale, se pone de pie
  apoyada en el sobre y se despliega. El flexo gira hacia ella.
- `lee`: los tres bloques de renglones salen en relieve, uno por etapa, y a cada uno cae una ficha marfil de canto
  celeste que se planta delante, en fila. El flexo las sigue.
- `contesta`: la carta recibida está tumbada a la izquierda y hay una hoja en blanco. La pluma sale del tintero y
  escribe tres renglones gruesos; al acabar vuelve al tintero, la hoja bota y el tintero tiembla.
- `envia`: la hoja escrita se pliega en tres, entra en un sobre menta, cae el sello de latón y el sobre sale en arco
  por la ranura. El flexo lo sigue.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  llega     1 se abre la tapa de la ranura, asoma el sobre (2-5), cae al tapete (9) y bota       reposo 12-13
           14 se abre la solapa (17); la carta plegada sale por la boca y se pone de pie (21)    reposo 21-22
           23 la hoja se despliega hacia arriba (28) y el flexo gira hacia ella                  reposo 29-32
  lee      33 sale el bloque de arriba (38); cae la primera ficha (golpea en 39)                 reposo 41-43
           44 sale el bloque del medio (48); cae la segunda ficha (49)                           reposo 51-53
           54 sale el bloque de abajo (58); cae la tercera (59) y las otras dos dan un bote      reposo 61-64
  contesta 65 la pluma sale del tintero, vuela a la hoja y escribe el primer renglón (70-73)     reposo 73-75
           76 vuelve al margen y escribe el segundo (78-82)                                      reposo 82-84
           85 escribe el tercero (87-90); la pluma vuelve al tintero, que tiembla, y la hoja bota reposo 93-96
  envia    97 la hoja se pliega en tres (101) y cae el sobre menta, abierto (golpea en 101)      reposo 105-106
          107 la carta entra en el sobre (111), la solapa se cierra (112) y cae el sello (113)   reposo 115-116
          117 se abre la ranura, el sobre toma impulso, vuela (119-123) y entra; el flexo lo sigue reposo 125-128
"""

from math import atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.4, -14, 22)
ACCIONES = dict(llega=[1, 32], lee=[33, 64], contesta=[65, 96], envia=[97, 128])
# El sobre asomado y en el aire, la solapa de canto, la hoja a medio desplegar, cada ficha en lo alto, la pluma en sus
# arcos, el sobre menta y el sello en lo alto, y el sobre menta camino de la ranura.
EXTREMOS = [5, 7, 15, 20, 25, 35, 46, 56, 68, 77, 91, 98, 110, 121]
# El sobre, posado; la carta, de pie y desplegada; el bloque de arriba, fuera; las fichas, plantadas; los renglones,
# escritos; el sobre menta, posado.
LATE_ANCHORS = {"sobre": 12, "llega": 12, "hoja": 29, "lee": 38, "fichas": 61, "contesta": 82, "envia": 103}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "sobre": (-1.3, -0.1482, 1.4068),  # el sobre kraft, a la izquierda de su solapa (12-64)
    "hoja": (-0.4433, 0.2864, 2.2943),  # el centro de la carta, de pie (21-64; desplegada desde 29)
    "ranura": (-0.52, 1.42, 3.03),  # la tapa de la ranura (siempre)
    "pluma": (2.1275, -1.0364, 1.8829),  # las barbas de la pluma, en el tintero (1-66 y 93-128)
    "fichas": (-0.52, -1.1856, 1.4077),  # la ficha del medio (51-64); las tres, desde 61
    "llega": (-1.22, -0.7283, 1.2183),  # el tapete, al pie del sobre recién caído (12-34; luego caen ahí las fichas)
    "lee": (-0.458, 0.0513, 2.8277),  # el bloque de arriba, en relieve (38-64)
    "contesta": (0.14, -0.5989, 1.273),  # el renglón del medio de la respuesta (82-100); la hoja, desde 65
    "envia": (0.14, -0.0633, 1.4691),  # el sello, en el sobre menta (115-118); el sobre, posado de 103 a 118
    "foco": (-0.4, -0.1, 1.75),  # sobre el centro del tapete
}

S, T = 0.35, 0.85  # tapa de la peana y tablero del escritorio
RADIO = 2.93  # la peana, para dejar un 4 % de aire a los lados con esta cámara
FIN = ACCIONES["envia"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"
OCULTO, UNO = (HIDE,) * 3, (1.0, 1.0, 1.0)

TAPETE, KRAFT, KRAFT_2, KRAFT_3 = "#2f5d4a", "#c69a5d", "#b08348", "#9a6f3a"
MARFIL, MARFIL_2, RENGLON, TINTA = "#f7efdc", "#e9dcc0", "#6f7f9c", "#2f4f8f"
NOGAL, NOGAL_2, NOGAL_3 = "#7a5138", "#93654a", "#573725"
MENTA_2, LATON_2, SUELO, BOMBILLA = "#2fb89f", "#efbd6a", "#d9c3a0", "#ffe2a3"
HOJA_1, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# El pupitre: su grupo nace en el canto bajo del tapete y sube hacia el fondo; z es la normal del tapete.
INCLINA = 18.0
PUPITRE = (-0.52, -1.42, T + 0.07)
LARGO, MEDIO = 2.75, 1.8
ARRIBA = (0.0, sin(deg(INCLINA)), cos(deg(INCLINA)))  # la vertical del mundo, vista desde el tapete
SA, SF, SG = 2.1, 1.3, 0.07  # sobre: ancho, fondo y grueso
HA, HT, HG = 1.7, 0.5, 0.014  # hoja: ancho, alto de cada tercio y grueso
PASO = HG + 0.03  # lo que separa dos tercios plegados
PIE = 65.0  # la hoja de pie: 7 grados echada atrás
MURO = 1.52  # cara de delante del murete
BOCA = (PUPITRE[0], MURO - 0.064, 3.03)  # frente de la ranura
ABRE = -86.0  # la tapa de la ranura, levantada
FLEXO, TINTERO, TAZA, PLANTA = (1.84, 0.66, T), (1.86, -0.9, T), (1.6, -0.1, T), (2.1, 1.12, T)
CODO = (-sin(deg(20)), 0.0, 0.12 + cos(deg(20)))
CABEZA = (CODO[0] + 0.8 * sin(deg(50)), CODO[2] + 0.8 * cos(deg(50)))  # rótula de la pantalla: (delante, alto)
EN_TINTERO = (TINTERO[0], TINTERO[1], T + 0.1)
QUIETA, ESCRIBE = (8.0, 16.0, 0.0), (12.0, 30.0, 0.0)  # la pluma, en el tintero y al escribir

# Sitios en el pupitre.
POSADO, GOLPE_K = (0.0, 1.72, 0.003), (0.0, 1.96, 0.003)  # canto de arriba del sobre kraft: en reposo y al caer
BROTA = (0.0, 1.74, 0.1)  # pie de la carta, en la boca del sobre
FICHAS = tuple((x, 0.25, 0.011) for x in (-0.72, 0.0, 0.72))
PILA = (-1.08, 1.3)  # centro de la carta recibida, tumbada a la izquierda
RESPUESTA = (0.66, 0.14, 0.012)  # pie de la hoja nueva
MENTA = (0.66, 2.3, 0.003)  # canto de arriba del sobre menta
SELLO = (0.0, -0.84, SG + 0.03)  # en el sobre menta, sobre la punta de la solapa cerrada
TRAZOS = ((2, 70, 73), (1, 78, 82), (0, 87, 90))  # (tercio, primera pose, última) de cada renglón


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def mundo(p):
    """Un punto del pupitre, en la maqueta."""
    y, z = gira(p[1:], INCLINA)
    return p[0] + PUPITRE[0], y + PUPITRE[1], z + PUPITRE[2]


def al_pupitre(p):
    y, z = gira((p[1] - PUPITRE[1], p[2] - PUPITRE[2]), -INCLINA)
    return p[0] - PUPITRE[0], y, z


def en_alto(p, d):
    """El punto del pupitre que queda `d` por encima de `p` en la vertical del mundo."""
    return suma(p, tuple(d * v for v in ARRIBA))


def en_hoja(p, pie, levanta, giro):
    """Un punto de una hoja (x, a lo alto, hacia fuera) levantada `levanta` grados y girada `giro`, en el pupitre."""
    y, z = gira(p[1:], levanta)
    return suma((*gira((p[0], y), giro), z), pie)


def mira(p):
    """(giro, cabeceo) del flexo para alumbrar el punto `p` del mundo."""
    dx, dy = p[0] - FLEXO[0], p[1] - FLEXO[1]
    return degrees(atan2(dy, dx)) % 360, degrees(atan2(T + CABEZA[1] - p[2], hypot(dx, dy) - CABEZA[0]))


def renglon(k, t):
    """Punto del renglón del tercio `k` de la respuesta, en el mundo; `t` va de 0 (margen) a 1."""
    return mundo(suma(RESPUESTA, (-0.65 + 1.3 * t, (k + 0.5) * HT, (PASO if k == 1 else 0) + 0.026)))


SALE = al_pupitre((BOCA[0], BOCA[1], BOCA[2] - SG / 2))  # canto de un sobre que pasa por la ranura
EN_PILA = (PILA[0] - SF / 2, PILA[1], 0.0)  # el sobre kraft, girado un cuarto de vuelta
CARTA_EN_PILA = suma((PILA[0], PILA[1], SG + 0.052), (*gira((0, -HT / 2), 97), 0))
HOJA_DE_PIE = (0.0, 1.5 * HT, 0.0)


class Canal:
    """Valor de un campo en cada pose (los giros, en grados). Lo que escribe un tramo dura hasta que otro lo cambia."""

    def __init__(self, valor):
        self.v = [valor] * (FIN + 2)

    def pon(self, f, valor):
        self.v[f:] = [valor] * (FIN + 2 - f)
        return self

    def serie(self, valores):
        for f, valor in valores:
            self.v[f] = valor
        return self.pon(*valores[-1])

    def gesto(self, a, b, hasta, previo=0.08, pasa=0.06):
        """Retrocede, va, se pasa y se asienta."""
        return self.serie(valores_gesto(a, b, self.v[a], hasta, previo, pasa))

    def va(self, a, b, hasta):
        return self.gesto(a, b, hasta, 0, 0)

    def sacude(self, a, b, cuanto):
        """Temblor que se apaga alrededor del valor que tiene."""
        quieto = self.v[a]
        return self.serie([(f, quieto if f in (a, b) else suma(quieto, g)) for f, g in valores_sacude(a, b, cuanto)])

    def lanza(self, a, b, hasta, altura):
        return self.serie(valores_lanza(a, b, self.v[a], hasta, altura))

    def bote(self, f, alto, eje=(0.0, 0.0, 1.0)):
        """Saltito de tres poses desde donde está."""
        p = self.v[f]
        return self.serie([(f, p), (f + 1, suma(p, tuple(alto * e for e in eje))), (f + 2, p)])

    def graba(self, ob, campo):
        """Clave en las poses que cambian y siempre en la primera y la última de cada acción."""
        v = self.v
        for f in range(1, FIN + 1):
            if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
                key(ob, f, campo, tuple(deg(g) for g in v[f]) if campo == GIRO else v[f])
        return ob


def cae(sitio, forma, a, b, desde, hasta):
    """Caída con golpe: el sitio y la forma de una pieza con el origen en su base. Aparece en la pose `a`."""
    sitios, formas = valores_cae(a, b, desde, hasta)
    sitio.serie(sitios)
    forma.serie(formas)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    de_pie = (BROTA, PIE, CAMERA[2])
    c = cos(deg(QUIETA[0]))
    pluma = (c * sin(deg(QUIETA[1])), -sin(deg(QUIETA[0])), c * cos(deg(QUIETA[1])))  # el eje de la pluma
    salida = dict(
        sobre=mundo((-0.78, 1.36, SG)),
        hoja=mundo(en_hoja(HOJA_DE_PIE, *de_pie)),
        ranura=(BOCA[0], MURO - 0.1, BOCA[2]),
        pluma=suma(EN_TINTERO, tuple(0.98 * v for v in pluma)),
        fichas=mundo(en_alto(FICHAS[1], 0.4)),
        llega=mundo((-0.7, 0.75, SG)),
        lee=mundo(en_hoja((0, 2.5 * HT, 0.3), *de_pie)),
        contesta=renglon(1, 0.5),
        envia=mundo(suma(MENTA, SELLO)),
        foco=(-0.4, -0.1, 1.75),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in salida.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_escritorio(escena):
    """Escritorio de nogal: tablero volado con moldura, dos cuerpos con cajón y tirador, y el cajón del centro."""
    box(escena, (0, -0.01, T - 0.05), (4.8, 3.02, 0.1), NOGAL, 0.03)
    box(escena, (0, -0.01, T - 0.115), (4.7, 2.92, 0.04), NOGAL_3, 0.012)
    for s in (-1, 1):
        box(escena, (s * 1.6, 0.02, S + 0.19), (1.4, 2.78, 0.38), NOGAL_2, 0.03)
        box(escena, (s * 1.6, -1.385, S + 0.2), (1.18, 0.04, 0.27), NOGAL, 0.015)
        cyl(escena, (s * 1.6, -1.42, S + 0.2), 0.05, 0.05, brass(), 0.012, FRONT, n=24)
    box(escena, (0, 1.2, S + 0.18), (1.78, 0.08, 0.36), NOGAL_3, 0.02)
    box(escena, (0, -1.08, T - 0.21), (1.76, 0.5, 0.13), NOGAL, 0.012)
    cyl(escena, (0, -1.345, T - 0.21), 0.04, 0.05, brass(), 0.01, FRONT, n=20)


def hacer_pupitre(escena):
    """La cuña de nogal con el tapete verde botella, su filete de latón y el listón donde apoyan los papeles."""
    g = group("Pupitre", escena, PUPITRE, (deg(INCLINA), 0, 0))
    box(g, (0, LARGO / 2, -0.515), (2 * MEDIO, LARGO, 0.97), NOGAL_2, 0.03)
    box(g, (0, LARGO / 2 + 0.01, -0.0225), (2 * MEDIO - 0.1, LARGO - 0.12, 0.045), TAPETE, 0.012)
    a, b = MEDIO - 0.18, LARGO - 0.18
    line(g, [(-a, 0.2, 0.002), (a, 0.2, 0.002), (a, b, 0.002), (-a, b, 0.002)], 0.01, brass(), closed=True)
    box(g, (0, 0.035, 0.012), (2 * MEDIO - 0.06, 0.09, 0.085), brass(), 0.02)
    for s in (-1, 1):
        cyl(g, (s * (MEDIO - 0.22), 0.03, 0.057), 0.03, 0.012, brass(rims), 0.004, n=16)
        cyl(g, (s * (MEDIO - 0.025), LARGO - 0.03, -0.027), 0.017, 0.012, brass(), 0.004, n=14)
    return g


def hacer_muro(escena):
    """Murete de porcelana con juntas y albardilla, y la ranura: placa de latón, boca oscura y tapa abatible."""
    x = BOCA[0] + 0.12
    box(escena, (x, MURO + 0.16, (S + 3.32) / 2), (3.4, 0.32, 3.32 - S), PORCELANA, 0.03)
    box(escena, (x, MURO + 0.16, 3.36), (3.52, 0.4, 0.08), NIEBLA, 0.025)
    for z in (2.02, 2.42):
        box(escena, (x, MURO - 0.002, z), (3.34, 0.012, 0.022), NIEBLA, 0.004)
    for dx, z, alto in ((-1.1, 2.22, 0.36), (0.0, 2.22, 0.36), (1.1, 2.22, 0.36), (-0.55, 1.84, 0.32),
                        (0.55, 1.84, 0.32), (-1.5, 2.6, 0.32), (1.45, 2.6, 0.32), (1.45, 3.1, 0.36)):
        box(escena, (x + dx, MURO - 0.002, z), (0.022, 0.012, alto), NIEBLA, 0.004)
    box(escena, (BOCA[0], MURO - 0.018, BOCA[2]), (2.7, 0.06, 0.4), brass(), 0.02)
    box(escena, (BOCA[0], MURO - 0.054, BOCA[2]), (2.36, 0.02, 0.2), CARA, 0.006)
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl(escena, (BOCA[0] + sx * 1.27, MURO - 0.052, BOCA[2] + sz * 0.14), 0.03, 0.014, brass(rims), 0.004,
                FRONT, n=16)
    tapa = group("Tapa de la ranura", escena, (BOCA[0], MURO - 0.085, BOCA[2] + 0.13))
    cyl(tapa, Z, 0.022, 2.46, brass(rims), 0.006, (0, pi / 2, 0), n=16)
    box(tapa, (0, 0, -0.125), (2.42, 0.028, 0.25), brass(LATON_2), 0.01)
    box(tapa, (0, -0.018, -0.2), (0.5, 0.02, 0.04), brass(rims), 0.008)
    return tapa


def triangulo(par, sitio, hacia, color, grueso, talla=1.0):
    """Triángulo plano: la base, casi tan ancha como el sobre, en `sitio`; la punta, a 0.62 hacia +y o -y (`hacia`)."""
    plana = group("Plana", par, suma(sitio, (0, hacia * 0.62 / 3 * talla, 0)), (0, 0, hacia * pi / 2),
                  (talla * 0.62 / 0.75, talla * (SA - 0.04) / 0.866, 1))
    cyl(plana, Z, 0.5, grueso, color, 0.004, n=3)


def hacer_sobre(par, nombre, color, color2, pliegue, abajo):
    """Sobre tumbado con el origen en su canto de arriba. La solapa gira en el canto de arriba o, con `abajo`, en
    el de abajo. Devuelve (sobre, solapa)."""
    g = group(nombre, par)
    box(g, (0, -SF / 2, SG / 2), (SA, SF, SG), color, 0.02)
    y, s = (-SF + 0.003, 1) if abajo else (-0.003, -1)
    lejos = -0.04 if abajo else -SF + 0.04
    line(g, [(-SA / 2 + 0.05, lejos, SG + 0.002), (0, y + s * 0.66, SG + 0.002), (SA / 2 - 0.05, lejos, SG + 0.002)],
         0.011, pliegue)
    triangulo(g, (0, y + s * 0.01, SG + 0.001), s, MARFIL_2, 0.006, 0.94)  # el forro, a la vista con la solapa abierta
    solapa = group("Solapa", g, (0, y, SG + 0.006))
    triangulo(solapa, (0, 0, 0.011), s, color2, 0.022)
    return g, solapa


def hacer_hoja(par, nombre):
    """Hoja de tres tercios con bisagras: tumbada, cara arriba y cabecera hacia +y; origen en el centro de su pie.
    Devuelve (hoja, tercios de abajo arriba)."""
    g = group(nombre, par)
    a = group("Tercio de abajo", g)
    b = group("Tercio del medio", a, (0, HT, PASO))
    c = group("Tercio de arriba", b, (0, HT, -PASO))
    for t in (a, b, c):
        box(t, (0, HT / 2, 0), (HA, HT - 0.006, HG), MARFIL, 0.004)
    return g, (a, b, c)


def hacer_bloque(tercio):
    """Bloque de renglones: tarjeta marfil de canto celeste, hundida en la hoja hasta que sale. Solo asoman los
    renglones."""
    q = group("Bloque", tercio, (0, HT / 2, -0.009))
    box(q, (0, 0, 0.003), (1.4, 0.36, 0.014), MARFIL_2, 0.004)
    box(q, (0, 0, -0.004), (1.48, 0.44, 0.016), CELESTE, 0.004)
    for i, largo in enumerate((1.2, 1.2, 0.74)):
        box(q, (-0.6 + largo / 2, 0.11 - i * 0.11, 0.014), (largo, 0.05, 0.016), RENGLON, 0.004)
    return q


def hacer_ficha(par, cuentas, giro):
    """Ficha de pie, vertical en el mundo: tarjeta marfil con canto celeste, cuentas de latón y dos renglones."""
    g = group("Ficha", par, Z, (deg(-INCLINA), 0, 0))
    c = group("De cara", g, Z, (0, 0, deg(giro)))
    box(c, (0, 0, 0.36), (0.56, 0.05, 0.66), MARFIL, 0.02)
    box(c, (0, 0, 0.36), (0.62, 0.03, 0.72), CELESTE, 0.012)
    for k in range(cuentas):
        cyl(c, ((k - (cuentas - 1) / 2) * 0.13, -0.027, 0.54), 0.045, 0.014, brass(), 0.004, FRONT, n=20)
    for z, largo in ((0.37, 0.4), (0.25, 0.28)):
        box(c, (-0.2 + largo / 2, -0.027, z), (largo, 0.012, 0.05), RENGLON, 0.004)
    return g


def hacer_flexo(escena):
    """Flexo de dos brazos: pie de porcelana, brazos y rótulas de latón, y pantalla celeste con su bombilla.
    La pantalla mira a +x. Devuelve (pie, cabeza)."""
    g = group("Flexo", escena, FLEXO)
    cyl(g, (0, 0, 0.04), 0.3, 0.08, PORCELANA, 0.03, n=48)
    ring(g, (0, 0, 0.082), 0.2, 0.012, brass())
    cyl(g, (0.19, 0, 0.09), 0.04, 0.03, CARA, 0.008, n=16)
    ball(g, (0, 0, 0.12), 0.07, brass(), n=20)
    a = group("Brazo bajo", g, (0, 0, 0.12), (0, deg(-20), 0))
    cyl(a, (0, 0, 0.5), 0.032, 1.0, brass(), 0.008, n=16)
    b = group("Brazo alto", g, CODO, (0, deg(50), 0))
    ball(b, Z, 0.065, brass(rims), n=20)
    cyl(b, (0, 0, 0.4), 0.028, 0.8, brass(), 0.008, n=16)
    c = group("Cabeza", g, (CABEZA[0], 0, CABEZA[1]))
    ball(c, Z, 0.07, brass(rims), n=20)
    cyl(c, (0.24, 0, 0), 0.1, 0.42, CELESTE, 0.02, (0, pi / 2, 0), n=40, top=0.3)
    ring(c, (0.45, 0, 0), 0.3, 0.016, brass(), rot=(0, pi / 2, 0))
    cyl(c, (0.456, 0, 0), 0.24, 0.02, lit(BOMBILLA, 1.2), 0.006, (0, pi / 2, 0), n=32)
    return g, c


def hacer_tintero(escena):
    """Tintero azul tinta sobre su bandeja, con cuello de latón. Devuelve el grupo, que tiembla."""
    g = group("Tintero", escena, TINTERO)
    box(g, (0, 0, 0.02), (0.64, 0.58, 0.04), NOGAL_3, 0.012)
    cyl(g, (0, 0, 0.2), 0.26, 0.32, TINTA, 0.05, n=40, top=0.2)
    ring(g, (0, 0, 0.12), 0.262, 0.012, brass())
    cyl(g, (0, 0, 0.385), 0.17, 0.06, brass(), 0.015, n=32)
    cyl(g, (0, 0, 0.412), 0.13, 0.012, CARA, 0.003, n=28)
    return g


def hacer_pluma(escena):
    """Pluma gigante con el origen en la punta: plumín oscuro, virola de latón, cañón claro y barbas celestes."""
    g = group("Pluma", escena)
    cyl(g, (0, 0, 0.11), 0.004, 0.22, CARA, 0.001, n=16, top=0.04)
    cyl(g, (0, 0, 0.27), 0.045, 0.1, brass(), 0.012, n=20)
    cyl(g, (0, 0, 0.88), 0.022, 1.14, PORCELANA, 0.006, n=14)
    ball(g, (0, 0, 1.0), (0.17, 0.028, 0.46), CELESTE, n=24)
    ball(g, (-0.03, 0, 0.66), (0.11, 0.024, 0.2), NIEBLA, n=20)
    return g


def hacer_contexto(escena):
    """Taza con plato, sello de mano y planta, en la parte llana del escritorio. Devuelve (taza, mata)."""
    t = group("Taza", escena, TAZA)
    cyl(t, (0, 0, 0.012), 0.17, 0.024, MARFIL, 0.008, n=32)
    cyl(t, (0, 0, 0.11), 0.075, 0.17, MARFIL, 0.02, n=32, top=0.095)
    cyl(t, (0, 0, 0.19), 0.08, 0.014, "#5a3524", 0.004, n=28)
    ring(t, (0.11, 0, 0.11), 0.05, 0.016, MARFIL, rot=FRONT)
    m = group("Sello de mano", escena, (1.46, 0.27, T))
    cyl(m, (0, 0, 0.03), 0.09, 0.06, brass(), 0.012, n=28)
    cyl(m, (0, 0, 0.13), 0.035, 0.16, NOGAL_3, 0.01, n=16)
    ball(m, (0, 0, 0.24), 0.065, NOGAL, n=18)
    p = group("Planta", escena, PLANTA)
    cyl(p, (0, 0, 0.13), 0.13, 0.26, BARRO, 0.025, n=28, top=0.17)
    ring(p, (0, 0, 0.25), 0.168, 0.018, BARRO)
    mata = group("Mata", p, (0, 0, 0.25))
    for i, (giro, incl, alto) in enumerate(((10, 8, 0.74), (80, 20, 0.56), (150, 16, 0.64), (225, 22, 0.5),
                                            (300, 18, 0.58))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA_1, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA_1 if i % 2 else HOJA_2, n=16)
    return t, mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_kraft(pupitre):
    """El sobre que llega: asoma por la ranura, cae, bota y abre la solapa; después descansa a la izquierda."""
    sobre, solapa = hacer_sobre(pupitre, "Sobre kraft", KRAFT, KRAFT_2, KRAFT_3, False)
    sitio, giro, talla, abre = Canal(SALE), Canal((-INCLINA, 0.0, 0.0)), Canal(OCULTO), Canal((0.0, 0.0, 0.0))
    talla.serie([(2, (1, 0.04, 1)), (3, (1, 0.36, 1)), (4, (1, 0.72, 1)), (5, UNO)])
    sitio.lanza(5, 9, GOLPE_K, 0.25).serie([(10, (0.0, 1.86, 0.17)), (11, (0.0, 1.77, 0.07)), (12, POSADO)])
    giro.serie([(6, (-8.0, 0, 0)), (7, (8.0, 0, 0)), (8, (4.0, 0, 0)), (9, (0.0, 0, 0)), (10, (-5.0, 0, 3.0)),
                (11, (2.0, 0, -1.0)), (12, (0.0, 0.0, 0.0))])
    abre.va(14, 17, (-184.0, 0, 0))
    giro.sacude(17, 21, (0, 0, 2.5))
    for canal, valor in ((sitio, EN_PILA), (giro, (0.0, 0.0, 90.0)), (abre, (0.0, 0.0, 0.0))):
        canal.pon(65, valor)
    sitio.graba(sobre, "location")
    giro.graba(sobre, GIRO)
    talla.graba(sobre, "scale")
    abre.graba(solapa, GIRO)


def anima_carta(pupitre, cara):
    """La carta recibida: sale plegada del sobre, se pone de pie, se despliega y adelanta sus bloques de renglones."""
    hoja, tercios = hacer_hoja(pupitre, "Carta")
    sitio, giro, talla = Canal(BROTA), Canal((0.0, 0.0, 0.0)), Canal(OCULTO)
    medio, alto = Canal((180.0, 0, 0)), Canal((-180.0, 0, 0))
    talla.serie([(17, (1, 0.4, 1)), (18, UNO)])
    giro.gesto(18, 21, (PIE, 0.0, cara), 0, 0.12)
    medio.gesto(23, 28, (0.0, 0, 0), 0, 0.06)
    alto.gesto(23, 28, (0.0, 0, 0), 0, 0.06)
    giro.sacude(24, 29, (3.0, 0, 0))
    for a in (34, 44, 54):  # la hoja se estremece cuando sale cada bloque
        giro.sacude(a, a + 4, (-3.0, 0, 0))
    for canal, valor in ((sitio, CARTA_EN_PILA), (giro, (0.0, 0.0, 97.0)), (medio, (180.0, 0, 0)),
                         (alto, (-180.0, 0, 0))):
        canal.pon(65, valor)
    sitio.graba(hoja, "location")
    giro.graba(hoja, GIRO)
    talla.graba(hoja, "scale")
    medio.graba(tercios[1], GIRO)
    alto.graba(tercios[2], GIRO)
    for k, (a, b) in zip((2, 1, 0), ((33, 38), (44, 48), (54, 58))):
        bloque = hacer_bloque(tercios[k])
        dentro = (0.0, HT / 2, -0.009)
        fuera, crece = Canal(dentro).gesto(a, b, (0.0, HT / 2, 0.3), 0.08, 0.1), Canal(UNO).gesto(a, b, (1.3,) * 3)
        fuera.pon(65, dentro).graba(bloque, "location")
        crece.pon(65, UNO).graba(bloque, "scale")


def anima_fichas(pupitre, cara):
    """Las tres fichas caen una por etapa y se plantan en fila; las que ya están dan un bote con cada golpe."""
    for i, (a, b) in enumerate(((35, 41), (46, 51), (56, 61))):
        ficha = hacer_ficha(pupitre, i + 1, cara)
        sitio, forma = Canal(FICHAS[i]), Canal(OCULTO)
        cae(sitio, forma, a, b, en_alto(FICHAS[i], 1.6), FICHAS[i])
        for golpe in (49, 59)[i:]:
            sitio.bote(golpe, 0.12, ARRIBA)
        forma.pon(65, OCULTO)
        sitio.graba(ficha, "location")
        forma.graba(ficha, "scale")


def anima_respuesta(pupitre):
    """La hoja nueva: recibe sus tres renglones, da un bote, se pliega en tres y entra en el sobre menta."""
    hoja, tercios = hacer_hoja(pupitre, "Respuesta")
    sitio, talla = Canal(RESPUESTA), Canal(OCULTO).pon(65, UNO)
    medio, alto = Canal((0.0, 0.0, 0.0)), Canal((0.0, 0.0, 0.0))
    sitio.serie([(90, RESPUESTA), (91, en_alto(RESPUESTA, 0.2)), (92, en_alto(RESPUESTA, 0.05)), (93, RESPUESTA)])
    medio.va(97, 101, (180.0, 0, 0))
    alto.va(97, 101, (-180.0, 0, 0))
    sitio.bote(101, 0.1, ARRIBA)
    boca = MENTA[1] - SF  # la carta plegada sube hasta la boca del sobre y se hunde en ella
    for f, y in ((107, RESPUESTA[1]), (108, RESPUESTA[1] - 0.06), (109, 0.33), (110, 0.78), (111, boca)):
        sitio.serie([(f, (RESPUESTA[0], y, RESPUESTA[2]))])
        talla.serie([(f, (1, min(1, (boca - y) / HT), 1) if y < boca else OCULTO)])
    sitio.graba(hoja, "location")
    talla.graba(hoja, "scale")
    medio.graba(tercios[1], GIRO)
    alto.graba(tercios[2], GIRO)
    for k, a, b in TRAZOS:
        trazo = group("Renglón", tercios[k], (-0.65, HT / 2, 0))
        box(trazo, (0.65, 0, 0.011), (1.3, 0.13, 0.016), TINTA, 0.006)
        crece = Canal(OCULTO).serie([(f, (max(0.03, (f - a) / (b - a)), 1, 1)) for f in range(a, b + 1)])
        crece.graba(trazo, "scale")


def anima_menta(pupitre):
    """El sobre de la respuesta: cae abierto, cierra la solapa, recibe el sello y sale volando por la ranura."""
    sobre, solapa = hacer_sobre(pupitre, "Sobre menta", mint, MENTA_2, MENTA_2, True)
    sello = group("Sello de lacre", sobre, SELLO)
    cyl(sello, (0, 0, 0.03), 0.19, 0.06, brass(), 0.02, n=40)
    ring(sello, (0, 0, 0.06), 0.13, 0.014, brass(LATON_2))
    box(sello, (0, 0, 0.064), (0.13, 0.04, 0.012), brass(LATON_2), 0.005, (0, 0, deg(45)))
    sitio, giro, talla = Canal(MENTA), Canal((0.0, 0.0, 0.0)), Canal(OCULTO)
    abre, cuelga, forma = Canal((105.0, 0.0, 0.0)), Canal(SELLO), Canal(OCULTO)
    cae(sitio, talla, 98, 103, en_alto(MENTA, 1.6), MENTA)
    abre.sacude(101, 105, (8.0, 0, 0))
    abre.gesto(109, 112, (0.0, 0, 0), 0.08, 0)
    cae(cuelga, forma, 110, 115, suma(SELLO, tuple(1.4 * v for v in ARRIBA)), SELLO)
    sitio.bote(113, 0.1, ARRIBA)
    sitio.va(117, 119, suma(MENTA, (0, -0.12, 0))).lanza(119, 123, SALE, 0.45)
    giro.serie([(118, (3.0, 0, 0)), (119, (5.0, 0, 0)), (120, (12.0, 0, 0)), (121, (6.0, 0, 0)), (122, (-8.0, 0, 0)),
                (123, (-INCLINA, 0, 0))])
    talla.serie([(124, (1, 0.45, 1)), (125, OCULTO)])
    sitio.graba(sobre, "location")
    giro.graba(sobre, GIRO)
    talla.graba(sobre, "scale")
    abre.graba(solapa, GIRO)
    cuelga.graba(sello, "location")
    forma.graba(sello, "scale")


def anima_pluma(escena):
    """La pluma sale del tintero, escribe los tres renglones y vuelve; el tintero tiembla al acabar."""
    pluma, tintero = hacer_pluma(escena), hacer_tintero(escena)
    sobre = suma(EN_TINTERO, (0, 0, 0.58))
    sitio, giro = Canal(EN_TINTERO), Canal(QUIETA)
    giro.serie([(66, (8.0, 6.0, 0.0))]).va(66, 69, ESCRIBE)
    sitio.serie([(66, suma(EN_TINTERO, (0, 0, -0.03)))]).va(66, 67, sobre).lanza(67, 70, renglon(2, 0), 0.3)
    for i, (k, a, b) in enumerate(TRAZOS):
        if i:
            sitio.lanza(a - 2, a, renglon(k, 0), 0.25)
        sitio.serie([(f, renglon(k, (f - a) / (b - a))) for f in range(a, b + 1)])
    sitio.lanza(90, 92, sobre, 0.4).va(92, 93, EN_TINTERO)
    giro.va(90, 93, QUIETA)
    sitio.graba(pluma, "location")
    giro.graba(pluma, GIRO)
    tiembla, salta = Canal((0.0, 0.0, 0.0)).sacude(89, 93, (0, 7.0, 0)), Canal(TINTERO)
    salta.serie([(90, suma(TINTERO, (0, 0, 0.08))), (91, TINTERO), (92, suma(TINTERO, (0, 0, 0.03))), (93, TINTERO)])
    tiembla.graba(tintero, GIRO)
    salta.graba(tintero, "location")


def anima_flexo(escena, cara):
    """El flexo mira a la ranura, a la carta, a cada ficha, a la respuesta y al sobre que se va."""
    pie, cabeza = hacer_flexo(escena)
    ranura = mira((BOCA[0], MURO - 0.1, BOCA[2]))
    carta = mira(mundo(en_hoja(HOJA_DE_PIE, BROTA, PIE, cara)))
    hoja, menta = mira(renglon(1, 0.5)), mira(mundo(suma(MENTA, (0, -SF / 2, SG))))
    giro, cabeceo = Canal((0.0, 0.0, ranura[0])), Canal((0.0, ranura[1], 0.0))

    def a(inicio, fin, donde):
        giro.gesto(inicio, fin, (0.0, 0.0, donde[0]), 0.06, 0.08)
        cabeceo.gesto(inicio, fin, (0.0, donde[1], 0.0), 0.06, 0.08)

    cabeceo.sacude(8, 12, (0, 9.0, 0))
    a(24, 29, carta)
    for i, tramo in enumerate(((34, 40), (45, 50), (55, 60))):
        a(*tramo, mira(mundo(en_alto(FICHAS[i], 0.5))))
    for canal, valor in ((giro, (0.0, 0.0, hoja[0])), (cabeceo, (0.0, hoja[1], 0.0))):
        canal.pon(65, valor)
    for inicio in (69, 78, 88):  # sigue a la pluma con un cabeceo en cada renglón
        cabeceo.sacude(inicio, inicio + 4, (0, 6.0, 0))
    a(99, 104, menta)
    cabeceo.sacude(111, 115, (0, 6.0, 0))
    a(119, 125, ranura)
    giro.graba(pie, GIRO)
    cabeceo.graba(cabeza, GIRO)


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    escena = group("Escena", parent)
    cyl(escena, (0, 0, S + 0.004), 2.47, 0.012, SUELO, 0.004, n=112)
    cara = cfg.get("angle", CAMERA[2])
    hacer_escritorio(escena)
    pupitre = hacer_pupitre(escena)
    tapa = hacer_muro(escena)
    taza, mata = hacer_contexto(escena)
    anima_kraft(pupitre)
    anima_carta(pupitre, cara)
    anima_fichas(pupitre, cara)
    anima_respuesta(pupitre)
    anima_menta(pupitre)
    anima_pluma(escena)
    anima_flexo(escena, cara)
    # La tapa de la ranura se levanta para dejar pasar cada sobre y se cierra de golpe.
    abre = Canal((0.0, 0.0, 0.0)).gesto(1, 3, (ABRE, 0, 0), 0, 0.1).va(6, 8, (0.0, 0, 0))
    abre.serie([(9, (-14.0, 0, 0)), (10, (0.0, 0, 0))]).gesto(117, 119, (ABRE, 0, 0), 0, 0.1).va(124, 125, (0.0, 0, 0))
    abre.graba(tapa, GIRO)
    # Reacciones: la taza salta con cada golpe y la planta se cimbrea un poco después.
    salta, mece = Canal(TAZA), Canal((0.0, 0.0, 0.0))
    for golpe in (9, 39, 49, 59, 90, 101, 113):
        salta.bote(golpe, 0.09)
    for inicio in (8, 24, 37, 47, 57, 89, 100, 111, 121):
        mece.sacude(inicio, inicio + 4, (3.0, 5.0, 0))
    salta.graba(taza, "location")
    mece.graba(mata, GIRO)
    return dict(ACCIONES)
