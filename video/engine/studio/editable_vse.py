"""Save the portable Blender project and reopen the extracted copy, including all media."""

import os
import sys
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cache import atomic, require
from vse import cfg, root, add, setup, begin, still_frame, video


def project():
    sc, fonts = begin(cfg["scores"], True)
    video(sc, True)
    cover = bpy.data.scenes.new("01 · Portada")
    setup(cover, "01 · Portada", 1)
    cover.use_fake_user = True
    add(cover, cfg["cover"], 0, fonts)
    # The cache and the extracted ZIP have different parents. Render with absolute paths
    # before switching to //media, which is relative to the final .blend in the ZIP.
    if bpy.context.window:
        bpy.context.window.scene = cover
    still_frame(cover, 0, Path(cfg["poster"]))
    cover.render.filepath = "//renders/01-"
    if bpy.context.window:
        bpy.context.window.scene = sc
    for uid, source in cfg["models"].items():
        with bpy.data.libraries.load(source, link=False) as (src, dst):
            dst.scenes = src.scenes
        for other in dst.scenes:
            other.name = "3D · " + uid
            other.use_fake_user = True
            other.render.filepath = "//renders/" + uid + "/f"
    # Resolve relative resources against the deliverable inside this Blender worker.
    os.chdir(root)
    for scene in (sc, cover):
        for strip in scene.sequence_editor.strips:
            if strip.type == "IMAGE":
                strip.directory = bpy.path.relpath(strip.directory, start=str(root))
            elif strip.type == "SOUND":
                strip.sound.filepath = bpy.path.relpath(strip.sound.filepath, start=str(root))
    for font in fonts.values():
        font.filepath = bpy.path.relpath(font.filepath, start=str(root))
    note = bpy.data.texts.new("LEER PRIMERO")
    note.write(cfg["guide"])
    if bpy.context.window:
        bpy.context.window.scene = sc
    bpy.ops.wm.save_as_mainfile(filepath=cfg["dest"], compress=True, relative_remap=False)


def local(name):
    file = Path(bpy.path.abspath(name)).resolve()
    require(
        name.startswith("//") and file.is_relative_to(root.resolve()) and file.is_file(),
        "Ruta rota o externa · " + name,
    )


def reopen():
    bpy.ops.wm.open_mainfile(filepath=cfg["source"], load_ui=False)
    # Reopening an extracted copy does not inherit the editor session preferences.
    bpy.context.preferences.system.memory_cache_limit = 384
    main = next(s for s in bpy.data.scenes if s.name.startswith("00 · "))
    cover = bpy.data.scenes["01 · Portada"]
    require(all("3D · " + k in bpy.data.scenes for k in cfg["models"]), "Faltan escenas 3D")
    require(main.frame_end == cfg["duration"] and main.render.fps == 30, "Longitud del montaje")
    require(
        main.render.ffmpeg.custom_constant_rate_factor == 15 and main.render.ffmpeg.audio_bitrate == 256,
        "Ajustes de exportación del editable",
    )
    sounds = {}
    count = 0
    for scene in [cover, main]:
        for strip in scene.sequence_editor.strips:
            if strip.type == "IMAGE":
                for element in strip.elements:
                    local(strip.directory.rstrip("/\\") + "/" + element.filename)
                    count += 1
            if strip.type == "TEXT":
                local(strip.font.filepath)
            if strip.type == "SOUND":
                local(strip.sound.filepath)
                sounds[strip.name] = strip.mute
                require(abs(strip.duration - main.frame_end) <= 1, "Audio truncado en el montaje")
    require(sounds == dict(Voz=True, Musica=True, Efectos=True, Mezcla=False), "Pistas duplicadas")
    require(
        len(main.sequence_editor.strips) == cfg["strips"] + 4 and len(cover.sequence_editor.strips) > 2,
        "Faltan tiras en el editable",
    )
    folder = Path(cfg["samples"])
    still_frame(cover, 0, folder / "portada.png")
    if bpy.context.window:
        bpy.context.window.scene = main
    for f in cfg["frames"]:
        still_frame(main, f, folder / f"f{f:05d}.png")
    atomic(
        cfg["report"],
        dict(
            images=count,
            scenes=list(bpy.data.scenes.keys()),
            audio=sounds,
            markers=len(main.timeline_markers),
            samples=cfg["frames"],
            strips=len(main.sequence_editor.strips),
        ),
    )


{"project": project, "reopen": reopen}[cfg["action"]]()
