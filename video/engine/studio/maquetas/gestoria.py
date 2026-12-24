"""La gestoría (analogía de la resolución recursiva): pides el trámite una vez y te devuelven el papel hecho.

Un mostrador curvo de nogal con encimera marfil, timbre, lámpara de banquero y, detrás, el archivador de cajoncitos.
La gestora (chaqueta violeta, moño, gafas doradas) atiende por dentro; la vecina (chaqueta ámbar, melena) espera de
perfil a la izquierda. El protagonista es un papel enorme que va de mano en mano, siempre de cara a la cámara.

- `encarga`: la vecina golpea el timbre, alza su papel sin resolver y se lo pasa; la gestora lo mira, asiente y lo
  guarda en una cartera grande, que se cierra.
- `entrega`: (corte) la cartera se abre, la gestora saca el papel ya hecho, con su bloque menta, y se lo da en arco a la
  vecina, que lo levanta.
- `copia`: (corte) en un atril doble está el original con la medalla dorada. La gestora pone al lado una hoja limpia;
  los renglones y el bloque menta se copian volando; la medalla no se mueve y en la hoja solo sale un aro de trazos,
  vacío. Esa hoja es la que recibe la vecina.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  encarga    1 la vecina se acerca y golpea el timbre (golpe en 8)
            11 alza el papel y se lo tiende; la gestora lo coge en 20
            21 la gestora se lo acerca, lo mira y asiente
            30 lo tumba, lo mete en la cartera y la cartera se cierra (40)                  reposo 43-46
  entrega   47 toca la cartera y la tapa cae abierta
            57 saca el papel hecho y lo pone derecho
            69 se lo da en arco; la vecina lo coge en 77
            80 la vecina vuelve a su sitio y lo levanta                                     reposo 88-92
  copia     93 baja la hoja limpia hasta el atril (se apoya en 101)
           104 tres renglones y el bloque menta saltan del original a la hoja, en cadena
           119 la medalla se mece y no se mueve de sitio; en la hoja sale el aro de trazos
           128 le da la hoja (la coge en 136) y la vecina la levanta                        reposo 142-146

El papel manda y las manos lo siguen: cada pose se calcula primero dónde está el papel y luego, con dos huesos por
brazo, cómo llega la mano a su punto de agarre. Todo cuelga de «Escena», girada como la cámara: x es la derecha de la
pantalla y -y viene hacia quien mira.
"""

from math import asin, atan2, cos, pi, sin, sqrt, radians as deg

import bmesh

from maquetas.gestos import cadena, suave, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA
from props import D, Z, amber, ball, base, box, brass, cyl, group, ice, ink, key, line, link, lit, material
from props import mint, rims, ring, violet

CAMERA = (6.8, 1.25, 20, 18)
ACCIONES = dict(encarga=[1, 46], entrega=[47, 92], copia=[93, 146])
# El papel en lo alto, la mata agitada (39, 52 y 101), el vuelo a la vecina, la hoja en alto y los renglones en el aire.
EXTREMOS = [15, 39, 52, 73, 95, 101, 110]
# La cartera ya cerrada; el papel hecho, en alto; el atril solo está en `copia`; la hoja sin medalla, en alto.
LATE_ANCHORS = {"encarga": 43, "entrega": 88, "copia": 142, "medalla": 93, "hueco": 142}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cartera": (0.7714, 0.3659, 1.75),  # el frente de la cartera cerrada, (43-50); en `copia` está en el suelo
    "timbre": (-1.3977, -0.2533, 1.5),  # la cúpula del timbre (siempre)
    "medalla": (1.2339, 0.5862, 1.6653),  # la medalla del atril (desde 93)
    "hueco": (-0.6554, -1.2402, 1.9089),  # el aro vacío, con la hoja ya entregada (142-146)
    "gestora": (-0.4984, 0.3166, 2.232),  # su cara, detrás del mostrador (1-13 y 87-92)
    "vecina": (-1.473, -1.1587, 1.932),  # su cara, en su sitio (1, 43-70 y 142-146)
    "encarga": (0.7098, 0.535, 2.28),  # el asa de la cartera ya cerrada (43-50)
    "entrega": (-0.8458, -1.1847, 2.5736),  # lo alto del papel hecho, en alto (88-92)
    "copia": (-0.9275, -1.2819, 2.2141),  # el tercer renglón de la hoja entregada (142-146)
    "foco": (0.0, 0.0, 1.75),  # el centro del mostrador
}

FIN = ACCIONES["copia"][1]
S = 0.35  # suelo: la tapa de la peana
T = 1.3  # la encimera

NOGAL, NOGAL_2, NOGAL_3, MIEL = "#7a4522", "#935a30", "#54301a", "#b27a45"
MARFIL, CREMA = "#f6ead0", "#fff8e8"
CUERO, CUERO_2, FORRO = "#553a9c", "#6c4dbd", "#cfc2f5"
PIZARRA = "#2f4a6b"  # los trazos del aro vacío: oscuro y neutro
ORO, ORO_2, ORO_3 = "#eba52a", "#ffd268", "#a9691c"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Mostrador: sector de corona con el centro detrás. Radio de fuera, fondo y medio ángulo.
CENTRO, RADIO, HONDO, ABRE = 3.35, 3.6, 0.62, 28.2

# Personas: escala, sitios (en la escena) y huesos. El tronco gira en la cadera y cada brazo, en hombro y codo.
E, CADERA, HOMBRO, BRAZO = 1.4, 0.48, (0.24, -0.02, 0.38), 0.29
GESTORA = (-0.36, 0.72, S + 0.3)  # sobre una tarima
VECINA, CERCA = (-2.03, -0.55, S), (-1.68, -0.27, S)
PERFIL = 82  # la vecina mira al mostrador, un poco abierta hacia la cámara

# El papel: ancho, alto y, dentro de él, el sitio (x, z) de sus marcas.
PAPEL = (0.75, 1.0)
RENGLONES = ((-0.03, 0.33, 0.56), (-0.07, 0.2, 0.48), (-0.11, 0.07, 0.4))  # x del centro, z y largo
BLOQUE, SELLO, SELLO_R = (-0.2, -0.24), (0.16, -0.24), 0.16
INCLINA = -10.0  # algo tumbado hacia atrás, de cara a la cámara
# Agarres en el papel (x, y, z): canto izquierdo, arriba (vecina) y abajo (gestora); canto de abajo (gestora).
AGARRE_V, AGARRE_G, AGARRE_B = (-0.4, -0.02, -0.03), (-0.4, -0.02, -0.3), (0.04, -0.03, -0.52)

