"""Traveller icons and ink stamps of the 2D layer (design version 2).

They live apart from graphics.py on purpose: every texture of a delivered episode is keyed by that file's
version, so new artwork must not touch it. `REV` takes its place here: raise it when a drawing changes.
"""

from math import cos, radians, sin

from PIL import Image, ImageDraw, ImageFont

from graphics import DARK, WHITE

REV = 2
TONES = {"cyan": "#53e9fc", "amber": "#ffc467", "coral": "#ff6b6b"}  # system, warning, failure
SEAL_SIZE = 54  # px of a stamp's text: a key datum, never under 48
SEAL_PAD, SEAL_EDGE = (30, 16), 6  # room around the text, and the frame's thickness
SEAL_LIMIT = 14  # characters


def _draw(path, size, painter):
    """Drawn at 4x: a white ring and a dark line under the coloured body, so it reads on dark and on white."""
    k = 4
    out = Image.new("RGBA", (size * k, size * k))
    painter(ImageDraw.Draw(out), size * k, k)
    out.resize((size, size), Image.Resampling.LANCZOS).save(path, compress_level=2)


def _layers(d, k, draw, color):
    """The same outline three times: white, dark and the body colour, each one inset further."""
    for inset, fill in ((0, WHITE), (2 * k, DARK), (4 * k, color)):
        draw(inset, fill)


def document(path, size, color, rev=REV):
    """A written sheet with a folded corner."""

    def paint(d, s, k):
        def sheet(i, fill):
            left, top, right, bottom = s * 0.2 + i, s * 0.08 + i, s * 0.8 - i, s * 0.92 - i
            fold = s * 0.2
            d.polygon([(left, top), (right - fold, top), (right, top + fold), (right, bottom), (left, bottom)], fill)

        _layers(d, k, sheet, color)
        d.polygon([(s * 0.6, s * 0.08 + 4 * k), (s * 0.8 - 4 * k, s * 0.28), (s * 0.6, s * 0.28)], DARK)
        for i, width in enumerate((0.36, 0.36, 0.22)):
            y = s * (0.46 + 0.13 * i)
            d.line((s * 0.32, y, s * (0.32 + width), y), DARK, 2 * k)

    _draw(path, size, paint)


def folder(path, size, color, rev=REV):
    """A folder with its tab."""

    def paint(d, s, k):
        def body(i, fill):
            d.rounded_rectangle((s * 0.08 + i, s * 0.2 + i, s * 0.5 - i, s * 0.42), int(s * 0.05), fill)
            d.rounded_rectangle((s * 0.08 + i, s * 0.3 + i, s * 0.92 - i, s * 0.84 - i), int(s * 0.06), fill)

        _layers(d, k, body, color)
        d.line((s * 0.08 + 4 * k, s * 0.44, s * 0.92 - 4 * k, s * 0.44), DARK, 2 * k)
        d.rounded_rectangle((s * 0.36, s * 0.56, s * 0.64, s * 0.68), int(s * 0.03), DARK)

    _draw(path, size, paint)


def key(path, size, color, rev=REV):
    """A key: a ring, a shaft and two teeth."""

    def paint(d, s, k):
        def shape(i, fill):
            d.ellipse((s * 0.06 + i, s * 0.28 + i, s * 0.5 - i, s * 0.72 - i), fill)
            d.rectangle((s * 0.44, s * 0.42 + i, s * 0.94 - i, s * 0.58 - i), fill)
            d.rectangle((s * 0.6 + i, s * 0.5, s * 0.74 - i, s * 0.78 - i), fill)
            d.rectangle((s * 0.8 + i, s * 0.5, s * 0.94 - i, s * 0.72 - i), fill)

        # Narrow teeth: the three insets would eat them, so the body goes over a single dark line.
        # They keep a body down to 44 px (a diagram node draws it at 56).
        for inset, fill in ((0, WHITE), (1.5 * k, DARK), (3 * k, color)):
            shape(inset, fill)
        d.ellipse((s * 0.19, s * 0.41, s * 0.37, s * 0.59), DARK)

    _draw(path, size, paint)


