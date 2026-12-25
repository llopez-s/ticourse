"""El dominio, el bosque y el esquema: una isla bajo su cúpula, el cerco que la rodea y una plantilla para todos.

Vista desde arriba. El dominio es una isla redonda con pocas casitas, ordenadores y personas, grandes, bajo una cúpula
de aros de latón sin cristal. En su puerta, un control con piloto. Alrededor crece el bosque, un cerco de árboles, y
dentro caben otros dos dominios posibles, que son solo un contorno de trazos. La plantilla de latón, con huecos en forma
de persona, de ordenador y de tres renglones, es el esquema. No hay letras: las fichas llevan renglones.

- `dominio`: brotan casitas, ordenadores y personas; la cúpula cae y los abraza; en la puerta, luz menta y entra otro.
- `bosque`: los árboles crecen en cadena y cierran el cerco; dentro asoman las dos islas de trazos.
- `esquema`: la plantilla toca la isla y las dos de trazos, y en las tres deja la misma ficha con tres renglones.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  dominio  1 brotan en cadena tres casitas, tres ordenadores y dos personas                       reposo 11-12
          13 cae la cúpula (golpe en 17) y la isla da un bote                                      reposo 21-22
          23 el control se pone en menta, sube la barrera y entra una persona                      reposo 29-32
  bosque  33 crecen los árboles del fondo y de los lados; la gente se vuelve a mirarlos            reposo 44-45
          46 crecen los de delante y cierran el cerco; se mecen todos                              reposo 55-56
          57 se dibujan y asoman las dos islas de trazos                                           reposo 63-66
  esquema 67 aparece la plantilla y cae ante la isla (golpe en 74)                                 reposo 78-79
          80 deja ahí la ficha y salta a las otras dos islas (golpes en 84 y 88)                   reposo 90-91
          92 sube y se queda arriba; las tres fichas dan un bote y se encienden sus renglones      reposo 97-100

No hay cortes: cada acción empieza donde acabó la anterior. La escena está girada como la cámara: en ella, x va hacia la
derecha de la pantalla e y, hacia el fondo.
"""

from math import cos, pi, radians as deg, sin, sqrt

from maquetas.gestos import cadena, golpe, sacude, valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.2, 1.0, 12, 34)
ACCIONES = dict(dominio=[1, 32], bosque=[33, 66], esquema=[67, 100])
# La cúpula en lo alto y aplastada, la persona en la puerta, los árboles pasados de talla y la plantilla en el aire.
EXTREMOS = [10, 17, 26, 36, 40, 41, 52, 60, 69, 81, 87, 94]
# La casita, brotada; la cúpula, posada; los árboles, crecidos; la isla de trazos; la ficha; la plantilla, arriba.
LATE_ANCHORS = {"dominio": 11, "cupula": 21, "cerco": 44, "bosque": 44, "isla2": 63, "esquema": 82, "plantilla": 96}
# Poses quietas en las que el montaje puede detenerse.
REPOSOS = [(11, 12), (21, 22), (29, 32), (44, 45), (55, 56), (63, 66), (78, 79), (90, 91), (97, 100)]

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cupula": (-0.7708, 0.1633, 1.96),  # remate de la cúpula, ya posada (21-100)
    "puerta": (-1.1843, -1.2786, 1.46),  # piloto del arco (siempre; en menta desde 23)
    "cerco": (-2.3433, 1.172, 1.1911),  # copa de un árbol de la izquierda (44-100)
    "isla2": (1.4506, 0.3901, 0.41),  # borde de trazos de la isla de la derecha (63-100)
    "plantilla": (-0.1217, 1.1498, 2.65),  # la plantilla, arriba (96-100)
    "dominio": (-1.5595, 0.5068, 1.16),  # tejado de una casita (11-100)
    "bosque": (1.664, 2.0237, 1.1911),  # copa de un árbol de la derecha (44-100)
    "esquema": (-0.0336, -1.2851, 0.98),  # la ficha de la isla (82-100)
    "foco": (-0.6938, 0.2819, 0.86),  # centro de la isla (siempre)
}

