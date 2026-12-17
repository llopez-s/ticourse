"""Piezas de red en estilo «porcelana» (aprobado por Lidia el 2026-12-17).

Cuerpo claro, una silueta propia por tipo y un solo acento. El celeste marca infraestructura y el cian,
sistema. Coral, ámbar y esmeralda se reservan para estados: avería, aviso y correcto.
Cada pieza devuelve una `Pieza`: su grupo, sus puntos clave (de `maquetas.anclaje`) y las partes
que una maqueta puede animar.
"""

from math import cos, sin, pi, radians as deg
from typing import NamedTuple
from props import Z, amber, ball, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims, shade, text3, zoom
import maquetas.anclaje as anclaje

FRONT = (pi / 2, 0, 0)
CELESTE = "#62a6e6"
PORCELANA = ice
NIEBLA = "#c9e6ef"
CARA = "#11294a"
PANTALLA = "#133e62"
HIDE = 0.0001


class Pieza(NamedTuple):
    grupo: object
    puntos: dict
    partes: dict


def alterna(ob, *points):
    """Encender o apagar entre fotogramas enteros seguidos, sin encogimiento visible."""
    keys, last = [], None
    for f, on in points:
        if last is not None and f - 1 > keys[-1][0]:
            keys.append((f - 1, last))
        keys.append((f, 1 if on else HIDE))
        last = keys[-1][1]
    return zoom(ob, *keys)


def _grupo(nombre, parent, pos, turn, scale):
    return group(nombre, parent, pos, (0, 0, deg(turn)), scale)


def flecha(parent, pos, largo, ang, color, ancho=0.07, alto=0.045):
    """Flecha plana sobre una tapa: asta y punta triangular."""
    g = group("Flecha", parent, pos, (0, 0, deg(ang)))
    box(g, (largo * 0.32, 0, 0), (largo * 0.64, ancho, alto), color, 0.012)
    cyl(g, (largo * 0.72, 0, 0), ancho * 1.7, alto, color, 0.01, n=3)
    return g


def puertos(parent, x0, x1, y, z, n, alto=0.09, filas=1, gap=0.12):
    paso = (x1 - x0) / max(n - 1, 1)
    for f in range(filas):
        for i in range(n):
            box(parent, (x0 + i * paso, y, z - f * gap), (paso * 0.62, 0.03, alto), ink, 0.01)


def _luces(parent, sitios, dims, averia):
    """Una luz esmeralda por sitio y, si se pide, su gemela coral, apagada desde el fotograma 1."""
    ok = [box(parent, p, dims, lit(mint, 1.6), 0.01) for p in sitios]
    bad = []
    if averia:
        for x, y, z in sitios:
            b = box(parent, (x, y - 0.006, z), dims, lit(coral, 2.0), 0.01)
            alterna(b, (1, False))
            bad.append(b)
    return ok, bad


def acceso(parent, pos=Z, turn=0, scale=1, cuerpo=PORCELANA, tapa=co, nombre=None, averia=False):
    """Conmutador de acceso: losa ancha y baja, fila de puertos y dos flechas opuestas en la tapa."""
    g = _grupo("Acceso", parent, pos, turn, scale)
    box(g, (0, 0, 0.17), (1.5, 0.72, 0.3), cuerpo, 0.06)
    box(g, (0, -0.37, 0.16), (1.38, 0.03, 0.2), CARA, 0.02)
    puertos(g, -0.56, 0.34, -0.39, 0.2, 8, 0.07, 2, 0.1)
    ok, bad = _luces(g, [(0.55, -0.395, 0.16)], (0.2, 0.02, 0.12), averia)
    box(g, (0, 0, 0.33), (1.42, 0.64, 0.035), lit(tapa, 0.5) if tapa == co else tapa, 0.015)
    flecha(g, (-0.05, 0.1, 0.37), 0.7, 0, CARA)
    flecha(g, (0.05, -0.1, 0.37), 0.7, 180, CARA)
    if nombre:
        text3(g, (0, -0.39, 0.42), nombre, 0.16, ice, FRONT, 0.01)
    return Pieza(g, anclaje.acceso(pos, turn, scale), dict(ok=ok, averia=bad))


