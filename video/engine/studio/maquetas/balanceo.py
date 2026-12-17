"""El balanceo en capa 4 en porcelana: un vecino a la izquierda, la pareja de balanceadores con su IP virtual
en el centro y los servidores A, B, C y D en fila a la derecha. C es la reserva y espera en ámbar.

Las conexiones salen del vecino, cruzan la IP virtual y se reparten por peso (A, A, B). B cae y sigue caído
mientras la reserva solo entra cuando ya no queda nadie. Después, todos sanos: las barras de llenado («llenar
primero»), la respuesta que vuelve por el balanceador y la que vuelve directa, por el cable en arco.
`cfg["units"]` elige de 2 a 4 servidores (3 por omisión); sin C, la acción de reserva solo deja caer a A.
"""

from math import radians as deg
from props import Z, amber, ball, base, box, co, coral, cyl, group, ice, ink, line, lit, mint, move, ring, rims, shade, zoom
import maquetas.anclaje as anclaje
import maquetas.puntos as puntos
from maquetas.puntos import (
    BARRA_ALTO,
    BARRA_X,
    BARRA_Y,
    PAREJA,
    SERVIDOR_ESCALA,
    SERVIDOR_UNIDADES,
    VECINO,
    VECINO_PERSONA,
    VIP_ALTO,
    VIP_PIE,
    VIP_RADIO,
)
from maquetas import TEAL
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA, alterna, cable, flecha, persona, puertos

CAMERA = (7.3, 0.1, 10, 30)
ACCIONES = dict(connect=[1, 32], fault=[33, 54], backup=[55, 92], fill=[93, 130], vuelta=[131, 170], directo=[171, 210])

ANCHORS_FN = "balanceo_anclas"
# Las barras de llenado solo están durante «fill»: su ancla se ve entera desde la primera pose de la acción.
LATE_ANCHORS = {"fill": 93}

# Luz de estado de cada servidor: cian oscuro en reposo, cian vivo con tráfico, ámbar tenue en reserva y coral caído.
ESTADOS = dict(reposo=(TEAL, 0.7), activo=(co, 1.1), reserva=(amber, 0.6), averia=(coral, 1.5))


def anclas(cfg):
    """Puntos clave en reposo, en coordenadas del mundo (la maqueta está en el origen con `scale`)."""
    return puntos.balanceo_anclas(cfg.get("scale", 1), cfg)


def vecino(parent):
    """El vecino: mesa clara con pantalla encendida y la persona a la izquierda, mirando a la pantalla."""
    pos, turn, scale = VECINO
    g = group("Vecino", parent, pos, (0, 0, deg(turn)), scale)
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
    sitio, giro, escala = VECINO_PERSONA
    persona(g, sitio, giro, escala)
    return g


def pareja(parent):
    """Dos balanceadores apilados: losas claras con su cara de puertos y luz cian, y en la tapa una flecha
    que entra y tres que se reparten."""
    pos, turn, scale = PAREJA
    g = group("Pareja de balanceadores", parent, pos, (0, 0, deg(turn)), scale)
    for z in (0.2, 0.56):
        box(g, (0, 0, z), (1.0, 0.72, 0.3), PORCELANA, 0.06)
        box(g, (0, -0.365, z), (0.9, 0.03, 0.2), CARA, 0.02)
        puertos(g, -0.38, 0.1, -0.385, z + 0.03, 6, 0.07)
        box(g, (0.3, -0.385, z), (0.16, 0.02, 0.09), lit(co, 1.6), 0.01)
    for x in (-0.4, 0.4):
        for y in (-0.25, 0.25):
            cyl(g, (x, y, 0.38), 0.04, 0.08, CARA, 0.01, n=16)
    box(g, (0, 0, 0.735), (1.04, 0.76, 0.05), CELESTE, 0.02)
    flecha(g, (-0.46, 0, 0.775), 0.34, 0, CARA, 0.07, 0.04)
    for a in (32, 0, -32):
        flecha(g, (0.02, 0, 0.775), 0.4, a, CARA, 0.06, 0.04)
    return g


