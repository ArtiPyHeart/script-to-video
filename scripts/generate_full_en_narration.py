"""Generate all 11 English narration WAVs (Sohee) locally via mlx-audio Qwen3-TTS."""

from pathlib import Path
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

OUT_DIR = Path("/Users/yangqiuyu/Github/script-to-video/audio/narration_en")
OUT_DIR.mkdir(parents=True, exist_ok=True)

MODEL_CANDIDATES = [
    "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit",
    "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16",
]

INSTRUCT = (
    "Warm, articulate young female presenter speaking engaging, natural English "
    "like a polished university documentary."
)

SEGMENTS = [
    (
        "n01_s1_intro.wav",
        "Hi everyone. How could innovation policy help young people find jobs in China? Meet Jackie Ma.",
    ),
    (
        "n02_s2_985_mum.wav",
        "When Jackie got into one of China’s elite “985” universities to study automation, "
        "his mum shared the program description in the family chat. She highlighted “excellent career prospects.”",
    ),
    (
        "n03_s2_relatives.wav",
        "“Great choice!” “AI, robots… everyone’s going to need you!” his relatives said.",
    ),
    (
        "n04_s3_robotic_arm.wav",
        "Four years later, it looked like they were right. For his final project, Jackie had built and tested a robotic arm.",
    ),
    (
        "n05_s3_cancelled.wav",
        "A robotics company saw his video and invited him to interview for a role testing prototypes. "
        "The night before, they cancelled. The research funding hadn’t come through.",
    ),
    (
        "n06_s4a_job_fair.wav",
        "At a job fair, Jackie spotted a video of a robotic arm sorting parts.",
    ),
    (
        "n07_s4b_factory_intro.wav",
        "A few days later, Jackie went to another factory for an interview. "
        "The owner showed him the same model he’d seen in the video, still in its crate beside the old production line.",
    ),
    (
        "n08_s5_roommates.wav",
        "Jackie texted his old roommates. “I studied the right thing. "
        "All I needed was three years of work experience before graduation.”",
    ),
    (
        "n09_s6_morning_commute.wav",
        "Soon, Jackie was leaving home every morning with his laptop. His mum beamed.",
    ),
    (
        "n10_s7_pretend_office.wav",
        "He’d rented a desk at a “pretend-to-work” office. They offered him a monthly pass.",
    ),
    (
        "n11_s8_civil_service.wav",
        "A few weeks later, his dad suggested the civil service exam. "
        "The next morning, Jackie walked up to reception, exam prep book in hand.",
    ),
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


def main():
    _, model = load_custom_voice_model()
    total_dur = 0.0
    for fname, text in SEGMENTS:
        out_path = OUT_DIR / fname
        results = list(
            model.generate_custom_voice(
                text=text,
                speaker="sohee",
                language="English",
                instruct=INSTRUCT,
            )
        )
        if not results:
            raise RuntimeError(f"Empty generation result for {fname}")
        chunks = [np.asarray(r.audio, dtype=np.float32).reshape(-1) for r in results]
        waveform = np.concatenate(chunks) if len(chunks) > 1 else chunks[0]
        if len(waveform) == 0:
            raise RuntimeError(f"Zero-sample waveform generated for {fname}")
        sr = getattr(results[0], "sample_rate", None) or getattr(model, "sample_rate", 24000)
        sf.write(str(out_path), waveform, int(sr))
        dur = len(waveform) / sr
        total_dur += dur
        print(f"SAVED {fname} dur={dur:.2f}s sr={sr} samples={len(waveform)}")
    print(f"TOTAL_NARRATION_DUR={total_dur:.2f}s")


if __name__ == "__main__":
    main()
