"""La copia en otro edificio: un ataque cierra el CPD y sus copias, y la de Valdecierzo lo rescata.

A la izquierda, el CPD en corte, de color teja: tres servidores altos y un estante con dos cajas azules de copia, y la
técnica del chaleco ocre junto al muelle. A la derecha, en una loma verde y al final de una carretera curva, el centro
de formación de Valdecierzo: casa amarilla con campanario y un ventanal con contraventana. No hay letras ni cifras.

- `lleva`: una tercera caja azul salta del muelle a la furgoneta blanca, que recorre la carretera y sube la loma. La
  caja entra en arco por el ventanal de la casa, que estaba vacía.
- `cifra`: caen cuatro candados coral, tres sobre los servidores, que se apagan, y uno sobre las cajas del CPD. El
  edificio bota con cada golpe. La casa, intacta, cierra la contraventana.
- `rescata`: se abre la contraventana, la caja vuela al CPD, los candados saltan en cadena y ruedan fuera, y los
  servidores se encienden y dan un bote.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  lleva    1 la caja salta del muelle a la furgoneta (cae en 7), que se hunde                   reposo 11-12
          12 la furgoneta toma impulso, recorre la carretera y sube la loma (22)                reposo 23-24
          24 la caja entra por el ventanal (28); la campana se mueve                            reposo 32-34
  cifra   35 caen dos candados (39 y 41) y se apagan dos servidores                             reposo 46-47
          47 caen el tercero (51) y el de las cajas (53); se apaga el último servidor           reposo 58-59
          59 la contraventana cae de golpe (63) y la campana se mueve                           reposo 67-70
  rescata 71 se abre la contraventana (75) y la caja vuela en arco al CPD (81)                  reposo 85-86
          86 los cuatro candados saltan en cadena y ruedan fuera                                reposo 96-97
          97 los servidores se encienden y botan en cadena (98-104); la técnica salta           reposo 104-106

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la izquierda.
"""

from math import atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA, alterna
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.8, 1.45, -30, 19)
ACCIONES = dict(lleva=[1, 34], cifra=[35, 70], rescata=[71, 106])
# La caja en lo alto, la furgoneta en la curva y en la rampa, los candados al aparecer y al saltar, la contraventana
# levantada de más y los servidores en el aire.
EXTREMOS = [4, 16, 19, 26, 37, 49, 61, 78, 90, 92, 100, 102]
# La caja, dentro de la casa; el candado de en medio, colgado; la caja, de vuelta en el CPD.
LATE_ANCHORS = {"caja": 28, "cifra": 41, "rescata": 81}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cpd": (-1.2036, 0.7573, 2.57),  # el canto de la cubierta del CPD (siempre)
    "servidores": (-1.4949, 0.6292, 1.985),  # lo alto del servidor de en medio (siempre)
    "copias1": (-0.4433, 0.2146, 0.755),  # la caja de abajo del estante del CPD (siempre)
    "casa": (1.9667, -0.0348, 1.495),  # la fachada amarilla, sobre la puerta (siempre)
    "caja": (1.4841, 0.1888, 1.325),  # la caja azul, en el ventanal (28-62; hasta 75, tras la contraventana)
    "lleva": (1.1995, -1.9156, 0.578),  # la curva de la carretera (siempre; pasa la furgoneta, 17-18)
    "cifra": (-1.5736, 0.4131, 1.285),  # el candado del servidor de en medio (41-88)
    "rescata": (-1.3917, 0.0649, 0.635),  # la caja, de vuelta en el CPD (81-106)
    "foco": (0.1624, 0.1537, 1.4),  # el centro del encuadre, entre los dos edificios
}

