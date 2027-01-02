import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, call, patch

from PIL import Image

import plates
from cache import Cache, atomic
from crop import POSE
from resources import EEVEE_BATCH, Job, blender_command, psutil, timing_key


class EngineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.calls = []
        self.job = SimpleNamespace(
            library=root / "lib", cache=Cache(root / "cache"), record=lambda **_: None, blender_revision="b",
            phase="montar", reserve=Mock(), checkpoint=lambda: None, progress=lambda *_: None, blender=self.blender,
            cfg=dict(manifest=dict(renderer="eevee")), home=root / "home",
        )  # fmt: skip
        # A calibrated model: Cycles would crop pose 4 over pose 1.
        self.assets = {"casa": dict(name="casa", key="k", source="x", clips={"abre": [1, 9]},
                                    regions={"abre": [0.2, 0.2, 0.6, 0.6]}, uncalibrated=False)}  # fmt: skip
        plates.WINDOWS["casa"] = dict(key="k", windows=[[2, 9, 1, [0.2, 0.2, 0.6, 0.6]]])
        self.addCleanup(plates.WINDOWS.pop, "casa")
        self.old, plates.fingerprints = plates.fingerprints, lambda *_: {}
        self.addCleanup(setattr, plates, "fingerprints", self.old)

    def blender(self, script, payload, label):
        for batch in payload["jobs"]:
            for item in batch["frames"]:
                self.calls.append((script, item["frame"], bool(item["box"])))
                box, store = item["box"], Cache(Path(payload["cache"]))
                size = [round(n * (box[k + 2] - box[k])) for k, n in enumerate(POSE)] if box else POSE
                target = store.artifact(item["kind"], ".png", item["key"])
                Image.new("RGBA", tuple(size), (9, 9, 9, 255)).save(target.temp)
                target.commit(frame=item["frame"], renderSeconds=0.1, region=box)

    def test_each_engine_keeps_its_own_whole_poses(self):
        plates.frames_for(self.job, self.assets, {"casa": [4]})
        self.assertEqual(self.calls, [("eevee.py", 1, False), ("eevee.py", 4, False)])
        plates.frames_for(self.job, self.assets, {"casa": [4]})
        self.assertEqual(len(self.calls), 2)  # cached
        self.job.cfg = {}
        plates.frames_for(self.job, self.assets, {"casa": [4]})
        self.assertEqual(self.calls[2:], [("cycles.py", 1, False), ("cycles.py", 4, True)])

    def test_crop_calibration_always_measures_cycles(self):
        self.assertEqual(plates.renderer(self.job), "eevee")
        self.job.phase = "comparar"
        self.assertEqual(plates.renderer(self.job), "cycles")
        self.job.cfg = dict(manifest=dict(renderer="otro"))
        with self.assertRaisesRegex(ValueError, "Motor de imagen desconocido"):
            plates.renderer(self.job)

    def test_one_process_renders_a_long_batch_and_hears_a_pause(self):
        self.assertIn("opengl", blender_command("blender", "eevee.py", 4))
        self.assertNotIn("opengl", blender_command("blender", "cycles.py", 4))
        total = EEVEE_BATCH + 50
        worker = Mock(initial=dict(logical=16, physical=12), cfg=dict(threads=7), tools=dict(blender="b"),
                      threads=1, pause=Path("pausa"))  # fmt: skip
        Job.pose_batches(worker, "eevee.py", dict(jobs=[dict(frames=list(range(total)))]), "poses")
        calls = worker.worker.call_args_list
        self.assertEqual([len(c.args[1]["jobs"][0]["frames"]) for c in calls], [EEVEE_BATCH, 50])
        self.assertTrue(all(c.args[1]["stop"] == "pausa" for c in calls))

    def test_a_driver_crash_on_exit_does_not_lose_a_finished_batch(self):
        """Intel's OpenGL driver can fail while Blender closes, after the last pose is on disk."""
        home = Path(self.job.home)
        home.mkdir()
        job = Mock(logs=home, run_id="r", status=dict(stage="maquetas"), signal=home / "avance.json",
                   pause=home / "pausa", threads=4)  # fmt: skip
        crash, other = "blender.exe (3221225477) · igxelpicd64.dll", "blender.exe (1) · Traceback"
        for text, run_id, done, lost in (
            (crash, "r", 3, False), (crash, "r", 2, True), (crash, "otra", 3, True), (other, "r", 3, True),
        ):  # fmt: skip
            def fake(*_, **__):
                atomic(job.signal, dict(run=run_id, stage="maquetas", done=done, total=3, task="plaza"))
                raise RuntimeError(text)

            with self.subTest(text=text, run=run_id, done=done), patch("resources.run", fake):
                if lost:
                    with self.assertRaises(RuntimeError):
                        Job.worker(job, ["blender"], dict(jobs=[]), "poses")
                else:
                    Job.worker(job, ["blender"], dict(jobs=[]), "poses")

    @unittest.skipUnless(os.name == "nt", "Prioridades de Windows")
    def test_a_full_processor_does_not_starve_eevee(self):
        below, idle = psutil.BELOW_NORMAL_PRIORITY_CLASS, psutil.IDLE_PRIORITY_CLASS
        for script, lowered in (("eevee.py", False), ("cycles.py", True)):
            with self.subTest(script=script):
                child = Mock()
                child.create_time.return_value = 5
                child.nice.return_value = below
                job = Mock(busy=10, calm=0, deferred=set(), status={}, proc=Mock(pid=1), on_gpu=False)
                job.pose_batches.side_effect = lambda *_: Job.give_way(job, {2: child})
                Job.dispatch_poses(job, script, {}, "poses")
                self.assertEqual(call(idle) in child.nice.call_args_list, lowered)
                self.assertFalse(job.on_gpu)

    def test_time_estimates_do_not_mix_engines(self):
        usual = timing_key(dict(phase="montar"))
        self.assertEqual(timing_key(dict(phase="montar", manifest=dict(slug="x"))), usual)
        self.assertNotEqual(timing_key(dict(phase="montar", manifest=dict(renderer="eevee"))), usual)


if __name__ == "__main__":
    unittest.main()
