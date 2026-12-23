from pathlib import Path
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from cache import atomic, load
from pressure import monitor, partial, YieldMemory
from resources import Job, Paused, LoadSamples


class UsageTests(unittest.TestCase):
    def test_keep_foreign_work_separate_and_leave_missing_intervals_blank(self):
        usage = LoadSamples()
        self.assertIsNone(usage.snapshot()["meanCpu"])
        self.assertEqual(usage.snapshot()["samples"], 0)
        usage.add(24.2, 75.0)
        first = usage.snapshot()
        usage.add(40.0, 4.0)
        usage.add(18.5, 76.4)
        self.assertEqual(first["samples"], 1)
        self.assertEqual(
            usage.snapshot(),
            dict(samples=3, meanCpu=27.57, meanExternalCpu=51.8, external75Pct=66.67),
        )


class MemoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        self.job = Mock(
            pause=home / "pausa",
            brake=home / "senal",
            signal=home / "avance",
            status={"stage": "pases"},
            run_id="a",
            pressure=8,
        )
        self.job.checkpoint.side_effect = lambda: Job.checkpoint(self.job)
        self.error = RuntimeError("InterruptedError: Pausa solicitada")
        self.info = dict(run="a", stage="pases", done=2, total=4)
        atomic(self.job.signal, self.info)

    def test_only_memory_can_resume_in_place(self):
        job = self.job
        monitor(job, 300, 6000)
        self.assertTrue(job.brake.exists())
        self.assertFalse(job.pause.exists())
        with self.assertRaises(YieldMemory) as paused:
            partial(job, job.brake, self.error, 4)
        self.assertEqual(paused.exception.args, (2,))
        self.assertIsNone(partial(job, job.brake, RuntimeError("otro fallo"), 4))
        for wrong in [dict(total=2), dict(run="anterior"), dict(done=9)]:
            atomic(job.signal, {**self.info, **wrong})
            with self.assertRaisesRegex(ValueError, "incoherente"):
                partial(job, job.brake, self.error, 4)
        atomic(job.pause, {"requested": True})
        with self.assertRaises(Paused):
            partial(job, job.brake, self.error, 4)
        self.assertTrue(load(job.pause)["requested"])

    def test_escalate_repeated_pressure_and_disk_shortage(self):
        job = self.job
        job.status.update(waitingForMiB=2048, childPids=[])
        monitor(job, 210, 6000)
        self.assertFalse(job.brake.exists())
        job.status.update(memoryYields=2, childPids=[9])
        monitor(job, 210, 6000)
        self.assertTrue(job.pause.exists())
        self.assertEqual(load(job.pause)["cause"], "Presión de memoria")
        monitor(job, 210, 6000)
        self.assertTrue(job.brake.exists())

    def test_disk_shortage_pauses_without_retry(self):
        job = self.job
        monitor(job, 6000, 980)
        self.assertTrue(job.pause.exists())
        self.assertTrue(job.brake.exists())
        self.assertEqual(load(job.pause)["cause"], "Espacio en disco")
        self.assertIsNone(partial(job, job.brake, self.error, 4))

    def test_dispatch_continues_at_the_first_missing_pose(self):
        job = self.job
        job.tools = {"blender": "blender"}
        job.initial = dict(logical=12, physical=8)
        job.threads = 6
        job.cfg = {"threads": 6}
        job.worker.side_effect = [YieldMemory(2), None]
        Job.dispatch_poses(job, "cycles.py", dict(jobs=[dict(frames=[1, 2, 3, 4])]), "poses")
        one, two = job.worker.call_args_list
        self.assertEqual(one.args[1]["jobs"][0]["frames"], [1, 2, 3, 4])
        self.assertEqual(two.args[1]["jobs"][0]["frames"], [3, 4])
        self.assertEqual(two.kwargs["window"][:2], (2, 4))
        job.reserve.assert_called_once()
        job.progress.assert_called_once_with(4, 4, "poses")
        self.assertEqual(job.status["memoryYields"], 1)


class PausedRunTests(unittest.TestCase):
    def test_every_pause_leaves_its_mark_for_the_launcher(self):
        import run

        for phase, marked in (("voz", True), ("doctor", False)):
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as folder:
                job = SimpleNamespace(phase=phase, pause=Path(folder) / "pausa", finish=Mock())
                stop = Mock(side_effect=run.Paused("Recursos ocupados."))
                job.checkpoint = stop
                with patch.object(run, "Job", return_value=job), patch.object(run, "doctor", stop):
                    with patch.object(run.json, "load", return_value={}):
                        self.assertEqual(run.main(), 75)
                self.assertEqual(job.pause.exists(), marked)
                job.finish.assert_called_once_with("paused", "Recursos ocupados.")


class BrakeTests(unittest.TestCase):
    def test_a_brake_left_by_an_earlier_batch_does_not_stop_the_next(self):
        import resources

        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            job = SimpleNamespace(
                logs=home, run_id="r", status={"stage": "montar"}, pause=home / "pausa", signal=home / "avance",
                threads=2, record=Mock(), progress=Mock(), checkpoint=Mock(),
            )  # fmt: skip
            atomic(home / "poses.ceder", {"cause": "Presión de memoria"})
            seen = []
            with patch.object(resources, "run", lambda *a, **k: seen.append((home / "poses.ceder").exists())):
                Job.worker(job, ["blender"], {"jobs": []}, "poses", window=(0, 1, 0.0, {}))
            self.assertEqual(seen, [False])
