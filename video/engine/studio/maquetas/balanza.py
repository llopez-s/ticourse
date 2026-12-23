"""La balanza: una grande de latón, de dos platillos, para comparar dos cosas que pesan. Vale para cualquier pista.

Cruz calada, columna torneada, cadenas de eslabones y platillos de latón sobre un zócalo de nogal. Un fiel largo señala
el centro de una escala de marfil y arriba hay un farol: apagado, ámbar cuando se vence y menta cuando se iguala. Lo que
se compara son formas neutras: tres pesas celestes a la izquierda y una violeta, de seis caras, a la derecha. No hay
letras: los nombres los ponen los rótulos del montaje. Alrededor, la pesera de madera, un cuaderno, unos libros
y una planta.

- `carga`: las tres pesas suben de la pesera y caen, una detrás de otra, en el platillo izquierdo. El freno sujeta la
  cruz, así que solo se mece el platillo.
- `inclina`: gira el mando, la horquilla baja y suelta la cruz: se vence hacia la izquierda, el fiel se va al otro lado
  y el farol se pone ámbar.
- `equilibra`: la pesa violeta se encoge sobre su muelle y salta en arco al platillo derecho. La cruz se mece, cada vez
  menos, hasta quedar a nivel; se encienden en menta el farol, el centro de la escala y el borde de la peana.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  carga       1 las tres pesas suben, en cadena, y se quedan en el aire                         reposo 18-19
             19 cae la grande (golpea en 23)                                                    reposo 27-28
             28 cae la mediana (golpea en 32)                                                   reposo 36-37
             37 cae la pequeña (golpea en 41)                                                   reposo 45-48
  inclina    47 gira el mando y baja la horquilla: la cruz queda libre                          reposo 61-62
             62 la cruz se vence (tope en 72); farol ámbar desde 69                             reposo 79-81
  equilibra  81 la pesa violeta se encoge sobre el muelle                                       reposo 87-88
             88 salta (arco) y cae en el platillo en 97; la cruz pasa del nivel (106), vuelve
                (112) y se asienta (118); luz menta desde 118                                   reposo 118-120

Los platillos cuelgan de la punta de la cruz con el giro contrario al suyo, y por eso siempre están a nivel. Es también
el ejemplo de `maquetas.gestos`: usa los cinco.

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira. Así, a nivel
se ve a nivel. Con otro `angle`, la cruz nivelada sale inclinada en pantalla y se lee mal: no lo cambies.
"""

from math import atan2, cos, hypot, pi, sin, radians as deg

import bmesh

from maquetas.gestos import cadena, cae, gesto, golpe, lanza, sacude
from props import D, Z, amber, ball, base, box, brass, cyl, gold, group, ice, ink, line, link, lit, material
from props import rims, ring, violet, zoom

CAMERA = (6.6, 1.72, -12, 15)
ACCIONES = dict(carga=[1, 46], inclina=[47, 80], equilibra=[81, 120])
# Poses donde la silueta llega más lejos: las pesas en lo alto, la cruz pasada de largo, lo alto del arco y la vuelta.
EXTREMOS = [10, 13, 16, 72, 94, 106]
# Las pesas ya en el platillo; el platillo abajo, tras el asiento; la pesa violeta en su sitio y todo a nivel.
LATE_ANCHORS = {"carga": 46, "inclina": 79, "equilibra": 118}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "izquierda": (-2.0444, -0.3833, 1.83),  # borde de delante del platillo, a nivel (1-62 y desde 118)
    "derecha": (1.7117, -1.1817, 1.83),  # el otro platillo, a nivel (1-62 y desde 118)
    "carga": (-1.8988, 0.3014, 2.085),  # las tres pesas en el platillo (46-62 y desde 118)
    "inclina": (-1.9886, -0.3952, 1.3655),  # el platillo izquierdo, abajo (79-97)
    "equilibra": (1.8157, -0.6926, 2.035),  # la pesa violeta en el platillo (desde 118)
    "pesa": (0.5012, -2.3557, 1.335),  # la pesa violeta en su muelle (hasta 82)
    "freno": (-0.1674, -0.7874, 0.615),  # el mando, en el zócalo (siempre)
    "fiel": (-0.0624, -0.2934, 1.45),  # la punta del fiel, a nivel (1-62 y desde 118)
    "luz": (0.0, 0.0, 4.11),  # el farol (siempre)
    "foco": (-0.0624, -0.2934, 2.3),
}

