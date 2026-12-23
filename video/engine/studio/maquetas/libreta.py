"""La libreta: una gigante, abierta, donde se apunta lo que ya se ha preguntado, con un reloj de arena al lado.

Tapas de cuero burdeos, anillas de latón, cuadrícula y cinta, sobre una cuña de nogal que la inclina hacia delante. En
la página izquierda hay tres fichas blancas; en la derecha, solo cuadrícula. Un lápiz celeste escribe solo. Los apuntes
son abstractos (una barra celeste y puntos ámbar): no hay letras ni cifras.

- `apunta`: el lápiz se levanta de la mesa, rellena las tres fichas de una pasada cada una y vuelve a posarse.
- `caduca`: el reloj de arena da la vuelta, la arena baja en cuatro pasos y, al acabar, el primer apunte se despega, se
  dobla y vuela hasta la mesa. En la página queda su hueco.
- `negativa`: (corte, página derecha) el lápiz dibuja una placa punteada y vacía y otra entera con un cajoncito vacío.
  Junto a cada una cae un reloj pequeño, igual en las dos, y los dos dan la vuelta a la vez.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  apunta      1 el lápiz se levanta y va a la primera ficha                                      reposo 10-11
             11 escribe el primer apunte                                                         reposo 18-20
             20 escribe el segundo (22-26) y el tercero (28-32)                                  reposo 32-34
             34 vuelve a la mesa (toca en 40) y la cinta se mueve                                reposo 43-46
  caduca     47 el reloj da la vuelta (toca en 57); saltan las gafas y la cucharilla             reposo 61
             61 la arena baja en cuatro pasos (62, 66, 70 y 74)                                  reposo 77-79
             79 el primer apunte se despega y se dobla, en el aire sobre su hueco                reposo 87-88
             88 sale volando y se posa en la mesa (toca en 95); se mueve la cinta                reposo 99-100
  negativa  101 el lápiz dibuja la placa punteada                                                reposo 113-115
            115 dibuja la placa entera y se abre su cajoncito vacío; el lápiz se posa            reposo 128-130
            130 caen a la vez los dos relojes pequeños (golpean en 134)                          reposo 137
            137 los dos dan la vuelta a la vez (tocan en 143) y empieza a bajar la arena         reposo 147-150

El cristal es barato: media ampolla opaca muy clara por detrás de la arena, abierta por delante, con el perfil y los
brillos dibujados. Como el reloj gira en el plano de la pantalla, la parte abierta mira siempre a la cámara.

El reloj grande y los pequeños salen de la misma función, `reloj`, y todos los movimientos se guardan pose a pose con
`Pistas`, que además pone clave en los límites de cada acción.
"""

from math import cos, pi, sin, radians as deg

import bmesh

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, key, line, link, material, rims, ring, shade, violet

CAMERA = (6.6, 1.1, 14, 40)
ACCIONES = dict(apunta=[1, 46], caduca=[47, 100], negativa=[101, 150])
# El lápiz en lo alto (ida y vuelta), el reloj tumbado en el aire, el apunte en lo alto y los relojes al caer y girar.
EXTREMOS = [7, 14, 37, 52, 53, 91, 92, 104, 124, 130, 140, 141]
# Escritos los apuntes; el hueco, ya libre; dibujada cada placa; los relojes pequeños, girados.
LATE_ANCHORS = {"apunte1": 18, "apunta": 32, "caduca": 89, "neg1": 113, "neg2": 128, "negativa": 143}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "foco": (-0.55, -0.4514, 1.0761),  # el centro de la libreta (siempre)
    "pagina": (-1.45, -0.0026, 1.0538),  # página izquierda, entre las dos primeras fichas (siempre)
    "apunte1": (-1.83, 0.3113, 1.1557),  # la barra del primer apunte (18-80)
    "apunta": (-1.15, -0.9251, 0.754),  # los puntos del tercer apunte (desde 32)
    "caduca": (-1.15, 0.3113, 1.1557),  # el hueco del primer apunte, a la derecha (desde 89)
    "reloj": (2.03, 0.17, 1.2),  # el cuello del reloj grande (1-48 y desde 57)
    "lapiz": (-0.15, -2.28, 0.438),  # el lápiz en la mesa (1-4, 40-101 y desde 126)
    "neg1": (0.15, 0.1306, 1.097),  # la placa punteada (desde 113)
    "neg2": (0.15, -1.1495, 0.7652),  # el cajoncito vacío, abierto (desde 128)
    "negativa": (0.98, -0.0216, 1.5626),  # el reloj pequeño de arriba (134-137 y desde 143)
}

# Libreta: esquina de delante del lomo (mundo) e inclinación. Dentro se mide en (u, v, w): derecha, arriba y grueso.
LX, LY, LZ, INCLINA = -0.55, -1.5, 0.42, 18.0
ANCHO, FONDO, HOJA = 3.6, 2.4, 0.14  # HOJA es la altura del papel sobre el revés de la tapa
S = 0.35  # la mesa
FIN = ACCIONES["negativa"][1]

CUERO, CUERO_2, PESPUNTE = "#6b1a2e", "#8c2a42", "#d9a56a"
MARFIL, MARFIL_2, RAYA = "#f4e9d0", "#dccba6", "#b9cdd3"
FICHA, SOMBRA, TRAZO = "#fdfaf2", "#c4aa78", "#7b6338"
PUNTO, ARENA = "#f39a1d", "#f0a02c"
VIDRIO, BRILLO = "#a9cfdc", "#f4fbfc"
NOGAL, NOGAL_2 = "#6a3d20", "#8a552f"
PIZARRA = "#2f5378"

