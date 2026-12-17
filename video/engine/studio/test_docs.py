"""The version 2 example of estudio-local.md §3 builds a valid score (B4): the docs must not show a design
that montar refuses."""

import json
import re
import tempfile
import unittest
from types import SimpleNamespace

from anchors import checked
from cache import HERE, Cache, load
from graphics import Artwork
from layout import scene_score
from mix import montage_scenes
from plates import model_entries

DOC = HERE.parent / "docs" / "estudio-local.md"
# One take that holds the example's cues and words, read at 12 frames a word.
WORDS = (
    "{inicio} La primera planta falla y la sede se queda sin respaldo mientras el equipo busca la causa "
    "{comparar} Ahora comparamos la sede con el borde de la red y lo que protege cada lado "
    "{recorrido} En este recorrido el paquete sale de internet pasa por el router y llega al CPD sin perderse "
    "{pausa} Una pausa breve para leer la regla antes de seguir"
)
STEP = 12


def example():
    """The fenced JSON block of the doc that declares version 2."""
    blocks = re.findall(r"```json\n(.*?)\n```", DOC.read_text(encoding="utf-8"), re.S)
    found = [json.loads(b) for b in blocks if '"version": 2' in b]
    assert len(found) == 1, "the doc must hold exactly one version 2 example"
    return found[0]


def take():
    display, cues, index = [], [], 0
    for token in WORDS.split():
        if token.startswith("{"):
            cues.append({"id": token[1:-1], "displayIndex": index})
            continue
        display.append(token)
        index += 1
    return {"id": "t", "display": " ".join(display), "cues": cues}, index


class DocExampleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp.name)))

    def test_the_version_2_example_of_the_docs_passes_montar(self):
        design = example()
        self.assertEqual(design["version"], 2)
        (sid, art), = design["scenes"].items()
        art = json.loads(json.dumps(art))
        for data in model_entries(art):  # plates.assemble names each model by its id
            data["modelId"] = data.get("model", "network")
        sc_take, words = take()
        frames = [12 + i * STEP for i in range(words)]
        cues = {c["id"]: frames[c["displayIndex"]] for c in sc_take["cues"]}
        n = frames[-1] + 60
        tl = {
            "scenes": [{"id": sid, "from": 0, "end": n, "durationInFrames": n}],
            "segments": [{"id": "t", "from": 12, "wordFrames": frames}],
            "think": [],
            "questions": [],
            "cues": cues,
        }
        actions = load(HERE / "library.json")["actions"]
        assets = {
            name: {"name": name, "clips": actions[name], "anchors": checked(name, {})} for name in ("sede", "perimetro")
        }
        self.art.pose_box = lambda uid, frame: [200, 200, 900, 800]
        self.addCleanup(delattr, self.art, "pose_box")
        sc = {"id": sid, "title": "La sede", "takes": [sc_take], "art": art}
        score = scene_score(self.art, sc, tl, assets, "opo", [sid], version=2)
        self.assertEqual([b["layout"] for b in score["beats"]], ["protagonista", "doble", "lateral", "lateral"])
        roles = {r.get("role") for r in score["items"]}
        self.assertTrue({"pin", "ring", "traveller"} <= roles)
        self.assertEqual(montage_scenes([score], tl), tl["scenes"])  # C6: a real score meets its scene by id

    def test_a_beat_without_big_fails_in_spanish(self):
        art = {"modelId": "network", "beats": [{"at": "inicio"}]}
        sc_take, words = take()
        frames = [12 + i * STEP for i in range(words)]
        tl = {
            "scenes": [{"id": "s", "from": 0, "end": 600, "durationInFrames": 600}],
            "segments": [{"id": "t", "from": 12, "wordFrames": frames}],
            "think": [],
            "questions": [],
            "cues": {"inicio": 12},
        }
        sc = {"id": "s", "title": "La sede", "takes": [sc_take], "art": art}
        assets = {"network": {"clips": {"connect": [1, 38]}}}
        for version in (1, 2):
            with self.assertRaisesRegex(ValueError, "Falta el titular big del paso · inicio · s"):
                scene_score(self.art, sc, tl, assets, "opo", ["s"], version=version)


if __name__ == "__main__":
    unittest.main()
