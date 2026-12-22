"""A self-contained editable. Only referenced inputs enter the private ZIP."""

import json
import shutil
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED
from cache import atomic, load, require, sha
from edit import common, markers, sources

GUIDE = """Alertópolis · Copia local de edición · Blender 5.3

Extrae el ZIP completo en su propia carpeta. Abre el .blend de la raíz.
00 reúne el montaje, las marcas de locución y los rótulos editables.
01 es la portada. Las escenas 3D contienen las maquetas y sus acciones.
Los tiempos del guion empiezan en 0. Blender cuenta a partir de 1.

Conserva las rutas relativas de media y edita sobre una copia.
Solo suena Mezcla. Para remezclar, silénciala antes de activar Voz,
Musica y Efectos. Repite la medición sobre el AAC final. Si cambias una
maqueta, reconstruye sus pases en media/planos o usa el motor del curso.
Los créditos y el alcance figuran en produccion.json. La referencia de
Norte y los modelos de síntesis permanecen fuera del paquete.

La exportación de Blender permite previsualizar. Para recuperar capítulos,
subtítulos opcionales y controles de entrega usa el motor del curso y la
ficha de revisión. No publiques esta copia de trabajo.
"""


def check_cover(file):
    """Missing Blender dependencies can leave a valid but magenta render."""
    from PIL import Image
    import numpy as np

    with Image.open(file) as poster:
        require(poster.size == (1920, 1080), "Resolución de portada incorrecta")
        colors = np.asarray(poster.convert("RGB").resize((480, 270)))
    r, g, b = colors.transpose(2, 0, 1)
    purple = (r > 154) & (g < 40) & (b > 154)
    require(purple.mean() < 0.003, "Portada magenta · comprobar rutas de medios")
    require(np.std(colors[:, 245:]) > 25 and np.max(g[:, 245:]) > 140, "Falta la maqueta de portada")


def project(job, specs, stems, assets):
    store = job.cache
    root = job.output / "blender"
    slug = job.cfg["manifest"]["output"]
    sources_3d = {uid: asset["source"] for uid, asset in assets.items()}
    for name, wav in stems.items():
        job.cache.install(wav, root / "media/audio" / (name + ".wav"))
    paths = {p for score in [*specs["scenes"], specs["cover"]] for p in sources(score)}
    for p in paths:
        require((root / p).is_file(), "Falta " + p)
    paths.update(f"media/audio/{s}.wav" for s in stems)
    from graphics import FONTS

    paths.update(f"media/fonts/{name}.ttf" for name in FONTS)
    paths.add("media/fonts/OFL.txt")
    code = store.version("vse.py", "editable_vse.py", "crop.py", "keys.py")
    rev = [code, job.blender_revision, GUIDE, job.cfg["title"]]
    # The .blend uses relative references. Changed external content still invalidates the package.
    signature = [rev, specs, {uid: a["sha256"] for uid, a in assets.items()}, sorted(paths)]
    blend = store.artifact("proyecto", ".blend", signature)
    poster = store.artifact(
        "portada",
        ".png",
        [rev, specs["cover"], {rel: store.digest(root / rel) for rel in sources(specs["cover"])}],
    )
    if not blend.valid or not poster.valid:
        job.reserve(860)
        dest = blend.temp if not blend.valid else job.logs / "muestra.blend"
        png = poster.temp if not poster.valid else job.logs / "muestra.png"
        job.blender(
            "editable_vse.py",
            dict(
                **common(job, root, "project"),
                scores=specs["scenes"],
                cover=specs["cover"],
                models=sources_3d,
                guide=GUIDE,
                dest=str(dest),
                poster=str(png),
            ),
            "editable",
        )
        if not blend.valid:
            blend.commit()
        if not poster.valid:
            poster.commit(check_cover)
    job.cache.install(blend.file, root / (slug + ".blend"))
    job.cache.install(poster.file, job.output / (slug + "-poster.png"))
    script = {
        k: job.cfg[k]
        for k in ("title", "scope", "scenes", "manifest", "sfx", "music", "mix", "notice", "sourceHash")
    }
    for rel, body in [("LEEME.txt", GUIDE), ("guion.json", script), ("montaje.json", specs)]:
        path = root / rel
        # A truncated JSON delivery is a stale copy, not an input to the next build.
        expected = (
            body
            if isinstance(body, str)
            else json.dumps(body, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        )
        if not path.exists() or path.read_bytes() != expected.encode("utf-8"):
            atomic(path, expected)
    paths.update(
        ["LEEME.txt", "guion.json", "montaje.json", "produccion.json", "timeline.json", slug + ".blend"]
    )
    files = {p: root / p for p in sorted(paths)}
    for suffix in ["-transcript.txt", "-captions.srt", "-captions.vtt", "-poster.png"]:
        files[slug + suffix] = job.output / (slug + suffix)
    files["media/audio/LICENCIAS.md"] = job.engine / "music/LICENSES.md"
    fingerprints = {p: store.digest(src) for p, src in files.items()}
    package = store.artifact("editable", ".zip", [store.version("portable.py"), fingerprints])
    if not package.valid:
        job.reserve(160, sum(f.stat().st_size for f in files.values()) // (1024**2) * 3)
        with ZipFile(package.temp, "w", compression=ZIP_STORED) as archive:
            for name, path in files.items():
                job.checkpoint()
                archive.write(
                    path,
                    name,
                    compress_type=ZIP_DEFLATED if name.endswith(".wav") else ZIP_STORED,
                    compresslevel=1 if name.endswith(".wav") else None,
                )
            archive.writestr("huellas.json", json.dumps(fingerprints, ensure_ascii=False, indent=2))
        package.commit()
    output = job.output / (slug + "-editable.zip")
    job.cache.install(package.file, output)
    return output, fingerprints


def unpack(package, target, known):
    with ZipFile(package, "r") as archive:
        files = archive.namelist()
        require(
            len(files) == len(known) + 1
            and set(files) == {*known, "huellas.json"}
            and json.loads(archive.read("huellas.json")) == known,
            "Contenido del ZIP distinto del guion",
        )
        for rel, digest in known.items():
            dest = target / rel
            require(dest.resolve().is_relative_to(target.resolve()), "Ruta no válida en el ZIP")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(rel) as src, dest.open("xb") as out:
                shutil.copyfileobj(src, out)
            require(sha(dest) == digest, "Recurso alterado en el ZIP · " + rel)


def verify_project(job, specs, assets, package, known):
    slug = job.cfg["manifest"]["output"]
    folder = job.logs / "reapertura"
    folder.mkdir(exist_ok=True)
    job.reserve(1160, package.stat().st_size // (1024**2) * 3 + 140)
    with tempfile.TemporaryDirectory(dir=job.home, prefix="abrir-") as name:
        target = Path(name)
        unpack(package, target, known)
        report = folder / "proyecto.json"
        scores = specs["scenes"]
        job.blender(
            "editable_vse.py",
            dict(
                **common(job, target, "reopen"),
                models=list(assets),
                source=str(target / (slug + ".blend")),
                frames=markers(scores),
                report=str(report),
                duration=sum(s["duration"] for s in scores),
                strips=sum(len(s["items"]) for s in scores),
                samples=str(folder),
            ),
            "reabrir",
        )
    from PIL import Image, ImageChops

    with (
        Image.open(folder / "portada.png") as actual,
        Image.open(job.output / (slug + "-poster.png")) as expected,
    ):
        require(
            actual.size == expected.size
            and not ImageChops.difference(actual.convert("RGB"), expected.convert("RGB")).getbbox(),
            "Portada distinta al abrir el editable",
        )
    return load(report)
