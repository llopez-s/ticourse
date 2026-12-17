"""Distinguir el intervalo de servicio de la recuperación de una avería."""

from props import (
    Z,
    amber,
    base,
    blue,
    box,
    brass,
    co,
    coral,
    cyl,
    group,
    ice,
    ink,
    lit,
    move,
    navy,
    rims,
    text3,
)
from maquetas import FRONT, METAL, TEAL, LIGHT
from maquetas.operator import person

CAMERA = (7.32, 2.47, 19, 13)


def build(parent, cfg):
    base(parent, 2.72)
    cabin_x = -0.452
    # Cutaway, counterweight and visible rails. Each floor has its own landing.
    box(parent, (-0.066, 0.69, 2.49), (3.34, 0.477, 4.31), navy, 0.097)
    for i in range(4):
        z = 0.391 + i * 1.048
        box(parent, (0.021, 0.282, z), (3.68, 1.097, 0.127), LIGHT, 0.045)
        box(parent, (1.204, -0.366, z), (1.287, 1.56, 0.127), LIGHT, 0.045)
        box(parent, (1.343, 0.416, z + 0.511), (0.666, 0.09, 0.847), blue)
        box(parent, (1.21, -1.084, z + 0.259), (0.413, 0.053, 0.392), navy, 0.026)
        text3(parent, (1.211, -1.12, z + 0.26), str(i + 1), 0.357, ice, FRONT)
        for x in (0.732, 1.693):
            cyl(parent, (x, -1.055, z + 0.22), 0.026, 0.44, brass(rims), 0.007)
        box(parent, (1.211, -1.06, z + 0.422), (1.081, 0.053, 0.061), brass(rims), 0.013)
    for x in (-1.5, 0.597):
        box(parent, (x, -0.652, 2.635), (0.128, 0.221, 4.65), brass(rims), 0.031)
        box(parent, (x, -0.775, 2.635), (0.061, 0.043, 4.61), lit(co, 0.66), 0.011)
    for x in (-1.771, 1.761):
        box(parent, (x, 0.237, 2.489), (0.134, 1.122, 4.344), METAL, 0.06)
    box(parent, (0, -0.051, 4.738), (3.846, 2.21, 0.227), navy, 0.077)
    box(parent, (0, -0.004, 4.879), (3.679, 2.094, 0.116), METAL, 0.034)
    for x in (-1.172, 0.065):
        cyl(parent, (x, -0.065, 5.098), 0.276, 0.397, ink, 0.03, FRONT)
        cyl(parent, (x, -0.277, 5.098), 0.186, 0.063, brass(), 0.019, FRONT)
        box(parent, (x, 0.167, 5.063), (0.195, 0.141, 0.329), rims, 0.034)
    for i in range(4):
        box(parent, (1.071 + i * 0.128, -0.232, 4.948), (0.061, 0.651, 0.034), ink, 0.011)
    cab = group("Cabina", parent, (cabin_x, -0.706, 0.954))
    box(cab, Z, (1.91, 0.838, 0.914), amber, 0.079)
    box(cab, (0, -0.453, 0), (1.732, 0.104, 0.766), ink, 0.031)
    for side in (-1, 1):
        door = group("Hoja de puerta", cab, (side * 0.416, -0.521, 0))
        box(door, Z, (0.811, 0.046, 0.704), "#ffb452", 0.015)
        box(door, (0, -0.04, 0.053), (0.617, 0.043, 0.428), navy, 0.014)
        box(door, (0, -0.068, 0.059), (0.508, 0.02, 0.343), TEAL, 0.01)
        box(door, (0, -0.085, -0.241), (0.53, 0.021, 0.043), brass(), 0.009)
        move(
            door,
            (1, (side * 0.472, -0.521, 0)),
            (7, (side * 0.416, -0.521, 0)),
            (65, (side * 0.416, -0.521, 0)),
            (78, (side * 0.638, -0.521, 0)),
        )
    for i, z in enumerate((-0.48, 0.476)):
        box(cab, (0, -0.028, z), (1.964, 1.04, 0.067), brass(), 0.024)
    ok = box(cab, (0, -0.583, 0.455), (1.31, 0.035, 0.073), lit(co, 1.64), 0.012)
    fault = box(cab, (0, -0.588, 0.455), (1.31, 0.035, 0.073), lit(coral, 1.9), 0.012)
    from props import zoom

    zoom(fault, (1, 0.0001), (32, 0.0001), (35, 1), (47, 1), (51, 0.0001))
    zoom(ok, (1, 1), (32, 1), (35, 0.0001), (47, 0.0001), (51, 1))
    move(
        cab,
        (1, (cabin_x, -0.706, 0.954)),
        (8, (cabin_x, -0.706, 0.954)),
        (31, (cabin_x, -0.706, 2.795)),
        (34, (cabin_x, -0.706, 2.719)),
        (37, (cabin_x, -0.706, 2.754)),
        (47, (cabin_x, -0.706, 2.754)),
        (65, (cabin_x, -0.706, 4.094)),
        (78, (cabin_x, -0.706, 4.094)),
    )
    for side in (-1, 1):
        rope = cyl(parent, (cabin_x + 0.583 * side, -0.599, 3), 0.018, 1, brass(rims), 0.004, n=12)
        # Drive the two cables from height to keep the upper anchor fixed.
        for channel, index, formula in [("location", 2, "(5.44+z)*0.5"), ("scale", 2, "4.51-z")]:
            driver = rope.driver_add(channel, index).driver
            v = driver.variables.new()
            v.name = "z"
            v.type = "TRANSFORMS"
            v.targets[0].id = cab
            v.targets[0].transform_type = "LOC_Z"
            v.targets[0].transform_space = "LOCAL_SPACE"
            driver.expression = formula
    person(parent, (1.64, -1.51, 0.355), 0.875, jacket=TEAL, turn=0)
    return dict(up=[1, 31], fault=[32, 37], recover=[47, 78])
