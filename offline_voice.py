"""Offline Gujarati voice for MAKS AI Saathi: Tiny Voca Indic 30M (runs on CPU, no internet after first download).

Model: RL10x/tiny-voca-indic-30m on Hugging Face. Weights CC BY 4.0 (voice data: AI4Bharat Rasa),
code Apache-2.0 (based on n4ze3m/tiny-voca). Phonemes via eSpeak NG (espeakng-loader).

  python offline_voice.py            # download (first time) + make test.wav
"""
import os
import re
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_DIR = HERE / "tiny_voca_indic"
REPO = "RL10x/tiny-voca-indic-30m"
CKPT = MODEL_DIR / "models" / "tiny_voca_indic_30m.pt"
PATTERNS = ["tiny_voca/*", "indic_text/*", "models/config.json",
            "models/tiny_voca_indic_30m.pt", "LICENSE", "NOTICE"]

_model = None
_lock = threading.Lock()


def download():
    """Download code + weights (about 120 MB) once into tiny_voca_indic/."""
    if CKPT.exists() and CKPT.stat().st_size > 1_000_000:
        return
    from huggingface_hub import snapshot_download
    print("Offline voice model download thay chhe (120 MB, ek j vaar)...")
    snapshot_download(REPO, local_dir=str(MODEL_DIR), allow_patterns=PATTERNS)


def is_ready():
    try:
        import torch, soundfile, phonemizer, espeakng_loader  # noqa: F401
    except Exception:
        return False
    return CKPT.exists() and CKPT.stat().st_size > 1_000_000


def _load():
    global _model
    if _model is None:
        download()
        os.environ["TINY_VOCA_FRONTEND"] = "m22"
        if str(MODEL_DIR) not in sys.path:
            sys.path.insert(0, str(MODEL_DIR))
        import torch
        torch.set_num_threads(max(1, (os.cpu_count() or 4)))
        from tiny_voca.infer import load_model
        _model = load_model(CKPT, "cpu")
    return _model


def speak_gu(text, style="neutral", speed=1.0):
    """Gujarati text -> WAV path. Raises on failure (caller falls back to gTTS)."""
    clean = re.sub(r"[*_#`>|]", " ", text).replace("(ઓફલાઇન મોડ)", "")
    clean = re.sub(r"\s+", " ", clean).strip()[:1500]
    if not clean:
        return None
    with _lock:
        model = _load()
        import soundfile as sf
        from tiny_voca.infer import limit_peak, speak_text
        wave, _ = speak_text(model, clean, "gu_f", speed=speed, peak=None, style=style)
        wave = limit_peak(wave)
        path = tempfile.NamedTemporaryFile(delete=False, suffix=".wav").name
        sf.write(path, wave.numpy(), model.config.sample_rate, subtype="PCM_16")
    return path


if __name__ == "__main__":
    import shutil
    import time
    t = time.time()
    p = speak_gu("નમસ્તે! હું MAKS AI સાથી છું. હવે હું ઇન્ટરનેટ વગર પણ ગુજરાતીમાં બોલી શકું છું.")
    out = HERE / "test_voice.wav"
    shutil.copy(p, out)
    print(f"OK: {out}  ({time.time() - t:.1f} s)")
