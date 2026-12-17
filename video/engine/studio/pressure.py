"""Short memory shortages during a long Cycles pass can release Blender between poses."""

from cache import atomic, load, require


class YieldMemory(Exception):
    """The worker stopped cleanly at a pose boundary. Keep all completed receipts."""


def monitor(job, available, disk_free):
    """Keep the editor's pause request separate from our private, per-worker signal."""
    brake = job.brake
    if disk_free < 1024 and not job.pause.exists():
        atomic(job.pause, {"cause": "Espacio en disco"})
        job.status["pauseReason"] = "Menos de 1 GiB de espacio libre"
    if job.pause.exists():
        if brake and not brake.exists():
            atomic(brake, {"cause": "Pausa solicitada"})
        return
    if job.pressure < 8:
        return
    # An idle coordinator already waiting for free memory owns no render pool.
    # reserve() applies its own five-minute timeout, and manual pause still works.
    if "waitingForMiB" in job.status and not job.status.get("childPids"):
        return
    marker = {"cause": "Presión de memoria", "availableMiB": available}
    if brake and job.status.get("memoryYields", 0) < 2:
        if not brake.exists():
            atomic(brake, marker)
        return
    atomic(job.pause, marker)
    job.status["pauseReason"] = "Menos de 512 MiB libres durante ocho muestras"


def partial(job, signal, error, count):
    """Never infer success from a failed render, or consume a manual pause."""
    if not signal.is_file() or "InterruptedError: Pausa solicitada" not in str(error):
        return
    if load(signal).get("cause") != "Presión de memoria":
        return
    job.checkpoint()
    info = load(job.signal)
    done = info["done"]
    require(
        info["run"] == job.run_id
        and info["stage"] == job.status["stage"]
        and info["total"] == count
        and type(done) is int
        and 0 <= done <= count,
        "Progreso de Cycles incoherente al ceder memoria",
    )
    raise YieldMemory(done) from error
