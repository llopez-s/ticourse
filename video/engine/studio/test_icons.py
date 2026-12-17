import tempfile
import unittest
from pathlib import Path

from PIL import Image

import graphics
from graphics import Artwork, envelope, packet


class FakeStore:
    def artifact(self, uid, ext, deps):
        store = self

        class Hit:
            def build(self, fn):
                path = Path(store.root) / (uid + ext)
                fn(path)
                return path

        return Hit()


def art(root):
    a = object.__new__(Artwork)
    a.store, a.media, a.rev = FakeStore(), {}, ["r", "p"]
    a.store.root = root
    return a


def render(fn, size, root):
    path = Path(root) / (fn.__name__ + str(size) + ".png")
    fn(path, size)
    return Image.open(path).convert("RGBA")


class IconTests(unittest.TestCase):
    def test_size_and_transparency(self):
        with tempfile.TemporaryDirectory() as root:
            for fn in (packet, envelope):
                for size in (64, 96, 120):
                    im = render(fn, size, root)
                    self.assertEqual(im.size, (size, size))
                    alpha = im.getchannel("A")
                    self.assertEqual(alpha.getpixel((0, 0)), 0)
                    self.assertEqual(alpha.getpixel((size - 1, size - 1)), 0)
                    self.assertGreater(alpha.getbbox()[2] - alpha.getbbox()[0], size * 0.6)

    def test_stable_name_by_parameters(self):
        with tempfile.TemporaryDirectory() as root:
            a, b = art(root), art(root)
            self.assertEqual(a.texture(packet, 96), b.texture(packet, 96))
            self.assertNotEqual(a.texture(packet, 96), a.texture(packet, 80))
            self.assertNotEqual(a.texture(packet, 96), a.texture(envelope, 96))

    def test_icons_differ(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertNotEqual(render(packet, 96, root).tobytes(), render(envelope, 96, root).tobytes())

    def test_outline_reads_on_dark_and_white(self):
        def lum(c):
            return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255

        def over(im, bg):
            base = Image.new("RGBA", im.size, bg)
            base.alpha_composite(im)
            return base

        with tempfile.TemporaryDirectory() as root:
            for fn in (packet, envelope):
                im = render(fn, 96, root)
                x0, y0, x1, y1 = im.getchannel("A").point(lambda v: 255 if v > 128 else 0).getbbox()
                cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
                for name, bg, span in (("dark", "#0b172a", (0, 2)), ("white", "#ffffff", (0, 5))):
                    flat = over(im, bg)
                    ref = lum(flat.getpixel((0, 0)))
                    sides = {
                        "top": [(cx, y0 + i) for i in range(*span)],
                        "bottom": [(cx, y1 - 1 - i) for i in range(*span)],
                        "left": [(x0 + i, cy) for i in range(*span)],
                        "right": [(x1 - 1 - i, cy) for i in range(*span)],
                    }
                    for side, pts in sides.items():
                        diff = max(abs(lum(flat.getpixel(p)) - ref) for p in pts)
                        self.assertGreater(diff, 0.4, f"{fn.__name__} {side} on {name}")


if __name__ == "__main__":
    unittest.main()