FRONT = (pi / 2, 0, 0)
HIDE = 0.0001
S = 0.375  # el tapete
FIN = ACCIONES["equilibra"][1]

LATON = "#cf7f35"  # algo más cálido: el plato refleja el cielo azul del estudio
# Con luz propia, el ámbar y la menta de la marca salen casi blancos: estos dan ese color ya encendidos.
AMBAR, MENTA = "#ffbf1f", "#18c79c"
MARFIL = "#f3e6c8"
CELESTE = "#62a6e6"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4522", "#935a30", "#54301a"
VINO, VINO_2 = "#6a1f3f", "#8a2c52"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# La cruz: altura del eje, medio brazo y giro cuando se vence a la izquierda.
EJE, BRAZO, VENCE = 3.45, 1.92, -14.0
# El platillo, medido desde el gancho: corona de donde salen las cadenas, borde y fondo.
CORONA, BORDE, FONDO, RADIO = -0.24, -1.62, -1.715, 0.9
CADENAS = (75, 190, 350)  # abiertas por delante: por ahí entran las pesas
# Pesas celestes: radio, alto, sitio en el platillo y sitio en la pesera (x, y). En orden de caída.
PESAS = (
    (0.27, 0.42, (0.0, 0.2), (-1.66, -1.72)),
    (0.22, 0.34, (-0.31, -0.25), (-1.08, -1.72)),
    (0.18, 0.27, (0.26, -0.29), (-0.59, -1.72)),
)
GOLPES = (2.4, 1.9, 1.5)  # grados que se mece el platillo con cada pesa
PESERA = S + 0.17
ALTO, DELANTE = 1.3, -1.4  # dónde esperan en el aire: sobre el fondo del platillo y hacia quien mira
# La pesa violeta: radio, alto, pie del muelle (x, y, z), muelle suelto y encogido.
PRISMA_R, PRISMA_H = 0.3, 0.52
MUELLE, SUELTO, ENCOGIDO = (0.98, -1.9, S + 0.5), 0.2, 0.09
DESTINO = (0.0, -0.04)
ARCO = 1.1
MANDO = (0.0, -0.745, S + 0.24)


# Geometría pura --------------------------------------------------------------------------------------


def punta(lado, giro):
    """La punta de la cruz, con el eje girado `giro` grados (negativo: se vence a la izquierda)."""
    a = deg(giro)
    return lado * BRAZO * cos(a), 0.0, EJE - lado * BRAZO * sin(a)


def vuelos():
    """Salida, espera y llegada de cada pesa celeste, desde el gancho del platillo izquierdo."""
    filas = []
    for i, (_, _, (x, y), (px, py)) in enumerate(PESAS):
        filas.append(((px + BRAZO, py, PESERA - EJE), ((i - 1) * 0.58, DELANTE, FONDO + ALTO), (x, y, FONDO)))
    return filas


