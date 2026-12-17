"""El perímetro en porcelana: un puesto sale a Internet a través del cortafuegos, un ataque se queda
en el muro y el candado de identidad se abre cuando llega la credencial."""

from math import radians as deg
from props import amber, base, co, coral, lit, mint, move, ring
import maquetas.anclaje as anclaje
from maquetas.piezas import alterna, cable, candado, cortafuegos, nube, puesto, pulso

CAMERA = (7.4, 1.35, 22, 26)
ACCIONES = dict(allow=[1, 26], block=[27, 50], unlock=[51, 70])

SUELO = 0.35
PUESTO = ((-1.75, -0.45, SUELO), 20, 1.05)
CANDADO = ((-0.35, 1.5, SUELO), 0, 1.05)
MURO = ((0.95, -0.6, SUELO), -20, 1.05)
NUBE = ((2.05, 1.1, SUELO + 0.8), 0, 0.95)


def _puntos():
    return dict(
        puesto=anclaje.puesto(*PUESTO),
        candado=anclaje.candado(*CANDADO),
        muro=anclaje.cortafuegos(*MURO),
        nube=anclaje.nube(*NUBE),
    )


def anclas(cfg):
    """Puntos clave en reposo, en coordenadas del mundo (la maqueta está en el origen con `scale`)."""
    s = cfg.get("scale", 1)
    p = _puntos()
    named = {
        "puesto": p["puesto"]["pantalla"],
        "persona": p["puesto"]["persona"],
        "cortafuegos": p["muro"]["arriba"],
        "internet": p["nube"]["arriba"],
        "candado": p["candado"]["bocallave"],
        # Same names as the actions, so the studio can ring the place where each one happens.
        # Rest pose only: the shackle moves in «unlock», so its anchor sits on the body.
        "block": p["muro"]["escudo"],
        "unlock": p["candado"]["cuerpo"],
        "foco": p["muro"]["arriba"],
    }
    return {k: tuple(round(c * s, 4) for c in v) for k, v in named.items()}


def build(parent, cfg):
    base(parent, 3.0)
    pt = puesto(parent, *PUESTO)
    cd = candado(parent, *CANDADO)
    fw = cortafuegos(parent, *MURO, averia=True)
    nb = nube(parent, *NUBE)
    muro = fw.puntos["arriba"]
    ida = cable(parent, pt.puntos["pantalla"], muro, co, 0.35)
    fuera = cable(parent, muro, nb.puntos["arriba"], co, 0.2)
    al_candado = cable(parent, pt.puntos["pantalla"], cd.puntos["bocallave"], co, 0.3)

    # allow: a request from the desk crosses the wall (the shield blinks green) and reaches Internet.
    pulso(parent, [(3, ida.puntos[0]), (8, ida.puntos[2]), (12, muro), (18, fuera.puntos[2]), (24, nb.puntos["arriba"])], co)
    de_frente = (deg(90), 0, deg(MURO[1]))
    paso = ring(parent, fw.puntos["escudo"], 0.42, 0.03, lit(mint, 2.0), rot=de_frente)
    alterna(paso, (1, False), (12, True), (16, False))

    # block: something comes in from Internet and stops at the wall, which turns red.
    pulso(parent, [(29, nb.puntos["arriba"]), (35, fuera.puntos[2]), (39, muro)], coral)
    golpe = ring(parent, fw.puntos["escudo"], 0.5, 0.035, lit(coral, 2.4), rot=de_frente)
    alterna(golpe, (1, False), (39, True), (45, False))
    alterna(fw.partes["averia"], (1, False), (39, True), (51, False))

    # unlock: the credential travels from the desk to the padlock, and the shackle lifts.
    pulso(parent, [(53, al_candado.puntos[0]), (57, al_candado.puntos[2]), (61, cd.puntos["bocallave"])], amber)
    move(cd.partes["arco"], (62, (0, 0, 0.78)), (66, (0, 0, 1.0)))
    abierto = ring(parent, cd.puntos["bocallave"], 0.55, 0.03, lit(mint, 2.0), rot=(deg(90), 0, deg(CANDADO[1])))
    alterna(abierto, (1, False), (66, True))
    return dict(ACCIONES)
