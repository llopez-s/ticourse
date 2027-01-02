"""Bound heavy phases and monitor only this job tree. No system process control."""

import json
import math
import os
import shutil
import subprocess
import sys
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from cache import Cache, HERE, atomic, require, load, key
from pressure import monitor as limit_memory, partial, YieldMemory

sys.path.insert(0, str(HERE.parent / ".cache/studio"))
import psutil

MIB = 1024**2


class Paused(Exception):
    pass


def budget(logical, physical, available, load, requested=0):
    # One foreground user, hybrid processors and concurrent desktop work.
    free = max(1, math.floor(logical * (1 - load / 100)) - 2)
    ceiling = min(max(1, logical - 2), max(1, physical - 1), requested or 8)
    return min(ceiling, free, 3 if available < 1900 else 5 if available < 3100 else 8)


def phase_progress(finished, pending):
    # A phase can cycle through different counters, e.g. render, composite,
    # then compare. Finishing the first one cannot complete the entire phase.
    total = finished + pending
    return dict(
        phasesDone=finished, phaseCount=total, progress=round(100 * finished / total, 1) if total else 0
    )


def timing_key(cfg):
    """Compare like jobs only. A shorter retake must not replace the episode's duration."""
    return key(
        {
            k: cfg.get(k)
            for k in (
                "phase",
                "scenes",
                "mix",
                "threads",
                "batch",
                "scene",
                "take",
                "fullFrame",
                "anchors",
                "compact",
                "sharedLibrary",
                "allPoses",
                "propose",
                "candidateFile",
                "sourceHash",
                "music",
                "sfx",
                "title",
                "adversaryVoice",
                "compareTakes",
            )
        }
        # Only when it is not the usual engine: earlier timings stay valid.
        | ({"renderer": "eevee"} if (cfg.get("manifest") or {}).get("renderer") == "eevee" else {})
    )


def pose_work(jobs):
    """Accumulate the fraction of a frame sent to Cycles, including full backgrounds."""
    prefix = [0.0]
    for batch in jobs:
        for item in batch["frames"]:
            box = item.get("box") if isinstance(item, dict) else None
            area = (box[2] - box[0]) * (box[3] - box[1]) if box else 1.0
            prefix.append(prefix[-1] + area)
    return prefix


def estimates(plan, history, elapsed, operation, done, total, waiting=False, areas=None):
    """Report separate clocks for the current counter and the complete dependency chain."""
    rate = done / operation if operation > 0 and 0 < done <= total else 0
    local = max(0, (total - done) / rate) if rate else None
    # Keep throughput in poses/s. Only the projection of pending work uses pixels.
    if areas and rate and isinstance(done, int) and total == len(areas) - 1 and areas[done] > 0:
        # A crop still has a fixed cost per pose (setup, denoising and file output).
        # Fits on two sets of 129 renders put it at 3.5–4.9% of a full render.
        fixed = 0.04
        spent = fixed * done + (1 - fixed) * areas[done]
        pending = fixed * (total - done) + (1 - fixed) * (areas[-1] - areas[done])
        local = operation * pending / spent
    clock = history.get(plan[0])
    left = max(0, clock - elapsed) if clock is not None else None
    # Finishing the current subtask does not imply the stage is finished, e.g. poses before VSE.
    if left == 0 and local is None:
        # The previous budget ran out before the next operation supplied any evidence.
        left = None
    if left is not None and local is not None:
        left = max(local, left)
    eta = None
    if not waiting and left is not None and all(stage in history for stage in plan[1:]):
        eta = round(left + sum(history[stage] for stage in plan[1:]))
    return dict(
        unitsPerSecond=round(rate, 4),
        operationRemaining=round(local) if local is not None and not waiting else None,
        stageRemaining=round(left) if left is not None and not waiting else None,
        etaSeconds=eta,
    )


class LoadSamples:
    """Keep only aggregated machine load. No details about other programs."""

    def __init__(self):
        self.totals = (0, 0.0, 0.0, 0)

    def add(self, own, external):
        count, total, other, busy = self.totals
        self.totals = count + 1, total + own, other + external, busy + int(external >= 75)

    def snapshot(self):
        count, total, other, busy = self.totals
        return dict(
            samples=count,
            meanCpu=round(total / count, 2) if count else None,
            meanExternalCpu=round(other / count, 2) if count else None,
            external75Pct=round(busy * 100 / count, 2) if count else None,
        )