def salto():
    """Salida y llegada de la pesa violeta, en la escena y con la cruz vencida."""
    x, y, z = MUELLE
    a, _, c = punta(1, VENCE)
    return (x, y, z + ENCOGIDO), (a + DESTINO[0], DESTINO[1], c + FONDO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    fondo = EJE + FONDO
    baja = punta(-1, VENCE)
    escena = dict(
        izquierda=(-BRAZO, -0.8, EJE + BORDE),
        derecha=(BRAZO, -0.8, EJE + BORDE),
        carga=(-BRAZO, -0.1, fondo + 0.35),
        inclina=(baja[0], -0.8, baja[2] + BORDE),
        equilibra=(BRAZO, -0.3, fondo + 0.3),
        pesa=(MUELLE[0], MUELLE[1] - PRISMA_R, MUELLE[2] + SUELTO + 0.26),
        freno=(MANDO[0], MANDO[1] - 0.06, MANDO[2]),
        fiel=(0.0, -0.3, EJE - 2.0),
        luz=(0.0, 0.0, EJE + 0.66),
        foco=(0.0, -0.3, 2.3),
    )
    c, s = cos(deg(CAMERA[2])), sin(deg(CAMERA[2]))
    return {k: (round(x * c - y * s, 4), round(x * s + y * c, 4), round(z, 4)) for k, (x, y, z) in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Herramientas ----------------------------------------------------------------------------------------


def torno(par, perfil, color, pos=Z, nombre="Torneado", n=72):
    """Pieza torneada: `perfil` son puntos (radio, altura) de abajo arriba, con el eje en z."""
    b = bmesh.new()
    aros = []
    for r, z in perfil:
        if r < 1e-5:
            aros.append([b.verts.new((0, 0, z))])
        else:
            aros.append([b.verts.new((r * cos(2 * pi * i / n), r * sin(2 * pi * i / n), z)) for i in range(n)])
    for a, c in zip(aros, aros[1:]):
        for i in range(n):
            j = (i + 1) % n
            cara = [a[i % len(a)], a[j % len(a)], c[j % len(c)], c[i % len(c)]]
            b.faces.new(list(dict.fromkeys(cara)))
    bmesh.ops.recalc_face_normals(b, faces=list(b.faces))
    for f in b.faces:
        f.smooth = True
    for e in b.edges:
        if e.is_manifold and e.calc_face_angle(0) > deg(38):
            e.smooth = False
    datos = D.meshes.new(nombre)
    b.to_mesh(datos)
    b.free()
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos)


def placa(par, contornos, fondo, color, pos=Z, nombre="Placa", canto=0.012):
    """Chapa de frente recortada: el primer contorno (x, z) es el borde; los demás son huecos."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for puntos_ in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(puntos_) - 1)
        for p, (x, z) in zip(sp.points, puntos_):
            p.co = (x, z, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, FRONT)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` es un grupo sin otra animación de escala."""
    claves = []
    for f in range(1, FIN + 1):
        v = 1 if any(a <= f <= b for a, b in tramos) else HIDE
        antes = claves[-1][1] if claves else None
        if v != antes:
            if claves and claves[-1][0] < f - 1:
                claves.append((f - 1, antes))
            claves.append((f, v))
    return zoom(ob, *claves)


# Piezas ----------------------------------------------------------------------------------------------


def pesa(par, r, h, color, caras=0):
    """Pesa con el origen en la base: cuerpo de esmalte, dos aros y pomo de latón. Con `caras`, un prisma."""
    g = group("Pesa", par)
    if caras:
        cyl(g, (0, 0, h * 0.5), r, h, color, 0.035, (0, 0, pi / caras), n=caras)
        cyl(g, (0, 0, h * 0.2), r * 1.015, h * 0.1, brass(), 0.01, (0, 0, pi / caras), n=caras)
        cyl(g, (0, 0, h + 0.012), r * 0.7, 0.03, brass(), 0.01, n=40)
    else:
        torno(g, ((0, 0), (r * 0.94, 0), (r, 0.02), (r, h * 0.8), (r * 0.93, h * 0.92), (r * 0.76, h), (0, h)), color)
        for z in (0.16, 0.7):
            torno(g, ((r * 0.98, h * z), (r * 1.03, h * z + 0.008), (r * 1.03, h * z + 0.03),
                (r * 0.98, h * z + 0.038)),
                  brass())
    k = r / 0.27
    torno(g, ((0, h), (r * 0.5, h), (r * 0.46, h + 0.025 * k), (0.05 * k, h + 0.045 * k), (0.045 * k, h + 0.08 * k),
              (0.09 * k, h + 0.115 * k), (0.1 * k, h + 0.15 * k), (0.075 * k, h + 0.19 * k), (0, h + 0.205 * k)),
                  brass())
    return g


def eslabones(par, a, b, malla):
    """Cadena de `a` a `b`: eslabones ovalados, girados un cuarto de vuelta uno sí y otro no."""
    v = tuple(q - p for p, q in zip(a, b))
    largo = hypot(*v)
    n = max(2, round(largo / 0.088))
    giro = (0, atan2(hypot(v[0], v[1]), v[2]), atan2(v[1], v[0]))
    g = group("Cadena", par, a, giro)
    for i in range(n):
        link("Eslabón", malla, g, (0, 0, largo * (i + 0.5) / n), (pi / 2, 0, pi / 2 * (i % 2)))
    return g


def eslabon():
    datos = D.curves.new("Eslabón", "CURVE")
    datos.dimensions = "3D"
    datos.bevel_depth = 0.0125
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(15)
    for i, p in enumerate(sp.points):
        t = 2 * pi * i / 16
        p.co = (0.033 * cos(t), 0.036 * sin(t) + (0.024 if sin(t) > 0 else -0.024), 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(brass("#e0a85a"))
    return datos


def platillo(cruz, lado, malla):
    """Colgante en la punta de la cruz. Devuelve (contragiro, vaivén): el primero lo mantiene a nivel."""
    nivel = group("Colgante", cruz, (lado * BRAZO, 0, 0))
    g = group("Vaivén", nivel)
    ring(g, (0, 0, -0.075), 0.06, 0.018, brass(), rot=FRONT)
    cyl(g, (0, 0, -0.17), 0.018, 0.1, brass(), 0.004, n=16)
    torno(g, ((0, CORONA - 0.03), (0.1, CORONA - 0.02), (0.115, CORONA), (0.07, CORONA + 0.03),
        (0, CORONA + 0.05)), brass(), n=40)
    for a in CADENAS:
        c, s = cos(deg(a)), sin(deg(a))
        r = RADIO - 0.045
        eslabones(g, (0.075 * c, 0.075 * s, CORONA - 0.02), (r * c, r * s, BORDE + 0.035), malla)
        ball(g, (r * c, r * s, BORDE + 0.015), 0.034, brass(), n=16)
    # Plato con grueso: por fuera, de abajo arriba; por dentro, del borde al fondo.
    torno(g, ((0, FONDO - 0.05), (0.2, FONDO - 0.05), (0.66, FONDO - 0.035), (0.82, FONDO + 0.02),
        (RADIO - 0.01, BORDE - 0.02),
              (RADIO + 0.012, BORDE), (RADIO, BORDE + 0.018), (RADIO - 0.03, BORDE + 0.008), (0.79, FONDO + 0.045),
              (0.66, FONDO), (0, FONDO)), brass(LATON), nombre="Plato", n=112)
    torno(g, ((0, FONDO - 0.11), (0.09, FONDO - 0.1), (0.12, FONDO - 0.07), (0.2, FONDO - 0.045),
        (0, FONDO - 0.04)), brass(), n=40)
    ring(g, (0, 0, FONDO + 0.001), 0.645, 0.006, brass("#a8692c"))
    return nivel, g


def hacer_cruz(escena):
    """La cruz con su eje, el fiel y los tornillos de ajuste. Gira alrededor de su origen."""
    g = group("Cruz", escena, (0, 0, EJE))
    izq = [(-BRAZO + 0.03, -0.045), (-BRAZO - 0.05, 0.0), (-BRAZO + 0.03, 0.05)]
    arriba = [(x, 0.05 + 0.2 * (1 - abs(x) / BRAZO) ** 1.35) for x in [(-1.85 + 3.7 * i / 36) for i in range(37)]]
    abajo = [(-x, -0.045 - 0.11 * (1 - abs(x) / BRAZO) ** 1.1) for x, _ in arriba]
    borde = izq + arriba + [(-x, z) for x, z in reversed(izq)] + abajo
    huecos = []
    for s in (-1, 1):  # tres ventanas por brazo, cada vez más bajas
        for x0, x1 in ((0.3, 0.68), (0.76, 1.1), (1.18, 1.46)):
            def alto(x, k):
                t = 1 - x / BRAZO
                return (0.05 + 0.2 * t ** 1.35 - 0.055) if k else (-0.045 - 0.11 * t ** 1.1 + 0.05)
            forma = [(x0 + 0.03, alto(x0, 1)), (x1 - 0.02, alto(x1, 1)), (x1, 0.0), (x1 - 0.02, alto(x1, 0)),
                     (x0 + 0.03, alto(x0, 0)), (x0, 0.0)]
            huecos.append([(s * x, z) for x, z in (forma if s < 0 else forma[::-1])])
    placa(g, [borde] + huecos, 0.11, brass(), nombre="Cruz calada", canto=0.014)
    for s in (-1, 1):
        # Punta: horquilla, eje y tornillo de ajuste con dos tuercas.
        ring(g, (s * BRAZO, 0, 0), 0.075, 0.026, brass(), rot=FRONT)
        cyl(g, (s * BRAZO, 0, 0), 0.03, 0.16, brass(rims), 0.008, FRONT, n=20)
        cyl(g, (s * (BRAZO + 0.17), 0, 0), 0.016, 0.24, brass(rims), 0.003, (0, pi / 2, 0), n=16)
        for x in (0.15, 0.22):
            cyl(g, (s * (BRAZO + x), 0, 0), 0.05, 0.045, brass(), 0.01, (0, pi / 2, 0), n=24)
    # Eje, por delante de la horquilla de la columna.
    cyl(g, (0, -0.01, 0), 0.06, 0.42, brass(rims), 0.01, FRONT, n=32)
    cyl(g, (0, -0.225, 0), 0.19, 0.05, brass(), 0.016, FRONT, n=56)
    cyl(g, (0, -0.255, 0), 0.135, 0.03, MARFIL, 0.01, FRONT, n=48)
    cyl(g, (0, -0.28, 0), 0.05, 0.04, brass(), 0.012, FRONT, n=24)
    # El fiel: aguja larga con nudos y punta de flecha.
    placa(g, [[(-0.03, -0.15), (-0.016, -1.6), (-0.055, -1.66), (0, -1.97), (0.055, -1.66), (0.016, -1.6),
        (0.03, -0.15)]],
          0.03, brass(rims), (0, -0.3, 0), "Fiel", 0.006)
    for z in (-0.42, -1.6):
        ball(g, (0, -0.3, z), 0.048, brass(), n=20)
    return g


def hacer_columna(escena):
    """Columna, horquilla del eje, escala y farol. Devuelve la horquilla del freno y las luces."""
    z0 = S + 0.5
    torno(escena, ((0, z0), (0.44, z0), (0.45, z0 + 0.04), (0.4, z0 + 0.07), (0.33, z0 + 0.09), (0.31, z0 + 0.13),
        (0.24, z0 + 0.17),
                   (0.17, z0 + 0.23), (0.15, z0 + 0.32), (0.19, z0 + 0.37), (0.19, z0 + 0.42), (0.14, z0 + 0.46),
                   (0.105, z0 + 0.56), (0.1, z0 + 1.2), (0.092, 2.9), (0.15, 2.93), (0.16, 2.97), (0.12, 3.01),
                       (0.1, 3.07), (0.17, 3.13), (0.17, 3.17), (0, 3.17)),
          brass(), nombre="Columna")
    for i in range(12):  # estrías
        a = 2 * pi * i / 12
        cyl(escena, (0.103 * cos(a), 0.103 * sin(a), z0 + 1.2), 0.013, 1.2, brass("#c98a40"), 0.004, n=10)
    # Horquilla que abraza la cruz, con puente por encima.
    for y in (-0.12, 0.12):
        placa(escena, [[(-0.15, -0.3), (-0.13, 0.02), (-0.09, 0.32), (0.09, 0.32), (0.13, 0.02), (0.15, -0.3)]],
            0.05, brass(),
              (0, y, EJE), "Horquilla")
    box(escena, (0, 0, EJE + 0.335), (0.3, 0.34, 0.05), brass(), 0.018)
    f = EJE + 0.36
    torno(escena, ((0, f), (0.13, f), (0.1, f + 0.03), (0.06, f + 0.05), (0.06, f + 0.08), (0.15, f + 0.12),
        (0.17, f + 0.16), (0, f + 0.16)),
          brass(), n=48)
    ball(escena, (0, 0, f + 0.3), 0.175, "#d5e3ea", n=40)
    for a in range(0, 360, 60):  # jaula
        c = [(0.186 * cos(deg(t)) * cos(deg(a)), 0.186 * cos(deg(t)) * sin(deg(a)),
            f + 0.3 + 0.186 * sin(deg(t))) for t in range(-52, 91, 12)]
        line(escena, c, 0.009, brass())
    torno(escena, ((0, f + 0.46), (0.07, f + 0.465), (0.05, f + 0.5), (0.02, f + 0.52), (0.035, f + 0.55),
        (0, f + 0.59)), brass(), n=32)
    luces = []
    for color in (AMBAR, MENTA):
        l = group("Farol encendido", escena, (0, 0, f + 0.3))
        ball(l, Z, 0.181, lit(color, 0.75), n=40)
        for a in range(0, 181, 30):  # rayos
            if a == 90:
                continue
            box(l, (0.36 * cos(deg(a)), -0.02, 0.36 * sin(deg(a))), (0.14, 0.03, 0.03), lit(color, 0.75), 0.012,
                (0, -deg(a), 0))
        luces.append(l)

    # Escala de marfil: sector con el centro en el eje de la cruz.
    def arco(r, a, b, n=24):
        return [(r * sin(deg(a + (b - a) * i / n)), -r * cos(deg(a + (b - a) * i / n))) for i in range(n + 1)]

    placa(escena, [arco(1.76, -21, 21) + arco(2.24, 21, -21)], 0.05, brass(), (0, -0.205, EJE), "Marco de la escala")
    placa(escena, [arco(1.8, -20, 20) + arco(2.2, 20, -20)], 0.04, MARFIL, (0, -0.225, EJE), "Escala")
    for i in range(-8, 9):
        a = deg(i * 2.25)
        h = 0.13 if i % 4 == 0 else 0.075
        r = 2.17 - h / 2
        box(escena, (r * sin(a), -0.248, EJE - r * cos(a)), (0.022 if i % 4 == 0 else 0.013, 0.012, h), ink, 0.003,
            (0, -a, 0))
    centro = group("Centro encendido", escena)
    placa(centro, [arco(2.0, -3, 3, 6) + arco(2.18, 3, -3, 6)], 0.03, lit(MENTA, 0.75), (0, -0.252, EJE), "Marca",
        0.005)
    cyl(escena, (0, -0.1, EJE - 1.85), 0.06, 0.2, brass(), 0.01, FRONT, n=20)

    # Freno: collar que resbala por la columna, travesaño y dos topes bajo la cruz.
    freno = group("Freno", escena, (0, 0, EJE - 0.67))
    torno(freno, ((0.12, -0.09), (0.17, -0.08), (0.18, 0), (0.17, 0.08), (0.12, 0.09)), brass(rims), n=48)
    for s in (-1, 1):
        box(freno, (s * 0.36, 0, 0), (0.46, 0.06, 0.055), brass(rims), 0.018)
        cyl(freno, (s * 0.56, 0, 0.225), 0.026, 0.5, brass(rims), 0.006, n=20)
        cyl(freno, (s * 0.56, 0, 0.495), 0.062, 0.05, VINO_2, 0.014, n=28)
    return freno, luces, centro


def hacer_zocalo(escena):
    """Zócalo de nogal con dos cajones y el mando del freno. Devuelve el mando."""
    g = group("Zócalo", escena, (0, 0, S))
    for x in (-1.12, 1.12):
        for y in (-0.5, 0.5):
            torno(g, ((0, 0), (0.09, 0), (0.12, 0.03), (0.1, 0.06), (0, 0.06)), brass(), (x, y, 0), n=32)
    box(g, (0, 0, 0.1), (2.62, 1.3, 0.09), NOGAL_3, 0.03)
    box(g, (0, 0, 0.27), (2.46, 1.16, 0.28), NOGAL, 0.03)
    box(g, (0, 0, 0.44), (2.62, 1.3, 0.075), NOGAL_2, 0.03)
    box(g, (0, 0, 0.485), (2.4, 1.1, 0.03), MARFIL, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.78, -0.585, 0.27), (0.76, 0.04, 0.2), NOGAL_3, 0.012)
        box(g, (s * 0.78, -0.605, 0.27), (0.7, 0.04, 0.155), NOGAL_2, 0.014)
        torno(group("Tirador", g, (s * 0.78, -0.62, 0.27), FRONT), ((0, 0), (0.03, 0), (0.022, 0.03),
            (0.05, 0.055), (0.04, 0.08), (0, 0.085)), brass(), n=28)
        for z in (0.17, 0.37):
            for x in (0.37, 1.18):
                ball(g, (s * x, -0.585, z), 0.02, brass(), n=12)
    cyl(g, (0, -0.6, 0.24), 0.2, 0.06, brass(), 0.018, FRONT, n=56)
    cyl(g, (0, -0.63, 0.24), 0.155, 0.03, MARFIL, 0.01, FRONT, n=48)
    m = group("Mando", escena, MANDO)
    cyl(m, Z, 0.075, 0.1, brass(), 0.018, FRONT, n=32)
    cyl(m, (0, -0.03, 0.21), 0.026, 0.36, brass(), 0.006, n=20, top=0.034)
    ball(m, (0, -0.03, 0.42), 0.085, VINO_2, n=28)
    return m


def hacer_mesa(escena):
    """La pesera, el muelle de la pesa violeta y lo que hay alrededor. Devuelve lo que se mueve."""
    cyl(escena, (0, 0, S - 0.012), 2.56, 0.035, VINO, 0.012, n=128, name="Tapete")
    ring(escena, (0, 0, S + 0.006), 2.46, 0.012, brass("#e0a85a"))
    # Pesera: taco de nogal con un asiento por pesa.
    box(escena, (-1.2, -1.72, S + 0.06), (1.62, 0.66, 0.12), NOGAL_2, 0.03)
    box(escena, (-1.2, -1.72, S + 0.13), (1.54, 0.58, 0.03), NOGAL, 0.012)
    for r, _, _, (x, y) in PESAS:
        torno(escena, ((0, S + 0.14), (r + 0.035, S + 0.14), (r + 0.035, S + 0.158), (r + 0.01, S + 0.165),
            (0, S + 0.165)), brass(), (x, y, 0), n=56)
    # Pie del muelle.
    x, y, z = MUELLE
    torno(escena, ((0, S), (0.36, S), (0.37, S + 0.04), (0.32, S + 0.08), (0.24, S + 0.12), (0.21, S + 0.2),
        (0.21, z - 0.13), (0.26, z - 0.08),
                   (0.31, z - 0.05), (0.31, z), (0, z)), MARFIL, (x, y, 0), "Pie", 64)
    for h in (S + 0.1, z - 0.11):
        ring(escena, (x, y, h), 0.245, 0.014, brass())
    muelle = group("Muelle", escena, (x, y, z))
    vueltas = [(0.17 * cos(t), 0.17 * sin(t),
        0.02 + (SUELTO - 0.06) * t / (6 * pi)) for t in [6 * pi * i / 90 for i in range(91)]]
    line(muelle, vueltas, 0.02, brass(rims))
    tapa = group("Tapa", escena, (x, y, z + SUELTO))
    cyl(tapa, (0, 0, -0.02), 0.32, 0.04, brass(), 0.014, n=64)
    # Cuaderno abierto y lápiz.
    c = group("Cuaderno", escena, (1.86, -1.22, S), (0, 0, deg(30)), 0.86)
    box(c, (0, 0, 0.018), (0.86, 0.56, 0.03), VINO_2, 0.01)
    for s in (-1, 1):
        box(c, (s * 0.205, 0, 0.045), (0.395, 0.5, 0.035), ice, 0.012, (0, deg(s * 2), 0))
        for i in range(4):
            box(c, (s * 0.205 - (0.03 if i == 3 else 0), 0.15 - i * 0.095, 0.066), (0.28 - (0.06 if i == 3 else 0),
                0.02, 0.006), "#8fb3c9", 0.002, (0, deg(s * 2), 0))
    lapiz = group("Lápiz", c, (0.26, -0.05, 0.09), (0, pi / 2, deg(62)))
    cyl(lapiz, Z, 0.024, 0.42, amber, 0.004, n=6)
    cyl(lapiz, (0, 0, 0.24), 0.024, 0.07, MARFIL, 0.002, n=12, top=0.004)
    cyl(lapiz, (0, 0, -0.225), 0.025, 0.04, brass(rims), 0.004, n=12)
    # Libros.
    for i, (color, w, giro) in enumerate((("#2f5fa8", 0.92, 6), (VINO_2, 0.84, -5), (HOJA, 0.74, 12))):
        b = group("Libro", escena, (-1.62, 1.28, S + 0.075 + i * 0.15), (0, 0, deg(giro)))
        box(b, (0.01, 0, 0), (w - 0.03, 0.56, 0.1), MARFIL, 0.01)
        for h in (-0.06, 0.06):
            box(b, (0, 0, h), (w, 0.6, 0.025), color, 0.01)
        box(b, (0, -0.295, 0), (w, 0.03, 0.14), color, 0.012)
        for x in (-0.32, 0.32):
            box(b, (x * w, -0.312, 0), (0.035, 0.012, 0.142), brass(), 0.003)
    # Planta.
    p = group("Planta", escena, (2.0, 1.0, S))
    torno(p, ((0, 0), (0.19, 0), (0.21, 0.03), (0.27, 0.34), (0.3, 0.35), (0.3, 0.42), (0.25, 0.42), (0.24, 0.37),
        (0, 0.37)), ice, n=56)
    ring(p, (0, 0, 0.2), 0.242, 0.012, brass())
    cyl(p, (0, 0, 0.375), 0.24, 0.02, "#3a2418", 0.004, n=32)
    mata = group("Mata", p, (0, 0, 0.38))
    for i, (giro, abre, alto) in enumerate(((20, 12, 0.62), (80, 40, 0.5), (140, 34, 0.55), (200, 46, 0.46),
        (255, 30, 0.58), (310, 44, 0.5), (345, 62, 0.36), (110, 66, 0.34), (225, 68, 0.36))):
        r = group("Rama", mata, Z, (0, deg(abre), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA if i % 2 else HOJA_2)
    return muelle, tapa, mata


def build(parent, cfg):
    base(parent, 3.0, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(CAMERA[2])))
    muelle, tapa, mata = hacer_mesa(escena)
    mando = hacer_zocalo(escena)
    freno, (ambar, menta), centro = hacer_columna(escena)
    cruz = hacer_cruz(escena)
    malla = eslabon()
    nivel_i, vaiven_i = platillo(cruz, -1, malla)
    nivel_d, vaiven_d = platillo(cruz, 1, malla)
    borde = group("Borde encendido", escena)
    ring(borde, (0, 0, 0.156), 3.0, 0.026, lit(MENTA, 0.75))

    def gira(inicio, fin, desde, hasta, **fases):
        """La cruz gira y los dos colgantes hacen el giro contrario en las mismas poses."""
        gesto(cruz, "rotation_euler", inicio, fin, (0, deg(desde), 0), (0, deg(hasta), 0), **fases)
        for ob in (nivel_i, nivel_d):
            gesto(ob, "rotation_euler", inicio, fin, (0, deg(-desde), 0), (0, deg(-hasta), 0), **fases)

    # ---- carga: suben en cadena y caen de una en una ----
    caidas = cadena(3, 19, 9)
    golpes = [golpe(f, f + 7) for f in caidas]
    for i, ((r, h, _, _), (pesera, aire, sitio), sube, cae_en) in enumerate(zip(PESAS, vuelos(), cadena(3, 2, 3),
        caidas)):
        # Mientras una pesa espera en el aire, no la arrastra el vaivén del platillo: deshace los golpes anteriores.
        quieta = group("Sin vaivén", vaiven_i)
        for g in golpes[:i]:
            sacude(quieta, g, g + 4, -GOLPES[golpes.index(g)])
        p = pesa(quieta, r, h, CELESTE)
        gesto(p, "scale", sube, sube + 3, (1, 1, 1), (1.06, 1.06, 0.86), previo=0, pasa=0)
        gesto(p, "scale", sube + 3, sube + 8, (1.06, 1.06, 0.86), (1, 1, 1), previo=0, pasa=0.6)
        gesto(p, "location", sube + 2, sube + 10, pesera, aire, previo=0, pasa=0.07)
        cae(p, cae_en, cae_en + 7, aire, sitio)
    for g, grados in zip(golpes, GOLPES):
        sacude(vaiven_i, g, g + 4, grados)
    sacude(mata, golpes[0], golpes[0] + 4, (3, 5, 0))

    # ---- inclina: se suelta el freno y la cruz se vence ----
    gesto(mando, "rotation_euler", 48, 57, (0, deg(-48), 0), (0, deg(48), 0), pasa=0.12)
    gesto(freno, "location", 52, 61, (0, 0, EJE - 0.67), (0, 0, EJE - 1.0), previo=0, pasa=0.1)
    gira(62, 76, 0, VENCE, previo=0.05, pasa=0.2)
    for ob in (vaiven_i, vaiven_d):
        sacude(ob, 69, 79, 2.2)
    sacude(mata, 71, 79, (0, 4, 0))
    visible(ambar, (69, 105))

    # ---- equilibra: la pesa violeta salta y la cruz busca el nivel ----
    x, y, z = MUELLE
    alto, bajo = (x, y, z + SUELTO), (x, y, z + ENCOGIDO)
    hondo = (1, 1, ENCOGIDO / SUELTO)
    violeta = group("Violeta en vuelo", escena)
    p = pesa(violeta, PRISMA_R, PRISMA_H, violet, 6)
    for ob in (tapa, p):
        gesto(ob, "location", 82, 87, alto, bajo, previo=0, pasa=0.1)
    gesto(muelle, "scale", 82, 87, (1, 1, 1), hondo, previo=0, pasa=0.1)
    sale, llega = salto()
    lanza(p, 88, 97, sale, llega, ARCO)
    gesto(tapa, "location", 88, 95, bajo, alto, previo=0, pasa=0.3)
    gesto(muelle, "scale", 88, 95, hondo, (1, 1, 1), previo=0, pasa=0.3)
    # Al tocar el plato la releva su gemela, que ya cuelga de él.
    visible(violeta, (1, 96))
    posada = group("Violeta en el plato", vaiven_d)
    q = pesa(posada, PRISMA_R, PRISMA_H, violet, 6)
    q.location = (*DESTINO, FONDO)
    gesto(q, "scale", 97, 102, (1.08, 1.08, 0.84), (1, 1, 1), previo=0, pasa=0.3)
    visible(posada, (97, FIN))
    sacude(vaiven_d, 97, 106, 3)
    # Un péndulo: cada tramo acaba parado en su extremo, y el último, a nivel.
    gira(97, 106, VENCE, 4.5, previo=0, pasa=0)
    gira(106, 112, 4.5, -1.8, previo=0, pasa=0)
    gira(112, 118, -1.8, 0, previo=0, pasa=0.3)
    sacude(mata, 98, 107, (2, 4, 0))
    for ob in (menta, centro, borde):
        visible(ob, (118, FIN))
    return dict(ACCIONES)
