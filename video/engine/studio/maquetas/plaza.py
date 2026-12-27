"""La plaza: un anillo de fibra une a las administraciones, y un puente llega hasta las instituciones europeas.

Una glorieta de arenisca rosada, vista desde lo alto. Alrededor, seis edificios: el ayuntamiento (ocre, con torre de
reloj y sus dos centros de datos en miniatura al lado), el ministerio (templo de granito), la comunidad autónoma
(salvia con cúpula de cobre) y tres más. En el centro, una fuente con una esfera de porcelana y anillos de latón. Sin
letras, cifras, banderas ni escudos.

- `lejos`: el anillo está bajo el suelo. Del ayuntamiento sale un cable hacia el ministerio, se queda a medio camino y
  cae; aspa coral.
- `conecta`: el anillo sube por tramos, cada edificio tiende su pasarela y bota, la esfera sube y gira, y un pulso da la
  vuelta entera.
- `europa`: al fondo suben una plataforma y un edificio curvo de cristal, y un puente se despliega hasta ellos. Una
  ficha sale del ayuntamiento, recorre el anillo y llega.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  lejos     1 una trama salta del centro viejo al nuevo y el ayuntamiento bota                  reposo 8-9
           10 el cable sale disparado hacia el ministerio y se para a medio camino (16)         reposo 17-18
           19 la clavija cae al suelo (22) y a su lado cae el aspa coral (23)                   reposo 25-28
  conecta  29 los seis tramos del anillo suben en cadena                                        reposo 38
           39 las pasarelas caen en cadena (43-48), cada edificio bota y la esfera sube         reposo 50
           51 un pulso da la vuelta entera al anillo (58) y la esfera gira                      reposo 58-62
  europa   63 suben la plataforma y su edificio, y el puente se despliega en tres hojas         reposo 72
           73 la ficha salta del ayuntamiento al anillo (76) y lo recorre hasta el puente (82)  reposo 82-83
           83 cruza el puente (87); el edificio bota y el aro de bolas gira                     reposo 90-92

La escena está girada `ESC` grados, los de la cámara: en sus coordenadas, -y es el frente y x, la derecha del cuadro.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin, tau

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, ring

CAMERA = (8.0, 1.0, 20, 30)
ACCIONES = dict(lejos=[1, 28], conecta=[29, 62], europa=[63, 92])
# La trama en lo alto, el cable pasado, el aspa en el aire, los tramos del anillo en lo alto, las pasarelas de pie, la
# esfera pasada, el edificio de cristal pasado y las fichas en el aire.
EXTREMOS = [4, 14, 20, 32, 41, 46, 54, 68, 74, 79, 85]
LATE_ANCHORS = {"esfera": 48, "europa1": 71, "lejos": 25, "conecta": 38, "europa": 87}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "ayuntamiento": (-0.8428, -2.1239, 1.05),  # el balcón (siempre)
    "ministerio": (2.1118, -0.9667, 1.2),  # el frontón (siempre)
    "comunidad": (-1.6601, 0.6378, 1.0),  # la fachada (siempre)
    "esfera": (0.2309, -0.6343, 0.9),  # la esfera, arriba (48-92)
    "europa1": (-0.1841, 2.0262, 1.3),  # el edificio de cristal (71-92)
    "lejos": (1.4091, -1.6432, 0.84),  # el aspa (25-28)
    "conecta": (0.6875, -1.3508, 0.64),  # el frente del anillo (38-92)
    "europa": (-0.2009, 1.7887, 1.02),  # la ficha, al llegar a la plataforma (87-92)
    "foco": (0.6409, -0.5329, 0.55),  # el borde de la fuente, entre la esfera y el ministerio
}

S = 0.36  # suelo: la arenisca, sobre la tapa de la peana
FIN = ACCIONES["europa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]

ROSADA, ROSADA_2, ROSADA_3 = "#dda68f", "#c98b73", "#ecc4b0"
OCRE, OCRE_2, OCRE_3 = "#d9a648", "#b98430", "#f0d79a"
TEJA, TEJA_2 = "#b5533c", "#8c3d2b"
GRANITO, GRANITO_2 = "#a3a9b0", "#7e858e"
SALVIA, SALVIA_2, COBRE = "#7fa08a", "#5f8069", "#c0703f"
CREMA, AZUL_GRIS, BURDEOS = "#efe3cb", "#7f95ab", "#7d2f3f"
MARFIL, MADERA, NOCHE = "#f7efdc", "#8a5a36", "#1f3f73"
TURQUESA, CIAN = "#2fa7a0", "#27bfd2"
CRISTAL, CRISTAL_2 = "#3f7fd0", "#2a5da6"
AGUA, HOJA, HOJA_2 = "#8fd0e6", "#4f9a72", "#6db98c"
PIEL, MELENA = "#e0a67c", "#5a3425"

CENTRO, R, ZR = (0.0, -0.35), 1.15, 0.62  # el anillo: centro, radio y altura
TRAMOS = 6
SITIOS = {  # sitio, giro de la fachada y medio fondo hacia el centro
    "ayuntamiento": ((-1.62, -1.3), 14, 0.4),
    "crema": ((-2.32, 0.3), 34, 0.3),
    "comunidad": ((-1.45, 1.5), 18, 0.42),
    "azul": ((2.0, 1.12), -22, 0.32),
    "burdeos": ((2.33, -0.12), -30, 0.3),
    "ministerio": ((1.72, -1.4), -16, 0.42),
}
VIEJO, NUEVO = (-2.6, -0.82), (-1.92, -1.92)
EUROPA, EUROPA_R = (0.52, 2.28), 0.6
TOMA = (-1.2, -1.66, 0.66)  # de donde sale el cable del ayuntamiento
CAIDO = (0.12, -2.02, S + 0.1)
ASPA = (0.78, -2.0, S)
OJO = 26.0  # lo que se vuelca hacia atrás lo que mira a la cámara


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def camino(*trozos):
    """Función de la pose a partir de listas [(pose, valor)]. Entre dos trozos, el último valor se mantiene."""
    valores = dict(p for trozo in trozos for p in trozo)
    return lambda f: valores[max(p for p in valores if p <= f)]


def ir(inicio, fin, desde, hasta):
    return valores_gesto(inicio, fin, desde, hasta, 0, 0)


def bote(f, eventos):
    """(altura, escala) de una pieza que bota: [(pose, duración, altura)]. Se estira al subir y se aplasta al caer."""
    for a, dura, alto in eventos:
        t = (f - a) / dura
        if 0 < t < 1:
            return 4 * alto * t * (1 - t), (0.96, 0.96, 1.07)
        if f == a + dura:
            return 0.0, (1.06, 1.06, 0.88)
        if f == a + dura + 1:
            return 0.0, (0.98, 0.98, 1.03)
    return 0.0, (1, 1, 1)


def en_anillo(grados, z=ZR):
    return CENTRO[0] + R * cos(deg(grados)), CENTRO[1] + R * sin(deg(grados)), z


def rumbo(p):
    """Ángulo, visto desde la fuente, de un punto de la plaza."""
    return atan2(p[1] - CENTRO[1], p[0] - CENTRO[0]) * 180 / pi % 360


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


# `lejos`: la clavija sale, se queda a medio camino y cae con un rebote.
_COGIDA = (-1.02, -1.86, 0.66)
_ALTO = (0.3, -1.92, 1.18)
SALE = camino([(1, _COGIDA)], valores_gesto(10, 16, _COGIDA, _ALTO, 0.05, 0.12),
              [(19, _ALTO), (20, (0.27, -1.94, 1.1)), (21, (0.21, -1.98, 0.8)), (22, CAIDO),
               (23, (0.1, -2.02, S + 0.24)), (24, CAIDO)])
CUELGA = camino([(1, 1.0), (19, 1.0), (20, 0.75), (21, 0.35), (22, 0.0)])  # 1 en el aire, 0 en el suelo
CABECEA = camino([(1, 0.0)], ir(10, 13, 0.0, -24.0), ir(13, 16, -24.0, 8.0),
                 [(19, 8.0), (20, 20.0), (21, 34.0), (22, 6.0), (23, -14.0), (24, 0.0)])


def en_cable(t, f):
    punta = SALE(f)
    lejos = min(1, hypot(punta[0] - _COGIDA[0], punta[1] - _COGIDA[1]) / 1.2)
    k = CUELGA(f)
    a = suma(TOMA, (0.2 * lejos, -0.16 - 0.14 * lejos, 0.55 * lejos * k - 0.14 * (1 - k)))
    b = suma(punta, (-0.16 - 0.34 * lejos, 0.02, 0.24 * lejos * k))
    return cubica(TOMA, a, (b[0], b[1], max(b[2], S + 0.09)), punta, t)


# Los botes de cada edificio: sus pasarelas caen en el orden de `SITIOS`.
PASARELA = {n: 39 + i for i, n in enumerate(SITIOS)}
TENDER = 4
BOTES = {n: [(a + TENDER - 1, 3, 0.24)] for n, a in PASARELA.items()}
BOTES["ayuntamiento"] = [(4, 3, 0.2), (21, 2, 0.08)] + BOTES["ayuntamiento"] + [(72, 3, 0.2)]
BOTES["ministerio"] = [(13, 3, 0.2)] + BOTES["ministerio"]
BOTES["crema"] += [(77, 3, 0.2)]
BOTES["comunidad"] += [(79, 3, 0.2)]
BOTES["viejo"] = [(1, 2, 0.12)]
BOTES["nuevo"] = [(5, 3, 0.18)]
BOTES["europa"] = [(86, 3, 0.22)]

# `conecta`: tramos, esfera y pulso.
SUBE = [camino([(1, -0.4)], valores_gesto(29 + i, 33 + i, -0.4, 0.0, 0, 0.55)) for i in range(TRAMOS)]
FLOTA = camino([(1, 0.0)], valores_gesto(40, 48, 0.0, 0.62, 0.1, 0.18), [(63, 0.62)])
RUEDA = camino([(1, 0.0)], ir(40, 49, 0.0, 130.0), ir(51, 58, 130.0, 400.0), [(63, 0.0)], ir(76, 82, 0.0, 110.0),
               ir(84, 89, 110.0, 200.0))
VUELTA = (51, 58)
SALIDA = rumbo(SITIOS["ayuntamiento"][0])
ARRANQUE = 252.0  # donde nace y acaba el pulso: delante del ayuntamiento, a la vista

# `europa`: la plataforma, el puente y la ficha.
EMERGE = camino([(1, -2.75), (64, -2.0), (65, -1.3), (66, -0.7), (67, -0.2), (68, 0.14), (69, 0.05), (70, 0.0)])
HOJAS = [camino([(1, 178.0)], valores_gesto(66 + i, 70 + i, 178.0, 0.0, 0, 0.1)) for i in range(3)]
ARO = camino([(1, 0.0)], ir(83, 90, 0.0, 120.0))
CABEZA = rumbo(EUROPA)  # por donde sale el puente
LARGO = hypot(EUROPA[0] - CENTRO[0], EUROPA[1] - CENTRO[1]) - R - EUROPA_R + 0.06
_PUERTA = (-1.5, -1.78, 0.86)
_LLEGA = suma((*EUROPA, 0), (*gira((-0.5, 0), CABEZA), 1.02))


def ficha_en(f):
    """Sitio de la ficha: el salto al anillo, el recorrido y el puente."""
    f = min(87, max(73, f))
    if f <= 76:
        return dict(valores_lanza(73, 76, _PUERTA, en_anillo(SALIDA, 1.0), 0.55))[f]
    if f <= 82:
        t = (f - 76) / 6
        return en_anillo(mezcla(SALIDA, CABEZA, t), 1.0 + 0.09 * sin(pi * t * 3) ** 2)
    if f == 83:
        return en_anillo(CABEZA, 1.0)
    return dict(valores_lanza(83, 87, en_anillo(CABEZA, 1.0), _LLEGA, 0.42))[f]


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    def fachada(nombre, frente, z):
        p, giro, _ = SITIOS[nombre]
        return *suma(p, gira((0, -frente), giro)), z
    escena = dict(
        ayuntamiento=fachada("ayuntamiento", 0.42, 1.05),
        ministerio=fachada("ministerio", 0.24, 1.2),
        comunidad=fachada("comunidad", 0.35, 1.0),
        esfera=(CENTRO[0], CENTRO[1] - 0.325, 0.9),
        europa1=(EUROPA[0] + 0.0, EUROPA[1] - 0.313, 1.3),
        lejos=(ASPA[0] - 0.0179, ASPA[1] - 0.026, 0.84),
        conecta=(0.184, CENTRO[1] - R - 0.0045, ZR + 0.02),
        europa=(_LLEGA[0], _LLEGA[1] - 0.04, 1.02),
        foco=(0.42, -0.72, 0.55),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def que_bota(nombre, par, sitio, giro, eventos):
    """Grupo apoyado en el suelo que bota en sus eventos."""
    g = group(nombre, par, (*sitio, S), (0, 0, deg(giro)))
    graba(g, "location", lambda f: (*sitio, S + bote(f, eventos)[0]))
    graba(g, "scale", lambda f: bote(f, eventos)[1])
    return g


# Edificios: el origen, en el suelo y en el centro de la planta; la fachada mira a -y ------------------


def ventanas(g, xs, zs, y, dims=(0.1, 0.02, 0.14), color=CARA, marco=True):
    for z in zs:
        for x in xs:
            if marco:
                box(g, (x, y - 0.004, z), (dims[0] + 0.035, 0.02, dims[2] + 0.035), MARFIL, 0.006)
            box(g, (x, y - 0.012, z), dims, color, 0.005)


def hacer_ayuntamiento(g):
    """Casa consistorial ocre: soportales, balcón, cornisa y torre con reloj."""
    box(g, (0, 0, 0.04), (1.06, 0.78, 0.08), ROSADA_3, 0.02)
    box(g, (0, 0.06, 0.22), (0.92, 0.5, 0.3), OCRE_2, 0.02)
    box(g, (0, -0.198, 0.2), (0.8, 0.02, 0.24), CARA, 0.006)
    for i in range(5):  # soportales
        box(g, (-0.42 + i * 0.21, -0.3, 0.2), (0.07, 0.07, 0.26), OCRE_3, 0.014)
    box(g, (0, 0, 0.37), (0.98, 0.7, 0.07), OCRE_3, 0.018)
    box(g, (0, 0.04, 0.6), (0.94, 0.58, 0.42), OCRE, 0.022)
    ventanas(g, (-0.32, 0, 0.32), (0.6,), -0.25, (0.12, 0.02, 0.24))
    box(g, (0, -0.33, 0.43), (0.62, 0.14, 0.035), PORCELANA, 0.01)  # balcón
    box(g, (0, -0.395, 0.54), (0.62, 0.02, 0.025), brass(), 0.006)
    for i in range(4):
        cyl(g, (-0.29 + i * 0.193, -0.395, 0.49), 0.01, 0.1, brass(), 0.002, n=8)
    box(g, (0, 0.04, 0.83), (1.02, 0.66, 0.06), OCRE_3, 0.018)
    box(g, (0, 0.05, 0.89), (0.84, 0.48, 0.07), TEJA_2, 0.02)
    box(g, (0, 0.02, 1.1), (0.32, 0.32, 0.4), OCRE, 0.018)  # torre
    box(g, (0, 0.02, 1.32), (0.38, 0.38, 0.05), OCRE_3, 0.014)
    cyl(g, (0, 0.02, 1.45), 0.26, 0.22, TEJA_2, 0.01, (0, 0, pi / 4), n=4, top=0.02)
    ball(g, (0, 0.02, 1.59), 0.035, brass(), n=16)
    cyl(g, (0, -0.15, 1.12), 0.13, 0.03, brass(), 0.008, FRONT, n=36)
    cyl(g, (0, -0.165, 1.12), 0.107, 0.02, PORCELANA, 0.005, FRONT, n=36)
    box(g, (0, -0.178, 1.155), (0.018, 0.01, 0.08), ink, 0.003)
    box(g, (0.03, -0.178, 1.12), (0.07, 0.01, 0.018), ink, 0.003)


def hacer_ministerio(g):
    """Templo de granito: tres gradas, cuatro columnas y frontón."""
    for i in range(3):
        color = GRANITO if i % 2 else GRANITO_2
        box(g, (0, 0, 0.035 + i * 0.06), (1.12 - i * 0.09, 0.84 - i * 0.09, 0.07), color, 0.012)
    box(g, (0, 0.1, 0.5), (0.8, 0.44, 0.62), GRANITO_2, 0.018)
    box(g, (0, -0.125, 0.4), (0.18, 0.02, 0.4), CARA, 0.006)
    for i in range(4):
        x = -0.36 + i * 0.24
        box(g, (x, -0.25, 0.21), (0.15, 0.15, 0.05), PORCELANA, 0.01)
        cyl(g, (x, -0.25, 0.5), 0.062, 0.56, PORCELANA, 0.008, n=24, top=0.052)
        box(g, (x, -0.25, 0.79), (0.14, 0.14, 0.05), PORCELANA, 0.01)
    box(g, (0, 0.02, 0.85), (0.96, 0.7, 0.09), GRANITO, 0.016)
    for fondo, talla, color in ((0.68, 1.0, GRANITO), (0.7, 0.7, NIEBLA)):  # frontón y tímpano
        f = group("Frontón", g, (0, 0.02, 0.97 if talla == 1 else 0.96), FRONT, (1, 0.42, 1))
        cyl(f, Z, 0.56 * talla, fondo, color, 0.012, (0, 0, pi / 2), n=3)
    ball(g, (0, -0.34, 0.965), (0.05, 0.02, 0.05), brass(), n=20)


def hacer_comunidad(g):
    """Palacete salvia con pilastras, puerta y cúpula de cobre."""
    box(g, (0, 0, 0.04), (1.08, 0.78, 0.08), ROSADA_3, 0.02)
    box(g, (0, 0.03, 0.37), (0.96, 0.6, 0.58), SALVIA, 0.022)
    for x in (-0.44, -0.16, 0.16, 0.44):
        box(g, (x, -0.285, 0.37), (0.06, 0.05, 0.58), PORCELANA, 0.012)
    ventanas(g, (-0.3, 0.3), (0.26, 0.52), -0.272, (0.13, 0.02, 0.15))
    ventanas(g, (0,), (0.55,), -0.272, (0.14, 0.02, 0.13))
    box(g, (0, -0.28, 0.22), (0.18, 0.04, 0.3), MADERA, 0.01)
    box(g, (0, 0.03, 0.69), (1.04, 0.68, 0.06), PORCELANA, 0.018)
    cyl(g, (0, 0.03, 0.79), 0.29, 0.16, SALVIA_2, 0.012, n=40)
    cyl(g, (0, 0.03, 0.88), 0.33, 0.035, PORCELANA, 0.01, n=40)
    ball(g, (0, 0.03, 0.89), (0.29, 0.29, 0.3), COBRE, n=36)
    cyl(g, (0, 0.03, 1.22), 0.045, 0.09, PORCELANA, 0.01, n=20)
    ball(g, (0, 0.03, 1.3), 0.04, brass(), n=16)


def hacer_generico(g, ancho, alto, color, tejado, plantas):
    """Bloque de oficinas con zócalo, ventanas y remate propio: terraza, torreta o dos aguas."""
    box(g, (0, 0, 0.04), (ancho + 0.14, 0.64, 0.08), ROSADA_3, 0.02)
    box(g, (0, 0, alto / 2 + 0.07), (ancho, 0.5, alto), color, 0.022)
    paso = (alto - 0.16) / plantas
    xs = [-ancho / 2 + 0.13 + i * (ancho - 0.26) / 2 for i in range(3)]
    dims = (0.11, 0.02, min(0.17, paso - 0.07))
    ventanas(g, xs, [0.3 + paso * i for i in range(plantas)], -0.25, dims, marco=False)
    z = alto + 0.07
    if tejado == "terraza":
        box(g, (0, 0, z + 0.02), (ancho + 0.06, 0.56, 0.05), PORCELANA, 0.015)
        box(g, (-0.1, 0.05, z + 0.1), (0.2, 0.2, 0.12), CELESTE, 0.02)
    elif tejado == "torreta":
        box(g, (0, 0, z + 0.02), (ancho + 0.06, 0.56, 0.05), PORCELANA, 0.015)
        cyl(g, (0, 0, z + 0.11), 0.17, 0.14, color, 0.012, n=28)
        cyl(g, (0, 0, z + 0.26), 0.2, 0.16, PORCELANA, 0.01, n=28, top=0.02)
    else:
        f = group("Tejado", g, (0, 0, z + 0.05), (pi / 2, 0, 0), (1, 0.5, 1))
        cyl(f, Z, ancho * 0.66, 0.58, TEJA_2, 0.012, (0, 0, pi / 2), n=3)


def hacer_viejo(g):
    """Centro de datos viejo: ladrillo teja, dos plantas y cubierta plana."""
    box(g, (0, 0, 0.24), (0.44, 0.36, 0.48), TEJA, 0.016)
    for z in (0.17, 0.3):
        box(g, (0, 0, z), (0.446, 0.366, 0.014), TEJA_2, 0.003)
    ventanas(g, (-0.12, 0.12), (0.38,), -0.18, (0.1, 0.02, 0.1), marco=False)
    box(g, (0, -0.184, 0.1), (0.12, 0.02, 0.19), MADERA, 0.006)
    box(g, (0, 0, 0.5), (0.5, 0.42, 0.05), CREMA, 0.014)


def hacer_nuevo(g):
    """Centro nuevo: blanco, cristal celeste y cubierta inclinada con placas solares."""
    box(g, (0, 0, 0.2), (0.44, 0.36, 0.4), PORCELANA, 0.016)
    box(g, (0, -0.182, 0.22), (0.34, 0.02, 0.26), CELESTE, 0.006)
    for x in (-0.06, 0.06):
        box(g, (x, -0.194, 0.22), (0.016, 0.012, 0.26), PORCELANA, 0.003)
    t = group("Cubierta", g, (0, 0, 0.45), (deg(16), 0, 0))
    box(t, Z, (0.5, 0.44, 0.045), PORCELANA, 0.012)
    for x in (-0.115, 0.115):
        box(t, (x, 0, 0.028), (0.2, 0.36, 0.02), NOCHE, 0.005)


# Plaza -----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    cyl(escena, (0, 0, S - 0.006), 2.98, 0.03, ROSADA, 0.008, n=112)
    for i in range(14):  # losas en abanico
        a = i * tau / 14 + 0.06
        box(escena, (2.2 * cos(a), 2.2 * sin(a), S + 0.0095), (1.4, 0.016, 0.003), ROSADA_2, 0.001, (0, 0, a))
    ring(escena, (0, 0, S + 0.006), 2.25, 0.008, ROSADA_2)
    x, y = CENTRO
    cyl(escena, (x, y, S + 0.007), R + 0.2, 0.014, ROSADA_3, 0.004, n=96)
    cyl(escena, (x, y, S + 0.011), R + 0.13, 0.014, ROSADA_2, 0.004, n=96)  # la ranura del anillo
    cyl(escena, (x, y, S + 0.015), R - 0.13, 0.014, ROSADA_3, 0.004, n=96)


def hacer_fuente(escena):
    """Taza de porcelana con agua; la esfera sube sobre su columna, con dos anillos de latón, y gira."""
    f = group("Fuente", escena, (*CENTRO, S))
    cyl(f, (0, 0, 0.05), 0.68, 0.1, PORCELANA, 0.025, n=64)
    cyl(f, (0, 0, 0.13), 0.58, 0.14, PORCELANA, 0.03, n=64, top=0.62)
    ring(f, (0, 0, 0.2), 0.6, 0.03, brass())
    cyl(f, (0, 0, 0.19), 0.57, 0.02, AGUA, 0.004, n=64)
    sube = group("Sube", f)
    graba(sube, "location", lambda p: (0, 0, FLOTA(p)))
    cyl(sube, (0, 0, -0.32), 0.09, 0.66, PORCELANA, 0.015, n=28)
    cyl(sube, (0, 0, -0.22), 0.13, 0.04, brass(), 0.01, n=28)
    e = group("Esfera", sube, (0, 0, 0.0), (deg(16), 0, 0))
    ball(e, Z, 0.325, PORCELANA, n=40)
    graba(e, "rotation_euler", lambda p: (deg(16), 0, deg(RUEDA(p))))
    ring(e, Z, 0.328, 0.014, CELESTE)
    ring(e, Z, 0.328, 0.014, CELESTE, rot=FRONT)
    for i in range(4):  # chinchetas en la esfera: se ve que gira
        a = i * tau / 4
        ball(e, (0.3 * cos(a), 0.3 * sin(a), 0.12 if i % 2 else -0.1), 0.05, lit(co, 0.8), n=14)
    ring(e, Z, 0.43, 0.026, brass(), rot=(deg(62), 0, 0))
    ring(e, Z, 0.48, 0.022, brass(), rot=(deg(-58), deg(20), 0))


def hacer_anillo(escena):
    """La red: seis tramos de fibra cian con abrazaderas de latón, que suben del suelo por turnos."""
    for i in range(TRAMOS):
        # Empieza por el ayuntamiento y sigue el orden de las pasarelas.
        a0 = deg(SALIDA + 30 - 60 * (i + 1))
        g = group("Tramo", escena)
        graba(g, "location", lambda f, i=i: (*CENTRO, ZR + SUBE[i](f)))
        ring(g, Z, R, 0.115, lit(co, 0.55), a0=a0, a1=a0 + deg(60))
        ring(g, (0, 0, 0.09), R, 0.035, NIEBLA, a0=a0 + 0.06, a1=a0 + deg(60) - 0.06)
        cyl(g, (R * cos(a0), R * sin(a0), 0), 0.145, 0.06, brass(), 0.012, (pi / 2, 0, a0 + pi), n=28)
        medio = a0 + deg(30)
        cyl(g, (R * cos(medio), R * sin(medio), -0.17), 0.06, 0.2, PORCELANA, 0.012, n=20)


def hacer_pasarelas(escena):
    for nombre, (sitio, _, medio) in SITIOS.items():
        a = rumbo(sitio)
        lejos = hypot(sitio[0] - CENTRO[0], sitio[1] - CENTRO[1])
        largo = lejos - medio - R + 0.02
        inicio = PASARELA[nombre]
        alza = camino([(1, 88.0)], valores_gesto(inicio, inicio + TENDER, 88.0, 0.0, 0.04, 0), [(63, 0.0)])
        # En `lejos` y al empezar `conecta` está guardada, de pie contra su edificio.
        ve = group("Pasarela", escena)
        pie = suma(CENTRO, gira((lejos - medio, 0), a))
        g = group("Bisagra", ve, (*pie, ZR - 0.05), (0, 0, deg(a + 180)))
        graba(g, "rotation_euler", lambda f, alza=alza, a=a: (0, deg(-alza(f)), deg(a + 180)))
        box(g, (largo / 2, 0, 0), (largo, 0.36, 0.055), PORCELANA, 0.015)
        for s in (-1, 1):
            box(g, (largo / 2, s * 0.17, 0.05), (largo, 0.035, 0.07), brass(), 0.01)
        box(g, (largo / 2, 0, 0.03), (largo - 0.08, 0.22, 0.012), CELESTE, 0.004)
        p = group("Estribo", ve, (*pie, S), (0, 0, deg(a)))
        box(p, (0.03, 0, 0.09), (0.14, 0.42, 0.18), ROSADA_3, 0.016)
        visible(ve, (inicio, FIN))


def hacer_europa(escena):
    """Plataforma redonda con un edificio curvo de cristal azul y, encima, un aro de doce bolas doradas."""
    ve = group("Fondo a la vista", escena)
    g = group("Plataforma", ve)
    graba(g, "location", lambda f: (*EUROPA, S + EMERGE(f)))
    cyl(g, (0, 0, 0.1), EUROPA_R, 0.2, PORCELANA, 0.03, n=64)
    ring(g, (0, 0, 0.16), EUROPA_R + 0.004, 0.018, brass())
    b = group("Edificio curvo", g, (0, 0, 0.2))
    graba(b, "location", lambda f: (0, 0, 0.2 + bote(f, BOTES["europa"])[0]))
    graba(b, "scale", lambda f: bote(f, BOTES["europa"])[1])
    o = group("Óvalo", b, Z, Z, (1, 0.62, 1))
    for i in range(4):
        cyl(o, (0, 0, 0.14 + i * 0.25), 0.5, 0.21, CRISTAL if i % 2 else CRISTAL_2, 0.01, n=56)
        cyl(o, (0, 0, 0.265 + i * 0.25), 0.525, 0.04, PORCELANA, 0.01, n=56)
    for i in range(5):  # montantes
        a = pi + pi * (i + 0.5) / 5
        cyl(o, (0.505 * cos(a), 0.505 * sin(a), 0.52), 0.014, 1.0, PORCELANA, 0.003, n=8)
    box(b, (0, -0.31, 0.12), (0.2, 0.05, 0.2), CARA, 0.01)
    cyl(b, (0, 0, 1.12), 0.03, 0.24, brass(), 0.006, n=16)
    aro = group("Aro", b, (0, 0, 1.68))
    graba(aro, "rotation_euler", lambda f: (0, deg(ARO(f)), 0))
    ring(aro, Z, 0.46, 0.016, brass(), rot=FRONT)
    for i in range(12):
        ball(aro, (0.46 * cos(i * tau / 12), 0, 0.46 * sin(i * tau / 12)), 0.075, lit("#f2b632", 0.35), n=20)
    visible(ve, (63, FIN))
    # El puente: tres hojas plegadas en la cabeza del anillo, que se abren una tras otra.
    ve = group("Puente a la vista", escena)
    hoja = LARGO / 3
    par, sitio = ve, (*en_anillo(CABEZA)[:2], ZR - 0.02)
    for i in range(3):
        g = group("Hoja", par, sitio)
        z = deg(CABEZA) if i == 0 else 0
        graba(g, "rotation_euler", lambda f, i=i, z=z: (0, deg(-HOJAS[i](f) * (1 if i % 2 == 0 else -1)), z))
        box(g, (hoja / 2, 0, 0), (hoja, 0.46, 0.06), PORCELANA, 0.014)
        box(g, (hoja / 2, 0, 0.034), (hoja - 0.05, 0.3, 0.012), lit(co, 0.5), 0.004)
        for s in (-1, 1):
            box(g, (hoja / 2, s * 0.22, 0.07), (hoja, 0.03, 0.09), brass(), 0.008)
        par, sitio = g, (hoja, 0, 0)
    visible(ve, (66, FIN))


# Viajeros, cable y aspa ------------------------------------------------------------------------------


def hacer_cable(par, n, punto, r, color):
    """Cable flexible de `n` eslabones; `punto(t, f)` da la curva en cada pose."""
    for i in range(n):
        g = group("Eslabón", par)
        cyl(g, (0, 0, -0.5), r, 1.0, color, 0.001, n=14)

        def tramo(f, i=i):
            return punto(i / n, f), punto((i + 1) / n, f)

        def vector(f, tramo=tramo):
            return tuple(q - p for p, q in zip(*tramo(f)))
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, vector=vector: apunta(vector(f)))
        graba(g, "scale", lambda f, vector=vector: (1, 1, hypot(*vector(f)) * 1.08))


def anima_lejos(escena, mira):
    ve = group("Intento", escena)
    box(ve, suma(TOMA, (-0.03, 0.06, 0)), (0.24, 0.2, 0.24), CELESTE, 0.03)
    hacer_cable(ve, 11, en_cable, 0.07, CELESTE)
    c = group("Clavija", ve)
    graba(c, "location", SALE)
    graba(c, "rotation_euler", lambda f: (0, deg(CABECEA(f)), deg(-6)))
    box(c, (0.06, 0, 0), (0.3, 0.24, 0.2), PORCELANA, 0.035)
    box(c, (0.02, 0, 0.0), (0.05, 0.26, 0.22), brass(), 0.012)
    for s in (-1, 1):
        box(c, (0.27, s * 0.06, 0), (0.15, 0.04, 0.07), brass(), 0.01)
    visible(ve, (1, 28))
    # La red local de siempre: el cable turquesa entre los dos centros, y la trama que lo cruza.
    a, b = (*VIEJO, S + 0.56), (*NUEVO, S + 0.52)
    medio = tuple((p + q) / 2 for p, q in zip(a, b))
    curva = [a, (*mezcla(a, medio, 0.6)[:2], 1.2), (*mezcla(b, medio, 0.6)[:2], 1.2), b]
    line(escena, curva, 0.04, TURQUESA, soft=True)
    for x, y, z in (a, b):
        cyl(escena, (x, y, z - 0.02), 0.07, 0.07, brass(), 0.01, n=20)
    vuelo = dict(valores_lanza(1, 6, a, b, 0.75))
    ve = group("Trama a la vista", escena)
    t = group("Trama", ve, Z, (0, 0, deg(mira)), 1.35)
    graba(t, "location", lambda f: suma(vuelo[min(6, f)], (0, 0, 0.1)))
    box(t, Z, (0.3, 0.24, 0.24), lit(CIAN, 0.4), 0.04)
    box(t, Z, (0.31, 0.25, 0.05), PORCELANA, 0.01)
    visible(ve, (1, 6))
    # El aspa cae de pie junto a la clavija.
    ve = group("Aspa a la vista", escena)
    d = group("Aspa", ve, ASPA, (deg(-OJO), 0, deg(mira)))
    sitios, formas = (dict(v) for v in valores_cae(19, 25, (*ASPA[:2], 2.5), ASPA))
    graba(d, "location", lambda f: sitios[min(25, max(19, f))])
    graba(d, "scale", lambda f: formas[min(25, max(19, f))])
    cyl(d, (0, 0, 0.45), 0.45, 0.1, lit(coral, 0.5), 0.03, FRONT, n=56)
    ring(d, (0, -0.05, 0.45), 0.4, 0.02, PORCELANA, rot=FRONT)
    for q in (45, -45):
        box(d, (0, -0.07, 0.45), (0.58, 0.06, 0.13), PORCELANA, 0.025, (0, deg(q), 0))
    visible(ve, (19, 28))


def anima_pulso(escena):
    """La bola de luz que da la vuelta, con su cola."""
    a, b = VUELTA
    for i, r in enumerate((0.24, 0.19, 0.15, 0.12, 0.09)):
        ve = group("Pulso a la vista", escena)
        g = group("Pulso", ve)

        def sitio(f, i=i):
            t = (min(b, max(a, f)) - a) / (b - a) - i * 0.035
            return en_anillo(ARRANQUE - 360 * max(0, t), ZR + 0.12)
        graba(g, "location", sitio)
        ball(g, Z, r, lit("#fff6d8" if i == 0 else co, 1.6), n=24)
        if i == 0:
            ring(g, Z, 0.33, 0.028, lit(co, 1.2))
        visible(ve, (a, b if i else ACCIONES["conecta"][1]))


def anima_ficha(escena, mira):
    """El dato: ficha cian con tres renglones y una estrella de latón, siempre de cara."""
    ve = group("Ficha a la vista", escena)
    g = group("Ficha", ve, Z, (deg(-OJO), 0, deg(mira)), 1.25)
    graba(g, "location", ficha_en)
    box(g, Z, (0.52, 0.06, 0.4), lit(CIAN, 0.5), 0.03)
    box(g, (0, 0.012, 0), (0.58, 0.05, 0.46), PORCELANA, 0.03)
    for i, w in enumerate((0.24, 0.2, 0.24)):
        box(g, (-0.09 + (w - 0.24) / 2, -0.036, 0.1 - i * 0.1), (w, 0.016, 0.04), PORCELANA, 0.005)
    for q in (0, 60, 120):
        box(g, (0.15, -0.04, 0), (0.17, 0.02, 0.05), brass(), 0.006, (0, deg(q), 0))
    visible(ve, (73, FIN))


# Vida de la plaza ------------------------------------------------------------------------------------


def hacer_persona(escena, sitio, giro, torso, pelo, piel, eventos, brazos, mono=False):
    """Vecino pequeño con los brazos articulados, que bota y los levanta."""
    g = que_bota("Persona", escena, sitio, giro, eventos)
    c = group("Cuerpo", g, Z, Z, 0.58)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.03, n=20)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.03)
        b = group("Brazo", c, (s * 0.21, 0, 0.86))
        cyl(b, (0, 0, -0.18), 0.065, 0.38, MARFIL if mono else torso, 0.02, n=20)
        ball(b, (0, 0, -0.4), 0.07, piel, n=16)
        graba(b, "rotation_euler", lambda f, s=s: (0, deg(-s * brazos(f)), 0))
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.06, n=28, top=0.18)
    ball(c, (0, 0, 1.13), (0.2, 0.19, 0.21), piel, n=24)
    ball(c, (0, 0.06, 1.19), (0.21, 0.17, 0.2), pelo, n=24)
    if mono:
        ball(c, (0, 0.12, 1.42), 0.09, pelo, n=16)
    for s in (-1, 1):
        ball(c, (s * 0.075, -0.18, 1.13), (0.024, 0.014, 0.03), ink, n=10)


def hacer_verde(escena):
    """Árboles en alcorque, farolas y un banco."""
    for i, (x, y, k) in enumerate(((-2.45, 1.18, 1.0), (-0.45, 2.45, 0.9), (1.3, 1.95, 0.95), (2.66, -0.82, 0.85))):
        g = group("Árbol", escena, (x, y, S), Z, k)
        cyl(g, (0, 0, 0.03), 0.17, 0.06, PORCELANA, 0.012, n=28)
        cyl(g, (0, 0, 0.2), 0.03, 0.36, MADERA, 0.006, n=12)
        ball(g, (0, 0, 0.48), (0.2, 0.2, 0.22), HOJA if i % 2 else HOJA_2, n=24)
        ball(g, (0.06, -0.05, 0.62), (0.13, 0.13, 0.14), HOJA_2 if i % 2 else HOJA, n=20)
    for x, y in ((-0.95, 2.05), (1.02, 1.5)):
        g = group("Farola", escena, (x, y, S))
        cyl(g, (0, 0, 0.03), 0.07, 0.06, CARA, 0.012, n=20)
        cyl(g, (0, 0, 0.36), 0.02, 0.66, CARA, 0.004, n=12)
        ball(g, (0, 0, 0.74), 0.075, lit(MARFIL, 0.6), n=20)
        cyl(g, (0, 0, 0.82), 0.06, 0.05, CARA, 0.01, n=20, top=0.02)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    mira = cfg.get("angle", CAMERA[2]) - ESC
    hacer_suelo(escena)
    hacer_fuente(escena)
    hacer_anillo(escena)
    hacer_pasarelas(escena)
    hacer = dict(
        ayuntamiento=hacer_ayuntamiento,
        ministerio=hacer_ministerio,
        comunidad=hacer_comunidad,
        crema=lambda g: hacer_generico(g, 0.6, 0.66, CREMA, "terraza", 2),
        azul=lambda g: hacer_generico(g, 0.56, 1.0, AZUL_GRIS, "torreta", 3),
        burdeos=lambda g: hacer_generico(g, 0.6, 0.56, BURDEOS, "dos aguas", 2),
    )
    for nombre, (sitio, giro, _) in SITIOS.items():
        hacer[nombre](que_bota(nombre.capitalize(), escena, sitio, giro, BOTES[nombre]))
    hacer_viejo(que_bota("Centro viejo", escena, VIEJO, 8, BOTES["viejo"]))
    hacer_nuevo(que_bota("Centro nuevo", escena, NUEVO, 6, BOTES["nuevo"]))
    hacer_europa(escena)
    anima_lejos(escena, mira)
    anima_pulso(escena)
    anima_ficha(escena, mira)
    hacer_verde(escena)
    # La técnica del ayuntamiento, delante: sigue el cable, se lleva un chasco y celebra el anillo.
    brazos = camino([(1, 8.0)], ir(10, 14, 8.0, 70.0), ir(21, 25, 70.0, 20.0), [(29, 8.0)], ir(51, 55, 8.0, 150.0),
                    ir(55, 58, 150.0, 130.0), [(63, 8.0)], ir(83, 88, 8.0, 150.0))
    hacer_persona(escena, (-1.12, -2.52), 30, OCRE, MELENA, PIEL,
                  [(10, 3, 0.15), (43, 3, 0.15), (52, 3, 0.2), (86, 3, 0.2)], brazos, True)
    saluda = camino([(1, 8.0)], ir(39, 44, 8.0, 120.0), ir(45, 49, 120.0, 8.0), [(63, 8.0)], ir(66, 70, 8.0, 110.0),
                    ir(76, 80, 110.0, 8.0))
    hacer_persona(escena, (1.42, -2.36), -20, "#8fa3b5", "#332435", "#be7556", [(44, 3, 0.16), (67, 3, 0.16)], saluda)
    return dict(ACCIONES)
