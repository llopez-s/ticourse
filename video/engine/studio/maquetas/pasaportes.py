"""El control de pasaportes, en porcelana, azul marino y latón (analogía, «imagen · no es el Consorcio»).

Una garita con mostrador. A la izquierda, un carrusel con seis sellos de mango distinto; en el centro, un atril con el
pasaporte gigante; a la derecha, la barrera. Delante, tumbado boca abajo, el libro de leyes: un cordón lo une a la
anilla del mostrador. Quien te pide el pasaporte puede hacerlo porque una ley se lo encarga, no porque le apetezca.

- `seis`: la agente pulsa el botón, sube el carrusel, brotan los seis sellos y, al girarlo, quedan dos encendidos
  delante. Son las seis bases jurídicas; la administración usa sobre todo esas dos.
- `pide`: llega el viajero, la agente tiende la mano y él abre el pasaporte. El globo de feria, el capricho, se suelta
  y se va; la barrera sigue bajada.
- `ley`: (sigue) la agente señala el pasaporte y tira del cordón; el libro se levanta, se apoya en el mostrador y todo
  se ilumina en menta. Uno de los dos sellos encendidos deja su marca, sube la barrera y el viajero pasa.
- `interes`: (corte) otro turno: la barrera está abierta, el libro vuelve a estar tumbado y la página, sin sellar. La
  agente prueba con otro sello, el del rombo violeta: golpea dos veces y no deja marca. Lo devuelve a su sitio, la
  barrera cae y la luz pasa a coral.

ETAPAS (pose en que empieza cada una; todas acaban quietas, en la pose anterior a la siguiente)
  seis      1 pulsa el botón (5) y sube el carrusel (6-11), 13 reposo
           15 brotan los seis sellos, uno tras otro (15, 17, 18, 20, 21 y 23), 27 reposo
           29 empuja el plato (31), que da media vuelta; se encienden los dos de delante (36), 39 reposo
  pide     41 llega el viajero con la maleta (para en 51), 55 reposo
           57 la agente tiende la mano; el pasaporte se apoya en el atril (62) y se abre (67), 69 reposo
           71 el globo da un tirón y se suelta (74); el viajero empuja la barrera, que no cede (78), 84 reposo
  ley      86 la agente señala el pasaporte con dos toques (90 y 93), 96 reposo
           98 tira de la anilla; el libro se levanta y golpea el mostrador (106), que se ilumina, 110 reposo
          112 coge el sello encendido y golpea (116); sube la barrera (117-120) y el viajero pasa, 124 reposo
  interes 126 gira el carrusel y coge el sello del rombo (133), 137 reposo
          139 golpea (143), no hay marca; golpea otra vez (147), tampoco, 150 reposo
          152 devuelve el sello (157), cae la barrera (159) y la luz pasa a coral, 164 reposo

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, amber, ball, base, box, brass, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims, spin,
    violet, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.0, 1.05, 18, 20)
ACCIONES = dict(seis=[1, 40], pide=[41, 85], ley=[86, 125], interes=[126, 165])
# El carrusel arriba, el pasaporte abierto, el libro apoyado, la marca puesta y el rombo en alto sobre la página.
LATE_ANCHORS = {"carrusel": 27, "pasaporte": 67, "libro": 106, "seis": 36, "pide": 67, "ley": 118, "interes": 137}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "carrusel": (-1.5179, -0.8297, 1.65),  # los sellos de la izquierda (desde 27)
    "pasaporte": (0.567, 0.4554, 1.5533),  # la foto de la página derecha (desde 67)
    "libro": (0.7631, -1.1189, 0.86),  # la balanza de la cubierta, con el libro apoyado (106-125)
    "barrera": (2.5165, 0.7335, 1.17),  # el eje del brazo (siempre)
    "seis": (-0.8437, -1.1248, 1.54),  # entre los dos sellos encendidos (36-109)
    "pide": (0.7639, -0.0211, 1.2066),  # el canto del pasaporte abierto (67-165)
    "ley": (0.0475, 0.0802, 1.433),  # la marca (118-125)
    "interes": (-0.7974, -0.0698, 2.16),  # el sello del rombo en alto (136-139 y 150-152)
    "foco": (-0.1926, -0.378, 1.2),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["interes"][1]
ETAPAS = (1, 15, 29, 41, 57, 71, 86, 98, 112, 126, 139, 152)
BORDES = {f for e in ETAPAS for f in (e - 1, e) if f} | {FIN}

MARINO, MARINO_2 = "#1d3f78", "#2b5aa0"
AZUL = "#2c62c4"
CUERO, CUERO_2, NOGAL = "#8a5430", "#a3673b", "#5f3a20"
MARFIL, PAPEL = "#efe1bd", "#f4f1e4"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel
ROSA = "#ee86bd"
E = 1.12  # escala de las personas
TARIMA = 0.26

# Mostrador: lados, frente, trasera y tapa.
MX0, MX1, MY0, MY1, TAPA = -2.0, 1.12, -0.95, 0.42, 1.1
# Carrusel: eje, radio del plato, radio de los sellos, altura que sube y sitio donde la agente coge y deja.
EJE, PLATO_R, SELLO_R, SUBE = (-1.15, -0.2), 0.75, 0.53, 0.22
PLATO_Z = TAPA + 0.02
ALCANCE = 60
BOTON = (-0.5, 0.33)
# Atril: centro de la página abierta, inclinación desde la horizontal y tamaño de cada hoja.
ATRIL, INCL, HOJA_A, HOJA_B = (0.38, 0.12, 1.4), 34, 0.62, 0.8
NORMAL = (0, -sin(deg(INCL)), cos(deg(INCL)))
TUMBA = (deg(INCL - 90), 0, 0)  # de hoja de frente a hoja en el atril
# Libro: centro, medidas (ancho, grueso, alto), apoyo delantero y cabeceo final.
LIBRO_X, LIBRO, LIBRO_Y, LIBRO_CAE = 0.32, (1.25, 0.24, 0.98), -1.463, -20
ANILLA, POLEA = (-0.36, 0.28, TAPA + 0.05), (-0.36, -0.97, TAPA + 0.07)
# Barrera: pie, altura del eje y largo del brazo.
PIE, PIVOTE, BRAZO = (2.62, 0.16), 1.17, 1.48
BRAZO_Y = -0.03
SITIO = (1.52, -0.42)  # donde espera el viajero
AMARRE = (-2.03, -0.36, TAPA + 0.12)  # cornamusa del globo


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
    """Una función de la pose por acción: en cada corte se salta de una a otra. Admite listas de claves o un valor."""
    partes = [curva(*p) if isinstance(p, list) else (lambda f, p=p: p) for p in partes]
    ultimas = [b for _, b in ACCIONES.values()]
    return lambda f: partes[sum(f > b for b in ultimas[:-1])](f)


def temblor(*golpes, forma=(0.6, 1, -0.6, 0.25, 0)):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere con su `forma`."""
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 < len(forma))


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


def en_pagina(x, z, fuera=0.0):
    """Punto de la escena de una coordenada (x, z) del pasaporte abierto, separado `fuera` de la página."""
    return suma(suma(ATRIL, gira((x, 0, z), TUMBA)), NORMAL, fuera)


def hueco(angulo, sube=SUBE):
    """Sitio de un sello en el plato, en la escena."""
    a = deg(angulo)
    return (EJE[0] + SELLO_R * cos(a), EJE[1] + SELLO_R * sin(a), PLATO_Z + 0.03 + sube)


