# Stage 3: Audio-Driven Storyboard, Exact Timeline & Dual-Account Kling Budget (Gate 3 — Updated for v3 Final Cut)

> **v3 Final Cut Delta Summary (`2026-12-07`)**:
> Following group review of the rehearsal script (`GLA1011-China Group.docx`), the approved script evolved from **v2 (`02:16.49`, 19 clips, 37 subtitles)** to **v3 ([source-script-v3.md](../scripts/source-script-v3.md))**:
> - **Added `SH00` Opening Title Card** ([build_title_card.py](../scripts/build_title_card.py) -> `ui/ui_sh00_title_card.mp4`, `12.00s`, `0` Kling credits) for live group introduction + group member names (**Chiara, Zimo, Qingyi, Qianrong**).
> - **Regenerated 4 Narration Clips** (`N01` `6.00s -> 15.36s`, `N04` `7.52s -> 8.32s`, `N05` `10.88s -> 12.24s`, `N09` `5.68s -> 3.84s`) using local `Qwen3-TTS Sohee` (`0` Kling credits).
> - **Adjusted B-roll Pacing & Split `SH15`** into `SH15-a` (`5.042s`) + `SH15-b` (`4.220s`, trimmed `ss=0.20s` at `1.10x`), keeping all existing Kling video clips (`0` additional Kling credits spent).
> - **Final v3 Timeline**: **`02:27.34` (`147.339s`)**, **20 assembled clips**, **`42` English subtitles** ([final_en.srt](../subtitles/final_en.srt)).
>
> Below are both the **v3 Final Production Timeline (Section 1)** and the **Stage 3 v2 Production & Kling Budget Baseline (Sections 2–5)** used during Gate 3–5 video generation.

---

## 1. v3 Final Narration & 20-Clip Assembled Timeline (`02:27.34` / `147.339s`)

### 1.1 Final Narration Audio Manifest (`audio/narration_en/` — `Qwen3-TTS Sohee`, `0` Kling Credits)

| Audio ID | File | Scene | Actual Duration | Spoken Text (v3 Final) |
| :--- | :--- | :---: | :---: | :--- |
| `N01` | [n01_s1_intro.wav](../audio/narration_en/n01_s1_intro.wav) | Intro + S1 | `15.36s` | Hello everyone! Before we start, we'd like to share a short video we made. It shows what happens when policies look great on paper, but don't work in the real world. Meet Jackie Ma. |
| `N02` | [n02_s2_985_mum.wav](../audio/narration_en/n02_s2_985_mum.wav) | S2 | `13.52s` | When Jackie got into one of China's elite "985" universities to study automation, his mum shared the program description in the family chat. She highlighted "excellent career prospects." |
| `N03` | [n03_s2_relatives.wav](../audio/narration_en/n03_s2_relatives.wav) | S2 | `6.08s` | "Great choice!" "AI, robots... everyone's going to need you!" his relatives said. |
| `N04` | [n04_s3_robotic_arm.wav](../audio/narration_en/n04_s3_robotic_arm.wav) | S3 | `8.32s` | Four years later, it looked like they were right. For his final project, Jackie built and tested an industrial robotic arm. |
| `N05` | [n05_s3_cancelled.wav](../audio/narration_en/n05_s3_cancelled.wav) | S3 | `12.24s` | A robotics company saw his video and invited him to interview for a role testing their prototypes. The night before, they cancelled. Their research funding hadn't come through. |
| `N06` | [n06_s4a_job_fair.wav](../audio/narration_en/n06_s4a_job_fair.wav) | S4A | `4.56s` | At a job fair, Jackie spotted a video of a robotic arm sorting parts. |
| `N07` | [n07_s4b_factory_intro.wav](../audio/narration_en/n07_s4b_factory_intro.wav) | S4B | `11.36s` | A few days later, Jackie went to another factory for an interview. The owner showed him the same model he'd seen in the video, still in its crate beside the old production line. |
| `N08` | [n08_s5_roommates.wav](../audio/narration_en/n08_s5_roommates.wav) | S5 | `9.60s` | Jackie texted his old roommates. "I studied the right thing. All I needed was three years of work experience before graduation." |
| `N09` | [n09_s6_morning_commute.wav](../audio/narration_en/n09_s6_morning_commute.wav) | S6 | `3.84s` | Jackie started leaving home every morning with his laptop. His mum beamed. |
| `N10` | [n10_s7_pretend_office.wav](../audio/narration_en/n10_s7_pretend_office.wav) | S7 | `5.52s` | He'd rented a desk at a "pretend-to-work" office. They offered him a monthly pass. |
| `N11` | [n11_s8_civil_service.wav](../audio/narration_en/n11_s8_civil_service.wav) | S8 | `7.84s` | A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand. |

