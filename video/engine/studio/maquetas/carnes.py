"""El club y sus carnés: dos socios pueden llamarse igual, pero cada número es de uno solo y no vuelve a salir.

Un mostrador burdeos y crema con dos carnés gigantes de pie: el mismo retrato abstracto y los mismos renglones de
nombre, y abajo una fila de seis muescas doradas, distinta en cada uno (el número). Entre los dos, detrás, el libro de
registro abierto, con una hoja por carné, su misma fila de muescas y una tapa de latón colgando debajo. Detrás del
segundo carné, la máquina que troquela. A la derecha, un socio con jersey crema y maleta. No hay letras ni cifras.

- `club`: los dos carnés suben de sus ranuras y se plantan; los renglones se escriben iguales; las muescas suben una a
  una, a la vez en los carnés y en el libro, y quedan distintas.
- `baja`: el segundo carné se dobla hacia atrás y cae por su ranura; el socio se va. En el libro, una barra coral
  golpea sobre su fila de muescas y la tapa de latón sube, la cierra y se remacha.
- `vuelve`: (corte) el socio regresa sonriente; la máquina baja, troquela un carné con el mismo retrato y nombre y otras
  muescas, y lo lanza a la ranura. El carné da la vuelta: sus dos bolsillos (grupos y permisos) están vacíos.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  club    1 suben los dos carnés, en cadena (se plantan en 11 y 13)                         reposo 13-14
         14 se escriben a la vez los renglones de nombre de los dos                         reposo 19-20
         20 suben las seis muescas de cada carné y del libro; el socio saluda               reposo 29-32
  baja   33 el segundo carné se dobla y cae a la ranura (golpea en 44); el socio se marcha   reposo 48
         48 la barra coral golpea la fila del libro (en 52)                                 reposo 55
         55 la tapa de latón sube y la cierra (golpea en 58); se remacha                    reposo 61-64
  vuelve 65 el socio vuelve andando y saluda                                                reposo 74-75
         75 la máquina troquela (golpea en 79) y lanza el carné nuevo (se planta en 88)      reposo 91
         91 el carné da la vuelta: bolsillos vacíos; el socio se rasca la cabeza             reposo 98-102
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena, golpe, valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (6.2, 1.4, 6, 12)
ACCIONES = dict(club=[1, 32], baja=[33, 64], vuelve=[65, 102])
# Los carnés pasados de largo, el saludo, el doblez a medias, la tapa de canto, la máquina arriba, el carné en el aire
# y a media vuelta.
EXTREMOS = [8, 10, 26, 37, 57, 77, 86, 94]
# Los carnés, plantados; las muescas, arriba; los renglones, escritos; la tapa, cerrada; el socio, de vuelta; los
# bolsillos, de cara. `carne2` y `muescas2` señalan el segundo carné entre 13 y 33; en 90 y 91 está ahí el nuevo.
LATE_ANCHORS = {"carne1": 13, "carne2": 13, "muescas1": 29, "muescas2": 29, "club": 19, "baja": 61, "vuelve": 74,
                "bolsillos": 98}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "carne1": (-1.65, -0.42, 2.38),  # retrato del primer carné (13-102)
    "carne2": (1.35, -0.42, 2.38),  # retrato del segundo (13-33); el del nuevo, en 90 y 91
    "muescas1": (-1.65, -0.4, 1.43),  # su número (29-102)
    "muescas2": (1.35, -0.4, 1.43),  # el del segundo (29-33); el del nuevo, en 90 y 91
    "libro": (-0.605, 0.584, 2.4359),  # hoja del primer carné (siempre)
    "bolsillos": (1.35, -0.42, 1.95),  # entre los dos bolsillos vacíos (98-102)
    "club": (-1.65, -0.38, 1.78),  # renglones de nombre del primero (19-102)
    "baja": (0.135, 0.3629, 1.8286),  # la fila tachada y cerrada en el libro (61-102)
    "vuelve": (2.5, -0.89, 1.67),  # cara del socio, de vuelta (74-102)
    "foco": (-0.15, -0.3, 1.75),  # centro del mostrador
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["vuelve"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
UNO = (1, 1, 1)
NADA = (HIDE,) * 3

BURDEOS, BURDEOS_2, BURDEOS_3 = "#7d1f38", "#97304b", "#4a0f20"
CREMA, MARFIL, MARMOL = "#f3e3c3", "#f8efda", "#efe4d2"
NOMBRE = "#ffe9bd"
DORADO = "#f2b957"
PIEL, PELO = "#e0a67c", "#5a3a28"
PANTALON, CUERO, CUERO_2 = "#6d5a4b", "#a8683f", "#5f3519"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# El número de cada carné: altura de sus seis muescas, de 0 a 1.
NUMEROS = ((0.3, 0.55, 0.8, 1.0, 0.6, 0.25), (1.0, 0.35, 0.75, 0.25, 0.9, 0.5), (0.5, 1.0, 0.25, 0.85, 0.3, 0.95))
TAPA = 1.15  # tablero del mostrador
YC = -0.3  # plano de los carnés
CARNES = (-1.65, 1.35)
ANCHO, ALTO, MITAD = 1.2, 1.6, 0.8
LIBRO, INCLINA = (-0.235, 0.42, 1.52), -12.0
HOJAS = (-0.37, 0.37)
FILA_Z = 0.29  # centro de la fila de muescas en la hoja
BISAGRA = (-0.05, 0.09)  # de cada tapa (y, z) en el libro
MAQUINA = (1.35, 1.0)
MESA, CABEZAL = 1.58, 2.62  # tablero de la máquina y altura de reposo de la prensa
SOCIO, LEJOS = (2.55, -0.65), (2.47, 0.84)
ESCALA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43


# Movimiento, sin Blender -----------------------------------------------------------------------------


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


def tramos(reposo, *listas):
    """Función de la pose hecha con los valores de `gestos`: entre dos gestos se queda en el último valor."""
    v = dict(par for lista in listas for par in lista)
    fijo, actual = {}, reposo
    for f in range(1, FIN + 1):
        actual = v.get(f, actual)
        fijo[f] = actual
    return fijo.__getitem__


def entre(*tramos_):
    """Escala 1 dentro de los intervalos [(primera, última)] y oculto fuera."""
    return lambda f: UNO if any(a <= f <= b for a, b in tramos_) else NADA


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: tuple(round(c, 6) for c in valor(f)) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def tiembla(ob, eje, *golpes):
    """Temblores [(inicio, fin, grados)] alrededor del reposo, en un eje."""
    giro = tramos(0, *(valores_sacude(*g) for g in golpes))
    graba(ob, "rotation_euler", lambda f: tuple(deg(giro(f)) if i == eje else 0 for i in range(3)))


def en_libro(p):
    """Un punto del libro en el mundo."""
    c, s = cos(deg(INCLINA)), sin(deg(INCLINA))
    return LIBRO[0] + p[0], LIBRO[1] + p[1] * c - p[2] * s, LIBRO[2] + p[1] * s + p[2] * c


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    a, b = CARNES
    mundo = dict(
        carne1=(a, YC - 0.12, TAPA + 1.23),
        carne2=(b, YC - 0.12, TAPA + 1.23),
        muescas1=(a, YC - 0.1, TAPA + 0.28),
        muescas2=(b, YC - 0.1, TAPA + 0.28),
        libro=en_libro((HOJAS[0], -0.03, 0.93)),
        bolsillos=(b, YC - 0.12, TAPA + 0.8),
        club=(a, YC - 0.08, TAPA + 0.63),
        baja=en_libro((HOJAS[1], -0.12, FILA_Z)),
        vuelve=(SOCIO[0] - 0.05, SOCIO[1] - 0.24, S + 1.1 * ESCALA),
        foco=(-0.15, -0.3, 1.75),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in mundo.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Carnés ----------------------------------------------------------------------------------------------


def muescas(par, numero, x, y, z, paso, ancho, alto):
    """La fila de seis muescas doradas, con el origen de cada una en su base. Devuelve sus grupos."""
    color, salida = lit(DORADO, 0.45), []
    for i, h in enumerate(numero):
        g = group("Muesca", par, (x + (i - 2.5) * paso, y, z))
        box(g, (0, 0, h * alto / 2), (ancho, 0.045, h * alto), color, 0.012)
        salida.append(g)
    return salida


def retrato(par, y, z, r):
    """Círculo claro con cabeza y hombros."""
    cyl(par, (0, y, z), r, 0.03, CREMA, 0.008, FRONT, n=48)
    ring(par, (0, y - 0.012, z), r, 0.055 * r + 0.004, brass(), rot=FRONT)
    ball(par, (0, y - 0.02, z + 0.26 * r), (0.31 * r, 0.03, 0.35 * r), BURDEOS_2, n=24)
    ball(par, (0, y - 0.02, z - 0.47 * r), (0.6 * r, 0.03, 0.36 * r), BURDEOS_2, n=24)


def hacer_carne(par, numero):
    """Un carné de pie, con el origen en el centro de su base. Todos salen de aquí: solo cambian las muescas.
    Devuelve la mitad de arriba (gira en el doblez), los renglones encendidos y las muescas."""
    arriba = group("Mitad de arriba", par, (0, 0.05, MITAD))
    for g, y in ((par, 0.0), (arriba, -0.05)):
        box(g, (0, y, MITAD / 2), (ANCHO, 0.1, MITAD - 0.006), BURDEOS, 0.025)
        for s in (-1, 1):  # canto dorado
            box(g, (s * (ANCHO / 2 + 0.012), y, MITAD / 2), (0.045, 0.118, MITAD - 0.004), brass(), 0.012)
    box(arriba, (0, -0.05, MITAD), (ANCHO + 0.068, 0.118, 0.05), brass(), 0.014)
    retrato(arriba, -0.11, 0.42, 0.31)
    for s in (-1, 1):
        cyl(arriba, (s * 0.49, -0.105, 0.68), 0.035, 0.02, brass(), 0.006, FRONT, n=20)
    # Renglones de nombre: el hueco oscuro y, encima, la tinta clara que se escribe desde la izquierda.
    tinta = []
    for z, w in ((0.7, 0.92), (0.59, 0.6)):
        box(par, (-0.46 + w / 2, -0.05, z), (w, 0.02, 0.065), BURDEOS_3, 0.008)
        g = group("Renglón", par, (-0.46, -0.063, z))
        box(g, (w / 2, 0, 0), (w, 0.022, 0.065), lit(NOMBRE, 0.8), 0.009)
        tinta.append(g)
    box(par, (0, -0.05, 0.28), (1.06, 0.03, 0.44), BURDEOS_3, 0.014)
    box(par, (0, -0.07, 0.075), (1.06, 0.04, 0.03), brass(), 0.01)
    return arriba, tinta, muescas(par, numero, 0, -0.075, 0.09, 0.165, 0.105, 0.38)


def trazos(par, ancho, alto, y, z, nx, nz, color):
    """Contorno rectangular de trazos en el plano de la cara."""
    px, pz = ancho / nx, alto / nz
    for s in (-1, 1):
        for i in range(nx):
            box(par, ((i + 0.5 - nx / 2) * px, y, z + s * alto / 2), (px * 0.58, 0.016, 0.026), color, 0.006)
        for i in range(nz):
            box(par, (s * ancho / 2, y, z + (i + 0.5 - nz / 2) * pz), (0.026, 0.016, pz * 0.58), color, 0.006)


def hacer_dorso(carne):
    """Dorso del carné nuevo: dos bolsillos oscuros y vacíos, con el contorno de lo que falta. El de arriba lleva la
    insignia de grupo (tres cabezas) y el de abajo la de permisos (una llave)."""
    d = group("Dorso", carne, (0, 0.05, 0), (0, 0, pi))
    claro = lit(CREMA, 0.55)
    for z, permisos in ((1.17, False), (0.43, True)):
        box(d, (0, -0.006, z), (1.04, 0.02, 0.62), brass(), 0.008)
        box(d, (0, -0.014, z), (0.98, 0.022, 0.56), BURDEOS_3, 0.008)
        trazos(d, 0.8, 0.36, -0.032, z + 0.06, 5, 2, claro)
        box(d, (0, -0.05, z - 0.225), (1.04, 0.07, 0.19), BURDEOS_2, 0.022)  # solapa de tela
        box(d, (0, -0.056, z - 0.125), (1.05, 0.075, 0.03), brass(), 0.01)
        cyl(d, (0, -0.092, z - 0.2), 0.145, 0.03, CREMA, 0.008, FRONT, n=36)
        if permisos:
            ring(d, (-0.05, -0.112, z - 0.2), 0.04, 0.015, BURDEOS, rot=FRONT)
            box(d, (0.042, -0.112, z - 0.2), (0.12, 0.014, 0.028), BURDEOS, 0.005)
            box(d, (0.082, -0.112, z - 0.23), (0.026, 0.014, 0.05), BURDEOS, 0.005)
        else:
            for x, dz in ((-0.062, -0.022), (0.062, -0.022), (0, 0.035)):
                ball(d, (x, -0.108, z - 0.2 + dz), (0.037, 0.014, 0.041), BURDEOS, n=14)


# Escenario -------------------------------------------------------------------------------------------


def hacer_mostrador(par):
    """Mostrador burdeos con tablero de mármol, molduras y barra de latón. Devuelve el timbre."""
    x, w = -0.16, 4.38
    box(par, (x, -0.31, 0.72), (w, 0.84, 0.76), BURDEOS_2, 0.04)
    box(par, (x, -0.31, 0.39), (w + 0.06, 0.9, 0.08), BURDEOS_3, 0.02)
    box(par, (x, -0.31, TAPA - 0.04), (w + 0.1, 0.96, 0.08), MARMOL, 0.03)
    box(par, (x, -0.735, 1.045), (w + 0.02, 0.03, 0.035), brass(), 0.01)
    paso = w / 4
    for i in range(4):
        px = x + (i - 1.5) * paso
        box(par, (px, -0.733, 0.74), (paso - 0.12, 0.025, 0.5), brass(), 0.01)
        box(par, (px, -0.742, 0.74), (paso - 0.17, 0.03, 0.45), BURDEOS, 0.014)
        cyl(par, (px, -0.76, 0.76), 0.1, 0.02, brass(), 0.006, FRONT, n=6)
    cyl(par, (x, -0.86, 0.52), 0.028, w - 0.1, brass(), 0.008, (0, pi / 2, 0), n=20)
    for i in range(3):
        cyl(par, (x + (i - 1) * 1.9, -0.8, 0.52), 0.02, 0.14, brass(), 0.004, FRONT, n=14)
    for cx in CARNES:  # ranuras con embocadura
        box(par, (cx, YC + 0.06, TAPA + 0.012), (1.42, 0.42, 0.05), brass(), 0.016)
        box(par, (cx, YC + 0.06, TAPA + 0.034), (1.32, 0.34, 0.014), ink, 0.005)
    timbre = group("Timbre", par, (-0.42, -0.5, TAPA))
    cyl(timbre, (0, 0, 0.02), 0.15, 0.04, BURDEOS_3, 0.012, n=36)
    ball(timbre, (0, 0, 0.045), (0.125, 0.125, 0.1), brass(), n=28)
    ball(timbre, (0, 0, 0.16), 0.026, brass(rims), n=14)
    # Tintero con pluma, al otro lado.
    box(par, (0.12, -0.5, TAPA + 0.045), (0.2, 0.16, 0.09), BURDEOS_3, 0.025)
    cyl(par, (0.17, -0.5, TAPA + 0.24), 0.012, 0.36, MARFIL, 0.003, (0, deg(20), 0), n=10, top=0.03)
    return timbre


def hacer_libro(escena):
    """Libro de registro en su atril. Devuelve el libro, sus dos filas de muescas y sus dos tapas."""
    x, y, _ = LIBRO
    box(escena, (x, y + 0.2, 0.9), (0.9, 0.3, 1.1), BURDEOS, 0.03)
    box(escena, (x, y + 0.03, 1.3), (1.3, 0.05, 0.4), BURDEOS_3, 0.015)
    g = group("Libro", escena, LIBRO, (deg(INCLINA), 0, 0))
    r = group("Libro que tiembla", g)
    box(r, (0, 0.075, 0.61), (1.56, 0.05, 1.28), BURDEOS, 0.022)
    box(r, (0, 0.03, -0.015), (1.56, 0.14, 0.04), brass(), 0.012)
    for s in (-1, 1):
        box(r, (s * 0.755, 0.045, 1.225), (0.09, 0.075, 0.09), brass(), 0.014)
    filas, tapas = [], []
    for hx, numero in zip(HOJAS, NUMEROS):
        for k in range(2):  # el taco de hojas
            box(r, (hx * (1 + 0.02 * k), 0.012 + 0.024 * k, 0.61), (0.715, 0.022, 1.18 + 0.02 * k), MARFIL, 0.006)
        p = group("Ficha en el libro", r, (hx, 0, 0))
        retrato(p, -0.005, 0.93, 0.19)
        for zz, w in ((0.66, 0.5), (0.58, 0.33)):
            box(p, (-0.25 + w / 2, 0, zz), (w, 0.014, 0.036), BURDEOS_2, 0.005)
        box(p, (0, 0, FILA_Z), (0.65, 0.02, 0.37), BURDEOS_3, 0.01)
        filas.append(muescas(p, numero, 0, -0.022, 0.12, 0.1, 0.064, 0.32))
        # Tapa que cuelga de su bisagra. Su dorso, que solo se ve al cerrarse, lleva la tachadura en coral.
        t = group("Tapa", r, (hx, *BISAGRA))
        cyl(t, Z, 0.02, 0.66, brass(rims), 0.005, (0, pi / 2, 0), n=16)
        box(t, (0, 0.045, -0.2), (0.67, 0.032, 0.39), brass(), 0.012)
        box(t, (0, 0.064, -0.2), (0.57, 0.016, 0.075), lit(coral, 0.7), 0.007, (0, deg(24), 0))
        tapas.append(t)
    box(r, (0, -0.002, 0.61), (0.03, 0.03, 1.18), BURDEOS_3, 0.01)
    line(r, [(0.02, -0.02, 1.2), (0.035, -0.03, 0.7), (0.0, -0.03, 0.2)], 0.012, DORADO, soft=True)  # cinta
    return r, filas, tapas


def hacer_maquina(escena):
    """Troqueladora: bancada de porcelana, dos columnas, cabezal con volante y prensa. Devuelve la que tiembla, la
    prensa, el volante y la lámina en blanco."""
    fuera = group("Máquina", escena, (*MAQUINA, S))
    g = group("Máquina que tiembla", fuera)
    alto = MESA - S
    box(g, (0, 0, alto / 2 - 0.04), (1.3, 0.72, alto - 0.08), PORCELANA, 0.05)
    box(g, (0, 0, alto - 0.04), (1.42, 0.8, 0.08), BURDEOS_2, 0.025)
    for s in (-1, 1):
        cyl(g, (s * 0.57, 0, alto + 0.68), 0.055, 1.38, brass(), 0.012, n=24)
        for zz in (0.04, 1.33):
            cyl(g, (s * 0.57, 0, alto + zz), 0.09, 0.07, brass(rims), 0.012, n=24)
    box(g, (0, 0.02, 2.72), (1.46, 0.6, 0.3), BURDEOS_2, 0.05)
    box(g, (0, -0.285, 2.72), (1.36, 0.03, 0.2), PORCELANA, 0.014)
    for s in (-1, 1):
        cyl(g, (s * 0.58, -0.306, 2.72), 0.028, 0.02, brass(), 0.005, FRONT, n=16)
    v = group("Volante", g, (0, -0.35, 2.86))
    ring(v, Z, 0.3, 0.035, brass(), rot=FRONT)
    cyl(v, Z, 0.07, 0.09, BURDEOS_3, 0.012, FRONT, n=24)
    for a in (90, 210, 330):
        box(v, (0.15 * cos(deg(a)), 0, 0.15 * sin(deg(a))), (0.26, 0.035, 0.04), brass(), 0.01, (0, -deg(a), 0))
    ball(v, (0, -0.06, 0.3), 0.05, CREMA, n=16)
    p = group("Prensa", g, (0, 0, CABEZAL - S))
    box(p, (0, 0, 0.08), (1.26, 0.46, 0.16), CARA, 0.03)
    box(p, (0, -0.235, 0.08), (1.1, 0.02, 0.045), brass(), 0.008)
    for i in range(6):  # los seis punzones
        cyl(p, ((i - 2.5) * 0.16, -0.05, -0.03), 0.035, 0.08, brass(), 0.008, n=16)
    lamina = group("Lámina en blanco", g, (0, -0.05, alto))
    box(lamina, (0, 0, 0.03), (0.84, 0.36, 0.05), BURDEOS, 0.012)
    box(lamina, (0, 0, 0.03), (0.88, 0.4, 0.028), brass(), 0.008)
    return g, p, v, lamina


def hacer_planta(escena):
    m = group("Planta", escena, (-2.62, 0.62, S))
    cyl(m, (0, 0, 0.28), 0.19, 0.56, PORCELANA, 0.03, top=0.25)
    ring(m, (0, 0, 0.44), 0.238, 0.016, brass())
    cyl(m, (0, 0, 0.55), 0.21, 0.02, CUERO_2, 0.004)
    mata = group("Mata", m, (0, 0, 0.55))
    for i, (giro, incl, alto) in enumerate(((10, 10, 1.25), (80, 20, 0.95), (160, 12, 1.05), (235, 24, 0.8),
                                            (300, 22, 0.9), (30, 34, 0.55))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.11, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# El socio --------------------------------------------------------------------------------------------
# Una mano lleva la maleta; la otra va a puntos del cuerpo, y el brazo apunta hacia ella y se estira lo justo.

ANDA = ((36, 46), (65, 73))
CAMINO = pista((1, SOCIO), (36, SOCIO), (46, LEJOS), (65, LEJOS), (73, SOCIO))
RUMBO = pista((1, -18), (33, -18), (34, -12), (38, -180), (64, -180), (65, -15), (69, -5), (74, -14), (91, -14),
              (95, -22))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
CABEZA = pista((1, (0, 0, -14)), (6, (-12, 0, -22)), (12, (4, 0, -14)), (13, (0, 0, -14)), (20, (0, 0, -14)),
               (24, (-10, 8, -4)), (29, (0, 0, -12)), (33, (0, 0, -12)), (36, (14, 0, -20)), (40, (0, 0, 0)),
               (64, (0, 0, 0)), (65, (-6, 0, 0)), (70, (-6, 0, 0)), (74, (0, 0, -8)), (75, (0, 0, -8)),
               (78, (-12, 0, -40)), (80, (8, 0, -40)), (85, (-10, 0, -36)), (90, (0, 0, -20)), (91, (0, 0, -20)),
               (94, (10, 0, -26)), (98, (2, 20, 0)))
CAIDA, ALTA, SALUDA = (-0.3, -0.1, 0.47), (-0.5, -0.16, 1.2), (-0.5, -0.2, 1.1)
MANO = pista((1, CAIDA), (20, CAIDA), (22, (-0.3, -0.04, 0.45)), (26, ALTA), (29, SALUDA), (32, SALUDA), (33, CAIDA),
             (68, CAIDA), (72, ALTA), (74, SALUDA), (75, SALUDA), (79, CAIDA), (92, CAIDA), (96, (-0.21, -0.1, 1.28)),
             (98, (-0.2, -0.08, 1.24)))


def marcha(f):
    """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
    return 0.0, 0.0


