"""Version 1 of the score must never change by accident: it is pinned by a golden fixture."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import resources  # noqa: F401  (puts the engine's private site-packages on sys.path, like the other modules)
from cache import HERE, Cache
from graphics import Artwork
from layout import scene_score

FIXTURE = Path(__file__).parent / "fixtures" / "montaje-v1.json"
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
        art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(tmp)))
        return {
            name: scene_score(art, sc, tl, ASSETS, "opo", ["s"])
            for name, sc, tl in scenes()
        }


def render(scores):
    return json.dumps(scores, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


class CompatTests(unittest.TestCase):
    def test_v1_score_is_byte_identical(self):
        self.assertEqual(render(build_reference_scores()), FIXTURE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    if not FIXTURE.exists():
        FIXTURE.parent.mkdir(exist_ok=True)
    FIXTURE.write_text(render(build_reference_scores()), encoding="utf-8", newline="\n")
