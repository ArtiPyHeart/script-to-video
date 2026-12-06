# AI Short Film Production Lessons Learned (`docs/lessons.md`)

Captures measured per-second model pricing, toolchain pitfalls, audio/video separation rules, and prompt/engineering patterns verified directly during production.

---

## 1. Kling Video Model Cost vs. Quality Benchmarks

| Model & Resolution | `enable_audio` | Measured Rate | Visual & Performance Assessment | Recommended Use |
| :--- | :---: | :---: | :--- | :--- |
| `kling-video-v4_0` (`1080p`) | `true` | **`15.0` credits/sec** | Exceptional detail, but `15s = 225` credits strains budgets quickly | Reserved for high-budget hero finales only |
| **`kling-video-v4_0` (`720p`)** | **`true`** | **`10.0` credits/sec** | **Best value sweet spot**: sharp turn-taking lip-sync, natural gestures & micro-expressions; crisp for classroom projection | **Primary engine for all spoken-dialogue shots** |
| `kling-video-v4_0_flash` (`720p`) | `false` | **`6.0` credits/sec** | Simpler acting; mouth can open unintentionally on long spoken prompts — unsuitable for slapping external TTS dialogue on top | Ideal for mute narration B-roll & environment transitions |

### Key Kling Findings
- Even with `enable_audio="false"`, Kling's exported `.mp4` container still includes a silent `aac` audio stream. When producing **silent classroom cuts for live presenters**, `ffmpeg` must explicitly use `-map 0:v:0 -an`, verified afterward with `ffprobe` to ensure only `1` video stream remains.
- When binding Elements in `klingai:omni_ref_video`, `elements` must be serialized as a JSON array string (e.g., `[{"id":"328287420204216","bindName":"Xiaolin","type":"image"}]`), referenced in the prompt via `<<<id>>>`, alongside `image_1` for start keyframe anchoring. Both `v4_0` and `v4_0_flash` currently require `prefer_multi_shots="true"` — enforce single-shot continuity explicitly in prompt text when no cut is desired.

---

## 2. Audio/Video Separation Rule: Local TTS for Narration, Native Kling for Dialogue

1. **Why external TTS must NOT be pasted onto close-up talking characters**: Pilot tests proved that combining external `Qwen3-TTS` lines with `enable_audio="false"` character shots creates an uncanny mismatch in breath rhythm, room reverb, and lip timing.
2. **Locked Dual-Engine Voice Architecture**:
   - **Narration**: Local `mlx-audio` + `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit` (`speaker="sohee"`): free, consistent documentary cadence, instant zero-cost iteration when script wording changes (as demonstrated in v3).
   - **On-Screen Dialogue**: Any shot where characters speak uses `kling-video-v4_0` (`720p`, `enable_audio="true"`) to generate synchronized English voice + practical room acoustics natively, with exact turn timestamps, speaker descriptions, and "no subtitles / no BGM" constraints in the prompt.
   - **Multi-Version Export**: One locked edit timeline simultaneously produces subtitled master, clean audio master, silent clean & subtitled cuts (`-an`), `.srt`, and printable `.docx` rehearsal script.

---

## 3. Image Gen, Programmatic UI & Local `ffmpeg` Pitfalls

1. **Keyframe Image Model (`magpie-image`)**: `codex/gpt-image-2` at 2K timed out (>420s) on complex multi-reference scenes; switching to **`grok/grok-imagine-image-quality` (`2K`, `16:9`)** returned in ~16 seconds while preserving character likeness and wardrobe closely from `reference_images`.
2. **Local TTS Toolchain on macOS**: Community GGUF `Qwen3-TTS` models under Ollama do not support `/v1/audio/speech` (`does not support speech`); invoking `uv run --with mlx-audio --with soundfile --with numpy` with `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit` generates clean English narration WAVs in ~1–3 seconds per clip on Apple Silicon.
3. **Homebrew `ffmpeg 9.1` Lacks `libass` / `libfreetype`**: The local `ffmpeg` build omits `subtitles`, `ass`, and `drawtext` filters. Burned-in subtitles must be rendered via `Pillow` as transparent RGBA PNG strips (`/System/Library/Fonts/HelveticaNeue.ttc`) and composited via `ffmpeg` `overlay=0:0:enable='between(t,start,end)'` (with `-reinit_filter 0` — see item 6 below).
4. **Waveform-Aligned Subtitles for Native Dialogue**: Never guess spoken subtitle start/end times for Kling native dialogue. Export `16kHz` mono PCM, bucket RMS energy into `0.25s` bins, and derive `.srt` and PNG overlay timestamps from measured vocal windows (`<= 0.25s` accuracy).
5. **Zero-Hallucination Programmatic UI**: Chat threads, highlighted brochure screenshots, cancellation alerts, and opening title cards (`SH00`, `SH02-b`, `SH03`, `SH05-b`, `SH10`) are generated programmatically with Python `Pillow + ffmpeg` (`0` Kling credits, 100% crisp typography).
6. **Preventing `v4_0_flash` Camera Glitches & `ffmpeg 9.1` Concat/Overlay Traps**:
   - **Camera stability on `v4_0_flash`**: Because `prefer_multi_shots="true"` is mandatory, begin mute B-roll prompts with strong single-shot constraints (*"Single continuous camera shot, ultra-slow gentle push-in, zero jump cuts, zero sudden zoom, zero color flashes"*) and spot-check frames at **`0.1s`** (catching brief head color casts like `SH15-b` frames 1–3) and **`2s–3s`**.
   - **Split multi-location narration shots intentionally**: When a narration beat crosses locations (`SH15` moving from dining table to office reception), splitting into two cheap mute shots (`5s + 4s`) aligned to the narration clause pause costs the exact same credits (`54` credits) with far better spatial continuity than gambling on a single `9s` internal cut.
   - **`ffmpeg 9.1` Assembly & Subtitle Overlay Fixes**:
     1. `-filter_complex_script` was removed in `ffmpeg 9.1` -> pass `-filter_complex` inline.
     2. `loudnorm` upsamples audio internally to `192kHz` -> always chain `aresample=48000` afterward.
     3. Multi-track `adelay` + `amix` requires `normalize=0` (paired with `alimiter=limit=0.95`), otherwise 12+ inputs get attenuated by ~`-21 dB`.
     4. Pre-encode normalized clips to intermediate `.mkv` (`H.264 + pcm_s16le`) before `concat` to eliminate cumulative AAC frame-padding A/V drift.
     5. **Uniform `bt709` Colorspace Tagging + `-reinit_filter 0` (v3 Discovery)**: When mixing programmatic `Pillow -> libx264` UI clips (`SH00`, lacking SPS color tags -> `unknown`) with Kling live-action clips (`bt709`), passing a concatenated video into a multi-layer single-frame PNG `overlay` filtergraph causes `ffmpeg` to re-initialize the filtergraph at the first colorspace switch (`t=12.0s`), immediately placing all subsequent single-frame PNG inputs (`sub_05`..`sub_42`) at EOF and **silently dropping every subtitle after `SH00`**. Fix: apply `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv` to **every** clip during per-clip normalization AND pass `-reinit_filter 0` before the main video input during subtitle overlay encoding.
