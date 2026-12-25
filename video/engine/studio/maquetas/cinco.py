"""Los cinco roles de maestro único: cinco tareas con un solo dueño, y las cinco viven en el primer controlador.

Una sala violeta de noche con herrajes de latón. En arco, cinco pedestales con un emblema cada uno: 1 una plantilla
(esquema), 2 una puerta (nombres de dominio), 3 un talonario (RID), 4 un puente entre dos islitas (infraestructura) y
5, más grande, un despertador con campanas (emulador de PDC). Detrás, los dos controladores con su libro abierto; el
izquierdo tiene cinco repisas de latón vacías. El técnico lo mira todo desde un lado. No hay letras ni cifras.

- `presenta`: los pedestales suben en cadena; cada emblema cae encima, rebota y se enciende su foco.
- `pdc`: el reloj salta al frente y crece, sus agujas giran y se paran; dos sobres con llave salen del segundo
  controlador y entran en su base; una barrera baja delante de una ficha y se enciende un piloto coral.
- `reune`: (corte, los cinco en su pedestal) saltan en cadena a las repisas del controlador izquierdo, que se enciende
  en cian. El derecho sigue con su libro y su piloto menta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  presenta  1 plantilla (golpe en 8) y puerta (10)                                              reposo 14-15
           16 talonario (golpe en 21) y puente (23)                                             reposo 25-26
           27 el reloj, con un golpe que hace saltar a los otros cuatro (30)                     reposo 34-36
  pdc      37 el reloj salta al frente (cae en 44); las agujas giran y se paran                 reposo 49-50
           51 llegan los dos sobres (entran en 56 y 59)                                         reposo 61-62
           63 caen la ficha y la barrera; el brazo baja (67) y se enciende el piloto coral      reposo 70-72
  reune    73 (corte) saltan la plantilla (llega en 79) y la puerta (81)                        reposo 83-84
           85 saltan el talonario (91) y el puente (93)                                         reposo 95-96
           97 salta el reloj a lo más alto (101) y el controlador se enciende                   reposo 104-106
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import golpe, valores_cae, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (7.4, 1.25, 0, 20)
ACCIONES = dict(presenta=[1, 36], pdc=[37, 72], reune=[73, 106])
# El reloj al caer y al saltar, un sobre en lo alto, y los vuelos a las repisas.
EXTREMOS = [27, 41, 53, 77, 89, 99]
LATE_ANCHORS = {"esquema": 10, "nombres": 13, "presenta": 20, "rid": 23, "infra": 25, "reloj": 32, "pdc": 49,
                "barrera": 69, "reune": 103}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "esquema": (-2.4, 0.25, 1.42),  # la plantilla en su pedestal (10-73)
    "nombres": (-1.5, -0.8, 1.42),  # la puerta en su pedestal (13-75)
    "rid": (-0.35, -1.3, 1.33),  # el talonario en su pedestal (23-86); en `pdc` lo tapa el reloj
    "infra": (0.85, -1.05, 1.27),  # el puente en su pedestal (25-88)
    "reloj": (2.1, -0.15, 1.75),  # el reloj en su pedestal (32-38 y 73-97)
    "barrera": (1.586, -2.07, 0.97),  # el brazo, ya bajado (69-72)
    "dc1": (-0.85, 0.9, 1.598),  # libro del primer controlador (siempre)
    "dc2": (1.12, 0.9, 1.598),  # libro del segundo controlador (siempre)
    "presenta": (-0.35, -1.62, 0.55),  # frente del pedestal del centro (20-106)
    "pdc": (-0.3, -2.1, 2.118),  # campanas del reloj, ya delante (49-72)
    "reune": (-0.85, 1.25, 2.93),  # el reloj, en lo alto del primer controlador (103-106)
    "foco": (0.13, 0.9, 1.45),  # entre los dos controladores
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["reune"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

NOCHE, NOCHE_2, NOCHE_3 = "#5a41a8", "#3e2c7c", "#281c55"
LILA, LILA_2 = "#b9a4f2", "#8d73dc"
MARFIL, CREMA = "#fbf5e4", "#efe4c6"
LATON, FOCO = "#e0a94f", "#ffe2a6"
VERDE, VERDE_2 = "#1f8a5f", "#17513d"
CIAN, MENTA = "#22b9d6", "#18c79c"
PIEL, PELO = "#be7556", "#332435"

# Pedestales, de izquierda a derecha: esquema, nombres, RID, infraestructura y reloj.
SITIOS = ((-2.4, 0.35), (-1.5, -0.7), (-0.35, -1.2), (0.85, -0.95), (2.1, -0.05))
RADIOS = (0.42, 0.42, 0.42, 0.42, 0.52)
ALTO = 0.62
SUBEN = (1, 4, 16, 18, 26)
CAEN = ((4, 10), (6, 12), (17, 23), (19, 25), (27, 32))
GOLPES = tuple(golpe(*c) for c in CAEN)  # 8, 10, 21, 23 y 30
CAIDA = (1.25, 1.25, 1.25, 1.25, 1.05)  # desde qué altura cae cada emblema
# Controladores: centro, medidas; repisas del izquierdo (x, z de la tapa) y tamaño del emblema en ellas.
DC, DC_Z = ((-0.85, 1.4), (1.12, 1.4)), 2.1
TORRE, LOMO = 0.78, (0, -0.6, 1.6)  # la torre de `gemelos` a menor tamaño, y el eje de su libro
CIMA = S + DC_Z + 0.08
REPISAS = ((-1.79, 2.02), (-1.79, 1.2), (0.09, 2.02), (0.09, 1.2), (-0.85, CIMA))
REPISA_Y = 1.22
CHICO = (0.79, 0.79, 0.82, 0.7, 0.65)
SALTAN = ((74, 79), (76, 81), (86, 91), (88, 93), (97, 101))
# El reloj al frente, los sobres, la ficha y la barrera.
FRENTE, GRANDE = (-0.3, -1.9, S), 1.36
BRINCO = (39, 44)
BOCA = (0.5, 0.0, 0.17)  # de la base del reloj, a su derecha
SOBRES = ((51, 56), (54, 59))
POSTE, BRAZO = (0.95, -2.02), 1.06
TECNICO = (-2.38, -1.36)
FICHA = (1.55, -1.6)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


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


def vuelo(tramo, desde, hasta, altura):
    """El recorrido de `lanza` en una acción, quieto antes y después."""
    valores = dict(valores_lanza(*tramo, desde, hasta, altura))
    return lambda f: desde if f < tramo[0] else hasta if f > tramo[1] else valores[f]


def temblor(*golpes):
    """Suma de sacudidas [(inicio, fin, grados)] como función de la pose."""
    valores = [dict(valores_sacude(*g)) for g in golpes]
    return lambda f: sum(v.get(f, 0.0) for v in valores)


def tapa(i):
    """Centro de la tapa del pedestal `i`, ya subido."""
    return (*SITIOS[i], S + ALTO)


def repisa(i):
    x, z = REPISAS[i]
    return x, DC[0][1] if i == 4 else REPISA_Y, z


def sitio(i):
    """Dónde está la base del emblema `i` en cada pose."""
    cae = dict(valores_cae(*CAEN[i], suma(tapa(i), (0, 0, CAIDA[i])), tapa(i))[0])
    salta = vuelo(SALTAN[i], tapa(i), repisa(i), (0.45, 0.6, 0.55, 0.5, 0.4)[i])
    brinca = vuelo(BRINCO, tapa(4), FRENTE, 1.0)

    def valor(f):
        if f <= CAEN[i][1]:
            return cae.get(f, suma(tapa(i), (0, 0, CAIDA[i])))
        if f >= ACCIONES["reune"][0]:
            return salta(f)
        return brinca(f) if i == 4 else tapa(i)
    return valor


def talla(i):
    """Tamaño del emblema `i`: crece el reloj en `pdc`; en las repisas, todos menguan."""
    a, b = SALTAN[i]
    crece = pista((BRINCO[0], 1.0), (BRINCO[1], GRANDE)) if i == 4 else pista((1, 1.0))
    mengua = pista((a, 1.0), (b, CHICO[i]))
    return lambda f: crece(f) if f < ACCIONES["reune"][0] else mengua(f)


def aplasta(i):
    """Cuánto se achata: al caer, al coger impulso, al posarse, y el reloj cuando traga un sobre."""
    cae = {f: 1 - k[2] for f, k in valores_cae(*CAEN[i], 0.0, 1.0)[1]}
    a, b = SALTAN[i]
    toma = [(a - 1 if i in (0, 4) else a - 2, 0.0), (a, 0.2), (a + 1, -0.12), (b - 1, 0.0), (b, 0.2), (b + 1, -0.06),
            (b + 2, 0.0)]
    brinca = [(37, 0.0), (39, 0.22), (40, -0.14), (43, 0.0), (44, 0.24), (45, -0.1), (47, 0.0), (55, 0.0), (56, 0.12),
              (57, -0.04), (58, 0.0), (59, 0.12), (60, -0.04), (61, 0.0)]
    bota = [(GOLPES[4], 0.0), (GOLPES[4] + 1, -0.1), (GOLPES[4] + 2, 0.06), (GOLPES[4] + 4, 0.0)]
    otra = pista(*(brinca if i == 4 else bota), (72, 0.0), *toma)
    return lambda f: cae.get(f, 0.0) + otra(f)


def boca():
    return suma(FRENTE, tuple(v * GRANDE for v in BOCA))


def sobre_en(k):
    """Centro del sobre `k`: del libro del segundo controlador a la boca del reloj, por encima de los pedestales."""
    sale = (DC[1][0] - 0.2 + 0.4 * k, DC[1][1] - 0.5, S + 1.5)
    return vuelo(SOBRES[k], sale, suma(boca(), (0.1, 0, 0)), 1.05)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    medio = (0.45, 0.45, 0.36, 0.3, 0.78)
    emblemas = [suma(tapa(i), (0, -0.1, h)) for i, h in enumerate(medio)]
    p = dict(zip(("esquema", "nombres", "rid", "infra", "reloj"), emblemas))
    p |= dict(
        barrera=(POSTE[0] + BRAZO * 0.6, POSTE[1] - 0.05, S + 0.62),
        dc1=(DC[0][0], DC[0][1] - 0.5, S + LOMO[2] * TORRE),
        dc2=(DC[1][0], DC[1][1] - 0.5, S + LOMO[2] * TORRE),
        presenta=(SITIOS[2][0], SITIOS[2][1] - RADIOS[2], S + 0.2),
        pdc=suma(FRENTE, (0, -0.2, 1.3 * GRANDE)),
        reune=suma(repisa(4), (0, -0.15, 0.4)),
        foco=(0.13, 0.9, 1.45),
    )
    return {k: tuple(round(v, 4) for v in q) for k, q in p.items()}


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


def gira_en(ob, eje, grados):
    """Giro en un solo eje, en grados, alrededor del que ya tiene."""
    reposo = tuple(ob.rotation_euler)
    graba(ob, "rotation_euler", lambda f: tuple(r + deg(grados(f)) * (k == eje) for k, r in enumerate(reposo)))


# Emblemas: el origen en el centro de su base, de cara a -y -------------------------------------------


def persona_plana(par, x, y, z, s, color):
    """Retrato abstracto: círculo y hombros."""
    cyl(par, (x, y, z + 0.17 * s), 0.1 * s, 0.03, color, 0.008, FRONT, n=28)
    box(par, (x, y, z), (0.3 * s, 0.03, 0.15 * s), color, 0.012)


def plantilla(par):
    """Esquema: plancha de latón con huecos en forma de persona, de ordenador y de tres renglones."""
    box(par, (0, 0, 0.05), (0.6, 0.26, 0.1), NOCHE_3, 0.03)
    box(par, (0, 0, 0.5), (0.84, 0.09, 0.84), brass(LATON), 0.045)
    box(par, (0, -0.04, 0.5), (0.74, 0.03, 0.74), brass(gold), 0.02)
    persona_plana(par, -0.18, -0.05, 0.6, 0.95, NOCHE_3)
    box(par, (0.17, -0.05, 0.7), (0.28, 0.03, 0.2), NOCHE_3, 0.012)
    box(par, (0.17, -0.05, 0.565), (0.16, 0.03, 0.035), NOCHE_3, 0.008)
    for z, w in ((0.42, 0.56), (0.32, 0.56), (0.22, 0.56)):
        box(par, (0, -0.05, z), (w, 0.03, 0.05), NOCHE_3, 0.01)
    for x in (-0.35, 0.35):
        for z in (0.15, 0.85):
            cyl(par, (x, -0.055, z), 0.026, 0.025, brass(rims), 0.006, FRONT, n=16)
    return None


def puerta(par):
    """Nombres de dominio: una puerta con su placa y un timbre. Devuelve la hoja, con el pivote en la bisagra."""
    box(par, (0, 0, 0.04), (0.84, 0.36, 0.08), NOCHE_3, 0.025)
    for s in (-1, 1):
        box(par, (s * 0.33, 0, 0.45), (0.1, 0.16, 0.78), PORCELANA, 0.025)
    box(par, (0, 0, 0.87), (0.84, 0.2, 0.12), brass(LATON), 0.03)
    box(par, (0, 0.05, 0.45), (0.58, 0.03, 0.76), NOCHE_3, 0.008)
    box(par, (0, -0.11, 0.87), (0.44, 0.03, 0.06), MARFIL, 0.01)
    hoja = group("Hoja de la puerta", par, (-0.28, -0.02, 0.08), (0, 0, deg(-34)))
    box(hoja, (0.27, 0, 0.36), (0.54, 0.05, 0.71), CELESTE, 0.018)
    for z in (0.2, 0.52):
        box(hoja, (0.27, -0.028, z), (0.38, 0.02, 0.24), NIEBLA, 0.014)
    ball(hoja, (0.46, -0.06, 0.37), 0.042, brass(LATON), n=18)
    return hoja


def talonario(par):
    """RID: talonario grueso en un atril, con la primera hoja a medio arrancar. Los números son muescas."""
    box(par, (0, 0, 0.05), (0.8, 0.46, 0.1), NOCHE_3, 0.03)
    box(par, (0, 0.12, 0.2), (0.5, 0.1, 0.3), brass(LATON), 0.02, (deg(-20), 0, 0))
    t = group("Taco", par, (0, -0.13, 0.11), (deg(-32), 0, 0))
    box(t, (0, 0.06, 0.29), (0.8, 0.16, 0.58), CREMA, 0.015)
    box(t, (0, 0.15, 0.29), (0.84, 0.03, 0.62), VERDE_2, 0.012)
    box(t, (0, 0.06, 0.59), (0.86, 0.22, 0.09), brass(LATON), 0.025)
    box(t, (0, -0.025, 0.28), (0.76, 0.016, 0.53), MARFIL, 0.006)
    for i, h in enumerate((0.12, 0.24, 0.17, 0.3, 0.09)):
        box(t, (-0.26 + i * 0.13, -0.04, 0.08 + h / 2), (0.075, 0.02, h), VERDE, 0.01)
    hoja = group("Hoja suelta", t, (0, -0.035, 0.53), (deg(-16), 0, 0))
    box(hoja, (0.2, 0, -0.075), (0.36, 0.014, 0.15), lit(amber, 0.4), 0.005)
    return hoja


def puente(par):
    """Infraestructura: dos islitas con su casa, unidas por un puente de latón."""
    cyl(par, (0, 0, 0.03), 0.4, 0.06, CIAN, 0.015, n=48)
    for s, tono in ((-1, LILA_2), (1, VERDE)):
        cyl(par, (s * 0.33, 0, 0.12), 0.2, 0.2, NOCHE_3, 0.03, n=32, top=0.16)
        cyl(par, (s * 0.33, 0, 0.235), 0.2, 0.05, VERDE, 0.015, n=32)
        box(par, (s * 0.37, 0.02, 0.34), (0.19, 0.18, 0.17), PORCELANA, 0.02)
        box(par, (s * 0.37, 0.02, 0.44), (0.17, 0.2, 0.17), tono, 0.02, (0, deg(45), 0))
        box(par, (s * 0.37, -0.075, 0.315), (0.06, 0.02, 0.1), NOCHE_3, 0.006)
    arco = [(-0.24 + 0.08 * i, 0.27 + 0.13 * sin(pi * i / 6)) for i in range(7)]
    for y in (-0.11, 0.07):
        line(par, [(x, y, z + 0.07) for x, z in arco], 0.018, brass(LATON), soft=True)
    for x, z in arco[1:-1]:
        box(par, (x, -0.02, z), (0.07, 0.2, 0.03), brass(gold), 0.008)
    return None


def reloj(par):
    """Emulador de PDC: despertador con dos campanas sobre una base con boca. Devuelve las partes que se mueven."""
    box(par, (0, 0, 0.13), (0.94, 0.5, 0.26), NOCHE_2, 0.045)
    box(par, (0, 0, 0.27), (1.0, 0.56, 0.05), brass(LATON), 0.018)
    box(par, (0, 0, 0.02), (1.0, 0.56, 0.04), brass(LATON), 0.014)
    box(par, (0.475, 0, 0.17), (0.03, 0.4, 0.13), ink, 0.01)  # la boca
    ring(par, (0, -0.02, 0.27), 0.12, 0.03, brass(rims), a0=0, a1=pi, rot=FRONT)
    luces = []
    for x in (-0.16, 0.16):
        cyl(par, (x, -0.255, 0.14), 0.055, 0.02, NOCHE_3, 0.006, FRONT, n=24)
        g = group("Luz de sobre", par, (x, -0.268, 0.14))
        cyl(g, Z, 0.06, 0.02, lit(co, 1.8), 0.006, FRONT, n=24)
        luces.append(g)
    c = group("Caja del reloj", par, (0, 0, 0.3))
    for s in (-1, 1):
        line(c, [(s * 0.24, 0, 0.1), (s * 0.36, 0, -0.02)], 0.045, brass(LATON))
    cyl(c, (0, 0, 0.52), 0.5, 0.3, NOCHE, 0.05, FRONT, n=72)
    ring(c, (0, -0.15, 0.52), 0.47, 0.045, brass(LATON), rot=FRONT)
    cyl(c, (0, -0.15, 0.52), 0.45, 0.03, MARFIL, 0.008, FRONT, n=64)
    for i in range(12):
        a, largo = deg(30 * i), 0.1 if i % 3 == 0 else 0.055
        box(c, (0.38 * sin(a), -0.172, 0.52 + 0.38 * cos(a)), (0.034 if i % 3 == 0 else 0.022, 0.014, largo), NOCHE_3,
            0.004, (0, a, 0))
    agujas = []
    for nombre, largo, ancho, y in (("Horaria", 0.22, 0.06, -0.185), ("Minutero", 0.33, 0.042, -0.2)):
        g = group(nombre, c, (0, y, 0.52))
        box(g, (0, 0, largo / 2 - 0.03), (ancho, 0.014, largo + 0.06), NOCHE_2, 0.006)
        agujas.append(g)
    cyl(c, (0, -0.21, 0.52), 0.045, 0.03, brass(LATON), 0.008, FRONT, n=24)
    campanas = group("Campanas", c, (0, 0, 0.98))
    for s in (-1, 1):
        g = group("Campana", campanas, (s * 0.27, 0, 0.02), (0, deg(s * 28), 0))
        cyl(g, (0, 0, 0.02), 0.022, 0.12, brass(rims), 0.005, n=14)
        cyl(g, (0, 0, 0.12), 0.19, 0.13, brass(LATON), 0.03, n=40, top=0.07)
        ball(g, (0, 0, 0.2), 0.035, brass(gold), n=14)
    martillo = group("Martillo", c, (0, 0, 1.0))
    cyl(martillo, (0, 0, 0.08), 0.016, 0.18, brass(rims), 0.004, n=12)
    cyl(martillo, (0, 0, 0.18), 0.05, 0.1, NOCHE_2, 0.012, (0, deg(90), 0), n=20)
    return dict(luces=luces, agujas=agujas, campanas=campanas, martillo=martillo)


# Sala ------------------------------------------------------------------------------------------------


def hacer_pedestal(escena, i):
    """Tambor violeta con aros de latón que crece desde el suelo, con un foco que se enciende."""
    x, y = SITIOS[i]
    r = RADIOS[i]
    ring(escena, (x, y, S + 0.012), r + 0.05, 0.02, brass(LATON))
    p = group("Pedestal", escena, (x, y, S))
    cyl(p, (0, 0, 0.05), r, 0.1, NOCHE_3, 0.025, n=56)
    cyl(p, (0, 0, ALTO / 2), r - 0.07, ALTO - 0.08, NOCHE, 0.02, n=56)
    ring(p, (0, 0, 0.12), r - 0.05, 0.016, brass(LATON))
    cyl(p, (0, 0, ALTO - 0.05), r, 0.1, NOCHE_2, 0.025, n=56)
    ring(p, (0, 0, ALTO - 0.05), r + 0.002, 0.022, brass(LATON))
    cyl(p, (0, -r + 0.08, 0.32), 0.085, 0.05, brass(LATON), 0.012, FRONT, n=32)
    cyl(p, (0, -r + 0.052, 0.32), 0.062, 0.02, NOCHE_3, 0.006, FRONT, n=28)
    luz = group("Foco encendido", p)
    cyl(luz, (0, -r + 0.045, 0.32), 0.07, 0.024, lit(FOCO, 3), 0.008, FRONT, n=28)
    ring(luz, (0, 0, ALTO + 0.004), r - 0.05, 0.02, lit(FOCO, 1.8))
    inicio = SUBEN[i]
    sube = pista((inicio, 0.02), (inicio + 3, 1.07), (inicio + 4, 1.0))
    graba(p, "scale", lambda f: (1, 1, sube(f)))
    # Se apaga cuando el emblema se marcha.
    tramos = [(GOLPES[i], BRINCO[0]), (73, SALTAN[i][0])] if i == 4 else [(GOLPES[i], SALTAN[i][0])]
    visible(luz, *tramos)


def hacer_controlador(escena, i):
    """La torre de `gemelos` con menos piezas: puerta oscura, banda celeste, piloto menta y el libro de tapas cian.
    Devuelve el grupo y el libro."""
    g = group("Controlador", escena, (*DC[i], S))
    t = group("Torre", g, Z, Z, TORRE)
    box(t, (0, 0, 0.05), (1.36, 0.92, 0.1), CARA, 0.02)
    box(t, (0, 0, 1.33), (1.44, 1.0, 2.5), PORCELANA, 0.09)
    box(t, (0, 0, 2.44), (1.47, 1.03, 0.27), CELESTE, 0.05)
    box(t, (0, 0, 2.64), (1.3, 0.86, 0.12), NIEBLA, 0.04)
    box(t, (0, -0.51, 1.2), (1.24, 0.05, 2.06), CARA, 0.03)
    for z in (0.34, 0.6):
        box(t, (0, -0.545, z), (1.0, 0.03, 0.2), NOCHE_2, 0.02)
        box(t, (-0.3, -0.565, z), (0.24, 0.016, 0.07), lit(co, 1.3), 0.006)
    box(t, (0.55, -0.55, 0.86), (0.045, 0.05, 0.24), brass(LATON), 0.014)
    cyl(t, (0, -0.52, 2.44), 0.165, 0.05, CARA, 0.012, FRONT, n=40)
    ball(t, (0, -0.53, 2.44), (0.125, 0.07, 0.125), lit(MENTA, 1.7))
    box(t, (0, -0.64, LOMO[2] - 0.57), (1.26, 0.26, 0.05), brass(LATON), 0.016)
    libro = group("Libro", t, LOMO)
    for s in (-1, 1):
        h = group("Hoja", libro, Z, (0, 0, deg(-s * 10)))
        box(h, (s * 0.33, 0, 0), (0.66, 0.04, 1.08), CIAN, 0.016)
        box(h, (s * 0.3, -0.05, 0), (0.6, 0.07, 0.98), MARFIL, 0.012)
        for z in (-0.3, -0.12) if s < 0 else (-0.3, 0.02, 0.34):
            box(h, (s * 0.31, -0.09, z), (0.42, 0.014, 0.07), CELESTE, 0.005)
        if s < 0:
            persona_plana(h, -0.31, -0.09, 0.15, 1.0, CELESTE)
    return g, libro


def hacer_repisas(dc):
    """Cuatro repisas a los lados del primer controlador y una peana arriba. Devuelve su contorno encendido."""
    x0, y0 = DC[0]
    for i, (x, z) in enumerate(REPISAS):
        if i == 4:
            box(dc, (0, 0, DC_Z + 0.064), (0.72, 0.5, 0.03), brass(LATON), 0.006)
            continue
        lado = 1 if x > x0 else -1
        pos = (x - x0, REPISA_Y - y0, z - S)
        box(dc, suma(pos, (0, 0, -0.025)), (0.72, 0.42, 0.05), brass(LATON), 0.016)
        box(dc, suma(pos, (0, -0.215, -0.03)), (0.72, 0.02, 0.07), brass(gold), 0.008)
        line(dc, [suma(pos, (-lado * 0.31, 0.05, -0.3)), suma(pos, (lado * 0.18, 0.05, -0.05))], 0.022, brass(LATON))
    luz = group("Encendido", dc)
    t = group("Contorno de la torre", luz, Z, Z, TORRE)
    for s in (-1, 1):
        box(t, (s * 0.69, -0.505, 1.18), (0.07, 0.04, 2.24), lit(co, 2.2), 0.014)
    box(t, (0, -0.505, 0.1), (1.42, 0.04, 0.06), lit(co, 2.2), 0.014)
    for z in (2.3, 2.58):
        box(t, (0, 0, z), (1.5, 1.06, 0.05), lit(co, 1.8), 0.016)
    for x, z in REPISAS[:4]:
        box(luz, (x - x0, REPISA_Y - y0 - 0.228, z - S - 0.03), (0.68, 0.014, 0.035), lit(co, 2.2), 0.005)
    return luz


def hacer_biombos(escena):
    """Dos biombos de noche, con filo de latón, una luna y estrellas."""
    for s in (-1, 1):
        b = group("Biombo", escena, (s * 2.32, 1.42, S), (0, 0, deg(-s * 24)))
        box(b, (0, 0, 0.95), (0.74, 0.06, 1.8), NOCHE_2, 0.03)
        box(b, (0, -0.012, 1.84), (0.78, 0.07, 0.05), brass(LATON), 0.014)
        box(b, (0, -0.012, 0.07), (0.78, 0.07, 0.07), brass(LATON), 0.014)
        for x, z, r in ((-0.2, 1.62, 0.03), (0.22, 1.28, 0.024), (-0.08, 1.05, 0.02), (0.08, 1.45, 0.016)):
            ball(b, (x, -0.035, z), r, lit(FOCO, 1.2), n=12)
        if s < 0:
            ring(b, (0.16, -0.04, 1.62), 0.09, 0.022, lit(FOCO, 1.0), a0=deg(100), a1=deg(290), rot=FRONT)


def hacer_tecnico(escena):
    """El técnico: chaleco cian sobre camisa clara. Devuelve raíz, cuerpo, brazos y cabeza."""
    raiz = group("Técnico", escena, (*TECNICO, S))
    c = group("Cuerpo", raiz, Z, Z, 0.95)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, CIAN, 0.08, top=0.18)
    box(c, (0, -0.2, 0.7), (0.05, 0.03, 0.34), PORCELANA, 0.01, (deg(-5), 0, 0))
    brazos = []
    for s in (-1, 1):
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.078, PORCELANA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, PORCELANA, 0.02, top=0.072)
        ball(b, (0, 0, -0.43), 0.07, PIEL)
        brazos.append(b)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink)
    return raiz, c, brazos, n


# Montaje ---------------------------------------------------------------------------------------------


def anima_emblemas(escena, giro):
    """Los cinco emblemas con su caída, sus saltos y su peso. Devuelve las partes móviles del reloj."""
    partes = []
    for i, hacer in enumerate((plantilla, puerta, talonario, puente, reloj)):
        ve = group("Emblema a la vista", escena)
        visible(ve, (CAEN[i][0], FIN))
        e = group("Emblema", ve, Z, (0, 0, giro))
        peso = group("Peso", e)
        partes.append(hacer(peso))
        graba(e, "location", sitio(i))
        t, k = talla(i), aplasta(i)
        graba(e, "scale", lambda f, t=t: (t(f),) * 3)
        graba(peso, "scale", lambda f, k=k: (1 + k(f) / 2, 1 + k(f) / 2, 1 - k(f)))
        # De lado al volar, hacia donde va.
        a, b = SALTAN[i]
        vuelca = [(1, 0.0), (72, 0.0), (a, 0.0), (a + 2, 13.0 if REPISAS[i][0] > SITIOS[i][0] else -13.0), (b, 0.0)]
        if i == 4:
            vuelca[1:1] = [(39, 0.0), (41, -14.0), (44, 0.0)]
        gira_en(peso, 1, pista(*vuelca))
    # La hoja de la puerta y la del talonario se mueven con cada golpe.
    gira_en(partes[1], 2, temblor((10, 14, 18), (30, 34, 7), (79, 83, 18)))
    gira_en(partes[2], 0, temblor((21, 25, 14), (30, 34, 7), (91, 95, 14)))
    return partes[4]


def anima_reloj(p):
    horaria, minutero = p["agujas"]
    gira_en(minutero, 1, pista((1, 60.0), (30, 60.0), (33, 60.0), (40, 60.0), (47, 750.0), (49, 720.0), (72, 720.0),
                               (73, 60.0)))
    gira_en(horaria, 1, pista((1, -58.0), (40, -58.0), (47, 96.0), (49, 90.0), (72, 90.0), (73, -58.0)))
    gira_en(p["campanas"], 1, temblor((30, 34, 5), (44, 49, 7), (66, 70, 7), (100, 104, 6)))
    gira_en(p["martillo"], 1, temblor((30, 34, 16), (44, 49, 26), (66, 70, 26), (100, 104, 20)))
    for luz, (_, entra) in zip(p["luces"], SOBRES):
        visible(luz, (entra, 72))


def anima_sobres(escena, giro):
    """Dos sobres con una llave en relieve, que salen del libro del segundo controlador."""
    for k, (sale, entra) in enumerate(SOBRES):
        ve = group("Sobre a la vista", escena)
        visible(ve, (sale, entra - 1))
        g = group("Sobre", ve, Z, (0, 0, giro))
        box(g, Z, (0.56, 0.045, 0.38), MARFIL, 0.014)
        line(g, [(-0.26, -0.028, 0.17), (0, -0.032, 0.0), (0.26, -0.028, 0.17)], 0.011, LILA_2)
        ring(g, (-0.1, -0.045, -0.06), 0.055, 0.018, brass(LATON), rot=FRONT)
        box(g, (0.05, -0.045, -0.06), (0.22, 0.03, 0.034), brass(LATON), 0.008)
        for x in (0.1, 0.15):
            box(g, (x, -0.045, -0.095), (0.024, 0.03, 0.05), brass(LATON), 0.005)
        graba(g, "location", sobre_en(k))
        talla_ = pista((sale, 0.4), (sale + 2, 1.15), (entra - 1, 0.9), (entra, 0.5))
        graba(g, "scale", lambda f, t=talla_: (t(f),) * 3)
        gira_en(g, 1, pista((sale, -12.0), (entra - 2, 10.0), (entra, 80.0)))


def anima_barrera(escena, giro):
    """La ficha de una cuenta que intenta pasar y la barrera que se lo impide."""
    ve = group("Bloqueo a la vista", escena)
    visible(ve, (63, 72))
    ficha = group("Ficha", ve, (*FICHA, S), (0, 0, giro))
    box(ficha, (0, 0, 0.44), (0.62, 0.05, 0.82), MARFIL, 0.03)
    box(ficha, (0, -0.004, 0.83), (0.62, 0.06, 0.05), LILA_2, 0.018)
    persona_plana(ficha, 0, -0.03, 0.48, 1.0, NOCHE_2)
    for z, w in ((0.3, 0.42), (0.19, 0.3)):
        box(ficha, (0, -0.032, z), (w, 0.02, 0.05), CELESTE, 0.008)
    anda = pista((63, (0.3, 0.9)), (65, (0.3, 0.0)), (67, (-0.1, 0.0)), (69, (0.06, 0.0)), (70, (0.05, 0.0)))
    graba(ficha, "location", lambda f: (FICHA[0], FICHA[1] + anda(f)[0], S + anda(f)[1]))
    gira_en(ficha, 0, pista((65, 0.0), (66, 7.0), (67, 4.0), (68, -9.0), (70, 0.0)))
    poste = group("Barrera", ve, (*POSTE, S))
    box(poste, (0, 0, 0.36), (0.22, 0.26, 0.72), NOCHE, 0.04)
    box(poste, (0, 0, 0.03), (0.32, 0.36, 0.06), brass(LATON), 0.016)
    box(poste, (0, 0, 0.74), (0.25, 0.29, 0.05), brass(LATON), 0.016)
    sube = pista((63, 0.9), (65, 0.0), (66, 0.03), (67, 0.0))
    graba(poste, "location", lambda f: (*POSTE, S + sube(f)))
    brazo = group("Brazo", poste, (0, -0.17, 0.58))
    box(brazo, (BRAZO / 2, 0, 0), (BRAZO + 0.1, 0.07, 0.12), PORCELANA, 0.025)
    for i in range(3):
        box(brazo, (0.3 + i * 0.32, -0.002, 0), (0.14, 0.08, 0.126), brass(LATON), 0.02)
    cyl(brazo, (0, -0.045, 0), 0.08, 0.05, brass(rims), 0.012, FRONT, n=28)
    gira_en(brazo, 1, pista((64, -88.0), (65, -94.0), (67, 0.0), (68, -10.0), (69, 1.5), (70, 0.0)))
    ball(poste, (0, 0, 0.82), 0.085, NOCHE_3, n=24)
    piloto = group("Piloto coral", poste, (0, 0, 0.82))
    ball(piloto, Z, 0.1, lit(coral, 2.6), n=24)
    ring(piloto, Z, 0.16, 0.016, lit(coral, 1.8), rot=FRONT)
    visible(piloto, (67, 72))


def anima_controladores(escena):
    (dc1, libro1), (dc2, libro2) = (hacer_controlador(escena, i) for i in (0, 1))
    visible(hacer_repisas(dc1), (SALTAN[4][1], FIN))
    # El primero acusa cada emblema que recibe; el segundo asiente cuando manda los sobres y al final.
    gira_en(dc1, 1, temblor((79, 83, -1.6), (91, 95, 1.6)))
    baja = pista((100, 0.0), (101, -0.035), (102, 0.012), (103, 0.0))
    graba(dc1, "location", lambda f: (*DC[0], S + baja(f)))
    gira_en(libro1, 0, temblor((30, 34, 4), (79, 83, 5), (91, 95, 5)))
    gira_en(libro2, 0, temblor((51, 56, 9), (54, 60, 9)))
    gira_en(dc2, 1, temblor((51, 55, 1.4)))


def anima_tecnico(escena):
    raiz, cuerpo, brazos, cabeza = hacer_tecnico(escena)
    salta = pista((30, 0.0), (32, 0.07), (34, 0.0), (43, 0.0), (45, 0.11), (47, 0.0), (100, 0.0),
                  (102, 0.09), (103, 0.0))
    graba(raiz, "location", lambda f: (*TECNICO, S + salta(f)))
    mira = pista((1, 128), (6, 134), (11, 118), (13, 118), (15, 118), (21, 96), (25, 92), (27, 92), (32, 80), (39, 80),
                 (44, 92), (52, 92), (56, 88), (63, 88), (67, 78), (72, 78), (73, 122), (77, 138), (84, 138), (89, 128),
                 (96, 128), (101, 136))
    gira_en(cuerpo, 2, mira)
    sube = pista((1, (8, 0, -24)), (8, (-4, 0, -24)), (12, (4, 0, -24)), (15, (4, 0, -24)), (22, (0, 0, -20)),
                 (26, (0, 0, -20)), (29, (-16, 0, -20)), (32, (4, 0, -20)), (37, (4, 0, -20)), (41, (-22, 0, -20)),
                 (45, (-12, 0, -30)), (51, (-12, 0, -30)), (54, (-20, 0, -30)), (59, (0, 0, -30)), (63, (0, 0, -30)),
                 (66, (-8, 0, -20)), (69, (4, 0, -20)), (72, (4, 0, -20)), (73, (0, 0, -24)), (78, (-20, 0, -20)),
                 (83, (-16, 0, -20)), (85, (-16, 0, -20)), (89, (-6, 0, -20)), (92, (-18, 0, -20)), (97, (-18, 0, -20)),
                 (101, (-26, 0, -20)), (103, (-22, 0, -20)))
    graba(cabeza, "rotation_euler", lambda f: tuple(deg(v) for v in sube(f)))
    # Brazos: abre los dos cuando aterriza el reloj, señala la barrera y levanta el puño al final.
    alza = {0: pista((1, 0.0), (43, 0.0), (45, 112.0), (48, 0.0), (99, 0.0), (102, 158.0), (103, 150.0)),
            1: pista((1, 0.0), (43, 0.0), (45, 112.0), (48, 0.0), (64, 0.0), (68, 74.0), (69, 70.0), (72, 70.0),
                     (73, 0.0))}
    for k, b in enumerate(brazos):
        lado = 1 if k == 0 else -1
        graba(b, "rotation_euler", lambda f, k=k, lado=lado: (deg(-12), deg(lado * (8 + alza[k](f))), 0))


def build(parent, cfg):
    base(parent, 3.1, col="#2a2057", accent=LATON)
    escena = group("Escena", parent)
    giro = deg(cfg.get("angle", CAMERA[2]))  # los emblemas, los sobres y la ficha miran a la cámara
    for i in range(5):
        hacer_pedestal(escena, i)
    anima_reloj(anima_emblemas(escena, giro))
    anima_controladores(escena)
    anima_sobres(escena, giro)
    anima_barrera(escena, giro)
    hacer_biombos(escena)
    anima_tecnico(escena)
    return dict(ACCIONES)
