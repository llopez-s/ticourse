"""Local study player. No server, network or file access outside the delivery."""

import base64
import html
import json
import re
from cache import HERE, atomic
from zipfile import ZIP_STORED, ZipFile
from layout import TRACKS


def viewer(job, tl):
    slug = job.cfg["manifest"]["output"]
    from messages import transcript_rows

    data = dict(
        parts=[[s["from"], s["title"]] for s in tl["scenes"]],
        transcript=transcript_rows(tl),
        questions=[
            dict(
                start=q["count"],
                reveal=tl["cues"][q["revealAt"]],
                scenario=q.get("scenario"),
                q=q["q"],
                options=q["options"],
                answer=q["answer"],
                why=q["why"],
            )
            for q in tl["questions"]
        ],
        cc=len(tl["captions"]),
        n=tl["durationInFrames"],
    )
    count = len(data["questions"])
    title = job.cfg["title"]
    first, _, last = title.rpartition(" ")
    tags = {
        "TITLE": html.escape(title),
        "HEADING": html.escape(first) + " <em>" + html.escape(last) + "</em>",
        "LESSON": html.escape(job.cfg["manifest"].get("lesson", job.slug).upper()),
        "TRACK": html.escape(TRACKS[job.cfg["manifest"]["track"]]),
        "VIDEO": slug + ".mp4",
        "POSTER": slug + "-poster.png",
        "HIDE": "" if count else "hidden",
        "WEBVTT": base64.b64encode((job.output / (slug + "-captions.vtt")).read_bytes()).decode(),
        "DATA": json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"),
        "QUESTIONS": str(count) + (" pregunta" if count == 1 else " preguntas"),
        "LABEL": ("Piloto" if job.scope == "piloto" else "Episodio") + " local · 1080p",
        "EXTRA": f'<a href="{slug}-captions.vtt" download>Subtítulos VTT</a><a href="{slug}-transcript.txt" download>Texto completo</a>',
        "NOTICE": html.escape(job.cfg["notice"]),
    }
    source = (HERE / "viewer.html").read_text("utf-8")
    page = re.sub(r"%%([A-Z]+)%%", lambda m: tags[m[1]], source)
    dest = job.output / (slug + ".html")
    if not dest.is_file() or dest.read_text("utf-8") != page:
        atomic(dest, page)
    # Store pre-compressed A/V without an extra compression pass. Never package private prompts or raw takes.
    files = [
        job.output / (slug + ext)
        for ext in (".html", ".mp4", "-poster.png", "-transcript.txt", "-captions.vtt", "-captions.srt")
    ]
    fingerprints = {p.name: job.cache.digest(p) for p in files}
    package = job.cache.artifact("visor", ".zip", [job.cache.version("viewer.py"), fingerprints])
    if not package.valid:
        job.reserve(120, sum(p.stat().st_size for p in files) // (1024**2) * 3)
        with ZipFile(package.temp, "w", compression=ZIP_STORED) as archive:
            for path in files:
                archive.write(path, path.name)
            archive.writestr("huellas.json", json.dumps(fingerprints, ensure_ascii=False, indent=2))
        package.commit()
    study = job.output / (slug + "-estudio.zip")
    job.cache.install(package.file, study)
    return study, fingerprints