MARCA = (-HOJA_A / 2, -0.03)  # dónde va la marca, en la página izquierda


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.

    carrusel: los sellos de la izquierda (desde 27). pasaporte: la foto de la página derecha (desde 67). libro: la
    balanza de la cubierta, con el libro apoyado (106-125). barrera: el eje del brazo (siempre). seis: entre los dos
    sellos encendidos (36-109). pide: el canto del pasaporte abierto (67-165). ley: la marca (118-125).
    interes: el sello del rombo en alto (136-139 y 150-152)."""
    escena = dict(
        carrusel=suma(hueco(180), (-0.02, -0.12, 0.28)),
        pasaporte=en_pagina(0.3, 0.2, 0.05),
        libro=(LIBRO_X + 0.06, -1.3, 0.86),
        barrera=(PIE[0], BRAZO_Y - 0.05, PIVOTE),
        seis=(EJE[0], hueco(-60)[1] - 0.15, PLATO_Z + SUBE + 0.2),
        pide=en_pagina(0.34, -HOJA_B / 2 - 0.02, 0.05),
        ley=en_pagina(*MARCA, 0.06),
        interes=suma(ROMBO_ALTO, (0, -0.1, 0.46)),
        foco=(-0.3, -0.3, 1.2),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Trayectorias ----------------------------------------------------------------------------------------

sube_plato = curva((5, 0), (6, -0.015), (9, 0.27, "d"), (11, 0.2), (13, SUBE))
sube_remate = curva((7, -0.78), (10, 0.06, "d"), (12, -0.02), (13, 0))
gira_plato = por_accion(
    [(29, 180), (31, 186), (36, 348, "l"), (37, 368, "d"), (39, 360)],
    0,
    [(106, 0), (107, -6), (109, 128, "l"), (110, 120)],
    [(126, 0), (128, 8), (131, -128, "l"), (133, -120)],
)
_bota_plato = temblor((15, -0.012), (17, -0.012), (18, -0.012), (20, -0.012), (21, -0.012), (23, -0.012), (106, 0.03),
                      (157, -0.02))

# El pasaporte: lo lleva el viajero, lo apoya en el atril y empuja la tapa, que cae sola.
APOYA = 62
apoya = curva((58, 0), (APOYA, 1, "a"))
tapa_pasaporte = por_accion(180, [(62, 180), (64, 135, "a"), (67, 0, "a")], 0, 0)
bota_pagina = temblor((62, 0.03), (67, 0.025), (90, 0.03), (93, 0.03), (106, 0.07), (143, 0.03), (147, 0.03),
                      (159, 0.04), forma=(0, 1, 0))

# El libro: de tumbado boca abajo (90) a apoyado en el mostrador (LIBRO_CAE).
cabeceo_libro = por_accion(
    90, 90, [(98, 90), (101, 90), (102, 84), (106, LIBRO_CAE, "a"), (107, -11, "d"), (109, LIBRO_CAE, "a")], 90)


def libro_sitio(f):
    """Origen del libro (canto inferior trasero): gira sobre el canto que toca el suelo."""
    a = cabeceo_libro(f)
    canto = (0, -LIBRO[1], 0) if a >= 0 else Z
    apoyo_ = (LIBRO_X, LIBRO_Y if a >= 0 else LIBRO_Y + LIBRO[1], S)
    return suma(apoyo_, gira(canto, (deg(a), 0, 0)), -1)


def lazo(f):
    """Donde el cordón se cose al libro: arriba, por detrás y a la izquierda."""
    return suma(libro_sitio(f), gira((POLEA[0] - LIBRO_X, 0.01, LIBRO[2] - 0.03), (deg(cabeceo_libro(f)), 0, 0)))


TIRA = (-0.5, 0.42, 1.66)
anilla = por_accion(
    ANILLA, ANILLA,
    [(100, ANILLA), (101, suma(ANILLA, (0, 0, 0.05))), (106, TIRA, "a"), (107, TIRA), (109, ANILLA, "a")], ANILLA)

# La barrera, en grados: 0 bajada, 90 en vertical.
barrera = por_accion(
    0,
    [(76, 0), (78, 3, "a"), (79, -1), (80, 1.5), (81, 0)],
    [(116, 0), (117, 12, "a"), (119, 82, "l"), (120, 92, "d"), (122, 85)],
    [(126, 85), (154, 85), (156, 89), (159, 0, "a"), (160, 11, "d"), (161, 0, "a"), (162, 3), (163, 0, "a")],
)

# Los sellos que salen del plato: base y cabeceo, del hueco a la página y vuelta.
EN_PAGINA = en_pagina(*MARCA, 0.035)
LEY_ALTO = suma(EN_PAGINA, (-0.1, 0.26, 0.3))
EN_ALTO = (-0.78, 0.28, 1.7)
ROMBO_ALTO = EN_ALTO
CASA = hueco(ALCANCE)
_PROBADO = suma(suma(EN_PAGINA, NORMAL, 0.1), (-0.04, 0.12, 0.02))
sello_ley = curva(
    (111, CASA), (112, suma(CASA, (0.02, 0, 0.12))), (113, suma(CASA, (0.16, 0.06, 0.3)), "l"), (115, LEY_ALTO),
    (116, EN_PAGINA, "a"), (117, EN_PAGINA), (119, suma(EN_PAGINA, (-0.3, 0.06, 0.4))),
    (122, suma(EN_ALTO, (0, 0, 0.06))), (123, EN_ALTO))
ladea_ley = curva((111, 0), (113, 10), (115, 16), (116, INCL, "a"), (117, INCL), (119, 8), (123, 0))
sello_rombo = curva(
    (133, CASA), (135, suma(ROMBO_ALTO, (0, 0, 0.02)), "d"), (137, ROMBO_ALTO), (139, ROMBO_ALTO),
    (141, LEY_ALTO), (143, EN_PAGINA, "a"), (144, _PROBADO, "d"), (145, _PROBADO),
    (146, suma(_PROBADO, (0, 0.06, 0.12))), (147, EN_PAGINA, "a"), (148, suma(EN_PAGINA, (-0.2, 0.05, 0.3))),
    (150, EN_ALTO), (152, EN_ALTO), (154, suma(CASA, (0.02, 0, 0.42))), (157, CASA, "a"))
ladea_rombo = curva((133, 0), (135, 12), (137, 0), (139, 0), (141, 10), (143, INCL, "a"), (146, INCL - 10),
                    (147, INCL, "a"), (150, 4), (152, 4), (155, 0))


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada etapa."""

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


def enciende(ob, *tramos, salto=(0.4, 0.85, 1.16, 0.96, 1)):
    """Se ve en los tramos [(primera, última, con salto)]. Con salto, al encenderse crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto de la escena, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel="#be7556", detalle=ice, pantalon=CARA):
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, pantalon, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, pantalon, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            cyl(a, (0, 0, self.HUESO * 0.8), 0.066, 0.035, detalle, 0.01)  # puño
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso, alto, tope=28):
        """Por pose: sitio (x, y), giro e inclinación, punto de la escena al que mira, apertura de piernas y altura."""
        self.sitio, self.giro, self.inclina, self.paso, self.alto = sitio, giro, inclina, paso, alto
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-65, min(65, degrees(atan2(x, -y))))
            return (deg(max(-28, min(tope, degrees(atan2(1.13 - z, sqrt(x * x + y * y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48) + self.alto(f)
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
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x), con el codo hacia fuera."""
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

    def manos(self, gestos, tocas, objetos):
        """Cada mano mezcla su gesto, en coordenadas del cuerpo con x hacia fuera, con lo que toca (0 a 1)."""
        for i in (0, 1):

            def destino(f, i=i):
                x, y, z = gestos[i](f)
                return mezcla(self.punto((x * (-1, 1)[i], y, z), f), objetos[i](f), tocas[i](f))

            self.mano(i, destino)


# Piezas ----------------------------------------------------------------------------------------------


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.8, fondo, ancho), color,
        0.008, (0, -atan2(dz, dx), 0))


def visto(par, x, y, z, k, color, ancho=0.085, fondo=0.016):
    """Marca de visto de frente, centrada en (x, z)."""
    a, b, c = (x - 0.17 * k, z), (x - 0.05 * k, z - 0.12 * k), (x + 0.18 * k, z + 0.14 * k)
    barra(par, a, b, y, ancho * k, fondo, color)
    barra(par, b, c, y, ancho * k, fondo, color)


def cuerda(escena, a, b, r, color):
    """Tramo recto entre dos puntos que se mueven."""
    g = group("Cordón", escena)
    cyl(g, (0, 0, 0.5), r, 1, color, 0.004, n=12)
    graba(g, "location", a)
    graba(g, "rotation_euler", lambda f: rumbo_a(suma(b(f), a(f), -1)))
    graba(g, "scale", lambda f: (1, 1, max(largo(suma(b(f), a(f), -1)), 0.01)))
    return g


