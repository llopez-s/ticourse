"""Version 3 finish: wide compositions, compact column, balanced lines, moving backdrop. And version 2 never changes."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import resources  # noqa: F401 - adds the dependencies of the studio to the path
import acabado
from cache import HERE, Cache
from font_store import fonts
from frames import stills
from graphics import Artwork
from keys import sample
from layout import POSE, STAGES, scene_score, screen_box

GOLDEN = Path(__file__).parent / "fixtures" / "montaje-v2.json"  # made with the engine before version 3
ASSETS = {
    "casa": {"clips": {"abre": [1, 30]}, "anchors": {"foco": [600, 500], "puerta": [400, 620]}},
    "torre": {"clips": {"sube": [1, 40]}, "anchors": {"foco": [560, 400], "cima": [560, 200]}},
}
BOXES = {"casa": [60, 130, 1070, 900], "torre": [250, 120, 900, 900]}
VOICE = dict(ahora=5, entra=40, luego=200, viene=250, sigue=420, todo=460, fin=560)
WHY = "Porque un día completo tiene dos mitades de doce horas cada una y la suma es la que marca el reloj de la torre."
QUIZ = {
    "tag": "Ejemplo", "objective": "Reloj", "q": "¿Cuántas horas hay en un día?", "from": 640, "count": 690,
    "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"], "revealAt": "ok", "answer": 1, "why": WHY,
}  # fmt: skip


def rows(score, kind=None, **want):
    return [r for r in score["items"] if (not kind or r["kind"] == kind) and all(r.get(k) == v for k, v in want.items())]


class Finish(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name, reuse=fonts())))
        cls.art.pose_box = lambda uid, frame: BOXES[uid]

    def mount(self, beats, version, quiz=False, chapter=0, **take):
        cues = [{"id": f"c{i + 1}", "displayIndex": list(VOICE).index(w)} for i, w in enumerate(("ahora", "luego", "sigue"))]
        n = 1180 if quiz else 620
        tl = {
            "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 5, "wordFrames": list(VOICE.values())}],
            "think": [], "questions": [QUIZ] if quiz else [],
            "cues": {**{c["id"]: list(VOICE.values())[c["displayIndex"]] for c in cues}, **({"ok": 900} if quiz else {})},
        }  # fmt: skip
        sc = {"id": "s", "title": "La torre", "takes": [{"id": "t", "display": " ".join(VOICE), "cues": cues, **take}],
              "art": {"modelId": "casa", "beats": beats}}  # fmt: skip
        return scene_score(self.art, sc, tl, ASSETS, "opo", ["z"] * chapter + ["s"], version=version)

    def beats(self, *layouts):
        words = [("c1", "La puerta de la casa", "abre", None), ("c2", "La torre sube por encima de la casa", "sube", "torre"),
                 ("c3", "Otra vez la casa", "abre", "casa")]  # fmt: skip
        return [
            {"at": at, "big": big, "detail": "Un detalle que ocupa más de una línea en su columna", "motion": motion,
             **({"modelId": model} if model else {}), "layout": layout}
            for (at, big, motion, model), layout in zip(words, layouts)
        ]  # fmt: skip

    def reference(self):
        """Version 2 of the same scenes: sides, front, warning, card, transition and a question with its answer."""
        push = self.beats("lateral", "lateral", "protagonista")
        push[1]["transition"] = "empuje"
        push[0]["style"] = "warning"
        card = {"at": "c3", "text": "La regla que cae en el examen", "objective": "La regla", "holdSec": 3}
        return {
            "transicion": self.mount(push, 2),
            "pregunta": self.mount(self.beats("protagonista", "lateral", "lateral"), 2, quiz=True),
            "tarjeta": self.mount([*self.beats("lateral", "protagonista"), {"at": "c3", "big": "Regla", "style": "closing"}], 2, exam=card),
        }

    def test_version_2_is_byte_identical(self):
        text = json.dumps(self.reference(), indent=1, sort_keys=True, ensure_ascii=False) + "\n"
        self.assertEqual(text, GOLDEN.read_text(encoding="utf-8"))

    def test_the_wide_compositions_ask_for_version_3(self):
        with self.assertRaisesRegex(ValueError, "«amplia» exige la versión 3"):
            self.mount(self.beats("amplia", "lateral", "lateral"), 2)

    def test_a_wide_model_is_larger_and_stays_in_its_place(self):
        score = self.mount(self.beats("amplia", "amplia-izquierda", "protagonista"), 3)
        first, second, front = sorted(rows(score, "model"), key=lambda r: r["a"])
        self.assertGreater(first["scale"], 1.35 * front["scale"])
        for row, name in ((first, "amplia"), (second, "amplia-izquierda")):
            for f in range(row["a"], row["b"]):
                x0, y0, x1, y1 = screen_box((POSE, BOXES[row["id"]]), [sample(row, f)[:3]])
                a0, b0, a1, b1 = STAGES[name]
                self.assertTrue(a0 <= x0 and b0 <= y0 and x1 <= a1 and y1 <= b1, (name, f))
            self.assertLessEqual(max(k[3] for k in row.get("keys") or [[0, 0, 0, row["scale"]]]), 1)

    def test_a_transition_between_two_wide_steps(self):
        beats = self.beats("amplia", "amplia", "amplia")
        beats[1]["transition"], beats[2]["transition"] = "cortina", "relevo"
        score = self.mount(beats, 3)
        self.assertEqual(len(rows(score, role="curtain")), 1)

    def test_the_column_is_compact_and_the_eyebrow_stays(self):
        for layout in ("lateral", "amplia"):
            score = self.mount(self.beats(layout, layout, layout), 3)
            brows = {r["y"] for r in rows(score, "text", font="Cifras") if r["y"] > 120}
            self.assertEqual(brows, {acabado.EYEBROW})
            for beat in score["beats"]:
                own = [r for r in rows(score, "text", a=beat["a"]) if r["y"] > 240]
                head = max(r["box"][3] for r in own if r["font"] == "Titulo")
                rule = next(r for r in rows(score, "image", a=beat["a"], role="line") if r.get("grow"))
                detail = min(r["box"][1] for r in own if r["font"] == "Medio")
                self.assertLess(rule["y"] - head, 60)
                self.assertLess(detail - rule["y"], 60)

    def test_an_exam_card_uses_the_column(self):
        card = {"at": "c3", "text": "La regla que cae en el examen", "objective": "La regla", "holdSec": 3}
        score = self.mount([*self.beats("lateral", "amplia"), {"at": "c3", "big": "Regla", "style": "closing"}], 3, exam=card)
        self.assertEqual(score["exam"][0]["text"], card["text"])
        self.assertIn("PARA EL EXAMEN · LA REGLA", [r["text"] for r in rows(score, "text")])

    def test_the_question_stays_still_over_a_neutral_backdrop(self):
        score = self.mount(self.beats("amplia", "lateral", "amplia"), 3, quiz=True, chapter=1)
        quiz = score["questions"][0]
        for row in rows(score, name="Fondo anterior"):
            self.assertFalse(row["a"] < quiz["answerAt"] and row["b"] > quiz["from"])
        base = sorted(rows(score, name="Fondo"), key=lambda r: r["a"])
        self.assertEqual([r["a"] for r in base][0], 0)
        self.assertTrue(all(p["b"] == q["a"] for p, q in zip(base, base[1:])))  # never a frame without backdrop
        self.assertEqual(base[-1]["b"], score["duration"])
        self.assertEqual({r["ch"] for r in base}, {5})
        self.assertIn(quiz["from"], [r["a"] for r in base])
        self.assertLessEqual(max(r["box"][3] for r in rows(score, "text", role="option")), 870)

    def test_the_answer_shares_its_axis_with_the_model(self):
        old = self.mount(self.beats("lateral", "protagonista", "lateral"), 2, quiz=True)
        new = self.mount(self.beats("lateral", "protagonista", "lateral"), 3, quiz=True)
        self.assertGreater(rows(new, role="answer")[0]["y"], rows(old, role="answer")[0]["y"])

    def test_the_progress_bar_can_still_be_split(self):
        from compact import split_progress

        for chapter in (0, 2):
            split_progress(self.mount(self.beats("amplia", "lateral", "amplia"), 3, chapter=chapter))


class LineTests(unittest.TestCase):
    def broken(self, text, width, count, title=False):
        return acabado.balance(text.split(), lambda s: 10 * len(s), width, count, title)

    def test_no_line_ends_in_a_weak_word(self):
        lines = self.broken("La medida protege igual que la que falta en la lista", 280, 3)
        self.assertFalse([line for line in lines[:-1] if line.split()[-1] in acabado.WEAK])

    def test_a_paragraph_leaves_no_orphan(self):
        lines = self.broken("Se escribe quién la propuso y quién la aprobó en su día", 520, 2)
        self.assertGreater(len(lines[-1]) * 10, acabado.SHORT_END * 520)

    def test_a_title_is_even(self):
        first, second = self.broken("Medidas compensatorias y adicionales", 330, 2, True)
        self.assertLess(abs(len(first) - len(second)), 16)

    def test_an_eyebrow_breaks_at_its_dot(self):
        class Face:
            getlength = staticmethod(lambda text: 10 * len(text))

        class Art:
            face = staticmethod(lambda font, pt: Face)

        self.assertEqual(acabado.eyebrow(Art, "EQUIPO ANTIGUO  ·  SUPUESTO", 34, 200), "EQUIPO ANTIGUO\nSUPUESTO")
        self.assertEqual(acabado.eyebrow(Art, "COPIAS  ·  EJEMPLO", 34, 200), "COPIAS  ·  EJEMPLO")

    def test_one_more_line_only_if_it_fits(self):
        class Art:
            face = staticmethod(lambda font, pt: type("Face", (), {"getlength": staticmethod(lambda text: 10 * len(text))}))

        # «BÁSICA L2» only holds together with a third line: at 170 px, two lines part one of the codes.
        text, lines = "Categoría MEDIA L3", ["Categoría MEDIA", "L3"]
        written, broken = acabado.together(Art, "MEDIA L3 ALTA L4", 50, 90, ["MEDIA L3", "ALTA L4"], 3)
        self.assertEqual((written, broken), ("MEDIA L3 ALTA L4", ["MEDIA L3", "ALTA L4"]))
        long, parts = "Una categoría MEDIA L3", ["Una categoría MEDIA", "L3"]
        self.assertEqual(len(acabado.together(Art, long, 50, 200, parts, 1)[1]), 2)
        tight = "Nivel de MEDIA L3 y ALTA L4"
        three = acabado.together(Art, tight, 50, 155, ["Nivel de MEDIA", "L3 y ALTA L4"], 2)[1]
        self.assertFalse([line for line in three[1:] if acabado.CODE.match(line)])
        self.assertEqual(acabado.together(Art, text, 50, 100, ["Categoría", "MEDIA", "L3"], 3, room=1)[1], ["Categoría", "MEDIA", "L3"])

    def test_a_label_with_a_measured_box_keeps_its_breaks(self):
        from layout import FITTED

        self.assertEqual(set(FITTED), {"node-label", "bar-label"})

    def test_a_code_in_brackets_counts_too(self):
        self.assertTrue(all(acabado.CODE.match(word) for word in ("L3", "28.3", "(L3)", "«28.3»")))
        self.assertFalse(acabado.CODE.match("MEDIA"))

    def test_a_code_stays_with_its_word(self):
        lines = self.broken("Madurez mínima BÁSICA L2, MEDIA L3, ALTA L4", 170, 4, True)
        self.assertFalse([line for line in lines if acabado.CODE.match(line)])

    def test_every_word_stays_in_order_and_nothing_overflows(self):
        text = "Cada medida lleva su nivel de madurez y la categoría pide un mínimo que hay que demostrar con pruebas"
        lines = self.broken(text, 300, 5)
        self.assertEqual(" ".join(lines), text)
        self.assertLessEqual(max(10.35 * len(line) for line in lines), 300)

    def test_without_a_way_it_says_so(self):
        self.assertIsNone(self.broken("incompatibilidades", 50, 1))


class FrozenTests(unittest.TestCase):
    def test_every_frozen_action_comes_in_one_message(self):
        with self.assertRaisesRegex(ValueError, "casa · f0; torre · f40"):
            stills([True] * 100, [(0, 20, "casa"), (40, 60, "torre")])


if __name__ == "__main__":
    unittest.main()
