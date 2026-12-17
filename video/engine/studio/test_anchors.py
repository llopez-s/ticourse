"""Anchors: 3D points projected to the pose image without Blender, and then to the screen."""

import unittest
from math import cos, radians, sin

from anchors import checked, project, read_anchors, read_camera, screen

CAMERA = (7.9, 1.75, 24, 15)


class ProjectionTests(unittest.TestCase):
    def test_target_projects_to_centre(self):
        for options in ({}, {"angle": 70, "elevation": 40}, {"angle": -30, "elevation": 0}, {"width": 5}):
            x, y = project((0, 0, CAMERA[1]), CAMERA, options)
            self.assertAlmostEqual(x, 560, delta=0.5)
            self.assertAlmostEqual(y, 512, delta=0.5)

    def test_width_sets_pixels_per_unit(self):
        for width in (7.9, 4.0):
            x, y = project((1, 0, CAMERA[1]), CAMERA, {"angle": 0, "elevation": 0, "width": width})
            self.assertAlmostEqual(x, 560 + 1120 / width, delta=0.01)
            self.assertAlmostEqual(y, 512, delta=0.01)

    def test_up_is_up_on_screen(self):
        _, y = project((0, 0, CAMERA[1] + 1), CAMERA, {"angle": 0, "elevation": 0})
        self.assertLess(y, 512)

    def test_depth_follows_view_direction(self):
        # Moving toward the camera on the ground plane drops the point on screen at positive elevation.
        a, e = radians(24), radians(15)
        toward = (sin(a), -cos(a), 0)
        _, y = project((toward[0], toward[1], CAMERA[1]), CAMERA, {})
        self.assertGreater(y, 512)

    def test_scale_multiplies_the_point(self):
        full = project((1, 0.5, 2), CAMERA, {"scale": 1})
        half = project((0.5, 0.25, 1), CAMERA, {"scale": 2})
        self.assertAlmostEqual(full[0], half[0], delta=0.01)
        self.assertAlmostEqual(full[1], half[1], delta=0.01)


class ScreenTests(unittest.TestCase):
    ROW = dict(x=1395, y=488, scale=0.77, keys=[[10, 1395, 488, 0.77, 1], [30, 1395, 488, 0.85, 1]])

    def test_screen_follows_push(self):
        for frame in (0, 20, 50):
            X, Y = screen([560, 512], self.ROW, frame)
            self.assertAlmostEqual(X, 1395, delta=1e-6)
            self.assertAlmostEqual(Y, 488, delta=1e-6)
        X0, _ = screen([660, 512], self.ROW, 0)
        X1, _ = screen([660, 512], self.ROW, 50)
        self.assertAlmostEqual(X0, 1395 + 100 * 0.77, delta=1e-6)
        self.assertAlmostEqual(X1, 1395 + 100 * 0.85, delta=1e-6)
        self.assertAlmostEqual((X1 - 1395) / (X0 - 1395), 0.85 / 0.77, places=6)

    def test_screen_without_keys_uses_row_scale(self):
        X, Y = screen([460, 612], dict(x=100, y=200, scale=0.5), 7)
        self.assertEqual((X, Y), (50, 250))


class LiteralTests(unittest.TestCase):
    def test_reads_literals_without_importing(self):
        found = read_anchors("campus")
        self.assertEqual(set(found), {"DIST1", "DIST2", "CPD", "planta-1", "planta-2", "planta-3"})
        self.assertEqual(read_camera("campus"), CAMERA)
        self.assertEqual(len(read_anchors("leafspine")), 8)
        self.assertEqual(read_anchors("network"), {})

    def test_library_and_literal_must_match(self):
        names = list(read_anchors("campus"))
        ok = checked("campus", {}, {"campus": names})
        self.assertEqual(set(ok), set(names))
        for name, pixel in ok.items():
            self.assertEqual(len(pixel), 2, name)
        with self.assertRaises(ValueError) as caught:
            checked("campus", {}, {"campus": names[:-1]})
        self.assertEqual(str(caught.exception), "Las anclas de la maqueta difieren de la biblioteca · campus")
        with self.assertRaises(ValueError):
            checked("campus", {}, {})

    def test_library_lists_the_literal(self):
        from cache import HERE, load

        library = load(HERE / "library.json")["anchors"]
        for name in ("campus", "leafspine"):
            self.assertEqual(sorted(library[name]), sorted(read_anchors(name)))



class PureAnchorsTests(unittest.TestCase):
    """sede and perimetro declare their points with a pure function, so no Blender is needed to read them."""

    NAMES = {
        "sede": {"sede", "CPD", "DIST1", "acceso", "router", "internet", "fault", "foco"},
        "perimetro": {"puesto", "persona", "cortafuegos", "internet", "candado", "block", "unlock", "foco"},
    }

    def test_read_without_blender(self):
        for name, names in self.NAMES.items():
            self.assertEqual(set(read_anchors(name)), names, name)
            for point in read_anchors(name).values():
                self.assertEqual(len(point), 3)

    def test_literal_is_the_unscaled_layout(self):
        from maquetas import puntos

        for name in self.NAMES:
            self.assertEqual(read_anchors(name), {k: tuple(v) for k, v in getattr(puntos, name + "_anclas")(1).items()})
            doubled = getattr(puntos, name + "_anclas")(2)
            for key, point in read_anchors(name).items():
                self.assertEqual(doubled[key], tuple(round(c * 2, 4) for c in point))

    def test_scale_is_applied_once(self):
        camera = read_camera("sede")
        point = read_anchors("sede")["DIST1"]
        one = project(point, camera, {"scale": 1})
        two = project(point, camera, {"scale": 2})
        doubled = project(tuple(c * 2 for c in point), camera, {"scale": 1})
        self.assertEqual(two, doubled)
        self.assertNotEqual(one, two)

    def test_library_lists_them(self):
        for name, names in self.NAMES.items():
            ok = checked(name, {"scale": 1.2})
            self.assertEqual(set(ok), names)

    def test_missing_anchor_function_is_a_clear_error(self):
        import tempfile
        from pathlib import Path

        for body in ('ANCHORS_FN = "no_existe"\n', "ANCHORS_FN = 3\n"):
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "maquetas").mkdir()
                (Path(tmp) / "maquetas" / "falsa.py").write_text(body, encoding="utf-8")
                with self.assertRaises(ValueError) as caught:
                    read_anchors("falsa", Path(tmp))
                self.assertEqual(str(caught.exception), "Falta la función de anclas · falsa")


if __name__ == "__main__":
    unittest.main()
