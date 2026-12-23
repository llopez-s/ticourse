"""Version 2 data beats: a counter, bars or a timeline that build up on the voice.

`bind` checks the author's `data` and resolves its words to frames (`dataTimed`). `draw` composes a `datos`
beat (y 270-850, the headline is already on screen) and moves its own rows, as `Board.diagram` does.
`counter` is the same figure in the column of `lateral`: there `default_motion` moves every label but the
figures that change in place (role `tally`).
"""

from decimal import Decimal
from math import isfinite

from PIL import Image, ImageChops, ImageDraw

from cache import require
from graphics import AMBER, CYAN, DARK, LINE, MUTED, WHITE, shape
from keys import ease

REV = 1  # raise it with any change to a painter below: their textures are cached by arguments
KINDS = ("cifra", "barras", "linea")
COLORS = {"cyan": CYAN, "amber": AMBER, "coral": "#ff6b6b"}  # layout.NODE_COLORS: layout imports this module
FIELDS = {
    "cifra": ("kind", "from", "to", "unit", "word", "decimals", "note"),
    "barras": ("kind", "unit", "rows", "max", "decimals"),
    "linea": ("kind", "items"),
}
BIGGEST = 10**12  # nobody reads a longer figure

ENTER, EXIT = 10, 8  # frames of an entrance, and of an exit (Board.exit plus its last frame)
EMPTY = 75  # frames: with only the headline for longer, the screen looks broken
HOLD = 12  # frames everything rests on screen before leaving
LEFT, RIGHT, MIDDLE = 110, 1810, 555  # the stage of a data beat

RULE = 30  # px under a figure for its rule, clear of a decimal comma's tail
COUNT, TICK = 20, 2  # frames of a count, and frames per figure
RISE = 8  # the figures rise and appear during these frames while they already count
SHORT_UNIT = 3  # a unit this short (%, h, €, GB) stays beside the figure; a longer one goes below

BAR_GROW = 16
BAR_MIN = 6  # px: a shorter bar compares nothing
BAR_GAP = 24  # from the tip of a bar to its value, and from a label to the axis
BAR_ROOM = 480  # px: the least width of the scale
BAR_LABEL = 540  # px: the widest column of labels
BAR_VALUE = 50  # px of the figure at the end of a bar
BAR_SIZES = {2: (92, 180), 3: (78, 158), 4: (62, 128), 5: (50, 106)}  # bars: thickness and distance

LINE_Y = 560
RUN = 12  # frames from a stop's word to the arrival of the point
STOPS = (300, 1620)  # centres of the first and last stop
STOP_GAP = 52  # px: two closer stops would touch
STEM = 58  # from the line to a stop's text when they alternate above and below


# Numbers ------------------------------------------------------------------------------------------------


def number(value, what):
    """A JSON number, exactly as written. A string, true, NaN or an infinity fails."""
    require(
        type(value) in (int, float) and isfinite(value),
        f"Número no válido · {what} = {value!r}. Escríbelo sin comillas ni espacios y con punto decimal: 0.95, 8760",
    )
    require(abs(value) < BIGGEST, f"Número demasiado grande · {what}")
    return Decimal(str(value))


def places(value):
    """Decimals a number needs to be written in full."""
    return max(0, -value.normalize().as_tuple().exponent)


def spanish(value, decimals):
    """Decimal comma, a space between thousands (as the course writes 3 600) and a real minus sign."""
    value = Decimal(str(value))
    text = f"{abs(value):,.{decimals}f}".replace(",", " ").replace(".", ",")
    return ("−" if value < 0 else "") + text


def decimals_of(data, values):
    """The author's `decimals`, or None. No value may lose a digit to it."""
    own = data.get("decimals")
    require(own is None or (type(own) is int and 0 <= own <= 3), "decimals va de 0 a 3")
    longest = max(values, key=places)
    count = places(longest)
    limit = "el máximo es 3" if own is None else f"decimals dice {own}"
    require(count <= (3 if own is None else own), f"{spanish(longest, count)} necesita {count} decimales y {limit}")
    return own


# Binding ------------------------------------------------------------------------------------------------


def words(item, field, missing):
    text = item.get(field)
    require(isinstance(text, str) and text.strip(), missing)
    return text


