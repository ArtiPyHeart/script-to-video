# GLA 1011 AV Presentation — *“Meet Jackie Ma”*

This repository contains the production scripts, visual assets, timed subtitles, and rehearsal script for the **GLA 1011 China Group** audiovisual short film (**02:27.3 / 147.3 seconds**, **1280×720**, **24 fps**), exploring how innovation policy can create genuine graduate employment in China.

> **Note for Group Members:** Audio (`.wav`) and video (`.mp4`) files are excluded from Git (`.gitignore`) and kept locally on disk to keep the repository lightweight. All scripts, character/scene keyframes, documentation, `.srt` subtitles, and the printable Word rehearsal script are tracked here.

---

## 1. Classroom & Rehearsal Deliverables ([`output/`](output/))

| Deliverable | Purpose | Notes |
| :--- | :--- | :--- |
| **[GLA_1011_Rehearsal_Script_and_Timeline.docx](output/GLA_1011_Rehearsal_Script_and_Timeline.docx)** | **Printable Group Rehearsal Script** | 100% English A4 print layout with **Chiara / Zimo / Qingyi / Qianrong** role assignments, exact timecodes (Part 1 film `00:00.0 – 02:27.3`), and Part 2 Policy Options speech (Slides 3–5). Tracked in Git. |
| `output/final_silent_subtitled.mp4` | **Live Rehearsal Video (Silent + Cues)** | Zero audio streams (`-an`). Plays on-screen English subtitles as visual pacing cues for live classroom voiceover. |
| `output/final_silent_clean.mp4` | **Live Performance Video (Silent, Clean)** | Zero audio streams (`-an`), zero burned-in subtitles — ideal once the group is off-book. |
| `output/final_en_subtitled.mp4` | **Full AI English Film (Subtitled)** | Complete AI voiceover (`Sohee` narration + Kling native character dialogue) with waveform-synced burned-in English subtitles. Great as a timing reference or backup video. |
| `output/final_en_clean.mp4` | **Full AI English Master (Clean Audio)** | Complete audio mix without burned-in subtitles. |
| **[subtitles/final_en.srt](subtitles/final_en.srt)** | **External SRT Subtitle Track** | `42` waveform-aligned English subtitle cues matching the `02:27.3` final edit. Tracked in Git. |

---

## 2. How This Film Was Made (Production Workflow)

To keep the characters, environments, lighting, and spoken pacing cohesive across 16 shots while staying within tight generation budgets and ensuring zero garbled on-screen text, the film was built in **six gated stages**:

1. **Story & Treatment Alignment** — Locked visual realism (naturalistic 35mm documentary feel across Chinese university, home, factory, and modern coworking settings), `16:9` widescreen framing, and a clean bottom 15% safe zone reserved for subtitles.
2. **Character & Location Asset Bible ([`assets/`](assets/))** — Generated unified reference portraits for **Jackie** (`char_xiaolin_s1_front.png`, `char_xiaolin_s2_daily.png`), **Mum** (`char_mom.png`), **Dad** (`char_dad.png`), core locations (`loc_dining_room.png`, `loc_fake_office.png`), and the civil service exam book prop (`prop_xingce_book.png`). Core characters were registered as reusable **Kling Element** subjects so faces and outfits stayed consistent across every shot.
3. **Audio-First Script & Pacing (`v3`)** — Split spoken lines cleanly into **Narrator segments (`N01–N11`)** and **Native Dialogue scenes (`SH07`, `SH09`, `SH12`, `SH14`, `SH16`)**. Narration tracks were synthesized locally first and measured via `ffprobe` / waveform silence detection so visual cut points land naturally inside breath pauses.
4. **Shot Keyframes & Programmatic UI Motion Graphics** — Generated `2K` (`2816×1584`) opening frames for every live-action shot ([`shots/keyframes/`](shots/keyframes/)). Rather than trusting video AI to spell English chat messages cleanly, all text-heavy screens—the **Opening Title Card** (`SH00`), **Family WeChat Card & Red-Circle Highlight** (`SH02-b`), **Relatives Group Chat** (`SH03`), **HR Cancellation Notice** (`SH05-b`), and **Dorm Chat** (`SH10`)—were rendered pixel-perfectly in Python with `Pillow` + `ffmpeg`.
5. **Video Generation & Shot-by-Shot Quality Control** — Generated B-roll clips cleanly with muted prompts and multi-turn dialogue shots with native lip-synced speech. Every clip was inspected frame-by-frame (catching and re-shooting a mid-clip zoom jump in `SH05-a` and trimming `0.20s` off a color-shifted start in `SH15-b`).
6. **Final Assembly, Audio Mixing & Dual Export ([build_final_deliverables.py](scripts/build_final_deliverables.py))** — All 20 normalized video blocks (`1280×720`, `24 fps`, uniform `bt709` color space) were concatenated frame-accurately. Ambient/hallucinated B-roll audio was stripped, narration and dialogue tracks were loudness-normalized (`-16 LUFS`, peak `-1.0 dB`), English subtitles were rendered via transparent RGBA PNG overlays, and both English-audio and silent (`-an`) versions were exported and verified.

