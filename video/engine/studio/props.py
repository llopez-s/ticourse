"""Banco de materiales, mallas enlazadas, óptica y luz de Alertópolis."""

from math import sin, cos, tau, radians
from mathutils import Vector
import bpy, bmesh

Z = (0, 0, 0)
rad = radians
co = "#56e9ef"
mint = "#45d3ba"
amber = "#ffb44d"
gold = "#d99646"
coral = "#f4565d"
ice = "#edf7f6"
ink = "#0b1c31"
navy = "#183356"
blue = "#287199"
shade = "#254666"
violet = "#9476ed"
rims = "#84a5b7"
mats = {}
geos = {}
D = bpy.data
context = bpy.context


def rgb(col):
    a = bytes.fromhex(col.lstrip("#"))
    return tuple(n / 255 / 12.92 if n <= 10 else ((n / 255 + 0.055) / 1.055) ** 2.4 for n in a)


def material(base, metal=0.08, rough=0.34, em=0):
    if not isinstance(base, str):
        return base
    key = (base, metal, rough, em)
    if key in mats:
        return mats[key]
    m = D.materials.new(base + " · " + str(metal))
    m.use_nodes = True
    c = rgb(base) + (1,)
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = c
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if em:
        p.inputs["Emission Color"].default_value = c
        p.inputs["Emission Strength"].default_value = em
    m.diffuse_color = c
    mats[key] = m
    return m


def brass(col=gold):
    return material(col, 0.64, 0.26)


def lit(col, fac=1):
    return material(col, 0.08, 0.28, fac)


def link(name, data, par=None, pos=Z, rot=Z, scale=1):
    a = D.objects.new(name, data)
    SC.collection.objects.link(a)
    if par is not None:
        a.parent = par
    a.location = pos
    a.rotation_euler = rot
    a.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    if data is None:
        a.empty_display_type = "PLAIN_AXES"
        a.empty_display_size = 0.34
    return a


def group(name, par=None, pos=Z, rot=Z, scale=1):
    return link(name, None, par, pos, rot, scale)


