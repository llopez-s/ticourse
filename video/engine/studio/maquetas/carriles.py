"""Los carriles: dos redes (VLAN) sobre los mismos aparatos, y quién decide a cuál entra cada portátil.

Vista alta. Dos cintas anchas, una cian y otra ámbar, cruzan los mismos dos conmutadores sin tocarse y acaban cada una
en su grupo de tres portátiles. A la izquierda, junto a la toma, una plataforma redonda con una palanca de aguja lleva
el portátil nuevo a una cinta o a la otra; el banderín cian es el color que la toma tiene configurado. Al fondo, el
servidor RADIUS y el técnico; delante, el atril donde caen las respuestas. No hay letras.

- `separa`: se desenrolla la cinta cian y después la ámbar, sobre los mismos conmutadores; los portátiles de cada grupo
  saltan y se encienden con el color de su cinta.
- `asigna`: el servidor lanza una hoja de canto cian, que cae en el atril y se llena de renglones; la aguja gira a la
  cian y el portátil nuevo se desliza a esa cinta.
- `desvia`: lo mismo con una hoja de canto ámbar: el portátil acaba en la ámbar, y el banderín, que sigue cian, vibra.
- `corrige`: el técnico cambia la ficha ámbar del servidor por una cian; llega otra hoja, ahora cian, y el portátil
  vuelve a la plataforma y pasa a su cinta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  separa    1 se desenrolla la cinta cian (rueda entre 3 y 9)                                      reposo 11
           12 se desenrolla la ámbar (13-18)                                                       reposo 20
           21 saltan y se encienden los tres portátiles cian y los tres ámbar                      reposo 28-30
  asigna   31 el servidor lanza la hoja cian; cae en 41 y salen tres renglones                     reposo 43
           44 un pulso va del atril a la plataforma y la aguja gira a la cian                      reposo 51
           52 el portátil se desliza a la cinta cian y se enciende                                 reposo 57-60
  desvia   61 el servidor lanza la hoja ámbar; cae en 71 y salen tres renglones                    reposo 73
           74 pulso ámbar; la aguja gira a la ámbar y el banderín cian vibra                       reposo 81
           82 el portátil se desliza a la cinta ámbar; el banderín vuelve a vibrar                 reposo 87-90
  corrige  91 el técnico cambia la ficha del servidor: la ámbar salta al suelo y entra la cian     reposo 97
           98 llega la hoja cian; cae en 105 y salen tres renglones                                reposo 107
          108 el portátil vuelve, la aguja gira y el portátil pasa a la cinta cian                 reposo 117-120
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.4, 1.0, 20, 32)
ACCIONES = dict(separa=[1, 30], asigna=[31, 60], desvia=[61, 90], corrige=[91, 120])
# Los dos rollos a mitad de camino, las hojas en lo alto, la aguja pasada de largo y la ficha ámbar en el aire.
EXTREMOS = [6, 15, 37, 49, 67, 79, 95, 102]
# Las cintas, extendidas; la hoja, en el atril; la aguja, en su sitio; el portátil, en su cinta.
LATE_ANCHORS = {"cinta1": 11, "cinta2": 20, "separa": 20, "respuesta": 43, "asigna": 51, "desvia": 87, "corrige": 117}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cinta1": (0.03, 0.45, 0.392),  # la cian, entre los dos conmutadores (11-120)
    "cinta2": (0.03, -0.45, 0.392),  # la ámbar, igual (20-120)
    "aguja": (-2.45, -0.36, 0.462),  # el borde de la plataforma (siempre)
    "banderin": (-2.3195, 0.9337, 1.562),  # centro del banderín (siempre)
    "servidor": (0.229, 1.8215, 1.762),  # los pilotos del servidor (siempre)
    "respuesta": (-0.8412, -2.0152, 0.7311),  # la hoja en el atril (43-60, 73-90, 107-120)
    "puesto": (-2.5, 0.0, 0.722),  # el portátil nuevo, aún en la plataforma (1-52, 61-82)
    "separa": (0.67, 0.0, 0.712),  # entre las dos cintas, sobre un conmutador (20-30)
    "asigna": (-1.9, 0.36, 0.482),  # la punta de la aguja en la cinta cian (51-60, 114-120)
    "desvia": (-1.55, -0.45, 0.616),  # el portátil en la ámbar (87-108)
    "corrige": (-1.55, 0.45, 0.616),  # el portátil en la cian (57-60, 117-120)
    "foco": (0.0, 0.0, 0.8),
}

S = 0.362  # suelo: la tapa gris perla que cubre la peana
GIRO = CAMERA[2]
FIN = ACCIONES["corrige"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

PERLA, PERLA_2 = "#cfd7dd", "#b4c0c9"
CIAN_2, AMBAR_2 = "#1f9fb0", "#cf7f1c"
PAPEL, MADERA = "#f6ecd2", "#a8683f"
LIBRO, LIBRO_2 = "#2f6fa3", "#214f78"
PIEL, PELO, CAMISA = "#be7556", "#332435", "#e6eef0"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"
COLORES = {1: (co, CIAN_2), -1: (amber, AMBAR_2)}  # 1, la cinta del fondo; -1, la de delante

# Cintas: su eje, su ancho y el perfil que recorren (x, altura sobre el suelo).
EJE, ANCHO, GRUESO = 0.45, 0.55, 0.03
LOMO, TARIMA = 0.32, 0.05  # alto de los conmutadores y de las tarimas de los grupos
PERFIL = ((-1.9, 0.0), (-1.22, 0.0), (-0.9, LOMO), (-0.35, LOMO), (-0.05, 0.0), (0.1, 0.0), (0.4, LOMO), (0.94, LOMO),
          (1.16, TARIMA))
CONMUTADORES = (-0.625, 0.67)
GRUPO = (1.84, 0.85)
EQUIPOS = ((-0.34, 0.27), (0.34, 0.27), (0.0, -0.31))
ROLLO = 0.25
# Plataforma de la aguja, y recorrido del portátil nuevo hasta una cinta.
EJE_AGUJA, ALTO_HUB, LARGO_AGUJA = (-2.5, 0.0), 0.12, 0.84
GIRA = 35.0
VIA = ((-2.5, 0.0, ALTO_HUB), (-1.86, EJE, ALTO_HUB), (-1.55, EJE, GRUESO + 0.004))
SERVIDOR = (0.0, 2.1)
RANURA = (-0.22, -0.335, 1.15)  # donde encaja la ficha, medido en el servidor
ATRIL, VUELCA, CENTRO_ATRIL = (-0.9, -2.0), 35.0, 0.32
TECNICO, ESCALA = (-0.76, 1.55), 1.1
CABLE = ((-1.27, -1.95), (-1.95, -1.55), (-2.4, -1.0), (-2.5, -0.42))
BANDERIN = (-2.0, 1.05)
SUELTA = (-0.03, 1.32)  # donde cae la ficha ámbar
CADERA, HOMBRO, BRAZO = 0.46, (0.24, -0.02, 0.86), 0.43
HOLGADA = {s: (s * 0.3, -0.12, 0.47) for s in (-1, 1)}


# Geometría y pistas, sin Blender ---------------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def puesto(sitio, giro, p):
    """Un punto medido en una pieza que está en `sitio`, sobre el suelo, girada `giro` grados."""
    x, y = gira(p, giro)
    return sitio[0] + x, sitio[1] + y, S + p[2]


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def por_via(via, t):
    """El punto a la fracción `t` de una línea quebrada. Fuera de 0-1 sigue recto."""
    largos = [hypot(*(q - p for p, q in zip(a, b))) for a, b in zip(via, via[1:])]
    resta = t * sum(largos)
    for i, (a, b, largo) in enumerate(zip(via, via[1:], largos)):
        if resta <= largo or i == len(largos) - 1:
            return mezcla(a, b, resta / largo)
        resta -= largo


class Pista(dict):
    """El valor de algo en cada pose: un reposo por acción y, encima, los gestos en orden."""

    def __init__(self, reposo, **otros):
        for nombre, (a, b) in ACCIONES.items():
            self.update(dict.fromkeys(range(a, b + 1), otros.get(nombre, reposo)))

    def pon(self, valores):
        """Escribe [(pose, valor)] y mantiene el último hasta el final de su acción."""
        valores = list(valores)
        self.update(valores)
        f, v = valores[-1]
        fin = next(b for a, b in ACCIONES.values() if a <= f <= b)
        self.update(dict.fromkeys(range(f, fin + 1), v))
        return self

    def hitos(self, *puntos_):
        """Pasa por [(pose, valor)]; sale y llega parada en cada uno."""
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            self.pon([(f, a if a == b else mezcla(a, b, (1 - cos(pi * (f - f0) / (f1 - f0))) / 2))
                      for f in range(f0, f1 + 1)])
        return self

    def va(self, inicio, fin, hasta, previo=0.08, pasa=0.06):
        """Un `gesto` desde el valor que ya tenía."""
        return self.pon(valores_gesto(inicio, fin, self[inicio], hasta, previo, pasa))


def graba(ob, campo, pista):
    """Claves en las poses que cambian y siempre en la primera y la última de cada acción."""
    for f in range(1, FIN + 1):
        v = pista[f]
        if f in BORDES or v != pista[f - 1] or v != pista[f + 1]:
            key(ob, f, campo, v)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", {f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3
                        for f in range(1, FIN + 1)})


def brota(ob, *poses, siempre=()):
    """Aparece creciendo y se asienta en tres poses; dura hasta el final de la acción. En `siempre`, está puesto."""
    p = Pista((HIDE,) * 3, **{n: (1, 1, 1) for n in siempre})
    for f in poses:
        p.pon([(f, (0.55,) * 3), (f + 1, (1.22,) * 3), (f + 2, (1, 1, 1))])
    graba(ob, "scale", p)


def en_cinta(s):
    """(x, z, normal) a una distancia `s` del principio de la cinta."""
    for i, ((x0, z0), (x1, z1)) in enumerate(zip(PERFIL, PERFIL[1:])):
        largo = hypot(x1 - x0, z1 - z0)
        if s <= largo or i == len(PERFIL) - 2:
            t = min(1, s / largo)
            return x0 + (x1 - x0) * t, S + z0 + (z1 - z0) * t, ((z0 - z1) / largo, (x1 - x0) / largo)
        s -= largo


TRAMOS = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(PERFIL, PERFIL[1:])]
LARGO = sum(TRAMOS)


def nuevo(t):
    """Sitio del portátil nuevo: 0 en la plataforma, 1 en la cinta cian y -1 en la ámbar."""
    x, y, z = por_via(VIA, abs(t))
    return x, y if t >= 0 else -y, S + z


def en_atril(p):
    """Un punto del tablero inclinado del atril (x, y sobre la hoja, separación)."""
    y, z = gira(p[1:], VUELCA)
    return puesto(ATRIL, GIRO, (p[0], y, CENTRO_ATRIL + z))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    x1, y1, z1 = nuevo(1)
    crudos = dict(
        cinta1=(0.03, EJE, S + GRUESO),  # entre los dos conmutadores
        cinta2=(0.03, -EJE, S + GRUESO),
        aguja=(EJE_AGUJA[0] + 0.05, -0.36, S + 0.1),  # el borde de la plataforma (siempre)
        banderin=puesto(BANDERIN, GIRO, (-0.34, 0, 1.2)),
        servidor=puesto(SERVIDOR, GIRO, (0.12, -0.34, 1.4)),
        respuesta=en_atril((0.05, 0.0, 0.06)),
        puesto=(*EJE_AGUJA, S + ALTO_HUB + 0.24),  # el portátil nuevo en la plataforma (31-52, 61-82)
        separa=(CONMUTADORES[1], 0.0, S + LOMO + 0.03),  # entre las dos cintas, sobre un conmutador
        asigna=(-1.9, 0.36, S + ALTO_HUB),  # la punta de la aguja en la cinta cian (51-60, 114-120)
        desvia=(x1, -y1, z1 + 0.22),  # el portátil en la ámbar (87-108)
        corrige=(x1, y1, z1 + 0.22),  # el portátil en la cian (57-60, 117-120)
        foco=(0.0, 0.0, 0.8),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in crudos.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# El técnico ------------------------------------------------------------------------------------------


class Tecnico:
    """Persona articulada. Cada mano va a un punto medido en el cuerpo, y el brazo se estira lo justo para llegar."""

    def __init__(self, parent, sitio, giro):
        self.sitio, self.giro = sitio, giro
        self.cabeza, self.inclina = Pista((0.0, 0.0, 0.0)), Pista(0.0)
        self.mano = {s: Pista(HOLGADA[s]) for s in (-1, 1)}
        c = self.cuerpo = group("Técnico", parent, (*sitio, S), (0, 0, deg(giro)), ESCALA)
        for s in (-1, 1):
            cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
            box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
        t = self.torso = group("Torso", c, (0, 0, CADERA))
        cyl(t, (0, 0, 0.21), 0.2, 0.46, CAMISA, 0.07, top=0.165)
        for s in (-1, 1):  # el chaleco, abierto por delante
            box(t, (s * 0.115, -0.045, 0.2), (0.17, 0.33, 0.44), co, 0.07, (0, deg(-4 * s), 0))
            box(t, (s * 0.12, -0.215, 0.12), (0.1, 0.02, 0.09), CIAN_2, 0.008)
        self.brazos = {}
        for s in (-1, 1):
            b = self.brazos[s] = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
            ball(b, Z, 0.078, co)
            cyl(b, (0, 0, -0.185), 0.058, 0.37, CAMISA, 0.02, top=0.07)
            ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        cyl(t, (0, 0, 0.48), 0.075, 0.1, PIEL)
        n = self.cuello = group("Cabeza", t, (0, 0, 0.52))
        ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
        ball(n, (0, 0.05, 0.215), (0.208, 0.175, 0.185), PELO)
        for s in (-1, 1):
            ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
            ball(n, (s * 0.2, 0, 0.14), (0.03, 0.045, 0.055), PIEL)

    def al_cuerpo(self, p):
        x, y = gira((p[0] - self.sitio[0], p[1] - self.sitio[1]), -self.giro)
        return x / ESCALA, y / ESCALA, (p[2] - S) / ESCALA

    def donde(self, lado, f):
        """La mano, en el mundo (con el torso derecho)."""
        return puesto(self.sitio, self.giro, tuple(v * ESCALA for v in self.llega(lado, f)))

    def llega(self, lado, f):
        """Entre dos gestos la mano da un rodeo, para que el brazo no se encoja."""
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(a - b for a, b in zip(self.mano[lado][f], hombro))
        falta = max(1, 0.85 * BRAZO / hypot(*d))
        return tuple(a + b * falta for a, b in zip(hombro, d))

    def graba(self):
        poses = range(1, FIN + 1)
        graba(self.torso, "rotation_euler", {f: (deg(self.inclina[f]), 0, 0) for f in poses})
        graba(self.cuello, "rotation_euler", {f: tuple(deg(v) for v in self.cabeza[f]) for f in poses})
        for s, b in self.brazos.items():
            giros, tallas = {}, {}
            for f in poses:
                x, y, z = (a - b for a, b in zip(self.llega(s, f), (s * HOMBRO[0], *HOMBRO[1:])))
                largo = hypot(x, y, z)
                giros[f] = (asin(y / largo), atan2(-x, -z), 0)
                tallas[f] = (1, 1, largo / BRAZO)
            graba(b, "rotation_euler", giros)
            graba(b, "scale", tallas)


# Piezas ----------------------------------------------------------------------------------------------


def portatil(par, ancho, tapa, *lados):
    """Portátil abierto, de cara a -y, con el origen en el centro de su base. Devuelve sus pantallas encendidas."""
    hondo, alto = ancho * 0.72, ancho * 0.66
    box(par, (0, 0, 0.025), (ancho, hondo, 0.05), PORCELANA, 0.018)
    box(par, (0, hondo * 0.13, 0.052), (ancho * 0.84, hondo * 0.46, 0.008), CARA, 0.003)
    t = group("Tapa", par, (0, hondo / 2 - 0.02, 0.045), (deg(-16), 0, 0))
    box(t, (0, 0, alto / 2), (ancho, 0.04, alto), tapa, 0.018)
    box(t, (0, -0.022, alto / 2), (ancho * 0.88, 0.012, alto * 0.84), "#5d6f7e", 0.005)
    luces = {}
    for lado in lados:
        g = luces[lado] = group("Pantalla encendida", t, (0, -0.032, alto / 2))
        box(g, Z, (ancho * 0.88, 0.012, alto * 0.84), lit(COLORES[lado][0], 1.0), 0.005)
        for z, w in ((0.13, 0.42), (-0.11, 0.62)):
            box(g, (-ancho * (0.64 - w) / 2, -0.009, alto * z), (ancho * w, 0.008, alto * 0.1), CARA, 0.003)
    return luces


def hacer_conmutador(parent, x):
    """Caja baja y ancha, atravesada bajo las cintas: bocas y pilotos en su costado y una luz por cinta en la tapa."""
    g = group("Conmutador", parent, (x, 0, S))
    box(g, (0, 0, LOMO / 2), (0.55, 2.2, LOMO), PORCELANA, 0.05)
    box(g, (0.278, 0, LOMO * 0.46), (0.02, 2.04, 0.22), CARA, 0.008)
    box(g, (0, 0, LOMO + 0.004), (0.4, 0.24, 0.02), CELESTE, 0.008)
    for i in range(7):
        y = -0.9 + i * 0.3
        box(g, (0.288, y, 0.115), (0.016, 0.17, 0.1), ink, 0.004)
        ball(g, (0.29, y, 0.212), 0.022, lit(mint, 1.4), n=12)
    box(g, (0, -1.103, LOMO * 0.46), (0.45, 0.02, 0.2), CARA, 0.008)
    for i in (-1, 0, 1):
        box(g, (i * 0.14, -1.115, 0.115), (0.1, 0.016, 0.1), ink, 0.004)
        ball(g, (i * 0.14, -1.115, 0.212), 0.022, lit(mint, 1.4), n=12)
    luces = {}
    for lado, (color, _) in COLORES.items():
        cyl(g, (0, lado * 0.9, LOMO + 0.006), 0.115, 0.02, CARA, 0.006, n=28)
        luces[lado] = group("Paso encendido", g, (0, lado * 0.9, LOMO + 0.018))
        cyl(luces[lado], Z, 0.09, 0.022, lit(color, 1.6), 0.006, n=28)
    return luces


def hacer_cinta(parent, lado):
    """Cinta por tramos (cada uno crece desde su principio), la alfombra final y el rollo. Devuelve sus partes."""
    color, canto = COLORES[lado]
    tramos = []
    for i, ((x0, z0), (x1, z1)) in enumerate(zip(PERFIL, PERFIL[1:])):
        largo = TRAMOS[i] + 0.012
        g = group("Tramo de cinta", parent, (x0, lado * EJE, S + z0), (0, -atan2(z1 - z0, x1 - x0), 0))
        box(g, (largo / 2, 0, GRUESO / 2), (largo, ANCHO, GRUESO), color, 0.008)
        for s in (-1, 1):
            box(g, (largo / 2, s * (ANCHO / 2 - 0.035), GRUESO / 2), (largo, 0.04, GRUESO + 0.012), canto, 0.006)
        if i in (0, 2, 6):  # puntas de flecha: el sentido de la marcha
            for s in (-1, 1):
                box(g, (largo * 0.55, s * 0.06, GRUESO + 0.003), (0.2, 0.05, 0.01), PORCELANA, 0.003,
                    (0, 0, deg(-45 * s)))
        tramos.append(g)
    alfombra = group("Alfombra", parent, (PERFIL[-1][0], lado * EJE, S + TARIMA))
    box(alfombra, (0.68, lado * (GRUPO[1] - EJE), 0.007), (1.3, 1.22, 0.014), color, 0.005)
    box(alfombra, (0.68, lado * (GRUPO[1] - EJE) - 0.585, 0.01), (1.3, 0.04, 0.018), canto, 0.005)
    rollo = group("Rollo", parent, (PERFIL[0][0], lado * EJE, S + ROLLO))
    cyl(rollo, Z, ROLLO, ANCHO, color, 0.012, FRONT, n=40)
    cara = -ANCHO / 2  # solo se ve el lado de la cámara
    for r in (0.2, 0.14, 0.08):
        ring(rollo, (0, cara - 0.002, 0), r, 0.012, canto, rot=FRONT)
    cyl(rollo, (0, cara, 0), 0.045, 0.03, brass(), 0.006, FRONT, n=20)
    box(rollo, (0.17, cara - 0.004, 0), (0.1, 0.016, 0.035), PORCELANA, 0.005)
    return tramos, alfombra, rollo


def hacer_plataforma(parent):
    """Plataforma redonda y aguja: una pasarela con punta de flecha y una palanca de latón que gira con ella."""
    g = group("Plataforma", parent, (*EJE_AGUJA, S))
    cyl(g, (0, 0, 0.035), 0.43, 0.07, PORCELANA, 0.02, n=64)
    ring(g, (0, 0, 0.072), 0.385, 0.014, brass())
    a = group("Aguja", g, (0, 0, 0.07))
    cyl(a, (0, 0, 0.02), 0.34, 0.04, PERLA_2, 0.012, n=56)
    box(a, (LARGO_AGUJA / 2 - 0.06, 0, 0.022), (LARGO_AGUJA - 0.12, 0.3, 0.044), CARA, 0.012)
    for s in (-1, 1):
        box(a, (LARGO_AGUJA / 2 - 0.06, s * 0.135, 0.03), (LARGO_AGUJA - 0.12, 0.035, 0.05), brass(), 0.01)
    cyl(a, (LARGO_AGUJA - 0.07, 0, 0.024), 0.2, 0.048, brass(), 0.01, n=3)
    line(a, [(-0.2, 0, 0.048), (LARGO_AGUJA - 0.1, 0, 0.048)], 0.02, PORCELANA)
    box(a, (-0.345, 0, 0.03), (0.16, 0.2, 0.07), CARA, 0.02)
    palanca = group("Palanca", a, (-0.345, 0, 0.05), (0, deg(-5), 0))
    cyl(palanca, (0, 0, 0.32), 0.036, 0.64, brass(rims), 0.01, n=20)
    cyl(palanca, (0, 0, 0.5), 0.05, 0.05, brass(), 0.012, n=20)
    ball(palanca, (0, 0, 0.68), 0.1, brass(), n=28)
    return a


def hacer_toma(parent):
    """La toma, con su boca y sus tornillos, el cable hasta la plataforma y el banderín. Devuelve el banderín."""
    g = group("Toma", parent, (-2.4, 0.86, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.27), (0.5, 0.24, 0.54), PORCELANA, 0.05)
    box(g, (0, -0.125, 0.29), (0.38, 0.02, 0.38), NIEBLA, 0.015)
    box(g, (0, -0.138, 0.27), (0.21, 0.02, 0.19), ink, 0.01)
    box(g, (0, -0.145, 0.19), (0.1, 0.02, 0.05), ink, 0.006)
    for x in (-0.14, 0.14):
        cyl(g, (x, -0.138, 0.43), 0.026, 0.02, brass(), 0.005, FRONT, n=16)
    line(parent, [(-2.36, 0.71, S + 0.26), (-2.4, 0.58, S + 0.16), (-2.44, 0.46, S + 0.06), (-2.48, 0.3, S + 0.04)],
         0.035, CARA, soft=True)
    p = group("Asta", parent, (*BANDERIN, S), (0, 0, deg(GIRO)))
    cyl(p, (0, 0, 0.03), 0.13, 0.06, CARA, 0.018, n=32)
    cyl(p, (0, 0, 0.74), 0.024, 1.42, brass(rims), 0.008, n=16)
    ball(p, (0, 0, 1.47), 0.05, brass(), n=20)
    b = group("Banderín", p, (0, 0, 1.2))
    box(b, (-0.33, 0, 0), (0.62, 0.035, 0.4), lit(co, 0.35), 0.014)
    for z in (-0.13, 0.13):
        box(b, (-0.33, -0.02, z), (0.6, 0.012, 0.05), PORCELANA, 0.004)
        cyl(b, (0, 0, z), 0.036, 0.05, brass(), 0.01, n=16)
    return b


def ficha(par, lado):
    """Ficha redonda, de cara a +z: color, aro claro y botón."""
    color, canto = COLORES[lado]
    cyl(par, Z, 0.17, 0.05, lit(color, 0.7), 0.014, n=40)
    ring(par, (0, 0, 0.026), 0.115, 0.014, PORCELANA)
    cyl(par, (0, 0, 0.026), 0.05, 0.014, canto, 0.004, n=20)


def hacer_servidor(parent):
    """Torre de porcelana con puerta oscura, libro con cierre de latón y ranura. Devuelve la torre y sus fichas."""
    g = group("Servidor RADIUS", parent, (*SERVIDOR, S), (0, 0, deg(GIRO)))
    for x in (-0.36, 0.36):
        for y in (-0.22, 0.22):
            box(g, (x, y, 0.03), (0.12, 0.12, 0.06), CARA, 0.02)
    box(g, (0, 0, 0.8), (0.94, 0.6, 1.5), PORCELANA, 0.06)
    box(g, (0, -0.302, 0.5), (0.78, 0.03, 0.78), CARA, 0.03)
    box(g, (0, 0, 1.56), (1.0, 0.66, 0.07), CELESTE, 0.03)
    box(g, (0, 0, 1.598), (0.9, 0.1, 0.012), ink, 0.004)  # rendija por la que sale la hoja
    libro = group("Libro de credenciales", g, (0.04, -0.35, 0.5))
    box(libro, Z, (0.46, 0.09, 0.56), LIBRO, 0.02)
    box(libro, (0.02, -0.006, 0), (0.43, 0.09, 0.5), PAPEL, 0.012)
    box(libro, (0, -0.052, 0), (0.46, 0.02, 0.56), LIBRO, 0.01)
    box(libro, (-0.2, -0.056, 0), (0.06, 0.03, 0.57), LIBRO_2, 0.012)
    box(libro, (0.2, -0.066, 0), (0.12, 0.03, 0.09), brass(), 0.012)
    box(libro, (0.03, -0.066, 0.1), (0.17, 0.016, 0.13), co, 0.007)  # escudo
    box(libro, (0.03, -0.066, 0.04), (0.12, 0.016, 0.12), co, 0.007, (0, deg(45), 0))
    cyl(g, (RANURA[0], -0.302, RANURA[2]), 0.225, 0.03, ink, 0.01, FRONT, n=48)
    ring(g, (RANURA[0], -0.32, RANURA[2]), 0.225, 0.022, brass(), rot=FRONT)
    for i in range(3):  # rejilla y pilotos
        box(g, (0.23, -0.302, 1.06 + i * 0.07), (0.28, 0.02, 0.028), CARA, 0.006)
    for i, color in enumerate((mint, co)):
        cyl(g, (0.16 + i * 0.13, -0.306, 1.32), 0.034, 0.03, lit(color, 1.5), 0.006, FRONT, n=18)
    fichas = {}
    for lado in COLORES:
        fichas[lado] = group("Ficha en la ranura", g, RANURA, FRONT)
        ficha(fichas[lado], lado)
    return g, fichas


def hacer_atril(parent):
    """Atril bajo inclinado, donde caen las respuestas, y su cable hasta la plataforma. Devuelve el tablero."""
    g = group("Atril", parent, (*ATRIL, S), (0, 0, deg(GIRO)))
    box(g, (0, 0.12, 0.1), (0.62, 0.42, 0.2), PORCELANA, 0.03)
    box(g, (0, 0.24, 0.25), (0.5, 0.16, 0.24), PORCELANA, 0.03)
    t = group("Tablero", g, (0, 0, CENTRO_ATRIL), (deg(VUELCA), 0, 0))
    box(t, Z, (0.98, 0.9, 0.05), rims, 0.02)
    box(t, (0, -0.44, 0.045), (0.98, 0.04, 0.07), brass(), 0.012)
    for x in (-0.47, 0.47):
        box(t, (x, 0, 0.022), (0.035, 0.88, 0.03), brass(), 0.01)
    line(parent, [(x, y, S + 0.02) for x, y in CABLE], 0.032, CARA, soft=True)
    return t


def hacer_hoja(parent, lado):
    """La respuesta: hoja crema con un canto de color bien ancho y tres renglones. Devuelve la hoja y los renglones."""
    color, canto = COLORES[lado]
    h = group("Respuesta", parent)
    box(h, Z, (0.86, 0.78, 0.028), PAPEL, 0.01)
    for x, y, w, d in ((-0.36, 0, 0.16, 0.8), (0.415, 0, 0.05, 0.8), (0, 0.375, 0.88, 0.05), (0, -0.375, 0.88, 0.05)):
        box(h, (x, y, 0.002), (w, d, 0.042), lit(color, 0.45), 0.01)
    renglones = []
    for i, w in enumerate((0.44, 0.52, 0.36)):
        r = group("Renglón", h, (-0.2, 0.2 - i * 0.2, 0.02))
        cyl(r, Z, 0.05, 0.016, canto, 0.005, n=20)
        box(r, (0.1 + w / 2, 0, 0), (w, 0.07, 0.014), CARA, 0.005)
        renglones.append(r)
    return h, renglones


def hacer_contexto(parent):
    """Planta al fondo y rollo de cable delante. Devuelve la mata, que se mece."""
    m = group("Planta", parent, (1.35, 2.15, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, PORCELANA, 0.03, top=0.23)
    ring(m, (0, 0, 0.29), 0.217, 0.014, brass())
    cyl(m, (0, 0, 0.375), 0.19, 0.02, MADERA, 0.004)
    mata = group("Mata", m, (0, 0, 0.38))
    for i, (giro, incl, alto) in enumerate(((10, 14, 0.8), (75, 30, 0.64), (150, 20, 0.7), (225, 28, 0.56),
                                            (290, 28, 0.62), (30, 44, 0.4))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.19), HOJA if i % 2 else HOJA_2, n=16)
    c = group("Rollo de cable", parent, (0.75, -2.2, S))
    for i in range(3):
        ring(c, (0.01 * (i % 2), 0, 0.045 + i * 0.07), 0.25, 0.042, CELESTE)
    line(c, [(0.25, 0, 0.05), (0.42, -0.1, 0.035), (0.52, 0.02, 0.035)], 0.035, CELESTE, soft=True)
    box(c, (0.56, 0.06, 0.045), (0.13, 0.1, 0.08), PORCELANA, 0.015, (0, 0, deg(50)))
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_cinta(parent, lado, prepara, sale, llega, luces):
    """Desenrolla una cinta en `separa`; en las otras acciones está puesta. `luces` son los pasos de cada conmutador."""
    tramos, alfombra, rollo = hacer_cinta(parent, lado)
    avance = Pista(0.0).pon(valores_gesto(sale, llega, 0.0, LARGO, 0, 0))
    puesta = dict(asigna=(1, 1, 1), desvia=(1, 1, 1), corrige=(1, 1, 1))
    antes = 0
    for g, largo in zip(tramos, TRAMOS):
        parte = {f: min(1, (avance[f] - antes) / largo) for f in range(1, llega + 1)}
        # El último tramo acaba justo en 1; sin avance no se ve nada, ni el canto.
        parte[llega] = 1
        graba(g, "scale", Pista((HIDE,) * 3, **puesta).pon(
            [(f, (t, 1, 1) if t > 0.001 else (HIDE,) * 3) for f, t in parte.items()]))
        antes += largo
    graba(alfombra, "scale", Pista((HIDE,) * 3, **puesta).pon(
        [(llega, (0.4, 0.45, 1)), (llega + 1, (1.02, 0.85, 1)), (llega + 2, (1, 1, 1))]))
    # El rollo mengua al soltar cinta. Antes de salir, retrocede un poco.
    sitio, vuelta, talla = Pista(Z), Pista(Z), Pista((HIDE,) * 3)
    for f in range(1, 31):
        x, z, (nx, nz) = en_cinta(avance[f])
        k = 1 - 0.72 * avance[f] / LARGO
        atras = sin(pi * min(1, max(0, (f - prepara) / (sale - prepara)))) if prepara < f < sale else 0
        sitio[f] = (x + nx * ROLLO * k - 0.05 * atras, lado * EJE, z + nz * ROLLO * k)
        vuelta[f] = (0, avance[f] / (ROLLO * 0.7) - 0.35 * atras, 0)
        talla[f] = (k * (1 + 0.1 * atras), 1, k * (1 - 0.1 * atras)) if f < llega else (HIDE,) * 3
    for campo, p in (("location", sitio), ("rotation_euler", vuelta), ("scale", talla)):
        graba(rollo, campo, p)
    for x, luz in zip(CONMUTADORES, luces):
        pasa = next(f for f in range(sale, llega + 1) if en_cinta(avance[f])[0] >= x)
        brota(luz[lado], pasa, siempre=tuple(puesta))


def anima_grupos(parent, giro):
    """Tarimas y portátiles. Se encienden en cadena en `separa`; al llegar el nuevo, su grupo da un salto."""
    for lado in COLORES:
        box(parent, (GRUPO[0], lado * GRUPO[1], S + TARIMA / 2), (1.38, 1.3, TARIMA), PORCELANA, 0.02)
        for i, (x, y) in enumerate(EQUIPOS):
            sitio = (GRUPO[0] + x, lado * GRUPO[1] + y, S + TARIMA + 0.015)
            g = group("Portátil del grupo", parent, sitio, (0, 0, deg(giro)))
            luces = portatil(g, 0.48, NIEBLA, lado)
            enciende = 21 + i + (0 if lado > 0 else 2)
            brota(luces[lado], enciende, siempre=("asigna", "desvia", "corrige"))
            salta = Pista(sitio)
            for f in [enciende] + ([52 + i, 112 + i] if lado > 0 else [82 + i]):
                salta.pon([(f + k, (*sitio[:2], sitio[2] + h)) for k, h in enumerate((0, 0.13, 0.07, 0))])
            graba(g, "location", salta)


def anima_nuevo(parent, aguja, giro):
    """El portátil nuevo y la aguja que lo encamina."""
    g = group("Portátil nuevo", parent, nuevo(0), (0, 0, deg(giro)))
    luces = portatil(g, 0.52, co, 1, -1)
    avance = Pista(0.0, corrige=-1.0)
    avance.va(52, 57, 1.0, 0.05, 0.04)
    avance.va(82, 87, -1.0, 0.05, 0.04)
    avance.hitos((108, -1.0), (111, 0.0)).va(113, 117, 1.0, 0.04, 0.04)
    graba(g, "location", {f: nuevo(t) for f, t in avance.items()})
    brota(luces[1], 55, 115)
    visible(luces[-1], (86, 90), (91, 108))
    rumbo = Pista(0.0, corrige=-GIRA)
    rumbo.va(44, 51, GIRA, 0.16, 0.12)
    rumbo.va(74, 81, -GIRA, 0.16, 0.12)
    rumbo.va(110, 114, GIRA, 0.05, 0.08)
    graba(aguja, "rotation_euler", {f: (0, 0, deg(r)) for f, r in rumbo.items()})


def anima_respuestas(parent, tablero):
    """Las hojas salen por la rendija del servidor, vuelan al atril y se llenan de renglones; después, el pulso."""
    dentro, fuera = (*SERVIDOR, S + 0.95), (*SERVIDOR, S + 1.98)
    llega = en_atril((0, 0.0, 0.042))
    vuelos = {1: ((32, 34, 41), (98, 100, 105)), -1: ((62, 64, 71),)}  # asoma, sale y cae
    pulsos = {1: (44, 107), -1: (74,)}
    cede = Pista((0, 0, CENTRO_ATRIL))
    via = [(x, y, S + 0.09) for x, y in CABLE]
    for lado, lista in vuelos.items():
        h, renglones = hacer_hoja(parent, lado)
        sitio, vuelta = Pista(dentro), Pista((pi / 2, 0, deg(GIRO)))
        for asoma, sale, cae in lista:
            sitio.pon(valores_gesto(asoma, sale, dentro, fuera, 0, 0))
            sitio.pon(valores_lanza(sale, cae, fuera, llega, 0.55))
            n = cae - sale
            vuelta.pon([(sale + i, (deg(90 + (VUELCA - 90) * i / n), deg(24 * sin(2 * pi * i / n)) if i % n else 0,
                                    deg(GIRO))) for i in range(n + 1)])
            for f, d in ((cae, -0.06), (cae + 1, 0.02), (cae + 2, 0.0)):
                sitio.pon([(f, (*llega[:2], llega[2] + d))])
                cede.pon([(f, (0, 0, CENTRO_ATRIL + d))])
        graba(h, "location", sitio)
        graba(h, "rotation_euler", vuelta)
        visible(h, *((a, next(b for _, b in ACCIONES.values() if b > a)) for a, _, _ in lista))
        for i, r in enumerate(renglones):
            p = Pista((HIDE,) * 3)
            for *_, cae in lista:  # el último entra ya asentado, para que la etapa acabe quieta
                p.pon([(cae + i + k, (v,) * 3) for k, v in enumerate((1.3, 1) if i < 2 else (1,))])
            graba(r, "scale", p)
        bola = group("Pulso", parent, via[0])
        ball(bola, Z, 0.1, lit(COLORES[lado][0], 2.0), n=20)
        ring(bola, Z, 0.15, 0.016, PORCELANA)
        va = Pista(via[0])
        for f in pulsos[lado]:
            va.pon([(f + i, por_via(via, i / 3)) for i in range(4)])
        graba(bola, "location", va)
        visible(bola, *((f, f + 3) for f in pulsos[lado]))
    graba(tablero, "location", cede)


def anima_servidor(parent, torre, fichas, tecnico):
    """La torre toma impulso para lanzar. En `corrige`, el técnico cambia la ficha de la ranura."""
    vaiven = Pista(0.0)
    vaiven.pon(valores_sacude(91, 97, 1.5))
    for f in (31, 61, 98):
        vaiven.hitos((f, 0.0), (f + 2, -5.0), (f + 4, 4.0), (f + 7, 0.0))
    graba(torre, "rotation_euler", {f: (deg(v), 0, deg(GIRO)) for f, v in vaiven.items()})
    # En la primera pose de `asigna` y de `desvia` la ranura está vacía: nada adelanta el color.
    brota(fichas[1], 32, 95)
    p = Pista((HIDE,) * 3, corrige=(1, 1, 1))
    p.pon([(62, (0.55,) * 3), (63, (1.22,) * 3), (64, (1, 1, 1))])
    graba(fichas[-1], "scale", p.pon([(93, (HIDE,) * 3)]))
    ranura = puesto(SERVIDOR, GIRO, RANURA)
    suelo = (*SUELTA, S + 0.026)
    vieja = group("Ficha retirada", parent, ranura)
    ficha(vieja, -1)
    graba(vieja, "location", Pista(ranura).pon(valores_lanza(93, 97, ranura, suelo, 0.3)))
    graba(vieja, "rotation_euler", Pista((pi / 2, 0, deg(GIRO))).pon(
        [(93 + i, (deg(90 + 270 * i / 4), 0, deg(GIRO))) for i in range(5)]))
    visible(vieja, (93, 120))
    # La nueva va en la mano hasta la ranura; desde la 95 se ve la que va con la torre.
    nueva = group("Ficha nueva", parent, ranura, (pi / 2, 0, deg(GIRO)))
    ficha(nueva, 1)
    dx, dy = gira((0.0, -0.09), GIRO)
    lleva = Pista(ranura)
    for f in range(91, 95):
        x, y, z = tecnico.donde(1, f)
        lleva.pon([(f, (x + dx, y + dy, z))])
    graba(nueva, "location", lleva)
    visible(nueva, (91, 94))


def anima_tecnico(t):
    """Mira lo que se mueve; celebra el acierto y se lleva la mano a la cabeza con el desvío."""
    centro, servidor, atril, plataforma = (4, 0, 0), (-10, 0, 55), (16, 0, -4), (12, 0, -42)
    t.cabeza.pon([(f, centro) for f in range(1, FIN + 1)])
    t.cabeza.hitos((1, centro), (4, plataforma), (9, (12, 0, 40)), (12, (12, 0, 40)), (14, plataforma),
                   (19, (14, 0, 36)), (30, (14, 0, 36)))
    for f in (31, 61):
        t.cabeza.hitos((f, centro), (f + 2, servidor), (f + 4, servidor), (f + 10, atril), (f + 13, atril),
                       (f + 16, plataforma), (f + 29, plataforma))
    t.cabeza.hitos((91, centro), (93, (0, 0, 46)), (96, (14, 0, 30)), (98, servidor), (100, servidor), (105, atril),
                   (108, atril), (111, plataforma), (120, plataforma))
    alza, asienta, cabeza = (-0.5, -0.16, 1.24), (-0.5, -0.16, 1.18), (-0.24, -0.1, 1.4)
    t.mano[-1].hitos((21, HOLGADA[-1]), (24, (-0.6, -0.2, 0.96)), (26, (-0.6, -0.2, 0.9)))
    t.mano[-1].hitos((53, HOLGADA[-1]), (56, alza), (57, asienta))
    t.mano[-1].hitos((82, HOLGADA[-1]), (85, cabeza), (87, (-0.27, -0.1, 1.36)))
    t.mano[1].hitos((82, HOLGADA[1]), (85, (0.52, -0.26, 0.8)), (87, (0.52, -0.26, 0.76)))
    t.inclina.hitos((82, 0.0), (85, 11.0), (87, 9.0))
    t.mano[-1].hitos((113, HOLGADA[-1]), (116, alza), (117, asienta))
    trae, encaja = (0.36, -0.36, 0.82), t.al_cuerpo(puesto(SERVIDOR, GIRO, (RANURA[0], RANURA[1] - 0.08, RANURA[2])))
    t.mano[1].pon([(91, trae)])
    t.mano[1].hitos((91, trae), (92, (0.34, -0.38, 0.76)), (95, encaja), (97, HOLGADA[1]))


def build(parent, cfg):
    base(parent, 3.1)
    cyl(parent, (0, 0, S - 0.006), 2.7, 0.012, PERLA, 0.004, n=112)
    giro = cfg.get("angle", CAMERA[2])
    luces = [hacer_conmutador(parent, x) for x in CONMUTADORES]
    anima_cinta(parent, 1, 1, 3, 9, luces)
    anima_cinta(parent, -1, 12, 14, 18, luces)
    anima_grupos(parent, giro)
    aguja, banderin = hacer_plataforma(parent), hacer_toma(parent)
    anima_nuevo(parent, aguja, giro)
    tecnico = Tecnico(parent, TECNICO, GIRO)
    anima_tecnico(tecnico)
    anima_respuestas(parent, hacer_atril(parent))
    anima_servidor(parent, *hacer_servidor(parent), tecnico)
    tecnico.graba()
    # El banderín vibra cuando el portátil se va a la otra cinta; la planta la mueve el aire de las hojas.
    vibra, mece = Pista(0.0), Pista(0.0)
    for tramo in ((74, 81), (82, 87)):
        vibra.pon(valores_sacude(*tramo, 24))
    for f in (5, 14, 21, 36, 66, 101):
        mece.pon(valores_sacude(f, f + 6, 5))
    graba(banderin, "rotation_euler", {f: (deg(v / 3), 0, deg(v)) for f, v in vibra.items()})
    graba(hacer_contexto(parent), "rotation_euler", {f: (deg(v), deg(v), 0) for f, v in mece.items()})
    return dict(ACCIONES)