# Apuntes de la izquierda: altura en la página, final de la barra y poses de la pasada del lápiz.
CENTRO = -0.9
APUNTES = ((1.95, 0.1, 11, 18), (1.3, -0.04, 22, 26), (0.65, 0.06, 28, 32))
BARRA = -0.6
PUNTOS = (0.3, 0.45, 0.6)
# Placas de la derecha: centro, ancho y fondo. Y los relojes pequeños: sitio y escala.
PLACA_U, PLACA_W, PLACA_H = 0.7, 0.84, 0.6
NEG1, NEG2 = 1.76, 0.86
MINI_U, MINI_V, MINI, PEANA = 1.53, (1.6, 0.64), 0.5, 0.09
# Reloj grande: sitio en la mesa, medio alto, radio de las tapas y alto de cada ampolla.
RELOJ, MEDIO, TAPA, AMPOLLA = (2.05, 0.25), 0.85, 0.42, 0.73
# Lápiz en reposo: la punta y el giro (tumbado sobre la mesa, con la goma a la derecha).
REPOSO, TUMBADO = (-0.9, -2.32, S + 0.088), (0, deg(90), deg(3))
ESCRIBE, ESCRIBE_2 = (0, deg(40), deg(-35)), (0, deg(38), deg(-62))
MESA = (-1.55, -2.1, S + 0.012)  # donde acaba el primer apunte


# Geometría pura --------------------------------------------------------------------------------------


def mundo(u, v, w=HOJA):
    """Del papel al mundo."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    return LX + u, LY + v * c - w * s, LZ + v * s + w * c


def papel(x, y, z):
    """Del mundo al papel: lo contrario de `mundo`."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    return x - LX, (y - LY) * c + (z - LZ) * s, -(y - LY) * s + (z - LZ) * c


def alcance(giro):
    """Lo que baja el reloj desde su centro cuando está girado `giro` radianes."""
    return MEDIO * abs(cos(giro)) + TAPA * abs(sin(giro))