def geo(kind, dim, bevel, segments, c, m=48):
    c = material(c)
    key = (kind, dim, bevel, segments, c.name, m)
    if key in geos:
        return geos[key]
    b = bmesh.new()
    if kind == "box":
        bmesh.ops.create_cube(b, size=1)
        bmesh.ops.scale(b, vec=dim, verts=list(b.verts))
    elif kind == "cyl":
        a, r, h = dim
        bmesh.ops.create_cone(b, cap_ends=True, cap_tris=False, segments=m, radius1=a, radius2=r, depth=h)
    elif kind == "ball":
        bmesh.ops.create_uvsphere(b, u_segments=m, v_segments=m // 2, radius=1)
    if bevel:
        bmesh.ops.bevel(
            b,
            geom=list(b.edges),
            offset=bevel,
            segments=segments,
            affect="EDGES",
            profile=0.5,
            clamp_overlap=True,
        )
    b.normal_update()
    for f in b.faces:
        f.smooth = True
    for e in b.edges:
        if e.is_manifold and e.calc_face_angle(0) > rad(46):
            e.smooth = False
    data = D.meshes.new(kind)
    b.to_mesh(data)
    b.free()
    data.update()
    data.materials.append(c)
    geos[key] = data
    return data


def box(par, pos, dims, c, b=0.035, rot=Z, name="Pieza", seg=3):
    return link(name, geo("box", tuple(dims), min(b, min(dims) * 0.49), seg, c), par, pos, rot)


def cyl(par, pos, r, h, c, b=0.018, rot=Z, name="Cilindro", n=48, top=None):
    return link(
        name, geo("cyl", (r, r if top is None else top, h), min(b, r * 0.5, h * 0.48), 3, c, n), par, pos, rot
    )


def ball(par, pos, r, c, name="Esfera", n=24):
    return link(name, geo("ball", (), 0, 0, c, n), par, pos, Z, r)


def line(par, coords, r, c, name="Tubo", closed=False, soft=False):
    data = D.curves.new(name, "CURVE")
    data.dimensions = "3D"
    data.resolution_u = 8
    data.bevel_depth = r
    data.bevel_resolution = 3
    data.use_fill_caps = True
    if not soft:
        sp = data.splines.new("POLY")
        sp.points.add(len(coords) - 1)
        for p, q in zip(sp.points, coords):
            p.co = (*q, 1)
    else:
        sp = data.splines.new("BEZIER")
        sp.bezier_points.add(len(coords) - 1)
        for p, q in zip(sp.bezier_points, coords):
            p.co = q
            p.handle_left_type = p.handle_right_type = "AUTO"
    sp.use_cyclic_u = closed
    data.materials.append(material(c))
    return link(name, data, par)


def ring(par, pos, r, b, c, name="Anillo", a0=0, a1=tau, rot=Z):
    count = 96 if r > 1 else 64
    full = a1 - a0 >= tau - 0.001
    coords = [
        (r * cos(a0 + (a1 - a0) * i / count), r * sin(a0 + (a1 - a0) * i / count), 0)
        for i in range(count + (0 if full else 1))
    ]
    a = line(par, coords, b, c, name, full)
    a.location = pos
    a.rotation_euler = rot
    return a


def text3(par, pos, txt, sz, c, rot=Z, ext=0.006):
    data = D.curves.new(txt, "FONT")
    data.body = txt
    data.align_x = "CENTER"
    data.align_y = "CENTER"
    data.size = sz
    data.resolution_u = 6
    data.extrude = ext
    data.bevel_depth = min(0.002, ext * 0.33)
    data.bevel_resolution = 2
    data.materials.append(material(c))
    return link("Rótulo · " + txt, data, par, pos, rot)


def key(ob, frame, field, v):
    setattr(ob, field, v)
    ob.keyframe_insert(data_path=field, frame=frame)


def move(ob, *points):
    for frame, pos in points:
        key(ob, frame, "location", pos)
    return ob


def spin(ob, *points):
    for frame, rot in points:
        key(ob, frame, "rotation_euler", rot)
    return ob


def zoom(ob, *points):
    for frame, sc in points:
        key(ob, frame, "scale", (sc, sc, sc) if type(sc) != tuple else sc)
    return ob


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


def studio(scene, side=1000, height=900, width=7.8, tar=(0, 0, 1.3), angle=25, elev=26):
    global SC, CAM
    SC = scene
    SC.render.resolution_x = side
    SC.render.resolution_y = height
    SC.render.resolution_percentage = 100
    SC.render.fps = 30
    SC.render.film_transparent = True
    SC.render.image_settings.file_format = "PNG"
    SC.render.image_settings.color_mode = "RGBA"
    SC.render.image_settings.color_depth = "8"
    SC.render.image_settings.compression = 15
    SC.render.engine = "CYCLES"
    SC.cycles.samples = 8
    SC.cycles.max_bounces = 3
    SC.cycles.diffuse_bounces = 2
    SC.cycles.glossy_bounces = 2
    SC.cycles.use_denoising = True
    # Denoising was ~80 % of each pose. BALANCED saved 35-45 % per pose at PSNR 45-47 dB
    # against HIGH, with no visible change at 3x (campus-arcedo, 2026-12-17).
    SC.cycles.denoising_quality = "BALANCED"
    SC.cycles.use_adaptive_sampling = True
    SC.cycles.adaptive_min_samples = 4
    SC.cycles.adaptive_threshold = 0.055
    SC.cycles.use_animated_seed = False
    SC.render.use_persistent_data = True
    SC.cycles.sample_clamp_indirect = 3.0
    SC.view_settings.view_transform = "AgX"
    SC.view_settings.look = "AgX - Medium High Contrast"
    SC.view_settings.exposure = 0.35
    SC.world = D.worlds.new("Estudio · cielo")
    SC.world.use_nodes = True
    light = SC.world.node_tree.nodes.get("Background")
    light.inputs["Color"].default_value = (0.24, 0.32, 0.49, 1)
    light.inputs["Strength"].default_value = 0.52

    def softbox(name, pos, color, power, size):
        l = D.lights.new(name, "AREA")
        l.energy = power
        l.color = rgb(color)
        l.shape = "DISK"
        l.size = size
        a = link(name, l, None, pos)
        aim(a, tar)

    softbox("Difusor | lino", (-4.5, -5.5, 9.5), "#fff1d2", 1070, 6.7)
    softbox("Recorte | mar", (1.1, 4, 6.6), "#73ddff", 1400, 4)
    softbox("Relleno | cielo", (5, -3.3, 3.8), "#acd6ff", 380, 4.2)
    cam = D.cameras.new("Óptica")
    cam.type = "ORTHO"
    cam.ortho_scale = width
    CAM = link("Cámara de mesa", cam)
    SC.camera = CAM
    camera(tar, angle, elev)
    return CAM


def camera(tar, angle, elev):
    a, e = rad(angle), rad(elev)
    CAM.location = Vector(tar) + 20 * Vector((sin(a) * cos(e), -cos(a) * cos(e), sin(e)))
    aim(CAM, tar)
    return CAM


def bolt(par, x, y, z, r):
    cyl(par, (x, y, z), r, 0.022, brass(rims), 0.006, n=20)
    box(par, (x, y, z + 0.012), (1.4 * r, 0.29 * r, 0.008), ink, 0.002, (0, 0, 0.7))


def base(par, r=2.7, col=navy, accent=co):
    cyl(par, (0, 0, 0.03), r * 0.92, 0.29, ink, 0.085, n=112)
    cyl(par, (0, 0, 0.212), r, 0.21, col, 0.07, n=112)
    cyl(par, (0, 0, 0.303), r * 0.947, 0.095, shade, 0.028, n=112)
    ring(par, (0, 0, 0.156), r - 0.006, 0.019, lit(accent, 0.70))
    ring(par, (0, 0, 0.355), r * 0.862, 0.012, brass(rims))
    for i in range(12):
        t = i * tau / 12
        if not i % 3:
            bolt(par, r * 0.908 * cos(t), r * 0.908 * sin(t), 0.351, 0.061)
    return par


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    mats.clear()
    geos.clear()
