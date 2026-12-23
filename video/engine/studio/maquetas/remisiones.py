"""Tres ventanillas en arco y una gestora que va de una a otra (analogía, «imagen · no es el Consorcio»).

La 1 lleva cúpula y raíces de árbol talladas en la base; la 2, tejadillo a rayas; la 3, columnas, frontón y archivador.
Las dos primeras no saben la respuesta, pero cada una abre una flecha gigante de latón que señala la siguiente, y las
baldosas se encienden hacia allí. La tercera saca el papel y una prensa le pone la medalla dorada.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  raiz        1 la gestora anda hasta la 1                                                     reposo 15-16
             16 tira del cordón y sube la persiana                                             reposo 26-27
             27 el empleado niega y se abre la flecha hacia la 2                               reposo 40-41
             41 sale el papelito; ella lo coge y lo enseña                                     reposo 48-50
  sigue      51 lo guarda en la cartera y anda hasta la 2                                      reposo 67-68
             68 tira del cordón y sube la persiana                                             reposo 78-79
             79 el empleado se encoge de hombros y se abre la flecha hacia la 3                reposo 87-88
             88 sale el segundo papelito y ella lo coge                                        reposo 95-96
  contesta   97 lo guarda y anda hasta la 3                                                    reposo 112-113
            113 tira del cordón y sube la persiana                                             reposo 122-123
            123 el empleado abre el cajón y asoma el papel                                     reposo 130-131
            131 el papel sale por el hueco y se posa en el atril (136)                         reposo 138
  sella     139 la prensa coge impulso y golpea en 148; medalla, temblor y gotas               reposo 157
            157 la prensa sube; luz menta, y la gestora levanta la mano                        reposo 167-172

Las cuatro acciones se encadenan sin cortes. Todo cuelga de «Escena», girada como la cámara: x es la derecha de la
pantalla y -y viene hacia quien mira. Las alturas de cada ventanilla se miden desde el suelo.
"""

from math import acos, atan2, cos, degrees, hypot, pi, sin, radians as deg

import bmesh

from maquetas.gestos import cadena, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, line, link, lit, material, mint, move, rims, ring
from props import spin, violet, zoom

CAMERA = (7.4, 1.2, -10, 24)
ACCIONES = dict(raiz=[1, 50], sigue=[51, 96], contesta=[97, 138], sella=[139, 172])
# La flecha retrocede y se pasa (32 y 37; 81 y 85), el papel en el aire, la prensa arriba del todo y las gotas en alto.
EXTREMOS = [32, 37, 81, 85, 133, 143, 151]
# Pose desde la que cada punto está en su sitio.
LATE_ANCHORS = {"raiz": 26, "flecha1": 40, "sigue": 78, "flecha2": 87, "gestora": 112, "contesta": 138,
                "medalla": 167, "sella": 167}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "v1": (-2.012, 0.7543, 2.95),  # la cúpula (siempre)
    "v2": (0.3359, 0.7531, 2.65),  # el tejadillo (siempre)
    "v3": (1.9711, -0.2851, 2.97),  # el frontón (siempre)
    "flecha1": (-0.686, -0.0104, 2.7146),  # la punta de la flecha de la 1 (desde 40)
    "flecha2": (1.2859, -0.2431, 2.7146),  # la punta de la flecha de la 2 (desde 87)
    "raiz": (-1.9464, 0.5965, 1.79),  # la cara del empleado de la 1, con la persiana arriba (desde 26)
    "sigue": (0.1111, 0.6303, 1.79),  # la cara del empleado de la 2 (desde 78)
    "contesta": (1.7983, -0.3925, 1.4921),  # el primer renglón del papel, ya en el atril (desde 138)
    "medalla": (1.9669, -0.8829, 1.2667),  # la medalla, con la prensa ya arriba (desde 167)
    "sella": (1.8935, -1.0645, 2.7523),  # el pie de la prensa, arriba (1-138 y desde 167)
    "gestora": (1.0673, -0.5755, 1.615),  # su cabeza, parada ante la 3 (112-148 y desde 154)
    "foco": (-0.0347, -0.197, 1.4),  # el centro del camino, delante de la 2 (siempre)
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["sella"][1]
CAM = CAMERA[2]

LATON = "#cf7f35"
MARFIL = "#f3e6c8"
CUERO, CUERO_2 = "#7d3f22", "#9a5530"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"
AZUL = "#2f6fb0"

# Ventanillas: centro del frente (x, y) y giro. Medidas comunes: ancho, fondo, mostrador, hueco y dintel.
VENTANILLAS = ((-2.05, 0.1, 12), (0.0, 0.5, 0), (2.05, 0.1, -12))
ANCHO, FONDO, MOSTRADOR, HUECO, DINTEL = 1.35, 0.74, 0.85, 1.8, 2.0
VANO = 1.06
LAMAS, SUBE = 5, 0.8  # la persiana se recoge dentro del dintel
# El cordón cuelga delante de la jamba izquierda. Altura del tirador, suelto y tirado.
CORDON, POLEA, SUELTO, TIRADO = (-0.6, -0.38), 1.7, 1.2, 0.88
RANURA = (0.3, 0.16)  # por donde sale el papelito
EMPLEADOS = ((0.06, 0.35, 0.2), (0.0, 0.38, 0.2), (-0.26, 0.4, 0.2))

# Flechas: pivote y giro en planta; largo desde el pivote, cola y caída final en grados.
FLECHAS = (((-1.42, -0.2, 2.78), 10), ((0.58, 0.16, 2.78), -9))
LARGO, COLA, CAIDA = 1.17, 0.36, 5

# El atril de la 3: centro del papel, inclinación desde la horizontal y medidas de la hoja.
PAPEL, INCLINA, PW, PH = (0.0, -0.46, 0.97), 35, 0.74, 0.92
MEDALLA = (0.17, -0.15)
VIGA, ARRIBA = 2.86, 1.42  # brazo de la prensa, y altura a la que espera el pie sobre el papel

# La gestora: escala, brazo y antebrazo, hombro, y las posturas de sus manos (medidas del cuerpo).
TALLA, BRAZO, ANTE = 1.1, 0.2, 0.2
HOMBRO = (0.24, -0.02, 0.86)
INICIO = (-1.45, -1.95)
QUIETA = (0.27, -0.08, 0.475)
ASA = (-0.27, -0.05, 0.47)  # la mano de la cartera
COGE = (0.31, -0.32, 0.78)
ENSENA = (0.36, -0.29, 0.9)
GUARDA = (0.02, -0.33, 0.72)
APOYO = (0.23, -0.2, 0.7)  # los empleados, con las manos en el mostrador


# Geometría pura --------------------------------------------------------------------------------------