# Sitios del centro del papel, en la escena.
BAJO = (-1.2, -0.87, 1.16)  # colgando de la mano de la vecina
ENCUENTRO = (-0.84, 0.02, 1.96)  # las dos manos en el papel
MIRA = (0.42, 0.02, 2.0)  # delante de la gestora, a su lado
ALTO = (-1.2, -0.87, 2.14)  # la vecina lo levanta
CARTERA = (0.85, 0.24, T)
GUARDADO = (CARTERA[0], CARTERA[1] - 0.02, T + 0.05 + PAPEL[0] / 2)  # tumbado, dentro de la cartera
APARTADA = (2.12, -0.95, S)  # en `copia` la cartera espera en el suelo
ATRIL = (0.75, 0.2, T)  # doble: la hoja a la izquierda y el original a la derecha
SITIO_Z = T + 0.1 + PAPEL[1] / 2 * cos(deg(INCLINA)) + 0.004
COPIA, ORIGINAL = (0.3, 0.2, SITIO_Z), (1.2, 0.2, SITIO_Z)
TIMBRE = (-1.4, 0.24, T)
CAJON = (0.6975, -0.262, 1.875)  # el cajoncito que se abre, en el archivador
ABIERTA = 68  # grados de la tapa de la cartera


# Geometría pura --------------------------------------------------------------------------------------


def matriz(rx=0.0, ry=0.0, rz=0.0):
    """Rz · Ry · Rx, el orden XYZ de Blender, en radianes."""
    a, b, c, d, e, f = cos(rx), sin(rx), cos(ry), sin(ry), cos(rz), sin(rz)
    return ((e * c, e * d * b - f * a, e * d * a + f * b), (f * c, f * d * b + e * a, f * d * a - e * b),
            (-d, c * b, c * a))


def por(m, v):
    return tuple(sum(p * q for p, q in zip(fila, v)) for fila in m)


def vuelta(m, v):
    """La matriz traspuesta por el vector: deshace el giro."""
    return tuple(sum(m[i][j] * v[i] for i in range(3)) for j in range(3))


def suma(a, b, k=1.0):
    return tuple(p + q * k for p, q in zip(a, b))


def unidad(v):
    n = sqrt(sum(c * c for c in v)) or 1
    return tuple(c / n for c in v)