def bell(path, size, color, rev=REV):
    """A notice bell with its clapper."""

    def paint(d, s, k):
        def shape(i, fill):
            d.pieslice((s * 0.2 + i, s * 0.12 + i, s * 0.8 - i, s * 0.98), 180, 360, fill)
            d.rectangle((s * 0.2 + i, s * 0.54, s * 0.8 - i, s * 0.68), fill)
            d.rounded_rectangle((s * 0.1 + i, s * 0.64, s * 0.9 - i, s * 0.78 - i), int(s * 0.05), fill)
            d.ellipse((s * 0.4 + i / 2, s * 0.74, s * 0.6 - i / 2, s * 0.94 - i), fill)
            d.ellipse((s * 0.44 + i / 2, s * 0.04 + i, s * 0.56 - i / 2, s * 0.18), fill)

        _layers(d, k, shape, color)
        d.line((s * 0.14 + 4 * k, s * 0.66, s * 0.86 - 4 * k, s * 0.66), DARK, 2 * k)

    _draw(path, size, paint)


def person(path, size, color, rev=REV):
    """A person: head and shoulders."""

    def paint(d, s, k):
        def shape(i, fill):
            d.ellipse((s * 0.32 + i, s * 0.06 + i, s * 0.68 - i, s * 0.42 - i), fill)
            # Shoulders: half an ellipse closed by a flat base inside the picture, so the base has its outline too.
            rx, ry, base = s * 0.38 - i, s * 0.48 - i, s * 0.94
            arc = [(s * 0.5 + rx * cos(radians(a)), min(base - ry * sin(radians(a)), base - i)) for a in range(0, 181, 3)]
            d.polygon([(s * 0.5 + rx, base - i), *arc, (s * 0.5 - rx, base - i)], fill)

        _layers(d, k, shape, color)

    _draw(path, size, paint)


def shield(path, size, color, rev=REV):
    """A shield with a tick."""

    def paint(d, s, k):
        def shape(i, fill):
            d.polygon(
                [
                    (s * 0.5, s * 0.06 + i),
                    (s * 0.86 - i, s * 0.2 + i * 0.6),
                    (s * 0.86 - i, s * 0.52),
                    (s * 0.5, s * 0.94 - i * 1.3),
                    (s * 0.14 + i, s * 0.52),
                    (s * 0.14 + i, s * 0.2 + i * 0.6),
                ],
                fill,
            )

        _layers(d, k, shape, color)
        d.line([(s * 0.34, s * 0.5), (s * 0.46, s * 0.62), (s * 0.68, s * 0.36)], DARK, 3 * k, joint="curve")

    _draw(path, size, paint)


PAINTERS = {"document": document, "folder": folder, "key": key, "bell": bell, "person": person, "shield": shield}


def seal_box(text_width, tilt):
    """Size of a stamp's image, tilt included, from the width of its text: (w, h)."""
    w = text_width + 2 * (SEAL_PAD[0] + SEAL_EDGE)
    h = SEAL_SIZE * 1.16 + 2 * (SEAL_PAD[1] + SEAL_EDGE)
    c, s = abs(cos(radians(tilt))), abs(sin(radians(tilt)))
    return round(w * c + h * s) + 2, round(w * s + h * c) + 2


def seal(path, text, color, tilt, font, rev=REV):
    """An ink stamp: a double frame and its text in one colour over a dark plate, tilted."""
    k = 3
    face = ImageFont.truetype(font, SEAL_SIZE * k)
    # Measured at the final size, as the board does: the picture has exactly the box the board checked.
    width = ImageFont.truetype(font, SEAL_SIZE).getlength(text)
    w = round((width + 2 * (SEAL_PAD[0] + SEAL_EDGE)) * k)
    h = round((SEAL_SIZE * 1.16 + 2 * (SEAL_PAD[1] + SEAL_EDGE)) * k)
    out = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(out)
    edge = SEAL_EDGE * k
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14 * k, fill=(11, 23, 42, 235), outline=color, width=edge)
    d.rounded_rectangle((edge * 1.7, edge * 1.7, w - 1 - edge * 1.7, h - 1 - edge * 1.7), 8 * k, outline=color, width=k)
    d.text((w / 2, h / 2), text, font=face, fill=color, anchor="mm")
    out = out.rotate(tilt, Image.Resampling.BICUBIC, expand=True)
    size = seal_box(width, tilt)
    out.resize(size, Image.Resampling.LANCZOS).save(path, compress_level=2)
