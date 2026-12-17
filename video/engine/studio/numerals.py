"""Conservative comparison of spoken Spanish cardinals with ASR digit formatting."""

import re

SMALL = (
    "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince "
    "dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro "
    "veinticinco veintiséis veintisiete veintiocho veintinueve"
).split()
TENS = ["", "", "", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"]
HUNDREDS = [
    "",
    "ciento",
    "doscientos",
    "trescientos",
    "cuatrocientos",
    "quinientos",
    "seiscientos",
    "setecientos",
    "ochocientos",
    "novecientos",
]
# Only Spanish punctuation, up to 999 999. Preserve decimal zeros. A dot with a space
# before it is common in word-level Whisper output such as "2 .000 horas".
NUMBER = re.compile(r"(?<![\w.,])([1-9]\d{0,2}\s?\.\d{3}|[1-9]\d{0,5}|0)(?:\s?,(\d{1,2}))?(?!\w|[.,]\d)")


def cardinal(n):
    if n < 30:
        return SMALL[n]
    if n < 100:
        high, rest = divmod(n, 10)
        return TENS[high] + (" y " + SMALL[rest] if rest else "")
    if n == 100:
        return "cien"
    if n < 1000:
        high, rest = divmod(n, 100)
        return HUNDREDS[high] + (" " + cardinal(rest) if rest else "")
    high, rest = divmod(n, 1000)
    return ("mil" if high == 1 else cardinal(high) + " mil") + (" " + cardinal(rest) if rest else "")


def expand_digits(text):
    def replace(match):
        integer, part = match.groups()
        spoken = cardinal(int(integer.replace(".", "").replace(" ", "")))
        if part is not None:
            decimal = " ".join(SMALL[int(c)] for c in part) if part.startswith("0") else cardinal(int(part))
            spoken += " coma " + decimal
        return spoken

    return NUMBER.sub(replace, text)
