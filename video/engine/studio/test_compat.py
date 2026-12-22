"""Version 1 of the score must never change by accident: it is pinned by a golden fixture."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import resources  # noqa: F401  (puts the engine's private site-packages on sys.path, like the other modules)
from cache import HERE, Cache
from font_store import fonts
from graphics import Artwork
from layout import composition, scene_score

FIXTURE = Path(__file__).parent / "fixtures" / "montaje-v1.json"
COMPOSITION = Path(__file__).parent / "fixtures" / "montaje-v1-composicion.json"
ASSETS = {"network": {"clips": {"connect": [1, 38]}}}


def clock(n, cues=None, questions=None):
    return {
        "scenes": [{"id": "s", "from": 0, "end": n, "durationInFrames": n}],
        "segments": [{"id": "t", "from": 12}],
        "think": [],
        "questions": questions or [],
        "cues": cues or {},
    }


def scenes():
    """Synthetic scenes (same fakes as test_visual): automatic, question and the explain styles."""
    base = {"id": "s", "title": "El tiempo", "takes": [{"id": "t"}]}
    cues = {"c1": 60, "c2": 300, "c3": 500, "c4": 700}
    beats = lambda *rows: {"modelId": "network", "beats": list(rows)}
    quiz = {
        "tag": "Ejemplo",
        "objective": "Reloj",
        "q": "¿Cuántas horas hay en un día?",
        "options": ["Veinte", "Veinticuatro", "Dieciocho", "Doce"],
        "count": 100,
        "revealAt": "ok",
        "trapAt": "nota",
        "answer": 1,
        "trap": 3,
        "why": "Dos veces doce.",
        "trapWhy": "Doce es medio día.",
    }
    return [
        ("automatic", {**base, "art": {"modelId": "network"}}, clock(600)),
        (
            "question",
            {**base, "art": {"modelId": "network"}},
            clock(650, {"ok": 250, "nota": 368}, [{**quiz, "from": 40}]),
        ),
        (
            "formula",
            {
                **base,
                "art": beats(
                    {
                        "at": "c1",
                        "style": "formula",
                        "big": "Disponibilidad",
                        "detail": "Tiempo activo entre tiempo total",
                        "top": "8 700 h",
                        "bottom": "8 760 h",
                        "result": "99,3 %",
                    }
                ),
            },
            clock(900, cues),
        ),
        (
            "steps",
            {
                **base,
                "art": beats(
                    {"at": "c2", "style": "steps", "big": "Pedir", "detail": "El cliente envía una consulta"},
                    {"at": "c3", "style": "steps", "big": "Resolver", "detail": "El servidor responde"},
                ),
            },
            clock(900, cues),
        ),
        (
            "levers",
            {**base, "art": beats({"at": "c3", "style": "levers", "big": "Subir nodos", "detail": "Repartir carga"})},
            clock(900, cues),
        ),
        (
            "comparison",
            {
                **base,
                "art": beats(
                    {
                        "at": "c4",
                        "style": "times",
                        "big": "Antes y después",
                        "detail": "Dos tiempos",
                        "comparison": ["120 ms", "40 ms"],
                    }
                ),
            },
            clock(900, cues),
        ),
    ]


def build_reference_scores():
    with tempfile.TemporaryDirectory() as tmp:
        art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp, reuse=fonts())))
        return {
            name: scene_score(art, sc, tl, ASSETS, "opo", ["s"])
            for name, sc, tl in scenes()
        }


def render(scores):
    return json.dumps(scores, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def stub_job(home, cache, version=None):
    """Minimal job for composition(): two scenes, one automatic and one with a formula beat."""
    formula = {
        "at": "c1",
        "style": "formula",
        "big": "Disponibilidad",
        "detail": "Tiempo activo entre tiempo total",
        "top": "8 700 h",
        "bottom": "8 760 h",
        "result": "99,3 %",
    }
    rows = [
        {"id": "a", "title": "El tiempo", "takes": [{"id": "ta"}], "art": {"modelId": "network"}},
        {
            "id": "b",
            "title": "La cifra",
            "takes": [{"id": "tb"}],
            "art": {"modelId": "network", "beats": [formula]},
        },
    ]
    cfg = {
        "manifest": {"track": "opo", "lesson": "op0m0"},
        "scenes": [{"id": "a"}, {"id": "b"}],
        "title": "Episodio de prueba",
    }
    if version is not None:
        cfg["designVersion"] = version
    job = SimpleNamespace(
        cfg=cfg, scenes=rows, slug="prueba", home=Path(home), engine=HERE.parent, cache=cache
    )
    tl = {
        "scenes": [
            {"id": "a", "from": 0, "end": 600, "durationInFrames": 600},
            {"id": "b", "from": 600, "end": 1500, "durationInFrames": 900},
        ],
        "segments": [{"id": "ta", "from": 12}, {"id": "tb", "from": 612}],
        "think": [],
        "questions": [],
        "cues": {"c1": 660},
    }
    return job, tl


def fake_previews(folder, box=(100, 60, 460, 450), calls=None):
    """Stand-in for plates.frames_for(preview=True): one 560 x 512 pose with an opaque block."""
    from PIL import Image

    image = Path(folder) / "previa.png"
    pose = Image.new("RGBA", (560, 512), (0, 0, 0, 0))
    pose.paste((200, 200, 200, 255), box)
    pose.save(image)

    def frames_for(job, assets, requests, preview=False, **_):
        if calls is not None:
            calls.append((requests, preview))
        return {uid: {f: image for f in frames} for uid, frames in requests.items()}

    return frames_for


def written_composition(version=None, calls=None):
    with tempfile.TemporaryDirectory() as tmp:
        job, tl = stub_job(Path(tmp) / "job", Cache(tmp, reuse=fonts()), version)
        with patch("plates.frames_for", fake_previews(tmp, calls=calls)):
            composition(job, tl, ASSETS)
        return (job.home / "montaje.json").read_text(encoding="utf-8")


class CompatTests(unittest.TestCase):
    def test_v1_score_is_byte_identical(self):
        self.assertEqual(render(build_reference_scores()), FIXTURE.read_text(encoding="utf-8"))

    def test_v1_composition_is_byte_identical(self):
        golden = COMPOSITION.read_text(encoding="utf-8")
        self.assertEqual(written_composition(), golden)
        self.assertEqual(written_composition(1), golden)

    def test_version_2_marks_every_scene_score(self):
        v1 = json.loads(written_composition())
        v2 = json.loads(written_composition(2))
        self.assertTrue(all("version" not in s for s in v1["scenes"]))
        self.assertEqual([s.get("version") for s in v2["scenes"]], [2, 2])
        self.assertNotIn("version", v2["cover"])
        # Version 2 adds default motion (keys, one continuous model strip); timing and texts stay.
        for a, b in zip(v1["scenes"], v2["scenes"]):
            for field in ("id", "duration", "markers", "questions"):
                self.assertEqual(b[field], a[field])
            # Version 2 beats also record their composition (lateral unless authored).
            self.assertEqual({beat.pop("layout") for beat in b["beats"]}, {"lateral"})
            self.assertEqual(b["beats"], a["beats"])
            texts = lambda s: sorted({(r["text"], r["x"], r["y"]) for r in s["items"] if r["kind"] == "text"})
            self.assertEqual(texts(b), texts(a))


if __name__ == "__main__":
    import sys

    if "--update" not in sys.argv:
        sys.exit("Esto reescribe los montajes de referencia v1. Repite con --update si el cambio es intencionado.")
    FIXTURE.parent.mkdir(exist_ok=True)
    FIXTURE.write_text(render(build_reference_scores()), encoding="utf-8", newline="\n")
    COMPOSITION.write_text(written_composition(), encoding="utf-8", newline="\n")
