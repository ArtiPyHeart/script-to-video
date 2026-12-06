"""Generate 12.00s programmatic opening title card (ui/ui_sh00_title_card.mp4, 720p, 24fps, -an)."""

from pathlib import Path
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path("/Users/yangqiuyu/Github/script-to-video")
BG_SRC = ROOT / "shots/keyframes/sh01_campus_intro.png"
OUT_MP4 = ROOT / "ui/ui_sh00_title_card.mp4"
WORK = Path("/tmp/gla1011_title_card")

W, H, FPS = 1280, 720, 24
DURATION = 12.00

FONT_MEDIUM = [
    ("/System/Library/Fonts/Avenir Next.ttc", 5),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", 0),
]
FONT_DEMI = [
    ("/System/Library/Fonts/Avenir Next.ttc", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
    ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 0),
]


def load_font(candidates, size: int) -> ImageFont.FreeTypeFont:
    for path, idx in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size, index=idx)
            except Exception:
                return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def ease_out(x: float) -> float:
    t = clamp01(x)
    return 1.0 - (1.0 - t) ** 3


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    OUT_MP4.parent.mkdir(parents=True, exist_ok=True)

    # Atmospheric dark blurred campus background
    bg_raw = Image.open(BG_SRC).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    bg_blur = bg_raw.filter(ImageFilter.GaussianBlur(radius=22))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.32)
    vignette = Image.new("RGBA", (W, H), (10, 15, 28, 125))
    base_bg = Image.alpha_composite(bg_dark.convert("RGBA"), vignette)

    f_badge = load_font(FONT_DEMI, 18)
    f_title = load_font(FONT_DEMI, 54)
    f_sub = load_font(FONT_MEDIUM, 24)

    total_frames = int(round(DURATION * FPS))
    for frame_idx in range(total_frames):
        t = frame_idx / FPS
        frame = base_bg.copy()
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)

        # Gentle stagger reveal in first 3 seconds; keep y <= 460 so bottom 15% (y >= 612) is spotless for subtitles
        a_badge = ease_out((t - 0.15) / 0.65)
        a_title = ease_out((t - 0.35) / 0.85)
        a_rule = ease_out((t - 1.40) / 0.70)
        a_sub = ease_out((t - 2.10) / 0.90)

        # Global fade-in from dark (0.0 -> 0.45s) and gentle dip at end (11.55 -> 12.00s)
        global_fade = clamp01(t / 0.45)
        if t > DURATION - 0.40:
            global_fade *= clamp01((DURATION - t) / 0.40) * 0.75 + 0.25

        # Top pill badge
        badge_txt = "GLA 1011  ·  CHINA GROUP"
        bb = draw.textbbox((0, 0), badge_txt, font=f_badge)
        bw, bh = bb[2] - bb[0], bb[3] - bb[1]
        bx = (W - bw) // 2
        by = 152 + int(round((1.0 - a_badge) * 12))
        pill = (bx - 20, by - 9, bx + bw + 20, by + bh + 11)
        draw.rounded_rectangle(
            pill,
            radius=16,
            fill=(255, 255, 255, int(24 * a_badge)),
            outline=(148, 163, 184, int(115 * a_badge)),
            width=1,
        )
        draw.text((bx - bb[0], by - bb[1]), badge_txt, font=f_badge, fill=(226, 232, 240, int(235 * a_badge)))

        # Two-line main title
        title_lines = ["Innovation Policy &", "Youth Employment in China"]
        y_cursor = 216 + int(round((1.0 - a_title) * 16))
        for ln in title_lines:
            tb = draw.textbbox((0, 0), ln, font=f_title)
            tw, th = tb[2] - tb[0], tb[3] - tb[1]
            tx = (W - tw) // 2 - tb[0]
            draw.text((tx, y_cursor - tb[1]), ln, font=f_title, fill=(255, 255, 255, int(250 * a_title)))
            y_cursor += th + 18

        # Subtle accent line growing outward
        half_len = int(round(90 * a_rule))
        if half_len > 1:
            ry = 378
            draw.line((W // 2 - half_len, ry, W // 2 + half_len, ry), fill=(96, 165, 250, int(210 * a_rule)), width=3)

        # Subtitle
        sub_txt = "A Story of One Graduate  —  Meet Jackie Ma"
        sb = draw.textbbox((0, 0), sub_txt, font=f_sub)
        sw = sb[2] - sb[0]
        sy = 406 + int(round((1.0 - a_sub) * 10))
        draw.text(((W - sw) // 2 - sb[0], sy - sb[1]), sub_txt, font=f_sub, fill=(203, 213, 225, int(235 * a_sub)))

        comp = Image.alpha_composite(frame, layer).convert("RGB")
        if global_fade < 0.999:
            comp = ImageEnhance.Brightness(comp).enhance(global_fade)
        comp.save(WORK / f"f_{frame_idx:04d}.png")

    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", str(WORK / "f_%04d.png"),
        "-an",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(OUT_MP4),
    ]
    subprocess.run(cmd, check=True)
    print(f"SAVED {OUT_MP4} ({OUT_MP4.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
