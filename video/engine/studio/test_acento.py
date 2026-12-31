"""Synthetic hisses with known letters. The calibration with real takes is in docs/produccion-blender.md."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import soundfile as sf

import acento
from cache import atomic, load, sha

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

    def test_what_is_not_clear_is_doubtful_and_does_not_stop(self):
        # Almost as strong and sharp as an «s»: not proven, but someone should listen to that second.
        edge = acento.seseo(speech(2, [(0.75, -16.5)]), SR, [VECINA], "vecina")
        self.assertEqual((len(edge["seseo"]), [x["word"] for x in edge["doubtful"]]), (0, ["vecina"]))
        soft = acento.seseo(speech(2, [(0.75, -22)]), SR, [VECINA], "vecina")
        self.assertEqual(soft["doubtful"], [])

    def test_a_hiss_closer_to_the_c_than_to_the_s_that_took_it_is_doubtful(self):
        rows = [dict(kind="s", t=0.60, word="otras", judged=True), dict(kind="z", t=0.76, word="veces", judged=True)]
        for at, expected in ((0.70, ["veces"]), (0.64, [])):
            found = acento.doubtful(rows, {0: 0}, [(at, -9.0, 5000)], [])
            self.assertEqual([x["word"] for x in found], expected)

    def test_a_soft_unvoiced_c_after_the_hiss_clears_the_word(self):
        # «otras veces» with the second word timed too early: the strong hiss is the «s» of the first one.
        x = speech(2, [(0.70, -8), (0.86, -20)])
        t = np.arange(len(x)) / SR
        noise = x - speech(2, [])
        mute = abs(t - 0.86) < 0.04
        x[mute] = noise[mute]
        for text, expected in (("vecina", 0), ("vefina ce", 1)):
            words = [word(text.split()[0].replace("fina", "cifa"), 0.5, 1.1)]
            found = acento.seseo(x, SR, words, text.replace("fina", "cifa"))
            self.assertEqual(len(found["seseo"]) + len(found["doubtful"]), expected)

    def test_a_final_s_that_is_not_heard_counts_only_where_it_should_sound(self):
        quiet, loud = speech(2, []), speech(2, [(1.0, -8)])
        words = [word("datos", 0.5, 1.05), word("para", 1.1, 1.4)]
        self.assertEqual([x["word"] for x in acento.seseo(quiet, SR, words, "datos para")["weak"]], ["datos"])
        self.assertEqual(acento.seseo(loud, SR, words, "datos para")["weak"], [])
        words[1]["w"] = "de"
        self.assertEqual(acento.seseo(quiet, SR, words, "datos de")["weak"], [])

    def test_a_take_without_c_is_told_apart_from_an_unmeasured_one(self):
        self.assertEqual(acento.seseo(speech(2, []), SR, [VECINA], "copia")["letters"], 0)
        self.assertEqual(acento.seseo(speech(2, []), SR, [VECINA], "cocina vieja")["letters"], 1)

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
            # A saved «vale» counts only for the exact take that was heard.
            atomic(Path(tmp) / "escucha.json", {"a": dict(sha256=sha(wav), decision="vale", note="")})
            self.assertEqual(run("render"), [acento.FLAG])
            sf.write(wav, speech(2.1, [(0.75, -8)]), SR)
            with self.assertRaisesRegex(ValueError, "español de España"):
                run("render")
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
