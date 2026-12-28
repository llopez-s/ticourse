"""Version 3 finish: a wide place for the model, a compact text column, balanced lines and a backdrop that follows.

Only designs that declare version 3 use it, so an episode already delivered mounts exactly as before.
`layout` imports this module; what it needs from there is passed in or imported inside the functions.
"""

import math
import re

from PIL import Image, ImageDraw

from cache import require
from graphics import AMBER, CYAN, LINE, MUTED, WHITE
from keys import ease

REV = 1  # raise it when the drawing of the backdrop changes (as icons.REV)

# The wide compositions: the model takes six tenths of the picture and the text keeps its own column.
WIDE = ("amplia", "amplia-izquierda")  # the model on the right, or on the left
STAGES = {"amplia": (720, 112, 1880, 866), "amplia-izquierda": (40, 112, 1200, 866)}
FIT = 0.95  # a wide model starts below its native size, so that the slow push still has room
INSET = (20, 14)  # and inside its stage, for the same reason

# Text column of each composition: x, width, headline (size, minimum, lines) and detail (size, minimum, lines).
COLUMNS = {
    "lateral": (110, 807, (90, 48, 3), (49, 40, 3)),
    "amplia": (110, 580, (76, 48, 3), (42, 36, 5)),
    "amplia-izquierda": (1250, 580, (76, 48, 3), (42, 36, 5)),
}
EYEBROW = 213  # the eyebrow never moves, so it does not jump from one step to the next
MIDDLE, TOP, BOTTOM = 492, 272, 862  # the headline and its detail are centred here, below the eyebrow
CAPTION = 192  # the short headline over a model at the centre: clear of its top edge
GAP, RULE = 36, 7  # from the headline to the rule, and from the rule to the detail

QUIZ_DROP = 24  # px the question goes down, away from the brand
ANSWER_DROP = 110  # and the answer column at most, to share its axis with the model

# Words that never close a line: they belong to the next one.
WEAK = set(
    "a al ante con de del desde e el en entre es ha han hasta la las le les lo los más me mi muy ni no nos o os para "
    "pero por que se según ser si sin sobre son su sus tan te tu u un una unas unos y ya".split()
)
SHORT_END = 0.38  # share of the width under which the last line of a paragraph looks orphaned
CODE = re.compile(r"[«(¿¡\"']*[A-Z]{0,3}\d")  # «L3», «28.3»: never at the start of a line, away from the word it completes

TINTS = ((6, 53, 59), (24, 40, 74), (8, 58, 45), (38, 33, 68))  # halo of each chapter, in turn
CENTRES = {"lateral": (1395, 488), "amplia": (1300, 489), "amplia-izquierda": (620, 489)}
FRONT = (960, 505)  # protagonista, doble, diagrama and datos
NEUTRAL = "neutral"
CROSS = 10  # frames of the change of backdrop, as long as the labels take to come in


def balance(words, measure, width, count, title):
    """The best way to break `words` in `count` lines: even in a title, full but without an orphan in a paragraph,
    and never after a weak word if it can be avoided. None if no way fits."""
    n = len(words)
    sizes = {}

    def size(i, j):
        if (i, j) not in sizes:
            sizes[i, j] = measure(" ".join(words[i:j])) * 1.035
        return sizes[i, j]

    ideal = min(width, size(0, n) / count * 1.04) if title else width

    def cost(i, j):
        w = size(i, j)
        if w > width:
            return None
        last = j == n
        bad = ((ideal - w) / width) ** 2 if title or not last else 0
        if last and not title and w < SHORT_END * width:
            bad += 0.6 + (SHORT_END - w / width)
        if last and j - i == 1 and n > 2 and len(words[i]) < 9:
            bad += 0.25
        if not last and words[j - 1].lower().strip("«»¿¡(\"'") in WEAK:
            bad += 0.12
        if not last and CODE.match(words[j]):
            bad += 0.3
        return bad

    best = {(0, 0): (0, None)}
    for line in range(1, count + 1):
        for j in range(line, n + 1):
            options = []
            for i in range(line - 1, j):
                if (line - 1, i) in best:
                    extra = cost(i, j)
                    if extra is not None:
                        options.append((best[line - 1, i][0] + extra, i))
            if options:
                best[line, j] = min(options)
    if (count, n) not in best:
        return None
    cuts, j = [], n
    for line in range(count, 0, -1):
        i = best[line, j][1]
        cuts.append(" ".join(words[i:j]))
        j = i
    return cuts[::-1]


