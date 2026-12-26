"""La silueta: con la contraseña vacía, el directorio dice que sí, pero para él eres un desconocido.

Una figura de cartón casi a tamaño natural sobre un disco giratorio: por una cara es Ana; por la otra, una silueta gris
lisa. A la derecha, el directorio (un cajonero de nogal) con una lámpara que hace de cabeza; delante, el libro de
registro en su atril. Detrás, un biombo lila. No hay letras ni cifras.

- `recibe`: un carrito trae la tarjeta de Ana, con su cadena y cinco huecos en lugar de contraseña, y la enseña.
- `asiente`: la lámpara mira la tarjeta, cabecea dos veces y se enciende en menta. Un visto vuela a los pies de Ana.
- `anonima`: el disco gira media vuelta y queda la silueta gris; la ficha rosa pasa por encima y acaba en el libro.
- `iguala`: dos tarjetas, una con nombre y otra sin él, se voltean a la vez, y detrás se levanta la misma silueta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  recibe    1 el carrito entra por delante con la tarjeta tumbada                               reposo 8-9
           10 la bandeja se inclina y enseña la ficha y los cinco huecos                        reposo 16-17
           18 se abre un cajón del directorio y la lámpara se asoma                             reposo 22-26
  asiente  27 la lámpara se agacha a mirar la tarjeta                                           reposo 33-34
           35 cabecea dos veces (abajo en 37 y 39) y se enciende en menta (40)                  reposo 41-42
           43 el visto menta sale del cajón en arco y se apoya en los pies de Ana (47)          reposo 47-50
  anonima  51 el disco gira media vuelta: donde estaba Ana queda la silueta gris                reposo 62-64
           65 la ficha rosa se suelta, vuela por encima y cae en el libro (72)                  reposo 76-77
           77 se escribe su renglón y la lámpara se agacha a leerlo                             reposo 82-84
  iguala   85 las dos tarjetas se asoman por turnos y la lámpara las mira                       reposo 94-95
           96 las dos se voltean a la vez hacia delante                                         reposo 106-107
          108 detrás de cada una se levanta la misma silueta gris                               reposo 114-118

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la derecha.
"""

from math import cos, pi, radians as deg, sin