def brazo(f):
    """(giro, escala) del brazo libre, que cuelga hacia -z desde el hombro."""
    x, y, z = MANO(f)
    d = [x + HOMBRO[0], y - HOMBRO[1] - 0.2 * sin(deg(marcha(f)[0]) * 1.6), z - HOMBRO[2]]
    falta = max(1, 0.8 * BRAZO / hypot(*d))  # entre dos gestos, el brazo no se encoge
    d = [v * falta for v in d]
    largo = hypot(*d)
    return (asin(d[1] / largo), atan2(-d[0], -d[2]), 0), (1, 1, largo / BRAZO)


def hacer_socio(escena):
    """Socio articulado, de jersey crema y con maleta. Devuelve sus partes y sus dos caras."""
    raiz = group("Socio", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    piernas, brazos = [], []
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, PANTALON, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), CUERO_2, 0.035)
        piernas.append(p)
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, CREMA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CREMA, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.067, 0.04, BURDEOS_2, 0.01)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        brazos.append(b)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, CREMA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.5), 0.224, 0.06, BURDEOS_2, 0.015)
    ring(c, (0, 0, 0.905), 0.1, 0.026, BURDEOS_2)
    for zz in (0.62, 0.72):
        box(c, (0, -0.2 + (zz - 0.62) * 0.1, zz), (0.2, 0.02, 0.02), DORADO, 0.006)
    # Maleta, en la mano izquierda.
    m = group("Maleta", c, (0.27, -0.04, 0.24))
    box(m, Z, (0.13, 0.38, 0.27), CUERO, 0.03)
    for yy in (-0.11, 0.11):
        box(m, (0, yy, 0), (0.14, 0.035, 0.28), CUERO_2, 0.008)
    ring(m, (0, 0, 0.14), 0.055, 0.014, CUERO_2, a0=0, a1=pi, rot=(pi / 2, 0, pi / 2))
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.06, 0.21), (0.21, 0.17, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.022, 0.013, 0.03), ink)
    sonrie = group("Sonrisa", n, (0, -0.186, 0.085))
    ring(sonrie, Z, 0.055, 0.012, BURDEOS_3, a0=pi, a1=2 * pi, rot=FRONT)
    duda = group("Perplejo", n)
    ball(duda, (0.01, -0.185, 0.06), (0.026, 0.014, 0.03), BURDEOS_3, n=14)
    for s, zz, giro in ((-1, 0.225, -14), (1, 0.255, -10)):
        box(duda, (s * 0.075, -0.18, zz), (0.075, 0.02, 0.018), PELO, 0.006, (0, deg(giro), 0))
    return raiz, c, piernas, brazos, n, sonrie, duda


