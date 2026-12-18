"""No .blend or private media needed. Tests exercise the score and actual font metrics."""

import os
import shutil
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from PIL import Image

from cache import HERE, Cache
from compact import changes, compressed, identity, split_progress
from encode_stills import progress_strip, concat_script
from portable import check_cover
from edit import needed, sources, visual_key
from frames import decoded, review, schedule, stills, visible
from graphics import Artwork, DARK, WHITE
from layout import Board, contrast, scene_score, validate
from plates import compose_region, pose_plan, twins, WINDOWS, MODELS, matching_windows


class ScoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name)))

    def test_real_fonts_wrap_and_refuse_unreadable_strings(self):
        with self.assertRaisesRegex(ValueError, "legibilidad"):
            self.art.lines("largo" * 80, 100, 50, 32, 2, "Medio")
        self.assertGreater(contrast(DARK, WHITE), 4.5)
        b = Board(self.art, "inicio", 120)
        b.text(0, 120, 110, 400, "Texto", 42, 800)
        b.data["items"][0]["size"] = 24
        with self.assertRaisesRegex(ValueError, "pequeño"):
            validate(b.data)
        for size, x, y, color in [(56, 1700, 400, WHITE), (48, 110, 900, WHITE), (48, 110, 400, DARK)]:
            b = Board(self.art, "inicio", 120)
            b.text(0, 120, x, y, "Subtítulo", size, 800, color, minimum=14)
            with self.assertRaises(ValueError):
                validate(b.data)

    def test_overlapping_text_rejected_but_adjacent_cuts_allowed(self):
        b = Board(self.art, "entrada", 120)
        b.text(0, 40, 120, 400, "Primer texto", 50, 770)
        b.text(40, 120, 120, 400, "Segundo texto", 50, 770)
        validate(b.data)
        b.text(39, 70, 120, 400, "Colisión", 50, 770)
        with self.assertRaisesRegex(ValueError, "pisan"):
            validate(b.data)

    def build_quiz(self):
        b = Board(self.art, "prueba", 650)
        q = {
            "tag": "Ejemplo",
            "objective": "Reloj",
            "q": "¿Cuántas horas hay en un día?",
            "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"],
            "count": 100,
            "revealAt": "ok",
            "trapAt": "nota",
            "answer": 1,
            "trap": 3,
            "why": "Dos veces doce.",
            "trapWhy": "Doce es medio día.",
        }
        b.quiz(0, 650, q, {}, {"from": 0, "marks": {"ok": 250, "nota": 368}})
        return validate(b.data)

    QUESTION = {
        "tag": "Ejemplo",
        "objective": "Reloj",
        "q": "¿Cuántas horas hay en un día?",
        "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"],
        "count": 100,
        "revealAt": "ok",
        "trapAt": "nota",
        "answer": 1,
        "trap": 3,
        "why": "Dos veces doce.",
        "trapWhy": "Doce es medio día.",
    }
    MODEL = ("network", 1, [120, 90, 1000, 930])  # opaque box in pose pixels

    def quiz_v2(self, **changes):
        b = Board(self.art, "prueba", 650)
        q = {**self.QUESTION, **changes}
        b.quiz(0, 650, q, {}, {"from": 0, "marks": {"ok": 250, "nota": 368}}, version=2, model=self.MODEL)
        return b.data

    def test_answer_image_when_explanation_fits(self):
        score = self.quiz_v2()
        (row,) = [r for r in score["items"] if r["kind"] == "model"]
        self.assertEqual((row["a"], row["b"]), (250, 650))  # not a frame before the answer
        self.assertEqual(score["questions"][0]["answerAt"], 250)
        x0, y0, x1, y1 = row["box"]
        self.assertTrue(1150 <= x0 < x1 <= 1780 and y1 <= 693)  # right column, above the trap panel
        self.assertLessEqual(row["scale"], 1.0)
        self.assertEqual(row["keys"][0][4], 0)  # it slides in
        answer = [i for i in score["items"] if i.get("role") in ("answer", "label") and i["a"] == 250]
        self.assertTrue(answer and all(i["box"][2] <= 1070 for i in answer if i["a"] == 250 and i["size"] >= 44))
        validate(score, 2)

    def test_answer_full_width_when_too_long(self):
        why = "Cada reloj de la red consulta a su servidor y corrige su propia hora sin saltos bruscos. " * 3
        long = self.quiz_v2(why=why)
        self.assertFalse([r for r in long["items"] if r["kind"] == "model"])
        today = Board(self.art, "prueba", 650)
        today.quiz(0, 650, {**self.QUESTION, "why": why}, {}, {"from": 0, "marks": {"ok": 250, "nota": 368}})
        self.assertEqual(long["items"], today.data["items"])

    def test_answer_sizes_and_explanation_row(self):
        score = self.quiz_v2()
        rows = {i["text"]: i for i in score["items"] if i["kind"] == "text" and i["a"] == 250}
        self.assertGreaterEqual(rows["Veinticuatro"]["size"], 56)
        self.assertGreaterEqual(rows["Dos veces doce."]["size"], 44)
        self.assertLessEqual(rows["Dos veces doce."]["box"][2], 1070)

    def test_trap_panel_lowers_the_floor_for_the_explanation(self):
        why = "Cada reloj de la red consulta a su servidor y corrige su propia hora sin saltos bruscos. " * 3
        with_trap = self.quiz_v2(why=why)
        self.assertFalse([r for r in with_trap["items"] if r["kind"] == "model"])
        b = Board(self.art, "prueba", 650)
        q = {k: v for k, v in self.QUESTION.items() if k not in ("trapAt", "trap", "trapWhy")}
        b.quiz(0, 650, {**q, "why": why}, {}, {"from": 0, "marks": {"ok": 250}}, version=2, model=self.MODEL)
        self.assertTrue([r for r in b.data["items"] if r["kind"] == "model"])

    def test_answer_model_needs_a_preview_box(self):
        b = Board(self.art, "prueba", 650)
        with self.assertRaisesRegex(ValueError, "caja de vista previa"):
            b.quiz(0, 650, self.QUESTION, {}, {"from": 0, "marks": {"ok": 250, "nota": 368}},
                   version=2, model=("network", 1, None))  # fmt: skip

    AFTER = {"after": {"top": "12 ms", "bottom": "30 ms", "result": "42 ms", "note": "Suma de los dos tramos."}}

    def after_v2(self, end=650, **changes):
        b = Board(self.art, "prueba", end)
        q = {**self.QUESTION, **changes}
        b.quiz(0, end, q, self.AFTER, {"from": 0, "marks": {"ok": 250, "nota": 368}}, version=2, model=self.MODEL)
        return b.data

    def test_after_panel_builds_up_in_version_2(self):
        score = self.after_v2()
        starts = {i["text"]: i["a"] for i in score["items"] if i["kind"] == "text" and i["a"] >= 250}
        starts["Suma"] = next(a for t, a in starts.items() if t.startswith("Suma"))
        self.assertEqual([starts[t] for t in ("Veinticuatro", "12 ms", "30 ms", "42 ms", "Suma")],
                         [250, 295, 340, 385, 430])  # fmt: skip
        self.assertFalse([r for r in score["items"] if r["kind"] == "model"])
        result = next(i for i in score["items"] if i.get("text") == "42 ms")
        self.assertEqual(result["keys"][0][4], 0)
        self.assertEqual({k[3] for k in result["keys"]}, {1})  # no scale change on text
        today = Board(self.art, "prueba", 650)
        today.quiz(0, 650, self.QUESTION, self.AFTER, {"from": 0, "marks": {"ok": 250, "nota": 368}})
        self.assertTrue(all(i["a"] in (250, 368) for i in today.data["items"] if i["kind"] == "text" and i["a"] >= 250))  # v1: all at once

    def test_after_panel_shows_the_answer_fully_at_answer_time(self):
        # R22 slid the answer line in from alpha 0: at answerAt the body was empty («Fotograma negro»).
        score = self.after_v2()
        for text in ("RESPUESTA", "Veinticuatro"):
            row = next(i for i in score["items"] if i.get("text", "").startswith(text) and i["a"] >= 250)
            self.assertEqual(row["a"], 250)
            self.assertFalse(row.get("keys"))  # appears as in version 1
            self.assertFalse(row.get("fade"))
        later = next(i for i in score["items"] if i.get("text") == "12 ms")
        self.assertEqual(later["keys"][0][4], 0)  # the later entries still slide in
        validate(score, 2)

    def test_validate_v2_rejects_a_frame_with_nothing_visible_in_the_body(self):
        b = Board(self.art, "vacia", 120)
        b.text(0, 60, 110, 400, "Primero", 50, 770)
        b.text(60, 120, 110, 400, "Segundo", 50, 770)
        b.slide(len(b.items) - 1)  # enters from alpha 0 with nothing else on screen
        b.data["version"] = 2
        with self.assertRaisesRegex(ValueError, "Fotograma sin imagen · escena vacia · fotograma 60"):
            validate(b.data, 2)
        validate(b.data, 1)  # version 1 is not checked
        # A header above the body (the brand at y 75) does not count as something on screen.
        b.text(0, 120, 144, 75, "ALERT", 34, 125)
        with self.assertRaisesRegex(ValueError, "Fotograma sin imagen"):
            validate(b.data, 2)

    def test_long_after_window_needs_reveal_still(self):
        with self.assertRaisesRegex(ValueError, "quieta"):
            validate(self.after_v2(end=1300), 2)
        with self.assertRaisesRegex(ValueError, "motivo de la quietud"):
            self.after_v2(end=1300, reveal={"still": True})
        score = self.after_v2(end=1300, reveal={"still": True, "stillWhy": "Se lee la cuenta completa"})
        validate(score, 2)

    def test_after_panel_in_a_short_window_fails_in_spanish(self):
        with self.assertRaisesRegex(ValueError, "no deja tiempo para entrar poco a poco"):
            self.after_v2(end=250 + 60, trapAt=None)

    def test_v1_ignores_the_model(self):
        b = Board(self.art, "prueba", 650)
        marks = {"from": 0, "marks": {"ok": 250, "nota": 368}}
        b.quiz(0, 650, self.QUESTION, {}, marks, model=self.MODEL)
        c = Board(self.art, "prueba", 650)
        c.quiz(0, 650, self.QUESTION, {}, marks)
        self.assertEqual(b.data["items"], c.data["items"])

    def test_no_answer_can_be_suggested_before_the_reveal(self):
        score = self.build_quiz()
        for role, updates in [
            ("answer", {"a": 249}),
            ("option", {"color": "#ffcccc"}),
            ("trap", {"a": 20}),
            ("count", {"text": "9"}),
        ]:
            changed = deepcopy(score)
            next(i for i in changed["items"] if i.get("role") == role).update(updates)
            with self.assertRaises(ValueError):
                validate(changed)
        score["questions"][0]["answerAt"] -= 1
        with self.assertRaises(ValueError):
            validate(score)

    def test_automatic_scene_for_each_track_and_card_without_cue(self):
        tl = {
            "scenes": [{"id": "s", "from": 0, "end": 600, "durationInFrames": 600}],
            "segments": [{"id": "t", "from": 12}],
            "think": [],
            "questions": [],
            "cues": {},
        }
        sc = {"id": "s", "title": "El tiempo", "takes": [{"id": "t"}], "art": {"modelId": "network"}}
        assets = {"network": {"clips": {"connect": [1, 38]}}}
        for track in ("opo", "gcti", "secplus"):
            score = scene_score(self.art, sc, tl, assets, track, ["s"])
            self.assertEqual(len(needed([score])["network"]), 38)
            schedule({"scenes": [score]}, tl)
        sc["takes"][0]["exam"] = {
            "text": "Una hora son sesenta minutos",
            "objective": "Tiempo",
            "holdSec": 5,
            "at": None,
        }
        self.assertEqual(scene_score(self.art, sc, tl, assets, "opo", ["s"])["exam"][0]["a"], 0)

    def test_freeze_check_includes_the_end_and_ignores_intentional_static_text(self):
        frozen = [False] * 10 + [True] * 48
        self.assertEqual(stills(frozen, [(1, 9, "correcto")]), [[10, 58]])
        with self.assertRaisesRegex(ValueError, "congelada"):
            stills(frozen, [(10, 58, "modelo")])

    def test_freeze_check_skips_a_one_pose_nudge_before_a_hold(self):
        frozen = [False] * 10 + [True] * 48
        self.assertEqual(stills(frozen, [(20, 21, "empujón"), (30, 32, "dos poses")]), [[10, 58]])
        with self.assertRaisesRegex(ValueError, "congelada"):
            stills(frozen, [(20, 23, "tres poses")])

    @unittest.skipUnless(shutil.which(os.environ.get("FFMPEG", "ffmpeg")), "Se requiere FFmpeg")
    def test_limited_luma_expansion_is_independent_of_chroma(self):
        # The same Y plane must not be rematrixed when its blue chroma changes.
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            video = folder / "luma.y4m"
            n = 960 * 540
            with video.open("wb") as file:
                file.write(b"YUV4MPEG2 W960 H540 F30:1 Ip A1:1 C420jpeg XCOLORRANGE=LIMITED\n")
                for y, u, v in [(16, 128, 128), (41, 128, 128), (41, 143, 120), (235, 128, 128)]:
                    file.write(b"FRAME\n" + bytes([y]) * n + bytes([u]) * (n // 4) + bytes([v]) * (n // 4))
            job = SimpleNamespace(
                threads=1, logs=folder, tools={"ffmpeg": os.environ.get("FFMPEG", "ffmpeg")}
            )
            frames = list(decoded(job, video))
            self.assertEqual(len(frames), 4)
            self.assertTrue(np.array_equal(frames[1], frames[2]))
            for image, level in zip(frames, [0, 29, 29, 255], strict=True):
                self.assertLessEqual(np.abs(image - level).max(), 1)

    def test_pixels_detect_missing_ink_and_dark_frames(self):
        m = np.zeros((270, 480), dtype=np.int16)
        row = dict(box=[200, 220, 600, 300], size=42, text="Dos horas")
        with self.assertRaises(ValueError):
            visible(m, row)
        m[59:71, 54:146:3] = 210
        self.assertGreaterEqual(visible(m, row)["width"], 90)
        job = SimpleNamespace(output=Path("."), checkpoint=lambda: None, progress=lambda *_: None)
        with patch("frames.decoded", return_value=[np.zeros_like(m)]):
            with self.assertRaisesRegex(ValueError, "negro"):
                review(
                    job,
                    None,
                    {"durationInFrames": 1, "questions": [], "scenes": []},
                    {"scenes": []},
                    {"samples": []},
                )


class AnimationTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"kind": "model", "id": "lift", "a": 0, "b": 40, "frames": [1, 2, 2, 3]},
            {"kind": "text", "text": "Una hora", "font": "Medio", "a": 10, "b": 39, "fade": 2},
            {
                "kind": "image",
                "path": "barra",
                "a": 0,
                "b": 40,
                "grow": 39,
                "y": 1076.5,
                "role": "progress",
                "x": 320,
                "width": 640,
            },
        ]
        self.score = {"items": self.items, "duration": 40}
        self.hashes = {k: "abc" for k in sources(self.score)}

    def test_progress_does_not_double_count_the_completed_section(self):
        bar = self.items[-1]
        bar["x"] = 960
        with self.assertRaisesRegex(ValueError, "sección"):
            split_progress(self.score)
        self.items.insert(0, dict(kind="image", ch=7, role="line", y=1076.5, x=320, width=640, a=0, b=40))
        body, _ = split_progress(self.score)
        self.assertEqual([x["kind"] for x in body["items"]], ["model", "text"])
        with tempfile.TemporaryDirectory() as name:
            p = Path(name) / "bar.png"
            marker = Path(name) / "prog.png"
            Image.new("RGBA", (640, 7), (83, 233, 252, 255)).save(p)
            for preview, w, alpha in ((True, 960, [0, 255, 255, 64]), (False, 1920, [255] * 5 + [64])):
                progress_strip(p, 640, preview, marker)
                with Image.open(marker) as image:
                    self.assertEqual(image.size, (w, len(alpha)))
                    self.assertEqual([image.getpixel((0, i))[-1] for i in range(len(alpha))], alpha)
            with self.assertRaisesRegex(ValueError, "anchura"):
                progress_strip(p, 615, True, marker)

    def test_sparse_reel_preserves_visibility_pose_and_linear_keys(self):
        body, _ = split_progress(self.score)
        timeline = changes(body)
        packet = compressed(body, timeline, {"3": {"name": "x"}, "11": {"name": "y"}})
        self.assertEqual(list(packet["tasks"]), ["2", "4"])
        reel = packet["scores"][0]
        self.assertEqual(reel["duration"], 7)
        for i, original in enumerate(timeline):
            self.assertEqual(identity(body, original, self.hashes, "r"), identity(reel, i, self.hashes, "r"))

    def test_missing_blender_media_on_cover(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "portada.png"
            for color in ("#d400c4", "#000000"):
                Image.new("RGB", (1920, 1080), color).save(path)
                with self.assertRaisesRegex(ValueError, "magenta|maqueta"):
                    check_cover(path)

    def test_holds_exclude_only_redundant_frames(self):
        body, bar = split_progress(self.score)
        self.assertEqual(changes(body), [0, 1, 3, 10, 11, 12, 39])
        self.assertEqual(bar["path"], "barra")
        ident = lambda frame: identity(body, frame, self.hashes, "r")
        self.assertEqual(ident(1), ident(2))
        self.assertNotEqual(ident(1), ident(3))
        self.assertNotEqual(ident(10), ident(11))
        self.assertEqual(ident(12), ident(38))
        self.assertNotEqual(ident(38), ident(39))
        bar["grow"] = 4
        with self.assertRaises(ValueError):
            split_progress(self.score)

    def test_local_key_ignores_other_scenes_and_depends_on_actual_inputs(self):
        def signature():
            return visual_key(self.score, self.hashes, ["5.3"], False)

        k = signature()
        self.hashes["other"] = "new"
        self.score["from"] = 1000
        self.assertEqual(k, signature())
        self.hashes["media/fonts/Medio.ttf"] = "different"
        self.assertNotEqual(k, signature())
        self.hashes["media/fonts/Medio.ttf"] = "abc"
        self.items[1]["text"] = "Otra hora"
        self.assertNotEqual(k, signature())
        self.assertNotEqual(signature(), visual_key(self.score, self.hashes, ["5.3"], True))

    def test_final_hold_is_explicit_in_the_concat_file(self):
        txt = concat_script([0, 5], {0: Path("a.png"), 5: Path("b.png")}, 60)
        self.assertEqual(txt.count("file 'b.png'"), 2)
        self.assertAlmostEqual(sum(float(s[9:]) for s in txt.splitlines() if s.startswith("duration ")), 2)

    def test_only_calibrated_actions_can_borrow_a_backdrop(self):
        for uid, profile in WINDOWS.items():
            name = uid.split("-")[0]
            shape = dict(
                name=name, key=profile["key"], clips=MODELS[name], regions={"action": [0.2, 0.2, 0.3, 0.3]}
            )
            all_poses = [i for a, b in shape["clips"].values() for i in range(a, b + 1)]
            rules = matching_windows(dict(format=1, models=WINDOWS), {uid: shape})[uid]
            for frame, (base, box) in pose_plan(shape, all_poses, rules=rules).items():
                if box:
                    solo = pose_plan(shape, [frame], rules=rules)
                    self.assertEqual(solo[frame], (base, box))
                    self.assertEqual(solo[base], (None, None))
                    self.assertEqual(set(solo), {1, frame, base})
            self.assertTrue(all(not v[1] for v in pose_plan(shape, all_poses).values()))
            self.assertTrue(
                all(not v[1] for v in pose_plan(shape, all_poses, crop=False, rules=rules).values())
            )
            with self.assertRaises(ValueError):
                pose_plan(shape, [0])
            with self.assertRaises(ValueError):
                matching_windows(dict(format=1, models=WINDOWS), {uid: dict(shape, key="other")})
        lift = dict(name="lift", clips=MODELS["lift"], regions={"up": [0.2, 0.2, 0.3, 0.3]})
        box = [0.1, 0.2, 0.3, 0.4]
        self.assertEqual(pose_plan(lift, [8], rules=[[2, 12, 16, box]])[16], (None, None))
        self.assertEqual(
            pose_plan(dict(lift, regions={"up": None}), [8], rules=[[2, 12, 16, box]])[8], (None, None)
        )
        for unsafe in [
            [[2, 12, 8, box]],
            [[2, 12, 16, box], [16, 18, 8, box]],
            [[1, 2, 12, box]],
            [[2, 9, 16, box], [6, 12, 15, box]],
            [[2, 12, 16, [-1, 0, 1, 1]]],
            [[2, 47, 1, box]],
        ]:
            with self.assertRaises(ValueError):
                pose_plan(lift, [6], rules=unsafe)

    def test_twin_poses_need_the_same_fingerprint_and_crop(self):
        box = [0.1, 0.2, 0.3, 0.4]
        plan = {1: (None, None), 2: (None, None), 3: (1, box), 4: (1, box), 5: (None, None), 6: (None, None)}
        states = {"1": "a", "2": "a", "3": "a", "4": "a", "5": "b", "6": "a"}
        # Same fingerprint and no crop: copy the first. A crop only matches the same crop.
        self.assertEqual(twins(plan, states), {2: 1, 4: 3, 6: 1})
        # A model without fingerprints, or a frame without one, always renders.
        self.assertEqual(twins(plan, None), {})
        self.assertEqual(twins(plan, {"1": "a"}), {})
        self.assertEqual(twins(plan, {"2": "a", "6": "a"}), {6: 2})

    def test_static_backdrop_and_animated_region_replace_alpha_correctly(self):
        with tempfile.TemporaryDirectory() as name:
            dest, back, front = (Path(name) / f"{s}.png" for s in ("dest", "back", "front"))
            Image.new("RGBA", (192, 160), "#ff0000").save(back)
            Image.new("RGBA", (96, 80), (0, 0, 0, 0)).save(front)
            compose_region(dest, back, front, [0.25, 0.25, 0.75, 0.75])
            with Image.open(dest) as out:
                self.assertEqual(out.getpixel((96, 80))[3], 0)
                self.assertEqual(out.getpixel((23, 13)), (255, 0, 0, 255))

    def test_quality_gate_only_includes_distinct_renders_and_flags_local_errors(self):
        from compare import summarize

        cases = [
            dict(id="full", sameSource=True, psnr=None, over32Pct=0),
            dict(id="same", sameSource=False, psnr=None, over32Pct=0),
            dict(id="clean", sameSource=False, psnr=49, over32Pct=0.0009),
            dict(id="blur", sameSource=False, psnr=46, over32Pct=0),
            dict(id="spot", sameSource=False, psnr=50, over32Pct=0.002),
        ]
        report = summarize({"poses": cases})
        self.assertEqual(report["inspect"], ["blur", "spot"])
        self.assertEqual(report["minPsnr"], 46)
        self.assertEqual(report["compared"], 4)
        self.assertEqual(report["shared"], 1)
        self.assertIsNone(summarize({"poses": cases[:1]})["minPsnr"])

    def test_motion_holds_before_each_spoken_word(self):
        from blocking import bind, perform

        cue = bind(
            {"motion": "switches", "sync": {"step1": "uno"}, "actionCues": {"1": "uno", "4": "dos"}},
            {"uno": 20, "dos": 26}.__getitem__,
        )
        self.assertEqual(cue["starts"]["step1"], 20)
        self.assertEqual(perform(cue, 1, 6, 18, 18), [1, 1, 1, 2, 3, 3, 3, 3, 4, 5, 6])
        with self.assertRaises(ValueError):
            perform({**cue, "poses": {1: 20, 4: 21}}, 1, 6, 18, 18)
