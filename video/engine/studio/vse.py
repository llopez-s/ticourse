"""Blender 5.3 worker. Text, transforms, strips, markers and 3D scenes stay native."""

import json
import math
import subprocess
import sys
import time
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cache import Cache, atomic, load, require, replace
from crop import crop_at, cropped_frames, density, folder

cfg = load(sys.argv[-1])
root = Path(cfg["root"])
cache = Cache(cfg["cache"])
preview = cfg.get("preview", False)


def progress(done, total, task):
    atomic(cfg["progress"], dict(run=cfg["run"], stage=cfg["stage"], done=done, total=total, task=task))
    if Path(cfg["pause"]).exists():
        raise InterruptedError("Pausa solicitada")


def colors(hexcode, linear):
    channels = [v / 255 for v in bytes.fromhex(hexcode[1:])]
    if linear:
        channels = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return tuple(channels) + (1,)


def video(scene, audio=False):
    r = scene.render
    r.image_settings.media_type = "VIDEO"
    r.image_settings.file_format = "FFMPEG"
    r.image_settings.color_mode = "RGB"
    f = r.ffmpeg
    f.format = "MPEG4"
    f.codec = "H264"
    f.ffmpeg_preset = "REALTIME" if preview else "GOOD"
    f.constant_rate_factor = "CUSTOM"
    f.custom_constant_rate_factor = 18 if preview else 15
    f.gopsize = 60
    f.use_max_b_frames = True
    f.max_b_frames = 2
    f.audio_codec = "AAC" if audio else "NONE"
    f.audio_mixrate = 48000
    f.audio_bitrate = 256
    f.audio_channels = "STEREO"
    f.use_autosplit = False


def still(scene):
    r = scene.render
    r.image_settings.media_type = "IMAGE"
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.compression = 11
    r.image_settings.color_depth = "8"


def setup(scene, name, duration):
    scene.name = name
    scene.frame_start = 1
    scene.frame_end = duration
    r = scene.render
    r.resolution_x, r.resolution_y = 1920, 1080
    r.resolution_percentage = 50 if preview else 100
    r.fps, r.fps_base = 30, 1
    r.use_sequencer = True
    r.use_compositing = False
    r.use_overwrite = True
    r.use_file_extension = True
    r.filepath = "//renders/" + name[:2] + "-"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    scene.sequencer_colorspace_settings.name = "sRGB"
    still(scene)
    return scene.sequence_editor_create()


