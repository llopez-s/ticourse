"""Background Blender worker. Commit only poses that reached a complete PNG."""

import sys
import time
from pathlib import Path
import bpy
import struct
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cache import Cache, atomic, load, require
from props import reset
from models import construct

cfg = load(sys.argv[-1])
cache = Cache(cfg["cache"])


def update(done, total, task):
    atomic(cfg["progress"], dict(run=cfg["run"], stage=cfg["stage"], done=done, total=total, task=task))
    if Path(cfg["pause"]).exists():
        raise InterruptedError("Pausa solicitada")


def bounds(scene, first, last):
    """Cover every moving descendant. A fixed camera and static lighting are required."""
    objects = list(scene.objects)

    def moves(o):
        return o.animation_data or (o.parent and moves(o.parent))

    active = [o for o in objects if o.type in ("MESH", "CURVE", "FONT") and moves(o)]
    if not active or any(moves(o) for o in objects if o.type in ("CAMERA", "LIGHT")):
        return None
    points = []
    for frame in range(first, last + 1):
        scene.frame_set(frame)
        for obj in active:
            for corner in obj.bound_box:
                points.append(world_to_camera_view(scene, scene.camera, obj.matrix_world @ Vector(corner)))
    pad = 0.066
    box = [
        max(0.0, min(p.x for p in points) - pad),
        max(0.0, min(p.y for p in points) - pad),
        min(1.0, max(p.x for p in points) + pad),
        min(1.0, max(p.y for p in points) + pad),
    ]
    return box if (box[2] - box[0]) * (box[3] - box[1]) < 0.79 else None


def build(job):
    reset()
    sc, clips = construct(job["name"], job["options"])
    sc.cycles.samples = job["samples"]
    sc.cycles.use_adaptive_sampling = job["adaptive"]
    sc.cycles.use_denoising = True
    sc.render.filepath = "//media/planos/" + job["id"] + "/f"
    regions = {label: bounds(sc, *pair) for label, pair in clips.items()}
    sc.frame_set(1)
    dest = cache.artifact("modelo-" + job["id"], ".blend", job["key"])
    if not dest.valid:
        bpy.ops.wm.save_as_mainfile(filepath=str(dest.temp), compress=True, relative_remap=False)
        dest.commit(
            clips=clips,
            regions=regions,
            width=sc.render.resolution_x,
            height=sc.render.resolution_y,
            samples=sc.cycles.samples,
            adaptive=sc.cycles.use_adaptive_sampling,
            meshes=len(bpy.data.meshes),
            objects=len(sc.objects),
            version=bpy.app.version_string,
        )


def validate_png(path):
    with open(path, "rb") as f:
        header = f.read(24)
        require(
            header[:8] == b"\x89PNG\r\n\x1a\n" and all(struct.unpack(">II", header[-8:])), "PNG incompleto"
        )
        f.seek(-12, 2)
        require(f.read(12)[4:8] == b"IEND", "Imagen truncada")


def render(jobs):
    count = 0
    total = sum(len(job["frames"]) for job in jobs)
    for job in jobs:
        bpy.ops.wm.open_mainfile(filepath=job["source"], load_ui=False)
        sc = bpy.context.scene
        sc.render.resolution_percentage = job["resolution"]
        if job["resolution"] < 100:
            sc.cycles.samples = 3
        for item in job["frames"]:
            frame = item["frame"]
            update(count, total, job["name"] + " · " + str(frame))
            target = cache.artifact(item["kind"], ".png", item["key"])
            if not target.valid:
                sc.frame_set(frame)
                r = sc.render
                r.use_border = bool(item["box"])
                r.use_crop_to_border = r.use_border
                if r.use_border:
                    r.border_min_x, r.border_min_y, r.border_max_x, r.border_max_y = item["box"]
                r.filepath = str(target.temp)
                t = time.monotonic()
                bpy.ops.render.render(write_still=True)
                seconds = round(time.monotonic() - t, 3)
                target.commit(validate_png, frame=frame, renderSeconds=seconds, region=item["box"])
                print("POSE", job["name"], frame, seconds, flush=True)
            count += 1
            update(count, total, job["name"] + " · " + str(frame))


if cfg["action"] == "build":
    for i, job in enumerate(cfg["jobs"]):
        update(i, len(cfg["jobs"]), job["name"])
        build(job)
elif cfg["action"] == "render":
    render(cfg["jobs"])
else:
    raise ValueError(cfg["action"])
