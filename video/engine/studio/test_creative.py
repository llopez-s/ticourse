"""Version 2 creative extras: curved travellers, trails, the six tone icons and ink stamps. All optional."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

import icons
import mix
from anchors import screen
from cache import HERE, Cache
from frames import schedule
from font_store import fonts
from graphics import Artwork, packet
from keys import sample
from layout import (
    ICONS, NODE_ICON, STAMP_IN, STAMP_LAYER, STAMP_OUT, TRAIL, Board, arc, scene_score, stillness,
)  # fmt: skip
from test_default_motion import ANCHORED, BASE, SPOKEN, WORD_FRAMES, models, spoken_clock, travellers, trip
from test_diagram import DiagramScene, ntp, rows_named

FLAT = {"path": [[200, 500], [1400, 500]], "stops": {}}  # leaves on «sale» (60), arrives on «centro» (280)
NEW = ("document", "folder", "key", "bell", "person", "shield")
PX = ANCHORED["network"]["anchors"]


def word(text):
    return WORD_FRAMES[SPOKEN.split().index(text)]


def role(score, name):
    return [r for r in score["items"] if r.get("role") == name]


class Media(dict):
    """Any asset has a digest: compact.identity only needs a stable value per path."""

    def __missing__(self, name):
        return "x"


class Creative(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def score(self, travel=None, n=600, version=2, **beat):
        take = {"id": "t", "display": SPOKEN, "cues": [{"id": "c1", "displayIndex": 0}]}
        step = {"at": "c1", "big": "El viaje", **({"travel": travel} if travel else {}), **beat}
        sc = {**BASE, "takes": [take], "art": {"modelId": "network", "beats": [step]}}
        return scene_score(self.art, sc, spoken_clock(n), ANCHORED, "opo", ["s"], version=version)

    def image(self, rel):
        return Image.open(self.art.media[rel]).convert("RGBA")


class ArcTests(Creative):
    def test_arc_leaves_and_arrives_on_its_words(self):
        for curve in (True, 150, -150):
            with self.subTest(curve=curve):
                score = self.score([trip(curve=curve)])
                (row,) = travellers(score)
                (strip,) = models(score)
                expected = {
                    60: screen(PX["DIST1"], strip, 60),
                    200: (700, 300),
                    280: screen(PX["CPD"], strip, 280),
                }
                for frame, (x, y) in expected.items():
                    got = sample(row, frame)
                    self.assertAlmostEqual(got[0], x, delta=0.01)
                    self.assertAlmostEqual(got[1], y, delta=0.01)
                    self.assertEqual(got[3], 1)
                self.assertEqual({k[2:] == [k[2], 1, 1] for k in row["keys"][1:-1]}, {True})

    def test_the_middle_is_above_the_line_when_positive_and_below_when_negative(self):
        for curve, y in ((120, 380), (-120, 620), (1, 499)):
            with self.subTest(curve=curve):
                (row,) = travellers(self.score([trip(**FLAT, curve=curve)]))
                self.assertEqual(sample(row, 60)[:2], (200, 500))
                self.assertEqual(sample(row, 280)[:2], (1400, 500))
                mid = sample(row, 170)  # half the frames: half the eased way, the top of the arc
                self.assertAlmostEqual(mid[0], 800, delta=0.01)
                self.assertAlmostEqual(mid[1], y, delta=0.01)
                span = [sample(row, f)[1] for f in range(61, 280)]
                self.assertTrue(all(v <= 500 for v in span) if curve > 0 else all(v >= 500 for v in span))
                self.assertTrue(all((v < 500) == (curve > 0) for v in span[20:-20]))
        (straight,) = travellers(self.score([trip(**FLAT)]))
        self.assertEqual({sample(straight, f)[1] for f in range(60, 281)}, {500})

    def test_arc_is_a_pure_function_of_its_points(self):
        points = arc([(0, 100, 400), (20, 500, 400)], 100)
        self.assertEqual(points[0], (0, 100, 400))
        self.assertEqual(points[-1], (20, 500, 400))
        self.assertEqual([p[0] for p in points], list(range(0, 21, 2)))
        self.assertAlmostEqual(min(p[2] for p in points), 300, delta=0.01)
        xs = [p[1] for p in points]
        self.assertEqual(xs, sorted(xs))
        # Eased in time: the first step is shorter than the middle one.
        self.assertLess(xs[1] - xs[0], xs[6] - xs[5])

    def test_curve_true_keeps_the_icon_on_stage(self):
        # Both ends 28 px under the top limit of an icon's centre (24 + 48): the automatic height gives way.
        top = {"path": [[300, 100], [1300, 100]], "stops": {}}
        (row,) = travellers(self.score([trip(**top, curve=True)]))
        ys = [sample(row, f)[1] for f in range(60, 281)]
        self.assertGreaterEqual(min(ys), 72)
        self.assertLess(min(ys), 100)  # still an arc
        with self.assertRaisesRegex(ValueError, "Viajero fuera del escenario · packet · paso «El viaje»"):
            self.score([trip(**top, curve=200)])  # an authored height is never changed: it fails
        # With room, the automatic height is 22 % of the leg, never above 260 px.
        (row,) = travellers(self.score([trip(**FLAT, curve=True)]))
        self.assertAlmostEqual(sample(row, 170)[1], 500 - 260, delta=0.01)
        short = {"path": [[600, 500], [1100, 500]], "stops": {}}
        (row,) = travellers(self.score([trip(**short, curve=True)]))
        self.assertAlmostEqual(sample(row, 170)[1], 500 - 110, delta=0.01)

    def test_the_arrival_is_still_the_key_before_last(self):
        for extra in ({}, {"trail": True}):
            with self.subTest(extra=extra):
                score = self.score([trip(**FLAT, curve=120, **extra)])
                (row,) = travellers(score)
                self.assertEqual(row["keys"][-2][0], 280)
                self.assertEqual(row["keys"][-2][1:], [1400, 500, 1, 1])
                self.assertEqual(row["keys"][-1][4], 0)
                self.assertEqual(score["sfx"], [["ping2", 280, "llegada"]])
        ringed = self.score([trip(curve=True, ring=True)])
        self.assertEqual(ringed["sfx"], [["ding", 280, "anillo"]])

    def test_arc_keys_run_linear_and_fades_stay_eased(self):
        (row,) = travellers(self.score([trip(**FLAT, curve=120)]))
        frames = [k[0] for k in row["keys"]]
        self.assertEqual(frames[:2], [54, 60])
        self.assertEqual(frames[1:-1], list(range(60, 281, 2)))
        self.assertEqual(row["linear"], list(range(60, 280, 2)))
        self.assertNotIn(54, row["linear"])
        self.assertNotIn(280, row["linear"])

    def test_curved_speed_limit_measures_the_arc(self):
        fast = {"path": [[200, 500], [1500, 500]], "stops": {}, "to": "la"}  # 1,300 px in 40 frames
        self.score([trip(**fast)])
        with self.assertRaisesRegex(ValueError, "Viajero demasiado rápido"):
            self.score([trip(**{**fast, "path": [[200, 500], [1700, 500]], "to": "de"}, curve=True)])
        # 1,400 px in 20 frames passes straight; the same trip along a high arc is longer than the limit allows.
        brisk = {**fast, "path": [[250, 700], [1650, 700]], "from": "la", "to": "sede"}
        self.score([trip(**brisk)])
        with self.assertRaisesRegex(ValueError, "Viajero demasiado rápido"):
            self.score([trip(**brisk, curve=400)])

    def test_invalid_curves_fail(self):
        for curve in (0, 0.0, 500, -401, "x", [100]):
            with self.subTest(curve=curve), self.assertRaisesRegex(ValueError, "Curva de viajero no válida"):
                self.score([trip(curve=curve)])
        for curve in (None, False):
            (row,) = travellers(self.score([trip(curve=curve)]))
            self.assertNotIn("linear", row)


class TrailTests(Creative):
    def test_three_ghosts_follow_one_traveller(self):
        for extra in ({}, {"curve": 120}):
            with self.subTest(extra=extra):
                score = self.score([trip(**FLAT, trail=True, **extra)])
                (row,) = travellers(score)
                ghosts = role(score, "trail")
                self.assertEqual(len(ghosts), 3)
                for ghost, (delay, alpha, scale) in zip(ghosts, TRAIL):
                    self.assertEqual(ghost["kind"], "image")
                    self.assertEqual(ghost["path"], row["path"])
                    self.assertLessEqual(ghost["b"], row["b"])
                    self.assertLessEqual(ghost["keys"][-1][0], row["keys"][-1][0])
                    self.assertEqual(ghost["a"], 60 + delay)
                    self.assertEqual(ghost["keys"][-1][0], 280 + delay)
                    self.assertEqual(ghost["keys"][0][3:], [scale, alpha])
                    self.assertEqual(ghost["keys"][-1][4], 0)
                    self.assertEqual({k[3] for k in ghost["keys"]}, {scale})
                    self.assertLess(ghost["ch"], row["ch"])  # the traveller stays on top
                    # Where the traveller was `delay` frames before, until it stops; then it dies on the spot.
                    for f in (60 + delay, 100, 171, 250, 280):
                        for got, want in zip(sample(ghost, f)[:2], sample(row, f - delay)[:2]):
                            self.assertAlmostEqual(got, want, delta=0.01)
                    self.assertEqual(sample(ghost, 280 + delay)[:2], (1400, 500))
                    self.assertLess(max(k[4] for k in ghost["keys"]), 1)
                self.assertEqual(score["sfx"], [["ping2", 280, "llegada"]])

    def test_trail_fits_in_the_shortest_exit(self):
        # The traveller needs six frames to leave after arriving, and the last ghost dies six frames behind.
        score = self.score([trip(**FLAT, trail=True)], n=287)
        (row,) = travellers(score)
        self.assertEqual(row["b"], 287)
        self.assertEqual([g["b"] for g in role(score, "trail")], [283, 285, 287])
        with self.assertRaisesRegex(ValueError, "sin tiempo para salir"):
            self.score([trip(**FLAT, trail=True)], n=286)

    def test_trail_is_true_or_false(self):
        for trail in (1, 0, "x", 3):
            with self.subTest(trail=trail), self.assertRaisesRegex(ValueError, "La estela de un viajero es true o false"):
                self.score([trip(trail=trail)])
        self.assertEqual(role(self.score([trip(trail=False)]), "trail"), [])


class IconTests(Creative):
    def paint(self, name, size, color, root):
        path = Path(root) / f"{name}-{size}-{color[1:]}.png"
        icons.PAINTERS[name](path, size, color)
        return Image.open(path)

    def test_each_painter_draws_its_own_picture(self):
        self.assertEqual(tuple(icons.PAINTERS), NEW)
        self.assertEqual(set(ICONS), {"packet", "envelope", *NEW})
        with tempfile.TemporaryDirectory() as root:
            seen = {}
            for name in NEW:
                for size in (NODE_ICON, 96):
                    im = self.paint(name, size, icons.TONES["cyan"], root)
                    self.assertEqual((im.mode, im.size), ("RGBA", (size, size)), name)
                    alpha = im.getchannel("A")
                    x0, y0, x1, y1 = alpha.getbbox()
                    self.assertGreater(max(x1 - x0, y1 - y0), size * 0.7, name)
                    self.assertGreater(min(x1 - x0, y1 - y0), size * 0.4, name)
                    self.assertEqual(alpha.getpixel((0, 0)), 0, name)
                    self.assertEqual(alpha.getpixel((size - 1, 0)), 0, name)
                    solid = sum(1 for v in alpha.tobytes() if v > 128)
                    self.assertGreater(solid, size * size * 0.2, name)
                seen[name] = im.tobytes()
            self.assertEqual(len(set(seen.values())), len(NEW))

    def test_colour_changes_the_body_and_only_the_body(self):
        def near(pixel, tone):
            rgb = tuple(int(tone[i : i + 2], 16) for i in (1, 3, 5))
            return all(abs(a - b) <= 6 for a, b in zip(pixel[:3], rgb))

        with tempfile.TemporaryDirectory() as root:
            for name in NEW:
                found = {}
                for tone, value in icons.TONES.items():
                    im = self.paint(name, 96, value, root)
                    found[tone] = im.tobytes()
                    body = sum(1 for p in im.get_flattened_data() if p[3] == 255 and near(p, value))
                    self.assertGreater(body, 96 * 96 * 0.08, f"{name} {tone}")
                    self.assertEqual(self.paint(name, 96, value, root).tobytes(), found[tone])  # deterministic
                self.assertEqual(len(set(found.values())), 3, name)
                self.assertEqual(
                    self.paint(name, 96, icons.TONES["cyan"], root).getchannel("A").tobytes(),
                    self.paint(name, 96, icons.TONES["coral"], root).getchannel("A").tobytes(),
                )

    def test_board_textures(self):
        board = Board(self.art, "p", 100)
        # The two delivered icons keep their texture name: a montage built before this change is unchanged.
        self.assertEqual(board.icon("packet", 96), self.art.texture(packet, 96))
        self.assertEqual(board.icon("packet", 96, "cyan"), self.art.texture(packet, 96))
        self.assertEqual(board.icon("key", 96), board.icon("key", 96, "cyan"))
        names = {board.icon(name, 96, tone) for name in NEW for tone in ("cyan", "amber", "coral")}
        self.assertEqual(len(names), 18)
        self.assertNotEqual(board.icon("key", 96), board.icon("key", NODE_ICON))
        self.assertEqual(self.image(board.icon("bell", 96, "amber")).size, (96, 96))
        for icon in ("packet", "envelope"):
            with self.assertRaisesRegex(ValueError, f"El icono {icon} solo va en cian"):
                board.icon(icon, 96, "amber")
        with self.assertRaisesRegex(ValueError, "Color de icono desconocido · verde"):
            board.icon("key", 96, "verde")

    def test_traveller_icon_and_colour(self):
        plain = travellers(self.score([trip(icon="document")]))[0]
        amber = travellers(self.score([trip(icon="document", color="amber")]))[0]
        cyan = travellers(self.score([trip(icon="document", color="cyan")]))[0]
        self.assertEqual(plain["name"], "Viajero · document")
        self.assertEqual(plain["path"], cyan["path"])
        self.assertNotEqual(plain["path"], amber["path"])
        self.assertNotEqual(self.image(plain["path"]).tobytes(), self.image(amber["path"]).tobytes())
        self.assertEqual({k: v for k, v in plain.items() if k != "path"}, {k: v for k, v in amber.items() if k != "path"})
        for name in NEW:
            (row,) = travellers(self.score([trip(icon=name, color="coral")]))
            self.assertEqual(self.image(row["path"]).size, (96, 96))
        self.assertEqual(travellers(self.score([trip(color="cyan")]))[0]["path"], self.art.texture(packet, 96))
        cases = [
            ("El icono packet solo va en cian", trip(color="amber")),
            ("El icono envelope solo va en cian", trip(icon="envelope", color="coral")),
            ("Color de viajero desconocido · verde", trip(icon="key", color="verde")),
            ("Color de viajero desconocido · verde", trip(color="verde")),
            ("Icono de viajero desconocido · llave", trip(icon="llave")),
        ]
        for message, spec in cases:
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.score([spec])


class NodeIconTests(DiagramScene):
    def test_a_new_icon_in_a_diagram_node_is_cyan(self):
        board = Board(self.art, "p", 100)
        for name in NEW:
            nodes = [dict(ntp()["nodes"][0], icon=name), ntp()["nodes"][1]]
            score = self.score(ntp(nodes=nodes))
            (icon,) = {r["path"] for r in rows_named(score, "Icono · cli")}
            self.assertEqual(icon, board.icon(name, NODE_ICON, "cyan"))
            with Image.open(self.art.media[icon]) as im:
                self.assertEqual(im.size, (NODE_ICON, NODE_ICON))
        with self.assertRaisesRegex(ValueError, "Icono de nodo desconocido · llave"):
            self.score(ntp(nodes=[dict(ntp()["nodes"][0], icon="llave"), ntp()["nodes"][1]]))

    def test_a_coloured_traveller_between_nodes(self):
        spec = {"icon": "key", "color": "amber", "curve": 80, "trail": True, "from": "marca", "to": "reloj",
                "path": [{"node": "cli"}, {"node": "srv"}]}  # fmt: skip
        score = self.score(ntp(travel=[spec]))
        (row,) = [r for r in score["items"] if r.get("role") == "traveller"]
        ghosts = [r for r in score["items"] if r.get("role") == "trail"]
        self.assertEqual(len(ghosts), 3)
        under = [r for r in score["items"] if r["kind"] == "image" and r is not row and r["a"] < row["b"] and r["b"] > row["a"]]
        self.assertTrue(all(r["ch"] < row["ch"] for r in under))
        self.assertLess(row["ch"], 30)

    def test_a_diagram_takes_no_stamps(self):
        with self.assertRaisesRegex(ValueError, "Un diagrama no admite sellos"):
            self.score(ntp(stamps=[{"text": "NO", "word": "marca", "at": [960, 500]}]))


class StampTests(Creative):
    AT = {"text": "NO", "word": "sale", "at": [900, 500]}

    def stamp(self, n=600, **beat):
        score = self.score(n=n, **beat)
        return score, role(score, "stamp")

    def test_it_falls_squashes_settles_and_stays_until_the_step_ends(self):
        score, (row,) = self.stamp(stamps=[self.AT])
        at = word("sale")
        self.assertEqual((row["kind"], row["a"], row["b"], row["name"]), ("image", at, 600, "Sello · NO"))
        self.assertEqual(STAMP_IN, ((0, 1.6, 0), (4, 0.92, 1), (8, 1, 1)))
        self.assertEqual(
            row["keys"],
            [
                [at, 900, 500, 1.6, 0],
                [at + 4, 900, 500, 0.92, 1],
                [at + 8, 900, 500, 1, 1],
                [600 - 1 - STAMP_OUT, 900, 500, 1, 1],
                [599, 900, 500, 1, 0],
            ],
        )
        self.assertEqual(sample(row, 300), (900, 500, 1, 1))
        self.assertEqual(sample(row, 599)[2:], (1, 0))
        self.assertGreaterEqual(row["ch"], STAMP_LAYER)
        self.assertLess(row["ch"], 30)
        beat = score["beats"][0]
        self.assertEqual(row["b"], beat["b"])
        schedule({"scenes": [score]}, spoken_clock(600))

    def test_the_picture_has_the_size_the_board_measured(self):
        face = self.art.face("Fuerte", icons.SEAL_SIZE)
        for text, tilt in (("NO", -8), ("72 H", 0), ("POR ESCRITO", 12), ("ÁÑÜ 1,5 %", -12)):
            with self.subTest(text=text, tilt=tilt):
                _, (row,) = self.stamp(stamps=[{**self.AT, "text": text, "tilt": tilt, "at": [960, 500]}])
                im = self.image(row["path"])
                self.assertEqual(im.size, icons.seal_box(face.getlength(text), tilt))
                self.assertEqual(row["width"], im.size[0])
                alpha = im.getchannel("A")
                self.assertGreater(sum(1 for v in alpha.tobytes() if v > 128), im.size[0] * im.size[1] * 0.5)
                if tilt:
                    self.assertEqual(alpha.getpixel((0, 0)), 0)
                else:
                    self.assertGreater(alpha.getpixel((im.size[0] // 2, 3)), 200)  # the frame, edge to edge

    def test_colour_and_tilt(self):
        def path(**extra):
            return self.stamp(stamps=[{**self.AT, **extra}])[1][0]["path"]

        self.assertEqual(path(), path(color="coral", tilt=-8))
        self.assertEqual(len({path(), path(color="amber"), path(color="cyan"), path(tilt=0), path(tilt=8)}), 5)
        coral = self.image(path()).resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))
        cyan = self.image(path(color="cyan")).resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))
        self.assertGreater(coral[0], cyan[0])
        self.assertLess(coral[2], cyan[2])

    def test_anchor_stamp_follows_a_strip_that_pushes_in(self):
        score, (row,) = self.stamp(stamps=[{"text": "72 H", "word": "sale", "anchor": "CPD"}])
        (strip,) = models(score)
        self.assertGreater(len(strip["keys"]), 1)  # the default push
        at, out = word("sale"), 600 - 1 - STAMP_OUT
        self.assertGreater(len(row["keys"]), 5)
        self.assertEqual([k[3:] for k in row["keys"][:3]], [[1.6, 0], [0.92, 1], [1, 1]])
        self.assertEqual(row["keys"][-2][0], out)
        self.assertEqual(row["keys"][-1][3:], [1, 0])
        for f in (at, at + 4, at + 8, at + 9, 123, 301, 450, out, 599):
            x, y = screen(PX["CPD"], strip, f)
            got = sample(row, f)
            self.assertAlmostEqual(got[0], x, delta=0.05, msg=f)
            self.assertAlmostEqual(got[1], y, delta=0.05, msg=f)
        self.assertGreater(abs(sample(row, out)[0] - sample(row, at)[0]), 3)  # it did move with the model
        self.assertTrue(all(alpha == 1 and scale == 1 for _, _, _, scale, alpha in row["keys"][2:-1]))
        schedule({"scenes": [score]}, spoken_clock(600))

    def test_anchor_stamp_on_a_still_strip_has_five_keys(self):
        score, (row,) = self.stamp(
            stamps=[{"text": "72 H", "word": "sale", "anchor": "CPD", "tilt": 0}], still=True, stillWhy="Dato clave"
        )
        (strip,) = models(score)
        self.assertEqual(len(row["keys"]), 5)
        x, y = screen(PX["CPD"], strip, 60)
        self.assertEqual({(k[1], k[2]) for k in row["keys"]}, {(round(x, 2), round(y, 2))})

    def test_two_stamps_share_a_step(self):
        score, rows = self.stamp(
            stamps=[self.AT, {"text": "POR ESCRITO", "word": "switch", "at": [900, 700], "color": "amber", "tilt": 5}]
        )
        self.assertEqual([r["a"] for r in rows], [word("sale"), word("switch")])
        self.assertEqual(len({r["ch"] for r in rows}), 2)
        self.assertEqual([e for e in score["sfx"]], [["lock", 64, "sello"], ["lock", 204, "sello"]])

    def test_rejections(self):
        headline = next(r for r in self.score()["items"] if r.get("text") == "El viaje")["box"]
        over = [round((headline[0] + headline[2]) / 2), round((headline[1] + headline[3]) / 2)]
        self.assertTrue(200 <= over[0] <= 1700 and 150 <= over[1] <= 800)
        cases = [
            ("Un sello lleva hasta 14 caracteres en mayúsculas · No", [{**self.AT, "text": "No"}]),
            ("hasta 14 caracteres en mayúsculas · QUINCE LETRAS X", [{**self.AT, "text": "QUINCE LETRAS X"}]),
            ("hasta 14 caracteres en mayúsculas", [{**self.AT, "text": " "}]),
            ("hasta 14 caracteres en mayúsculas", [{**self.AT, "text": 72}]),
            ("no en los dos · NO", [{**self.AT, "anchor": "CPD"}]),
            ("no en los dos · NO", [{"text": "NO", "word": "sale"}]),
            ("Como mucho 2 sellos por paso", [self.AT, {**self.AT, "at": [900, 650]}, {**self.AT, "at": [900, 780]}]),
            ("Punto de sello fuera de 200-1700 × 150-800 · NO", [{**self.AT, "at": [199, 500]}]),
            ("Punto de sello fuera", [{**self.AT, "at": [1701, 500]}]),
            ("Punto de sello fuera", [{**self.AT, "at": [900, 149]}]),
            ("Punto de sello fuera", [{**self.AT, "at": [900, 801]}]),
            ("Punto de sello fuera", [{**self.AT, "at": [900]}]),
            ("El sello pisa un rótulo · NO · El viaje", [{**self.AT, "at": over}]),
            ("Color de sello desconocido · verde", [{**self.AT, "color": "verde"}]),
            ("Giro de sello fuera de ±12 grados · NO", [{**self.AT, "tilt": 13}]),
            ("Falta la palabra del sello · NO", [{"text": "NO", "at": [900, 500]}]),
            ("Ancla desconocida · XX", [{"text": "NO", "word": "sale", "anchor": "XX"}]),
        ]
        for message, stamps in cases:
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.score(stamps=stamps)
        with self.assertRaisesRegex(ValueError, "paso «El viaje»"):  # the error names its step
            self.score(stamps=[{**self.AT, "text": "no"}])
        with self.assertRaisesRegex(ValueError, "Los sellos exigen la versión 2"):
            self.score(stamps=[self.AT], version=1)

    def test_a_stamp_needs_a_second_on_screen(self):
        late = [{**self.AT, "word": "centro"}]  # frame 280
        with self.assertRaisesRegex(ValueError, "Sello sin tiempo para leerse · NO"):
            self.score(stamps=late, n=309)
        (row,) = self.stamp(stamps=late, n=310)[1]
        self.assertEqual((row["a"], row["b"]), (280, 310))
        self.assertEqual([k[0] for k in row["keys"]], [280, 284, 288, 302, 309])

    def test_stamp_edges_stay_on_stage(self):
        self.score(stamps=[{**self.AT, "at": [1700, 800]}])
        self.score(stamps=[{**self.AT, "text": "POR ESCRITO", "at": [1650, 500]}])
        with self.assertRaisesRegex(ValueError, "Sello fuera del escenario · POR ESCRITO 12"):
            self.score(stamps=[{**self.AT, "text": "POR ESCRITO 12", "at": [1700, 500]}])

    def test_the_stamp_sounds_lock_four_frames_after_its_word(self):
        score = self.score(stamps=[self.AT])
        self.assertEqual(score["sfx"], [["lock", word("sale") + 4, "sello"]])
        self.assertEqual(self.score(stamps=[self.AT], sfx=False)["sfx"], [])
        both = self.score([trip()], stamps=[{**self.AT, "word": "switch", "at": [900, 700]}])
        self.assertEqual(both["sfx"], [["lock", 204, "sello"], ["ping2", 280, "llegada"]])

    def test_the_mix_admits_lock_under_its_usual_pace(self):
        tl = {"scenes": [{"from": 1000}]}
        score = self.score(stamps=[self.AT])
        kept, dropped = mix.auto_sfx({"scenes": [score]}, tl, [], True)  # the real sound bank
        self.assertEqual((kept, dropped), ([("lock", 1064)], []))
        both = self.score([trip()], stamps=[{**self.AT, "word": "switch", "at": [900, 700]}])
        kept, dropped = mix.auto_sfx({"scenes": [both]}, tl, [], True)
        self.assertEqual(kept, [("lock", 1204)])  # the arrival, 76 frames later, is too close
        self.assertEqual([(d["name"], d["reason"]) for d in dropped], [("ping2", "ritmo")])
        kept, dropped = mix.auto_sfx({"scenes": [score]}, tl, [("check", 1100)], True)
        self.assertEqual((kept, [d["reason"] for d in dropped]), ([], ["dirigido"]))
        quiz = {**score, "questions": [{"from": 40, "answerAt": 90}]}
        self.assertEqual(mix.auto_sfx({"scenes": [quiz]}, tl, [], True)[1][0]["reason"], "pregunta")


class DownstreamTests(Creative):
    """The new rows are plain keyed image rows: the montage checks, the stillness count and the compact reel
    read them like a ring or a traveller."""

    def full(self):
        return self.score(
            [trip(icon="folder", color="amber", curve=True, trail=True)],
            stamps=[
                {"text": "72 H", "word": "paquete", "anchor": "DIST1", "tilt": 0},
                {"text": "POR ESCRITO", "word": "pasa", "at": [900, 720], "color": "cyan"},
            ],
        )

    def test_rows_are_valid_keyed_images(self):
        score = self.full()
        rows = [r for r in score["items"] if r.get("role") in ("trail", "stamp", "traveller")]
        self.assertEqual(sorted(r["role"] for r in rows), ["stamp", "stamp", "trail", "trail", "trail", "traveller"])
        for row in rows:
            frames = [k[0] for k in row["keys"]]
            self.assertEqual(row["kind"], "image")
            self.assertTrue(all(len(k) == 5 for k in row["keys"]))
            self.assertEqual(frames, sorted(set(frames)))
            self.assertTrue(row["a"] <= frames[0] and frames[-1] < row["b"])
            self.assertTrue(set(row.get("linear", ())) <= set(frames[:-1]))
            self.assertNotIn("fade", row)
            self.assertNotIn("grow", row)
            self.assertLess(row["ch"], 30)
            self.assertIn(row["path"], self.art.media)
        self.assertEqual(len({(r["ch"]) for r in rows}), len(rows))  # all overlap in time: one channel each
        schedule({"scenes": [score]}, spoken_clock(600))

    def test_stillness_counts_them_as_changes(self):
        from compact import changes
        from keys import keyed_frames

        still = dict(still=True, stillWhy="Dato clave")
        stamped = self.score(n=900, stamps=[{"text": "NO", "word": "centro", "at": [900, 500]}], **still)
        (row,) = role(stamped, "stamp")
        # The fall and the fade out are changes; the hold between them is not.
        self.assertEqual(keyed_frames(row), [*range(280, 289), *range(892, 900)])
        self.assertTrue(set(keyed_frames(row)) <= set(changes(stamped)))
        self.assertEqual(stillness(stamped)["gaps"], [])  # a still step is exempt, with or without a stamp
        moving = self.score([trip(**FLAT, curve=120, trail=True)])
        for ghost in role(moving, "trail"):
            self.assertEqual(keyed_frames(ghost), list(range(ghost["a"], ghost["b"])))

    def test_compact_reel_shows_the_same_pictures(self):
        from compact import changes, compressed, identity

        score = self.full()
        timeline = changes(score)
        reel = compressed(score, timeline, {})["scores"][0]
        media = Media()
        for j, f in enumerate(timeline):
            self.assertEqual(identity(score, f, media, "r"), identity(reel, j, media, "r"), f)
        by_name = {}
        for row in reel["items"]:
            by_name.setdefault(row.get("role"), []).append(row)
        for kind in ("trail", "stamp", "traveller"):
            for row in by_name[kind]:
                frames = [k[0] for k in row["keys"]]
                self.assertTrue(set(row.get("linear", ())) <= set(frames))


class UnchangedTests(Creative):
    """A version 2 design without the new fields gives the rows it gave before."""

    def test_plain_traveller_is_the_same_row(self):
        score = self.score([trip()])
        self.assertEqual(role(score, "trail") + role(score, "stamp"), [])
        (row,) = travellers(score)
        (strip,) = models(score)
        start, end = screen(PX["DIST1"], strip, 60), screen(PX["CPD"], strip, 280)
        self.assertEqual(
            row,
            {
                "kind": "image", "a": 54, "b": 288, "name": "Viajero · packet",
                "x": round(start[0], 2), "y": round(start[1], 2), "ch": 11,
                "path": self.art.texture(packet, 96), "role": "traveller",
                "keys": [
                    [54, round(start[0], 2), round(start[1], 2), 1, 0],
                    [60, round(start[0], 2), round(start[1], 2), 1, 1],
                    [200, 700, 300, 1, 1],
                    [280, round(end[0], 2), round(end[1], 2), 1, 1],
                    [287, round(end[0], 2), round(end[1], 2), 1, 0],
                ],
            },
        )  # fmt: skip
        self.assertEqual(score["sfx"], [["ping2", 280, "llegada"]])

    def test_empty_and_false_fields_change_nothing(self):
        plain = self.score([trip()])
        same = self.score([trip(curve=False, trail=False, color=None)], stamps=[])
        self.assertEqual(plain["items"], same["items"])
        self.assertEqual(plain["sfx"], same["sfx"])
        self.assertEqual(self.score()["items"], self.score(stamps=[])["items"])

    def test_a_step_without_them_has_no_new_rows(self):
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        self.addCleanup(delattr, self.art, "pose_box")
        score = self.score(pins=[{"anchor": "CPD", "text": "El centro", "word": "sale"}],
                           rings=[{"anchor": "DIST1", "word": "pasa"}])  # fmt: skip
        roles = {r.get("role") for r in score["items"]}
        self.assertTrue({"pin", "ring"} <= roles)
        self.assertFalse({"trail", "stamp", "traveller"} & roles)
        self.assertFalse(any(e[0] == "lock" for e in score["sfx"]))


if __name__ == "__main__":
    unittest.main()