def cruz(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def en_papel(centro, punto, inclina=INCLINA, tumba=0.0, mira=0.0):
    """Un punto (x, y, z) del papel, en la escena. `tumba` gira el papel en su plano; `mira` va en radianes."""
    return suma(centro, por(matriz(deg(inclina), 0, mira), por(matriz(0, deg(tumba)), punto)))


def hombro(raiz, giro, tronco, lado):
    """El hombro en la escena. `tronco` son los tres giros de la cadera."""
    p = suma((0, 0, CADERA), por(matriz(*tronco), (lado * HOMBRO[0], HOMBRO[1], HOMBRO[2])))
    return suma(raiz, por(matriz(0, 0, giro), p), E)


def alcanza(raiz, giro, tronco, lado, meta):
    """Giros de hombro y codo para que la mano llegue a `meta` (en la escena), con el codo hacia abajo y afuera."""
    v = vuelta(matriz(0, 0, giro), suma(meta, hombro(raiz, giro, tronco, lado), -1))
    v = vuelta(matriz(*tronco), tuple(c / E for c in v))
    d = min(sqrt(sum(c * c for c in v)), 2 * BRAZO * 0.9995)
    u = unidad(v)
    polo = (lado * 0.45, 0.35, -0.9)
    polo = unidad(suma(polo, u, -sum(p * q for p, q in zip(polo, u))))
    codo = suma(tuple(c * d / 2 for c in u), polo, sqrt(BRAZO * BRAZO - d * d / 4))
    ante = suma(tuple(c * d for c in u), codo, -1)
    z = unidad(tuple(-c for c in codo))
    x = unidad(cruz(ante, codo))
    y = cruz(z, x)
    m = tuple((x[i], y[i], z[i]) for i in range(3))
    f = vuelta(m, ante)
    giros = (atan2(m[2][1], m[2][2]), -asin(max(-1, min(1, m[2][0]))), atan2(m[1][0], m[0][0]))
    return giros, (atan2(f[1], -f[2]), 0, 0)


def cara(raiz, giro):
    """El centro de la cara de una persona en reposo."""
    return suma(raiz, por(matriz(0, 0, deg(giro)), (0, -0.18, 1.13)), E)


def marca(centro, sitio):
    return en_papel(centro, (sitio[0], -0.03, sitio[1]))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        cartera=(CARTERA[0], CARTERA[1] - 0.16, T + 0.45),
        timbre=suma(TIMBRE, (0, 0, 0.2)),
        medalla=marca(ORIGINAL, SELLO),
        hueco=marca(ALTO, SELLO),
        gestora=cara(GESTORA, 0),
        vecina=cara(VECINA, PERFIL),
        encarga=(CARTERA[0], CARTERA[1] + 0.02, T + 0.98),
        entrega=marca(ALTO, (0, 0.435)),
        copia=marca(ALTO, RENGLONES[2][:2]),
        foco=(0, 0, 1.75),
    )
    m = matriz(0, 0, deg(CAMERA[2]))
    return {k: tuple(round(c, 4) for c in por(m, p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


class Pistas:
    """Un valor por pose, objeto y campo: vale el último escrito. Al final se escriben las claves donde algo cambia y en
    los dos extremos de cada acción, así que Blender no interpola nada."""

    def __init__(self):
        self.d = {}

    def pon(self, ob, campo, f, v):
        self.d.setdefault((ob, campo), {})[f] = tuple(v)

    def valor(self, ob, campo, f):
        filas = self.d[ob, campo]
        return filas[max(p for p in filas if p <= f)]

    def ver(self, ob, f, si):
        self.pon(ob, "scale", f, (1, 1, 1) if si else (HIDE,) * 3)

    def _todas(self, ob, campo, filas):
        for f, v in filas:
            self.pon(ob, campo, f, v)

    def gesto(self, ob, campo, a, b, hasta, previo=0.08, pasa=0.06):
        self._todas(ob, campo, valores_gesto(a, b, self.valor(ob, campo, a), tuple(hasta), previo, pasa))

    def lanza(self, ob, a, b, hasta, altura, frente=0.0):
        """En arco; `frente` lo acerca además a quien mira a mitad de camino."""
        for f, (x, y, z) in valores_lanza(a, b, self.valor(ob, "location", a), tuple(hasta), altura):
            t = (f - a) / (b - a)
            self.pon(ob, "location", f, (x, y - 4 * frente * t * (1 - t), z))

    def sacude(self, ob, a, b, grados):
        reposo = self.valor(ob, "rotation_euler", a)
        filas = valores_sacude(a, b, tuple(deg(g) for g in grados))
        self._todas(ob, "rotation_euler", [(f, suma(reposo, v)) for f, v in filas])

    def aplica(self):
        bordes = {f for tramo in ACCIONES.values() for f in tramo}
        for (ob, campo), filas in self.d.items():
            v = [filas[1]]
            for f in range(2, FIN + 1):
                v.append(filas.get(f, v[-1]))
            for f in range(1, FIN + 1):
                antes, luego = v[max(f - 2, 0)], v[min(f, FIN - 1)]
                if f in bordes or v[f - 1] != antes or v[f - 1] != luego:
                    key(ob, f, campo, v[f - 1])


# Herramientas ----------------------------------------------------------------------------------------


def torno(par, perfil, color, pos=Z, nombre="Torneado", n=56):
    """Pieza torneada: `perfil` son puntos (radio, altura) de abajo arriba, con el eje en z."""
    b = bmesh.new()
    aros = []
    for r, z in perfil:
        giros = [2 * pi * i / n for i in range(n)] if r > 1e-5 else [0]
        aros.append([b.verts.new((r * cos(a), r * sin(a), z)) for a in giros])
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


def curvo(par, fuera, dentro, abre, z, alto, color, nombre, canto=0.014):
    """Tramo de corona visto desde arriba, con el centro en (0, CENTRO): zócalo, cuerpo o encimera del mostrador."""
    n = 28
    borde = []
    for r, signo in ((fuera, 1), (dentro, -1)):
        for i in range(n + 1):
            a = deg(signo * abre * (2 * i / n - 1))
            borde.append((r * sin(a), CENTRO - r * cos(a)))
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = alto / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 3
    sp = datos.splines.new("POLY")
    sp.points.add(len(borde) - 1)
    for p, (x, y) in zip(sp.points, borde):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, (0, 0, z))


# Piezas ----------------------------------------------------------------------------------------------


def hacer_mostrador(escena):
    """Mostrador curvo: zócalo, cuerpo con cuarterones, encimera marfil con canto de latón y barra para los pies."""
    dentro = RADIO - HONDO
    curvo(escena, RADIO - 0.05, dentro + 0.05, ABRE - 0.8, S + 0.05, 0.1, NOGAL_3, "Zócalo")
    curvo(escena, RADIO - 0.03, dentro + 0.03, ABRE - 0.4, S + 0.47, 0.76, NOGAL, "Cuerpo")
    curvo(escena, RADIO + 0.015, dentro, ABRE + 0.2, T - 0.1, 0.05, brass(), "Canto", 0.01)
    curvo(escena, RADIO + 0.05, dentro - 0.03, ABRE + 0.9, T - 0.04, 0.08, MARFIL, "Encimera", 0.022)
    n = 7
    for i in range(n):
        a = (i - (n - 1) / 2) * 7.7
        r = RADIO - 0.03
        g = group("Cuarterón", escena, (r * sin(deg(a)), CENTRO - r * cos(deg(a)), S + 0.47), (0, 0, deg(a)))
        box(g, Z, (0.42, 0.035, 0.6), NOGAL_3, 0.014)
        box(g, (0, -0.018, 0), (0.35, 0.035, 0.52), NOGAL_2, 0.016)
        box(g, (0, -0.036, 0), (0.22, 0.02, 0.36), MIEL, 0.01)
        ball(g, (0, -0.048, 0), 0.026, brass(), n=16)
    pasos = [deg(-ABRE + 2.5 + (2 * ABRE - 5) * i / 24) for i in range(25)]
    r = RADIO + 0.1
    line(escena, [(r * sin(a), CENTRO - r * cos(a), S + 0.17) for a in pasos], 0.022, brass())
    r = RADIO + 0.035
    for a in (pasos[1], pasos[8], pasos[16], pasos[23]):
        cyl(escena, (r * sin(a), CENTRO - r * cos(a), S + 0.17), 0.018, 0.13, brass(rims), 0.004, (pi / 2, 0, a), n=14)


def hacer_archivador(escena):
    """Mueble de cajoncitos con tirador y etiqueta, cornisa, legajos y reloj. Devuelve el cajón que reacciona."""
    g = group("Archivador", escena, (0.05, 1.86, S))
    box(g, (0, 0, 1.1), (2.86, 0.5, 2.2), NOGAL_3, 0.03)
    box(g, (0, -0.02, 2.23), (3.0, 0.6, 0.08), NOGAL_2, 0.025)
    box(g, (0, -0.255, 2.165), (2.86, 0.02, 0.03), brass(), 0.006)
    suelto = None
    for fila in range(1, 4):  # la de abajo la tapa el mostrador
        for col in range(6):
            c = group("Cajón", g, ((col - 2.5) * 0.465, CAJON[1], CAJON[2] - (3 - fila) * 0.385))
            box(c, Z, (0.43, 0.05, 0.35), MIEL, 0.018)
            box(c, (0, -0.026, 0.07), (0.2, 0.012, 0.09), CREMA, 0.005)
            ball(c, (0, -0.05, -0.07), 0.034, brass(), n=16)
            if (fila, col) == (3, 4):
                box(c, (0, 0.2, 0), (0.38, 0.36, 0.28), NOGAL_2, 0.01)
                suelto = c
    for i, (color, w, giro) in enumerate(((CUERO_2, 0.7, 3), (MARFIL, 0.64, -4), (NIEBLA, 0.58, 5))):
        b = group("Legajo", g, (-0.95, 0.0, 2.323 + i * 0.105), (0, 0, deg(giro)))
        box(b, Z, (w, 0.42, 0.105), color, 0.016)
        box(b, Z, (0.035, 0.43, 0.112), brass(), 0.004)
    r = group("Reloj", g, (0.98, -0.02, 2.27))
    box(r, (0, 0, 0.03), (0.44, 0.2, 0.06), NOGAL, 0.016)
    cyl(r, (0, 0, 0.25), 0.2, 0.14, brass(), 0.02, FRONT)
    cyl(r, (0, -0.072, 0.25), 0.165, 0.02, CREMA, 0.006, FRONT)
    box(r, (0, -0.088, 0.3), (0.018, 0.01, 0.11), ink, 0.003)
    box(r, (0.035, -0.088, 0.25), (0.085, 0.01, 0.018), ink, 0.003)
    return suelto


def hacer_timbre(escena):
    """Timbre de recepción. Devuelve el cuerpo que salta y el botón que se hunde."""
    cyl(escena, suma(TIMBRE, (0, 0, 0.008)), 0.19, 0.016, CUERO, 0.006)
    g = group("Timbre", escena, TIMBRE)
    torno(g, ((0, 0.016), (0.155, 0.016), (0.16, 0.03), (0.15, 0.058), (0, 0.058)), NOGAL_3)
    torno(g, ((0, 0.058), (0.145, 0.058), (0.15, 0.07), (0.135, 0.12), (0.1, 0.165), (0.045, 0.188),
              (0, 0.19)), brass())
    b = group("Botón", g, (0, 0, 0.19))
    cyl(b, (0, 0, 0.012), 0.016, 0.05, brass(rims), 0.003, n=14)
    ball(b, (0, 0, 0.045), (0.04, 0.04, 0.025), brass(rims), n=18)
    return g, b


def hacer_lampara(escena):
    """Lámpara de banquero con pantalla de vidrio violeta y su tubo de luz cálida. Devuelve la cadenita."""
    g = group("Lámpara", escena, (-1.06, 0.5, T))
    torno(g, ((0, 0), (0.12, 0), (0.125, 0.02), (0.1, 0.04), (0.04, 0.055), (0.024, 0.09), (0.034, 0.13), (0.02, 0.17),
              (0.018, 0.62), (0, 0.62)), brass())
    for x in (-0.12, 0.12):
        line(g, [(0, 0, 0.6), (x * 0.5, 0, 0.67), (x, 0, 0.72)], 0.012, brass(), soft=True)
    cyl(g, (0, -0.01, 0.74), 0.105, 0.42, lit("#7a55e0", 0.35), 0.03, (0, pi / 2, 0))
    box(g, (0, -0.03, 0.64), (0.36, 0.13, 0.03), lit("#ffdf9e", 1.5), 0.008)
    for x in (-0.215, 0.215):
        cyl(g, (x, -0.01, 0.74), 0.11, 0.018, brass(), 0.006, (0, pi / 2, 0))
    c = group("Cadenita", g, (0.13, -0.09, 0.64))
    cyl(c, (0, 0, -0.07), 0.005, 0.14, brass(), 0.001, n=8)
    ball(c, (0, 0, -0.15), 0.018, brass(), n=12)
    return c


def hacer_cartera(escena):
    """Cartera de cuero violeta, de pie. La tapa de delante gira en su canto de abajo. Devuelve (cartera, tapa)."""
    g = group("Cartera", escena, CARTERA)
    box(g, (0, 0.06, 0.45), (1.18, 0.07, 0.86), CUERO, 0.03)
    box(g, (0, 0.022, 0.46), (1.08, 0.012, 0.78), FORRO, 0.005)
    box(g, (0, -0.01, 0.025), (1.18, 0.2, 0.05), CUERO, 0.018)
    asa = [(0.22 * cos(pi * i / 12), 0.05, 0.87 + 0.15 * sin(pi * i / 12)) for i in range(13)]
    line(g, asa, 0.028, CUERO_2, "Asa")
    for x in (-0.22, 0.22):
        box(g, (x, 0.05, 0.885), (0.09, 0.08, 0.05), brass(), 0.012)
    t = group("Tapa", g, (0, -0.09, 0.05))
    box(t, (0, 0, 0.41), (1.18, 0.06, 0.8), CUERO_2, 0.028)
    box(t, (0, 0.032, 0.41), (1.08, 0.012, 0.72), FORRO, 0.005)
    box(t, (0, -0.034, 0.3), (0.98, 0.02, 0.46), CUERO, 0.009)  # bolsillo
    for x in (-0.33, 0.33):  # correas con hebilla
        box(t, (x, -0.045, 0.42), (0.09, 0.02, 0.76), NOGAL_2, 0.008)
        box(t, (x, -0.058, 0.5), (0.13, 0.016, 0.1), brass(), 0.007)
        box(t, (x, -0.066, 0.5), (0.075, 0.012, 0.05), NOGAL_3, 0.004)
    box(t, (0, -0.045, 0.72), (0.2, 0.03, 0.13), brass(), 0.014)
    cyl(t, (0, -0.064, 0.72), 0.026, 0.012, ink, 0.003, FRONT, n=20)
    for x in (-0.555, 0.555):
        for z in (0.05, 0.77):
            box(t, (x, -0.004, z), (0.085, 0.07, 0.085), brass(), 0.016)
    return g, t


def renglon(par, i, pos=None):
    x, z, largo = RENGLONES[i]
    return box(par, (x, -0.017, z) if pos is None else pos, (largo, 0.012, 0.062), CELESTE, 0.005)


def bloque(par, pos=None):
    """El bloque menta, con su visto: lo que faltaba por rellenar, ya resuelto."""
    g = group("Bloque menta", par, (BLOQUE[0], -0.018, BLOQUE[1]) if pos is None else pos)
    box(g, Z, (0.26, 0.016, 0.26), mint, 0.007)
    box(g, (-0.062, -0.011, -0.03), (0.1, 0.01, 0.036), ice, 0.004, (0, deg(45), 0))
    box(g, (0.03, -0.011, 0.002), (0.18, 0.01, 0.036), ice, 0.004, (0, deg(-50), 0))
    return g


def papel(escena, nombre):
    """Papel enorme. Devuelve el soporte (sitio e inclinación), la hoja (se tumba en su plano) y su vista."""
    raiz = group(nombre, escena)
    hoja = group("Hoja", raiz)
    todo = group("A la vista", hoja)
    box(todo, Z, (PAPEL[0], 0.022, PAPEL[1]), MARFIL, 0.01)
    box(todo, (0, -0.0115, 0), (PAPEL[0] - 0.06, 0.004, PAPEL[1] - 0.06), CREMA, 0.0015)
    box(todo, (0, -0.013, 0.435), (PAPEL[0] - 0.06, 0.008, 0.045), MIEL, 0.003)  # cabecera
    return raiz, hoja, todo


def medalla(par):
    """Medalla de lacre dorada con cinta: el sello de autoritativa. Las puntas de la cinta asoman bajo el papel."""
    g = group("Medalla", par, (SELLO[0], -0.03, SELLO[1]), scale=1.18)
    for s in (-1, 1):
        c = group("Cinta", g, (s * 0.02, 0.004, -0.08), (0, deg(-s * 17), 0))
        box(c, (0, 0, -0.13), (0.095, 0.014, 0.28), ORO_3, 0.004)
        box(c, (0, -0.008, -0.13), (0.03, 0.006, 0.28), ORO_2, 0.002)
    oro, claro = material(ORO, 0.4, 0.28), material(ORO_2, 0.4, 0.25)
    for i in range(10):  # el borde irregular del lacre
        a = 2 * pi * i / 10
        ball(g, (0.145 * cos(a), -0.012, 0.145 * sin(a)), (0.036, 0.018, 0.036), oro, n=14)
    cyl(g, (0, -0.014, 0), SELLO_R, 0.034, oro, 0.012, FRONT)
    ring(g, (0, -0.033, 0), 0.118, 0.011, claro, rot=FRONT)
    for i in range(3):  # estrella de seis puntas
        box(g, (0, -0.034, 0), (0.17, 0.014, 0.036), claro, 0.005, (0, deg(60 * i), 0))
    ball(g, (0, -0.036, 0), (0.035, 0.016, 0.035), oro, n=16)
    return g


def aro_vacio(par):
    """El sitio de la medalla, sin medalla: ocho trazos sueltos. Devuelve los trazos."""
    trazos = []
    for i in range(8):
        a = pi / 2 - 2 * pi * i / 8
        g = group("Trazo", par, (SELLO[0] + 0.165 * cos(a), -0.017, SELLO[1] + 0.165 * sin(a)), (0, pi / 2 - a, 0))
        box(g, Z, (0.086, 0.012, 0.045), PIZARRA, 0.004)
        trazos.append(g)
    return trazos


def hacer_atril(escena, mira):
    """Atril doble de nogal con uñas de latón: dos sitios iguales. El de la derecha guarda el original."""
    g = group("Atril", escena, ATRIL)
    box(g, (0, 0.06, 0.03), (1.76, 0.24, 0.06), NOGAL_3, 0.02)
    for centro in (COPIA, ORIGINAL):
        s = group("Sitio", g, (centro[0] - ATRIL[0], 0, centro[2] - T), (deg(INCLINA), 0, mira))
        box(s, (0, 0.045, -0.06), (0.5, 0.04, 0.88), NOGAL_2, 0.016)
        box(s, (0, 0.03, 0.3), (0.62, 0.02, 0.05), brass(), 0.006)
        for x in (-0.335, 0.335):  # dejan libres las puntas de la cinta
            box(s, (x, -0.005, -0.518), (0.065, 0.09, 0.03), brass(), 0.008)
            box(s, (x, -0.045, -0.5), (0.065, 0.016, 0.065), brass(), 0.006)
            box(s, (x, 0.05, -0.51), (0.06, 0.03, 0.14), NOGAL_3, 0.008)
    return g


def figura(escena, nombre, chaqueta, pelo, piel):
    """Persona articulada: cadera, cuello, hombros y codos."""
    raiz = group(nombre, escena)
    cuerpo = group("Cuerpo", raiz, scale=E)
    piernas, brazos = [], []
    for s in (-1, 1):
        p = group("Pierna", cuerpo, (s * 0.1, 0, CADERA))
        cyl(p, (0, 0, -0.22), 0.082, 0.46, CARA, 0.035, top=0.092)
        box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
        piernas.append(p)
    tronco = group("Tronco", cuerpo, (0, 0, CADERA))
    cyl(tronco, (0, 0, 0.2), 0.225, 0.48, chaqueta, 0.08, top=0.18)
    cyl(tronco, (0, 0, 0.02), 0.225, 0.05, NOGAL_3, 0.015)
    for i in range(3):
        ball(tronco, (0, -0.212 + i * 0.012, 0.1 + i * 0.1), 0.018, brass(), n=12)
    for s in (-1, 1):  # solapas
        box(tronco, (s * 0.055, -0.172, 0.385), (0.09, 0.03, 0.09), ice, 0.012, (deg(-14), deg(s * 24), 0))
    for s in (-1, 1):
        h = group("Hombro", tronco, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2]))
        ball(h, Z, 0.078, chaqueta, n=20)
        cyl(h, (0, 0, -BRAZO / 2), 0.062, BRAZO, chaqueta, 0.02, top=0.07, n=28)
        c = group("Codo", h, (0, 0, -BRAZO))
        ball(c, Z, 0.063, chaqueta, n=18)
        cyl(c, (0, 0, -BRAZO * 0.42), 0.05, BRAZO * 0.74, chaqueta, 0.014, top=0.06, n=28)
        cyl(c, (0, 0, -BRAZO * 0.76), 0.056, 0.03, ice, 0.01, n=24)
        ball(c, (0, 0, -BRAZO), (0.06, 0.06, 0.068), piel, n=20)
        ball(c, (-s * 0.045, -0.03, -BRAZO), (0.022, 0.022, 0.045), piel, n=14)
        brazos.append((h, c))
    cyl(tronco, (0, 0, 0.46), 0.075, 0.12, piel, n=28)
    cabeza = group("Cabeza", tronco, (0, 0, 0.5))
    ball(cabeza, (0, 0, 0.15), (0.2, 0.19, 0.21), piel, n=36)
    ball(cabeza, (0, 0.055, 0.215), (0.212, 0.175, 0.195), pelo, n=36)
    ball(cabeza, (0, -0.19, 0.115), (0.026, 0.03, 0.03), piel, n=16)
    for s in (-1, 1):
        ball(cabeza, (s * 0.075, -0.178, 0.16), (0.021, 0.013, 0.029), ink, n=16)
        ball(cabeza, (s * 0.2, 0, 0.13), (0.026, 0.035, 0.045), piel, n=14)
    line(cabeza, [(-0.045, -0.178, 0.055), (0, -0.188, 0.043), (0.045, -0.178, 0.055)], 0.007, "#7c3b30", soft=True)
    return dict(raiz=raiz, cuerpo=cuerpo, tronco=tronco, cabeza=cabeza, piernas=piernas, brazos=brazos)


