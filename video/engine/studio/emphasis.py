"""Version 2 text with intent: how labels enter, rows on their words, and marks over the key words.

A beat may carry `emphasis` (up to two marks over words of its own labels), `enter` (how its labels come in)
and `rowCues` (each row of `steps` or `times` on its word). `bind` checks what the beat says by itself and
resolves the words; `place` draws the marks once the labels have their final keys, and checks what depends
on the finished board: where the words are, whether they are on screen and how long the mark can be read.
"""

import re
from math import cos, hypot, pi, sin

from PIL import Image, ImageDraw, ImageFont

from cache import require
from graphics import AMBER, CYAN, DARK
from keys import ease, sample

REV = 1  # raise it when a drawing of this module changes (as icons.REV)
CORAL = "#ff6b6b"  # failure, as in icons.TONES
FRAMES = {"subraya": 10, "tacha": 10, "marca": 10, "recuadra": 14}  # frames each mark takes to be drawn
MARKS_PER_BEAT = 2
FIELDS = {"text", "as", "word"}
HOLD = 15  # a finished mark stays at least this long before it leaves
OUT = 7  # fade out with the beat, as Board.exit

ENTERS = ("sube", "lado", "escalonada")
SIDE = 32  # px of the `lado` entrance, from the left
STAGGER = 4  # frames between two lines of `escalonada`
ROW_STYLES = ("steps", "times")
ROW_LIMIT = 3
ROW_MIN = 30  # a row on screen for less than a second cannot be read

UNDER, OVER = 11, 90  # layers: below the labels (30 on), and over every label

# Heights around the baseline, in font sizes. Blender centres a line of text so that its baseline falls 0.35 of
# the size under the row's y (measured on delivered frames, within 1-2 px).
BASELINE = 0.35
ASCENT, DESCENT = 0.76, 0.22  # room of a line of text without accented capitals
LOW, MIDDLE = 0.23, -0.27  # centre of the underline and of the strike
STROKE = 0.07


def bind(beat, resolve):
    """Check the three fields and resolve their words: `emphasisTimed` (frames, in order) and `rowFrames`."""
    if not any(beat.get(f) for f in ("emphasis", "enter", "rowCues")):
        return beat
    try:
        return bound(beat, resolve)
    except ValueError as error:
        raise ValueError(f"{error} · paso «{beat.get('big')}»") from error


def bound(beat, resolve):
    data = dict(beat)

    def spoken(word, what):
        require(isinstance(word, str) and word.strip(), "Falta la palabra · " + what)
        require(beat.get("at"), "Falta la marca «at» del paso · " + what)
        return resolve(word)

    marks = beat.get("emphasis")
    if marks:
        require(
            isinstance(marks, list) and all(isinstance(m, dict) for m in marks),
            "emphasis es una lista de énfasis, cada uno con text, as y word",
        )
        require(len(marks) <= MARKS_PER_BEAT, f"Como mucho {MARKS_PER_BEAT} énfasis por paso")
        timed = []
        for mark in marks:
            text = mark.get("text")
            require(isinstance(text, str) and text.strip(), "Un énfasis necesita su texto")
            odd = sorted(set(mark) - FIELDS)
            require(not odd, f"Campo de énfasis desconocido · {', '.join(odd)} · {text}")
            require(
                isinstance(mark.get("as"), str) and mark["as"] in FRAMES,
                f"Énfasis desconocido · {mark.get('as')} · usa {', '.join(FRAMES)}",
            )
            timed.append(spoken(mark.get("word"), "énfasis " + text))
        data["emphasisTimed"] = timed
    enter = beat.get("enter")
    if enter:
        require(isinstance(enter, str) and enter in ENTERS, f"Entrada desconocida · {enter} · usa {', '.join(ENTERS)}")
        require(not beat.get("still"), "Un paso con still no mueve sus rótulos · quita enter")
    cues = beat.get("rowCues")
    if cues:
        require(beat.get("style") in ROW_STYLES, "rowCues solo vale con el estilo steps o times")
        require(isinstance(cues, dict), 'rowCues va por fila: {"1": "palabra", "2": "palabra"}')
        frames = {}
        for row, word in cues.items():
            require(str(row) in ("1", "2", "3"), f"Fila desconocida · {row} · usa de 1 a {ROW_LIMIT}")
            frames[int(row)] = spoken(word, f"fila {row}")
        data["rowFrames"] = frames = dict(sorted(frames.items()))
        order = list(frames.items())
        for (upper, f0), (lower, f1) in zip(order, order[1:]):
            require(f0 <= f1, f"La fila {lower} entra antes que la {upper}")
        if beat.get("rows"):
            check_rows(frames, len(beat["rows"]))
    return data


