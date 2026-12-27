"""Regenerate the optional ACTIC PDF and ZIP or compare them with the current lessons.

Run from the checkout with Python, pypdf and Node. Creating the PDF also needs
ReportLab and the Segoe UI fonts. Nothing here runs when a student opens the course.
"""

import argparse
import json
import os
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from pypdf import PdfReader

SCRIPTS = Path(__file__).resolve().parent
PUBLIC = SCRIPTS.parent / "public" / "actic"
PDF = "quadern-actic-3.pdf"
ZIP = "practiques-actic-3.zip"


def pack_lessons(source, target, create):
    files = [source / "Llegeix-me.txt", *sorted(source.glob("*/*"))]
    assert len(files) == 61 and len({f.parent for f in files[1:]}) == 19
    assert sum(f.name.startswith("guia-") for f in files) == 19
    paths = {f.relative_to(source).as_posix(): f for f in files}
    if create:
        with ZipFile(target, "x") as pack:
            for name, file in paths.items():
                pack.writestr(
                    ZipInfo(name), file.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9
                )
    with ZipFile(target) as pack:
        assert pack.testzip() is None
        assert sorted(pack.namelist()) == sorted(paths), "La llista de fitxers ha canviat"
        for name, file in paths.items():
            body = pack.read(name)
            assert body == file.read_bytes(), name
            if file.suffix == ".xlsx":
                assert body == (PUBLIC / "reserves.xlsx").read_bytes()
                continue
            decoded = body.decode("utf-8-sig")
            assert len(decoded.strip()) > 20 and "\x00" not in decoded
            if file.suffix == ".csv":
                assert body.startswith(b"\xef\xbb\xbf")
            if file.name.startswith("guia-"):
                assert "Solució comentada" in decoded and "Segona prova" in decoded
    print("ZIP · 19 guies, 41 fitxers i un índex verificats.")


