"""The invalidation boundary follows the objects used in each shot."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from plates import model_sources, MODELS


class GeometryTests(unittest.TestCase):
    def test_invalidate_only_actual_consumers(self):
        names = {k: set(model_sources(k)) for k in MODELS}
        for n, files in names.items():
            self.assertTrue(
                {"models.py", "cycles.py", "props.py", "maquetas/__init__.py", f"maquetas/{n}.py"} <= files
            )
        self.assertNotIn("maquetas/network.py", names["lift"])
        self.assertIn("maquetas/operator.py", names["lift"])
        self.assertNotIn("maquetas/operator.py", names["portal"])
        self.assertIn("maquetas/server.py", names["portal"])
        self.assertIn("maquetas/server.py", names["switches"])
        self.assertIn("maquetas/signal.py", names["network"])
        self.assertIn("maquetas/signal.py", names["portal"])
        self.assertIn("maquetas/server.py", names["campus"])
        self.assertNotIn("maquetas/signal.py", names["campus"])
        # The leaf-spine set borrows the visibility switch from the campus set.
        self.assertIn("maquetas/campus.py", names["leafspine"])
        self.assertNotIn("maquetas/leafspine.py", names["campus"])
        with self.assertRaises(ValueError):
            model_sources("../archivo")

    def test_transitive_imports_are_covered(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "maquetas"
            folder.mkdir()
            for f, body in [
                ("__init__", ""),
                ("network", "from maquetas.enlace import ruta"),
                ("enlace", "import maquetas.tramo"),
                ("tramo", "from maquetas.enlace import ruta"),
            ]:
                (folder / (f + ".py")).write_text(body, encoding="utf8")
            self.assertIn("maquetas/tramo.py", model_sources("network", root))
            (folder / "network.py").write_text("from .enlace import ruta", encoding="utf8")
            with self.assertRaisesRegex(ValueError, "absoluta"):
                model_sources("network", root)
