"""La vecina y el panel: de noche, un nombre se convierte en una dirección.

El protagonista es un panel de aletas como los de las estaciones antiguas: marco de latón con bombillas y ocho aletas
partidas por la mitad. Cada una tiene un taco de hojas: en blanco, «nombre» (barras celestes) y «dirección» (puntos
ámbar en grupos). La mitad de arriba cae hacia quien mira y tapa la de abajo, como en las de verdad. A la izquierda,
delante, la casa en corte con su ventana encendida y la vecina ante el portátil; a la derecha, un edificio público
cerrado y a oscuras, con una farola y un gato dormido en la escalera. Detrás, un telón de noche con luna y ciudad.

- `abre`: la vecina abre el portátil y teclea; una bola de luz sube al carril del panel y, a su paso, las ocho aletas
  pasan del blanco al nombre.
- `traduce`: pulsa una tecla, la bola vuelve al principio del carril y las aletas caen otra vez, ahora con la
  dirección; se enciende el marco y ella se echa atrás.
- `duerme`: la bola sale del panel y pasa por encima del edificio a oscuras. El gato levanta la cabeza, la mira y se
  vuelve a dormir; no se enciende ninguna ventana. La bola llega al portátil.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  abre        1 toma impulso, abre la tapa y se enciende la pantalla                            reposo 11
             11 teclea; sale la bola de luz y llega al carril en 20                             reposo 22
             22 la bola recorre el carril y las aletas caen en cadena: «nombre»                 reposo 41-44
  traduce    45 alza la mano y pulsa; la bola vuelve al principio del carril                    reposo 55
             55 las aletas caen en cadena: «dirección»                                          reposo 77
             77 se enciende el marco por tramos y ella se echa atrás                            reposo 87-92
  duerme     93 la bola se encoge, sale del panel y se queda sobre el edificio (105)            reposo 106
            106 el gato levanta la cabeza, la sigue con la vista y se vuelve a dormir           reposo 119-120
            120 la bola baja en arco al portátil (129) y la pantalla recibe la dirección        reposo 134-136

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira. Así el
panel se ve de frente. Con otro `angle` se vería de lado: no lo cambies.
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import cadena, suave, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, line, link, lit, material
from props import move, rims, ring, spin, zoom

CAMERA = (7.0, 1.35, -16, 14)
ACCIONES = dict(abre=[1, 44], traduce=[45, 92], duerme=[93, 136])
# La bola en lo alto de sus arcos, las aletas a media caída y la vecina más atrás de su asiento.
EXTREMOS = [15, 30, 62, 84, 101, 124]
# La tapa ya abierta; los nombres y las direcciones ya puestos; la bola sobre el edificio (de 105 a 120).
LATE_ANCHORS = {"portatil": 11, "abre": 41, "traduce": 77, "duerme": 105}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portatil": (-1.6379, -0.633, 1.11),  # la pantalla, con la tapa abierta (desde 11)
    "panel": (0.1599, 0.5575, 2.67),  # el eje de las aletas, en el centro (siempre)
    "edificio": (1.1797, -1.6907, 0.95),  # la persiana echada (siempre)
    "gato": (0.6285, -2.0528, 0.61),  # el gato en la escalera (siempre)
    "abre": (-0.7533, 0.8194, 3.02),  # aletas de la izquierda, ya con el nombre (41-55)
    "traduce": (1.0731, 0.2957, 3.02),  # aletas de la derecha, ya con la dirección (desde 77)
    "duerme": (1.1903, -1.3816, 2.08),  # sobre el tejado: la bola está aquí o a un paso (105-120)
    "foco": (0.0, 0.0, 1.75),
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["duerme"][1]

# Con luz propia, el ámbar de la marca sale casi blanco: este da ese color ya encendido.
AMBAR = "#ffb01f"
AZUL_LUZ = "#4fb4ff"
NOCHE, NOCHE_2, NOCHE_3 = "#15264f", "#1f3768", "#2c4a86"
HOJA_PANEL, HOJA_DORSO = "#2f62a6", "#274f88"
LUNA = "#ffefc4"
MARFIL = "#f0dcb8"
NOGAL, NOGAL_2 = "#7a4a2b", "#96613a"
CHAQUETA, MELENA, PIEL = "#f0a030", "#7a4a2a", "#e0a67c"
GATO, GATO_2 = "#3d3f63", "#565a86"
VERDE, VERDE_2 = "#3f8f78", "#57ab8b"

# Panel: sitio, centro de las aletas, paso entre ellas y tamaño de cada mitad.
PANEL_Y, EJE_Z, EJE_Y = 0.8, 2.67, -0.22
ALETAS, PASO, ANCHO, MEDIA = 8, 0.38, 0.35, 0.69
CARRIL_X, CARRIL_Y, CARRIL_Z = 1.5, 0.38, 1.9  # el centro de la bola cuando rueda
# Giro de una aleta desde que se suelta: cae cada vez más deprisa, rebota y se posa.
CAIDA = (0, 7, 29, 68, 122, 180, 155, 167, 180)

CASA = (-1.7, -0.95)
SUELO_CASA = S + 0.06
MESA_Z = SUELO_CASA + 0.5
VECINA = (-1.95, -1.1)
TALLA = 0.92
PORTATIL, GIRO_PORTATIL = (-1.5, -1.1, MESA_Z), -55
CERRADA, ABIERTA = 90, -12  # giro de la tapa
SALE = (-1.42, -1.25, 1.3)  # donde nace y donde acaba la bola, delante de la pantalla

EDIFICIO = (1.6, -0.95)
SOBRE = ((1.95, -1.0, 2.08), (1.1, -1.0, 2.08))  # la bola, sobre el tejado: donde llega y desde donde se va
GATO_POS = (1.22, -1.7, S + 0.1)

# Barras de cada aleta en «nombre»: largos, de arriba abajo; 0 es que no hay.
NOMBRE = ((0.26, 0.16, 0.22, 0), (0.2, 0.26, 0, 0.26), (0.26, 0, 0.14, 0.24), (0.14, 0.24, 0.26, 0.18),
          (0.24, 0.2, 0, 0.14), (0.26, 0, 0.26, 0.18), (0.16, 0.26, 0.2, 0), (0.22, 0.14, 0.26, 0.22))
# Puntos de cada aleta en «dirección», por mitades: casillas 0-3 (dos columnas y dos filas).
DIRECCION = (((0, 1, 2), (0, 3)), ((0, 3), (0, 1, 2, 3)), ((1, 2), (0, 1)), ((0, 1, 2, 3), (2,)),
             ((0, 2), (0, 1, 3)), ((0, 1, 3), (1, 2)), ((0, 3), (0, 1)), ((0, 1), (0, 1, 2, 3)))


# Geometría pura --------------------------------------------------------------------------------------


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        portatil=(-1.4, -1.06, MESA_Z + 0.2),
        panel=(0.0, PANEL_Y + EJE_Y, EJE_Z),
        edificio=(EDIFICIO[0], EDIFICIO[1] - 0.35, S + 0.6),
        gato=(GATO_POS[0] - 0.05, GATO_POS[1] - 0.1, GATO_POS[2] + 0.16),
        abre=(-0.95, PANEL_Y + EJE_Y, EJE_Z + 0.35),
        traduce=(0.95, PANEL_Y + EJE_Y, EJE_Z + 0.35),
        duerme=((SOBRE[0][0] + SOBRE[1][0]) / 2, SOBRE[0][1], SOBRE[0][2]),
        foco=(0.0, 0.0, 1.75),
    )
    c, s = cos(deg(CAMERA[2])), sin(deg(CAMERA[2]))
    return {k: (round(x * c - y * s, 4), round(x * s + y * c, 4), round(z, 4)) for k, (x, y, z) in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


def salidas(inicio, medias):
    """Pose en que se suelta cada aleta: una cada `medias` medias poses."""
    return [inicio + f // 2 for f in cadena(ALETAS, 1, medias)]


def redondeado(x0, x1, z0, z1, r, n=14):
    """Contorno de un arco de teatro: recto por abajo y con las dos esquinas de arriba redondas."""
    borde = [(x0, z0), (x1, z0)]
    for cx, a0 in ((x1 - r, 0), (x0 + r, 90)):
        borde += [(cx + r * cos(deg(a0 + 90 * i / n)), z1 - r + r * sin(deg(a0 + 90 * i / n))) for i in range(n + 1)]
    return borde


def recorrido():
    """Sitio de la bola en cada pose. Entre un tramo y otro, espera donde acabó."""
    izquierda, derecha = (-CARRIL_X, CARRIL_Y, CARRIL_Z), (CARRIL_X, CARRIL_Y, CARRIL_Z)

    def rueda(f0, f1, a, b):
        return [(f0 + i, tuple(p + (q - p) * suave(i / (f1 - f0)) for p, q in zip(a, b))) for i in range(f1 - f0 + 1)]

    filas = {}
    for tramo in (
        valores_lanza(13, 20, SALE, izquierda, 1.1),
        rueda(22, 38, izquierda, derecha),
        rueda(47, 54, derecha, izquierda),
        rueda(55, 73, izquierda, derecha),
        valores_lanza(97, 105, derecha, SOBRE[0], 0.42),
        rueda(107, 118, *SOBRE),
        valores_lanza(120, 129, SOBRE[1], SALE, 0.1),
    ):
        filas.update(tramo)
    camino, sitio = {}, SALE
    for f in range(1, FIN + 1):
        sitio = filas.get(f, sitio)
        camino[f] = sitio
    return camino


# Herramientas ----------------------------------------------------------------------------------------


class Claves:
    """Claves por objeto y canal. Entre dos claves separadas el valor se queda quieto y cambia de golpe; al escribirlas
    añade una en la primera y la última pose de cada acción, para que cada acción se sostenga suelta."""

    def __init__(self):
        self.d = {}

    def __call__(self, ob, campo, *filas):
        self.d.setdefault((ob, campo), {}).update(filas)

    def gira(self, ob, inicio, fin, desde, hasta, **fases):
        """El `gesto` de los giros, en grados."""
        filas = valores_gesto(inicio, fin, desde, hasta, **fases)
        self(ob, "rotation_euler", *[(f, tuple(deg(a) for a in v)) for f, v in filas])

    def tiembla(self, ob, inicio, fin, grados, reposo=Z):
        """`sacude` alrededor de `reposo`, en grados."""
        filas = valores_sacude(inicio, fin, grados)
        self(ob, "rotation_euler", *[(f, tuple(deg(a + b) for a, b in zip(reposo, v))) for f, v in filas])

    def visible(self, ob, *tramos):
        """Solo se ve en los intervalos [(primera, última)]."""
        self(ob, "scale", (1, HIDE))
        for a, b in tramos:
            self(ob, "scale", (a, 1))
            if b < FIN:
                self(ob, "scale", (b + 1, HIDE))

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        bordes = [f for tramo in ACCIONES.values() for f in tramo]
        for (ob, campo), filas in self.d.items():
            hechas = sorted(filas.items())
            salida = dict(hechas)
            for (_, v), (g, w) in zip(hechas, hechas[1:]):
                if v != w:
                    salida.setdefault(g - 1, v)
            for f in bordes:
                antes = [v for g, v in hechas if g <= f]
                salida.setdefault(f, antes[-1] if antes else hechas[0][1])
            hacer[campo](ob, *sorted(salida.items()))


def placa(par, contornos, fondo, color, pos=Z, nombre="Placa", canto=0.012):
    """Chapa de frente recortada: el primer contorno (x, z) es el borde; los demás son huecos."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, z) in zip(sp.points, contorno):
            p.co = (x, z, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, FRONT)