FIN = ACCIONES["esquema"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # giro de la escena

PRADO, HIERBA, HIERBA_2, ARENA = "#1d4d38", "#4f9a62", "#6fb377", "#d9c08c"
PINO, PINO_2, PINO_3, HAYA, HAYA_2 = "#1f6b47", "#2a8054", "#3a9565", "#4a9a58", "#6db36a"
TRONCO, SENDA = "#6b4a2f", "#e6d6b0"
MARFIL, RENGLON = "#f6ecd2", "#7fa9c4"
LATON = "#d9a04e"

SUELO = 0.37  # la tapa del prado
ISLA, RADIO, TAPA = (-0.72, 0.32), 1.5, 0.56  # centro, radio y altura de la isla
ISLA2, ISLA3, RADIO2 = (1.5, 0.72), (0.98, -1.38), 0.64
CUP_R, CUP_H = 1.42, 1.4
RUMBO = -118.0  # hacia dónde mira la puerta, desde el centro de la isla
MUELLE = (0.42, -1.62)  # saliente de la isla para la ficha, desde su centro
TALLA = 0.46  # de las personas
CERCO_R, N_ARBOLES = 2.62, 14

CASAS = (((-0.7, 0.5), "#2f8f83"), ((0.12, 0.84), "#c9803e"), ((0.84, 0.4), CELESTE))
EQUIPOS = ((-0.32, 0.2), (0.8, -0.3), (-0.98, -0.16))
GENTE = (((0.34, -0.7), CELESTE, "#5b3a28", "#e0a67c", 12), ((0.0, -0.36), "#efc46a", "#332435", "#be7556", -8))
BROTA = cadena(len(CASAS) + len(EQUIPOS) + len(GENTE), 1, 1)  # pose en que brota cada cosa
CAE, HOLGURA = (13, 20), 1.42
CHOCA = golpe(*CAE)
ANDA = (24, 29)
CIERRA = 52  # pose en que el último árbol completa el cerco
TRAZA = 57
# Plantilla: ancho, alto, vuelco hacia atrás y pose de cada toque.
PLANTILLA, VUELCO, TOCA = (1.5, 1.05), -16.0, (74, 84, 88)
ARRIBA = (0.12, 1.05, 2.1)
FICHA = (0.56, 0.72)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def hacia(dist, lado=0.0):
    """Un punto en la dirección de la puerta, a `dist` del centro de la isla y `lado` hacia un costado."""
    return gira((lado, -dist), RUMBO + 90)


def en_isla(p):
    return ISLA[0] + p[0], ISLA[1] + p[1], TAPA + p[2]


def bote(f0, alto=0.12):
    """Salto pequeño al recibir un golpe."""
    return pista((f0, 0.0), (f0 + 1, alto), (f0 + 3, 0.0))


# La cúpula espera en lo alto, coge aire y cae: posición y forma, pose a pose.
_ESPERA = pista((1, HOLGURA), (4, HOLGURA - 0.07), (10, HOLGURA + 0.1), (11, HOLGURA + 0.1))
_CAIDA = [dict(v) for v in valores_cae(*CAE, (0.0, 0.0, HOLGURA + 0.1), (0.0, 0.0, 0.0), 0.14)]


def cupula_z(f):
    return _ESPERA(f) if f < CAE[0] else _CAIDA[0][f][2] if f <= CAE[1] else 0.0


def cupula_forma(f):
    return _CAIDA[1].get(f, (1, 1, 1))


# El bote de la isla cuando la golpean la cúpula y la plantilla.
isla_z = pista((CHOCA, 0.0), (CHOCA + 1, -0.06), (CHOCA + 3, 0.025), (CHOCA + 4, 0.0), (TOCA[0], 0.0),
               (TOCA[0] + 1, -0.05), (TOCA[0] + 3, 0.0))
# Quien entra: distancia al centro de la isla. Sube la rampa entre 1.95 y 1.5.
andar = pista((1, 2.06), (22, 2.06), (24, 2.12), (29, 0.74))


def pisa(d):
    t = min(1, max(0, (1.95 - d) / 0.45))
    return SUELO + (TAPA - SUELO) * t


def marcha(f):
    """(apertura de piernas en grados, bote). Empieza y acaba con los pies juntos."""
    a, b = ANDA
    if not a < f < b:
        return 0.0, 0.0
    t, junta = pi * (f - a) / 2.5, min(1, (f - a) / 1.5, (b - f) / 1.5)
    return 27 * sin(t) * junta, 0.035 * abs(cos(t)) * junta


def arboles():
    """[(ángulo, talla, pose en que crece)]: del fondo hacia delante por los dos lados. Los de delante, bajos."""
    salida = []
    for i in range(N_ARBOLES):
        a = 90 + i * 360 / N_ARBOLES
        k = min(i, N_ARBOLES - i)  # 0 al fondo, 7 delante
        talla = 0.45 + 0.355 * (1 + sin(deg(a)))
        f0 = (33, 34, 36, 37, 39, 46, 47, 49)[k] + (0 if i <= N_ARBOLES / 2 else 1) * (0 < k < 5)
        salida.append((a, talla, f0))
    return salida


# Dónde se apoya la plantilla y dónde queda cada ficha, justo detrás.
MUELLE_XY = (ISLA[0] + MUELLE[0], ISLA[1] + MUELLE[1])
SITIOS = ((*MUELLE_XY, TAPA), (ISLA2[0] + 0.02, ISLA2[1] - 0.22, SUELO + 0.03),
          (ISLA3[0] - 0.06, ISLA3[1] - 0.22, SUELO + 0.03))


def plantilla(f):
    """Sale del fondo, pasa por encima de la cúpula, cae ante la isla, salta a las otras dos y vuelve arriba."""
    a, b, c = ((x, y - 0.1, z) for x, y, z in SITIOS)
    aire = (a[0], a[1], 2.16)
    if f <= 71:
        return pista((67, ARRIBA), (71, aire))(f)
    if f <= 74:
        return mezcla(aire, a, ((f - 71) / 3) ** 2)
    for (f0, f1, p, q, h) in ((79, 84, a, b, 1.75), (85, 88, b, c, 1.0)):
        if f <= f1:
            return p if f < f0 else dict(valores_lanza(f0, f1, p, q, h))[f]
    x, y, z = pista((91, c), (95, ARRIBA))(f)
    return x, y, z + 0.7 * sin(pi * min(1, max(0, (f - 91) / 4)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    izquierda, derecha = 2, 12  # dos árboles del cerco

    def copa(i):
        a, talla, _ = arboles()[i]
        return CERCO_R * cos(deg(a)), CERCO_R * sin(deg(a)), SUELO + 0.8 * talla
    x, y, z = ARRIBA
    fx, fy, fz = SITIOS[0]
    escena = dict(
        cupula=en_isla((0, 0, CUP_H)),  # remate de la cúpula (20-100)
        puerta=en_isla((*hacia(1.5), 0.9)),  # piloto del arco (siempre)
        cerco=copa(izquierda),  # copa de un árbol de la izquierda (44-100)
        isla2=(ISLA2[0], ISLA2[1] - RADIO2, SUELO + 0.04),  # borde de trazos (63-100)
        plantilla=(x, y + 0.1, z + 0.55),  # la plantilla, arriba (96-100)
        dominio=en_isla((*CASAS[0][0], 0.6)),  # tejado de una casita (11-100)
        bosque=copa(derecha),  # copa de un árbol de la derecha (44-100)
        esquema=(fx, fy + 0.05, fz + 0.42),  # la ficha de la isla (82-100)
        foco=en_isla((0.1, 0.1, 0.3)),  # centro de la isla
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


def limites(ob, campo, reposo):
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def crece(ob, inicio, fin, desde=HIDE, hasta=1.0, **fases):
    """Crece desde su base hasta su tamaño, se pasa un poco y se asienta."""
    talla = curva(inicio, fin, desde, hasta, **fases)
    graba(ob, "scale", lambda f: (talla(f),) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_isla(escena):
    """Isla de hierba con orilla de arena, saliente para la ficha, senda y rampa. Devuelve el grupo que da el bote."""
    isla = group("Isla", escena, (*ISLA, 0))
    for (x, y), r in (((0, 0), RADIO), (MUELLE, 0.4)):
        cyl(isla, (x, y, SUELO + 0.05), r + 0.07, 0.1, ARENA, 0.035, n=96)
        cyl(isla, (x, y, (SUELO + TAPA) / 2 + 0.02), r, TAPA - SUELO - 0.04, HIERBA, 0.045, n=96)
    ring(isla, (0, 0, TAPA + 0.002), CUP_R + 0.02, 0.016, brass(LATON))  # carril de la cúpula
    cyl(isla, (*MUELLE, TAPA + 0.004), 0.32, 0.02, HIERBA_2, 0.008, n=56)
    for x, y, r in ((-0.35, 0.5, 0.34), (0.55, 0.12, 0.3), (0.1, -0.42, 0.26)):  # claros
        cyl(isla, (x, y, TAPA + 0.003), r, 0.012, HIERBA_2, 0.005, n=40)
    giro = (0, 0, deg(RUMBO + 90))
    for d in (1.2, 0.98, 0.76, 0.54):  # losas de la senda
        lado = 0.03 if d in (1.2, 0.76) else -0.03
        box(isla, (*hacia(d, lado), TAPA + 0.008), (0.28, 0.16, 0.022), SENDA, 0.01, giro)
    x, y = hacia(1.73)
    rampa = group("Rampa", isla, (x, y, (SUELO + TAPA) / 2), giro)
    box(rampa, (0, 0, -0.012), (0.5, 0.5, 0.05), SENDA, 0.012, (deg(22), 0, 0))
    return isla


def hacer_puerta(isla):
    """Arco de latón con piloto, armario de control y barrera. Devuelve la luz menta y la barrera."""
    g = group("Puerta", isla, (*hacia(1.5), TAPA), (0, 0, deg(RUMBO + 90)))
    for s in (-1, 1):
        box(g, (s * 0.3, 0, 0.25), (0.1, 0.12, 0.54), PORCELANA, 0.025)
        box(g, (s * 0.3, 0, 0.02), (0.15, 0.17, 0.06), brass(LATON), 0.015)
    ring(g, (0, 0, 0.5), 0.3, 0.05, PORCELANA, a0=0, a1=pi, rot=FRONT)
    ring(g, (0, -0.045, 0.5), 0.3, 0.014, brass(LATON), a0=0, a1=pi, rot=FRONT)
    cyl(g, (0, -0.03, 0.84), 0.115, 0.1, CARA, 0.02, FRONT, n=36)
    ball(g, (0, -0.075, 0.84), (0.08, 0.05, 0.08), NIEBLA)
    luz = group("Piloto menta", g, (0, -0.085, 0.84))
    ball(luz, Z, (0.1, 0.06, 0.1), lit(mint, 2.0))
    ring(luz, Z, 0.145, 0.02, lit(mint, 1.5), rot=FRONT)
    # Armario de control, a un lado, con pantallita.
    box(g, (0.5, -0.06, 0.2), (0.2, 0.18, 0.4), PORCELANA, 0.03)
    box(g, (0.5, -0.155, 0.28), (0.15, 0.02, 0.13), PANTALLA, 0.008)
    pantalla = group("Pantalla menta", g, (0.5, -0.168, 0.28))
    box(pantalla, Z, (0.12, 0.012, 0.09), lit(mint, 1.5), 0.005)
    barrera = group("Barrera", g, (0.27, -0.09, 0.3))
    box(barrera, (-0.26, 0, 0), (0.54, 0.035, 0.06), PORCELANA, 0.012)
    for i in range(3):
        box(barrera, (-0.12 - i * 0.16, -0.012, 0), (0.07, 0.024, 0.064), lit(amber, 0.6), 0.006)
    cyl(barrera, (0, -0.01, 0), 0.05, 0.06, brass(LATON), 0.01, FRONT, n=24)
    return luz, pantalla, barrera


def hacer_cupula(isla):
    """Jaula de aros finos: cuatro meridianos enteros, paralelos con hueco en la puerta y un remate de cristal."""
    g = group("Cúpula", isla, (0, 0, TAPA))
    for i in range(4):
        a = RUMBO + 22.5 + i * 45
        arco = [(*gira((CUP_R * cos(pi * t / 28), 0), a), CUP_H * sin(pi * t / 28)) for t in range(29)]
        line(g, arco, 0.021, brass(LATON), "Meridiano")
    for h, hueco, grueso in ((0.03, 13, 0.034), (0.45, 13, 0.018), (0.86, 0, 0.018), (1.2, 0, 0.018)):
        r = CUP_R * sqrt(1 - (h / CUP_H) ** 2)
        ring(g, (0, 0, h), r, grueso, brass(LATON), "Paralelo", deg(RUMBO + hueco), deg(RUMBO + 360 - hueco))
    cyl(g, (0, 0, CUP_H), 0.12, 0.05, brass(LATON), 0.015, n=36)
    ball(g, (0, 0, CUP_H + 0.055), 0.06, lit(CELESTE, 0.8), n=20)
    return g


def hacer_casita(par, tejado):
    """Casita de tejado a dos aguas, con puerta, ventana encendida y chimenea. Origen en la base."""
    box(par, (0, 0, 0.19), (0.56, 0.44, 0.38), PORCELANA, 0.025)
    box(par, (0, 0, 0.38), (0.55, 0.3, 0.3), PORCELANA, 0.015, (deg(45), 0, 0))
    for s in (-1, 1):
        box(par, (0, s * 0.145, 0.485), (0.66, 0.4, 0.045), tejado, 0.016, (-s * deg(41), 0, 0))
    box(par, (0, 0, 0.625), (0.68, 0.06, 0.04), brass(LATON), 0.012)
    box(par, (0.16, 0.14, 0.62), (0.1, 0.1, 0.2), "#b9715a", 0.015)
    box(par, (-0.13, -0.225, 0.14), (0.14, 0.02, 0.26), CARA, 0.01)
    box(par, (0.12, -0.225, 0.2), (0.17, 0.02, 0.15), lit(amber, 0.9), 0.01)


def hacer_equipo(par):
    """Ordenador grande sobre una peana baja: pantalla con renglones y teclado."""
    box(par, (0, 0, 0.04), (0.52, 0.4, 0.08), NIEBLA, 0.025)
    box(par, (0, 0.08, 0.13), (0.08, 0.05, 0.14), rims, 0.012)
    box(par, (0, 0.07, 0.34), (0.5, 0.05, 0.34), PORCELANA, 0.028)
    box(par, (0, 0.042, 0.34), (0.43, 0.012, 0.27), PANTALLA, 0.006)
    box(par, (-0.05, 0.032, 0.41), (0.26, 0.01, 0.04), lit(co, 1.2), 0.004)
    box(par, (-0.02, 0.032, 0.33), (0.32, 0.01, 0.03), NIEBLA, 0.004)
    box(par, (0, -0.1, 0.092), (0.34, 0.13, 0.024), CARA, 0.008)


def hacer_persona(par, ropa, pelo, piel):
    """Persona de cabeza grande, con las piernas articuladas. Origen en los pies."""
    g = group("Cuerpo", par, Z, Z, TALLA)
    piernas = []
    for s in (-1, 1):
        p = group("Pierna", g, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.24), 0.09, 0.48, CARA, 0.03, n=20, top=0.095)
        piernas.append(p)
        cyl(g, (s * 0.25, -0.04, 0.68), 0.07, 0.4, ropa, 0.03, (deg(-14), deg(-9 * s), 0), n=20)
        ball(g, (s * 0.075, -0.19, 1.13), (0.024, 0.014, 0.032), ink, n=10)
    cyl(g, (0, 0, 0.69), 0.23, 0.48, ropa, 0.08, n=28, top=0.18)
    ball(g, (0, 0, 1.13), (0.21, 0.2, 0.22), piel, n=20)
    ball(g, (0, 0.06, 1.19), (0.22, 0.18, 0.21), pelo, n=20)
    return piernas


def hacer_arbol(par, tipo):
    """Abeto de tres pisos o haya de copa redonda, de algo más de una unidad de alto."""
    cyl(par, (0, 0, 0.13), 0.075, 0.28, TRONCO, 0.012, n=16, top=0.055)
    if tipo:
        for z, r, h, color in ((0.42, 0.37, 0.5, PINO), (0.74, 0.3, 0.46, PINO_2), (1.04, 0.22, 0.44, PINO_3)):
            cyl(par, (0, 0, z), r, h, color, 0.012, n=28, top=0.03)
    else:
        for x, y, z, r, color in ((-0.1, 0.04, 0.56, 0.29, HAYA), (0.12, -0.02, 0.64, 0.27, HAYA_2),
                                  (0, 0.03, 0.88, 0.25, HAYA)):
            ball(par, (x, y, z), r, color, n=20)


def trazos(par, puntos_, paso, color, grueso):
    """Trazos cortos a lo largo de una línea quebrada en el plano x-z. Los devuelve en orden."""
    salida = []
    for (x0, z0), (x1, z1) in zip(puntos_, puntos_[1:]):
        largo = sqrt((x1 - x0) ** 2 + (z1 - z0) ** 2)
        n = max(1, round(largo / paso))
        giro = pi / 2 if x1 == x0 else -(z1 - z0) / abs(x1 - x0) * pi / 4 * (1 if x1 > x0 else -1)
        for i in range(n):
            t = (i + 0.5) / n
            salida.append(box(par, (x0 + (x1 - x0) * t, 0, z0 + (z1 - z0) * t),
                              (round(largo / n * 0.62, 4), 0.03, grueso), color, 0.01, (0, giro, 0), "Trazo"))
    return salida


def hacer_isla_de_trazos(escena, centro, giro):
    """Dominio posible: solo un contorno de trazos en el suelo y el de una casita. Devuelve el grupo y los trazos."""
    g = group("Isla de trazos", escena, (*centro, SUELO))
    color, marcas = lit(NIEBLA, 1.0), []
    for i in range(14):
        a = -90 + i * 360 / 14
        x, y = gira((RADIO2, 0), a)
        marcas.append(box(g, (x, y, 0.03), (0.18, 0.055, 0.04), color, 0.012, (0, 0, deg(a + 90)), "Trazo"))
    casa = group("Casita de trazos", g, (0.27, 0.06, 0.04), (0, 0, deg(giro)))
    marcas += trazos(casa, ((-0.2, 0), (-0.2, 0.3)), 0.15, color, 0.036)
    marcas += trazos(casa, ((-0.26, 0.32), (0, 0.58), (0.26, 0.32)), 0.19, color, 0.036)
    marcas += trazos(casa, ((0.2, 0.3), (0.2, 0), (-0.2, 0)), 0.15, color, 0.036)
    return g, marcas


def silueta_persona(par, x, y, z, t, color):
    ball(par, (x, y, z + 0.12 * t), (0.085 * t, 0.014, 0.09 * t), color, n=24)
    box(par, (x, y, z - 0.09 * t), (0.3 * t, 0.018, 0.2 * t), color, 0.045 * t)


def silueta_equipo(par, x, y, z, t, color):
    box(par, (x, y, z + 0.05 * t), (0.38 * t, 0.018, 0.27 * t), color, 0.008)
    box(par, (x, y, z - 0.13 * t), (0.07 * t, 0.018, 0.1 * t), color, 0.004)
    box(par, (x, y, z - 0.19 * t), (0.22 * t, 0.018, 0.05 * t), color, 0.006)


def hacer_plantilla(par):
    """Plancha de latón con marco, asas y huecos: persona, ordenador y tres renglones. Origen, abajo en medio."""
    w, h = PLANTILLA
    box(par, (0, 0, h / 2), (w, 0.05, h), brass(LATON), 0.025)
    for s in (-1, 1):
        box(par, (0, -0.02, h / 2 + s * (h / 2 - 0.035)), (w, 0.06, 0.07), brass("#efc277"), 0.02)
        box(par, (s * (w / 2 - 0.035), -0.02, h / 2), (0.07, 0.06, h), brass("#efc277"), 0.02)
        ring(par, (s * 0.42, 0, h), 0.1, 0.025, brass(rims), a0=0, a1=pi, rot=FRONT)
        for z in (0.09, h - 0.09):
            cyl(par, (s * (w / 2 - 0.09), -0.045, z), 0.03, 0.03, brass(rims), 0.008, FRONT, n=16)
    silueta_persona(par, -0.34, -0.026, 0.74, 1.25, ink)
    silueta_equipo(par, 0.33, -0.026, 0.72, 1.35, ink)
    for z in (0.39, 0.28, 0.17):
        box(par, (0, -0.026, z), (1.06, 0.018, 0.062), ink, 0.02)


def hacer_ficha(par):
    """La ficha que deja la plantilla: las mismas siluetas y los mismos tres renglones. Devuelve los encendidos."""
    w, h = FICHA
    box(par, (0, 0, 0.03), (w + 0.06, 0.17, 0.06), brass(LATON), 0.018)
    g = group("Tarjeta", par, (0, 0, 0.05), (deg(VUELCO), 0, 0))
    box(g, (0, 0, h / 2), (w, 0.035, h), brass(LATON), 0.02)
    box(g, (0, -0.014, h / 2), (w - 0.05, 0.03, h - 0.05), MARFIL, 0.014)
    silueta_persona(g, -0.125, -0.03, 0.52, 0.68, CELESTE)
    silueta_equipo(g, 0.125, -0.03, 0.5, 0.58, CELESTE)
    luz = group("Renglones encendidos", g)
    for z in (0.3, 0.2, 0.1):
        box(g, (0, -0.03, z), (0.42, 0.014, 0.05), RENGLON, 0.008)
        box(luz, (0, -0.038, z), (0.44, 0.014, 0.06), lit(co, 1.5), 0.008)
    return luz


def hacer_prado(escena):
    """Prado sobre la peana, con matas, piedras y flores que no estorban."""
    cyl(escena, (0, 0, SUELO - 0.015), 2.93, 0.03, PRADO, 0.01, n=112)
    for x, y, r in ((0.35, 1.95, 0.13), (-2.42, -0.35, 0.12), (0.12, -2.05, 0.1), (2.25, -0.45, 0.11)):
        ball(escena, (x, y, SUELO + 0.02), (r, r * 0.9, r * 0.7), HAYA, n=16)
        ball(escena, (x + r, y + 0.04, SUELO + 0.02), (r * 0.7, r * 0.7, r * 0.55), HAYA_2, n=16)
    for x, y in ((-2.2, -0.78), (0.9, 1.72), (0.02, -2.32), (2.3, -0.1)):
        ball(escena, (x, y, SUELO + 0.01), (0.09, 0.07, 0.05), rims, n=14)


# Montaje ---------------------------------------------------------------------------------------------


def anima_dominio(escena, giro):
    isla = hacer_isla(escena)
    graba(isla, "location", lambda f: (*ISLA, isla_z(f)))
    cosas = [(xy, 0, lambda g, c=color: hacer_casita(g, c)) for xy, color in CASAS]
    cosas += [(xy, giro, hacer_equipo) for xy in EQUIPOS]
    cosas += [(xy, giro + vuelta, lambda g, r=(ropa, pelo, piel): hacer_persona(g, *r))
              for xy, ropa, pelo, piel, vuelta in GENTE]
    for i, ((xy, vuelta, hacer), f0) in enumerate(zip(cosas, BROTA)):
        sitio = group("Sitio", isla, (*xy, TAPA))
        ob = group("Brote", sitio, Z, (0, 0, deg(vuelta)))
        hacer(ob)
        crece(ob, f0, f0 + 3, previo=0, pasa=0.16)
        # Con el golpe de la cúpula saltan, cada cosa a su altura; las personas también cuando se cierra el cerco.
        saltos = [bote(CHOCA, 0.07 + 0.03 * (i % 3))] + ([bote(CIERRA - 1 + i % 2, 0.1)] if i > 5 else [])
        graba(sitio, "location", lambda f, xy=xy, s=saltos: (*xy, TAPA + sum(salto(f) for salto in s)))
        if i > 5:  # miran cómo crece el bosque, a un lado y a otro
            lado = 1 if i % 2 else -1
            mira = pista((33, 0.0), (35, -lado * 12.0), (41, lado * 130.0), (43, lado * 130.0), (45, lado * 130.0),
                         (50, -lado * 40.0), (57, -lado * 40.0), (62, 0.0))
            graba(ob, "rotation_euler", lambda f, v=vuelta, m=mira: (0, 0, deg(v + m(f))))

    cupula = hacer_cupula(isla)
    graba(cupula, "location", lambda f: (0, 0, TAPA + cupula_z(f)))
    graba(cupula, "scale", cupula_forma)

    luz, pantalla, barrera = hacer_puerta(isla)
    for ob in (luz, pantalla):
        visible(ob, (23, FIN))
    alza = curva(23, 27, 0.0, 82.0, previo=0.06, pasa=0.1)
    graba(barrera, "rotation_euler", lambda f: (0, deg(alza(f)), 0))
    # Quien entra: espera fuera, coge carrerilla y se vuelve hacia la cámara cuando llega.
    raiz = group("Quien entra", escena)
    graba(raiz, "location", lambda f: (*(a + b for a, b in zip(ISLA, hacia(andar(f)))),
                                       pisa(andar(f)) + marcha(f)[1] + isla_z(f)))
    dentro = RUMBO - 90
    vuelve = pista((1, dentro), (26, dentro), (29, dentro + 180), (33, dentro + 180), (39, dentro + 60),
                   (45, dentro + 60), (50, dentro + 215), (57, dentro + 215), (62, dentro + 180))
    graba(raiz, "rotation_euler", lambda f: (0, 0, deg(vuelve(f))))
    for s, p in zip((-1, 1), hacer_persona(raiz, "#2fb6c4", "#332435", "#be7556")):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))


def anima_bosque(escena, giro):
    for i, (a, talla, f0) in enumerate(arboles()):
        copa = group("Árbol", escena, (CERCO_R * cos(deg(a)), CERCO_R * sin(deg(a)), SUELO), (0, 0, deg(40 * i)))
        hacer_arbol(copa, i % 3 != 1)
        crece(copa, f0, f0 + 4, 0.17, talla, previo=0.05, pasa=0.1)
        # Una racha cuando se cierra el cerco y un temblor con el primer golpe de la plantilla.
        sacude(copa, 50 + i % 2, 55, (4, 6, 0))
        sacude(copa, TOCA[0], 78, (2, 3, 0))
        limites(copa, "rotation_euler", (0, 0, deg(40 * i)))
    for i, centro in enumerate((ISLA2, ISLA3)):
        g, marcas = hacer_isla_de_trazos(escena, centro, giro)
        for j, m in enumerate(marcas):
            visible(m, (TRAZA + i + j * 4 // len(marcas), FIN))
        sube = pista((TRAZA, -0.1), (60 + i, 0.09), (62 + i, 0.0))
        toca = TOCA[i + 1]
        hunde = pista((toca, 0.0), (toca + 1, 0.05), (toca + 2, 0.0))
        graba(g, "location", lambda f, c=centro, s=sube, h=hunde: (*c, SUELO + s(f) + h(f)))


def anima_esquema(escena, giro):
    p = group("Plantilla", escena)
    graba(p, "location", plantilla)
    # Arriba se ve mayor: mengua al bajar hacia la isla y vuelve a crecer al final.
    brote, lejos = curva(67, 70, HIDE, 1.0, previo=0, pasa=0.1), pista((69, 1.15), (71, 1.0), (93, 1.0), (96, 1.15))
    graba(p, "scale", lambda f: (brote(f) * lejos(f),) * 3)
    inclina = group("Inclinación", p, Z, (deg(VUELCO), 0, deg(giro)))
    hacer_plantilla(inclina)
    balanceo = pista((67, 0.0), (70, 5.0), (74, 0.0), (79, 0.0), (81, -7.0), (84, 0.0), (85, 0.0), (87, 6.0), (88, 0.0),
                     (91, 0.0), (93, -5.0), (95, 1.5), (96, 0.0))
    graba(inclina, "rotation_euler", lambda f: (deg(VUELCO), deg(balanceo(f)), deg(giro)))
    for (x, y, z), toca, salta in zip(SITIOS, TOCA, cadena(3, 92, 1)):
        ve = group("Ficha a la vista", escena, (x, y, z), (0, 0, deg(giro)))
        visible(ve, (toca, FIN))
        ficha = group("Ficha", ve)
        luz = hacer_ficha(ficha)
        graba(ficha, "location", lambda f, b=bote(salta, 0.16): (0, 0, b(f)))
        visible(luz, (95, FIN))


def build(parent, cfg):
    base(parent, 3.1, accent=mint)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_prado(escena)
    anima_dominio(escena, giro)
    anima_bosque(escena, giro)
    anima_esquema(escena, giro)
    return dict(ACCIONES)
