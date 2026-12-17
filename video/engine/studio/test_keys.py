"""Transform keys with easing: pure math, Board validation and the compact edit."""

import unittest

from compact import changes, compressed
from keys import ease, keyed_frames, sample
from layout import Board

KEYS = [[10, 100, 200, 1, 0], [20, 300, 200, 1.2, 1]]


def row(**extra):
    return dict(kind="image", a=0, b=40, name="r", x=100, y=200, ch=9, path="p.png", keys=KEYS, **extra)


class KeysTests(unittest.TestCase):
    def test_ease_endpoints_and_midpoint(self):
        self.assertEqual(ease(0), 0)
        self.assertEqual(ease(1), 1)
        self.assertAlmostEqual(ease(0.5), 0.5, places=9)
        self.assertLess(ease(0.25), 0.25)

    def test_sample_holds_outside_and_interpolates_inside(self):
        r = row()
        for frame, expected in [(5, (100, 200, 1, 0)), (25, (300, 200, 1.2, 1)), (15, (200, 200, 1.1, 0.5))]:
            for got, want in zip(sample(r, frame), expected, strict=True):
                self.assertAlmostEqual(got, want, places=6)
        self.assertEqual(sample(dict(x=7, y=8), 3), (7, 8, 1, 1))
        self.assertEqual(sample(dict(x=7, y=8, scale=0.5), 3), (7, 8, 0.5, 1))
        self.assertEqual(list(keyed_frames(r)), list(range(10, 21)))

    def test_put_rejects_keys_with_grow_and_unordered_keys(self):
        b = Board(None, "k", 120)
        with self.assertRaises(ValueError):
            b.put("image", 0, 40, 1, 2, 9, "g", path="p.png", grow=5, keys=KEYS)
        with self.assertRaises(ValueError):
            b.put("image", 0, 40, 1, 2, 9, "u", path="p.png", keys=[[20, 1, 2, 1, 1], [10, 1, 2, 1, 1]])
        with self.assertRaises(ValueError):
            b.put("image", 0, 40, 1, 2, 9, "o", path="p.png", keys=[[10, 1, 2, 1, 1], [50, 1, 2, 1, 1]])
        b.put("image", 0, 40, 1, 2, 9, "ok", path="p.png", keys=KEYS)
        self.assertEqual(b.items[0]["keys"], KEYS)
        b.put("image", 0, 40, 1, 2, 10, "plain", path="p.png")
        self.assertNotIn("keys", b.items[1])

    def test_changes_includes_every_keyed_frame(self):
        score = dict(duration=60, items=[row()])
        self.assertTrue(set(range(10, 21)) <= set(changes(score)))

    def test_compressed_keeps_key_span_contiguous(self):
        score = dict(duration=60, items=[row()])
        frames = changes(score)
        out = compressed(score, frames, {})["scores"][0]["items"][0]
        first = frames.index(10)
        self.assertEqual([k[0] for k in out["keys"]], [first, first + 10])
        with self.assertRaisesRegex(ValueError, "Interpolación incompleta"):
            compressed(score, [f for f in frames if f != 15], {})

    def test_validate_rejects_midway_overflow(self):
        from layout import validate

        def scene(mid):
            label = dict(
                kind="text", a=0, b=40, name="t", text="t", size=40, color="#FFFFFF", paper="#000000",
                box=[100, 480, 300, 520], x=100, y=500, ch=30, role="label",
                keys=[[10, 100, 500, 1, 1], [20, 100, mid, 1, 1], [30, 100, 500, 1, 1]],
            )  # fmt: skip
            return dict(id="k", duration=40, items=[label], questions=[], markers={}, beats=[])

        validate(scene(520))
        with self.assertRaisesRegex(ValueError, "Recorte o invasión de subtítulos"):
            validate(scene(900))


if __name__ == "__main__":
    unittest.main()