def ip_virtual(parent):
    """La IP virtual: un disco cian brillante de cara al vecino, sobre un poste, con un destello para cada cruce."""
    g = group("IP virtual", parent, VIP_PIE)
    cyl(g, (0, 0, 0.03), 0.16, 0.06, CARA, 0.02, n=32)
    cyl(g, (0, 0, VIP_ALTO / 2), 0.035, VIP_ALTO, rims, 0.01, n=16)
    disco = group("Disco", g, (0, 0, VIP_ALTO))
    cyl(disco, (0, 0.02, 0), VIP_RADIO + 0.045, 0.04, CARA, 0.015, FRONT, n=64)
    cyl(disco, (0, -0.02, 0), VIP_RADIO, 0.05, lit(co, 0.75), 0.02, FRONT, n=64)
    ring(disco, (0, -0.05, 0), VIP_RADIO * 0.55, 0.018, ice, rot=FRONT)
    ball(disco, (0, -0.05, 0), 0.05, ice)
    return ring(g, (0, -0.07, VIP_ALTO), VIP_RADIO + 0.13, 0.028, lit(co, 1.8), rot=FRONT)


def servidor(parent, pos, letra):
    """Servidor: armario de porcelana con dos bandejas y una luz de estado delante y en la tapa."""
    g = group("Servidor " + letra, parent, pos, Z, SERVIDOR_ESCALA)
    h = anclaje.alto_bastidor(SERVIDOR_UNIDADES)
    for x in (-0.42, 0.42):
        for y in (-0.36, 0.36):
            box(g, (x, y, 0.05), (0.1, 0.1, 0.1), CARA, 0.02)
    box(g, (0, 0.03, h / 2 + 0.08), (0.96, 0.84, h), PORCELANA, 0.06)
    box(g, (0, -0.4, h / 2 + 0.08), (0.8, 0.04, h - 0.16), CARA, 0.03)
    for i in range(SERVIDOR_UNIDADES):
        z = 0.32 + i * 0.3
        box(g, (0, -0.43, z), (0.72, 0.03, 0.22), shade, 0.02)
        for k in range(5):
            box(g, (-0.26 + k * 0.1, -0.45, z), (0.05, 0.02, 0.12), ink, 0.006)
    box(g, (0, 0.03, h + 0.13), (1.0, 0.88, 0.08), CELESTE, 0.03)
    luz = (0, -0.46, h - 0.1)
    box(g, (0, -0.43, h - 0.1), (0.72, 0.03, 0.2), ink, 0.012)
    estados = {}
    for nombre, (color, fuerza) in ESTADOS.items():
        e = group("Estado · " + nombre, g, luz)
        box(e, Z, (0.66, 0.03, 0.15), lit(color, fuerza), 0.01)
        box(e, (0, 0.12, 0.29), (0.76, 0.1, 0.03), lit(color, fuerza), 0.01)
        estados[nombre] = e
    return estados


def indicador(parent, pos):
    """Indicador vertical de llenado, a la derecha del servidor: tubo oscuro con marca de la mitad y relleno cian."""
    x, y, z = pos
    g = group("Indicador", parent, (x + BARRA_X, y + BARRA_Y, z))
    box(g, (0, 0, 0.02), (0.16, 0.16, 0.04), CARA, 0.015)
    box(g, (0, 0, 0.04 + BARRA_ALTO / 2), (0.12, 0.1, BARRA_ALTO), CARA, 0.02)
    box(g, (0, 0, 0.05 + BARRA_ALTO), (0.15, 0.13, 0.02), ice, 0.006)
    box(g, (0, -0.052, 0.04 + BARRA_ALTO / 2), (0.16, 0.012, 0.018), ice, 0.004)
    relleno = group("Llenado", g, (0, -0.056, 0.06))
    box(relleno, (0, 0, (BARRA_ALTO - 0.04) / 2), (0.09, 0.014, BARRA_ALTO - 0.04), lit(co, 0.9), 0.004)
    return g, relleno


