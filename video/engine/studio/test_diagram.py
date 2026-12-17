import unittest
from pathlib import Path

from PIL import ImageFont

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


if __name__ == "__main__":
    unittest.main()
