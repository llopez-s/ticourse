"""La obra y su proyecto en porcelana (analogía, «imagen · no es el Consorcio»).

Tres figuras en fila. A la izquierda, quien encarga, con un portapapeles y su lista: cuatro líneas, la segunda
en ámbar (lo delicado). En el centro, la dirección de obra tras un tablero de dibujo inclinado hacia la cámara,
con el plano, una pluma en su vaso y un sello en la repisa. A la derecha, la constructora (con casco y un mando),
la estructura a medio levantar y una grúa torre que sube un bloque del palé a su hueco.

Acciones, en este orden: `encargo` (la lista vuela en arco, girando, del portapapeles al tablero), `firma` (la
pluma traza la firma, que crece tras su punta, y el sello cae, rebota y deja su huella iluminada), `levanta` (la
grúa gira, baja el gancho, engancha, sube, gira con la carga balanceándose, la posa en su hueco y vuelve; la
constructora maneja el mando desde su sitio) y `corrige` (la lista vuelve a las manos de quien encarga, una línea
se tacha y se reescribe en otro color, y la lista vuela otra vez al tablero, donde nadie la toca).

`cfg["nueva"]` elige el color de la línea reescrita: "ambar" (por omisión), "coral" o "cian".
Todo se mueve por transformaciones de objetos (sin datos animados), para que las esperas se copien.
"""

from math import atan2, cos, hypot, pi, sin, radians as deg
from props import Z, amber, ball, base, blue, box, brass, co, coral, cyl, group, ice, ink, line, lit, mint, move, rims, ring, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, HIDE, NIEBLA, PANTALLA, PORCELANA, alterna

CAMERA = (7.3, 1.1, 10, 28)
ACCIONES = dict(encargo=[1, 30], firma=[31, 98], levanta=[99, 166], corrige=[167, 220])

# Puntos de la pose de reposo, en coordenadas del mundo (maqueta en el origen, escala 1). Salen de
# `puntos_reposo()`; si cambia la geometría, recalcúlalos con esa función.
ANCHORS = {
    "encarga": (-2.1, -0.15, 1.794),
    "lista": (-1.9552, -0.4605, 0.9897),
    "direccion": (-0.3, 0.42, 1.794),
    "plano": (-0.05, -0.2862, 0.9957),
    "constructora": (1.5, -1.15, 1.7465),
    "grua": (2.45, 0.85, 3.05),
    "estructura": (1.5, 0.25, 1.86),
    "encargo": (-0.72, -0.3064, 0.9902),
    "firma": (-0.16, -0.4166, 0.9213),
    "levanta": (1.81, -0.02, 1.68),
    "corrige": (-1.9193, -0.5139, 0.8994),
    "foco": (0.15, -0.1, 1.35),
}

SUELO = 0.35
NUEVA = dict(ambar=amber, coral=coral, cian=co)

# Quien encarga, la dirección de obra y la constructora: (sitio, giro, escala).
CLIENTE = ((-2.1, -0.15, SUELO), 25, 0.95)
DIRECCION = ((-0.3, 0.42, SUELO), 0, 0.95)
OBRERA = ((1.5, -1.15, SUELO), 30, 0.95)

# El portapapeles, en coordenadas de quien encarga, inclinado hacia atrás para mirar arriba y adelante.
PORTA_OFF, PORTA_INCL = (0, -0.33, 0.68), -30

# El tablero de dibujo: centro del tablero, inclinación hacia la cámara y medidas.
TAB_C, TAB_INCL = (-0.3, -0.3, 0.98), 32
TAB_W, TAB_H = 1.4, 0.66
PLANO_C, PLANO_W, PLANO_H = (0.25, 0.02), 0.78, 0.56
LISTA_TAB = (-0.42, 0.0, 0.012)  # donde se posa la lista, en coordenadas del tablero
HUELLA, HUELLA_R = (0.5, -0.13), 0.11  # donde cae el sello, en coordenadas del tablero, y el radio de su marca
FIRMA = [(-0.08, -0.16), (-0.02, -0.05), (0.03, -0.2), (0.09, -0.06), (0.14, -0.19), (0.2, -0.07), (0.25, -0.18), (0.31, -0.09), (0.36, -0.2), (-0.04, -0.225)]
TRAZO = 0.05  # grosor de la firma
# La repisa, a la derecha del tablero, con el vaso de la pluma y el sello.
REPISA, REPISA_Z = (0.62, -0.36), 0.92
VASO = (0.55, -0.24)
SELLO_REPOSO = (0.66, -0.45, 0.92)

# La estructura, la grúa y el palé.
OBRA_C = (1.5, 0.25)
BLOQUE = (0.29, 0.3, 0.26)
HUECO = (1.81, -0.02, 1.68)  # centro del bloque colocado en su hueco
GRUA = (2.45, 0.85, 2.7)  # pivote del giro, a la altura del carro
PALE = (2.3, -0.55)
PALE_Z = 0.42  # tapa del palé
GANCHO_BLOQUE = 0.42  # del origen del gancho al centro del bloque colgado
GIRO_REPOSO, CARRO_REPOSO, CABLE_REPOSO, CABLE_ARRIBA = 180.0, 0.9, 0.3, 0.22
GIRO_FINAL = 210.0

