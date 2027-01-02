"""The invalidation boundary follows the objects used in each shot."""

import importlib
import unittest
from math import hypot
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from plates import model_sources, MODELS

# Miniatures built from the porcelain pieces in maquetas/piezas.py.
PORCELANA = (
    "sede", "perimetro", "balanceo", "triaje", "niveles", "obra",
    "distintivo", "examen", "inspeccion", "plazo", "chequeo", "robo", "bandejas", "avisos",
    "pasaportes", "ventanilla", "telefonia", "cocina", "portatil", "gotera", "rali", "pared",
    "vecina", "gestoria", "remisiones", "libreta", "mudanza", "buzones", "ediciones", "postal",
    "tablon", "archivador", "carpeta", "bosque", "carnes", "bloques", "comarcal", "gemelos", "talonarios", "cinco",
    "sala", "toma", "telefonillo", "consulta", "aduana", "carriles", "estaciones", "impresora", "armario", "prestamo", "tablero", "relojes",
    "quiosco", "mostrador", "cajonera", "canaleta", "cafeteria", "puertas", "impostor", "mando", "silueta", "portero", "tele", "hilo", "bitacora",
    "traslado", "alfombra", "antiguo", "puente", "conmutador", "megafonia", "telegrafo", "plaza", "boletin", "peticion", "calle", "esclusa", "salon", "vitrina",
    "formulario",
    "escalera", "copias", "muralla", "percha",
    "expediente", "medidor", "despacho", "termometro", "panel",
    "equipo", "llaves", "respaldo", "sastre", "correo",
    "salto",
    "interruptor",
    "carta",
    "noche",
    "zona",
    "pase",
    "archivo", "postura", "agente", "registro",
    "trio",
    "fuga",
    "intermedio",
    "atajo",
    "cuatro",
    "bastion",
    "tubo",
    "centralita", "oficinas", "credencial", "doblellave", "hotel", "peaje", "rodeo", "guias", "pasillo", "pasos", "estreno",
    "menu",
    "reparto",
    "medianera", "guardamuebles", "contadores", "encajes", "camion", "porteadores", "mecanicas",
    "mesa", "salida", "recadero", "tunel", "ventanillas", "recepcion", "garitas", "criba", "chuleta", "pregon",
)


def without_blender(name):
    """Import a miniature with Blender stubbed out: its layout and anchors are plain Python."""
    fake = {m: MagicMock() for m in ("bpy", "bmesh", "mathutils")}
    with patch.dict("sys.modules", fake):
        return importlib.import_module("maquetas." + name)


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


class PorcelainTests(unittest.TestCase):
    def test_pieces_only_touch_the_miniatures_that_use_them(self):
        for n in MODELS:
            files = set(model_sources(n))
            uses = n in PORCELANA
            self.assertEqual("maquetas/piezas.py" in files, uses, n)
            self.assertEqual("maquetas/anclaje.py" in files, uses, n)

    def test_anchor_geometry_rotates_and_scales(self):
        from maquetas.anclaje import punto

        self.assertEqual(punto((1, 0, 0), 90, 2, (1, 0, 0.5)), (1.0, 2.0, 1.0))
        self.assertEqual(punto((0, 0, 0.35), 0, 1, (0, -0.4, 0.17)), (0, -0.4, 0.52))

    def test_actions_and_anchors(self):
        for name in PORCELANA:
            module = without_blender(name)
            self.assertEqual(module.ACCIONES, MODELS[name], name)
            anchors = module.anclas({})
            self.assertIn("foco", anchors)
            # At least one anchor shares an action's name, so the studio can mark where it happens.
            self.assertTrue(set(anchors) & set(module.ACCIONES), name)
            for label, point in anchors.items():
                self.assertEqual(len(point), 3, label)
                x, y, z = point
                self.assertLessEqual(hypot(x, y), 3.0, label)
                self.assertTrue(0.35 < z < 3.5, label)
            doubled = module.anclas({"scale": 2})
            for label, point in anchors.items():
                for a, b in zip(point, doubled[label]):
                    self.assertAlmostEqual(2 * a, b, places=3)

    def test_balanceo_follows_the_number_of_servers(self):
        module = without_blender("balanceo")
        from maquetas import puntos
        fixed = {"cliente", "vip", "lb1", "lb2", "foco", "fault", "backup", "fill", "vuelta", "directo"}
        for units, letters in ((2, "AB"), (3, "ABC"), (4, "ABCD"), (9, "ABCD"), (1, "AB")):
            anchors = module.anclas({"units": units})
            self.assertEqual(set(anchors), fixed | set(letters), units)
            # The row is centred, one step apart, and every server stands right of the balancer pair.
            xs = [anchors[k][0] for k in letters]
            self.assertAlmostEqual(sum(xs) / len(xs), puntos.SERVIDOR_CENTRO, places=3)
            self.assertGreater(min(xs), anchors["lb1"][0])
            # The backup ring goes to C, or to A when there is no reserve; the fault one to B.
            reserve = "C" if "C" in letters else "A"
            self.assertEqual(anchors["backup"][0], anchors[reserve][0])
            self.assertEqual(anchors["fault"][0], anchors["B"][0])
            # The fill anchor is the top of A's bar, beside A; the direct arc passes in front of the pair.
            self.assertGreater(anchors["fill"][0], anchors["A"][0])
            self.assertLess(anchors["directo"][1], anchors["vip"][1])
        self.assertEqual(module.anclas({}), module.anclas({"units": 3}))
        self.assertEqual(module.LATE_ANCHORS, {"fill": module.ACCIONES["fill"][0]})
        # Six consecutive actions, 20 to 40 poses each.
        spans = list(module.ACCIONES.values())
        self.assertEqual(spans[0][0], 1)
        for (a, b), (c, _) in zip(spans, spans[1:]):
            self.assertEqual(c, b + 1)
        for a, b in spans:
            self.assertTrue(20 <= b - a + 1 <= 40, (a, b))
