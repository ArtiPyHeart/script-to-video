# Stage 1: Director Treatment

- **Document Version**: `v1.1 (Gate 1 Approved & Locked)`
- **Original Chinese Draft**: [source-script.md](../scripts/source-script.md)
- **Final Approved English Script (v3)**: [source-script-v3.md](../scripts/source-script-v3.md)
- **Project Goal**: Produce a realistic AI short film for the **GLA 1011 AV Presentation**, serving as the narrative hook before the live slide presentation on public policy options (Option A / B / C).

> **Execution Note**: During Stage 3–6 execution, final video generation was standardized at `720p` (`1280x720`) on Kling `v4_0` / `v4_0_flash` to balance lip-sync quality and dual-account credit budget, with an all-English audio pipeline (`Qwen3-TTS Sohee` narration + native Kling English dialogue) and dual final deliverables (English-narrated + silent presentation cut). The v3 final cut also added the `12.00s` opening title card `SH00` for `02:27.34` total runtime.

---

## 1. Project Positioning & Locked Specifications

| Dimension | Locked Specification | Source / Rationale |
| :--- | :--- | :--- |
| **Visual Style** | Modern realistic cinema (no glossy ad filters or heavy skin smoothing; natural lived-in lighting) | User approved |
| **Aspect Ratio & Target Resolution** | `16:9` widescreen; initial target `1080p` (`1920x1080`), executed at `720p` (`1280x720`) for classroom projection efficiency and Kling budget | User approved |
| **Estimated Runtime** | Original target `02:50 – 03:15` (flexible pacing driven by speech & dramatic beats); final v2 cut `02:16.49`, final v3 cut `02:27.34` | Script pacing + visual breathing room |
| **Voiceover & Audio Plan** | Initial draft assumed Chinese VO; Stage 3 locked an all-English pipeline: consistent calm young-female AI narration (`Qwen3-TTS Sohee`) + native Kling character dialogue & ambient audio | User approved |
| **Subtitle Plan** | **English-only subtitles** (15% bottom safe zone reserved in all shots; AI video frames must contain zero burned-in text) | User approved |
| **Primary Models** | Image generation: `magpie-image` (`codex/gpt-image-2` for base assets, `grok/grok-imagine-image-quality` for keyframes); Video generation: `klingai` `kling-video-v4_0` & `kling-video-v4_0_flash` | User approved |
| **Ending Boundary** | Policy Option A / B / C slides and transitional lecture remarks stay outside the film; the film holds on *"How much is the monthly pass?"* and fades slowly to black for live slide handoff | User approved (Q6 locked) |

---

## 2. Account Resources & Cost Control Strategy