def hacer_mostrador(escena):
    """El mostrador, con zócalo, plafones y friso de luz. Devuelve las luces menta y coral y el botón."""
    g = group("Mostrador", escena)
    cx, ancho, cy, fondo = (MX0 + MX1) / 2, MX1 - MX0, (MY0 + MY1) / 2, MY1 - MY0
    box(g, (cx, cy, S + 0.05), (ancho - 0.08, fondo - 0.08, 0.1), ink, 0.02)
    box(g, (cx, cy, (S + 0.08 + TAPA - 0.08) / 2), (ancho - 0.04, fondo - 0.04, TAPA - S - 0.16), MARINO, 0.04)
    box(g, (cx, cy, TAPA - 0.045), (ancho + 0.06, fondo + 0.06, 0.09), PORCELANA, 0.03)
    box(g, (cx, MY0 - 0.026, TAPA - 0.05), (ancho + 0.02, 0.02, 0.028), brass(gold), 0.006)
    for i in range(4):  # plafones de porcelana
        x = MX0 + ancho * (i + 0.5) / 4
        box(g, (x, MY0 + 0.012, 0.69), (ancho / 4 - 0.1, 0.03, 0.4), PORCELANA, 0.012)
        marco(g, x, MY0 - 0.006, 0.69, ancho / 4 - 0.2, 0.3, 0.018, brass(gold), 0.012)
    for k in range(3):  # costado derecho
        box(g, (MX1 - 0.014, MY0 + 0.3 + k * 0.4, 0.69), (0.03, 0.32, 0.4), PORCELANA, 0.012)
    luces = []
    for color in (mint, coral):
        luz = group("Friso encendido", g, (cx, MY0 - 0.012, 0.945))
        box(luz, Z, (ancho - 0.06, 0.04, 0.075), lit(color, 2.2), 0.012)
        box(luz, ((MX1 - cx) - 0.0, 0.66, 0), (0.04, fondo - 0.1, 0.075), lit(color, 2.0), 0.012)
        luces.append(luz)
    box(g, (cx, MY0 + 0.0, 0.945), (ancho - 0.08, 0.04, 0.06), MARINO_2, 0.01)
    # El aro por donde sale el carrusel y el botón que lo llama.
    ring(g, (*EJE, TAPA + 0.004), PLATO_R + 0.035, 0.022, brass(gold))
    cyl(g, (*BOTON, TAPA + 0.012), 0.1, 0.03, CARA, 0.008, n=32)
    boton = group("Botón", g, (*BOTON, TAPA + 0.04))
    cyl(boton, Z, 0.065, 0.06, amber, 0.015, n=32)
    return luces, boton


def hacer_garita(escena):
    """Pared, pilares y tejado de la garita, con estante, reloj y un letrero con un avión. Devuelve las luces."""
    g = group("Garita", escena)
    x0, x1, y = MX0 - 0.02, MX1 - 0.02, 1.16
    cx, ancho = (x0 + x1) / 2, x1 - x0
    box(g, (cx, y, (S + 2.9) / 2), (ancho, 0.07, 2.9 - S), PANTALLA, 0.015)
    for i in range(5):
        box(g, (x0 + 0.06 + i * (ancho - 0.12) / 4, y - 0.04, (S + 2.9) / 2), (0.05, 0.03, 2.9 - S), MARINO_2, 0.01)
    box(g, (cx, y - 0.045, 1.22), (ancho, 0.03, 0.05), brass(gold), 0.01)
    box(g, (cx, 0.78, S + TARIMA / 2), (ancho - 0.1, 0.62, TARIMA), CARA, 0.02)  # tarima de la agente
    for x in (x0 + 0.03, x1 - 0.03):
        for py in (0.42, y):
            cyl(g, (x, py, (S + 2.9) / 2), 0.055, 2.9 - S, PORCELANA, 0.012, n=28)
            for z in (S + 0.05, 1.22, 2.86):
                cyl(g, (x, py, z), 0.075, 0.06, brass(gold), 0.014, n=28)
    # Tejado con faldón, canto de latón y letrero.
    box(g, (cx, 0.74, 2.95), (ancho + 0.22, 1.06, 0.1), PORCELANA, 0.035)
    box(g, (cx, 0.74, 3.02), (ancho + 0.02, 0.86, 0.06), CELESTE, 0.025)
    box(g, (cx, 0.215, 2.83), (ancho + 0.16, 0.05, 0.2), MARINO, 0.018)
    box(g, (cx, 0.187, 2.745), (ancho + 0.14, 0.02, 0.024), brass(gold), 0.006)
    letrero = group("Letrero", g, (cx, 0.15, 2.9))
    box(letrero, Z, (0.92, 0.08, 0.4), PORCELANA, 0.035)
    marco(letrero, 0, -0.04, 0, 0.82, 0.3, 0.018, brass(gold), 0.014)
    avion = group("Avión", letrero, (0, -0.05, 0), (0, deg(-14), 0))
    box(avion, Z, (0.5, 0.024, 0.07), MARINO, 0.012)
    ball(avion, (0.25, 0, 0), (0.07, 0.013, 0.035), MARINO)
    for s in (-1, 1):
        box(avion, (-0.04, 0, s * 0.075), (0.09, 0.02, 0.16), MARINO, 0.008, (0, deg(s * -32), 0))
        box(avion, (-0.23, 0, s * 0.035), (0.05, 0.02, 0.08), MARINO, 0.006, (0, deg(s * -32), 0))
    luces = []
    for s in (-1, 1):
        box(g, (cx + s * 1.0, 0.18, 2.84), (0.86, 0.03, 0.085), CARA, 0.012)
    for color in (mint, coral):
        luz = group("Faldón encendido", g, (cx, 0.168, 2.84))
        for s in (-1, 1):
            box(luz, (s * 1.0, 0, 0), (0.84, 0.03, 0.08), lit(color, 2.4), 0.012)
        luces.append(luz)
    # Fondo: reloj sin cifras y estante con carpetas.
    reloj = (-1.52, y - 0.07, 2.28)
    cyl(g, reloj, 0.22, 0.06, brass(gold), 0.015, FRONT, n=48)
    cyl(g, suma(reloj, (0, -0.028, 0)), 0.185, 0.03, PORCELANA, 0.006, FRONT, n=48)
    for k in range(12):
        a = k * pi / 6
        box(g, (reloj[0] + 0.15 * sin(a), reloj[1] - 0.046, reloj[2] + 0.15 * cos(a)), (0.012, 0.008, 0.035), CARA,
            0.002, (0, a, 0))
    for a, n in ((-58, 0.1), (48, 0.14)):
        box(g, (reloj[0] + n / 2 * sin(deg(a)), reloj[1] - 0.052, reloj[2] + n / 2 * cos(deg(a))), (0.018, 0.01, n),
            MARINO, 0.003, (0, deg(a), 0))
    box(g, (0.62, y - 0.14, 1.96), (0.72, 0.2, 0.04), PORCELANA, 0.01)
    for i, (c, h) in enumerate(((CELESTE, 0.3), (PORCELANA, 0.26), (MARINO_2, 0.32), (CUERO_2, 0.28), (NIEBLA, 0.3))):
        box(g, (0.36 + i * 0.1, y - 0.14, 1.98 + h / 2), (0.08, 0.17, h), c, 0.012)
        box(g, (0.36 + i * 0.1, y - 0.228, 1.98 + h * 0.7), (0.05, 0.01, 0.05), ice if i != 1 else CARA, 0.003)
    return luces


MANGOS = ("esfera", "cono", "aro", "cubo", "cruz", "rombo")
HUECOS = (-60, -120, 0, 60, 120, 180)  # sitio de cada sello en el plato sin girar; los dos primeros, delante
MANGO_Z = 0.47
ROMBO = MANGOS.index("rombo")