S = 0.375  # suelo: la hierba, sobre la tapa de la peana
FIN = ACCIONES["rescata"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -20  # giro de la escena en el mundo; la cámara queda 10 grados a su izquierda

TEJA, TEJA_2, TEJA_3 = "#b5533c", "#cc6d53", "#8d3d2b"
AMARILLO, AMARILLO_2, AMARILLO_3 = "#e2b84a", "#f1d07a", "#bd9330"
MARFIL, CREMA, HORMIGON = "#f7efdc", "#e9dcc3", "#cfc7b8"
HIERBA, LOMA, LOMA_2, HOJA, HOJA_2 = "#5a9d5c", "#6bb069", "#4c8a50", "#3f8f5c", "#72b873"
ASFALTO = "#6f7a88"
AZUL, AZUL_2 = "#3f6fb5", "#2f5691"
PIZARRA, PIZARRA_2 = "#5b6f8c", "#46586f"
MADERA, MADERA_2 = "#a87a47", "#7d5732"
CORAL_2, APAGADO, GRAFITO = "#c23f49", "#39434f", "#2b3440"

# CPD: extremos en x, fondo y altura del suelo de dentro. Los servidores y el estante, en fila.
CX0, CX1, CY, PISO, TECHO = -2.62, -0.16, 1.05, S + 0.14, 2.5
SERVIDORES, FRENTE = (-2.2, -1.62, -1.04), 0.1
SERV_L, SERV_A = 0.5, 1.6
ESTANTE = -0.49
GANCHO_Y, GANCHO_Z = -0.05, PISO + 1.24
CAJA = (0.45, 0.35, 0.25)
MUELLE = (0.16, -0.12, S + 0.2)
VUELTA = (-1.33, -0.24, PISO)  # donde aterriza la caja al volver
# Casa: centro, altura de la loma y ventanal (medido desde el suelo de la casa).
CASA, ALTO_LOMA = (1.5, 1.05), S + 0.5
CASA_L, CASA_F, CASA_A = 1.08, 0.78, 0.92
VX, VZ, VL, VA = -0.17, 0.3, 0.62, 0.5
DENTRO = (CASA[0] + VX, CASA[1] - CASA_F / 2 + 0.2, ALTO_LOMA + VZ + 0.01)
CAMPANARIO = (0.38, 0.2)
# La carretera: por dónde pasa y a qué altura sobre la hierba.
CARRETERA = ((-0.75, -0.95, 0.0), (-0.1, -1.1, 0.0), (0.7, -1.4, 0.0), (1.5, -1.5, 0.04), (2.12, -1.1, 0.17),
             (2.22, -0.45, 0.34), (1.8, -0.02, 0.48), (1.2, 0.04, 0.5), (0.95, 0.04, 0.5))
SALE, LLEGA = 0.09, 0.925  # de dónde a dónde va la furgoneta, en partes del camino
CANDADOS = (*SERVIDORES, ESTANTE)
CAIDAS = ((36, 39), (38, 41), (48, 51), (50, 53))
SALTAN = ((90, 95), (89, 94), (88, 93), (87, 92))
FUERA = ((-2.2, -0.74), (-1.62, -1.16), (-0.98, -1.5), (-0.28, -1.74))
ENCIENDE = (98, 99, 100)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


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


def arco(f, a, b, desde, hasta, altura):
    """Avance constante y parábola entre las poses a y b."""
    t = min(1, max(0, (f - a) / (b - a)))
    x, y, z = mezcla(desde, hasta, t)
    return x, y, z + 4 * altura * t * (1 - t)


def golpes(grados, *poses, dura=5):
    """Temblor que suma una sacudida por golpe."""
    ondas = [dict(valores_sacude(f, f + dura, grados)) for f in poses]
    return lambda f: sum(o.get(f, 0.0) for o in ondas)


def botes(altura, *poses, dura=4):
    """Un saltito por golpe."""
    return lambda f: sum(altura * sin(pi * (f - a) / dura) for a in poses if a < f < a + dura)


def _curva():
    """El camino, en puntos seguidos (Catmull-Rom), con la parte recorrida en cada uno."""
    p = [CARRETERA[0], *CARRETERA, CARRETERA[-1]]
    filas = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(10):
            t = i / 10
            filas.append(tuple(0.5 * (2 * q + (r - o) * t + (2 * o - 5 * q + 4 * r - s) * t * t
                                      + (3 * q - o - 3 * r + s) * t ** 3) for o, q, r, s in zip(a, b, c, d)))
    filas.append(CARRETERA[-1])
    largos = [0.0]
    for a, b in zip(filas, filas[1:]):
        largos.append(largos[-1] + hypot(*(q - o for o, q in zip(a, b))))
    return filas, [v / largos[-1] for v in largos], largos[-1]


CURVA, PARTES, LARGO = _curva()


def ruta(u):
    """(x, y, altura) del camino en la parte `u`."""
    u = min(1, max(0, u))
    for a, b, u0, u1 in zip(CURVA, CURVA[1:], PARTES, PARTES[1:]):
        if u <= u1:
            return mezcla(a, b, (u - u0) / (u1 - u0))
    return CURVA[-1]


def rumbo(u, d=0.03):
    """(giro en planta, pendiente) del camino, en grados."""
    a, b = ruta(max(0, u - d)), ruta(min(1, u + d))
    return degrees(atan2(b[1] - a[1], b[0] - a[0])), degrees(atan2(b[2] - a[2], hypot(b[0] - a[0], b[1] - a[1])))


# La furgoneta: por dónde va, cabeceo de más y cuánto se hunde.
AVANCE = pista((1, SALE), (12, SALE), (14, SALE - 0.02), (21, LLEGA + 0.012), (22, LLEGA), (34, LLEGA))
CABECEO = pista((1, 0.0), (12, 0.0), (14, -5.0), (16, 6.0), (19, 0.0), (21, -6.0), (23, 0.0), (24, 0.0), (25, -5.0),
                (27, 3.0), (29, 0.0))
HUNDE = pista((1, 0.0), (6, 0.0), (7, -0.045), (9, 0.03), (11, 0.0), (24, 0.0), (25, 0.03), (27, 0.0))
_SUSTO = botes(0.07, 39, 41, 51, 53, 63)


def furgoneta(f):
    """(x, y, z, cabeceo, giro)."""
    u = AVANCE(f)
    x, y, z = ruta(u)
    giro, pendiente = rumbo(u)
    return x, y, S + 0.03 + z + HUNDE(f) + _SUSTO(f), -pendiente - CABECEO(f), giro


CARGA = (-0.17, 0.0, 0.2)  # la caja en la furgoneta, desde su centro a ras de suelo


def en_furgoneta(p, f):
    x, y, z, cabeceo, giro = furgoneta(f)
    c, s = cos(deg(cabeceo)), sin(deg(cabeceo))
    return suma((*gira((p[0] * c + p[2] * s, p[1]), giro), p[2] * c - p[0] * s), (x, y, z))


def caja(f):
    """(x, y, z, cabeceo, giro) de la caja que viaja."""
    cabeceo, giro = furgoneta(f)[3:]
    if f <= 2:
        return (*MUELLE, 0.0, 0.0)
    if f < 7:
        t = (f - 2) / 5
        return (*arco(f, 2, 7, MUELLE, en_furgoneta(CARGA, 7), 0.75), 20 * sin(2 * pi * t), giro * t)
    if f <= 24:
        return (*en_furgoneta(CARGA, f), cabeceo, giro)
    if f < 28:
        t = (f - 24) / 4
        return (*arco(f, 24, 28, en_furgoneta(CARGA, 24), DENTRO, 0.3), 0.0, giro + (180 - giro) * t)
    if f <= 75:
        return (*DENTRO, 0.0, 180.0)
    if f < 81:
        t = (f - 75) / 6
        # Sale de frente por el ventanal y después gira hacia el CPD.
        x, y, z = arco(f, 75, 81, DENTRO, VUELTA, 1.45)
        return x, y - 2.2 * t * (1 - t), z, 24 * sin(2 * pi * t), 180 + 180 * t
    return (*VUELTA[:2], PISO + BOTA(f), 0.0, 360.0)


# El CPD: temblor con cada golpe y con la vuelta de la caja.
TIEMBLA = golpes(1.5, 39, 41, 51, 53)
TIEMBLA_2 = golpes(1.2, 81, dura=4)
BOTA = botes(0.05, 39, 41, 51, 53, 81)
# La contraventana, con la bisagra arriba: 0, cerrada; 90, levantada como un toldo.
TOLDO = pista((1, 90.0), (28, 90.0), (29, 82.0), (31, 90.0), (59, 90.0), (61, 100.0), (63, 0.0), (64, 11.0), (66, 0.0),
              (71, 0.0), (72, 6.0), (73, 0.0), (75, 98.0), (77, 88.0), (79, 90.0), (106, 90.0))


def candado(i, f):
    """(x, y, z, vuelco, balanceo, giro) del candado, desde lo alto de su arco, y cuánto se ha abierto (0 a 1)."""
    cae, toca = CAIDAS[i]
    colgado = (CANDADOS[i], GANCHO_Y, GANCHO_Z)
    if f < toca:
        t = max(0, (f - cae) / (toca - cae))
        return (*mezcla((CANDADOS[i], GANCHO_Y, 3.32), colgado, t * t), 0.0, 0.0, 0.0), 0.0
    sale, llega = SALTAN[i]
    if f <= sale:
        previo = pista((sale - 1, 0.0), (sale, 1.0))(f)
        return (*colgado, 0.0, golpes(11.0, toca)(f), 0.0), previo
    x, y = FUERA[i]
    suelo = (x, y + 0.1, S + 0.1)
    giro = (-14, 10, -8, 16)[i]
    if f < llega:
        t = (f - sale) / (llega - sale)
        return (*arco(f, sale, llega, colgado, suelo, 0.55), -90.0 * suave(t), 0.0, giro + 360 * (1 - t)), 1.0
    # Resbala un poco más por la hierba y se queda tumbado.
    return (x, y + 0.1 * (f == llega), S + 0.1, -90.0, 0.0, float(giro)), 1.0


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x, y = CASA
    escena = dict(
        cpd=((CX0 + CX1) / 2, 0.3, TECHO + 0.07),
        servidores=(SERVIDORES[1], FRENTE - 0.02, PISO + SERV_A - 0.13),
        copias1=(ESTANTE, FRENTE - 0.05, PISO + 0.24),
        casa=(x + 0.36, y - CASA_F / 2 - 0.02, ALTO_LOMA + 0.62),
        caja=(DENTRO[0], DENTRO[1] - CAJA[1] / 2, DENTRO[2] + 0.14),
        lleva=suma(ruta(0.5), (0, 0, S + 0.12)),
        cifra=(SERVIDORES[1], GANCHO_Y - 0.1, GANCHO_Z - 0.47),
        rescata=suma(VUELTA, (0, -CAJA[1] / 2, 0.12)),
        foco=(0.1, 0.2, 1.4),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def enciende(ob, *eventos):
    """`alterna`, con clave además en los dos extremos de cada acción."""
    def ahora(f):
        return [on for pose, on in eventos if pose <= f][-1]
    alterna(ob, *sorted({**{f: ahora(f) for f in BORDES}, **dict(eventos)}.items()))


# Piezas ----------------------------------------------------------------------------------------------


def hacer_terreno(escena):
    """Hierba, loma en dos cuerpos y la carretera con su terraplén, su raya y sus bordes."""
    cyl(escena, (0, 0, S - 0.012), 2.92, 0.024, HIERBA, 0.008, n=112)
    x, y = CASA
    h = ALTO_LOMA - S
    cyl(escena, (x, y, S + h / 2), 1.2, h, LOMA, 0.1, n=96, top=0.84)
    n = 20
    for i in range(n):
        u = (i + 0.5) / n
        px, py, pz = ruta(u)
        giro, pendiente = rumbo(u)
        rot = (0, deg(-pendiente), deg(giro))
        largo = LARGO / n + 0.12
        if pz > 0.06:
            box(escena, (px, py, S + pz / 2 - 0.04), (largo, 0.58, max(0.03, pz - 0.05)), LOMA_2, 0.012,
                (0, 0, deg(giro)))
        box(escena, (px, py, S + pz - 0.018), (largo, 0.54 - 0.004 * (i % 2), 0.11 - 0.004 * (i % 2)), ASFALTO,
            0.01, rot)
        if i % 2:
            box(escena, (px, py, S + pz + 0.038), (0.16, 0.035, 0.006), MARFIL, 0.002, rot)
    for lado in (-1, 1):  # bordillos: dos curvas seguidas que tapan los quiebros
        borde = []
        for i in range(n + 1):
            (px, py, pz), (dx, dy) = ruta(i / n), gira((0, lado * 0.285), rumbo(i / n)[0])
            borde.append((px + dx, py + dy, S + pz + 0.02))
        line(escena, borde, 0.038, HORMIGON, soft=True)


def hacer_caja(par, nombre, caras=(-1, 1)):
    """Copia de seguridad: caja azul con tapa, asa clara y una ventana con su disco de latón. Origen en la base."""
    w, d, h = CAJA
    g = group(nombre, par)
    box(g, (0, 0, h * 0.42), (w, d, h * 0.84), AZUL, 0.035)
    box(g, (0, 0, h * 0.88), (w + 0.02, d + 0.02, h * 0.24), AZUL_2, 0.025)
    for s in caras:  # la ventana, por las caras largas
        box(g, (0, s * d / 2, h * 0.41), (0.27, 0.016, 0.155), PORCELANA, 0.006)
        cyl(g, (0, s * (d / 2 + 0.008), h * 0.41), 0.065, 0.016, brass(), 0.004, FRONT, n=36)
        cyl(g, (0, s * (d / 2 + 0.016), h * 0.41), 0.02, 0.01, CARA, 0.003, FRONT, n=18)
    for s in (-1, 1):
        box(g, (s * 0.1, 0, h + 0.025), (0.03, 0.05, 0.06), NIEBLA, 0.01)
    box(g, (0, 0, h + 0.055), (0.24, 0.055, 0.03), NIEBLA, 0.012)
    return g


def hacer_servidor(cpd, i, x):
    """Armario de servidores con cuatro bandejas; las luces, encendidas y apagadas, son dos grupos que se alternan."""
    g = group("Servidor", cpd)
    box(g, (0, 0, SERV_A / 2 + 0.02), (SERV_L, 0.54, SERV_A), PORCELANA, 0.04)
    box(g, (0, -0.265, SERV_A / 2 + 0.02), (SERV_L - 0.07, 0.03, SERV_A - 0.12), CARA, 0.015)
    box(g, (0, 0, SERV_A + 0.03), (SERV_L + 0.03, 0.57, 0.05), CELESTE, 0.018)
    encendido, apagado = group("Encendido", g), group("Apagado", g)
    for k in range(4):
        z = 0.24 + k * 0.38
        box(g, (0, -0.285, z), (SERV_L - 0.12, 0.02, 0.31), GRAFITO, 0.012)
        box(g, (0, -0.297, z - 0.07), (0.32, 0.01, 0.05), ink, 0.004)
        for par, tono, tono_2 in ((encendido, lit(co, 1.2), lit(mint, 1.4)), (apagado, APAGADO, APAGADO)):
            box(par, (-0.035, -0.3, z + 0.05), (0.25, 0.014, 0.09), tono, 0.008)
            ball(par, (0.14, -0.3, z + 0.05), (0.034, 0.016, 0.034), tono_2, n=16)
    box(g, (0, -0.34, GANCHO_Z - PISO - 0.005), (0.07, 0.13, 0.035), brass(), 0.012)
    box(g, (0, -0.4, GANCHO_Z - PISO + 0.025), (0.07, 0.03, 0.08), brass(), 0.01)
    base_ = (x, FRENTE + 0.27, PISO)
    salto = botes(0.26, ENCIENDE[i])
    graba(g, "location", lambda f: (*base_[:2], PISO + salto(f)))
    corte = (39, 41, 51)[i]
    enciende(encendido, (1, True), (corte, False), (ENCIENDE[i], True))
    enciende(apagado, (1, False), (corte, True), (ENCIENDE[i], False))


def hacer_estante(cpd):
    """Estante de madera con las dos cajas azules que se quedan en el CPD."""
    g = group("Estante", cpd, (ESTANTE, FRENTE + 0.24, PISO))
    for s in (-1, 1):
        box(g, (s * 0.285, 0, 0.68), (0.045, 0.44, 1.36), MADERA, 0.012)
    for z in (0.08, 0.68, 1.3):
        box(g, (0, 0, z), (0.6, 0.46, 0.045), MADERA_2, 0.012)
    box(g, (0, 0.2, 0.7), (0.56, 0.03, 1.26), CREMA, 0.008)
    for z in (0.103, 0.703):
        hacer_caja(g, "Copia del CPD", (-1,)).location = (0, -0.04, z)
    box(g, (0, -0.27, GANCHO_Z - PISO - 0.005), (0.07, 0.13, 0.035), brass(), 0.012)
    box(g, (0, -0.33, GANCHO_Z - PISO + 0.025), (0.07, 0.03, 0.08), brass(), 0.01)


def hacer_cpd(escena):
    """Edificio en corte: losa, muros teja de cantos claros, cubierta parcial con máquina de frío y antena."""
    g = group("CPD", escena)
    medio, ancho = (CX0 + CX1) / 2, CX1 - CX0
    box(g, (medio, 0.32, S + 0.06), (ancho + 0.1, 1.56, 0.16), HORMIGON, 0.03)
    box(g, (medio, 0.32, PISO - 0.004), (ancho - 0.04, 1.46, 0.02), CREMA, 0.006)
    alto = TECHO - PISO
    box(g, (medio, CY - 0.05, PISO + alto / 2 - 0.004), (ancho - 0.01, 0.1, alto), TEJA, 0.02)
    box(g, (medio, CY - 0.11, PISO + alto / 2), (ancho - 0.2, 0.03, alto - 0.06), CREMA, 0.008)
    for x, y0 in ((CX0 + 0.05, 0.02), (CX1 - 0.05, 0.34)):  # el muro derecho, más corto, deja ver el estante
        box(g, (x, (y0 + CY) / 2, PISO + alto / 2), (0.1, CY - y0, alto), TEJA, 0.02)
        box(g, (x, y0 - 0.005, PISO + alto / 2), (0.105, 0.03, alto), TEJA_2, 0.01)
    for i in range(4):  # hiladas de ladrillo por el costado que se ve
        box(g, (CX0 - 0.004, 0.53, PISO + 0.35 + i * 0.42), (0.02, 0.98, 0.03), TEJA_3, 0.006)
    box(g, (medio, 0.62, TECHO + 0.05), (ancho + 0.12, 1.0, 0.1), TEJA_3, 0.025)
    box(g, (medio, 0.13, TECHO + 0.05), (ancho + 0.14, 0.04, 0.12), TEJA_2, 0.014)
    m = group("Máquina de frío", g, (-1.95, 0.62, TECHO + 0.1))
    box(m, (0, 0, 0.17), (0.7, 0.5, 0.32), PORCELANA, 0.035)
    cyl(m, (0.12, -0.255, 0.17), 0.12, 0.02, CARA, 0.006, FRONT, n=36)
    for a in (0, 60, 120):
        box(m, (0.12, -0.27, 0.17), (0.2, 0.012, 0.03), rims, 0.004, (0, deg(a), 0))
    box(m, (-0.2, -0.255, 0.17), (0.16, 0.02, 0.2), NIEBLA, 0.006)
    a = group("Antena", g, (-0.6, 0.7, TECHO + 0.1))
    cyl(a, (0, 0, 0.04), 0.11, 0.08, HORMIGON, 0.02, n=32)
    cyl(a, (0, 0, 0.4), 0.022, 0.72, brass(rims), 0.006, n=16)
    for z, w in ((0.4, 0.4), (0.56, 0.3), (0.7, 0.2)):
        box(a, (0, 0, z), (w, 0.025, 0.025), brass(rims), 0.008)
    ball(a, (0, 0, 0.79), 0.04, lit(amber, 1.2), n=16)
    for i, x in enumerate(SERVIDORES):
        hacer_servidor(g, i, x)
    hacer_estante(g)
    graba(g, "location", lambda f: (0, 0, BOTA(f)))
    graba(g, "rotation_euler", lambda f: (0, deg(TIEMBLA(f) + TIEMBLA_2(f)), 0))
    # El muelle, junto a la puerta del costado.
    box(escena, (MUELLE[0], MUELLE[1], S + 0.09), (0.62, 0.56, 0.18), HORMIGON, 0.025)
    for i in range(4):
        box(escena, (MUELLE[0] - 0.225 + i * 0.15, MUELLE[1] - 0.284, S + 0.09), (0.075, 0.012, 0.1),
            AMARILLO if i % 2 else CARA, 0.004)
    return g, a


def hacer_candado(cpd, i):
    """Candado coral con el origen en lo alto del arco: cuelga de su gancho y se balancea en él."""
    ve = group("Candado a la vista", cpd)
    g = group("Candado", ve)
    cuerpo = lit(coral, 0.25)
    box(g, (0, 0, -0.47), (0.5, 0.17, 0.39), cuerpo, 0.055)
    box(g, (0, -0.088, -0.47), (0.4, 0.014, 0.29), CORAL_2, 0.006)
    cyl(g, (0, -0.1, -0.44), 0.058, 0.016, CARA, 0.005, FRONT, n=28)
    box(g, (0, -0.1, -0.52), (0.042, 0.016, 0.13), CARA, 0.005)
    for s in (-1, 1):
        ball(g, (s * 0.2, -0.088, -0.33), 0.024, brass(), n=12)
    aro = group("Arco", g)
    ring(aro, (0, 0, -0.15), 0.145, 0.042, brass(rims), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(aro, (s * 0.145, 0, -0.22), 0.042, 0.16, brass(rims), 0.01, n=24)
    graba(g, "location", lambda f: candado(i, f)[0][:3])
    graba(g, "rotation_euler", lambda f: tuple(deg(v) for v in candado(i, f)[0][3:]))
    graba(aro, "location", lambda f: (0, 0, 0.1 * candado(i, f)[1]))
    graba(aro, "rotation_euler", lambda f: (0, deg(10 * candado(i, f)[1]), 0))
    visible(ve, (CAIDAS[i][0], FIN))


def hacer_casa(escena):
    """Centro de formación: casa amarilla con ventanal, puerta, tejado a dos aguas y campanario. Devuelve lo que se
    anima: el grupo que bota, la contraventana y la campana."""
    x, y = CASA
    g = group("Casa", escena, (x, y, ALTO_LOMA))
    w, d, h = CASA_L, CASA_F, CASA_A
    x0, x1 = VX - VL / 2, VX + VL / 2
    box(g, (0, 0, 0.03), (w + 0.12, d + 0.14, 0.1), HORMIGON, 0.025)
    box(g, (0, 0, VZ / 2), (w, d, VZ), AMARILLO, 0.02)
    box(g, (0, 0, (VZ + VA + h) / 2), (w, d, h - VZ - VA), AMARILLO, 0.02)
    box(g, ((x0 - w / 2) / 2 + 0.003, 0, VZ + VA / 2), (x0 + w / 2, d - 0.006, VA + 0.03), AMARILLO, 0.012)
    box(g, ((x1 + w / 2) / 2 - 0.003, 0, VZ + VA / 2), (w / 2 - x1, d - 0.006, VA + 0.03), AMARILLO, 0.012)
    box(g, (VX, 0.12, VZ + VA / 2), (VL, 0.04, VA), lit("#ffe2a0", 0.7), 0.006)
    # Marco del ventanal y alféizar.
    f0 = -d / 2 - 0.012
    for s in (-1, 1):
        box(g, (VX + s * (VL / 2 + 0.025), f0, VZ + VA / 2), (0.06, 0.05, VA + 0.11), MARFIL, 0.012)
    box(g, (VX, f0, VZ + VA + 0.03), (VL + 0.11, 0.05, 0.06), MARFIL, 0.012)
    box(g, (VX, f0 - 0.03, VZ - 0.03), (VL + 0.16, 0.12, 0.05), MARFIL, 0.014)
    # Puerta con su farol.
    box(g, (0.37, f0, 0.31), (0.29, 0.04, 0.54), MARFIL, 0.014)
    box(g, (0.37, f0 - 0.014, 0.3), (0.22, 0.04, 0.48), PIZARRA, 0.012)
    ball(g, (0.3, f0 - 0.045, 0.3), 0.02, brass(), n=12)
    for s in (-1, 1):
        box(g, (0, s * 0.25, h + 0.17), (w + 0.16, 0.66, 0.07), PIZARRA, 0.025, (deg(-s * 34), 0, 0))
        box(g, (s * (w / 2 - 0.024), 0, h + 0.03), (0.04, 0.44, 0.44), AMARILLO_2, 0.012, (deg(45), 0, 0))
    for i in range(3):
        box(g, (0, -0.13 - i * 0.16, h + 0.293 - i * 0.108), (w + 0.17, 0.026, 0.03), PIZARRA_2, 0.008,
            (deg(34), 0, 0))
    box(g, (0, 0, h + 0.36), (w + 0.18, 0.1, 0.07), PIZARRA_2, 0.025)
    # Campanario.
    c = group("Campanario", g, (*CAMPANARIO, 0))
    box(c, (0, 0, 0.85), (0.4, 0.4, 1.7), AMARILLO_2, 0.02)
    box(c, (0, 0, 1.71), (0.48, 0.48, 0.07), MARFIL, 0.018)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(c, (sx * 0.165, sy * 0.165, 1.95), (0.075, 0.075, 0.44), AMARILLO, 0.012)
    box(c, (0, 0, 2.18), (0.48, 0.48, 0.07), MARFIL, 0.018)
    cyl(c, (0, 0, 2.36), 0.33, 0.32, PIZARRA, 0.01, (0, 0, deg(45)), n=4, top=0.03)
    ball(c, (0, 0, 2.55), 0.045, brass(), n=16)
    campana = group("Campana", c, (0, 0, 2.12))
    cyl(campana, (0, 0, -0.04), 0.02, 0.08, MADERA_2, 0.004, n=12)
    cyl(campana, (0, 0, -0.16), 0.125, 0.2, brass(), 0.025, n=36, top=0.06)
    ring(campana, (0, 0, -0.255), 0.122, 0.018, brass())
    ball(campana, (0, 0, -0.29), 0.035, CARA, n=14)
    # Contraventana de lamas con la bisagra arriba; el hueco del centro deja ver la caja.
    p = group("Contraventana", g, (VX, f0 - 0.045, VZ + VA + 0.02))
    for s in (-1, 1):
        box(p, (s * (VL / 2 - 0.035), 0, -0.27), (0.07, 0.04, 0.54), MARFIL, 0.012)
        cyl(p, (s * 0.2, 0, 0.0), 0.022, 0.1, brass(), 0.006, (0, pi / 2, 0), n=16)
    for z, tono in ((-0.04, MARFIL), (-0.12, CELESTE), (-0.19, CELESTE), (-0.35, CELESTE), (-0.42, CELESTE),
                    (-0.5, MARFIL)):
        box(p, (0, 0.002, z), (VL - 0.1, 0.034, 0.062 if tono == CELESTE else 0.08), tono, 0.01)
    return g, p, campana


def hacer_furgoneta(escena):
    """Furgoneta blanca de caja abierta: cabina, luna, faros, laterales con franja celeste y ruedas. Mira a +x."""
    g = group("Furgoneta", escena)
    box(g, (0, 0, 0.13), (0.8, 0.37, 0.09), CARA, 0.02)
    box(g, (0.25, 0, 0.29), (0.3, 0.4, 0.3), PORCELANA, 0.06)
    box(g, (0.215, 0, 0.35), (0.16, 0.412, 0.12), CARA, 0.02)
    box(g, (0.395, 0, 0.35), (0.025, 0.31, 0.13), CARA, 0.01)
    box(g, (0.4, 0, 0.19), (0.03, 0.4, 0.06), rims, 0.012)
    box(g, (-0.16, 0, 0.18), (0.5, 0.4, 0.03), PORCELANA, 0.01)
    for s in (-1, 1):
        box(g, (-0.16, s * 0.193, 0.235), (0.5, 0.022, 0.12), PORCELANA, 0.008)
        box(g, (-0.16, s * 0.204, 0.225), (0.46, 0.012, 0.04), CELESTE, 0.004)
        ball(g, (0.4, s * 0.145, 0.25), (0.02, 0.04, 0.035), lit("#ffe6a8", 1.2), n=14)
        for x in (-0.25, 0.25):
            cyl(g, (x, s * 0.18, 0.088), 0.088, 0.075, ink, 0.02, FRONT, n=36)
            cyl(g, (x, s * 0.216, 0.088), 0.045, 0.02, rims, 0.006, FRONT, n=24)
    box(g, (-0.4, 0, 0.225), (0.022, 0.4, 0.11), PORCELANA, 0.008)
    graba(g, "location", lambda f: furgoneta(f)[:3])
    graba(g, "rotation_euler", lambda f: (0, deg(furgoneta(f)[3]), deg(furgoneta(f)[4])))


def hacer_tecnica(escena):
    """La técnica del chaleco ocre, junto al muelle: despide la caja, se lleva las manos a la cabeza y celebra."""
    sitio = (0.32, 0.5)
    raiz = group("Técnica", escena)
    c = group("Cuerpo", raiz, Z, Z, 0.98)
    piel, camisa, pelo = "#e0a67c", "#f1e8d6", "#5a3425"
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, "#c78a45", 0.08, top=0.18)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), camisa, 0.006, (deg(5), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.026, camisa)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    # Cada brazo: cuánto se abre de lado (grados) y cuánto hacia delante.
    abre = pista((1, (14.0, 0.0)), (2, (14.0, 10.0)), (5, (20.0, 95.0)), (8, (14.0, 30.0)), (11, (14.0, 0.0)),
                 (12, (14.0, 0.0)), (15, (150.0, 0.0)), (17, (125.0, 0.0)), (19, (155.0, 0.0)), (22, (14.0, 0.0)),
                 (35, (14.0, 0.0)), (39, (60.0, 0.0)), (43, (148.0, 25.0)), (59, (148.0, 25.0)), (66, (148.0, 25.0)),
                 (70, (148.0, 25.0)), (71, (14.0, 0.0)), (81, (14.0, 0.0)), (83, (60.0, 0.0)), (85, (30.0, 0.0)),
                 (97, (30.0, 0.0)), (100, (160.0, 0.0)), (103, (145.0, 0.0)), (106, (145.0, 0.0)))
    for s in (-1, 1):
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.078, camisa)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, camisa, 0.02, top=0.072)
        ball(b, (0, 0, -0.42), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: (deg(-abre(f)[1]), deg(-s * abre(f)[0]), 0))
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, 0.13, 0.4), 0.09, pelo, n=20)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    # Giro del cuerpo; cabeceo (+ abajo) y giro de la cabeza (+ hacia la casa).
    gira_ = pista((1, -10.0), (12, -10.0), (22, 40.0), (34, 40.0), (35, -30.0), (59, -30.0), (63, 20.0), (70, 20.0),
                  (71, 30.0), (75, 30.0), (81, -45.0), (97, -45.0), (100, -10.0), (106, -10.0))
    mira = pista((1, (24.0, 0.0)), (5, (4.0, 0.0)), (7, (16.0, 0.0)), (12, (16.0, 0.0)), (22, (0.0, 24.0)),
                 (34, (0.0, 24.0)), (35, (0.0, -20.0)), (39, (-16.0, -24.0)), (46, (6.0, -24.0)), (47, (6.0, -24.0)),
                 (51, (-10.0, -14.0)), (58, (6.0, -14.0)), (59, (6.0, -14.0)), (63, (0.0, 26.0)), (70, (0.0, 26.0)),
                 (71, (0.0, 24.0)), (75, (0.0, 24.0)), (78, (-22.0, 0.0)), (81, (14.0, -14.0)), (86, (14.0, -14.0)),
                 (91, (6.0, 6.0)), (97, (6.0, 6.0)), (100, (-12.0, -6.0)), (106, (-12.0, -6.0)))
    salto = pista((1, 0.0), (38, 0.0), (40, 0.1), (42, 0.0), (97, 0.0), (98, -0.03), (101, 0.24), (103, 0.0),
                  (106, 0.0))
    graba(raiz, "location", lambda f: (*sitio, S + salto(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(gira_(f))))
    graba(n, "rotation_euler", lambda f: (deg(mira(f)[0]), 0, deg(mira(f)[1])))


def hacer_arbol(escena, x, y, alto, copa):
    """Árbol de copa redonda; se cimbrea desde la raíz."""
    g = group("Árbol", escena, (x, y, S))
    cyl(g, (0, 0, alto * 0.3), 0.07, alto * 0.62, MADERA_2, 0.015, n=20, top=0.045)
    for dx, dy, dz, r, tono in ((0, 0, 0.72, 1.0, HOJA), (-0.5, -0.2, 0.58, 0.68, HOJA_2), (0.5, -0.1, 0.62, 0.7, HOJA),
                                (0.05, -0.35, 0.9, 0.66, HOJA_2)):
        ball(g, (dx * copa, dy * copa, dz * alto), copa * r, tono, n=28)
    return g


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_terreno(escena)
    cpd, antena = hacer_cpd(escena)
    for i in range(4):
        hacer_candado(cpd, i)
    casa, toldo, campana = hacer_casa(escena)
    hacer_furgoneta(escena)
    viajera = hacer_caja(escena, "Copia que viaja")
    graba(viajera, "location", lambda f: caja(f)[:3])
    graba(viajera, "rotation_euler", lambda f: (0, deg(caja(f)[3]), deg(caja(f)[4])))
    hacer_tecnica(escena)
    graba(toldo, "rotation_euler", lambda f: (deg(-TOLDO(f)), 0, 0))
    # Reacciones: la campana y la casa con cada golpe suyo; la antena y los árboles, con los del CPD.
    tane = golpes(34.0, 28, 63, 75, dura=4)
    graba(campana, "rotation_euler", lambda f: (0, deg(tane(f)), 0))
    brinca = botes(0.05, 28, 63, dura=3)
    graba(casa, "location", lambda f: (*CASA, ALTO_LOMA + brinca(f)))
    vibra = golpes(12.0, 39, 41, 51, 53)
    vibra_2 = golpes(12.0, 81, 100, dura=4)
    graba(antena, "rotation_euler", lambda f: (0, deg(vibra(f) + vibra_2(f)), 0))
    mece = golpes(5.0, 15, 40, 52, 88)
    mece_2 = golpes(5.0, 5, 28, 63, 77, 100, dura=4)
    for x, y, alto, copa in ((0.42, 1.98, 1.75, 0.42), (2.62, 0.2, 0.95, 0.26), (-0.05, 2.62, 1.1, 0.27)):
        graba(hacer_arbol(escena, x, y, alto, copa), "rotation_euler",
              lambda f: (deg(0.4 * (mece(f) + mece_2(f))), deg(mece(f) + mece_2(f)), 0))
    for x, y, r in ((-2.72, -0.62, 0.16), (0.75, -2.2, 0.2), (1.02, -2.3, 0.14), (2.1, -1.92, 0.15)):
        ball(escena, (x, y, S + r * 0.5), (r, r * 0.9, r * 0.8), HOJA_2 if r < 0.16 else HOJA, n=20)
    return dict(ACCIONES)
