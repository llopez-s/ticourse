"""Montage controls: stillness, motion during questions, model over text, opaque box."""

import tempfile
import unittest
from pathlib import Path

import contextlib
import io

from layout import still_warnings, stillness, validate

KEYS = [[10, 100, 200, 1, 1], [20, 300, 200, 1, 1]]


def text(a, b, name, box, role="label", **extra):
    return dict(
        kind="text", a=a, b=b, name=name, text=name, size=40, color="#FFFFFF", paper="#000000",
        box=box, x=box[0], y=box[1], ch=30, role=role, font="Medio", **extra,
    )  # fmt: skip


def strip(a, b, name="s", **extra):
    return dict(kind="image", a=a, b=b, name=name, x=500, y=500, ch=9, path="p.png", **extra)


def plain(duration, *rows, questions=(), beats=(), **extra):
    return dict(
        id="t", duration=duration, items=list(rows), questions=list(questions), markers={}, beats=list(beats), **extra
    )


def shown(duration):
    """A label on screen the whole scene: a version 2 frame is never empty (validate's blank-frame guard)."""
    return text(0, duration, "rótulo", [110, 700, 700, 760])


def quiz_scene(*extra_rows, **extra):
    """A valid question: from 0, count 30, answerAt 180, end 240."""
    rows = [text(0, 180, "opt" + str(i), [200, 300 + 60 * i, 900, 340 + 60 * i], role="option") for i in range(4)]
    rows += [
        text(f, min(180, f + 30), str((180 - f + 29) // 30), [1500, 100, 1600, 160], role="count")
        for f in range(30, 180, 30)
    ]
    rows.append(text(180, 240, "respuesta", [200, 100, 900, 150], role="answer"))
    quiz = {"from": 0, "count": 30, "answerAt": 180, "trapAt": 240, "end": 240}
    return plain(240, *rows, *extra_rows, questions=[quiz], **extra)


class StillnessTests(unittest.TestCase):
    def test_stillness_flags_gap_over_300_and_warns_over_240(self):
        long = plain(301, strip(0, 301), shown(301))
        self.assertEqual(stillness(long)["gaps"], [[0, 301]])
        with self.assertRaisesRegex(ValueError, "Escena quieta más de 10 s"):
            validate(long, version=2)
        warn = stillness(plain(250, strip(0, 250)))
        self.assertEqual(warn["warnings"], [[0, 250]])
        self.assertEqual(warn["gaps"], [])

    def test_warnings_of_8_to_10_s_stay_in_the_v2_score_and_reach_the_log(self):
        # C1: a v2 score keeps its 8-10 s holds; composition prints them so the job log shows them.
        scene = validate(plain(250, strip(0, 250), shown(250)), version=2)
        self.assertEqual(scene["stillWarnings"], [[0, 250]])
        self.assertNotIn("stillWarnings", validate(plain(250, strip(0, 250)), version=1))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            still_warnings([scene, plain(30, strip(0, 30))])
        self.assertEqual(out.getvalue().strip(), "Aviso · escena t quieta 8,3 s (fotogramas 0-250)")

    def test_progress_strip_does_not_hide_stillness(self):
        bar = strip(0, 400, "bar", role="progress", grow=399)
        self.assertEqual(stillness(plain(400, strip(0, 400), bar))["gaps"], [[0, 400]])

    def test_question_window_is_exempt(self):
        quiz = {"from": 0, "count": 30, "answerAt": 500, "trapAt": 600, "end": 600}
        got = stillness(plain(600, questions=[quiz]))
        self.assertEqual(got["exempt"], [[0, 500]])
        self.assertEqual(got["gaps"], [])

    def test_still_beat_requires_reason(self):
        beat = dict(a=0, b=400, mark=None, frame=0, word=None, starts={}, still=True)
        scene = plain(400, strip(0, 400), shown(400), beats=[beat])
        with self.assertRaisesRegex(ValueError, "Falta el motivo de la quietud"):
            validate(scene, version=2)
        beat["stillWhy"] = "Lectura del cuadro"
        validate(scene, version=2)
        self.assertEqual(stillness(scene)["exempt"], [[0, 400]])

    def test_still_beat_exempts_only_its_span(self):
        beat = dict(a=0, b=300, mark=None, frame=0, word=None, starts={}, still=True, stillWhy="x")
        rest = dict(a=300, b=700, mark=None, frame=300, word=None, starts={})
        scene = plain(700, strip(0, 700), shown(700), beats=[beat, rest])
        got = stillness(scene)
        self.assertEqual(got["exempt"], [[0, 300]])
        self.assertEqual(got["gaps"], [[300, 700]])
        with self.assertRaisesRegex(ValueError, "Escena quieta más de 10 s"):
            validate(scene, version=2)

    def test_nothing_moves_during_question_v2(self):
        validate(quiz_scene(), version=2)  # the counter ticks and that is fine
        for name, row in [
            ("keys", strip(0, 240, "k", keys=[[40, 100, 200, 1, 1], [60, 300, 200, 1, 1]])),
            ("pin", strip(50, 100, "p", role="pin")),
            ("ring", strip(50, 100, "r", role="ring")),
        ]:
            with self.subTest(name), self.assertRaisesRegex(ValueError, "Movimiento durante la pregunta"):
                validate(quiz_scene(row), version=2)
        # the same motion after answerAt is allowed
        validate(quiz_scene(strip(0, 240, "k", keys=[[190, 100, 200, 1, 1], [210, 300, 200, 1, 1]])), version=2)
        # and v1 never looks at it
        validate(quiz_scene(strip(50, 100, "p", role="pin")), version=1)

    def test_model_box_must_not_cover_text_v2(self):
        label = text(0, 400, "rótulo", [200, 300, 800, 340])
        model = dict(kind="model", a=0, b=400, name="m", id="m", x=1000, y=500, ch=7, frames=["a"], scale=1)
        overlapping = {**model, "box": [700, 280, 1200, 700]}
        apart = {**model, "box": [900, 280, 1200, 700]}
        validate(plain(400, label, apart, strip(0, 200)), version=2)
        with self.assertRaisesRegex(ValueError, "La maqueta tapa un rótulo"):
            validate(plain(400, label, overlapping, strip(0, 200)), version=2)
        validate(plain(400, label, overlapping, strip(0, 200)), version=1)

    def test_v1_validate_unchanged(self):
        # a scene that v2 rejects for stillness, and a still flag without reason, pass untouched in v1
        validate(plain(1000, strip(0, 1000), beats=[dict(a=0, b=1000, still=True)]), version=1)
        self.assertEqual(validate(plain(1000, strip(0, 1000))), plain(1000, strip(0, 1000)))


class OpaqueBoxTests(unittest.TestCase):
    def test_opaque_box_ignores_faint_alpha(self):
        from PIL import Image

        from plates import opaque_box

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "a.png")
            image = Image.new("RGBA", (20, 10), (0, 0, 0, 0))
            image.putpixel((3, 2), (255, 0, 0, 255))
            image.putpixel((8, 6), (255, 0, 0, 200))
            image.putpixel((15, 9), (255, 0, 0, 16))
            image.save(path)
            self.assertEqual(opaque_box(str(path)), (3, 2, 9, 7))
            blank = Path(folder, "b.png")
            Image.new("RGBA", (4, 4), (0, 0, 0, 0)).save(blank)
            self.assertIsNone(opaque_box(str(blank)))


if __name__ == "__main__":
    unittest.main()