def hacer_sello(par, i, pos=Z):
    """Sello con base marino, cuello claro y un mango que no se parece a ningún otro. Devuelve el grupo y su luz."""
    g = group("Sello " + MANGOS[i], par, pos)
    if i in (0, 1, 2):
        cyl(g, (0, 0, 0.05), 0.17, 0.1, MARINO, 0.02, n=40)
        cyl(g, (0, 0, 0.115), 0.14, 0.035, brass(gold), 0.01, n=40)
    else:
        box(g, (0, 0, 0.05), (0.3, 0.3, 0.1), MARINO, 0.02)
        box(g, (0, 0, 0.115), (0.24, 0.24, 0.035), brass(gold), 0.01)
    cyl(g, (0, 0, 0.23), 0.06, 0.22, PORCELANA, 0.012, n=28, top=0.045)
    cyl(g, (0, 0, 0.335), 0.07, 0.03, brass(gold), 0.01, n=28)

    def mango(par_, color, k=1.0):
        if i == 0:
            ball(par_, (0, 0, MANGO_Z), 0.145 * k, color)
        elif i == 1:
            cyl(par_, (0, 0, MANGO_Z), 0.155 * k, 0.28 * k, color, 0.015, n=36, top=0.02)
        elif i == 2:
            ring(par_, (0, 0, MANGO_Z), 0.1, 0.045 * k, color, rot=FRONT)
        elif i == 3:
            box(par_, (0, 0, MANGO_Z - 0.01), (0.23 * k,) * 3, color, 0.03)
        elif i == 4:
            box(par_, (0, 0, MANGO_Z), (0.3 * k, 0.1 * k, 0.1 * k), color, 0.025)
            box(par_, (0, 0, MANGO_Z), (0.1 * k, 0.1 * k, 0.28 * k), color, 0.025)
        else:
            box(par_, (0, 0, MANGO_Z + 0.02), (0.2 * k, 0.15 * k, 0.2 * k), color, 0.02, (0, deg(45), 0))

    mango(g, (CELESTE, MARFIL, PORCELANA, CUERO_2, NIEBLA, violet)[i])
    luz = None
    if i < 2:
        luz = group("Sello encendido", g)
        mango(luz, lit(mint, 1.7), 1.06)
        ring(luz, (0, 0, 0.05), 0.19, 0.024, lit(mint, 2.2))
    return g, luz


def hacer_carrusel(escena):
    """Plato giratorio con su columna, remate y seis sellos. Anima la subida, el brote y los giros."""
    subida = group("Carrusel", escena, (*EJE, PLATO_Z))
    cyl(subida, (0, 0, -0.2), 0.3, 0.36, brass(gold), 0.02, n=48)
    for k in range(3):
        cyl(subida, (0, 0, -0.07 - k * 0.07), 0.32, 0.02, CARA, 0.005, n=48)
    graba(subida, "location", lambda f: (*EJE, PLATO_Z + sube_plato(f) + _bota_plato(f)))
    plato = group("Plato", subida)
    graba(plato, "rotation_euler", lambda f: (0, 0, deg(gira_plato(f))))
    cyl(plato, (0, 0, -0.02), PLATO_R, 0.07, PORCELANA, 0.025, n=96)
    cyl(plato, (0, 0, 0.018), PLATO_R - 0.06, 0.02, MARINO, 0.006, n=96)
    ring(plato, (0, 0, -0.02), PLATO_R + 0.002, 0.014, brass(gold))
    for k in range(24):
        a = k * pi / 12
        ball(plato, ((PLATO_R - 0.03) * cos(a), (PLATO_R - 0.03) * sin(a), 0.016), 0.016, brass(gold), n=10)
    remate = group("Columna", plato)
    cyl(remate, (0, 0, 0.36), 0.075, 0.72, brass(gold), 0.015, n=36, top=0.055)
    for z in (0.06, 0.64):
        cyl(remate, (0, 0, z), 0.12, 0.05, PORCELANA, 0.015, n=36)
    ball(remate, (0, 0, 0.78), 0.105, AZUL)
    ring(remate, (0, 0, 0.78), 0.108, 0.014, brass(gold))
    graba(remate, "location", lambda f: (0, 0, sube_remate(f)))
    brota = (15, 17, 18, 20, 21, 23)
    fuera = {0: (112, 125), ROMBO: (134, 156)}  # mientras lo lleva la agente
    for i, (a, nace) in enumerate(zip(HUECOS, brota)):
        sitio = (SELLO_R * cos(deg(a)), SELLO_R * sin(deg(a)), 0.03)
        cyl(plato, suma(sitio, (0, 0, -0.004)), 0.2, 0.012, CARA, 0.004, n=32)
        ring(plato, suma(sitio, (0, 0, 0.002)), 0.2, 0.011, brass(gold))
        g, luz = hacer_sello(plato, i, sitio)
        g.rotation_euler = (0, 0, deg(a - ALCANCE))
        ini, fin = fuera.get(i, (FIN + 1, FIN + 1))
        tramos = [(nace, ini - 1, True)] + ([(fin + 1, FIN, False)] if fin < FIN else [])
        enciende(g, *tramos)
        if luz:
            enciende(luz, (36, FIN, True), salto=(1.12, 1.18, 1))
    return subida


def globo(par, x, y, z):
    """Globo de meridianos en latón, de frente: el adorno de la cubierta y del atril."""
    c = group("Globo de latón", par, (x, y, z))
    ring(c, Z, 0.16, 0.014, brass(gold), rot=FRONT)
    for k in (0.35, 0.75):
        h = group("Meridiano", c, Z, Z, (k, 1, 1))
        ring(h, Z, 0.16, 0.012, brass(gold), rot=FRONT)
    for dz, w in ((0, 0.32), (0.08, 0.27), (-0.08, 0.27)):
        box(c, (0, 0, dz), (w, 0.012, 0.014), brass(gold), 0.003)
    return c


def hacer_atril(escena):
    """Atril de nogal con canto de latón y su marco de luz. Devuelve el grupo que bota y las luces."""
    g = group("Atril", escena)
    ancho, alto = 2 * HOJA_A + 0.1, HOJA_B + 0.08
    t = group("Tablero", g, suma(ATRIL, NORMAL, -0.06), TUMBA)
    box(t, Z, (ancho, 0.05, alto), CUERO, 0.02)
    marco(t, 0, 0.0, 0, ancho - 0.02, alto - 0.02, 0.03, brass(gold), 0.06)
    for s in (-1, 1):  # el sitio de cada hoja, repujado en el cuero
        box(t, (s * HOJA_A / 2, -0.026, 0), (HOJA_A - 0.06, 0.008, HOJA_B - 0.08), CUERO_2, 0.003)
        marco(t, s * HOJA_A / 2, -0.028, 0, HOJA_A - 0.16, HOJA_B - 0.18, 0.014, brass(gold), 0.008)
    globo(t, 0, -0.03, 0)
    box(t, (0, -0.05, -alto / 2 + 0.005), (ancho - 0.1, 0.1, 0.03), brass(gold), 0.01)
    for s in (-1, 1):
        box(g, (ATRIL[0] + s * 0.5, ATRIL[1] + 0.17, TAPA + 0.14), (0.07, 0.07, 0.3), CUERO_2, 0.015)
        box(g, (ATRIL[0] + s * 0.5, ATRIL[1], TAPA + 0.02), (0.1, 0.5, 0.04), CUERO, 0.012)
    luces = []
    for color in (mint, coral):
        luz = group("Atril encendido", t)
        marco(luz, 0, -0.012, 0, ancho + 0.01, alto + 0.01, 0.045, lit(color, 2.3), 0.05)
        luces.append(luz)
    return luces


def silueta(par, x, y, z, k, color):
    cyl(par, (x, y, z + 0.1 * k), 0.07 * k, 0.012, color, 0.003, FRONT, n=28)
    cyl(par, (x, y, z - 0.07 * k), 0.12 * k, 0.012, color, 0.003, FRONT, n=32)
    box(par, (x, y, z - 0.13 * k), (0.24 * k, 0.012, 0.1 * k), color, 0.004)


def hacer_pasaporte(escena):
    """El pasaporte, de frente y con el lomo en el origen. Devuelve el grupo, la tapa y la marca."""
    g = group("Pasaporte", escena)
    a, b = HOJA_A, HOJA_B

    def hoja(par, s, y):
        box(par, (s * a / 2, y + 0.05, 0), (a, 0.03, b), MARINO, 0.012)
        box(par, (s * (a / 2 - 0.01), y + 0.0175, 0), (a - 0.03, 0.035, b - 0.05), PAPEL, 0.008)
        for sx, sz in ((0.94, 1), (0.94, -1)):  # cantoneras
            box(par, (s * a * sx, y + 0.05, sz * (b / 2 - 0.035)), (0.08, 0.036, 0.08), brass(gold), 0.01)

    # Página derecha: foto y renglones.
    hoja(g, 1, -0.035)
    y = -0.041
    box(g, (0.29, y, 0.12), (0.38, 0.012, 0.42), CELESTE, 0.006)
    silueta(g, 0.29, y - 0.01, 0.12, 1.35, MARINO)
    for k, w in enumerate((0.46, 0.34, 0.42)):
        box(g, (0.07 + w / 2, y, -0.17 - k * 0.075), (w, 0.01, 0.032), rims, 0.003)
    # Página izquierda, pegada a la tapa: un aro vacío espera la marca.
    tapa = group("Tapa", g, (0, -0.035, 0))
    hoja(tapa, -1, 0.0)
    x, z = MARCA
    y = -0.006
    for k in range(12):
        t = k * pi / 6
        ring(tapa, (x, y, z), 0.2, 0.009, rims, a0=t, a1=t + pi / 11, rot=FRONT)
    for k, w in enumerate((0.44, 0.3)):
        box(tapa, (-0.07 - w / 2, y, 0.31 - k * 0.06), (w, 0.01, 0.028), rims, 0.003)
    # Cubierta: globo de meridianos en latón, sin escudo de ningún país.
    c = globo(tapa, -a / 2, 0.07, 0.06)
    box(c, (0, 0, -0.32), (0.28, 0.012, 0.03), brass(gold), 0.004)
    marca = group("Marca", tapa, (x, -0.014, z))
    ring(marca, Z, 0.2, 0.03, OSCURO, rot=FRONT)
    visto(marca, 0, -0.004, 0, 0.82, OSCURO, 0.11, 0.018)
    return g, tapa, marca


