"""Assemble the VSE holds at constant rate. Preserve Rec. 709 and the moving progress strip."""

import json
from cache import atomic, require
from resources import run


def progress_strip(source, width, preview, output):
    """Match the coverage of the native 7 px strip at y=1076.5 in the current VSE."""
    from PIL import Image

    with Image.open(source) as image:
        require(image.size == (width, 7), "Altura o anchura de la barra inesperada")
        rgba = image.convert("RGBA")
        color = rgba.getpixel((0, 0))
        require(color[3] == 255 and all(a == b for a, b in rgba.getextrema()), "Se necesita una barra plana")
    # Keep overlay coordinates aligned to chroma samples in both resolutions.
    w, h = (960, 4) if preview else (1920, 6)
    marker = Image.new("RGBA", (w, h), color)
    if preview:
        marker.paste((*color[:3], 0), (0, 0, w, 1))
    marker.paste((*color[:3], 64), (0, h - 1, w, h))
    marker.save(output)


def concat_script(frames, paths, total):
    lines = ["ffconcat version 1.0"]
    for i, frame in enumerate(frames):
        length = (frames[i + 1] if i + 1 < len(frames) else total) - frame
        require(length > 0, "Intervalo negativo")
        lines.extend([f"file '{paths[frame].name}'", "option framerate 30", f"duration {length / 30:.9f}"])
    # Set the end PTS explicitly so fps can extend the final still, then limit the output.
    lines.extend([f"file '{paths[frames[-1]].name}'", "option framerate 30"])
    return "\n".join(lines) + "\n"


def encode(job, root, score, bar, paths, preview, dest):
    ff, probe = job.tools["ffmpeg"], job.tools["ffprobe"]
    duration = score["duration"]
    listing = next(iter(paths.values())).parent / ("edicion-" + job.run_id + ".ffconcat")
    atomic(listing, concat_script(sorted(paths), paths, duration))
    factor = 2 if preview else 1
    w, h = (960, 540) if preview else (1920, 1080)
    width = bar["width"]
    start = bar["x"] - width / 2
    layer = job.logs / ("progreso-" + ("previa-" if preview else "") + score["id"] + ".png")
    progress_strip(root / bar["path"], width, preview, layer)
    # Convert the sparse states only once, before expanding their duration.
    # Overlay the progress strip after fps so it still advances on every frame.
    x = f"round(({start}+{width}*(0.001+0.999*(n-1)/{duration - 1}))/{factor})-{w}"
    convert = "scale=out_color_matrix=bt709:in_range=pc:out_range=tv"
    graph = (
        f"[0:v]{convert},format=yuv420p,fps=30:round=near[story];"
        f"[1:v]{convert},format=yuva420p[bar];"
        f"[story][bar]overlay=x='{x}':y=H-h:eval=frame:format=yuv420:repeatlast=1,"
        "setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[composite]"
    )
    # 'option framerate' needs concat safe=0. Only hashed, generated file names enter this file.
    run(
        [
            ff,
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-protocol_whitelist",
            "file",
            "-threads",
            1,
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            listing,
            "-threads",
            1,
            "-i",
            layer,
            "-filter_complex_threads",
            min(2, job.threads),
            "-filter_complex",
            graph,
            "-map",
            "[composite]",
            "-an",
            "-frames:v",
            duration,
            "-fps_mode",
            "cfr",
            "-r",
            30,
            "-c:v",
            "libx264",
            "-threads",
            max(1, job.threads - 2),
            "-crf",
            18 if preview else 15,
            "-preset",
            "veryfast" if preview else "medium",
            "-g",
            60,
            "-bf",
            2,
            "-color_range",
            "tv",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-video_track_timescale",
            30000,
            dest,
        ]
    )
    info = json.loads(
        run([probe, "-v", "error", "-count_packets", "-show_streams", "-of", "json", dest], capture=True)
    )
    (stream,) = info["streams"]
    require(
        (stream["width"], stream["height"]) == (w, h)
        and stream["avg_frame_rate"] == "30/1"
        and stream["r_frame_rate"] == "30/1"
        and stream["pix_fmt"] == "yuv420p"
        and all(stream.get(prop) == "bt709" for prop in ("color_primaries", "color_space", "color_transfer"))
        and int(stream["nb_read_packets"]) == duration
        and abs(float(stream["duration"]) - duration / 30) < 0.001,
        "Duración, formato o color de edición incorrectos",
    )
