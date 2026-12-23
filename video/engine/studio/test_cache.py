"""Regression cases for restartability and phase boundaries, without production assets."""

import json
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from zipfile import ZipFile

from cache import Cache, atomic, key, load, publish, sha
from mux import optional_text
from pipeline import ROUTES, route
from portable import unpack
from resources import (
    timing_key,
    pose_work,
    phase_progress,
    Job,
    Paused,
    budget,
    estimates,
    adjust_children,
    pose_window,
    subjobs,
)
from voice import asr_threads, bundles, fingerprint, voice_key, voice_profile


class StoreTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.store = Cache(self.root)
        self.item = lambda: self.store.artifact("imagen", ".png", {"a": 1, "b": 2})

    def test_suspend_keeps_wall_time_but_cannot_replace_the_last_good_forecast(self):
        job = Job.__new__(Job)
        job.last_sample = 21
        job.last_gap = None
        job.start = job.stage_start = job.unit_start = 10
        job.status = dict(stage="voz", done=5, total=10, peakDiskMiB=0, peakMiB=0)
        job.home = job.logs = job.control = self.root
        job.cache, job.built = self.store, 0
        job.active_worker = job.window = None
        job.todo, job.expected = ["voz"], {"voz": 45}
        job.initial, job.times, job.metrics = {"freeMiB": 256}, {}, {}
        job.stop, job.monitor, job.waited = Mock(), Mock(), 0
        job.history = self.root / "tiempo.json"
        atomic(job.history, job.expected)
        with patch("resources.time.monotonic", return_value=22):
            job.publish()
        self.assertEqual(job.status["operationRemaining"], 12)
        with patch("resources.time.monotonic", return_value=26022):
            job.publish()
            self.assertEqual(job.status["seconds"], 26012)
            self.assertEqual(job.status["sampleGapSeconds"], 26000)
            self.assertIsNone(job.status["operationRemaining"])
            self.assertIsNone(job.status["stageRemaining"])
            self.assertIsNone(job.status["etaSeconds"])
            self.assertEqual(job.status["unitsPerSecond"], 0)
            job.expected["voz"] = 26012
            job.finish("complete")
        self.assertEqual(load(job.history), {"voz": 45})

    def test_hash_is_canonical_and_uses_all_inputs(self):
        a = self.item()
        b = self.store.artifact("imagen", ".png", {"b": 2, "a": 1})
        self.assertEqual(a.key, b.key)
        self.assertNotEqual(a.key, self.store.artifact("imagen", ".png", {"a": 2}).key)
        self.assertNotEqual(a.key, self.store.artifact("sonido", ".wav", {"a": 1, "b": 2}).key)
        with self.assertRaises(ValueError):
            key(float("nan"))
        for token in ("..", "a/b", "/fuera", "a:b"):
            with self.assertRaises(ValueError):
                self.store.artifact(token, ".png", {})

    def test_cross_episode_artwork_only_reuses_verified_results(self):
        src = self.item()
        src.build(lambda p: p.write_bytes(b"pose"))
        shared = Cache(self.root / "shared", reuse=self.root)

        def ask():
            return shared.artifact("imagen", ".png", {"b": 2, "a": 1})

        copy = ask()
        self.assertTrue(copy.valid)
        self.assertEqual((shared.hits, shared.misses), (1, 0))
        self.assertNotEqual(copy.file, src.file)
        self.assertFalse(shared.artifact("imagen", ".png", {"a": 3}).valid)
        src.file.write_bytes(b"ruin")
        self.assertTrue(ask().valid)
        copy.file.write_bytes(b"ruin")
        self.assertFalse(ask().valid)

    def test_failed_worker_leaves_no_committed_hit(self):
        a = self.item()
        a.temp.write_bytes(b"unfinished")
        with self.assertRaisesRegex(ValueError, "fallo"):
            a.commit(lambda _: (_ for _ in ()).throw(ValueError("fallo")))
        b = self.item()
        self.assertNotEqual(a.temp, b.temp)
        self.assertFalse(b.valid)
        b.temp.write_bytes(b"")
        with self.assertRaisesRegex(ValueError, "incompleto"):
            b.commit()
        self.assertFalse(self.item().valid)

    def test_same_size_corruption_partial_receipt_and_format_mismatch(self):
        a = self.item()
        a.build(lambda out: out.write_bytes(b"1234"))
        self.assertTrue(self.item().valid)
        a.file.write_bytes(b"4321")
        self.assertFalse(self.item().valid)
        a.file.write_bytes(b"1234")
        original = load(a.meta)
        for data in (
            "{",
            {},
            None,
            {**original, "format": 999},
            {**original, "key": "xx"},
            {k: v for k, v in original.items() if k != "detailsHash"},
            {**original, "frames": 3},
        ):
            atomic(a.meta, data)
            self.assertFalse(self.item().valid)
        self.item().build(lambda out: out.write_bytes(b"restored"))
        self.item().build(lambda _: self.fail("rerender"))
        self.assertEqual(self.store.hits, 2)

    def test_publish_repairs_damaged_delivery_without_rebuilding_source(self):
        src = self.item().build(lambda dest: dest.write_bytes(b"abc"))
        output = self.root / "entrega" / "imagen.png"
        publish(src, output)
        output.write_bytes(b"xyz")
        publish(src, output)
        self.assertEqual(output.read_bytes(), b"abc")
        self.assertTrue(self.item().valid)

    def test_install_reuses_source_hash_but_rechecks_both_files_after_restarting(self):
        src = self.item().build(lambda out: out.write_bytes(b"vox"))
        dest = self.root / "entrega" / "clip.wav"
        with patch("cache.sha", wraps=sha) as compute:
            self.store.install(src, dest)
            expected = self.store.digest(dest)
            self.assertEqual(compute.call_count, 1)
            self.assertEqual(expected, sha(src))
            dest.write_bytes(b"bad")
            self.store.install(src, dest)
            self.assertEqual(dest.read_bytes(), b"vox")
        other = Cache(self.root)
        with patch("cache.sha", wraps=sha) as compute:
            self.assertTrue(other.artifact("imagen", ".png", {"a": 1, "b": 2}).valid)
            other.install(src, dest)
            other.digest(dest)
            self.assertEqual([call.args[0] for call in compute.call_args_list], [src, dest])

    def test_model_index_is_repaired_and_strict_mode_rehashes(self):
        src = self.root / "weights"
        src.write_bytes(b"a" * (1024**2))
        expected = fingerprint(self.store, src)
        index = next((self.root / "_models").glob("*.json"))
        atomic(index, {**load(index), "sha": "0" * 64})
        self.assertEqual(fingerprint(Cache(self.root), src), expected)
        self.assertEqual(load(index)["sha"], expected)
        with patch.dict("os.environ", {"STUDIO_REHASH": "1"}), patch("cache.sha", wraps=sha) as hasher:
            fingerprint(Cache(self.root), src)
            hasher.assert_called_once_with(src)

    def test_zip_is_entirely_checked_against_the_current_edit(self):
        src = self.root / "file"
        src.write_bytes(b"original")
        files = {"media/voz.wav": sha(src)}
        package = self.root / "proyecto.zip"
        for variant in ["exact", "altered", "missing", "extra", "duplicated-receipt"]:
            with ZipFile(package, "w") as archive:
                if variant != "missing":
                    archive.writestr("media/voz.wav", b"otra" if variant == "altered" else src.read_bytes())
                if variant == "extra":
                    archive.writestr("../fuera", "fallo")
                archive.writestr("huellas.json", json.dumps(files if variant != "duplicated-receipt" else {}))
            if variant == "exact":
                unpack(package, self.root / variant, files)
                self.assertEqual((self.root / variant / "media/voz.wav").read_bytes(), b"original")
            else:
                with self.assertRaises(ValueError):
                    unpack(package, self.root / variant, files)
        self.assertFalse((self.root / "fuera").exists())

    def test_only_the_spanish_part_track_header_may_change(self):
        def box(kind, payload):
            return struct.pack(">I4s", len(payload) + 8, kind) + payload

        def track(n):
            return box(b"trak", box(b"tkhd", struct.pack(">IIIId", 3, 0, 0, n, 0)))

        original = box(b"moov", track(1) + track(3))
        data = {
            "streams": [
                {"id": "0x1", "codec_name": "h264"},
                {
                    "id": "0x3",
                    "codec_name": "mov_text",
                    "tags": {"language": "spa"},
                    "disposition": {"forced": 0, "default": 1},
                },
            ]
        }
        file = self.root / "salida.mp4"
        file.write_bytes(original)
        with self.assertRaises(ValueError):
            optional_text(file, data)
        self.assertEqual(file.read_bytes(), original)
        part = self.root / "salida.part.mp4"
        part.write_bytes(original)
        optional_text(part, data)
        self.assertEqual(
            [(a, b) for a, b in zip(original, part.read_bytes(), strict=True) if a != b], [(3, 2)]
        )
        data["streams"][1]["disposition"]["forced"] = 1
        with self.assertRaises(ValueError):
            optional_text(part, data)