def distribucion(parent, pos=Z, turn=0, scale=1, cuerpo=PORCELANA, tapa=CELESTE, nombre=None, nucleo=False, averia=False):
    """Distribución o núcleo: bloque alto por pisos con cuatro flechas en aspa sobre la tapa."""
    g = _grupo("Núcleo" if nucleo else "Distribución", parent, pos, turn, scale)
    h = anclaje.alto_distribucion(nucleo)
    box(g, (0, 0, h / 2), (1.1, 0.9, h), cuerpo, 0.08)
    sitios = []
    for k in range(3 if nucleo else 2):
        z = 0.2 + k * 0.28
        box(g, (0, -0.455, z), (0.96, 0.03, 0.2), CARA, 0.02)
        puertos(g, -0.36, 0.22, -0.475, z + 0.03, 6, 0.08)
        sitios.append((0.36, -0.475, z))
    ok, bad = _luces(g, sitios, (0.12, 0.02, 0.1), averia)
    box(g, (0, 0, h + 0.03), (1.12, 0.92, 0.08), tapa, 0.035)
    for a in (45, 135, 225, 315):
        flecha(g, (0, 0, h + 0.1), 0.5, a, ice if tapa != PORCELANA else CARA, 0.075, 0.05)
    if nucleo:
        ring(g, (0, 0, h + 0.1), 0.2, 0.03, ice)
    if nombre:
        text3(g, (0, -0.47, h - 0.08), nombre, 0.17, CARA if cuerpo in (PORCELANA, NIEBLA) else ice, FRONT, 0.012)
    return Pieza(g, anclaje.distribucion(pos, turn, scale, nucleo), dict(ok=ok, averia=bad))


def encaminador(parent, pos=Z, turn=0, scale=1, cuerpo=PORCELANA, banda=CELESTE):
    """Router: disco redondo con banda y cuatro flechas, dos que entran y dos que salen."""
    g = _grupo("Encaminador", parent, pos, turn, scale)
    cyl(g, (0, 0, 0.08), 0.6, 0.16, CARA, 0.05, n=64)
    cyl(g, (0, 0, 0.34), 0.66, 0.36, cuerpo, 0.07, n=64)
    cyl(g, (0, 0, 0.3), 0.675, 0.1, banda, 0.03, n=64)
    for a, sale in ((45, True), (135, False), (225, True), (315, False)):
        r = deg(a)
        if sale:
            flecha(g, (0.08 * cos(r), 0.08 * sin(r), 0.54), 0.44, a, CARA, 0.075, 0.05)
        else:
            flecha(g, (0.52 * cos(r), 0.52 * sin(r), 0.54), 0.44, a + 180, CARA, 0.075, 0.05)
    for i in range(3):
        cyl(g, (-0.2 + i * 0.2, -0.68, 0.3), 0.04, 0.03, lit((mint, co, co)[i], 1.4), 0.008, FRONT, n=16)
    return Pieza(g, anclaje.encaminador(pos, turn, scale), {})


