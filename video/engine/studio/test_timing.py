"""Timebase, script fidelity and early answer regressions."""

import unittest
from alignment import boundaries, captions, compare, lines, subtitle_text, timecode, timeline
from conform import transcript


class TimingTests(unittest.TestCase):
    def test_spoken_acronym_has_one_display_start(self):
        take = {
            "id": "uno",
            "spoken": "El eme te te erre baja",
            "display": "El MTTR baja",
            "tokens": [{"spokenStart": i} for i in [0, 1, 5]],
        }
        words = [dict(w=w, a=i / 2, b=i / 2 + 0.38) for i, w in enumerate(take["spoken"].split())]
        self.assertEqual(boundaries(take, words, 3, 90), [0, 15, 75, 90])
        words[1]["a"] = words[1]["b"]
        times = boundaries(take, words, 3, 90)
        self.assertTrue(all(x < y for x, y in zip(times, times[1:])))

    def test_asr_differences_stay_visible_for_human_review(self):
        take = {"display": "Pasan 24 horas", "spoken": "Pasan veinticuatro horas"}
        exact = compare(take, {"text": take["spoken"], "words": [{"a": 0, "b": 1, "prob": 0.97}]})
        self.assertEqual(exact["flags"], [])
        wrong = compare(take, {"text": "Pasan horas", "words": [{"a": 1, "b": 1, "prob": 0.2}]})
        self.assertEqual(len(wrong["flags"]), 3)
        self.assertEqual(wrong["differences"][0]["op"], "delete")

    def test_alternative_diction_preserves_the_script_word_map_and_requires_review(self):
        take = dict(
            id="t",
            display="El MTTR y MTBF",
            scriptedSpoken="El eme te te erre y eme te be efe",
            spoken="El promedio eme te te erre y eme te be efe",
            tokens=[dict(spokenStart=i) for i in [0, 1, 5, 6]],
        )
        words = [dict(w=w, a=i / 3, b=i / 3 + 0.21, prob=0.999) for i, w in enumerate(take["spoken"].split())]
        result = compare(take, dict(text=take["spoken"], words=words))
        self.assertIn("comprobar lectura alternativa con el guion", result["flags"])
        self.assertEqual(boundaries(take, words, 4, 120)[3], 70)

    def test_exact_numeric_forms_are_not_mistaken_for_omissions(self):
        for spoken, written in [
            ("ciento cincuenta días", "150 días"),
            ("dos mil horas", "2 .000 horas"),
            ("noventa y nueve coma noventa y siete", "99 ,97"),
            ("uno coma cero cinco", "1,05"),
        ]:
            result = compare({"display": spoken, "spoken": spoken}, {"text": written, "words": []})
            self.assertFalse(result["flags"])
            self.assertTrue(result["numberSpellings"])
            bad = compare({"display": spoken, "spoken": spoken}, {"text": written + " cero", "words": []})
            self.assertIn("cotejar dicción u omisión", bad["flags"])
        for bad in ["99,95", "99,7", "99.97", "9.997", "99 97"]:
            speech = "noventa y nueve coma noventa y siete"
            self.assertTrue(
                compare({"display": speech, "spoken": speech}, {"text": bad, "words": []})["flags"]
            )

    def test_subtitles_preserve_the_words_and_obey_all_limits(self):
        text = "El reloj atrasa unos segundos cada día. En un año se acumulan más de seis minutos."
        times = [i * 11 for i in range(len(text.split()) + 1)]
        rows = captions(text, times)
        self.assertEqual(" ".join(" ".join(c["text"] for c in rows).split()), text)
        for cue in rows:
            self.assertLessEqual(len(cue["text"].splitlines()), 2)
            self.assertLessEqual(max(map(len, cue["text"].splitlines())), 42)
            self.assertLessEqual(len(cue["text"]) * 30 / (cue["b"] - cue["a"]), 17)
            self.assertTrue(42 <= cue["b"] - cue["a"] <= 186)
        self.assertIn("WEBVTT\n\n00:00:00.000 -->", subtitle_text(rows, True))
        self.assertIn("1\n00:00:00,000 -->", subtitle_text(rows, False))
        self.assertEqual(timecode(108001), "01:00:00.033")

    def test_break_changes_are_allowed_without_rewriting_narration(self):
        text = "Son dos tiempos distintos."
        times = [0, 12, 24, 36, 60]
        custom = ["Son dos\ntiempos distintos."]
        self.assertEqual(captions(text, times, 0, custom)[0]["text"], custom[0])
        for bad in [["Son tres tiempos distintos."], ["Son dos\ntiempos\ndistintos."], ["  " + text]]:
            with self.assertRaises(ValueError):
                captions(text, times, 0, bad)
        self.assertIsNone(captions("Esta frase necesita más tiempo.", [0, 4, 8, 12, 16, 20]))
        self.assertIsNone(lines(["x" * 43]))

    def question(self, ms=5000, advance=0):
        q = {"options": ["uno", "dos", "tres", "cuatro"], "revealAt": "ok", "countdownMs": ms}
        takes = [
            {"id": "a", "question": q, "display": "¿Cuántos?", "cues": [], "pauseMs": 200},
            {"id": "b", "display": "Tres.", "cues": [{"id": "ok", "displayIndex": 0}], "pauseMs": 0},
        ]
        scene = {"title": "Preguntas", "chapter": 1, "id": "s1", "takes": takes}
        timing = {
            t["id"]: dict(frames=60, words=[0, 60], tempo=1, captions=[dict(a=0, b=60, text=t["display"])])
            for t in takes
        }
        timing["a"]["captions"][0]["b"] += advance
        return timeline([scene], timing)

    def test_answer_begins_on_the_frame_after_the_full_countdown(self):
        tl = self.question()
        q = tl["questions"][0]
        self.assertEqual(tl["cues"]["ok"] - q["count"], 150)
        self.assertEqual(tl["segments"][1]["from"], tl["cues"]["ok"])
        self.assertIn("D. cuatro\nTres.", transcript("Una duda", tl))
        with self.assertRaisesRegex(ValueError, "cuenta atrás"):
            self.question(ms=4900)
        with self.assertRaisesRegex(ValueError, "Subtítulo"):
            self.question(advance=7)

    def test_think_and_intercept_holds_are_respected(self):
        for kind, name, field in [("think", "think", "q"), ("intercept", "intercepts", "text")]:
            row = {
                "id": "a",
                "pauseMs": 300,
                "display": "Atención.",
                "cues": [],
                kind: {field: "Mensaje", "holdMs": 4000},
            }
            tl = timeline(
                [{"id": "c", "title": "A", "takes": [row]}],
                {"a": dict(frames=60, words=[0, 60], tempo=1, captions=[])},
            )
            self.assertEqual(tl[name][0]["from"], 72 if kind == "think" else 12)
            self.assertEqual(tl["segments"][0]["from"], 12 if kind == "think" else 132)
            self.assertEqual(tl["durationInFrames"], 12 + 60 + 9 + 120 + 12)

    def test_intercept_voice_never_overlaps_the_reply(self):
        from messages import speech, supplement

        row = dict(
            id="line",
            display="Respuesta.",
            pauseMs=100,
            cues=[dict(id="marca", displayIndex=0)],
            intercept=dict(text="¿Antes de nada?", holdMs=3500),
        )
        aux = supplement(row)
        timing = {
            "line": dict(frames=60, words=[0, 60], tempo=1, captions=[dict(a=0, b=60, text=row["display"])]),
            aux["id"]: dict(
                frames=120, words=[0, 40, 61, 120], tempo=1, captions=[dict(a=0, b=120, text=aux["display"])]
            ),
        }
        plan = timeline([dict(title="Mi escena", id="s1", takes=[row])], timing)
        self.assertEqual([s["from"] for s in speech(plan)], [16, 146])
        self.assertEqual(plan["cues"]["marca"], 146)
        self.assertEqual([(c["a"], c["b"]) for c in plan["captions"]], [(16, 136), (146, 206)])
        self.assertIn("Mi escena\n\nMensaje · ¿Antes de nada?\nRespuesta.", transcript("Clase", plan))
