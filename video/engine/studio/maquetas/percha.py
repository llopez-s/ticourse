"""El perchero de los trajes ya hechos: una lista de medidas preparada para otros, ¿es para tu sistema?

Un perchero de ruedas de latón, con cuatro trajes (burdeos, azul, mostaza y verde) y sombrereras en la balda. Delante,
un maniquí pequeño, que es el sistema, en una peana larga con cuatro ranuras: en dos están sus etiquetas (silueta de
edificio y dos muescas) y las otras dos esperan las del traje. A la izquierda, la técnica del chaleco ocre; al fondo, un
espejo.

- `trae`: el perchero entra rodando, frena y los trajes se balancean en cadena; el azul se adelanta en un gancho.
- `etiquetas`: del pecho del traje azul saltan dos etiquetas, que se despliegan a sus lados; el traje se gira y las
  enseña.
- `compara`: la del edificio baja junto a la del maniquí y coincide; la de las muescas (tres frente a dos), no. El traje
  vuelve a la barra.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  trae       1 el perchero coge impulso, rueda y frena (10); las sombrereras saltan           rueda hasta 13
            14 los trajes se balancean en cadena, cada vez menos                              reposo 23
            24 el traje azul se adelanta en el gancho y se vuelve; la técnica lo señala       reposo 32-34
  etiquetas 35 salta la etiqueta del edificio (37), se despliega y da un bote                 reposo 46
            47 lo mismo la de las tres muescas (48)                                           reposo 55
            56 el traje se gira hacia la cámara y las etiquetas se abren con el giro          reposo 63-64
  compara   65 la del edificio baja a su ranura (73); sube el disco menta                     reposo 78
            79 la de las muescas baja a la suya (86); sube el aspa coral y el maniquí niega   reposo 90
            91 el traje vuelve a la barra (97) y empuja a sus vecinos                         reposo 100

La escena está girada `ESC` grados: la cámara ve el perchero un poco desde la derecha.
"""

from bisect import bisect_right
from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import suave, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, ring

