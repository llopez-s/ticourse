"""El conmutador: toda la red del operador se comporta como un solo aparato que une edificios y apunta quién hay detrás.

Un conmutador gigante azul cobalto, con cuatro bocas de latón delante y un tablón de apuntes inclinado encima (cuatro
filas de dos casillas). De cada boca sale un cable gordo hacia un edificio en miniatura: teja, blanco, crema y verde. Un
brazo de latón lleva los apuntes y el técnico del operador mira desde la derecha. No hay letras ni cifras.

- `une`: los cables del teja y del blanco se levantan como serpientes y se enchufan de golpe; el conmutador bota y los
  otros dos cables le siguen en cadena.
- `apunta`: entra una trama por la boca del teja con su chapa en rombo; el brazo cuelga un duplicado en la primera
  casilla y al lado cae una casita teja; la trama sale por la boca del blanco.
- `inunda`: entra una trama con una chapa gris y una interrogación; el brazo recorre el tablón, no la encuentra y se
  encoge; la trama sale a la vez por las otras tres bocas y los tres edificios saltan.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  une      1 los cables del teja y del blanco se levantan (3-8) y se balancean ante las bocas          reposo 10-11
          12 toman impulso y se clavan (15); el conmutador bota y los dos edificios saltan             reposo 19
          20 se enchufan el del crema (24) y el del verde (26); el técnico levanta los brazos          reposo 29-30
  apunta  31 la trama salta del tejado teja a la primera boca (39) y el brazo baja hasta su chapa      reposo 41
          42 el brazo cuelga el duplicado en la primera casilla (48) y al lado cae la casita (49)      reposo 51
          52 la trama entra, el conmutador bota (55) y sale por la segunda boca al blanco (58)         reposo 60-62
  inunda  63 llega la trama de la chapa gris a la primera boca (70); el brazo se asoma                 reposo 72
          73 el brazo baja fila a fila con un marco ámbar (74-79) y se encoge                          reposo 81
          82 la trama entra, el conmutador se hincha (84) y salen tres copias a los edificios (88)     reposo 90-92
"""

from math import acos, asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PANTALLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, lit, mint, rims, ring

CAMERA = (6.6, 1.4, -10, 17)
ACCIONES = dict(une=[1, 30], apunta=[31, 62], inunda=[63, 92])
# Las serpientes en alto, los botes del aparato, las tramas en lo alto del arco, el brazo colgando y encogido, y las
# tres copias en el aire.
EXTREMOS = [8, 17, 27, 36, 45, 57, 67, 80, 84, 86]
# La chapa colgada solo está desde la pose 48.
LATE_ANCHORS = {"apunta": 48}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "boca1": (-1.245, -0.03, 1.08),  # la boca del edificio teja (siempre)
    "boca2": (-0.415, -0.03, 1.08),  # la boca del edificio blanco (siempre)
    "tablon": (0.7, 0.523, 1.9449),  # tercera fila del tablón, casilla de la derecha (siempre)
    "brazo": (-1.42, 0.12, 1.78),  # el hombro del brazo (siempre)
    "une": (-0.83, 0.0, 1.42),  # entre las dos bocas que se enchufan primero (clic en 15)
    "apunta": (-0.35, 0.6695, 2.8748),  # la chapa en la primera casilla (48-92)
    "inunda": (0.415, -0.03, 1.08),  # la boca central de las tres por las que sale la trama (85)
    "foco": (0.0, 0.2, 1.6),  # entre las bocas y el tablón
}