def fields(item, allowed, what):
    odd = next((k for k in item if k not in allowed), None)
    require(odd is None, f"Campo desconocido en {what} · {odd}. Usa " + ", ".join(allowed))


def members(data, field, kind):
    rows = data.get(field)
    good = isinstance(rows, list) and 2 <= len(rows) <= 5 and all(isinstance(r, dict) for r in rows)
    require(good, f"Un dato «{data['kind']}» lleva de 2 a 5 {kind} en {field}")
    return rows


def bind_figure(data, moment):
    start, stop = number(data.get("from", 0), "from"), number(data.get("to"), "to")
    decimals = decimals_of(data, [start, stop])
    require(start != stop, "La cifra empieza y acaba en el mismo valor")
    words(data, "unit", "Falta la unidad de la cifra (unit)")
    if data.get("note") is not None:
        words(data, "note", "note es una línea de texto")
    return dict(at=moment(data, "cifra"), decimals=max(places(start), places(stop)) if decimals is None else decimals)


def bind_bars(data, moment):
    rows = members(data, "rows", "barras")
    words(data, "unit", "Falta la unidad de las barras (unit)")
    values = []
    for row in rows:
        fields(row, ("label", "value", "word", "color"), "una barra")
        name = f"barra «{words(row, 'label', 'Falta el rótulo de una barra (label)')}»"
        value = number(row.get("value"), "value de la " + name)
        require(value >= 0, "El valor de una barra no puede ser negativo · " + name)
        color = row.get("color", "cyan")
        require(isinstance(color, str) and color in COLORS, f"Color de barra desconocido · {color}. Usa " + ", ".join(COLORS))
        values.append(value)
    decimals = decimals_of(data, values)
    top = max(values)
    if data.get("max") is not None:
        scale = number(data["max"], "max")
        require(scale >= top, f"max es menor que la barra «{rows[values.index(top)]['label']}»")
        top = scale
    require(top > 0, "Todas las barras valen cero · esa comparación necesita otra imagen")
    return dict(
        rows=[moment(row, f"barra «{row['label']}»") for row in rows],
        shares=[float(v / top) for v in values],
        texts=[spanish(v, places(v) if decimals is None else decimals) + " " + data["unit"].strip() for v in values],
    )


def bind_line(data, moment):
    items = members(data, "items", "hitos")
    for item in items:
        fields(item, ("label", "when", "word", "at"), "un hito")
        name = words(item, "label", "Falta el rótulo de un hito (label)")
        words(item, "when", f"Falta cuándo ocurre (when) · hito «{name}»")
    scaled = [item.get("at") is not None for item in items]
    require(all(scaled) or not any(scaled), "Pon at en todos los hitos o en ninguno")
    if all(scaled):
        spots = [number(item["at"], f"at del hito «{item['label']}»") for item in items]
        require(all(u < v for u, v in zip(spots, spots[1:])), "Los hitos van en orden, con at de menor a mayor")
        shares = [float((s - spots[0]) / (spots[-1] - spots[0])) for s in spots]
    else:
        shares = [i / (len(items) - 1) for i in range(len(items))]
    frames = [moment(item, f"hito «{item['label']}»") for item in items]
    for i in range(1, len(items)):
        one, two = items[i - 1]["label"], items[i]["label"]
        require(frames[i] >= frames[i - 1] + RUN, f"El punto se queda sin tiempo para llegar · de «{one}» a «{two}»")
    return dict(rows=frames, shares=shares, scale=all(scaled))


BINDERS = {"cifra": bind_figure, "barras": bind_bars, "linea": bind_line}


def bind(beat, resolve):
    """Check `data` and add `dataTimed`, with every word as a scene frame. Other beats come back untouched."""
    data = beat.get("data")
    stage, side = beat.get("layout") == "datos", beat.get("style") == "cifra"
    if data is None and not stage and not side:
        return beat

    def moment(item, what):
        return resolve(words(item, "word", "Falta la palabra de entrada (word) · " + what))

    try:
        require(data is not None, "Falta data en el paso")
        kind = data.get("kind") if isinstance(data, dict) else data
        require(isinstance(kind, str) and kind in KINDS, f"Dato desconocido · {kind}. Usa " + ", ".join(KINDS))
        require(
            stage or (side and beat.get("layout", "lateral") == "lateral"),
            "data va en la composición «datos», o en lateral con el estilo «cifra»",
        )
        require(stage or kind == "cifra", "Solo la cifra cabe en lateral · usa la composición «datos»")
        require(beat.get("at"), "Un paso de datos necesita la marca de su paso")
        fields(data, FIELDS[kind], "data")
        return {**beat, "dataTimed": BINDERS[kind](data, moment)}
    except ValueError as error:
        raise ValueError(f"{error} · datos «{beat.get('big')}»") from error


