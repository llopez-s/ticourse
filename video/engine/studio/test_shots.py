"""Version 2 shots: moves on their words, over a still model, framed, sharp and back in their place.
Also the double-resolution poses they ask for, and the EXTREMOS of a miniature."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image

import plates
from anchors import screen
from cache import Cache
from crop import window_at
from edit import materialize, needed, sources
from frames import SHOT, moved
from keys import keyed_frames, sample
from layout import POSE, preview_boxes, screen_box
from shots import FRAMED, MOVE, frame_anchor
from test_transitions import ASSETS, BOXES, VOICE, Montage, roled, seen, strips, whole

DOOR = {"anchor": "puerta", "zoom": 1.8, "word": "luego"}
FOCUS = {"anchor": "foco", "zoom": 1.3, "word": "torre"}
WHOLE = {"whole": True, "word": "despues"}
LATERAL = (960, 130, 1840, 850)


def at(rows, f):
    (row,) = [r for r in rows if r["a"] <= f < r["b"]]
    return row


class ShotTests(Montage):
    def shots(self, *steps, first=None, after=(), **beat):
        voice = {word: beat.pop(word) for word in VOICE if word in beat}
        return self.score(first or {}, {"shots": list(steps), **beat}, *after, **voice)

    def test_each_move_starts_on_its_word_and_lasts_18_frames(self):
        rows = strips(self.shots(DOOR, FOCUS, WHOLE))
        rest = sample(at(rows, 199), 199)[:3]
        self.assertEqual(rest, (1395, 488, 0.77))
        self.assertEqual(sample(at(rows, 200), 200)[:3], rest)
        self.assertNotEqual(sample(at(rows, 201), 201)[:3], rest)
        door, focus = sample(at(rows, 218), 218), sample(at(rows, 278), 278)
        self.assertAlmostEqual(door[2], 0.77 * 1.8, places=4)
        self.assertAlmostEqual(focus[2], 0.77 * 1.3, places=4)
        self.assertEqual({sample(at(rows, f), f) for f in range(218, 261)}, {door})
        self.assertEqual({sample(at(rows, f), f) for f in range(278, 291)}, {focus})
        self.assertEqual({sample(at(rows, f), f)[:3] for f in range(308, 480)}, {rest})
        self.assertNotEqual(sample(at(rows, 307), 307)[:3], rest)

    def test_a_shot_on_the_word_of_the_transition_does_not_hide_the_new_model(self):
        shot = {"anchor": "cima", "zoom": 1.8}
        for kind in ("empuje", "cortina", "relevo"):
            with self.subTest(kind=kind):
                early, late = (
                    strips(self.score({}, {"model": "torre", "transition": kind, "shots": [{**shot, "word": word}]}))
                    for word in ("luego", "viene")
                )
                for f in range(186, 200):
                    one, two = ([r for r in rows if r["id"] == "torre" and r["a"] <= f < r["b"]] for rows in (early, late))
                    self.assertEqual(len(one), len(two), f)
                    for r, s in zip(one, two):
                        for u, v in zip(sample(r, f), sample(s, f)):
                            self.assertAlmostEqual(u, v, places=2, msg=f)
                        if kind != "relevo":
                            for u, v in zip(window_at(r, f), window_at(s, f)):
                                self.assertAlmostEqual(u, v, places=1, msg=f)

    def test_a_shot_before_another_composition_keeps_its_leave_to_move(self):
        long = {"big": "Una frase bastante larga que llena la columna entera"}
        shots = [{"anchor": "puerta", "zoom": 1.8, "word": "entra"}, {"whole": True, "word": "casa"}]
        for steps in (shots[:1], shots):
            self.score({"layout": "protagonista", "shots": steps}, long)  # it raised «La maqueta tapa un rótulo»

    def test_a_later_shot_does_not_disguise_a_still_picture(self):
        shot = {"anchor": "cima", "zoom": 1.8, "word": "final"}
        words = dict(n=800, sigue=700, todo=710, hasta=720, final=620)
        for kind in ("fundido", "empuje", "cortina", "relevo"):
            with self.subTest(kind=kind), self.assertRaisesRegex(ValueError, "Escena quieta más de 10 s"):
                self.score({}, {"model": "torre", "transition": kind, "shots": [shot]}, **words)

    def test_the_anchor_goes_to_the_middle_of_the_window(self):
        # In `protagonista` the frame is narrower than the close-up, which gives up a little centring for no gap.
        for layout, window, near in (("lateral", LATERAL, 1), ("protagonista", FRAMED["protagonista"], 40)):
            with self.subTest(layout=layout):
                rows = strips(self.shots({**FOCUS, "zoom": 1.8}, layout=layout, first={"layout": layout}))
                row = at(rows, 300)
                x, y = screen(ASSETS["casa"]["anchors"]["foco"], row, 300)
                self.assertAlmostEqual(x, (window[0] + window[2]) / 2, delta=near)
                self.assertTrue(window[1] < y < window[3])
                self.assertEqual(window_at(row, 300), window)

    def test_no_empty_band_beside_a_large_model_and_no_cut_in_a_small_one(self):
        extent = POSE, [100, 100, 1000, 900]
        window = (0, 0, 800, 600)
        for px in ([100, 100], [560, 500], [1000, 900], [150, 880]):
            for scale in (0.3, 0.5, 0.8, 1.6):
                x, y = frame_anchor(px, extent, scale, window)
                box = [x + (100 - 560) * scale, y + (100 - 512) * scale, x + (1000 - 560) * scale, y + (900 - 512) * scale]
                for k in (0, 1):
                    lo, hi, size = box[k], box[k + 2], window[k + 2]
                    if hi - lo >= size:
                        self.assertTrue(lo <= 0.02 and hi >= size - 0.02, (px, scale, box))
                    else:
                        self.assertTrue(lo >= -0.02 and hi <= size + 0.02, (px, scale, box))
        self.assertEqual(frame_anchor([560, 500], extent, 1.6, window), (400, 300 + 12 * 1.6))

    def test_the_close_up_has_its_own_strip(self):
        door = {**DOOR, "word": "torre"}
        score = self.shots(door, {**WHOLE, "word": "despues"}, motion="abre", after=[{}])
        before, close, after = strips(score)
        self.assertEqual([(r["a"], r["b"]) for r in (before, close, after)], [(0, 260), (260, 420), (420, 480)])
        self.assertEqual([r.get("detail") for r in (before, close, after)], [None, True, None])
        self.assertEqual(close["frames"], [30])
        self.assertEqual((before["frames"][0], before["frames"][-1], after["frames"]), (1, 30, [30]))
        self.assertEqual(needed([score], True), {"casa": {30}})
        self.assertEqual(needed([score], False), {"casa": set(range(1, 31))})
        self.assertEqual(len({r["ch"] for r in (before, close, after)}), 1)
        for row in (before, after):
            self.assertLessEqual(max([row["scale"], *(k[3] for k in row.get("keys", []))]), 1)
            self.assertNotIn("window", row)
        self.assertIn("media/planos/casa@2/f0030.png", sources(score))
        self.assertIn("media/planos/casa/f0030.png", sources(score))

    def test_a_small_zoom_keeps_the_normal_poses(self):
        score = self.shots({**DOOR, "zoom": 1.25}, WHOLE)
        self.assertEqual(len(strips(score)), 1)
        self.assertEqual(needed([score], True), {})

    def test_the_resting_picture_is_the_normal_one(self):
        # 109-864 at rest: taller than the window of lateral, which must not cut it before or after the shots.
        boxes = {**BOXES, "casa": [100, 20, 1000, 1000]}
        rows = strips(self.score({}, {"shots": [DOOR, WHOLE]}, {}, boxes=boxes))
        for f in (100, 199, 200, 308, 400, 420, 479):
            self.assertEqual(seen(at(rows, f), f, boxes), whole(at(rows, f), f, boxes))
        self.assertEqual(sample(at(rows, 308), 308)[:3], (1395, 488, 0.77))
        self.assertEqual(sample(at(rows, 420), 420)[:3], (1395, 488, 0.77))
        self.assertEqual(seen(at(rows, 230), 230, boxes)[1::2], [130, 850])

    def test_the_slow_push_gives_way_to_the_shots(self):
        rows = strips(self.score({}, {"shots": [{**DOOR, "word": "torre"}, WHOLE]}, {}, n=700))
        self.assertGreater(max(sample(at(rows, f), f)[2] for f in range(0, 200)), 0.785)  # pushed before...
        self.assertEqual({sample(at(rows, f), f)[:3] for f in range(200, 261)}, {(1395, 488, 0.77)})  # ...back by its beat
        self.assertGreater(sample(at(rows, 690), 690)[2], 0.8)  # and pushed again after

    def test_without_a_return_the_next_beat_cuts(self):
        rows = strips(self.shots(DOOR, after=[{}]))
        self.assertAlmostEqual(sample(at(rows, 419), 419)[2], 0.77 * 1.8, places=4)
        self.assertEqual(sample(at(rows, 420), 420)[:3], (1395, 488, 0.77))
        self.assertEqual(seen(at(rows, 420), 420), whole(at(rows, 420), 420))
        # A new composition still glides, from the resting place.
        rows = strips(self.shots(DOOR, after=[{"layout": "protagonista"}]))
        self.assertEqual(sample(at(rows, 420), 420)[:3], (1395, 488, 0.77))
        self.assertLess(sample(at(rows, 432), 432)[0], 1100)

    def test_a_thin_frame_comes_and_goes_with_the_close_up(self):
        (border,) = roled(self.shots(DOOR, FOCUS, WHOLE), "window")
        self.assertEqual((border["a"], border["b"]), (200, 309))
        self.assertEqual([sample(border, f)[3] for f in (200, 218, 260, 290, 308)], [0, 1, 1, 1, 0])
        self.assertEqual((border["x"], border["y"], border["width"]), (1400, 490, 884))
        (border,) = roled(self.shots(DOOR), "window")
        self.assertEqual((border["b"], sample(border, 479)[3]), (480, 1))

    def test_the_model_stays_inside_the_window(self):
        score = self.shots(DOOR, FOCUS, WHOLE)
        for f in range(218, 291):
            box = seen(at(strips(score), f), f)
            self.assertTrue(960 <= box[0] and 130 <= box[1] and box[2] <= 1840 and box[3] <= 850)
        for row in strips(score):
            self.assertTrue(row["box"][0] >= 940 and row["box"][3] <= 870, row["box"])

    def test_a_data_beat_has_no_model(self):
        data = {"kind": "cifra", "to": 72, "unit": "horas", "word": "viene"}
        beat = {"layout": "datos", "data": data, "model": "torre"}
        with self.assertRaisesRegex(ValueError, "Un paso de datos no lleva model · Paso 2"):
            self.score({}, beat)
        beat.pop("model")
        self.score({}, beat, {})

    def test_every_fast_move_is_one_qa_expects(self):
        beat = {"model": "torre", "shots": [{**DOOR, "anchor": "cima"}, WHOLE]}
        for kind in ("empuje", "relevo", "cortina"):
            score = self.score({}, {**beat, "transition": kind}, {"model": "casa", "transition": kind}, n=560)
            for row in strips(score):
                linear = row.get("linear", ())
                for keys in (row.get("keys") or [], row.get("window") or []):
                    for (f, *p), (g, *q) in zip(keys, keys[1:]):
                        if p != q and not (keys is row.get("keys") and f in linear):
                            self.assertLessEqual(g - f, SHOT, (kind, row["id"], f, g))
                            self.assertLessEqual({*range(f, g + 1)}, moved(row))

    def test_rings_and_stamps_follow_the_shot(self):
        ring = {"anchor": "puerta", "word": "viene"}
        stamp = {"text": "AQUÍ", "anchor": "puerta", "word": "viene"}
        score = self.shots(DOOR, rings=[ring], stamps=[stamp])
        close = at(strips(score), 230)
        for role in ("ring", "stamp"):
            (row,) = roled(score, role)
            for f in (230, 243):
                for got, want in zip(sample(row, f), screen(ASSETS["casa"]["anchors"]["puerta"], close, f)):
                    self.assertAlmostEqual(got, want, delta=0.05)
        # A stamp put before the move rides with its anchor on every frame.
        score = self.shots({**DOOR, "word": "torre"}, stamps=[{**stamp, "word": "luego"}])
        (row,) = roled(score, "stamp")
        for f in range(210, 470):
            strip = at(strips(score), f)
            for got, want in zip(sample(row, f), screen(ASSETS["casa"]["anchors"]["puerta"], strip, f)):
                self.assertAlmostEqual(got, want, delta=0.05)

    def test_an_anchor_out_of_the_window_fails(self):
        assets = {**ASSETS, "casa": {**ASSETS["casa"], "anchors": {"puerta": [200, 850], "foco": [950, 180]}}}
        door = {"shots": [{**DOOR, "zoom": 2.2}]}
        for extra in (
            {"rings": [{"anchor": "foco", "word": "viene"}]},
            {"stamps": [{"text": "AQUÍ", "anchor": "foco", "word": "viene"}]},
            {"travel": [{"icon": "packet", "path": [[1300, 400], {"anchor": "foco"}], "from": "viene", "to": "despues"}]},
        ):
            with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, "Ancla fuera del plano · foco"):
                self.score({}, {**door, **extra}, assets=assets)

    def test_the_model_must_be_still(self):
        message = "El plano empieza antes de que la maqueta esté quieta · paso «Paso 2»"
        with self.assertRaisesRegex(ValueError, message):
            self.shots({**DOOR, "word": "viene"}, motion="abre", viene=228)  # the action ends on 229
        self.shots({**DOOR, "word": "viene"}, motion="abre", viene=229)
        with self.assertRaisesRegex(ValueError, message):
            self.shots(DOOR, layout="protagonista")  # still gliding there
        with self.assertRaisesRegex(ValueError, message):
            self.shots(DOOR, model="torre")  # fading in

    def test_a_late_word_or_two_close_ones_fail(self):
        with self.assertRaisesRegex(ValueError, "El último plano no cabe en su paso · necesita 18 fotogramas · paso «Paso 2»"):
            self.shots({**DOOR, "word": "despues"}, after=[{}], despues=402)
        self.shots({**DOOR, "word": "despues"}, after=[{}], despues=401)
        with self.assertRaisesRegex(ValueError, "Dos planos sin tiempo entre ellos · cada uno necesita 18"):
            self.shots(DOOR, {**WHOLE, "word": "viene"}, viene=217)
        self.shots(DOOR, {**WHOLE, "word": "viene"}, viene=218)

    def test_the_zoom_has_a_limit_and_never_loses_resolution(self):
        for zoom in (1.19, 2.21, True, "2", None):
            with self.subTest(zoom=zoom), self.assertRaisesRegex(ValueError, "El zoom de un plano va de 1,2 a 2,2 · puerta"):
                self.shots({**DOOR, "zoom": zoom})
        self.shots({**DOOR, "zoom": 2.2})
        boxes = {**BOXES, "casa": [400, 400, 700, 700]}  # small: in protagonista it already rests at its full size
        beats = {"layout": "protagonista"}, {"layout": "protagonista", "shots": [{**DOOR, "zoom": 2.1}]}
        with self.assertRaisesRegex(
            ValueError, "Sin resolución para acercar el plano · puerta · como mucho 2,00 · paso «Paso 2»"
        ):
            self.score(*beats, boxes=boxes)
        beats[1]["shots"][0]["zoom"] = 2
        self.assertLessEqual(max(k[3] for r in strips(self.score(*beats, boxes=boxes)) for k in r.get("keys", [])), 2)

    def test_the_shape_of_the_shots(self):
        cases = {
            "Como mucho 3 planos por paso": dict(steps=[DOOR] * 4),
            "Falta la palabra del plano": dict(steps=[{"anchor": "puerta", "zoom": 1.5}]),
            r"Un plano va a un ancla \(anchor\) o al conjunto \(whole\)": dict(steps=[{**DOOR, "whole": True}]),
            "El conjunto no lleva zoom": dict(steps=[DOOR, {**WHOLE, "zoom": 1.5}]),
            "El conjunto va después de un acercamiento": dict(steps=[WHOLE]),
            "Campo de plano desconocido · scale": dict(steps=[{**DOOR, "scale": 2}]),
            "Ancla desconocida · tejado": dict(steps=[{**DOOR, "anchor": "tejado"}]),
            "Un paso con shots no lleva pins": dict(steps=[DOOR], pins=[{"anchor": "foco", "text": "Aquí"}]),
            "Un paso con shots no lleva still": dict(steps=[DOOR], still=True, stillWhy="porque sí"),
            "Un paso con shots no lleva comparison": dict(steps=[DOOR], comparison=["a", "b"]),
            "Los planos van en lateral o en protagonista": dict(steps=[DOOR], layout="diagrama"),
        }
        for message, case in cases.items():
            steps = case.pop("steps")
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message + ".* · paso «Paso 2»"):
                self.shots(*steps, **case)
        with self.assertRaisesRegex(ValueError, "shots exige la versión 2"):
            self.score({}, {"shots": [DOOR]}, version=1)

    def test_shots_and_transition_combine(self):
        shots = [{**DOOR, "anchor": "cima", "word": "luego"}, WHOLE]
        beat = {"model": "torre", "transition": "cortina", "shots": shots}
        leave = {"model": "casa", "transition": "empuje"}
        for kind in ("empuje", "relevo", "cortina"):
            with self.subTest(kind=kind):
                rows = strips(self.score({}, {**beat, "transition": kind}, leave))
                torre = [r for r in rows if r["id"] == "torre"]
                self.assertEqual(sample(at(torre, 200), 200)[:3], (1395, 488, 0.77))
                self.assertAlmostEqual(sample(at(torre, 218), 218)[2], 0.77 * 1.8, places=4)
                for f in (320, 405):  # whole between the shots and its own way out
                    self.assertEqual(seen(at(torre, f), f), whole(at(torre, f), f))
                self.assertLess(sample(at(torre, 419), 419)[1], 0)
        with self.assertRaisesRegex(ValueError, "El plano anterior no vuelve al conjunto · transición · paso «Paso 3»"):
            self.score({}, {**beat, "shots": shots[:1]}, leave)
        with self.assertRaisesRegex(ValueError, "La maqueta anterior aún se mueve · transición"):
            self.score({}, beat, leave, despues=390)

    def test_a_beat_that_opens_the_strip_with_a_shot(self):
        rows = strips(self.score({"layout": "doble", "detail": "A", "second": {"model": "torre", "modelId": "torre", "label": "B"}},
                                 {"shots": [{**DOOR, "word": "viene"}, WHOLE]}))  # fmt: skip
        self.assertTrue(at(rows, 240)["detail"])
        self.assertEqual(sample(at(rows, 229), 229)[:3], (1395, 488, 0.77))  # it glides in, then closes in
        rows = strips(self.score({"shots": [{**DOOR, "word": "entra"}, {**WHOLE, "word": "casa"}]}, {}))
        self.assertEqual([(r["a"], r["b"]) for r in rows], [(0, 40), (40, 200), (200, 480)])

    def test_the_first_pass_lists_every_pose(self):
        beats = {}, {"motion": "abre", "shots": [{**DOOR, "word": "torre"}]}, {}
        self.assertEqual(needed([self.score(*beats, collect=True)]), needed([self.score(*beats)]))

    def test_the_reel_keeps_every_frame_of_the_move(self):
        from compact import changes

        score = self.shots(DOOR, FOCUS, WHOLE)
        self.assertLessEqual({*range(200, 219), *range(260, 279), *range(290, 309)}, set(changes(score)))
        close = at(strips(score), 230)
        self.assertNotIn(240, keyed_frames(close))  # a hold is not motion


class DetailPoseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cache = Cache(self.root / "cache")
        self.calls, self.reserved = [], []
        self.job = SimpleNamespace(
            library=self.root / "lib", cache=self.cache, record=lambda **_: None, blender_revision="b", phase="montar",
            reserve=lambda *a: self.reserved.append(a), checkpoint=lambda: None, progress=lambda *_: None,
            blender=self.blender, cfg={}, home=self.root / "home", output=self.root / "salida",
        )  # fmt: skip
        self.assets = {"casa": dict(name="casa", key="k", source="x", clips={"abre": [1, 9]}, regions={"abre": None},
                                    uncalibrated=True)}  # fmt: skip
        states = patch("plates.fingerprints", lambda *_: {"casa": {"4": "igual", "5": "igual"}})
        states.start()
        self.addCleanup(states.stop)

    def blender(self, script, payload, label):
        self.calls.append((label, [(j["resolution"], [f["frame"] for f in j["frames"]]) for j in payload["jobs"]]))
        store = Cache(Path(payload["cache"]))
        for batch in payload["jobs"]:
            size = tuple(n * batch["resolution"] // 100 for n in POSE)
            for item in batch["frames"]:
                self.assertIsNone(item["box"])
                target = store.artifact(item["kind"], ".png", item["key"])
                Image.new("RGBA", size, (item["frame"], 0, 0, 255)).save(target.temp)
                target.commit(frame=item["frame"], renderSeconds=0.1, region=None)

    def test_detail_poses_are_whole_double_and_apart_from_the_others(self):
        normal = plates.frames_for(self.job, self.assets, {"casa": [4]})["casa"]
        detail = plates.frames_for(self.job, self.assets, {"casa": [4, 5]}, detail=True)["casa"]
        self.assertEqual(self.calls, [("poses", [(100, [1, 4])]), ("poses-detalle", [(200, [4])])])  # 5 is a twin
        self.assertEqual(sorted(detail), [4, 5])
        self.assertGreater(self.reserved[1][0], self.reserved[0][0])
        with Image.open(normal[4]) as one, Image.open(detail[4]) as two, Image.open(detail[5]) as twin:
            self.assertEqual((one.size, two.size, twin.size), ((1120, 1024), (2240, 2048), (2240, 2048)))
        plates.frames_for(self.job, self.assets, {"casa": [4, 5]}, detail=True)
        self.assertEqual(len(self.calls), 2)  # cached

    def test_the_render_installs_them_and_the_preview_does_without(self):
        row = dict(kind="model", id="casa", a=0, b=10, frames=[4], x=0, y=0, scale=1.5)
        scene = dict(items=[{**row, "frames": [3, 4]}, {**row, "a": 10, "b": 20, "detail": True}])
        specs = dict(scenes=[scene], cover=dict(items=[]))
        self.job.cache.install = lambda src, dest: (dest.parent.mkdir(parents=True, exist_ok=True),
                                                    dest.write_bytes(Path(src).read_bytes()))  # fmt: skip
        artwork = SimpleNamespace(install=lambda root: None)
        root, scores = materialize(self.job, specs, artwork, self.assets, False)
        for path in sources(scores[0]):
            self.assertTrue((root / path).is_file(), path)
        self.assertIn("media/planos/casa@2/f0004.png", sources(scores[0]))
        self.assertFalse((root / "media/planos/casa@2/f0001.png").exists())
        self.calls.clear()
        root, scores = materialize(self.job, specs, artwork, self.assets, True)
        self.assertEqual([label for label, _ in self.calls], ["poses-previas"])
        self.assertFalse(any("detail" in item for item in scores[0]["items"]))
        self.assertTrue(specs["scenes"][0]["items"][1]["detail"])  # the authored montage is not touched
        for path in sources(scores[0]):
            self.assertTrue((root / path).is_file(), path)


class ExtremeTests(unittest.TestCase):
    ASSETS = {"m": {"name": "sede", "clips": {"a": [1, 9], "b": [10, 20]}}}

    def measured(self, literal):
        asked = []
        with tempfile.TemporaryDirectory() as tmp:
            def frames_for(job, assets, requests, preview=False, **_):
                asked.append(requests)
                paths = {}
                for f in requests["m"]:
                    pose = Image.new("RGBA", (560, 512))
                    pose.paste((255, 0, 0, 255), (100, 40 if f == 7 else 200, 200, 300))
                    paths[f] = Path(tmp) / f"{f}.png"
                    pose.save(paths[f])
                return {"m": paths}

            with patch("plates.frames_for", frames_for), patch("plates.literal", lambda *_: literal):
                box = preview_boxes(None, self.ASSETS, {"m": {3}})
                return asked[0]["m"], box("m", 3)

    def test_the_declared_peaks_are_measured_too(self):
        self.assertEqual(self.measured(None), ([1, 5, 9], [188, 388, 412, 612]))
        self.assertEqual(self.measured([7, 15]), ([1, 5, 7, 9], [188, 68, 412, 612]))
        for wrong in ([21], [0], ["7"], 7, [True]):
            with self.subTest(wrong=wrong), self.assertRaisesRegex(ValueError, "EXTREMOS lleva poses de sus acciones · sede"):
                self.measured(wrong)

    def test_the_library_check_sees_them(self):
        asked = []

        def frames_for(job, assets, requests, preview=False):
            asked.append(requests)
            return {}

        with tempfile.TemporaryDirectory() as tmp, patch("plates.frames_for", frames_for):
            job = SimpleNamespace(home=Path(tmp))
            plates.extremes(job, self.ASSETS)
            with patch("plates.literal", lambda *_: (7,)):
                plates.extremes(job, self.ASSETS)
        self.assertEqual(asked, [{"m": [1, 5, 9, 10, 15, 20]}, {"m": [1, 5, 7, 9, 10, 15, 20]}])


if __name__ == "__main__":
    unittest.main()
