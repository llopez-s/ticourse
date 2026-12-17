import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from cache import Cache, atomic, sha
from prerequisites import check_inputs, music_source


class InputsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.job = SimpleNamespace(
            engine=self.root,
            tools={"blender": "blender", "models": self.root},
            phase="pases",
            cache=Cache(self.root / "cache"),
            cfg={"music": "Piano.wav"},
            takes=[],
        )

    def test_artwork_does_not_require_a_voice_or_encoder(self):
        with patch("prerequisites.shutil.which", return_value="blender") as which:
            check_inputs(self.job, ["maquetas", "pases"])
            which.assert_called_once_with("blender")

    def test_detect_the_missing_tool_and_assets_before_launching_the_first_model(self):
        with patch("prerequisites.shutil.which", return_value=None):
            with self.assertRaises(ValueError) as failure:
                check_inputs(self.job, ["voz", "maquetas", "montar", "previa"])
            for part in ["blender", "ffprobe", "JetBrainsMonoVariable", "talker.onnx"]:
                self.assertIn(part, str(failure.exception))

    def test_license_must_be_for_this_recording_and_name(self):
        source = self.root / "music/library/Piano.wav"
        source.parent.mkdir(parents=True)
        source.write_bytes(b"music")
        ledger = self.root / "music/LICENSES.md"
        for name, digest in [("Otro Piano.wav", sha(source)), ("Piano.wav", "wrong")]:
            atomic(ledger, "\x60" + name + "\x60 " + digest)
            with self.assertRaisesRegex(ValueError, "licencia"):
                music_source(self.job)
        atomic(ledger, "\x60Piano.wav\x60 " + sha(source))
        self.assertEqual(music_source(self.job), (source, sha(source)))