FIN = ACCIONES["inunda"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

COBALTO, COBALTO_2, COBALTO_3 = "#2f5fc4", "#244a9c", "#5b86de"
MESA, MESA_2 = "#d5dade", "#b9c1c8"
MARFIL, CREMA, CREMA_2 = "#f7efdc", "#ecdcb8", "#cdb68a"
TEJA, TEJA_2 = "#b5533c", "#93402d"
VERDE, VERDE_2 = "#7fa08a", "#5f7f6b"
COBRE, MADERA = "#c07a4c", "#8a5a34"
CIAN = "#3fc6da"
SOLAR = "#1f3a78"
GRIS = "#8b98a3"
MARINO, CASCO = "#27406e", "#f2c230"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

S = 0.37  # la mesa gris
# Aparato: ancho, fondo y alto; `CARA_Y` es su frente.
AX, AF, AH, PIE = 3.4, 1.0, 1.0, S + 0.1
CARA_Y, AY = 0.05, 0.55
TECHO = PIE + AH
BOCAS = (-1.245, -0.415, 0.415, 1.245)
BOCA_Z, BOCA_W, BOCA_H = 0.98, 0.56, 0.68
CLAVIJA_Z = 0.71  # la clavija ocupa lo bajo de la boca; las tramas pasan por encima
# Edificios: sitio, alto hasta el tejado e inclinación del tejado (la trama se posa en él).
EDIFICIOS = ((-1.95, -1.5, 0.74, 0), (-0.7, -1.95, 0.7, 12), (0.7, -1.95, 0.72, 0), (1.95, -1.5, 0.66, 0))
# Tablón: apoyo, inclinación y filas (altura en su propio plano).
TABLON, INCLINA = (0.2, 0.5, TECHO + 0.03), -12.0
FILAS, COLUMNAS = (1.38, 1.01, 0.64, 0.27), (-0.55, 0.52)
# Brazo: hombro y largo de cada tramo.
HOMBRO, LB = (-1.42, 0.2, TECHO + 0.31), 0.95
TRAMA_H = 0.28


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def en_tablon(x, z, y=-0.07):
    """Punto del mundo a partir de uno del plano del tablón."""
    a = deg(INCLINA)
    return TABLON[0] + x, TABLON[1] + y * cos(a) - z * sin(a), TABLON[2] + y * sin(a) + z * cos(a)


def bote(f):
    """Cuánto salta el aparato: con cada enchufe y cada vez que se traga una trama."""
    return {15: -0.03, 16: 0.17, 17: 0.2, 18: 0.06, 24: 0.05, 25: 0.13, 26: 0.04, 27: 0.14, 28: 0.03,
            54: -0.02, 55: 0.13, 56: 0.05, 83: 0.03, 84: 0.18, 85: 0.06}.get(f, 0.0)


# Las cuatro clavijas: tumbadas en la mesa, levantadas como serpientes y metidas en su boca. Una fila por cable:
# (empieza a subir, arriba, toma impulso, clic).
PASOS = ((3, 8, 12, 15), (4, 9, 12, 15), (20, 22, 22, 24), (22, 24, 24, 26))


def clavija(i, f):
    """(sitio, cabeceo) de la clavija del cable `i`."""
    x = BOCAS[i]
    dentro = x, -0.14, CLAVIJA_Z
    if f > PASOS[i][3]:
        return (x, -0.14, CLAVIJA_Z + bote(f)), 0.0
    sube, arriba, prepara, clic = PASOS[i]
    lado = -1 if i % 2 else 1
    tumbada = x + 0.1 * lado, -0.72, S + 0.11
    alto = x - 0.05 * lado, -0.78, (1.95 if i < 2 else 1.6)
    sitio = pista((1, tumbada), (sube, tumbada), (arriba, alto), (prepara, alto), (prepara + (1 if i < 2 else 0),
                  suma(alto, (0, -0.1, 0.08) if i < 2 else (0, 0, 0))), (clic, dentro))(f)
    vaiven = 0.24 * lado * sin(pi * (f - sube) / 3.5) * max(0, 1 - (f - sube) / 7) if sube < f < sube + 7 else 0
    cabeceo = pista((1, 0.0), (sube, 0.0), (arriba, -28.0), (prepara, -28.0), (clic, 0.0))(f)
    return suma(sitio, (vaiven, 0, 0)), cabeceo


def en_cable(i, t, f):
    """El cable `i` en la parte `t`, del edificio a la clavija."""
    x, y, _, _ = EDIFICIOS[i]
    (px, py, pz), cabeceo = clavija(i, f)
    a = x, y + 0.27, S + 0.2
    c, s = cos(deg(cabeceo)), sin(deg(cabeceo))
    cola = px, py - 0.2 * c, pz - 0.2 * s
    subida = max(0, pz - 0.9)
    baja = max(S + 0.09, pz - 0.2 - 1.1 * subida)
    return cubica(a, (x, y + 0.62, S + 0.07), (px, py - 0.45 * c - 0.3 * subida, baja), cola, t)


# Las tramas: del tejado a la boca, dentro, y de otra boca a otro tejado.
def tejado(i):
    x, y, alto, _ = EDIFICIOS[i]
    return x, y, S + alto + TRAMA_H / 2 + 0.02


def labio(i):
    return BOCAS[i], -0.36, CLAVIJA_Z + 0.105 + TRAMA_H / 2


def fondo(i):
    return BOCAS[i], 0.52, CLAVIJA_Z + 0.105 + TRAMA_H / 2


def entrada(f, salta, llega, entra):
    """La trama que llega del edificio teja: salta a la primera boca y, desde `entra`, se mete en tres poses."""
    if f <= salta:
        return suma(tejado(0), (0, 0, -0.05 if f == salta else 0))
    if f <= llega:
        return dict(valores_lanza(salta, llega, tejado(0), labio(0), 0.62))[f]
    asiento = {1: 0.05, 2: 0.02}.get(f - llega, 0)
    if f < entra:
        return suma(labio(0), (0, 0, asiento))
    return mezcla(suma(labio(0), (0, -0.09, 0)), fondo(0), min(1, (f - entra) / 3))


def salida(f, i, sale, llega):
    """La trama que sale por la boca `i` y salta al tejado de su edificio."""
    if f <= sale:
        return mezcla(fondo(i), labio(i), max(0, min(1, (f - sale + 2) / 2)))
    if f <= llega:
        return dict(valores_lanza(sale, max(llega, sale + 2), labio(i), tejado(i), 0.55))[f]
    return tejado(i)


# El brazo: la mano va a (u, w) en un plano que se inclina `a` grados alrededor del hombro.
def hacia(p):
    """(u, w, a) que llevan la mano al punto `p` del mundo."""
    dx, dy, dz = (q - h for q, h in zip(p, HOMBRO))
    signo = 1 if dz >= 0 else -1
    return dx, signo * hypot(dy, dz), atan2(-dy * signo, dz * signo) * 180 / pi


CHAPA_EN_LABIO = suma(labio(0), (0, -0.05, TRAMA_H / 2 + 0.13))
PLEGADO = (-0.15, 0.95, -14.0)
ENCOGIDO = (-0.3, 0.32, -6.0)
COGE = hacia(suma(CHAPA_EN_LABIO, (0.0, -0.06, 0.1)))
CUELGA = [hacia(en_tablon(COLUMNAS[0] - 0.12, z + 0.08, -0.17)) for z in FILAS]
MANO = pista((1, PLEGADO), (14, PLEGADO), (17, (-0.05, 1.3, -14.0)), (19, PLEGADO), (23, PLEGADO),
             (27, (-0.05, 1.3, -14.0)), (29, PLEGADO), (34, PLEGADO), (36, (-0.25, 1.1, -14.0)), (40, COGE), (42, COGE),
             (44, (0.62, 0.75, -26.0)), (48, CUELGA[0]), (49, CUELGA[0]), (51, PLEGADO), (65, PLEGADO),
             (69, (0.25, 1.15, 4.0)), (71, (0.1, 1.05, -4.0)), (73, (0.1, 1.05, -4.0)),
             (74, CUELGA[0]), (75, CUELGA[0]), (76, CUELGA[1]), (77, CUELGA[2]), (78, CUELGA[3]),
             (80, (-0.36, 0.24, -6.0)), (81, ENCOGIDO),
             (83, ENCOGIDO), (86, (-0.05, 1.3, -14.0)), (89, PLEGADO), (92, PLEGADO))


def codo(f):
    """(giro del brazo, giro del antebrazo) en grados sobre el horizontal, con el codo hacia arriba."""
    u, w, _ = MANO(f)
    d = max(0.05, min(2 * LB - 0.001, hypot(u, w)))
    t, a = atan2(w, u), acos(d / (2 * LB))
    if t < -pi * 0.75:
        t += 2 * pi
    return (t + a) * 180 / pi, (t - a) * 180 / pi


def mano(f):
    """Dónde está la mano, en el mundo."""
    u, w, a = MANO(f)
    return suma(HOMBRO, (u, -w * sin(deg(a)), w * cos(deg(a))))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        boca1=(BOCAS[0], -0.03, 1.08),
        boca2=(BOCAS[1], -0.03, 1.08),
        tablon=en_tablon(0.5, FILAS[2] - 0.2),
        brazo=suma(HOMBRO, (0, -0.08, 0)),
        une=(-0.83, 0.0, 1.42),
        apunta=en_tablon(COLUMNAS[0], FILAS[0], -0.12),
        inunda=(BOCAS[2], -0.03, 1.08),
        foco=(0.0, 0.2, 1.6),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in escena.items()}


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


