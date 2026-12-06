"""Stage 6 master assembly, narration mixing, waveform-synced English subtitle burn-in, and dual-version export."""

from dataclasses import dataclass
import json
from pathlib import Path
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/Users/yangqiuyu/Github/script-to-video")
WORK = Path("/tmp/gla1011_stage6")
QC_DIR = Path("/tmp/gla1011_stage6_qc")
OUT_DIR = ROOT / "output"
SRT_PATH = ROOT / "subtitles/final_en.srt"

FONT_CANDIDATES = [
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
    ("/System/Library/Fonts/Helvetica.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", 0),
]

TARGET_W, TARGET_H, TARGET_FPS = 1280, 720, 24
SUB_STRIP_H = 160
SUB_STRIP_Y = TARGET_H - SUB_STRIP_H  # 560


@dataclass(frozen=True)
class ClipSpec:
    tag: str
    rel_path: str
    mode: str  # "broll_trim", "broll_slow", "broll_head_slow", "ui", "dialogue", "finale"
    keep_audio: bool
    ss: float = 0.0
    duration: float | None = None
    pts_factor: float = 1.0
    fade_in: float = 0.0
    tpad_stop: float = 0.0
    fade_out_d: float = 0.0


TIMELINE: list[ClipSpec] = [
    ClipSpec("SH00", "ui/ui_sh00_title_card.mp4", "ui", False),
    ClipSpec("SH01", "shots/videos/sh01_campus_intro_raw.mp4", "broll_trim", False, duration=5.50, fade_in=0.25),
    ClipSpec("SH02-a", "shots/videos/sh02a_admission_dining_raw.mp4", "broll_trim", False, duration=6.00),
    ClipSpec("SH02-b", "ui/ui_sh02b_family_highlight.mp4", "ui", False),
    ClipSpec("SH03", "ui/ui_sh03_family_chat.mp4", "ui", False),
    ClipSpec("SH04", "shots/videos/sh04_lab_robotic_arm_raw.mp4", "broll_trim", False, duration=9.00),
    ClipSpec("SH05-a", "shots/videos/sh05a_night_desk_v2_raw.mp4", "broll_slow", False, pts_factor=1.14, duration=6.85),
    ClipSpec("SH05-b", "ui/ui_sh05b_cancel_notice.mp4", "ui", False, tpad_stop=0.50),
    ClipSpec("SH06", "shots/videos/sh06_jobfair_screen_raw.mp4", "broll_trim", False, duration=5.50),
    ClipSpec("SH07", "shots/videos/sh07_jobfair_booth_raw.mp4", "dialogue", True),
    ClipSpec("SH08", "shots/videos/sh08_factory_walkin_raw.mp4", "broll_slow", False, pts_factor=1.22, duration=12.25),
    ClipSpec("SH09", "shots/videos/pilot_s4_v2_8s_raw.mp4", "dialogue", True),
    ClipSpec("SH10", "ui/ui_sh10_dorm_chat.mp4", "ui", False),
    ClipSpec("SH11", "shots/videos/sh11_morning_departure_raw.mp4", "broll_trim", False, duration=5.00),
    ClipSpec("SH12", "shots/videos/sh12_dining_table_twist_raw.mp4", "dialogue", True),
    ClipSpec("SH13", "shots/videos/sh13_fake_office_desk_raw.mp4", "broll_trim", False, duration=6.50),
    ClipSpec("SH14", "shots/videos/sh14_reception_daypass_raw.mp4", "dialogue", True),
    ClipSpec("SH15-a", "shots/videos/sh15a_dad_exam_book_raw.mp4", "broll_trim", False, duration=4.20),
    ClipSpec("SH15-b", "shots/videos/sh15b_walk_to_reception_raw.mp4", "broll_head_slow", False, ss=0.20, pts_factor=1.10, duration=4.22),
    ClipSpec("SH16", "shots/videos/sh16_reception_monthly_raw.mp4", "finale", True, tpad_stop=1.60, fade_out_d=1.20),
]

