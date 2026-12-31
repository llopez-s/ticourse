"""Assemble, do not re-encode. A corrected subtitle must not touch video or audio."""

import json
import struct
from cache import atomic, require
from resources import run
from voces import voice_name


def inspect(job, path):
    return json.loads(
        run(
            [job.tools["ffprobe"], "-v", "error", "-show_streams", "-show_chapters", "-of", "json", path],
            capture=True,
        )
    )


def boxes(f, start, end):
    while start <= end - 8:
        f.seek(start)
        size, name = struct.unpack(">I4s", f.read(8))
        header = 8
        if size == 1:
            (size,) = struct.unpack(">Q", f.read(8))
            header = 16
        if size == 0:
            size = end - start
        require(header <= size <= end - start, "Caja MP4 inválida")
        yield name, start + header, start + size
        start += size


def optional_text(temp, probe):
    """Some MOV muxers force the first text track on. Only edit a newly created part file."""
    require(temp.name.endswith(".part.mp4") and not temp.is_symlink(), "El original no se modifica")
    (sub,) = [s for s in probe["streams"] if s["codec_name"] == "mov_text" and s["tags"]["language"] == "spa"]
    require(not sub["disposition"]["forced"], "Subtítulo forzado")
    if not sub["disposition"]["default"]:
        return
    want = int(sub["id"], 0)
    require(sum(int(s["id"], 0) == want for s in probe["streams"]) == 1, "Pistas ambiguas")
    with temp.open("r+b") as f:
        hits = []
        for typ, p, q in boxes(f, 0, temp.stat().st_size):
            if typ != b"moov":
                continue
            for tp, a, b in boxes(f, p, q):
                if tp != b"trak":
                    continue
                for t, start, end in boxes(f, a, b):
                    if t != b"tkhd":
                        continue
                    f.seek(start)
                    fields = f.read(24)
                    ver = fields[0]
                    require(ver in (0, 1), "Versión tkhd desconocida")
                    if struct.unpack_from(">I", fields, 12 if ver == 0 else 20)[0] == want:
                        hits.append((start + 3, fields[3]))
        require(len(hits) == 1 and hits[0][1] & 1 == 1, "No se puede dejar opcional el subtítulo")
        idx, before = hits[0]
        f.seek(idx)
        f.write(bytes([before & 254]))


def escape(text):
    return "".join(("\\" if c in "\\;#=" else "") + c for c in text.replace("\n", " "))


def mux(job, tl, clips, aac, srt, preview=False):
    store = job.cache
    scenes = tl["scenes"]
    title = job.cfg["title"] + (" · Previa" if preview else "")
    meta = [
        ";FFMETADATA1",
        "title=" + escape(title),
        "artist=Alertópolis",
        "genre=Educación",
        "comment=" + escape(f"Locución sintética en español de España · {voice_name(job)} · " + job.cfg["music"]),
    ]
    listing = ["ffconcat version 1.0"]
    for clip, sc in zip(clips, scenes, strict=True):
        # Paths include a user-selected project root. Concat gets only generated names.
        require(clip.resolve().is_relative_to(store.base.resolve()), "Tramo ajeno a la caché")
        local = clip.relative_to(store.base).as_posix()
        listing.extend([f"file '{local}'", f"duration {sc['durationInFrames'] / 30:.9f}"])
        meta.extend(
            [
                "[CHAPTER]",
                "TIMEBASE=1/30",
                "START=" + str(sc["from"]),
                "END=" + str(sc["end"]),
                "title=" + escape(sc["title"]),
            ]
        )
    signature = [
        store.version("mux.py"),
        job.ff_revision,
        meta,
        [store.digest(p) for p in [*clips, aac, srt]],
    ]
    item = store.artifact("prevision" if preview else "master", ".mp4", signature)
    if not item.valid:
        label = "previa" if preview else "master"
        manifest = store.base / (label + "-" + item.key[:16] + ".ffconcat")
        metadata = job.logs / (label + ".ffmeta")
        atomic(metadata, "\n".join(meta) + "\n")
        atomic(manifest, "\n".join(listing) + "\n")
        job.reserve(210)
        run(
            [
                job.tools["ffmpeg"],
                "-nostdin",
                "-hide_banner",
                "-v",
                "error",
                "-y",
                "-f",
                "concat",
                "-safe",
                "1",
                "-i",
                manifest,
                "-i",
                aac,
                "-i",
                srt,
                "-f",
                "ffmetadata",
                "-i",
                metadata,
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-map",
                "2:s:0",
                "-map_metadata",
                "3",
                "-map_chapters",
                "3",
                "-c:v",
                "copy",
                "-c:a",
                "copy",
                "-c:s",
                "mov_text",
                "-disposition:s:0",
                "0",
                "-metadata:s:v:0",
                "language=spa",
                "-metadata:s:v:0",
                "handler_name=" + title,
                "-metadata:s:a:0",
                "language=spa",
                "-metadata:s:a:0",
                "handler_name=Español · Voz y música",
                "-metadata:s:s:0",
                "language=spa",
                "-metadata:s:s:0",
                "handler_name=Español",
                "-metadata:s:s:0",
                "title=Español",
                "-movflags",
                "+faststart",
                "-video_track_timescale",
                "30000",
                "-movie_timescale",
                "240000",
                item.temp,
            ]
        )
        optional_text(item.temp, inspect(job, item.temp))
        probe = inspect(job, item.temp)
        require(len(probe["chapters"]) == len(scenes), "Número de capítulos incorrecto")
        for kind in ["video", "audio", "subtitle"]:
            (stream,) = [s for s in probe["streams"] if s["codec_type"] == kind]
            if kind != "subtitle":
                require(
                    abs(float(stream["duration"]) - tl["durationInFrames"] / 30) < 0.023,
                    "Duración de pista incorrecta",
                )
            else:
                require(stream["disposition"]["default"] == 0, "Subtítulo activado")
            if kind == "video":
                require(int(stream["nb_frames"]) == tl["durationInFrames"], "Falta imagen en la unión")
        item.commit()
    dest = job.home / "previa.mp4" if preview else job.output / (job.cfg["manifest"]["output"] + ".mp4")
    job.cache.install(item.file, dest)
    return dest