# Painters -----------------------------------------------------------------------------------------------


def rgb(color):
    return tuple(bytes.fromhex(color[1:]))


def value_bar(path, w, h, color, rev):
    """A bar with a square foot on the axis and a round tip that brightens towards its value."""
    k = 4
    ramp = Image.new("RGB", (256, 1))
    for i in range(256):
        t = 0.5 + 0.5 * i / 255
        ramp.putpixel((i, 0), tuple(round(u + (v - u) * t) for u, v in zip(rgb(DARK), rgb(color))))
    out = ramp.resize((w, h), Image.Resampling.BILINEAR).convert("RGBA")
    mask = Image.new("L", (w * k, h * k))
    r = min(10 * k, min(w, h) * k // 2 - 2)  # Pillow refuses one full half when only some corners are round
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * k - 1, h * k - 1), r, fill=255, corners=(False, True, True, False))
    out.putalpha(mask.resize((w, h), Image.Resampling.LANCZOS))
    out.save(path, compress_level=2)


def rail(path, w, h, stops, rev):
    """The way of a timeline still to be covered: a thin line with an empty ring on each stop."""
    k = 4
    out = Image.new("RGBA", (w * k, h * k))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((0, (h / 2 - 3) * k, w * k - 1, (h / 2 + 3) * k - 1), 3 * k, fill=LINE)
    for x in stops:
        for radius, ink in ((15, LINE), (10, DARK)):
            d.ellipse(((x - radius) * k, (h / 2 - radius) * k, (x + radius) * k, (h / 2 + radius) * k), fill=ink)
    out.resize((w, h), Image.Resampling.LANCZOS).save(path, compress_level=2)


def disc(path, size, core, ring, color, halo, rev):
    """A round mark: a dark disc with a coloured ring and a core, over a soft halo."""
    k = 4
    s = size * k
    out = Image.new("RGBA", (s, s))
    if halo:
        # PIL's gradient is 255 at the centre once inverted, and 75 where the circle touches the sides.
        glow = ImageChops.invert(Image.radial_gradient("L")).resize((s, s), Image.Resampling.BICUBIC)
        out = Image.new("RGBA", (s, s), color)
        out.putalpha(glow.point(lambda v: round((max(0, v - 75) / 180) ** 1.6 * halo)))
    d = ImageDraw.Draw(out)
    for radius, ink in ((ring, color), (ring - 5, DARK), (core, WHITE if halo else color)):
        d.ellipse([s / 2 - radius * k] * 2 + [s / 2 + radius * k] * 2, fill=ink)
    out.resize((size, size), Image.Resampling.LANCZOS).save(path, compress_level=2)


# Shared pieces ------------------------------------------------------------------------------------------


def on_time(a, f, b, need, what):
    require(a <= f and f + need <= b, "Entra sin tiempo dentro de su paso · " + what)


def picture(board, a, b, x, y, layer, name, role, path, **extra):
    board.put("image", a, b, x, y, layer, name, path=path, role=role, **extra)
    return len(board.items) - 1


def appear(board, i, frames=ENTER):
    """Fade in on the spot, for lines and marks that must not slide."""
    row = board.items[i]
    a, x, y = row["a"], row["x"], row["y"]
    board.keyed(i, [[a, x, y, 1, 0], [a + frames, x, y, 1, 1]])


def grown(board, f, b, left, y, w, layer, name, role, path, grow):
    """A piece that grows from its left end and then stays. The growing strip carries no keys, so the
    piece is split, as the arrows of a diagram are: only the one that stays can fade out."""
    x = left + w / 2
    picture(board, f, f + grow + 1, x, y, layer, name, role, path, width=w, grow=grow)
    picture(board, f + grow + 1, b, x, y, layer, name, role, path, width=w)


