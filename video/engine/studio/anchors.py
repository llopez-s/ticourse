"""Model anchors: 3D points projected to pose pixels in Python, the same way props.camera frames them.

The module of a miniature imports bpy, so its ANCHORS and CAMERA literals are read from the source.
"""

import ast
from math import cos, radians, sin

import numpy as np

from cache import HERE, load, require
from keys import sample

POSE = (1120, 1024)


def literal(name, variable, root=HERE):
    require(name.isidentifier(), "Maqueta desconocida · " + name)
    path = root / "maquetas" / (name + ".py")
    tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == variable for t in node.targets):
            return ast.literal_eval(node.value)
    return None


def anchor_function(name, root=HERE):
    """The pure layout function named by ANCHORS_FN, or None when the miniature declares a literal."""
    if literal(name, "ANCHORS", root) is not None:
        return None
    function = literal(name, "ANCHORS_FN", root)
    if function is None:
        return None
    # Pure layout functions live in maquetas.puntos; the maquette module itself needs Blender.
    # `maquetas` resolves from the engine dir (studio/) being on sys.path, as for `cache` and `keys`.
    from maquetas import puntos

    require(isinstance(function, str) and callable(getattr(puntos, function, None)), "Falta la función de anclas · " + name)
    return getattr(puntos, function)


def takes_options(function):
    """A layout function with a second parameter receives the model's options (`units`, for instance)."""
    import inspect

    return function is not None and len(inspect.signature(function).parameters) >= 2


def read_anchors(name, root=HERE, options=None):
    found = literal(name, "ANCHORS", root)
    function = anchor_function(name, root) if found is None else None
    if function is not None:
        found = function(1, dict(options or {})) if takes_options(function) else function(1)
    found = found or {}
    return {key: tuple(float(v) for v in point) for key, point in found.items()}


def read_camera(name, root=HERE):
    camera = literal(name, "CAMERA", root)
    require(camera is not None, "La maqueta no declara CAMERA · " + name)
    return tuple(camera)


def project(point, camera, options, size=POSE):
    """Pixel of a model-space point in the pose image, origin at the top left (orthographic, models.construct)."""
    width, z, angle, elev = camera
    width = options.get("width", width)
    a, e = radians(options.get("angle", angle)), radians(options.get("elevation", elev))
    scale = options.get("scale", 1)
    target = np.array((0.0, 0.0, z))
    toward = np.array((sin(a) * cos(e), -cos(a) * cos(e), sin(e)))
    forward = -toward
    right = np.cross(forward, (0.0, 0.0, 1.0))
    right /= np.linalg.norm(right)
    up = np.cross(right, forward)
    rel = np.asarray(point, dtype=float) * scale - target
    per_unit = max(size) / width
    return (
        size[0] / 2 + float(rel @ right) * per_unit,
        size[1] / 2 - float(rel @ up) * per_unit,
    )


def checked(name, options, library=None, root=HERE):
    """Projected anchors of one model, after checking its literal against the library names."""
    library = load(HERE / "library.json").get("anchors", {}) if library is None else library
    found = read_anchors(name, root, options)
    listed = set(library.get(name, []))
    # A layout that depends on the options (how many servers) may show fewer anchors than the library,
    # which lists them all; any other miniature must match it exactly.
    partial = takes_options(anchor_function(name, root))
    require(
        bool(found) == bool(listed) and (set(found) <= listed if partial else set(found) == listed),
        "Las anclas de la maqueta difieren de la biblioteca · " + name,
    )
    camera = read_camera(name, root)
    return {key: list(project(point, camera, options)) for key, point in found.items()}


def screen(asset_anchor, row, frame, size=POSE):
    """Screen position of a pose pixel for a strip centred at (x, y) and scaled, push included."""
    x, y, scale, _ = sample(row, frame)
    return x + (asset_anchor[0] - size[0] / 2) * scale, y + (asset_anchor[1] - size[1] / 2) * scale