def check_rows(frames, count):
    """Every cued row exists, and the rows after a cued one have their word too: without it, a row is there
    from the start of the beat."""
    require(max(frames) <= count, f"La fila {max(frames)} no existe · el paso muestra {count}")
    missing = [i for i in range(min(frames), count + 1) if i not in frames]
    require(not missing, f"Falta la palabra de la fila {missing[0] if missing else ''} · entraría antes que la anterior")


def entrance(board, index, mode, order, frames, dy):
    """The entrance of one label of a beat. `order` counts the rows drawn before it, images included."""
    if mode in (None, "sube"):
        board.slide(index, frames, dy)
        return
    row = board.items[index]
    a = row["a"]
    delay = STAGGER * lines_before(board, index, order) if mode == "escalonada" else 0
    # The final check reads each label on its middle frame: by then it is in place.
    require(a + delay + frames < row["b"] - OUT - 1 and 2 * (delay + frames) <= row["b"] - a, f"El paso es corto para la entrada {mode} · {row['text']}")
    if mode == "lado":
        x, y, scale, _ = sample(row, a)
        left, right = row["box"][0], row["box"][2]
        room = [d for d in (-SIDE, SIDE) if 40 <= left + d and right + d <= 1880]
        require(room, "Sin sitio para la entrada de lado · " + row["text"])
        row["fade"] = 0
        board.keyed(index, [[a, x + room[0], y, scale, 0], [a + frames, x, y, scale, 1]])
    else:
        board.slide(index, frames, dy)
        (_, *first), (_, *last) = row["keys"]
        if delay:
            row["keys"] = [[a, *first], [a + delay, *first], [a + delay + frames, *last]]
    if badge(board, index):
        # The disc of a row number comes in with its figure, never empty before it.
        board.keyed(index - 1, [[f, x, y, 1, alpha] for f, x, y, _, alpha in row["keys"]])


def badge(board, index):
    """True if the row is the figure inside a disc (Board.index): the disc is the image just before it."""
    if not index:
        return False
    disc, row = board.items[index - 1], board.items[index]
    spot = ("x", "y", "a", "b")
    return disc["kind"] == "image" and not disc.get("grow") and [disc[k] for k in spot] == [row[k] for k in spot]


def lines_before(board, index, order):
    """How many lines come in before this one at the same moment. A row's figure enters with its text."""
    a = board.items[index]["a"]
    count = 0
    for i in range(index - order, index):
        row = board.items[i]
        entered = row["kind"] == "text" and row["a"] == a and row.get("keys") and row["keys"][0][4] == 0
        count += bool(entered and not badge(board, i))
    return count


def place(board, directed):
    """Draw the marks of every beat, over labels that already have their entrance and exit."""
    shown = {}  # style -> beats with it so far: `steps` and `times` add up their rows
    for d in directed:
        data = d["data"]
        style = data.get("style")
        shown[style] = shown.get(style, 0) + 1
        try:
            require(
                "rows" in d or not any(data.get(f) for f in ("emphasis", "enter", "rowCues")),
                "La respuesta no admite emphasis, enter ni rowCues",
            )
            if data.get("rowFrames"):
                check_rows(data["rowFrames"], len(data.get("rows") or ()) or shown[style])
                for i, f in data["rowFrames"].items():
                    require(d["a"] <= f < d["b"], f"Palabra fuera del paso · fila {i} · {data['rowCues'].get(str(i))}")
                    require(d["b"] - f >= ROW_MIN, f"La fila {i} entra sin tiempo para leerse")
            taken = []
            for mark, at in zip(data.get("emphasis") or (), data.get("emphasisTimed") or (), strict=True):
                draw(board, d, mark, at, taken)
        except ValueError as error:
            where = f"paso «{data['big']}»" if data.get("big") else "respuesta"
            raise ValueError(f"{error} · {where}") from error


def whole_words(text, line):
    """Offsets where `text` stands in `line` as whole words: next to it only punctuation, up to the next space."""
    found = []
    for hit in re.finditer("(?=" + re.escape(text) + ")", line):
        i, j = hit.start(), hit.start() + len(text)
        around = line[:i].rpartition(" ")[2] + line[j:].partition(" ")[0]
        if not any(c.isalnum() for c in around):
            found.append(i)
    return found


def labels_of(board, span):
    """The labels of a beat, each one as the indexes of its lines. The figures of a counter are left out:
    they change under the mark."""
    labels = []
    for i in range(*span):
        row = board.items[i]
        if row["kind"] != "text" or row["role"].startswith("tally"):
            continue
        if row["role"].endswith("-line") and labels:
            labels[-1].append(i)
        else:
            labels.append([i])
    return labels


