"""Anchors: 3D points projected to the pose image without Blender, and then to the screen."""

import tempfile
import unittest
from math import cos, radians, sin
from pathlib import Path
from types import SimpleNamespace

import resources  # noqa: F401 - adds the dependencies of the studio to the path
from PIL import Image

from anchors import checked, project, read_anchors, read_camera, screen
from cache import HERE, Cache
from font_store import fonts
from graphics import Artwork
from keys import sample
from layout import Board, check_motion, late_pose, overlaps, scene_score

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

    def test_a_maquette_without_camera_fails_in_spanish(self):
        # C10: anchors need the maquette's CAMERA; without it, a Spanish error instead of tuple(None).
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "maquetas").mkdir()
            (Path(tmp) / "maquetas" / "suelta.py").write_text("ANCHORS = {}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "La maqueta no declara CAMERA · suelta"):
                read_camera("suelta", Path(tmp))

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
        # Three servers by default; D appears with `units: 4` (see test_options_reach_the_layout).
        "balanceo": {"cliente", "vip", "lb1", "lb2", "A", "B", "C", "foco", "fault", "backup", "fill", "vuelta", "directo"},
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

    def test_options_reach_the_layout(self):
        from cache import HERE, load

        library = set(load(HERE / "library.json")["anchors"]["balanceo"])
        self.assertEqual(set(read_anchors("balanceo", options={"units": 4})), library)
        self.assertEqual(set(checked("balanceo", {"units": 4})), library)
        two = checked("balanceo", {"units": 2})
        self.assertEqual(library - set(two), {"C", "D"})
        # The row is re-centred, so A moves with the number of servers.
        self.assertNotEqual(two["A"], checked("balanceo", {"units": 4})["A"])
        # A layout that takes options may show fewer anchors than the library, never one it does not list.
        with self.assertRaises(ValueError):
            checked("balanceo", {"units": 4}, {"balanceo": sorted(library - {"D"})})
        # Layouts without options still have to match the library exactly.
        with self.assertRaises(ValueError):
            checked("sede", {}, {"sede": sorted(read_anchors("sede")) + ["extra"]})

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



class PinRingTests(unittest.TestCase):
    """Pins and rings over a model strip (version 2)."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.tmp = Path(tmp.name)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))
        cls.pose = cls.tmp / "pose.png"
        image = Image.new("RGBA", (1120, 1024), (0, 0, 0, 0))
        image.paste((200, 200, 200, 255), (0, 100, 1120, 924))
        image.save(cls.pose)

    def board(self, box=(964, 100, 1826, 880)):
        b = Board(self.art, "p", 900)
        i = b.model(0, 900, "network", [1], box=list(box))
        return b, i

    def pins(self, b):
        return [r for r in b.items if r.get("role") == "pin"]

    def test_pin_label_outside_opaque_box(self):
        b, i = self.board()
        b.text(0, 900, 105, 407, "Una idea", 90, 807)
        b.pin(i, [400, 400], "DIST1", "Distribución uno", 20, 400)
        label = next(r for r in self.pins(b) if r["kind"] == "text")
        stroke = next(r for r in self.pins(b) if r["kind"] == "image")
        self.assertGreaterEqual(label["size"], 40)
        self.assertFalse(overlaps(label["box"], b.items[i]["box"]))
        self.assertFalse(overlaps(label["box"], b.items[1]["box"]))
        with Image.open(self.art.media[stroke["path"]]) as image:
            self.assertEqual(min(image.size), 3)
        # It enters and leaves with keys on x/y/alpha only.
        self.assertEqual({k[3] for k in label["keys"]}, {1})
        self.assertEqual((label["keys"][0][4], label["keys"][-1][4]), (0, 0))
        check_motion(b.data)

    def gap_to_stroke(self, stroke, point, f):
        """Perpendicular distance from a point to the stroke's centre line (a segment) at frame f."""
        with Image.open(self.art.media[stroke["path"]]) as image:
            w, h = image.size
        cx, cy, _, _ = sample(stroke, f)
        dx, dy = (w / 2, 0) if w > h else (0, h / 2)
        (x0, y0), (x1, y1) = (cx - dx, cy - dy), (cx + dx, cy + dy)
        t = ((point[0] - x0) * (x1 - x0) + (point[1] - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)
        t = min(1, max(0, t))
        return ((point[0] - x0 - t * (x1 - x0)) ** 2 + (point[1] - y0 - t * (y1 - y0)) ** 2) ** 0.5

    def follows(self, b, i, anchor, at, end):
        label = next(r for r in self.pins(b) if r["kind"] == "text")
        stroke = next(r for r in self.pins(b) if r["kind"] == "image")
        lx0, ly0 = sample(label, at + 10)[:2]
        sx0, sy0 = sample(stroke, at + 10)[:2]
        worst = 0
        for f in range(at + 10, end):  # from the end of the slide to the last frame of the pin
            point = screen(anchor, b.items[i], f)
            worst = max(worst, self.gap_to_stroke(stroke, point, f))
            lx, ly = sample(label, f)[:2]
            sx, sy = sample(stroke, f)[:2]
            self.assertAlmostEqual(lx - lx0, sx - sx0, delta=1.5, msg=f)
            self.assertAlmostEqual(ly - ly0, sy - sy0, delta=1.5, msg=f)
        self.assertLessEqual(worst, 1.5)
        return label, stroke

    def test_stroke_is_a_three_pixel_image_that_meets_the_anchor_at_every_frame(self):
        b, i = self.board()
        b.push(i, 0, 900, focus=(1000, 900))  # far from the anchor, so the anchor really moves
        b.pin(i, [100, 300], "DIST1", "DIST1", 20, 600)  # below the header row (PIN_TOP)
        moved = {screen([100, 300], b.items[i], f) for f in (30, 300, 590)}
        self.assertGreater(max(p[0] for p in moved) - min(p[0] for p in moved), 5)
        label, stroke = self.follows(b, i, [100, 300], 20, 600)
        with Image.open(self.art.media[stroke["path"]]) as image:
            self.assertEqual(min(image.size), 3)
        # A linear push is mirrored with a few keys, not one per frame.
        self.assertLess(len(label["keys"]), 12)
        self.assertTrue(label.get("linear") and stroke.get("linear"))

    def test_pin_follows_a_sine_eased_move_exactly(self):
        for frames, shift in ((10, 100), (40, 600)):
            b, i = self.board()
            b.move(i, 60, frames, 1395 - shift, 488)
            b.pin(i, [300, 400], "DIST1", "DIST1", 20, 600)
            a0, a1 = screen([300, 400], b.items[i], 59), screen([300, 400], b.items[i], 60 + frames)
            self.assertGreater(abs(a1[0] - a0[0]), 50)
            self.follows(b, i, [300, 400], 20, 600)

    def test_pin_follows_a_move_during_its_own_slide(self):
        b, i = self.board()
        b.move(i, 22, 12, 1295, 488)  # starts inside the pin's slide (frames 20-30)
        b.pin(i, [300, 400], "DIST1", "DIST1", 20, 600)
        self.follows(b, i, [300, 400], 20, 600)

    def test_static_strip_adds_no_extra_keys(self):
        b, i = self.board()
        b.pin(i, [100, 100], "DIST1", "DIST1", 20, 400)
        label = next(r for r in self.pins(b) if r["kind"] == "text")
        stroke = next(r for r in self.pins(b) if r["kind"] == "image")
        # entry, end of slide, start of exit, last frame
        self.assertEqual([k[0] for k in label["keys"]], [20, 30, 392, 399])
        self.assertEqual([k[0] for k in stroke["keys"]], [20, 30, 392, 399])

    def test_pin_needs_the_model_box(self):
        b = Board(self.art, "p", 900)
        i = b.model(0, 900, "network", [1])
        with self.assertRaises(ValueError) as caught:
            b.pin(i, [400, 400], "DIST1", "DIST1", 20, 400)
        self.assertEqual(str(caught.exception), "Falta la caja de la maqueta · DIST1")

    def test_ring_off_stage_is_refused(self):
        b, i = self.board()
        with self.assertRaises(ValueError) as caught:
            b.ring(i, [1100, 100], "CPD", 30)  # far right of the pose: the ring would leave x 1880
        self.assertEqual(str(caught.exception), "Sin sitio para el anillo · CPD")

    def test_pin_without_room_names_anchor(self):
        b, i = self.board(box=(900, 60, 1880, 870))
        b.text(0, 900, 105, 407, "Texto" * 3, 90, 807)
        b.text(0, 900, 105, 500, "Otro texto largo en la columna", 70, 807)
        b.text(0, 900, 105, 300, "Tercero", 70, 790)
        with self.assertRaises(ValueError) as caught:
            b.pin(i, [1090, 500], "DIST2", "Distribución dos", 20, 400)
        self.assertEqual(str(caught.exception), "Sin sitio para el rótulo · DIST2")

    def test_pin_avoids_blocked_rectangles(self):
        low = (964, 300, 1826, 880)  # room above the model, under the header row, for the second side
        b, i = self.board(low)
        b.pin(i, [400, 400], "DIST1", "Distribución uno", 20, 400)
        free = next(r for r in self.pins(b) if r["kind"] == "text")["box"]
        c, j = self.board(low)
        with self.assertRaisesRegex(ValueError, "Sin sitio para el rótulo"):
            c.pin(j, [400, 400], "DIST1", "Distribución uno", 20, 400, None, [[0, 0, 1920, 1080]])
        d, k = self.board(low)
        d.pin(k, [400, 400], "DIST1", "Distribución uno", 20, 400, None, [free])
        moved = next(r for r in self.pins(d) if r["kind"] == "text")["box"]
        self.assertFalse(overlaps(moved, free))

    def test_pin_goes_to_the_side_the_design_asks_for(self):
        spots = {}
        for side in (None, "derecha", "izquierda"):
            b, i = self.board((700, 300, 1200, 880))
            b.pin(i, [400, 400], "DIST1", "DIST1", 20, 400, side=side)
            spots[side] = next(r for r in self.pins(b) if r["kind"] == "text")["box"]
        self.assertEqual(spots[None], spots["derecha"])
        self.assertLess(spots["izquierda"][2], 700)
        b, i = self.board((40, 300, 1200, 880))
        with self.assertRaisesRegex(ValueError, "Sin sitio para el rótulo"):
            b.pin(i, [400, 400], "DIST1", "DIST1", 20, 400, side="izquierda")
        with self.assertRaisesRegex(ValueError, "Lado de rótulo desconocido"):
            b.pin(i, [400, 400], "DIST1", "DIST1", 20, 400, side="left")

    def test_pin_keeps_a_margin_from_other_text(self):
        low = (964, 300, 1826, 880)
        b, i = self.board(low)
        b.pin(i, [400, 400], "DIST1", "Distribución uno", 20, 400)
        alone = next(r for r in self.pins(b) if r["kind"] == "text")["box"]
        d, k = self.board(low)
        d.text(0, 900, alone[0], alone[3] + 30, "Otra idea", 40, 600)
        other = d.items[-1]["box"]
        self.assertTrue(0 < other[1] - alone[3] < 24, other)  # without the margin the pin would sit right there
        d.pin(k, [400, 400], "DIST1", "Distribución uno", 20, 400)
        label = next(r for r in self.pins(d) if r["kind"] == "text")["box"]
        grown = [label[0] - 23, label[1] - 23, label[2] + 23, label[3] + 23]
        self.assertFalse(overlaps(grown, other))

    def test_ring_runs_12_to_15_frames_once(self):
        b, i = self.board()
        b.ring(i, [500, 500], "CPD", 30)
        (ring,) = [r for r in b.items if r.get("role") == "ring"]
        self.assertTrue(12 <= ring["b"] - ring["a"] <= 15)
        keys = ring["keys"]
        self.assertLess(keys[-1][0], ring["b"])
        scales = [k[3] for k in keys]
        alphas = [k[4] for k in keys]
        self.assertEqual(scales, sorted(scales))
        self.assertLessEqual(max(scales), 1.0)
        self.assertEqual((alphas[0], alphas[-1]), (1, 0))
        self.assertEqual(alphas, sorted(alphas, reverse=True))

    def test_hidden_part_fails_in_spanish_and_shows_once_whole(self):
        b = Board(self.art, "p", 900)
        poses = [1] * 100 + list(range(37, 59))
        self.assertIsNone(late_pose("leafspine", "hoja-1"))
        self.assertIsNone(late_pose("sinmaqueta", "x"))
        i = b.model(0, 900, "leafspine", poses, box=[964, 100, 1826, 880])
        late = late_pose("leafspine", "espina-4")
        self.assertEqual(late, 45)  # read from the miniature's LATE_ANCHORS literal
        with self.assertRaises(ValueError) as caught:
            b.ring(i, [800, 300], "espina-4", 20, late)
        self.assertEqual(str(caught.exception), "Ancla oculta en esa pose · espina-4 (visible desde la pose 45)")
        with self.assertRaises(ValueError):
            b.pin(i, [800, 300], "espina-4", "Cuarta espina", 90, 400, late)
        b.ring(i, [800, 300], "espina-4", 140, late)
        self.assertEqual(len([r for r in b.items if r.get("role") == "ring"]), 1)


class SceneAnchorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.tmp = Path(tmp.name)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def score(self, beats, assets, version=2, poses=False, frames=900):
        tl = {
            "scenes": [{"id": "s", "from": 0, "end": frames, "durationInFrames": frames}],
            "segments": [{"id": "t", "from": 12}],
            "think": [],
            "questions": [],
            "cues": {"c1": 5, "c2": 400},
        }
        sc = {"id": "s", "title": "El tiempo", "takes": [{"id": "t"}], "art": {"modelId": "network", "beats": beats}}
        if poses:
            self.art.pose_box = lambda uid, frame: [0, 100, 1120, 924]
        try:
            return scene_score(self.art, sc, tl, assets, "opo", ["s"], version=version)
        finally:
            if poses:
                del self.art.pose_box

    def rings(self, score):
        # The synthetic opening beat of a scene without an early cue may ring too: look at the beat at c2 only.
        return [r for r in score["items"] if r.get("role") == "ring" and r["a"] >= 400]

    def test_auto_ring_when_anchor_matches_motion(self):
        beats = [{"at": "c1", "big": "Una idea"}, {"at": "c2", "big": "Pasa algo", "motion": "single"}]
        with_anchor = {"network": {"clips": {"single": [1, 38]}, "anchors": {"single": [700, 400]}}}
        without = {"network": {"clips": {"single": [1, 38]}, "anchors": {"otra": [700, 400]}}}
        (ring,) = self.rings(self.score(beats, with_anchor))
        self.assertEqual(ring["a"], 400)
        self.assertEqual(self.rings(self.score(beats, without)), [])
        self.assertEqual(self.rings(self.score(beats, {"network": {"clips": {"single": [1, 38]}}})), [])

    def test_still_beat_gets_no_automatic_ring(self):
        beats = [{"at": "c2", "big": "Pasa", "motion": "single", "still": True, "stillWhy": "Se lee el cuadro"}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"single": [700, 400]}}}
        self.assertEqual(self.rings(self.score(beats, assets)), [])

    def test_explicit_ring_replaces_the_automatic_one(self):
        beats = [{"at": "c2", "big": "Pasa", "motion": "single", "rings": [{"anchor": "single"}]}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"single": [700, 400]}}}
        self.assertEqual(len(self.rings(self.score(beats, assets))), 1)

    def test_version_1_ignores_pins_and_rings(self):
        beats = [{"at": "c2", "big": "Pasa", "motion": "single", "pins": [{"anchor": "single", "text": "Aquí"}]}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"single": [700, 400]}}}
        score = self.score(beats, assets, version=1)
        self.assertFalse([r for r in score["items"] if r.get("role") in ("pin", "ring")])

    def test_pin_in_a_scene_follows_the_pushed_strip(self):
        beats = [{"at": "c1", "big": "Una idea", "pins": [{"anchor": "DIST1", "text": "DIST1"}]}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"DIST1": [300, 400]}}}
        score = self.score(beats, assets, poses=True, frames=440)
        (strip,) = [r for r in score["items"] if r["kind"] == "model"]
        (label,) = [r for r in score["items"] if r.get("role") == "pin" and r["kind"] == "text"]
        self.assertFalse(overlaps(label["box"], strip["box"]))
        self.assertEqual(label["a"], 5)
        self.assertGreater(label["b"] - label["a"], 100)
        (stroke,) = [r for r in score["items"] if r.get("role") == "pin" and r["kind"] == "image"]
        self.assertTrue(strip["keys"])
        with Image.open(self.art.media[stroke["path"]]) as image:
            half_w, half_h = image.size[0] / 2, image.size[1] / 2
        for f in range(label["a"] + 10, label["b"]):
            ax, ay = screen([300, 400], strip, f)
            cx, cy, _, _ = sample(stroke, f)
            gap = max(abs(ax - cx) - half_w, abs(ay - cy) - half_h, 0)
            self.assertLessEqual(gap, 1.5, f)

    def test_word_without_a_cue_fails(self):
        beats = [{"big": "Una idea", "pins": [{"anchor": "DIST1", "text": "DIST1", "word": "hora"}]}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"DIST1": [300, 400]}}}
        with self.assertRaises(ValueError) as caught:
            self.score(beats, assets, poses=True)
        self.assertEqual(str(caught.exception), "Palabra sin marca en el paso · hora · paso «Una idea»")

    def test_traveller_ring_is_drawn_once_at_the_arrival_frame(self):
        from test_default_motion import ANCHORED, BASE, SPOKEN, spoken_clock, trip

        def run(**extra):
            take = {"id": "t", "display": SPOKEN, "cues": [{"id": "c1", "displayIndex": 0}]}
            beat = {"at": "c1", "big": "El viaje", "travel": [trip(**extra)]}
            sc = {**BASE, "takes": [take], "art": {"modelId": "network", "beats": [beat]}}
            return scene_score(self.art, sc, spoken_clock(600), ANCHORED, "opo", ["s"], version=2)

        score = run(ring=True)
        (ring,) = [r for r in score["items"] if r.get("role") == "ring"]
        (traveller,) = [r for r in score["items"] if r.get("role") == "traveller"]
        arrival = max(k[0] for k in traveller["keys"] if k[4] == 1)
        self.assertEqual(ring["a"], arrival)
        self.assertEqual([r for r in run()["items"] if r.get("role") == "ring"], [])

    def test_unknown_anchor_is_named(self):
        beats = [{"at": "c1", "big": "Una idea", "rings": [{"anchor": "CPD"}]}]
        assets = {"network": {"clips": {"single": [1, 38]}, "anchors": {"DIST1": [300, 400]}}}
        with self.assertRaises(ValueError) as caught:
            self.score(beats, assets)
        self.assertEqual(str(caught.exception), "Ancla desconocida · CPD · paso «Una idea» (c1)")


if __name__ == "__main__":
    unittest.main()
