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

    def test_visible_on_dark_and_white(self):
        def lum(c):
            r, g, b = (v / 255 for v in c[:3])
            return 0.2126 * r + 0.7152 * g + 0.0722 * b

        with tempfile.TemporaryDirectory() as root:
            for fn in (packet, envelope):
                im = render(fn, 96, root)
                px = [p for p in im.getdata() if p[3] == 255]
                self.assertTrue(px)
                # dark outline reads on the white mock-up, light body on the dark studio
                self.assertGreater(sum(lum(p) < 0.2 for p in px) / len(px), 0.08, fn.__name__)
                self.assertGreater(sum(lum(p) > 0.6 for p in px) / len(px), 0.25, fn.__name__)
                # outline pixels contrast with white, body pixels with the dark studio
                self.assertTrue(any(lum(p) < 0.25 for p in px))
                self.assertTrue(any(lum(p) > 0.6 for p in px))


if __name__ == "__main__":
    unittest.main()