NARRATIONS = [
    ("N01", "audio/narration_en/n01_s1_intro.wav", "SH00", 0.50),
    ("N02", "audio/narration_en/n02_s2_985_mum.wav", "SH02-a", 0.45),
    ("N03", "audio/narration_en/n03_s2_relatives.wav", "SH03", 0.45),
    ("N04", "audio/narration_en/n04_s3_robotic_arm.wav", "SH04", 0.40),
    ("N05", "audio/narration_en/n05_s3_cancelled.wav", "SH05-a", 0.40),
    ("N06", "audio/narration_en/n06_s4a_job_fair.wav", "SH06", 0.45),
    ("N07", "audio/narration_en/n07_s4b_factory_intro.wav", "SH08", 0.45),
    ("N08", "audio/narration_en/n08_s5_roommates.wav", "SH10", 0.45),
    ("N09", "audio/narration_en/n09_s6_morning_commute.wav", "SH11", 0.45),
    ("N10", "audio/narration_en/n10_s7_pretend_office.wav", "SH13", 0.45),
    ("N11", "audio/narration_en/n11_s8_civil_service.wav", "SH15-a", 0.40),
]


def run(cmd: list[str], capture: bool = False) -> str:
    print("RUN:", " ".join(str(x) for x in cmd))
    res = subprocess.run(cmd, check=True, text=True, capture_output=capture)
    return res.stderr if capture else ""


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def probe_json(path: Path) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,bit_rate",
            "-show_entries",
            "stream=index,codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    return json.loads(out)


def normalize_clip(idx: int, spec: ClipSpec) -> Path:
    src = ROOT / spec.rel_path
    dst = WORK / f"clip_{idx:02d}_{spec.tag.replace('-', '_')}.mkv"
    src_dur = probe_duration(src)

    vf_parts = [f"scale={TARGET_W}:{TARGET_H}:flags=lanczos", f"fps={TARGET_FPS}", "setsar=1"]
    if spec.pts_factor != 1.0:
        vf_parts.append(f"setpts={spec.pts_factor}*PTS")
    if spec.duration is not None:
        vf_parts.append(f"trim=duration={spec.duration:.3f}")
        vf_parts.append("setpts=PTS-STARTPTS")
    if spec.fade_in > 0:
        vf_parts.append(f"fade=t=in:st=0:d={spec.fade_in:.2f}")
    if spec.tpad_stop > 0:
        vf_parts.append(f"tpad=stop_mode=clone:stop_duration={spec.tpad_stop:.2f}")
        if spec.fade_out_d > 0:
            fade_st = max(0.1, src_dur + spec.tpad_stop - spec.fade_out_d)
            vf_parts.append(f"fade=t=out:st={fade_st:.3f}:d={spec.fade_out_d:.2f}")
    vf_parts.append("setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv,format=yuv420p")
    vf = ",".join(vf_parts)

    cmd = ["ffmpeg", "-y"]
    if spec.ss > 0:
        cmd.extend(["-ss", f"{spec.ss:.3f}"])
    cmd.extend(["-i", str(src)])

    if spec.keep_audio:
        target_dur = spec.duration if spec.duration is not None else (src_dur + spec.tpad_stop)
        if spec.tpad_stop > 0:
            fade_out_a = 0.40
            fade_st_a = max(0.1, src_dur - fade_out_a)
            af = (
                f"aformat=sample_rates=48000:channel_layouts=stereo,"
                f"loudnorm=I=-16:TP=-1.5:LRA=9,"
                f"aresample=48000,"
                f"afade=t=in:st=0:d=0.03,"
                f"afade=t=out:st={fade_st_a:.3f}:d={fade_out_a:.2f},"
                f"apad=whole_dur={target_dur:.3f},atrim=duration={target_dur:.3f}"
            )
        else:
            af = (
                f"aformat=sample_rates=48000:channel_layouts=stereo,"
                f"loudnorm=I=-16:TP=-1.5:LRA=9,"
                f"aresample=48000,"
                f"afade=t=in:st=0:d=0.03,"
                f"afade=t=out:st={max(0.05, src_dur - 0.04):.3f}:d=0.04,"
                f"apad=whole_dur={target_dur:.3f},atrim=duration={target_dur:.3f}"
            )
        filter_complex = f"[0:v]{vf}[v];[0:a]{af}[a]"
        cmd.extend([
            "-filter_complex", filter_complex,
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast",
            "-c:a", "pcm_s16le",
            str(dst),
        ])
    else:
        target_dur = spec.duration if spec.duration is not None else (src_dur + spec.tpad_stop)
        cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={target_dur:.3f}"])
        filter_complex = f"[0:v]{vf}[v];[1:a]atrim=duration={target_dur:.3f}[a]"
        cmd.extend([
            "-filter_complex", filter_complex,
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-crf", "16", "-preset", "fast",
            "-c:a", "pcm_s16le",
            str(dst),
        ])
    run(cmd)
    return dst


