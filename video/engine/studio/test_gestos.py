"""Gestos de maquetas.gestos y la balanza que los usa: llegadas exactas, asiento y geometría, sin Blender."""

import importlib
import math
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from anchors import checked, literal, project, read_camera
from maquetas import gestos
from maquetas.gestos import cadena, golpe, picos, valores_cae, valores_gesto, valores_lanza, valores_sacude
from plates import MODELS, model_sources


def pieza(**campos):
    base = dict(location=(0, 0, 0), rotation_euler=(0, 0, 0), scale=(1, 1, 1))
    return SimpleNamespace(**(base | campos))


def graba(funcion, ob, *args, **kw):
    """Las claves que escribe un gesto, con un `props` de mentira: {campo: [(pose, valor)]}."""
    claves = {}

    def key(o, f, campo, v):
        setattr(o, campo, v)
        claves.setdefault(campo, []).append((f, v))

    with patch.dict("sys.modules", {"props": SimpleNamespace(key=key)}):
        funcion(ob, *args, **kw)
    return claves


class PureTests(unittest.TestCase):
    def test_gesto_arrives_exactly_with_retreat_and_overshoot(self):
        for desde, hasta in ((0.1, 0.7), ((0.1, 0.2, 3), (1 / 3, -2, 3)), (5, 5)):
            filas = valores_gesto(10, 34, desde, hasta)
            self.assertEqual([f for f, _ in filas], list(range(10, 35)))
            self.assertEqual((filas[0][1], filas[-1][1]), (desde, hasta))
        filas = dict(valores_gesto(1, 21, 0, 10))
        atras, pasado = picos(1, 21)
        self.assertAlmostEqual(filas[atras], -0.8)
        self.assertAlmostEqual(filas[pasado], 10.6)
        self.assertEqual((min(filas.values()), max(filas.values())), (filas[atras], filas[pasado]))

    def test_gesto_settles_without_a_jump(self):
        filas = [v for _, v in valores_gesto(1, 31, 0, 1)]
        pasos = [abs(b - a) for a, b in zip(filas, filas[1:])]
        self.assertLess(pasos[0], max(pasos) / 5)
        self.assertLess(pasos[-1], max(pasos) / 5)

    def test_gesto_without_phases_never_leaves_the_path(self):
        filas = [v for _, v in valores_gesto(3, 12, 2, 6, previo=0, pasa=0)]
        self.assertEqual(filas, sorted(filas))
        self.assertEqual((filas[0], filas[-1]), (2, 6))

    def test_cae_accelerates_hits_and_recovers(self):
        sitios, formas = valores_cae(5, 17, (1, 2, 9), (0, 2, 1 / 3))
        toca = golpe(5, 17)
        self.assertEqual((sitios[0], sitios[-1]), ((5, (1, 2, 9)), (17, (0, 2, 1 / 3))))
        self.assertTrue(all(p == (0, 2, 1 / 3) for f, p in sitios if f >= toca))
        bajadas = [a[1][2] - b[1][2] for a, b in zip(sitios, sitios[1:]) if b[0] <= toca]
        self.assertEqual(bajadas, sorted(bajadas))
        self.assertTrue(all(k == (1, 1, 1) for f, k in formas if f < toca))
        self.assertLess(dict(formas)[toca][2], 0.9)
        self.assertEqual(formas[-1][1], (1, 1, 1))

    def test_lanza_draws_an_arc(self):
        filas = valores_lanza(1, 11, (0, 0, 1), (4, 1, 2), 3)
        self.assertEqual((filas[0][1], filas[-1][1]), ((0, 0, 1), (4, 1, 2)))
        self.assertAlmostEqual(dict(filas)[6][2], 1.5 + 3)

    def test_sacude_dies_out(self):
        for n in range(4, 30):
            filas = [v for _, v in valores_sacude(1, 1 + n, 7)]
            self.assertEqual((filas[0], filas[-1]), (0, 0))
            self.assertAlmostEqual(max(map(abs, filas)), 7)
            tercio = max(1, len(filas) // 3)
            self.assertGreater(max(map(abs, filas[: 2 * tercio])), max(map(abs, filas[-tercio:])))
        self.assertEqual(valores_sacude(1, 9, (1, 2, 3))[-1], (9, (0, 0, 0)))

    def test_cadena(self):
        self.assertEqual(cadena(3, 19, 9), [19, 28, 37])
        for mal in ((0, 1, 1), (2, 1, 0), (2, 1.5, 1)):
            with self.assertRaisesRegex(ValueError, "Cadena inválida"):
                cadena(*mal)

    def test_a_short_range_fails_in_spanish(self):
        casos = (
            lambda: valores_gesto(4, 6, 0, 1),
            lambda: valores_cae(4, 8, 1, 0),
            lambda: valores_lanza(4, 5, (0, 0, 0), (1, 0, 0), 1),
            lambda: valores_sacude(4, 7, 1),
            lambda: valores_gesto(9, 4, 0, 1),
        )
        for caso in casos:
            with self.assertRaisesRegex(ValueError, "Gesto demasiado corto · .* poses"):
                caso()
        self.assertEqual(valores_gesto(4, 7, 0, 1)[-1], (7, 1))
        with self.assertRaisesRegex(ValueError, "números enteros"):
            valores_gesto(1.0, 20, 0, 1)
        with self.assertRaisesRegex(ValueError, "distinta forma"):
            valores_gesto(1, 20, 0, (1, 2, 3))
        with self.assertRaisesRegex(ValueError, "negativos"):
            valores_gesto(1, 20, 0, 1, previo=-1)


class KeyTests(unittest.TestCase):
    def test_one_key_per_pose_and_nothing_after(self):
        punto, otro = (1, 0, 3), (0, 1, 0.5)
        casos = (
            (gestos.gesto, ("location", 5, 20, punto, otro), {"location": otro}),
            (gestos.gesto, ("scale", 5, 20, 0.5, 2), {"scale": (2, 2, 2)}),
            (gestos.cae, (5, 20, punto, otro), {"location": otro, "scale": (1, 1, 1)}),
            (gestos.lanza, (5, 20, punto, otro, 2), {"location": otro}),
            (gestos.sacude, (5, 20, 4), {"rotation_euler": (0, 0, 0)}),
        )
        for funcion, args, final in casos:
            claves = graba(funcion, pieza(), *args)
            self.assertEqual(set(claves), set(final), funcion.__name__)
            for campo, filas in claves.items():
                self.assertEqual([f for f, _ in filas], list(range(5, 21)), funcion.__name__)
                self.assertEqual(filas[-1][1], final[campo])

    def test_they_respect_what_the_piece_already_had(self):
        ob = pieza(location=(2, 3, 9), scale=(2, 2, 1), rotation_euler=(0.1, 0.2, 0.3))
        claves = graba(gestos.cae, ob, 1, 10, 9, 1)
        self.assertEqual(claves["location"][-1][1], (2, 3, 1))
        self.assertEqual(claves["scale"][-1][1], (2, 2, 1))
        claves = graba(gestos.sacude, ob, 1, 12, 5)["rotation_euler"]
        self.assertEqual((claves[0][1], claves[-1][1]), ((0.1, 0.2, 0.3),) * 2)
        self.assertAlmostEqual(max(abs(v[1] - 0.2) for _, v in claves), math.radians(5))
        self.assertTrue(all(v[0] == 0.1 and v[2] == 0.3 for _, v in claves))

    def test_bad_fields_fail_in_spanish(self):
        with self.assertRaisesRegex(ValueError, "Campo sin gesto · color"):
            graba(gestos.gesto, pieza(), "color", 1, 20, 0, 1)
        with self.assertRaisesRegex(ValueError, "necesita tres valores"):
            graba(gestos.gesto, pieza(), "location", 1, 20, 0, 1)


class BalanzaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch.dict("sys.modules", {m: MagicMock() for m in ("bpy", "bmesh", "mathutils")}):
            cls.m = importlib.import_module("maquetas.balanza")

    def test_library_and_literals_agree(self):
        m = self.m
        self.assertEqual(m.ACCIONES, MODELS["balanza"])
        self.assertEqual(m.ANCHORS, m.puntos())
        self.assertLessEqual({"foco", "izquierda", "derecha", *m.ACCIONES}, set(m.ANCHORS))
        self.assertEqual(literal("balanza", "EXTREMOS"), m.EXTREMOS)
        for x, y in checked("balanza", {}).values():
            self.assertTrue(40 < x < 1080 and 40 < y < 984)
        self.assertAlmostEqual(m.anclas({"scale": 2})["luz"][2], 2 * m.ANCHORS["luz"][2], places=3)

    def test_clips_are_contiguous_and_within_the_budget(self):
        tramos = list(self.m.ACCIONES.values())
        self.assertEqual(tramos[0][0], 1)
        for (_, b), (c, _) in zip(tramos, tramos[1:]):
            self.assertEqual(c, b + 1)
        self.assertLessEqual(tramos[-1][1], 120)
        for pose in [*self.m.EXTREMOS, *self.m.LATE_ANCHORS.values()]:
            self.assertTrue(1 <= pose <= tramos[-1][1])

    def test_camera_is_its_own(self):
        for name in MODELS:
            if name != "balanza":
                self.assertNotEqual(read_camera(name), self.m.CAMERA, name)

    def test_only_the_miniatures_that_use_the_gestures_depend_on_them(self):
        self.assertIn("maquetas/gestos.py", model_sources("balanza"))
        carpeta = Path(gestos.__file__).parent
        for name in MODELS:
            usa = "maquetas.gestos" in (carpeta / (name + ".py")).read_text(encoding="utf-8")
            self.assertEqual("maquetas/gestos.py" in model_sources(name), usa, name)

    def test_the_balanced_pans_are_level_on_screen(self):
        m = self.m
        izquierda, derecha = (project(m.ANCHORS[k], m.CAMERA, {}) for k in ("izquierda", "derecha"))
        self.assertAlmostEqual(izquierda[1], derecha[1], delta=0.1)

    def test_flying_weights_clear_the_chains(self):
        """Entran entre las dos cadenas de delante sin tocarlas."""
        m = self.m
        vuelos = [
            (r, h, valores_cae(1, 9, aire, sitio)[0])
            for (r, h, _, _), (_, aire, sitio) in zip(m.PESAS, m.vuelos())
        ]
        sale, llega = m.salto()
        gancho = m.punta(1, m.VENCE)
        arco = valores_lanza(88, 97, sale, llega, m.ARCO)
        vuelos.append((m.PRISMA_R, m.PRISMA_H, [(f, tuple(a - b for a, b in zip(p, gancho))) for f, p in arco]))
        for r, h, filas in vuelos:
            for _, (x, y, z) in filas:
                for a in m.CADENAS:
                    for i in range(41):
                        t = i / 40
                        cz = m.BORDE + (m.CORONA - m.BORDE) * t
                        if z <= cz <= z + h:
                            k = (m.RADIO - 0.045) * (1 - t) + 0.075 * t
                            c = k * math.cos(math.radians(a)), k * math.sin(math.radians(a))
                            self.assertGreater(math.dist((x, y), c), r + 0.05)  # medio eslabón


if __name__ == "__main__":
    unittest.main()
