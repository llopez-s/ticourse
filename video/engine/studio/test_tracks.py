"""Read existing public scripts only. Synthetic timings exercise layout independently of the models."""

import json
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from cache import HERE, Cache
from alignment import timeline
from font_store import fonts
from frames import schedule
from graphics import Artwork
from layout import scene_score

ACTIONS = json.loads((HERE / "library.json").read_text("utf-8"))["actions"]


def read_request(slug):
    # The rewritten script has no version 1 design; this is the request of the one that had it.
    frozen = HERE / "fixtures" / (slug + "-v1.json")
    if frozen.exists():
        return json.loads(frozen.read_text("utf-8"))
    return json.loads(
        subprocess.check_output(
            [
                "node",
                str(HERE.parent / "scripts/blender.mjs"),
                "--video",
                slug,
                "validar",
                "--episodio",
            ],
            cwd=HERE.parents[2],
        )
    )


class TrackTests(unittest.TestCase):
    def test_existing_scripts_with_test_timings_and_real_font_metrics(self):
        with tempfile.TemporaryDirectory() as name:
            art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(name, reuse=fonts())))
            for slug in ["nueves-arcedo", "examen-indice", "capas-halden"]:
                request = read_request(slug)
                scenes = request["scenes"]
                track = request["manifest"]["track"]
                timing = {}
                messages = [row for scene in scenes for row in scene["takes"] if row.get("intercept")]
                if slug in {"examen-indice", "capas-halden"}:
                    self.assertTrue(messages)
                    self.assertEqual(request["adversaryVoice"]["voice"], "sapi/Microsoft Pablo")
                for scene in scenes:
                    for take in scene["takes"]:
                        # Simulate ample time to inspect every planned composition, not to predict duration.
                        frames = [13 * i for i in range(len(take["display"].split()) + 1)]
                        timing[take["id"]] = {
                            "words": frames,
                            "frames": frames[-1],
                            "tempo": 1,
                            "captions": [],
                        }
                    scene.setdefault("art", {})
                    for item in [scene["art"], *scene["art"].get("beats", [])]:
                        if item is scene["art"] or "model" in item:
                            item["modelId"] = item.get("model", "network")
                tl = timeline(scenes, timing)
                assets = {uid: {"clips": clips} for uid, clips in ACTIONS.items()}
                order = [s["id"] for s in scenes]
                scores = []
                for scene in scenes:
                    with self.subTest(track=track, scene=scene["id"]):
                        score = scene_score(art, scene, tl, assets, track, order)
                        self.assertTrue(score["items"])
                        self.assertEqual(
                            len(score.get("exam", [])), sum(1 for t in scene["takes"] if t.get("exam"))
                        )
                        scores.append(score)
                if len(scores) == len(scenes):
                    schedule({"scenes": scores}, tl)
