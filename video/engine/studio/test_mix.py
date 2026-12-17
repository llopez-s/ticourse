from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import mix
from cache import Cache, atomic, sha


class MontageScenesTests(unittest.TestCase):
    def test_montage_scenes_meet_their_timeline_scenes_by_id(self):
        # C6: matched by id, not by position, and a montage of another timeline is refused in Spanish.
        tl = {"scenes": [{"id": "s1", "from": 0}, {"id": "s2", "from": 90}, {"id": "s3", "from": 200}]}
        self.assertEqual(mix.montage_scenes([{"id": "s2"}, {"id": "s3"}], tl), [tl["scenes"][1], tl["scenes"][2]])
        self.assertEqual(mix.montage_scenes([], tl), [])
        with self.assertRaisesRegex(ValueError, "El montaje no coincide con la línea de tiempo · s9"):
            mix.montage_scenes([{"id": "s1"}, {"id": "s9"}], tl)


class MixTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = self.home = Path(tmp.name)
        self.job = SimpleNamespace(
            cache=Cache(home / "cache"),
            cfg={},
            home=home,
            engine=home,
            output=home / "delivery",
            ff_revision="FF",
            reserve=Mock(),
        )
        self.samples = {"a": home / "a.wav", "b": home / "b.wav"}
        for k, p in self.samples.items():
            p.write_bytes(k.encode())
        self.rows = [
            {"id": "a", "from": 0, "audioFrames": 27},
            {"id": "b", "from": 32, "audioFrames": 23},
        ]
        self.tl = dict(durationInFrames=60, segments=self.rows, cues={}, questions=[])
        atomic(home / "sfx/sfx.json", {"sounds": {}})
        self.processor = Mock(SR=48000, HOP=1600)

        def create(name, index):
            def render(*args):
                args[index].write_bytes(name.encode())
                return {}

            return render

        for name, pos in (
            ("render_voice", 3),
            ("effects", 2),
            ("arrange", 4),
            ("duck", 3),
            ("mix_master", 1),
            ("ff", -1),
        ):
            getattr(self.processor, name).side_effect = create(name, pos)

    def invoke(self, processor):
        with (
            patch.object(mix, "music_source", return_value=(self.home / "song", "licensed")),
            patch.dict("sys.modules", {"mix_audio": processor}),
        ):
            return mix.mix(self.job, self.tl, self.samples)

    def test_speech_fingerprint_uses_the_cut_order_and_durations(self):
        cuts = mix.spoken_cuts(self.job.cache, self.rows, self.samples)
        self.assertEqual(cuts[0], ("a", 0, 27, sha(self.samples["a"])))
        self.assertEqual(
            cuts, mix.spoken_cuts(self.job.cache, self.rows, dict(reversed(self.samples.items())))
        )
        self.rows[0]["audioFrames"] += 1
        self.assertNotEqual(cuts, mix.spoken_cuts(self.job.cache, self.rows, self.samples))

    def test_validated_stems_do_not_import_processors_or_request_render_memory(self):
        stems, compressed = self.invoke(self.processor)
        self.assertEqual(set(stems), {"Voz", "Musica", "Mezcla", "Efectos"})
        self.job.cache = Cache(self.home / "cache")
        self.job.reserve.reset_mock()
        self.assertEqual((stems, compressed), self.invoke(None))
        self.assertEqual((self.job.cache.hits, self.job.cache.misses), (6, 0))
        self.job.reserve.assert_not_called()

    def test_only_the_damaged_stem_is_repaired_if_its_bytes_are_restored(self):
        stems, _ = self.invoke(self.processor)
        stems["Voz"].write_bytes(b"x" * stems["Voz"].stat().st_size)
        self.job.cache = Cache(self.home / "cache")
        self.processor.reset_mock()
        self.invoke(self.processor)
        self.processor.render_voice.assert_called_once()
        self.processor.mix_master.assert_not_called()
        self.processor.ff.assert_not_called()
        self.assertEqual((self.job.cache.hits, self.job.cache.misses), (5, 1))

    def test_different_processor_version_rejects_stale_stems(self):
        self.invoke(self.processor)
        self.job.cache = Cache(self.home / "cache")
        self.processor.reset_mock()
        with patch.object(mix, "version", return_value="new"):
            self.invoke(self.processor)
        self.processor.render_voice.assert_called_once()
        self.processor.mix_master.assert_called_once()
        # The encoded track depends on FFmpeg and the actual bytes of the repaired master.
        self.processor.ff.assert_not_called()
