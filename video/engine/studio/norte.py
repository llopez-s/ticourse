"""Norte · Qwen3-TTS Base 1.7B, referencia sintética, Spanish, 12 Hz.
Adapted from the local NTP studio. No personal recordings or voice design here.
"""

from pathlib import Path
import numpy as np
import onnxruntime as rt
from scipy import signal
from tokenizers import Tokenizer
from cache import require, load


def session(model, cores):
    opts = rt.SessionOptions()
    opts.intra_op_num_threads = cores
    opts.inter_op_num_threads = 1
    opts.graph_optimization_level = rt.GraphOptimizationLevel.ORT_ENABLE_ALL
    opts.enable_mem_pattern = False
    opts.add_session_config_entry("session.set_denormal_as_zero", "1")
    for pool in ("intra_op", "inter_op"):
        opts.add_session_config_entry(f"session.{pool}.allow_spinning", "0")
    return rt.InferenceSession(
        str(model) if isinstance(model, Path) else model,
        sess_options=opts,
        providers=["CPUExecutionProvider"],
    )


def mel(a):
    # Escala Slaney, 128 bandas. Hann periódica y padding reflejado, como en Qwen3-TTS 12 Hz.
    require(a.ndim == 1 and len(a) > 4800, "Audio de referencia inválido")
    f = np.linspace(0, 12000, 513)
    scale = np.log(6.4) / 27
    m = np.linspace(0, 15 + np.log(12) / scale, 130)
    edges = np.where(m < 15, m * 200 / 3, 1000 * np.exp(scale * (m - 15)))
    ramps = edges[:, None] - f[None, :]
    diff = np.diff(edges)
    bank = np.maximum(0, np.minimum(-ramps[:-2] / diff[:-1, None], ramps[2:] / diff[1:, None]))
    bank *= 2 / (edges[2:] - edges[:-2])[:, None]
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(a, 384, mode="reflect"), 1024)[::256]
    fft = np.fft.rfft(frames * signal.windows.hann(1024, sym=False))
    power = np.sqrt(abs(fft) ** 2 + 1e-9)
    return np.log(np.maximum(1e-5, power @ bank.T)).astype(np.float32)[None, :, :]


def sample(scores, rng, temp, k=50):
    ids = np.argpartition(scores, -k)[-k:]
    z = scores[ids].astype(np.float64)
    weights = np.exp((z - z.max()) / temp)
    return int(ids[weights.cumsum().searchsorted(rng.random() * weights.sum())])


# Exact NeuralCodecs revision. Never interpret another graph using these offsets.
TABLE_SHA = "bad56c15f80e1d1a874e0b4a2405777008797944359d3ff56c6faed631522396"


def project_rows(path, digest, ids, threads):
    """Replace Gather over 151936 x 2048 float32 with a read-only selection of the same rows.
    Keep the exported MatMul, bias and SiLU operations in ORT. Fall back for other revisions.
    """
    if digest != TABLE_SHA:
        enc = session(path, threads)
        return enc.run(None, {"text_ids": np.array([ids], np.int64)})[0][0]
    from onnx import helper, TensorProto, numpy_helper

    def rows(offset, shape):
        return np.memmap(path, mode="r", dtype="<f4", offset=offset, shape=shape)

    weights = [
        numpy_helper.from_array(rows(pos, dim), name)
        for name, pos, dim in [
            ("w1", 1244684716, (2048, 2048)),
            ("b1", 1244668268, (2048,)),
            ("w2", 1261461957, (2048, 2048)),
            ("b2", 1244676499, (2048,)),
        ]
    ]
    ops = [
        helper.make_node(op, inputs.split(), [out])
        for op, inputs, out in [
            ("MatMul", "x w1", "a"),
            ("Add", "a b1", "b"),
            ("Sigmoid", "b", "c"),
            ("Mul", "b c", "d"),
            ("MatMul", "d w2", "e"),
            ("Add", "e b2", "y"),
        ]
    ]

    def spec(name):
        return helper.make_tensor_value_info(name, TensorProto.FLOAT, [1, "length", 2048])

    graph = helper.make_graph(ops, "proyeccion", [spec("x")], [spec("y")], weights)
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 18)], ir_version=9)
    enc = session(model.SerializeToString(), threads)
    vocab = rows(8517, (151936, 2048))
    return np.concatenate(
        [enc.run(None, {"x": vocab[ids[i : i + 80]][None, :, :]})[0][0] for i in range(0, len(ids), 80)]
    )