def hacer_libro(escena):
    """El libro de leyes: cubiertas de cuero, cantos de latón, nervios en el lomo y una balanza en la cubierta."""
    g = group("Libro de leyes", escena)
    w, t, h = LIBRO
    box(g, (0.01, -t / 2, h / 2), (w - 0.06, t - 0.08, h - 0.07), MARFIL, 0.012)
    for k in range(5):  # cantos de las hojas
        box(g, (0.02, -0.055 - k * 0.033, h / 2), (w - 0.05, 0.006, h - 0.06), CUERO_2, 0.002)
    for y in (-0.02, -t + 0.02):
        box(g, (0, y, h / 2), (w, 0.04, h), CUERO, 0.016)
    box(g, (-w / 2 + 0.03, -t / 2, h / 2), (0.06, t, h), CUERO, 0.016)
    for z in (0.16, 0.38, 0.6, 0.82):
        box(g, (-w / 2 + 0.1, -t / 2, z), (0.22, t + 0.022, 0.045), brass(gold), 0.012)
    for y, s in ((-t - 0.002, -1), (0.002, 1)):
        for sx, sz in ((1, 1), (1, -1)):
            box(g, (sx * (w / 2 - 0.075), y, h / 2 + sz * (h / 2 - 0.075)), (0.16, 0.026, 0.16), brass(gold), 0.02)
        marco(g, 0.09, y, h / 2, w - 0.42, h - 0.22, 0.02, brass(gold), 0.016)
    b = group("Balanza", g, (0.09, -t - 0.012, h / 2 - 0.02))
    box(b, (0, 0, 0.02), (0.035, 0.026, 0.5), brass(gold), 0.008)
    box(b, (0, 0, -0.24), (0.26, 0.026, 0.045), brass(gold), 0.01)
    box(b, (0, 0, 0.21), (0.6, 0.026, 0.035), brass(gold), 0.01)
    ball(b, (0, 0, 0.29), (0.04, 0.02, 0.04), brass(gold), n=16)
    for s in (-1, 1):
        for d in (-1, 1):
            barra(b, (s * 0.28, 0.2), (s * 0.28 + d * 0.085, -0.02), 0, 0.012, 0.014, brass(gold))
        ring(b, (s * 0.28, 0, -0.02), 0.1, 0.018, brass(gold), a0=pi, a1=2 * pi, rot=FRONT)
        box(b, (s * 0.28, 0, -0.02), (0.22, 0.022, 0.026), brass(gold), 0.006)
    graba(g, "location", libro_sitio)
    graba(g, "rotation_euler", lambda f: (deg(cabeceo_libro(f)), 0, 0))
    return g


def hacer_barrera(escena):
    """Poste con faro y brazo a rayas con contrapeso. Devuelve las luces ámbar, menta y coral."""
    x, y = PIE
    g = group("Barrera", escena)
    box(g, (x, y, S + 0.03), (0.42, 0.42, 0.06), ink, 0.02)
    box(g, (x, y, S + 0.44), (0.28, 0.26, 0.82), PORCELANA, 0.05)
    box(g, (x, y - 0.128, S + 0.36), (0.2, 0.02, 0.42), MARINO, 0.012)
    for k in range(4):
        box(g, (x, y - 0.142, S + 0.22 + k * 0.08), (0.13, 0.012, 0.03), NIEBLA, 0.005)
    box(g, (x, y, S + 0.87), (0.32, 0.3, 0.06), CELESTE, 0.022)
    cyl(g, (x + 0.2, y + 0.1, S + 0.75), 0.025, 0.9, rims, 0.008, n=16)
    faro = (x + 0.2, y + 0.06, S + 1.26)
    cyl(g, suma(faro, (0, 0.02, 0)), 0.135, 0.07, CARA, 0.015, FRONT, n=40)
    cyl(g, suma(faro, (0, -0.02, 0)), 0.1, 0.03, rims, 0.008, FRONT, n=36)
    luces = []
    for color in (amber, mint, coral):
        luz = group("Faro", g, suma(faro, (0, -0.03, 0)))
        cyl(luz, Z, 0.115, 0.05, lit(color, 2.6), 0.015, FRONT, n=36)
        luces.append(luz)
    # Horquilla junto a la garita, donde descansa la punta.
    punta = x - BRAZO
    cyl(g, (punta + 0.06, BRAZO_Y, (S + PIVOTE - 0.1) / 2), 0.03, PIVOTE - 0.1 - S, rims, 0.008, n=20)
    cyl(g, (punta + 0.06, BRAZO_Y, S + 0.02), 0.09, 0.04, CARA, 0.012, n=28)
    box(g, (punta + 0.06, BRAZO_Y, PIVOTE - 0.107), (0.07, 0.14, 0.03), brass(gold), 0.01)
    brazo = group("Brazo de la barrera", g, (x, BRAZO_Y, PIVOTE))
    n = 8
    for k in range(n):
        largo_ = BRAZO / n
        box(brazo, (-largo_ * (k + 0.5), 0, 0), (largo_ + 0.004, 0.08, 0.18), (PORCELANA, MARINO)[k % 2], 0.012)
    box(brazo, (-BRAZO - 0.005, 0, 0), (0.03, 0.095, 0.195), brass(gold), 0.012)
    box(brazo, (0.16, 0, 0), (0.2, 0.12, 0.2), MARINO, 0.03)
    cyl(brazo, (0, -0.045, 0), 0.1, 0.06, brass(gold), 0.015, FRONT, n=36)
    cyl(brazo, (0, -0.08, 0), 0.04, 0.03, CARA, 0.008, FRONT, n=24)
    graba(brazo, "rotation_euler", lambda f: (0, deg(barrera(f)), 0))
    return luces


def hacer_maleta(escena):
    """Maleta con ruedas, pegatinas lisas y asa. El origen, entre las ruedas; el asa, en (0, 0, ASA)."""
    g = group("Maleta", escena)
    box(g, (0, 0, 0.4), (0.44, 0.26, 0.6), "#2f9b98", 0.06)
    for x in (-0.14, -0.05, 0.05, 0.14):
        box(g, (x, 0, 0.4), (0.03, 0.275, 0.52), "#23807e", 0.01)
    for s in (-1, 1):
        cyl(g, (s * 0.16, 0.06, 0.05), 0.05, 0.05, ink, 0.012, (0, pi / 2, 0), n=24)
        cyl(g, (s * 0.1, 0.06, 0.78), 0.014, 0.4, rims, 0.004, n=12)
        box(g, (s * 0.19, 0, 0.67), (0.07, 0.28, 0.07), brass(gold), 0.015)
    box(g, (0, 0.06, ASA), (0.26, 0.05, 0.045), CARA, 0.015)
    cyl(g, (0.08, -0.14, 0.5), 0.07, 0.012, MARFIL, 0.003, FRONT, n=24)
    box(g, (-0.09, -0.14, 0.3), (0.13, 0.012, 0.09), ROSA, 0.004, (0, deg(12), 0))
    return g


ASA = 0.98


