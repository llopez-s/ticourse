"""Parameterized artwork shared by every track. All text stays editable in the VSE."""

from functools import lru_cache
import math
from importlib.metadata import version
from PIL import Image, ImageDraw, ImageFont
from cache import key, require

WHITE, MUTED, CYAN, AMBER = "#f5faff", "#c5d9ec", "#53e9fc", "#ffc467"
DARK, PANEL, LINE = "#0b172a", "#122b43", "#33506a"
FONTS = {"Inter": 490, "Medio": 630, "Fuerte": 775, "Titulo": 825, "Cifras": 615}


def instance(source, weight, dest):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont

    with TTFont(source, recalcTimestamp=False) as font:
        font.flavor = None
        axes = {a.axisTag: weight if a.axisTag == "wght" else a.defaultValue for a in font["fvar"].axes}
        result = instantiateVariableFont(font, axes)
        result.recalcTimestamp = False
        result.save(dest)


def backdrop(path, style="instrument", accent=CYAN):
    """Fixed technical grid and illuminated plinth, rendered only once per style."""
    import numpy as np

    h, w = 1080, 1920
    y, x = np.ogrid[:h, :w]
    q = np.exp(-(((x - 1400) / 585) ** 2) - ((y - 460) / 540) ** 2)
    soft = style == "neutral"
    arr = np.empty((h, w, 3), dtype=np.uint8)
    for i, (base, lift, halo) in enumerate([(9, 6, 6), (19, 13, 53), (40, 10, 59)]):
        arr[:, :, i] = base + (1 - y / h) * lift + q * halo * (0.32 if soft else 1)
    canvas = Image.fromarray(arr)
    d = ImageDraw.Draw(canvas, "RGBA")
    rgb = tuple(bytes.fromhex(accent[1:]))
    if not soft:
        cx, cy = 1395, 490
        for radius, alpha in [(420, 42), (454, 23), (494, 16)]:
            d.arc((cx - radius, cy - radius, cx + radius, cy + radius), 132, 405, (*rgb, alpha), 2)
        for i in range(-47, 49):
            a = math.radians(i * 3 + 270)
            if 35 < a * 180 / math.pi % 360 < 145:
                continue

            def point(r):
                return cx + r * math.cos(a), cy + r * math.sin(a)

            d.line([point(429), point(445 if i % 5 == 0 else 435)], (*rgb, 70 if i % 5 == 0 else 40), 2)
        for x in range(990, 1850, 42):
            for y in range(147, 850, 42):
                if (x - cx) ** 2 + (y - cy) ** 2 < 398**2:
                    d.ellipse((x - 1, y - 1, x + 1, y + 1), (*rgb, 54))
    for x in [90, 1830]:
        for y in [145, 910]:
            d.line((x - 8, y, x + 8, y), (*rgb, 42), 2)
            d.line((x, y - 8, x, y + 8), (*rgb, 42), 2)
    d.polygon([(90, 76), (109, 57), (128, 76), (109, 95)], accent)
    for i in range(3):
        d.line((109 + 7 * i, 61 + i * 7, 94 + i * 7, 76 + i * 7), "#acf6ff", 1)
    d.line((416, 54, 416, 98), "#3c5a71", 2)
    canvas.save(path, compress_level=2)


def shape(path, w, h, color, radius, border, thickness):
    scale = 2 if radius else 1
    out = Image.new("RGBA", (w * scale, h * scale))
    draw = ImageDraw.Draw(out)
    draw.rounded_rectangle(
        (0, 0, out.width - 1, out.height - 1),
        radius=radius * scale,
        fill=color,
        outline=border,
        width=thickness * scale,
    )
    if scale > 1:
        out = out.resize((w, h), Image.Resampling.LANCZOS)
    out.save(path, compress_level=2)


def _icon(path, size, painter):
    """Traveller icon: drawn at 4x, dark outline under a cyan body so it reads on dark and white."""
    k = 4
    out = Image.new("RGBA", (size * k, size * k))
    painter(ImageDraw.Draw(out), size * k, k)
    out.resize((size, size), Image.Resampling.LANCZOS).save(path, compress_level=2)