def hacer_personas(escena):
    """La gestora (moño y gafas redondas) y la vecina (melena y pasador)."""
    gestora = figura(escena, "Gestora", violet, "#332435", "#be7556")
    c = gestora["cabeza"]
    ball(c, (0, 0.09, 0.42), (0.105, 0.1, 0.095), "#332435", n=28)
    ring(c, (0, 0.075, 0.355), 0.072, 0.014, brass(), rot=(deg(-14), 0, 0))
    for s in (-1, 1):
        ring(c, (s * 0.078, -0.202, 0.16), 0.06, 0.0095, brass(ORO), rot=FRONT)
        line(c, [(s * 0.138, -0.198, 0.165), (s * 0.2, -0.03, 0.16)], 0.007, brass(ORO))
    line(c, [(-0.02, -0.204, 0.17), (0.02, -0.204, 0.17)], 0.008, brass(ORO))
    vecina = figura(escena, "Vecina", amber, "#7a4a2a", "#e0a67c")
    c = vecina["cabeza"]
    ball(c, (0, 0.105, 0.05), (0.205, 0.13, 0.26), "#7a4a2a", n=32)
    for s in (-1, 1):
        ball(c, (s * 0.165, 0.03, 0.07), (0.06, 0.1, 0.19), "#7a4a2a", n=24)
    ball(c, (-0.12, -0.1, 0.32), (0.05, 0.03, 0.03), CELESTE, n=16)
    return gestora, vecina