CAMERA = (6.8, 1.55, 8, 13)
ACCIONES = dict(trae=[1, 34], etiquetas=[35, 64], compara=[65, 100])
# El perchero más atrás y más adelante, las sombrereras en lo alto, el traje pasado de largo, las dos etiquetas en el
# aire, el giro pasado, las dos en vuelo hacia la peana y el traje de vuelta.
EXTREMOS = [4, 10, 12, 29, 39, 50, 60, 69, 82, 95]
# El traje, delante; las etiquetas, desplegadas y de frente (hasta que se van a la peana); el veredicto, puesto.
LATE_ANCHORS = {"traje": 32, "trae": 32, "etiqueta1": 63, "etiqueta2": 63, "etiquetas": 63, "compara": 90}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "traje": (-0.7809, -0.3494, 1.616),  # el pecho del traje azul, adelantado (32-90)
    "etiqueta1": (-1.4086, -0.623, 1.8068),  # la del edificio, colgada a su izquierda y de frente (63-66)
    "etiqueta2": (0.1442, -0.4048, 1.8068),  # la de las tres muescas, a su derecha y de frente (63-80)
    "maniqui": (1.234, -1.4662, 1.46),  # el pecho del maniquí (siempre)
    "trae": (-0.7266, -0.2514, 2.5456),  # el gancho con el traje ya delante (32-90)
    "etiquetas": (-0.6412, -0.3753, 2.12),  # el cuello del traje, entre las dos etiquetas (63-90)
    "compara": (2.0352, -1.1314, 1.6),  # el disco del aspa coral (90-100)
    "foco": (0.5277, -0.3376, 1.45),  # entre el traje y el maniquí
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["compara"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -4
GIRO = CAMERA[2] - ESC  # la cámara, vista desde la escena
CADERA, HOMBRO, BRAZO = 0.48, (0.24, -0.02, 0.38), 0.43

AZUL, AZUL_2, AZUL_3 = "#3a6db0", "#5a8bcb", "#2b528a"
TRAJES = (  # nombre, sitio en la barra, tela, solapas, pantalón
    ("burdeos", -1.14, "#8a2f45", "#a8485e", "#6b2235"),
    ("azul", -0.38, AZUL, AZUL_2, AZUL_3),
    ("mostaza", 0.38, "#d2a033", "#e6bd5c", "#a97d22"),
    ("verde", 1.14, "#34805f", "#54a07f", "#256048"),
)
MADERA, MADERA_2, MADERA_3 = "#dcb583", "#c08f5b", "#94683c"
CREMA, MARFIL = "#efe3cb", "#f8f1e0"
OCRE, OCRE_2, CASTANO = "#c98a2e", "#a86f1f", "#5a3425"
MARINO = "#22365c"

# Perchero: centro en x, fondo, altura de la barra y de la balda, medio largo.
X0, X1, FONDO, BARRA, BALDA, LARGO = -1.18, -0.28, 0.95, 2.68, 2.92, 1.6
GANCHO = 1.15  # cuánto se adelanta el traje azul
CORTE = 1.12  # tamaño de los trajes
EN_BARRA, LADEADO = 45.0, -25.0  # giro de un traje colgado y del azul al llegar delante
# Peana del maniquí: centro, giro, tapa y ranuras (a los lados, las del traje; en medio, las del maniquí).
PEANA, PEANA_G, TAPA = (1.3, -1.22), 12.0, S + 0.2
RANURA_Y, FUERA, DENTRO = -0.1, 1.12, 0.56
# Etiquetas: alto de la parte de arriba y de la que se despliega.
ANCHO, ALTA, BAJA = 0.5, 0.24, 0.46
PECHO = ((-0.05, -0.25, -0.62), (0.05, -0.31, -0.66))  # plegadas, en el pecho del traje
COLGADA = ((-0.7, -0.28, -0.36), (0.7, -0.28, -0.36))  # desplegadas, a los lados
SALTA, BAJA_A = ((37, 42), (48, 52)), ((66, 73), (80, 86))
MARCA_Z = 1.6


# Movimiento, sin Blender: cada valor es una función de la pose ----------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def curva(*trozos):
    """Función de la pose. Cada trozo es (pose, valor) o una lista; entre trozos se mantiene el último valor."""
    tabla = {}
    for t in trozos:
        tabla.update(t if isinstance(t, list) else [t])
    poses = sorted(tabla)
    return lambda f: tabla[poses[max(0, bisect_right(poses, f) - 1)]]


def pasos(*hitos):
    """Trozo suave que pasa por cada (pose, valor), parándose en él."""
    salida = [hitos[0]]
    for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
        salida += [(f, mezcla(a, b, suave((f - f0) / (f1 - f0)))) for f in range(f0 + 1, f1 + 1)]
    return salida


def coloca(p, donde, rot=Z, medida=1):
    """Un punto de una pieza (giros en grados, en el orden de Blender) visto desde su padre."""
    x, y, z = (v * medida for v in p)
    y, z = gira((y, z), rot[0])
    z, x = gira((z, x), rot[1])
    x, y = gira((x, y), rot[2])
    return x + donde[0], y + donde[1], z + donde[2]


def apunta(d):
    """Giro, en grados, que lleva el eje -z a la dirección `d`."""
    return degrees(asin(max(-1, min(1, d[1] / hypot(*d))))), degrees(atan2(-d[0], -d[2])), 0


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def orienta(ob, valor):
    """Como `graba`, con el giro en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(v) for v in valor(f)))


def talla(ob, valor):
    graba(ob, "scale", lambda f: valor(f) if isinstance(valor(f), tuple) else (max(HIDE, valor(f)),) * 3)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    talla(ob, lambda f: 1.0 if any(a <= f <= b for a, b in tramos) else HIDE)


class Persona:
    """Dónde está, hacia dónde mira, cuánto se inclina y a dónde van sus manos en cada pose.

    Una mano va a un punto del tronco («c», desde la cadera) o de la escena («e», función de la pose). El brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, sitio, rumbo, inclina, cabeza, manos, medida=1.1):
        self.sitio, self.rumbo, self.inclina, self.cabeza = sitio, rumbo, inclina, cabeza
        self.manos, self.medida = manos, medida

    def al_tronco(self, p, f):
        x, y, z = (q - o for q, o in zip(p, self.sitio(f)))
        x, y = gira((x, y), -self.rumbo(f))
        y, z = gira((y / self.medida, z / self.medida - CADERA), -self.inclina(f))
        return x / self.medida, y, z

    def mano(self, lado, f):
        def sitio(hito):
            return self.al_tronco(hito[2](f), f) if hito[1] == "e" else hito[2]
        filas = self.manos[lado]
        a = max((h for h in filas if h[0] <= f), key=lambda h: h[0], default=filas[0])
        b = min((h for h in filas if h[0] >= f), key=lambda h: h[0], default=filas[-1])
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        # Entre dos gestos el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.72 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def hacer_persona(par, per, nombre, torso, manga, pelo, piel, extra=None):
    """Persona de cabeza grande con tronco, cabeza y brazos articulados. Devuelve el cuerpo."""
    c = group(nombre, par, Z, Z, per.medida)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    t = group("Tronco", c, (0, 0, CADERA))
    cyl(t, (0, 0, 0.2), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(t, (0, 0, 0.46), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        orienta(b, lambda f, s=s: per.brazo(s, f)[0])
        talla(b, lambda f, s=s: per.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    if extra:
        extra(t, n)
    graba(c, "location", per.sitio)
    orienta(c, lambda f: (0, 0, per.rumbo(f)))
    orienta(t, lambda f: (per.inclina(f), 0, 0))
    orienta(n, per.cabeza)
    return c

def bote(a, b, alto):
    """Trozo de altura: un salto de `alto` entre dos poses."""
    return [(f, p[2]) for f, p in valores_lanza(a, b, Z, Z, alto)]


def mece(t, grados, periodo, dura):
    """Balanceo que se apaga: empieza y acaba en cero."""
    return grados * sin(2 * pi * t / periodo) * (1 - t / dura) ** 1.4 if 0 < t < dura else 0.0


# Trayectorias ----------------------------------------------------------------------------------------

PERCHERO = curva((1, X0), valores_gesto(1, 13, X0, X1, 0.05, 0.06), (14, X1))
FRENAZO = curva((1, 0.0), valores_sacude(10, 17, 1.6))
ADELANTA = curva((1, 0.0), valores_gesto(24, 32, 0.0, GANCHO, 0.03, 0.07),
                 valores_gesto(91, 97, GANCHO, 0.0, 0.05, 0.02))
RUMBO = curva((1, EN_BARRA), valores_gesto(24, 32, EN_BARRA, LADEADO, 0.08, 0.1), (35, LADEADO),
              valores_gesto(56, 63, LADEADO, float(GIRO), 0.2, 0.14), (65, float(GIRO)),
              valores_gesto(91, 97, float(GIRO), EN_BARRA, 0.12, 0.05))


def en_cadena(i):
    """Balanceo a lo largo de la barra del traje `i`: se retrasa al arrancar y se va hacia delante al frenar."""
    hitos = ((3, -3.0), (7, 11.0), (10, 6.0), (13, -14.0), (17, 9.0), (20, -4.5), (22, 0.0))
    entrada = curva(pasos((1, 0.0), *((f + i // 2, v) for f, v in hitos)))
    vecino = (-1, 0, 1, 0.5)[i]
    return lambda f: entrada(f) + vecino * (mece(f - 25, 6, 6, 7) + mece(f - 95, 8, 5, 5))


VAIVEN = [en_cadena(i) for i in range(4)]
# El azul, además, cabecea al adelantarse, con cada etiqueta que salta y al volver.
CABECEO = curva(
    pasos((1, 0.0), (24, 0.0), (27, 9.0), (30, -7.0), (32, 0.0)),
    *[pasos((a - 1, 0.0), (a + 1, -5.0), (a + 3, 7.0), (a + 5, -3.0), (a + 7, 0.0)) for a in (36, 48)],
    *[pasos((a, 0.0), (a + 3, 6.0), (a + 6, -4.0), (a + 9, 0.0)) for a in (65, 79)],
    pasos((91, 0.0), (94, -9.0), (97, 4.0), (100, 0.0)),
)


def azul(p, f):
    """Un punto del traje azul (origen en la barra), en la escena."""
    donde = (PERCHERO(f) + TRAJES[1][1], FONDO - ADELANTA(f), BARRA)
    return coloca(coloca(p, Z, (0, 0, RUMBO(f)), CORTE), donde, (CABECEO(f), VAIVEN[1](f), 0))


def en_peana(p):
    return coloca(p, (*PEANA, 0), (0, 0, PEANA_G))


def ranura(i, dentro=False):
    return (-1, 1)[i] * (DENTRO if dentro else FUERA), RANURA_Y


def etiqueta(i, f):
    """Dónde está el ojal de la etiqueta `i`."""
    (a, b), (c, d) = SALTA[i], BAJA_A[i]
    if f <= a:
        return azul(PECHO[i], f)
    if f <= c:
        local = dict(valores_lanza(a, b, PECHO[i], COLGADA[i], 0.22)).get(f, COLGADA[i])
        bote = 0.13 * abs(sin(pi * (f - b) / 2.5)) * (1 - (f - b) / 5) if b < f < b + 5 else 0
        return azul(suma(local, (0, 0, bote)), f)
    destino = en_peana((*ranura(i), TAPA + 0.03 + ALTA + BAJA))
    return dict(valores_lanza(c, d, azul(COLGADA[i], c), destino, 0.5)).get(f, destino)


def etiqueta_giro(i, f):
    """La etiqueta sigue al traje, se abre hacia fuera cuando él gira y se endereza en su ranura."""
    c, d = BAJA_A[i]
    lado = (-1, 1)[i]
    t = min(1, max(0, (f - c) / (d - c)))
    vuelo = sin(pi * t)
    abre = curva((1, 0.0), pasos((56, 0.0), (58, -8.0), (60, 20.0), (62, -8.0), (64, 0.0)))(f)
    return -24 * vuelo - abs(abre), -lado * (abre + 16 * vuelo), mezcla(RUMBO(min(f, c)), PEANA_G, suave(t))


def pliegue(i):
    """Giro de la parte de abajo: plegada hacia delante y arriba, o suelta."""
    a = SALTA[i][0]
    if i == 0:
        return curva((1, -178.0), pasos((a + 1, -178.0), (a + 5, 20.0), (a + 7, -12.0), (a + 9, 0.0)))
    return curva((1, -178.0), pasos((a + 1, -178.0), (a + 4, 20.0), (a + 6, -10.0), (a + 7, 0.0)))


# La técnica ------------------------------------------------------------------------------------------

SUELTA = {s: (s * 0.31, -0.08, -0.03) for s in (-1, 1)}  # la mano, junto al cuerpo
ALTO = {s: (s * 0.5, -0.12, 0.74) for s in (-1, 1)}
LLANO, NO = {s: (s * 0.46, -0.14, 0.66) for s in (-1, 1)}, {s: (s * 0.5, -0.3, 0.3) for s in (-1, 1)}
LLEGA_A, SITIO = (-1.88, -1.15, S), (-2.1, -1.2, S)


def gestos_de(s):
    """La mano de cada lado: se aparta del perchero, celebra el acierto y niega con el fallo. La derecha, además, señala
    el traje."""
    filas = [(1, "c", SUELTA[s]), (3, "c", SUELTA[s]), (8, "c", (s * 0.5, -0.24, 0.42)), (16, "c", SUELTA[s])]
    if s == 1:
        filas += [(25, "c", SUELTA[s]), (30, "c", (0.42, -0.44, 0.54)), (32, "c", (0.4, -0.42, 0.5)),
                  (34, "c", (0.4, -0.42, 0.5)), (35, "c", SUELTA[s])]
    filas += [(72, "c", SUELTA[s]), (75, "c", ALTO[s]), (77, "c", LLANO[s]), (79, "c", LLANO[s]), (84, "c", SUELTA[s]),
              (86, "c", SUELTA[s]), (89, "c", NO[s]), (92, "c", NO[s]), (96, "c", SUELTA[s])]
    return tuple(filas)


TECNICA = Persona(
    sitio=curva(pasos((1, LLEGA_A), (3, LLEGA_A), (9, SITIO)), valores_lanza(40, 45, SITIO, SITIO, 0.12),
                valores_lanza(50, 54, SITIO, SITIO, 0.12), valores_lanza(73, 77, SITIO, SITIO, 0.16)),
    rumbo=curva(pasos((1, 30.0), (3, 30.0), (9, 48.0)), pasos((56, 48.0), (61, 32.0)), pasos((91, 32.0), (96, 56.0))),
    inclina=curva(
        pasos((1, 0.0), (3, 0.0), (8, -13.0), (14, 4.0), (18, 0.0)), pasos((24, 0.0), (27, -5.0), (31, 9.0), (33, 7.0)),
        (35, 0.0), pasos((79, 0.0), (82, 10.0), (86, 10.0), (89, -6.0)), pasos((91, -6.0), (96, 0.0)),
    ),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia el perchero).
    cabeza=curva(
        pasos((1, (0, 0, 22.0)), (3, (0, 0, 22.0)), (10, (-8.0, 0, -4.0)), (14, (-4.0, 8.0, 10.0)),
              (18, (-4.0, -8.0, 10.0)), (22, (-4.0, 0, 10.0))),
        pasos((24, (-4.0, 0, 10.0)), (30, (4.0, 0, 12.0))),
        pasos((35, (0, 0, 10.0)), (36, (0, 0, 10.0)), (40, (-10.0, 8.0, 10.0)), (45, (0, 0, 10.0))),
        pasos((47, (0, 0, 10.0)), (50, (-10.0, -8.0, 10.0)), (55, (0, 0, 10.0))),
        pasos((65, (0, 0, 10.0)), (70, (12.0, 0, 26.0)), (76, (-8.0, 0, 14.0))),
        pasos((79, (-8.0, 0, 14.0)), (83, (12.0, 0, 28.0)), (86, (6.0, 0, 38.0)), (88, (6.0, 0, 8.0)),
              (90, (6.0, 0, 26.0))),
        pasos((91, (6.0, 0, 26.0)), (96, (-4.0, 0, 6.0))),
    ),
    manos={s: gestos_de(s) for s in (-1, 1)},
    medida=1.14,
)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    f = 64
    centro = -(ALTA + BAJA / 2)
    escena = dict(
        traje=azul((0, -0.2, -0.95), 34),
        etiqueta1=suma(etiqueta(0, f), (0, -0.05, centro)),
        etiqueta2=suma(etiqueta(1, f), (0, -0.05, centro)),
        maniqui=en_peana((0, -0.16, 1.46)),
        trae=azul((0, -0.1, -0.12), 34),
        etiquetas=azul((0, -0.2, -0.5), f),
        compara=en_peana(((FUERA + DENTRO) / 2, 0.06, MARCA_Z)),
        foco=(0.55, -0.3, 1.45),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_suelo(escena):
    """Tarima redonda con sus juntas y una alfombra bajo la peana del maniquí."""
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, MADERA, 0.004, n=112)
    for i in range(8):
        y = -2.17 + i * 0.62
        box(escena, (0, y, S + 0.001), (2 * (2.58 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), MADERA_3, 0.001)


def hacer_perchero(escena):
    """Perchero de latón: dos postes con patas y ruedas, barra, travesaño y balda de madera con tres sombrereras."""
    g = group("Perchero", escena)
    graba(g, "location", lambda f: (PERCHERO(f), FONDO, S + LARGO * abs(sin(deg(FRENAZO(f))))))
    orienta(g, lambda f: (0, FRENAZO(f), 0))
    alto, balda = BARRA - S, BALDA - S
    cyl(g, (0, 0, alto), 0.035, 2 * LARGO, brass(), 0.01, (0, pi / 2, 0), n=28)
    cyl(g, (0, 0, 0.3), 0.028, 2 * LARGO, brass(), 0.008, (0, pi / 2, 0), n=24)
    for s in (-1, 1):
        x = s * (LARGO - 0.04)
        cyl(g, (x, 0, balda / 2 + 0.08), 0.042, balda - 0.14, brass(), 0.012, n=28)
        for z in (0.3, alto):
            ball(g, (x, 0, z), 0.066, brass(), n=20)
        box(g, (x, 0, 0.17), (0.09, 0.56, 0.06), brass(), 0.025)
        for d in (-1, 1):
            r = group("Rueda", g, (x, d * 0.22, 0.075))
            cyl(r, Z, 0.075, 0.06, CARA, 0.018, FRONT, n=28)
            box(r, Z, (0.1, 0.068, 0.022), brass(), 0.006)
            orienta(r, lambda f: (0, degrees((PERCHERO(f) - X0) / 0.075) % 360 if f < 14 else 0.0, 0))
    box(g, (0, 0, balda), (2 * LARGO + 0.06, 0.5, 0.05), MADERA_2, 0.018)
    box(g, (0, -0.245, balda + 0.01), (2 * LARGO + 0.08, 0.02, 0.08), brass(), 0.008)
    # Sombrereras, que saltan al frenar y con cada golpe.
    cajas = ((-1.02, 0.25, 0.34, CREMA, TRAJES[0][2]), (-0.05, 0.22, 0.24, CELESTE, MARFIL),
             (0.96, 0.27, 0.42, TRAJES[3][3], CREMA))
    for i, (x, r, h, color, cinta) in enumerate(cajas):
        c = group("Sombrerera", g)
        cyl(c, (0, 0, h / 2), r, h, color, 0.025, n=48)
        cyl(c, (0, 0, h - 0.04), r + 0.02, 0.09, cinta, 0.02, n=48)
        box(c, (0, -r - 0.006, h / 2 - 0.03), (0.06, 0.02, h - 0.08), cinta, 0.006)
        salto = curva((1, 0.0), bote(10 + i // 2, 16 + i // 2, 0.18), bote(97, 100, 0.09))
        ladeo = curva((1, 0.0), valores_sacude(10 + i // 2, 18 + i // 2, 7), valores_sacude(26, 32, 4))
        graba(c, "location", lambda f, x=x, salto=salto: (x, 0, balda + 0.025 + salto(f)))
        orienta(c, lambda f, ladeo=ladeo: (0, ladeo(f), 0))


def hacer_traje(par, tela, solapa, pantalon):
    """Traje en su percha, con el origen en la barra y el frente hacia -y."""
    ring(par, Z, 0.062, 0.014, brass(), a0=-0.7, a1=pi + 0.5, rot=FRONT)
    line(par, [(0.045, 0, -0.045), (0, 0, -0.1), (0, 0, -0.26)], 0.014, brass())
    line(par, [(-0.35, 0, -0.35), (0, 0, -0.24), (0.35, 0, -0.35)], 0.03, MADERA_3)
    t = group("Chaqueta", par, (0, 0, -0.71), Z, (1, 0.46, 1))
    cyl(t, Z, 0.315, 0.8, tela, 0.08, top=0.37)
    for s in (-1, 1):
        ball(par, (s * 0.35, 0, -0.38), (0.12, 0.125, 0.1), tela, n=20)
        cyl(par, (s * 0.43, -0.01, -0.68), 0.082, 0.66, tela, 0.03, (0, deg(-6 * s), 0), n=28, top=0.095)
        cyl(par, (s * 0.462, -0.01, -1.02), 0.072, 0.05, MARFIL, 0.012, (0, deg(-6 * s), 0), n=24)
        box(par, (s * 0.1, -0.168, -0.53), (0.1, 0.035, 0.4), solapa, 0.014, (deg(-3), deg(-19 * s), 0))
        box(par, (s * 0.17, -0.15, -0.93), (0.16, 0.03, 0.05), solapa, 0.01)
        box(par, (s * 0.125, 0, -1.4), (0.2, 0.17, 0.64), pantalon, 0.05)
        box(par, (s * 0.125, 0, -1.69), (0.21, 0.18, 0.06), tela, 0.02)
    box(par, (0, -0.158, -0.45), (0.17, 0.02, 0.26), MARFIL, 0.008)
    box(par, (0, -0.172, -0.49), (0.05, 0.02, 0.28), pantalon, 0.008)
    for z in (-0.76, -0.9):
        cyl(par, (0, -0.158, z), 0.024, 0.02, brass(), 0.006, FRONT, n=16)


def dibujo(par, i, llenas, y):
    """En una hoja de `ANCHO` × `BAJA` centrada: la silueta de un edificio, o muescas (`llenas` de tres)."""
    if i == 0:
        box(par, (0, y, -0.03), (0.3, 0.02, 0.26), MARINO, 0.01)
        box(par, (0, y, 0.115), (0.36, 0.022, 0.04), MARINO, 0.01)
        box(par, (0, y, 0.155), (0.17, 0.02, 0.05), MARINO, 0.01)
        for x in (-0.085, 0.0, 0.085):
            box(par, (x, y - 0.01, 0.03), (0.05, 0.012, 0.06), MARFIL, 0.004)
        box(par, (0, y - 0.01, -0.11), (0.07, 0.012, 0.1), MARFIL, 0.004)
    else:
        for k in range(3):
            z = -0.13 + k * 0.13
            box(par, (0, y, z), (0.34, 0.02, 0.085), MARINO if k < llenas else NIEBLA, 0.014)


def hacer_etiqueta(escena, i):
    """Etiqueta enorme en dos partes con bisagra, y el cordón que la une al traje."""
    g = group("Etiqueta", escena)
    graba(g, "location", lambda f: etiqueta(i, f))
    orienta(g, lambda f: etiqueta_giro(i, f))
    a, b = SALTA[i]
    talla(g, curva((1, 0.5), pasos((a, 0.5), (b, 1.0))))
    box(g, (0, 0, -ALTA / 2), (ANCHO, 0.045, ALTA), MARFIL, 0.016)
    box(g, (0, -0.004, -ALTA + 0.03), (ANCHO + 0.012, 0.05, 0.03), CELESTE, 0.008)
    cyl(g, (0, 0, -0.08), 0.05, 0.06, brass(), 0.012, FRONT, n=28)
    cyl(g, (0, -0.004, -0.08), 0.024, 0.066, ink, 0.004, FRONT, n=20)
    h = group("Hoja", g, (0, 0, -ALTA))
    orienta(h, lambda f, p=pliegue(i): (p(f), 0, 0))
    cyl(h, Z, 0.02, ANCHO - 0.06, brass(), 0.005, (0, pi / 2, 0), n=16)
    box(h, (0, 0, -BAJA / 2), (ANCHO, 0.045, BAJA - 0.02), MARFIL, 0.016)
    box(h, (0, 0.002, -BAJA / 2), (ANCHO - 0.08, 0.05, BAJA - 0.12), CREMA, 0.012)
    dibujo(group("Dibujo", h, (0, 0, -BAJA / 2)), i, 3, -0.03)
    c = group("Cordón", escena)
    cyl(c, (0, 0, -0.5), 0.013, 1.0, brass(), 0.001, n=12)

    def tira(f):
        a_, b_ = azul((0, -0.03, -0.12), f), etiqueta(i, f)
        return tuple(q - p for p, q in zip(a_, b_))
    fin = BAJA_A[i][0]
    graba(c, "location", lambda f: azul((0, -0.03, -0.12), min(f, fin)))
    orienta(c, lambda f: apunta(tira(min(f, fin))))
    talla(c, lambda f: (1.0, 1.0, hypot(*tira(f))) if a < f <= fin else HIDE)


def hacer_peana(escena):
    """Peana larga con cuatro ranuras de latón, el maniquí pequeño y sus dos etiquetas. Devuelve la peana."""
    ve = group("Sitio de la peana", escena, (*PEANA, S), (0, 0, deg(PEANA_G)))
    g = group("Peana", ve)
    box(g, (0, 0, 0.03), (2.84, 0.66, 0.06), MADERA_3, 0.02)
    box(g, (0, 0, 0.12), (2.76, 0.58, 0.16), PORCELANA, 0.045)
    box(g, (0, -0.292, 0.11), (2.6, 0.012, 0.05), CELESTE, 0.005)
    for i in (0, 1):
        for dentro in (False, True):
            x, y = ranura(i, dentro)
            for d in (-0.047, 0.047):
                box(g, (x, y + d, 0.235), (0.46, 0.035, 0.09), brass(), 0.012)
        x, y = ranura(i, True)
        p = group("Etiqueta del maniquí", g, (x, y, 0.23 + BAJA / 2))
        box(p, Z, (ANCHO, 0.045, BAJA), NIEBLA, 0.016)
        box(p, (0, -0.003, 0), (ANCHO - 0.05, 0.045, BAJA - 0.05), PORCELANA, 0.012)
        dibujo(p, i, 2, -0.03)
    m = group("Maniquí", g, (0, 0.05, 0.2))
    cyl(m, (0, 0, 0.02), 0.17, 0.04, brass(), 0.012, n=36)
    cyl(m, (0, 0, 0.27), 0.03, 0.5, brass(), 0.008, n=20)
    t = group("Busto", m, (0, 0, 0.84), Z, (1, 0.7, 1))
    cyl(t, (0, 0, -0.2), 0.2, 0.26, PORCELANA, 0.05, top=0.165)
    cyl(t, (0, 0, 0.09), 0.165, 0.36, PORCELANA, 0.06, top=0.235)
    ball(t, (0, 0, 0.25), (0.235, 0.22, 0.1), PORCELANA)
    cyl(t, (0, 0, 0.36), 0.075, 0.14, PORCELANA, 0.012, top=0.065)
    cyl(t, (0, 0, 0.445), 0.08, 0.04, brass(), 0.012, n=28)
    cyl(t, (0, 0, -0.08), 0.172, 0.035, CELESTE, 0.008)
    for z in (0.0, 0.1, 0.2):
        ball(t, (0, -0.205 - 0.1 * z, z), 0.02, CELESTE, n=14)
    golpes = curva((1, 0.0), valores_sacude(42, 46, 3), valores_sacude(73, 78, 7), (79, 0.0))
    niega = curva((1, 0.0), pasos((85, 0.0), (86, 22.0), (87, -30.0), (88, 24.0), (89, -10.0), (90, 0.0)))
    orienta(m, lambda f: (0, golpes(f), niega(f)))
    salto = curva((1, 0.0), pasos((73, 0.0), (75, 0.06), (77, 0.0)), pasos((86, 0.0), (88, 0.06), (90, 0.0)))
    graba(g, "location", lambda f: (0, 0, salto(f)))
    return g


def hacer_veredicto(peana, i):
    """Disco grande en un vástago, detrás de cada pareja de etiquetas: visto en menta o aspa coral."""
    a = BAJA_A[i][1]
    x = (-1, 1)[i] * (FUERA + DENTRO) / 2
    ve = group("Veredicto a la vista", peana)
    g = group("Veredicto", ve)
    sube = curva((1, 0.62), valores_gesto(a, a + (5 if i == 0 else 4), 0.62, MARCA_Z - S, 0.0, 0.14))
    graba(g, "location", lambda f: (x, 0.1, sube(f)))
    talla(g, curva((1, 0.5), pasos((a, 0.5), (a + 3, 1.12), (a + 4, 1.0))))
    line(g, [(0, 0.03, -0.2), (0, 0.03, -1.0)], 0.024, brass())
    ring(g, Z, 0.27, 0.026, brass(), rot=FRONT)
    if i == 0:
        cyl(g, Z, 0.26, 0.07, lit(mint, 0.6), 0.02, FRONT, n=56)
        line(g, [(-0.13, -0.05, 0.0), (-0.035, -0.05, -0.1), (0.145, -0.05, 0.11)], 0.036, MARFIL)
    else:
        cyl(g, Z, 0.26, 0.07, MARFIL, 0.02, FRONT, n=56)
        for s in (-1, 1):
            box(g, (0, -0.055 - 0.004 * s, 0), (0.4, 0.05, 0.095), lit(coral, 0.9), 0.02, (0, deg(45 * s), 0))
    visible(ve, (a, FIN))
    destello = curva(valores_sacude(a, a + (5 if i == 0 else 4), 12))
    orienta(g, lambda f: (0, destello(f) if a <= f <= a + 5 else 0.0, 0))


def hacer_espejo(escena):
    """Espejo de probador, ovalado, que cabecea en su soporte."""
    g = group("Espejo", escena, (2.1, 0.72, S), (0, 0, deg(-8)))
    for s in (-1, 1):
        box(g, (s * 0.44, 0, 0.05), (0.09, 0.56, 0.07), MADERA_3, 0.025)
        cyl(g, (s * 0.44, 0, 0.8), 0.032, 1.5, MADERA_3, 0.01, n=20)
        ball(g, (s * 0.44, 0, 1.58), 0.055, brass(), n=18)
        ball(g, (s * 0.43, -0.01, 1.16), 0.06, brass(), n=18)
    box(g, (0, 0, 0.2), (0.86, 0.05, 0.05), MADERA_3, 0.016)
    luna = group("Luna", g, (0, 0, 1.16))
    o = group("Óvalo", luna, Z, Z, (1, 1, 2.1))
    cyl(o, Z, 0.37, 0.05, MADERA_2, 0.012, FRONT, n=64)
    cyl(o, (0, -0.02, 0), 0.325, 0.03, NIEBLA, 0.006, FRONT, n=64)
    for x, z, w in ((-0.08, 0.3, 0.3), (0.0, 0.17, 0.42)):  # brillo
        box(luna, (x, -0.038, z), (w, 0.008, 0.03), PORCELANA, 0.003, (0, deg(-42), 0))
    golpes = ((11, 21, 9), (27, 33, 5), (41, 46, 5), (51, 55, 5), (73, 78, 6), (86, 90, 7), (95, 100, 6))
    vaiven = curva((1, 0.0), *[valores_sacude(*g_) for g_ in golpes])
    orienta(luna, lambda f: (-6 + vaiven(f), 0, 0))


def aire_tecnica(t, n):
    """Moño, cuello de la camisa, cremallera, bolsillos del chaleco y cinta métrica."""
    ball(n, (0, 0.16, 0.38), 0.1, CASTANO, n=20)
    ring(n, (0, 0.13, 0.33), 0.07, 0.018, brass(), rot=(deg(-30), 0, 0))
    ring(t, (0, 0, 0.42), 0.1, 0.026, MARFIL)
    box(t, (0, -0.206, 0.22), (0.022, 0.03, 0.34), MARFIL, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(t, (s * 0.1, -0.198, 0.09), (0.11, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(24 * s)))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(escena)
    hacer_perchero(escena)
    for i, (nombre, x, tela, solapa, pantalon) in enumerate(TRAJES):
        cuelga = group("Traje " + nombre, escena)
        delante = ADELANTA if i == 1 else lambda f: 0.0
        graba(cuelga, "location", lambda f, x=x, d=delante: (PERCHERO(f) + x, FONDO - d(f), BARRA))
        orienta(cuelga, lambda f, i=i: (CABECEO(f) if i == 1 else 0.0, VAIVEN[i](f), 0))
        g = group("Giro", cuelga, Z, (0, 0, deg(EN_BARRA)), CORTE)
        if i == 1:
            orienta(g, lambda f: (0, 0, RUMBO(f)))
        hacer_traje(g, tela, solapa, pantalon)
    # El gancho que saca al traje azul: un brazo que se alarga desde la barra.
    brazo = group("Gancho", escena)
    graba(brazo, "location", lambda f: (PERCHERO(f) + TRAJES[1][1], FONDO, BARRA))
    cyl(brazo, (0, -0.5, 0), 0.026, 1.0, brass(), 0.004, FRONT, n=20)
    talla(brazo, lambda f: (1.0, max(0.02, ADELANTA(f) + 0.05), 1.0))
    for i in (0, 1):
        hacer_etiqueta(escena, i)
    peana = hacer_peana(escena)
    for i in (0, 1):
        hacer_veredicto(peana, i)
    hacer_espejo(escena)
    hacer_persona(escena, TECNICA, "Técnica", OCRE, MARFIL, CASTANO, "#e0a67c", aire_tecnica)
    return dict(ACCIONES)