def leave(board, first, b, n):
    """Everything drawn since `first` leaves with the beat, as the labels of `explain` do."""
    if b < n:
        for i in range(first, len(board.items)):
            if board.items[i]["b"] == b:
                board.exit(i)


# The figure ---------------------------------------------------------------------------------------------


def figure(value, decimals, unit):
    text = spanish(value, decimals)
    return f"{text} {unit}" if len(unit) <= SHORT_UNIT else text


def steps(data, timed):
    """(frame offset, text) of each figure. It slows down towards the end, never repeats a figure in two rows
    and reaches the value only on the last step, which is written from `to` itself."""
    decimals, unit = timed["decimals"], data["unit"].strip()
    one = Decimal(1).scaleb(-decimals)
    start, stop = Decimal(str(data.get("from", 0))), Decimal(str(data["to"]))
    units, sign, count = int(abs(stop - start) / one), 1 if stop > start else -1, COUNT // TICK
    found = []
    for k in range(count):
        # Quadratic ease-out in whole units: floor division keeps it short of the final value.
        done = units * k * (2 * count - k) // count**2
        text = figure(start + sign * done * one, decimals, unit)
        if not found or found[-1][1] != text:
            found.append((k * TICK, text))
    return [*found, (COUNT, figure(stop, decimals, unit))]


def tally(board, f, b, x, y, size, align, sequence, exits):
    """The figures, one row each, on one line and at one size. The first ones rise while they count."""
    ends = [f + offset for offset, _ in sequence[1:]] + [b]
    for (offset, text), end in zip(sequence, ends):
        a = f + offset
        board.text(a, end, x, y, text, size, 1900, WHITE, "Cifras", minimum=size, align=align, role="tally", key=True)
        i = len(board.items) - 1
        if a < f + RISE:
            moving = [(t, ease((t - f) / RISE)) for t in range(a, min(end, f + RISE + 1))]
            board.keyed(i, [[t, x, y + 24 * (1 - k), 1, k] for t, k in moving])
    if exits:
        board.exit(len(board.items) - 1)


def widest(sequence):
    return max((text for _, text in sequence), key=len)  # the face is monospaced


def compose(board, a, b, beat, n):
    """The figure alone at the centre of the stage: the figure, a rule, its unit and an optional note."""
    data, timed = beat["data"], beat["dataTimed"]
    f, unit, note = timed["at"], data["unit"].strip(), data.get("note")
    on_time(a, f, b, COUNT + ENTER + HOLD + EXIT, "cifra")
    sequence = steps(data, timed)
    last = sequence[-1][1]
    size, _ = board.art.lines(widest(sequence), 1600, 300, 140, 1, "Cifras")
    below = len(unit) > SHORT_UNIT
    lines = 0
    if note:
        small, wrapped = board.art.lines(note, 1400, 48, 40, 2, "Medio")
        lines = len(wrapped) * small * 1.15
    tall = round(size * 1.04)
    top = MIDDLE - (tall + RULE + (110 if below else 0) + (30 + lines if note else 0)) / 2
    width = round(board.art.face("Cifras", size).getlength(last) * 1.02)
    first = len(board.items)
    rule = max(160, width)
    path = board.art.texture(value_bar, rule, 8, CYAN, REV)
    grown(board, f + COUNT, b, 960 - rule / 2, round(top + tall + 18), rule, 9, "Filete", "line", path, ENTER)
    slides = len(board.items)
    if below:
        board.text(f, b, 960, round(top + tall + RULE + 60), unit, 80, 1400, CYAN, "Fuerte", minimum=56, align="CENTER", key=True)
    if note:
        y = round(top + tall + RULE + (110 if below else 0) + 30 + lines / 2)
        board.text(f + COUNT, b, 960, y, note, small, 1400, MUTED, "Medio", lines=2, minimum=small, align="CENTER")
    for i in range(slides, len(board.items)):
        board.slide(i, ENTER)
    leave(board, first, b, n)
    # Digits hang from their right edge, so they do not jump; a count that loses digits stays centred.
    steady = len(widest(sequence)) == len(last)
    x, align = (round(960 + width / 2), "RIGHT") if steady else (960, "CENTER")
    tally(board, f, b, x, round(top + tall / 2), size, align, sequence, b < n)


