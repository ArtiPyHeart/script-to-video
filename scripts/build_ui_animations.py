"""Render 4 blurred-backdrop WeChat / Notification UI videos (1280x720, 24fps, silent) using Avenir Next."""

from pathlib import Path
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/Users/yangqiuyu/Github/script-to-video")
KF_DIR = ROOT / "shots/keyframes"
UI_DIR = ROOT / "ui"
TMP_FRAMES = Path("/tmp/ui_frames")
QC_DIR = Path("/tmp/ui_qc")

W, H = 1280, 720
FPS = 24

AVENIR_NEXT = "/System/Library/Fonts/Avenir Next.ttc"
FONT_FACES = {
    "regular": (AVENIR_NEXT, 7),
    "medium": (AVENIR_NEXT, 5),
    "demibold": (AVENIR_NEXT, 2),
}


def load_font(size: int, weight: str = "medium") -> ImageFont.FreeTypeFont:
    path, idx = FONT_FACES.get(weight, FONT_FACES["medium"])
    try:
        return ImageFont.truetype(path, size=size, index=idx)
    except Exception:
        return ImageFont.load_default()


def ease_out_cubic(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        box = draw.textbbox((0, 0), cand, font=font)
        if box[2] - box[0] <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def make_blurred_bg(img_path: Path, darken_alpha: int = 125) -> Image.Image:
    src = Image.open(img_path).convert("RGB")
    src = src.resize((W, H), Image.Resampling.LANCZOS)
    blurred = src.filter(ImageFilter.GaussianBlur(radius=22))
    overlay = Image.new("RGBA", (W, H), (10, 14, 20, darken_alpha))
    return Image.alpha_composite(blurred.convert("RGBA"), overlay)


def draw_phone_shell(canvas: Image.Image, card_img: Image.Image, y_offset: int, alpha: float = 1.0):
    px = (W - card_img.width) // 2
    py = (H - card_img.height) // 2 + y_offset
    if alpha < 1.0:
        r, g, b, a = card_img.split()
        a = a.point(lambda v: int(v * alpha))
        card = Image.merge("RGBA", (r, g, b, a))
    else:
        card = card_img
    shadow = Image.new("RGBA", (card.width + 24, card.height + 24), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((12, 14, card.width + 12, card.height + 14), radius=34, fill=(0, 0, 0, int(115 * alpha)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=12))
    canvas.alpha_composite(shadow, (px - 12, py - 6))
    canvas.alpha_composite(card, (px, py))


def draw_avatar(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color, initials: str, font):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    tb = draw.textbbox((0, 0), initials, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    draw.text((cx - tw // 2 - tb[0], cy - th // 2 - tb[1]), initials, font=font, fill=(255, 255, 255, 255))


def draw_bubble(
    draw: ImageDraw.ImageDraw,
    y: int,
    sender: str,
    text: str,
    avatar_color,
    initials: str,
    align_right: bool,
    card_w: int = 600,
    max_bubble_w: int = 430,
    scale_alpha: float = 1.0,
):
    if scale_alpha <= 0.02:
        return y
    f_sender = load_font(17, weight="medium")
    f_body = load_font(24, weight="medium")
    f_init = load_font(17, weight="demibold")

    pad_x, pad_y = 20, 14
    lines = wrap_text(draw, text, f_body, max_bubble_w - 2 * pad_x)
    l_boxes = [draw.textbbox((0, 0), ln, font=f_body) for ln in lines]
    lh_list = [b[3] - b[1] for b in l_boxes]
    lw_list = [b[2] - b[0] for b in l_boxes]
    line_gap = 9
    text_h = sum(lh_list) + line_gap * max(0, len(lines) - 1)
    bubble_w = max(max(lw_list) if lw_list else 80, 70) + 2 * pad_x
    bubble_h = text_h + 2 * pad_y + 4

    a255 = int(255 * scale_alpha)
    av_r = 22
    margin = 24

    if align_right:
        av_cx = card_w - margin - av_r
        bx1 = av_cx - av_r - 12
        bx0 = bx1 - bubble_w
        bg_col = (149, 236, 105, a255)
        sender_x = bx1
    else:
        av_cx = margin + av_r
        bx0 = av_cx + av_r + 12
        bx1 = bx0 + bubble_w
        bg_col = (255, 255, 255, a255)
        sender_x = bx0

    draw_avatar(draw, av_cx, y + av_r, av_r, (*avatar_color, a255), initials, f_init)

    if align_right:
        sb = draw.textbbox((0, 0), sender, font=f_sender)
        draw.text((sender_x - (sb[2] - sb[0]) - sb[0], y), sender, font=f_sender, fill=(120, 126, 136, a255))
    else:
        draw.text((sender_x, y), sender, font=f_sender, fill=(120, 126, 136, a255))

    by0 = y + 25
    by1 = by0 + bubble_h
    draw.rounded_rectangle((bx0, by0, bx1, by1), radius=14, fill=bg_col)

    ty = by0 + pad_y
    for ln, b, lh in zip(lines, l_boxes, lh_list):
        draw.text((bx0 + pad_x - b[0], ty - b[1]), ln, font=f_body, fill=(20, 24, 30, a255))
        ty += lh + line_gap

    return by1 + 16


def encode_frames_to_mp4(frames_dir: Path, out_mp4: Path):
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-framerate", str(FPS),
        "-i", str(frames_dir / "frame_%04d.png"),
        "-an",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_mp4),
    ], check=True)


def build_sh02b():
    """8.50s: Warm dining blur backdrop + Mum's shared 985 Automation card + animated red circle around 'excellent career prospects'."""
    dur = 8.50
    n_frames = int(round(dur * FPS))
    fdir = TMP_FRAMES / "sh02b"
    if fdir.exists():
        shutil.rmtree(fdir)
    fdir.mkdir(parents=True, exist_ok=True)
    bg = make_blurred_bg(KF_DIR / "sh02a_admission_dining.png", darken_alpha=118)

    cw, ch = 600, 650
    f_hdr = load_font(23, weight="demibold")
    f_sub = load_font(16, weight="regular")
    f_title = load_font(23, weight="demibold")
    f_body = load_font(20, weight="medium")
    f_hi = load_font(22, weight="demibold")
    f_init = load_font(17, weight="demibold")
    f_sender = load_font(17, weight="medium")

    for idx in range(n_frames):
        t = idx / FPS
        slide = ease_out_cubic(t / 0.28)
        y_off = int((1.0 - slide) * 48)

        card = Image.new("RGBA", (cw, ch), (242, 243, 246, 255))
        cd = ImageDraw.Draw(card)
        cd.rectangle((0, 0, cw, 68), fill=(237, 237, 237, 255))
        cd.line((0, 68, cw, 68), fill=(215, 217, 222, 255), width=1)
        cd.text((26, 20), "Family Group (12)", font=f_hdr, fill=(22, 24, 28, 255))
        cd.text((cw - 82, 24), "WeChat", font=f_sub, fill=(125, 132, 142, 255))

        draw_avatar(cd, 46, 118, 22, (214, 128, 92, 255), "M", f_init)
        cd.text((82, 92), "Mum", font=f_sender, fill=(120, 126, 136, 255))

        ax0, ay0, ax1, ay1 = 82, 120, cw - 28, 580
        cd.rounded_rectangle((ax0, ay0, ax1, ay1), radius=14, fill=(255, 255, 255, 255), outline=(224, 227, 232, 255), width=2)
        cd.rounded_rectangle((ax0 + 20, ay0 + 20, ax1 - 20, ay0 + 70), radius=8, fill=(185, 36, 40, 255))
        cd.text((ax0 + 34, ay0 + 34), "985 UNIVERSITY · ADMISSIONS", font=load_font(16, weight="demibold"), fill=(255, 242, 242, 255))

        cd.text((ax0 + 20, ay0 + 88), "School of Automation & Robotics", font=f_title, fill=(22, 25, 30, 255))
        cd.text((ax0 + 20, ay0 + 124), "B.Eng. Control Science & Engineering", font=f_sub, fill=(108, 116, 126, 255))
        cd.line((ax0 + 20, ay0 + 158, ax1 - 20, ay0 + 158), fill=(235, 237, 240, 255), width=1)

        desc_lines = [
            "Core training in control theory,",
            "industrial automation, embedded systems,",
            "and robotics engineering. Graduates enter",
            "China's fastest-growing smart industries",
            "with",
        ]
        ty = ay0 + 176
        for ln in desc_lines:
            cd.text((ax0 + 20, ty), ln, font=f_body, fill=(52, 58, 68, 255))
            ty += 31

        hi_text = "excellent career prospects."
        hi_y = ty + 8
        hi_x = ax0 + 20
        hb = cd.textbbox((hi_x, hi_y), hi_text, font=f_hi)
        cd.text((hi_x, hi_y), hi_text, font=f_hi, fill=(22, 25, 32, 255))

        if t >= 3.80:
            prog = ease_out_cubic((t - 3.80) / 1.15)
            pad_x, pad_y = 16, 13
            ex0, ey0, ex1, ey1 = hb[0] - pad_x, hb[1] - pad_y, hb[2] + pad_x, hb[3] + pad_y
            end_deg = int(-90 + 360 * prog)
            cd.arc((ex0, ey0, ex1, ey1), start=-90, end=end_deg, fill=(220, 38, 38, 245), width=4)

        cd.text((ax0 + 20, ay1 - 40), "Forwarded to Family Group · Tap to view", font=f_sub, fill=(138, 145, 156, 255))

        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=28, fill=255)
        card.putalpha(mask)

        frame = bg.copy()
        draw_phone_shell(frame, card, y_off, alpha=slide)
        frame.convert("RGB").save(fdir / f"frame_{idx:04d}.png")

    out_mp4 = UI_DIR / "ui_sh02b_family_highlight.mp4"
    encode_frames_to_mp4(fdir, out_mp4)
    return out_mp4


def build_sh03():
    """7.00s: Family Group replies popping in cleanly with Avenir Next."""
    dur = 7.00
    n_frames = int(round(dur * FPS))
    fdir = TMP_FRAMES / "sh03"
    if fdir.exists():
        shutil.rmtree(fdir)
    fdir.mkdir(parents=True, exist_ok=True)
    bg = make_blurred_bg(KF_DIR / "sh02a_admission_dining.png", darken_alpha=118)

    cw, ch = 600, 650
    f_hdr = load_font(23, weight="demibold")
    f_sub = load_font(16, weight="regular")

    msgs = [
        (0.00, "Mum", "[Link] 985 Automation · Excellent career prospects", (214, 128, 92), "M", False),
        (0.55, "Auntie Lin", "Great choice!", (76, 138, 198), "AL", False),
        (2.10, "Uncle Chen", "AI, robots... everyone's going to need you!", (72, 156, 118), "UC", False),
        (4.10, "Cousin Wei", "Future robotics engineer! So proud of you.", (145, 108, 186), "CW", False),
    ]

    for idx in range(n_frames):
        t = idx / FPS
        card = Image.new("RGBA", (cw, ch), (242, 243, 246, 255))
        cd = ImageDraw.Draw(card)
        cd.rectangle((0, 0, cw, 68), fill=(237, 237, 237, 255))
        cd.line((0, 68, cw, 68), fill=(215, 217, 222, 255), width=1)
        cd.text((26, 20), "Family Group (12)", font=f_hdr, fill=(22, 24, 28, 255))
        cd.text((cw - 82, 24), "WeChat", font=f_sub, fill=(125, 132, 142, 255))

        cy = 88
        for start_t, sender, text, col, init, right in msgs:
            if t >= start_t:
                pop = ease_out_cubic((t - start_t) / 0.25)
                y_pop = int((1.0 - pop) * 14)
                cy = draw_bubble(
                    cd,
                    cy + y_pop,
                    sender,
                    text,
                    col,
                    init,
                    right,
                    card_w=cw,
                    max_bubble_w=430,
                    scale_alpha=pop,
                )
                cy -= y_pop

        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=28, fill=255)
        card.putalpha(mask)

        frame = bg.copy()
        draw_phone_shell(frame, card, 0, alpha=1.0)
        frame.convert("RGB").save(fdir / f"frame_{idx:04d}.png")

    out_mp4 = UI_DIR / "ui_sh03_family_chat.mp4"
    encode_frames_to_mp4(fdir, out_mp4)
    return out_mp4