def hacer_fila(escena):
    """Cinta de fila: tres postes de latón con su base y una cinta marino que cuelga."""
    sitios = ((-2.5, -1.15), (-1.85, -1.85), (-0.85, -2.3))
    for x, y in sitios:
        cyl(escena, (x, y, S + 0.025), 0.14, 0.05, CARA, 0.015, n=36)
        cyl(escena, (x, y, S + 0.34), 0.03, 0.62, brass(gold), 0.008, n=24)
        cyl(escena, (x, y, S + 0.66), 0.05, 0.07, CARA, 0.012, n=24)
        ball(escena, (x, y, S + 0.72), 0.045, brass(gold), n=16)
    for (xa, ya), (xb, yb) in zip(sitios, sitios[1:]):
        for dz in (0, -0.035):
            line(escena, [(xa, ya, S + 0.66 + dz), (xa * 0.7 + xb * 0.3, ya * 0.7 + yb * 0.3, S + 0.59 + dz),
                          (xa * 0.3 + xb * 0.7, ya * 0.3 + yb * 0.7, S + 0.59 + dz), (xb, yb, S + 0.66 + dz)],
                 0.024, AZUL, soft=True)


def hacer_globo(escena):
    """El capricho: un globo de feria atado al mostrador. Tira de la cuerda, se suelta y se va."""
    x, y, z = AMARRE
    box(escena, (x + 0.07, y, TAPA - 0.01), (0.14, 0.07, 0.04), brass(gold), 0.012)
    cyl(escena, (x, y, TAPA + 0.05), 0.02, 0.14, brass(gold), 0.006, n=16)
    cyl(escena, (x, y, z), 0.045, 0.025, brass(gold), 0.008, n=20)
    quieto = (-2.3, -0.42, 2.3)
    centro = curva(
        (41, suma(quieto, (0, 0, -0.04))), (46, suma(quieto, (-0.05, 0, 0.02))), (51, quieto), (71, quieto),
        (73, suma(quieto, (0.07, 0, -0.14)), "d"), (74, suma(quieto, (0, 0, 0.1)), "a"), (79, (-2.4, 0.0, 2.95), "l"),
        (83, (-2.2, 0.5, 3.3), "d"))
    tam = curva((73, 1), (74, 1.06), (78, 0.85), (83, 0.12, "l"))
    nudo = lambda f: suma(centro(f), (0, 0, -0.36 * tam(f)))
    punta = lambda f: mezcla(AMARRE, suma(nudo(f), (0.1 * sin(f), 0, -0.75 * tam(f))), curva((73, 0), (75, 1))(f))
    g = group("Globo", escena)
    ball(g, Z, (0.29, 0.29, 0.33), ROSA, n=32)
    ball(g, (-0.1, -0.22, 0.13), (0.05, 0.03, 0.08), "#ffd9ee", n=16)
    cyl(g, (0, 0, -0.345), 0.05, 0.06, "#d7609f", 0.006, n=16, top=0.015)
    graba(g, "location", centro)
    graba(g, "rotation_euler", lambda f: (0, deg(curva((41, 5), (46, -4), (51, 0), (71, 0), (73, 10), (75, -12),
                                                       (79, 10), (83, -6))(f)), 0))
    graba(g, "scale", lambda f: tam(f) if 41 <= f <= 82 else HIDE)
    c = cuerda(group("Cuerda del globo", escena), nudo, punta, 0.011, PORCELANA)
    visible(c.parent, (41, 82))


# Gestos ----------------------------------------------------------------------------------------------

BAJA = (0.28, -0.1, 0.47)
JARRA = (0.27, -0.16, 0.56)


