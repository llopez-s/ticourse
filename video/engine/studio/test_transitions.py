"""Version 2 transitions: they end on the word of their beat, over a still model, inside their window."""

import json
import tempfile
import unittest
from types import SimpleNamespace

from anchors import screen
from cache import HERE, Cache
from compact import changes, compressed, split_progress
from crop import visible_at, window_at
from edit import needed
from font_store import fonts
from graphics import Artwork
from keys import sample
from layout import POSE, STAGES, blank_frames, check_motion, compose_each, report_scenes, scene_score, screen_box
from transitions import FRAMES

ASSETS = {
    "casa": {"clips": {"abre": [1, 30]}, "anchors": {"foco": [600, 500], "puerta": [400, 620]}},
    "torre": {"clips": {"sube": [1, 40]}, "anchors": {"foco": [560, 400], "cima": [560, 200]}},
}
BOXES = {"casa": [150, 150, 980, 880], "torre": [250, 120, 900, 900]}
# Spoken words and their frames; the beats open on «ahora», «luego» and «sigue».
VOICE = dict(ahora=5, entra=40, casa=80, luego=200, viene=230, torre=260, despues=290, sigue=420, todo=460,
             hasta=500, final=560)  # fmt: skip
OPENINGS = {"c1": "ahora", "c2": "luego", "c3": "sigue"}
QUIZ = {
    "tag": "Ejemplo", "objective": "Reloj", "q": "¿Cuántas horas hay en un día?", "from": 60, "count": 90,
    "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"], "revealAt": "ok", "answer": 1,
    "why": "Dos veces doce.",
}  # fmt: skip


def roled(score, name):
    return [r for r in score["items"] if r.get("role") == name]


def strips(score):
    return sorted((r for r in score["items"] if r["kind"] == "model"), key=lambda r: r["a"])


def whole(row, f, boxes=BOXES):
    return screen_box((POSE, boxes[row["id"]]), [sample(row, f)[:3]])


def seen(row, f, boxes=BOXES):
    """What a strip shows of its opaque box on a frame."""
    return visible_at(row, f, whole(row, f, boxes))


