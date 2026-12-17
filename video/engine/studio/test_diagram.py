import unittest

import diagram


class DiagramGeometry(unittest.TestCase):
    def test_layouts_fit_stage(self):
        for kind in diagram.KINDS:
            counts = (2,) if kind == "extremos" else range(2, 6)
            for n in counts:
                with self.subTest(kind=kind, n=n):
                    points = diagram.place(kind, n)
                    self.assertEqual(len(points), n)
                    boxes = diagram.node_boxes(kind, n)
                    self.assertTrue(diagram.fits(boxes))
                    for x0, y0, x1, y1 in boxes:
                        self.assertTrue(110 <= x0 and x1 <= 1810 and 250 <= y0 and y1 <= 800)
                    # a 40 px label must fit inside the box it is drawn in
                    self.assertGreaterEqual(diagram.NODE_H, 40 * 1.3)

    def test_arrows_between_neighbours_are_long_enough(self):
        for kind in ("linea", "pila"):
            pts = diagram.place(kind, 5)
            for a, b in zip(pts, pts[1:]):
                x0, y0, x1, y1 = diagram.edge(a, b)
                self.assertGreaterEqual(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5, 30)
        c, *rest = diagram.place("estrella", 5)
        for p in rest:
            diagram.edge(c, p)

    def test_overlap_detected(self):
        self.assertFalse(diagram.fits([(110, 250, 300, 340), (290, 300, 500, 400)]))
        self.assertFalse(diagram.fits([(0, 250, 300, 340)]))

    def test_six_nodes_rejected(self):
        for n in (0, 1, 6):
            with self.assertRaisesRegex(ValueError, "de 2 a 5 nodos"):
                diagram.place("linea", n)
        with self.assertRaises(ValueError):
            diagram.place("zigzag", 3)

    def test_extremos_matches_ntp_shape(self):
        a, b = diagram.place("extremos", 2)
        self.assertEqual(a[1], b[1])
        self.assertLess(a[0], b[0])
        go = diagram.edge(a, b, paired=True)
        back = diagram.edge(b, a, back=True)
        self.assertLess(go[1], back[1])  # outgoing on top, return below
        self.assertEqual(go[1], go[3])
        self.assertEqual(back[1], back[3])
        self.assertLess(go[0], go[2])
        self.assertGreater(back[0], back[2])  # return arrow points left
        boxes = diagram.node_boxes("extremos", 2)
        self.assertGreaterEqual(go[0], boxes[0][2])  # clipped outside node boxes
        self.assertLessEqual(go[2], boxes[1][0])

    def test_unpaired_edge_is_centred_and_vertical_edge_clips(self):
        a, b = diagram.place("pila", 2)
        x0, y0, x1, y1 = diagram.edge(a, b)
        self.assertEqual((x0, x1), (a[0], b[0]))
        boxes = diagram.node_boxes("pila", 2)
        self.assertGreaterEqual(y0, boxes[0][3])
        self.assertLessEqual(y1, boxes[1][1])


if __name__ == "__main__":
    unittest.main()
