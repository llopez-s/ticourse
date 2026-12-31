"""Background Blender worker for the episodes that choose EEVEE. It opens the models that cycles.py built
and never saves them. Shaders take most of a minute to compile, so one process renders a long run of poses."""

import struct
import sys
import time
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cache import Cache, atomic, load, require

cfg = load(sys.argv[-1])
cache = Cache(cfg["cache"])
# Screen tracing keeps brass and glossy floors close to Cycles. A preview only has to show framing and light.
SAMPLES, PREVIEW = 64, 16


def update(done, total, task):
    atomic(cfg["progress"], dict(run=cfg["run"], stage=cfg["stage"], done=done, total=total, task=task))
    # The batch is long: a pause the person asks for stops it at the next pose, like a memory shortage does.
    if any(Path(cfg[k]).exists() for k in ("pause", "stop") if cfg.get(k)):
        raise InterruptedError("Pausa solicitada")


def validate_png(path):
    with open(path, "rb") as f:
        header = f.read(24)
        require(
            header[:8] == b"\x89PNG\r\n\x1a\n" and all(struct.unpack(">II", header[-8:])), "PNG incompleto"
        )
        f.seek(-12, 2)
        require(f.read(12)[4:8] == b"IEND", "Imagen truncada")


def prepare(scene, percentage):
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_percentage = percentage
    scene.render.use_border = scene.render.use_crop_to_border = False
    scene.eevee.taa_render_samples = PREVIEW if percentage < 100 else SAMPLES
    scene.eevee.use_raytracing = True
    scene.eevee.ray_tracing_method = "SCREEN"


count, total = 0, sum(len(job["frames"]) for job in cfg["jobs"])
for job in cfg["jobs"]:
    bpy.ops.wm.open_mainfile(filepath=job["source"], load_ui=False)
    sc = bpy.context.scene
    prepare(sc, job["resolution"])
    for item in job["frames"]:
        frame = item["frame"]
        update(count, total, job["name"] + " · " + str(frame))
        target = cache.artifact(item["kind"], ".png", item["key"])
        if not target.valid:
            require(not item["box"], "EEVEE hace siempre el cuadro completo")
            sc.frame_set(frame)
            sc.render.filepath = str(target.temp)
            t = time.monotonic()
            bpy.ops.render.render(write_still=True)
            seconds = round(time.monotonic() - t, 3)
            target.commit(validate_png, frame=frame, renderSeconds=seconds, region=None, renderer="eevee")
            print("POSE", job["name"], frame, seconds, flush=True)
        count += 1
        update(count, total, job["name"] + " · " + str(frame))