def counter(board, a, b, beat):
    """`style: "cifra"` in the column of `lateral`: the headline, the figure, its unit and the detail."""
    try:
        require(beat.get("dataTimed"), "Falta data en el paso")
        column(board, a, b, beat)
    except ValueError as error:
        raise ValueError(f"{error} · datos «{beat['big']}»") from error


def column(board, a, b, beat):
    data, timed = beat["data"], beat["dataTimed"]
    f, unit = timed["at"], data["unit"].strip()
    require(not (beat.get("detail") and data.get("note")), "Debajo de la cifra va una sola línea · usa detail o note")
    detail = beat.get("detail") or data.get("note")
    on_time(a, f, b, COUNT + ENTER + HOLD + EXIT, "cifra")
    x, width, top, bottom = 108, 800, 286, 800
    head, titles = board.art.lines(beat["big"], width, 62, 50, 2, "Titulo")
    above = len(titles) * head * 1.15
    below = len(unit) > SHORT_UNIT
    lines = 0
    if detail:
        small, wrapped = board.art.lines(detail, width, 46, 40, 2, "Medio")
        lines = len(wrapped) * small * 1.15
    rest = 26 + RULE + (78 if below else 0) + (26 + lines if detail else 0)
    sequence = steps(data, timed)
    last = sequence[-1][1]
    most = min(230, int((bottom - top - above - rest) / 1.04))
    size, _ = board.art.lines(widest(sequence), width, most, min(most, 90), 1, "Cifras")
    tall = round(size * 1.04)
    start = top + (bottom - top - above - rest - tall) / 2  # centred in the column
    under = round(start + above + 26 + tall)
    board.text(a, b, x, round(start + above / 2), beat["big"], head, width, WHITE, "Titulo", lines=2, minimum=head, key=True)
    board.rect(f + COUNT, b, x + 4, under + 12, 203, 7, CYAN, r=3, grow=9)
    if below:
        board.text(f, b, x, under + RULE + 38, unit, 62, width, CYAN, "Fuerte", minimum=48, key=True)
    if detail:
        y = round(start + above + tall + rest - lines / 2)
        board.text(f + COUNT, b, x, y, detail, small, width, MUTED, "Medio", lines=2, minimum=small)
    # As in `compose`, but flush with the column: the ink of the figure starts where the other labels do.
    steady = len(widest(sequence)) == len(last)
    face = board.art.face("Cifras", size)
    edge = x - face.getbbox(last)[0] + (round(face.getlength(last) * 1.02) if steady else 0)
    exits = b < board.duration and not beat.get("still")
    tally(board, f, b, edge, round(under - tall / 2), size, "RIGHT" if steady else "LEFT", sequence, exits)


# Bars ---------------------------------------------------------------------------------------------------