def find(board, span, text):
    """(row index, offset, lines of its label) of the only place with these words, all on one line."""
    hits, whole, cut = [], 0, False
    for lines in labels_of(board, span):
        hits += [(i, k, lines) for i in lines for k in whole_words(text, board.items[i]["text"])]
        joined = " ".join(board.items[i]["text"] for i in lines)
        whole += len(whole_words(text, joined))
        cut = cut or text in joined
    require(whole or not cut, "El énfasis corta una palabra · " + text)
    require(whole, "El texto del énfasis no está en los rótulos del paso · " + text)
    require(whole == 1, f"El texto del énfasis aparece {whole} veces en el paso · {text}")
    require(hits, "El texto del énfasis queda partido en dos líneas · " + text)
    return hits[0]


def width_of(board, row, text):
    """Width of a text as Blender sets it: Inter with its exact advances, the figures with whole pixels.
    Pillow rounds both at the final size, up to 18 px off at the end of a long line."""
    if row["font"] == "Cifras":
        return board.art.face(row["font"], row["size"]).getlength(text)
    return board.art.face(row["font"], 1000).getlength(text) * row["size"] / 1000


def spot(board, row, k, text):
    """(left, right, baseline) on screen of the words at offset k, with the label at rest."""
    line = row["text"]
    start = row["x"] - {"LEFT": 0, "RIGHT": 1, "CENTER": 0.5}[row["align"]] * width_of(board, row, line)
    return (
        start + width_of(board, row, line[:k]),
        start + width_of(board, row, line[: k + len(text)]),
        row["y"] + BASELINE * row["size"],
    )


def settled(row):
    """First frame on which the label is whole and at rest: from there to its exit it never moves."""
    keys = row.get("keys")
    if not keys:
        return row["a"] + min(row.get("fade") or 0, row["b"] - row["a"] - 1)
    return next((k[0] for k in keys if k[1:3] == [row["x"], row["y"]] and k[4] == 1), row["a"])


def cut_at_end(row, out):
    """True if layout.bridge turned the label's fade out into a cut, so that the screen never goes empty."""
    return [k[0] for k in (row.get("keys") or [])[-2:]] == [out, row["b"] - 1] and row["keys"][-1][4] == 1


def even(lo, hi):
    """Whole pixels around a span, an even number of them: the picture then lands on whole pixels."""
    lo, hi = round(lo), round(hi)
    return lo, hi + (hi - lo) % 2


def draw(board, d, mark, at, taken):
    """One mark: a few strips while it is drawn, and one with the finished mark until the beat ends."""
    from layout import contrast, overlaps  # lazy: layout imports this module

    text, kind = " ".join(mark["text"].split()), mark["as"]
    a, b = d["a"], d["b"]
    require(a <= at < b, "Palabra fuera del paso · " + mark["word"])
    i, k, own = find(board, d["rows"], text)
    row = board.items[i]
    size, line = row["size"], row["text"]
    require(row["a"] <= at, "El énfasis llega antes que su rótulo · " + text)
    # A word said while its label is still coming in waits for it: a third of a second in `sube`.
    start, frames = max(at, settled(row)), FRAMES[kind]
    # The mark leaves as its label does: on the frames of Board.exit, or by a cut.
    out = b - 1 - OUT if b < board.duration else b
    fades = out < b and not cut_at_end(row, out)
    require(start + frames + HOLD <= out, "Énfasis sin tiempo antes de acabar el paso · " + text)

    j = k + len(text)
    if kind in ("marca", "recuadra"):
        # The box also takes the punctuation stuck to the words: its edge would cut it.
        k -= len(line[:k].rpartition(" ")[2])
        j += len(line[j:].partition(" ")[0])
    left, right, base = spot(board, row, k, line[k:j])
    if kind in ("subraya", "tacha"):
        thick = 2 * max(2, round(size * STROKE / 2))
        x0, x1 = even(left, right)
        y0 = round(base + (LOW if kind == "subraya" else MIDDLE) * size - thick / 2)
        y1 = y0 + thick
    else:
        alone = k == 0 and j == len(line)
        side = size * 0.18 if alone else width_of(board, row, " ") / 2  # as far from the next word as from its own
        ink = board.art.face(row["font"], 1000).getbbox(line[k:j], anchor="ls")
        x0, x1 = even(left - side, right + side)
        bottom = DESCENT + (0.04 if kind == "marca" else 0.08)  # the frame's own stroke needs a bit more
        y0, y1 = even(base - (max(ASCENT, -ink[1] / 1000) + 0.08) * size, base + bottom * size)
    box = [x0, y0, x1, y1]
    require(40 <= x0 and x1 <= 1880 and 24 <= y0 and y1 <= 870, "El énfasis se sale de la pantalla · " + text)
    for other, words in taken:
        require(not overlaps(box, other), f"Se pisan dos énfasis · {text} · {words}")
    taken.append((box, text))
    for n, item in enumerate(board.items):
        if item["kind"] == "text" and n not in own and item["a"] < b and item["b"] > start:
            require(not overlaps(box, item["box"]), f"El énfasis pisa otro rótulo · {text} · {item['text']}")

    w, h = x1 - x0, y1 - y0
    x, y = x0 + w / 2, y0 + h / 2
    accent = AMBER if d["data"].get("style") == "warning" else CYAN

    def put(lo, hi, path, **cfg):
        board.put("image", lo, hi, x, y, UNDER, "Énfasis · " + text, path=path, role="emphasis", width=w, **cfg)
        if kind in ("tacha", "marca"):
            lift(board)

    full = start + frames
    if kind in ("subraya", "tacha"):
        path = board.art.texture(bar, w, h, accent if kind == "subraya" else CORAL, REV)
        put(start, full, path, grow=frames - 1)
    else:
        if kind == "marca":
            require(contrast(DARK, AMBER) >= 4.5, "Contraste insuficiente · " + text)
            font = str(board.art.fonts[row["font"]])
            painter = (plate, line[k:j], w, h, round(left - x0, 2), round(base - y0, 2), size, font)
        else:
            painter = (frame, w, h, accent, max(3, round(size * 0.05)), round(size * 0.14))
        for step in range(1, frames):
            path = board.art.texture(*painter, round(ease(step / frames), 4), REV)
            put(start + step - 1, start + step, path)
        full -= 1
        path = board.art.texture(*painter, 1, REV)
    put(full, b, path, **({"keys": [[out, x, y, 1, 1], [b - 1, x, y, 1, 0]]} if fades else {}))


