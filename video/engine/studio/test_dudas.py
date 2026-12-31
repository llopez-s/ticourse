"""Only a person's answer about the exact take clears a doubt."""

import re
import tempfile
import unittest
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import numpy as np
import soundfile as sf

import dudas
import pipeline
from cache import Cache, load

A, B = "a" * 64, "b" * 64


def found(*flags, **more):
    return {**dict(flags=list(flags), differences=[], breaths=[], pause=0.4), **more}


class Doubts(unittest.TestCase):
    def test_each_reason_is_plain_and_points_at_the_second(self):
        row = found(
            "cotejar dicción u omisión",
            "pausa",
            "posible aspiración o sibilante",
            differences=[dict(op="replace", expected="dos", heard="2"), dict(op="replace", expected="casar", heard="cazar"), dict(op="delete", expected="y", heard="")],
            pause=1.42,
            breaths=[[1.6, 1.8]],
        )
        accent = dict(judged=2, seseo=[], doubtful=[dict(word="hacia,", at=5.83, db=-10)], weak=[])
        got = dudas.reasons(row, accent)
        self.assertEqual(got[0]["text"], "El programa ha entendido otra cosa: «cazar» donde pone «casar»; «—» donde pone «y»")
        self.assertEqual(got[1]["text"], "Hay una pausa larga (1,4 s)")
        self.assertEqual(got[2]["at"], [1.6])
        self.assertEqual(got[3], dict(text="Ce o zeta dudosa: «hacia»", at=[5.83]))

    def test_the_answers_are_read_strictly(self):
        text = "\ufeffEscucha · x · episodio\r\ns01-01 aaaaaaaaaa vale\r\n\r\ns01-02 bbbbbbbbbb repetir · corta la ese\r\n"
        got = dudas.parse(text)
        self.assertEqual((got["s01-01"]["what"], got["s01-02"]["note"]), ("vale", "corta la ese"))
        for bad in ("", "s01-01 vale", "s01-01 aaaaaaaaaa quizá", "s1 aaaaaaaaaa vale\ns1 aaaaaaaaaa repetir"):
            with self.assertRaises(ValueError):
                dudas.parse(bad)

    def test_an_answer_belongs_to_the_take_that_was_heard(self):
        with tempfile.TemporaryDirectory() as tmp:
            job = SimpleNamespace(home=Path(tmp))
            dudas.record(job, dict(uno=A, dos=B), "uno aaaaaaaaaa vale\ndos bbbbbbbbbb repetir · corta la ese")
            self.assertTrue(dudas.approved(job, "uno", A))
            self.assertFalse(dudas.approved(job, "uno", B))
            self.assertFalse(dudas.approved(job, "dos", B))
            before = load(Path(tmp) / dudas.LEDGER)
            with self.assertRaisesRegex(ValueError, "ha cambiado"):
                dudas.record(job, dict(uno=B, dos=B), "dos bbbbbbbbbb vale\nuno aaaaaaaaaa vale")
            self.assertEqual(load(Path(tmp) / dudas.LEDGER), before)

    def test_a_new_take_asks_again(self):
        report = dict(uno=found("pausa"), dos=found(), tres=found(), cuatro=found())
        measured = dict(judged=1, seseo=[], doubtful=[], weak=[])
        accent = dict(uno=measured, dos=measured, tres={**measured, "judged": 0}, cuatro=measured)
        digests = dict.fromkeys(report, A)
        ask, unmeasured = dudas.pending(report, accent, digests, {})
        self.assertEqual((list(ask), unmeasured), (["uno"], ["tres"]))
        vale = dict(sha256=A, decision="vale", note="")
        ledger = dict(uno=vale, tres=vale, cuatro=dict(sha256=B, decision="repetir", note="corta"))
        ask, unmeasured = dudas.pending(report, accent, digests, ledger)
        self.assertEqual((list(ask), unmeasured), (["cuatro"], []))
        self.assertEqual(ask["cuatro"][0]["text"], "Toma nueva, pediste repetirla: «corta»")
        self.assertIn("uno", dudas.pending(report, accent, {**digests, "uno": B}, ledger)[0])

    def test_the_page_lists_only_the_doubtful_takes_and_forgets_the_approved(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            t = np.arange(24000) / 24000
            waves = {}
            for i, uid in enumerate(("uno", "dos", "tres")):
                waves[uid] = home / (uid + ".wav")
                sf.write(waves[uid], (0.1 + i / 50) * np.sin(2 * np.pi * 300 * t), 24000)
            job = SimpleNamespace(
                home=home,
                slug="x",
                scope="episodio",
                cfg=dict(title="Título <a>"),
                cache=Cache(home / "cache"),
                **{k: Mock() for k in ("checkpoint", "progress")},
            )
            measured = dict(judged=1, seseo=[], doubtful=[], weak=[])
            accent = dict(uno=measured, dos=measured, tres={**measured, "judged": 0})
            report = dict(uno=found("pausa", pause=1.5), dos=found(), tres=found())
            texts = dict(uno="Uno & <b>", dos="Dos", tres="Tres")
            page = dudas.write(job, waves, texts, report, accent)
            text = page.read_text("utf-8")
            cards = re.findall(r'data-uid="(\w+)" data-sha="(\w{10})"', text)
            self.assertEqual([uid for uid, _ in cards], ["uno", "tres"])
            self.assertNotRegex(text, r"@[A-Z]+@|<b>|<a>")
            for name in re.findall(r'src="([^"]+)"', text):
                self.assertTrue((page.parent / name).is_file())
            job.cfg["answers"] = "\n".join(f"{uid} {digest} vale" for uid, digest in cards)
            again = dudas.write(job, waves, texts, report, accent)
            self.assertEqual(again, page)
            self.assertIn("No queda ninguna duda", page.read_text("utf-8"))

    def test_the_phase_gets_the_voice_its_text_and_the_accent_of_this_run(self):
        job = SimpleNamespace(phase="dudas", cfg={}, takes=[dict(id="uno", display="Uno")], stage=lambda _: nullcontext())
        line = dict(id="uno-intercept", display="Mensaje")
        with (
            patch("prerequisites.check_inputs"),
            patch("pipeline.check_example_accents"),
            patch("pipeline.synthesize", return_value=dict(uno="a.wav")),
            patch("messages.synthesize_messages", return_value=([line], {"uno-intercept": "b.wav"})),
            patch("pipeline.recognize", return_value={}),
            patch("pipeline.voice_checks", return_value="dicción"),
            patch("messages.message_checks"),
            patch("pipeline.check_accent", return_value="acento"),
            patch("dudas.write") as write,
        ):
            pipeline.produce(job)
        waves = {"uno": "a.wav", "uno-intercept": "b.wav"}
        texts = {"uno": "Uno", "uno-intercept": "Mensaje"}
        write.assert_called_once_with(job, waves, texts, "dicción", "acento")
        self.assertIn("dudas", pipeline.ROUTES["subtitulos"])


if __name__ == "__main__":
    unittest.main()