def normalize_narration(tag: str, rel_path: str) -> Path:
    src = ROOT / rel_path
    dst = WORK / f"narr_{tag}.wav"
    af = "aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,afade=t=in:st=0:d=0.02"
    run(["ffmpeg", "-y", "-i", str(src), "-af", af, "-c:a", "pcm_s16le", str(dst)])
    return dst


def build_cues(t0: dict[str, float], narr_starts: dict[str, float]) -> list[tuple[float, float, str]]:
    n = narr_starts
    d = t0
    cues = [
        # N01 (spans SH00 title card 12.0s -> SH01 campus walk 5.5s)
        (n["N01"] + 0.00, n["N01"] + 1.00, "Hi everyone!"),
        (n["N01"] + 1.65, n["N01"] + 2.95, "We’re the China Group."),
        (n["N01"] + 3.70, n["N01"] + 7.10, "Today, we’d like to explore how innovation policy"),
        (n["N01"] + 7.20, n["N01"] + 11.20, "can create better job opportunities for young graduates in China."),
        (n["N01"] + 12.25, n["N01"] + 13.70, "Let’s start with a story."),
        (n["N01"] + 14.05, n["N01"] + 15.45, "Meet Jackie Ma."),
        # N02
        (n["N02"] + 0.00, n["N02"] + 6.00, "When Jackie got into one of China’s elite “985” universities to study automation,"),
        (n["N02"] + 6.40, n["N02"] + 9.75, "his mum shared the program description in the family chat."),
        (n["N02"] + 10.35, n["N02"] + 13.60, "She highlighted “excellent career prospects.”"),
        # N03
        (n["N03"] + 0.00, n["N03"] + 1.30, "“Great choice!”"),
        (n["N03"] + 1.90, n["N03"] + 6.15, "“AI, robots… everyone’s going to need you!” his relatives said."),
        # N04
        (n["N04"] + 0.00, n["N04"] + 1.00, "Four years later,"),
        (n["N04"] + 1.40, n["N04"] + 4.85, "Jackie graduated with a robotic arm project under his belt."),
        (n["N04"] + 5.55, n["N04"] + 8.40, "He had built and tested the arm himself."),
        # N05 (spans SH05-a desk 6.85s -> SH05-b cancel notice 6.50s)
        (n["N05"] + 0.00, n["N05"] + 2.70, "A robotics company saw his project video"),
        (n["N05"] + 2.85, n["N05"] + 6.35, "and invited him to interview for a job testing prototypes."),
        (n["N05"] + 6.70, n["N05"] + 9.30, "But the night before the interview, they cancelled."),
        (n["N05"] + 10.35, n["N05"] + 12.35, "The research funding hadn’t come through."),
        # N06
        (n["N06"] + 0.00, n["N06"] + 4.65, "At a job fair, Jackie spotted a video of a robotic arm sorting parts."),
        # SH07
        (d["SH07"] + 0.42, d["SH07"] + 3.55, "Jackie: “I tested one of those at university! Is that your factory?”"),
        (d["SH07"] + 4.10, d["SH07"] + 7.55, "Recruiter: “That’s the supplier’s demo. We’re still saving up for one.”"),
        # N07
        (n["N07"] + 0.00, n["N07"] + 3.80, "A few days later, Jackie went to another factory for an interview."),
        (n["N07"] + 4.65, n["N07"] + 7.90, "The owner showed him the same model he’d seen in the video,"),
        (n["N07"] + 8.25, n["N07"] + 11.45, "still in its crate beside the old production line."),
        # SH09
        (d["SH09"] + 0.50, d["SH09"] + 2.10, "Owner: “Can you set up our production line?”"),
        (d["SH09"] + 4.00, d["SH09"] + 4.95, "Jackie: “With some training.”"),
        (d["SH09"] + 5.25, d["SH09"] + 7.20, "Owner: “We need someone who can do it already.”"),
        # N08
        (n["N08"] + 0.00, n["N08"] + 2.45, "Jackie texted his old roommates."),
        (n["N08"] + 2.95, n["N08"] + 4.55, "“I studied the right thing."),
        (n["N08"] + 5.10, n["N08"] + 9.70, "All I needed was three years of work experience before graduation.”"),
        # N09
        (n["N09"] + 0.00, n["N09"] + 2.50, "Soon, Jackie was leaving home with his laptop."),
        (n["N09"] + 2.80, n["N09"] + 3.95, "His mum beamed."),
        # SH12
        (d["SH12"] + 1.10, d["SH12"] + 2.45, "Mum: “How much do you make?”"),
        (d["SH12"] + 3.65, d["SH12"] + 4.65, "Jackie: “Thirty yuan a day.”"),
        (d["SH12"] + 5.50, d["SH12"] + 6.80, "Mum: “That’s all they pay you?”"),
        (d["SH12"] + 7.95, d["SH12"] + 9.85, "Jackie: “No. That’s what I pay them.”"),
        # N10
        (n["N10"] + 0.00, n["N10"] + 3.25, "He’d rented a desk at a “pretend-to-work” office."),
        (n["N10"] + 3.70, n["N10"] + 5.65, "They offered him a monthly pass."),
        # SH14
        (d["SH14"] + 1.88, d["SH14"] + 4.45, "Jackie: “Just one day. I might find a job tomorrow.”"),
        # N11
        (n["N11"] + 0.00, n["N11"] + 3.35, "A few weeks later, his dad suggested the civil service exam."),
        (n["N11"] + 3.90, n["N11"] + 7.90, "The next morning, Jackie walked up to reception, exam prep book in hand."),
        # SH16
        (d["SH16"] + 2.65, d["SH16"] + 4.65, "Jackie: “How much is the monthly pass?”"),
    ]
    for i in range(len(cues) - 1):
        assert cues[i][1] <= cues[i + 1][0], f"Overlap between cue {i+1} and {i+2}: {cues[i]} vs {cues[i+1]}"
    return cues


