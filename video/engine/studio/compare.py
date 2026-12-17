"""Matched Cycles renders. Compare in display space, including shadows on transparency."""

import math
import time
from cache import atomic, load, require
from plates import frames_for, matching_windows


def compare_image(full, composite, difference=None):
    import numpy as np
    from PIL import Image

    def pixels(src):
        with Image.open(src) as layer:
            base = Image.new("RGBA", layer.size, "#10243b")
            return np.asarray(Image.alpha_composite(base, layer).convert("RGB"), dtype=np.float32)

    a, b = pixels(full), pixels(composite)
    delta = abs(a - b)
    mse = float(np.mean(delta**2))
    peak = round(10 * math.log10(255**2 / mse), 3) if mse else None
    if difference is not None:
        Image.fromarray(np.minimum(delta * 6, 255).astype("uint8")).save(difference)
    return dict(
        psnr=peak,
        mae=round(float(delta.mean()), 4),
        max=int(delta.max()),
        over32Pct=round(float(np.mean(delta.max(axis=-1) > 32)) * 100, 4),
    )


def summarize(report):
    """Treat identical or uncropped poses separately from actual approximations."""
    pairs = [row for row in report["poses"] if not row["sameSource"]]
    report["compared"] = len(pairs)
    report["shared"] = len(report["poses"]) - len(pairs)
    report["minPsnr"] = min((row["psnr"] for row in pairs if row["psnr"] is not None), default=None)
    report["maxOver32Pct"] = max((row["over32Pct"] for row in pairs), default=0)
    report["inspect"] = [
        row["id"]
        for row in pairs
        if (row["psnr"] is not None and row["psnr"] < 47.5) or row["over32Pct"] > 0.001
    ]
    return report


def compare_poses(job, assets):
    complete = bool(job.cfg.get("allPoses"))
    wanted = {
        name: sorted(
            {
                i
                for a, b in asset["clips"].values()
                for i in (range(a, b + 1) if complete else (a, (a + b) // 2, b))
            }
        )
        for name, asset in assets.items()
    }
    start = time.monotonic()
    durations = {}
    candidate_file = job.cfg.get("candidateFile")
    rules = matching_windows(load(candidate_file), assets) if candidate_file else None
    regions = frames_for(job, assets, wanted, measurements=durations, candidates=rules)
    split = time.monotonic()
    full = frames_for(job, assets, wanted, full_frame=True)
    end = time.monotonic()
    folder = job.home / "comparacion"
    folder.mkdir(exist_ok=True)
    report = dict(
        allPoses=complete, regionSeconds=round(split - start, 3), fullSeconds=round(end - split, 3), poses=[]
    )
    count = sum(len(poses) for poses in full.values())
    for uid, poses in full.items():
        for number, src in poses.items():
            job.checkpoint()
            dest = regions[uid][number]
            ident = f"{uid}-{number:04d}"
            job.progress(len(report["poses"]), count, "Contrastar · " + ident)
            values = compare_image(src, dest, folder / (ident + "-x6.png") if dest != src else None)

            def elapsed(path):
                return load(path.with_suffix(".png.ok"))["renderSeconds"]

            region = durations[(uid, number)]
            report["poses"].append(
                dict(id=ident, full=elapsed(src), region=region, sameSource=dest == src, **values)
            )
            print(ident, values)
    job.progress(count, count, "Comparación de poses")
    if job.cfg.get("propose"):
        from calibration import propose, proposal_cost

        job.reserve(360)
        proposed = {}
        report["proposals"] = {}
        for uid, files in full.items():

            def tick(done, total):
                job.checkpoint()
                job.progress(done, total, "Medir fondos · " + uid)

            rows = propose(assets[uid]["clips"], files, tick)
            proposed[uid] = dict(key=assets[uid]["key"], windows=rows)
            report["proposals"][uid] = dict(
                fullFrames=len(files), windows=len(rows), relativeArea=proposal_cost(rows, len(files))
            )
        atomic(folder / "candidatas.json", dict(format=1, models=proposed))
    atomic(folder / "comparacion.json", summarize(report))
    require(
        not report["inspect"],
        "Revisa las diferencias ampliadas y usa --sin-recorte · " + ", ".join(report["inspect"]),
    )
    return report