def hacer_contexto(escena):
    """Tarima, alfombra, planta, expedientes y taza. Devuelve la mata, que se mueve."""
    box(escena, (GESTORA[0] + 0.15, GESTORA[1] + 0.12, S + 0.15), (1.7, 0.72, 0.3), NOGAL_3, 0.03)
    cyl(escena, (-1.85, -0.5, S + 0.012), 0.86, 0.024, CUERO, 0.01, n=80, name="Alfombra")
    ring(escena, (-1.85, -0.5, S + 0.026), 0.76, 0.012, brass())
    p = group("Planta", escena, (2.25, 0.82, S))
    torno(p, ((0, 0), (0.19, 0), (0.21, 0.03), (0.28, 0.36), (0.31, 0.37), (0.31, 0.44), (0.26, 0.44), (0.25, 0.39),
              (0, 0.39)), ice)
    ring(p, (0, 0, 0.2), 0.25, 0.013, brass())
    cyl(p, (0, 0, 0.395), 0.25, 0.02, "#3a2418", 0.004, n=32)
    mata = group("Mata", p, (0, 0, 0.4))
    for i, (giro, abre, alto) in enumerate(((20, 10, 0.95), (80, 34, 0.72), (140, 28, 0.84), (200, 40, 0.68),
                                            (255, 26, 0.86), (310, 38, 0.74), (345, 52, 0.5), (225, 55, 0.5))):
        r = group("Rama", mata, Z, (0, deg(abre), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.25), HOJA if i % 2 else HOJA_2)
    for i, (color, giro) in enumerate(((CUERO_2, 8), (MARFIL, -6), (NIEBLA, 4), (MIEL, -9))):
        e = group("Expediente", escena, (-2.2, 0.95, S + 0.078 + i * 0.155), (0, 0, deg(giro)))
        box(e, Z, (0.62, 0.46, 0.155), color, 0.02)
        box(e, Z, (0.63, 0.04, 0.16), brass(), 0.004)
        box(e, (0.14, -0.232, 0), (0.16, 0.01, 0.07), CREMA, 0.004)
    t = group("Taza", escena, (1.6, 0.55, T))
    torno(t, ((0, 0), (0.075, 0), (0.085, 0.02), (0.095, 0.17), (0.082, 0.17), (0.078, 0.13), (0, 0.13)), ice)
    ring(t, (0.115, 0, 0.09), 0.045, 0.012, ice, rot=FRONT)
    cyl(t, (0, 0, 0.135), 0.078, 0.01, "#5a2f1a", 0.002, n=28)
    return mata


