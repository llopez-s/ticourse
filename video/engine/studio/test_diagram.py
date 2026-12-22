import unittest
from pathlib import Path

from PIL import ImageFont

import resources  # noqa: F401 - adds the dependencies of the studio to the path
import diagram

FONT = Path(__file__).resolve().parents[1] / "src/fonts/InterVariable-latin.woff2"
LABELS = ["Servidor NTP", "Distribución", "Conmutador de acceso", "Cliente", "Red SARA"]
FIVE = ["Cliente", "Red SARA", "Servidor NTP", "Distribución", "Núcleo"]


def measure(text, size):
    return ImageFont.truetype(str(FONT), size).getlength(text)


def sizes_for(labels):
    return [diagram.node_size(t, measure) for t in labels]


def length(seg):
    return ((seg[2] - seg[0]) ** 2 + (seg[3] - seg[1]) ** 2) ** 0.5


class DiagramGeometry(unittest.TestCase):
    def test_node_size_holds_real_label(self):
        for text in LABELS:
            w, h = diagram.node_size(text, measure)
            for word in text.split():
                self.assertLessEqual(measure(word, 40) * 1.035, w - 2 * diagram.PAD_X, text)
            self.assertGreaterEqual(h, 40 + 2 * diagram.PAD_Y)
        # a long label wraps to two lines, so its box is taller
        self.assertGreater(diagram.node_size("Conmutador de acceso", measure)[1], diagram.node_size("Cliente", measure)[1])
        with self.assertRaises(ValueError):
            diagram.node_size("palabra " * 12, measure)

    def test_layouts_fit_stage(self):
        for kind in diagram.KINDS:
            counts = (2,) if kind == "extremos" else range(2, 6)
            for n in counts:
                with self.subTest(kind=kind, n=n):
                    sizes = sizes_for(LABELS[:n] if n < 5 else FIVE)
                    boxes = diagram.node_boxes(kind, sizes)
                    self.assertEqual(len(boxes), n)
                    self.assertTrue(diagram.fits(boxes))
                    for x0, y0, x1, y1 in boxes:
                        self.assertTrue(110 <= x0 and x1 <= 1810 and 250 <= y0 and y1 <= 800)

    def test_too_big_five_node_layouts_fail_clearly(self):
        for kind in ("linea", "pila"):
            with self.assertRaisesRegex(ValueError, "demasiado grandes"):
                diagram.place(kind, sizes_for(LABELS))

    def test_wide_labels_in_extremos_fit(self):
        sizes = sizes_for(["Conmutador de acceso", "Conmutador de acceso"])
        self.assertTrue(diagram.fits(diagram.node_boxes("extremos", sizes)))

    def test_linea_keeps_minimum_arrow_or_fails(self):
        sizes = sizes_for(LABELS)
        try:
            pts = diagram.place("linea", sizes)
        except ValueError as e:
            self.assertIn("demasiado grandes", str(e))
        else:
            for i in range(4):
                seg = diagram.edge(pts[i], pts[i + 1], sizes[i], sizes[i + 1])
                self.assertGreaterEqual(length(seg), diagram.MIN_ARROW)
        with self.assertRaisesRegex(ValueError, "demasiado grandes"):
            diagram.place("linea", [(420, 100)] * 5)
        pts = diagram.place("linea", [(260, 72)] * 5)
        for i in range(4):
            self.assertGreaterEqual(length(diagram.edge(pts[i], pts[i + 1], (260, 72), (260, 72))), 60)

    def test_overlap_detected(self):
        self.assertFalse(diagram.fits([(110, 250, 300, 340), (290, 300, 500, 400)]))
        self.assertFalse(diagram.fits([(0, 250, 300, 340)]))

    def test_six_nodes_rejected(self):
        for n in (0, 1, 6):
            with self.assertRaisesRegex(ValueError, "de 2 a 5 nodos"):
                diagram.place("linea", [(200, 72)] * n)
        with self.assertRaises(ValueError):
            diagram.place("zigzag", [(200, 72)] * 3)
        with self.assertRaises(ValueError):
            diagram.place("extremos", [(200, 72)] * 3)

    def test_extremos_matches_ntp_shape(self):
        sa, sb = sizes_for(["Cliente", "Servidor NTP"])
        a, b = diagram.place("extremos", [sa, sb])
        self.assertEqual(a[1], b[1])
        self.assertLess(a[0], b[0])
        go = diagram.edge(a, b, sa, sb, paired=True)
        back = diagram.edge(b, a, sb, sa, back=True)
        self.assertLess(go[1], back[1])  # outgoing on top, return below
        self.assertEqual(go[1], go[3])
        self.assertEqual(back[1], back[3])
        self.assertLess(go[0], go[2])
        self.assertGreater(back[0], back[2])  # return arrow points left
        boxes = diagram.boxes_of([a, b], [sa, sb])
        self.assertGreaterEqual(go[0], boxes[0][2])
        self.assertLessEqual(go[2], boxes[1][0])

    def test_unpaired_edge_is_centred_and_vertical_edge_clips(self):
        sizes = sizes_for(["Cliente", "Red SARA"])
        a, b = diagram.place("pila", sizes)
        x0, y0, x1, y1 = diagram.edge(a, b, *sizes)
        self.assertEqual((x0, x1), (a[0], b[0]))
        boxes = diagram.boxes_of([a, b], sizes)
        self.assertGreaterEqual(y0, boxes[0][3])
        self.assertLessEqual(y1, boxes[1][1])

    def test_pila_five_has_visible_arrows(self):
        sizes = [(260, 72)] * 5
        pts = diagram.place("pila", sizes)
        for i in range(4):
            self.assertGreaterEqual(length(diagram.edge(pts[i], pts[i + 1], sizes[i], sizes[i + 1])), 30)

    def test_estrella_edges_from_centre(self):
        sizes = [(260, 72)] * 5
        c, *rest = diagram.place("estrella", sizes)
        for p in rest:
            diagram.edge(c, p, sizes[0], sizes[1])

    def test_paired_vertical_edges_take_two_lanes(self):
        sizes = [(260, 72)] * 2
        a, b = diagram.place("pila", sizes)
        down = diagram.edge(a, b, *sizes, paired=True)
        up = diagram.edge(b, a, *sizes, back=True)
        self.assertEqual(down[0], down[2])
        self.assertEqual(up[0], up[2])
        self.assertEqual(up[0] - down[0], 2 * diagram.LANE)  # side by side, not on top of each other


