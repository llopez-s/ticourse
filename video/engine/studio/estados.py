"""Background Blender worker. Fingerprint what each frame of a model shows.

Two frames with the same fingerprint render the same image: the seed is fixed and the
camera, lights and materials do not move. Any animation the fingerprint cannot see
returns a reason instead, and every frame of that model is rendered.
"""

import hashlib
import struct
import sys
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cache import atomic, load

# Object channels the fingerprint covers. matrix_world already includes parents,
# constraints and drivers that move an object.
COVERED = {
    "location",
    "rotation_euler",
    "rotation_quaternion",
    "rotation_axis_angle",
    "scale",
    "delta_location",
    "delta_rotation_euler",
    "delta_rotation_quaternion",
    "delta_scale",
    "hide_render",
}
DATA = (
    "materials",
    "node_groups",
    "lights",
    "cameras",
    "worlds",
    "curves",
    "meshes",
    "shape_keys",
    "textures",
    "images",
    "volumes",
    "grease_pencils",
)


def channels(owner):
    """Data paths of every keyframed or driven channel. None if they cannot be listed."""
    anim = owner.animation_data
    if not anim:
        return []
    paths = [d.data_path for d in anim.drivers]
    action = anim.action
    if action:
        curves = getattr(action, "fcurves", None)
        if curves is None:
            from bpy_extras import anim_utils

            bag = anim_utils.action_get_channelbag_for_slot(action, anim.action_slot)
            if bag is None:
                return None
            curves = bag.fcurves
        paths += [c.data_path for c in curves]
    return paths


def unsafe(scene):
    """Return why frames of this scene may differ beyond object transforms, or None."""
    if scene.animation_data or any(m.camera for m in scene.timeline_markers):
        return "escena animada o con cambio de cámara"
    if scene.cycles.use_animated_seed:
        return "semilla animada"
    for kind in DATA:
        for block in getattr(bpy.data, kind, []):
            if getattr(block, "animation_data", None):
                return f"datos animados · {kind} · {block.name}"
            if kind == "images" and block.source in {"MOVIE", "SEQUENCE"}:
                return "imagen en movimiento · " + block.name
    for ob in scene.objects:
        if ob.modifiers or getattr(ob, "particle_systems", None) or ob.rigid_body:
            return "modificador o simulación · " + ob.name
        paths = channels(ob)
        if paths is None:
            return "acción ilegible · " + ob.name
        extra = sorted(set(paths) - COVERED)
        if extra:
            return f"canal no cubierto · {ob.name} · {extra[0]}"
    return None


def fingerprint(scene):
    h = hashlib.sha256()
    h.update(scene.camera.name.encode())
    for ob in sorted(scene.objects, key=lambda o: o.name):
        h.update(ob.name.encode())
        h.update(struct.pack("?", ob.hide_render))
        # Round away float noise from evaluation; +0.0 folds -0.0 into 0.0.
        h.update(struct.pack("16d", *(round(v, 6) + 0.0 for row in ob.matrix_world for v in row)))
    return h.hexdigest()


cfg = load(sys.argv[-1])
result = {}
for job in cfg["jobs"]:
    bpy.ops.wm.open_mainfile(filepath=job["source"], load_ui=False)
    sc = bpy.context.scene
    reason = unsafe(sc)
    states = {}
    if not reason:
        for frame in job["frames"]:
            sc.frame_set(frame)
            states[str(frame)] = fingerprint(sc)
    result[job["id"]] = dict(reason=reason, states=states)
atomic(cfg["output"], result)
