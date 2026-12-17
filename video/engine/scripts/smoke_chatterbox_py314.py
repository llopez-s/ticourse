"""Small CPU-runtime check: no downloaded checkpoints or generated voices."""
from importlib import import_module
from io import BytesIO
from sys import version_info

import soundfile
import torch
import torchaudio


def main() -> None:
    if version_info[:2] != (3, 14):
        raise RuntimeError("Run this check in the Python 3.14 Chatterbox environment.")
    if torch.version.cuda is not None:
        raise RuntimeError("This check expects the CPU-only PyTorch wheel.")

    import_module("chatterbox.mtl_tts")
    import_module("faster_whisper")
    original = torch.tensor([0.0, 0.25, 0.0, -0.25]).repeat(500).unsqueeze(0)
    audio = torchaudio.functional.resample(original, 16000, 8000)
    if audio.shape != (1, 1000) or not torch.isfinite(audio).all():
        raise RuntimeError("Synthetic audio resampling returned invalid samples.")

    wav = BytesIO()
    soundfile.write(wav, audio.squeeze(0).numpy(), 8000, format="WAV")
    wav.seek(0)
    samples, sample_rate = soundfile.read(wav)
    if sample_rate != 8000 or len(samples) != 1000:
        raise RuntimeError("Synthetic WAV round-trip returned unexpected data.")
    print(f"CPU audio OK: Torch {torch.__version__}, TorchAudio {torchaudio.__version__}")


if __name__ == "__main__":
    main()