# Montaje ---------------------------------------------------------------------------------------------


def anima_carnes(escena):
    """Los dos primeros carnés. Devuelve sus muescas y la función con la que brota cada una."""
    a, b = CARNES
    fondo = TAPA - ALTO - 0.06
    escribe = tramos(HIDE, valores_gesto(14, 19, HIDE, 1, previo=0, pasa=0.03))
    brotes = [tramos(HIDE, valores_gesto(p, p + 4, HIDE, 1, previo=0, pasa=0.12)) for p in cadena(6, 20, 1)]
    filas = []
    for x, numero, sube in ((a, NUMEROS[0], (1, 11)), (b, NUMEROS[1], (3, 13))):
        ve = group("Carné a la vista", escena)
        g = group("Carné", ve, (x, YC, TAPA))
        arriba, tinta, fila = hacer_carne(g, numero)
        entra = valores_gesto(*sube, (x, YC, fondo), (x, YC, TAPA), previo=0, pasa=0.09)
        cayendo = []
        if x == a:
            graba(ve, "scale", entre((2, FIN)))
            tiembla(g, 1, (44, 48, 1.4), (79, 84, 1.0))
        else:
            graba(ve, "scale", entre((4, 44)))
            dobla = tramos(0.0, valores_gesto(33, 40, 0.0, -174.0, previo=0.05, pasa=0))
            graba(arriba, "rotation_euler", lambda f, dobla=dobla: (deg(dobla(f)), 0, 0))
            cayendo = valores_lanza(40, 44, (x, YC, TAPA), (x, YC, TAPA - 0.88), 0.1)
        graba(g, "location", tramos((x, YC, fondo), entra, cayendo))
        for t in tinta:
            graba(t, "scale", lambda f: (escribe(f), 1, 1) if f > 14 else NADA)
        filas.append(fila)
    return filas, brotes