def aviso(parent, sitio, *claves):
    """Aviso de avería sobre un servidor, como el de la sede: una bola coral con su anillo."""
    g = group("Avería", parent, sitio)
    ball(g, Z, 0.12, lit(coral, 1.3))
    ring(g, Z, 0.2, 0.016, coral)
    return zoom(g, *claves)


def pulso(parent, tramos, color=co):
    """Como `piezas.pulso`, con menos brillo, para que la petición (cian) y la respuesta (verde) se distingan."""
    p = group("Pulso", parent, tramos[0][1])
    ball(p, Z, 0.11, lit(color, 1.2))
    ring(p, Z, 0.15, 0.016, ice)
    move(p, *tramos)
    alterna(p, (1, False), (tramos[0][0], True), (tramos[-1][0] + 1, False))
    return p


def estado(luces, *puntos_):
    """Una luz de estado visible cada vez: [(fotograma, nombre)], y «apagado» para ninguna."""
    for nombre, luz in luces.items():
        alterna(luz, *[(f, e == nombre) for f, e in puntos_])


def ida(f0, entrada, salida):
    """Una petición: del vecino a la IP virtual en 6 fotogramas y de ahí al servidor en otros 6."""
    e, s = entrada.puntos, salida.puntos
    return [(f0, e[0]), (f0 + 2, e[1]), (f0 + 4, e[2]), (f0 + 6, e[3]), (f0 + 8, s[1]), (f0 + 10, s[2]), (f0 + 12, s[3])]


def vuelta(f0, entrada, salida):
    """La respuesta que vuelve por el balanceador: el mismo camino, al revés."""
    return [(f0 + 12 - f, p) for f, p in reversed(ida(0, entrada, salida))]


