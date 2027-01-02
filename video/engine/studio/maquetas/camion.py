"""El camión de la mudanza: un ropero viaja con dos notas; la de fuera cambia por el camino y la de dentro no.

Un camión de plataforma verde botella, de perfil y muy largo, con cabina redondeada, seis ruedas y barandillas de
latón. La carga es un ropero de nogal con puerta de cristal: dentro se ve desde la primera pose la nota cian. Al fondo,
el muelle de carga y un árbol; delante, un cajón de madera y dos cajas de cartón. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  viaje    1 el ropero sube de espaldas por la rampa (3-11) y la suspensión cede (11-14)              reposo 15-16
          17 el operario saca la nota ámbar y la cuelga fuera (25); se balancea y se guarda la rampa  reposo 31-32
          33 el camión avanza y frena en seco (38); la ámbar vuela al cajón y entra la violeta (44)   reposo 47-48
          49 sale la rampa, el ropero baja (57), se abre la puerta y sale la nota cian, grande        reposo 62-64

La escena está girada `ESC` grados: la cámara ve el camión de perfil y un poco de su morro. El cristal es barato: un
marco abierto con brillos dibujados.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import D, Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, rims, ring

CAMERA = (7.4, 1.35, -8, 12)
ACCIONES = dict(viaje=[1, 64])
# El ropero en la rampa y al pasar el canto; la ámbar en alto y en lo peor del balanceo (con la rampa extendida); el
# camión pasado de largo; la ámbar en el aire; la rampa al salir; el ropero al bajar; la puerta de frente; la cian
# pasada de largo.
EXTREMOS = [3, 7, 10, 24, 26, 28, 37, 38, 42, 51, 55, 57, 61]
LATE_ANCHORS = {"fuera": 26}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "fuera": (-1.1783, 0.2443, 1.9),  # el centro de la nota colgada (26-39 y 44-52)
    "dentro": (-1.0407, -2.396, 1.38),  # dentro de la cian tras el cristal (1-3) y dentro de la cian grande (61-64)
    "viaje": (1.4348, -0.6195, 1.32),  # la puerta de la cabina (siempre)
    "foco": (-0.1442, 0.0413, 1.55),  # entre el ropero y la cabina
}

FIN = ACCIONES["viaje"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (16, 32, 48, 64)
ESC = -16  # giro de la escena en el mundo; la cámara queda 8 grados a su derecha y ve un poco el morro
GIRO = "rotation_euler"

VERDE, VERDE_2, VERDE_3 = "#4f9468", "#3b7551", "#6fb088"
MARFIL, CREMA = "#f1e7d0", "#e8dcc4"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#96623c", "#4c2c1b"
MADERA, MADERA_2, MADERA_3 = "#d3ab74", "#bd9159", "#94683f"
CARTON, CARTON_2 = "#cfa476", "#b98b5b"
ASFALTO, ACERA, RAYA = "#8b95a1", "#c9d1d6", "#e9edee"
GOMA, GOMA_2, HIERRO = "#2b2f36", "#444b55", "#5b6672"
AMBAR, AMBAR_2 = "#f0a73c", "#c47d1c"
VIOLETA, VIOLETA_2 = "#7a5cc0", "#553c98"
CIAN, CIAN_2 = "#19c2dc", "#0b7f97"
TINTA, TINTA_2 = "#2f4f8f", "#223c70"
PIEL, PIEL_2, PELO = "#be7556", "#e0a67c", "#241c20"
LILA, BRILLO, VIDRIO = "#a9a3c9", "#f4fbfc", "#a9cfdc"
MURO, MURO_2, PIZARRA = "#e6dccb", "#cfc2ac", "#7f93a4"
HOJA, HOJA_2, TRONCO = "#5d9a6b", "#7cb585", "#8a6547"

SUELO = 0.37  # la calzada, sobre la tapa de la peana
# Camión: x a lo largo (el morro, a +x), y hacia el fondo. Las alturas son del mundo.
YC, MEDIO, TAPA = 0.38, 0.57, 1.10  # eje, medio ancho y altura de la plataforma
EJE = (0.3, YC, 0.64)  # punto alrededor del que cabecea la caja
RADIO, EJES = 0.25, (-1.78, -1.22, 1.55)
ATRAS, DELANTE = -0.2, 0.2  # dónde está el camión antes y después de avanzar
# Ropero: origen en el suelo, entre las ruedas.
WX = -0.3
W_ARRIBA, W_ABAJO = 0.36, -1.62  # su sitio en la plataforma y en la calle
BATALLA = 0.19
GANCHO = (-0.9, -0.42, 1.2)
PUERTA = (0.44, -0.297, 0.36)
CIAN_DENTRO, CIAN_FUERA = (0.0, -0.03, 0.855), (0.28, -0.92, 1.0)
CRECE = 2.4
# Rampa: origen en el canto de arriba; se guarda debajo de la plataforma.
LARGO, CANTO = 1.24, -0.215
GUARDADA = (1.045, 0.925)
CAJON = (-1.95, -1.2)
NOTA_L, NOTA_A = 0.84, 0.6


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def redondea(puntos_, n=6):
    """Contorno con las esquinas curvas: cada punto es (a, b, cuánto se recorta)."""
    salida = []
    for i, (a, b, r) in enumerate(puntos_):
        if not r:
            salida.append((a, b))
            continue
        lados = []
        for q in (puntos_[i - 1], puntos_[(i + 1) % len(puntos_)]):
            d = hypot(q[0] - a, q[1] - b)
            lados.append((a + (q[0] - a) * r / d, b + (q[1] - b) * r / d))
        (x0, y0), (x1, y1) = lados
        for k in range(n + 1):
            t = k / n
            u, v, w = (1 - t) ** 2, 2 * t * (1 - t), t * t
            salida.append((u * x0 + v * a + w * x1, u * y0 + v * b + w * y1))
    return salida


# El camión: avance, suspensión (+ arriba) y cabeceo (+ el morro abajo).
AVANCE = pista((1, ATRAS), *valores_gesto(33, 38, ATRAS, DELANTE, 0.08, 0.05), (FIN, DELANTE))
MUELLE = pista((1, 0.05), (10, 0.05), (12, -0.055), (14, 0.02), (15, 0.0), (52, 0.0), (55, 0.07),
               (57, 0.04), (59, 0.05))
CABECEO = pista((33, 0.0), (35, -1.6), (36, -1.6), (39, 3.2), (41, -1.5), (43, 0.7), (45, 0.0))


def en_caja(p, f):
    """De la plataforma (coordenadas del camión) a la escena."""
    a = deg(CABECEO(f))
    x, z = p[0] - EJE[0], p[2] - EJE[2]
    return EJE[0] + x * cos(a) + z * sin(a) + AVANCE(f), p[1], EJE[2] - x * sin(a) + z * cos(a) + MUELLE(f)


def caida(f):
    """Inclinación de la rampa extendida, en radianes: el pie siempre toca la calzada."""
    return asin((TAPA - 0.008 + MUELLE(f) - SUELO) / LARGO)


APOYA = pista((25, 1.0), (27, 0.0), (51, 0.0), (52, 1.0))  # 1, apoyada en la calzada; 0, horizontal
GUARDA = pista((28, 0.0), (31, 1.0), (49, 1.0), (51, 0.0))  # 1, debajo de la plataforma


def rampa(f):
    """(sitio en el camión, inclinación) de la rampa."""
    a, b = APOYA(f), GUARDA(f)
    return (WX, mezcla(CANTO, GUARDADA[0], b), mezcla(GUARDADA[1], TAPA - 0.008, a)), a * caida(f)


def piso(y, f):
    """Altura en la escena de lo que pisa el ropero."""
    arriba = TAPA + MUELLE(f)
    if y >= CANTO:
        return arriba
    return max(SUELO, arriba - (CANTO - y) * sin(caida(f)) / cos(caida(f)))


SUBE = pista((1, W_ABAJO), (3, W_ABAJO - 0.09), (11, W_ARRIBA + 0.06), (13, W_ARRIBA), (49, W_ARRIBA),
             (52, W_ARRIBA + 0.09), (57, W_ABAJO))
MECE = pista((11, 0.0), (12, -2.2), (14, 0.8), (15, 0.0), (24, 0.0), (26, -2.0), (28, 1.2), (30, 0.0), (43, 0.0),
             (45, -1.6), (46, 0.7), (47, 0.0), (56, 0.0), (58, 2.0), (60, -0.9), (61, 0.0))


def ropero(f):
    """(sitio, vuelco, ladeo) del ropero: sus dos pares de ruedas pisan siempre algo."""
    y, vuelco = SUBE(f), 0.0
    for _ in range(12):
        y0, y1 = y - BATALLA * cos(vuelco), y + BATALLA * cos(vuelco)
        z0, z1 = piso(y0, f), piso(y1, f)
        vuelco = atan2(z1 - z0, y1 - y0)
    return en_caja((WX, y, (z0 + z1) / 2 - MUELLE(f)), f), vuelco, deg(MECE(f) + CABECEO(f))


def en_ropero(p, f):
    """Un punto del ropero, en la escena."""
    sitio, vuelco, ladeo = ropero(f)
    y, z = p[1] * cos(vuelco) - p[2] * sin(vuelco), p[1] * sin(vuelco) + p[2] * cos(vuelco)
    return suma(sitio, (p[0] * cos(ladeo) + z * sin(ladeo), y, -p[0] * sin(ladeo) + z * cos(ladeo)))


# Las notas de fuera. El origen es la anilla; en la mano van en coordenadas de la plataforma.
EN_MANO = (-1.5, 0.0, 1.98)
COLGADA = (WX + GANCHO[0], W_ARRIBA + GANCHO[1], TAPA + GANCHO[2])
TIRADA = (CAJON[0], CAJON[1] + 0.03, SUELO + 0.8)
AMBAR_SUBE = pista((20, EN_MANO), (21, suma(EN_MANO, (-0.04, 0, -0.07))), (24, suma(COLGADA, (0, 0, 0.1))),
                   (25, COLGADA))
VIOLETA_SUBE = pista((41, EN_MANO), (43, suma(COLGADA, (0, 0, 0.1))), (44, COLGADA))
AMBAR_K = pista((17, HIDE), (18, 0.4), (19, 0.85), (20, 1.0))
VIOLETA_K = pista((39, HIDE), (40, 0.5), (41, 1.0))
AMBAR_G = pista((20, 0.0), (21, 7.0), (23, -9.0), (25, 0.0), (26, -14.0), (28, 12.0), (30, -5.0), (31, 0.0), (33, 0.0),
                (35, 12.0), (38, -14.0), (39, 0.0), (42, 38.0), (45, -4.0), (46, -11.0), (47, -7.0))
VIOLETA_G = pista((41, 0.0), (42, -8.0), (44, 0.0), (45, -10.0), (46, 4.0), (47, 0.0), (50, 0.0), (53, -8.0), (55, 9.0),
                  (57, -12.0), (59, 7.0), (61, -2.0), (62, 0.0))
SUELTA = (39, 45)
DESCUELGA = suma(en_ropero(GANCHO, SUELTA[0] + 1), (-0.05, -0.04, 0.09))
VUELO = dict(valores_lanza(SUELTA[0] + 1, SUELTA[1], DESCUELGA, TIRADA, 0.3))


def nota_ambar(f):
    if f < 25:
        return en_caja(AMBAR_SUBE(f), f)
    if f <= SUELTA[0]:
        return en_ropero(GANCHO, f)
    return VUELO[f] if f in VUELO else suma(TIRADA, (0, 0, 0.06 if f == SUELTA[1] + 1 else 0.0))


def nota_violeta(f):
    return en_caja(VIOLETA_SUBE(f), f) if f < 44 else en_ropero(GANCHO, f)


# La puerta y la nota cian. La puerta ya está abierta cuando la nota pasa.
ABRE = pista((55, 0.0), (56, 14.0), (57, 78.0), (58, 128.0), (59, 160.0), (60, 146.0), (61, 150.0))
SALE = pista((56, 0.0), (57, -0.02), (58, 0.02), (61, 1.08), (62, 1.0))


def cian(f):
    """(sitio en el ropero, tamaño) de la nota de dentro."""
    t = SALE(f)
    return tuple(p + (q - p) * t for p, q in zip(CIAN_DENTRO, CIAN_FUERA)), 1 + (CRECE - 1) * max(0.0, t)


# Quien carga: va de pie en la plataforma y no se mueve del sitio; trabajan los brazos.
ESCALA, HOMBRO, BRAZO = 0.82, (0.24, -0.02, 0.86), 0.43
OPERARIO = (-1.86, 0.3)
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
VEN = {s: (s * 0.36, -0.34, 1.04) for s in (-1, 1)}
ACA = {s: (s * 0.24, -0.36, 0.7) for s in (-1, 1)}
RUMBO = pista((1, 30.0), (16, 30.0), (19, 0.0), (25, 0.0), (29, 14.0), (34, 14.0), (38, 0.0), (48, 0.0), (52, 24.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen).
CABEZA = pista((1, (14, 0, 14)), (6, (6, 0, 14)), (11, (-2, 0, 18)), (13, (10, 0, 14)), (15, (0, 0, 6)),
               (16, (0, 0, 6)), (19, (22, 0, 0)), (24, (-10, 0, 34)), (28, (4, 10, 34)), (31, (0, 0, 10)),
               (33, (0, 0, 10)), (35, (-8, 0, 0)), (38, (16, 0, 24)), (40, (6, 0, 6)), (41, (24, -8, -20)),
               (44, (-10, 0, 34)), (47, (0, 0, 14)), (50, (0, 0, 14)), (53, (8, 0, 20)), (57, (22, 0, 14)),
               (61, (12, 8, 10)))
BOTE = pista((11, 0.0), (13, 0.05), (14, 0.0), (37, 0.0), (39, 0.04), (40, 0.0), (57, 0.0), (59, 0.09), (61, 0.0))
AGARRE = {1: (-NOTA_L / 2, 0.0, -0.3), -1: (-NOTA_L / 2, 0.0, -0.5)}


def _en_nota(lado, sube, talla):
    return lambda f: suma(sube(f), tuple(c * max(talla(f), 0.4) for c in AGARRE[lado]))


AMBAR_D, AMBAR_I = _en_nota(1, AMBAR_SUBE, AMBAR_K), _en_nota(-1, AMBAR_SUBE, AMBAR_K)
VIOLETA_D, VIOLETA_I = _en_nota(1, VIOLETA_SUBE, VIOLETA_K), _en_nota(-1, VIOLETA_SUBE, VIOLETA_K)


def _baranda(_):
    return -2.24, 0.24, 1.45


# Cada mano va a un punto del cuerpo («c», sin escalar) o de la plataforma («e», función de la pose).
MANOS = {
    1: ((1, "c", VEN[1]), (3, "c", ACA[1]), (5, "c", VEN[1]), (7, "c", ACA[1]), (9, "c", VEN[1]), (11, "c", ACA[1]),
        (12, "c", (0.5, -0.24, 0.8)), (15, "c", CAIDA[1]), (17, "c", CAIDA[1]), (19, "e", AMBAR_D),
        (25, "e", AMBAR_D), (28, "c", CAIDA[1]), (35, "c", CAIDA[1]), (38, "e", AMBAR_D), (39, "e", AMBAR_D),
        (41, "e", VIOLETA_D), (44, "e", VIOLETA_D), (47, "c", CAIDA[1]), (51, "c", CAIDA[1]),
        (54, "c", (0.5, -0.3, 0.74)), (58, "c", (0.5, -0.3, 0.7)), (61, "c", CAIDA[1])),
    -1: ((1, "c", ACA[-1]), (3, "c", VEN[-1]), (5, "c", ACA[-1]), (7, "c", VEN[-1]), (9, "c", ACA[-1]),
         (11, "c", VEN[-1]), (12, "c", (-0.54, -0.2, 0.84)), (15, "c", CAIDA[-1]), (17, "c", CAIDA[-1]),
         (19, "e", AMBAR_I), (21, "e", AMBAR_I), (24, "c", (-0.5, -0.22, 0.72)), (28, "c", CAIDA[-1]),
         (33, "c", CAIDA[-1]), (34, "e", _baranda), (38, "e", _baranda), (40, "e", VIOLETA_I), (41, "e", VIOLETA_I),
         (43, "c", (-0.5, -0.22, 0.72)), (47, "c", CAIDA[-1]), (51, "c", CAIDA[-1]), (54, "c", (-0.44, -0.12, 1.24)),
         (56, "c", (-0.6, -0.1, 1.06)), (58, "c", (-0.4, -0.12, 1.25)), (60, "c", (-0.58, -0.1, 1.08)),
         (62, "c", (-0.5, -0.12, 1.18))),
}


def al_cuerpo(p, f):
    """Un punto de la plataforma, medido en el cuerpo del operario."""
    x, y = gira((p[0] - OPERARIO[0], p[1] - OPERARIO[1]), -RUMBO(f))
    return x / ESCALA, y / ESCALA, (p[2] - TAPA - BOTE(f)) / ESCALA


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    def sitio(punto):
        return al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
    filas = MANOS[lado]
    a, b = next(((a, b) for a, b in zip(filas, filas[1:]) if a[0] <= f <= b[0]), (filas[-1], filas[-1]))
    p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
    d = tuple(q - h for q, h in zip(p, (lado * HOMBRO[0], *HOMBRO[1:])))
    return apunta(d), (1, 1, max(0.8, hypot(*d) / BRAZO))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        fuera=(COLGADA[0], COLGADA[1] - 0.03, COLGADA[2] - 0.1 - NOTA_A / 2),
        dentro=(WX - 0.04, W_ABAJO + CIAN_FUERA[1] - 0.05, 1.38),
        viaje=(1.55, YC - 0.58, 1.32),
        foco=(-0.15, 0.0, 1.55),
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


def ladea(ob, valor):
    """Giro de lado, en grados."""
    graba(ob, GIRO, lambda f: (0, deg(valor(f)), 0))


# Piezas ----------------------------------------------------------------------------------------------


def chapa(par, contorno, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.012, huecos=()):
    """Contorno plano con grueso y, si hace falta, con huecos: los contornos son puntos (a, b)."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for vuelta in (contorno, *huecos):
        sp = datos.splines.new("POLY")
        sp.points.add(len(vuelta) - 1)
        for p, (a, b) in zip(sp.points, vuelta):
            p.co = (a, b, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def hacer_calle(e):
    """Calzada gris con su línea de trazos, acera al fondo y raya de borde delante."""
    cyl(e, (0, 0, SUELO - 0.008), 2.88, 0.016, ASFALTO, 0.004, n=112)
    for k in range(6):
        box(e, (-2.2 + k * 0.88, -0.74, SUELO + 0.001), (0.5, 0.075, 0.008), RAYA, 0.002)
    box(e, (0, -2.16, SUELO + 0.001), (3.5, 0.06, 0.008), RAYA, 0.002)
    r, y0 = 2.84, 1.12
    a0 = asin(y0 / r)
    arco = [(r * cos(a0 + (pi - 2 * a0) * i / 40), r * sin(a0 + (pi - 2 * a0) * i / 40)) for i in range(41)]
    chapa(e, arco, 0.09, ACERA, (0, 0, SUELO + 0.03), Z, "Acera", 0.015)


def hacer_muelle(e):
    """Muelle de carga: nave clara con persiana, topes de goma, marquesina y farol."""
    x, y, frente = 0.9, 1.78, 1.44
    box(e, (x, y, 1.9), (2.42, 0.66, 2.94), MURO, 0.04)
    box(e, (x, y, 3.41), (2.5, 0.7, 0.12), PIZARRA, 0.03)
    box(e, (x, y, 3.49), (2.36, 0.52, 0.06), MURO_2, 0.02)
    box(e, (x, frente + 0.005, 0.76), (2.44, 0.05, 0.68), MURO_2, 0.015)  # zócalo, a la altura de la plataforma
    box(e, (x, frente - 0.05, 1.09), (2.3, 0.2, 0.07), HIERRO, 0.02)
    for dx in (-0.8, 0.0, 0.8):
        box(e, (x + dx, frente - 0.06, 0.86), (0.2, 0.12, 0.3), GOMA, 0.03)
    box(e, (x, frente - 0.005, 1.86), (1.66, 0.05, 1.42), PIZARRA, 0.02)
    for k in range(8):  # lamas de la persiana
        box(e, (x, frente - 0.034, 1.22 + k * 0.165), (1.5, 0.03, 0.15), NIEBLA if k % 2 else PORCELANA, 0.012)
    box(e, (x, frente - 0.18, 2.74), (2.0, 0.42, 0.07), VERDE_2, 0.02, (deg(12), 0, 0))
    for s in (-1, 1):
        line(e, [(x + s * 0.9, frente, 3.02), (x + s * 0.9, frente - 0.34, 2.72)], 0.014, brass(rims))
    cyl(e, (x - 1.05, frente - 0.07, 2.42), 0.09, 0.05, brass(), 0.01, n=24, top=0.05)
    ball(e, (x - 1.05, frente - 0.07, 2.36), 0.07, lit("#ffe9b8", 0.9), n=18)
    box(e, (x - 1.05, frente - 0.02, 2.47), (0.05, 0.1, 0.05), brass(), 0.01)


def hacer_arbol(e):
    """Árbol de la acera. Devuelve la copa, que se cimbrea."""
    x, y = -1.66, 1.62
    cyl(e, (x, y, SUELO + 0.1), 0.24, 0.08, MURO_2, 0.02, n=32)
    cyl(e, (x, y, 1.35), 0.095, 2.0, TRONCO, 0.02, n=20, top=0.06)
    copa = group("Copa", e, (x, y, 2.0))
    for dx, dy, dz, r, color in ((0, 0, 0.95, 0.58, HOJA), (-0.37, 0.02, 0.6, 0.41, HOJA_2),
                                 (0.42, 0.02, 0.62, 0.42, HOJA), (0.12, -0.2, 0.5, 0.4, HOJA_2),
                                 (-0.12, -0.16, 1.1, 0.4, HOJA_2)):
        ball(copa, (dx, dy, dz), r, color, n=28)
    return copa


def hacer_cajas(e):
    """Dos cajas de cartón con precinto, a la derecha. Devuelve el grupo que da el respingo."""
    g = group("Cajas", e, (1.86, -1.36, SUELO), (0, 0, deg(-9)))
    for x, y, z, w, h, giro in ((0, 0, 0, 0.56, 0.4, 0), (-0.03, 0.01, 0.4, 0.42, 0.3, 14)):
        c = group("Caja", g, (x, y, z), (0, 0, deg(giro)))
        box(c, (0, 0, h / 2), (w, w * 0.82, h), CARTON, 0.018)
        box(c, (0, 0, h / 2 + 0.002), (0.09, w * 0.82 + 0.01, h + 0.004), CREMA, 0.003)
        box(c, (-w * 0.3, -w * 0.41 - 0.002, h * 0.3), (w * 0.24, 0.008, h * 0.26), CARTON_2, 0.002)
    return g


def hacer_cajon(e):
    """Cajón abierto de tablas donde cae la nota vieja."""
    g = group("Cajón", e, (*CAJON, SUELO))
    box(g, (0, 0, 0.03), (0.94, 0.3, 0.03), MADERA_3, 0.006)
    for y in (-0.16, 0.16):
        for z in (0.085, 0.225):
            box(g, (0, y, z), (0.98, 0.03, 0.12), MADERA if z < 0.2 else MADERA_2, 0.01)
    for x in (-0.485, 0.485):
        box(g, (x, 0, 0.15), (0.03, 0.29, 0.25), MADERA_2, 0.01)
        for y in (-0.176, 0.176):
            box(g, (x * 0.93, y, 0.15), (0.07, 0.014, 0.3), brass(), 0.005)
    return g


def hacer_rueda(par, x, s):
    """Rueda con neumático, llanta marfil y tuercas. Devuelve el grupo que rueda."""
    g = group("Rueda", par, (x, YC + s * 0.42, SUELO + RADIO))
    cyl(g, Z, RADIO, 0.2, GOMA, 0.035, FRONT, n=48)
    if s > 0:
        return g
    cyl(g, (0, -0.095, 0), 0.165, 0.03, MARFIL, 0.01, FRONT, n=40)
    ring(g, (0, -0.108, 0), 0.15, 0.012, brass(), rot=FRONT)
    cyl(g, (0, -0.118, 0), 0.06, 0.04, brass(), 0.012, FRONT, n=24)
    for k in range(5):
        a = k * 2 * pi / 5
        cyl(g, (0.105 * cos(a), -0.112, 0.105 * sin(a)), 0.02, 0.02, HIERRO, 0.004, FRONT, n=8)
    return g


def hacer_plataforma(c):
    """Bastidor, plataforma de tablas, cabecero y barandillas de latón. Queda libre el paso de la rampa."""
    y0, y1 = YC - MEDIO, YC + MEDIO
    for y in (-0.24, 0.24):
        box(c, (-0.05, YC + y, 0.8), (4.2, 0.1, 0.11), HIERRO, 0.02)
    box(c, (-0.75, YC, 1.037), (3.1, 2 * MEDIO, 0.108), VERDE, 0.025)
    for k in range(9):
        box(c, (-2.095 + k * 0.336, YC, 1.085), (0.322, 2 * MEDIO - 0.09, 0.03), MADERA if k % 2 else MADERA_2, 0.006)
    box(c, (-0.75, y0 - 0.001, 1.037), (3.0, 0.014, 0.04), MARFIL, 0.005)
    for x in (-2.2, -1.0, 0.45):  # reflectantes
        box(c, (x, y0 - 0.006, 1.037), (0.1, 0.02, 0.055), lit(amber, 0.6), 0.006)
    box(c, (-2.13, YC - 0.36, 0.76), (0.025, 0.28, 0.42), GOMA_2, 0.008)  # faldilla
    box(c, (0.6, YC - 0.36, 0.83), (0.42, 0.34, 0.26), VERDE_2, 0.03)  # caja de herramientas
    box(c, (0.6, YC - 0.535, 0.87), (0.12, 0.02, 0.04), brass(), 0.006)
    # Cabecero, tras la cabina.
    for y in (y0 + 0.07, y1 - 0.07):
        box(c, (0.74, y, 1.45), (0.06, 0.07, 0.7), VERDE_2, 0.015)
    for z in (1.2, 1.4, 1.6, 1.79):
        box(c, (0.74, YC, z), (0.05, 2 * MEDIO - 0.2, 0.07), VERDE_3, 0.015)
    # Barandillas.
    laton = brass(gold)
    ya, yb = y0 + 0.04, y1 - 0.04
    for x, y in ((-2.24, ya), (-1.64, ya), (-1.0, ya), (0.36, ya), (-2.24, YC), (-2.24, yb), (-1.5, yb), (-0.75, yb),
                 (0.0, yb)):
        cyl(c, (x, y, 1.27), 0.022, 0.36, laton, 0.006, n=16)
        ball(c, (x, y, 1.455), 0.033, laton, n=14)
    for z in (1.29, 1.42):
        line(c, [(-1.0, ya, z), (-2.24, ya, z), (-2.24, yb, z), (0.72, yb, z)], 0.015, laton)
        line(c, [(0.36, ya, z), (0.72, ya, z)], 0.015, laton)
    # Mantas de mudanza, junto al cabecero.
    for k, color in enumerate((TINTA, CREMA, LILA)):
        box(c, (0.5, YC + 0.12, 1.135 + k * 0.072), (0.32, 0.5 - k * 0.03, 0.068), color, 0.03)


def contorno_cabina():
    arco = [(1.55 + 0.35 * cos(a), 0.66 + 0.35 * sin(a), 0) for a in (pi - pi * i / 16 for i in range(17))]
    return redondea([(0.92, 0.66, 0.04), *arco, (2.2, 0.66, 0.08), (2.24, 1.2, 0.12), (2.06, 2.17, 0.27),
                     (0.92, 2.2, 0.2)])


def hacer_cabina(c):
    """Cabina redondeada con ventanilla, parabrisas, faros, retrovisor y escape. Devuelve la cabeza de quien conduce."""
    y0 = YC - 0.55
    silueta = contorno_cabina()
    ventana = redondea([(1.2, 1.5, 0.07), (2.02, 1.5, 0.07), (1.93, 1.98, 0.12), (1.2, 1.98, 0.12)])
    chapa(c, silueta, 0.875, VERDE, (0, 0.4925, 0), nombre="Cabina", canto=0.045)
    chapa(c, silueta, 0.22, VERDE, (0, y0 + 0.11, 0), nombre="Costado", canto=0.035, huecos=(ventana,))
    box(c, (1.6, 0.043, 1.74), (0.9, 0.012, 0.56), PANTALLA, 0.003)
    line(c, [(a, y0 + 0.002, b) for a, b in ventana], 0.02, MARFIL, "Marco", True)
    # Puerta: junta, tirador, franja y estribo.
    box(c, (1.565, y0 - 0.001, 1.33), (1.24, 0.014, 0.09), MARFIL, 0.005)
    puerta = redondea([(1.13, 1.06, 0.04), (1.13, 2.05, 0.1), (1.98, 2.05, 0.12), (2.1, 1.44, 0.06),
                       (2.03, 1.06, 0.05)])
    line(c, [(a, y0 - 0.009, b) for a, b in puerta], 0.007, VERDE_2, "Junta", True)
    box(c, (1.25, y0 - 0.02, 1.2), (0.15, 0.035, 0.035), brass(), 0.012)
    box(c, (1.06, y0 + 0.04, 0.6), (0.26, 0.2, 0.05), HIERRO, 0.012)
    # Morro: parabrisas, parrilla, faros y parachoques.
    box(c, (2.17, YC, 1.58), (0.03, 0.86, 0.56), PANTALLA, 0.012, (0, deg(-10.5), 0))
    box(c, (2.225, YC, 1.03), (0.04, 0.5, 0.2), HIERRO, 0.012)
    for s in (-1, 1):
        cyl(c, (2.225, YC + s * 0.41, 1.0), 0.085, 0.07, brass(), 0.015, (0, pi / 2, 0), n=28)
        ball(c, (2.262, YC + s * 0.41, 1.0), (0.035, 0.068, 0.068), lit("#fff0c4", 1.0), n=18)
    box(c, (2.21, YC, 0.65), (0.19, 1.16, 0.13), MARFIL, 0.04)
    line(c, [(2.12, y0, 1.86), (2.13, y0 - 0.11, 1.84)], 0.014, brass(rims))
    box(c, (2.13, y0 - 0.13, 1.76), (0.045, 0.09, 0.24), VERDE_2, 0.018)
    # Techo y escape.
    visera = redondea([(1.0, 2.16, 0), (1.0, 2.27, 0.05), (1.3, 2.37, 0.1), (1.78, 2.2, 0.06), (1.8, 2.16, 0)])
    chapa(c, visera, 0.72, MARFIL, (0, YC, 0), nombre="Deflector", canto=0.02)
    cyl(c, (0.84, YC + 0.44, 1.7), 0.035, 1.4, brass(rims), 0.008, n=20)
    cyl(c, (0.84, YC + 0.44, 2.4), 0.046, 0.08, HIERRO, 0.01, n=20)
    # Quien conduce: un busto acodado en la ventanilla.
    g = group("Conductor", c, (1.55, -0.06, 1.46))
    cyl(g, (0, 0.02, 0.05), 0.13, 0.16, CREMA, 0.03, n=28, top=0.1)
    cyl(g, (0.13, -0.09, 0.055), 0.042, 0.34, CREMA, 0.014, (0, pi / 2, 0), n=20)
    ball(g, (0.31, -0.09, 0.055), 0.05, PIEL_2, n=16)
    n = group("Cabeza", g, (0, 0, 0.12))
    ball(n, (0, 0, 0.13), (0.125, 0.12, 0.135), PIEL_2)
    ball(n, (0, 0.03, 0.165), (0.132, 0.115, 0.12), "#8a5a3a")
    cyl(n, (0, 0, 0.235), 0.125, 0.07, TINTA, 0.025, n=28, top=0.1)
    box(n, (0, -0.13, 0.212), (0.17, 0.12, 0.02), TINTA_2, 0.008)
    for s in (-1, 1):
        ball(n, (s * 0.046, -0.113, 0.13), (0.014, 0.009, 0.019), ink, n=12)
    return n


def hacer_rampa(c):
    """Rampa de chapa con estrías y bordes de latón; el origen, en el canto de arriba."""
    g = group("Rampa", c)
    largo = LARGO - 0.03
    box(g, (0, -0.03 - largo / 2, -0.03), (1.08, largo - 0.016, 0.036), HIERRO, 0.008)
    for k in range(8):
        box(g, (0, -0.1 - k * 0.148, -0.009), (0.94, 0.05, 0.018), NIEBLA, 0.004)
    for s in (-1, 1):
        box(g, (s * 0.525, -0.03 - largo / 2, -0.004), (0.045, largo - 0.004, 0.075), brass(), 0.012)
    graba(g, "location", lambda f: rampa(f)[0])
    graba(g, GIRO, lambda f: (rampa(f)[1], 0, 0))


def hacer_ropero(e):
    """Ropero de nogal abierto por delante, con su barra, su puerta de cristal y el brazo donde cuelga la nota.
    Devuelve (grupo, puerta, nota cian, varilla)."""
    g = group("Ropero", e)
    for x in (-0.38, 0.38):
        for y in (-BATALLA, BATALLA):
            cyl(g, (x, y, 0.055), 0.055, 0.05, GOMA, 0.012, (0, pi / 2, 0), n=20)
            box(g, (x, y, 0.1), (0.09, 0.07, 0.04), brass(), 0.008)
    box(g, (0, 0, 0.15), (1.0, 0.52, 0.08), NOGAL_3, 0.02)
    box(g, (0, 0.002, 0.258), (0.952, 0.49, 0.15), NOGAL, 0.012)
    box(g, (0, -0.25, 0.26), (0.84, 0.03, 0.12), NOGAL_2, 0.012)  # cajón
    for x in (-0.24, 0.24):
        ball(g, (x, -0.278, 0.26), 0.024, brass(), n=14)
    for s in (-1, 1):
        box(g, (s * 0.445, 0.0015, 0.8), (0.05, 0.488, 0.95), NOGAL, 0.01)
        box(g, (s * 0.473, 0, 0.8), (0.014, 0.34, 0.76), NOGAL_2, 0.005)
    box(g, (0, 0.225, 0.8), (0.85, 0.03, 0.94), NOGAL_3, 0.006)
    box(g, (0, 0.003, 1.29), (0.952, 0.48, 0.05), NOGAL, 0.01)
    box(g, (0, -0.005, 1.345), (1.04, 0.57, 0.07), NOGAL_2, 0.025)
    box(g, (0, -0.005, 1.408), (0.92, 0.47, 0.065), NOGAL, 0.028)
    # Dentro: barra con dos prendas a los lados y una manta doblada.
    cyl(g, (0, 0.06, 1.19), 0.014, 0.84, brass(), 0.003, (0, pi / 2, 0), n=16)
    for x, color, alto in ((-0.35, LILA, 0.6), (0.35, CREMA, 0.52)):
        ring(g, (x, 0.06, 1.195), 0.024, 0.006, brass(rims), rot=(pi / 2, 0, pi / 2))
        box(g, (x, 0.06, 1.15 - alto / 2), (0.075, 0.27, alto), color, 0.03)
    box(g, (0, 0.03, 0.377), (0.5, 0.3, 0.075), VERDE_3, 0.03)
    # Puerta: marco, junquillo claro y brillos; en medio no hay nada.
    p = group("Puerta", g, PUERTA)
    ancho, alto, m = 0.88, 0.905, 0.075
    for x in (-m / 2, -ancho + m / 2):
        box(p, (x, 0.0225, alto / 2), (m, 0.045, alto), NOGAL_2, 0.012)
    for z in (m / 2, alto - m / 2):
        box(p, (-ancho / 2, 0.0225, z), (ancho - 2 * m + 0.006, 0.037, m - 0.006), NOGAL_2, 0.012)
    x0, x1, z0, z1 = -ancho + m + 0.004, -m - 0.004, m + 0.004, alto - m - 0.004
    line(p, [(x0, 0.012, z0), (x1, 0.012, z0), (x1, 0.012, z1), (x0, 0.012, z1)], 0.009, VIDRIO, "Junquillo", True)
    for (a, b), (u, v), w in (((x0, z1 - 0.3), (x0 + 0.3, z1), 0.03), ((x0, z1 - 0.39), (x0 + 0.39, z1), 0.013),
                              ((x1 - 0.24, z0), (x1, z0 + 0.24), 0.024)):
        d = w * 0.7
        chapa(p, [(a, b), (a + d, b - d), (u + d, v - d), (u, v)], 0.006, lit(BRILLO, 0.35), (0, 0.016, 0),
              nombre="Brillo", canto=0.001)
    for z in (0.14, 0.76):
        cyl(p, (0.004, 0.0, z), 0.016, 0.11, brass(), 0.004, n=14)
    x = -ancho + 0.036
    line(p, [(x, 0.004, 0.36), (x, -0.045, 0.38), (x, -0.045, 0.5), (x, 0.004, 0.52)], 0.013, brass(), "Tirador")
    # Brazo de latón para la nota de fuera.
    x, y, z = GANCHO
    line(g, [(-0.46, -0.24, z + 0.035), (-0.5, y, z + 0.035), (x - 0.06, y, z + 0.035)], 0.018, brass(), "Brazo")
    ball(g, (x - 0.07, y, z + 0.035), 0.032, brass(), n=16)
    ball(g, (-0.5, y, z + 0.035), 0.028, brass(), n=16)
    # Varilla que saca la nota cian, de un largo que se estira.
    v = group("Varilla", g, (0, 0.2, CIAN_DENTRO[2]))
    cyl(v, (0, -0.5, 0), 0.022, 1.0, brass(), 0.004, FRONT, n=16)
    return g, p, hacer_cian(g), v


def hacer_cian(par):
    """La nota de dentro, siempre la misma: el dibujo de una persiana de trastero, renglones y tres muescas."""
    g = group("Nota de dentro", par)
    box(g, Z, (0.52, 0.022, 0.38), lit(CIAN, 0.55), 0.008)
    box(g, (0, -0.009, 0.155), (0.5, 0.012, 0.045), CIAN_2, 0.004)
    box(g, (-0.15, -0.01, 0.015), (0.16, 0.014, 0.17), PORCELANA, 0.006)
    for k in range(3):
        box(g, (-0.15, -0.017, 0.06 - k * 0.042), (0.12, 0.008, 0.02), CIAN_2, 0.003)
    for z, w in ((0.07, 0.24), (0.005, 0.18)):
        box(g, (-0.03 + w / 2, -0.01, z), (w, 0.012, 0.03), PORCELANA, 0.005)
    for k in range(3):
        box(g, (0.0 + k * 0.09, -0.01, -0.105), (0.05, 0.014, 0.085), CARA, 0.006)
    return g


def hacer_nota(e, nombre, color, oscuro, flecha):
    """Nota de fuera, enorme: anilla, cordel, cabecera, flecha en relieve y renglones. El origen, en la anilla."""
    g = group(nombre, e)
    ring(g, (0, 0, -0.004), 0.034, 0.01, brass(), rot=FRONT)
    for s in (-1, 1):
        line(g, [(0, 0, -0.036), (s * 0.3, 0, -0.115)], 0.008, MARFIL, "Cordel")
        cyl(g, (s * 0.3, -0.004, -0.135), 0.026, 0.034, brass(), 0.006, FRONT, n=20)
    h = group("Papel", g, (0, 0, -0.1 - NOTA_A / 2))
    box(h, Z, (NOTA_L, 0.028, NOTA_A), lit(color, 0.18), 0.011)
    box(h, (0, -0.013, 0.2), (NOTA_L - 0.05, 0.012, 0.1), oscuro, 0.004)
    f = group("Flecha", h, (-0.14, -0.014, -0.05), (0, deg(flecha), 0))
    punta = [(-0.2, -0.05), (0.03, -0.05), (0.03, -0.13), (0.2, 0.0), (0.03, 0.13), (0.03, 0.05), (-0.2, 0.05)]
    chapa(f, punta, 0.016, MARFIL, nombre="Flecha", canto=0.004)
    for z, w in ((0.06, 0.24), (-0.03, 0.24), (-0.12, 0.15)):
        box(h, (0.12 + w / 2, -0.013, z), (w, 0.012, 0.042), oscuro, 0.004)
    return g


def hacer_operario(c):
    """Operario articulado, de pie en la plataforma: mono azul tinta y casco marfil."""
    raiz = group("Operario", c)
    k = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(k, (s * 0.1, 0, 0.26), 0.085, 0.46, TINTA, 0.04, top=0.095)
        box(k, (s * 0.1, -0.04, 0.042), (0.15, 0.25, 0.08), ink, 0.035)
        b = group("Brazo", k, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, CREMA)
        cyl(b, (0, 0, -0.18), 0.06, 0.36, CREMA, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, TINTA_2, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        graba(b, GIRO, lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
        box(k, (s * 0.1, -0.165, 0.82), (0.05, 0.04, 0.2), TINTA_2, 0.012, (deg(-12), 0, 0))
        ball(k, (s * 0.1, -0.198, 0.74), 0.02, brass(), n=12)
    cyl(k, (0, 0, 0.68), 0.22, 0.46, TINTA, 0.08, top=0.18)
    cyl(k, (0, 0, 0.47), 0.226, 0.05, MADERA_3, 0.012)
    box(k, (0, -0.2, 0.62), (0.18, 0.035, 0.13), TINTA_2, 0.014)
    ring(k, (0, 0, 0.905), 0.1, 0.024, CREMA)
    cyl(k, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", k, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.17), (0.212, 0.175, 0.2), PELO)
    ball(n, (0, 0.01, 0.235), (0.232, 0.232, 0.17), MARFIL, n=32)
    cyl(n, (0, -0.03, 0.245), 0.262, 0.024, MARFIL, 0.01, n=40)
    box(n, (0, 0.0, 0.33), (0.05, 0.36, 0.16), CREMA, 0.022)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink, n=14)
    graba(raiz, "location", lambda f: (*OPERARIO, TAPA + BOTE(f)))
    graba(k, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in CABEZA(f)))


# Montaje ---------------------------------------------------------------------------------------------


def anima_camion(e):
    camion = group("Camión", e)
    graba(camion, "location", lambda f: (AVANCE(f), 0, 0))
    for x in EJES:
        cyl(camion, (x, YC, SUELO + RADIO), 0.05, 0.7, HIERRO, 0.01, FRONT, n=16)
        for s in (-1, 1):
            graba(hacer_rueda(camion, x, s), GIRO, lambda f: (0, (AVANCE(f) - ATRAS) / RADIO, 0))
    caja = group("Caja", camion, EJE)
    graba(caja, "location", lambda f: suma(EJE, (0, 0, MUELLE(f))))
    ladea(caja, CABECEO)
    c = group("Carrocería", caja, tuple(-v for v in EJE))
    hacer_plataforma(c)
    conductor = hacer_cabina(c)
    mira = pista((1, (0, 0, 40)), (9, (0, 0, 40)), (12, (8, 0, -30)), (15, (0, 0, 10)), (22, (0, 0, 10)),
                 (25, (-4, 8, -30)), (30, (0, 0, 40)), (33, (0, 0, 40)), (36, (-10, 0, 78)), (39, (24, 0, 78)),
                 (42, (-4, 0, 60)), (46, (0, 0, 10)), (52, (0, 0, 10)), (57, (12, 0, -34)), (61, (4, 8, -26)))
    graba(conductor, GIRO, lambda f: tuple(deg(v) for v in mira(f)))
    hacer_rampa(c)
    hacer_operario(c)
    # Tres bocanadas del escape al arrancar.
    for i in range(3):
        a = 33 + 2 * i
        h = group("Humo", e)
        ball(h, Z, 0.13, "#dfe5e8", n=20)
        ball(h, (0.12, 0, 0.06), 0.1, "#cfd7dc", n=18)
        sube = pista((a, 0.0), (a + 5, 1.0))
        talla = pista((a, HIDE), (a + 2, 1.0), (a + 4, 1.25), (a + 5, HIDE))
        graba(h, "location", lambda f, u=sube: (0.84 + ATRAS - 0.3 * u(f), YC + 0.44, 2.5 + 0.42 * u(f)))
        graba(h, "scale", lambda f, u=talla: (u(f),) * 3)


def anima_ropero(e, giro):
    g, puerta, nota, varilla = hacer_ropero(e)
    graba(g, "location", lambda f: ropero(f)[0])
    graba(g, GIRO, lambda f: (*ropero(f)[1:], 0))
    graba(puerta, GIRO, lambda f: (0, 0, deg(ABRE(f))))
    graba(nota, "location", lambda f: cian(f)[0])
    graba(nota, "scale", lambda f: (cian(f)[1],) * 3)
    graba(nota, GIRO, lambda f: (0, 0, deg(giro * min(1.0, max(0.0, SALE(f))))))
    graba(varilla, "scale", lambda f: (1, 0.192 - cian(f)[0][1], 1))  # del fondo del ropero al dorso de la nota


def anima_notas(e):
    for nombre, colores, flecha, sitio, ladeo, talla in (
        ("Nota ámbar", (AMBAR, AMBAR_2), 0, nota_ambar, AMBAR_G, AMBAR_K),
        ("Nota violeta", (VIOLETA, VIOLETA_2), -90, nota_violeta, VIOLETA_G, VIOLETA_K),
    ):
        g = hacer_nota(e, nombre, *colores, flecha)
        graba(g, "location", sitio)
        ladea(g, ladeo)
        graba(g, "scale", lambda f, u=talla: (u(f),) * 3)


def anima_entorno(e):
    copa, cajas, cajon = hacer_arbol(e), hacer_cajas(e), hacer_cajon(e)
    ladea(copa, pista((3, 0.0), (6, 2.5), (9, -2.0), (11, 0.0), (13, -3.0), (14, 1.2), (15, 0.0), (25, 0.0),
                      (28, 4.0), (30, -2.0), (31, 0.0), (33, 0.0), (36, -3.0), (40, 4.0), (43, -2.5), (45, 1.0),
                      (47, 0.0), (52, 0.0), (55, 3.0), (58, -4.0), (61, 1.0), (62, 0.0)))
    salto = pista((11, 0.0), (13, 0.07), (15, 0.0), (37, 0.0), (39, 0.09), (41, 0.0), (56, 0.0), (58, 0.11), (60, 0.0))
    graba(cajas, "location", lambda f: (1.86, -1.36, SUELO + salto(f)))
    bote = pista((44, 0.0), (46, 0.06), (47, 0.0))
    graba(cajon, "location", lambda f: (*CAJON, SUELO + bote(f)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_calle(escena)
    hacer_muelle(escena)
    anima_entorno(escena)
    anima_camion(escena)
    anima_ropero(escena, giro)
    anima_notas(escena)
    return dict(ACCIONES)