def tiembla(ob, *tramos):
    """Varias sacudidas [(primera, última, grados)] y quieto en los extremos de las acciones."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in tramos:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, "rotation_euler", reposo)


# El aparato ------------------------------------------------------------------------------------------


def hacer_aparato(parent):
    """Chasis cobalto con patas, franja, rejillas, cuatro bocas de latón y dos pilotos por boca. Bota entero."""
    g = group("Conmutador", parent)
    box(g, (0, AY, PIE + AH / 2), (AX, AF, AH), COBALTO, 0.09, seg=4)
    box(g, (0, AY, TECHO - 0.015), (AX - 0.16, AF - 0.16, 0.06), COBALTO_3, 0.02)
    box(g, (0, CARA_Y - 0.004, PIE + 0.05), (AX - 0.24, 0.03, 0.045), COBALTO_2, 0.01)
    for s in (-1, 1):
        box(g, (s * (AX / 2 + 0.01), AY - 0.38, PIE + AH / 2), (0.05, 0.1, 0.8), brass(), 0.015)
        for y in (0.2, 0.9):
            cyl(g, (s * 1.45, y, S + 0.055), 0.11, 0.11, CARA, 0.02, n=28)
        for i in range(4):  # rejillas del costado
            box(g, (s * (AX / 2 + 0.002), AY + 0.18, PIE + 0.3 + i * 0.14), (0.02, 0.44, 0.05), CARA, 0.008)
    for x in BOCAS:
        b = group("Boca", g, (x, CARA_Y, BOCA_Z))
        box(b, (0, -0.002, 0), (BOCA_W + 0.04, 0.02, BOCA_H + 0.04), ink, 0.006)
        for s in (-1, 1):
            box(b, (s * (BOCA_W / 2 + 0.028), -0.045, 0), (0.06, 0.12, BOCA_H + 0.115), brass(), 0.02)
            box(b, (0, -0.045, s * (BOCA_H / 2 + 0.028)), (BOCA_W + 0.115, 0.12, 0.06), brass(), 0.02)
        for i in range(4):  # contactos
            box(b, (-0.165 + i * 0.11, -0.016, 0.26), (0.045, 0.016, 0.11), brass(), 0.004)
    for x in (-0.83, 0.0, 0.83):
        cyl(g, (x, CARA_Y - 0.02, BOCA_Z + 0.33), 0.028, 0.03, brass(rims), 0.006, FRONT, n=16)
    graba(g, "location", lambda f: (0, 0, bote(f)))
    hincha = {83: 1.02, 84: 1.05, 85: 1.02}
    graba(g, "scale", lambda f: (hincha.get(f, 1), 1, 1))
    luces = group("Pilotos", g)
    for x in (-0.83, 0.0, 0.83):
        ball(luces, (x, CARA_Y - 0.035, BOCA_Z - 0.3), (0.045, 0.025, 0.045), lit(mint, 1.5), n=16)
    visible(luces, (15, 62), (63, 92))
    return g


def chapa(par, sitio, color, nombre="Chapa"):
    """La tarjeta de red: rombo ancho con contactos de latón y un punto del color de su edificio."""
    g = group(nombre, par, sitio)
    r = group("Rombo", g, Z, Z, (1.75, 1, 1))
    box(r, Z, (0.215, 0.05, 0.215), color, 0.012, (0, pi / 4, 0))
    box(r, (0, -0.02, 0), (0.165, 0.03, 0.165), MARFIL if color != GRIS else "#c3ccd3", 0.008, (0, pi / 4, 0))
    for x in (-0.1, 0.1):
        box(g, (x, -0.045, 0), (0.035, 0.02, 0.07), brass(), 0.005)
    cyl(g, (0, -0.045, 0), 0.05, 0.025, TEJA if color != GRIS else GRIS, 0.008, FRONT, n=24)
    return g


def hacer_tablon(aparato):
    """Tablón inclinado con marco de latón, cuatro filas de dos casillas y ganchos; las patas, detrás."""
    g = group("Tablón", aparato, TABLON, (deg(INCLINA), 0, 0))
    box(g, (0, 0.02, 0.82), (2.34, 0.07, 1.6), CREMA_2, 0.025)
    for s in (-1, 1):
        box(g, (s * 1.17, -0.02, 0.82), (0.08, 0.13, 1.68), brass(), 0.022)
        box(g, (0, -0.02, 0.82 + s * 0.8), (2.4, 0.13, 0.08), brass(), 0.022)
        box(g, (s * 0.8, 0.33, 0.45), (0.08, 0.08, 1.0), CARA, 0.015, (deg(24), 0, 0))
        ball(g, (s * 1.17, -0.02, 1.68), 0.07, brass(), n=20)
    for z in FILAS:
        for x in COLUMNAS:
            box(g, (x, -0.025, z), (0.98 if x < 0 else 1.0, 0.03, 0.32), MARFIL, 0.014)
            cyl(g, (x, -0.055, z + 0.125), 0.02, 0.05, brass(rims), 0.004, FRONT, n=12)
    # Lo apuntado: la chapa del teja y su casita.
    ve = group("Chapa colgada a la vista", g)
    c = chapa(ve, (COLUMNAS[0], -0.085, FILAS[0]), CIAN, "Chapa colgada")
    tiembla(c, (48, 53, (0, 14, 0)), (75, 80, (0, 7, 0)))
    visible(ve, (48, 92))
    ve = group("Casita a la vista", g)
    c = group("Casita", ve)
    box(c, (0, -0.02, 0.1), (0.42, 0.14, 0.2), TEJA, 0.014)
    box(c, (0, -0.02, 0.215), (0.48, 0.18, 0.04), CREMA, 0.01)
    box(c, (0.1, -0.095, 0.065), (0.08, 0.02, 0.12), MADERA, 0.005)
    for x in (-0.12, -0.01):
        box(c, (x, -0.095, 0.115), (0.07, 0.02, 0.08), PANTALLA, 0.005)
    pone = COLUMNAS[1], -0.08, FILAS[0] - 0.13
    sitios, formas = (dict(v) for v in valores_cae(46, 51, suma(pone, (0, 0, 0.5)), pone))
    graba(c, "location", lambda f: sitios[max(46, min(51, f))])
    graba(c, "scale", lambda f: formas[max(46, min(51, f))])
    visible(ve, (46, 92))
    # Marco ámbar que baja fila a fila mientras el brazo busca.
    ve = group("Marco a la vista", g)
    m = group("Marco", ve)
    for s in (-1, 1):
        box(m, (0, 0, s * 0.175), (2.2, 0.05, 0.045), lit(amber, 1.1), 0.012)
        box(m, (s * 1.08, 0, 0), (0.045, 0.05, 0.39), lit(amber, 1.1), 0.012)
    baja = pista((73, FILAS[0]), (75, FILAS[0]), (76, FILAS[1]), (77, FILAS[2]), (78, FILAS[3]), (92, FILAS[3]))
    graba(m, "location", lambda f: (0, -0.12, baja(f)))
    visible(ve, (74, 79))
    tiembla(g, (15, 19, (2.5, 0, 0)), (48, 52, (3, 0, 0)))
    return g


def hacer_brazo(aparato):
    """Brazo de latón de dos tramos con peana, codo y pinza de dos dedos."""
    x, y, z = HOMBRO
    cyl(aparato, (x, y, TECHO + 0.05), 0.2, 0.1, CARA, 0.025, n=36)
    cyl(aparato, (x, y, TECHO + 0.17), 0.11, 0.2, brass(), 0.02, n=28)
    plano = group("Brazo", aparato, HOMBRO)
    cyl(plano, Z, 0.135, 0.2, CARA, 0.025, FRONT, n=32)
    cyl(plano, (0, -0.11, 0), 0.07, 0.04, brass(), 0.01, FRONT, n=24)
    uno = group("Tramo 1", plano)
    box(uno, (LB / 2, 0, 0), (LB, 0.1, 0.15), brass(), 0.03)
    box(uno, (LB / 2, -0.055, 0), (LB - 0.36, 0.02, 0.06), CARA, 0.008)
    dos = group("Tramo 2", uno, (LB, 0, 0))
    cyl(dos, Z, 0.11, 0.18, CARA, 0.02, FRONT, n=28)
    cyl(dos, (0, -0.1, 0), 0.055, 0.03, brass(), 0.008, FRONT, n=20)
    box(dos, (LB / 2 - 0.06, 0, 0), (LB - 0.14, 0.085, 0.115), brass(), 0.026)
    pinza = group("Pinza", dos, (LB - 0.08, 0, 0))
    ball(pinza, Z, 0.085, CARA, n=20)
    for s in (-1, 1):
        dedo = group("Dedo", pinza, (0.02, 0, s * 0.045))
        box(dedo, (0.075, 0, s * 0.02), (0.17, 0.08, 0.045), PORCELANA, 0.014)
        abre = pista((1, 24.0), (39, 24.0), (41, 4.0), (48, 4.0), (50, 24.0), (92, 24.0))
        graba(dedo, "rotation_euler", lambda f, s=s: (0, deg(-s * abre(f)), 0))
    graba(plano, "rotation_euler", lambda f: (deg(MANO(f)[2]), 0, 0))
    graba(uno, "rotation_euler", lambda f: (0, deg(-codo(f)[0]), 0))
    graba(dos, "rotation_euler", lambda f: (0, deg(codo(f)[0] - codo(f)[1]), 0))


# Cables y edificios ----------------------------------------------------------------------------------


COLORES = (TEJA, PORCELANA, CREMA, VERDE)


def hacer_cable(parent, i):
    """Cable gordo de nueve eslabones con su clavija, del color de su edificio."""
    n = 9
    for k in range(n):
        g = group("Eslabón", parent)
        cyl(g, (0, 0, -0.5), 0.068, 1.0, CARA if k % 3 else COLORES[i], 0.001, n=18)

        def tramo(f, k=k):
            return en_cable(i, k / n, f), en_cable(i, (k + 1) / n, f)

        def largo(f, tramo=tramo):
            a, b = tramo(f)
            return 1, 1, hypot(*(q - p for p, q in zip(a, b))) * 1.07
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(tuple(q - p for p, q in zip(*tramo(f)))))
        graba(g, "scale", largo)
    c = group("Clavija", parent)
    box(c, (0, -0.02, 0), (0.4, 0.26, 0.18), COLORES[i], 0.04)
    box(c, (0, 0.15, 0), (0.34, 0.14, 0.13), brass(), 0.015)
    for y in (-0.08, 0.02):
        box(c, (0, y, 0), (0.415, 0.035, 0.195), CARA, 0.012)
    cyl(c, (0, -0.17, 0), 0.075, 0.1, CARA, 0.015, FRONT, n=20)
    graba(c, "location", lambda f: clavija(i, f)[0])
    graba(c, "rotation_euler", lambda f: (deg(-clavija(i, f)[1]), 0, 0))


def ventanas(g, frente, sitios, w=0.12, h=0.14, color=PANTALLA):
    for x, z in sitios:
        box(g, (x, frente - 0.008, z), (w, 0.03, h), color, 0.008)


def hacer_edificios(parent):
    """Los cuatro edificios en miniatura: teja, blanco con placas solares, crema con frontón y verde con cúpula."""
    saltos = ((15, 34, 65), (15, 58, 88), (24, 88), (26, 88))
    for i, (x, y, alto, inclina) in enumerate(EDIFICIOS):
        g = group("Edificio", parent, (x, y, S))
        f = -0.26
        if i == 0:
            box(g, (0, 0, alto / 2 - 0.03), (0.66, 0.52, alto - 0.06), TEJA, 0.016)
            box(g, (0, 0, alto - 0.035), (0.72, 0.58, 0.07), CREMA, 0.015)
            box(g, (0, 0, alto / 2 - 0.02), (0.68, 0.54, 0.035), TEJA_2, 0.008)
            box(g, (0.16, f - 0.01, 0.14), (0.15, 0.03, 0.27), MADERA, 0.01)
            ventanas(g, f, ((-0.2, 0.18), (-0.02, 0.18), (-0.2, 0.52), (-0.01, 0.52), (0.18, 0.52)))
        elif i == 1:
            box(g, (0, 0, alto / 2 - 0.06), (0.66, 0.52, alto - 0.12), PORCELANA, 0.02)
            box(g, (-0.09, f - 0.008, 0.36), (0.4, 0.03, 0.36), CELESTE, 0.012)
            box(g, (-0.09, f - 0.025, 0.36), (0.4, 0.012, 0.025), PORCELANA, 0.004)
            box(g, (0.21, f - 0.01, 0.16), (0.14, 0.03, 0.3), CARA, 0.01)
            t = group("Cubierta", g, (0, 0, alto - 0.05), (deg(inclina), 0, 0))
            box(t, Z, (0.76, 0.62, 0.06), PORCELANA, 0.015)
            for s in (-1, 1):
                box(t, (s * 0.18, 0, 0.038), (0.33, 0.52, 0.03), SOLAR, 0.008)
        elif i == 2:
            box(g, (0, 0, alto / 2 - 0.04), (0.66, 0.52, alto - 0.08), CREMA, 0.016)
            box(g, (0, 0, alto - 0.035), (0.74, 0.6, 0.07), CREMA_2, 0.015)
            for s in (-1, 1):
                cyl(g, (s * 0.13, f - 0.05, 0.19), 0.035, 0.36, MARFIL, 0.008, n=18)
            box(g, (0, f - 0.05, 0.4), (0.4, 0.14, 0.06), CREMA_2, 0.012)
            box(g, (0, f - 0.01, 0.17), (0.14, 0.03, 0.32), MADERA, 0.01)
            ventanas(g, f, ((-0.23, 0.54), (0.0, 0.54), (0.23, 0.54)))
        else:
            box(g, (0, 0, alto / 2 - 0.03), (0.66, 0.52, alto - 0.06), VERDE, 0.016)
            box(g, (0, 0, alto - 0.03), (0.74, 0.6, 0.06), VERDE_2, 0.015)
            for s in (-1, 1):
                cyl(g, (s * 0.31, f - 0.02, alto - 0.04), 0.055, 0.14, COBRE, 0.012, n=20)
                ball(g, (s * 0.31, f - 0.02, alto + 0.05), 0.055, COBRE, n=18)
            box(g, (0, f - 0.01, 0.17), (0.17, 0.03, 0.32), MADERA, 0.01)
            ventanas(g, f, ((-0.21, 0.2), (0.21, 0.2), (-0.21, 0.48), (0.0, 0.48), (0.21, 0.48)), color=MARFIL)
        # Se aplasta al dar o recibir y salta después.
        forma, sube = {}, {}
        for s in saltos[i]:
            for d, k, h in ((0, 0.86, 0), (1, 1.12, 0.1)):
                forma[s + d], sube[s + d] = k, h
        graba(g, "scale", lambda f, forma=forma: (1 + (1 - forma.get(f, 1)) * 0.4,) * 2 + (forma.get(f, 1),))
        graba(g, "location", lambda f, sube=sube, x=x, y=y: (x, y, S + sube.get(f, 0)))


# Tramas ----------------------------------------------------------------------------------------------


def hacer_trama(parent, nombre, sitio, tramos, color, inclina=None, duda=None):
    """Cajita cian con canto claro y su chapa encima. `duda`: poses en que lleva la interrogación."""
    ve = group(nombre + " a la vista", parent)
    g = group(nombre, ve)
    box(g, Z, (0.52, 0.42, TRAMA_H), CIAN, 0.03)
    for s in (-1, 1):
        box(g, (0, 0, s * (TRAMA_H / 2 - 0.02)), (0.535, 0.435, 0.04), MARFIL, 0.01)
    box(g, (0, -0.213, 0), (0.24, 0.012, 0.05), PORCELANA, 0.005)
    chapa(g, (0, -0.05, TRAMA_H / 2 + 0.13), color)
    graba(g, "location", sitio)
    graba(g, "rotation_euler", inclina or (lambda f: Z))
    visible(ve, *tramos)
    if duda:
        q = group("Duda", g, (0, -0.08, TRAMA_H / 2 + 0.36))
        tono = lit(amber, 1.0)
        ring(q, (0, 0, 0.3), 0.13, 0.042, tono, "Gancho", -pi / 2, pi, FRONT)
        cyl(q, (0, 0, 0.12), 0.042, 0.13, tono, 0.01, n=16)
        ball(q, (0, 0, -0.01), 0.055, tono, n=18)
        visible(q, duda)


def vuelo(salta, llega, desde=0.0, hasta=0.0):
    """Cabeceo de una trama en el aire, de un reposo a otro."""
    def giro(f):
        if f <= salta:
            return deg(desde), 0, 0
        if f >= llega:
            return deg(hasta), 0, 0
        t = (f - salta) / (llega - salta)
        return deg(desde + (hasta - desde) * t), deg(12 * sin(2 * pi * t)), 0
    return giro


def anima_tramas(parent):
    hacer_trama(parent, "Trama", lambda f: entrada(f, 34, 39, 52), ((31, 55),), CIAN, vuelo(34, 39))
    hacer_trama(parent, "Trama entregada", lambda f: salida(f, 1, 56, 58), ((55, 62),), CIAN,
                vuelo(56, 58, 0, EDIFICIOS[1][3]))
    hacer_trama(parent, "Trama desconocida", lambda f: entrada(f, 65, 70, 82), ((63, 84),), GRIS, vuelo(65, 70),
                (63, 81))
    for i in (1, 2, 3):
        hacer_trama(parent, "Copia", lambda f, i=i: salida(f, i, 85, 88), ((84, 92),), GRIS,
                    vuelo(85, 88, 0, EDIFICIOS[i][3]))
    # El duplicado que lleva el brazo, de la trama al tablón.
    ve = group("Duplicado a la vista", parent)
    d = chapa(ve, Z, CIAN, "Duplicado")
    resto = tuple(p - q for p, q in zip(suma(CHAPA_EN_LABIO, (0, -0.06, 0)), mano(41)))
    llega = tuple(p - q for p, q in zip(en_tablon(COLUMNAS[0], FILAS[0], -0.1), mano(48)))
    cambio = pista((41, resto), (48, llega))
    graba(d, "location", lambda f: suma(mano(max(41, min(48, f))), cambio(f)))
    ladea = pista((41, 0.0), (44, -16.0), (48, INCLINA))
    graba(d, "rotation_euler", lambda f: (deg(ladea(f)), 0, 0))
    visible(ve, (41, 47))


# Contexto --------------------------------------------------------------------------------------------


def hacer_tecnico(parent):
    """El técnico del operador: mono azul marino y casco amarillo. Mira lo que pasa y celebra cada conexión."""
    g = group("Técnico", parent, (2.36, 0.3, S), (0, 0, deg(-34)))
    for s in (-1, 1):
        cyl(g, (s * 0.1, 0, 0.24), 0.085, 0.48, MARINO, 0.04, top=0.09)
        box(g, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
    cyl(g, (0, 0, 0.68), 0.22, 0.46, MARINO, 0.08, top=0.18)
    cyl(g, (0, 0, 0.5), 0.222, 0.05, CASCO, 0.012)
    cyl(g, (0, 0, 0.94), 0.08, 0.1, "#be7556")
    n = group("Cabeza", g, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), "#be7556")
    ball(n, (0, 0.02, 0.23), (0.225, 0.22, 0.185), CASCO)
    cyl(n, (0, -0.05, 0.235), 0.245, 0.03, CASCO, 0.01, (deg(6), 0, 0))
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.13), (0.02, 0.012, 0.028), ink, n=12)
        b = group("Brazo del técnico", g, (s * 0.23, -0.02, 0.86))
        cyl(b, (0, 0, -0.17), 0.062, 0.36, MARINO, 0.03)
        ball(b, (0, 0, -0.37), 0.07, "#be7556", n=18)
        alza = pista((1, 14.0), (24, 14.0), (27, 158.0), (29, 148.0), (30, 148.0), (31, 14.0), (56, 14.0), (59, 128.0),
                     (60, 120.0), (62, 120.0), (63, 14.0), (78, 14.0), (81, 68.0), (84, 68.0), (87, 14.0), (92, 14.0))
        graba(b, "rotation_euler", lambda f, s=s, alza=alza: (deg(-12), deg(-s * alza(f)), 0))
    mira = pista((1, (4, 0, -20)), (12, (4, 0, -20)), (15, (-6, 0, -20)), (20, (2, 0, -4)), (30, (-6, 0, -4)),
                 (31, (4, 0, -24)), (41, (4, 0, -24)), (47, (-16, 0, -14)), (53, (-16, 0, -14)), (58, (8, 0, -20)),
                 (62, (8, 0, -20)), (63, (4, 0, -24)), (73, (-16, 0, -14)), (78, (0, 0, -14)), (80, (0, 0, 14)),
                 (82, (0, 0, -30)), (85, (2, 0, -14)), (88, (12, 0, 10)), (92, (12, 0, 10)))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in mira(f)))
    brinco = {25: 0.03, 26: 0.1, 27: 0.12, 28: 0.04, 87: 0.05, 88: 0.09, 89: 0.03}
    graba(g, "location", lambda f: (2.36, 0.3, S + brinco.get(f, 0)))


def hacer_contexto(parent):
    """Una planta a la izquierda y una bobina de cable a la derecha."""
    m = group("Planta", parent, (-2.35, 0.75, S))
    cyl(m, (0, 0, 0.15), 0.15, 0.3, CREMA, 0.03, top=0.2, n=32)
    cyl(m, (0, 0, 0.3), 0.17, 0.02, MADERA, 0.004, n=28)
    mata = group("Mata", m, (0, 0, 0.3))
    for i, (giro, ladeo, alto) in enumerate(((10, 6, 0.72), (100, 22, 0.55), (190, 18, 0.6), (280, 24, 0.5))):
        r = group("Rama", mata, Z, (0, deg(ladeo), deg(giro)))
        ball(r, (0, 0, alto * 0.62), (0.04, 0.12, alto * 0.45), HOJA if i % 2 else HOJA_2, n=16)
    tiembla(mata, (15, 21, (3, 8, 0)), (54, 59, (2, 6, 0)), (84, 89, (3, 8, 0)))
    b = group("Bobina", parent, (2.4, -0.55, S), (0, 0, deg(-20)))
    for z in (0.02, 0.26):
        cyl(b, (0, 0, z), 0.23, 0.035, CREMA_2, 0.01, n=36)
    cyl(b, (0, 0, 0.14), 0.17, 0.22, CARA, 0.03, n=32)
    for z in (0.08, 0.14, 0.2):
        ring(b, (0, 0, z), 0.175, 0.026, CELESTE)


def build(parent, cfg):
    base(parent, 3.0, accent=gold)
    cyl(parent, (0, 0, S - 0.012), 2.88, 0.03, MESA, 0.01, n=112)
    ring(parent, (0, 0, S + 0.002), 2.78, 0.012, MESA_2)
    aparato = hacer_aparato(parent)
    hacer_tablon(aparato)
    hacer_brazo(aparato)
    for i in range(4):
        hacer_cable(parent, i)
    hacer_edificios(parent)
    anima_tramas(parent)
    hacer_tecnico(parent)
    hacer_contexto(parent)
    return dict(ACCIONES)
