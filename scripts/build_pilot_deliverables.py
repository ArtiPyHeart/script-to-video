"""Mix Qwen3-TTS pilot narration with Kling native audio and export clean + subtitled 1080p MP4s."""

from pathlib import Path
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/Users/yangqiuyu/Github/script-to-video")
RAW_VIDEO = ROOT / "shots/videos/pilot_ending_raw.mp4"
N1 = ROOT / "audio/pilot/pilot_n1.wav"
N2 = ROOT / "audio/pilot/pilot_n2.wav"
N3 = ROOT / "audio/pilot/pilot_n3.wav"
SRT = ROOT / "subtitles/pilot_ending_en.srt"
CLEAN_MP4 = ROOT / "output/pilot_ending_clean.mp4"
SUBTITLED_MP4 = ROOT / "output/pilot_ending_subtitled.mp4"
QC_DIR = Path("/tmp/pilot_qc")

FONT_CANDIDATES = [
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),  # Medium/Regular face
    ("/System/Library/Fonts/Helvetica.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", 0),
]


def run(cmd):
    print("RUN:", " ".join(str(x) for x in cmd))
    subprocess.run(cmd, check=True)


def parse_srt_time(ts: str) -> float:
    h, m, rest = ts.strip().split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_srt(path: Path):
    blocks = re.split(r"\r?\n\r?\n+", path.read_text(encoding="utf-8").strip())
    cues = []
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if len(lines) >= 3 and "-->" in lines[1]:
            start_s, end_s = lines[1].split("-->")
            cues.append((parse_srt_time(start_s), parse_srt_time(end_s), " ".join(lines[2:])))
    return cues


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for font_path, index in FONT_CANDIDATES:
        if Path(font_path).exists():
            try:
                return ImageFont.truetype(font_path, size=size, index=index)
            except Exception:
                return ImageFont.truetype(font_path, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        bbox = draw.textbbox((0, 0), cand, font=font, stroke_width=2)
        if bbox[2] - bbox[0] <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_cue_png(text: str, out_png: Path, width: int = 1920, height: int = 1080):
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = load_font(42)

    lines = wrap_text(draw, text, font, max_w=1480)
    line_boxes = [draw.textbbox((0, 0), ln, font=font, stroke_width=2) for ln in lines]
    line_heights = [b[3] - b[1] for b in line_boxes]
    line_widths = [b[2] - b[0] for b in line_boxes]
    line_gap = 12
    total_h = sum(line_heights) + line_gap * max(0, len(lines) - 1)
    max_line_w = max(line_widths) if line_widths else 0

    # Keep inside bottom 15% safe zone (y ~ 900..1030) with generous bottom margin
    bottom_y = height - 62
    top_y = bottom_y - total_h
    pad_x, pad_y = 28, 14

    pill_box = (
        (width - max_line_w) // 2 - pad_x,
        top_y - pad_y,
        (width + max_line_w) // 2 + pad_x,
        bottom_y + pad_y,
    )
    draw.rounded_rectangle(pill_box, radius=14, fill=(0, 0, 0, 145))

    y = top_y
    for ln, b, lh in zip(lines, line_boxes, line_heights):
        lw = b[2] - b[0]
        x = (width - lw) // 2 - b[0]
        draw.text(
            (x, y - b[1]),
            ln,
            font=font,
            fill=(255, 255, 255, 255),
            stroke_width=2,
            stroke_fill=(0, 0, 0, 230),
        )
        y += lh + line_gap

    img.save(out_png)


def main():
    CLEAN_MP4.parent.mkdir(parents=True, exist_ok=True)
    QC_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Mix audio and export clean master (lossless video copy)
    filter_complex = (
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,"
        "volume='if(lt(t,11.9),0.28,if(lt(t,12.4),0.28+0.72*(t-11.9)/0.5,1.0))':eval=frame[kling];"
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.35,adelay=200|200[n1];"
        "[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.35,adelay=4650|4650[n2];"
        "[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.35,adelay=9850|9850[n3];"
        "[kling][n1][n2][n3]amix=inputs=4:duration=first:normalize=0,"
        "alimiter=limit=0.95[aout]"
    )
    run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(RAW_VIDEO),
        "-i", str(N1),
        "-i", str(N2),
        "-i", str(N3),
        "-filter_complex", filter_complex,
        "-map", "0:v:0",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(CLEAN_MP4),
    ])

    # 2. Render transparent RGBA PNGs for each SRT cue and overlay via ffmpeg
    cues = parse_srt(SRT)
    if not cues:
        raise RuntimeError(f"No cues parsed from {SRT}")

    overlay_inputs = ["-i", str(CLEAN_MP4)]
    overlay_steps = []
    prev_label = "[0:v]"
    for idx, (start_s, end_s, text) in enumerate(cues, start=1):
        cue_png = QC_DIR / f"sub_cue_{idx}.png"
        render_cue_png(text, cue_png)
        overlay_inputs.extend(["-i", str(cue_png)])
        out_label = "[vout]" if idx == len(cues) else f"[v{idx}]"
        overlay_steps.append(
            f"{prev_label}[{idx}:v]overlay=0:0:enable='between(t,{start_s:.3f},{end_s:.3f})'{out_label}"
        )
        prev_label = out_label

    run([
        "ffmpeg", "-y", "-v", "error",
        *overlay_inputs,
        "-filter_complex", ";".join(overlay_steps),
        "-map", "[vout]",
        "-map", "0:a:0",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "copy",
        "-movflags", "+faststart",
        str(SUBTITLED_MP4),
    ])

    # 3. Extract 2 subtitle QC frames + probe both deliverables
    for t in ("6.5", "13.5"):
        run([
            "ffmpeg", "-y", "-v", "error",
            "-ss", t, "-i", str(SUBTITLED_MP4),
            "-frames:v", "1", str(QC_DIR / f"sub_{t}.png"),
        ])

    for p in (CLEAN_MP4, SUBTITLED_MP4):
        print(f"=== {p.name} ({p.stat().st_size / 1024 / 1024:.2f} MB) ===")
        run([
            "ffprobe", "-v", "error",
            "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1",
            str(p),
        ])


if __name__ == "__main__":
    main()