def rebreak(art, text, labels, pt, width, font):
    """The lines of a label at the size already chosen for it. Lines that the author broke stay as they are."""
    if len(labels) < 2 or "\n" in text:
        return labels
    measure = art.face(font, pt).getlength
    return balance(text.split(), measure, width, len(labels), font in ("Titulo", "Fuerte")) or labels


def eyebrow(art, label, pt, width):
    """An eyebrow that needs two lines breaks at its dot, and the dot goes: never a line that starts with «·»."""
    face = art.face("Cifras", pt)
    parts = [" ".join(part.split()) for part in label.split("·")]
    if face.getlength(" ".join(label.split())) * 1.035 <= width or len(parts) != 2:
        return label
    fits = all(face.getlength(part) * 1.035 <= width for part in parts)
    return "\n".join(parts) if fits else label


def together(art, headline, pt, width, lines, limit, room=BOTTOM - TOP):
    """The headline with its breaks written when a line would start with a code away from its word («MEDIA / L3»):
    one more line, if that keeps them together and fits in `room`. Otherwise, the headline as it is."""
    if "\n" in headline or len(lines) < 2:
        return headline, lines
    measure = art.face("Titulo", pt).getlength
    for count in range(len(lines), max(limit, len(lines)) + 2):
        if count > len(lines) and height(pt, count) > room:
            break
        found = balance(headline.split(), measure, width, count, True)
        if found and not any(CODE.match(line) for line in found[1:]):
            return ("\n".join(found), found) if count > len(lines) else (headline, lines)
    return headline, lines


def height(pt, count):
    """Height of a label of `count` lines, as Board.text lays it out."""
    return (count - 1) * pt * 1.15 + pt * 1.04


def column(board, a, b, layout, label, headline, detail, tone=CYAN, ink=MUTED, exam=False):
    """The text of a step: the eyebrow stays put, and headline, rule and detail make one block, centred."""
    x, width, (size, least, limit), (small, low, rows) = COLUMNS[layout]
    board.rect(a, b, x, EYEBROW - 3, 42, 6, tone, r=3)
    wide = layout == "lateral"
    if not wide:
        label = eyebrow(board.art, label, 34, width - 66)
    board.text(a, b, x + 66, EYEBROW, label, 37 if wide else 34, 736 if wide else width - 66, tone, "Cifras",
               lines=1 if wide else 2)  # fmt: skip
    if exam:
        size, small = 74, 48
    pt, lines = board.art.lines(headline, width, size, least, limit, "Titulo")
    under = GAP + RULE
    if detail:
        dpt, dlines = board.art.lines(detail, width, small, low, rows, "Medio")
        under += GAP + height(dpt, len(dlines))
    headline, lines = together(board.art, headline, pt, width, lines, limit, BOTTOM - TOP - under)
    high = height(pt, len(lines))
    total = high + under
    top = max(TOP, MIDDLE - total / 2)
    require(top + total <= BOTTOM, "El texto no cabe en su columna · " + headline)
    board.text(a, b, x - (5 if wide else 2), round(top + high / 2), headline, pt, width, WHITE, "Titulo", lines=max(limit, len(lines)),
               minimum=pt, key=True, fade=5)  # fmt: skip
    rule = round(top + high + GAP)
    board.rect(a, b, x + 1, rule, 240 if exam else 203 if wide else 150, RULE, AMBER if exam else tone, r=3, grow=11 if exam else 9)
    if detail:
        board.text(a, b, x, round(rule + RULE + GAP + height(dpt, len(dlines)) / 2), detail, dpt, width, ink, "Medio",
                   lines=rows, minimum=dpt, fade=6)  # fmt: skip