# Scene-level diagram beats (layout.py). Word index → frame: word i is spoken on frame 20 + 20 * i.
SPOKEN = "El cliente pregunta la hora al servidor que responde con su marca y el cliente corrige el reloj"
WORD_FRAMES = [20 + 20 * i for i in range(len(SPOKEN.split()))]


def at(word):
    return WORD_FRAMES[SPOKEN.split().index(word)]


def ntp(**extra):
    return {
        "at": "c1",
        "big": "Cuatro marcas de tiempo",
        "layout": "diagrama",
        "style": "diagram",
        "arrange": "extremos",
        "nodes": [
            {"id": "cli", "label": "Cliente", "color": "cyan", "word": "cliente"},
            {"id": "srv", "label": "Servidor NTP", "color": "amber", "word": "servidor"},
        ],
        "edges": [
            {"from": "cli", "to": "srv", "label": "petición", "word": "que"},
            {"from": "srv", "to": "cli", "label": "respuesta", "word": "responde", "back": True},
        ],
        "marks": [
            {"edge": 0, "text": "T1", "word": "con", "side": "top"},
            {"edge": 0, "text": "T2", "word": "su", "side": "top"},
            {"edge": 1, "text": "T3", "word": "marca", "side": "bottom"},
            {"edge": 1, "text": "T4", "word": "corrige", "side": "bottom"},
        ],
        **extra,
    }


def rows_named(score, name):
    return sorted((r for r in score["items"] if r["name"] == name), key=lambda r: r["a"])


def span(rows):
    """[first frame, last frame + 1) of contiguous pieces of one element (an exit splits a row)."""
    for r0, r1 in zip(rows, rows[1:]):
        assert r0["b"] == r1["a"], (r0["name"], r0["b"], r1["a"])
    return rows[0]["a"], rows[-1]["b"]