### 1.2 Exact 20-Clip Assembled Timeline (v3)

| Clip # | Shot ID | Timecode (v3) | Cut Duration | Assembly Parameters | Audio Layer |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | `SH00` | `00:00.00 – 00:12.00` | `12.000s` | `ui_sh00_title_card.mp4` (`1.00x`, Pillow + ffmpeg UI) | `N01` (`0.60s–11.8s+`, bridging into `SH01`) |
| 2 | `SH01` | `00:12.00 – 00:17.50` | `5.500s` | `sh01_campus_intro_raw.mp4` (`trim end=5.5s`) | `N01` tail (`12.00s–15.96s`) |
| 3 | `SH02-a` | `00:17.50 – 00:23.50` | `6.000s` | `sh02a_admission_dining_raw.mp4` (`1.00x`) | `N02` (`18.00s–31.52s`, spanning `SH02-a/b`) |
| 4 | `SH02-b` | `00:23.50 – 00:32.00` | `8.500s` | `ui_sh02b_family_highlight.mp4` (`1.00x`) | `N02` tail + subtle notification UI SFX |
| 5 | `SH03` | `00:32.00 – 00:39.00` | `7.000s` | `ui_sh03_relatives_chat.mp4` (`1.00x`) | `N03` (`32.45s–38.53s`) + UI SFX |
| 6 | `SH04` | `00:39.00 – 00:48.00` | `9.000s` | `sh04_lab_robotic_arm_raw.mp4` (`trim end=9.0s`) | `N04` (`39.35s–47.67s`) |
| 7 | `SH05-a` | `00:48.00 – 00:54.85` | `6.850s` | `sh05a_night_desk_v2_raw.mp4` (`1.14x` gentle slow-mo) | `N05` (`48.35s–60.59s`, spanning `SH05-a/b`) |
| 8 | `SH05-b` | `00:54.85 – 01:01.35` | `6.500s` | `ui_sh05b_hr_cancel.mp4` (`+0.50s tpad` tail) | `N05` tail + UI SFX |
| 9 | `SH06` | `01:01.35 – 01:06.85` | `5.500s` | `sh06_jobfair_screen_raw.mp4` (`trim end=5.5s`) | `N06` (`61.80s–66.36s`) |
| 10 | `SH07` | `01:06.85 – 01:14.89` | `8.042s` | `sh07_jobfair_booth_raw.mp4` (`enable_audio=true`) | Kling native English dialogue (Jackie + Recruiter) |
| 11 | `SH08` | `01:14.89 – 01:27.14` | `12.250s` | `sh08_factory_walkin_raw.mp4` (`1.22x` smooth slow-mo) | `N07` (`75.40s–86.76s`) |
| 12 | `SH09` | `01:27.14 – 01:35.18` | `8.042s` | `pilot_s4_v2_8s_raw.mp4` (`enable_audio=true`) | Kling native English dialogue (Owner + Jackie) |
| 13 | `SH10` | `01:35.18 – 01:45.68` | `10.500s` | `ui_sh10_dorm_chat.mp4` (`1.00x`) | `N08` (`95.65s–105.25s`) + typing/send UI SFX |
| 14 | `SH11` | `01:45.68 – 01:50.68` | `5.000s` | `sh11_morning_departure_raw.mp4` (`trim end=5.0s`) | `N09` (`106.20s–110.04s`) |
| 15 | `SH12` | `01:50.68 – 02:00.73` | `10.042s` | `sh12_dining_table_twist_raw.mp4` (`enable_audio=true`) | Kling native English dialogue (Mum & Jackie, 4 turns) |
| 16 | `SH13` | `02:00.73 – 02:07.23` | `6.500s` | `sh13_fake_office_desk_raw.mp4` (`trim end=6.5s`) | `N10` (`121.20s–126.72s`) |
| 17 | `SH14` | `02:07.23 – 02:12.27` | `5.042s` | `sh14_reception_daypass_raw.mp4` (`enable_audio=true`) | Kling native English dialogue (Jackie: *"Just one day..."*) |
| 18 | `SH15-a` | `02:12.27 – 02:17.31` | `5.042s` | `sh15a_dad_exam_book_raw.mp4` (`1.00x`) | `N11` (`132.75s–140.59s`, spanning `SH15-a/b`) |
| 19 | `SH15-b` | `02:17.31 – 02:21.53` | `4.220s` | `sh15b_walk_to_reception_raw.mp4` (`ss=0.20s`, `1.10x`) | `N11` tail |
| 20 | `SH16` | `02:21.53 – 02:27.34` | `6.642s` | `sh16_reception_monthly_raw.mp4` (`+1.60s tpad`, `1.20s` fade) | Kling native English dialogue (*"How much is the monthly pass?"*) + fade out |

