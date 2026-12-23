"""Entry point for the local studio. The Node launcher owns the heavy-job lock."""

import json
import sys
import traceback
from pathlib import Path
from cache import atomic, require
from resources import Job, Paused, run


def doctor(job):
    import onnxruntime as rt
    from importlib.metadata import version
    import shutil

    report = {
        **job.initial,
        "threads": job.threads,
        "providers": rt.get_available_providers(),
        "versions": {
            m: version(m)
            for m in [
                "numpy",
                "scipy",
                "soundfile",
                "Pillow",
                "tokenizers",
                "psutil",
                "onnxruntime",
                "faster-whisper",
                "pyloudnorm",
                "fonttools",
            ]
        },
    }
    for name in ("ffmpeg", "ffprobe", "blender"):
        tool = job.tools[name]
        require(shutil.which(tool), "Falta " + name)
        report[name] = (
            run([tool, "--version" if name == "blender" else "-version"], capture=True)
            .decode()
            .splitlines()[0]
        )
    for name, file in [
        ("asr", "model.bin"),
        ("models", "base-1.7B/cpu_int8/talker.onnx"),
        ("models", "qwen/decoder_12hz_fp32.onnx"),
        ("profile", "referencia.npy"),
    ]:
        require((Path(job.tools[name]) / file).is_file(), "Falta " + file)
    cmd = "import bpy; p=bpy.context.preferences.addons['cycles'].preferences; p.refresh_devices();print('CYCLES',[(d.name,d.type) for d in p.devices])"
    job.reserve(850)
    out = run(
        [
            job.tools["blender"],
            "-b",
            "--factory-startup",
            "-t",
            2,
            "--python-exit-code",
            1,
            "--python-expr",
            cmd,
        ],
        capture=True,
    )
    report["cycles"] = next(s for s in out.decode().splitlines() if s.startswith("CYCLES"))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    atomic(job.home / "equipo.json", report)


def main():
    job = Job(json.load(sys.stdin))
    try:
        if job.phase == "doctor":
            doctor(job)
        else:
            job.checkpoint()
            atomic(job.home / "plan.json", job.cfg)
            if job.phase != "preparar":
                from pipeline import produce

                produce(job)
        job.finish("complete")
    except (Paused, KeyboardInterrupt) as e:
        # Every pause blocks the next phases until `reanudar`, also one that nobody asked for: otherwise
        # another phase would replace the stored request and there would be nothing left to resume.
        if job.phase != "doctor" and not job.pause.exists():
            atomic(job.pause, {"cause": str(e)})
        job.finish("paused", str(e))
        print("En pausa.", str(e).rstrip(".") + ".", "Vuelve a ejecutar con reanudar.")
        return 75
    except Exception as e:
        job.finish("failed", str(e))
        traceback.print_exc()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