# Animación -------------------------------------------------------------------------------------------


def build(parent, cfg):
    mira = deg(cfg.get("angle", CAMERA[2]) - CAMERA[2])  # los papeles se vuelven hacia la cámara
    base(parent, 3.1, accent=violet)
    escena = group("Escena", parent, Z, (0, 0, deg(CAMERA[2])))
    hacer_mostrador(escena)
    cajon = hacer_archivador(escena)
    timbre, boton = hacer_timbre(escena)
    cadenita = hacer_lampara(escena)
    cartera, tapa = hacer_cartera(escena)
    atril = hacer_atril(escena, mira)
    mata = hacer_contexto(escena)
    gestora, vecina = hacer_personas(escena)

    # El papel del trámite (con el sitio del bloque por rellenar), la hoja limpia y el original.
    tramite = papel(escena, "Papel del trámite")
    for i in range(3):
        renglon(tramite[2], i)
    box(tramite[2], (BLOQUE[0], -0.0145, BLOQUE[1]), (0.26, 0.006, 0.26), NIEBLA, 0.0025)
    box(tramite[2], (BLOQUE[0], -0.016, BLOQUE[1]), (0.21, 0.006, 0.21), CREMA, 0.0025)
    hecho = group("Hecho", tramite[2])
    bloque(hecho)
    hoja = papel(escena, "Hoja nueva")
    original = papel(escena, "Original")
    for i in range(3):
        renglon(original[2], i)
    bloque(original[2])
    sello = medalla(original[2])
    trazos = aro_vacio(hoja[2])

    P = Pistas()
    corte_e, corte_c = ACCIONES["entrega"][0], ACCIONES["copia"][0]

    def coloca(p, f, centro, inclina=INCLINA, tumba=0):
        P.pon(p[0], "location", f, centro)
        P.pon(p[0], "rotation_euler", f, (deg(inclina), 0, mira if inclina else 0))
        P.pon(p[1], "rotation_euler", f, (0, deg(tumba), 0))

    def planta(quien, f, sitio, giro, tronco=Z, cabeza=Z):
        P.pon(quien["raiz"], "location", f, sitio)
        P.pon(quien["cuerpo"], "rotation_euler", f, (0, 0, deg(giro)))
        P.pon(quien["tronco"], "rotation_euler", f, tuple(deg(a) for a in tronco))
        P.pon(quien["cabeza"], "rotation_euler", f, tuple(deg(a) for a in cabeza))
        for p in quien["piernas"]:
            P.pon(p, "rotation_euler", f, Z)

    def gira(quien, parte, a, b, valor, previo=0.0, pasa=0.05):
        """Tronco: + hacia delante. Cabeza: + abajo; en z, + hacia su izquierda (la derecha de la pantalla)."""
        P.gesto(quien[parte], "rotation_euler", a, b, tuple(deg(v) for v in valor), previo, pasa)

    def paso(quien, a, b, sitio, giro, zancada=20):
        """Un paso: se traslada, gira y abre las piernas a mitad de camino."""
        P.gesto(quien["raiz"], "location", a, b, sitio, previo=0, pasa=0)
        gira(quien, "cuerpo", a, b, (0, 0, giro), pasa=0)
        for f in range(a, b + 1):
            k = sin(pi * (f - a) / (b - a)) if f < b else 0
            for s, p in zip((-1, 1), quien["piernas"]):
                P.pon(p, "rotation_euler", f, (deg(s * zancada * k), 0, 0))
            x, y, z = P.valor(quien["raiz"], "location", f)
            P.pon(quien["raiz"], "location", f, (x, y, z + 0.05 * k))

    # Lo que una mano puede seguir: cada función da el sitio en la pose f, en la escena.
    def agarre(p, punto):
        def sitio(f):
            m = matriz(*P.valor(p[0], "rotation_euler", f))
            return suma(P.valor(p[0], "location", f), por(m, por(matriz(*P.valor(p[1], "rotation_euler", f)), punto)))
        return sitio

    def fijo(*punto):
        return lambda f: punto

    def suelto(quien, lado, punto):
        """Junto al cuerpo: `punto` se mide desde el hombro, con la persona de pie."""
        def sitio(f):
            giro = P.valor(quien["cuerpo"], "rotation_euler", f)[2]
            h = hombro(P.valor(quien["raiz"], "location", f), giro, P.valor(quien["tronco"], "rotation_euler", f), lado)
            return suma(h, por(matriz(0, 0, giro), (lado * punto[0], punto[1], punto[2])))
        return sitio

    def canto_tapa(f):
        """El canto de arriba de la tapa de la cartera, por la izquierda."""
        bisagra = suma(P.valor(cartera, "location", f), (-0.4, -0.09, 0.05))
        return suma(bisagra, por(matriz(*P.valor(tapa, "rotation_euler", f)), (0, 0, 0.86)))

    for ob in (timbre, cartera, sello, mata, cadenita, atril):
        P.pon(ob, "rotation_euler", 1, Z)
    P.pon(timbre, "location", 1, TIMBRE)
    P.pon(boton, "location", 1, (0, 0, 0.19))
    P.pon(cajon, "location", 1, CAJON)
    P.pon(cartera, "location", 1, CARTERA)
    for f, si in ((1, True), (corte_c, False)):
        P.ver(tramite[2], f, si)
        for ob in (hoja[2], original[2], atril):
            P.ver(ob, f, not si)
    P.ver(hecho, 1, False)
    P.ver(hecho, corte_e, True)
    coloca(original, 1, ORIGINAL)
    coloca(hoja, 1, COPIA)

    # ---- encarga [1, 46] ----
    planta(gestora, 1, GESTORA, 0, (6, 0, 0), (24, 0, 14))  # a lo suyo
    planta(vecina, 1, VECINA, PERFIL)
    P.pon(tapa, "rotation_euler", 1, (deg(ABIERTA), 0, 0))
    coloca(tramite, 1, BAJO)
    x_cerca = BAJO[0] + CERCA[0] - VECINA[0]
    paso(vecina, 1, 8, CERCA, 100)
    gira(vecina, "tronco", 2, 8, (17, 0, 0), previo=0.25)
    P.gesto(tramite[0], "location", 1, 8, (x_cerca, BAJO[1], BAJO[2] - 0.02), previo=0, pasa=0)
    P.pon(boton, "location", 8, (0, 0, 0.165))
    P.pon(boton, "location", 9, (0, 0, 0.19))
    P.lanza(timbre, 8, 12, TIMBRE, 0.13)
    P.sacude(timbre, 8, 14, (0, 13, 0))
    P.sacude(cadenita, 8, 16, (16, 0, 0))
    gira(gestora, "cabeza", 8, 12, (-4, 0, -34), previo=0.1, pasa=0.12)
    gira(gestora, "tronco", 8, 12, Z, pasa=0.2)
    # Alza el papel, lo pasa por encima del mostrador y la gestora lo coge.
    P.gesto(tramite[0], "location", 11, 15, (x_cerca, -0.68, 2.08), previo=0.05, pasa=0)
    gira(vecina, "tronco", 11, 15, (-3, 0, 0), pasa=0)
    P.gesto(tramite[0], "location", 15, 20, ENCUENTRO, previo=0, pasa=0.05)
    gira(vecina, "tronco", 15, 20, (15, 0, 0))
    gira(gestora, "tronco", 14, 19, (25, 0, -8), previo=0.1)
    # Se lo acerca, lo mira y asiente.
    P.lanza(tramite[0], 21, 26, MIRA, 0.06)
    P.gesto(gestora["raiz"], "location", 21, 26, suma(GESTORA, (0.12, 0, 0)), previo=0, pasa=0)
    gira(gestora, "tronco", 21, 26, (18, 0, 8), pasa=0.1)
    gira(gestora, "cabeza", 21, 25, (4, 0, 40), pasa=0)
    gira(gestora, "cabeza", 25, 27, (26, 0, 40), pasa=0)
    gira(gestora, "cabeza", 27, 29, (2, 0, 40), pasa=0)
    gira(vecina, "tronco", 21, 26, Z, pasa=0.1)
    P.sacude(tramite[1], 25, 30, (0, 3, 0))
    # Lo tumba, lo guarda y la cartera se cierra de golpe.
    P.lanza(tramite[0], 30, 36, GUARDADO, 0.16)
    P.gesto(tramite[0], "rotation_euler", 30, 36, Z, previo=0, pasa=0)
    P.gesto(tramite[1], "rotation_euler", 30, 35, (0, deg(90), 0), previo=0.05, pasa=0)
    P.gesto(tapa, "rotation_euler", 35, 40, Z, previo=0.05, pasa=0)
    P.sacude(cartera, 39, 43, (0, 3.5, 0))
    P.sacude(mata, 38, 43, (2, 5, 0))
    P.gesto(cajon, "location", 37, 40, suma(CAJON, (0, -0.16, 0)), previo=0, pasa=0)
    P.gesto(cajon, "location", 40, 43, CAJON, previo=0, pasa=0)
    gira(gestora, "tronco", 34, 40, (16, 0, 14))
    gira(gestora, "cabeza", 38, 43, (0, 0, -34))
    paso(vecina, 36, 43, VECINA, PERFIL, -18)

    # ---- entrega [47, 92] (corte: el papel, ya hecho, dentro de la cartera cerrada) ----
    planta(gestora, corte_e, suma(GESTORA, (0.12, 0, 0)), 0, (8, 0, 8), (6, 0, 34))
    planta(vecina, corte_e, VECINA, PERFIL)
    coloca(tramite, corte_e, GUARDADO, 0, 90)
    P.pon(tapa, "rotation_euler", corte_e, Z)
    gira(gestora, "tronco", 47, 51, (16, 0, 14), previo=0.1)
    P.gesto(tapa, "rotation_euler", 50, 56, (deg(ABIERTA), 0, 0), previo=0, pasa=0.07)
    P.sacude(cartera, 50, 56, (0, 2.5, 0))
    P.sacude(mata, 51, 57, (2, 4, 0))
    gira(vecina, "cabeza", 51, 56, (-6, 0, 4), previo=0.1, pasa=0.1)
    # Lo saca y lo pone derecho.
    P.gesto(tramite[0], "location", 59, 66, MIRA, previo=0.03, pasa=0.05)
    P.gesto(tramite[0], "rotation_euler", 60, 66, (deg(INCLINA), 0, mira), previo=0, pasa=0)
    P.gesto(tramite[1], "rotation_euler", 60, 67, Z, previo=0, pasa=0.07)
    gira(gestora, "tronco", 59, 66, (18, 0, 8), previo=0.1, pasa=0.1)
    gira(gestora, "cabeza", 60, 68, (4, 0, 40), pasa=0.1)
    # Se lo da en arco.
    P.lanza(tramite[0], 71, 77, ENCUENTRO, 0.2)
    P.gesto(gestora["raiz"], "location", 70, 76, GESTORA, previo=0, pasa=0)
    gira(gestora, "tronco", 70, 77, (25, 0, -8), previo=0.08, pasa=0.03)
    gira(gestora, "cabeza", 70, 76, (0, 0, -20))
    paso(vecina, 70, 76, CERCA, 100)
    gira(vecina, "tronco", 70, 77, (15, 0, 0), previo=0.1, pasa=0.03)
    # La vecina vuelve a su sitio y lo levanta.
    P.gesto(tramite[0], "location", 80, 88, ALTO, previo=0.03, pasa=0.06)
    P.sacude(tramite[1], 80, 88, (0, 4, 0))
    paso(vecina, 80, 87, VECINA, PERFIL, -18)
    gira(vecina, "tronco", 80, 88, (-4, 0, 0), pasa=0.2)
    gira(vecina, "cabeza", 80, 87, (-8, 0, -6), pasa=0.1)
    gira(gestora, "tronco", 80, 87, (4, 0, -6), pasa=0.1)
    gira(gestora, "cabeza", 81, 84, (16, 0, -26), pasa=0)
    gira(gestora, "cabeza", 84, 88, (0, 0, -30), pasa=0.1)
    P.sacude(cadenita, 79, 88, (12, 0, 0))

    # ---- copia [93, 146] (corte: el original en el atril; la gestora trae una hoja limpia) ----
    planta(gestora, corte_c, GESTORA, 0, (4, 0, 4), (-6, 0, 26))
    planta(vecina, corte_c, VECINA, PERFIL)
    P.pon(tapa, "rotation_euler", corte_c, Z)
    P.pon(cartera, "location", corte_c, APARTADA)
    coloca(hoja, corte_c, suma(COPIA, (0, -0.02, 0.5)))
    P.gesto(hoja[0], "location", 93, 101, COPIA, previo=0.12, pasa=0)
    P.sacude(atril, 100, 104, (1.6, 0, 0))
    P.sacude(mata, 100, 106, (2, 4, 0))
    gira(gestora, "tronco", 94, 101, (12, 0, 6), previo=0.2, pasa=0.1)
    gira(gestora, "cabeza", 94, 101, (12, 0, 46), previo=0.1)
    # Un gemelo de cada marca salta del original a la hoja; al llegar aparece la marca de la hoja y se asienta.
    marcas = [(x, z) for x, z, _ in RENGLONES] + [BLOQUE]
    for i, (sale, (x, z)) in enumerate(zip(cadena(4, 104, 3), marcas)):
        llega = sale + 6
        vuelo = group("Vuelo", escena, rot=(deg(INCLINA), 0, mira))
        visto = group("A la vista", vuelo)
        fija = group("Copiado", hoja[2], (x, -0.018, z))
        for par in (visto, fija):
            if i == 3:
                bloque(par, Z)
            else:
                renglon(par, i, Z)
        P.pon(vuelo, "location", 1, en_papel(ORIGINAL, (x, -0.03, z), mira=mira))
        P.lanza(vuelo, sale, llega, en_papel(COPIA, (x, -0.03, z), mira=mira), 0.3, 0.3)
        P.ver(visto, 1, False)
        P.ver(visto, sale, True)
        P.ver(visto, llega, False)
        P.ver(fija, 1, False)
        P.pon(fija, "scale", llega, (1.14, 1, 1.3))
        P.gesto(fija, "scale", llega, llega + 3, (1, 1, 1), previo=0, pasa=0)
    gira(gestora, "cabeza", 103, 107, (4, 0, 62))
    gira(gestora, "cabeza", 109, 116, (12, 0, 42))
    gira(vecina, "cabeza", 106, 113, (-8, 0, 6), previo=0.1, pasa=0.1)
    # La medalla no viaja: se mece en su sitio, y en la hoja solo sale el aro de trazos.
    P.sacude(sello, 119, 127, (0, 16, 0))
    for g, sale in zip(trazos, cadena(8, 119, 1)):
        P.ver(g, 1, False)
        P.pon(g, "scale", sale, (1.5, 1, 1.5))
        P.pon(g, "scale", sale + 1, (1, 1, 1))
    gira(gestora, "cabeza", 119, 123, (2, 0, 62))
    gira(gestora, "cabeza", 123, 127, (10, 0, 42))
    # Le da la hoja; el original se queda.
    P.gesto(hoja[0], "location", 128, 131, suma(COPIA, (-0.1, -0.12, 0.2)), previo=0, pasa=0)
    P.lanza(hoja[0], 131, 136, ENCUENTRO, 0.14)
    P.sacude(atril, 129, 134, (1.2, 0, 0))
    gira(gestora, "tronco", 128, 136, (25, 0, -8), previo=0.05, pasa=0.03)
    gira(gestora, "cabeza", 128, 135, (0, 0, -20))
    paso(vecina, 128, 135, CERCA, 100)
    gira(vecina, "tronco", 128, 136, (15, 0, 0), previo=0.05, pasa=0.03)
    P.gesto(hoja[0], "location", 136, 142, ALTO, previo=0, pasa=0.05)
    paso(vecina, 136, 142, VECINA, PERFIL, -18)
    gira(vecina, "tronco", 136, 142, (-4, 0, 0), pasa=0.15)
    gira(vecina, "cabeza", 136, 142, (-8, 0, -6), pasa=0.1)
    gira(gestora, "tronco", 137, 142, (4, 0, -6), pasa=0.1)
    gira(gestora, "cabeza", 137, 142, (0, 0, -30), pasa=0.1)

    # ---- manos: qué sigue cada una y desde qué pose. Entre dos puntos distintos, la mano viaja ----
    apoya_i, apoya_d = fijo(-0.72, 0.3, T + 0.085), fijo(0.06, 0.3, T + 0.085)
    lejos_v, cerca_v = suelto(vecina, 1, (0.03, -0.2, -0.6)), suelto(vecina, -1, (0.03, -0.2, -0.6))
    pide = suelto(vecina, 1, (0, -0.42, -0.2))
    canto_v, canto_g, pie_g = (agarre(tramite, a) for a in (AGARRE_V, AGARRE_G, AGARRE_B))
    hoja_v, hoja_g = agarre(hoja, AGARRE_V), agarre(hoja, AGARRE_G)

    def pulsa(alto):
        return fijo(TIMBRE[0], TIMBRE[1], T + 0.33 + alto)

    manos = (
        (vecina, 1, ((1, lejos_v), (5, pulsa(0.3)), (8, pulsa(-0.02)), (9, pulsa(0.02)), (13, pulsa(0.25)),
                     (18, lejos_v), (70, lejos_v), (76, pide), (80, pide), (87, lejos_v), (104, lejos_v), (110, pide),
                     (114, pide), (119, lejos_v), (146, lejos_v))),
        (vecina, -1, ((1, canto_v), (21, canto_v), (26, cerca_v), (70, cerca_v), (77, canto_v), (92, canto_v),
                      (93, cerca_v), (128, cerca_v), (136, hoja_v), (146, hoja_v))),
        (gestora, -1, ((1, apoya_i), (14, apoya_i), (20, canto_g), (26, canto_g), (31, apoya_i), (66, apoya_i),
                       (70, canto_g), (78, canto_g), (84, apoya_i), (92, apoya_i), (93, hoja_g), (136, hoja_g),
                       (142, apoya_i), (146, apoya_i))),
        (gestora, 1, ((1, apoya_d), (21, apoya_d), (25, pie_g), (36, pie_g), (40, canto_tapa), (50, canto_tapa),
                      (55, apoya_d), (57, apoya_d), (59, pie_g), (71, pie_g), (76, apoya_d), (146, apoya_d))),
    )
    for quien, lado, filas in manos:
        h, c = quien["brazos"][(lado + 1) // 2]
        for (a, uno), (b, otro) in zip(filas, filas[1:]):
            for f in range(a, b + 1):
                t = suave((f - a) / (b - a))
                meta = suma(tuple(p * (1 - t) for p in uno(f)), otro(f), t)
                sitio = [P.valor(quien[k], campo, f) for k, campo in (
                    ("raiz", "location"), ("cuerpo", "rotation_euler"), ("tronco", "rotation_euler"))]
                giros, codo = alcanza(sitio[0], sitio[1][2], sitio[2], lado, meta)
                P.pon(h, "rotation_euler", f, giros)
                P.pon(c, "rotation_euler", f, codo)

    P.aplica()
    return dict(ACCIONES)
