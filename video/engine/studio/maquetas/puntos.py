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