def anima_libro(escena, filas, brotes):
    """El libro: se anota a la vez que los carnés, y la fila del que se da de baja se tacha y se cierra."""
    libro, anotadas, tapas = hacer_libro(escena)
    for fila in (*filas, *anotadas):
        for g, sale in zip(fila, brotes):
            graba(g, "scale", lambda f, sale=sale: (1, 1, sale(f)) if sale(f) > HIDE else NADA)
    toca = golpe(48, 54)
    tiembla(libro, 0, (44, 48, 1.0), (toca - 1, 55, 3.0), (57, 61, 2.0), (79, 84, 1.2))
    # Barra coral: cae sobre la fila, y la tapa la deja dentro.
    ve = group("Tachadura a la vista", libro)
    graba(ve, "scale", entre((49, 58)))
    barra = group("Tachadura", ve)
    box(barra, Z, (0.76, 0.05, 0.1), lit(coral, 0.9), 0.02, (0, deg(-24), 0))
    caida, forma = valores_cae(48, 54, (HOJAS[1], -0.42, 1.36), (HOJAS[1], -0.072, FILA_Z))
    graba(barra, "location", tramos(caida[0][1], caida))
    graba(barra, "scale", tramos(UNO, forma))
    # Tapas: las dos cuelgan; solo se cierra la del segundo carné.
    cierra = pista((55, 0.0), (56, 8.0), (58, -180.0))
    graba(tapas[1], "rotation_euler", lambda f: (deg(cierra(f)), 0, 0))
    remaches = group("Remaches", tapas[1])
    graba(remaches, "scale", entre((58, FIN)))
    for x in (-0.285, 0.285):
        for z in (-0.35, -0.06):
            ball(remaches, (x, 0.064, z), (0.028, 0.02, 0.028), brass(rims), n=14)
    return toca