def bastidor(parent, pos=Z, turn=0, scale=1, unidades=4, luz=co):
    """Bastidor del CPD: armario alto de marco blanco, puerta oscura y servidores con luces."""
    g = _grupo("Bastidor CPD", parent, pos, turn, scale)
    h = anclaje.alto_bastidor(unidades)
    for x in (-0.42, 0.42):
        for y in (-0.36, 0.36):
            box(g, (x, y, 0.05), (0.1, 0.1, 0.1), CARA, 0.02)
    box(g, (0, 0.03, h / 2 + 0.08), (0.96, 0.84, h), PORCELANA, 0.06)
    box(g, (0, -0.4, h / 2 + 0.08), (0.8, 0.04, h - 0.16), CARA, 0.03)
    for i in range(unidades):
        z = 0.32 + i * 0.3
        box(g, (0, -0.43, z), (0.72, 0.03, 0.22), shade, 0.02)
        for k in range(3):
            box(g, (-0.24 + k * 0.1, -0.45, z), (0.05, 0.02, 0.12), ink, 0.006)
        cyl(g, (0.16, -0.45, z), 0.035, 0.03, lit(luz, 1.6), 0.006, FRONT, n=16)
        cyl(g, (0.27, -0.45, z), 0.035, 0.03, lit(mint, 1.4), 0.006, FRONT, n=16)
    box(g, (0.37, -0.44, h / 2 + 0.08), (0.04, 0.04, 0.34), brass(gold), 0.015)
    box(g, (0, 0.03, h + 0.13), (1.0, 0.88, 0.08), CELESTE, 0.03)
    for k in range(5):
        box(g, (-0.3 + k * 0.15, 0.03, h + 0.18), (0.06, 0.6, 0.03), CARA, 0.01)
    return Pieza(g, anclaje.bastidor(pos, turn, scale, unidades), {})