def build_sh05b():
    """6.00s: Night desk blurred backdrop + dark-mode HR cancellation message sliding in with Avenir Next."""
    dur = 6.00
    n_frames = int(round(dur * FPS))
    fdir = TMP_FRAMES / "sh05b"
    if fdir.exists():
        shutil.rmtree(fdir)
    fdir.mkdir(parents=True, exist_ok=True)
    bg = make_blurred_bg(KF_DIR / "sh05a_night_desk.png", darken_alpha=135)

    cw, ch = 640, 480
    f_hdr = load_font(22, weight="demibold")
    f_sub = load_font(17, weight="medium")
    f_time = load_font(16, weight="regular")
    f_body = load_font(24, weight="medium")
    f_badge = load_font(16, weight="demibold")
    f_init = load_font(17, weight="demibold")

    msg_text = (
        "Hi Jackie, we're very sorry, but we have to cancel tomorrow's prototype "
        "testing interview. The research funding for the new project hasn't come through yet."
    )

    for idx in range(n_frames):
        t = idx / FPS
        slide = ease_out_cubic(t / 0.30)
        y_off = int((1.0 - slide) * 44)

        card = Image.new("RGBA", (cw, ch), (24, 28, 36, 255))
        cd = ImageDraw.Draw(card)
        cd.rectangle((0, 0, cw, 74), fill=(32, 37, 47, 255))
        cd.line((0, 74, cw, 74), fill=(52, 58, 70, 255), width=1)
        draw_avatar(cd, 46, 37, 20, (64, 118, 178, 255), "HR", f_init)
        cd.text((80, 15), "Robotics Co. · Talent Acquisition", font=f_hdr, fill=(242, 245, 250, 255))
        cd.text((80, 44), "22:41 · Night before interview", font=f_time, fill=(152, 162, 178, 255))

        cd.rounded_rectangle((30, 98, 266, 134), radius=8, fill=(130, 44, 48, 235))
        cd.text((44, 106), "INTERVIEW CANCELLED", font=f_badge, fill=(255, 218, 218, 255))

        pop = ease_out_cubic(max(0.0, (t - 0.35) / 0.30))
        if pop > 0.02:
            a = int(255 * pop)
            cd.rounded_rectangle((30, 156, cw - 30, 388), radius=14, fill=(40, 46, 58, a), outline=(68, 78, 96, a), width=1)
            lines = wrap_text(cd, msg_text, f_body, cw - 104)
            ty = 180
            for ln in lines:
                cd.text((52, ty), ln, font=f_body, fill=(238, 242, 248, a))
                ty += 37

        if t >= 2.80:
            p2 = ease_out_cubic((t - 2.80) / 0.30)
            a2 = int(255 * p2)
            cd.text((30, 418), "Role status: Hiring paused · Funding pending", font=f_sub, fill=(238, 134, 134, a2))

        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=26, fill=255)
        card.putalpha(mask)

        frame = bg.copy()
        draw_phone_shell(frame, card, y_off, alpha=slide)
        frame.convert("RGB").save(fdir / f"frame_{idx:04d}.png")

    out_mp4 = UI_DIR / "ui_sh05b_cancel_notice.mp4"
    encode_frames_to_mp4(fdir, out_mp4)
    return out_mp4