def gira(x, y, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return x * c - y * s, x * s + y * c


def en_escena(v, p):
    """Un punto de la ventanilla `v` (altura desde el suelo), en la escena."""
    cx, cy, giro = VENTANILLAS[v]
    x, y = gira(p[0], p[1], giro)
    return cx + x, cy + y, S + p[2]


def parada(v):
    """Dónde se pone la gestora: a la izquierda de cada ventanilla, sin tapar ni la flecha ni el atril."""
    return en_escena(v, (-0.8, -0.56, 0) if v == 2 else (-0.42, -0.7, 0))[:2]


def en_papel(x, y, n=0.0):
    """Un punto de la hoja ya colocada (x, y en la hoja; n hacia fuera), en la ventanilla 3."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    return PAPEL[0] + x, PAPEL[1] + y * c - n * s, PAPEL[2] + y * s + n * c


def en_flecha(i, x):
    """Un punto del eje de la flecha ya abierta, a `x` del pivote."""
    (px, py, pz), giro = FLECHAS[i]
    a, b = gira(x * cos(deg(CAIDA)), -0.06, giro)
    return px + a, py + b, pz - x * sin(deg(CAIDA))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    pie = en_papel(*MEDALLA, 0.12)
    sitio = parada(2)
    escena = dict(
        v1=en_escena(0, (0, 0.3, 2.6)),
        v2=en_escena(1, (0.2, 0.3, 2.3)),
        v3=en_escena(2, (-0.05, -0.05, 2.62)),
        flecha1=en_flecha(0, 0.75),
        flecha2=en_flecha(1, 0.75),
        raiz=en_escena(0, (EMPLEADOS[0][0], 0.14, 1.44)),
        sigue=en_escena(1, (EMPLEADOS[1][0], 0.14, 1.44)),
        contesta=en_escena(2, en_papel(-0.17, 0.3)),
        medalla=en_escena(2, en_papel(*MEDALLA, 0.04)),
        sella=en_escena(2, (pie[0], pie[1] - 0.15, pie[2] + ARRIBA)),
        gestora=(sitio[0], sitio[1] - 0.1, S + 1.15 * TALLA),
        foco=(0.0, -0.2, 1.4),
    )
    return {k: tuple(round(v, 4) for v in (*gira(x, y, CAM), z)) for k, (x, y, z) in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def rumbo(a, b):
    """Giro en z para que una persona (que mira hacia -y) camine de a hacia b, en grados."""
    return degrees(atan2(b[0] - a[0], -(b[1] - a[1])))


def pista(claves, f):
    """Valor en la pose `f` de una lista [(pose, valor)], con salida y llegada suaves entre claves."""
    if f <= claves[0][0]:
        return claves[0][1]
    for (f0, a), (f1, b) in zip(claves, claves[1:]):
        if f <= f1:
            t = suave((f - f0) / (f1 - f0))
            if a == b or t == 0:
                return a
            if isinstance(a, tuple):
                return tuple(p + (q - p) * t for p, q in zip(a, b))
            return a + (b - a) * t
    return claves[-1][1]


def brazo_hacia(lado, mano):
    """Giros del hombro y del codo para llevar la mano a un punto del cuerpo. `lado`: -1 o 1."""
    x, y, z = mano[0] - lado * HOMBRO[0], mano[1] - HOMBRO[1], mano[2] - HOMBRO[2]
    plano = hypot(x, y)
    largo = min(BRAZO + ANTE - 0.002, max(0.12, hypot(plano, z)))
    codo = acos(max(-1, min(1, (largo**2 - BRAZO**2 - ANTE**2) / (2 * BRAZO * ANTE))))
    vy, vz = -ANTE * sin(codo), -BRAZO - ANTE * cos(codo)
    alza = atan2(z, -plano) - atan2(vz, vy)
    alza = (alza + pi) % (2 * pi) - pi
    return (alza, 0, atan2(x, -y) if plano > 0.02 else 0), (-codo, 0, 0)


# Guion: claves por objeto y canal --------------------------------------------------------------------


class Guion:
    """Recoge los gestos y escribe las claves al final: cada espera lleva clave en sus dos extremos y todo lo que se
    mueve la lleva también en la primera y en la última pose de cada acción. Los gestos parten del valor anterior."""

    def __init__(self):
        self.d = {}

    def pon(self, ob, campo, claves):
        canal = self.d.setdefault((ob, campo), {})
        if not canal and claves[0][0] > 1:
            canal[1] = tuple(getattr(ob, campo))
        for f, v in claves:
            canal[f] = v if isinstance(v, tuple) else (v,) * 3
        return ob

    def valor(self, ob, campo, f):
        canal = self.d.get((ob, campo), {})
        antes = [k for k in canal if k <= f]
        return canal[max(antes)] if antes else tuple(getattr(ob, campo))

    def gesto(self, ob, campo, inicio, fin, hasta, previo=0.08, pasa=0.06):
        return self.pon(ob, campo, valores_gesto(inicio, fin, self.valor(ob, campo, inicio), hasta, previo, pasa))

    def sacude(self, ob, inicio, fin, grados):
        """Temblor alrededor del giro que tiene en `inicio`; `grados`, en cada eje."""
        r = self.valor(ob, "rotation_euler", inicio)
        claves = [(f, tuple(a + deg(g) for a, g in zip(r, v))) for f, v in valores_sacude(inicio, fin, grados)]
        return self.pon(ob, "rotation_euler", claves)

    def lanza(self, ob, inicio, fin, desde, hasta, altura):
        return self.pon(ob, "location", valores_lanza(inicio, fin, desde, hasta, altura))

    def ve(self, ob, *tramos):
        """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
        v = [1 if any(a <= f <= b for a, b in tramos) else HIDE for f in range(1, FIN + 1)]
        return self.pon(ob, "scale", [(i + 1, k) for i, k in enumerate(v) if not i or k != v[i - 1]])

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        bordes = {p for tramo in ACCIONES.values() for p in tramo}
        for (ob, campo), canal in self.d.items():
            for f in sorted(bordes | {k - 1 for k in canal if k > 1}):
                if f not in canal:
                    canal[f] = canal[max(k for k in canal if k <= f)]
            hacer[campo](ob, *sorted(canal.items()))


# Herramientas ----------------------------------------------------------------------------------------


def torno(par, perfil, color, pos=Z, nombre="Torneado", n=56):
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
            b.faces.new(list(dict.fromkeys([a[i % len(a)], a[j % len(a)], c[j % len(c)], c[i % len(c)]])))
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


def placa(par, contorno, fondo, color, pos=Z, nombre="Placa", canto=0.012, rot=FRONT):
    """Chapa recortada a partir de su borde (x, z), de cara a quien mira."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = max(0.001, fondo / 2 - canto)
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (x, z) in zip(sp.points, contorno):
        p.co = (x, z, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


# Personas --------------------------------------------------------------------------------------------


def figura(par, nombre, pos, giro, chaqueta, pelo, piel, piernas=True):
    """Persona articulada: caderas, hombros, codos y cuello. `raiz` se traslada y `cuerpo` gira."""
    raiz = group(nombre, par, pos)
    cuerpo = group("Cuerpo", raiz, Z, (0, 0, deg(giro)), TALLA)
    patas, brazos = [], []
    for s in (-1, 1) if piernas else ():
        p = group("Pierna", cuerpo, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
        patas.append(p)
    cyl(cuerpo, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
    for s in (-1, 1):
        b = group("Brazo", cuerpo, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2]))
        cyl(b, (0, 0, -BRAZO / 2), 0.064, BRAZO + 0.09, chaqueta, 0.03)
        a = group("Antebrazo", b, (0, 0, -BRAZO))
        cyl(a, (0, 0, -0.075), 0.058, 0.2, chaqueta, 0.026)
        ball(a, (0, 0, -ANTE), 0.068, piel)
        brazos.append((b, a))
    cyl(cuerpo, (0, 0, 0.94), 0.08, 0.1, piel)
    cabeza = group("Cabeza", cuerpo, (0, 0, 0.98))
    ball(cabeza, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(cabeza, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
    for s in (-1, 1):
        ball(cabeza, (s * 0.075, -0.18, 0.15), (0.02, 0.012, 0.028), ink)
    ball(cabeza, (0, -0.19, 0.11), (0.024, 0.024, 0.02), piel)
    return dict(raiz=raiz, cuerpo=cuerpo, piernas=patas, brazos=brazos, cabeza=cabeza)


def hacer_gestora(escena):
    """Chaqueta violeta, moño, gafas redondas doradas y una cartera grande colgada de la mano de -x."""
    g = figura(escena, "Gestora", (*INICIO, S), 0, violet, "#332435", "#be7556")
    c = g["cabeza"]
    ball(c, (0, 0.1, 0.42), (0.115, 0.11, 0.1), "#332435")
    ring(c, (0, 0.09, 0.355), 0.078, 0.016, brass())
    for s in (-1, 1):  # solapas y gafas
        box(g["cuerpo"], (s * 0.045, -0.187, 0.84), (0.05, 0.03, 0.15), MARFIL, 0.01, (deg(-6), deg(s * 24), 0))
        ring(c, (s * 0.078, -0.197, 0.15), 0.06, 0.011, brass(), rot=FRONT)
        line(c, [(s * 0.137, -0.185, 0.155), (s * 0.195, -0.02, 0.165)], 0.008, brass())
    line(c, [(-0.02, -0.205, 0.155), (0.02, -0.205, 0.155)], 0.008, brass())
    k = group("Cartera", g["brazos"][0][1], (0, 0, -ANTE))
    ring(k, (0, 0, -0.03), 0.06, 0.014, CUERO, rot=(0, pi / 2, 0))
    box(k, (0, 0, -0.2), (0.13, 0.4, 0.27), CUERO, 0.03)
    box(k, (-0.012, 0, -0.14), (0.13, 0.41, 0.15), CUERO_2, 0.025)
    for y in (-0.1, 0.1):
        box(k, (-0.08, y, -0.2), (0.02, 0.045, 0.08), brass(), 0.008)
    return g


def hacer_empleado(v, i):
    """Asoma por el hueco, sin piernas: el mostrador las tapa."""
    vestido = ((MARFIL, "#dfe6ea", "#e0a67c"), (CELESTE, "#5a2f22", "#c98a62"), ("#c9b08a", "#2b2320", "#8d5a3c"))[i]
    e = figura(v, "Empleado", EMPLEADOS[i], 0, *vestido, False)
    c = e["cabeza"]
    if i == 0:  # barba blanca
        ball(c, (0, -0.1, 0.055), (0.13, 0.1, 0.1), vestido[1])
    elif i == 1:  # gorra
        cyl(c, (0, 0.01, 0.33), 0.185, 0.1, AZUL, 0.03, n=40, top=0.2)
        cyl(c, (0, -0.1, 0.29), 0.13, 0.025, ink, 0.01, n=40)
    else:  # visera de archivero
        ring(c, (0, 0, 0.25), 0.2, 0.018, brass())
        cyl(c, (0, -0.12, 0.25), 0.14, 0.022, AZUL, 0.01, (deg(12), 0, 0), n=40)
    return e


# Ventanillas -----------------------------------------------------------------------------------------


def hacer_ventanilla(escena, i):
    """El cuerpo común: base, hueco oscuro, mostrador, dintel, persiana, cordón y farolillo."""
    x, y, giro = VENTANILLAS[i]
    g = group("Ventanilla", escena, (x, y, S), (0, 0, deg(giro)))
    cuerpo = (PORCELANA, NIEBLA, PORCELANA)[i]
    alto, medio = DINTEL - MOSTRADOR, (MOSTRADOR + DINTEL) / 2
    box(g, (0, FONDO / 2, 0.05), (ANCHO + 0.1, FONDO + 0.1, 0.1), CARA, 0.03)
    box(g, (0, FONDO / 2, MOSTRADOR / 2 + 0.03), (ANCHO, FONDO, MOSTRADOR - 0.06), cuerpo, 0.04)
    box(g, (0, FONDO - 0.04, medio), (ANCHO, 0.08, alto), PANTALLA, 0.02)
    for s in (-1, 1):
        lado = (ANCHO - VANO) / 2
        box(g, (s * (VANO + lado) / 2, FONDO / 2, medio), (lado, FONDO, alto), cuerpo, 0.03)
    box(g, (0, 0.08, (HUECO + DINTEL) / 2), (ANCHO, 0.28, DINTEL - HUECO), cuerpo, 0.03)
    box(g, (0, -0.07, HUECO + 0.03), (VANO + 0.06, 0.02, 0.035), brass(), 0.008)
    # Mostrador y, en las dos primeras, la ranura del papelito.
    box(g, (0, -0.05, MOSTRADOR + 0.005), (ANCHO + 0.06, 0.4, 0.07), MARFIL, 0.022)
    if i < 2:
        box(g, (*RANURA, MOSTRADOR + 0.075), (0.42, 0.11, 0.08), brass(LATON), 0.02)
        box(g, (*RANURA, MOSTRADOR + 0.113), (0.36, 0.035, 0.008), ink, 0.002)
    # Persiana: la lama de abajo lleva el tirador.
    lamas, hueco = [], (HUECO - MOSTRADOR - 0.045) / LAMAS
    for k in range(LAMAS):
        z = MOSTRADOR + 0.045 + (k + 0.5) * hueco
        color = (CELESTE, PORCELANA if k % 2 else CELESTE, "#8fb3c9")[i]
        lama = box(g, (0, 0.03, z), (VANO, 0.045, hueco - 0.012), color, 0.016, name="Lama")
        if not k:
            box(lama, (0, -0.032, -0.02), (0.36, 0.03, 0.045), brass(), 0.012)
        lamas.append((lama, z))
    # Cordón, colgado de una palomilla; el tramo se estira con el tirador.
    cx, cy = CORDON
    line(g, [(cx, 0.02, POLEA + 0.05), (cx, cy + 0.03, POLEA + 0.05)], 0.018, brass())
    cuerda = group("Cordón", g, (cx, cy, POLEA), Z, (1, 1, POLEA - SUELTO))
    cyl(cuerda, (0, 0, -0.5), 0.011, 1, MARFIL, 0.002, n=12)
    tirador = ball(g, (cx, cy, SUELTO), 0.055, brass(), "Tirador", n=20)
    # Farolillo en la jamba derecha: apagado y encendido.
    faro = (ANCHO / 2 - 0.07, -0.075, 1.5)
    box(g, (faro[0], -0.03, 1.5), (0.09, 0.06, 0.2), brass(), 0.018)
    ball(g, faro, 0.05, NIEBLA, n=20)
    luz = group("Farolillo", g, faro)
    ball(luz, Z, 0.06, lit(CELESTE, 1.4), n=20)
    return dict(grupo=g, lamas=lamas, cuerda=cuerda, tirador=tirador, luz=luz, faro=faro)


def remate_cupula(g):
    """La 1: cornisa, tambor con ventanitas, cúpula nervada y raíces talladas que salen al suelo."""
    box(g, (0, FONDO / 2, DINTEL + 0.045), (ANCHO + 0.12, FONDO + 0.14, 0.09), MARFIL, 0.03)
    cupula = group("Cúpula", g, (0, FONDO / 2, DINTEL + 0.11))
    cyl(cupula, (0, 0, 0.1), 0.52, 0.2, PORCELANA, 0.02, n=64)
    for a in range(-135, 0, 45):
        pared = (0.515 * cos(deg(a)), 0.515 * sin(deg(a)), 0.1)
        box(cupula, pared, (0.11, 0.03, 0.12), PANTALLA, 0.01, (0, 0, deg(a + 90)))
    curva = [(0.56 * cos(deg(t)), 0.22 + 0.6 * sin(deg(t))) for t in range(0, 91, 9)]
    torno(cupula, [(0, 0.19), (0.58, 0.19), (0.58, 0.22), *curva[:-1], (0, 0.82)], CELESTE, nombre="Media naranja")
    for a in (0, 60, 120):
        arco = [(r * 1.01 * cos(deg(a)), r * 1.01 * sin(deg(a)), z + 0.004) for r, z in curva]
        line(cupula, arco + [(-x, -y, z) for x, y, z in arco[-2::-1]], 0.014, brass())
    torno(cupula, ((0, 0.8), (0.12, 0.8), (0.04, 0.86), (0.04, 0.9), (0.075, 0.95), (0.06, 1.0), (0, 1.02)), brass())
    # Tronco y raíces en relieve: bajan por la base y siguen por el suelo.
    line(g, [(0.06, -0.01, 0.8), (0.04, -0.03, 0.62), (0.05, -0.03, 0.46)], 0.055, brass(LATON), "Tronco", soft=True)
    for x, d in ((-0.62, 0.2), (-0.32, 0.36), (0.02, 0.42), (0.34, 0.38), (0.6, 0.24)):
        baja = [(0.05, -0.02, 0.52), (0.05 + (x - 0.05) * 0.5, -0.03, 0.34), (x * 0.9, -0.06, 0.12)]
        line(g, baja + [(x, -0.1, 0.02), (x * 1.06, -d, 0.012)], 0.032, brass(LATON), "Raíz", soft=True)
    return cupula


def remate_toldo(g):
    """La 2: tejadillo de siete rayas con faldón ondulado."""
    toldo = group("Tejadillo", g, (0, 0, DINTEL))
    n, w = 7, (ANCHO + 0.2) / 7
    for k in range(n):
        x = (k - 3) * w
        color = CELESTE if k % 2 == 0 else PORCELANA
        box(toldo, (x, 0.09, 0.2), (w - 0.004, 0.98, 0.05), color, 0.014, (deg(27), 0, 0))
        cyl(toldo, (x, -0.355, -0.03), w / 2 - 0.003, 0.035, color, 0.01, FRONT, n=32)
    line(toldo, [(-ANCHO / 2 - 0.1, 0.53, 0.44), (ANCHO / 2 + 0.1, 0.53, 0.44)], 0.045, brass())
    for s in (-1, 1):
        ball(toldo, (s * (ANCHO / 2 + 0.13), 0.53, 0.44), 0.075, brass(), n=20)
    for x in (-0.42, 0, 0.42):  # paneles de la base
        box(g, (x, -0.008, 0.42), (0.28, 0.03, 0.42), CELESTE, 0.016)
    return toldo


def remate_columnas(g):
    """La 3: dos columnas, entablamento, frontón y archivador. Devuelve las columnas, el frontón y el cajón."""
    fuste = ((0, 0.12), (0.115, 0.13), (0.092, 0.19), (0.088, 1.0), (0.078, 1.82), (0.115, 1.92), (0, 1.92))
    columnas = []
    for s in (-1, 1):
        c = group("Columna", g, (s * (ANCHO / 2 - 0.03), -0.1, 0.0))
        box(c, (0, 0, 0.06), (0.25, 0.25, 0.12), MARFIL, 0.025)
        torno(c, fuste, PORCELANA, n=40)
        for a in (-125, -90, -55):
            cyl(c, (0.082 * cos(deg(a)), 0.082 * sin(deg(a)), 1.0), 0.012, 1.55, CELESTE, 0.004, n=10)
        ring(c, (0, 0, 1.83), 0.088, 0.014, brass())
        box(c, (0, 0, 1.95), (0.25, 0.25, 0.07), MARFIL, 0.018)
        columnas.append(c)
    f = group("Frontón", g, (0, 0.2, DINTEL))
    box(f, (0, 0.1, 0.05), (ANCHO + 0.24, 0.92, 0.11), PORCELANA, 0.025)
    box(f, (0, -0.37, 0.05), (ANCHO + 0.1, 0.02, 0.045), CELESTE, 0.008)
    placa(f, [(-0.8, 0.11), (0.8, 0.11), (0, 0.62)], 0.72, PORCELANA, (0, 0.05, 0), "Tímpano", 0.02)
    placa(f, [(-0.55, 0.165), (0.55, 0.165), (0, 0.51)], 0.03, CELESTE, (0, -0.325, 0), "Fondo del tímpano", 0.008)
    cyl(f, (0, -0.35, 0.28), 0.085, 0.035, brass(), 0.01, FRONT, n=40)
    ball(f, (0, -0.25, 0.66), 0.075, brass())
    # Archivador, al fondo a la derecha: tres cajones a la vista. Se abre el del medio.
    box(g, (0.28, 0.58, 0.98), (0.48, 0.2, 1.6), AZUL, 0.02)
    cajones = []
    for k in range(3):
        c = group("Cajón", g, (0.28, 0.47, 1.0 + k * 0.27))
        box(c, Z, (0.43, 0.035, 0.24), CELESTE, 0.014)
        box(c, (0, -0.025, 0), (0.16, 0.03, 0.05), brass(), 0.01)
        cajones.append(c)
    box(cajones[1], (0, 0.13, -0.03), (0.38, 0.22, 0.14), MARFIL, 0.01)
    return columnas, f, cajones[1]


def hacer_flecha(escena, i):
    """Flecha gigante de latón: gira en la jamba. Plegada cuelga hacia el suelo; abierta señala la siguiente."""
    pos, giro = FLECHAS[i]
    eje = group("Quicio", escena, pos, (0, 0, deg(giro)))
    cyl(eje, (0, 0.09, 0), 0.085, 0.22, brass(rims), 0.02, FRONT, n=40)
    f = group("Flecha", eje, Z, (0, pi / 2, 0))
    punta = LARGO - 0.52

    def silueta(m):
        """El borde de la flecha, crecido `m`."""
        x = punta - m * 0.4
        media = [(-COLA - m, 0.16 + m), (x, 0.16 + m), (x, 0.38 + m * 2.2)]
        return [(a, -b) for a, b in media] + [(LARGO + m * 1.6, 0)] + media[::-1] + [(-COLA + 0.1 - m, 0)]

    # La orla oscura recorta la flecha sobre las fachadas claras.
    placa(f, silueta(0.035), 0.05, CARA, (0, -0.045, 0), "Orla", 0.01)
    placa(f, silueta(0), 0.07, brass(), (0, -0.09, 0), "Chapa", 0.018)
    box(f, (0.18, -0.131, 0), (0.62, 0.012, 0.09), MARFIL, 0.004)
    realce = [(punta + 0.07, -0.22), (LARGO - 0.13, 0), (punta + 0.07, 0.22)]
    placa(f, realce, 0.014, MARFIL, (0, -0.13, 0), "Realce", 0.004)
    cyl(f, (0, -0.14, 0), 0.1, 0.05, brass(rims), 0.014, FRONT, n=40)
    for z in (0.1, -0.1):
        ball(f, (punta - 0.08, -0.128, z), 0.02, brass(rims), n=12)
    return f


# Papeles, atril y prensa -----------------------------------------------------------------------------


def hacer_papelito(escena):
    """Remisión: una nota marfil con una flecha azul, de cara a la cámara. El origen es su borde de abajo."""
    fuera = group("Papelito a la vista", escena)
    p = group("Papelito", fuera)
    box(p, (0, 0, 0.16), (0.34, 0.016, 0.3), MARFIL, 0.006)
    senal = [(-0.13, 0.105), (0.01, 0.105), (0.01, 0.035), (0.14, 0.14), (0.01, 0.245), (0.01, 0.175), (-0.13, 0.175)]
    placa(p, senal, 0.014, AZUL, (0, -0.012, 0), "Señal", 0.003)
    return fuera, p


def hacer_atril(g):
    """Mueble delante de la 3, con el atril donde se posa el papel."""
    cx, cy, _ = PAPEL
    box(g, (cx, cy, 0.05), (0.96, 0.82, 0.1), CARA, 0.03)
    box(g, (cx, cy, 0.34), (0.88, 0.76, 0.58), PORCELANA, 0.04)
    for x in (-0.22, 0.22):
        box(g, (cx + x, cy - 0.383, 0.35), (0.32, 0.03, 0.36), CELESTE, 0.016)
    box(g, (cx, cy, 0.65), (0.96, 0.84, 0.06), MARFIL, 0.02)
    atril = group("Atril", g, PAPEL, (deg(INCLINA), 0, 0))
    box(atril, (0, 0, -0.035), (PW + 0.1, PH + 0.08, 0.045), AZUL, 0.015)
    box(atril, (0, -PH / 2 - 0.035, 0.0), (PW + 0.1, 0.035, 0.08), brass(), 0.012)
    box(g, (cx, cy + 0.2, 0.86), (0.5, 0.05, 0.38), brass(), 0.012)
    return atril


def hacer_papel(g):
    """El papel ya hecho: tres renglones celestes y el bloque menta. Su cara mira a +z."""
    fuera = group("Papel a la vista", g)
    p = group("Papel", fuera)
    box(p, Z, (PW, PH, 0.018), MARFIL, 0.006)
    for y, w in ((0.34, 0.54), (0.22, 0.54), (0.1, 0.38)):
        box(p, (-(0.54 - w) / 2, y, 0.011), (w, 0.055, 0.01), CELESTE, 0.004)
    box(p, (-0.17, -0.2, 0.013), (0.27, 0.3, 0.014), mint, 0.006)
    return fuera, p


def hacer_medalla(atril):
    """Medalla de lacre dorada con dos cintas, posada en el papel, y las gotas que saltan."""
    m = group("Medalla", atril, (*MEDALLA, 0.012))
    cinta = [(-0.05, 0), (0.05, 0), (0.05, -0.33), (0, -0.28), (-0.05, -0.33)]
    for s in (-1, 1):
        placa(m, cinta, 0.014, brass("#a8692c"), (s * 0.055, -0.03, 0.006), "Cinta", 0.003, (0, 0, s * deg(17)))
    lacre = group("Lacre", m)
    borde = [(2 * pi * i / 60, 0.19 + 0.012 * sin(pi * i / 6)) for i in range(60)]
    onda = [(r * cos(t), r * sin(t)) for t, r in borde]
    placa(lacre, onda, 0.05, brass(), (0, 0, 0.03), "Lacre", 0.018, Z)
    ring(lacre, (0, 0, 0.056), 0.135, 0.014, brass("#f0b860"))
    radios = (0.095, 0.042)
    estrella = [(radios[k % 2] * sin(pi * k / 5), radios[k % 2] * cos(pi * k / 5)) for k in range(10)]
    placa(lacre, estrella, 0.02, brass("#f0b860"), (0, 0, 0.062), "Estrella", 0.005, Z)
    gotas = []
    for r in (0.042, 0.034, 0.038, 0.03):
        fuera = group("Gota a la vista", atril)
        gotas.append((fuera, r, ball(fuera, (*MEDALLA, 0.05), r, brass(), "Gota", n=20)))
    return m, lacre, gotas


def hacer_prensa(g):
    """Prensa de latón en C, al lado del atril: columna, brazo, husillo, volante y pie inclinado como el papel."""
    x, y, z = en_papel(*MEDALLA, 0.075)
    lado = 0.58
    poste = ((0, 0), (0.15, 0), (0.15, 0.04), (0.06, 0.16), (0.055, 2.6), (0.085, 2.64), (0.085, VIGA), (0, VIGA))
    torno(g, poste, brass(), (lado, y, 0), "Columna de la prensa", 40)
    box(g, ((x + lado) / 2, y, VIGA), (lado - x + 0.24, 0.17, 0.13), brass(), 0.035)
    cyl(g, (x, y, VIGA), 0.115, 0.17, brass(rims), 0.02, n=40)
    husillo = group("Husillo", g, (x, y, VIGA - 0.05), Z, (1, 1, VIGA - 0.35 - z - ARRIBA))
    cyl(husillo, (0, 0, -0.5), 0.05, 1, brass(rims), 0.004, n=28)
    volante = group("Volante", g, (x, y, VIGA + 0.12))
    cyl(volante, (0, 0, -0.02), 0.04, 0.1, brass(rims), 0.008, n=24)
    ring(volante, (0, 0, 0.02), 0.23, 0.024, brass())
    for a in (0, 90):
        box(volante, (0, 0, 0.02), (0.44, 0.03, 0.022), brass(), 0.008, (0, 0, deg(a)))
    pie = group("Pie", g, (x, y, z + ARRIBA))
    cara = group("Cara", pie, Z, (deg(INCLINA), 0, 0))
    cyl(cara, (0, 0, 0.05), 0.25, 0.1, brass(), 0.022, n=64)
    cyl(cara, (0, 0, 0.115), 0.19, 0.05, AZUL, 0.015, n=56)
    cyl(cara, (0, 0, 0.16), 0.13, 0.06, brass(), 0.018, n=48)
    ball(pie, (0, -0.09, 0.2), 0.1, brass(rims), n=24)
    cyl(pie, (0, -0.02, 0.27), 0.085, 0.14, brass(), 0.016, n=32)
    return husillo, volante, pie


# Suelo y contexto ------------------------------------------------------------------------------------


def hacer_camino(escena):
    """Baldosas de una parada a la siguiente. Devuelve las que se encienden en cada remisión, en orden."""
    paradas = [INICIO, *(parada(v) for v in range(3))]
    tramos = []
    for t, (a, b) in enumerate(zip(paradas, paradas[1:])):
        n = max(3, round(hypot(b[0] - a[0], b[1] - a[1]) / 0.42))
        giro = (0, 0, deg(rumbo(a, b) - 90))
        luces = []
        for k in range(1 if t else 0, n + 1):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            box(escena, (x, y, S + 0.012), (0.3, 0.46, 0.03), MARFIL if k % 2 else "#a9cbe2", 0.012, giro, "Baldosa")
            if t:
                viva = (x, y, S + 0.03)
                luces.append(box(escena, viva, (0.25, 0.41, 0.012), lit(CELESTE, 1.0), 0.005, giro, "Baldosa viva"))
        tramos.append(luces)
    return tramos[1:]


def hacer_contexto(escena):
    """Cordón de espera, banco con periódico, y un gorrión, bajos y por delante; las dos plantas, detrás."""
    postes = ((-0.75, -2.3), (0.05, -2.45), (0.85, -2.3))
    perfil = ((0, 0), (0.12, 0), (0.12, 0.025), (0.03, 0.05), (0.022, 0.5), (0.045, 0.53), (0.035, 0.58), (0, 0.6))
    for x, y in postes:
        torno(escena, perfil, brass(), (x, y, S), "Poste", 28)
    for (x0, y0), (x1, y1) in zip(postes, postes[1:]):
        comba = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, S + 0.5 - 0.72 * t * (1 - t)) for t in (0, 0.3, 0.5, 0.7, 1)]
        line(escena, comba, 0.024, AZUL, "Cordón de espera", soft=True)
    b = group("Banco", escena, (1.72, -1.78, S), (0, 0, deg(36)))
    for y in (-0.05, 0.15):
        box(b, (0, y, 0.3), (0.95, 0.185, 0.045), CUERO_2, 0.015)
    for x in (-0.36, 0.36):
        box(b, (x, 0.05, 0.14), (0.06, 0.34, 0.28), brass(rims), 0.015)
    box(b, (0.16, 0.04, 0.34), (0.3, 0.24, 0.035), PORCELANA, 0.01, (0, 0, deg(14)), "Periódico")
    matas = []
    hojas = ((10, 8, 0.72), (80, 32, 0.6), (150, 28, 0.66), (215, 38, 0.58), (285, 30, 0.64), (335, 48, 0.5))
    maceta = ((0, 0), (0.15, 0), (0.17, 0.03), (0.21, 0.27), (0.23, 0.28), (0.23, 0.33), (0.19, 0.33), (0, 0.3))
    for x, y, talla in ((-1.02, 1.62, 1.3), (1.02, 1.62, 1.3)):
        p = group("Planta", escena, (x, y, S), Z, talla)
        torno(p, maceta, CELESTE, n=40)
        ring(p, (0, 0, 0.15), 0.195, 0.011, brass())
        mata = group("Mata", p, (0, 0, 0.3))
        for k, (giro, abre, alto) in enumerate(hojas):
            a, c = deg(abre), deg(giro)
            medio = (alto / 2 * sin(a) * cos(c), alto / 2 * sin(a) * sin(c), alto / 2 * cos(a))
            hoja = ball(mata, medio, (0.03, 0.1, alto / 2), HOJA if k % 2 else HOJA_2, "Hoja")
            hoja.rotation_euler = (0, a, c)
        matas.append(mata)
    g = group("Gorrión", escena, (0.55, -1.35, S), (0, 0, deg(-50)))
    pardo = "#6b4631"
    ball(g, (0, 0.02, 0.08), (0.075, 0.11, 0.08), "#8a6248", n=20)
    ball(g, (0, -0.02, 0.085), (0.062, 0.085, 0.062), MARFIL, n=20)
    ball(g, (0, -0.09, 0.185), 0.055, pardo, n=20)
    cyl(g, (0, -0.15, 0.18), 0.016, 0.05, brass(), 0.002, FRONT, n=10, top=0.002)
    box(g, (0, 0.15, 0.11), (0.05, 0.13, 0.018), pardo, 0.006, (deg(18), 0, 0))
    for s in (-1, 1):
        ball(g, (s * 0.07, 0.03, 0.11), (0.018, 0.08, 0.05), pardo, n=16)
    return matas, g


# La gestora, pose a pose -----------------------------------------------------------------------------


def paseos():
    """Los tres paseos: [(primera pose, última, de, a)]."""
    p = [INICIO, *(parada(v) for v in range(3))]
    return [(2, 14, p[0], p[1]), (54, 66, p[1], p[2]), (100, 111, p[2], p[3])]


def tirones():
    """Por ventanilla: pose en que la mano llega al tirador, y altura del tirador en cada pose del tirón."""
    return [(a, valores_gesto(a, b, SUELTO, TIRADO, 0.05, 0.05)) for a, b in ((18, 23), (70, 75), (115, 120))]


def al_cuerpo(p, sitio, giro):
    """Un punto de la escena, en las medidas del cuerpo de la gestora."""
    x, y = gira(p[0] - sitio[0], p[1] - sitio[1], -giro)
    return x / TALLA, y / TALLA, (p[2] - S) / TALLA


def pistas():
    """Giro, manos y cabeza de la gestora: listas [(pose, valor)] para `pista`."""
    r1, r2, r3 = (rumbo(p, q) % 360 for _, _, p, q in paseos())
    ante = [180 + VENTANILLAS[0][2], 180, 90 + VENTANILLAS[2][2]]  # cómo se pone delante de cada una
    giro = [(1, r1), (12, r1), (15, ante[0]), (43, ante[0]), (48, 28), (52, 28), (56, r2), (63, r2), (67, ante[1])]
    giro += [(89, ante[1]), (94, 28), (98, 28), (102, r3), (110, r3), (112, ante[2]), (157, ante[2]), (163, 46)]
    # Mano libre: tira de los cordones, coge los papelitos, los enseña y los guarda.
    libre = [(1, QUIETA), (16, QUIETA)]
    for v, (llega, alturas) in enumerate(tirones()):
        libre += [(f, al_cuerpo(en_escena(v, (*CORDON, z)), parada(v), ante[v])) for f, z in alturas]
        libre.append((llega + 8, QUIETA))
        if v < 2:
            c = (43, 90)[v]
            libre += [(c, QUIETA), (c + 3, COGE), (c + 5, ENSENA), (c + 8, ENSENA), (c + 12, GUARDA), (c + 15, QUIETA)]
            libre.append(((68, 113)[v], QUIETA))
    atenta = (0.29, -0.24, 0.72)
    libre += [(133, QUIETA), (136, atenta), (147, atenta), (150, (0.42, -0.2, 1.12)), (155, atenta), (159, atenta)]
    libre += [(164, (0.36, -0.12, 1.24)), (167, (0.36, -0.12, 1.2))]
    abierta = (-0.09, -0.29, 0.62)
    asa = [(1, ASA), (51, ASA), (55, abierta), (58, ASA), (98, ASA), (102, abierta), (105, ASA)]
    # Cabeceo (- arriba) y lado (- hacia la derecha de la pantalla cuando está de espaldas).
    persiana, flecha, nota, hoja = (-14, 0), (-24, -52), (10, 22), (12, -6)
    nada, atril = (0, 0), (-6, 12)
    cabeza = [(1, nada), (16, nada), (19, persiana), (30, persiana), (36, flecha), (41, flecha), (48, nota), (52, nota)]
    cabeza += [(56, nada), (68, nada), (71, persiana), (79, persiana), (84, flecha), (88, flecha), (95, nota)]
    cabeza += [(98, nota), (102, nada), (113, nada), (116, (-12, 20)), (122, atril), (131, atril), (136, hoja)]
    cabeza += [(139, hoja), (143, (-20, -4)), (148, hoja), (150, (-14, -6)), (156, hoja), (159, hoja), (164, (4, 14))]
    return dict(giro=giro, libre=libre, asa=asa, cabeza=cabeza)


PISTAS = pistas()


def gestora_en(f):
    """Todo lo que hace la gestora en la pose `f`: sitio, giro, piernas, manos (medidas del cuerpo) y cabeza."""
    sitio, alto, zancada = INICIO, 0.0, 0.0
    for a, b, p, q in paseos():
        if f >= a:
            t = min(1, (f - a) / (b - a))
            u = 0.6 * t + 0.4 * suave(t)
            sitio = (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u) if t < 1 else q
            onda = sin(pi * round((b - a) / 3) * t) if 0 < t < 1 else 0.0
            zancada, alto = 28 * onda, 0.05 * abs(onda)
    giro, mano, cartera, cabeza = (pista(PISTAS[k], f) for k in ("giro", "libre", "asa", "cabeza"))
    if zancada:
        vaiven = 0.15 * zancada / 28
        if mano == QUIETA:
            mano = (mano[0], mano[1] - vaiven, mano[2] + abs(vaiven) * 0.15)
        cartera = (cartera[0], cartera[1] + vaiven * 0.5, cartera[2] + abs(vaiven) * 0.06)
    if 148 < f < 154:  # el golpe de la prensa la hace saltar
        alto += 0.13 * sin(pi * (f - 148) / 6)
    return dict(sitio=(*sitio, S + alto), giro=giro, zancada=zancada, mano=mano, cartera=cartera, cabeza=cabeza)


def mano_en_escena(f):
    """La mano libre de la gestora: ahí va lo que lleva."""
    e = gestora_en(f)
    x, y = gira(e["mano"][0] * TALLA, e["mano"][1] * TALLA, e["giro"])
    return e["sitio"][0] + x, e["sitio"][1] + y, e["sitio"][2] + e["mano"][2] * TALLA


def mueve_gestora(guion, g):
    for f in range(1, FIN + 1):
        e = gestora_en(f)
        z = deg(e["zancada"])
        claves = [(g["raiz"], "location", e["sitio"]), (g["cuerpo"], "rotation_euler", (0, 0, deg(e["giro"])))]
        claves.append((g["cabeza"], "rotation_euler", (deg(e["cabeza"][0]), 0, deg(e["cabeza"][1]))))
        claves += [(p, "rotation_euler", (v, 0, 0)) for p, v in zip(g["piernas"], (-z, z))]
        for lado, brazos, mano in zip((-1, 1), g["brazos"], (e["cartera"], e["mano"])):
            claves += [(ob, "rotation_euler", v) for ob, v in zip(brazos, brazo_hacia(lado, mano))]
        for ob, campo, v in claves:
            if f == 1 or guion.valor(ob, campo, f) != v:
                guion.pon(ob, campo, [(f, v)])


def mueve_brazo(guion, persona, lado, *claves):
    """Un brazo de un empleado: [(pose, mano)], con la mano como si fuera la de +x (la otra va en espejo)."""
    for f in range(claves[0][0], claves[-1][0] + 1):
        x, y, z = pista(claves, f)
        for ob, v in zip(persona["brazos"][lado > 0], brazo_hacia(lado, (lado * x, y, z))):
            guion.pon(ob, "rotation_euler", [(f, v)])


# Montaje ---------------------------------------------------------------------------------------------


def abren(guion, puestos, empleados):
    """Lo que se repite en las tres: tirón, persiana, farolillo y el empleado que levanta la vista."""
    for v, (puesto, empleado, (llega, alturas)) in enumerate(zip(puestos, empleados, tirones())):
        guion.pon(puesto["tirador"], "location", [(f, (*CORDON, z)) for f, z in alturas])
        guion.pon(puesto["cuerda"], "scale", [(f, (1, 1, POLEA - z)) for f, z in alturas])
        subida = valores_gesto(llega + 1, llega + 7, 0.0, SUBE, 0.02, 0.05)
        for lama, z in puesto["lamas"]:
            guion.pon(lama, "location", [(f, (0, 0.03, min(z + s, HUECO + 0.1))) for f, s in subida])
        guion.ve(puesto["luz"], (llega + 7, 159 if v == 2 else FIN))
        guion.pon(empleado["cabeza"], "rotation_euler", [(1, (deg(12), 0, deg(-10)))])
        guion.gesto(empleado["cabeza"], "rotation_euler", llega + 3, llega + 8, (deg(-4), 0, deg(-16)), 0, 0.1)
        for lado in (-1, 1):
            mueve_brazo(guion, empleado, lado, (1, APOYO))


def remiten(guion, escena, empleados, flechas, camino, de_cara):
    """`raiz` y `sigue`: el gesto del empleado, la flecha, las baldosas y el papelito."""
    uno, dos, _ = empleados
    guion.sacude(uno["cabeza"], 27, 37, (0, 0, 32))
    senala, hombros = (0.4, -0.2, 1.0), (0.37, -0.24, 0.93)
    mueve_brazo(guion, uno, 1, (29, APOYO), (35, senala), (41, senala), (46, APOYO))
    for lado in (-1, 1):
        mueve_brazo(guion, dos, lado, (79, APOYO), (82, hombros), (88, hombros), (92, APOYO))
    guion.gesto(dos["raiz"], "location", 79, 82, (*EMPLEADOS[1][:2], EMPLEADOS[1][2] + 0.06), 0, 0.2)
    guion.gesto(dos["raiz"], "location", 88, 92, EMPLEADOS[1], 0, 0.1)
    guion.gesto(dos["cabeza"], "rotation_euler", 79, 83, (0, deg(17), 0), 0, 0.1)
    guion.gesto(dos["cabeza"], "rotation_euler", 88, 93, (0, 0, deg(-14)), 0, 0.1)
    for i, (abre, cierra, sale, guarda) in enumerate(((29, 40, 41, 55), (79, 87, 88, 102))):
        guion.gesto(flechas[i], "rotation_euler", abre, cierra, (0, deg(CAIDA), 0), 0.07, 0.17)
        for luz, f in zip(camino[i], cadena(len(camino[i]), cierra - 4, 1)):
            guion.ve(luz, (f, (67, 112)[i]))
        fuera, nota = hacer_papelito(escena)
        x, y, z = ranura = en_escena(i, (*RANURA, MOSTRADOR + 0.1))
        torcido = (0, 0, deg(VENTANILLAS[i][2]))
        guion.pon(nota, "rotation_euler", [(1, torcido)])
        guion.gesto(nota, "rotation_euler", sale + 3, sale + 6, de_cara, 0, 0)
        guion.pon(nota, "location", [(1, (x, y, z - 0.34))])
        guion.gesto(nota, "location", sale, sale + 3, ranura, 0, 0.05)
        guion.lanza(nota, sale + 3, sale + 6, ranura, mano_en_escena(sale + 6), 0.12)
        guion.pon(nota, "location", [(f, mano_en_escena(f)) for f in range(sale + 7, guarda + 1)])
        guion.ve(fuera, (sale, guarda))


def contesta(guion, archivero, cajon, papel_fuera, papel):
    """El archivero abre el cajón, saca el papel por el hueco y lo posa en el atril."""
    dentro, asoma = (0.28, 0.36, 1.2), (0.26, 0.3, 1.46)
    guion.gesto(archivero["cuerpo"], "rotation_euler", 123, 126, (0, 0, deg(75)), 0, 0)
    guion.gesto(archivero["cabeza"], "rotation_euler", 123, 126, (deg(6), 0, deg(10)), 0, 0)
    guion.gesto(cajon, "location", 124, 129, (0.28, 0.27, 1.27), 0.06, 0.1)
    guion.pon(papel, "location", [(1, dentro)])
    guion.pon(papel, "rotation_euler", [(1, (deg(80), 0, 0))])
    guion.pon(papel, "scale", [(1, (0.42, 0.42, 1))])
    guion.ve(papel_fuera, (126, FIN))
    guion.gesto(papel, "location", 126, 130, asoma, 0, 0.08)
    # Vuela hasta encima del atril y baja a plomo: así no lo cruza.
    encima = en_papel(0, 0, 0.16)
    guion.lanza(papel, 131, 135, asoma, encima, 0.02)
    guion.pon(papel, "location", [(136, en_papel(0, 0))])
    guion.gesto(papel, "rotation_euler", 131, 135, (deg(INCLINA), 0, 0), 0, 0)
    guion.gesto(papel, "scale", 131, 135, (1, 1, 1), 0, 0)
    guion.gesto(cajon, "location", 133, 137, (0.28, 0.47, 1.27), 0, 0)
    guion.gesto(archivero["cuerpo"], "rotation_euler", 131, 135, Z, 0, 0)
    guion.gesto(archivero["cabeza"], "rotation_euler", 131, 136, (deg(8), 0, deg(-6)), 0, 0)
    # Se acerca, coge el papel por el canto y lo lleva hasta soltarlo sobre el atril.
    for f, g, sitio in ((123, 126, (-0.15, 0.4, 0.2)), (131, 135, (-0.2, 0.3, 0.2)), (136, 138, EMPLEADOS[2])):
        guion.gesto(archivero["raiz"], "location", f, g, sitio, 0, 0)

    def canto(f):
        """El canto izquierdo del papel, en las medidas del cuerpo del archivero (y en espejo)."""
        (px, py, pz), k = guion.valor(papel, "location", f), guion.valor(papel, "scale", f)[0]
        cae, v = guion.valor(papel, "rotation_euler", f)[0], pista([(131, 0.0), (135, 0.42)], f) * k
        cx, cy, cz = guion.valor(archivero["raiz"], "location", f)
        giro = degrees(guion.valor(archivero["cuerpo"], "rotation_euler", f)[2])
        x, y = gira(px - (PW / 2 - 0.02) * k - cx, py + v * cos(cae) - cy, -giro)
        return -x / TALLA, y / TALLA, (pz + v * sin(cae) - cz) / TALLA

    mueve_brazo(guion, archivero, -1, (123, APOYO), *((f, canto(f)) for f in range(126, 136)), (138, APOYO))


def sella(guion, v3, faro, atril, prensa, medalla, archivero):
    """La prensa coge impulso, cae, deja la medalla entre gotas de lacre y sube."""
    husillo, volante, pie = prensa
    x, y, z = en_papel(*MEDALLA, 0.075)
    alto = z + ARRIBA
    baja = valores_gesto(139, 143, alto, alto + 0.05, 0, 0)
    baja += [(143 + i, alto + 0.05 - (ARRIBA + 0.05) * (i / 5) ** 2) for i in range(1, 6)]
    for f, h in baja + valores_gesto(157, 167, z, alto, 0.0, 0.03):
        guion.pon(pie, "location", [(f, (x, y, h))])
        guion.pon(husillo, "scale", [(f, (1, 1, VIGA - 0.35 - h))])
        guion.pon(volante, "rotation_euler", [(f, (0, 0, (alto - h) * 2.6))])
    sello, lacre, gotas = medalla
    guion.ve(sello, (148, FIN))
    guion.pon(lacre, "scale", [(1, 1)] + [(f, k) for f, k in valores_cae(142, 152, 0.0, 1.0, 0.2)[1] if f >= 148])
    destinos = ((-0.06, 0.02), (0.31, 0.06), (0.0, -0.38), (0.32, -0.36))
    for k, ((fuera, r, gota), (a, b), sube) in enumerate(zip(gotas, destinos, (0.62, 0.5, 0.42, 0.55))):
        llega = 153 + k % 3
        guion.lanza(gota, 148, llega, (*MEDALLA, 0.05), (a, b, 0.02), sube)
        aplasta = [(1, 1.3, 1.1), (llega, 1.3, 1.1), (llega + 1, 1.7, 0.4), (llega + 2, 1.45, 0.5)]
        guion.pon(gota, "scale", [(f, (r * w, r * w, r * h)) for f, w, h in aplasta])
        guion.ve(fuera, (148, FIN))
    guion.gesto(archivero["cabeza"], "rotation_euler", 148, 151, (deg(-12), 0, 0), 0, 0)
    guion.gesto(archivero["cabeza"], "rotation_euler", 158, 163, (deg(10), 0, deg(-4)), 0.1, 0.1)
    hecho = ball(v3, faro, 0.07, lit(mint, 1.6), "Farolillo menta", n=20)
    filo = group("Filo menta", atril)
    for s in (-1, 1):
        box(filo, (s * (PW / 2 + 0.03), 0, -0.004), (0.03, PH + 0.04, 0.03), lit(mint, 1.0), 0.008)
    box(filo, (0, PH / 2 + 0.022, -0.004), (PW + 0.09, 0.03, 0.03), lit(mint, 1.0), 0.008)
    guion.ve(filo, (160, FIN))
    guion.pon(hecho, "scale", [(1, HIDE), (160, 0.07)])


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(CAM)))
    guion = Guion()
    camino = hacer_camino(escena)
    matas, gorrion = hacer_contexto(escena)
    puestos = [hacer_ventanilla(escena, i) for i in range(3)]
    v1, v2, v3 = (p["grupo"] for p in puestos)
    cupula, toldo = remate_cupula(v1), remate_toldo(v2)
    columnas, fronton, cajon = remate_columnas(v3)
    empleados = [hacer_empleado(v, i) for i, v in enumerate((v1, v2, v3))]
    flechas = [hacer_flecha(escena, i) for i in range(2)]
    atril = hacer_atril(v3)
    papel_fuera, papel = hacer_papel(v3)
    medalla = hacer_medalla(atril)
    prensa = hacer_prensa(v3)
    mueve_gestora(guion, hacer_gestora(escena))

    abren(guion, puestos, empleados)
    remiten(guion, escena, empleados, flechas, camino, (deg(-20), 0, deg(cfg.get("angle", CAM) - CAM)))
    contesta(guion, empleados[2], cajon, papel_fuera, papel)
    sella(guion, v3, puestos[2]["faro"], atril, prensa, medalla, empleados[2])

    # Lo que reacciona: remates, plantas, columnas y el gorrión, que da saltitos.
    guion.sacude(matas[0], 9, 16, (4, 6, 0))
    guion.sacude(cupula, 36, 41, (0, 2.5, 0))
    guion.sacude(toldo, 83, 88, (2.5, 0, 0))
    guion.sacude(matas[1], 83, 88, (4, 6, 0))
    for s, c in zip((1, -1), columnas):
        guion.sacude(c, 148, 156, (0, 3.5 * s, 0))
    guion.sacude(fronton, 148, 157, (1.5, 2.2, 0))
    guion.sacude(matas[1], 148, 156, (4, 7, 0))
    sitio = (0.55, -1.35, S)
    for f, x, y, salto in ((36, 0.3, -1.5, 0.18), (83, 0.62, -1.3, 0.18), (149, 0.2, -1.25, 0.32)):
        guion.lanza(gorrion, f, f + 4, sitio, (x, y, S), salto)
        sitio = (x, y, S)
    guion.aplica()
    return dict(ACCIONES)