def packet(path, size=96):
    """Network packet: rounded box with a header stripe."""

    def paint(d, s, k):
        m, t = int(s * 0.08), 3 * k
        box = (m, int(s * 0.16), s - m, int(s * 0.84))
        r = int(s * 0.1)
        d.rounded_rectangle(box, r, fill=WHITE)  # light outer ring: reads on the dark studio
        d.rounded_rectangle((box[0] + 2 * k, box[1] + 2 * k, box[2] - 2 * k, box[3] - 2 * k), r - k, fill=DARK)
        d.rounded_rectangle((box[0] + t + k, box[1] + t + k, box[2] - t - k, box[3] - t - k), r - t, fill=CYAN)
        top, bottom = box[1] + t + k + 1, int(s * 0.42)
        d.rectangle((box[0] + t + k, top, box[2] - t - k, bottom), fill=DARK)
        d.line((box[0] + t + k, bottom + k, box[2] - t - k, bottom + k), fill=WHITE, width=k)
        for i in range(3):
            y = int(s * 0.55) + i * int(s * 0.1)
            d.line((int(s * 0.24), y, int(s * (0.76 if i < 2 else 0.56)), y), fill=DARK, width=2 * k)

    _icon(path, size, paint)


def envelope(path, size=96):
    """Envelope: body with a closed flap."""

    def paint(d, s, k):
        m, t = int(s * 0.06), 3 * k
        box = (m, int(s * 0.2), s - m, int(s * 0.8))
        d.rounded_rectangle(box, int(s * 0.06), fill=WHITE)
        d.rounded_rectangle((box[0] + 2 * k, box[1] + 2 * k, box[2] - 2 * k, box[3] - 2 * k), int(s * 0.05), fill=DARK)
        inner = (box[0] + t + k, box[1] + t + k, box[2] - t - k, box[3] - t - k)
        d.rounded_rectangle(inner, int(s * 0.03), fill=CYAN)
        mid = (s // 2, int(s * 0.55))
        d.line([(inner[0] + k, inner[1] + k), mid, (inner[2] - k, inner[1] + k)], fill=DARK, width=3 * k, joint="curve")
        d.line([(inner[0] + k, inner[3] - k), (int(s * 0.38), int(s * 0.5))], fill=DARK, width=2 * k)
        d.line([(inner[2] - k, inner[3] - k), (int(s * 0.62), int(s * 0.5))], fill=DARK, width=2 * k)

    _icon(path, size, paint)


def arrow(path, length, height, color, thickness, head):
    """Horizontal arrow pointing right, `length` x `height` px, drawn at 4x.
    With head=0 it is the bare shaft that grows; the VSE rotates either to the edge's direction."""
    k = 4
    out = Image.new("RGBA", (length * k, height * k))
    d = ImageDraw.Draw(out)
    mid, half = height * k / 2, thickness * k / 2
    tip, base = length * k - 1, (length - head) * k
    d.rectangle((0, mid - half, base + (k if head else 0), mid + half - 1), fill=color)
    if head:
        d.polygon([(base, 0), (tip, mid), (base, height * k - 1)], fill=color)
    out.resize((length, height), Image.Resampling.LANCZOS).save(path, compress_level=2)


class Artwork:
    def __init__(self, job):
        self.store = job.cache
        self.media = {}
        self.fonts = {}
        self.rev = [self.store.version("graphics.py"), version("Pillow")]
        src = job.engine / "src/fonts"
        for name, weight in FONTS.items():
            family = "JetBrainsMono" if name == "Cifras" else "Inter"
            source = src / (family + "Variable-latin.woff2")
            hit = self.store.artifact(
                "fuente-" + name, ".ttf", [self.store.digest(source), weight, version("fonttools"), self.rev]
            )
            self.fonts[name] = self.media[f"media/fonts/{name}.ttf"] = hit.build(
                lambda dst: instance(source, weight, dst)
            )
        self.media["media/fonts/OFL.txt"] = src / "OFL.txt"

    def texture(self, method, *args):
        uid = method.__name__ + "-" + key(args)[:12]
        rel = f"media/grafica/{uid}.png"
        if rel not in self.media:
            item = self.store.artifact(uid, ".png", [args, self.rev])
            self.media[rel] = item.build(lambda dst: method(dst, *args))
        return rel

    @lru_cache(maxsize=256)
    def face(self, name, size):
        return ImageFont.truetype(str(self.fonts[name]), size)

    def lines(self, text, width, size, minimum, limit, font):
        """Wrap at word boundaries. Reject text that needs illegible scaling."""
        require(text.strip() and len(text) <= 480, "Rótulo vacío o excesivo")
        for pt in range(size, minimum - 1, -1):
            face = self.face(font, pt)
            lines = []
            for part in text.splitlines():
                line = ""
                for word in part.split():
                    attempt = (line + " " + word).strip()
                    if line and face.getlength(attempt) * 1.035 > width:
                        lines.append(line)
                        line = word
                    else:
                        line = attempt
                if line:
                    lines.append(line)
            if len(lines) <= limit and max(face.getlength(line) * 1.035 for line in lines) <= width:
                return pt, lines
        raise ValueError(f"No cabe sin perder legibilidad ({width} px) · {text}")

    def install(self, root):
        for rel, src in self.media.items():
            self.store.install(src, root / rel)