class DiagramScene(unittest.TestCase):
    """Scores one scene of diagram beats against a real Artwork (fonts and textures in a temporary cache)."""

    @classmethod
    def setUpClass(cls):
        import tempfile
        from types import SimpleNamespace

        from cache import HERE, Cache
        from font_store import fonts
        from graphics import Artwork

        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def score(self, *beats, n=600, version=2, cues=None, think=(), collect_only=False):
        from layout import scene_score

        take = {"id": "t", "display": SPOKEN, "cues": [{"id": "c1", "displayIndex": 0}, {"id": "c2", "displayIndex": 17}]}
        clock = {
            "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 12, "wordFrames": WORD_FRAMES}],
            "think": list(think),
            "questions": [],
            "cues": cues or {"c1": 5, "c2": 400},
        }
        sc = {"id": "s", "title": "La hora", "takes": [take], "art": {"modelId": "network", "beats": list(beats)}}
        assets = {"network": {"clips": {"connect": [1, 38]}, "anchors": {"CPD": [560, 512]}}}
        return scene_score(self.art, sc, clock, assets, "opo", ["s"], version=version, collect_only=collect_only)

    def with_next(self, beat):
        return self.score(beat, {"at": "c2", "big": "Vuelve la maqueta"})


class DiagramBeatTests(DiagramScene):
    def test_layouts_fit_stage(self):
        words = ["cliente", "pregunta", "la", "hora", "al"]
        labels = ["Cliente", "Red SARA", "Servidor NTP", "Distribución", "Núcleo"]
        for arrange in ("linea", "pila", "estrella", "extremos"):
            for count in (2,) if arrange == "extremos" else range(2, 6):
                nodes = [
                    {"id": f"n{i}", "label": labels[i], "color": "cyan", "word": words[i]} for i in range(count)
                ]
                with self.subTest(arrange=arrange, count=count):
                    beat = ntp(arrange=arrange, nodes=nodes, edges=[], marks=[])
                    score = self.score(beat, n=360, cues={"c1": 5})
                    boxes = [r for r in score["items"] if r.get("role") == "node"]
                    self.assertEqual(len(boxes), count)
                    rects = [(r["x"] - r["width"] / 2, r["y"] - r["height"] / 2,
                              r["x"] + r["width"] / 2, r["y"] + r["height"] / 2) for r in boxes]  # fmt: skip
                    self.assertTrue(diagram.fits(rects), rects)
                    texts = [r for r in score["items"] if r.get("role", "").startswith("node-label")]
                    self.assertTrue(texts and all(r["size"] >= 40 for r in texts))
                    self.assertFalse(models_in(score, 0, 360))

    def test_node_icon_sits_inside_its_box(self):
        nodes = [dict(ntp()["nodes"][0], icon="envelope"), ntp()["nodes"][1]]
        score = self.score(ntp(nodes=nodes))
        box, icon, label = (rows_named(score, n)[0] for n in ("Nodo · cli", "Icono · cli", "Cliente"))
        left, right = box["x"] - box["width"] / 2, box["x"] + box["width"] / 2
        self.assertTrue(left < icon["x"] - diagram.PAD_X < icon["x"] + diagram.PAD_X < label["box"][0])
        self.assertLessEqual(label["box"][2], right - diagram.PAD_X)
        self.assertEqual(span(rows_named(score, "Icono · cli")), span(rows_named(score, "Nodo · cli")))
        with self.assertRaisesRegex(ValueError, "Icono de nodo desconocido · globo"):
            self.score(ntp(nodes=[dict(ntp()["nodes"][0], icon="globo"), ntp()["nodes"][1]]))

    def test_six_nodes_rejected(self):
        nodes = [{"id": f"n{i}", "label": "Nodo", "color": "cyan", "word": "cliente"} for i in range(6)]
        with self.assertRaisesRegex(ValueError, "de 2 a 5 nodos.*Cuatro marcas de tiempo"):
            self.score(ntp(arrange="linea", nodes=nodes, edges=[], marks=[]))
        long = [dict(ntp()["nodes"][0], label="palabra " * 12), ntp()["nodes"][1]]
        with self.assertRaisesRegex(ValueError, "no cabe en un nodo.*Cuatro marcas de tiempo"):
            self.score(ntp(nodes=long))

    def test_each_element_enters_on_its_word_and_stays(self):
        score = self.with_next(ntp())
        end = 400  # the next beat
        elements = {
            "Nodo · cli": "cliente",
            "Cliente": "cliente",
            "Nodo · srv": "servidor",
            "Servidor NTP": "servidor",
            "Flecha · cli → srv": "que",
            "petición": "que",
            "Flecha · srv → cli": "responde",
            "respuesta": "responde",
            "T1": "con",
            "T2": "su",
            "T3": "marca",
            "T4": "corrige",
        }
        from keys import sample

        for name, word in elements.items():
            with self.subTest(name):
                rows = rows_named(score, name)
                self.assertTrue(rows, name)
                self.assertEqual(span(rows), (at(word), end))
                # Fully visible ten frames after its word, and still there just before the next beat.
                live = [r for r in rows if r["a"] <= at(word) + 12 < r["b"]]
                self.assertTrue(live)
                if live[0].get("keys"):
                    self.assertEqual(sample(live[0], at(word) + 12)[3], 1)

    def test_extremos_matches_ntp_shape(self):
        score = self.score(ntp())
        go, back = rows_named(score, "Flecha · cli → srv")[-1], rows_named(score, "Flecha · srv → cli")[-1]
        cli, srv = rows_named(score, "Nodo · cli")[0], rows_named(score, "Nodo · srv")[0]
        self.assertEqual(cli["y"], srv["y"])
        self.assertLess(cli["x"], srv["x"])
        self.assertEqual(back["y"] - go["y"], 2 * diagram.LANE)  # outgoing on top, return below
        self.assertEqual(go.get("angle", 0), 0)
        self.assertEqual(back["angle"], 180)
        for arrow in (go, back):
            self.assertGreaterEqual(arrow["x"] - arrow["width"] / 2, cli["x"] + cli["width"] / 2)
            self.assertLessEqual(arrow["x"] + arrow["width"] / 2, srv["x"] - srv["width"] / 2)
        marks = {t: rows_named(score, t)[0] for t in ("T1", "T2", "T3", "T4")}
        self.assertLess(marks["T1"]["y"], go["y"])
        self.assertLess(marks["T2"]["y"], go["y"])
        self.assertGreater(marks["T3"]["y"], back["y"])
        self.assertGreater(marks["T4"]["y"], back["y"])
        self.assertLess(marks["T1"]["x"], marks["T2"]["x"])  # along the outgoing arrow
        self.assertGreater(marks["T3"]["x"], marks["T4"]["x"])  # along the return arrow
        label = rows_named(score, "petición")[0]
        self.assertLess(label["y"], go["y"])
        self.assertGreater(rows_named(score, "respuesta")[0]["y"], back["y"])

    def test_arrows_grow_from_their_origin(self):
        score = self.score(ntp())
        grow, steady = rows_named(score, "Flecha · srv → cli")
        self.assertEqual(grow["a"], at("responde"))
        self.assertGreater(grow["grow"], 0)
        self.assertEqual(grow["width"], steady["width"])
        self.assertEqual((grow["x"], grow["y"], grow["angle"]), (steady["x"], steady["y"], steady["angle"]))
        self.assertEqual(grow["b"], steady["a"])  # the head appears when the shaft is complete
        self.assertNotEqual(grow["path"], steady["path"])
        self.assertNotIn("keys", grow)
        nodes = [{"id": "a", "label": "Núcleo", "color": "cyan", "word": "cliente"},
                 {"id": "b", "label": "Acceso", "color": "coral", "word": "pregunta"}]  # fmt: skip
        edges = [{"from": "a", "to": "b", "word": "hora"}]
        down = self.score(ntp(arrange="pila", nodes=nodes, edges=edges, marks=[]), n=360, cues={"c1": 5})
        self.assertEqual(rows_named(down, "Flecha · a → b")[0]["angle"], 90)

    def test_order_and_reference_errors(self):
        cases = [
            ("La flecha entra antes que sus nodos · cli → srv", dict(edges=[{"from": "cli", "to": "srv", "word": "pregunta"}], marks=[])),
            ("La marca entra antes que su flecha · T1", dict(marks=[{"edge": 1, "text": "T1", "word": "que", "side": "top"}])),
            ("Nodo desconocido · xx", dict(edges=[{"from": "cli", "to": "xx", "word": "que"}], marks=[])),
            ("Flecha desconocida · 7", dict(marks=[{"edge": 7, "text": "T1", "word": "con", "side": "top"}])),
            ("Lado de marca desconocido", dict(marks=[{"edge": 0, "text": "T1", "word": "con", "side": "left"}])),
            ("Color de nodo desconocido · verde", dict(nodes=[dict(ntp()["nodes"][0], color="verde"), ntp()["nodes"][1]])),
            ("Falta la palabra", dict(nodes=[{k: v for k, v in ntp()["nodes"][0].items() if k != "word"}, ntp()["nodes"][1]])),
            ("Disposición desconocida", dict(arrange="zigzag")),
        ]  # fmt: skip
        for message, extra in cases:
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.score(ntp(**extra))
        # Every error of a diagram names its beat.
        with self.assertRaisesRegex(ValueError, "Nodo desconocido · xx · diagrama «Cuatro marcas de tiempo»"):
            self.score(ntp(edges=[{"from": "cli", "to": "xx", "word": "que"}], marks=[]))
        three = [{"id": k, "label": k.upper(), "color": "cyan", "word": w} for k, w in (("a", "cliente"), ("b", "pregunta"), ("c", "la"))]
        with self.assertRaisesRegex(ValueError, "La flecha cruza otro nodo · a → c"):
            self.score(ntp(arrange="linea", nodes=three, edges=[{"from": "a", "to": "c", "word": "hora"}], marks=[]))

    def test_style_layout_and_version(self):
        with self.assertRaisesRegex(ValueError, "Un diagrama usa la composición «diagrama» con el estilo «diagram»"):
            self.score(ntp(style="normal"))
        with self.assertRaisesRegex(ValueError, "Un diagrama usa la composición «diagrama» con el estilo «diagram»"):
            self.score(ntp(layout="lateral"))
        with self.assertRaisesRegex(ValueError, "Los diagramas exigen la versión 2"):
            self.score(ntp(), version=1)
        with self.assertRaisesRegex(ValueError, "Un diagrama no lleva"):
            self.score(ntp(detail="Algo más"))
        with self.assertRaisesRegex(ValueError, "Un diagrama no lleva"):
            self.score(ntp(motion="connect"))
        for field in ("pins", "rings"):
            with self.subTest(field), self.assertRaisesRegex(ValueError, "Un diagrama no lleva " + field):
                self.score(ntp(**{field: [{"anchor": "CPD", "word": "hora"}]}))

    def test_vertical_arrow_label_and_mark_on_one_side(self):
        # In `pila` an unpaired arrow puts its label on the right, as a `bottom` mark: the mark steps one row out.
        nodes = [{"id": "a", "label": "Núcleo", "color": "cyan", "word": "cliente"},
                 {"id": "b", "label": "Acceso", "color": "coral", "word": "pregunta"}]  # fmt: skip
        edges = [{"from": "a", "to": "b", "label": "enlace", "word": "hora"}]
        marks = [{"edge": 0, "text": "T1", "word": "al", "side": "bottom"}]
        score = self.score(ntp(arrange="pila", nodes=nodes, edges=edges, marks=marks), n=360, cues={"c1": 5})
        label, mark = rows_named(score, "enlace")[0], rows_named(score, "T1")[0]
        self.assertGreaterEqual(abs(mark["y"] - label["y"]), 42)
        self.assertEqual(mark["x"], label["x"])

    def test_the_collect_pass_builds_the_diagram(self):
        beat = ntp(travel=[{"icon": "envelope", "path": [{"node": "cli"}, {"node": "srv"}], "from": "marca", "to": "reloj"}])
        score = self.score(beat, collect_only=True)
        self.assertEqual(len(rows_named(score, "Flecha · cli → srv")), 2)
        self.assertFalse([r for r in score["items"] if r.get("role") == "traveller"])  # placed by the full pass only

    def test_no_model_on_a_diagram_and_it_fades_back(self):
        score = self.with_next(ntp())
        self.assertFalse(models_in(score, 0, 400))
        (back,) = models_in(score, 400, 600)
        self.assertEqual(back["a"], 400)
        self.assertTrue(back.get("fade") or (back.get("keys") and back["keys"][0][4] == 0))
        self.assertEqual([b["layout"] for b in score["beats"]], ["diagrama", "lateral"])

    def test_the_body_is_never_empty_around_a_diagram(self):
        from layout import blank_frames

        # Without a model, the headline's slide from alpha 0 and every row's exit to 0 left empty frames
        # (QA: «Fotograma negro»). The largest label keeps its slide at full alpha and is cut, not faded.
        score = self.with_next(ntp())
        self.assertEqual(blank_frames(score), [])
        (head,) = rows_named(score, "Cuatro marcas de tiempo")
        self.assertEqual(head["keys"][0][4], 1)
        self.assertNotEqual(head["keys"][0][2], head["keys"][1][2])  # it still slides in
        self.assertEqual(head["keys"][-1][4], 1)  # and is cut at the end instead of fading out

    def test_a_reading_pause_after_a_diagram_shows_the_model_without_a_blink(self):
        pause = {"from": 400, "durationInFrames": 60, "q": "¿Qué marca falta?"}
        score = self.score(ntp(), think=[pause], cues={"c1": 5})
        during, after = sorted(models_in(score, 400, 600), key=lambda r: r["a"])
        self.assertEqual((during["a"], after["a"]), (400, 460))
        self.assertEqual(during["fade"], 6)  # C5: back after the diagram, the model fades in instead of popping
        self.assertFalse(after.get("fade"))  # same model, already on screen: no fade from black
        self.assertFalse(after.get("keys") and after["keys"][0][4] == 0)