def anima_agente(escena):
    """La agente: pulsa, empuja el plato, tiende la mano, señala, tira de la anilla y sella."""
    a = Persona(escena, "Agente", AZUL, "#2b2230", "#a86a48", brass(gold))
    cyl(a.cabeza, (0, 0.04, 0.375), 0.185, 0.13, CELESTE, 0.02, (deg(-8), 0, 0), n=40, top=0.22)  # gorra
    cyl(a.cabeza, (0, 0.035, 0.31), 0.19, 0.035, brass(gold), 0.008, (deg(-8), 0, 0), n=40)
    cyl(a.cabeza, (0, -0.07, 0.29), 0.15, 0.02, MARINO, 0.006, (deg(8), 0, 0), n=36)
    ball(a.cabeza, (0, 0.2, 0.12), 0.1, "#2b2230")  # moño
    casa, junto, cerca = (-0.36, 0.72), (-0.44, 0.7), (0.06, 0.68)
    plato, remate = (EJE[0], EJE[1], 1.5), (EJE[0], EJE[1], 2.0)
    viajero, pagina = (SITIO[0], SITIO[1], 1.75), en_pagina(-0.2, 0)
    frente = (-0.3, -4, 1.4)
    a.anda(
        sitio=por_accion(
            [(1, casa), (3, casa), (5, junto), (9, casa), (28, casa), (31, junto), (35, casa)],
            casa,
            [(86, casa), (98, casa), (101, junto), (111, junto), (112, junto), (115, cerca), (117, cerca),
             (121, casa)],
            [(126, casa), (129, junto), (134, junto), (136, casa), (139, casa), (142, cerca), (147, cerca),
             (150, casa), (152, casa), (154, junto), (158, junto), (162, casa)],
        ),
        giro=por_accion(
            [(1, -8), (2, -8), (5, -22), (9, -14), (14, -14), (18, -30), (22, -6), (26, -14), (29, -14), (31, -34),
             (35, 4), (38, -6)],
            [(41, -6), (43, -6), (48, 34), (57, 34), (61, 26), (70, 26), (73, -38), (79, -44), (82, 12), (84, 8)],
            [(86, 8), (90, 22), (95, 16), (98, 16), (101, -14), (106, 14, "a"), (110, -22), (111, -22), (113, -10),
             (116, 4), (120, 34), (123, 34)],
            [(126, 20), (129, -20), (134, -24), (136, -6), (139, -6), (142, 4), (149, 0), (152, 0), (154, -24),
             (157, -24), (161, 24), (163, 24)],
        ),
        inclina=por_accion(
            [(1, 0), (3, -4), (5, 12, "a"), (8, -6), (11, 0), (14, 0), (16, -4), (19, 2), (23, -5), (26, 0), (29, 0),
             (30, 2), (33, 12), (36, -5), (38, 0)],
            [(41, 0), (43, -3), (48, 5), (51, 0), (57, 0), (58, -5), (61, 13), (63, 9), (69, 9), (71, 9), (74, -7),
             (78, -9), (82, 2), (84, 0)],
            [(86, 0), (88, -4), (90, 22, "a"), (91, 15), (93, 22, "a"), (95, 18), (98, 18), (100, 7), (102, 5),
             (106, -15, "a"), (108, 4), (110, 9), (111, 9), (113, 5), (115, 4), (116, 22, "a"), (117, 20), (120, 2),
             (122, 4)],
            [(126, 0), (128, -4), (133, 11), (135, 2), (137, 5), (139, 5), (141, 4), (143, 22, "a"), (145, 19),
             (146, 14), (147, 23, "a"), (150, 5), (152, 5), (154, 8), (157, 13, "a"), (160, -4), (162, 6), (164, 5)],
        ),
        mira=por_accion(
            [(1, plato), (9, plato), (12, remate), (14, remate), (17, (EJE[0] + 0.4, -0.6, 1.7)),
             (22, (EJE[0] - 0.5, -0.3, 1.7)),
             (27, plato), (36, plato), (39, frente)],
            [(41, frente), (44, (2.0, -1.5, 1.5)), (51, viajero), (57, viajero), (60, pagina), (71, pagina),
             (73, (-2.3, -0.4, 2.3)), (79, (-2.4, -0.4, 3.4)), (82, viajero)],
            [(86, viajero), (89, pagina), (97, pagina), (100, ANILLA), (103, (LIBRO_X, -1.6, 1.2)), (108, plato),
             (111, plato), (114, pagina), (117, pagina), (121, (2.0, 0.6, 1.7))],
            [(126, viajero), (129, plato), (133, CASA), (136, ROMBO_ALTO), (139, ROMBO_ALTO), (142, pagina),
             (152, pagina), (154, CASA), (157, CASA), (161, viajero)],
        ),
        paso=por_accion([(2, 0), (4, 10), (5, 0), (7, -10), (9, 0), (28, 0), (30, 10), (31, 0), (33, -10), (35, 0)], 0,
                        [(98, 0), (100, 10), (101, 0), (112, 0), (113, 16), (115, 0), (117, 0), (119, -16), (121, 0)],
                        [(126, 0), (128, 10), (129, 0), (139, 0), (140, 16), (142, 0), (147, 0), (148, -16), (150, 0),
                         (152, 0), (153, 10), (154, 0), (158, 0), (160, -10), (162, 0)]),
        alto=lambda f: TARIMA,
        tope=12,
    )
    # Mano 0 (a la izquierda de la pantalla): botón, plato, anilla y sellos. Mano 1: tiende, señala y gesticula.
    borde = lambda f: (EJE[0] + PLATO_R * cos(deg(empuje(f))), EJE[1] + PLATO_R * sin(deg(empuje(f))), 1.36)
    empuje = curva((30, 22), (33, 58))

    def mano_sello(sello, ladea):
        return lambda f: suma(sello(f), gira((0, 0.07, 0.27), (deg(ladea(f)), 0, 0)))

    lleva_ley, lleva_rombo = mano_sello(sello_ley, ladea_ley), mano_sello(sello_rombo, ladea_rombo)

    def objeto(f):
        if f <= 14:
            return (*BOTON, TAPA + 0.1)
        if f <= 40:
            return borde(f)
        if f <= 108:
            return suma(anilla(f), (0, 0, 0.07))
        return lleva_ley(f) if f <= 125 else lleva_rombo(f)

    ensena = (0.4, -0.3, 0.98)
    gesto_0 = por_accion(
        [(1, BAJA), (8, BAJA), (11, (0.36, -0.2, 0.75)), (13, (0.36, -0.2, 0.75)), (14, (0.36, -0.2, 0.75)),
         (18, (0.44, -0.34, 1.0)),
         (20, (0.36, -0.36, 0.86)), (23, (0.46, -0.3, 1.02)), (27, (0.36, -0.26, 0.8)), (29, (0.36, -0.26, 0.8)),
         (35, (0.36, -0.26, 0.8)), (38, ensena)],
        [(41, ensena), (45, BAJA), (71, BAJA), (74, (0.42, -0.26, 1.0)), (79, (0.44, -0.2, 1.12)), (83, JARRA)],
        [(86, JARRA), (98, JARRA)],
        [(126, JARRA), (157, (0.3, -0.3, 0.8)), (162, (0.42, -0.26, 0.82)), (163, (0.4, -0.26, 0.8))],
    )
    toca_0 = por_accion(
        [(2, 0), (4, 1), (6, 1), (8, 0), (28, 0), (30, 1), (33, 1), (35, 0)],
        0,
        [(98, 0), (100, 1), (106, 1), (107, 1), (108, 0.8), (110, 1)],
        [(130, 0), (133, 1), (157, 1), (160, 0)],
    )
    palma = en_pagina(-0.06, 0.2, 0.16)
    dedo = por_accion(
        palma, palma,
        [(86, en_pagina(-0.16, 0.3, 0.3)), (88, en_pagina(-0.16, 0.36, 0.34)), (90, en_pagina(-0.1, 0.24, 0.1), "a"),
         (91, en_pagina(-0.12, 0.28, 0.2)), (93, en_pagina(-0.1, 0.24, 0.1), "a")],
        palma)
    gesto_1 = por_accion(
        [(1, JARRA), (8, JARRA), (11, (0.4, -0.04, 1.04)), (13, (0.36, -0.04, 0.98)), (14, (0.36, -0.04, 0.98)),
         (20, (0.36, -0.22, 0.8)),
         (26, (0.34, -0.22, 0.7)), (30, (0.34, -0.22, 0.7)), (34, (0.5, -0.1, 0.92)), (38, JARRA)],
        [(41, JARRA), (44, JARRA), (48, (0.36, -0.28, 0.94)), (51, JARRA), (70, JARRA), (73, (0.38, -0.02, 0.96)),
         (78, (0.46, -0.02, 1.12)), (83, (0.34, -0.2, 0.62))],
        [(86, (0.34, -0.2, 0.62)), (98, JARRA), (106, (0.46, 0.0, 0.9)), (110, JARRA), (116, JARRA),
         (119, (0.42, -0.1, 1.04)), (121, (0.5, -0.2, 1.14)), (123, (0.48, -0.2, 1.1))],
        [(126, (0.34, -0.2, 0.62)), (139, (0.34, -0.2, 0.62)), (143, (0.32, -0.1, 0.7)), (146, (0.4, -0.06, 0.98)),
         (149, (0.4, -0.06, 1.0)), (152, (0.4, -0.06, 1.0)), (157, JARRA), (160, (0.5, -0.06, 1.1)),
         (162, (0.44, -0.06, 1.0)), (163, (0.45, -0.06, 1.02))],
    )
    toca_1 = por_accion(0, [(57, 0), (60, 1), (63, 1), (67, 0)], [(86, 0), (88, 0.8), (90, 1), (97, 1), (100, 0)], 0)
    a.manos((gesto_0, gesto_1), (toca_0, toca_1), (objeto, dedo))
    for sello, ladea, i, tramo in (
        (sello_ley, ladea_ley, 0, (112, 125)), (sello_rombo, ladea_rombo, ROMBO, (134, 156)),
    ):
        g, _ = hacer_sello(escena, i)
        graba(g, "location", sello)
        graba(g, "rotation_euler", lambda f, ladea=ladea: (deg(ladea(f)), 0, 0))
        visible(g, tramo)