def anima_maquina(escena):
    """La máquina troquela el carné nuevo, que crece bajo la prensa, salta a la ranura, se planta y da la vuelta."""
    cuerpo, prensa, volante, lamina = hacer_maquina(escena)
    arriba, abajo = CABEZAL - S, MESA - S + 0.09
    golpea = pista((1, arriba), (75, arriba), (77, arriba + 0.06), (79, abajo), (80, abajo), (84, arriba))
    graba(prensa, "location", lambda f: (0, 0, golpea(f)))
    vuelta = pista((1, 0), (75, 0), (77, 30), (79, -250), (80, -250), (84, -360))
    graba(volante, "rotation_euler", lambda f: (0, deg(vuelta(f)), 0))
    tiembla(cuerpo, 1, (79, 84, 1.0))
    graba(lamina, "scale", entre((1, 78)))
    ve = group("Carné nuevo a la vista", escena)
    graba(ve, "scale", entre((80, FIN)))
    sale, llega = (MAQUINA[0], MAQUINA[1] - 0.05, MESA), (CARNES[1], YC, TAPA)
    g = group("Carné nuevo", ve, sale)
    hacer_carne(g, NUMEROS[2])
    hacer_dorso(g)
    vuelo = tramos(sale, valores_lanza(83, 88, sale, llega, 0.3))
    bota = pista((91, 0.0), (94, 0.16), (97, 0.0))
    graba(g, "location", lambda f: (*vuelo(f)[:2], vuelo(f)[2] + bota(f)))
    talla, crece = pista((83, 0.6), (88, 1.0)), pista((80, 0.06), (83, 1.0))
    asienta = pista((88, 0.93), (89, 1.02), (90, 1.0))
    graba(g, "scale", lambda f: (talla(f), talla(f), talla(f) * crece(f) * (asienta(f) if f >= 88 else 1)))
    gira = tramos(0.0, valores_gesto(91, 98, 0.0, 180.0, previo=0.06, pasa=0.05))
    graba(g, "rotation_euler", lambda f: (0, 0, deg(gira(f))))


