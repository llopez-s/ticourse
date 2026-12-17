"""Layout and key points of the sede and perimetro maquettes, in pure geometry (no Blender).

The maquette modules import bpy through `props`, so `anchors.read_anchors` cannot load them. They keep the
layout constants here and expose their anchors through these functions; `scale` multiplies the points
(the maquette group is scaled in Blender), and `anchors.project` is fed the unscaled ones.
"""

import maquetas.anclaje as anclaje

SUELO = 0.35

# sede
SEDE = ((-1.55, 0.85, SUELO), 10, 1.05)
CPD = ((0.45, 1.45, SUELO), 0, 0.95)
DIST = ((-0.15, -0.05, SUELO), 0, 1.1)
ACCESO = ((-1.2, -1.5, SUELO), 8, 1.05)
ROUTER = ((1.75, -0.45, SUELO), 0, 0.95)
NUBE_SEDE = ((1.95, 1.3, SUELO + 0.75), 0, 0.9)

# perimetro
PUESTO = ((-1.75, -0.45, SUELO), 20, 1.05)
CANDADO = ((-0.35, 1.5, SUELO), 0, 1.05)
MURO = ((0.95, -0.6, SUELO), -20, 1.05)
NUBE_PERIMETRO = ((2.05, 1.1, SUELO + 0.8), 0, 0.95)


def _escala(named, s):
    return {k: tuple(round(c * s, 4) for c in v) for k, v in named.items()}


def sede_anclas(s=1):
    sede, cpd, dist = anclaje.edificio(*SEDE), anclaje.bastidor(*CPD), anclaje.distribucion(*DIST)
    acceso, router, nube = anclaje.acceso(*ACCESO), anclaje.encaminador(*ROUTER), anclaje.nube(*NUBE_SEDE)
    return _escala(
        {
            "sede": sede["arriba"],
            "CPD": cpd["arriba"],
            "DIST1": dist["arriba"],
            "acceso": acceso["arriba"],
            "router": router["arriba"],
            "internet": nube["arriba"],
            # Same name as the action, so the studio can ring the place where it happens.
            "fault": dist["frente"],
            "foco": dist["arriba"],
        },
        s,
    )


def perimetro_anclas(s=1):
    puesto, candado = anclaje.puesto(*PUESTO), anclaje.candado(*CANDADO)
    muro, nube = anclaje.cortafuegos(*MURO), anclaje.nube(*NUBE_PERIMETRO)
    return _escala(
        {
            "puesto": puesto["pantalla"],
            "persona": puesto["persona"],
            "cortafuegos": muro["arriba"],
            "internet": nube["arriba"],
            "candado": candado["bocallave"],
            # Same names as the actions. Rest pose only: the shackle moves in «unlock», so its anchor is the body.
            "block": muro["escudo"],
            "unlock": candado["cuerpo"],
            "foco": muro["arriba"],
        },
        s,
    )


# balanceo: el vecino a la izquierda, la pareja de balanceadores con su IP virtual en el centro y los
# servidores en fila a la derecha. La fila se centra según `units` (de 2 a 4); C es la reserva.
VECINO = ((-2.05, -0.35, SUELO), 15, 0.82)
# Dónde está la persona junto a la mesa del vecino, en coordenadas de la mesa (a la izquierda, mirando a la pantalla).
VECINO_PERSONA = ((-0.78, -0.25, 0), 25, 0.95)
PAREJA = ((-0.45, -0.1, SUELO), 0, 1.0)
VIP_PIE = (-1.1, -0.95, SUELO)
VIP_ALTO = 0.62
VIP_RADIO = 0.22
SERVIDOR_CENTRO, SERVIDOR_PASO, SERVIDOR_Y, SERVIDOR_ESCALA = 1.47, 0.66, -0.05, 0.52
SERVIDOR_UNIDADES = 2
# El indicador de llenado, a la derecha de cada servidor (en coordenadas del mundo, relativas al servidor).
BARRA_X, BARRA_Y, BARRA_ALTO = 0.33, -0.12, 1.0
# Vuelta directa: del frente de A al vecino, rodeando por delante la IP virtual y la pareja.
# Puntos de paso fijos; el primero (frente de A) y el último (la pantalla) se añaden en `balanceo_arco`.
ARCO = (
    (-0.5, -1.75, 0.5),
    (-1.55, -1.62, 0.56),
    (-2.05, -1.08, 0.72),
)
LETRAS = "ABCD"