def draw_workbook(out, data, font_dir):
    from reportlab.lib.colors import HexColor as C
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas

    W, H = A4
    for ab, name in [("R", "segoeui.ttf"), ("B", "segoeuib.ttf"), ("M", "seguisb.ttf")]:
        pdfmetrics.registerFont(TTFont(ab, str(font_dir / name)))
    P = canvas.Canvas(str(out), pagesize=A4, pageCompression=1, invariant=1)
    P.setTitle("La ciutat connectada | ACTIC avançat. Quadern de pràctiques")
    P.setSubject("19 missions, 208 objectius i 5 reptes de competències digitals en català")
    P.setAuthor("Alertópolis")
    P.setCreator("Alertópolis")
    P.showOutline()
    ink = "#10263B"
    teal = "#006963"
    gold = "#FFB26B"
    blue = "#153B5A"
    grey = "#455C70"
    line = "#BFD0D5"
    pale = "#E9F5F2"
    white = "#FFFFFF"
    soft = "#F1F5F8"
    accent = [teal, "#95461F", "#624797", "#306841", "#175E93"]
    shades = [pale, "#FEF0E5", "#F1EFF9", "#EDF7EC", "#EAF3FA"]
    X = 39
    R = W - X
    T = R - X
    page = 0
    fields = []
    prompts = []

    def rect(x, y, w, h, col):
        P.setFillColor(C(col))
        P.rect(x, H - y - h, w, h, stroke=0, fill=1)

    def dot(x, y, r, col):
        P.setFillColor(C(col))
        P.circle(x, H - y, r, stroke=0, fill=1)

    def rule(x, y, u, v, col=line, size=0.7):
        P.setLineWidth(size)
        P.setStrokeColor(C(col))
        P.line(x, H - y, u, H - v)

    def poly(a, col):
        p = P.beginPath()
        p.moveTo(a[0][0], H - a[0][1])
        for x, y in a[1:]:
            p.lineTo(x, H - y)
        p.close()
        P.setFillColor(C(col))
        P.drawPath(p, stroke=0, fill=1)

    def sw(s, f, z):
        return pdfmetrics.stringWidth(s, f, z)

    def txt(x, y, s, z=10, f="R", col=ink, align="l", w=None):
        s = str(s).replace("\u2013", "-").replace("\u2014", "-").replace("\u2011", "-")
        if w:
            while sw(s, f, z) > w and z > 8:
                z -= 0.1
            assert sw(s, f, z) <= w + 0.2, (page, s, z, w)
        a = sw(s, f, z)
        left = x if align == "l" else x - a if align == "r" else x - a / 2
        assert left >= 0 and left + a < W + 1 and y <= H - 8, (page, s, left, a, y)
        P.setFont(f, z)
        P.setFillColor(C(col))
        P.drawString(left, H - y, s)

    def lines(s, width, size, font="R"):
        out = []
        for word in s.split():
            if not out or sw(out[-1] + " " + word, font, size) > width:
                out.append(word)
            else:
                out[-1] += " " + word
            assert sw(out[-1], font, size) < width + 0.3, (page, word)
        return out

    def para(x, y, text, width=T, size=11, step=15, font="R", color=ink):
        for l in lines(text, width, size, font):
            txt(x, y, l, size, font, color)
            y += step
        return y

    def jump(x, y, w, h, to):
        P.linkRect("", to, (x, H - y - h, x + w, H - y), relative=0, thickness=0)

    def url(x, y, w, h, to):
        P.linkURL(to, (x, H - y - h, x + w, H - y), relative=0, thickness=0)

    def mark(x, y, tag, hint, color=teal, size=10):
        assert tag not in fields
        P.acroForm.checkbox(
            name=tag,
            tooltip=hint,
            buttonStyle="check",
            x=x,
            y=H - y - 1,
            size=size,
            checked=False,
            borderColor=C(color),
            textColor=C(color),
            fillColor=C(white),
            forceBorder=True,
            borderWidth=0.8,
            fieldFlags="",
            annotationFlags="print",
        )
        fields.append(tag)

    def box(x, y, w, h, tag, hint):
        assert tag not in fields
        P.acroForm.textfield(
            name=tag,
            tooltip=hint,
            x=x,
            y=H - y - h,
            width=w,
            height=h,
            fontName="Helvetica",
            fontSize=10,
            maxlen=150 if h > 32 else 40,
            textColor=C(ink),
            borderColor=C("#A0BAC2"),
            fillColor=C("#F8FBFC"),
            borderWidth=0.65,
            borderStyle="solid",
            annotationFlags="print",
            fieldFlags="multiline" if h > 32 else "",
        )
        fields.append(tag)

    def header(title, key, part, cl=teal, level=0):
        nonlocal page
        page += 1
        P.bookmarkPage(key)
        P.addOutlineEntry(title, key, level=level, closed=False)
        poly([(X, 34), (X + 6.6, 27.4), (X + 13.2, 34), (X + 6.6, 40.6)], cl)
        txt(X + 21, 37.5, "ALERTÓPOLIS", 10, "B", ink)
        txt(X + 101, 37.5, "/   ACTIC AVANÇAT", 9, "M", grey)
        txt(R, 37.5, part, 9, "B", cl, "r", 250)
        rule(X, 52, R, 52)

    def end():
        rule(X, 798, R, 798)
        if page != 2:
            txt(X, 817, "Calendari de treball", 9, "M", teal)
            jump(X, 803, 110, 18, "cal")
        else:
            txt(X, 817, "Índex dels districtes", 9, "M", teal)
            jump(X, 803, 110, 18, "inici")
        txt(W / 2, 817, "Quadern de pràctiques   /   Nivell 3", 8.8, "R", grey, "c")
        txt(R, 817, f"{page:02d}   /   27", 9, "B", ink, "r")
        P.showPage()

    def duration(m):
        return (str(m // 60) + " h" if m >= 60 else "") + (
            " " + str(m % 60) + " min" if m % 60 else ""
        )

    def lab(x, y, t, col=teal):
        txt(x, y, t.upper(), 9, "B", col)

    def h1(t):
        txt(X, 93, t, 25, "B", ink, w=T)

    def info(y, h, s, content, cl=teal, bg=pale):
        rect(X, y, T, h, bg)
        rect(X, y, 3, h, cl)
        lab(X + 13, y + 18, s, cl)
        last = para(X + 13, y + 36, content, T - 26, 10.5, 14, "R", ink)
        assert last <= y + h + 6, (page, s, last, y + h)

    def city(x, y):
        # Night sky, public library, apartments and a bus, entirely vector.
        dot(x + 129, y + 67, 51, gold)
        for dx, dy in [(14, 40), (51, 25), (79, 12), (192, 31), (196, 72), (102, 2)]:
            rule(x + dx - 3, y + dy, x + dx + 3, y + dy, "#95E4DC", 0.8)
            rule(x + dx, y + dy - 3, x + dx, y + dy + 3, "#95E4DC", 0.8)
        poly(
            [
                (x + 3, y + 122),
                (x + 40, y + 76),
                (x + 89, y + 106),
                (x + 155, y + 68),
                (x + 213, y + 55),
                (x + 213, y + 159),
                (x, y + 159),
            ],
            "#195066",
        )
        for dx, h, w in [
            (0, 48, 30),
            (29, 85, 32),
            (62, 65, 21),
            (94, 77, 32),
            (128, 59, 25),
            (140, 71, 26),
            (174, 99, 31),
            (205, 66, 8),
        ]:
            xx = x + dx
            yy = y + 155 - h
            rect(xx, yy, w, h, "#144056")
            for k in range(4, w - 2, 8):
                for j in range(6, h - 10, 10):
                    rect(xx + k, yy + j, 3.8, 5, "#91DBCD" if (k + j) % 3 else "#FFD788")
        for dx in (12, 31, 168, 190):
            dot(x + dx, y + 131, 12, "#09706E")
            rect(x + dx - 1, y + 133, 2, 23, "#83CDC9")
        a = x + 36
        poly([(a - 6, y + 105), (a + 55, y + 66), (a + 116, y + 105)], "#B5F1DD")
        poly([(a + 4, y + 102), (a + 55, y + 72), (a + 105, y + 102)], blue)
        dot(a + 55, y + 91, 5.5, gold)
        rect(a, y + 105, 110, 46, "#062334")
        for i in range(5):
            u = a + 7 + 21 * i
            dot(u + 5, y + 121, 5.5, gold)
            rect(u - 0.5, y + 121, 11, 28, gold)
            rule(u + 5, y + 114, u + 5, y + 149, blue, 1.3)
            rule(u - 0.5, y + 132, u + 10.5, y + 132, blue, 1)
        for i in range(6):
            rect(a + 1 + i * 21, y + 108, 3.2, 42, "#9ADDD2")
        rect(a - 3, y + 105, 116, 3, "#82D6C7")
        rect(a - 4, y + 150, 118, 3, "#82D6C7")
        rule(x, y + 156, x + 213, y + 156, "#83CDC9", 1)
        rect(x + 124, y + 147, 59, 14, gold)
        rect(x + 126, y + 149, 55, 7, ink)
        for r in range(135, 180, 9):
            rect(x + r, y + 149, 1, 7, gold)
        for k in (134, 173):
            dot(x + k, y + 161, 3.9, ink)
        rule(x + 2, y + 165, x + 105, y + 165, "#83CDC9", 1)

    di = data["districts"]
    ms = data["missions"]
    assert len(ms) == 19
    first = {}
    p = 3
    for d in di:
        first[d["id"]] = p
        p += 1 + sum(m["sectionId"] == d["id"] for m in ms)
    header("Com utilitzar el quadern", "inici", "QUADERN DE PRÀCTIQUES")
    rect(X, 70, T, 213, ink)
    city(R - 230, 96)
    txt(X + 19, 101, "ACTIC AVANÇAT    /    NIVELL 3", 10, "B", "#94EBDF")
    txt(X + 18, 148, "La ciutat", 32, "B", white)
    txt(X + 18, 184, "connectada", 32, "B", white)
    para(
        X + 20,
        215,
        "Cinc equips necessiten la teva ajuda per obrir els serveis digitals d’Alertópolis.",
        235,
        11,
        15,
        "R",
        white,
    )
    txt(X + 20, 263, "60 hores   ·   19 missions   ·   5 reptes", 10, "M", "#94EBDF")
    txt(X, 320, "Com utilitzar el quadern", 18, "B")
    for i, (t, b) in enumerate(
        [
            (
                "Tria una missió",
                "Fes la diagnosi o comença per la biblioteca. Utilitza el calendari per repartir la feina i adapta la sessió al temps que tinguis.",
            ),
            (
                "Aprèn fent",
                "Prova el simulador i el cas guiat. Si t’encalles, obre el reforç de nivell 2. Després, resol un cas diferent sense pistes.",
            ),
            (
                "Deixa constància del que saps fer",
                "Marca cada casella quan puguis demostrar l’acció sense ajuda. Anota com ho has comprovat. Desa una còpia del PDF per conservar les anotacions.",
            ),
        ]
    ):
        y = 348 + i * 58
        txt(X, y, "0" + str(i + 1), 12, "B", teal)
        txt(X + 35, y, t, 11.8, "B")
        para(X + 35, y + 16, b, T - 37, 10.5, 14, "R", grey)
    txt(X, 528, "Els cinc districtes", 18, "B")
    txt(R, 527, "Tria un nom per anar a la primera missió", 9, "R", grey, "r")
    for i, d in enumerate(di):
        y = 558 + 32 * i
        rule(X, y - 16, R, y - 16)
        txt(X + 1, y + 1, "D" + str(i + 1), 9, "B", accent[i])
        txt(X + 34, y + 1, d["name"], 11, "M", ink, w=168)
        txt(X + 207, y + 1, d["domain"], 9.6, "R", grey, w=209)
        txt(R - 3, y + 1, "p. " + str(first[d["id"]]), 10, "B", accent[i], "r")
        jump(X, y - 15, T, 29, next(m["id"] for m in ms if m["sectionId"] == d["id"]))
    rule(X, 704, R, 704)
    txt(X + 1, 722, "A / B", 9, "B", teal)
    txt(X + 34, 722, "Simulacres i pla de repàs", 11, "M")
    txt(R - 3, 722, "p. 27", 10, "B", teal, "r")
    jump(X, 705, T, 26, "final")
    para(
        X,
        754,
        "Preparació independent basada en el currículum de 2026. La Generalitat emet l’acreditació. Les marques d’aquest quadern són personals i no modifiquen el progrés desat al curs.",
        T,
        10,
        14,
        "R",
        grey,
    )
    end()

    header("Calendari de treball", "cal", "12 SETMANES    /    5 HORES PER SETMANA")
    h1("Calendari de treball")
    para(
        X,
        118,
        "Cada setmana suma cinc hores. La columna de repàs inclou el reforç de nivell 2 que necessitis. Si ja domines un pas, practica’l amb una situació nova.",
        T,
        11,
        15,
        "R",
        grey,
    )
    rect(X, 151, T, 25, ink)
    txt(X + 10, 168, "SETM.", 8.8, "B", white)
    txt(X + 58, 168, "TREBALL PREVIST", 8.8, "B", white)
    txt(R - 85, 168, "PRINCIPAL", 8.8, "B", white, "r")
    txt(R - 10, 168, "REPÀS", 8.8, "B", white, "r")
    starts = [
        "ac1m1",
        "ac1m3",
        "ac2m1",
        "ac2",
        "ac3m2",
        "ac3m4",
        "ac4m1",
        "ac4m4",
        "ac5m1",
        "ac5m3",
        "final",
        "final",
    ]
    for i, (t, a, b) in enumerate(data["weeks"]):
        y = 176 + i * 42
        if i % 2 == 0:
            rect(X, y, T, 42, soft)
        txt(X + 12, y + 25, f"{i + 1:02d}", 11, "B", teal)
        ls = lines(t, 302, 9.7)
        assert len(ls) <= 3, (t, ls)
        for j, l in enumerate(ls):
            txt(X + 58, y + 25 - 6 * (len(ls) - 1) + j * 12, l, 9.7)
        txt(R - 85, y + 25, duration(a).strip(), 9.7, "M", ink, "r")
        txt(R - 10, y + 25, duration(b).strip() if b else "-", 9.7, "B", teal, "r")
        jump(X, y, T, 41, starts[i])
    rule(X, 680, R, 680)
    txt(X, 708, "Distribució de les 60 hores", 13, "B")
    cursor = X
    for n, col in [(1, "#607B89"), (36, teal), (10, "#3379A7"), (8, "#CF6B31"), (5, "#675291")]:
        rect(cursor, 720, n * T / 60, 9, col)
        cursor += n * T / 60
    para(
        X,
        751,
        "1 h d’acollida i diagnosi, 36 h de missions, 10 h de reptes, 8 h de repàs i 5 h de simulacres amb revisió. Les tres proves addicionals i els fitxers són opcionals.",
        T,
        10.5,
        14,
        "R",
        grey,
    )
    end()

    def mission(m, d, c, bg):
        title = m["code"] + "   " + m["title"]
        header(title, m["id"], d["name"].upper() + "    /    MISSIÓ " + m["code"], c)
        txt(X, 91, m["title"], 23, "B", ink, w=T - 100)
        txt(R, 90, duration(m["minutes"]).strip(), 12, "B", c, "r")
        pos = para(X, 115, m["goal"], T, 11, 14, "R", grey)
        rect(X, pos + 1, T, 25, bg)
        t = m["timing"]
        for i, name in enumerate(["Demostració", "Pràctica guiada", "Cas autònom"]):
            xx = X + 12 + i * T / 3
            txt(xx, pos + 18, name, 9.3, "M", ink)
            txt(xx + T / 3 - 24, pos + 18, str(t[i]) + " min", 9.4, "B", c, "r")
        pos += 49
        txt(X, pos, "Simulador", 11, "B", c)
        txt(X + 65, pos, m["simulation"], 11, "B", ink, w=T - 70)
        pos = para(X, pos + 17, m["challenge"][0], T, 10.4, 14, "R", ink) + 6
        rule(X, pos, R, pos)
        pos += 21
        lab(X, pos, "Puc fer-ho sense pistes", c)
        txt(R, pos, "Marca els passos que puguis demostrar", 9, "R", grey, "r")

        # Balance the block density against the available writing space.
        def itemsSize(size, step, pad):
            return sum(
                21 + pad + sum(step * len(lines(o["action"], T - 71, size)) for o in a["outcomes"])
                for a in m["aims"]
            )

        choice = None
        bottomReserve = 63 + 14 * len(lines(m["transfer"].rstrip(".") + ".", T, 10.6))
        for z, step, pad in [
            (11, 17, 9),
            (10.6, 16, 6),
            (10.3, 15.2, 5),
            (10, 14.4, 4),
            (9.7, 13.8, 3),
            (9.5, 13.3, 2),
            (9.5, 12.9, 1),
        ]:
            if pos + itemsSize(z, step, pad) + bottomReserve <= 698:
                choice = (z, step, pad)
                break
        assert choice, (m["code"], pos, itemsSize(9.5, 13.3, 2))
        z, step, pad = choice
        for a in m["aims"]:
            pos += 18
            txt(X, pos, a["code"], 10, "B", c, w=36)
            txt(X + 42, pos, a["title"], 11.1, "B", ink, w=T - 45)
            for o in a["outcomes"]:
                lines_ = lines(o["action"], T - 71, z)
                prompts.append(o["action"])
                for j, word in enumerate(lines_):
                    pos += step
                    if j == 0:
                        mark(
                            X + 42,
                            pos,
                            "o_" + o["key"].replace(".", "_"),
                            o["key"] + "   " + o["action"],
                            c,
                            9.5,
                        )
                        if o.get("ai"):
                            txt(R, pos, "IA", 8.4, "B", c, "r")
                    txt(X + 59, pos, word, z, "R", ink)
            pos += 3 + pad
        pos += 4
        if pos + 93 + bottomReserve < 688:
            info(pos, 77, "Prova també la segona situació", m["challenge"][1], c, bg)
            pos += 93
        rule(X, pos, R, pos)
        txt(X, pos + 20, "Aplica-ho a un altre cas", 11, "B", c)
        pos = para(X, pos + 37, m["transfer"].rstrip(".") + ".", T, 10.6, 14, "R", ink) + 5
        txt(X, pos + 9, "Què he comprovat? Quin canvi he fet i amb quin resultat?", 9.6, "M", grey)
        top = pos + 17
        assert top <= 707, (m["code"], top)
        box(X, top, T, 748 - top, "m_" + m["id"], "Anotacions de la missió " + m["code"])
        txt(X, 767, "Reforç de nivell 2   /   " + m["base"], 9.3, "M", grey, w=T - 168)
        txt(R, 767, "Currículum   ·   p. " + str(m["aims"][0]["page"]), 9.4, "B", c, "r")
        url(R - 135, 754, 135, 18, data["syllabus"] + "#page=" + str(m["aims"][0]["page"]))
        txt(X, 784, "Carpeta " + m["code"] + "   /   " + ", ".join(m["files"]), 9, "R", grey, w=T)
        end()

    def project(d, c, bg):
        t = d["challengeInfo"]
        header(
            "Repte " + str(d["num"]) + "   " + d["challenge"],
            d["id"],
            "REPTE " + str(d["num"]) + "    /    " + d["name"].upper(),
            c,
        )
        h1(d["challenge"])
        pos = para(X, 119, t["brief"], T, 11, 15, "R", grey)
        pos += 10
        rect(X, pos, T, 27, bg)
        txt(X + 11, pos + 18, "2 h", 10, "B", c)
        txt(
            R - 11,
            pos + 18,
            "10 min de lectura   /   55 de proposta   /   25 d’adaptació   /   15 de justificació   /   15 de revisió",
            9.3,
            "M",
            ink,
            "r",
            T - 59,
        )
        pos += 53
        txt(X, pos, "1    Estudia el dossier", 13, "B", c)
        pos += 21
        for line_ in t["materials"]:
            dot(X + 4, pos - 3.5, 2.1, c)
            pos = para(X + 15, pos, line_, T - 15, 10.5, 14, "R") + 4
        pos += 10
        txt(X, pos, "2    Quina solució proposes? Com la comprovaries?", 12, "B", ink)
        pos += 10
        box(X, pos, T, 82, "p_" + d["id"], "Proposta per a " + d["challenge"])
        pos += 112
        txt(X, pos, "3    Canvien les condicions", 13, "B", c)
        pos = para(X, pos + 20, t["twist"], T, 10.7, 14, "R") + 13
        txt(X, pos, "4    Què canviaries i per què?", 12, "B", ink)
        pos += 10
        assert pos < 568, (d["name"], pos)
        box(
            X,
            pos,
            T,
            639 - pos,
            "a_" + d["id"],
            "Adaptació i justificació del repte " + str(d["num"]),
        )
        txt(X, 666, "5    Revisa la decisió", 13, "B", c)
        pos = 689
        for i, s in enumerate(t["checks"]):
            mark(X, pos, "r_" + d["id"] + "_" + str(i), s, c)
            pos = para(X + 18, pos, s, T - 18, 10.5, 13, "R", ink) + 7
        assert pos <= 767, (d["id"], pos)
        txt(
            X,
            783,
            "Compara la resposta amb la solució comentada al final del repte dins del curs.",
            9.4,
            "M",
            grey,
        )
        end()

    for d in di:
        i = d["num"] - 1
        assert first[d["id"]] == page + 1
        for m in ms:
            if m["sectionId"] == d["id"]:
                mission(m, d, accent[i], shades[i])
        project(d, accent[i], shades[i])
    header("Simulacres i pla de repàs", "final", "AUTOAVALUACIÓ    /    SIMULACRES A I B")
    h1("Simulacres i pla de repàs")
    para(
        X,
        119,
        "Prepara les 60 activitats abans d’engegar el rellotge. Tens 100 minuts de temps ordinari i l’opció d’entrenar amb 125 minuts. La prova continua comptant si tanques la pàgina.",
        T,
        11,
        15,
        "R",
        grey,
    )
    info(
        154,
        75,
        "Com interpretar el resultat",
        "El llindar és el 70 % de la puntuació ponderada global. Amb la distribució del curs, són 399 de 570 punts. El nombre d’encerts sol no determina el resultat. Els exercicis i les quotes són propis.",
    )
    txt(X, 259, "Compara els resultats", 14, "B")
    for i, col in enumerate(("A", "B")):
        txt(X + 293 + 112 * i, 259, "SIMULACRE " + col, 9.5, "B", teal)
    for i, s in enumerate(
        ["Data", "Temps emprat", "Punts sobre 570", "Percentatge global", "Àrea que em costa més"]
    ):
        y = 274 + i * 31
        rule(X, y, R, y)
        txt(X, y + 19, s, 10.4, "M", ink)
        for j in (0, 1):
            lab_ = f"{s} del simulacre " + ("A" if j == 0 else "B")
            box(X + 290 + j * 112, y + 5, 105, 21, "t" + str(i) + "_" + str(j), lab_)
    rule(X, 429, R, 429)
    txt(X, 456, "Reserva 50 minuts per a cada revisió", 14, "B")
    for i, (minutes, s) in enumerate(
        [
            (
                15,
                "Localitza una decisió que t’hagi fet perdre punts. Quina dada no has considerat?",
            ),
            (
                25,
                "Practica amb un altre cas de la llibreta. Explica com has comprovat la resposta.",
            ),
            (10, "Tria el proper objectiu i una data per repetir-lo sense pistes."),
        ]
    ):
        y = 481 + i * 86
        txt(X, y, str(minutes) + " min", 10.4, "B", teal)
        txt(X + 56, y, s, 10.1, "M", ink, w=T - 56)
        box(X, y + 9, T, 51, "plan_" + str(i), s)
    txt(X, 742, "Fonts i abast", 11, "B", teal)
    para(
        X,
        759,
        "Consulta les instruccions de la Generalitat per a les sol·licituds des del 15 de setembre de 2026. Per presentar-te al nivell 3 cal acreditar el nivell 2 o una equivalència admesa.",
        T,
        9.6,
        13,
        "R",
        grey,
    )
    url(X, 728, T, 25, "https://actic.gencat.cat/ca/la-prova/actic_provaavac/index.html")
    end()
    P.save()
    assert len(prompts) == 208 and page == 27

    assert len(fields) == 265


def verify_workbook(out, data):
    reader = PdfReader(str(out))
    assert len(reader.pages) == 27
    objectives = {
        "o_" + o["key"].replace(".", "_"): o["action"]
        for m in data["missions"]
        for a in m["aims"]
        for o in a["outcomes"]
    }
    assert len(objectives) == 208
    fields = reader.get_fields()
    assert len(fields) == 265 and set(objectives) <= set(fields)
    assets = []
    external = set()
    for n, p in enumerate(reader.pages):
        for ref in p.get("/Annots", []):
            item = ref.get_object()
            if item.get("/Subtype") == "/Link" and "/A" in item:
                external.add(str(item["/A"].get("/URI")))
            if item["/Subtype"] == "/Widget":
                assert "/AP" in item
                if item["/FT"] == "/Btn":
                    assert "/Off" in item["/AP"]["/N"] and "/Yes" in item["/AP"]["/N"]
                    assert item["/AS"] == "/Off" and item["/V"] == "/Off"
                else:
                    assert item["/FT"] == "/Tx"
                x, y, r, t = item["/Rect"]
                assert (
                    x >= 38
                    and y >= float(p.mediabox.height) - 797
                    and r < float(p.mediabox.width) - 37
                    and t < float(p.mediabox.height) - 50
                ), (n, item["/T"])
                assets.append(item["/T"])
    assert sorted(assets) == sorted(fields)
    assert sum(a.startswith("r_") for a in fields) == 15

    def norm(s):
        return re.sub(r"\s", "", s).casefold().replace("–", "-").replace("—", "-").replace("‑", "-")

    text = norm(" ".join(p.extract_text() for p in reader.pages))
    expected = [*objectives.values(), *(week[0] for week in data["weeks"])]
    for m in data["missions"]:
        expected.extend(
            [
                m["title"],
                m["goal"],
                m["challenge"][0],
                m["transfer"],
                m["base"],
                *m["files"],
                *(a["title"] for a in m["aims"]),
            ]
        )
        assert data["syllabus"] + "#page=" + str(m["aims"][0]["page"]) in external
    for d in data["districts"]:
        brief = d["challengeInfo"]
        expected.extend(
            [d["challenge"], brief["brief"], brief["twist"], *brief["materials"], *brief["checks"]]
        )
    missing = [a for a in expected if norm(a) not in text]
    assert not missing, missing[:2]
    print("PDF · 27 pàgines, 265 camps i 208 objectius verificats.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Verifica els dos fitxers del curs.")
    mode.add_argument("--output", type=Path, help="Genera una còpia en una carpeta nova.")
    parser.add_argument(
        "--fonts", type=Path, help="Carpeta amb Segoe UI normal, seminegreta i negreta."
    )
    args = parser.parse_args()
    if not __debug__:
        parser.error("Executa la verificació sense l’opció -O.")
    dest = args.output or PUBLIC
    if args.output:
        dest.mkdir()
    with TemporaryDirectory(prefix="actic-") as tmp:
        source = Path(tmp) / "practiques"
        export = subprocess.run(
            ["node", str(SCRIPTS / "export-actic-materials.mjs"), str(source), "--programa"],
            check=True,
            cwd=SCRIPTS.parent,
            stdout=subprocess.PIPE,
        )
        data = json.loads(export.stdout)
        pack_lessons(source, dest / ZIP, bool(args.output))
        if args.output:
            fonts = args.fonts or Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
            draw_workbook(dest / PDF, data, fonts)
        verify_workbook(dest / PDF, data)


if __name__ == "__main__":
    main()
