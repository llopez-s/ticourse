"""El plazo de dos años en porcelana: un dial enorme de 24 clavijas, una por mes, con una sola aguja.

La caja menta, inclinada hacia la cámara, lleva un carril oscuro con 24 clavijas. La vuelta se reparte en 25 huecos:
el origen (triángulo marfil) ocupa el suyo, entre la clavija 24 y la 1, para que «cero» y «24» no se confundan. Las
marcas largas de la esfera señalan la 6, la 12 y la 18. Sobre el eje, un bloque hace de sistema. Fuera, a la derecha,
una lupa en un brazo de flexo y una campana en su poste; a la izquierda, una persona que mira.

- `corre`: la aguja recorre las 24 clavijas, que se encienden a su paso; suena la campana y la lupa baja al bloque.
- `cero`: con 14 encendidas, el bloque gira y se abre en una flor ámbar, la lupa cae sobre él y la aguja vuelve al
  origen en sentido contrario, apagando las clavijas.
- `prorroga`: con las 24 encendidas, se levanta la compuerta del borde trasero, asoman en ella tres clavijas ámbar y la
  aguja saca la punta y avanza hasta la tercera.

Las posiciones se calculan en Python pose a pose: entre claves no hay curvas que deriven y las esperas son idénticas.
"""

from math import acos, atan2, cos, pi, radians as deg, sin, sqrt
from props import (
    D, Z, amber, ball, base, box, brass, co, cyl, gold, group, ice, ink, line, link, lit, material, mint, move, ring,
    rims, spin, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (6.6, 0.95, 8, 36)
ACCIONES = dict(corre=[1, 60], cero=[61, 108], prorroga=[109, 150])

# ETAPAS: pose en que empieza cada una y pose en que ya está todo quieto (para parar el plano en la voz).
#   corre     1  toma impulso y recorre el primer año, clavijas 1-12 .............. quieta en 20
#            21  segundo año, clavijas 13-24 ...................................... quieta en 37
#            38  repica la campana y la persona levanta los brazos ................ quieta en 47
#            48  la lupa se despliega y baja al bloque; la base se enciende ....... quieta en 57
#   cero     61  (corte: 14 encendidas) el bloque se encoge, gira y se abre en flor  quieta en 76
#            77  la lupa cae de golpe y rebota; el bloque acusa el golpe .......... quieta en 88
#            89  la aguja vuelve a cero, se pasa y se asienta; clavijas fuera ..... quieta en 104
#   prorroga 109 (corte: 24 encendidas) se levanta la compuerta del borde ......... quieta en 120
#            121 asoman las tres clavijas ámbar (121, 126 y 131) .................. quietas en 125, 130 y 135
#            136 la aguja saca la punta y avanza hasta la tercera ................. quieta en 147

# Puntos en coordenadas del mundo (maqueta en el origen, escala 1); los calcula `puntos_reposo()`.
# origen, mes14, final y sistema valen en cualquier pose. corre: la campana (suena en 38-47). cero: la punta de la
# aguja ya en el origen (desde 104). prorroga: la tercera clavija ámbar (desde 135).
ANCHORS = {
    "origen": (-0.8126, 1.9183, 1.8891),
    "mes14": (-0.9965, -1.7986, 1.0546),
    "final": (-1.2567, 1.683, 1.9881),
    "sistema": (-0.5279, -0.1074, 1.8731),
    "corre": (2.0, -1.55, 1.75),
    "cero": (-0.7125, 1.2063, 1.9449),
    "prorroga": (0.4021, 2.3449, 2.164),
    "foco": (-0.2482, -0.3013, 1.3826),
}
LATE_ANCHORS = {"cero": 104, "prorroga": 135}


def anclas(cfg):
    """Las anclas literales, escaladas como la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# ---------------------------------------------------------------- medidas

SUELO = 0.35
CENTRO = (-0.55, 0.05, 1.28)  # centro de la tapa de la caja
INCLINA, GIRO = 15, CAMERA[2]  # la esfera se inclina hacia la cámara y la mira
MESES, EXTRA = 24, 3
MAYORES = (6, 12, 18)
PASO = 360 / (MESES + 1)  # un hueco más, el del origen
CAJA_R, CAJA_H = 2.3, 0.32
CLAVIJA_R = 1.9
EXTRA_R = 2.62
COMPUERTA = (2.34, 2.86, 24.5)  # radio interior, exterior y media apertura en grados
PUNTA = 1.57  # largo de la aguja
SACA = 0.82  # lo que sale la punta telescópica
BLOQUE_Z = 0.41
BLOQUE_W, BLOQUE_H = 0.36, 0.34  # medio ancho y alto
LUPA_R = 0.57
MANGO = 1.12  # del centro de la lente a la muñeca
POSTE = (2.4, 0.62, 1.85)  # hombro del flexo
BRAZO, ANTEBRAZO = 1.05, 1.5
CAMPANA = (2.0, -1.55, 2.2)  # de donde cuelga


def polar(r, a, z=0.0):
    """Punto de la esfera a `a` grados del origen en el sentido de las agujas del reloj (coordenadas del dial)."""
    return (r * sin(deg(a)), r * cos(deg(a)), z)


def al_mundo(p):
    """Del dial al mundo: inclinación en x y giro en z."""
    x, y, z = p
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(deg(GIRO)), sin(deg(GIRO))
    return (CENTRO[0] + x * c - y * s, CENTRO[1] + x * s + y * c, CENTRO[2] + z)


def puntos_reposo():
    puntos = dict(
        origen=al_mundo(polar(CLAVIJA_R + 0.08, 0, 0.1)),
        mes14=al_mundo(polar(CLAVIJA_R, 14 * PASO, 0.24)),
        final=al_mundo(polar(CLAVIJA_R, MESES * PASO, 0.24)),
        sistema=al_mundo((0, 0, BLOQUE_Z + BLOQUE_H * 0.6)),
        corre=(CAMPANA[0], CAMPANA[1], CAMPANA[2] - 0.45),
        cero=al_mundo(polar(1.3, 0, 0.34)),
        prorroga=al_mundo(polar(EXTRA_R, (MESES + EXTRA) * PASO, 0.3)),
        foco=al_mundo((0.25, -0.35, 0.2)),
    )
    return {k: tuple(round(c, 4) for c in p) for k, p in puntos.items()}


# ---------------------------------------------------------------- ritmo

def suave(t):
    return t * t * (3 - 2 * t)


def cae(t):
    return t * t


def sale(t):
    return 1 - (1 - t) ** 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def curva(*hitos):
    """Valor por pose a partir de hitos (pose, valor[, entrada]). Sin entrada, el tramo arranca y frena suave."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for a, b in zip(hitos, hitos[1:]):
            if f < b[0]:
                return mezcla(a[1], b[1], (b[2] if len(b) > 2 else suave)((f - a[0]) / (b[0] - a[0])))
            if f == b[0]:
                return b[1]
        return hitos[-1][1]
    return valor


def por_accion(corre, cero, prorroga):
    """Una curva por acción. Cada acción arranca de su propio estado: entre ellas hay corte."""
    def valor(f):
        return (corre if f <= ACCIONES["corre"][1] else cero if f <= ACCIONES["cero"][1] else prorroga)(f)
    return valor


def fijo(v):
    return lambda f: v


POSES = range(1, ACCIONES["prorroga"][1] + 1)
BORDES = {f for par in ACCIONES.values() for f in par}


def anima(ob, campo, valor):
    """Clave en cada pose donde algo cambia, a los dos lados de cada espera y en los bordes de cada acción."""
    v = {f: valor(f) for f in POSES}
    claves = [(f, v[f]) for f in POSES if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


M12, M14, M24, M27 = (k * PASO for k in (12, 14, MESES, MESES + EXTRA))

# La aguja, en grados desde el origen. En `cero` tiembla con el bloque y con la lupa antes de volver.
aguja = por_accion(
    curva((1, 0.0), (5, -11.0), (17, M12 + 5), (20, M12), (21, M12), (24, M12 - 11), (34, M24 + 5), (37, M24)),
    curva((64, M14), (66, M14 + 4), (68, M14 - 4), (70, M14 + 3), (72, M14), (83, M14), (84, M14 + 4), (86, M14 - 2),
          (88, M14), (92, M14 + 10), (100, -13.0), (102, 3.0), (104, 0.0)),
    curva((136, M24), (139, M24 - 9), (145, M27 + 5), (147, M27)),
)
saca_punta = por_accion(fijo(0.0), fijo(0.0), curva((136, 0.0), (139, SACA * 1.06), (141, SACA)))


def cuando(accion, k, vuelve=False):
    """Primera pose de la acción en que la aguja alcanza la clavija k (o, al volver, en que la deja atrás)."""
    a, b = ACCIONES[accion]
    for f in range(92 if vuelve else a, b + 1):
        if aguja(f) <= k * PASO if vuelve else aguja(f) >= k * PASO - 0.01:
            return f
    raise ValueError((accion, k))


def brota(f0, pico=1.3):
    """Aparecer en la pose f0 con sobrepaso y asentarse en tres poses."""
    return curva((f0 - 1, HIDE), (f0, 0.8), (f0 + 1, pico), (f0 + 3, 1.0))


# La lupa: 0 recogida sobre su poste, 1 sobre el bloque.
lupa = por_accion(
    curva((48, 0.0), (51, -0.07), (55, 1.05), (57, 1.0)),
    curva((77, 0.0), (80, -0.09), (84, 1.06, cae), (86, 0.9, sale), (88, 1.0, cae)),
    fijo(0.0),
)
campana = por_accion(
    curva((38, 0.0), (40, 34.0), (42, -22.0), (44, 18.0), (46, -8.0), (47, 0.0)), fijo(0.0), fijo(0.0)
)


# ---------------------------------------------------------------- el dial

def prisma(parent, pos, contorno, alto, color, canto=0.015, rot=Z, nombre="Prisma"):
    """Pieza plana de contorno libre (en sentido contrario a las agujas del reloj), con el canto biselado."""
    n = len(contorno)
    vertices = [(x, y, z) for z in (-alto / 2, alto / 2) for x, y in contorno]
    caras = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    caras += [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    malla = D.meshes.new(nombre)
    malla.from_pydata(vertices, [], caras)
    malla.update()
    malla.materials.append(material(color))
    ob = link(nombre, malla, parent, pos, rot)
    if canto:
        bisel = ob.modifiers.new("Canto", "BEVEL")
        bisel.width = canto
        bisel.segments = 2
    return ob


def sector(r0, r1, medio, n=20, dy=0.0):
    """Contorno de un sector de corona centrado en +y, de `medio` grados a cada lado."""
    angulos = [medio - 2 * medio * i / n for i in range(n + 1)]
    fuera = [polar(r1, a) for a in angulos]
    dentro = [polar(r0, a) for a in reversed(angulos)]
    return [(x, y - dy) for x, y, _ in fuera + dentro]


def caja(parent):
    """La caja: pie, patas, cuerpo menta, bisel doble, carril oscuro y esfera clara con sus marcas."""
    x0, y0, _ = CENTRO
    cyl(parent, (x0, y0, 0.6), 1.25, 0.52, PORCELANA, 0.05, n=96)
    cyl(parent, (x0, y0, SUELO + 0.05), 1.4, 0.1, CARA, 0.03, n=96)
    ring(parent, (x0, y0, 0.56), 1.26, 0.022, CELESTE)
    for x in (-1.3, 1.3):  # patas traseras, hasta el fondo de la caja
        cyl(parent, (x0 + x, y0 + 1.5, 0.87), 0.1, 1.04, PORCELANA, 0.03, n=24)
        cyl(parent, (x0 + x, y0 + 1.5, SUELO + 0.03), 0.17, 0.06, CARA, 0.02, n=24)
    d = group("Dial", parent, CENTRO, (deg(INCLINA), 0, deg(GIRO)))
    for a in (155, 205):  # topes de goma delanteros
        cyl(d, polar(2.08, a, -CAJA_H - 0.01), 0.12, 0.06, ink, 0.02, n=24)
    cyl(d, (0, 0, -CAJA_H / 2), CAJA_R, CAJA_H, mint, 0.05, n=144)
    ring(d, (0, 0, -0.2), CAJA_R, 0.018, brass(gold))
    cyl(d, (0, 0, 0.01), CAJA_R - 0.03, 0.04, PORCELANA, 0.015, n=144)
    cyl(d, (0, 0, 0.032), 2.12, 0.02, CARA, 0.005, n=144)
    cyl(d, (0, 0, 0.044), 1.67, 0.04, PORCELANA, 0.012, n=144)
    # Bisel del cristal, abierto: un aro claro y otro de latón, sin vidrio.
    ring(d, (0, 0, 0.06), 2.17, 0.055, PORCELANA)
    ring(d, (0, 0, 0.07), 2.105, 0.018, brass(gold))
    for a in (72, 135, 225, 288):  # tornillos ranurados del aro
        cyl(d, polar(2.25, a, 0.04), 0.042, 0.03, brass(rims), 0.008, n=20)
        box(d, polar(2.25, a, 0.057), (0.06, 0.012, 0.006), ink, 0.002, (0, 0, deg(a + 30)))
    ring(d, (0, 0, 0.066), 1.63, 0.014, brass(gold))
    ring(d, (0, 0, 0.066), 1.12, 0.01, CELESTE)
    cyl(d, (0, 0, 0.068), 0.72, 0.02, NIEBLA, 0.006, n=96)
    for k in range(1, MESES + 1):
        mayor = k in MAYORES
        box(d, polar(1.42 if mayor else 1.53, k * PASO, 0.07), (0.085, 0.3, 0.016) if mayor else (0.026, 0.1, 0.016),
            CARA, 0.004, (0, 0, deg(-k * PASO)))
    # El origen: triángulo marfil en el carril y un tope de latón en el aro.
    prisma(d, (0, CLAVIJA_R, 0.06), [(-0.15, 0.14), (0, -0.16), (0.15, 0.14)], 0.05, lit(ice, 0.5), 0.01,
           nombre="Origen")
    box(d, (0, 2.17, 0.12), (0.2, 0.13, 0.07), brass(gold), 0.02)
    return d


def clavija(parent, k):
    """Clavija apagada (cuerpo gris con collar) y, encima, su gemela encendida. Devuelve la encendida."""
    mayor = k in MAYORES
    r, alto = (0.168, 0.2) if mayor else (0.15, 0.17)
    g = group("Clavija %02d" % k, parent, polar(CLAVIJA_R, k * PASO, 0.04))
    cyl(g, (0, 0, 0.02), r + 0.022, 0.04, brass(gold if mayor else rims), 0.01, n=32)
    cyl(g, (0, 0, 0.06), r * 0.86, 0.09, "#3d5f7c", 0.025, n=32)
    luz = group("Encendida %02d" % k, g)
    cyl(luz, (0, 0, alto / 2 + 0.02), r, alto, lit(mint, 1.0), 0.045, n=32)
    cyl(luz, (0, 0, alto + 0.022), r * 0.5, 0.012, lit(ice, 0.9), 0.004, n=24)
    return luz


def clavijas(dial):
    """Las 24 del plazo: se encienden al paso de la aguja y, desde la 14, se apagan cuando vuelve."""
    for k in range(1, MESES + 1):
        apaga = fijo(HIDE)
        if k <= 14:
            f = cuando("cero", k, vuelve=True)
            apaga = curva((f - 1, 1.0), (f, 1.2), (f + 2, HIDE))
        anima(clavija(dial, k), "scale", por_accion(brota(cuando("corre", k)), apaga, fijo(1.0)))


def compuerta(dial):
    """Compuerta del borde: cerrada cuelga por detrás de la caja y no se ve; al abrirse se levanta como el ala de una
    mesa, por fuera del aro, y de ella asoman las tres clavijas de prórroga, que siguen el giro tras la 24."""
    medio = (MESES + (EXTRA + 1) / 2) * PASO - 360  # ángulo de la segunda clavija ámbar
    r0, r1, abre = COMPUERTA
    marco = group("Borde de la compuerta", dial, Z, (0, 0, deg(-medio)))
    for a in (-16, 0, 16):  # bisagras, en el canto de la caja
        eje = group("Bisagra", marco, polar(r0 - 0.04, a, -0.01), (0, 0, deg(-a)))
        cyl(eje, Z, 0.05, 0.26, brass(gold), 0.012, (0, pi / 2, 0), n=24)
    hoja = group("Compuerta", marco, (0, r0, 0.02))
    prisma(hoja, Z, sector(r0 + 0.02, r1, abre, dy=r0), 0.07, mint, 0.02)
    prisma(hoja, (0, 0, 0.04), sector(r0 + 0.08, r1 - 0.06, abre - 1.4, dy=r0), 0.02, PORCELANA, 0.006)
    prisma(hoja, (0, 0, 0.052), sector(EXTRA_R - 0.19, EXTRA_R + 0.19, abre - 3, dy=r0), 0.012, CARA, 0)
    for x in (-0.16, 0.16):  # tirador
        box(hoja, (x, r1 - r0 + 0.04, 0), (0.05, 0.1, 0.05), brass(gold), 0.015)
    box(hoja, (0, r1 - r0 + 0.08, 0), (0.42, 0.05, 0.05), brass(gold), 0.02)
    alza = curva((109, -90.0), (112, -104.0), (116, 34.0), (118, -9.0), (120, 0.0))
    cerrada = fijo((deg(-90), 0, 0))
    anima(hoja, "rotation_euler", por_accion(cerrada, cerrada, lambda f: (deg(alza(f)), 0, 0)))

    def sitio(giro):  # cerrada, baja hasta quedar entera tras la caja
        return (0, r0, 0.02 - 0.62 * min(1.0, max(0.0, -giro / 90)))

    guardada = fijo(sitio(-90.0))
    anima(hoja, "location", por_accion(guardada, guardada, lambda f: sitio(alza(f))))
    # El pestillo, en el aro, gira un cuarto de vuelta antes de que se levante.
    pestillo = group("Pestillo", marco, (0, 2.17, 0.14))
    box(pestillo, Z, (0.36, 0.07, 0.05), brass(gold), 0.015)
    ball(pestillo, (0, 0, 0.03), 0.045, brass(rims))
    gira = curva((109, 0.0), (112, 100.0), (113, 90.0))
    anima(pestillo, "rotation_euler", por_accion(fijo(Z), fijo(Z), lambda f: (0, 0, deg(gira(f)))))
    for i in range(EXTRA):
        k = MESES + 1 + i
        x, y, _ = polar(EXTRA_R, k * PASO - 360 - medio)
        g = group("Prórroga %d" % (i + 1), hoja, (x, y - r0, 0.05))
        cyl(g, (0, 0, 0.02), 0.18, 0.04, brass(gold), 0.01, n=32)
        cyl(g, (0, 0, 0.15), 0.155, 0.24, lit(amber, 1.0), 0.045, n=32)
        cyl(g, (0, 0, 0.274), 0.08, 0.012, lit(ice, 0.9), 0.004, n=24)
        f, pasa = 120 + 5 * i, cuando("prorroga", k)  # al llegarle la aguja da un respingo
        anima(g, "scale", por_accion(fijo(HIDE), fijo(HIDE), curva(
            (f, HIDE), (f + 1, 0.6), (f + 3, 1.35), (f + 5, 1.0), (pasa - 1, 1.0), (pasa, 1.28), (pasa + 2, 1.0))))


def una_aguja(dial):
    """La aguja: hoja oscura con nervio claro, contrapeso de latón y una punta ámbar telescópica, guardada dentro."""
    g = group("Aguja", dial, (0, 0, 0.3))
    hoja = [(-0.1, -0.95), (0.1, -0.95), (0.075, 1.08), (0.22, 1.02), (0, PUNTA), (-0.22, 1.02), (-0.075, 1.08)]
    prisma(g, Z, hoja, 0.08, CARA, 0.018, nombre="Hoja de la aguja")
    box(g, (0, 0.07, 0.043), (0.036, 1.94, 0.012), ice, 0.004)
    cyl(g, (0, -1.0, 0), 0.25, 0.12, brass(gold), 0.03, n=48)
    cyl(g, (0, -1.0, 0.062), 0.16, 0.02, CARA, 0.006, n=48)
    cyl(g, (0, -1.0, 0.075), 0.06, 0.02, brass(rims), 0.006, n=24)
    cyl(g, Z, 0.24, 0.1, brass(gold), 0.02, n=48)
    punta = group("Punta telescópica", g)
    box(punta, (0, 0.88, 0), (0.07, 0.76, 0.045), brass(gold), 0.012)
    prisma(punta, Z, [(-0.13, 1.14), (0.13, 1.14), (0, 1.49)], 0.05, lit(amber, 0.9), 0.01)
    anima(g, "rotation_euler", lambda f: (0, 0, deg(-aguja(f))))
    anima(punta, "location", lambda f: (0, saca_punta(f), 0))


def sistema(dial):
    """El bloque del eje: caja clara de cuatro paredes con tapas en pico. Al cambiar, gira y se abre en una flor ámbar
    con un prisma en medio. La base se enciende cuando la lupa lo mira."""
    cyl(dial, (0, 0, 0.2), 0.16, 0.34, brass(rims), 0.02, n=32)
    cyl(dial, (0, 0, 0.385), 0.52, 0.04, CARA, 0.012, n=64)
    ring(dial, (0, 0, 0.39), 0.525, 0.016, brass(gold))
    for color, enciende in (
        (mint, por_accion(brota(54, 1.15), fijo(HIDE), fijo(HIDE))),
        (amber, por_accion(fijo(HIDE), brota(84, 1.15), fijo(HIDE))),
    ):
        aro = group("Base encendida", dial, (0, 0, 0.4))
        ring(aro, Z, 0.565, 0.03, lit(color, 1.8))
        anima(aro, "scale", enciende)
    g = group("Sistema", dial, (0, 0, BLOQUE_Z))
    w, h = BLOQUE_W, BLOQUE_H
    abre = curva((65, 0.0), (71, 99.0), (73, 85.0), (75, 90.0))
    giro = por_accion(fijo(Z), lambda f: (deg(abre(f)), 0, 0), fijo(Z))
    for i in range(4):
        lado = group("Lado", g, Z, (0, 0, deg(90 * i)))
        pared = group("Pared", lado, (0, -w, 0))  # bisagra en el canto de abajo
        box(pared, (0, 0.025, h / 2), (2 * w, 0.05, h), PORCELANA, 0.012)
        box(pared, (0, 0.054, h / 2), (2 * w - 0.12, 0.012, h - 0.05), lit(amber, 0.45), 0.004)
        box(pared, (0, -0.006, h - 0.06), (2 * w - 0.02, 0.02, 0.05), CELESTE, 0.006)
        if i == 0:
            for j in range(4):  # rejilla y pilotos del frente
                box(pared, (-0.24 + j * 0.075, -0.006, 0.14), (0.04, 0.02, 0.16), CARA, 0.006)
            for j, c in enumerate((mint, co)):
                cyl(pared, (0.12 + j * 0.13, -0.008, 0.14), 0.042, 0.03, lit(c, 1.5), 0.006, FRONT, n=20)
        else:
            for x in (-0.28, 0.28):
                cyl(pared, (x, -0.004, 0.06), 0.025, 0.02, brass(rims), 0.004, FRONT, n=16)
            box(pared, (0, -0.006, 0.14), (0.34, 0.02, 0.1), NIEBLA, 0.008)
        pico = group("Tapa", pared, (0, 0, h))
        prisma(pico, (0, 0, 0.02), [(-w, 0), (w, 0), (0, w)], 0.036, PORCELANA, 0.008)
        prisma(pico, (0, 0.02, -0.004), [(-w * 0.8, 0), (w * 0.8, 0), (0, w * 0.8)], 0.014, lit(amber, 0.45), 0)
        for y, ancho in ((0.06, 0.36), (0.12, 0.24), (0.18, 0.12)):  # ranuras de ventilación
            box(pico, (0, y, 0.04), (ancho, 0.022, 0.008), CARA, 0.003)
        anima(pared, "rotation_euler", giro)
        anima(pico, "rotation_euler", giro)
    uno = (1.0, 1.0, 1.0)
    nucleo = group("Núcleo", g, (0, 0, 0.02))
    cyl(nucleo, (0, 0, 0.12), 0.23, 0.24, lit(amber, 0.7), 0.03, n=6)
    cyl(nucleo, (0, 0, 0.25), 0.13, 0.03, brass(gold), 0.008, n=6)
    crece = curva((66, uno), (72, (1.35, 1.35, 1.8)), (74, (1.2, 1.2, 1.4)), (75, (1.25, 1.25, 1.5)))
    anima(nucleo, "scale", por_accion(fijo(uno), crece, fijo(uno)))
    vuelta = curva((61, 0.0), (64, 14.0), (72, -236.0), (75, -225.0))
    anima(g, "rotation_euler", por_accion(fijo(Z), lambda f: (0, 0, deg(vuelta(f))), fijo(Z)))

    def golpe(f):  # la lupa llega: el bloque se aplasta y vuelve
        return (f - 1, uno), (f, (1.1, 1.1, 0.82)), (f + 2, (0.97, 0.97, 1.06)), (f + 3, uno)

    encoge = curva((61, uno), (64, (1.1, 1.1, 0.78)), (67, (0.94, 0.94, 1.14)), (69, uno), *golpe(84))
    anima(g, "scale", por_accion(curva(*golpe(54)), encoge, fijo(uno)))


# ---------------------------------------------------------------- lupa, campana y contexto

def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def punto(a, b):
    return sum(p * q for p, q in zip(a, b))


def hacia(v):
    """Giro que lleva el eje z de un tramo a la dirección v."""
    return (0.0, acos(max(-1.0, min(1.0, v[2] / sqrt(punto(v, v))))), atan2(v[1], v[0]))


def una_lupa(parent, cfg):
    """Lupa de aro grande en un flexo de dos tramos. Recogida cuelga sobre su poste; al bajar se tumba de lado y se
    planta ante el bloque, de cara a la cámara, de modo que el bloque se ve por dentro del aro."""
    az, el = deg(cfg.get("angle", CAMERA[2])), deg(cfg.get("elevation", CAMERA[3]))
    derecha = (cos(az), sin(az), 0.0)
    a_camara = (sin(az) * cos(el), -cos(az) * cos(el), sin(el))
    lente = suma(al_mundo((0, 0, BLOQUE_Z + 0.2)), a_camara, 0.95)
    abajo = suma(lente, derecha, MANGO)  # la muñeca, con el mango hacia la derecha
    recogida = (2.3, 0.1, 3.38)

    px, py, pz = POSTE
    cyl(parent, (px, py, SUELO + 0.04), 0.27, 0.08, CARA, 0.025, n=48)
    cyl(parent, (px, py, SUELO + 0.1), 0.19, 0.06, PORCELANA, 0.02, n=48)
    cyl(parent, (px, py, (pz + SUELO) / 2), 0.075, pz - SUELO, PORCELANA, 0.015, n=32)
    for z in (0.75, 1.5):
        cyl(parent, (px, py, z), 0.088, 0.05, CELESTE, 0.012, n=32)
    ball(parent, POSTE, 0.12, brass(gold))

    def muneca(f):
        s = lupa(f)
        if s < 0:  # el impulso la levanta en vertical
            return suma(recogida, (0, 0, 1), -1.2 * s)
        return suma(mezcla(recogida, abajo, s), a_camara, 1.2 * max(0.0, s * (1 - s)))  # rodea el dial por delante

    # Desde otro punto de vista la lupa queda más lejos del poste: los tramos se hacen justo lo bastante largos.
    lejos = max(sqrt(punto(v, v)) for v in (suma(muneca(f), POSTE, -1) for f in POSES))
    largo = max(1.0, 1.02 * lejos / (BRAZO + ANTEBRAZO))
    brazo, antebrazo = BRAZO * largo, ANTEBRAZO * largo

    def codo(f):
        """Codo del flexo: hacia atrás cuando está recogido y hacia abajo cuando se estira."""
        v = suma(muneca(f), POSTE, -1)
        d2 = punto(v, v)
        d = sqrt(d2)
        a = (brazo ** 2 - antebrazo ** 2 + d2) / (2 * d)
        fuera = suma((-0.35, 1.0, 0.0), (0.35, -1.0, -1.0), min(1.0, max(0.0, lupa(f))))
        n = suma(fuera, v, -punto(fuera, v) / d2)
        return suma(suma(POSTE, v, a / d), n, sqrt((brazo ** 2 - a ** 2) / punto(n, n)))

    def tramo(nombre, largo, desde, hasta):
        g = group(nombre, parent, desde(1))
        cyl(g, (0, 0, largo / 2), 0.05, largo, PORCELANA, 0.012, n=24)
        for z in (0.16, largo - 0.16):
            cyl(g, (0, 0, z), 0.062, 0.06, CELESTE, 0.012, n=24)
        ball(g, (0, 0, largo), 0.095, brass(gold))
        anima(g, "location", desde)
        anima(g, "rotation_euler", lambda f: hacia(suma(hasta(f), desde(f), -1)))

    tramo("Brazo", brazo, fijo(POSTE), codo)
    tramo("Antebrazo", antebrazo, codo, muneca)

    soporte = group("Lupa", parent, recogida, (pi / 2 - el, 0, az))
    anima(soporte, "location", muneca)
    g = group("Lente y mango", soporte)
    anima(g, "rotation_euler", lambda f: (0, 0, deg(90 * (1 - max(0.0, lupa(f))))))
    cyl(g, (-0.27, 0, 0), 0.075, 0.5, CARA, 0.03, (0, pi / 2, 0), n=32)
    for x in (-0.06, -0.5):
        cyl(g, (x, 0, 0), 0.088, 0.06, brass(gold), 0.015, (0, pi / 2, 0), n=32)
    ring(g, (-MANGO, 0, 0), LUPA_R, 0.07, CELESTE)
    ring(g, (-MANGO, 0, 0.045), LUPA_R - 0.045, 0.022, brass(gold))
    for a0, a1 in ((1.9, 2.7), (2.85, 3.0)):  # reflejos del vidrio
        ring(g, (-MANGO, 0, 0.02), LUPA_R - 0.14, 0.018, lit(ice, 1.2), a0=a0, a1=a1)


def una_campana(parent):
    """Campana de latón que cuelga de un poste; el badajo va a la contra."""
    cx, cy, cz = CAMPANA
    qx, qy = cx + 0.44, cy + 0.12
    cyl(parent, (qx, qy, SUELO + 0.04), 0.2, 0.08, CARA, 0.025, n=48)
    cyl(parent, (qx, qy, (cz + SUELO) / 2 + 0.04), 0.055, cz - SUELO + 0.08, PORCELANA, 0.015, n=24)
    line(parent, [(qx, qy, cz + 0.06), (cx - 0.08, cy - 0.02, cz + 0.06)], 0.045, PORCELANA)
    line(parent, [(qx, qy, cz - 0.3), (cx + 0.2, cy + 0.05, cz + 0.04)], 0.026, CELESTE)
    ball(parent, (qx, qy, cz + 0.1), 0.085, brass(gold))
    giro = deg(CAMERA[2])
    g = group("Campana", parent, CAMPANA, (0, 0, giro))
    ring(g, Z, 0.06, 0.02, brass(rims), rot=FRONT)
    cyl(g, (0, 0, -0.1), 0.08, 0.08, brass(gold), 0.02, n=32)
    ball(g, (0, 0, -0.27), (0.25, 0.25, 0.18), brass(gold), n=40)
    cyl(g, (0, 0, -0.42), 0.35, 0.32, brass(gold), 0.02, n=64, top=0.245)
    cyl(g, (0, 0, -0.6), 0.4, 0.07, brass(gold), 0.025, n=64, top=0.36)
    ring(g, (0, 0, -0.5), 0.335, 0.014, brass(rims))
    badajo = group("Badajo", g, (0, 0, -0.3))
    cyl(badajo, (0, 0, -0.18), 0.022, 0.3, ink, 0.006, n=16)
    ball(badajo, (0, 0, -0.38), 0.085, CARA)
    anima(g, "rotation_euler", lambda f: (0, deg(campana(f)), giro))
    anima(badajo, "rotation_euler", lambda f: (0, deg(-0.7 * campana(f)), 0))


def persona(parent):
    """Quien lleva la cuenta: de pie ante la caja, con cabeza y brazos articulados. Reacciona a cada etapa."""
    x, y, piel = -2.31, -1.65, "#be7556"
    g = group("Persona", parent, (x, y, SUELO), (0, 0, deg(38)), 0.8)
    for s in (-1, 1):
        cyl(g, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(g, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
    cyl(g, (0, 0, 0.68), 0.22, 0.46, co, 0.08, top=0.18)
    brazos = []
    for s in (-1, 1):
        b = group("Brazo de la persona", g, (s * 0.23, -0.02, 0.86))
        cyl(b, (0, -0.02, -0.18), 0.065, 0.38, co, 0.03, (deg(-14), deg(-8 * s), 0))
        ball(b, (s * 0.01, -0.08, -0.38), 0.07, piel)
        brazos.append(b)
    cyl(g, (0, 0, 0.94), 0.08, 0.1, piel)
    cabeza = group("Cabeza", g, (0, 0, 0.98))
    ball(cabeza, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(cabeza, (0, 0.06, 0.21), (0.21, 0.17, 0.2), "#332435")
    for s in (-1, 1):
        ball(cabeza, (s * 0.075, -0.18, 0.15), (0.02, 0.012, 0.028), ink)
    # Brazos (0 abajo, 1 en alto), mirada (grados hacia la derecha) y salto.
    nada = fijo(0.0)
    festeja = curva((38, 0.0), (41, 1.08), (43, 1.0), (49, 1.0), (54, 0.0))
    susto = curva((83, 0.0), (85, 0.45), (88, 0.0))
    avisa = curva((141, 0.0), (145, 1.08), (147, 1.0))
    for s, b in zip((-1, 1), brazos):  # suben por delante
        sube = por_accion(festeja, susto, avisa if s > 0 else nada)
        anima(b, "rotation_euler", lambda f, sube=sube: (deg(-160 * sube(f)), 0, 0))
    mira = por_accion(
        curva((1, 10.0), (5, 34.0), (17, -8.0), (21, -8.0), (34, 34.0), (38, 34.0), (41, 14.0)),
        curva((61, 12.0), (65, 36.0), (77, 36.0), (81, 22.0), (92, 22.0), (101, 40.0)),
        curva((109, 12.0), (113, 42.0), (136, 42.0), (140, 30.0)),
    )
    anima(cabeza, "rotation_euler", lambda f: (deg(-9), 0, deg(mira(f))))
    bote = por_accion(
        curva((38, 0.0), (41, 0.14, sale), (43, 0.0, cae), (45, 0.07, sale), (47, 0.0, cae)),
        curva((83, 0.0), (85, 0.12, sale), (87, 0.0, cae)),
        curva((143, 0.0), (145, 0.1, sale), (147, 0.0, cae)),
    )
    anima(g, "location", lambda f: (x, y, SUELO + bote(f)))


def contexto(parent):
    """Una planta junto al poste y una taza en el borde de la peana."""
    g = group("Planta", parent, (2.68, -0.42, SUELO))
    cyl(g, (0, 0, 0.13), 0.13, 0.26, PORCELANA, 0.03, n=32, top=0.17)
    cyl(g, (0, 0, 0.262), 0.15, 0.02, "#4a3328", 0.005, n=32)
    for i, (a, l) in enumerate(((20, 0.42), (95, 0.5), (170, 0.4), (245, 0.46), (320, 0.52))):
        dx, dy = cos(deg(a)), sin(deg(a))
        line(g, [(0, 0, 0.26), (0.06 * dx, 0.06 * dy, 0.26 + l * 0.6), (0.14 * dx, 0.14 * dy, 0.26 + l)], 0.014,
             "#2f8f72", soft=True)
        ball(g, (0.15 * dx, 0.15 * dy, 0.28 + l), (0.085, 0.05, 0.13), ("#37a683", "#2f8f72")[i % 2], n=20)
    t = group("Taza", parent, (1.2, -2.5, SUELO), (0, 0, deg(-20)))
    cyl(t, (0, 0, 0.012), 0.19, 0.024, NIEBLA, 0.008, n=32)
    cyl(t, (0, 0, 0.12), 0.1, 0.2, PORCELANA, 0.02, n=32, top=0.12)
    cyl(t, (0, 0, 0.218), 0.1, 0.012, "#6b4632", 0.003, n=32)
    ring(t, (0.13, 0, 0.13), 0.06, 0.018, PORCELANA, rot=FRONT)


def build(parent, cfg):
    base(parent, 3.1)
    dial = caja(parent)
    clavijas(dial)
    compuerta(dial)
    una_aguja(dial)
    sistema(dial)
    una_lupa(parent, cfg)
    una_campana(parent)
    persona(parent)
    contexto(parent)
    return dict(ACCIONES)
