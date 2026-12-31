"""Place every scene of an episode before its voice exists, with simulated times. Nothing is rendered.

    python -X utf8 video/engine/studio/seco.py <slug> [s04 s08 ...]

Run it after `preparar`, `maquetas` and `pases --hitos` with the same --episodio. It reports what
`montar` would refuse if Norte spoke faster, slower or unevenly, so the design changes before the voice
takes hours. Takes that Norte has already generated keep their real length.
"""

import copy
import json
import random
import re
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parent / ".cache/estudio-3d"
FPS, CODES = 30, 12.5  # codes of Norte per second of voice
PACES = [("viva", 0.88, 0), ("esperada", 1, 0), ("lenta", 1.2, 0)]
PACES += [(f"irregular {n}", 1, n) for n in (1, 2, 3)]


def lengths(tokens):
    """Expected frames of each word, measured with Norte: letters plus the pause of its punctuation."""
    pause = {".": 8, "?": 8, ",": 3, ";": 3, ":": 3}
    return [3 + 1.35 * len(t["text"]) + pause.get(t["text"][-1], 0) for t in tokens]


def simulated(takes, pace=1, seed=0, real=None):
    """Times of every take. An uneven voice moves the words up to 35 % (30 % inside a known length)."""
    real, rnd, times = real or {}, random.Random(seed), {}
    for take in takes:
        words = lengths(take["tokens"])
        known = real.get(take["id"])
        total = known * FPS if known else sum(words) * pace
        spread = 0.3 if known else 0.35
        words = [w * (1 + rnd.uniform(-spread, spread)) if seed else w for w in words]
        k = total / sum(words) if known else pace
        at, starts = 0, []
        for w in words:
            starts.append(round(at))
            at += w * k
        times[take["id"]] = dict(words=starts, frames=round(at), captions=[], tempo=1)
    return times


def known_lengths(cache):
    """Seconds of the takes whose codes are already saved."""
    import numpy as np

    found = {}
    for folder in cache.glob("codigo-s*"):
        files = [p for p in folder.glob("*.npy") if ".part" not in p.name]
        if files:
            codes = np.load(max(files, key=lambda p: p.stat().st_mtime), allow_pickle=False)
            found[folder.name.removeprefix("codigo-")] = max(codes.shape) / CODES
    return found


def nearest(ident, frame):
    """The finished pose closest to `frame`: key poses are enough to know what the model covers."""
    from cache import require

    found = nearest.found.get(ident)
    if found is None:
        found = {}
        prefix = "eevee-" if nearest.renderer == "eevee" else ""  # never the poses of the other engine
        for folder in LIBRARY.glob(f"{prefix}completo-{ident}-*"):
            files = [p for p in folder.glob("*.png") if ".part" not in p.name]
            if files:
                found[int(folder.name[-4:])] = max(files, key=lambda p: p.stat().st_mtime)
        nearest.found[ident] = found
    require(found, f"Faltan imágenes de «{ident}»: ejecuta antes pases --hitos")
    return found[min(found, key=lambda k: abs(k - frame))]


nearest.found = {}
nearest.renderer = "cycles"


def main(slug, *only):
    import resources  # noqa: F401 - adds the dependencies of the studio to the path
    from alignment import timeline
    from cache import Cache, load
    from font_store import fonts
    from graphics import Artwork
    from layout import scene_score
    from plates import model_entries, opaque_box

    work = HERE.parents[1] / slug / "out/estudio"
    request, assets = load(work / "episodio/plan.json"), load(work / "episodio/maquetas.json")
    design = load(HERE / "episodes" / (slug + ".json"))
    scenes = request["scenes"]
    nearest.renderer = request["manifest"].get("renderer", "cycles")
    for s in scenes:
        s["art"] = {**s["art"], **copy.deepcopy(design["scenes"][s["id"]])}
        for entry in model_entries(s["art"]):
            entry["modelId"] = next(k for k in assets if re.fullmatch(re.escape(entry["model"]) + "-[0-9a-f]{8}", k))
    art = Artwork(SimpleNamespace(engine=HERE.parent, cache=Cache(str(work / "cache"), reuse=fonts())))
    boxes = {}
    art.pose_box = lambda uid, f: boxes.setdefault((uid, f), opaque_box(str(nearest(uid, f))))
    order, takes = [s["id"] for s in scenes], [t for s in scenes for t in s["takes"]]
    real = known_lengths(work / "cache")
    print(f"{len(real)} de {len(takes)} tomas con su duración real", flush=True)
    failures = {}
    for name, pace, seed in PACES:
        times = timeline(copy.deepcopy(scenes), simulated(takes, pace, seed, real))
        bad = 0
        for s in copy.deepcopy([s for s in scenes if not only or s["id"][:3] in only]):
            try:
                scene_score(art, s, times, assets, request["manifest"]["track"], order, version=design["version"])
            except ValueError as error:
                bad += 1
                failures.setdefault((s["id"], str(error)), []).append(name)
        print(f"{name}: {times['durationInFrames'] / FPS:.0f} s, {bad} escenas con fallo", flush=True)
    for (scene, why), names in failures.items():
        print(f"· {scene} · {why} · {', '.join(names)}")
    return bool(failures)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
