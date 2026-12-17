"""Stillness of a finished video: freeze spans, summary, contact sheet and a timeline band.

Pure Pillow + ffmpeg; no Blender and no frame review wiring (that lives in frames.py).
"""

from pathlib import Path
import re
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

from graphics import AMBER, LINE

# The studio palette has amber and a neutral grey but no coral; this one is defined here.
CORAL = "#ff6b6b"
GREY = LINE
OVER_TEN_S = 10.0
REFERENCE = {"ntp": {"pct": 43, "longest": 14.3}, "campus": {"pct": 94, "longest": 23.2}}


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def _ffmpeg(ffmpeg, *args):
    return subprocess.run([str(ffmpeg), "-hide_banner", *map(str, args)], capture_output=True, text=True, check=False)


def duration(ffmpeg, master):
    """File duration from ffmpeg's own banner, so no ffprobe is needed."""
    text = _ffmpeg(ffmpeg, "-i", master).stderr
    found = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
    if not found:
        raise RuntimeError(f"No se pudo leer la duración de {master}")
    h, m, s = found.groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def freeze_spans(ffmpeg, master):
    """Frozen spans [start, end] in seconds; a freeze open at end-of-file closes at the duration."""
    result = _ffmpeg(
        ffmpeg, "-nostats", "-i", master, "-vf", "fps=10,scale=480:-1,freezedetect=n=0.002:d=3", "-an", "-f", "null", "-"
    )
    if result.returncode != 0:
        raise RuntimeError("FFmpeg no pudo analizar la quietud: " + result.stderr[-400:])
    spans, start = [], None
    for line in result.stderr.splitlines():
        found = re.search(r"freeze_start:\s*([\d.]+)", line)
        if found:
            start = float(found.group(1))
            continue
        found = re.search(r"freeze_end:\s*([\d.]+)", line)
        if found and start is not None:
            spans.append([start, float(found.group(1))])
            start = None
    if start is not None:
        spans.append([start, duration(ffmpeg, master)])
    return spans


def _subtract(spans, exempt):
    """Parts of each span that no exempt span covers."""
    out = []
    for a, b in spans:
        pieces = [[a, b]]
        for x, y in exempt:
            nxt = []
            for p, q in pieces:
                if y <= p or x >= q:
                    nxt.append([p, q])
                    continue
                if x > p:
                    nxt.append([p, x])
                if y < q:
                    nxt.append([y, q])
            pieces = nxt
        out.extend(pieces)
    return out


def _length(spans):
    return sum(b - a for a, b in spans)


def summary(spans, exempt_s, duration_s):
    """Percentages of frozen time without and with the exempt spans, longest span, spans over 10 s."""
    counted = _subtract(spans, exempt_s)
    exempt_len = _length(spans) - _length(counted)
    total = duration_s or 1
    return {
        "pct": round(100 * _length(counted) / total, 1),
        "longest": round(max((b - a for a, b in counted), default=0.0), 1),
        "exemptPct": round(100 * exempt_len / total, 1),
        "overTen": [s for s in counted if s[1] - s[0] > OVER_TEN_S],
    }


def band(spans, exempt, duration_s, dest, width=1600, height=40):
    """PNG timeline: amber frozen, grey exempt, coral frozen over 10 s."""
    image = Image.new("RGB", (width, height), hex_rgb("#0b172a"))
    draw = ImageDraw.Draw(image)
    scale = width / (duration_s or 1)

    def paint(items, colour):
        for a, b in items:
            x0, x1 = int(a * scale), max(int(b * scale), int(a * scale) + 1)
            draw.rectangle([x0, 0, min(x1, width) - 1, height - 1], fill=hex_rgb(colour))

    counted = _subtract(spans, exempt)
    paint([s for s in counted if s[1] - s[0] <= OVER_TEN_S], AMBER)
    paint(exempt, GREY)
    paint([s for s in counted if s[1] - s[0] > OVER_TEN_S], CORAL)
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    image.save(dest)
    return str(dest)