---

## 3. AI Models & Engineering Tools Used

| Component | Model / Tool | Role in This Film |
| :--- | :--- | :--- |
| **Keyframes & Character Consistency Images** | **Grok Imagine Image Quality** (`grok/grok-imagine-image-quality`, `2K` `16:9`) | Generated unified-lighting character sheets, locations, props, and opening frames anchored to `assets/` references. |
| **Speaking Dialogue Shots (`SH07`, `SH09`, `SH12`, `SH14`, `SH16`)** | **Kling Video 4.0** (`kling-video-v4_0`, `720p`, native audio on) + **Kling Elements** | Produced multi-turn lip-synced English conversations (e.g., the 4-turn dinner table twist in `SH12`) directly in-model for natural facial expressions and room ambience. |
| **Silent Narrative B-Roll (`SH01–SH08`, `SH11–SH15-b`)** | **Kling Video 4.0 Flash** (`kling-video-v4_0_flash`, `720p`) + **Kling Elements** | Generated continuous single-shot movement behind narration (campus walk, robotic arm lab test, factory aisle walkthrough, morning departure, desk work). Default flash audio tracks were stripped in Stage 6. |
| **English Documentary Narration (`N01–N11`)** | **Qwen3-TTS 1.7B CustomVoice (`Sohee`)** via local **`mlx-audio`** | Ran locally on Apple Silicon (`0` cloud credits) to produce consistent, warm English voiceover tracks with natural documentary pacing. |
| **Title Card, WeChat UIs & Subtitles** | **Python (`Pillow` + `python-docx`)** | Rendered typographically crisp motion graphics (`build_title_card.py`, `build_ui_animations.py`), anti-aliased bottom-safe subtitle PNG overlays, and the printable group `.docx` script (`build_rehearsal_docx.py`). |
| **Assembly, Mixing & Verification** | **`ffmpeg` / `ffprobe`** | Performed `bt709` color alignment, `loudnorm` audio leveling, `amix` + `alimiter` mastering, `-an` audio stripping for live classroom files, and duration/loudness QA. |

---

## 4. Repository Layout

- [`scripts/`](scripts/) — Final production script ([source-script-v3.md](scripts/source-script-v3.md)), full assembly pipeline ([build_final_deliverables.py](scripts/build_final_deliverables.py)), opening title card generator ([build_title_card.py](scripts/build_title_card.py)), WeChat/notice UI generator ([build_ui_animations.py](scripts/build_ui_animations.py)), local TTS narration generator ([generate_full_en_narration.py](scripts/generate_full_en_narration.py)), and Word rehearsal script builder ([build_rehearsal_docx.py](scripts/build_rehearsal_docx.py)).
- [`assets/`](assets/) — Character portraits, location plates, and exam book prop reference images (`0.5–2.4 MB` PNGs).
- [`shots/keyframes/`](shots/keyframes/) — All `15` finalized `2K` opening keyframes (`16:9`).
- [`subtitles/`](subtitles/) — Waveform-aligned [final_en.srt](subtitles/final_en.srt).
- [`output/`](output/) — Final printable [GLA_1011_Rehearsal_Script_and_Timeline.docx](output/GLA_1011_Rehearsal_Script_and_Timeline.docx) (tracked) plus the 4 local `.mp4` video deliverables (`final_*.mp4`).
- [`docs/`](docs/) — Detailed internal production records (treatment, asset bible, storyboard timeline, QC log, and lessons learned).