def build_sh10():
    """10.50s: Blurred night backdrop + Dorm 402 WeChat group chat using Avenir Next."""
    dur = 10.50
    n_frames = int(round(dur * FPS))
    fdir = TMP_FRAMES / "sh10"
    if fdir.exists():
        shutil.rmtree(fdir)
    fdir.mkdir(parents=True, exist_ok=True)
    bg = make_blurred_bg(KF_DIR / "sh05a_night_desk.png", darken_alpha=128)

    cw, ch = 600, 650
    f_hdr = load_font(23, weight="demibold")
    f_sub = load_font(16, weight="regular")

    msgs = [
        (0.00, "Roommate Kai", "Any luck today? Saw two factories nearby are hiring.", (82, 134, 192), "K", False),
        (1.60, "Jackie Ma", "I studied the right thing. All I needed was three years of work experience before graduation.", (74, 148, 96), "JM", True),
        (7.10, "Roommate Kai", "If you find a place hiring grads, refer me too.", (82, 134, 192), "K", False),
    ]

    for idx in range(n_frames):
        t = idx / FPS
        slide = ease_out_cubic(t / 0.25)
        y_off = int((1.0 - slide) * 32)

        card = Image.new("RGBA", (cw, ch), (242, 243, 246, 255))
        cd = ImageDraw.Draw(card)
        cd.rectangle((0, 0, cw, 68), fill=(237, 237, 237, 255))
        cd.line((0, 68, cw, 68), fill=(215, 217, 222, 255), width=1)
        cd.text((26, 20), "Dorm 402 · Automation (4)", font=f_hdr, fill=(22, 24, 28, 255))
        cd.text((cw - 82, 24), "WeChat", font=f_sub, fill=(125, 132, 142, 255))

        cy = 92
        for start_t, sender, text, col, init, right in msgs:
            if t >= start_t:
                pop = ease_out_cubic((t - start_t) / 0.25)
                y_pop = int((1.0 - pop) * 14)
                cy = draw_bubble(
                    cd,
                    cy + y_pop,
                    sender,
                    text,
                    col,
                    init,
                    right,
                    card_w=cw,
                    max_bubble_w=430,
                    scale_alpha=pop,
                )
                cy -= y_pop

        cd.rounded_rectangle((24, ch - 60, cw - 24, ch - 16), radius=12, fill=(255, 255, 255, 255))
        if 0.40 <= t < 1.55:
            cd.text((42, ch - 49), "Jackie is typing...", font=f_sub, fill=(125, 132, 142, 255))
        else:
            cd.text((42, ch - 49), "Type a message...", font=f_sub, fill=(172, 178, 188, 255))

        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=28, fill=255)
        card.putalpha(mask)

        frame = bg.copy()
        draw_phone_shell(frame, card, y_off, alpha=slide)
        frame.convert("RGB").save(fdir / f"frame_{idx:04d}.png")

    out_mp4 = UI_DIR / "ui_sh10_dorm_chat.mp4"
    encode_frames_to_mp4(fdir, out_mp4)
    return out_mp4


def main():
    UI_DIR.mkdir(parents=True, exist_ok=True)
    QC_DIR.mkdir(parents=True, exist_ok=True)

    outputs = [
        (build_sh02b(), "5.5"),
        (build_sh03(), "5.5"),
        (build_sh05b(), "3.5"),
        (build_sh10(), "8.0"),
    ]
    for mp4_path, qc_t in outputs:
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-ss", qc_t, "-i", str(mp4_path),
            "-frames:v", "1", str(QC_DIR / f"{mp4_path.stem}.png"),
        ], check=True)
        print(f"BUILT {mp4_path.name} ({mp4_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
