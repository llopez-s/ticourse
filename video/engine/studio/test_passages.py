import tempfile
import unittest
from pathlib import Path
import numpy as np
import soundfile as sf

from passages import SR, HOP, passages


class PassageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "Voz.wav"
        self.tl = dict(
            scenes=[{"from": 0}, {"from": 105}],
            segments=[
                dict(id="suave", audioFrames=90, **{"from": 0}),
                dict(id="fuerte", audioFrames=90, **{"from": 105}),
            ],
            questions=[dict(count=210, revealAt="solucion")],
            cues=dict(solucion=360),
            durationInFrames=405,
        )
        self.known = {"media/audio/Voz.wav": "huella-1", "media/audio/Mezcla.wav": "huella-2"}

    def test_select_independent_spoken_windows_and_keep_endpoints_in_the_program(self):
        audio = np.zeros(405 * HOP)
        tone = np.sin(2 * np.pi * 440 * np.arange(90 * HOP) / SR)
        audio[: 90 * HOP] = 0.05 * tone
        audio[105 * HOP : 195 * HOP] = 0.1 * tone
        sf.write(self.file, audio, SR)
        output = passages(self.tl, self.file, self.known)
        self.assertEqual((output["voice"], output["mix"]), ("huella-1", "huella-2"))
        points = output["points"]
        self.assertEqual([p["label"] for p in points], ["Suave", "Fuerte", "Transición", "Pausa", "Cierre"])
        self.assertAlmostEqual(points[1]["lufs"] - points[0]["lufs"], 6.02, places=1)
        self.assertEqual(
            [(p["start"], p["end"]) for p in points], [(0, 90), (105, 195), (60, 180), (180, 405), (255, 405)]
        )

    def test_very_short_scenes_do_not_invent_pause_or_extremes(self):
        self.tl.update(
            durationInFrames=10,
            segments=[{"id": "a", "from": 0, "audioFrames": 9}],
            scenes=[{"from": 0}],
            questions=[],
        )
        sf.write(self.file, np.zeros(10 * HOP), SR)
        self.assertEqual(
            passages(self.tl, self.file, self.known)["points"], [dict(label="Cierre", start=0, end=10)]
        )
        sf.write(self.file, np.zeros(9 * HOP), SR)
        with self.assertRaisesRegex(ValueError, "duración"):
            passages(self.tl, self.file, self.known)

    def test_silence_is_not_a_quiet_voice(self):
        sf.write(self.file, np.zeros(405 * HOP), SR)
        self.assertEqual(len(passages(self.tl, self.file, self.known)["points"]), 3)