def anima_socio(escena):
    raiz, cuerpo, piernas, brazos, cabeza, sonrie, duda = hacer_socio(escena)
    respingo = pista((79, 0.0), (80, 0.07), (82, 0.0))
    graba(raiz, "location", lambda f: (*CAMINO(f), S + marcha(f)[1] + respingo(f)))
    graba(cuerpo, "rotation_euler", lambda f: (0, 0, deg(RUMBO(f))))
    for s, p in zip((-1, 1), piernas):
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
    graba(brazos[0], "rotation_euler", lambda f: brazo(f)[0])
    graba(brazos[0], "scale", lambda f: brazo(f)[1])
    brazos[1].rotation_euler = (deg(3), deg(-5), 0)
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in CABEZA(f)))
    graba(sonrie, "scale", entre((1, 94)))
    graba(duda, "scale", entre((95, FIN)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    timbre = hacer_mostrador(escena)
    mata = hacer_planta(escena)
    toca = anima_libro(escena, *anima_carnes(escena))
    anima_maquina(escena)
    anima_socio(escena)
    # El timbre y la planta acusan cada golpe.
    tiembla(timbre, 1, (8, 13, 5), (44, 48, 8), (toca - 1, 55, 5), (79, 84, 6), (86, 90, 6))
    tiembla(mata, 1, (4, 12, 4), (44, 48, 4), (57, 61, 3), (79, 84, 4), (91, 98, 3))
    return dict(ACCIONES)