def exempt_spans(specs, tl, fps=30):
    """Exempt spans in seconds: each question from `from` to `answerAt`, and beats flagged `still`."""
    spans = []
    for score, source in zip(specs["scenes"], tl["scenes"], strict=True):
        base = source["from"]
        for q in score.get("questions", []):
            spans.append([(base + q["from"]) / fps, (base + q["answerAt"]) / fps])
            if q.get("still"):  # reveal.still: the explanation is a chosen still too
                spans.append([(base + q["answerAt"]) / fps, (base + q["end"]) / fps])
        for beat in score.get("beats", []):
            if beat.get("still"):
                spans.append([(base + beat["a"]) / fps, (base + beat["b"]) / fps])
    return sorted(spans)


def chapters(tl, fps=30):
    return [(source["from"] / fps, source["title"]) for source in tl["scenes"]]


def compositions(specs):
    """Distinct `layout` values used anywhere in the montage; 1 when none is declared."""
    seen = set()
    for score in specs["scenes"]:
        for row in [score, *score.get("beats", []), *score.get("items", [])]:
            if row.get("layout"):
                seen.add(row["layout"])
    return max(1, len(seen))


def report(ffmpeg, master, tl, specs, folder, version=2):
    """Measure the master and write the band and contact sheet into `folder`.

    Stillness is only a warning: any failure comes back as `error` with `pending` false.
    A version 1 master is measured too, but only informs: it is never pending (it had no directed motion).
    Paths are relative to the folder's parent (the review logs).
    """
    folder = Path(folder)
    try:
        total = duration(ffmpeg, master)
        spans = freeze_spans(ffmpeg, master)
        exempt = exempt_spans(specs, tl)
        found = summary(spans, exempt, total)
        band(spans, exempt, total, folder / "banda.png")
        contact_sheet(ffmpeg, master, folder / "hoja.jpg", chapters=chapters(tl))
    except Exception as error:  # noqa: BLE001 - a measurement must never stop the review
        return {"error": str(error)[:400], "pending": False, "reference": REFERENCE}
    return {
        "summary": found,
        "spans": spans,
        "exempt": exempt,
        "reference": REFERENCE,
        "compositions": compositions(specs),
        "duration": round(total, 3),
        "band": f"{folder.name}/banda.png",
        "sheet": f"{folder.name}/hoja.jpg",
        "pending": version >= 2 and bool(found["overTen"]),
        "informative": version < 2,
    }


def _stamp(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def contact_sheet(ffmpeg, master, dest, every_s=15, chapters=None, columns=4):
    """JPEG grid of 480 px frames, one every `every_s`, labelled with time and chapter."""
    chapters = sorted(chapters or [])
    total = duration(ffmpeg, master)
    times = [i * every_s for i in range(int(total // every_s) + 1) if i * every_s < total] or [0]
    font = ImageFont.load_default()
    with tempfile.TemporaryDirectory() as root:
        tiles = []
        for i, t in enumerate(times):
            path = Path(root) / f"f{i}.png"
            _ffmpeg(ffmpeg, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", master, "-frames:v", 1,
                    "-vf", "scale=480:-1", path)
            if path.exists():
                tiles.append((t, Image.open(path).convert("RGB")))
        if not tiles:
            raise RuntimeError("No se pudo extraer ningún fotograma")
        w, h = tiles[0][1].size
        label = 34
        rows = -(-len(tiles) // columns)
        sheet = Image.new("RGB", (columns * w, rows * (h + label)), hex_rgb("#0b172a"))
        draw = ImageDraw.Draw(sheet)
        for i, (t, tile) in enumerate(tiles):
            x, y = (i % columns) * w, (i // columns) * (h + label)
            sheet.paste(tile, (x, y + label))
            title = next((name for start, name in reversed(chapters) if start <= t), "")
            draw.text((x + 6, y + 4), f"{_stamp(t)}  {title}"[:70], fill=hex_rgb("#f5faff"), font=font)
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(dest, "JPEG", quality=85)
    return str(dest)
