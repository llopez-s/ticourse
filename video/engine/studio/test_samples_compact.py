"""The compact reel shows, on every frame of the scene, what the original montage shows."""

import tempfile
import unittest
from bisect import bisect_right
from pathlib import Path
from types import SimpleNamespace

import edit
from compact import changes, compressed
from crop import crop_at, folder
from keys import sample
from test_transitions import Montage

CIFRA = {"layout": "datos", "data": {"kind": "cifra", "from": 0, "to": 8760, "unit": "horas", "word": "viene"}}
SHOTS = [{"anchor": "puerta", "zoom": 1.8, "word": "entra"}, {"whole": True, "word": "casa"}]


def shown(score, frame):
    """Everything the VSE draws on a frame, layer by layer."""
    rows = []
    for row in score["items"]:
        a, b = row["a"], row["b"]
        if a <= frame < b:
            step = frame - a
            ramps = [min(step, min(row[p], b - a - 1)) for p in ("fade", "grow") if row.get(p)]
            model = row["kind"] == "model"
            pose = (folder(row), row["frames"][min(step, len(row["frames"]) - 1)]) if model else None
            values = [round(v, 6) for v in sample(row, frame)]
            rows.append((row["ch"], row["name"], pose, values, crop_at(row, frame), ramps))
    return sorted(rows, key=lambda r: r[:2])


class ReelEquivalenceTests(Montage):
    def test_every_frame_survives_the_compact_edit(self):
        scores = {
            "cifra": self.score({"shots": SHOTS}, CIFRA),
            "emphasis": self.score({"emphasis": [{"text": "Paso", "as": "marca", "word": "casa"}]}, {}),
        }
        for kind in ("empuje", "cortina", "relevo"):
            scores[kind] = self.score({"shots": SHOTS}, {"model": "torre", "transition": kind})
        found = set()
        for name, score in scores.items():
            with self.subTest(name=name):
                frames = changes(score)
                (reel,) = compressed(score, frames, {})["scores"]
                for f in range(score["duration"]):
                    self.assertEqual(shown(reel, bisect_right(frames, f) - 1), shown(score, f), f)
                for r in score["items"]:
                    found.update(k for k in ("window", "detail") if r.get(k))
                    found.update({"tally"} if r.get("role") == "tally" else ())
                    found.update({"one"} if r["b"] - r["a"] == 1 else ())
        self.assertEqual(found, {"window", "detail", "tally", "one"})


class StaleSketchTests(unittest.TestCase):
    def test_sketches_of_an_earlier_timing_do_not_stay(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        (home / "bocetos").mkdir()
        for name in ("f00000.png", "f00077.png", "nota.png"):
            (home / "bocetos" / name).write_bytes(b"old")
        calls = []

        def blender(script, payload, label):
            for f in payload["frames"]:
                (Path(payload["samples"]) / f"f{f:05d}.png").write_bytes(b"new")
            calls.append(payload["frames"])

        job = SimpleNamespace(home=home, reserve=lambda *_: None, blender=blender, cache=SimpleNamespace(base=home),
                              tools={"ffprobe": "p"}, cfg={"title": "t"})  # fmt: skip
        scene = dict(duration=100, beats=[], questions=[])
        previous = edit.materialize
        edit.materialize = lambda *_: (home, [scene])
        self.addCleanup(setattr, edit, "materialize", previous)
        edit.sample(job, None, None, None)
        self.assertEqual(calls, [[0, 50, 99]])
        self.assertEqual(sorted(p.name for p in (home / "bocetos").iterdir()),
                         ["f00000.png", "f00050.png", "f00099.png", "nota.png"])  # fmt: skip


if __name__ == "__main__":
    unittest.main()