def models_in(score, lo, hi):
    return [r for r in score["items"] if r["kind"] == "model" and r["a"] < hi and r["b"] > lo]


class DiagramTravellerTests(DiagramScene):
    """{"node": id} points (spec §3): the node's centre on screen, once the node is visible."""

    def trip(self, path, start, end):
        return {"icon": "envelope", "path": path, "from": start, "to": end}

    def test_traveller_reaches_node_centres(self):
        from keys import sample

        beat = ntp(travel=[self.trip([{"node": "cli"}, {"node": "srv"}], "marca", "reloj")])
        score = self.score(beat)
        (row,) = [r for r in score["items"] if r.get("role") == "traveller"]
        for frame, node in ((at("marca"), "cli"), (at("reloj"), "srv")):
            box = rows_named(score, "Nodo · " + node)[-1]
            got = sample(row, frame)
            self.assertAlmostEqual(got[0], box["x"], delta=0.5)
            self.assertAlmostEqual(got[1], box["y"], delta=0.5)
        # Above every diagram image on screen with it, below the labels.
        under = [r for r in score["items"] if r["kind"] == "image" and r is not row and r["a"] < row["b"] and r["b"] > row["a"]]
        self.assertTrue(all(r["ch"] < row["ch"] for r in under))
        self.assertLess(row["ch"], 30)

    def test_traveller_arrival_rings_and_a_diagram_never_whooshes(self):
        beat = ntp(travel=[self.trip([{"node": "cli"}, {"node": "srv"}], "marca", "reloj")])
        score = self.score(beat, {"at": "c2", "big": "Vuelve la maqueta"})
        self.assertEqual(score["sfx"], [["ping2", at("reloj"), "llegada"]])
        self.assertEqual(self.score(dict(beat, sfx=False))["sfx"], [])

    def test_traveller_needs_a_visible_node(self):
        beat = ntp(travel=[self.trip([{"node": "cli"}, {"node": "srv"}], "pregunta", "hora")])
        with self.assertRaisesRegex(ValueError, "El viajero llega al nodo antes de que aparezca · srv"):
            self.score(beat)
        middle = ntp(travel=[self.trip([{"node": "cli"}, {"node": "srv"}, [960, 700]], "pregunta", "servidor")])
        with self.assertRaisesRegex(ValueError, "antes de que aparezca · srv"):
            self.score(middle)  # an untimed point in the middle is checked as well

    def test_node_and_anchor_rejections(self):
        with self.assertRaisesRegex(ValueError, "Nodo desconocido · zz"):
            self.score(ntp(travel=[self.trip([{"node": "cli"}, {"node": "zz"}], "marca", "reloj")]))
        with self.assertRaisesRegex(ValueError, "Ancla en un diagrama sin maqueta · CPD"):
            self.score(ntp(travel=[self.trip([{"node": "cli"}, {"anchor": "CPD"}], "marca", "reloj")]))


if __name__ == "__main__":
    unittest.main()