def persona(parent, pos=Z, turn=0, scale=1, chaqueta=co, pelo="#332435", piel="#be7556"):
    """Persona de pie, de cabeza grande para leerse de lejos."""
    g = _grupo("Persona", parent, pos, turn, scale)
    for s in (-1, 1):
        cyl(g, (s * 0.1, 0, 0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
        box(g, (s * 0.1, -0.04, 0.04), (0.15, 0.24, 0.08), ink, 0.035)
    cyl(g, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
    for s in (-1, 1):
        cyl(g, (s * 0.24, -0.04, 0.68), 0.065, 0.38, chaqueta, 0.03, (deg(-14), deg(-8 * s), 0))
        ball(g, (s * 0.25, -0.1, 0.48), 0.07, piel)
    cyl(g, (0, 0, 0.94), 0.08, 0.1, piel)
    ball(g, (0, 0, 1.13), (0.2, 0.19, 0.21), piel)
    ball(g, (0, 0.06, 1.19), (0.21, 0.17, 0.2), pelo)
    for s in (-1, 1):
        ball(g, (s * 0.075, -0.18, 1.13), (0.02, 0.012, 0.028), ink)
    return Pieza(g, anclaje.persona(pos, turn, scale), {})


def puesto(parent, pos=Z, turn=0, scale=1, chaqueta=co):
    """Puesto: mesa clara, pantalla con luz y una persona al lado."""
    g = _grupo("Puesto", parent, pos, turn, scale)
    box(g, (0, 0.15, 0.64), (1.1, 0.6, 0.06), NIEBLA, 0.02)
    for x in (-0.48, 0.48):
        box(g, (x, 0.15, 0.31), (0.05, 0.5, 0.62), rims, 0.015)
    box(g, (0, 0.3, 0.72), (0.24, 0.16, 0.04), PORCELANA, 0.015)
    box(g, (0, 0.33, 0.86), (0.06, 0.04, 0.26), PORCELANA, 0.015)
    box(g, (0, 0.3, 1.12), (0.82, 0.06, 0.52), PORCELANA, 0.04)
    box(g, (0, 0.266, 1.13), (0.72, 0.02, 0.42), PANTALLA, 0.012)
    box(g, (-0.12, 0.255, 1.22), (0.4, 0.01, 0.06), lit(co, 1.2), 0.006)
    box(g, (-0.05, 0.255, 1.1), (0.54, 0.01, 0.05), NIEBLA, 0.006)
    box(g, (-0.16, 0.255, 1.0), (0.32, 0.01, 0.05), NIEBLA, 0.006)
    box(g, (0, -0.02, 0.68), (0.5, 0.18, 0.03), CARA, 0.01)
    sitio, giro, escala = anclaje.PUESTO_PERSONA
    persona(g, sitio, giro, escala, chaqueta)
    return Pieza(g, anclaje.puesto(pos, turn, scale), {})


def edificio(parent, pos=Z, turn=0, scale=1, plantas=3, tejado=CELESTE, bandera=co, rotulo=None):
    """Sede: bloque blanco con ventanas, cornisa de color, marquesina y bandera."""
    g = _grupo("Sede", parent, pos, turn, scale)
    alto = anclaje.alto_edificio(plantas)
    box(g, (0, 0, 0.06), (1.7, 1.2, 0.12), CARA, 0.03)
    box(g, (0, 0, alto / 2 + 0.1), (1.5, 1.0, alto), PORCELANA, 0.05)
    for p in range(plantas):
        z = 0.42 + p * 0.55
        box(g, (0, -0.505, z + 0.24), (1.5, 0.02, 0.04), NIEBLA, 0.01)
        for i in range(4):
            encendida = (p + i) % 3 == 0
            box(g, (-0.54 + i * 0.36, -0.51, z), (0.22, 0.03, 0.28), lit(amber, 0.9) if encendida else PANTALLA, 0.015)
    box(g, (0, 0, alto + 0.13), (1.6, 1.1, 0.1), tejado, 0.04)
    box(g, (0, 0, alto + 0.2), (1.4, 0.9, 0.06), PORCELANA, 0.02)
    box(g, (0, -0.62, 0.42), (0.7, 0.3, 0.05), tejado, 0.02)
    box(g, (0, -0.51, 0.22), (0.34, 0.03, 0.38), CARA, 0.015)
    cyl(g, (0.55, 0.3, alto + 0.62), 0.03, 0.84, rims, 0.01)
    box(g, (0.78, 0.3, alto + 0.86), (0.46, 0.04, 0.3), bandera, 0.015)
    if rotulo:
        text3(g, (0, -0.56, alto - 0.05), rotulo, 0.16, CARA, FRONT, 0.012)
    return Pieza(g, anclaje.edificio(pos, turn, scale, plantas), {})


def oficina(parent, pos=Z, turn=0, scale=1, tejado=CELESTE):
    """Oficina pequeña: casa blanca con tejado celeste a dos aguas."""
    g = _grupo("Oficina", parent, pos, turn, scale)
    box(g, (0, 0, 0.42), (1.0, 0.8, 0.72), PORCELANA, 0.04)
    for lado in (-1, 1):
        box(g, (0, lado * 0.27, 0.93), (1.16, 0.62, 0.07), tejado, 0.025, (-lado * deg(32), 0, 0))
    box(g, (0, 0, 1.1), (1.18, 0.09, 0.07), PORCELANA, 0.03)
    hastial = group("Hastial", g, (0, 0, 0.78), Z, (1, 1, 0.75))
    box(hastial, Z, (0.98, 0.566, 0.566), PORCELANA, 0.02, (deg(45), 0, 0))
    box(g, (-0.22, -0.41, 0.3), (0.22, 0.03, 0.4), CARA, 0.012)
    box(g, (0.2, -0.41, 0.48), (0.26, 0.03, 0.22), lit(amber, 0.9), 0.012)
    return Pieza(g, anclaje.oficina(pos, turn, scale), {})


def candado(parent, pos=Z, turn=0, scale=1, cuerpo=gold, metal=rims):
    """Identidad: candado dorado con arco plateado y bocallave. El arco es una parte animable."""
    g = _grupo("Candado", parent, pos, turn, scale)
    box(g, (0, 0, 0.42), (0.86, 0.36, 0.72), brass(cuerpo), 0.1)
    arco = group("Arco", g, (0, 0, 0.78))
    ring(arco, Z, 0.28, 0.075, brass(metal), a0=0, a1=pi, rot=FRONT)
    for x in (-0.28, 0.28):
        cyl(arco, (x, 0, -0.02), 0.075, 0.2, brass(metal), 0.02)
    cyl(g, (0, -0.18, 0.48), 0.09, 0.04, CARA, 0.01, FRONT, n=24)
    box(g, (0, -0.19, 0.34), (0.07, 0.03, 0.2), CARA, 0.01)
    return Pieza(g, anclaje.candado(pos, turn, scale), dict(arco=arco))


def _escudo(parent, pos, color, scale=1):
    s = group("Escudo", parent, pos, Z, scale)
    box(s, (0, 0, 0.12), (0.5, 0.1, 0.3), color, 0.04)
    box(s, (0, 0, -0.03), (0.354, 0.1, 0.354), color, 0.03, (0, deg(45), 0))
    return s


def cortafuegos(parent, pos=Z, turn=0, scale=1, escudo=co, averia=False):
    """Cortafuegos: muro de ladrillos claros con un escudo delante. Con `averia`, un escudo coral apagado."""
    g = _grupo("Cortafuegos", parent, pos, turn, scale)
    box(g, (0, 0, 0.5), (1.5, 0.32, 0.96), CARA, 0.03)
    for fila in range(5):
        desfase = 0.15 if fila % 2 else 0
        for i in range(5):
            x = -0.6 + i * 0.3 + desfase
            if x > 0.66:
                continue
            box(g, (x, -0.02, 0.12 + fila * 0.19), (0.27, 0.32, 0.16), PORCELANA if (i + fila) % 4 else NIEBLA, 0.025)
    box(g, (0, 0, 1.0), (1.56, 0.36, 0.06), lit(escudo, 0.7), 0.02)
    ok = _escudo(g, (0, -0.24, 0.55), escudo)
    _escudo(ok, (0, -0.06, 0.04), ice, 0.55)
    bad = None
    if averia:
        bad = _escudo(g, (0, -0.25, 0.55), lit(coral, 1.6))
        _escudo(bad, (0, -0.06, 0.04), ice, 0.55)
        alterna(bad, (1, False))
    return Pieza(g, anclaje.cortafuegos(pos, turn, scale), dict(ok=ok, averia=bad))


def nube(parent, pos=Z, turn=0, scale=1, cuerpo=PORCELANA, panza=NIEBLA):
    """Internet u operador: nube de bolas blancas sobre una panza plana."""
    g = _grupo("Nube", parent, pos, turn, scale)
    cyl(g, (0, 0, 0.14), 0.62, 0.16, panza, 0.07, n=64, top=0.7)
    for x, y, z, r in ((-0.42, 0, 0.32, 0.3), (0.42, 0.02, 0.3, 0.28), (-0.12, 0.02, 0.5, 0.38), (0.2, -0.02, 0.45, 0.32), (0, 0.18, 0.36, 0.34)):
        ball(g, (x, y, z), r, cuerpo, n=32)
    return Pieza(g, anclaje.nube(pos, turn, scale), {})


class Cable(NamedTuple):
    puntos: list
    oscuro: object
    luz: object


def cable(parent, a, b, color=co, alto=0.3, grueso=0.03):
    """Cable con alma oscura y hilo de luz, arqueado entre dos puntos."""
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, max(a[2], b[2]) + alto)
    pts = [a, ((a[0] + mid[0]) / 2, (a[1] + mid[1]) / 2, mid[2]), ((mid[0] + b[0]) / 2, (mid[1] + b[1]) / 2, mid[2]), b]
    oscuro = line(parent, pts, grueso, ink, soft=True)
    luz = line(parent, [(x, y, z + grueso) for x, y, z in pts], grueso * 0.5, lit(color, 1.2), soft=True)
    return Cable(pts, oscuro, luz)


def pulso(parent, tramos, color=amber):
    """Una bola de luz que recorre `tramos` [(fotograma, punto), …] y solo se ve mientras viaja."""
    p = group("Pulso", parent, tramos[0][1])
    ball(p, Z, 0.11, lit(color, 2.4))
    ring(p, Z, 0.15, 0.016, ice)
    move(p, *tramos)
    alterna(p, (1, False), (tramos[0][0], True), (tramos[-1][0] + 1, False))
    return p