1. **Initial Account Baseline (Gate 1)**:
   - Kling Membership Tier: **Diamond (`SSVIP`)**
   - Starting Credit Balance (Account #1): **`600.0`** (later supplemented by Account #2 with `600.0` credits)
2. **Flagship Model Capabilities (`who_am_i` verified)**:
   - `omni_ref_video` (`kling-video-v4_0`) supports `duration: 3–30s`, `resolution: "720p"` / `"1080p"`, `aspect_ratio: "16:9"`, `elements` (subject identity binding), `enable_audio: "true"`, `prefer_multi_shots: "true"`, `image_1..image_10`, and `audio_1..audio_3`.
3. **Budget & Quality Balance Plan**:
   - **Zero Kling credits on still imagery**: All character sheets, environment plates, key props, and per-shot start keyframes are generated and verified via `magpie-image` before uploading to Kling, avoiding blind video retries.
   - **Zero credits and zero garbled text on chat UI**: Act 1 ("Family WeChat group circling 'excellent career prospects'") and Act 2 ("Roommate group chat") are rendered programmatically with Python `Pillow + ffmpeg`, consuming zero Kling credits.
   - **Consolidate clips strategically**: Leverage `kling-video-v4_0`'s `3–30s` range and multi-shot capability to keep the film tight at roughly **12–16 live-action clips + programmatic UI animations**.
   - **Pilot test before batch submission**: Run 1–2 pilot shots first to verify actual per-second credit burn, lip-sync, and visual quality before committing batch runs.

---

## 3. Four-Act Narrative Structure & Emotional Arc

The film preserves all core plot beats and comedic/dramatic lines while visually anchoring the three industry policy failures (Options A, B, and C) and setting up the final callback:

### Act 1: Glory & Expectations (`~0:00 – 0:28`)
- **Story Beats**: Elite "985" university admission letter for Automation -> Mum shares the program brochure in the family chat and highlights *"excellent career prospects"* in red -> Relatives praise AI & robotics -> Four years later: control engineering study -> Smooth desktop 6-axis robotic arm test for final-year graduation project.
- **Visual Tone**: Warm golden daylight, crisp and hopeful youth energy.
- **Directorial Focus**: Give the robotic arm graduation project a confident, measured close-up to establish the visual contrast later ("works in a university lab != works on a factory line").

### Act 2: Three Rejections (`~0:28 – 1:25`)
Three distinct lighting palettes and industrial environments visually anchor the three policy options (Option A / B / C) for the classroom slides:
1. **Company 1 — Robotics Startup (maps to Option A: Research Funding Gap)**: Bright cool-white showcase and prototype hope; Jackie/Xiaolin prepares for the interview -> Night-before cancellation notice because R&D funding did not come through; silent moment as hope deflates.
2. **Company 2 — Hometown Small Factory (maps to Option B: SME Adoption & Technical Gap)**: Slightly dim, noisy legacy workshop; the owner shows a newly delivered robotic arm still sitting in its wooden crate beside the old conveyor line — exposing the mismatch between an employer wanting someone who can set up a line immediately and a graduate needing guidance.
3. **Company 3 — Job Fair / Large Enterprise Expectations & Dorm Chat (maps to Option C: University-Industry Curriculum Mismatch)**: Busy expo/interview contrast -> Nighttime dimly lit bedroom phone glow, dormitory group chat animation pops up: *"I studied the right thing. All I needed was three years of work experience before graduation."* / *"Send me a referral if you see anything."*

### Act 3: Pretending to Work (`~1:25 – 2:20`)
- **Story Beats**: Two months back home; warm but slightly heavy dining-room atmosphere; Mum beaming as Jackie leaves home every morning carrying his black laptop backpack -> Sends home/shows off a decent-looking desk environment -> Dining-table comedic reversal with Mum: *"Thirty yuan a day."* / *"That's all they pay you?"* / *"No. That's what I pay them."* -> Reveal of the *"pretend-to-work"* shared office reception desk; receptionist asks about a monthly pass, and Jackie declines playfully: *"Just one day. I might find a job tomorrow."* -> Mock-office daily grind montage (fixing resumes, practicing interviews, daily commute) under deadpan irony: *"An office, coworkers, even rush-hour commute — everything except a paycheck."*
- **Pacing Note**: The humor comes from treating an absurd situation with complete earnestness — crisp white-collar restraint contrasting against paying 30 RMB/day out of pocket.

### Act 4: Turning Point & Callback (`~2:20 – End`)
- **Story Beats**: Returning to the exact same family dining table (strictly reusing camera framing and lighting grammar); Dad gently suggests the civil service exam (*"How about giving the civil service exam a try?"*) and hands over the thick prep book -> Late-night solitary desk lamp studying exam materials -> Next morning, same commute, same minimalist shared office, same reception desk; carrying the thick *Administrative Aptitude Test* prep book, Jackie walks calmly up to reception and asks: **"How much is the monthly pass?"**
- **Ending Treatment**: Freeze frame with subtle stillness on Jackie and the receptionist + fade slowly to black (locked), handing off cleanly to live presenters and the Policy Option A / B / C slides.

---

## 4. Cinematography, Continuity & Text-Safety Rules

1. **Photographic Realism**: Natural daylight and mixed ambient practicals (35mm / 50mm cinema prime feel, shallow depth of field), preserving natural skin texture and fabric folds; avoid over-saturated commercial lighting or artificial airbrushing.
2. **Spatial & Wardrobe Continuity**:
   - Dining room scenes reuse the same apartment dining layout (Jackie on the left, Dad centered/right-front, Mum on the right), shifting subtly from morning warmth to quiet evening lamp tones.
   - The "pretend-to-work" reception and open desk area share consistent minimalist white-and-light-wood geometry so the ending "monthly pass" callback hits cleanly.
3. **Strict Anti-Artifact & Subtitle Safe Zone**:
   - All AI-generated images and videos **must contain zero burned-in subtitles, watermarks, or speech bubbles**.
   - Frame every shot with a **15% clean bottom safe zone**, placing key actions and props (laptop backpack, dining bowls, phone, exam prep book) in the upper/middle frame so bottom English subtitles never cover focal details.

---

## 5. Audio Layering & English Subtitle Strategy

1. **Layer 1 — Unified Narration Track (`narration`)**:
   - Consistent calm young-female AI narrator (`Qwen3-TTS` `speaker="sohee"` running locally via `mlx-audio`).
   - **Audio-First Principle**: Generate all narration WAV clips first, measure exact real sample durations to `0.01s`, and derive shot timings from actual speech windows.
2. **Layer 2 — Native Character Dialogue & Ambience (`visible_dialogue` / `ambient`)**:
   - Speaking scenes (`SH07`, `SH09`, `SH12`, `SH14`, `SH16`) use `kling-video-v4_0` with `enable_audio="true"` for synchronized English lip-sync and realistic room/factory ambience.
   - Narration-only B-roll shots explicitly prompt characters to **keep mouths closed and refrain from speaking**, and their container audio tracks are stripped cleanly during final `ffmpeg` assembly.
3. **Layer 3 — UI Sound Effects & Minimal Underscore (Locked)**:
   - WeChat/chat UI sequences use subtle, realistic notification chimes and soft typing sounds.
   - Minimal piano/ambient underscore (`-16 LUFS` target dialogue/narration with music automatically ducked under voice) supports transition moments across the campus-to-grind arc and final fade-out.
4. **English Subtitle Production**:
   - Keep English lines natural, idiomatic, and concise (e.g., *"pretend-to-work office"*, *"civil service exam"*, *"Administrative Aptitude Test"*, *"Everything except a paycheck."*).
   - Measure actual final audio speech windows via RMS energy analysis, align timestamps strictly, render crisp RGBA semi-transparent bar overlays via `Pillow`, and export **clean audio master**, **subtitled master**, **silent classroom clean & subtitled cuts (`-an`)**, and standalone **`.srt`**.

---

## 6. Locked Supplemental Decisions (Round 2)

- **Q6 (Confirmed)**: Spoken transition lines (*"Why did Jackie choose civil service..."* / Policy Option A, B, C framing) stay out of the video itself and are delivered live alongside the presentation slides (later also added to the printed rehearsal `.docx` Post-Video cue sheet for Slides 3–5). The film ends right after *"How much is the monthly pass?"* with a held frame and slow fade to black.
- **Q7 (Confirmed)**: Include restrained minimal piano/ambient underscore ducked cleanly beneath spoken narration and dialogue.