class Montage(unittest.TestCase):
    """One scene of up to three beats, on 5, 200 and 420, with a voice whose words have known frames."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))

    def score(self, *beats, n=480, version=2, boxes=BOXES, order=("s",), questions=(), collect=False, assets=ASSETS,
              **voice):  # fmt: skip
        frames = {**VOICE, **voice}
        words = list(frames)
        cues = [{"id": c, "displayIndex": words.index(w)} for c, w in OPENINGS.items()]
        take = {"id": "t", "display": " ".join(words), "cues": cues}
        plan = [{"at": f"c{i + 1}", "big": f"Paso {i + 1}", **beat} for i, beat in enumerate(beats)]
        plan = [{**beat, "modelId": beat["model"]} if beat.get("model") else beat for beat in plan]
        sc = {"id": "s", "title": "El tiempo", "takes": [take], "art": {"modelId": "casa", "beats": plan}}
        tl = {
            "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 0, "wordFrames": list(frames.values())}],
            "think": [],
            "questions": list(questions),
            "cues": {**{c: frames[w] for c, w in OPENINGS.items()}, "ok": 300},
        }
        self.art.pose_box = None if collect else lambda uid, frame: list(boxes[uid])
        try:
            return scene_score(self.art, sc, tl, assets, "opo", list(order), version=version, collect_only=collect)
        finally:
            del self.art.pose_box


class TransitionTests(Montage):
    def test_every_transition_ends_on_its_word(self):
        for layout in ("lateral", "protagonista"):
            plain = strips(self.score({"layout": layout}, {"layout": layout, "model": "torre"}))[1]
            rest = plain["x"], plain["y"], plain["scale"]
            for kind in ("empuje", "relevo", "cortina"):
                with self.subTest(layout=layout, kind=kind):
                    score = self.score({"layout": layout}, {"layout": layout, "model": "torre", "transition": kind})
                    old, new = strips(score)
                    self.assertEqual((old["b"], new["a"], new["b"]), (200, 200 - FRAMES[kind], 480))
                    self.assertEqual((sample(new, 200)[:3], sample(new, 200)[3]), (rest, 1))
                    self.assertEqual(set(new["frames"]), {1})
                    self.assertFalse(new.get("fade"))
                    # Not finished one frame earlier: the word is its end, not a frame after it.
                    if kind == "cortina":
                        self.assertLess(window_at(new, 199)[2], window_at(new, 200)[2])
                    else:
                        self.assertNotEqual(sample(new, 199)[:3], rest)
                    # The texts still change on the word.
                    text = next(r for r in score["items"] if r["kind"] == "text" and r["text"] == "Paso 2")
                    self.assertEqual(text["a"], 200)
                    self.assertEqual(blank_frames(score), [])
                    self.assertFalse(score["sfx"])

    def test_push_moves_both_models_a_whole_window_inside_it(self):
        for layout, window in (("lateral", [960, 130, 1840, 850]), ("protagonista", list(STAGES["protagonista"]))):
            with self.subTest(layout=layout):
                score = self.score({"layout": layout}, {"layout": layout, "model": "torre", "transition": "empuje"})
                old, new = strips(score)
                tall = window[3] - window[1]
                self.assertAlmostEqual(sample(new, 186)[1] - sample(new, 200)[1], tall, delta=0.01)
                self.assertIsNone(seen(new, 186))
                for f in range(186, 200):
                    self.assertEqual(list(window_at(new, f)), window)
                    self.assertEqual(list(window_at(old, f)), window)
                    # Both ride together: the distance between them never changes.
                    apart = [sample(new, g)[1] - sample(old, g)[1] for g in (186, f)]
                    self.assertAlmostEqual(*apart, delta=0.02)
                    for row in (old, new):
                        box = seen(row, f)
                        self.assertTrue(box is None or (window[1] <= box[1] and box[3] <= window[3]), (f, box))
                self.assertLess(sample(old, 199)[1], sample(old, 186)[1] - 0.97 * tall)

    def test_takeover_shrinks_to_the_focus_and_grows_from_85_percent(self):
        old, new = strips(self.score({}, {"model": "torre", "transition": "relevo"}))
        self.assertAlmostEqual(sample(new, 186)[2], 0.85 * sample(new, 200)[2], delta=1e-4)
        self.assertEqual((sample(new, 186)[3], sample(new, 200)[3]), (0, 1))
        self.assertEqual((sample(old, 186)[3], sample(old, 199)[3]), (1, 0))
        self.assertLess(sample(old, 199)[2], 0.75 * sample(old, 186)[2])
        for row in (old, new):
            focus = ASSETS[row["id"]]["anchors"]["foco"]
            for f in range(187, min(row["b"], 201)):
                for got, want in zip(screen(focus, row, f), screen(focus, row, 186)):
                    self.assertAlmostEqual(got, want, delta=0.05)
        for f in range(186, 200):  # one of the two is always there
            self.assertGreaterEqual(max(sample(old, f)[3], sample(new, f)[3]), 0.5)
        self.assertNotIn("window", old)

    def test_a_model_without_a_focus_turns_around_its_middle(self):
        assets = {**ASSETS, "casa": {"clips": {"abre": [1, 30]}}}
        old, _ = strips(self.score({}, {"model": "torre", "transition": "relevo"}, assets=assets))
        middle = (150 + 980) / 2, (150 + 880) / 2
        for got, want in zip(screen(middle, old, 199), screen(middle, old, 186)):
            self.assertAlmostEqual(got, want, delta=0.05)

    def test_curtain_line_rides_the_edge_between_the_models(self):
        score = self.score({}, {"model": "torre", "transition": "cortina"})
        old, new = strips(score)
        (bar,) = roled(score, "curtain")
        self.assertEqual((bar["a"], bar["b"]), (184, 200))
        for f in range(184, 200):
            edge = sample(bar, f)[0]
            self.assertAlmostEqual(window_at(new, f)[2], edge, delta=0.02)
            self.assertAlmostEqual(window_at(old, f)[0], edge, delta=0.02)
            self.assertEqual((window_at(new, f)[0], window_at(old, f)[2]), (960, 1840))
        self.assertEqual(sample(bar, 184)[0], 960)
        self.assertGreater(bar["ch"], max(old["ch"], new["ch"]))

    def test_models_are_whole_outside_the_transition(self):
        for kind in ("empuje", "cortina"):
            with self.subTest(kind=kind):
                old, new = strips(self.score({}, {"model": "torre", "transition": kind}))
                for f in (0, 100, 200 - FRAMES[kind] - 1):
                    self.assertEqual(seen(old, f), whole(old, f))
                for f in (200, 201, 479):  # 200: closing the window cuts nothing of the resting model
                    self.assertEqual(seen(new, f), whole(new, f))

    def test_a_model_larger_than_the_window_does_not_jump(self):
        boxes = {**BOXES, "torre": [100, 20, 1000, 1000]}  # at rest from 109 to 864: over and under 130-850
        for kind in ("empuje", "cortina"):
            _, new = strips(self.score({}, {"model": "torre", "transition": kind}, boxes=boxes))
            self.assertEqual(seen(new, 200, boxes), whole(new, 200, boxes))

    def test_the_push_stops_before_the_old_model_leaves(self):
        old, new = strips(self.score({}, {"model": "torre", "transition": "cortina"}))
        self.assertGreater(sample(old, 183)[2], 0.79)  # it was pushed
        self.assertEqual({sample(old, f)[:3] for f in range(184, 200)}, {sample(old, 184)[:3]})
        self.assertEqual(sample(new, 200)[2], 0.77)
        self.assertGreater(sample(new, 470)[2], 0.8)  # and the new one is, from its word

    def test_the_action_still_starts_on_its_word(self):
        beat = {"model": "torre", "motion": "sube", "word": "torre", "transition": "relevo"}
        _, new = strips(self.score({}, beat, ))  # `word` opens the beat on 260
        poses = [new["frames"][min(f - new["a"], len(new["frames"]) - 1)] for f in (246, 259, 260, 261, 299)]
        self.assertEqual(poses, [1, 1, 1, 2, 40])

    def test_a_moving_model_cannot_leave(self):
        leave = {"at": "c3", "model": "torre", "transition": "relevo"}
        self.score({}, {"motion": "abre", "word": "torre"}, leave)  # the action ends on 289, well before 406
        self.score({}, {"motion": "abre", "word": "torre"}, leave, sigue=303, todo=400)  # on the very frame
        message = "La maqueta anterior aún se mueve · transición · relevo necesita 14 fotogramas quietos · paso «Paso 3»"
        for frame in (302, 295):
            with self.assertRaisesRegex(ValueError, message):
                self.score({}, {"motion": "abre", "word": "torre"}, leave, sigue=frame, todo=400)
        # A model still gliding to its new place moves too.
        glide = {"layout": "protagonista"}
        with self.assertRaisesRegex(ValueError, "La maqueta anterior aún se mueve · transición"):
            self.score({}, glide, {**glide, **leave}, sigue=222, viene=230, torre=231, despues=232)

    def test_a_short_beat_cannot_hold_a_transition(self):
        with self.assertRaisesRegex(ValueError, "El paso anterior es demasiado breve · empuje necesita 14"):
            self.score({}, {}, {"model": "torre", "transition": "empuje"}, sigue=210)

    def test_only_between_two_models_of_the_same_composition(self):
        message = "Transición sin cambio de maqueta en la misma composición · paso «Paso"
        diagram = {
            "layout": "diagrama", "style": "diagram", "arrange": "linea", "edges": [],
            "nodes": [{"id": "a", "label": "A", "color": "cyan", "word": "ahora"},
                      {"id": "b", "label": "B", "color": "cyan", "word": "entra"}],
        }  # fmt: skip
        double = {"layout": "doble", "detail": "Una", "second": {"model": "torre", "modelId": "torre", "label": "Otra"}}
        new = {"model": "torre"}
        cases = {
            "first": [{**new, "transition": "?"}],
            "same model": [{}, {"transition": "?"}],
            "layout": [{}, {**new, "layout": "protagonista", "transition": "?"}],
            "double": [double, {**double, **new, "transition": "?"}],
            "after double": [double, {**new, "transition": "?"}],
            "after a diagram": [diagram, {**new, "transition": "?"}],
        }
        for kind in FRAMES:
            for name, beats in cases.items():
                beats = [{**beat, "transition": kind} if "transition" in beat else beat for beat in beats]
                with self.subTest(kind=kind, case=name), self.assertRaisesRegex(ValueError, message):
                    self.score(*beats)
        with self.assertRaisesRegex(ValueError, message):
            self.score({}, {**new, "at": "c3", "transition": "empuje"}, questions=[QUIZ], luego=210)
        with self.assertRaisesRegex(ValueError, "Transición desconocida · giro. Usa fundido, empuje, relevo, cortina"):
            self.score({}, {**new, "transition": "giro"})
        with self.assertRaisesRegex(ValueError, "transition exige la versión 2"):
            self.score({}, {**new, "transition": "empuje"}, version=1)

    def test_fundido_is_the_montage_of_always(self):
        plain = self.score({}, {"model": "torre"})
        named = self.score({}, {"model": "torre", "transition": "fundido"})
        self.assertEqual(json.dumps(plain), json.dumps(named))

    def test_the_first_pass_lists_the_same_poses(self):
        beats = {"motion": "abre"}, {"model": "torre", "motion": "sube", "transition": "cortina"}
        self.assertEqual(needed([self.score(*beats, collect=True)]), needed([self.score(*beats)]))

    def test_overlays_stay_with_their_model(self):
        first = {
            "pins": [{"anchor": "puerta", "text": "Puerta", "word": "entra"}],
            "stamps": [{"text": "VISTO", "at": [1300, 400], "word": "casa"}],
        }
        second = {
            "model": "torre", "transition": "empuje", "rings": [{"anchor": "cima", "word": "luego"}],
            "travel": [{"icon": "packet", "path": [[1300, 200], {"anchor": "foco"}], "from": "viene", "to": "despues"}],
        }  # fmt: skip
        score = self.score(first, second)
        _, new = strips(score)
        self.assertTrue(roled(score, "pin") and roled(score, "stamp"))
        for row in roled(score, "pin") + roled(score, "stamp"):
            self.assertEqual(row["b"], 186)  # they leave before their model does
        (ring,) = roled(score, "ring")
        for got, want in zip((ring["x"], ring["y"]), screen(ASSETS["torre"]["anchors"]["cima"], new, 200)):
            self.assertAlmostEqual(got, want, delta=0.02)
        (icon,) = roled(score, "traveller")
        for got, want in zip(sample(icon, 290), screen(ASSETS["torre"]["anchors"]["foco"], new, 290)):
            self.assertAlmostEqual(got, want, delta=0.02)
        ride = {"travel": [{"icon": "packet", "path": [[1300, 300], {"anchor": "foco"}], "from": "entra", "to": "luego"}]}
        with self.assertRaisesRegex(ValueError, "Viajero fuera de su paso · packet"):
            self.score(ride, second)  # it would land on a model that is leaving
        with self.assertRaisesRegex(ValueError, "Anillo sin tiempo dentro de su paso · puerta"):
            self.score({"rings": [{"anchor": "puerta", "word": "casa"}]}, second, casa=180)

    def test_models_stay_under_the_overlays_in_any_scene(self):
        travel = [{"icon": "packet", "path": [[1300, 300], [1500, 500]], "from": "viene", "to": "despues"}]
        pins = [{"anchor": "cima", "text": "Cima", "word": "luego"}]
        for order in (("s",), ("a", "s"), ("a", "b", "s", "c")):
            with self.subTest(order=order):
                score = self.score(
                    {"detail": "Con detalle"},
                    {"model": "torre", "transition": "cortina", "travel": travel, "pins": pins},
                    {"model": "casa", "transition": "relevo"},
                    order=order,
                )
                top = max(r["ch"] for r in strips(score))
                self.assertLessEqual(top, 10)
                for row in [r for r in score["items"] if r.get("role") in ("traveller", "pin", "curtain")]:
                    self.assertGreater(row["ch"], top)
                used = [(r["ch"], r["a"], r["b"]) for r in score["items"]]
                for i, (ch, a, b) in enumerate(used):
                    self.assertFalse(any(c == ch and x < b and y > a for c, x, y in used[i + 1 :]))

    def test_three_models_in_a_row(self):
        score = self.score({}, {"model": "torre", "transition": "empuje"}, {"model": "casa", "transition": "cortina"})
        first, second, third = strips(score)
        self.assertEqual([(r["a"], r["b"]) for r in (first, second, third)], [(0, 200), (186, 420), (404, 480)])
        self.assertEqual(seen(second, 300), whole(second, 300))
        self.assertAlmostEqual(window_at(second, 404)[0], 960, delta=0.02)
        self.assertEqual(seen(second, 403), whole(second, 403))


class ReelTests(Montage):
    def test_the_compact_edit_takes_every_transition(self):
        for kind in FRAMES:
            with self.subTest(kind=kind):
                rest, _ = split_progress(self.score({}, {"model": "torre", "transition": kind}))
                compressed(rest, changes(rest), {})


class MotionCheckTests(unittest.TestCase):
    """What check_motion sees, on rows made by hand."""

    def scene(self, *rows):
        base = dict(a=0, b=100, x=1395, y=488, scale=0.77, name="tira")
        return dict(items=[{**base, **row} for row in rows], questions=[{"from": 30, "answerAt": 80}])

    def test_crop_and_growth_count_as_movement_during_a_question(self):
        image = dict(kind="image", role="line")
        model = dict(kind="model", id="casa", frames=[1])
        still = [
            {**model, "window": [[10, 0, 0, 100, 100], [30, 0, 0, 500, 500]], "a": 0, "b": 30},
            {**model, "window": [[80, 0, 0, 100, 100], [90, 0, 0, 500, 500]], "a": 80},
            {**image, "grow": 30},  # it stops on the first frame of the question...
            {**image, "a": 80, "grow": 10},
            {**image, "role": "timer", "grow": 60},
            {**image, "role": "progress", "grow": 99},
        ]
        for row in [still[0], *still[1:2], *still[3:]]:
            with self.subTest(row=row):
                check_motion(self.scene(row))
        for row in (
            {**model, "window": [[20, 0, 0, 100, 100], [40, 0, 0, 500, 500]]},
            {**image, "grow": 40},
            {**image, "a": 50, "grow": 5},
        ):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "Movimiento durante la pregunta · tira"):
                check_motion(self.scene(row))

    def test_only_the_visible_part_covers_a_label(self):
        text = dict(kind="text", text="Rótulo", x=300, y=500, box=[200, 480, 400, 520])
        model = dict(kind="model", id="casa", frames=[1], x=560, y=512, scale=1, box=[0, 0, 1120, 1024],
                     extent=[[1120, 1024], [0, 0, 1120, 1024]])  # fmt: skip
        scene = self.scene(text, {**model, "window": [[0, 500, 100, 900, 900]]})
        scene["questions"] = []
        check_motion(scene)
        scene["items"][1].pop("window")
        with self.assertRaisesRegex(ValueError, "La maqueta tapa un rótulo · Rótulo"):
            check_motion(scene)

    def test_only_a_detail_row_may_pass_the_native_scale(self):
        model = dict(kind="model", id="casa", frames=[1])
        for detail, scale, fine in ((False, 1, True), (False, 1.01, False), (True, 2, True), (True, 2.01, False)):
            scene = self.scene({**model, "scale": scale, **({"detail": True} if detail else {})})
            scene["questions"] = []
            with self.subTest(detail=detail, scale=scale):
                if fine:
                    check_motion(scene)
                else:
                    with self.assertRaisesRegex(ValueError, "por encima de su resolución"):
                        check_motion(scene)


class EverySceneTests(unittest.TestCase):
    def test_both_passes_report_every_broken_scene_in_one_attempt(self):
        scenes, errors = [{"id": "s1"}, {"id": "s2"}, {"id": "s3"}], []

        def failing(bad):
            def compose(scene):
                if scene["id"] == bad:
                    raise ValueError("Falla " + bad)
                return scene["id"]

            return compose

        self.assertEqual(compose_each(scenes, failing("s1"), errors), ["s2", "s3"])
        with self.assertRaisesRegex(ValueError, "^Falla s1$"):
            report_scenes(errors)
        self.assertEqual(compose_each(scenes, failing("s3"), errors), ["s2"])
        with self.assertRaisesRegex(ValueError, r"2 escenas(.|\n)*s1 · Falla s1(.|\n)*s3 · Falla s3"):
            report_scenes(errors)
        report_scenes([])


if __name__ == "__main__":
    unittest.main()