def embeddings(cache, base, models, profile, texts, threads, signature):
    """Cache only the acoustic prompt and token projections, never the source recording."""
    import soundfile as sf

    codes = np.load(profile / "referencia.npy", allow_pickle=False)
    require(
        codes.ndim == 2 and codes.shape[1] == 16 and codes.dtype == np.int64, "Códigos de Norte incorrectos"
    )
    prompt = cache.artifact("norte", ".npz", signature)
    if not prompt.valid:
        samples, sr = sf.read(profile / "referencia.wav")
        require(sr == 24000 and samples.ndim == 1, "La referencia debe ser mono a 24 kHz")

        def infer(name, inputs):
            return session(base / (name + ".onnx"), threads).run(None, inputs)[0]

        who = infer("speaker_encoder", {"mel": mel(samples)}).reshape(1, -1)
        voice = infer("residual_embed", {"codec_ids": codes})
        # Spanish, non-thinking, language delimiters, pad, BOS.
        pre = infer("codec_embed", {"codec_ids": np.array([[2154, 2156, 2054, 2157, 2148, 2149]], np.int64)})[
            0
        ]
        np.savez(prompt.temp, who=who, voice=voice, pre=pre)
        prompt.commit()
    with np.load(prompt.file, allow_pickle=False) as data:
        who, voice, pre = data["who"], data["voice"], data["pre"]
    tokenizer = Tokenizer.from_file(str(models / "qwen/tokenizer.json"))

    def tokenize(text):
        return tokenizer.encode(text, add_special_tokens=False).ids

    role = tokenize("<|im_start|>assistant\n")
    ref = (profile / "referencia.txt").read_text("utf-8-sig").strip()
    ref_ids = tokenize("<|im_start|>assistant\n" + ref + "<|im_end|>\n")[3:-2]
    lines = {
        t: tokenize("<|im_start|>assistant\n" + t + "<|im_end|>\n<|im_start|>assistant\n")[3:-5]
        for t in texts
    }
    ids = set(role + ref_ids + [151671, 151672, 151673])
    for seq in lines.values():
        ids.update(seq)
    table = base / "text_embed.onnx"
    # Stable, bounded shards. A miss never overwrites a different vocabulary.
    d = cache.digest(table)
    vectors = {}
    groups = {}
    for i in sorted(ids):
        groups.setdefault(i // 256, []).append(i)
    missing = []
    for group, keys in groups.items():
        bucket = cache.artifact(
            "tokens-" + str(group), ".npy", [d, keys, rt.__version__, TABLE_SHA, "projection-v2"]
        )
        if bucket.valid:
            vectors.update(zip(keys, np.load(bucket.file, allow_pickle=False), strict=True))
        else:
            missing.append((bucket, keys))
    if missing:
        words = [i for _, ks in missing for i in ks]
        projected = project_rows(table, d, words, threads)
        require(
            projected.shape == (len(words), 2048) and np.isfinite(projected).all(),
            "Proyección de texto corrupta",
        )
        vectors.update(zip(words, projected, strict=True))
        for bucket, ks in missing:
            np.save(bucket.temp, np.stack([vectors[i] for i in ks]), allow_pickle=False)
            bucket.commit()
    pad = vectors[151671][None, :]

    def mat(indices):
        return np.stack([vectors[i] for i in indices])

    prefix = [mat(role), pad + pre[:4], pad + who]

    def prepared(seq):
        middle = mat([151672] + ref_ids + seq + [151673]) + pre[4]
        return np.concatenate([*prefix, middle, pad + pre[5], pad + voice], axis=0).astype(np.float32)[
            None, :, :
        ]

    return {text: prepared(seq) for text, seq in lines.items()}, pad


class Actor:
    """One talker and one predictor for all pending batches. Share K/V buffers in place."""

    def __init__(self, base, threads):
        cfg = load(base / "config.json")
        require(
            cfg["tts_model_type"] == "base"
            and cfg["talker_config"]["codec_language_id"]["spanish"] == 2054
            and cfg["talker_config"]["hidden_size"] == 2048,
            "Revisión de Qwen incompatible",
        )
        self.layers = cfg["talker_config"]["num_hidden_layers"]
        self.talker = session(base / "talker.onnx", threads)
        self.predictor = session(base / "code_predictor.onnx", threads)

    def step(self, inp, last, cache):
        binding = self.talker.io_binding()
        binding.bind_cpu_input("inputs_embeds", inp)
        binding.bind_cpu_input("seqlens_k", last)
        size = np.array(cache[0].shape[2], np.int32)
        binding.bind_cpu_input("total_sequence_length", size)
        for out in ["logits", "hidden_states"]:
            binding.bind_output(out, "cpu")
        for ix, buf in enumerate(cache):
            side = "key" if ix % 2 == 0 else "value"
            params = ("cpu", 0, np.float32, buf.shape, buf.ctypes.data)
            binding.bind_input(f"past_key_values.{ix // 2}.{side}", *params)
            binding.bind_output(f"present.{ix // 2}.{side}", *params)
        self.talker.run_with_iobinding(binding)
        return [v.numpy()[:, -1, :].copy() for v in binding.get_outputs()[:2]]

    def generate(self, rows, prompts, pad, progress):
        batch = len(rows)
        rng = [np.random.default_rng(r["seed"]) for r in rows]
        inputs = [prompts[r["spoken"]] for r in rows]
        limit = [min(470, round(len(r["spoken"]) * 1.44 + 40)) for r in rows]
        last = np.array([p.shape[1] - 1 for p in inputs], np.int32)
        capacity = int(last.max()) + max(limit) + 4
        cache = [np.zeros((batch, 8, capacity, 128), np.float32) for _ in range(self.layers * 2)]
        logits = np.zeros((batch, 3072), np.float32)
        hidden = np.zeros((batch, 2048), np.float32)
        for j, item in enumerate(inputs):
            a, h = self.step(item, last[j : j + 1], [k[j : j + 1] for k in cache])
            logits[j], hidden[j] = a[0], h[0]
        codes = [[] for _ in rows]
        seen = np.zeros((batch, 3072), bool)
        ended = [False] * batch
        constants = {
            "text_embed": np.tile(pad, (batch, 1)),
            "do_sample": np.ones(batch, bool),
            "temperature": np.full(batch, 0.84, np.float32),
            "top_k": np.full(batch, 50, np.int64),
            "top_p": np.ones(batch, np.float32),
        }
        for ix in range(max(limit) + 1):
            first = np.zeros((batch, 1), np.int64)
            for j, p in enumerate(logits):
                if ended[j]:
                    continue
                eos = p[2150]
                p[2048:] = -np.inf
                if ix > 4:
                    p[2150] = eos
                tokens = p[seen[j]]
                p[seen[j]] = np.where(tokens > 0, tokens / 1.05, tokens * 1.05)
                token = sample(p, rng[j], 0.77)
                if token == 2150:
                    ended[j] = True
                    continue
                require(
                    ix < limit[j],
                    rows[j]["id"] + " agotó el límite sin final natural. Divide o repite la toma.",
                )
                seen[j, token] = True
                first[j, 0] = token
            if all(ended):
                break
            rnd = np.stack([g.random(15, dtype=np.float32) for g in rng])
            cc, inp = self.predictor.run(
                None, {**constants, "talker_hidden": hidden, "first_code": first, "uniforms": rnd}
            )
            require(cc.shape == (batch, 16) and np.array_equal(cc[:, 0], first[:, 0]), "Predicción inválida")
            for j, row in enumerate(cc):
                if not ended[j]:
                    codes[j].append(row.copy())
            if ix % 5 == 0:
                progress(ix + 1)
            last += 1
            logits, hidden = self.step(inp, last, cache)
        require(all(ended) and min(map(len, codes)) > 2, "Falta el fin de voz")
        return [np.stack(c).astype(np.int64) for c in codes]


def decode(decoder, ref, codes):
    before = ref[-24:]
    joined = np.concatenate((before, codes))
    pcm = decoder.run(None, {"audio_codes": joined.T.copy()[None, :, :]})[0].reshape(-1)
    require(len(pcm) == len(joined) * 1920, "Decodificación de voz incompleta")
    audio = pcm[len(before) * 1920 :].astype(np.float64)
    require(np.isfinite(audio).all() and np.abs(audio).max() > 0.01, "Toma muda o corrupta")
    edge = np.flatnonzero(abs(audio) > max(0.0009, abs(audio).max() * 0.003))
    audio = audio[max(0, edge[0] - 1800) : edge[-1] + 3800].copy()
    audio[:170] *= np.linspace(0, 1, 170)
    audio[-280:] *= np.linspace(1, 0, 280)
    return audio * (0.83 / abs(audio).max())