# La lista, en sus propias coordenadas (plano XZ, cara hacia -y): papel, cabecera y cuatro líneas.
# Crece en vuelo (hasta ~1,6) y se posa en el tablero a 1,2 para leerse a 480 px.
LISTA_W, LISTA_H = 0.38, 0.5
LISTA_ESCALA_TABLERO, LISTA_ESCALA_VUELO = 1.2, 0.5
RENGLONES = (0.07, -0.02, -0.11, -0.2)
DELICADA, CORREGIDA = 1, 2  # índice de la línea ámbar y de la que se reescribe


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def _rx(v, a):
    x, y, z = v
    c, s = cos(a), sin(a)
    return (x, y * c - z * s, y * s + z * c)


def _ry(v, a):
    x, y, z = v
    c, s = cos(a), sin(a)
    return (x * c + z * s, y, -x * s + z * c)


def _rz(v, a):
    x, y, z = v
    c, s = cos(a), sin(a)
    return (x * c - y * s, x * s + y * c, z)


def _euler(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    return _rz(_ry(_rx(v, r[0]), r[1]), r[2])


def _suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def _mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def _suave(t):
    return t * t * (3 - 2 * t)


def _local(sitio, off):
    """Punto `off` de una figura (sitio, giro, escala) en coordenadas del mundo."""
    pos, turn, scale = sitio
    return _suma(pos, _rz(tuple(scale * c for c in off), deg(turn)))


def tablero_mundo(p):
    return _suma(TAB_C, _rx(p, deg(TAB_INCL)))


def tablero_local(p):
    return _rx(_suma(p, TAB_C, -1), -deg(TAB_INCL))


def portapapeles():
    """Centro, rotación y normal del portapapeles."""
    rot = (deg(PORTA_INCL), 0.0, deg(CLIENTE[1]))
    return _local(CLIENTE, PORTA_OFF), rot, _euler((0, -1, 0), rot)


def lista_reposo():
    centro, rot, _ = portapapeles()
    return _suma(centro, _euler((0, -0.022, -0.02), rot)), rot


def lista_tablero():
    """Posición y rotación de la lista posada en el tablero (cara hacia la normal del tablero)."""
    return tablero_mundo(LISTA_TAB), (deg(TAB_INCL - 90), 0.0, 2 * pi)


def normal_tablero():
    return _rx((0, 0, 1), deg(TAB_INCL))


def alcance(punto):
    """Giro (grados, continuo desde el reposo), carro y cable que dejan el bloque colgado en `punto`."""
    dx, dy = punto[0] - GRUA[0], punto[1] - GRUA[1]
    giro = atan2(dy, dx) * 180 / pi % 360
    return giro, hypot(dx, dy), GRUA[2] - (punto[2] + GANCHO_BLOQUE)


def colgado(giro, carro, cable):
    """Centro del bloque colgado del gancho, en el mundo, para un giro (grados), carro y cable."""
    a = deg(giro)
    return (GRUA[0] + carro * cos(a), GRUA[1] + carro * sin(a), GRUA[2] - cable - GANCHO_BLOQUE)


def bloque_pale():
    return (PALE[0], PALE[1], PALE_Z + BLOQUE[2] / 2)


def puntos_reposo():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    _, rot, _ = portapapeles()
    lista, _ = lista_reposo()
    renglon = _suma(lista, _euler((0.01, -0.01, RENGLONES[CORREGIDA]), rot))
    pts = dict(
        encarga=_local(CLIENTE, (0, 0, 1.52)),
        lista=lista,
        direccion=_local(DIRECCION, (0, 0, 1.52)),
        plano=tablero_mundo((PLANO_C[0], PLANO_C[1], 0.006)),
        constructora=_local(OBRERA, (0, 0, 1.47)),
        grua=(GRUA[0], GRUA[1], GRUA[2] + 0.35),
        estructura=(OBRA_C[0], OBRA_C[1], 1.86),
        encargo=tablero_mundo(LISTA_TAB),
        firma=tablero_mundo((0.14, -0.13, 0.012)),
        levanta=HUECO,
        corrige=renglon,
        foco=(0.15, -0.1, 1.35),
    )
    return {k: tuple(round(c, 4) for c in v) for k, v in pts.items()}


def anclas(cfg):
    """Anclas de reposo con la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in v) for k, v in ANCHORS.items()}


# Animación por fotogramas ----------------------------------------------------------------------------


def tramo(ob, f0, f1, a, b, campo="location", curva=_suave):
    """Una clave por fotograma de `a` a `b`: el movimiento sale exacto en cada pose."""
    pon = move if campo == "location" else spin
    pon(ob, *[(f, _mezcla(a, b, curva((f - f0) / (f1 - f0)))) for f in range(f0, f1 + 1)])


def vuelo(ob, f0, f1, a, ra, b, rb, sa=1.0, sb=1.0, alto=0.8, balanceo=14):
    """La lista en arco de `a` a `b`, girando de `ra` a `rb`, alabeándose y creciendo a medio camino."""
    for f in range(f0, f1 + 1):
        e = _suave((f - f0) / (f1 - f0))
        p = _suma(_mezcla(a, b, e), (0, 0, 4 * alto * e * (1 - e)))
        r = _mezcla(ra, rb, e)
        move(ob, (f, p))
        zoom(ob, (f, sa + (sb - sa) * e + LISTA_ESCALA_VUELO * sin(pi * e)))
        spin(ob, (f, (r[0], r[1] + deg(balanceo) * sin(pi * e), r[2])))


def destello(ob, f0, grande=1.6):
    """Un anillo que se abre en cuatro fotogramas y desaparece en el quinto."""
    zoom(ob, (1, HIDE), (f0 - 1, HIDE), (f0, 0.55), (f0 + 2, grande * 0.8), (f0 + 4, grande), (f0 + 5, HIDE))


def parpadeo(ob, f0, f1, paso=2):
    puntos_ = [(1, False)]
    f, on = f0, True
    while f <= f1:
        puntos_.append((f, on))
        f, on = f + paso, not on
    puntos_.append((f1 + 1, False))
    alterna(ob, *puntos_)


# Piezas ----------------------------------------------------------------------------------------------


def figura(parent, sitio, chaqueta, manos, pelo="#332435", piel="#be7556"):
    """Persona de porcelana como `piezas.persona`, con los brazos en tubo hasta donde se piden las manos."""
    pos, turn, scale = sitio
    g = group("Figura", parent, pos, (0, 0, deg(turn)), scale)
    for s in (-1, 1):
        cyl(g, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(g, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
    cyl(g, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
    for s, (codo, mano) in zip((-1, 1), manos):
        hombro = (s * 0.21, 0, 0.86)
        ball(g, hombro, 0.075, chaqueta)
        line(g, [hombro, codo, mano], 0.062, chaqueta, "Brazo", soft=True)
        ball(g, mano, 0.07, piel)
    cyl(g, (0, 0, 0.94), 0.08, 0.1, piel)
    ball(g, (0, 0, 1.13), (0.2, 0.19, 0.21), piel)
    ball(g, (0, 0.06, 1.19), (0.21, 0.17, 0.2), pelo)
    for s in (-1, 1):
        ball(g, (s * 0.075, -0.18, 1.13), (0.02, 0.012, 0.028), ink)
    return g


def hacer_lista(parent, color_nueva):
    """La lista: papel blanco con cabecera y cuatro líneas; la segunda en ámbar. Devuelve sus partes."""
    pos, rot = lista_reposo()
    g = group("Lista", parent, pos, rot)
    box(g, Z, (LISTA_W + 0.03, 0.012, LISTA_H + 0.03), CARA, 0.006)
    box(g, (0, -0.004, 0), (LISTA_W, 0.012, LISTA_H), PORCELANA, 0.006)
    box(g, (0, -0.012, 0.18), (0.24, 0.006, 0.06), CELESTE, 0.004)
    vieja = None
    for i, z in enumerate(RENGLONES):
        color = lit(amber, 1.1) if i == DELICADA else CARA
        r = group("Renglón %d" % (i + 1), g, (-0.14, -0.012, z))
        box(r, Z, (0.06, 0.006, 0.06), color, 0.004)
        box(r, (0.155, 0, 0), (0.23, 0.006, 0.065 if i != DELICADA else 0.075), color, 0.004)
        if i == CORREGIDA:
            vieja = r
    # El tachado crece de izquierda a derecha sobre la línea vieja y se borra con ella.
    tachado = group("Tachado", vieja, (-0.03, -0.008, 0))
    box(tachado, (0.155, 0, 0), (0.31, 0.006, 0.032), lit(coral, 1.3), 0.004)
    nueva = group("Renglón reescrito", g, (-0.14, -0.016, RENGLONES[CORREGIDA]))
    box(nueva, Z, (0.06, 0.006, 0.06), lit(color_nueva, 1.1), 0.004)
    box(nueva, (0.155, 0, 0), (0.23, 0.006, 0.075), lit(color_nueva, 1.1), 0.004)
    return g, vieja, tachado, nueva


def hacer_cliente(parent):
    """Quien encarga: chaqueta violeta, sosteniendo el portapapeles con las dos manos."""
    figura(parent, CLIENTE, violet, [((-0.3, -0.12, 0.6), (-0.25, -0.37, 0.6)), ((0.3, -0.12, 0.6), (0.25, -0.37, 0.6))])
    centro, rot, _ = portapapeles()
    p = group("Portapapeles", parent, centro, rot)
    box(p, Z, (0.46, 0.025, 0.6), CARA, 0.012)
    box(p, (0, -0.02, 0.27), (0.16, 0.03, 0.07), brass(rims), 0.01)


def hacer_tablero(parent):
    """Tablero de dibujo inclinado, con su repisa lateral. Devuelve el grupo del tablero (inclinado)."""
    x, y, z = TAB_C
    for s in (-1, 1):
        box(parent, (x + s * 0.6, y, 0.64), (0.06, 0.06, 0.6), rims, 0.015)
        box(parent, (x + s * 0.6, y, 0.37), (0.06, 0.5, 0.04), CARA, 0.012)
    box(parent, (x, y, 0.52), (1.2, 0.04, 0.04), rims, 0.012)
    t = group("Tablero", parent, TAB_C, (deg(TAB_INCL), 0, 0))
    box(t, (0, 0, -0.045), (TAB_W + 0.04, TAB_H + 0.04, 0.02), CARA, 0.008)
    box(t, (0, 0, -0.02), (TAB_W, TAB_H, 0.04), NIEBLA, 0.012)
    box(t, (0, -TAB_H / 2 - 0.02, 0.025), (TAB_W, 0.05, 0.06), CARA, 0.015)
    # La repisa con el vaso de la pluma.
    rx_, ry_ = REPISA
    box(parent, (rx_, ry_, REPISA_Z - 0.02), (0.36, 0.44, 0.04), NIEBLA, 0.012)
    box(parent, (rx_, ry_, (REPISA_Z - 0.04 + SUELO) / 2), (0.05, 0.05, REPISA_Z - SUELO - 0.04), rims, 0.012)
    cyl(parent, (VASO[0], VASO[1], REPISA_Z + 0.07), 0.05, 0.14, CARA, 0.012, n=32)
    return t


def hacer_plano(t):
    """El plano azul en el tablero: un alzado con tejado, ventanas y puerta, y su marco de luz (apagado)."""
    px, py = PLANO_C
    p = group("Plano", t, (px, py, 0))
    box(p, (0, 0, 0.003), (PLANO_W, PLANO_H, 0.006), blue, 0.003)
    trazo = ice
    for x0, y0, x1, y1 in ((-0.2, 0.0, 0.2, 0.0), (-0.2, 0.0, -0.2, 0.18), (0.2, 0.0, 0.2, 0.18), (-0.2, 0.18, 0.2, 0.18), (-0.24, 0.17, 0.0, 0.26), (0.0, 0.26, 0.24, 0.17)):
        largo, ang = hypot(x1 - x0, y1 - y0), atan2(y1 - y0, x1 - x0)
        box(p, ((x0 + x1) / 2, (y0 + y1) / 2, 0.008), (largo + 0.014, 0.014, 0.004), trazo, 0.002, (0, 0, ang))
    for i in range(3):
        for j in range(2):
            box(p, (-0.13 + i * 0.13, 0.05 + j * 0.07, 0.008), (0.06, 0.04, 0.004), trazo, 0.002)
    box(p, (0.0, 0.035, 0.008), (0.05, 0.07, 0.004), trazo, 0.002)
    marco = group("Marco iluminado", t, (px, py, 0))
    for dx, dy, w, h in ((0, PLANO_H / 2, PLANO_W + 0.04, 0.02), (0, -PLANO_H / 2, PLANO_W + 0.04, 0.02), (PLANO_W / 2, 0, 0.02, PLANO_H), (-PLANO_W / 2, 0, 0.02, PLANO_H)):
        box(marco, (dx, dy, 0.008), (w, h, 0.008), lit(mint, 1.7), 0.003)
    return marco


def hacer_pluma(t):
    """Pluma: punta oscura, cuerpo oscuro con anilla y capuchón celeste. El origen es la punta."""
    reposo = tablero_local((VASO[0], VASO[1], REPISA_Z + 0.02))
    g = group("Pluma", t, reposo, (-deg(TAB_INCL), 0, 0), 1.3)
    cyl(g, (0, 0, 0.035), 0.004, 0.07, CARA, 0.002, top=0.03, n=24)
    cyl(g, (0, 0, 0.21), 0.034, 0.28, CARA, 0.012, n=24)
    cyl(g, (0, 0, 0.3), 0.037, 0.025, brass(rims), 0.008, n=24)
    cyl(g, (0, 0, 0.38), 0.038, 0.13, CELESTE, 0.015, n=24)
    return g, reposo


def hacer_sello(t):
    """Sello de caucho: taco oscuro, cuerpo blanco, mango y pomo celeste. El origen es la cara que estampa."""
    reposo = tablero_local(SELLO_REPOSO)
    g = group("Sello", t, reposo, (-deg(TAB_INCL), 0, 0))
    box(g, (0, 0, 0.012), (0.24, 0.24, 0.024), CARA, 0.008)
    box(g, (0, 0, 0.06), (0.26, 0.26, 0.072), PORCELANA, 0.02)
    cyl(g, (0, 0, 0.16), 0.035, 0.14, rims, 0.01, n=24)
    ball(g, (0, 0, 0.25), 0.075, CELESTE)
    return g, reposo


def hacer_obrera(parent):
    """La constructora: chaqueta gris azulada, casco blanco y un mando en la mano alzada. Devuelve la figura y la luz."""
    g = figura(parent, OBRERA, rims, [((-0.27, -0.03, 0.62), (-0.26, -0.08, 0.46)), ((0.32, -0.16, 0.7), (0.28, -0.36, 0.84))])
    box(g, (0, -0.2, 0.74), (0.34, 0.01, 0.05), ice, 0.006)
    ball(g, (0, 0.02, 1.25), (0.24, 0.23, 0.18), PORCELANA)
    cyl(g, (0, -0.02, 1.2), 0.26, 0.03, PORCELANA, 0.012, n=48)
    box(g, (0, 0.02, 1.42), (0.05, 0.3, 0.04), CELESTE, 0.015)
    mando = group("Mando", g, (0.28, -0.4, 0.9))
    box(mando, Z, (0.11, 0.06, 0.17), CARA, 0.02)
    cyl(mando, (0.03, 0, 0.13), 0.008, 0.12, rims, 0.003, n=12)
    luz = box(mando, (0, -0.032, 0.04), (0.06, 0.01, 0.04), lit(co, 2.0), 0.004)
    return g, luz


def hacer_estructura(parent):
    """Estructura de dos plantas con la tercera empezada: pilares oscuros, forjados, muros de bloques y un hueco."""
    cx, cy = OBRA_C
    box(parent, (cx, cy, 0.375), (1.14, 0.86, 0.05), NIEBLA, 0.015)
    for k, (z0, z1) in enumerate(((0.4, 0.92), (0.97, 1.49))):
        for sx in (-0.52, 0.52):
            for sy in (-0.38, 0.38):
                box(parent, (cx + sx, cy + sy, (z0 + z1) / 2), (0.08, 0.08, z1 - z0), CARA, 0.015)
        box(parent, (cx, cy, z1 + 0.025), (1.14, 0.86, 0.05), NIEBLA, 0.015)
        for fila in range(2):
            for i, dx in enumerate((-0.31, 0, 0.31)):
                if k == 1 and fila == 1 and i == 1:
                    continue  # una ventana
                box(parent, (cx + dx, cy - 0.27, z0 + 0.13 + fila * 0.26), BLOQUE, PORCELANA, 0.02)
    # Tercera planta: dos bloques puestos, el hueco a la derecha y los pilares de atrás con sus esperas.
    for dx in (-0.31, 0):
        box(parent, (cx + dx, cy - 0.27, 1.54 + BLOQUE[2] / 2), BLOQUE, PORCELANA, 0.02)
    for sx in (-0.52, 0.52):
        box(parent, (cx + sx, cy + 0.38, 1.72), (0.08, 0.08, 0.36), CARA, 0.015)
        for k in (-1, 1):
            cyl(parent, (cx + sx + 0.02 * k, cy + 0.38, 1.98), 0.008, 0.16, rims, 0.003, n=8)
    box(parent, (cx + 0.31, cy - 0.27, 1.545), (BLOQUE[0], BLOQUE[1], 0.01), PANTALLA, 0.003)  # marca del hueco


def hacer_grua(parent):
    """Grúa torre: mástil celosía, giro con pluma, contrapluma, cabina y carro; gancho con su cable."""
    gx, gy, gz = GRUA
    box(parent, (gx, gy, 0.4), (0.46, 0.46, 0.1), CARA, 0.02)
    alto = gz - 0.12 - 0.45
    box(parent, (gx, gy, 0.45 + alto / 2), (0.18, 0.18, alto), PORCELANA, 0.02)
    paso = 0.36
    n = int(alto / paso)
    for i in range(n):
        z = 0.45 + paso * (i + 0.5)
        for cara in (-1, 1):
            box(parent, (gx, gy + cara * 0.095, z), (0.03, 0.012, 0.4), CARA, 0.004, (0, cara * (deg(27) if i % 2 else -deg(27)), 0))
        box(parent, (gx, gy, 0.45 + paso * i), (0.2, 0.2, 0.03), CARA, 0.008)
    cyl(parent, (gx, gy, gz - 0.08), 0.15, 0.06, CARA, 0.015, n=32)
    giro = group("Giro", parent, GRUA, (0, 0, deg(GIRO_REPOSO)))
    cyl(giro, (0, 0, 0.0), 0.13, 0.14, CARA, 0.02, n=32)  # corona: une el mástil con la pluma
    box(giro, (0.85, 0, 0.12), (1.72, 0.12, 0.1), PORCELANA, 0.02)
    for i in range(8):
        box(giro, (0.15 + i * 0.2, -0.062, 0.12), (0.025, 0.006, 0.09), CARA, 0.003, (0, deg(35 if i % 2 else -35), 0))
    box(giro, (-0.36, 0, 0.12), (0.72, 0.12, 0.08), PORCELANA, 0.02)
    box(giro, (-0.62, 0, 0.03), (0.2, 0.22, 0.22), CARA, 0.03)
    box(giro, (0.0, 0, 0.36), (0.1, 0.1, 0.5), PORCELANA, 0.015)
    line(giro, [(0, 0, 0.6), (1.62, 0, 0.17)], 0.008, rims, "Tirante")
    line(giro, [(0, 0, 0.6), (-0.68, 0, 0.16)], 0.008, rims, "Tirante")
    cab = group("Cabina", giro, (0.14, -0.16, 0.02))
    box(cab, Z, (0.22, 0.2, 0.22), CELESTE, 0.03)
    box(cab, (0.02, -0.102, 0.03), (0.16, 0.01, 0.1), PANTALLA, 0.006)
    carro = group("Carro", giro, (CARRO_REPOSO, 0, 0))
    box(carro, (0, 0, 0.035), (0.14, 0.13, 0.05), CARA, 0.012)
    gancho = group("Gancho", carro, (0, 0, -CABLE_REPOSO))
    box(gancho, (0, 0, -0.04), (0.1, 0.08, 0.08), CARA, 0.015)
    ring(gancho, (0, 0, -0.1), 0.035, 0.012, CELESTE, a0=pi, a1=2 * pi, rot=(pi / 2, 0, 0))
    # El cable sigue al gancho (como los cables del ascensor) y el gancho no gira con la pluma: su carga
    # mantiene la orientación del mundo, así el bloque colgado y el colocado coinciden al soltarse.
    cable = cyl(carro, (0, 0, -CABLE_REPOSO / 2), 0.01, 1, rims, 0.003, n=12)
    for canal, i, formula in (("location", 2, "z*0.5"), ("scale", 2, "-z")):
        d = cable.driver_add(canal, i).driver
        v = d.variables.new()
        v.name = "z"
        v.type = "TRANSFORMS"
        v.targets[0].id = gancho
        v.targets[0].transform_type = "LOC_Z"
        v.targets[0].transform_space = "LOCAL_SPACE"
        d.expression = formula
    d = gancho.driver_add("rotation_euler", 2).driver
    v = d.variables.new()
    v.name = "r"
    v.type = "TRANSFORMS"
    v.targets[0].id = giro
    v.targets[0].transform_type = "ROT_Z"
    v.targets[0].transform_space = "LOCAL_SPACE"
    d.expression = "-r"
    carga = group("Carga", gancho, (0, 0, -0.12))
    box(carga, (0, 0, -0.3), BLOQUE, PORCELANA, 0.02)
    box(carga, (0, 0, -0.3 + BLOQUE[2] / 2 + 0.004), (BLOQUE[0] - 0.04, BLOQUE[1] - 0.04, 0.008), CELESTE, 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            line(carga, [(0, 0, 0), (sx * 0.11, sy * 0.11, -0.3 + BLOQUE[2] / 2)], 0.006, ink, "Eslinga")
    return giro, carro, gancho, carga


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.0)
    nb = normal_tablero()

    # Quien encarga y su lista.
    hacer_cliente(parent)
    lista, vieja, tachado, nueva = hacer_lista(parent, NUEVA.get(cfg.get("nueva", "ambar"), amber))
    l0, rc = lista_reposo()
    _, _, nc = portapapeles()
    despegada = _suma(l0, nc, 0.14)
    lt, rb = lista_tablero()
    encima = _suma(lt, nb, 0.1)

    # La dirección de obra, tras el tablero, con las manos en el canto de arriba.
    figura(parent, DIRECCION, CELESTE, [((-0.32, -0.2, 0.66), (-0.27, -0.44, 0.86)), ((0.32, -0.2, 0.66), (0.27, -0.44, 0.86))])
    t = hacer_tablero(parent)
    marco = hacer_plano(t)
    pluma, pluma_reposo = hacer_pluma(t)
    sello, sello_reposo = hacer_sello(t)

    # La constructora, la estructura, el palé y la grúa.
    obrera, luz_mando = hacer_obrera(parent)
    hacer_estructura(parent)
    box(parent, (PALE[0], PALE[1], (PALE_Z + SUELO) / 2), (0.4, 0.4, PALE_Z - SUELO), CARA, 0.012)
    en_pale = group("Bloque en el palé", parent, bloque_pale())
    box(en_pale, Z, BLOQUE, PORCELANA, 0.02)
    box(en_pale, (0, 0, BLOQUE[2] / 2 + 0.004), (BLOQUE[0] - 0.04, BLOQUE[1] - 0.04, 0.008), CELESTE, 0.003)
    puesto = group("Bloque colocado", parent, HUECO)
    box(puesto, Z, BLOQUE, PORCELANA, 0.02)
    box(puesto, (0, 0, BLOQUE[2] / 2 + 0.004), (BLOQUE[0] - 0.04, BLOQUE[1] - 0.04, 0.008), CELESTE, 0.003)
    giro, carro, gancho, carga = hacer_grua(parent)

    # encargo · 3 la lista se despega · 8 vuela en arco, dando una vuelta · 22 baja al tablero · 24 se posa,
    # rebota y queda quieta en 26 · destello de 24 a 28.
    tramo(lista, 3, 8, l0, despegada)
    vuelo(lista, 8, 22, despegada, rc, encima, rb, 1.0, LISTA_ESCALA_TABLERO)
    tramo(lista, 22, 24, encima, lt, curva=lambda e: e * e)
    move(lista, (25, _suma(lt, nb, 0.025)), (26, lt))
    aterriza = ring(t, (LISTA_TAB[0], LISTA_TAB[1], 0.02), 0.3, 0.014, lit(co, 1.8))
    destello(aterriza, 24, 1.3)

    # firma · 33 la pluma sale del vaso · 37 va al plano · 44 toca · 44-62 traza la firma, que crece tras su
    # punta (9 trazos de 2 fotogramas) · 62 se levanta · 71 de vuelta en el vaso.
    arriba_vaso = tablero_local((VASO[0], VASO[1], REPISA_Z + 0.48))
    escribe = (-deg(22), deg(16), 0)
    reposo_rot = (-deg(TAB_INCL), 0, 0)
    p0 = (FIRMA[0][0], FIRMA[0][1], 0.012)
    pfin = (FIRMA[-1][0], FIRMA[-1][1], 0.012)
    tramo(pluma, 33, 37, pluma_reposo, arriba_vaso)
    tramo(pluma, 37, 42, arriba_vaso, _suma(p0, (0, 0, 0.14)))
    tramo(pluma, 37, 42, reposo_rot, escribe, "rotation_euler")
    tramo(pluma, 42, 44, _suma(p0, (0, 0, 0.14)), p0, curva=lambda e: e * e)
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(FIRMA, FIRMA[1:])):
        f = 44 + 2 * i
        move(pluma, (f + 1, ((x0 + x1) / 2, (y0 + y1) / 2, 0.012)), (f + 2, (x1, y1, 0.012)))
        largo = hypot(x1 - x0, y1 - y0)
        trazo = group("Trazo %d" % (i + 1), t, (x0, y0, 0.012), (0, 0, atan2(y1 - y0, x1 - x0)))
        box(trazo, (largo / 2, 0, 0), (largo + TRAZO, TRAZO, 0.008), lit(ice, 1.4), 0.004)
        zoom(trazo, (1, HIDE), (f, HIDE), (f + 1, (0.5, 1, 1)), (f + 2, (1, 1, 1)))
    tramo(pluma, 62, 64, pfin, _suma(pfin, (0, 0, 0.14)))
    tramo(pluma, 64, 69, _suma(pfin, (0, 0, 0.14)), arriba_vaso)
    tramo(pluma, 64, 69, escribe, reposo_rot, "rotation_euler")
    tramo(pluma, 69, 71, arriba_vaso, pluma_reposo)

    # firma · 71 el sello se alza de la repisa · 74 vuela sobre el plano girando un cuarto · 79-81 espera ·
    # 81 cae · 83 golpea (huella, marco y destello) · 84-86 se aplasta y se asienta · 86 sube · 96 en la repisa.
    sobre_repisa = tablero_local(_suma(SELLO_REPOSO, (0, 0, 0.38)))
    huella_alta = (HUELLA[0], HUELLA[1], 0.32)
    huella = (HUELLA[0], HUELLA[1], 0.006)
    gira_cuarto = (0, 0, deg(90))
    tramo(sello, 71, 74, sello_reposo, sobre_repisa)
    tramo(sello, 74, 79, sobre_repisa, huella_alta)
    tramo(sello, 74, 79, reposo_rot, gira_cuarto, "rotation_euler")
    tramo(sello, 81, 83, huella_alta, huella, curva=lambda e: e * e)
    zoom(sello, (1, 1), (83, 1), (84, (1.08, 1.08, 0.78)), (85, (0.97, 0.97, 1.08)), (86, 1))
    tramo(sello, 86, 89, huella, huella_alta)
    tramo(sello, 89, 94, huella_alta, sobre_repisa)
    tramo(sello, 89, 94, gira_cuarto, reposo_rot, "rotation_euler")
    tramo(sello, 94, 96, sobre_repisa, sello_reposo)
    marca = group("Huella", t, (HUELLA[0], HUELLA[1], 0))
    cyl(marca, (0, 0, 0.009), HUELLA_R, 0.004, lit(mint, 1.9), 0.002, n=48)
    ring(marca, (0, 0, 0.013), HUELLA_R * 0.7, 0.012, ice)
    alterna(marca, (1, False), (83, True))
    alterna(marco, (1, False), (85, True))
    golpe = ring(t, (HUELLA[0], HUELLA[1], 0.02), 0.16, 0.014, lit(mint, 2.2))
    destello(golpe, 83, 1.9)

    # levanta · 100 la grúa gira hacia el palé · 110 baja el gancho · 117-119 engancha (el bloque pasa al
    # gancho en 119) · 119 sube · 126 gira hacia la obra con la carga balanceándose · 139-144 la carga se calma ·
    # 144 baja · 150 posa, 151 rebota, 152 asentada · 153 suelta (destello) · 154 el gancho sube · 159 la
    # pluma vuelve · 165 quieta. La constructora maneja el mando desde su sitio (luz de 100 a 152).
    g1, r1, c1 = alcance(bloque_pale())
    g2, r2, c2 = alcance(HUECO)
    if g1 < GIRO_REPOSO:
        g1 += 360
    if g2 < GIRO_REPOSO:
        g2 += 360

    def mueve_grua(f0, f1, ga, gb, ra, rb_):
        tramo(giro, f0, f1, (0, 0, deg(ga)), (0, 0, deg(gb)), "rotation_euler")
        tramo(carro, f0, f1, (ra, 0, 0), (rb_, 0, 0))

    def cable(f0, f1, ca, cb, curva=_suave):
        tramo(gancho, f0, f1, (0, 0, -ca), (0, 0, -cb), curva=curva)

    mueve_grua(100, 110, GIRO_REPOSO, g1, CARRO_REPOSO, r1)
    cable(110, 117, CABLE_REPOSO, c1)
    cable(119, 126, c1, CABLE_ARRIBA)
    mueve_grua(126, 139, g1, g2, r1, r2)
    spin(carga, (126, Z), (129, (0, deg(-9), 0)), (133, (0, deg(7), 0)), (137, (0, deg(-4), 0)), (141, (0, deg(2), 0)), (144, Z))
    cable(144, 150, CABLE_ARRIBA, c2)
    move(gancho, (151, (0, 0, -(c2 - 0.025))), (152, (0, 0, -c2)))
    cable(154, 159, c2, CABLE_REPOSO)
    mueve_grua(159, 165, g2, GIRO_FINAL, r2, CARRO_REPOSO)
    alterna(en_pale, (1, True), (119, False))
    alterna(carga, (1, False), (119, True), (153, False))
    alterna(puesto, (1, False), (153, True))
    coloca = ring(parent, (HUECO[0], HUECO[1], HUECO[2] + BLOQUE[2] / 2 + 0.02), 0.26, 0.016, lit(mint, 2.0))
    destello(coloca, 153, 1.6)
    parpadeo(luz_mando, 100, 152)
    gira = deg(OBRERA[1])
    spin(obrera, (100, (0, 0, gira)), (106, (0, 0, gira + deg(15))), (159, (0, 0, gira + deg(15))), (165, (0, 0, gira)))

    # corrige · 168 la lista se alza del tablero · 170 vuelve en arco a las manos · 183 en el portapapeles ·
    # 185 se tacha la tercera línea · 191 se borra · 193 se reescribe en otro color (lista en 197) · 199 se
    # despega · 202 vuela al tablero · 215 se posa, 216 rebota, 217 quieta (destello 215-219). La dirección no
    # se mueve en ningún momento.
    tramo(lista, 168, 170, lt, encima)
    vuelo(lista, 170, 181, encima, rb, despegada, rc, LISTA_ESCALA_TABLERO, 1.0)
    tramo(lista, 181, 183, despegada, l0, curva=lambda e: e * e)
    zoom(tachado, (1, HIDE), (185, HIDE), (186, (0.3, 1, 1)), (187, (0.6, 1, 1)), (188, (0.85, 1, 1)), (189, (1, 1, 1)))
    zoom(vieja, (1, 1), (191, 1), (192, (0.5, 1, 1)), (193, (0.0001, 1, 1)), (194, HIDE))
    zoom(nueva, (1, HIDE), (193, HIDE), (194, (0.25, 1, 1)), (195, (0.55, 1, 1)), (196, (0.85, 1, 1)), (197, (1, 1, 1)))
    tramo(lista, 199, 202, l0, despegada)
    vuelo(lista, 202, 213, despegada, rc, encima, rb, 1.0, LISTA_ESCALA_TABLERO)
    tramo(lista, 213, 215, encima, lt, curva=lambda e: e * e)
    move(lista, (216, _suma(lt, nb, 0.025)), (217, lt))
    otra = ring(t, (LISTA_TAB[0], LISTA_TAB[1], 0.02), 0.3, 0.014, lit(co, 1.8))
    zoom(otra, (1, HIDE), (214, HIDE), (215, 0.55), (217, 1.05), (218, 1.3), (219, HIDE))
    return dict(ACCIONES)