def lift(board):
    """Move the last image over every label. Board.put keeps images under channel 30, below the text."""
    row = board.items[-1]
    busy = {r["ch"] for r in board.items[:-1] if r["a"] < row["b"] and r["b"] > row["a"]}
    row["ch"] = next(ch for ch in range(OVER, 128) if ch not in busy)


def bar(path, w, h, color, rev=REV):
    """A line with round ends."""
    k = 4
    out = Image.new("RGBA", (w * k, h * k))
    ImageDraw.Draw(out).rounded_rectangle((0, 0, w * k - 1, h * k - 1), h * k // 2, fill=color)
    out.resize((w, h), Image.Resampling.LANCZOS).save(path, compress_level=2)


def plate(path, text, w, h, left, base, size, font, shown, rev=REV):
    """An amber plate with the words in dark ink, uncovered from the left up to the `shown` share. It hides
    the label's own words, so its ink sits exactly on theirs."""
    k = 4
    out = Image.new("RGBA", (w * k, h * k))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((0, 0, w * k - 1, h * k - 1), round(size * 0.14) * k, fill=AMBER)
    d.text((left * k, base * k), text, font=ImageFont.truetype(font, size * k), fill=DARK, anchor="ls")
    out = out.resize((w, h), Image.Resampling.LANCZOS)
    if shown < 1:
        out.paste((0, 0, 0, 0), (max(1, round(w * shown)), 0, w, h))
    out.save(path, compress_level=2)


def frame(path, w, h, color, thickness, radius, shown, rev=REV):
    """A rounded frame drawn as with a pen, clockwise from its top left corner, up to the `shown` share."""
    k = 4
    out = Image.new("RGBA", (w * k, h * k))
    d = ImageDraw.Draw(out)
    pen, r = thickness * k, radius * k
    m = pen / 2
    u, v = w * k - m, h * k - m
    track = [(m + r, m)]
    for cx, cy, turn in ((u - r, m + r, -pi / 2), (u - r, v - r, 0), (m + r, v - r, pi / 2), (m + r, m + r, pi)):
        track += [(cx + r * cos(turn + pi / 2 * i / 12), cy + r * sin(turn + pi / 2 * i / 12)) for i in range(13)]
    legs = list(zip(track, track[1:]))
    left = shown * sum(hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in legs)
    drawn = [track[0]]
    for (x0, y0), (x1, y1) in legs:
        length = hypot(x1 - x0, y1 - y0)
        if left <= 0:
            break
        if length:
            t = min(1, left / length)
            drawn.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
            left -= length
    d.line(drawn, fill=color, width=pen, joint="curve")
    for x, y in (drawn[0], drawn[-1]):
        d.ellipse((x - m, y - m, x + m, y + m), fill=color)
    out.resize((w, h), Image.Resampling.LANCZOS).save(path, compress_level=2)
