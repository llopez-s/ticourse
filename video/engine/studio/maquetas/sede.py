"""La sede en porcelana: acceso, distribución, CPD, router e Internet. La distribución cae y vuelve."""

from props import ball, base, co, coral, group, lit, ring, zoom
import maquetas.anclaje as anclaje
from maquetas.piezas import HIDE, acceso, alterna, bastidor, cable, distribucion, edificio, encaminador, nube, pulso

CAMERA = (7.6, 1.3, 24, 28)
ACCIONES = dict(connect=[1, 30], fault=[31, 44], recover=[45, 58])

SUELO = 0.35
SEDE = ((-1.55, 0.85, SUELO), 10, 1.05)
CPD = ((0.45, 1.45, SUELO), 0, 0.95)
DIST = ((-0.15, -0.05, SUELO), 0, 1.1)
ACCESO = ((-1.2, -1.5, SUELO), 8, 1.05)
ROUTER = ((1.75, -0.45, SUELO), 0, 0.95)
NUBE = ((1.95, 1.3, SUELO + 0.75), 0, 0.9)


def _puntos():
    return dict(
        sede=anclaje.edificio(*SEDE),
        cpd=anclaje.bastidor(*CPD),
        dist=anclaje.distribucion(*DIST),
        acceso=anclaje.acceso(*ACCESO),
        router=anclaje.encaminador(*ROUTER),
        nube=anclaje.nube(*NUBE),
    )


def anclas(cfg):
    """Puntos clave en reposo, en coordenadas del mundo (la maqueta está en el origen con `scale`)."""
    s = cfg.get("scale", 1)
    p = _puntos()
    named = {
        "sede": p["sede"]["arriba"],
        "CPD": p["cpd"]["arriba"],
        "DIST1": p["dist"]["arriba"],
        "acceso": p["acceso"]["arriba"],
        "router": p["router"]["arriba"],
        "internet": p["nube"]["arriba"],
        # Same name as the action, so the studio can ring the place where it happens.
        "fault": p["dist"]["frente"],
        "foco": p["dist"]["arriba"],
    }
    return {k: tuple(round(c * s, 4) for c in v) for k, v in named.items()}


def build(parent, cfg):
    base(parent, 3.0)
    edificio(parent, *SEDE)
    cpd = bastidor(parent, *CPD)
    dist = distribucion(parent, *DIST, nombre="DIST1", averia=True)
    acc = acceso(parent, *ACCESO)
    rt = encaminador(parent, *ROUTER)
    nb = nube(parent, *NUBE)
    d = dist.puntos["arriba"]
    subida = cable(parent, acc.puntos["arriba"], d, co, 0.25)
    al_cpd = cable(parent, d, cpd.puntos["arriba"], co, 0.2)
    al_router = cable(parent, d, rt.puntos["arriba"], co, 0.2)
    salida = cable(parent, rt.puntos["arriba"], nb.puntos["arriba"], co, 0.15)

    # connect: one request climbs from the access switch, crosses the distribution and leaves to Internet.
    pulso(parent, [(3, subida.puntos[0]), (8, subida.puntos[2]), (12, d), (18, al_router.puntos[2]), (22, rt.puntos["arriba"]), (28, nb.puntos["arriba"])])

    # fault: the distribution goes red and every link through it goes dark.
    for luz in dist.partes["ok"]:
        alterna(luz, (1, True), (33, False), (47, True))
    for luz in dist.partes["averia"]:
        alterna(luz, (1, False), (33, True), (47, False))
    for c in (subida, al_cpd, al_router):
        alterna(c.luz, (1, True), (35, False), (47, True))
    aviso = group("Avería", parent, d)
    ball(aviso, (0, 0, 0.2), 0.12, lit(coral, 2.6))
    ring(aviso, (0, 0, 0.2), 0.2, 0.016, coral)
    zoom(aviso, (1, HIDE), (32, HIDE), (36, 1.25), (39, 1), (46, 1), (47, HIDE))

    # recover: back to green, and the access switch reaches the CPD again.
    pulso(parent, [(48, subida.puntos[0]), (51, subida.puntos[2]), (53, d), (56, al_cpd.puntos[2]), (58, cpd.puntos["arriba"])])
    return dict(ACCIONES)