def cut(strip, row, start):
    """Show only the row's window. Whole pixels of the image file, one key per frame where they change
    (regular() holds them in between); the preview shows the same poses at half size."""
    half = 2 if preview else 1
    for frame in sorted({row["a"], *cropped_frames(row)}):
        left, top, right, bottom = crop_at(row, frame)
        # Blender counts rows from the bottom.
        for path, value in dict(min_x=left, max_x=right, min_y=bottom, max_y=top).items():
            setattr(strip.crop, path, value // half)
            strip.crop.keyframe_insert(data_path=path, frame=start + frame - row["a"])


def animate(strip, row, start):
    tr = strip.transform
    # `scale` counts pixels of a normal pose: preview poses are half that size, detail poses twice.
    mult = (2 if preview else 1) / density(row) if row["kind"] == "model" else 1
    if row.get("window"):
        cut(strip, row, start)
    if row["kind"] != "text":
        tr.offset_x = row["x"] - 960
        tr.offset_y = 540 - row["y"]
        scale = row.get("scale", 1.0) * mult
        tr.scale_x = tr.scale_y = scale
        if "angle" in row:
            # A diagram arrow: screen degrees clockwise (y down); Blender turns counterclockwise.
            tr.rotation = -math.radians(row["angle"])
    if row.get("keys"):
        # Same mapping as the static placement above; text strips move relative to their anchor.
        for frame, x, y, scale, alpha in row["keys"]:
            t = start + frame - row["a"]
            if row["kind"] == "text":
                tr.offset_x, tr.offset_y = x - row["x"], row["y"] - y
            else:
                tr.offset_x, tr.offset_y = x - 960, 540 - y
            tr.scale_x = tr.scale_y = scale * mult
            strip.blend_alpha = alpha
            for path in ("offset_x", "offset_y", "scale_x", "scale_y"):
                tr.keyframe_insert(data_path=path, frame=t)
            strip.keyframe_insert(data_path="blend_alpha", frame=t)
        # Scene frames whose segment runs at constant speed (keys.sample); the rest ease.
        return frozenset(start + f - row["a"] for f in row.get("linear", ()))
    if row.get("grow", 0) > 0:
        length = min(row["grow"], row["b"] - row["a"] - 1)
        turn = math.radians(row.get("angle", 0))
        for t, k in [(start, 0.001), (start + length, 1)]:
            tr.scale_x = k
            if "angle" not in row:
                tr.offset_x = row["x"] - 960 - (1 - k) * row["width"] / 2
            else:
                # Grow from the tail in any direction: the centre slides along the arrow as it lengthens.
                tr.offset_x = row["x"] - 960 - (1 - k) * row["width"] / 2 * math.cos(turn)
                tr.offset_y = 540 - (row["y"] - (1 - k) * row["width"] / 2 * math.sin(turn))
                tr.keyframe_insert(data_path="offset_y", frame=t)
            tr.keyframe_insert(data_path="offset_x", frame=t)
            tr.keyframe_insert(data_path="scale_x", frame=t)
    if row.get("fade"):
        for t, k in [(start, 0.08), (start + min(row["fade"], row["b"] - row["a"] - 1), 1)]:
            strip.blend_alpha = k
            strip.keyframe_insert(data_path="blend_alpha", frame=t)


def add(scene, score, base, fonts):
    """Build the strips of one score; return {name: linear frames} for those driven by transform keys."""
    se = scene.sequence_editor
    keyed = {}
    scene.timeline_markers.new(score["id"], frame=base + 1)
    for name, pos in score["markers"].items():
        scene.timeline_markers.new(name, frame=base + pos + 1)
    for i, row in enumerate(score["items"]):
        start = base + row["a"] + 1
        length = row["b"] - row["a"]
        kind = row["kind"]
        name = f"{score['id'][:3]} {i:03d} · " + row["name"][:32]
        args = {"channel": row["ch"], "frame_start": start}
        if kind == "text":
            s = se.strips.new_effect(name, type="TEXT", length=length, **args)
            s.text = row["text"]
            s.font = fonts[row["font"]]
            s.font_size = row["size"]
            s.wrap_width = 1.0
            s.color = colors(row["color"], s.bl_rna.properties["color"].subtype == "COLOR")
            s.anchor_x = s.alignment_x = row["align"]
            s.anchor_y = "CENTER"
            s.location = (row["x"] / 1920, 1 - row["y"] / 1080)
            s.use_shadow = s.use_outline = False
            s.color_tag = "COLOR_05"
            se.channels[row["ch"]].name = "Rótulos " + str(row["ch"] - 29)
        else:
            if kind == "model":
                files = [root / "media/planos" / folder(row) / f"f{fr:04}.png" for fr in row["frames"]]
            else:
                files = [root / row["path"]]
            for p in set(files):
                require(p.is_file(), "Falta " + str(p))
            s = se.strips.new_image(name, str(files[0]), fit_method="ORIGINAL", **args)
            for path in files[1:]:
                s.elements.append(path.name)
            s.duration = length
            for index in {0, length - 1, len(files) - 1}:
                require(
                    s.strip_elem_from_frame(start + index).filename == files[min(index, len(files) - 1)].name,
                    "Secuencia desordenada · " + name,
                )
            s.color_tag = "COLOR_06" if kind == "model" else "COLOR_02"
            se.channels[row["ch"]].name = (
                "Fondos" if row["ch"] == 5 else "Maquetas" if kind == "model" else "Gráfica"
            )
        s.select = False
        s.blend_type = "REPLACE" if row["ch"] == 5 else "ALPHA_OVER"
        linear = animate(s, row, start)
        if linear is not None:
            keyed[s.name] = linear
        require(
            (s.channel, s.left_handle, s.right_handle) == (row["ch"], start, start + length),
            "Blender desplazó una tira · " + name,
        )
    return keyed


def regular(scene, eased=None):
    """Linear everywhere, except the curves of keyed strips: SINE ease-in-out (keys.ease), unless the
    key's frame is one of the strip's linear frames. `eased` maps strip name -> linear frames.
    A crop is keyed in whole pixels on every frame where it changes: it holds, never interpolates."""
    eased = eased or {}
    if scene.animation_data and scene.animation_data.action:
        for layer in scene.animation_data.action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for curve in bag.fcurves:
                        if ".crop." in curve.data_path.rpartition('"')[2]:
                            for point in curve.keyframe_points:
                                point.interpolation = "CONSTANT"
                            continue
                        smooth = curve.data_path.split('"')[1] in eased if curve.data_path.count('"') >= 2 else False
                        linear = eased.get(curve.data_path.split('"')[1], ()) if smooth else ()
                        for point in curve.keyframe_points:
                            sine = smooth and round(point.co[0]) not in linear
                            point.interpolation = "SINE" if sine else "LINEAR"
                            if sine:
                                point.easing = "EASE_IN_OUT"


def begin(scores, audio=False):
    bpy.ops.wm.read_homefile(use_empty=True, use_factory_startup=True, app_template="Video_Editing")
    bpy.context.preferences.filepaths.save_version = 0
    cache_mib = cfg.get("cacheMiB", 640)
    require(cache_mib in (256, 640), "Presupuesto de caché del secuenciador fuera del perfil")
    bpy.context.preferences.system.memory_cache_limit = cache_mib
    scene = bpy.context.scene
    duration = sum(s["duration"] for s in scores)
    se = setup(scene, "00 · " + cfg["title"][:37], duration)
    fonts = {p.stem: bpy.data.fonts.load(str(p)) for p in (root / "media/fonts").glob("*.ttf")}
    for label, font in fonts.items():
        font.name = "Alertópolis · " + label
    if audio:
        for ch, track in enumerate(("Voz", "Musica", "Efectos", "Mezcla"), 1):
            audio_path = root / "media/audio" / (track + ".wav")
            s = se.strips.new_sound(track, str(audio_path), channel=ch, frame_start=1)
            s.mute = ch != 4
            s.volume = 1.0
            s.show_waveform = True
            s.color_tag = "COLOR_04" if not s.mute else "COLOR_03"
            se.channels[ch].name = track
            require(abs(s.duration - duration) <= 1, "Longitud de sonido incorrecta · " + track)
    base = 0
    eased = {}
    for score in scores:
        eased.update(add(scene, score, base, fonts))
        base += score["duration"]
    regular(scene, eased)
    scene.frame_set(1)
    return scene, fonts


def still_frame(sc, frame, path):
    still(sc)
    sc.frame_set(frame + 1)
    sc.render.filepath = str(path)
    bpy.ops.render.render(scene=sc.name, write_still=True)
    require(path.is_file() and path.stat().st_size > 10000, "Falta la muestra · " + path.name)


def inspect_clip(path, length):
    data = json.loads(
        subprocess.check_output(
            [cfg["probe"], "-v", "error", "-count_packets", "-show_streams", "-of", "json", str(path)]
        )
    )
    rows = data["streams"]
    require(len(rows) == 1 and rows[0]["codec_name"] == "h264", "Clip de imagen inválido")
    stream = rows[0]
    require(
        (stream["width"], stream["height"]) == ((960, 540) if preview else (1920, 1080)), "Resolución de clip"
    )
    require(
        stream["avg_frame_rate"] == "30/1"
        and int(stream["nb_read_packets"]) == length
        and abs(float(stream["duration"]) - length / 30) < 0.001,
        "Duración de clip inválida",
    )
    return [stream.get(k) for k in ("color_space", "color_transfer", "color_primaries")]


def render():
    jobs = cfg["jobs"]
    sc, _ = begin([s["score"] for s in jobs])
    total = sc.frame_end
    first = 0
    for row in jobs:
        label = row["score"]["id"]
        duration = row["score"]["duration"]
        progress(first, total, label)
        item = cache.artifact(row["kind"], ".mp4", row["key"])
        if not item.valid:
            video(sc)
            sc.frame_start = first + 1
            sc.frame_end = first + duration
            prefix = item.temp.with_suffix("")
            sc.render.filepath = str(prefix) + "-"
            expected = Path(f"{prefix}-{sc.frame_start:04d}-{sc.frame_end:04d}.mp4")

            def update(scene, *_):
                if scene.frame_current % 30 == 0:
                    atomic(
                        cfg["progress"],
                        dict(
                            run=cfg["run"],
                            stage=cfg["stage"],
                            done=scene.frame_current,
                            total=total,
                            task=label,
                        ),
                    )

            bpy.app.handlers.render_write.append(update)
            then = time.monotonic()
            bpy.ops.render.render(animation=True, scene=sc.name)
            bpy.app.handlers.render_write.remove(update)
            replace(expected, item.temp)
            colorspace = inspect_clip(item.temp, duration)
            item.commit(
                frames=duration, renderSeconds=round(time.monotonic() - then, 3), colorspace=colorspace
            )
        first += duration
        progress(first, total, label)


def samples():
    sc, _ = begin(cfg["scores"])
    for frame in cfg["frames"]:
        still_frame(sc, frame, Path(cfg["samples"]) / f"f{frame:05d}.png")


def hold():
    """Render consecutive changes in batches. A pause preserves all completed groups."""
    from tempfile import TemporaryDirectory

    sc, _ = begin(cfg["scores"])
    still(sc)
    sc.render.image_settings.compression = 40
    todo = []
    for frame, spec in cfg["tasks"].items():
        item = cache.artifact(spec["name"], ".png", spec["key"])
        if not item.valid:
            todo.append((int(frame) + 1, item))
    todo.sort(key=lambda t: t[0])
    count, total = 0, len(todo)
    with TemporaryDirectory(dir=cfg["cache"], prefix="secuencia-") as directory:
        sc.render.filepath = str(Path(directory) / "f####")
        while count < total:
            end = count + 1
            while end < min(total, count + 24) and todo[end][0] == todo[end - 1][0] + 1:
                end += 1
            progress(count, total, sc.name + " · " + str(todo[count][0]))
            sc.frame_end = todo[end - 1][0]
            sc.frame_start = todo[count][0]
            then = time.monotonic()
            bpy.ops.render.render(animation=True, scene=sc.name)
            for number, item in todo[count:end]:
                src = Path(directory) / f"f{number:04}.png"
                require(src.is_file() and src.stat().st_size > 10000, "Falta un estado en la secuencia")
                replace(src, item.temp)
                item.commit(renderSeconds=round((time.monotonic() - then) / (end - count), 3))
            count = end
    progress(total, total, sc.name)


if __name__ == "__main__":
    {"render": render, "samples": samples, "hold": hold}[cfg["action"]]()