def adjust_children(active, owner_pid, deferred, *, yield_now, resume, normal, idle):
    """Only raise priority again for a child this job lowered, with the same creation time."""
    owned = set()
    for pid, proc in active.items():
        if pid == owner_pid:
            continue
        try:
            identity = (pid, proc.create_time())
            if identity in deferred:
                if resume:
                    if proc.nice() == idle:
                        proc.nice(normal)
                else:
                    owned.add(identity)
            elif yield_now and proc.nice() == normal:
                proc.nice(idle)
                owned.add(identity)
        except psutil.Error:
            continue
    return owned


def blender_command(executable, script, threads):
    return [
        executable,
        "-b",
        "--factory-startup",
        "-noaudio",
        # With Vulkan, EEVEE hangs in the background on the production laptop.
        *(["--gpu-backend", "opengl"] if script == "eevee.py" else []),
        "-t",
        threads,
        "--python-exit-code",
        "1",
        "-P",
        HERE / script,
        "--",
    ]


def closed_late(signal, run_id, err):
    """Intel's OpenGL driver can crash while Blender closes. The batch is lost only if a pose was missing."""
    if "(3221225477)" not in str(err):
        return False
    try:
        last = load(signal)
    except (OSError, ValueError):
        return False
    return last.get("run") == run_id and last.get("total", 0) > 0 and last.get("done") == last["total"]


def pose_window(threads, maximum, remaining):
    """Spend less time in a fixed Blender pool when the desktop is busy."""
    require(threads > 0 and maximum > 0 and remaining > 0, "Presupuesto de poses inválido")
    if threads >= maximum or threads >= 6:
        # Amortize the load of persistent Cycles data. Recheck even a large, fast batch.
        return min(remaining, 32)
    return min(remaining, (1, 2, 4, 7, 12)[threads - 1])


# EEVEE compiles its shaders on every start (50-70 s) and its speed does not depend on free threads.
EEVEE_BATCH = 400


def subjobs(jobs, start, count):
    """Slice the render queue by pose without changing the cameras, order, or receipt keys."""
    selected = []
    end = start + count
    for job in jobs:
        frames = job["frames"]
        part = frames[max(start, 0) : end]
        if part:
            selected.append({**job, "frames": part})
        start -= len(frames)
        end -= len(frames)
        if end <= 0:
            break
    return selected


def hardware(base):
    mem = psutil.virtual_memory()
    return dict(
        logical=psutil.cpu_count() or 1,
        physical=psutil.cpu_count(logical=False) or 1,
        ramMiB=mem.total // MIB,
        availableMiB=mem.available // MIB,
        freeMiB=shutil.disk_usage(base).free // MIB,
        cpuLoad=psutil.cpu_percent(0.15),
    )


def child_flags():
    return getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)


def run(args, *, capture=False, cwd=None, env=None, log=None, timeout=None):
    cmd = [str(x) for x in args]
    flags = child_flags()
    if log is not None:
        # Blender can log every sample for hours. Never buffer the whole job in RAM.
        with Path(log).open("wb") as file:
            task = subprocess.run(
                cmd,
                check=False,
                stdout=file,
                stderr=subprocess.STDOUT,
                cwd=cwd,
                env=env,
                timeout=timeout,
                creationflags=flags,
            )
        if task.returncode:
            with Path(log).open("rb") as file:
                file.seek(max(0, file.seek(0, 2) - 2800))
                tail = file.read().decode("utf-8", "replace")
            raise RuntimeError(f"{Path(cmd[0]).name} ({task.returncode}) · {tail}")
        return
    dest = subprocess.PIPE if capture else None
    proc = subprocess.run(
        cmd,
        check=False,
        stdout=dest,
        stderr=subprocess.PIPE,
        cwd=cwd,
        env=env,
        timeout=timeout,
        creationflags=flags,
    )
    if proc.returncode:
        reason = ((proc.stdout or b"")[-1800:] + proc.stderr[-1250:]).decode("utf-8", "replace")
        raise RuntimeError(f"{Path(cmd[0]).name} ({proc.returncode}) · {reason}")
    return proc.stdout


