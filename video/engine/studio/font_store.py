"""Test helper: the engine's five static fonts, built once and kept for the next test process.

Cutting them out of the variable fonts takes most of the time of any test that draws. A test gives its own empty
cache this folder to import from, `Cache(tmp, reuse=fonts())`. The engine then decides what is valid, with its own
key (font source, weight, fontTools, graphics.py, Pillow) and the SHA-256 of each file: anything else is built again.
Only fonts live here, never textures. No engine module imports this file.
"""

import os
import tempfile
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace

from cache import HERE, Cache, key
from graphics import Artwork

ROOT = HERE.parent / ".cache/pruebas-fuentes"


def fonts():
    """The folder for this code and these sources. Nobody writes in it once it has its final name."""
    probe = Cache(ROOT)
    sources = sorted((HERE.parent / "src/fonts").glob("*.woff2"))
    made = [probe.version("graphics.py", "cache.py"), [[p.name, probe.digest(p)] for p in sources]]
    home = ROOT / key([made, version("fonttools"), version("Pillow")])[:32]
    if not home.is_dir():
        ROOT.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT, prefix="nuevo-", ignore_cleanup_errors=True) as tmp:
            built = Path(tmp) / "fuentes"
            Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(built)))
            try:
                os.rename(built, home)
            except OSError:
                pass  # Another process got there first. With no folder at all, each test builds its own fonts.
    return home