def backdrop(path, centre, tint, neutral, track=True, rev=REV):
    """Night blue with a halo and an instrument ring behind the model, wherever the composition puts it.
    It carries the track of the progress bar, so that a change of backdrop never dims it."""
    import numpy as np

    h, w = 1080, 1920
    cx, cy = centre
    y, x = np.ogrid[:h, :w]
    q = np.exp(-(((x - cx) / 620) ** 2) - ((y - cy + 20) / 520) ** 2)
    edge = 1 - 0.22 * (((x - w / 2) / (w / 2)) ** 2 * ((y - h / 2) / (h / 2)) ** 2)
    arr = np.empty((h, w, 3), dtype=np.uint8)
    grain = np.random.default_rng(7).random((h, w)) - 0.5  # dither: a wide soft halo shows bands without it
    for i, (base, lift) in enumerate([(9, 6), (19, 13), (40, 10)]):
        light = (base + (1 - y / h) * lift) * edge + q * tint[i] * (0.3 if neutral else 1)
        arr[:, :, i] = np.clip(light + grain + 0.5, 0, 255)
    canvas = Image.fromarray(arr)
    d = ImageDraw.Draw(canvas, "RGBA")
    rgb = tuple(bytes.fromhex(CYAN[1:]))
    if not neutral:
        for radius, alpha in [(420, 34), (454, 19), (494, 13)]:
            d.arc((cx - radius, cy - radius, cx + radius, cy + radius), 132, 405, (*rgb, alpha), 2)
        for i in range(-47, 49):
            turn = i * 3 + 270
            if 35 < turn % 360 < 145:
                continue
            c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
            long = 445 if i % 5 == 0 else 435
            d.line([(cx + 429 * c, cy + 429 * s), (cx + long * c, cy + long * s)], (*rgb, 56 if i % 5 == 0 else 32), 2)
    for u in [90, 1830]:
        for v in [145, 910]:
            d.line((u - 8, v, u + 8, v), (*rgb, 42), 2)
            d.line((u, v - 8, u, v + 8), (*rgb, 42), 2)
    d.polygon([(90, 76), (109, 57), (128, 76), (109, 95)], CYAN)
    for i in range(3):
        d.line((109 + 7 * i, 61 + i * 7, 94 + i * 7, 76 + i * 7), "#acf6ff", 1)
    d.line((416, 54, 416, 98), "#3c5a71", 2)
    if track:
        d.rectangle((0, 1073, w, h), LINE)
    canvas.save(path, compress_level=2)


def scenery(board, spans, chapter, track=True):
    """Lay the backdrop of a scene. `spans` is [(from, to, composition)], with `neutral` for a question.
    The old one fades out over the new one, except into a question, where nothing may move."""
    merged = []
    for a, b, where in spans:
        place = NEUTRAL if where == NEUTRAL else CENTRES.get(where, FRONT)
        if merged and merged[-1][2] == place:
            merged[-1][1] = b
        else:
            merged.append([a, b, place])
    before = None
    for a, b, place in merged:
        path = board.art.texture(
            backdrop, FRONT if place == NEUTRAL else place, TINTS[chapter % len(TINTS)], place == NEUTRAL, track, REV
        )
        board.put("image", a, b, 960, 540, 5, "Fondo", path=path)
        if before and place != NEUTRAL and b - a > CROSS:
            keys = [[a + i, 960, 540, 1, round(1 - ease((i + 1) / (CROSS + 1)), 4)] for i in range(CROSS)]
            board.put("image", a, a + CROSS, 960, 540, 6, "Fondo anterior", path=before, keys=keys)
        before = path