class DependencyTests(unittest.TestCase):
    def test_only_completed_phases_move_the_global_percent(self):
        self.assertEqual(phase_progress(0, 0)["progress"], 0)
        self.assertEqual(phase_progress(1, 1), dict(progress=50, phasesDone=1, phaseCount=2))
        self.assertEqual(phase_progress(11, 1)["progress"], 91.7)
        self.assertEqual(phase_progress(12, 0)["progress"], 100)

    def test_counter_and_chain_estimates_keep_separate_clocks(self):
        plan = ["render", "exportar"]
        cold = estimates(plan, {}, 150, 25, 50, 120)
        self.assertAlmostEqual(cold["unitsPerSecond"], 2)
        self.assertEqual(cold["operationRemaining"], 35)
        self.assertIsNone(cold["etaSeconds"])
        history = dict(render=210, exportar=4)
        warm = estimates(plan, history, 150, 25, 50, 120)
        self.assertEqual(warm["stageRemaining"], 60)
        self.assertEqual(warm["etaSeconds"], 64)
        self.assertEqual(estimates(plan, history, 250, 25, 50, 120)["etaSeconds"], 39)
        self.assertIsNone(estimates(plan, history, 150, 25, 50, 120, waiting=True)["etaSeconds"])
        self.assertIsNone(estimates(plan, history, 250, 1, 0, 10)["etaSeconds"])
        self.assertIsNone(estimates(plan, history, 250, 1, 0, 10)["stageRemaining"])

    def test_estimates_separate_unequal_jobs_and_ignore_the_queue(self):
        plan = dict(phase="producir", scenes=[{"id": "test"}], anchors=False, batch=4)
        expected = timing_key(plan)
        self.assertEqual(
            timing_key(dict(**plan, lockId="new", queueSeconds=18.0, setupSeconds=0.1)), expected
        )
        for change in (
            dict(phase="pases"),
            dict(fullFrame=True),
            dict(anchors=True),
            dict(threads=3),
            dict(compact=True),
            dict(batch=6),
            dict(music="alt"),
            dict(scenes=[]),
        ):
            self.assertNotEqual(timing_key({**plan, **change}), expected)

    def test_cycles_remaining_time_uses_pending_area_across_workers(self):
        jobs = [
            {"frames": [{"box": None}, {"box": [0.25, 0, 0.75, 0.5]}]},
            {"frames": [{"box": [0.5, 0.5, 1, 1]}]},
        ]
        areas = pose_work(jobs)
        self.assertEqual(areas, [0.0, 1.0, 1.25, 1.5])
        self.assertEqual(estimates(["render"], {}, 22, 20, 1, 3, areas=areas)["operationRemaining"], 11)
        full = pose_work([{"frames": [{"box": None}] * 3}])
        self.assertEqual(estimates(["render"], {}, 22, 20, 1, 3, areas=full)["operationRemaining"], 40)
        state = estimates(["render"], {}, 27, 25, 2, 3, areas=areas)
        self.assertEqual(state["unitsPerSecond"], 0.08)
        self.assertEqual(state["operationRemaining"], 5)
        self.assertIsNone(state["etaSeconds"])
        self.assertEqual(estimates(["render"], {}, 30, 30, 3, 3, areas=areas)["operationRemaining"], 0)
        self.assertIsNone(estimates(["render"], {}, 1, 1, 0, 3, areas=areas)["operationRemaining"])
        self.assertEqual(estimates(["render"], {}, 27, 25, 2, 4, areas=areas)["operationRemaining"], 25)
        self.assertIsNone(estimates(["render"], {}, 27, 25, 2, 3, True, areas)["operationRemaining"])

    def test_cpu_ram_and_user_ceiling(self):
        self.assertEqual(budget(16, 12, 9000, 0), 8)
        self.assertEqual(budget(16, 12, 1800, 0), 3)
        self.assertEqual(budget(16, 12, 2900, 0), 5)
        self.assertEqual(budget(16, 12, 9000, 98), 1)
        self.assertEqual(budget(16, 12, 9000, 0, 2), 2)
        self.assertEqual(budget(1, 1, 9000, 0), 1)

    def test_utterance_key_excludes_text_layout_breath_and_mix(self):
        a = {"spoken": "Cuatro mil horas", "seed": 727}
        expected = voice_key(a, "v1")
        self.assertEqual(
            voice_key({**a, "captionBreaks": ["nueva"], "breath": [[1, 2, 7]], "tempo": 0.95}, "v1"), expected
        )
        for override in [{"seed": 728}, {"spoken": "Cuatro horas"}]:
            self.assertNotEqual(voice_key({**a, **override}, "v1"), expected)
        self.assertNotEqual(voice_key(a, "v2"), expected)

        self.assertNotEqual(voice_key(a, "v1", (3, 4)), expected)
        self.assertNotEqual(voice_key(a, "v1", (4, 3)), expected)

    def test_voice_policy_is_independent_of_instantaneous_load(self):
        machine = dict(logical=16, physical=12, ramMiB=16068, availableMiB=2000)
        self.assertEqual(voice_profile({}, machine), (4, 4))
        self.assertEqual(asr_threads({}, machine), 4)
        self.assertEqual(asr_threads({"threads": 1}, machine), 1)
        self.assertEqual(asr_threads({"threads": 7}, machine), 4)
        self.assertEqual(voice_profile({"threads": 7, "batch": 4}, machine), (4, 4))
        self.assertEqual(voice_profile({"threads": 3, "batch": 3}, machine), (3, 3))
        self.assertEqual(voice_profile({}, {**machine, "physical": 2, "ramMiB": 6800}), (1, 2))

    def test_pose_slicing_and_recovery_under_changing_load(self):
        jobs = [dict(name="left", frames=[1, 2, 3]), dict(name="right", frames=[4, 5, 6, 7, 8, 9])]
        self.assertEqual(
            subjobs(jobs, 2, 4), [dict(name="left", frames=[3]), dict(name="right", frames=[4, 5, 6])]
        )
        self.assertEqual(pose_window(1, 7, 94), 1)
        self.assertEqual(pose_window(2, 7, 94), 2)
        self.assertEqual(pose_window(7, 7, 94), 32)
        self.assertEqual(pose_window(4, 4, 94), 32)
        worker = Mock(initial={"logical": 16, "physical": 12}, cfg={"threads": 7})
        pools = iter([1, 2, 7])
        worker.tune.side_effect = lambda: setattr(worker, "threads", next(pools))
        worker.tools = {"blender": "blender"}
        worker.threads = 6
        worker.dispatch_poses.side_effect = lambda *a: Job.dispatch_poses(worker, *a)
        Job.blender(worker, "cycles.py", dict(action="render", jobs=jobs, cache="store"), "poses")
        calls = worker.worker.call_args_list
        commands = [c.args[0] for c in calls]
        self.assertEqual([cmd[cmd.index("-t") + 1] for cmd in commands], [1, 2, 7])
        self.assertTrue(
            all(cmd[0] == "blender" and cmd[cmd.index("-P") + 1].name == "cycles.py" for cmd in commands)
        )
        self.assertEqual([x.kwargs["window"][:2] for x in calls], [(0, 9), (1, 9), (3, 9)])
        self.assertEqual([x.args[2] for x in calls], ["poses", "poses-0002", "poses-0004"])
        self.assertTrue(all(x.args[1]["cache"] == "store" for x in calls))
        self.assertEqual(
            [n for x in calls for j in x.args[1]["jobs"] for n in j["frames"]], list(range(1, 10))
        )
        worker.progress.assert_called_once_with(9, 9, "poses")
        self.assertEqual(len(jobs[1]["frames"]), 6)

    def test_release_cpu_and_recover_only_processes_demoted_by_this_owner(self):
        def proc(start, level):
            p = Mock()
            p.create_time.return_value = start
            p.nice.return_value = level
            return p

        owner = proc(1, 2)
        worker = proc(25, 2)
        untouched = proc(27, 1)
        active = {3: owner, 4: worker, 5: untouched}

        def adjust(deferred, stressed):
            return adjust_children(
                active, 3, deferred, yield_now=stressed, resume=not stressed, normal=2, idle=1
            )

        low = adjust(set(), True)
        self.assertEqual(low, {(4, 25)})
        owner.nice.assert_not_called()
        worker.nice.assert_called_with(1)
        worker.nice.return_value = 1
        self.assertEqual(adjust(low, False), set())
        worker.nice.assert_called_with(2)
        # Another task now owns PID 4. Never promote it, even at idle priority.
        replacement = active[4] = proc(29, 1)
        self.assertEqual(adjust(low, False), set())
        replacement.nice.assert_not_called()
        for call in untouched.nice.call_args_list:
            self.assertFalse(call.args)

    def test_wait_for_voice_budget_and_emergency_pause(self):
        job = Mock(status={}, threads=1, waited=0)
        with (
            patch("resources.shutil.disk_usage") as disk,
            patch("resources.psutil.virtual_memory") as ram,
            patch("resources.time.sleep") as sleep,
        ):
            disk.return_value.free = 5 * 1024**3
            ram.return_value.available = 4096 * 1024**2

            def free_budget(_):
                self.assertEqual(job.status["waitingForThreads"], 4)
                self.assertEqual(job.status["waitingForMiB"], 3788)
                job.threads = 4

            sleep.side_effect = free_budget
            Job.reserve(job, 3020, cpus=4)
            sleep.assert_called_once()
            self.assertNotIn("waitingForThreads", job.status)
        job.checkpoint.reset_mock()
        Job.emergency_checkpoint(job)
        job.checkpoint.assert_not_called()
        job.status["pauseReason"] = "Memoria"
        job.checkpoint.side_effect = Paused()
        with self.assertRaises(Paused):
            Job.emergency_checkpoint(job)

    def test_batch_groups_equal_lengths_and_keeps_stable_order(self):
        rows = [{"id": i, "spoken": "a" * size} for i, size in enumerate((5, 10, 5, 55, 60))]
        self.assertEqual([[r["id"] for r in group] for group in bundles(rows, 2)], [[4, 3], [1, 0], [2]])

    def test_a_mix_with_automatic_effects_mounts_first(self):
        self.assertEqual(route("mezcla", {"designVersion": 2})[-3:], ["maquetas", "montar", "mezcla"])
        for cfg in ({}, {"designVersion": 1}, {"designVersion": 2, "autoSfx": False}):
            self.assertEqual(route("mezcla", cfg), ROUTES["mezcla"])
        self.assertEqual(route("previa", {"designVersion": 2}), ROUTES["previa"])

    def test_independent_paths_and_full_chain(self):
        self.assertNotIn("maquetas", ROUTES["subtitulos"])
        self.assertNotIn("voz", ROUTES["pases"])
        self.assertNotIn("render", ROUTES["mezcla"])
        self.assertNotIn("mezcla", ROUTES["render"])
        self.assertEqual(ROUTES["producir"][-3:], ["exportar", "editable", "qa"])
        self.assertLess(ROUTES["producir"].index("previa"), ROUTES["producir"].index("render"))