from maquetas.balanza import placa
from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.6, 12, 14)
ACCIONES = dict(recibe=[1, 26], asiente=[27, 50], anonima=[51, 84], iguala=[85, 118])
# El carrito al entrar, la bandeja pasada, el visto en lo alto, la figura de canto y pasada, la ficha en lo alto, las
# tarjetas de pie y tumbadas hacia la cámara, y las siluetas pasadas.
EXTREMOS = [3, 14, 45, 56, 59, 69, 100, 101, 112]
LATE_ANCHORS = {"tarjeta": 16, "recibe": 16, "asiente": 47, "anonima": 72, "carta1": 85, "carta2": 85, "iguala": 114}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "figura": (-0.6769, 0.0978, 2.28),  # la cara de la figura (1-84)
    "tarjeta": (0.4673, -1.1283, 1.5315),  # la ficha rosa, en la tarjeta de la bandeja (16-50)
    "lampara": (1.5413, 0.609, 2.98),  # lo alto de la pantalla (siempre)
    "libro": (-1.9857, -1.1852, 1.3701),  # el primer renglón del libro (1-84)
    "carta1": (-1.7899, -1.0307, 2.1699),  # la ficha de la tarjeta de la izquierda (85-97)
    "carta2": (0.0456, -0.9023, 2.1699),  # el nombre vacío de la tarjeta de la derecha (85-97)
    "recibe": (0.8518, -1.2056, 1.1082),  # los cinco huecos de la contraseña (16-50)
    "asiente": (-0.7519, -0.0306, 1.03),  # el visto, a los pies de Ana (47-50)
    "anonima": (-1.2697, -1.3073, 1.1433),  # el renglón rosa del libro (la ficha, desde 72; el renglón, 82-84)
    "iguala": (0.3992, -0.8342, 2.744),  # la cabeza de la silueta de la derecha (114-118)
    "foco": (0.7981, 0.0558, 1.95),  # entre la figura y el directorio
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["iguala"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (9, 17, 26, 34, 42, 50, 64, 77, 84, 95, 107, 118)
ESC = 4  # giro de la escena en el mundo; la cámara queda 8 grados a su derecha
GIRO = CAMERA[2] - ESC

PERLA, PERLA_2 = "#dfe1e6", "#b9bdc8"
LILA, LILA_2 = "#cfc0e6", "#a996cc"
CIRUELA, CIRUELA_2 = "#63385e", "#4a2747"
GRIS, GRIS_2 = "#7c828d", "#9aa0ab"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#93603c", "#57331d"
MARFIL, CREMA = "#f7efdc", "#e6d8bb"
ROSA, MELENA, PIEL = "#e79ab0", "#5a3425", "#e0a67c"
HUECO = "#2a2f3c"
FRAMBUESA = "#b02a58"  # el renglón nuevo: se tiene que leer sobre el papel
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

FIGURA, PLATO = (-0.78, 0.22), S + 0.2
ARCHIVO, ARCHIVO_G, ARCHIVO_A = (1.88, 0.5), -12, 1.5
CAJON = (0.31, -0.36, 1.28)  # en el cajonero
CARRO, ENTRA, BANDEJA = (0.74, -1.08), (0.06, -2.12), 1.3
LIBRO, LIBRO_V, LIBRO_T = (-1.72, -1.16, 1.14), 38.0, 0.9  # sitio, vuelco y talla
RENGLON = (0.13, -0.09, 0.075)  # en el libro
ATRILES, BISAGRA = ((-1.5, -0.86), (0.34, -0.86)), 1.44
PRENDIDA = (-0.68, 0.0, 1.2)  # la ficha, en la figura
VISTO = (0.0, -0.14, 0.47)  # el visto, apoyado en las piernas de la figura
TALLA = 0.8  # las siluetas de los atriles


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def coloca(p, donde, vuelco, rumbo):
    """Un punto de una pieza volcada en x y girada en z, en la escena."""
    y, z = gira(p[1:], vuelco)
    return suma((*gira((p[0], y), rumbo), z), donde)


def ir(inicio, fin, desde, hasta):
    """[(pose, valor)]: sale y llega parada, sin preparación ni sobrepaso."""
    return valores_gesto(inicio, fin, desde, hasta, 0, 0)


def camino(*trozos):
    """Función de la pose a partir de listas [(pose, valor)]. Entre dos trozos, el último valor se mantiene."""
    valores = dict(p for trozo in trozos for p in trozo)
    return lambda f: valores[max(p for p in valores if p <= f)]


# El carrito, la bandeja y el cajón.
VA = camino([(1, 0.0)], valores_gesto(1, 8, 0.0, 1.0, 0.03, 0.05), [(27, 1.0)])
INCLINA = camino([(1, 0.0)], valores_gesto(10, 16, 0.0, 66.0, 0.1, 0.12), [(27, 66.0)])
ABRE = camino([(1, 0.0)], valores_gesto(18, 22, 0.0, 0.36), [(27, 0.36)], ir(45, 47, 0.36, 0.0), [(51, 0.0)])
# La lámpara: agachada, rumbo y cabeceo.
AGACHA = camino([(1, 0.0)], ir(18, 22, 0.0, 9.0), [(27, 0.0)], valores_gesto(27, 33, 0.0, 20.0), ir(39, 41, 20.0, 5.0),
                [(51, 0.0)], valores_gesto(77, 82, 0.0, 15.0), [(85, 0.0)], ir(108, 112, 0.0, -9.0))
RUMBO = camino([(1, 0.0)], ir(2, 7, 0.0, -12.0), ir(18, 22, -12.0, -30.0), [(27, -8.0)],
               valores_gesto(27, 33, -8.0, -34.0), ir(39, 41, -34.0, -10.0), ir(43, 47, -10.0, -48.0), [(51, 0.0)],
               ir(52, 58, 0.0, -36.0), ir(70, 75, -36.0, -52.0), [(85, 0.0)], valores_gesto(85, 89, 0.0, -52.0),
               valores_gesto(90, 94, -52.0, -26.0), ir(108, 112, -26.0, -40.0))
CABECEO = camino([(1, 8.0)], ir(18, 22, 8.0, 26.0), [(27, 8.0)], valores_gesto(27, 33, 8.0, 32.0),
                 [(35, 32.0), (36, 2.0), (37, 50.0), (38, 4.0), (39, 50.0), (40, 0.0), (41, 6.0)],
                 ir(43, 47, 6.0, 22.0), [(51, 8.0)], ir(70, 75, 8.0, 26.0), valores_gesto(77, 82, 26.0, 40.0), [(85, 8.0)], ir(85, 89, 8.0, 24.0),
                 ir(96, 102, 24.0, 32.0), ir(108, 112, 32.0, 6.0))
# La figura, el libro, las tarjetas y las siluetas de los atriles.
VUELTA = camino([(1, 0.0)], valores_gesto(51, 62, 0.0, 180.0, 0.07, 0.07), [(85, 0.0)])
TIEMBLA = camino([(1, 0.0)], valores_sacude(72, 76, 5.0), [(77, 0.0)])
ASOMA = (camino([(1, 80.0)], ir(85, 87, 80.0, 104.0), ir(87, 90, 104.0, 80.0), valores_gesto(96, 106, 80.0, 258.0)),
         camino([(1, 80.0)], ir(90, 92, 80.0, 104.0), ir(92, 94, 104.0, 80.0), valores_gesto(96, 106, 80.0, 258.0)))
SUBE = camino([(1, -88.0)], valores_gesto(108, 114, -88.0, 0.0, 0, 0.1))


def carro(f):
    x, y = mezcla(ENTRA, CARRO, VA(f))
    return x, y, S


def en_bandeja(p):
    """Un punto de la bandeja, ya en su sitio e inclinada."""
    return coloca(p, (*CARRO, BANDEJA), INCLINA(26), GIRO)


def en_figura(p, f):
    return suma((*gira(p[:2], GIRO + VUELTA(f)), p[2]), (*FIGURA, PLATO))


def en_libro(p, f):
    return coloca(tuple(LIBRO_T * v for v in p), LIBRO, LIBRO_V + TIEMBLA(f), GIRO)


SUELTA, VUELA, CAE = 65, 67, 72
_FUERA = suma(en_figura(PRENDIDA, SUELTA), (0.16, -0.12, 0.12))
_VUELO = dict(valores_lanza(VUELA, CAE, _FUERA, en_libro(RENGLON, CAE), 1.36))


def ficha_en(f):
    """(sitio, giro en grados, talla) de la ficha rosa: prendida, en el aire o en el libro."""
    if f <= SUELTA or f >= 85:
        return en_figura(PRENDIDA, f), (90.0, 0.0, GIRO + VUELTA(f)), 1.0
    if f <= VUELA:
        t = (f - SUELTA) / (VUELA - SUELTA)
        return mezcla(en_figura(PRENDIDA, f), _FUERA, t), (90.0, 14.0 * t, GIRO + 180), 1.0
    if f < CAE:
        t = (f - VUELA) / (CAE - VUELA)
        giro = 90 + (LIBRO_V - 90) * t, 14.0 * (1 - t), GIRO + 180 + 180 * t
        return _VUELO[f], giro, 1 - 0.62 * max(0, t - 0.4) / 0.6
    return en_libro(RENGLON, f), (LIBRO_V + TIEMBLA(f), 0.0, GIRO + 360), 0.38


SALE, LLEGA = 43, 47
_CAJON = suma((*gira((CAJON[0], CAJON[1] - 0.2), ARCHIVO_G), CAJON[2] + S + 0.05), (*ARCHIVO, 0))
_ARCO = dict(valores_lanza(SALE, LLEGA, _CAJON, en_figura(VISTO, LLEGA), 1.2))


def visto_en(f):
    """(sitio, balanceo, talla) del disco con el visto."""
    f = min(LLEGA, max(SALE, f))
    t = (f - SALE) / (LLEGA - SALE)
    return _ARCO[f], 200.0 * (1 - t), min(1.0, 0.3 + 1.4 * t)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    cx, cy = ATRILES[0]
    dx, dy = ATRILES[1]
    escena = dict(
        figura=en_figura((0.1, -0.09, 1.72), 1),
        tarjeta=en_bandeja((-0.36, 0.2, 0.12)),
        lampara=(*suma(ARCHIVO, (-0.3, 0.0)), S + ARCHIVO_A + 1.12),
        libro=en_libro((-0.36, 0.3, 0.09), 1),
        carta1=coloca((-0.36, 0.72, 0.12), (cx, cy, BISAGRA), 80, GIRO),
        carta2=coloca((-0.36, 0.72, 0.12), (dx, dy, BISAGRA), 80, GIRO),
        recibe=en_bandeja((0.0, -0.25, 0.09)),
        asiente=en_figura(suma(VISTO, (0.0, -0.06, 0.0)), 47),
        anonima=en_libro(suma(RENGLON, (0.26, 0.0, 0.0)), 80),
        iguala=(dx, dy, BISAGRA + 1.63 * TALLA),
        foco=(0.8, 0.0, 1.95),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def inclina(ob, valor):
    """`valor(f)` son los tres giros, en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Vocabulario común del vídeo -------------------------------------------------------------------------


def ficha(par, sitio, color, r, doble=False):
    """Ficha redonda con una silueta de persona, tumbada en x-y (la cabeza, hacia +y)."""
    g = group("Ficha", par, sitio, Z, r / 0.2)
    cyl(g, Z, 0.2, 0.05, color, 0.014, n=40)
    for s in (1, -1) if doble else (1,):
        ring(g, (0, 0, s * 0.026), 0.17, 0.011, MARFIL)
        cyl(g, (0, 0.05, s * 0.03), 0.056, 0.016, MARFIL, 0.004, n=24)
        ball(g, (0, -0.07, s * 0.026), (0.1, 0.062, 0.014), MARFIL, n=20)
    return g


def tarjeta(par, sitio, color):
    """Tarjeta de presentación tumbada en x-y: arriba el nombre (`color`, o vacío) y abajo cinco huecos."""
    g = group("Tarjeta", par, sitio)
    box(g, Z, (1.34, 1.0, 0.045), brass(), 0.018)
    box(g, (0, 0, 0.008), (1.27, 0.93, 0.05), MARFIL, 0.016)
    box(g, (0, 0, -0.022), (1.2, 0.86, 0.014), LILA_2, 0.005)
    for y, alto in ((0.2, 0.42), (-0.26, 0.3)):  # las dos casillas
        box(g, (0, y, 0.034), (1.16, alto, 0.014), brass(), 0.005)
        box(g, (0, y, 0.039), (1.12, alto - 0.04, 0.014), CREMA, 0.005)
    if color:
        ficha(g, (-0.37, 0.2, 0.07), color, 0.17)
        for i in range(4):  # la cadena: el camino en el árbol
            e = ring(g, (-0.07 + i * 0.158, 0.2, 0.06 + i % 2 * 0.022), 0.08, 0.02, brass())
            e.scale = (1.3, 0.85, 1)
    else:
        ring(g, (-0.37, 0.2, 0.048), 0.15, 0.012, GRIS_2)
        box(g, (0.16, 0.2, 0.048), (0.62, 0.025, 0.008), GRIS_2, 0.003)
    for i in range(5):  # la contraseña vacía
        x = -0.44 + i * 0.22
        cyl(g, (x, -0.26, 0.046), 0.082, 0.012, HUECO, 0.003, n=28)
    return g


def disco_visto(par, r):
    """Respuesta afirmativa: disco menta con un visto, de cara a -y."""
    cyl(par, Z, r, 0.09, lit(mint, 0.8), 0.025, FRONT, n=64)
    ring(par, (0, -0.045, 0), r * 0.87, 0.018, PORCELANA, rot=FRONT)
    trazo = [(-0.48 * r, -0.055, 0.0), (-0.12 * r, -0.055, -0.34 * r), (0.52 * r, -0.055, 0.38 * r)]
    line(par, trazo, r * 0.1, PORCELANA)


# Piezas ----------------------------------------------------------------------------------------------


def _medio_perfil():
    """Mitad derecha de la persona recortada, de la coronilla a la entrepierna: puntos (x, z)."""
    def arco(x, z, r, a, b, n):
        return [(x + r * cos(deg(a + (b - a) * i / n)), z + r * sin(deg(a + (b - a) * i / n))) for i in range(n + 1)]
    return [
        *arco(0, 1.63, 0.26, 90, -27.8, 18), (0.23, 1.38),  # cabeza y melena
        *arco(0.26, 1.23, 0.15, 90, -20, 10), *arco(0.415, 0.64, 0.092, 29, -180, 14),  # hombro, brazo y mano
        (0.27, 0.901), (0.27, 0.62), (0.2625, 0.62), (0.2625, 0.11), (0.33, 0.11), (0.33, 0), (0.02, 0), (0.02, 0.11),
        (0.0275, 0.11), (0.0275, 0.62),
    ]


def persona(par, t, tono, y=0.0):
    """Persona lisa de 1.9 de alto en una sola pieza, en el plano x-z y con los pies en el origen."""
    lado = _medio_perfil()
    placa(par, [lado + [(-x, z) for x, z in reversed(lado[1:])]], t, tono, (0, y, 0), "Persona recortada", 0.008)


def contorno(par, y, tono):
    """La misma persona por partes de color. Cada parte tiene su grueso, para que no coincidan las caras."""
    cyl(par, (0, y, 1.63), 0.26, 0.024, tono["cabeza"], 0.006, FRONT, n=48)
    box(par, (0, y, 1.42), (0.46, 0.022, 0.46), tono["cabeza"], 0.006)  # la melena, hasta los hombros
    box(par, (0, y, 1.0), (0.54, 0.02, 0.76), tono["torso"], 0.006)
    for s in (-1, 1):
        cyl(par, (s * 0.26, y, 1.23), 0.15, 0.018, tono["torso"], 0.006, FRONT, n=32)
        box(par, (s * 0.352, y, 0.95), (0.18, 0.016, 0.6), tono["torso"], 0.006, (0, deg(-11 * s), 0))
        cyl(par, (s * 0.415, y, 0.64), 0.092, 0.014, tono["mano"], 0.006, FRONT, n=28)
        box(par, (s * 0.145, y, 0.36), (0.235, 0.016, 0.62), tono["pierna"], 0.006)
        box(par, (s * 0.175, y, 0.055), (0.31, 0.018, 0.11), tono["pie"], 0.006)


ANA = dict(cabeza=MELENA, torso=ROSA, mano=PIEL, pierna="#5b4a7c", pie=CIRUELA_2)


def hacer_ana(par, y):
    """La cara de Ana, impresa en el cartón: melena, rasgos, cuello del jersey y cinturilla."""
    contorno(par, y, ANA)
    d = y - 0.018
    box(par, (0, d, 1.38), (0.17, 0.014, 0.16), PIEL, 0.005)
    cyl(par, (0, d, 1.58), 0.185, 0.02, PIEL, 0.005, FRONT, n=40)
    box(par, (0.03, d - 0.01, 1.745), (0.33, 0.02, 0.1), MELENA, 0.006, (0, deg(12), 0))
    for s in (-1, 1):
        box(par, (s * 0.17, d - 0.006, 1.42), (0.11, 0.02, 0.44), MELENA, 0.006, (0, deg(4 * s), 0))
        ball(par, (s * 0.07, d - 0.012, 1.59), (0.022, 0.008, 0.03), ink, n=16)
        box(par, (s * 0.27, d, 0.96), (0.016, 0.012, 0.46), "#c97a92", 0.004, (0, deg(-5 * s), 0))
    ring(par, (0, d - 0.012, 1.525), 0.055, 0.009, CIRUELA_2, a0=pi * 1.15, a1=pi * 1.85, rot=FRONT)
    ring(par, (0, d, 1.36), 0.115, 0.026, "#f3c3d0", a0=pi, a1=2 * pi, rot=FRONT)
    box(par, (0, d, 0.665), (0.54, 0.014, 0.07), "#c97a92", 0.005)


def hacer_figura(escena):
    """El disco giratorio y la figura de dos caras."""
    x, y = FIGURA
    cyl(escena, (x, y, S + 0.045), 1.02, 0.1, CIRUELA_2, 0.02, n=96)
    ring(escena, (x, y, S + 0.095), 0.99, 0.016, brass())
    g = group("Disco giratorio", escena, (x, y, PLATO))
    cyl(g, (0, 0, -0.055), 0.95, 0.11, PERLA, 0.03, n=96)
    ring(g, (0, 0, 0.0), 0.78, 0.012, LILA_2)
    for i in range(4):
        a = i * pi / 2
        cyl(g, (0.865 * cos(a), 0.865 * sin(a), 0.004), 0.034, 0.018, brass(), 0.005, n=20)
    ve = group("Figura a la vista", g)
    for s in (-1, 1):  # pinzas de madera que la sujetan
        box(ve, (s * 0.175, 0, 0.035), (0.2, 0.2, 0.07), NOGAL_2, 0.018)
    hacer_ana(ve, -0.018)
    persona(ve, 0.045, GRIS, 0.018)
    box(ve, (-0.46, 0, 1.2), (0.09, 0.13, 0.06), brass(), 0.012)  # pinza de la ficha
    inclina(g, lambda f: (0, 0, GIRO + VUELTA(f)))
    visible(ve, (1, 84))


def hacer_ficha(escena):
    """La ficha rosa: gira con la figura y después vuela al libro."""
    ve = group("Ficha a la vista", escena)
    g = group("Ficha suelta", ve)
    ficha(g, Z, ROSA, 0.23, True)
    graba(g, "location", lambda f: ficha_en(f)[0])
    inclina(g, lambda f: ficha_en(f)[1])
    graba(g, "scale", lambda f: (ficha_en(f)[2],) * 3)
    visible(ve, (1, 84))


def hacer_archivo(escena):
    """El directorio: cajonero de nogal con ocho cajones y tiradores de latón. Un cajón se abre."""
    g = group("Directorio", escena, (*ARCHIVO, S), (0, 0, deg(ARCHIVO_G)))
    box(g, (0, 0, 0.05), (1.26, 0.64, 0.1), NOGAL_3, 0.02)
    box(g, (0, 0, 0.8), (1.32, 0.7, 1.4), NOGAL, 0.03)
    box(g, (0, -0.01, ARCHIVO_A), (1.42, 0.8, 0.07), NOGAL_2, 0.025)
    ring(g, (0.45, -0.18, ARCHIVO_A + 0.04), 0.09, 0.014, brass())
    for i in range(8):
        x, z = (i % 2 * 2 - 1) * CAJON[0], 0.26 + i // 2 * 0.34
        c, (dx, dy, dz) = g, (x, CAJON[1], z)
        if i == 7:  # el que se abre
            c, dx, dy, dz = group("Cajón", g, (x, CAJON[1], z)), 0, 0, 0
            box(g, (x, CAJON[1] + 0.005, z), (0.54, 0.02, 0.28), ink, 0.006)
            box(c, (0, 0.22, -0.02), (0.5, 0.4, 0.2), NOGAL_3, 0.012)
            for k in range(4):
                tono = ROSA if k == 1 else MARFIL
                box(c, (0, 0.08 + k * 0.08, 0.05), (0.42, 0.016, 0.22), tono, 0.005, (deg(-8), 0, 0))
            graba(c, "location", lambda f, x=x, z=z: (x, CAJON[1] - ABRE(f), z))
        box(c, (dx, dy - 0.02, dz), (0.58, 0.05, 0.31), NOGAL_2, 0.016)
        box(c, (dx, dy - 0.048, dz + 0.05), (0.26, 0.014, 0.09), CREMA, 0.005)
        ball(c, (dx, dy - 0.07, dz - 0.075), (0.042, 0.042, 0.03), brass(), n=18)


def hacer_lampara(escena):
    """La lámpara del directorio: pie, brazo curvo y una pantalla que mira. Apagada y encendida son dos discos."""
    x, y = ARCHIVO
    alto = S + ARCHIVO_A + 0.035
    cyl(escena, (x - 0.3, y, alto + 0.03), 0.2, 0.06, brass(), 0.018, n=40)
    pie = group("Lámpara", escena, (x - 0.3, y, alto))  # se inclina el brazo; la base no se mueve
    line(pie, [(0, 0, 0.04), (0, 0.13, 0.26), (0, 0.13, 0.5), (0, 0.0, 0.7)], 0.034, brass(), soft=True)
    ball(pie, (0, 0, 0.7), 0.065, NOGAL_3, n=20)
    h = group("Pantalla", pie, (0, -0.02, 0.72))
    cyl(h, (0, 0.05, 0), 0.12, 0.16, brass(rims), 0.02, FRONT, n=32)
    cyl(h, (0, -0.13, 0), 0.14, 0.32, LILA_2, 0.02, FRONT, n=56, top=0.37)
    ring(h, (0, -0.29, 0), 0.36, 0.026, brass(), rot=FRONT)
    cyl(h, (0, -0.285, 0), 0.32, 0.03, NIEBLA, 0.008, FRONT, n=48)
    luz = group("Luz menta", h, (0, -0.3, 0))
    ball(luz, Z, (0.325, 0.09, 0.325), lit(mint, 1.7), n=32)
    ring(luz, Z, 0.44, 0.02, lit(mint, 1.3), rot=FRONT)
    inclina(pie, lambda f: (AGACHA(f), 0, RUMBO(f)))
    inclina(h, lambda f: (CABECEO(f), 0, 0))
    visible(luz, (40, 50))


def hacer_carro(escena, giro):
    """Carrito con una bandeja que se inclina y enseña la tarjeta de Ana."""
    ve = group("Carrito a la vista", escena)
    g = group("Carrito", ve, Z, (0, 0, deg(giro)))
    for a in range(4):
        x, y = 0.3 * (1 if a % 2 else -1), 0.24 * (1 if a // 2 else -1)
        ball(g, (x, y, 0.055), 0.055, ink, n=16)
    box(g, (0, 0, 0.12), (0.76, 0.62, 0.06), PERLA_2, 0.025)
    cyl(g, (0, 0, 0.5), 0.05, 0.74, brass(rims), 0.012, n=28)
    cyl(g, (0, 0, 0.17), 0.13, 0.06, CIRUELA, 0.015, n=32)
    b = group("Bandeja", g, (0, 0, BANDEJA - S))
    cyl(b, (0, 0, -0.045), 0.06, 0.5, brass(rims), 0.012, (0, pi / 2, 0), n=24)
    box(b, Z, (1.46, 1.12, 0.045), PERLA, 0.018)
    box(b, (0, -0.55, 0.05), (1.5, 0.05, 0.13), brass(), 0.016)
    box(b, (0, 0.55, 0.02), (1.5, 0.05, 0.07), brass(), 0.016)
    for s in (-1, 1):
        box(b, (s * 0.735, 0, 0.02), (0.05, 1.1, 0.07), brass(), 0.016)
    tarjeta(b, (0, -0.015, 0.052), ROSA)
    graba(g, "location", carro)
    inclina(b, lambda f: (INCLINA(f), 0, 0))
    visible(ve, (1, 50))


def hacer_visto(escena, giro):
    ve = group("Visto a la vista", escena)
    g = group("Visto", ve)
    disco_visto(g, 0.46)
    graba(g, "location", lambda f: visto_en(f)[0])
    inclina(g, lambda f: (0, visto_en(f)[1], giro))
    graba(g, "scale", lambda f: (visto_en(f)[2],) * 3)
    visible(ve, (SALE, 50))


def pie_de_atril(par, alto):
    cyl(par, (0, 0, 0.03), 0.3, 0.06, NOGAL_3, 0.02, n=40)
    cyl(par, (0, 0, alto / 2), 0.05, alto - 0.04, NOGAL, 0.012, n=24, top=0.04)
    ring(par, (0, 0, 0.09), 0.07, 0.02, brass())


def hacer_libro(escena):
    """El libro de registro, con renglones de fichas grises y el hueco del que va a llegar."""
    ve = group("Libro a la vista", escena)
    pie = group("Atril del libro", ve, (*LIBRO[:2], S), (0, 0, deg(GIRO)))
    pie_de_atril(pie, LIBRO[2] - S - 0.06)
    g = group("Libro", ve, LIBRO, Z, LIBRO_T)
    box(g, (0, 0, -0.055), (1.44, 1.04, 0.05), NOGAL_2, 0.018)
    box(g, (0, -0.53, 0.0), (1.44, 0.05, 0.12), NOGAL, 0.016)
    box(g, (0, 0, -0.012), (1.36, 0.96, 0.035), CIRUELA, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.335, 0, 0.025), (0.645, 0.9, 0.05), MARFIL, 0.014)
        box(g, (s * 0.345, 0, 0.05), (0.58, 0.84, 0.008), PORCELANA, 0.003)
    for i in range(6):
        x, y = RENGLON[0] if i > 3 else -0.54, 0.27 - (i % 4) * 0.18
        cyl(g, (x, y, 0.062), 0.066, 0.02, GRIS_2, 0.005, n=24)
        box(g, (x + 0.27, y, 0.056), (0.34, 0.035, 0.008), GRIS_2, 0.003)
    box(g, (0.02, -0.1, 0.056), (0.045, 0.96, 0.012), LILA_2, 0.004)
    r = group("Renglón nuevo", g, (RENGLON[0] + 0.1, RENGLON[1], 0.058))
    box(r, (0.17, 0.02, 0), (0.36, 0.075, 0.014), FRAMBUESA, 0.004)
    box(r, (0.12, -0.048, 0), (0.26, 0.034, 0.014), FRAMBUESA, 0.004)
    escribe = camino([(1, HIDE)], ir(77, 80, HIDE, 1.0), [(85, HIDE)])
    graba(r, "scale", lambda f: (escribe(f), 1 if escribe(f) > 0.01 else HIDE, 1 if escribe(f) > 0.01 else HIDE))
    inclina(g, lambda f: (LIBRO_V + TIEMBLA(f), 0, GIRO))
    visible(ve, (1, 84))


def hacer_atriles(escena, giro):
    """Dos atriles con una tarjeta abatible y, tumbada detrás, la misma silueta gris."""
    ve = group("Atriles a la vista", escena)
    for i, (x, y) in enumerate(ATRILES):
        g = group("Atril", ve, (x, y, S), (0, 0, deg(giro)))
        alto = BISAGRA - S
        pie_de_atril(g, alto - 0.03)
        box(g, (0, 0.05, alto - 0.05), (0.9, 0.2, 0.05), NOGAL_2, 0.018)
        cyl(g, (0, 0, alto), 0.034, 1.2, brass(), 0.01, (0, pi / 2, 0), n=20)
        c = group("Tarjeta abatible", g, (0, 0, alto))
        tarjeta(c, (0, 0.53, 0), None if i else ROSA)
        inclina(c, lambda f, i=i: (ASOMA[i](f), 0, 0))
        s = group("Silueta", g, (0, 0.1, alto), Z, TALLA)
        persona(s, 0.07, GRIS)
        inclina(s, lambda f: (SUBE(f), 0, 0))
        graba(s, "scale", lambda f: (TALLA if f >= 108 else HIDE,) * 3)
    visible(ve, (85, 118))


def hacer_biombo(escena):
    """Biombo de cuatro hojas lila con marco perla."""
    for i in range(4):
        g = group("Hoja", escena, (-1.88 + i * 0.7, 1.42, S), (0, 0, deg(26 * (i % 2) - 13)))
        box(g, (0, 0, 1.27), (0.71, 0.05, 2.46), PERLA, 0.018)
        for z, h in ((0.52, 0.8), (1.68, 1.42)):
            box(g, (0, -0.028, z), (0.57, 0.02, h), LILA, 0.01)


def hacer_planta(escena):
    """Planta en maceta, a la izquierda. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (-2.3, 0.4, S))
    cyl(m, (0, 0, 0.17), 0.15, 0.34, PORCELANA, 0.03, top=0.2)
    ring(m, (0, 0, 0.31), 0.198, 0.02, brass())
    cyl(m, (0, 0, 0.33), 0.175, 0.02, NOGAL_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.33))
    ramas = (20, 5, 1.15), (95, 15, 0.9), (170, 13, 1.0), (250, 16, 0.8), (320, 17, 0.7)
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.032, 0.11, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    mece = camino([(1, 0.0)], valores_sacude(2, 8, 5.0), valores_sacude(35, 41, 5.0), valores_sacude(54, 62, 7.0),
                  valores_sacude(98, 106, 7.0), valores_sacude(108, 114, 5.0))
    inclina(mata, lambda f: (0.5 * mece(f), mece(f), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, CIRUELA, 0.004, n=112)
    for r in (1.5, 2.3):
        ring(escena, (0, 0, S - 0.001), r, 0.008, CIRUELA_2)
    hacer_biombo(escena)
    hacer_planta(escena)
    hacer_figura(escena)
    hacer_ficha(escena)
    hacer_archivo(escena)
    hacer_lampara(escena)
    hacer_carro(escena, giro)
    hacer_visto(escena, giro)
    hacer_libro(escena)
    hacer_atriles(escena, giro)
    return dict(ACCIONES)