---

## 2. Stage 3 Baseline Route & Design Spec (Originally Scoped for v2)

- **v2 Baseline Script**: [scripts/source-script-v2.md](../scripts/source-script-v2.md) (21 paragraphs, 296 words, 8 scenes / 16 narrative shots)
- **Production Pipeline (Full Kling `720p` Live-Action + Zero-Artifact Programmatic UI)**:
  - **Narration (`N01`–`N11`)**: Generated locally via `mlx-audio` + `Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit` (`speaker="sohee"`, `0` Kling credits). Original v2 total speech duration was `88.56s`; v3 updated total is `88.24s` across the same 11 segments.
  - **Dialogue Shots (`SH07` / `SH09` / `SH12` / `SH14` / `SH16`)**: Unified on flagship **`kling-video-v4_0` (`720p`, `16:9`, `enable_audio="true"`)** for synchronized English dialogue & room acoustics (measured rate **`10.0` credits/sec**).
  - **Non-Dialogue Narrative B-roll (`SH01`, `SH02-a`, `SH04`, `SH05-a`, `SH06`, `SH08`, `SH11`, `SH13`, `SH15-a`, `SH15-b`)**: Generated via **Kling `720p` (`kling-video-v4_0_flash`, `enable_audio="false"`, measured rate `6.0` credits/sec)** with strict single-shot motion prompts and closed-mouth direction.
  - **Text-Heavy UI & Chat Sequences (`SH00`, `SH02-b`, `SH03`, `SH05-b`, `SH10`)**: Built cleanly with Python `Pillow + ffmpeg` (`0` credits), guaranteeing 100% crisp typography with zero AI garbling.

---

## 3. Original Shot-by-Shot Design & Subtitle Matrix (Gate 3 Reference)

> **Note**: In Stage 5 execution, `SH15` (`9s` budget) was split along the natural sentence pause in `N11` into **`SH15-a` (`5s` dining table)** + **`SH15-b` (`4s` reception walk)** (`30 + 24 = 54` credits total — identical budget, much cleaner spatial continuity).

