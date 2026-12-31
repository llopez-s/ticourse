"""Emotional examples per take. Without them, every key and prompt signature must stay as delivered."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import numpy as np
import soundfile as sf

import emociones
import norte
import voice
from cache import Cache, load
from prerequisites import check_inputs

MODELS = ("speaker_encoder", "codec_embed", "residual_embed", "talker", "text_embed", "code_predictor")


def take(uid, spoken, seed=7, **extra):
    return dict(id=uid, spoken=spoken, display=spoken, seed=seed, **extra)


class Studio(unittest.TestCase):
    """Real synthesize functions, cache and files. Only the four calls into the models are replaced."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        base = self.root / "modelos/base-1.7B/cpu_int8"
        for file in [base / (n + ".onnx") for n in MODELS] + [
            base / "config.json",
            self.root / "modelos/qwen/tokenizer.json",
            self.root / "modelos/qwen/decoder_12hz_fp32.onnx",
        ]:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(file.name)
        self.profile = self.root / "qwc-norte-plaza"  # the folder names the voice
        self.example(self.profile, 1, "Referencia de siempre.")
        for i, name in enumerate(("intriga", "sorpresa"), 2):
            self.example(self.profile / "emociones" / name, i, "Ejemplo de " + name)

    def example(self, folder, value, text, *, rate=24000, channels=1):
        folder.mkdir(parents=True, exist_ok=True)
        np.save(folder / "referencia.npy", np.full((30, 16), value, np.int64))
        sound = np.full((30 * 1920, channels), value / 100)
        sf.write(folder / "referencia.wav", sound, rate, subtype="PCM_24")
        (folder / "referencia.txt").write_text(text, "utf-8")

    def run_with(self, synthesize, takes, name, **cfg):
        """Return the artifact keys, the prompts asked for, the batches, the decoder warm-ups and the log."""
        seen = SimpleNamespace(prompts=[], batches=[], warm=[])
        folder = self.root / name

        def embeddings(cache, base, models, profile, texts, threads, signature):
            parts = [(profile / ("referencia." + ext)).read_bytes() for ext in ("wav", "npy", "txt")]
            seen.prompts.append((signature, list(texts)))
            return {t: (parts, t) for t in texts}, "pad"

        class Actor:
            def __init__(self, base, threads):
                seen.actors = getattr(seen, "actors", 0) + 1

            def generate(self, rows, prompts, pad, progress):
                seen.batches.append([(r["id"], prompts[r["spoken"]]) for r in rows])
                progress(1)
                return [np.full((9, 16), len(r["spoken"]), np.int64) for r in rows]

        def decode(decoder, ref, codes):
            seen.warm.append(int(ref[0, 0]))
            return np.full(2400, 0.2)

        job = SimpleNamespace(
            tools=dict(models=str(self.root / "modelos"), profile=str(self.profile)),
            cache=Cache(folder / "cache"),
            library=folder / "biblioteca",
            logs=folder / "logs",
            cfg=cfg,
            phase="voz",
            initial=dict(logical=16, physical=12, ramMiB=16000),
            takes=takes,
            **{k: Mock() for k in ("record", "reserve", "checkpoint", "progress", "emergency_checkpoint")},
        )
        with (
            patch("norte.embeddings", embeddings),
            patch("norte.Actor", Actor),
            patch("norte.session"),
            patch("norte.decode", decode),
        ):
            waves = synthesize(job)
        seen.keys = {p.parent.name: p.name for p in (folder / "cache").glob("*/*.ok")}
        seen.receipts = {p.parent.name: load(p)["key"] for p in (folder / "cache").glob("*/*.ok")}
        seen.log = load(job.logs / "tomas.json")
        for row in seen.log.values():
            row["wav"] = Path(row["wav"]).name
        seen.text = (job.logs / "tomas.json").read_text("utf-8").replace(json.dumps(str(folder))[1:-1], "")
        seen.job, seen.waves = job, waves
        return seen


