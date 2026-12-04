"""Generate 3 Chinese female narrator auditions using Qwen3-TTS via mlx-audio."""

from pathlib import Path
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

OUT_DIR = Path("/Users/yangqiuyu/Github/script-to-video/audio/auditions")
OUT_DIR.mkdir(parents=True, exist_ok=True)

TEST_TEXT = (
    "小林高考考得不错，进了一所985大学，学自动化。"
    "在那里，他每天投简历、改作品集，偶尔跟旁边的人互相练面试。"
    "办公室有了，同事有了，早晚高峰也赶上了。就是工资还没有。"
)

MODEL_CANDIDATES = [
    "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit",
    "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16",
]


def load_custom_voice_model():
    last_err = None
    for model_id in MODEL_CANDIDATES:
        try:
            print(f"Loading model: {model_id}")
            model = load_model(model_id)
            print(f"Loaded model: {model_id}")
            return model_id, model
        except Exception as err:
            print(f"Failed to load {model_id}: {err}")
            last_err = err
    raise RuntimeError(f"Could not load any Qwen3-TTS CustomVoice model: {last_err}")


def pick_speakers(model):
    supported = []
    if hasattr(model, "get_supported_speakers"):
        try:
            supported = list(model.get_supported_speakers() or [])
        except Exception:
            supported = []
    if not supported and hasattr(model, "config"):
        spk_map = getattr(model.config, "spk_id", None) or getattr(model.config, "speaker_id", None)
        if isinstance(spk_map, dict):
            supported = list(spk_map.keys())
    print("Supported speakers:", supported)

    # Prefer Vivian and Serena (case-insensitive match), otherwise fall back gracefully
    by_lower = {s.lower(): s for s in supported}
    spk1 = by_lower.get("vivian", supported[0] if supported else "Vivian")
    spk2 = by_lower.get("serena", supported[1] if len(supported) > 1 else spk1)
    return spk1, spk2


def synth_to_wav(model, out_path: Path, speaker: str, instruct: str):
    results = list(
        model.generate_custom_voice(
            text=TEST_TEXT,
            speaker=speaker,
            language="Chinese",
            instruct=instruct,
        )
    )
    if not results:
        raise RuntimeError(f"Empty generation result for {out_path.name}")

    chunks = [np.asarray(r.audio, dtype=np.float32).reshape(-1) for r in results]
    waveform = np.concatenate(chunks) if len(chunks) > 1 else chunks[0]
    sr = getattr(results[0], "sample_rate", None) or getattr(model, "sample_rate", 24000)
    sf.write(str(out_path), waveform, int(sr))
    print(f"Saved {out_path} (speaker={speaker}, sr={sr}, samples={len(waveform)}, dur={len(waveform)/sr:.2f}s)")


def main():
    _, model = load_custom_voice_model()
    spk_vivian, spk_serena = pick_speakers(model)

    cases = [
        (
            OUT_DIR / "qwen3_1_vivian_documentary.wav",
            spk_vivian,
            "温和克制的年轻中国女性旁白，语速平缓自然，像纪录片讲述者，带有一丝淡淡的共情与冷幽默留白。",
        ),
        (
            OUT_DIR / "qwen3_2_serena_calm.wav",
            spk_serena,
            "沉静柔和的年轻女声讲故事，口语化自然呼吸感，不带播音腔，最后一句略带轻轻的无奈停顿。",
        ),
        (
            OUT_DIR / "qwen3_3_vivian_storytelling.wav",
            spk_vivian,
            "自然亲切、像朋友聊天一样娓娓道来的年轻中国女声，语气温柔真诚，节奏从容，略带一丝轻讽刺的幽默感。",
        ),
    ]

    for out_path, speaker, instruct in cases:
        synth_to_wav(model, out_path, speaker, instruct)


if __name__ == "__main__":
    main()