| Shot ID | Planned Cut (v2) | Audio Layer | Visual Action & Camera Blocking | Generation Engine (Kling Secs) | Locked English Dialogue / Narration Line |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **SH01** | `7.00s` | Narration `N01` | Sunlit 985 university campus tree-lined walkway; Jackie walks smoothly wearing black backpack, gentle pan and hold on confident smile. | `Kling v4_0_flash 720p` mute (`7s`) | *v2*: Hi everyone. How could innovation policy help young people find jobs in China? Meet Jackie Ma.<br>*v3*: See Section 1.1 above. |
| **SH02** | `14.50s` | Narration `N02` | Two-part cut: `SH02-a` (`6s`) red 985 admission letter on apartment dining table as Mum snaps a joyful phone photo; `SH02-b` (`8.5s`) programmatic WeChat UI showing Mum highlighting **"excellent career prospects"**. | `SH02-a`: `Kling 720p` (`6s`)<br>`SH02-b`: Programmatic UI (`0` credits) | When Jackie got into one of China's elite "985" universities to study automation, his mum shared the program description in the family chat. She highlighted "excellent career prospects." |
| **SH03** | `7.00s` | Narration `N03` | Family WeChat group message cascade with animated red thumbs-ups and authentic chime SFX. | Programmatic UI (`0` credits) | "Great choice!" "AI, robots... everyone's going to need you!" his relatives said. |
| **SH04** | `8.50s` | Narration `N04` | Engineering university lab: orange-and-black 6-axis industrial robotic arm grips and rotates test part; Jackie observes closely holding tablet. | `Kling v4_0_flash 720p` mute (`9s`) | *v2*: Four years later, it looked like they were right. For his final project, Jackie had built and tested a robotic arm.<br>*v3*: ...Jackie built and tested an industrial robotic arm. |
| **SH05** | `12.00s` | Narration `N05` | Two-part cut: `SH05-a` (`6s`) dim desk lamp late at night as Jackie preps notes for interview; `SH05-b` (`6s`) programmatic phone email/chat notification cancelling the interview due to R&D funding. | `SH05-a`: `Kling 720p` (`6s`)<br>`SH05-b`: Programmatic UI (`0` credits) | *v2*: A robotics company saw his video and invited him to interview for a role testing prototypes. The night before, they cancelled. The research funding hadn't come through.<br>*v3*: ...testing their prototypes... Their research funding hadn't come through. |
| **SH06** | `5.50s` | Narration `N06` | Crowded job-fair floor: Jackie spots an exhibition booth screen looping a robotic arm sorting parts; eyes brighten with recognition. | `Kling v4_0_flash 720p` mute (`6s`) | At a job fair, Jackie spotted a video of a robotic arm sorting parts. |
| **SH07** | `8.00s` | Kling Native Dialogue | Medium two-shot at booth: Jackie gestures eagerly at screen; recruiter in dark blazer smiles awkwardly and shakes head slightly. | **`Kling v4_0 720p` audio (`8s`)** | Jackie: "I tested one of those at university! Is that your factory?"<br>Recruiter: "That's the supplier's demo. We're still saving up for one." |
| **SH08** | `12.50s` | Narration `N07` | Hometown factory workshop: factory owner leads Jackie past legacy conveyor line toward an open wooden crate holding an unused orange-black robotic arm. | `Kling v4_0_flash 720p` mute (`10s`) | A few days later, Jackie went to another factory for an interview. The owner showed him the same model he'd seen in the video, still in its crate beside the old production line. |
| **SH09** | `8.04s` | Kling Native Dialogue | **Approved Pilot Reused**: beside the wooden crate, owner asks if Jackie can set up the line; Jackie asks for training; owner turns him down politely. | **Reused [pilot_s4_v2_8s_raw.mp4](../shots/videos/pilot_s4_v2_8s_raw.mp4) (`0` extra credits)** | Owner: "Can you set up our production line?" / Jackie: "With some training." / Owner: "We need someone who can do it already." |
| **SH10** | `10.50s` | Narration `N08` | Night dorm/bedroom WeChat group animation: Jackie types out the ironic lament about needing three years' experience prior to graduation. | Programmatic UI (`0` credits) | Jackie texted his old roommates. "I studied the right thing. All I needed was three years of work experience before graduation." |
| **SH11** | `6.50s` (v3 `5.00s`) | Narration `N09` | Apartment doorway/dining room morning: Jackie picks up laptop bag and heads out cleanly while Mum beams warmly from behind. | `Kling v4_0_flash 720p` mute (`7s`) | *v2*: Soon, Jackie was leaving home every morning with his laptop. His mum beamed.<br>*v3*: Jackie started leaving home every morning with his laptop. His mum beamed. |
| **SH12** | `10.00s` | Kling Native Dialogue | **Comedic Climax** — Warm dining table 2-shot: 4-turn ping-pong between Mum & Jackie on "thirty yuan a day" reveal. | **`Kling v4_0 720p` audio (`10s`)** | Mum: "How much do you make?" / Jackie: "Thirty yuan a day." / Mum: "That's all they pay you?" / Jackie: "No. That's what I pay them." |
| **SH13** | `6.50s` | Narration `N10` | Minimalist cool-white "pretend-to-work" shared office: young adults typing at shared desks, camera glides slowly from Jackie toward reception. | `Kling v4_0_flash 720p` mute (`7s`) | He'd rented a desk at a "pretend-to-work" office. They offered him a monthly pass. |
| **SH14** | `5.00s` | Kling Native Dialogue | Reception medium close-up: receptionist presents monthly form; Jackie holds phone to scan daily pass with earnest optimism. | **`Kling v4_0 720p` audio (`5s`)** | Jackie: "Just one day. I might find a job tomorrow." |
| **SH15** | `9.00s` | Narration `N11` | Executed as two exact keyframes/clips: `SH15-a` (`5s`) Dad pushes civil service prep book across dining table; `SH15-b` (`4s`) Jackie walks toward office reception carrying the book. | `Kling v4_0_flash 720p` mute (`5s + 4s`) | A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand. |
| **SH16** | `6.50s` (v3 `6.64s`) | Kling Native Dialogue + Freeze | **Closing Mic-Drop**: Reception counter close-up — Jackie sets thick prep book on counter and asks calmly, *"How much is the monthly pass?"*, followed by `tpad` hold + fade to black. | **`Kling v4_0 720p` audio (`5s`)** + freeze fade | Jackie: "How much is the monthly pass?" |