class InvariantTests(Studio):
    ROWS = [
        take("a", "Una frase corta.", 1),
        take("b", "Otra frase bastante más larga que la primera.", 2, breath=[]),
        take("c", "Y la última.", 3, tempo=0.95),
    ]

    def test_without_emotions_everything_is_identical_to_the_original_route(self):
        before = self.run_with(voice.synthesize, self.ROWS, "antes")
        after = self.run_with(emociones.synthesize, self.ROWS, "ahora")
        self.assertEqual(set(before.keys), {k + t for k in ("codigo-", "voz-") for t in "abc"})
        for field in ("keys", "receipts", "prompts", "batches", "warm", "log", "text"):
            self.assertEqual(getattr(before, field), getattr(after, field), field)
        # An explicit «neutra» reaching Python also takes the original route.
        neutral = [{**r, "emocion": "neutra"} for r in self.ROWS]
        with patch("voice.synthesize", return_value="original") as original:
            self.assertEqual(emociones.synthesize(SimpleNamespace(takes=neutral, tools=dict(profile=str(self.profile)))), "original")
            original.assert_called_once()

    def test_another_voice_signs_its_own_takes(self):
        before = self.run_with(emociones.synthesize, self.ROWS, "norte")
        self.profile = self.root / "qwc-locutor-radio"
        self.example(self.profile, 5, "Referencia del locutor.")
        other = self.run_with(emociones.synthesize, self.ROWS, "locutor")
        self.assertEqual({row["voice"] for row in before.log.values()}, {"qwc-norte-plaza"})
        self.assertEqual({row["voice"] for row in other.log.values()}, {"qwc-locutor-radio"})
        self.assertFalse(set(before.keys.values()) & set(other.keys.values()))
        self.profile = self.root / "sin-registrar"
        self.example(self.profile, 6, "Nadie la conoce.")
        with self.assertRaisesRegex(ValueError, "Voz sin registrar"):
            self.run_with(emociones.synthesize, self.ROWS, "otra")

    def test_one_emotion_leaves_the_other_takes_untouched(self):
        before = self.run_with(voice.synthesize, self.ROWS, "antes")
        rows = [self.ROWS[0], {**self.ROWS[1], "emocion": "intriga"}, {**self.ROWS[2], "emocion": "neutra"}]
        mixed = self.run_with(emociones.synthesize, rows, "mixto")
        for name in ("codigo-a", "voz-a", "codigo-c", "voz-c"):
            self.assertEqual(before.receipts[name], mixed.receipts[name], name)
        for name in ("codigo-b", "voz-b"):
            self.assertNotEqual(before.receipts[name], mixed.receipts[name], name)
        self.assertEqual(before.log["a"], mixed.log["a"])
        self.assertEqual(before.prompts[0][0], mixed.prompts[0][0])
        self.assertEqual(list(mixed.waves), ["a", "b", "c"])

    def test_delivered_takes_are_reused_when_an_emotion_arrives_later(self):
        self.run_with(voice.synthesize, self.ROWS, "video")
        rows = [self.ROWS[0], self.ROWS[1], {**self.ROWS[2], "emocion": "sorpresa"}]
        later = self.run_with(emociones.synthesize, rows, "video")
        self.assertEqual([[uid for uid, _ in batch] for batch in later.batches], [["c"]])
        self.assertEqual(len(later.warm), 1)
        again = self.run_with(emociones.synthesize, rows, "video")
        self.assertEqual((again.prompts, again.batches, again.warm), ([], [], []))

    def test_the_take_key_recipe_is_pinned(self):
        # If this changes, every delivered take would be synthesized again.
        row = dict(id="a", spoken="Cuatro mil horas", seed=727, emocion="intriga")
        signature = [1, "codigo-a", voice.voice_key(row, "v1")]
        expected = [1, "codigo-a", ["v1", "Cuatro mil horas", 727, "contexto", "Spanish", 0.77, 0.84, 50, 1.05, (4, 4)]]
        self.assertEqual(signature, expected)