# El panel --------------------------------------------------------------------------------------------


def barras(par, largos, y):
    for largo, z in zip(largos, (0.49, 0.23)):
        if largo:
            box(par, (-0.13 + largo / 2, y, z), (largo, 0.012, 0.12), lit(AZUL_LUZ, 0.9), 0.005, name="Barra")


def puntos_ambar(par, casillas, y):
    for c in casillas:
        x, z = (-0.078, 0.078)[c % 2], (0.47, 0.24)[c // 2]
        cyl(par, (x, y, z), 0.066, 0.012, lit(AMBAR, 1.0), 0.004, FRONT, "Punto", 28)


def aleta(par, i):
    """Un taco de hojas en su eje. La hoja 1 lleva el blanco delante y el pie del nombre detrás; la 2, la cabeza del
    nombre y el pie de la dirección. De pie, la 1 está delante; caída, queda detrás de la 2: no hay que ocultar nada.
    Lo de detrás se coloca reflejado en vertical: al caer la hoja queda del derecho. Devuelve las dos hojas."""
    g = group("Aleta", par, ((i - (ALETAS - 1) / 2) * PASO, EJE_Y, EJE_Z))
    alto, medio = MEDIA - 0.02, MEDIA / 2 + 0.01
    arriba, abajo = DIRECCION[i]
    # Lo que queda fijo: la cabeza de la dirección, al fondo, y el pie en blanco.
    box(g, (0, 0.012, medio), (ANCHO, 0.012, alto), HOJA_PANEL, 0.005, name="Cabeza fija")
    puntos_ambar(g, arriba, 0.004)
    box(g, (0, 0.05, -medio), (ANCHO, 0.012, alto), HOJA_DORSO, 0.005, name="Pie fijo")
    hojas = []
    for y, color in ((-0.034, HOJA_DORSO), (-0.012, HOJA_PANEL)):
        h = group("Hoja", g)
        box(h, (0, y, medio), (ANCHO, 0.012, alto), color, 0.005, name="Media hoja")
        box(h, (0, y, MEDIA - 0.012), (ANCHO, 0.016, 0.028), NIEBLA, 0.005, name="Canto")
        hojas.append(h)
    barras(hojas[0], NOMBRE[i][2:], -0.024)
    barras(hojas[1], NOMBRE[i][:2], -0.02)
    puntos_ambar(hojas[1], abajo, -0.003)
    return hojas


def panel(escena):
    """Pie, caja, marco, carril y aletas. Devuelve el tablero, las hojas y las luces del marco, por tramos."""
    pie = group("Pie del panel", escena, (0, PANEL_Y, S))
    box(pie, (0, 0, 0.05), (1.9, 0.62, 0.1), NOCHE_2, 0.03)
    box(pie, (0, 0, 0.115), (1.74, 0.5, 0.03), brass(), 0.01)
    for s in (-1, 1):
        cyl(pie, (s * 0.62, 0, 0.78), 0.085, 1.36, PORCELANA, 0.02, n=40)
        for z in (0.17, 1.38):
            cyl(pie, (s * 0.62, 0, z), 0.125, 0.07, brass(), 0.018, n=40)
    # Cuadro de motores, con su rejilla y sus tubos.
    box(pie, (0, -0.02, 0.5), (0.74, 0.36, 0.6), PORCELANA, 0.05)
    box(pie, (0, -0.205, 0.56), (0.56, 0.02, 0.36), CARA, 0.015)
    for i in range(4):
        box(pie, (0, -0.22, 0.44 + i * 0.08), (0.46, 0.016, 0.026), CELESTE, 0.006)
    for x in (-0.2, 0, 0.2):
        line(pie, [(x, 0, 0.8), (x, 0, 1.1), (x * 1.6, 0, 1.25), (x * 1.6, 0, 1.46)], 0.024, brass(), soft=True)

    g = group("Tablero", escena, (0, PANEL_Y, 0))
    largo, alto = ALETAS * PASO + 0.02, 2 * MEDIA + 0.08
    box(g, (0, 0.04, EJE_Z), (largo + 0.24, 0.36, alto + 0.24), NOCHE, 0.05, name="Caja")
    box(g, (0, -0.145, EJE_Z), (largo, 0.02, alto), ink, 0.005, name="Fondo")
    fuera = largo / 2 + 0.085, alto / 2 + 0.075
    for s in (-1, 1):
        box(g, (0, -0.2, EJE_Z + s * fuera[1]), (largo + 0.34, 0.17, 0.15), brass(), 0.035, name="Marco")
        box(g, (s * fuera[0], -0.2, EJE_Z), (0.17, 0.17, alto + 0.02), brass(), 0.035, name="Marco")
    hojas = [aleta(g, i) for i in range(ALETAS)]
    for i in range(ALETAS + 1):
        cyl(g, ((i - ALETAS / 2) * PASO, EJE_Y, EJE_Z), 0.042, 0.028, brass(), 0.006, (0, pi / 2, 0), "Pasador", 20)

    # Bombillas: las apagadas están siempre; las encendidas, por tramos, las envuelven.
    sitios = [[], [], [], []]
    for j in range(4):
        for t, s in ((0, -1), (3, 1)):
            sitios[t].append((s * fuera[0], EJE_Z - 0.51 + j * 0.34))
    for j in range(10):
        sitios[1 if j < 5 else 2].append((-1.53 + j * 0.34, EJE_Z + fuera[1]))
    luces = []
    for fila in sitios:
        t = group("Marco encendido", g)
        for x, z in fila:
            ball(g, (x, -0.29, z), 0.038, "#8d7a5c", "Bombilla", 16)
            ball(t, (x, -0.295, z), 0.056, lit(AMBAR, 1.5), "Bombilla encendida", 16)
        luces.append(t)
    x, z = largo / 2 - 0.004, alto / 2 - 0.004
    for t, trazo in zip(luces, (((-x, -z), (-x, z)), ((-x, z), (0, z)), ((0, z), (x, z)), ((x, z), (x, -z)))):
        line(t, [(a, -0.292, EJE_Z + b) for a, b in trazo], 0.022, lit(AMBAR, 1.2), "Filo encendido")

    # Carril de latón por delante del marco, con dos topes.
    y, z = CARRIL_Y - PANEL_Y, CARRIL_Z - 0.135
    for dy in (-0.05, 0.05):
        cyl(g, (0, y + dy, z), 0.016, 2 * CARRIL_X + 0.24, brass(rims), 0.004, (0, pi / 2, 0), "Carril", 16)
    for s in (-1, 1):
        cyl(g, (s * (CARRIL_X + 0.13), y, z + 0.05), 0.075, 0.03, brass(), 0.01, (0, pi / 2, 0), "Tope", 32)
        for x in (0.5, 1.4):
            box(g, (s * x, y + 0.07, z - 0.01), (0.05, 0.2, 0.035), brass(), 0.01, name="Escuadra")
    return g, hojas, luces


# La casa y la vecina ---------------------------------------------------------------------------------


def casa(escena):
    """Corte de casa: suelo, paredes con su grueso, pared del fondo con ventana encendida, tejado, mesa y silla."""
    g = group("Casa", escena, (*CASA, 0))
    box(g, (0, 0, S + 0.03), (1.8, 1.12, 0.06), NOGAL_2, 0.015, name="Suelo")
    z = SUELO_CASA - 0.01
    fuera = [(-0.9, z), (0.9, z), (0.9, 1.55), (0, 1.95), (-0.9, 1.55)]
    dentro = [(-0.82, z + 0.03), (0.82, z + 0.03), (0.82, 1.5), (0, 1.862), (-0.82, 1.5)]
    placa(g, [fuera, dentro], 0.5, PORCELANA, (0, 0.3, 0), "Paredes")
    placa(g, [dentro], 0.04, MARFIL, (0, 0.5, 0), "Pared del fondo", 0.008)
    vx, vz, w, h = 0.36, 1.35, 0.3, 0.2
    box(g, (vx, 0.468, vz), (2 * w + 0.09, 0.03, 2 * h + 0.08), PORCELANA, 0.01, name="Marco de ventana")
    box(g, (vx, 0.45, vz), (2 * w, 0.02, 2 * h), lit(AMBAR, 1.1), 0.005, name="Ventana")
    box(g, (vx, 0.436, vz), (0.03, 0.02, 2 * h), PORCELANA, 0.006)
    box(g, (vx, 0.436, vz), (2 * w, 0.02, 0.03), PORCELANA, 0.006)
    box(g, (vx, 0.42, vz - h - 0.05), (2 * w + 0.16, 0.1, 0.035), NOGAL_2, 0.01, name="Repisa")
    for s in (-1, 1):
        t = group("Faldón", g, (s * 0.47, 0.3, 1.775), (0, deg(s * 24), 0))
        box(t, Z, (1.06, 0.56, 0.055), NOCHE_3, 0.018)
        box(t, (0, -0.285, 0), (1.06, 0.02, 0.06), brass(), 0.006)
        for i in range(3):
            box(t, (s * (-0.3 + i * 0.3), 0, 0.03), (0.025, 0.55, 0.02), NOCHE_2, 0.006, name="Teja")
    m = group("Mesa", escena, (-1.32, -1.08, SUELO_CASA))
    box(m, (0, 0, 0.48), (0.84, 0.62, 0.04), NOGAL, 0.014)
    for sx in (-0.36, 0.36):
        for sy in (-0.25, 0.25):
            cyl(m, (sx, sy, 0.23), 0.02, 0.46, brass(), 0.005, n=16, top=0.028)
    cyl(m, (0.28, -0.2, 0.555), 0.05, 0.11, CELESTE, 0.014, n=28)
    ring(m, (0.335, -0.2, 0.555), 0.032, 0.01, CELESTE, rot=FRONT)
    # La silla, de lado: el respaldo queda a la izquierda.
    s = group("Silla", escena, (*VECINA, SUELO_CASA), (0, 0, pi / 2))
    box(s, (0, 0, 0.27), (0.4, 0.4, 0.04), VERDE, 0.015)
    for sx in (-0.16, 0.16):
        for sy in (-0.16, 0.16):
            cyl(s, (sx, sy, 0.125), 0.02, 0.25, NOGAL, 0.004, n=12)
        cyl(s, (sx, 0.225, 0.42), 0.018, 0.34, NOGAL, 0.004, (deg(-12), 0, 0), n=12)
    box(s, (0, 0.265, 0.52), (0.4, 0.035, 0.16), VERDE, 0.014, (deg(-12), 0, 0))


def vecina(escena):
    """La vecina, sentada de perfil. El tronco gira en la cadera; de él cuelgan cabeza y brazos."""
    g = group("Vecina", escena, (*VECINA, SUELO_CASA), (0, 0, pi / 2), TALLA)
    for s in (-1, 1):
        cyl(g, (s * 0.1, -0.16, 0.4), 0.085, 0.36, CARA, 0.04, FRONT, "Muslo", 32)
        cyl(g, (s * 0.1, -0.31, 0.22), 0.068, 0.4, CARA, 0.03, name="Pierna", n=32, top=0.08)
        box(g, (s * 0.1, -0.35, 0.035), (0.13, 0.24, 0.07), ink, 0.03, name="Zapato")
    t = group("Tronco", g, (0, 0, 0.4))
    cyl(t, (0, 0, 0.21), 0.21, 0.46, CHAQUETA, 0.08, top=0.17)
    box(t, (0, -0.19, 0.22), (0.018, 0.02, 0.3), brass(gold), 0.005, (deg(-5), 0, 0), "Cremallera")
    ring(t, (0, 0, 0.435), 0.105, 0.032, "#c97a1c")
    cyl(t, (0, 0, 0.46), 0.075, 0.12, PIEL, n=28)
    brazos = []
    for s in (-1, 1):
        b = group("Brazo", t, (s * 0.22, 0, 0.38))
        ball(b, Z, 0.085, CHAQUETA)
        cyl(b, (0, 0, -0.19), 0.058, 0.38, CHAQUETA, 0.025, n=32, top=0.075)
        ball(b, (0, 0, -0.42), 0.066, PIEL)
        brazos.append(b)
    c = group("Cabeza", t, (0, 0, 0.5))
    ball(c, (0, 0, 0.15), (0.195, 0.19, 0.205), PIEL, n=32)
    ball(c, (0, 0.045, 0.2), (0.215, 0.19, 0.195), MELENA, "Melena", 32)
    ball(c, (0, 0.12, 0.02), (0.2, 0.115, 0.25), MELENA, "Melena", 32)
    for s in (-1, 1):
        ball(c, (s * 0.165, 0.06, 0.05), (0.055, 0.1, 0.19), MELENA, "Mechón")
        ball(c, (s * 0.075, -0.168, 0.15), (0.021, 0.014, 0.029), ink, "Ojo", 16)
    ball(c, (0, -0.195, 0.1), (0.022, 0.026, 0.02), PIEL, "Nariz", 16)
    return t, c, brazos


def portatil(escena):
    """Portátil abatible. Devuelve la tapa y lo que enseña la pantalla: encendida, tres renglones y la respuesta."""
    g = group("Portátil", escena, PORTATIL, (0, 0, deg(GIRO_PORTATIL)))
    box(g, (0, 0, 0.016), (0.54, 0.36, 0.028), PORCELANA, 0.01)
    for i in range(3):
        box(g, (0, 0.09 - i * 0.055, 0.031), (0.44, 0.04, 0.006), CARA, 0.002, name="Teclas")
    box(g, (0, -0.115, 0.031), (0.15, 0.075, 0.004), NIEBLA, 0.001)
    cyl(g, (0, 0.175, 0.034), 0.014, 0.44, brass(), 0.003, (0, pi / 2, 0), "Bisagra", 16)
    t = group("Tapa", g, (0, 0.175, 0.052))
    box(t, (0, 0.004, 0.175), (0.54, 0.022, 0.35), PORCELANA, 0.01)
    box(t, (0, -0.009, 0.178), (0.49, 0.006, 0.3), ink, 0.002)
    encendida = group("Pantalla encendida", t, (0, -0.014, 0.178))
    box(encendida, Z, (0.49, 0.006, 0.3), lit("#2b7fc4", 0.8), 0.002)
    renglones = []
    for i, w in enumerate((0.3, 0.38, 0.22)):
        r = group("Renglón", t, (0, -0.02, 0.27 - i * 0.075))
        box(r, (-0.2 + w / 2, 0, 0), (w, 0.006, 0.042), lit(PORCELANA, 1.0), 0.002)
        renglones.append(r)
    llega = group("Dirección recibida", t, (0, -0.026, 0.178))
    box(llega, Z, (0.49, 0.006, 0.3), lit(PANTALLA, 0.6), 0.002)
    for i in range(4):
        cyl(llega, (-0.165 + i * 0.11, -0.006, 0), 0.044, 0.008, lit(AMBAR, 1.4), 0.002, FRONT, n=24)
    return t, encendida, renglones, llega


# El edificio, el gato y la noche ---------------------------------------------------------------------


def edificio(escena):
    """Edificio público pequeño y cerrado: columnas, frontón, ventanas apagadas y persiana echada. Y la farola."""
    g = group("Edificio", escena, (*EDIFICIO, S))
    box(g, (0, -0.1, 0.05), (1.5, 1.6, 0.1), NIEBLA, 0.02, name="Peldaño")
    box(g, (0, 0.03, 0.15), (1.42, 1.26, 0.1), PORCELANA, 0.02, name="Peldaño")
    box(g, (0, 0.17, 0.62), (1.24, 0.86, 0.86), PORCELANA, 0.03, name="Cuerpo")
    for s in (-1, 1):
        box(g, (s * 0.42, -0.262, 0.66), (0.22, 0.02, 0.42), PANTALLA, 0.01, name="Ventana apagada")
        box(g, (s * 0.42, -0.274, 0.66), (0.018, 0.012, 0.42), NIEBLA, 0.003)
        box(g, (s * 0.42, -0.28, 0.43), (0.28, 0.05, 0.03), NIEBLA, 0.008)
    box(g, (0, -0.262, 0.58), (0.44, 0.02, 0.76), CARA, 0.01, name="Hueco de la puerta")
    for i in range(9):
        box(g, (0, -0.282, 0.245 + i * 0.079), (0.4, 0.03, 0.066), rims, 0.014, name="Lama")
    box(g, (0, -0.3, 0.215), (0.42, 0.045, 0.035), brass(), 0.01)
    ball(g, (0, -0.325, 0.215), 0.026, brass(), n=16)
    for x in (-0.6, -0.26, 0.26, 0.6):
        cyl(g, (x, -0.46, 0.61), 0.062, 0.76, PORCELANA, 0.01, n=32, top=0.052)
        for z in (0.22, 1.0):
            box(g, (x, -0.46, z), (0.17, 0.17, 0.045), NIEBLA, 0.012, name="Basa")
    box(g, (0, 0.03, 1.08), (1.42, 1.18, 0.12), PORCELANA, 0.02, name="Arquitrabe")
    placa(g, [[(-0.76, 1.14), (0.76, 1.14), (0, 1.39)]], 1.22, NOCHE_3, (0, 0.03, 0), "Frontón")
    placa(g, [[(-0.52, 1.17), (0.52, 1.17), (0, 1.34)]], 0.03, PORCELANA, (0, -0.592, 0), "Tímpano", 0.006)
    cyl(g, (0, -0.612, 1.235), 0.05, 0.02, brass(), 0.005, FRONT, "Medallón", 28)

    f = group("Farola", escena, (2.62, -1.12, S))
    cyl(f, (0, 0, 0.03), 0.11, 0.06, CARA, 0.018, n=32)
    cyl(f, (0, 0, 0.62), 0.028, 1.2, CARA, 0.006, n=20)
    line(f, [(0, 0, 1.2), (-0.02, 0, 1.36), (-0.12, 0, 1.4), (-0.2, 0, 1.34)], 0.02, CARA, soft=True)
    cyl(f, (-0.2, 0, 1.3), 0.12, 0.07, CARA, 0.014, n=32, top=0.03)
    ball(f, (-0.2, 0, 1.24), 0.07, lit(LUNA, 0.7), n=24)


def gato(escena):
    """El gato, enroscado en el primer peldaño. Devuelve la cabeza, la cola y los ojos (cerrados y abiertos)."""
    g = group("Gato", escena, GATO_POS, Z, 1.2)
    ball(g, (0.04, 0.02, 0.1), (0.21, 0.125, 0.105), GATO, "Lomo", 32)
    ball(g, (0.14, 0, 0.09), (0.12, 0.12, 0.095), GATO, "Anca", 28)
    for i in range(3):
        ball(g, (i * 0.075, 0.015, 0.135), (0.018, 0.112, 0.082), GATO_2, "Raya", 20)
    for y in (-0.1, -0.03):
        ball(g, (-0.16, y, 0.03), (0.09, 0.035, 0.03), PORCELANA, "Pata", 16)
    cola = group("Cola", g, (0.22, -0.02, 0.05))
    line(cola, [(0, 0, 0), (0.05, -0.08, -0.01), (-0.03, -0.13, -0.01), (-0.16, -0.135, 0)], 0.034, GATO_2, soft=True)
    c = group("Cabeza del gato", g)
    ball(c, (0, 0.02, 0), (0.115, 0.1, 0.095), GATO, n=32)
    ball(c, (0, -0.07, -0.03), (0.05, 0.04, 0.035), PORCELANA, "Hocico", 20)
    ball(c, (0, -0.108, -0.015), (0.014, 0.01, 0.01), "#d9a08a", "Nariz", 12)
    for s in (-1, 1):
        cyl(c, (s * 0.066, 0.02, 0.095), 0.046, 0.09, GATO, 0.004, (0, deg(s * 12), 0), "Oreja", 4, top=0.004)
    cerrados, abiertos = group("Ojos cerrados", c), group("Ojos abiertos", c)
    for s in (-1, 1):
        box(cerrados, (s * 0.048, -0.077, 0.012), (0.04, 0.012, 0.009), NIEBLA, 0.003, (0, deg(s * 14), 0))
        ball(abiertos, (s * 0.048, -0.075, 0.016), (0.025, 0.016, 0.027), lit(AMBAR, 1.0), n=16)
        ball(abiertos, (s * 0.048, -0.09, 0.018), (0.008, 0.005, 0.02), ink, n=12)
    return c, cola, cerrados, abiertos


def noche(escena):
    """Telón de teatro con luna, estrellas y una ciudad en relieve; delante, losas y una jardinera. Devuelve la mata."""
    y = 1.5
    contorno = redondeado(-2.62, 2.62, S - 0.02, 3.56, 1.05)
    placa(escena, [contorno], 0.08, NOCHE, (0, y, 0), "Telón", 0.02)
    line(escena, [(x, y - 0.045, z) for x, z in contorno[1:] + contorno[:1]], 0.022, brass(), "Canto del telón")
    for x, w, h in ((-2.32, 0.5, 1.5), (-1.86, 0.4, 2.0), (-1.4, 0.5, 1.1), (1.4, 0.46, 0.95),
                    (1.88, 0.42, 1.75), (2.32, 0.48, 1.25)):
        box(escena, (x, y - 0.09, S + h / 2), (w, 0.12, h), NOCHE_2, 0.02, name="Torre")
        for k in range(3 if h > 1.2 else 0):
            box(escena, (x + (-0.1, 0.1, 0)[k], y - 0.155, S + h - 0.17 - k * 0.2), (0.07, 0.01, 0.09), NOCHE_3, 0.003,
                name="Ventana apagada")
    r = 0.27
    borde = [(r * cos(deg(a)), r * sin(deg(a))) for a in range(-110, 111, 10)]
    hueco = [(-0.092 + 0.63 * r * cos(deg(a)), 0.94 * r * sin(deg(a))) for a in range(90, -91, -10)]
    placa(escena, [borde + hueco], 0.05, lit(LUNA, 0.9), (2.2, y - 0.09, 2.78), "Luna", 0)
    for x, z, k in ((-2.3, 2.75, 1), (-2.05, 3.1, 0.7), (-2.42, 2.25, 0.7), (-2.12, 2.5, 0.6), (2.42, 2.2, 0.7),
                    (2.05, 2.32, 1), (2.0, 3.16, 0.7)):
        ball(escena, (x, y - 0.06, z), 0.03 * k, lit(LUNA, 1.1), "Estrella", 12)
    for i in range(5):  # camino entre las dos puertas
        box(escena, (-0.55 + i * 0.29, -1.72 - 0.05 * (i % 2), S + 0.012), (0.24, 0.3, 0.024), NIEBLA, 0.008,
            (0, 0, deg((-4, 3, -2, 5, -3)[i])), "Losa")
    j = group("Jardinera", escena, (0.05, -0.75, S))
    cyl(j, (0, 0, 0.14), 0.17, 0.28, CELESTE, 0.03, n=40, top=0.22)
    cyl(j, (0, 0, 0.27), 0.235, 0.05, PORCELANA, 0.014, n=40)
    mata = group("Mata", j, (0, 0, 0.29))
    for i, (giro, abre, alto) in enumerate(((20, 14, 0.4), (95, 42, 0.32), (170, 34, 0.36), (240, 46, 0.3),
                                            (300, 30, 0.38), (350, 58, 0.28))):
        rama = group("Rama", mata, Z, (0, deg(abre), deg(giro)))
        cyl(rama, (0, 0, alto * 0.45), 0.012, alto * 0.9, VERDE, 0.003, n=10)
        ball(rama, (0, 0, alto), (0.035, 0.085, 0.14), VERDE if i % 2 else VERDE_2, "Hoja", 20)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    clave = Claves()
    base(parent, 3.1, accent=AMBAR)
    escena = group("Escena", parent, Z, (0, 0, deg(CAMERA[2])))
    mata = noche(escena)
    tablero, hojas, luces = panel(escena)
    casa(escena)
    tronco, cabeza, (cerca, lejos) = vecina(escena)
    tapa, encendida, renglones, llega = portatil(escena)
    edificio(escena)
    morro, cola, cerrados, abiertos = gato(escena)

    # La bola y su estela: dos bolas menores que repiten el camino una y dos poses después.
    camino = recorrido()
    bola = group("Bola de luz", escena)
    ball(bola, Z, 0.115, lit(AMBAR, 2.0), n=32)
    ring(bola, Z, 0.155, 0.013, lit(LUNA, 1.2), rot=FRONT)
    clave(bola, "location", *camino.items())
    clave(bola, "scale", (1, HIDE), (12, 0.6), (13, 1.25), (14, 1), (93, 1), (94, 0.92), (95, 0.78), (96, 0.72),
          (97, 1.2), (98, 1.1), (99, 1), (129, 1.3), (130, HIDE))
    for retraso, radio in ((1, 0.085), (2, 0.055)):
        estela = group("Estela", escena)
        ball(estela, Z, radio, lit(AMBAR, 1.2), n=20)
        clave(estela, "location", *[(f, camino[max(1, f - retraso)]) for f in camino])
        clave.visible(estela, (13, 129))

    def giro(ob, alza):
        """0 es el brazo colgando y 90, horizontal hacia delante. Las manos se juntan un poco."""
        return -alza, 0, 12 if ob is cerca else -12

    def brazo(ob, inicio, fin, desde, hasta, **fases):
        clave.gira(ob, inicio, fin, giro(ob, desde), giro(ob, hasta), **fases)

    def teclea(ob, *filas):
        clave(ob, "rotation_euler", *[(f, tuple(deg(a) for a in giro(ob, alza))) for f, alza in filas])

    def vuelca(cual, sueltas):
        """Las aletas caen en cadena, cada una con su rebote."""
        for par, f0 in zip(hojas, sueltas):
            clave(par[cual], "rotation_euler", *[(f0 + k, (deg(a), 0, 0)) for k, a in enumerate(CAIDA)])

    # ---- abre [1, 44]: abre el portátil, teclea y las aletas dicen el nombre ----
    clave.gira(tronco, 1, 10, (-3, 0, 0), (9, 0, 0), previo=0.4, pasa=0.15)
    clave.gira(cabeza, 1, 9, (4, 0, -26), (12, 0, -20), previo=0.3, pasa=0.1)
    clave.gira(tapa, 3, 11, (CERRADA, 0, 0), (ABIERTA, 0, 0), previo=0, pasa=0.08)
    brazo(cerca, 2, 8, 70, 98, previo=0, pasa=0.05)
    brazo(cerca, 8, 11, 98, 84, previo=0, pasa=0)
    clave.visible(encendida, (9, FIN))
    teclea(lejos, (1, 74), (11, 80), (12, 74), (13, 82), (14, 82), (15, 74), (16, 82), (17, 76))
    teclea(cerca, (12, 84), (13, 75), (14, 75), (15, 84), (16, 75), (17, 77))
    for r, f in zip(renglones, (12, 14, 16)):
        clave.visible(r, (f, 128))
    clave.gira(cabeza, 13, 20, (12, 0, -20), (-20, 0, -12), previo=0, pasa=0.1)  # sigue la bola con la vista
    clave.gira(tronco, 14, 22, (9, 0, 0), (-3, 0, 0), previo=0, pasa=0.1)
    vuelca(0, salidas(22, 3))
    clave.gira(cabeza, 24, 38, (-20, 0, -12), (-16, 0, -2), previo=0, pasa=0)
    clave.tiembla(mata, 27, 40, (4, 6, 0))

    # ---- traduce [45, 92]: pulsa, las aletas dan la dirección y se enciende el marco ----
    brazo(cerca, 45, 50, 77, 112, previo=0.1, pasa=0.08)
    brazo(cerca, 50, 54, 112, 77, previo=0, pasa=0)
    clave.gira(tronco, 46, 54, (-3, 0, 0), (7, 0, 0), previo=0.3, pasa=0.15)
    clave.gira(cabeza, 47, 55, (-16, 0, -2), (-18, 0, -14), previo=0, pasa=0)
    vuelca(1, salidas(55, 4))
    clave.gira(cabeza, 57, 72, (-18, 0, -14), (-14, 0, -2), previo=0, pasa=0)
    clave.tiembla(mata, 60, 76, (4, 6, 0))
    for t, f in zip(luces, cadena(4, 78, 2)):
        clave.visible(t, (f, FIN))
    clave.tiembla(tablero, 77, 86, (1.8, 0, 0))
    clave.gira(tronco, 77, 87, (7, 0, 0), (-13, 0, 0), previo=0.12, pasa=0.14)
    clave.gira(cabeza, 77, 87, (-14, 0, -2), (-6, 0, -24), previo=0, pasa=0.15)
    brazo(cerca, 77, 87, 77, 128, previo=0.08, pasa=0.14)
    brazo(lejos, 78, 87, 76, 122, previo=0.08, pasa=0.14)

    # ---- duerme [93, 136]: la bola pasa sobre el edificio dormido y llega al portátil ----
    clave.tiembla(tablero, 96, 104, (1.5, 0, 0))
    brazo(cerca, 95, 104, 128, 82)
    brazo(lejos, 96, 105, 122, 80)
    clave.gira(tronco, 95, 104, (-13, 0, 0), (-3, 0, 0))
    clave.gira(cabeza, 97, 105, (-6, 0, -24), (-10, 0, -14), previo=0, pasa=0)
    # El gato: la cabeza en las patas, arriba siguiendo la luz de derecha a izquierda y otra vez abajo.
    abajo, arriba = (-0.21, -0.07, 0.105), (-0.17, -0.05, 0.25)
    clave(morro, "location", *valores_gesto(106, 111, abajo, arriba, 0.1, 0.12))
    clave(morro, "location", *valores_gesto(114, 119, arriba, abajo, 0, 0))
    clave.gira(morro, 106, 111, (16, 0, -38), (-30, 0, 8), pasa=0.1)
    clave.gira(morro, 111, 114, (-30, 0, 8), (-30, 0, -34), previo=0, pasa=0)
    clave.gira(morro, 114, 119, (-30, 0, -34), (16, 0, -38), previo=0, pasa=0)
    clave.visible(abiertos, (108, 115))
    clave.visible(cerrados, (1, 107), (116, FIN))
    clave.tiembla(cola, 107, 118, (0, 0, 26))
    # La luz llega: el portátil da un respingo y ella levanta las manos.
    clave.gira(cabeza, 120, 129, (-10, 0, -14), (10, 0, -22), previo=0, pasa=0)
    clave.gira(tronco, 121, 129, (-3, 0, 0), (6, 0, 0))
    clave.tiembla(tapa, 129, 134, (7, 0, 0), (ABIERTA, 0, 0))
    clave.visible(llega, (129, FIN))
    brazo(cerca, 128, 134, 82, 136, pasa=0.15)
    brazo(lejos, 128, 134, 80, 130, pasa=0.15)

    clave.aplica()
    return dict(ACCIONES)