def perimetro(t):
    """Punto (u, v) del contorno de la primera placa; `t` va de 0 a 1 desde la esquina de arriba a la izquierda."""
    a, b = PLACA_W, PLACA_H
    d = (t % 1) * 2 * (a + b)
    if d < a:
        x, y = d, b
    elif d < a + b:
        x, y = a, b - (d - a)
    elif d < 2 * a + b:
        x, y = a - (d - a - b), 0
    else:
        x, y = 0, d - 2 * a - b
    return PLACA_U - a / 2 + x, NEG1 - b / 2 + y


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y, z = mundo(MINI_U, MINI_V[0])
    sitios = dict(
        foco=mundo(0.0, 1.2, 0.3),
        pagina=mundo(-0.9, 1.62),
        apunte1=mundo(CENTRO - 0.38, APUNTES[0][0]),
        apunta=mundo(CENTRO + 0.3, APUNTES[2][0]),
        caduca=mundo(CENTRO + 0.3, APUNTES[0][0]),
        reloj=(RELOJ[0] - 0.02, RELOJ[1] - 0.08, S + MEDIO),
        lapiz=(REPOSO[0] + 0.75, REPOSO[1] + 0.04, REPOSO[2]),
        neg1=mundo(PLACA_U, NEG1),
        neg2=mundo(PLACA_U, NEG2 - PLACA_H / 2 - 0.12, HOJA + 0.08),
        negativa=(x, y, z + PEANA + MEDIO * MINI),
    )
    return {k: tuple(round(c, 4) for c in p) for k, p in sitios.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def entre(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


# Claves ----------------------------------------------------------------------------------------------


class Pistas:
    """Guarda valores por objeto, canal y pose, y al final los escribe con clave en los límites de cada acción."""

    def __init__(self):
        self.datos = {}

    def pon(self, ob, campo, valores):
        self.datos.setdefault((id(ob), campo), (ob, {}))[1].update(valores)
        return ob

    def visible(self, ob, *tramos):
        """Solo se ve en los intervalos [(primera, última)]. `ob` no lleva otra animación de escala."""
        ve = [any(a <= f <= b for a, b in tramos) for f in range(1, FIN + 1)]
        return self.pon(ob, "scale", {f: (1 if ve[f - 1] else HIDE,) * 3 for f in range(1, FIN + 1)
                                      if f in (1, FIN) or ve[f - 1] != ve[f - 2] or ve[f - 1] != ve[f]})

    def brota(self, ob, f):
        """Aparece en la pose `f`, un poco grande, y se queda."""
        return self.pon(ob, "scale", {1: (HIDE,) * 3, f - 1: (HIDE,) * 3, f: (1.35,) * 3, f + 1: (1, 1, 1)})

    def crece(self, ob, valores):
        """Trazo que crece a lo largo desde su origen: `valores` son {pose: parte}, de 0 a 1."""
        filas = {1: (HIDE,) * 3, min(valores) - 1: (HIDE,) * 3}
        filas.update({f: (k, 1, 1) if k > HIDE else (HIDE,) * 3 for f, k in valores.items()})
        return self.pon(ob, "scale", filas)

    def escribe(self):
        for (_, campo), (ob, filas) in self.datos.items():
            poses = sorted(filas)
            for a, b in ACCIONES.values():
                for f in (a, b):
                    antes = [p for p in poses if p <= f]
                    filas.setdefault(f, filas[antes[-1] if antes else poses[0]])
            for f in sorted(filas):
                key(ob, f, campo, filas[f])


def temblor(inicio, fin, grados, reposo=Z):
    """Temblor que se apaga alrededor de `reposo` (radianes)."""
    return {f: tuple(r + deg(g) for r, g in zip(reposo, v)) for f, v in valores_sacude(inicio, fin, grados)}


# Herramientas ----------------------------------------------------------------------------------------


def torno(par, perfil, color, pos=Z, nombre="Torneado", n=56, a0=0.0, a1=2 * pi):
    """Pieza torneada: `perfil` son puntos (radio, altura). Con `a0` y `a1`, solo una parte de la vuelta."""
    lados = n if a1 - a0 > 2 * pi - 0.001 else n + 1
    b = bmesh.new()
    aros = []
    for r, z in perfil:
        if r < 1e-5:
            aros.append([b.verts.new((0, 0, z))])
        else:
            angulos = [a0 + (a1 - a0) * i / n for i in range(lados)]
            aros.append([b.verts.new((r * cos(a), r * sin(a), z)) for a in angulos])
    for a, c in zip(aros, aros[1:]):
        for i in range(n):
            j = (i + 1) % lados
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


def chapa(par, contorno, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.012):
    """Contorno plano con grueso: `contorno` son puntos (a, b)."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    sp = datos.splines.new("POLY")
    sp.points.add(len(contorno) - 1)
    for p, (a, b) in zip(sp.points, contorno):
        p.co = (a, b, 0, 1)
    sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def punteado(par, u0, v0, u1, v1, w, color, grueso=0.03, largo=0.15, alto=0.003):
    """Rectángulo de trazos sobre el papel."""
    for a, b, fijo, tumbado in ((u0, u1, v0, 1), (u0, u1, v1, 1), (v0, v1, u0, 0), (v0, v1, u1, 0)):
        n = max(2, round((b - a) / (largo * 1.8)))
        for i in range(n):
            t = a + (b - a) * (i + 0.5) / n
            box(par, (t, fijo, w) if tumbado else (fijo, t, w),
                (largo, grueso, alto) if tumbado else (grueso, largo, alto), color, 0.001, name="Trazo")


def cuadricula(par, rayas):
    """Todas las rayas de una página en un solo objeto: `rayas` son pares de puntos (u, v)."""
    datos = D.curves.new("Cuadrícula", "CURVE")
    datos.dimensions = "3D"
    datos.bevel_depth = 0.0045
    datos.bevel_resolution = 0
    for a, b in rayas:
        sp = datos.splines.new("POLY")
        sp.points.add(1)
        for p, (u, v) in zip(sp.points, (a, b)):
            p.co = (u, v, HOJA - 0.001, 1)
    datos.materials.append(material(RAYA))
    return link("Cuadrícula", datos, par)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_libreta(parent):
    """Cuña, tapas, hojas, cuadrícula y anillas. Devuelve el grupo del papel."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    # La cuña de nogal: perfil (y, z) alargado en x.
    perfil = [(LY + 0.04, S), (LY + 0.04, LZ), (LY + 2.2 * c, LZ + 2.2 * s - 0.005), (LY + 2.2 * c + 0.05, S)]
    chapa(parent, perfil, ANCHO - 0.3, NOGAL, (LX, 0, 0), (pi / 2, 0, pi / 2), "Cuña", 0.02)
    for v in (0.8, 1.35, 1.9):
        cyl(parent, (LX + ANCHO / 2 - 0.145, LY + v * c, (S + LZ + v * s) / 2 - 0.02), 0.04, 0.03, brass(), 0.008,
            (0, pi / 2, 0), n=20, name="Remache")
    g = group("Libreta", parent, (LX, LY, LZ), (deg(INCLINA), 0, 0))
    for x in (-1, 1):
        box(g, (x * (ANCHO / 4 + 0.02), FONDO / 2, 0.03), (ANCHO / 2 - 0.04, FONDO, 0.06), CUERO, 0.026, name="Tapa")
        a, b = sorted((x * 0.12, x * (ANCHO / 2 - 0.045)))
        line(g, [(a, 0.045, 0.061), (b, 0.045, 0.061), (b, FONDO - 0.045, 0.061), (a, FONDO - 0.045, 0.061)], 0.006,
             PESPUNTE, "Pespunte", True)
        for v in (0.07, FONDO - 0.07):  # cantoneras de latón
            box(g, (x * (ANCHO / 2 - 0.07), v, 0.03), (0.17, 0.17, 0.074), brass(), 0.02, name="Cantonera")
        # Taco de hojas: tres capas, cada una un poco más corta.
        for k, (color, ancho) in enumerate(((MARFIL_2, 1.655), (MARFIL_2, 1.64), (MARFIL, 1.625))):
            box(g, (x * (0.07 + ancho / 2), 1.2, 0.073 + k * 0.027), (ancho, 2.2 - k * 0.015, 0.026), color, 0.008,
                name="Hojas")
        rayas = [((x * (0.2 + i * 0.182), 0.13), (x * (0.2 + i * 0.182), 2.27)) for i in range(9)]
        rayas += [((x * 0.1, 0.2 + i * 0.182), (x * 1.67, 0.2 + i * 0.182)) for i in range(12)]
        cuadricula(g, rayas)
    box(g, (0, FONDO / 2, 0.025), (0.2, FONDO - 0.02, 0.05), CUERO_2, 0.02, name="Lomo")
    for i in range(9):
        v = 0.24 + i * 0.24
        ring(g, (0, v, 0.1), 0.125, 0.019, brass(), "Anilla", 0, pi, FRONT)
    return g


def hacer_cinta(papel_):
    """La cinta: un tramo fijo sobre la página derecha y dos sueltos que asoman por delante."""
    u = 0.2
    box(papel_, (u, 1.13, HOJA + 0.006), (0.09, 2.34, 0.01), violet, 0.003, name="Cinta")
    a = group("Cinta suelta", papel_, (u, -0.04, HOJA + 0.006), (deg(15), 0, 0))
    box(a, (0, -0.145, 0), (0.09, 0.3, 0.01), violet, 0.003, name="Cinta")
    b = group("Punta de la cinta", a, (0, -0.29, 0), (deg(-31), 0, 0))
    cola = [(-0.045, 0.01), (0.045, 0.01), (0.045, -0.25), (0, -0.2), (-0.045, -0.25)]
    chapa(b, cola, 0.01, violet, Z, Z, "Cola", 0.002)
    return a, b


def apunte(papel_, v, fin):
    """Ficha blanca de tres hojas con bisagra. Devuelve (grupo, izquierda, derecha, trozos de barra, puntos)."""
    g = group("Apunte", papel_, (CENTRO, v, HOJA + 0.012))
    izq, der = group("Ala izquierda", g, (-0.24, 0, 0)), group("Ala derecha", g, (0.2, 0, 0))
    for par, centro, ancho in ((izq, -0.235, 0.47), (g, -0.02, 0.44), (der, 0.255, 0.51)):
        box(par, (centro, 0, 0), (ancho, 0.48, 0.012), FICHA, 0.003, name="Ficha")
        for y in (-0.225, 0.225):
            box(par, (centro, y, 0.0065), (ancho, 0.012, 0.003), VIDRIO, 0.001, name="Filete")
    # La barra va en dos trozos, uno en cada hoja, para que se doble con el papel.
    barras = []
    for par, u0, u1, cero in ((izq, BARRA, -0.24, -0.24), (g, -0.24, fin, 0.0)):
        t = group("Barra", par, (u0 - cero, 0, 0.011))
        box(t, ((u1 - u0) / 2, 0, 0), (u1 - u0, 0.18, 0.014), CELESTE, 0.004, name="Tinta")
        barras.append((t, u0, u1))
    puntos_ = []
    for u in PUNTOS:
        p = group("Punto", der, (u - 0.2, 0, 0.012))
        cyl(p, Z, 0.066, 0.016, PUNTO, 0.004, n=28, name="Tinta")
        puntos_.append((p, u))
    return g, izq, der, barras, puntos_


CRISTAL = ((0, 0.045), (0.05, 0.06), (0.14, 0.17), (0.25, 0.285),
           (0.36, 0.34), (0.5, 0.355), (0.62, 0.335), (0.73, 0.3))


def ampolla(z):
    """Radio del cristal a la altura `z` desde el cuello."""
    for (z0, r0), (z1, r1) in zip(CRISTAL, CRISTAL[1:]):
        if z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return CRISTAL[-1][1]


# Perfiles de la arena (radio, altura): el montón, desde el suelo, y el embudo, desde el cuello.
MONTON = ((0, 0.0), (0.295, 0.0), (0.315, 0.05), (0.3, 0.1), (0.19, 0.28), (0.07, 0.45), (0, 0.5))
EMBUDO = ((0, 0.0), (0.03, 0.02), (0.045, 0.05), (0.15, 0.145),
          (0.262, 0.255), (0.305, 0.36), (0.31, 0.43), (0, 0.46))


def reloj(parent, nombre="Reloj"):
    """Reloj de arena con el origen en su centro. Devuelve (grupo, montón A, embudo A, montón B, hilo, granos).

    A es la ampolla que empieza abajo. Al girar 180 grados, su montón pasa a embudo y la arena cae en B.
    """
    g = group(nombre, parent)
    for s in (-1, 1):
        cyl(g, (0, 0, s * 0.805), TAPA, 0.09, brass(), 0.03, n=64, name="Tapa")
        cyl(g, (0, 0, s * 0.752), 0.36, 0.03, NOGAL_2, 0.01, n=56, name="Asiento")
        ring(g, (0, 0, s * 0.805), TAPA, 0.014, brass("#f0c070"), "Filete")
        # Media ampolla por detrás (y > 0) y su borde, que hace de perfil del cristal.
        alturas = [AMPOLLA * i / 14 for i in range(15)]
        torno(g, [(ampolla(z) + 0.008, s * z) for z in alturas], VIDRIO, nombre="Cristal", n=28, a0=0, a1=pi)
        for x in (-1, 1):
            line(g, [(x * (ampolla(z) + 0.008), 0, s * z) for z in alturas], 0.014, BRILLO, "Perfil", soft=True)
            # Un brillo por delante, a cada lado de la arena.
            a = deg(-90 + x * 52)
            line(g, [((ampolla(z) + 0.012) * cos(a), (ampolla(z) + 0.012) * sin(a), s * z)
                     for z in (0.27, 0.36, 0.45, 0.54)], 0.011, BRILLO, "Brillo", soft=True)
    ring(g, Z, 0.062, 0.02, brass(), "Cuello")
    for a in (90, 215, 325):  # columnas: una detrás y dos a los lados, simétricas al dar la vuelta
        x, y = 0.375 * cos(deg(a)), 0.375 * sin(deg(a))
        cyl(g, (x, y, 0), 0.026, 1.56, brass(), 0.004, n=20, name="Columna")
        ball(g, (x, y, 0), 0.045, brass(), "Nudo", 16)
    monton_a = group("Montón A", g, (0, 0, -AMPOLLA))
    torno(monton_a, MONTON, ARENA, nombre="Arena")
    embudo_a = group("Embudo A", g)
    torno(embudo_a, [(r, -z) for r, z in EMBUDO], ARENA, nombre="Arena")
    monton_b = group("Montón B", g, (0, 0, AMPOLLA))
    torno(monton_b, [(r, -z) for r, z in MONTON], ARENA, nombre="Arena")
    hilo = group("Hilo", g)
    cyl(hilo, (0, 0, AMPOLLA / 2), 0.026, AMPOLLA - 0.02, ARENA, 0.004, n=16, name="Hilo de arena")
    granos = []
    for x in (-0.05, 0.045, 0.0):
        gr = group("Grano", hilo, (x, -0.05, 0.1))
        ball(gr, Z, 0.032, "#ffd27a", "Grano", 12)
        granos.append(gr)
    return g, monton_a, embudo_a, monton_b, hilo, granos


def hacer_lapiz(parent):
    """Lápiz con el origen en la punta y el cuerpo hacia +z."""
    g = group("Lápiz", parent, REPOSO, TUMBADO)
    cyl(g, (0, 0, 0.04), 0.006, 0.08, PIZARRA, 0.002, n=16, top=0.028, name="Mina")
    cyl(g, (0, 0, 0.16), 0.028, 0.18, "#ecc793", 0.002, n=24, top=0.082, name="Madera")
    cyl(g, (0, 0, 0.72), 0.086, 0.96, "#2f7fd0", 0.008, n=6, name="Cuerpo")
    cyl(g, (0, 0, 1.24), 0.084, 0.13, brass(), 0.01, n=32, name="Virola")
    for z in (1.205, 1.275):
        ring(g, (0, 0, z), 0.085, 0.008, brass("#f0c070"), "Junta")
    cyl(g, (0, 0, 1.36), 0.078, 0.14, violet, 0.03, n=32, name="Goma")
    for z in (0.3, 1.1):
        cyl(g, (0, 0, z), 0.088, 0.03, brass(), 0.004, n=6, name="Banda")
    return g


def hacer_placas(papel_):
    """Las dos placas de la página derecha. Devuelve (trazos con su parte del contorno, placa entera, cajón, vista)."""
    trazos, n = [], 14
    for i in range(n):
        t = (i + 0.5) / n
        u, v = perimetro(t)
        tumbado = abs(abs(v - NEG1) - PLACA_H / 2) < 0.001
        g = group("Trazo", papel_, (u, v, HOJA + 0.01), (0, 0, 0 if tumbado else pi / 2))
        box(g, Z, (0.13, 0.055, 0.02), PIZARRA, 0.008, name="Trazo")
        trazos.append((g, t))
    entera = group("Placa entera", papel_, (PLACA_U - PLACA_W / 2, NEG2, HOJA))
    m = PLACA_W / 2
    box(entera, (m, 0, 0.09), (PLACA_W, PLACA_H, 0.18), CELESTE, 0.03, name="Placa")
    box(entera, (m, 0, 0.18), (PLACA_W - 0.07, PLACA_H - 0.07, 0.02), PORCELANA, 0.008, name="Cara")
    box(entera, (m, 0.09, 0.195), (0.56, 0.15, 0.02), CELESTE, 0.006, name="Barra")
    for x in (0.09, PLACA_W - 0.09):
        for y in (-0.21, 0.21):
            cyl(entera, (x, y, 0.194), 0.026, 0.012, brass(), 0.004, n=16, name="Remache")
    vista = group("Cajón a la vista", papel_)
    caja = group("Cajoncito", vista, (PLACA_U, NEG2 - PLACA_H / 2, HOJA + 0.085))
    w, h = 0.66, 0.44
    box(caja, (0, h / 2, -0.055), (w, h, 0.02), shade, 0.004, name="Fondo vacío")
    for x in (-1, 1):
        box(caja, (x * (w / 2 - 0.015), h / 2, 0), (0.03, h, 0.12), NIEBLA, 0.008, name="Costado")
    box(caja, (0, h - 0.015, 0), (w, 0.03, 0.12), NIEBLA, 0.008, name="Trasera")
    box(caja, (0, -0.005, 0), (w + 0.05, 0.035, 0.15), PORCELANA, 0.012, name="Frente")
    ball(caja, (0, -0.045, 0.01), 0.036, brass(), "Tirador", 16)
    return trazos, entera, caja, vista


def hacer_mesa(parent):
    """Taza con cucharilla, gafas doradas, clips y bote. Devuelve la cucharilla y las gafas."""
    t = group("Taza", parent, (-1.7, 1.72, S))
    plato = ((0, 0), (0.24, 0), (0.42, 0.05), (0.44, 0.065), (0.41, 0.07), (0.22, 0.03), (0, 0.03))
    torno(t, plato, PORCELANA, nombre="Platillo")
    torno(t, ((0, 0.04), (0.17, 0.04), (0.2, 0.07), (0.28, 0.3), (0.3, 0.6), (0.275, 0.605), (0.255, 0.5), (0, 0.5)),
          PORCELANA, nombre="Taza")
    cyl(t, (0, 0, 0.52), 0.262, 0.02, "#5a3018", 0.004, n=40, name="Café")
    ring(t, (0, 0, 0.45), 0.294, 0.012, CUERO_2, "Banda")
    ring(t, (0.33, 0, 0.35), 0.13, 0.032, PORCELANA, "Asa", rot=FRONT)
    cucharilla = group("Cucharilla", t, (-0.08, 0.02, 0.5), (deg(-8), deg(-24), 0))
    cyl(cucharilla, (0, 0, 0.17), 0.018, 0.42, brass(rims), 0.005, n=14, name="Mango")
    ball(cucharilla, (0, 0, 0.39), 0.035, brass(rims), n=16)
    # Las gafas redondas de la gestora, abiertas y apoyadas en la mesa.
    oro = brass("#e8b04c")
    g = group("Gafas", parent, (1.72, -1.2, S), (0, 0, deg(24)))
    for x in (-0.235, 0.235):
        ring(g, (x, 0, 0.19), 0.18, 0.022, oro, "Aro", rot=(deg(68), 0, 0))
        line(g, [(x * 1.75, 0.03, 0.24), (x * 1.8, 0.2, 0.18), (x * 1.5, 0.55, 0.03)], 0.017, oro, "Patilla", soft=True)
    line(g, [(-0.065, 0.02, 0.22), (0, 0.03, 0.26), (0.065, 0.02, 0.22)], 0.018, oro, "Puente", soft=True)
    # Clips sueltos y un bote con tres lápices cortos, detrás.
    for x, y, giro, color in ((1.12, -2.02, 20, rims), (1.42, -2.2, -35, gold), (1.0, -2.52, 75, rims)):
        c = group("Clip", parent, (x, y, S + 0.016), (0, 0, deg(giro)))
        line(c, [(-0.08, 0.05, 0), (0.1, 0.05, 0), (0.15, 0, 0), (0.1, -0.05, 0), (-0.12, -0.05, 0), (-0.16, -0.01, 0),
                 (-0.12, 0.025, 0), (0.07, 0.025, 0)], 0.014, brass(color), "Clip")
    b = group("Bote", parent, (0.72, 1.85, S))
    torno(b, ((0, 0), (0.24, 0), (0.26, 0.04), (0.26, 0.62), (0.23, 0.63), (0.22, 0.3), (0, 0.3)), CUERO_2,
          nombre="Bote")
    for z in (0.08, 0.55):
        ring(b, (0, 0, z), 0.262, 0.014, brass(), "Aro")
    for x, giro, color in ((-0.09, -9, gold), (0.08, 11, CELESTE), (0.02, 3, NIEBLA)):
        c = group("Lápiz corto", b, (x, 0.02, 0.32), (0, deg(giro), 0))
        cyl(c, (0, 0, 0.25), 0.045, 0.5, color, 0.005, n=6, name="Cuerpo")
        cyl(c, (0, 0, 0.55), 0.043, 0.11, "#ecc793", 0.002, n=16, top=0.006, name="Punta")
    return cucharilla, g


# Movimiento ------------------------------------------------------------------------------------------


def vuelco(inicio, llega, suelo, salto):
    """Vuelta de reloj: {pose: giro} y {pose: altura del centro}. Libra siempre el suelo, también al tambalearse."""
    angulos = dict(valores_gesto(inicio, llega, 0.0, pi, previo=0.035, pasa=0))
    angulos.update({f: pi + deg(g) for f, g in valores_sacude(llega, llega + 4, 4)})
    alturas = {}
    for f, a in angulos.items():
        t = min(1, max(0, a / pi)) if f < llega else 1
        alturas[f] = suelo + alcance(a) + salto * sin(pi * t)
    return {f: (0, a, 0) for f, a in angulos.items()}, {f: (0, 0, z) for f, z in alturas.items()}


def baja_arena(p, piezas, vuelta, pasos, ve_hilo):
    """El montón de A pasa a embudo en la pose `vuelta` y cae en B: `pasos` son [(pose de arranque, cuarto)]."""
    _, monton_a, embudo_a, monton_b, hilo, granos = piezas
    p.visible(monton_a, (1, vuelta - 1))
    arriba = {1: (HIDE,) * 3, vuelta - 1: (HIDE,) * 3, vuelta: (1, 1, 1)}
    abajo = {1: (HIDE,) * 3}
    for f0, n in pasos:
        a0, a1 = (1 - (n - 1) / 4) ** (1 / 3), (1 - n / 4) ** (1 / 3)
        b0, b1 = ((n - 1) / 4) ** (1 / 3), (n / 4) ** (1 / 3)
        for i in range(4):  # parte de la pose anterior y baja en tres
            t = suave(i / 3)
            arriba[f0 - 1 + i] = (max(a0 + (a1 - a0) * t, HIDE),) * 3
            abajo[f0 - 1 + i] = (max(b0 + (b1 - b0) * t, HIDE),) * 3
    p.pon(embudo_a, "scale", arriba)
    p.pon(monton_b, "scale", abajo)
    a, b = ve_hilo
    p.visible(hilo, (a, b))
    fin = pasos[-1][0] + 2  # con la arena quieta, los granos no siguen bajando
    for i, gr in enumerate(granos):
        x = (-0.05, 0.045, 0.0)[i]
        p.pon(gr, "location", {f: (x, -0.05, 0.08 + 0.5 * (((min(f, fin) - a) / 4 + i / 3) % 1))
                               for f in range(a, b + 1)})


def viaja(f0, f1, desde, hasta, alto):
    """El lápiz va de (punta, giro) a (punta, giro) en arco, saliendo y llegando parado."""
    sitio, giro = {}, {}
    for f in range(f0, f1 + 1):
        t = suave((f - f0) / (f1 - f0))
        x, y, z = entre(desde[0], hasta[0], t)
        sitio[f] = (x, y, z + alto * sin(pi * t))
        giro[f] = entre(desde[1], hasta[1], t)
    return sitio, giro


def mueve_lapiz(p, lapiz, apuntes, trazos, entera):
    """Todo el recorrido del lápiz y la tinta que va dejando, con las mismas cuentas."""
    casa = (REPOSO, TUMBADO)
    sitio, giro = {1: REPOSO}, {1: TUMBADO}

    def suma(par):
        sitio.update(par[0])
        giro.update(par[1])

    def posa(f0, f1, desde, alto, *botes):
        """Vuelve a la mesa y rebota: `botes` son las alturas de las poses siguientes."""
        suma(viaja(f0, f1, desde, casa, alto))
        for f, z in enumerate(botes, f1 + 1):
            sitio[f] = (REPOSO[0], REPOSO[1], REPOSO[2] + z)
            giro[f] = (0, deg(90 - z * 80), TUMBADO[2])

    def pasada(fila, t):
        """Avance de la tinta y sitio de la punta en la pasada de una ficha, con el vaivén de la mano."""
        u = BARRA + (PUNTOS[-1] - BARRA) * t
        return u, mundo(CENTRO + u, APUNTES[fila][0] + 0.055 * sin(t * 6 * pi), HOJA + 0.03)

    # ---- apunta ----
    alzado = (REPOSO, (0, deg(82), deg(3)))
    suma(viaja(1, 4, casa, alzado, 0))
    suma(viaja(4, 10, alzado, (pasada(0, 0)[1], ESCRIBE), 0.6))
    for fila, (_, _, a, b) in enumerate(APUNTES):
        if fila:
            f0 = 20 if fila == 1 else APUNTES[1][3]
            suma(viaja(f0, a, (pasada(fila - 1, 1)[1], ESCRIBE), (pasada(fila, 0)[1], ESCRIBE), 0.1))
        tinta = {f: pasada(fila, (f - a) / (b - a)) for f in range(a, b + 1)}
        for f, (_, punta) in tinta.items():
            sitio[f] = punta
            giro[f] = (0, ESCRIBE[1] + deg(4 * sin((f - a) * 1.9)) * (a < f < b), ESCRIBE[2])
        _, _, _, barras, puntos_ = apuntes[fila]
        for trozo, u0, u1 in barras:
            p.crece(trozo, {f: min(1, max(0, (u - u0) / (u1 - u0))) for f, (u, _) in tinta.items()})
        for punto, u in puntos_:
            p.brota(punto, min(f for f, (x, _) in tinta.items() if x >= u - 0.001))
    posa(34, 40, (pasada(2, 1)[1], ESCRIBE), 0.55, 0.05, 0.02, 0)

    # ---- negativa: el contorno de trazos y la placa entera ----
    def contorno(t):
        return mundo(*perimetro(min(t, 0.9999)), HOJA + 0.03)

    def relleno(t):
        return mundo(PLACA_U - PLACA_W / 2 + PLACA_W * t, NEG2 + 0.2 * sin(t * 4 * pi), HOJA + 0.23)

    suma(viaja(101, 106, casa, (contorno(0), ESCRIBE_2), 0.55))
    for f in range(106, 114):
        sitio[f] = contorno((f - 106) / 7)
        giro[f] = (0, ESCRIBE_2[1] + deg(4 * sin((f - 106) * 1.9)) * (106 < f < 113), ESCRIBE_2[2])
    for trazo, t in trazos:
        p.brota(trazo, 107 + int(t * 7))
    suma(viaja(115, 118, (contorno(1), ESCRIBE_2), (relleno(0), ESCRIBE_2), 0.15))
    for f in range(118, 123):
        sitio[f], giro[f] = relleno((f - 118) / 4), ESCRIBE_2
    p.crece(entera, {f: (f - 118) / 4 for f in range(118, 123)})
    posa(122, 126, (relleno(1), ESCRIBE_2), 0.6, 0.04, 0)
    p.pon(lapiz, "location", sitio)
    p.pon(lapiz, "rotation_euler", giro)


def vuela_apunte(p, ficha):
    """El primer apunte: se despega por la derecha, se dobla, vuela batiendo las alas y se posa en la mesa."""
    g, izq, der, _, _ = ficha
    sale = (CENTRO, APUNTES[0][0], HOJA + 0.012)
    aire = (CENTRO - 0.05, APUNTES[0][0] + 0.02, HOJA + 0.55)
    posado = papel(*MESA)
    sitio = dict(valores_gesto(81, 87, sale, aire, previo=0, pasa=0.12))
    sitio.update(valores_lanza(88, 95, aire, posado, 0.62))
    sitio.update({96: papel(MESA[0], MESA[1], MESA[2] + 0.05), 97: posado})
    p.pon(g, "location", sitio)
    ladeo = (0, deg(-10), deg(8))
    nivel = (deg(-INCLINA), 0, deg(34))  # al llegar queda a nivel con la mesa, no con la libreta
    vuelo = dict(valores_gesto(81, 87, Z, ladeo, previo=0, pasa=0.2))
    vuelo.update({f: entre(ladeo, nivel, suave((f - 88) / 7)) for f in range(88, 96)})
    vuelo.update(temblor(95, 99, (0, 0, 7), nivel))
    p.pon(g, "rotation_euler", vuelo)
    # Las alas: primero la derecha, después la izquierda; en el aire baten y al posarse queda doblado.
    d = {f: -v for f, v in valores_gesto(79, 85, 0.0, 62.0, previo=0, pasa=0.2)}
    i = dict(valores_gesto(82, 87, 0.0, 78.0, previo=0, pasa=0.15))
    d.update(zip(range(86, 98), (-62, -62, -62, -30, -66, -26, -62, -30, -52, -20, -34, -28)))
    i.update(zip(range(88, 98), (78, 40, 80, 36, 84, 60, 110, 150, 138, 142)))
    p.pon(der, "rotation_euler", {f: (0, deg(a), 0) for f, a in d.items()})
    p.pon(izq, "rotation_euler", {f: (0, deg(a), 0) for f, a in i.items()})


def mueve_cinta(p, cinta, inicio, fin, grados):
    a, b = cinta
    p.pon(a, "rotation_euler", temblor(inicio, fin, (0, 0, grados), (deg(15), 0, 0)))
    p.pon(b, "rotation_euler", temblor(inicio, fin, (0, 0, grados * 1.3), (deg(-31), 0, 0)))


def build(parent, cfg):
    angulo = deg(cfg.get("angle", CAMERA[2]))
    base(parent, 3.1, CUERO, gold)
    papel_ = hacer_libreta(parent)
    cinta = hacer_cinta(papel_)
    # El hueco del primer apunte está siempre debajo de su ficha: aparece solo cuando ella se va.
    v = APUNTES[0][0]
    box(papel_, (CENTRO, v, HOJA + 0.002), (1.36, 0.44, 0.005), SOMBRA, 0.001, name="Hueco")
    punteado(papel_, CENTRO - 0.65, v - 0.19, CENTRO + 0.65, v + 0.19, HOJA + 0.0045, TRAZO)
    apuntes = [apunte(papel_, alto, fin) for alto, fin, _, _ in APUNTES]
    trazos, entera, caja, vista = hacer_placas(papel_)
    cucharilla, gafas = hacer_mesa(parent)
    lapiz = hacer_lapiz(parent)
    p = Pistas()
    mueve_lapiz(p, lapiz, apuntes, trazos, entera)
    mueve_cinta(p, cinta, 37, 43, 24)

    # ---- caduca: el reloj da la vuelta, baja la arena y se va el primer apunte ----
    sitio = group("Sitio del reloj", parent, (*RELOJ, 0), (0, 0, angulo))
    grande = reloj(sitio, "Reloj grande")
    giro, altura = vuelco(47, 57, S, 0.85)
    p.pon(grande[0], "rotation_euler", giro)
    p.pon(grande[0], "location", altura)
    baja_arena(p, grande, 53, [(62, 1), (66, 2), (70, 3), (74, 4)], (61, 76))
    quietas, gira_g, gira_c = tuple(gafas.location), tuple(gafas.rotation_euler), tuple(cucharilla.rotation_euler)
    p.pon(gafas, "location", valores_lanza(57, 60, quietas, quietas, 0.1))
    p.pon(gafas, "rotation_euler", temblor(57, 61, (0, 0, 5), gira_g))
    p.pon(cucharilla, "rotation_euler", temblor(57, 61, (6, 12, 0), gira_c))
    vuela_apunte(p, apuntes[0])
    mueve_cinta(p, cinta, 91, 98, 18)

    # ---- negativa: el cajoncito vacío y los dos relojes iguales ----
    p.visible(vista, (122, FIN))
    x, y, z = caja.location
    p.pon(caja, "location", valores_gesto(122, 128, (x, y + 0.012, z), (x, y - 0.31, z), previo=0, pasa=0.1))
    for v in MINI_V:
        # Derecho sobre la página inclinada: una peana de nogal, medio hundida, hace de cuña.
        recto = group("Página a nivel", papel_, (MINI_U, v, HOJA), (deg(-INCLINA), 0, 0))
        frente = group("Reloj pequeño a la vista", recto, Z, (0, 0, angulo))
        p.visible(frente, (130, FIN))
        cuerpo = group("Caída", frente)
        cyl(cuerpo, (0, 0, PEANA - 0.0875), 0.235, 0.175, NOGAL_2, 0.02, n=48, name="Peana")
        ring(cuerpo, (0, 0, PEANA - 0.012), 0.236, 0.009, brass(), "Filete")
        talla = group("Talla", cuerpo, (0, 0, PEANA), Z, MINI)
        pequeno = reloj(talla, "Reloj pequeño")
        sitios, formas = valores_cae(130, 137, (0, 0, 1.4), Z)
        p.pon(cuerpo, "location", sitios)
        p.pon(cuerpo, "scale", formas)
        giro, altura = vuelco(137, 143, 0, 0.6)
        p.pon(pequeno[0], "rotation_euler", giro)
        p.pon(pequeno[0], "location", altura)
        baja_arena(p, pequeno, 141, [(145, 1)], (144, FIN))
    toca = golpe(130, 137)
    p.pon(cucharilla, "rotation_euler", temblor(toca, toca + 5, (4, 9, 0), gira_c))
    mueve_cinta(p, cinta, toca, toca + 6, 12)
    p.escribe()
    return dict(ACCIONES)