class ContextTests(Studio):
    def test_a_batch_mixes_contexts_and_keeps_the_identity(self):
        rows = [
            take("n", "Frase neutra de prueba."),
            take("i", "Frase con intriga.", emocion="intriga"),
            take("t", "Frase tensa.", emocion="sorpresa"),
        ]
        seen = self.run_with(emociones.synthesize, rows, "lote")
        self.assertEqual((seen.actors, len(seen.batches)), (1, 1))
        used = {uid: parts for uid, (parts, _) in seen.batches[0]}
        original = (self.profile / "referencia.wav").read_bytes()
        for uid, folder in [("n", "."), ("i", "emociones/intriga"), ("t", "emociones/sorpresa")]:
            example = self.profile / folder
            self.assertEqual(
                used[uid],
                [original, *((example / f).read_bytes() for f in ("referencia.npy", "referencia.txt"))],
            )
        # The decoder continues the codes of the same example.
        self.assertEqual(seen.warm, [1, 2, 3])
        self.assertEqual(len({row["reference"] for row in seen.log.values()}), 1)
        self.assertEqual(seen.log["i"]["emocion"], "intriga")
        self.assertNotIn("ejemplo", seen.log["n"])

    def test_batches_follow_the_same_size_and_order_as_the_original(self):
        rows = [take(str(i), "a" * n) for i, n in enumerate((5, 10, 6, 55, 60))]
        expected = list(voice.bundles(rows, 2))
        self.assertEqual(list(emociones.groups(rows, 2)), expected)
        for row, name in zip(rows, ("intriga", "neutra", "sorpresa", "intriga", "sorpresa")):
            row["emocion"] = name
        self.assertEqual(list(emociones.groups(rows, 2)), expected)

    def test_the_same_sentence_with_two_emotions_never_shares_a_batch(self):
        rows = [
            take("a", "¿Por qué?"),
            take("b", "¿Por qué?", emocion="intriga"),
            take("c", "¿Por qué?", emocion="intriga", seed=9),
            take("d", "Porque sí.", emocion="sorpresa"),
        ]
        batches = [[r["id"] for r in group] for group in emociones.groups(rows, 4)]
        self.assertEqual(batches, [["d", "a"], ["b", "c"]])
        seen = self.run_with(emociones.synthesize, rows, "repetida")
        texts = {uid: parts[2].decode() for batch in seen.batches for uid, (parts, _) in batch}
        self.assertEqual(
            texts,
            dict(a="Referencia de siempre.", b="Ejemplo de intriga", c="Ejemplo de intriga", d="Ejemplo de sorpresa"),
        )

    def test_changing_an_example_only_renews_its_own_takes(self):
        rows = [
            take("n", "Neutra."),
            take("i", "Intriga.", emocion="intriga"),
            take("t", "Tensa.", emocion="sorpresa"),
        ]
        first = self.run_with(emociones.synthesize, rows, "uno").receipts
        folder = self.profile / "emociones/sorpresa"
        sf.write(folder / "referencia.wav", np.zeros(4800), 24000)  # only for listening
        self.assertEqual(self.run_with(emociones.synthesize, rows, "dos").receipts, first)
        (folder / "referencia.txt").write_text("Otra frase.", "utf-8")
        second = self.run_with(emociones.synthesize, rows, "tres").receipts
        self.assertEqual({k for k in first if first[k] != second[k]}, {"codigo-t", "voz-t"})

    def test_real_embeddings_take_the_identity_from_the_original(self):
        """norte.embeddings itself, with stand-ins only for ONNX and the tokenizer."""
        mels = []

        def session(path, threads):
            def run(_, inputs):
                if path.stem == "speaker_encoder":
                    mels.append(inputs["mel"])
                    return [np.full((1, 2048), 0.5, np.float32)]
                if path.stem == "residual_embed":
                    return [np.repeat(inputs["codec_ids"][:, :1], 2048, axis=1).astype(np.float32)]
                return [np.zeros((1, 6, 2048), np.float32)]

            return SimpleNamespace(run=run)

        tokenizer = SimpleNamespace(encode=lambda text, **_: SimpleNamespace(ids=[ord(c) for c in text]))

        def rows(path, digest, ids, threads):
            return np.repeat(np.array(ids, np.float32)[:, None], 2048, axis=1)

        models = self.root / "modelos"
        cache = Cache(self.root / "real")
        out = {}
        with (
            patch("norte.session", session),
            patch("norte.Tokenizer.from_file", return_value=tokenizer),
            patch("norte.project_rows", rows),
        ):
            for name in (None, "intriga"):
                context = emociones.Context(self.profile, name)
                out[name], _ = norte.embeddings(
                    cache, models / "base-1.7B/cpu_int8", models, context, ["Hola."], 1, ["firma", name]
                )
            original, _ = norte.embeddings(
                cache, models / "base-1.7B/cpu_int8", models, self.profile, ["Hola."], 1, ["firma", None]
            )
        np.testing.assert_array_equal(out[None]["Hola."], original["Hola."])
        self.assertEqual(len(mels), 2)
        np.testing.assert_array_equal(mels[0], mels[1])
        # Residual codes of the example, after the pad token: 1 for the original and 2 for «intriga».
        tail = [out[name]["Hola."][0, -1, 0] - 151671 for name in (None, "intriga")]
        self.assertEqual(tail, [1, 2])
        texts = ["".join(chr(int(x)) for x in out[n]["Hola."][0, :, 0] if x < 1000) for n in (None, "intriga")]
        self.assertIn("Referencia de siempre.", texts[0])
        self.assertIn("Ejemplo de intriga", texts[1])

    def test_the_real_actor_reads_each_prompt_of_a_mixed_batch(self):
        """norte.Actor.generate looks a prompt up by its text and accepts examples of different lengths."""
        actor = norte.Actor.__new__(norte.Actor)
        actor.layers = 1
        prefill = []

        def step(inputs, last, cache):
            if inputs.shape[1] > 1:
                prefill.append((inputs.shape[1], float(inputs[0, 0, 0]), int(last[0])))
            logits = np.zeros((len(last), 3072), np.float32)
            logits[:, 5], logits[:, 2150] = 400, 900
            return [logits, np.zeros((len(last), 2048), np.float32)]

        def predict(_, inputs):
            first = inputs["first_code"]
            return np.repeat(first, 16, axis=1), np.zeros((len(first), 1, 2048), np.float32)

        actor.step, actor.predictor = step, SimpleNamespace(run=predict)
        rows = [take("n", "Frase neutra."), take("i", "Con intriga.", emocion="intriga")]
        prompts = {
            "Frase neutra.": np.full((1, 12, 2048), 1, np.float32),
            "Con intriga.": np.full((1, 20, 2048), 2, np.float32),
        }
        codes = actor.generate(rows, prompts, np.zeros((1, 2048), np.float32), lambda _: None)
        self.assertEqual(prefill, [(12, 1.0, 11), (20, 2.0, 19)])
        self.assertEqual([c.shape for c in codes], [(5, 16), (5, 16)])


