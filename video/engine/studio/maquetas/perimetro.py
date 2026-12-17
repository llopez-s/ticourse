"""El perímetro en porcelana: un puesto sale a Internet a través del cortafuegos, un ataque se queda
en el muro y el candado de identidad se abre cuando llega la credencial."""

from math import radians as deg
from props import amber, base, co, coral, lit, mint, move, ring
from maquetas import puntos
from maquetas.puntos import CANDADO, MURO, NUBE_PERIMETRO as NUBE, PUESTO, SUELO
from maquetas.piezas import alterna, cable, candado, cortafuegos, nube, puesto, pulso

CAMERA = (7.4, 1.35, 22, 26)
ACCIONES = dict(allow=[1, 26], block=[27, 50], unlock=[51, 70])

ANCHORS_FN = "perimetro_anclas"


def anclas(cfg):
    """Key points at rest, in world coordinates (the maquette sits at the origin with `scale`)."""
    return puntos.perimetro_anclas(cfg.get("scale", 1))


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