def bars(board, a, b, beat, n):
    data, timed = beat["data"], beat["dataTimed"]
    rows, art = data["rows"], board.art
    thick, step = BAR_SIZES[len(rows)]
    for row, f in zip(rows, timed["rows"]):
        on_time(a, f, b, BAR_GROW + HOLD + EXIT, f"barra «{row['label']}»")
    size = min(art.lines(row["label"], BAR_LABEL, 48, 40, 2, "Medio")[0] for row in rows)
    face, digits = art.face("Medio", size), art.face("Cifras", BAR_VALUE)
    labels = [line for row in rows for line in art.lines(row["label"], BAR_LABEL, size, size, 2, "Medio")[1]]
    room = max(digits.getlength(text) for text in timed["texts"]) * 1.035
    axis = LEFT + round(max(face.getlength(line) for line in labels) * 1.035) + BAR_GAP
    full = int(RIGHT - room - BAR_GAP - axis)
    require(full >= BAR_ROOM, "Los rótulos y la unidad no dejan sitio a las barras · acórtalos")
    for row, share in zip(rows, timed["shares"]):
        short = f"La barra «{row['label']}» mide menos de {BAR_MIN} px · esa comparación necesita otra imagen"
        require(full * share >= BAR_MIN, short)
    first = len(board.items)
    top = MIDDLE - (len(rows) - 1) * step / 2
    tall = (len(rows) - 1) * step + thick + 36
    appear(board, picture(board, a, b, axis - 2, MIDDLE, 14, "Cero", "line", art.texture(shape, 4, tall, MUTED, 0, None, 0)))
    fixed = data.get("max") is not None  # a scale of its own: a track shows how much is left
    for k, (row, f, share, text) in enumerate(zip(rows, timed["rows"], timed["shares"], timed["texts"])):
        y, w = round(top + k * step), round(full * share)
        if fixed:
            track = art.texture(value_bar, full, thick, LINE, REV)
            appear(board, picture(board, f, b, axis + full / 2, y, 9, "Escala · " + row["label"], "bar-track", track, width=full))
        path = art.texture(value_bar, w, thick, COLORS[row.get("color", "cyan")], REV)
        grown(board, f, b, axis, y, w, 15, "Barra · " + row["label"], "bar", path, BAR_GROW)
        start = len(board.items)
        board.text(f, b, axis - BAR_GAP, y, row["label"], size, BAR_LABEL, WHITE, "Medio", lines=2, minimum=size,
                   align="RIGHT", role="bar-label")  # fmt: skip
        for i in range(start, len(board.items)):
            board.slide(i, ENTER)
        x = axis + (full if fixed else w) + BAR_GAP
        board.text(f, b, x, y, text, BAR_VALUE, 1900, WHITE, "Cifras", minimum=BAR_VALUE, role="bar-value", key=True)
        i = len(board.items) - 1
        if fixed:
            appear(board, i, BAR_GROW)
        else:
            # The value rides on the tip: both at constant speed, since `grow` is linear.
            board.keyed(i, [[f, axis + BAR_GAP, y, 1, 0], [f + BAR_GROW, x, y, 1, 1]])
            board.linear(i, f, f + 1)
    leave(board, first, b, n)


# Timeline -----------------------------------------------------------------------------------------------


def arrange(board, items, xs, alternate):
    """Which stops have their text above, and the size and lines of `when` and `label`.
    ValueError if they do not fit between the neighbours of their side."""
    ups = [alternate and i % 2 == 0 for i in range(len(xs))]
    widths = []
    for i, x in enumerate(xs):
        near = [abs(x - u) - 28 for j, u in enumerate(xs) if j != i and ups[j] == ups[i]]
        widths.append(int(min([480, 2 * (x - 50), 2 * (1870 - x), *near])))
    require(min(widths) > 0, "Hitos pegados")

    def family(field, size, minimum, limit, font):
        lines = board.art.lines
        size = min(lines(item[field], w, size, minimum, limit, font)[0] for item, w in zip(items, widths))
        return size, [lines(item[field], w, size, size, limit, font)[1] for item, w in zip(items, widths)]

    when, label = (1, 2) if alternate else (2, 3)  # lines
    return ups, family("when", 52, 48, when, "Cifras"), family("label", 46, 38, label, "Medio")


