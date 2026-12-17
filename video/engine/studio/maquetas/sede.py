"""La sede en porcelana: acceso, distribución, CPD, router e Internet. La distribución cae y vuelve."""

from props import ball, base, co, coral, group, lit, ring, zoom
from maquetas import puntos
from maquetas.puntos import ACCESO, CPD, DIST, NUBE_SEDE as NUBE, ROUTER, SEDE, SUELO
from maquetas.piezas import HIDE, acceso, alterna, bastidor, cable, distribucion, edificio, encaminador, nube, pulso

CAMERA = (7.6, 1.3, 24, 28)
ACCIONES = dict(connect=[1, 30], fault=[31, 44], recover=[45, 58])

ANCHORS_FN = "sede_anclas"


def anclas(cfg):
    """Key points at rest, in world coordinates (the maquette sits at the origin with `scale`)."""
    return puntos.sede_anclas(cfg.get("scale", 1))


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