def balanceo_unidades(cfg=None):
    """Número de servidores, de 2 a 4 (3 por omisión)."""
    return max(2, min(4, int((cfg or {}).get("units", 3))))


def balanceo_servidores(cfg=None):
    """[(letra, (x, y, z))] de cada servidor, centrados en la fila."""
    n = balanceo_unidades(cfg)
    return [
        (LETRAS[i], (round(SERVIDOR_CENTRO + (i - (n - 1) / 2) * SERVIDOR_PASO, 4), SERVIDOR_Y, SUELO))
        for i in range(n)
    ]


def balanceo_pareja():
    """Puntos de la pareja de balanceadores: frente de cada aparato (donde está su luz), tapa y centro."""
    pos, turn, scale = PAREJA
    return anclaje._puntos(
        pos,
        turn,
        scale,
        lb1=(0.3, -0.39, 0.2),
        lb2=(0.3, -0.39, 0.56),
        arriba=(0, 0, 0.82),
        centro=(0, -0.39, 0.38),
    )


def balanceo_vip():
    """Centro del distintivo de la IP virtual, su cara delantera y el punto por donde entran los cables (detrás)."""
    x, y, z = VIP_PIE
    c = z + VIP_ALTO
    return dict(centro=(x, y, c), frente=(x, round(y - 0.05, 4), c), dorso=(x, round(y + 0.04, 4), c))


def balanceo_servidor(pos):
    """Puntos de un servidor: su tapa, su luz de estado (delante) y lo alto de su indicador de llenado."""
    base = anclaje.bastidor(pos, 0, SERVIDOR_ESCALA, SERVIDOR_UNIDADES)
    luz = anclaje.punto(pos, 0, SERVIDOR_ESCALA, (0, -0.46, anclaje.alto_bastidor(SERVIDOR_UNIDADES) - 0.1))
    x, y, z = pos
    barra = (round(x + BARRA_X, 4), round(y + BARRA_Y - 0.05, 4), round(z + 0.04 + BARRA_ALTO, 4))
    return dict(arriba=base["arriba"], luz=luz, barra=barra)


def balanceo_arco(cfg=None):
    """Recorrido del cable de vuelta directa, de A al vecino, por fuera de los balanceadores."""
    _, (x, y, z) = balanceo_servidores(cfg)[0]
    s = SERVIDOR_ESCALA
    sale = (x, round(y - 0.46 * s, 4), round(z + 0.4 * s, 4))
    gira = (round(x - 0.35, 4), round(y - 1.05, 4), 0.46)
    return [sale, gira, *ARCO, balanceo_vecino()["teclado"]]


def balanceo_vecino():
    pos, turn, scale = VECINO
    (px, py, pz), _, pscale = VECINO_PERSONA
    return anclaje._puntos(
        pos,
        turn,
        scale,
        pantalla=(0, 0.27, 1.13),
        persona=(px, py, pz + 1.36 * pscale),
        # Donde llegan los cables: el borde derecho de la mesa (hacia la IP virtual) y el teclado (vuelta directa).
        mesa=(0.52, 0.1, 0.68),
        teclado=(0.12, -0.1, 0.71),
    )


def balanceo_anclas(s=1, cfg=None):
    servidores = {letra: balanceo_servidor(pos) for letra, pos in balanceo_servidores(cfg)}
    pareja, vip = balanceo_pareja(), balanceo_vip()
    reserva = servidores.get("C", servidores["A"])
    named = {
        "cliente": balanceo_vecino()["pantalla"],
        "vip": vip["frente"],
        "lb1": pareja["lb1"],
        "lb2": pareja["lb2"],
        **{letra: p["arriba"] for letra, p in servidores.items()},
        "foco": pareja["centro"],
        # Mismos nombres que las acciones, para que el estudio ponga el anillo donde ocurre.
        "fault": servidores["B"]["luz"],
        "backup": reserva["luz"],
        "fill": servidores["A"]["barra"],
        "vuelta": pareja["arriba"],
        "directo": ARCO[0],
    }
    return _escala(named, s)