def line(board, a, b, beat, n):
    data, timed, art = beat["data"], beat["dataTimed"], board.art
    items, frames = data["items"], timed["rows"]
    for item, f in zip(items, frames):
        on_time(a, f, b, RUN + ENTER + HOLD + EXIT, f"hito «{item['label']}»")
    xs = [round(STOPS[0] + share * (STOPS[1] - STOPS[0])) for share in timed["shares"]]
    hint = "quita at para repartirlos por igual o divide la línea en dos pasos" if timed["scale"] else "acorta sus textos"
    for i in range(1, len(xs)):
        one, two = items[i - 1]["label"], items[i]["label"]
        require(xs[i] - xs[i - 1] >= STOP_GAP, f"Los hitos «{one}» y «{two}» quedan demasiado juntos · {hint}")
    options = []
    for alternate in (False, True):
        try:
            options.append(arrange(board, items, xs, alternate))
        except ValueError:
            continue
    require(options, f"Los hitos quedan demasiado juntos para leer sus textos · {hint}")
    # Dates are never larger than the headline: the largest label is the one that stays up to a cut (layout.bridge).
    # The arrangement with the larger texts; on a tie, the first one: dates above the line, labels below.
    ups, (big, whens), (small, labels) = max(options, key=lambda o: (o[2][0], o[1][0]))
    alternate = any(ups)
    first = len(board.items)
    span = RIGHT - LEFT
    track = art.texture(rail, span, 40, tuple(x - LEFT for x in xs), REV)
    appear(board, picture(board, a, b, 960, LINE_Y, 9, "Línea", "line", track, width=span))
    if not timed["scale"]:
        i = len(board.items)
        board.text(a, b, RIGHT, 826, "sin escala", 36, 400, MUTED, "Medio", align="RIGHT", role="line-note")
        board.slide(i, ENTER)
    left = LEFT
    for item, f, x, up, when, label in zip(items, frames, xs, ups, whens, labels):
        name, at = item["label"], f + RUN
        path = art.texture(shape, x - left, 8, CYAN, 0, None, 0)  # flat: the stretches read as one line
        grown(board, f, b, left, LINE_Y, x - left, 15, "Recorrido · " + name, "line-done", path, RUN)
        left = x
        i = picture(board, at, b, x, LINE_Y, 20, "Hito · " + name, "line-stop", art.texture(disc, 72, 13, 29, CYAN, 0, REV))
        # It pops: its widest moment is the picture at its own size, never above it.
        board.keyed(i, [[at, x, LINE_Y, 0.42, 0], [at + 5, x, LINE_Y, 1, 1], [at + ENTER, x, LINE_Y, 0.84, 1]])
        high, low = len(when) * big * 1.15, len(label) * small * 1.15
        if alternate:
            y = LINE_Y + (-1 if up else 1) * (28 + (STEM - 28) / 2)
            stem = art.texture(shape, 4, STEM - 28, CYAN, 0, None, 0)
            appear(board, picture(board, at, b, x, y, 10, "Guía · " + name, "line", stem))
            top = LINE_Y - STEM - 14 - high - low if up else LINE_Y + STEM + 6
            middles = top + high / 2, top + high + 8 + low / 2
        else:
            middles = LINE_Y - 58 - high / 2, LINE_Y + 58 + low / 2
        for text, y, size, ink, font, role in (
            (when, middles[0], big, CYAN, "Cifras", "line-when"),
            (label, middles[1], small, WHITE, "Medio", "line-label"),
        ):
            start = len(board.items)
            board.text(at, b, x, round(y), "\n".join(text), size, 1900, ink, font, lines=3, minimum=size, align="CENTER",
                       role=role, key=role == "line-when")  # fmt: skip
            for i in range(start, len(board.items)):
                board.slide(i, ENTER, 32 if y < LINE_Y else -32)  # away from the line
    point = picture(board, a, b, LEFT, LINE_Y, 25, "Punto", "line-point", art.texture(disc, 96, 9, 18, CYAN, 190, REV))
    # It waits at the start of the line; with a first word too early for that, it appears on the way.
    waits = frames[0] - a >= ENTER
    keys = [[a, LEFT, LINE_Y, 1, 0]]
    if waits:
        keys.append([a + ENTER, LEFT, LINE_Y, 1, 1])
    left = LEFT
    for i, (f, x) in enumerate(zip(frames, xs)):
        keys += [[f, left, LINE_Y, 1, 1 if waits or i else 0], [f + RUN, x, LINE_Y, 1, 1]]
        left = x
    board.keyed(point, keys)
    for f in frames:
        board.linear(point, f, f + 1)  # in step with the line it paints
    leave(board, first, b, n)


def draw(board, a, b, beat, n):
    """The `datos` composition. The headline is already drawn; these rows enter and leave by themselves."""
    first = len(board.items)
    {"cifra": compose, "barras": bars, "linea": line}[beat["data"]["kind"]](board, a, b, beat, n)
    # The axis, the rail and «sin escala» are there from the start, but they say nothing without a label.
    labels = [r for r in board.items[first:] if r["kind"] == "text" and r.get("role") != "line-note"]
    wait = min(row["a"] for row in labels) - a
    require(
        wait <= EMPTY,
        f"La pantalla se queda {wait} fotogramas solo con el titular y admite {EMPTY} · empieza el paso más cerca "
        "de la palabra del primer dato o dale otra anterior",
    )