---

## 4. Dual-Account Kling Credit Budget Plan (Baseline)

### 4.1 Planned Consumption by Category
- **Category A — Live-Action English Dialogue (`4` new clips · `28s` total)**: `kling-video-v4_0` (`720p`, `enable_audio="true"`, `10.0` credits/sec):
  - `SH07` (`8s` · `80`) + `SH09` (reused pilot · `0`) + `SH12` (`10s` · `100`) + `SH14` (`5s` · `50`) + `SH16` (`5s` · `50`) = **`280.0` credits**.
- **Category B — Mute Narrative B-roll (`10` clips · `67s` base)**: `SH01 (7s)` + `SH02-a (6s)` + `SH04 (9s)` + `SH05-a (6s)` + `SH06 (6s)` + `SH08 (10s)` + `SH11 (7s)` + `SH13 (7s)` + `SH15-a (5s)` + `SH15-b (4s)` = **`67s`** @ `6.0` credits/sec = **`402.0` credits** (plus `36.0` for `SH05-a v2` rework = `438.0` credits actual).

### 4.2 Account Allocation & Cross-Account Continuity Rules
- **Account #1 (`247.0` balance at Gate 3)**: Executed `SH14` (`50`) + `SH07` (`80`) + `SH12` (`100`) = **`230.0` credits** (`17.0` remaining).
- **Account #2 (`600.0` balance)**: Re-registered `CHAR_XIAOLIN`, `CHAR_DAD`, and `CHAR_MOM` via `file_upload` + `element_create` (`0` credits), then executed `SH16` (`50`) + all 10 B-roll clips + 1 `SH05-a v2` rework (`438.0`) = **`488.0` credits** (`112.0` remaining — `0` extra credits spent on v3 cut).
- **Visual Continuity Rule**: Every shot passed a dedicated `magpie-image` `16:9` start keyframe via `image_1` plus matching Element IDs so clips split across Account #1 and Account #2 match identically in face, wardrobe, and lighting.

---

## 5. Final Multi-Version Deliverables Specification (Stage 6)

From the locked `ffmpeg` assembly pipeline ([build_final_deliverables.py](../scripts/build_final_deliverables.py)), four synchronized MP4 files plus two text/print deliverables are generated:
1. **Full English Film (Subtitled Master — Classroom Screening)**: `output/final_en_subtitled.mp4` (`Sohee` narration + native Kling dialogue + UI SFX + underscore + waveform-aligned English burned-in subtitles).
2. **Full English Film (Clean Audio Master)**: `output/final_en_clean.mp4` (identical mix, zero burned-in subtitles).
3. **Silent Presentation Cut — Clean**: `output/final_silent_clean.mp4` (`ffmpeg -an` stripped — zero audio streams, verified with `ffprobe`, for live presenters speaking over the film).
4. **Silent Presentation Cut — Subtitled**: `output/final_silent_subtitled.mp4` (`ffmpeg -an` zero audio streams + burned-in English subtitles as visual cue prompts).
5. **External Subtitles**: `subtitles/final_en.srt` (UTF-8, 42 waveform-aligned cues).
6. **Printable Group Rehearsal Script**: `output/GLA_1011_Rehearsal_Script_and_Timeline.docx` (A4 print-ready rehearsal document covering timeline, spoken cues, stage directions, and post-video Policy Option A/B/C cue sheet).