class ErrorTests(Studio):
    def check(self, name="intriga"):
        job = SimpleNamespace(tools=dict(profile=self.profile), takes=[take("s01-01", "Hola.", emocion=name)])
        emociones.check_examples(job)

    def test_vocabulary(self):
        self.assertEqual(
            list(emociones.EMOTIONS), ["intriga", "sorpresa", "calidez", "alegria", "complicidad"]
        )
        for name in ("enfado", "", 3, ["intriga"], "Intriga", "../intriga"):
            with self.assertRaisesRegex(ValueError, "Emoción desconocida · s01-01 .*sorpresa"):
                self.check(name)

    def test_missing_files_name_the_emotion_the_take_and_the_path(self):
        self.check()
        with self.assertRaisesRegex(ValueError, "Falta la referencia .*calidez · s01-01 .*referencia.wav"):
            self.check("calidez")
        for ext in ("wav", "npy", "txt"):
            file = self.profile / "emociones/intriga" / ("referencia." + ext)
            data = file.read_bytes()
            for spoil in (lambda: file.write_bytes(b""), file.unlink):
                spoil()
                with self.assertRaisesRegex(ValueError, "Falta la referencia .*referencia." + ext):
                    self.check()
            file.write_bytes(data)
        self.check()

    def test_wrong_formats(self):
        folder = self.profile / "emociones/intriga"
        good = np.load(folder / "referencia.npy")
        for bad in (good[:, :8], good.astype(np.int32), good[:10], good - 5, good + 2048, good[0]):
            np.save(folder / "referencia.npy", bad)
            with self.assertRaisesRegex(ValueError, "Códigos de la emoción incorrectos · intriga · s01-01"):
                self.check()
        for raw in (b"no es un npy", b"PK\x03\x04roto"):
            (folder / "referencia.npy").write_bytes(raw)
            with self.assertRaisesRegex(ValueError, "No se pueden leer los códigos"):
                self.check()
        for options in (dict(rate=44100), dict(channels=2)):
            self.example(folder, 2, "Texto", **options)
            with self.assertRaisesRegex(ValueError, "mono a 24 kHz"):
                self.check()
        self.example(folder, 2, "Texto")
        (folder / "referencia.wav").write_bytes(b"nada")
        with self.assertRaisesRegex(ValueError, "No se puede leer el WAV"):
            self.check()
        self.example(folder, 2, " \n")
        with self.assertRaisesRegex(ValueError, "está vacía"):
            self.check()
        (folder / "referencia.txt").write_bytes("Emoción".encode("latin-1"))
        with self.assertRaisesRegex(ValueError, "UTF-8"):
            self.check()

    def test_the_phase_stops_before_any_model(self):
        job = SimpleNamespace(
            tools=dict(models=self.root / "modelos", profile=self.profile),
            cfg={},
            phase="voz",
            takes=[take("s01-01", "Hola.", emocion="alegria")],
        )
        with patch("prerequisites.find_spec", return_value=True):
            with self.assertRaisesRegex(ValueError, "alegria · s01-01"):
                check_inputs(job, ["voz"])
            job.takes[0]["emocion"] = "intriga"
            check_inputs(job, ["voz"])


if __name__ == "__main__":
    unittest.main()
