"""Generate pilot narration audio segments using Qwen3-TTS (vivian documentary)."""

from pathlib import Path
import subprocess
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

OUT_DIR = Path("/Users/yangqiuyu/Github/script-to-video/audio/pilot")
OUT_DIR.mkdir(parents=True, exist_ok=True)

MODEL_ID = "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit"
SPEAKER = "vivian"
INSTRUCT = (
    "温和克制的年轻中国女性旁白，语速平缓自然，像纪录片讲述者，"
    "带有一丝淡淡的共情与冷幽默留白。"
)

SEGMENTS = [
    ("pilot_n1.wav", "第二天，他照常背着电脑包来到办公室。"),
    ("pilot_n2.wav", "坐下以后，他从包里拿出一本《行政职业能力测验》。"),
    ("pilot_n3.wav", "然后走到前台："),
]


def main():
    print(f"Loading model: {MODEL_ID}")
    model = load_model(MODEL_ID)
    sr = getattr(model, "sample_rate", 24000)

    wavs = []
    for filename, text in SEGMENTS:
        results = list(
            model.generate_custom_voice(
                text=text,
                speaker=SPEAKER,
                language="Chinese",
                instruct=INSTRUCT,
            )
        )
        if not results:
            raise RuntimeError(f"Empty generation for {filename}")
        chunks = [np.asarray(r.audio, dtype=np.float32).reshape(-1) for r in results]
        waveform = np.concatenate(chunks) if len(chunks) > 1 else chunks[0]
        sr = int(getattr(results[0], "sample_rate", None) or sr)
        out_path = OUT_DIR / filename
        sf.write(str(out_path), waveform, sr)
        wavs.append(out_path)
        print(f"Saved {out_path} ({len(waveform) / sr:.3f}s)")

    # Concatenate with 0.35s pauses between narration lines
    silence_350ms = np.zeros(int(sr * 0.35), dtype=np.float32)
    combined = []
    for idx, p in enumerate(wavs):
        data, file_sr = sf.read(str(p), dtype="float32")
        combined.append(data.reshape(-1))
        if idx < len(wavs) - 1:
            combined.append(silence_350ms)
    full_path = OUT_DIR / "pilot_narration_full.wav"
    sf.write(str(full_path), np.concatenate(combined), sr)
    print(f"Saved {full_path}")

    # Probe exact durations via ffprobe
    for p in [*wavs, full_path]:
        dur = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(p),
            ],
            text=True,
        ).strip()
        print(f"FFPROBE {p.name}: {dur}s")


if __name__ == "__main__":
    main()