def fmt_srt_time(seconds: float) -> str:
    ms_total = int(round(seconds * 1000))
    h, rem = divmod(ms_total, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_srt(cues: list[tuple[float, float, str]], path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    blocks = [f"{i}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{txt}" for i, (st, en, txt) in enumerate(cues, 1)]
    path.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for font_path, index in FONT_CANDIDATES:
        if Path(font_path).exists():
            try:
                return ImageFont.truetype(font_path, size=size, index=index)
            except Exception:
                return ImageFont.truetype(font_path, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int, stroke_w: int) -> list[str]:
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        bbox = draw.textbbox((0, 0), cand, font=font, stroke_width=stroke_w)
        if bbox[2] - bbox[0] <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_cue_png(text: str, out_png: Path):
    img = Image.new("RGBA", (TARGET_W, SUB_STRIP_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    stroke_w = 1
    max_w = int(TARGET_W * 0.80)  # 1024px

    font_size = 28
    font = load_font(font_size)
    lines = wrap_text(draw, text, font, max_w=max_w, stroke_w=stroke_w)
    if len(lines) > 2:
        font_size = 26
        font = load_font(font_size)
        lines = wrap_text(draw, text, font, max_w=max_w, stroke_w=stroke_w)
    assert len(lines) <= 2, f"Cue wrapped to {len(lines)} lines: {text}"

    line_boxes = [draw.textbbox((0, 0), ln, font=font, stroke_width=stroke_w) for ln in lines]
    line_heights = [b[3] - b[1] for b in line_boxes]
    line_widths = [b[2] - b[0] for b in line_boxes]
    line_gap = 7
    total_h = sum(line_heights) + line_gap * max(0, len(lines) - 1)
    max_line_w = max(line_widths) if line_widths else 0

    # Safe zone bottom = y=690 in 720p frame -> y=130 inside 160px strip
    bottom_y = SUB_STRIP_H - 30
    top_y = bottom_y - total_h
    pad_x, pad_y = 20, 10

    pill_box = (
        (TARGET_W - max_line_w) // 2 - pad_x,
        top_y - pad_y,
        (TARGET_W + max_line_w) // 2 + pad_x,
        bottom_y + pad_y,
    )
    draw.rounded_rectangle(pill_box, radius=10, fill=(0, 0, 0, 152))

    y = top_y
    for ln, b, lh in zip(lines, line_boxes, line_heights):
        lw = b[2] - b[0]
        x = (TARGET_W - lw) // 2 - b[0]
        draw.text(
            (x, y - b[1]),
            ln,
            font=font,
            fill=(255, 255, 255, 255),
            stroke_width=stroke_w,
            stroke_fill=(0, 0, 0, 225),
        )
        y += lh + line_gap

    img.save(out_png)


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    QC_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Normalize all 19 clips to identical 720p/24fps + 48kHz PCM specs
    clip_paths: list[Path] = []
    t0: dict[str, float] = {}
    clip_durs: dict[str, float] = {}
    cursor = 0.0
    for idx, spec in enumerate(TIMELINE, 1):
        out_clip = normalize_clip(idx, spec)
        dur = probe_duration(out_clip)
        t0[spec.tag] = cursor
        clip_durs[spec.tag] = dur
        clip_paths.append(out_clip)
        print(f"TIMELINE {idx:02d} {spec.tag:7s}: start={cursor:7.3f}s  dur={dur:6.3f}s  end={cursor+dur:7.3f}s")
        cursor += dur

    concat_list = WORK / "concat_list.txt"
    concat_list.write_text("".join(f"file '{p}'\n" for p in clip_paths), encoding="utf-8")

    master_mkv = WORK / "master_base.mkv"
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c:v", "copy", "-c:a", "copy", str(master_mkv),
    ])
    master_dur = probe_duration(master_mkv)
    print(f"\nMASTER VIDEO+DIALOGUE BASE DURATION: {master_dur:.3f}s (expected sum {cursor:.3f}s)")

    # 2. Pre-normalize 11 narration WAVs and mix onto master timeline
    narr_paths: dict[str, Path] = {}
    narr_starts: dict[str, float] = {}
    for ntag, rel, anchor, offset in NARRATIONS:
        np = normalize_narration(ntag, rel)
        ndur = probe_duration(np)
        st = t0[anchor] + offset
        narr_paths[ntag] = np
        narr_starts[ntag] = st
        print(f"NARR {ntag} anchored to {anchor} ({t0[anchor]:.3f}s + {offset:.2f}s) -> {st:.3f}s..{st+ndur:.3f}s (dur {ndur:.3f}s)")

    cmd_mix = ["ffmpeg", "-y", "-i", str(master_mkv)]
    amix_inputs = ["[0:a]"]
    filter_lines = []
    for i, (ntag, _, _, _) in enumerate(NARRATIONS, 1):
        cmd_mix.extend(["-i", str(narr_paths[ntag])])
        delay_ms = int(round(narr_starts[ntag] * 1000))
        filter_lines.append(f"[{i}:a]adelay={delay_ms}|{delay_ms}[a{i}]")
        amix_inputs.append(f"[a{i}]")
    filter_lines.append(
        f"{''.join(amix_inputs)}amix=inputs={1 + len(NARRATIONS)}:normalize=0:dropout_transition=0,"
        f"alimiter=limit=0.95,atrim=duration={master_dur:.3f}[aout]"
    )
    mix_filter = ";".join(filter_lines)

    en_clean = OUT_DIR / "final_en_clean.mp4"
    cmd_mix.extend([
        "-filter_complex", mix_filter,
        "-map", "0:v:0", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(en_clean),
    ])
    run(cmd_mix)

    # 3. Export Silent Clean MP4 (-an zero audio stream)
    silent_clean = OUT_DIR / "final_silent_clean.mp4"
    run([
        "ffmpeg", "-y", "-i", str(en_clean),
        "-map", "0:v:0", "-an",
        "-c:v", "copy", "-movflags", "+faststart",
        str(silent_clean),
    ])

    # 4. Generate SRT and Pillow subtitle PNGs
    cues = build_cues(t0, narr_starts)
    write_srt(cues, SRT_PATH)
    png_paths: list[Path] = []
    for i, (_, _, txt) in enumerate(cues, 1):
        p = WORK / f"sub_{i:02d}.png"
        render_cue_png(txt, p)
        png_paths.append(p)

    # 5. Burn subtitles into final_en_subtitled.mp4 via filter_complex_script
    sub_filter_lines = []
    prev_lbl = "[0:v]"
    for i, ((st, en, _), _) in enumerate(zip(cues, png_paths), 1):
        out_lbl = "[vout]" if i == len(cues) else f"[v{i}]"
        sub_filter_lines.append(
            f"{prev_lbl}[{i}:v]overlay=0:{SUB_STRIP_Y}:enable='between(t,{st:.3f},{en:.3f})'{out_lbl}"
        )
        prev_lbl = out_lbl
    sub_filter = ";".join(sub_filter_lines)

    en_subtitled = OUT_DIR / "final_en_subtitled.mp4"
    cmd_sub = ["ffmpeg", "-y", "-reinit_filter", "0", "-i", str(en_clean)]
    for p in png_paths:
        cmd_sub.extend(["-i", str(p)])
    cmd_sub.extend([
        "-filter_complex", sub_filter,
        "-map", "[vout]", "-map", "0:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart",
        str(en_subtitled),
    ])
    run(cmd_sub)

    # 6. Export Silent Subtitled MP4 (-an lossless video copy from en_subtitled)
    silent_subtitled = OUT_DIR / "final_silent_subtitled.mp4"
    run([
        "ffmpeg", "-y", "-i", str(en_subtitled),
        "-map", "0:v:0", "-an",
        "-c:v", "copy", "-movflags", "+faststart",
        str(silent_subtitled),
    ])

    # 7. Verification summary (ffprobe + volumedetect)
    print("\n=== FINAL DELIVERABLE VERIFICATION ===")
    for p in [en_clean, en_subtitled, silent_clean, silent_subtitled]:
        info = probe_json(p)
        fmt = info["format"]
        streams = info["streams"]
        size_mb = int(fmt["size"]) / (1024 * 1024)
        print(f"{p.name:28s} | dur={float(fmt['duration']):.3f}s | {size_mb:5.2f} MB ({fmt['size']} B) | streams={len(streams)}")
        for s in streams:
            if s["codec_type"] == "video":
                print(f"   v: {s['codec_name']} {s['width']}x{s['height']} {s['r_frame_rate']} {s.get('pix_fmt')}")
            else:
                print(f"   a: {s['codec_name']} {s['sample_rate']}Hz {s['channels']}ch")
        if len(streams) > 1:
            vd = run(["ffmpeg", "-i", str(p), "-af", "volumedetect", "-f", "null", "/dev/null"], capture=True)
            for ln in vd.splitlines():
                if "mean_volume" in ln or "max_volume" in ln:
                    print("  ", ln.split("]")[-1].strip())

    # 8. Extract 7 QC frames covering the new Title Card, updated scenes & finale
    qc_timestamps = [
        ("01_sh00_title_sub", t0["SH00"] + 8.50),
        ("02_sh01_meet_jackie", t0["SH01"] + 3.00),
        ("03_sh04_lab_n04", t0["SH04"] + 3.50),
        ("04_sh05a_desk_n05", t0["SH05-a"] + 4.20),
        ("05_sh05b_cancel_n05", t0["SH05-b"] + 1.80),
        ("06_sh11_morning_n09", t0["SH11"] + 3.50),
        ("07_sh16_finale", t0["SH16"] + 3.40),
    ]
    for name, ts in qc_timestamps:
        out_png = QC_DIR / f"{name}.png"
        run(["ffmpeg", "-y", "-ss", f"{ts:.3f}", "-i", str(en_subtitled), "-frames:v", "1", str(out_png)])


if __name__ == "__main__":
    main()
