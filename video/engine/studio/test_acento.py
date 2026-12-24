"""Synthetic hisses with known letters. The calibration with real takes is in docs/produccion-blender.md."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import soundfile as sf

import acento
from cache import load

SR = 24000


def speech(seconds, hisses):
    """A steady low voice plus high-frequency noise: (centre, dB against the voice)."""
    t = np.arange(round(seconds * SR)) / SR
    x = 0.2 * np.sin(2 * np.pi * 400 * t)
    noise = np.fft.rfft(np.random.default_rng(3).standard_normal(len(t)))
    f = np.fft.rfftfreq(len(t), 1 / SR)
    noise[(f < 4000) | (f > 9000)] = 0
    noise = np.fft.irfft(noise, len(t))
    noise *= np.sqrt(np.mean(x**2) / np.mean(noise**2))
    for at, db in hisses:
        m = abs(t - at) < 0.045
        x[m] += noise[m] * 10 ** (db / 20)
    return x


def word(w, a, b):
    return dict(w=w, a=a, b=b)


VECINA = word("vecina", 0.5, 1.1)


class Accent(unittest.TestCase):
    def test_letters_that_differ_in_castilian(self):
        self.assertEqual([k for k, *_ in acento.hisses("Consorcio.")], ["s", "z"])
        self.assertEqual([k for k, *_ in acento.hisses("dirección")], ["z"])
        self.assertEqual([k for k, *_ in acento.hisses("¿quizás?")], ["z", "s"])
        self.assertEqual([k for k, *_ in acento.hisses("ocho")], ["s"])
        self.assertEqual(acento.hisses("copia"), [])

    def test_a_strong_c_is_seseo_and_a_soft_one_is_castilian(self):
        for db, expected in ((-8, 1), (-22, 0)):
            found = acento.seseo(speech(2, [(0.75, db)]), SR, [VECINA], "vecina")
            self.assertEqual((found["judged"], len(found["seseo"])), (1, expected))

    def test_the_s_of_the_same_word_does_not_accuse_the_c(self):
        words = [word("Consorcio", 0.5, 1.3)]
        s, c = (0.5 + 0.8 * p / 9 for p in (3.5, 6.5))
        ok = acento.seseo(speech(2, [(s, -8), (c, -22)]), SR, words, "Consorcio")
        bad = acento.seseo(speech(2, [(s, -8), (c, -8)]), SR, words, "Consorcio")
        self.assertEqual((len(ok["seseo"]), len(bad["seseo"])), (0, 1))

    def test_a_word_misheard_or_without_c_is_unmeasured_not_approved(self):
        x = speech(2, [(0.75, -8)])
        self.assertEqual(acento.seseo(x, SR, [VECINA], "copia")["judged"], 0)
        self.assertEqual(acento.seseo(x, SR, [word("copia", 0.5, 1.1)], "copia")["judged"], 0)

    def job(self, folder, phase, **take):
        row = dict(id="a", spoken="vecina", **take)
        return SimpleNamespace(home=Path(folder), phase=phase, takes=[row], tools=dict(profile=folder))

    def test_seseo_stops_costly_phases_unless_someone_has_listened(self):
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "a.wav"
            sf.write(wav, speech(2, [(0.75, -8)]), SR)
            asr = {"a": dict(words=[VECINA])}

            def run(phase, **take):
                report = {"a": dict(flags=[])}
                acento.check_accent(self.job(tmp, phase, **take), {"a": wav}, asr, report)
                return report["a"]["flags"]

            for phase in ("alinear", "subtitulos", "qa"):
                self.assertEqual(run(phase), [acento.FLAG])
            for phase in sorted(acento.COSTLY):
                with self.assertRaisesRegex(ValueError, "español de España\na · «vecina»"):
                    run(phase)
                self.assertEqual(run(phase, acento="escuchado"), [acento.FLAG])
            self.assertEqual(len(load(Path(tmp) / "acento.json")["a"]["seseo"]), 1)

    def test_an_example_with_seseo_fails_before_speech(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "emociones/intriga"
            folder.mkdir(parents=True)
            (folder / "referencia.txt").write_text("vecina", "utf-8")
            asr = {"ejemplo-intriga": dict(words=[VECINA])}
            job = self.job(tmp, "producir", emocion="intriga")
            with patch("voice.recognize", return_value=asr) as listen:
                sf.write(folder / "referencia.wav", speech(2, [(0.75, -22)]), SR)
                acento.check_example_accents(job)
                sf.write(folder / "referencia.wav", speech(2, [(0.75, -8)]), SR)
                with self.assertRaisesRegex(ValueError, "ejemplo de intriga"):
                    acento.check_example_accents(job)
                listen.reset_mock()
                job.takes = [dict(id="a", spoken="vecina")]
                acento.check_example_accents(job)
                listen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
