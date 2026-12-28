"""Find faces of two parts that lie in the same plane: Cycles draws dark stains where they overlap.

The drafts do not show them, so run it after `maquetas` and before `pases`:

    python -X utf8 video/engine/studio/roces.py <slug> [model ...]

It opens the models already built in the 3D library, one Blender thread, nothing is rendered or saved.
It lists what faces the camera, even when another part hides it: fix only what the viewer sees.
"""

import json
import subprocess
import sys
from math import floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / ".cache"
LIBRARY = CACHE / "estudio-3d"
SMALLEST = 0.004  # shared area, in square units of the scene
NEAR = 2e-4  # two planes closer than this fight for the same pixel
POSES = 10


def area(points):
    """Signed area: positive when the points turn anticlockwise."""
    return sum(points[i - 1][0] * p[1] - p[0] * points[i - 1][1] for i, p in enumerate(points)) / 2


def shared(first, second):
    """Area that two convex polygons have in common."""
    first, second = (p if area(p) > 0 else p[::-1] for p in (first, second))
    for i, b in enumerate(second):
        a, kept = second[i - 1], []

        def side(p, a=a, b=b):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

        for j, q in enumerate(first):
            p = first[j - 1]
            before, now = side(p), side(q)
            if (before >= 0) != (now >= 0):
                t = before / (before - now)
                kept.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
            if now >= 0:
                kept.append(q)
        first = kept
        if len(first) < 3:
            return 0
    return area(first)


def faces(scene, graph):
    """Flat faces turned to the camera, grouped by plane."""
    eye, planes = scene.camera.matrix_world.translation, {}
    for item in graph.object_instances:
        ob = item.object
        if ob.type != "MESH" or not item.show_self or ob.hide_render:
            continue
        world = item.matrix_world.copy()
        turn = world.inverted_safe().transposed().to_3x3()
        for poly in ob.data.polygons:
            normal, centre = turn @ poly.normal, world @ poly.center
            if normal.length == 0 or normal.dot(eye - centre) <= 0:
                continue
            normal.normalize()
            u = normal.orthogonal().normalized()
            v = normal.cross(u)
            corners = [world @ ob.data.vertices[i].co for i in poly.vertices]
            flat = [(c.dot(u), c.dot(v)) for c in corners]
            if abs(area(flat)) < SMALLEST:
                continue
            depth = normal.dot(centre)
            row = ob.name, corners, normal, depth, ob.parent.name if ob.parent else ""
            planes.setdefault((*(round(x, 2) for x in normal), floor(depth * 1000 + 0.5)), []).append(row)
    return planes


def overlaps(planes):
    for rows in planes.values():
        for i, a in enumerate(rows):
            for b in rows[i + 1 :]:
                if a[0] == b[0] or abs(a[3] - b[3]) > NEAR:
                    continue
                u = a[2].orthogonal().normalized()
                v = a[2].cross(u)
                size = shared(*([(c.dot(u), c.dot(v)) for c in row[1]] for row in (a, b)))
                if size > SMALLEST:
                    yield size, (a[4], a[0], b[0])


def inspect(files):
    import bpy

    for file in files:
        bpy.ops.wm.open_mainfile(filepath=file)
        scene, seen = bpy.context.scene, {}
        step = max(1, (scene.frame_end - scene.frame_start) // (POSES - 1))
        for frame in range(scene.frame_start, scene.frame_end + 1, step):
            scene.frame_set(frame)
            for size, pair in overlaps(faces(scene, bpy.context.evaluated_depsgraph_get())):
                row = seen.setdefault(pair, [0, frame, frame])
                row[0], row[2] = max(row[0], size), frame
        print(f"ROCES {Path(file).parent.name.removeprefix('modelo-')} · {len(seen)}")
        for (group, a, b), (size, start, end) in sorted(seen.items(), key=lambda x: -x[1][0]):
            print(f"ROCES   {size:.3f} · poses {start}-{end} · {group}: {a} y {b}", flush=True)


def main(slug, *names):
    design = json.loads((HERE / "episodes" / (slug + ".json")).read_text(encoding="utf8"))
    used = {s["model"] for s in design["scenes"].values() if s.get("model")}
    used |= {b["model"] for s in design["scenes"].values() for b in s["beats"] if b.get("model")}
    files = []
    for name in sorted(names or used):
        built = [p for p in LIBRARY.glob(f"modelo-{name}-????????/*.blend") if ".part" not in p.name]
        if not built:
            raise SystemExit(f"Falta construir la maqueta «{name}»: ejecuta antes la fase maquetas.")
        files.append(str(max(built, key=lambda p: p.stat().st_mtime)))
    blender = json.loads((CACHE / "studio.local.json").read_text(encoding="utf8"))["blender"]
    cmd = [blender, "-b", "--factory-startup", "-t", "1", "--python-exit-code", "1", "--python", __file__]
    low = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
    with subprocess.Popen(
        [*cmd, "--", *files], stdout=subprocess.PIPE, text=True, encoding="utf8", errors="replace", creationflags=low
    ) as run:
        for line in run.stdout:
            if line.startswith("ROCES "):
                print(line[6:].rstrip(), flush=True)
    return run.returncode


if __name__ == "__main__":
    if "--" in sys.argv:
        inspect(sys.argv[sys.argv.index("--") + 1 :])
    elif len(sys.argv) > 1:
        sys.exit(main(*sys.argv[1:]))
    else:
        sys.exit(__doc__)