class Job:
    def __init__(self, cfg):
        self.cfg = cfg
        self.control = Path(cfg["work"])
        self.home = Path(cfg.get("partial", cfg["work"]))
        require(self.home.resolve().is_relative_to(self.control.resolve()), "Salida parcial externa")
        self.engine = Path(cfg["engine"])
        self.tools = cfg["tools"]
        self.slug = cfg["manifest"]["slug"]
        self.scope = cfg["scope"]
        self.phase = cfg["phase"]
        self.scenes = [s for s in cfg["scenes"] if not cfg.get("scene") or cfg["scene"] == s["id"]]
        self.takes = [
            t for s in self.scenes for t in s["takes"] if not cfg.get("take") or cfg["take"] == t["id"]
        ]
        self.home.mkdir(parents=True, exist_ok=True)
        self.run_id = time.strftime("%Y%m%d-%H%M%S") + "-" + str(os.getpid())
        self.logs = self.control / "logs" / self.run_id
        self.logs.mkdir(parents=True)
        self.output = self.home / "entrega"
        self.pause = self.control / "pausa"
        self.signal = self.control / "avance.json"
        self.initial = hardware(self.home)
        self.proc = psutil.Process()
        if os.name == "nt":
            self.proc.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
        self.built = 0
        self.cache = Cache(self.control.parent / "cache", self.record)
        self.library = (
            self.control.parent / "comun"
            if self.control.parent.parent.name == "ensayos" and not cfg.get("sharedLibrary")
            else self.engine / ".cache"
        )
        self.start = time.monotonic()
        self.last_sample = self.start
        self.last_gap = None
        self.status = dict(
            state="running",
            pid=os.getpid(),
            lockId=cfg.get("lockId"),
            childPids=[],
            run=self.run_id,
            phase=self.phase,
            machine=self.initial,
            stage="preparación",
            progress=0,
            etaSeconds=None,
            rssMiB=0,
            cpu=0,
            peakMiB=0,
            peakSingleMiB=0,
            peakCpu=0,
            minAvailableMiB=self.initial["availableMiB"],
            writtenMiB=0,
        )
        self.stop = threading.Event()
        self.monitor = threading.Thread(target=self.sample, daemon=True)
        self.times = {}
        self.history = self.home / "duraciones" / (timing_key(cfg) + ".json")
        try:
            history = load(self.history)
            self.expected = (
                {
                    k: v
                    for k, v in history.items()
                    if isinstance(v, (int, float)) and math.isfinite(v) and v >= 0
                }
                if isinstance(history, dict)
                else {}
            )
        except (ValueError, OSError):
            self.expected = {}
        self.todo = []
        self.processes = {}
        self.stage_start = self.unit_start = self.start
        self.active_worker = None
        self.window = self.brake = None
        self.waited = 0
        self.pressure = self.busy = self.calm = 0
        self.deferred = set()
        self.on_gpu = False
        self.io = {}
        self.metrics = {}
        self.samples, self.phase_samples = LoadSamples(), LoadSamples()
        self.phase_peak = self.phase_cpu = 0.0
        self.status.update(queueSeconds=cfg.get("queueSeconds", 0), peakDiskMiB=0, writeMiB=0)
        self.status["setupSeconds"] = cfg.get("setupSeconds", 0)
        self.threads = 1
        self.tune()
        self.monitor.start()

    def tune(self):
        hw = hardware(self.home)
        self.threads = budget(
            hw["logical"], hw["physical"], hw["availableMiB"], hw["cpuLoad"], self.cfg["threads"]
        )
        self.status.update(threads=self.threads, freeMiB=hw["freeMiB"])

    def record(self, **row):
        if row.get("cached") is False:
            self.built += 1
        with (self.logs / "tasks.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def publish(self):
        now = time.monotonic()
        # A long gap may include sleep. Preserve the wall clock, but don't infer
        # throughput or update historical estimates from an unobserved interval.
        gap = now - self.last_sample
        self.last_sample = now
        if gap > 30:
            self.last_gap = now
            self.status["sampleGapSeconds"] = max(self.status.get("sampleGapSeconds", 0), round(gap, 2))
        self.status.update(
            seconds=round(now - self.start, 2),
            stageSeconds=round(now - self.stage_start, 2),
            reused=self.cache.hits,
            built=self.built,
            pending=max(0, self.cache.misses - self.built),
            writtenMiB=round(self.cache.bytes / MIB, 2),
        )
        window = self.window
        if self.active_worker and self.signal.exists():
            try:
                info = load(self.signal)
                if info.get("run") == self.run_id and info.get("stage") == self.status["stage"]:
                    if window:
                        offset, total = window[:2]
                        info.update(done=offset + info.get("done", 0), total=total)
                    self.status.update(info)
            except (OSError, ValueError):
                pass
        plan = list(self.todo)
        if plan:
            elapsed = self.status["stageSeconds"]
            done = self.status.get("done", 0)
            total = self.status.get("total", 0)
            gap_in_stage = self.last_gap is not None and self.last_gap >= self.stage_start
            cost = max(0, now - self.unit_start)
            self.status.update(
                **estimates(
                    plan,
                    self.expected,
                    elapsed,
                    0 if gap_in_stage else cost,
                    done,
                    total,
                    gap_in_stage or "waitingForMiB" in self.status,
                    areas=window[3] if window else None,
                ),
                operationSeconds=round(cost, 2),
                worker=self.active_worker,
                **phase_progress(len(self.times), len(plan)),
            )
        available_disk = shutil.disk_usage(self.home).free // MIB
        self.status.update(
            freeMiB=available_disk,
            updated=time.time(),
            peakDiskMiB=max(self.status["peakDiskMiB"], self.initial["freeMiB"] - available_disk),
        )
        atomic(self.control / "estado.json", self.status.copy())

    def sample(self):
        while not self.stop.is_set():
            try:
                self.sample_tree()
            except (psutil.Error, OSError, ValueError) as exc:
                self.status["monitorWarning"] = str(exc)
            self.stop.wait(1)

    def sample_tree(self):
        rss = cpu = 0
        active = {}
        for child in [self.proc, *self.proc.children(recursive=True)]:
            try:
                p = self.processes.get(child.pid, child)
                if p != child:
                    p = child  # A PID can be reused between two samples.
                usage = p.memory_info()
                rss += usage.rss
                self.status["peakSingleMiB"] = max(
                    self.status["peakSingleMiB"], round(getattr(usage, "peak_wset", usage.rss) / MIB, 1)
                )
                cpu += p.cpu_percent() / self.initial["logical"]
                active[p.pid] = p
                if hasattr(p, "io_counters"):
                    self.io[(p.pid, p.create_time())] = p.io_counters().write_bytes
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        # A first process CPU read has no prior interval. Do not record a fake zero.
        if self.proc.pid in self.processes and self.proc.pid in active:
            interval = self.phase_samples
        else:
            interval = None
        self.processes = active
        self.status["childPids"] = [pid for pid in active if pid != self.proc.pid]
        mib = round(rss / MIB, 1)
        avail = psutil.virtual_memory().available // MIB
        system_cpu = psutil.cpu_percent()
        external = max(0, system_cpu - cpu)
        if interval is not None:
            self.samples.add(cpu, external)
            interval.add(cpu, external)
            self.status.update(utilization=self.samples.snapshot())
        self.busy = self.busy + 1 if system_cpu > 94 and external > 78 else 0
        self.calm = self.calm + 1 if system_cpu < 83 or external < 55 else 0
        if os.name == "nt":
            self.give_way(active)
        self.phase_peak = max(self.phase_peak, mib)
        self.phase_cpu = max(self.phase_cpu, round(cpu, 1))
        self.pressure = self.pressure + 1 if avail < 512 else 0
        limit_memory(self, avail, shutil.disk_usage(self.home).free // MIB)
        self.status.update(
            writeMiB=round(sum(self.io.values()) / MIB, 2),
            rssMiB=mib,
            cpu=round(cpu, 1),
            systemCpu=system_cpu,
            externalCpu=round(external, 1),
            availableMiB=avail,
            minAvailableMiB=min(avail, self.status["minAvailableMiB"]),
            peakMiB=max(mib, self.status["peakMiB"]),
            peakCpu=max(round(cpu, 1), self.status["peakCpu"]),
        )
        self.publish()

    def emergency_checkpoint(self):
        # A manual pause finishes its batch. A resource emergency cannot wait
        # minutes for that batch. The previous complete receipts stay usable.
        if self.status.get("pauseReason"):
            self.checkpoint()

    def checkpoint(self):
        if self.pause.exists():
            raise Paused(self.status.get("pauseReason", "Pausa solicitada"))

    def reserve(self, mib, disk=400, *, cpus=1):
        self.checkpoint()
        require(shutil.disk_usage(self.home).free // MIB > disk + 1024, "Espacio insuficiente para la fase")
        start = time.monotonic()
        # ORT can change a sampled utterance with a different pool size. Wait for its
        # requested CPU budget instead of silently switching variants in the same take.
        if cpus > 1:
            self.tune()
        try:
            while (free := psutil.virtual_memory().available // MIB) < mib + 768 or self.threads < cpus:
                if "waitingForMiB" not in self.status:
                    short = f"{free} MiB libres de {mib + 768}" if free < mib + 768 else f"hilos libres: {self.threads} de {cpus}"
                    print(f"  Esperando recursos · {short}. Cierra otros programas si puedes.")
                self.status.update(waitingForMiB=mib + 768, waitingForThreads=cpus)
                self.checkpoint()
                if time.monotonic() - start > 300:
                    raise Paused(
                        f"Recursos ocupados. Reanuda con {mib + 768} MiB libres y "
                        + ("un hilo disponible." if cpus == 1 else f"{cpus} hilos disponibles.")
                    )
                time.sleep(3)
                self.tune()
        finally:
            self.waited += time.monotonic() - start
        self.status.pop("waitingForMiB", None)
        self.status.pop("waitingForThreads", None)

    @contextmanager
    def stage(self, name):
        self.checkpoint()
        self.stage_start = self.unit_start = time.monotonic()
        self.phase_samples = LoadSamples()
        self.phase_peak = self.phase_cpu = 0.0
        self.status.update(
            stage=name, done=0, total=0, etaSeconds=None, task="", unitsPerSecond=0, stageRemaining=None
        )
        before_bytes = self.cache.bytes
        before_hits = self.cache.hits
        before_wait = self.waited
        self.tune()
        self.status["yielded"] = False
        print("·", name, "·", self.threads, "hilo" if self.threads == 1 else "hilos")
        before = self.built
        yield
        self.times[name] = elapsed = round(time.monotonic() - self.stage_start, 3)
        self.metrics[name] = dict(
            seconds=elapsed,
            peakMiB=self.phase_peak,
            peakCpu=self.phase_cpu,
            utilization=self.phase_samples.snapshot(),
            cached=self.cache.hits - before_hits,
            built=self.built - before,
            writtenMiB=round((self.cache.bytes - before_bytes) / MIB, 3),
            waitSeconds=round(self.waited - before_wait, 2),
            threads=self.threads,
        )
        self.expected[name] = max(0, round(elapsed - (self.waited - before_wait), 3))
        if self.todo and name == self.todo[0]:
            self.todo.pop(0)
        print(f"  {elapsed:.2f} s · {self.built - before} resultados nuevos")
        self.checkpoint()

    def progress(self, done, total, task):
        if total != self.status.get("total") or done < self.status.get("done", 0):
            self.unit_start = time.monotonic()
        self.status.update(done=done, total=total, task=task)

    def worker(self, command, payload, label, *, window=None):
        config = self.logs / (label + ".json")
        brake = self.logs / (label + ".ceder") if window else None
        if brake:  # one left by an earlier batch of the same name would stop this one at its first pose
            brake.unlink(missing_ok=True)
        atomic(
            config,
            dict(
                **payload,
                run=self.run_id,
                stage=self.status["stage"],
                progress=str(self.signal),
                pause=str(brake or self.pause),
                threads=self.threads,
            ),
        )
        log = self.logs / (label + ".log")
        atomic(self.signal, dict(run=self.run_id, stage=self.status["stage"], done=0, total=0, task=label))
        self.unit_start = window[2] if window else time.monotonic()
        self.window = window
        self.brake = brake
        self.active_worker = label
        try:
            run([*command, config], log=log)
        except RuntimeError as err:
            if self.pause.exists():
                raise Paused(self.status.get("pauseReason", "Pausa solicitada")) from err
            if not closed_late(self.signal, self.run_id, err):
                if brake:
                    partial(self, brake, err, sum(len(batch["frames"]) for batch in payload["jobs"]))
                raise
            print("  El controlador gráfico falló al cerrar Blender, con todas las poses guardadas; se sigue.")
        finally:
            self.active_worker = None
            self.window = self.brake = None
        if not window:
            self.progress(0, 0, label)
        self.checkpoint()

    def give_way(self, active):
        """Lower our workers while other programs fill the processor, and restore them afterwards.
        EEVEE stays below normal: it waits for the GPU and barely uses the processor, but at idle priority
        on a full machine it gets no turn at all and the render stops."""
        crowded = self.busy >= 10 and not self.on_gpu
        if not crowded and not self.deferred:
            return
        old = self.deferred
        self.deferred = adjust_children(
            active,
            self.proc.pid,
            old,
            yield_now=crowded,
            # A long render must recover after a short burst of foreground work.
            resume=self.calm >= 6,
            normal=psutil.BELOW_NORMAL_PRIORITY_CLASS,
            idle=psutil.IDLE_PRIORITY_CLASS,
        )
        if self.deferred - old:
            self.status["yieldCount"] = self.status.get("yieldCount", 0) + 1
        self.status["yielded"] = bool(self.deferred)

    def dispatch_poses(self, script, payload, label):
        self.on_gpu = script == "eevee.py"
        try:
            self.pose_batches(script, payload, label)
        finally:
            self.on_gpu = False

    def pose_batches(self, script, payload, label):
        jobs = payload["jobs"]
        areas = pose_work(jobs)
        count = len(areas) - 1
        goal = budget(self.initial["logical"], self.initial["physical"], 4096, 0, self.cfg["threads"])
        start = time.monotonic()
        offset, retries = 0, 0
        eevee = script == "eevee.py"
        while offset < count:
            self.checkpoint()
            # Each independent pool may run for minutes. Do not bind the whole
            # episode to the free thread count of its first second.
            self.tune()
            if offset or retries:
                memory, disk = payload.get("reserve", (1050, 1))
                self.reserve(memory, 200 + disk * (count - offset))
            n = min(count - offset, EEVEE_BATCH) if eevee else pose_window(self.threads, goal, count - offset)
            current = {**payload, "jobs": subjobs(jobs, offset, n)}
            if eevee:
                current["stop"] = str(self.pause)
            name = label if not offset else f"{label}-{offset + 1:04d}"
            if retries:
                name += f"-r{retries}"
            begin = time.monotonic()
            # Dispatch with the new budget, including Blender's command-line override.
            command = blender_command(self.tools["blender"], script, self.threads)
            try:
                self.worker(command, current, name, window=(offset, count, start, areas))
            except YieldMemory as paused:
                self.checkpoint()
                retries += 1
                n = paused.args[0]
                self.status["memoryYields"] = self.status.get("memoryYields", 0) + 1
                self.pressure = 0
                print(f"  {'EEVEE' if eevee else 'Cycles'} · memoria liberada en la pose {offset + n}/{count}.")
                self.record(task="ceder-memoria", worker=name, done=offset + n, total=count)
                if self.status["memoryYields"] > 2:
                    raise Paused("Memoria insuficiente para reanudar las poses.") from paused
            self.record(
                task="ciclos",
                worker=label,
                offset=offset,
                count=n,
                threads=self.threads,
                seconds=round(time.monotonic() - begin, 3),
            )
            offset += n
        self.progress(count, count, label)

    def blender(self, script, payload, label):
        if script in ("cycles.py", "eevee.py") and payload.get("action") == "render":
            self.dispatch_poses(script, payload, label)
            return
        command = blender_command(self.tools["blender"], script, self.threads)
        self.worker(command, payload, label)

    def finish(self, state, message=""):
        self.stop.set()
        self.monitor.join()
        self.todo = []
        self.status.update(
            state=state, stages=self.times, waitSeconds=round(self.waited, 2), message=message, childPids=[]
        )
        if state != "complete":
            self.status.update(etaSeconds=None, operationRemaining=None, stageRemaining=None, worker=None)
        if state == "complete":
            self.status.update(
                etaSeconds=0,
                progress=100,
                phasesDone=len(self.times),
                phaseCount=len(self.times),
                stageRemaining=0,
                operationRemaining=0,
                worker=None,
                done=self.status.get("total", 0),
            )
        self.publish()
        if state == "complete" and self.last_gap is None:
            atomic(self.history, self.expected)
        atomic(self.logs / "fases.json", self.metrics)
        atomic(self.logs / "resumen.json", self.status)
        if state == "complete":
            print(
                f"{self.status['seconds']} s · {self.cache.hits} reutilizados · {self.built} nuevos · "
                f"{self.status['peakMiB']} MiB pico · {self.logs}"
            )