def build(parent, cfg):
    base(parent, 3.2)
    vecino(parent)
    pareja(parent)
    destello = ip_virtual(parent)
    vip = puntos.balanceo_vip()["dorso"]
    entrada = cable(parent, puntos.balanceo_vecino()["mesa"], vip, co, 0.2)

    servidores = puntos.balanceo_servidores(cfg)
    luces, salidas, barras, sitios = {}, {}, {}, {}
    for i, (letra, pos) in enumerate(servidores):
        sitio = puntos.balanceo_servidor(pos)
        luces[letra] = servidor(parent, pos, letra)
        # Cada cable sube un poco más que el anterior, para que se abran en abanico sobre la pareja.
        salidas[letra] = cable(parent, vip, sitio["arriba"], co, 0.2 + 0.13 * i)
        barras[letra] = indicador(parent, pos)
        sitios[letra] = sitio
    tiene_c = "C" in luces

    # Vuelta directa: alma oscura siempre a la vista y su hilo de luz solo en «directo».
    arco = puntos.balanceo_arco(cfg)
    line(parent, arco, 0.03, ink, soft=True)
    luz_arco = line(parent, [(x, y, z + 0.03) for x, y, z in arco], 0.015, lit(co, 1.8), soft=True)
    alterna(luz_arco, (1, False), (185, True))

    cruces = []  # fotogramas en que un pulso cruza la IP virtual

    # connect: tres conexiones nuevas se reparten por peso, A, A y B. A y B se encienden al recibirlas.
    for f0, letra in ((3, "A"), (9, "A"), (15, "B")):
        pulso(parent, ida(f0, entrada, salidas[letra]), co)
        cruces.append(f0 + 6)

    # fault: B cae (luz coral y aviso) y su cable se apaga. Sigue caído durante «backup».
    aviso(parent, sitios["B"]["arriba"][:2] + (sitios["B"]["arriba"][2] + 0.22,), (1, HIDE), (36, HIDE), (39, 1.25), (42, 1), (92, 1), (93, HIDE))

    # backup: con B caído, una conexión va a A; luego A cae y solo entonces la reserva C pasa a cian y la recibe.
    pulso(parent, ida(57, entrada, salidas["A"]), co)
    cruces.append(63)
    aviso(parent, sitios["A"]["arriba"][:2] + (sitios["A"]["arriba"][2] + 0.22,), (1, HIDE), (72, HIDE), (75, 1.25), (78, 1), (92, 1), (93, HIDE))
    if tiene_c:
        pulso(parent, ida(78, entrada, salidas["C"]), co)
        cruces.append(84)

    # fill: todos sanos y las barras vacías. A recibe tres conexiones (llegan en 107, 110 y 113) hasta llenarse;
    # solo entonces sale una hacia B (llega en 125), que sube a la mitad.
    for f0 in (95, 98, 101):
        pulso(parent, ida(f0, entrada, salidas["A"]), co)
        cruces.append(f0 + 6)
    pulso(parent, ida(113, entrada, salidas["B"]), co)
    cruces.append(119)
    for letra, (tubo, relleno) in barras.items():
        alterna(tubo, (1, False), (93, True), (131, False))
        if letra == "A":
            zoom(relleno, (1, HIDE), (106, HIDE), (107, (1, 1, 0.34)), (110, (1, 1, 0.67)), (113, (1, 1, 1)), (130, (1, 1, 1)), (131, HIDE))
        elif letra == "B":
            zoom(relleno, (1, HIDE), (124, HIDE), (125, (1, 1, 0.12)), (128, (1, 1, 0.5)), (130, (1, 1, 0.5)), (131, HIDE))
        else:
            zoom(relleno, (1, HIDE))

    # vuelta: petición a A (llega en 144) y la respuesta, que vuelve por el balanceador: sale de A en 145, cruza la
    # IP virtual en 151 (destella) y llega al vecino en 157.
    pulso(parent, ida(132, entrada, salidas["A"]), co)
    pulso(parent, vuelta(145, entrada, salidas["A"]), mint)
    cruces += [138, 151]

    # directo: petición a A (llega en 184); el arco se enciende en 185 y la respuesta lo recorre de 186 a 198,
    # sin pasar por el balanceador.
    pulso(parent, ida(172, entrada, salidas["A"]), co)
    cruces.append(178)
    pulso(parent, list(zip((186, 188, 190, 192, 195, 198), arco)), mint)

    # Luces de estado de cada servidor a lo largo de las seis acciones.
    estado(luces["A"], (1, "reposo"), (15, "activo"), (33, "reposo"), (69, "activo"), (72, "averia"), (93, "reposo"), (107, "activo"), (131, "reposo"), (144, "activo"), (171, "reposo"), (184, "activo"))
    estado(luces["B"], (1, "reposo"), (27, "activo"), (33, "reposo"), (36, "apagado"), (37, "averia"), (93, "reposo"), (125, "activo"), (131, "reposo"))
    if tiene_c:
        estado(luces["C"], (1, "reserva"), (76, "activo"), (93, "reserva"))
    if "D" in luces:
        estado(luces["D"], (1, "reposo"))

    # Cables: el de B se apaga con su caída, el de A con la suya y el de la reserva solo se enciende cuando entra.
    alterna(salidas["A"].luz, (1, True), (72, False), (93, True))
    alterna(salidas["B"].luz, (1, True), (38, False), (93, True))
    if tiene_c:
        alterna(salidas["C"].luz, (1, False), (76, True), (93, False))

    puntos_destello = [(1, False)]
    for f in sorted(set(cruces)):
        if puntos_destello[-1][0] >= f:
            continue
        puntos_destello += [(f, True), (f + 2, False)]
    alterna(destello, *puntos_destello)
    return dict(ACCIONES)
