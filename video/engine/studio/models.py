"""Build the selected miniature inside a clean Blender worker."""

from importlib import import_module
import bpy
from cache import HERE, load, require
from props import group, studio


def construct(name, cfg):
    require(name.isidentifier() and name in load(HERE / "library.json")["actions"], "Maqueta desconocida")
    module = import_module("maquetas." + name)
    width, z, az, el = module.CAMERA
    sc = bpy.context.scene
    sc.name = name
    studio(sc, 1120, 1024, cfg.get("width", width), (0, 0, z), cfg.get("angle", az), cfg.get("elevation", el))
    clips = module.build(group("Maqueta · " + name, scale=cfg.get("scale", 1)), cfg)
    sc.frame_start = 1
    sc.frame_end = max(b for a, b in clips.values())
    sc.frame_set(1)
    for label, (a, b) in clips.items():
        sc.timeline_markers.new(label, frame=a)
    return sc, clips