def anima_viajero(escena, pasaporte, tapa):
    """El viajero, su maleta y su pasaporte."""
    v = Persona(escena, "Viajero", "#dd9a1f", "#4a2a1c", "#d99a74", MARFIL, "#39507a")
    ball(v.cabeza, (0, -0.04, 0.33), (0.23, 0.22, 0.03), CUERO_2)  # sombrero de paja
    cyl(v.cabeza, (0, 0.01, 0.39), 0.16, 0.12, CUERO_2, 0.03, n=36, top=0.13)
    cyl(v.cabeza, (0, 0.01, 0.35), 0.163, 0.035, MARINO, 0.008, n=36)
    visible(v.raiz, (41, FIN))
    llega, pasa = (2.0, -1.5), (1.86, 0.78)
    mesa, libro = en_pagina(0.1, 0), (LIBRO_X, -1.3, 0.9)
    agente, brazo = (-0.36, 0.6, 1.8), (1.7, BRAZO_Y, 1.2)
    v.anda(
        sitio=por_accion(
            llega,
            [(41, llega), (43, llega), (51, SITIO, "l"), (74, SITIO), (78, (1.6, -0.34)), (80, (1.62, -0.44)),
             (83, SITIO)],
            [(86, SITIO), (102, SITIO), (106, (1.6, -0.5), "d"), (109, SITIO), (117, SITIO), (119, (1.72, -0.06), "l"),
             (123, pasa, "l")],
            [(126, SITIO), (156, SITIO), (159, SITIO), (161, (1.62, -0.6), "d"), (163, (1.6, -0.56))],
        ),
        giro=por_accion(
            -100,
            [(41, -104), (49, -104), (53, -64), (73, -64), (76, -140), (81, -140), (84, -60)],
            [(86, -60), (100, -60), (104, -40), (108, -60), (116, -60), (119, -150, "l"), (121, -168), (123, -60)],
            [(126, -60), (152, -60), (156, -100), (159, -110), (162, -48), (163, -48)],
        ),
        inclina=por_accion(
            0,
            [(41, 3), (43, -5), (45, 8), (49, 8), (51, -7), (53, 0), (57, 0), (58, -6), (62, 11, "a"), (64, 9),
             (67, -4), (69, 0), (73, 0), (75, -4), (78, 13, "a"), (80, -6), (83, 0)],
            [(86, 0), (91, 7), (95, 4), (98, 4), (103, -3), (106, -11, "d"), (109, 0), (116, 0), (118, 10), (121, 8),
             (123, 0)],
            [(126, 0), (139, 0), (143, 9), (145, 11), (149, 4), (152, 4), (156, 0), (159, -12, "a"), (162, 7),
             (163, 7)],
        ),
        mira=por_accion(
            agente,
            [(41, agente), (57, agente), (61, mesa), (69, mesa), (71, mesa), (74, (-2.3, -0.4, 2.6)),
             (75, (-2.3, -0.4, 2.8)), (77, brazo), (81, brazo), (84, agente)],
            [(86, agente), (89, mesa), (97, mesa), (102, libro), (111, libro), (114, mesa), (116, mesa),
             (118, (2.2, -0.1, 2.4)), (121, (1.9, 2.5, 1.7)), (123, (0.6, -3.0, 1.6))],
            [(126, agente), (134, agente), (137, (-0.6, 0, 2.0)), (139, (-0.6, 0, 2.0)), (143, mesa), (153, mesa),
             (156, (2.2, -0.1, 2.3)), (159, brazo), (162, (1.2, -2.0, 1.0))],
        ),
        paso=por_accion(
            0,
            [(43, 0), (44, 18), (46, -22), (48, 22), (50, -14), (51, 0), (74, 0), (76, -14), (78, 0), (80, 12),
             (82, 0)],
            [(102, 0), (104, -14), (106, 0), (108, 10), (109, 0), (117, 0), (118, 20), (120, -24), (122, 20),
             (123, 0)],
            [(159, 0), (160, -18), (162, 0)],
        ),
        alto=por_accion(0, 0, [(104, 0), (105, 0.07, "d"), (107, 0, "a")], [(158, 0), (160, 0.1, "d"), (161, 0, "a")]),
    )

    # Maleta: rueda inclinada detrás de él; luego queda de pie.
    tumba = por_accion(
        0, [(41, 0), (43, 4), (45, -24), (49, -24), (52, 6, "a"), (53, 0)],
        [(116, 0), (118, -22), (121, -22), (123, 0)], [(158, 0), (160, 7), (161, -3), (162, 0)])
    atras = por_accion(
        (2.2, -1.72), [(41, (2.2, -1.72)), (43, (2.2, -1.72)), (51, (1.98, -0.76), "l")],
        [(86, (1.98, -0.76)), (117, (1.98, -0.76)), (119, (1.9, -0.48), "l"), (123, (2.04, 0.36), "l")],
        (1.98, -0.76))
    rumbo_maleta = por_accion(10, [(41, 14), (51, 8)], [(86, 8), (117, 8), (123, -14)], 8)
    maleta = hacer_maleta(escena)
    visible(maleta, (41, FIN))

    def giro_maleta(f):
        return (deg(tumba(f)), 0, deg(rumbo_maleta(f)))

    rueda = lambda f: S + 0.07 * sin(deg(max(-tumba(f), 0)))  # al inclinarla, las ruedas siguen en el suelo
    graba(maleta, "location", lambda f: (*atras(f), rueda(f)))
    graba(maleta, "rotation_euler", giro_maleta)
    asa = lambda f: suma((*atras(f), rueda(f)), gira((0, 0.06, ASA + 0.04), giro_maleta(f)))

    # El pasaporte: en su mano hasta que se apoya en el atril, con el lomo a la izquierda.
    alza = curva((42, 0.9), (46, 1.08), (56, 1.08), (58, 1.14))
    en_mano = lambda f: suma(v.punto((-0.02, -0.5, alza(f)), f), (-0.56, 0, 0))

    def sitio_pasaporte(f):
        t = apoya(min(f, 85))
        p = mezcla(en_mano(min(max(f, 41), 62)), ATRIL, t) if t < 1 else ATRIL
        return suma(suma(p, (0, 0, 0.16 * 4 * t * (1 - t))), NORMAL, abs(bota_pagina(f)) if t == 1 else 0)

    def giro_pasaporte(f):
        t = apoya(f)
        return (mezcla(deg(-6), TUMBA[0], t), 0, mezcla(deg(curva((43, -8), (47, 10), (52, 0))(f)), 0, t))

    graba(pasaporte, "location", sitio_pasaporte)
    graba(pasaporte, "rotation_euler", giro_pasaporte)
    graba(tapa, "rotation_euler", lambda f: (0, 0, deg(tapa_pasaporte(f))))
    visible(pasaporte, (41, FIN))

    def canto(f):
        """Dónde lo agarra: el canto derecho; al abrirlo, el canto de la tapa."""
        if f <= 61:
            dentro = (HOJA_A - 0.03, -0.06, -0.05)
        else:
            a = deg(max(tapa_pasaporte(f), 135))
            dentro = (-HOJA_A * cos(a), -HOJA_A * sin(a) - 0.06, -0.05)
        return suma(sitio_pasaporte(f), gira(dentro, giro_pasaporte(f)))

    empuja = lambda f: (1.66, BRAZO_Y - 0.1, PIVOTE + (PIE[0] - 1.66) * sin(deg(barrera(f))))
    pecho, saluda, arriba = (0.2, -0.3, 0.76), (0.42, -0.2, 1.12), (0.46, -0.16, 1.24)
    gesto_0 = por_accion(
        BAJA,
        [(41, BAJA), (64, (0.1, -0.44, 0.9)), (68, BAJA), (73, BAJA), (83, BAJA)],
        [(86, BAJA), (102, BAJA), (106, (0.46, -0.1, 0.92)), (109, BAJA), (116, BAJA), (119, (0.3, -0.3, 0.7)),
         (121, (0.3, 0.1, 0.5)), (122, saluda), (123, arriba)],
        [(126, BAJA), (134, BAJA), (137, pecho), (139, pecho), (143, (0.24, -0.34, 0.82)), (153, (0.24, -0.34, 0.82)),
         (159, (0.5, -0.12, 1.02)), (162, BAJA)],
    )
    gesto_1 = por_accion(
        BAJA,
        [(41, BAJA), (54, BAJA), (72, BAJA), (74, (0.4, -0.2, 0.9)), (81, BAJA)],
        [(86, BAJA), (103, BAJA), (106, (0.46, -0.1, 0.92)), (109, BAJA), (111, BAJA), (114, pecho), (115, pecho)],
        [(126, BAJA), (143, BAJA), (147, (0.4, -0.22, 0.9)), (150, pecho), (154, pecho), (159, (0.5, -0.12, 1.02)),
         (162, BAJA)],
    )
    toca_0 = por_accion(0, [(41, 1), (64, 1), (66, 0)], 0, 0)
    toca_1 = por_accion(
        0, [(41, 1), (52, 1), (54, 0), (75, 0), (77, 1), (80, 1), (82, 0)],
        [(115, 0), (117, 1), (123, 1)], 0)
    v.manos((gesto_0, gesto_1), (toca_0, toca_1),
            (canto, lambda f: empuja(f) if 70 < f < 86 else asa(f)))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    friso, boton = hacer_mostrador(escena)
    faldon = hacer_garita(escena)
    hacer_carrusel(escena)
    atril = hacer_atril(escena)
    faro = hacer_barrera(escena)
    hacer_fila(escena)
    hacer_globo(escena)
    pasaporte, tapa, marca = hacer_pasaporte(escena)
    graba(boton, "location",
          lambda f: (*BOTON, TAPA + curva((4, 0.04), (5, 0.012, "a"), (6, 0.012), (8, 0.04))(f)))

    # El libro y su cordón, que pasa por la polea del canto del mostrador.
    hacer_libro(escena)
    x, y, z = POLEA
    box(escena, (x, y + 0.05, TAPA + 0.02), (0.1, 0.16, 0.04), brass(gold), 0.012)
    cyl(escena, (x, y, z), 0.05, 0.05, brass(gold), 0.012, (0, pi / 2, 0), n=28)
    roce = suma(POLEA, (0, 0.0, 0.05))
    cuerda(escena, lambda f: roce, lazo, 0.02, AZUL)
    cuerda(escena, lambda f: roce, anilla, 0.02, AZUL)
    aro = group("Anilla", escena)
    ring(aro, (0, 0, 0.055), 0.06, 0.018, brass(gold), rot=FRONT)
    cyl(aro, Z, 0.032, 0.03, brass(gold), 0.008, n=20)
    graba(aro, "location", anilla)

    anima_agente(escena)
    anima_viajero(escena, pasaporte, tapa)

    # Luces: menta cuando la ley sostiene el control, coral cuando no hay base. El golpe del libro enciende el
    # mostrador; el sello, la garita y la barrera.
    late = (1.06, 1.02, 1)
    enciende(friso[0], (107, 125, True), salto=late)
    enciende(atril[0], (108, 125, True), salto=late)
    enciende(faldon[0], (117, 125, True), salto=late)
    for luz in (friso[1], atril[1], faldon[1]):
        enciende(luz, (159, FIN, True), salto=late)
    enciende(faro[0], (41, 116, False))
    enciende(faro[1], (117, 125, True))
    enciende(faro[2], (159, FIN, True))
    enciende(marca, (116, 125, False))
    return dict(ACCIONES)
