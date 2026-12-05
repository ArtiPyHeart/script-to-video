"""Generate a print-ready 100% English rehearsal script & timeline Word document (.docx)."""

from pathlib import Path
import re
from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path("/Users/yangqiuyu/Github/script-to-video")
OUT_DOCX = ROOT / "output/GLA_1011_Rehearsal_Script_and_Timeline.docx"

FONT_NAME = "Calibri"

COLOR_DARK = RGBColor(0x1E, 0x29, 0x3B)
COLOR_MUTED = RGBColor(0x64, 0x74, 0x8B)
COLOR_HEADER_BG = "1E293B"
COLOR_SCENE_BG = "E2E8F0"
COLOR_STRIPE_BG = "F8FAFC"
COLOR_META_BG = "F1F5F9"
COLOR_BORDER = "CBD5E1"

ROLE_COLORS = {
    "Narrator": RGBColor(0x33, 0x41, 0x55),       # Slate Blue-Grey
    "Jackie": RGBColor(0x1D, 0x4E, 0xD8),         # Deep Blue
    "Recruiter": RGBColor(0x0F, 0x76, 0x6E),      # Teal
    "Factory Owner": RGBColor(0x7C, 0x2D, 0x12),  # Warm Rust/Charcoal
    "Mum": RGBColor(0xB4, 0x53, 0x09),            # Warm Amber-Terracotta
}

CAST_SUMMARY = [
    ("Narrator", "11 segments (Cues 01–06, 09, 13–14, 19, 21)", "~88.6s total", "Warm, steady documentary pacing; can optionally split between 2 speakers at 01:02.5 (Part 1: Cues 01–06; Part 2: Cues 09–21)."),
    ("Jackie", "6 lines (Cues 07, 11, 16, 18, 20, 22)", "~11.6s spoken", "Eager & hopeful early on (Cue 07), then calm, understated, and deadpan through the dinner twist (Cue 18) and ending (Cue 22)."),
    ("Recruiter", "1 line (Cue 08)", "~3.5s spoken", "Polite, slightly awkward smile with a gentle head shake."),
    ("Factory Owner", "2 lines (Cues 10, 12)", "~3.6s spoken", "Direct, matter-of-fact, blunt workshop manager."),
    ("Mum", "2 lines (Cues 15, 17)", "~2.7s spoken", "Excited and proud at first (Cue 15), then genuinely stunned disbelief (Cue 17)."),
]

# Exact verified timeline cues aligned with final_en.srt & build_final_deliverables.py
SCENES = [
    (
        "Scene 1 · Opening Hook (00:00.0 – 00:07.0 · Shot SH01)",
        [
            (
                "01",
                "00:00.5 – 00:06.7\n(6.2s)",
                "Narrator",
                "Hi everyone. How could innovation policy help young people find jobs in China? Meet Jackie Ma.",
                "00:00.0 Fade in on sunlit university campus walk. Brief pause after \"Hi everyone.\" (00:01.4) and before \"Meet Jackie Ma.\" (00:05.7).",
            ),
        ],
    ),
    (
        "Scene 2 · 985 Admission & Family Chat (00:07.0 – 00:28.5 · Shots SH02-a, SH02-b, SH03)",
        [
            (
                "02",
                "00:07.5 – 00:21.1\n(13.6s)",
                "Narrator",
                "When Jackie got into one of China’s elite “985” universities to study automation, his mum shared the program description in the family chat. She highlighted “excellent career prospects.”",
                "00:07.0 Mum photographs admission letter at home -> 00:13.0 Cut to WeChat card (\"his mum shared...\" at 00:13.9) -> 00:17.8 Red circle draws around \"excellent career prospects.\"",
            ),
            (
                "03",
                "00:22.0 – 00:28.1\n(6.1s)",
                "Narrator",
                "“Great choice!” “AI, robots… everyone’s going to need you!” his relatives said.",
                "00:21.5 Family group chat bubbles pop in sequentially. Bright, enthusiastic tone on the quoted praise.",
            ),
        ],
    ),
    (
        "Scene 3 · Final Project & Cancelled Interview (00:28.5 – 00:49.0 · Shots SH04, SH05-a, SH05-b)",
        [
            (
                "04",
                "00:29.0 – 00:36.6\n(7.6s)",
                "Narrator",
                "Four years later, it looked like they were right. For his final project, Jackie had built and tested a robotic arm.",
                "00:28.5 Engineering lab: orange robotic arm rotates part while Jackie observes. Pause slightly at 00:32.0.",
            ),
            (
                "05",
                "00:37.5 – 00:48.5\n(11.0s)",
                "Narrator",
                "A robotics company saw his video and invited him to interview for a role testing prototypes. The night before, they cancelled. The research funding hadn’t come through.",
                "00:37.0 Late-night desk lamp & notebook -> 00:43.0 Cut to phone cancellation notice (\"The night before, they cancelled.\" at 00:43.7 -> slight pause -> 00:46.2 \"The research funding...\").",
            ),
        ],
    ),
    (
        "Scene 4A · Job Fair Booth (00:49.0 – 01:02.5 · Shots SH06, SH07)",
        [
            (
                "06",
                "00:49.5 – 00:54.1\n(4.6s)",
                "Narrator",
                "At a job fair, Jackie spotted a video of a robotic arm sorting parts.",
                "00:49.0 Crowded job fair hall; Jackie notices a robotic arm demo screen and lights up.",
            ),
            (
                "07",
                "00:54.9 – 00:58.1\n(3.2s)",
                "Jackie",
                "“I tested one of those at university! Is that your factory?”",
                "00:54.5 Cut to booth two-shot. Jackie gestures excitedly toward the monitor. Upbeat, eager delivery.",
            ),
            (
                "08",
                "00:58.6 – 01:02.1\n(3.5s)",
                "Recruiter",
                "“That’s the supplier’s demo. We’re still saving up for one.”",
                "Recruiter gives a polite, slightly awkward smile and gentle head shake.",
            ),
        ],
    ),
    (
        "Scene 4B · Factory Interview & Crated Robotic Arm (01:02.5 – 01:22.8 · Shots SH08, SH09)",
        [
            (
                "09",
                "01:03.0 – 01:14.4\n(11.4s)",
                "Narrator",
                "A few days later, Jackie went to another factory for an interview. The owner showed him the same model he’d seen in the video, still in its crate beside the old production line.",
                "01:02.5 Slow walk down factory workshop aisle past wooden crate & wrapped orange arm. Brief pause after \"interview.\" (01:07.6).",
            ),
            (
                "10",
                "01:15.3 – 01:16.9\n(1.6s)",
                "Factory Owner",
                "“Can you set up our production line?”",
                "01:14.8 Cut to owner & Jackie beside the crated arm. Direct, no-nonsense tone.",
            ),
            (
                "11",
                "01:18.8 – 01:19.7\n(1.0s)",
                "Jackie",
                "“With some training.”",
                "Brief 1.9s visual pause as Jackie hesitates, then answers honestly.",
            ),
            (
                "12",
                "01:20.0 – 01:22.0\n(2.0s)",
                "Factory Owner",
                "“We need someone who can do it already.”",
                "Owner shakes head immediately; firm, pragmatic closing beat.",
            ),
        ],
    ),
    (
        "Scene 5 · Dorm Group Chat (01:22.8 – 01:33.3 · Shot SH10)",
        [
            (
                "13",
                "01:23.3 – 01:33.0\n(9.7s)",
                "Narrator",
                "Jackie texted his old roommates. “I studied the right thing. All I needed was three years of work experience before graduation.”",
                "01:22.8 Dark-mode WeChat dorm chat animation. Dry, ironic tone on the last sentence (01:28.4).",
            ),
        ],
    ),
    (
        "Scene 6 · Morning Commute & Dinner Table Twist (01:33.3 – 01:49.9 · Shots SH11, SH12)",
        [
            (
                "14",
                "01:33.7 – 01:39.5\n(5.8s)",
                "Narrator",
                "Soon, Jackie was leaving home every morning with his laptop. His mum beamed.",
                "01:33.3 Morning sunlight apartment: Jackie exits with laptop; mum watches proudly. Pause before \"His mum beamed.\" (01:38.2).",
            ),
            (
                "15",
                "01:40.9 – 01:42.3\n(1.4s)",
                "Mum",
                "“How much do you make?”",
                "01:39.8 Cut to warm family dinner table. Mum leans in excitedly.",
            ),
            (
                "16",
                "01:43.5 – 01:44.5\n(1.0s)",
                "Jackie",
                "“Thirty yuan a day.”",
                "Calm, completely deadpan delivery.",
            ),
            (
                "17",
                "01:45.3 – 01:46.6\n(1.3s)",
                "Mum",
                "“That’s all they pay you?”",
                "Mum blinks in disbelief; shocked rising inflection.",
            ),
            (
                "18",
                "01:47.8 – 01:49.7\n(1.9s)",
                "Jackie",
                "“No. That’s what I pay them.”",
                "KEY PUNCHLINE: 1.2s beat before answering; completely calm, matter-of-fact.",
            ),
        ],
    ),
    (
        "Scene 7 · Pretend-to-Work Office & Day Pass (01:49.9 – 02:01.4 · Shots SH13, SH14)",
        [
            (
                "19",
                "01:50.3 – 01:56.0\n(5.7s)",
                "Narrator",
                "He’d rented a desk at a “pretend-to-work” office. They offered him a monthly pass.",
                "01:49.9 Bright minimalist coworking office; Jackie types at laptop with white reception behind him.",
            ),
            (
                "20",
                "01:58.3 – 02:00.8\n(2.6s)",
                "Jackie",
                "“Just one day. I might find a job tomorrow.”",
                "01:56.4 Cut to reception counter. Brief 1.9s visual setup as receptionist hands card; Jackie answers with quiet hope.",
            ),
        ],
    ),
    (
        "Scene 8 · Civil Service Exam & Monthly Pass Finale (02:01.4 – 02:16.5 · Shots SH15-a, SH15-b, SH16)",
        [
            (
                "21",
                "02:01.8 – 02:09.7\n(7.9s)",
                "Narrator",
                "A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand.",
                "02:01.4 Dusk dining table: dad slides exam prep book across -> 02:05.6 Cut to bright coworking lobby as Jackie walks toward reception (\"The next morning...\" at 02:05.7).",
            ),
            (
                "22",
                "02:12.5 – 02:14.5\n(2.0s)",
                "Jackie",
                "“How much is the monthly pass?”",
                "02:09.8 Cut to reception close-up: Jackie sets the book on the counter (02:10.5), looks up quietly, delivers final mic-drop line. Video holds silently and fades to black (02:14.5–02:16.5).",
            ),
        ],
    ),
]


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, border_hex: str = COLOR_BORDER):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def keep_row_together(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def repeat_header_row(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def add_run(p, text: str, size: float = 9.5, bold: bool = False, italic: bool = False, color: RGBColor = COLOR_DARK):
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    return run


def add_page_number_field(p):
    run_pre = p.add_run("Page ")
    run_pre.font.name = FONT_NAME
    run_pre.font.size = Pt(8.5)
    run_pre.font.color.rgb = COLOR_MUTED
    fld = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls("w"))
    p._p.append(fld)


def set_col_widths(table, widths_cm: list[float]):
    table.autofit = False
    for row in table.rows:
        for idx, w in enumerate(widths_cm):
            if idx < len(row.cells):
                row.cells[idx].width = Cm(w)


def build_docx():
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.4)
    section.bottom_margin = Cm(1.4)
    section.left_margin = Cm(1.4)
    section.right_margin = Cm(1.4)

    # Header & Footer
    hdr = section.header
    hp = hdr.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(hp, "GLA 1011 AV Presentation — Rehearsal Script & Timeline", size=8.5, color=COLOR_MUTED)

    ftr = section.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_page_number_field(fp)

    # Section 1: Title & Quick Reference Box
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    add_run(p_title, "GLA 1011 AV Presentation — Rehearsal Script & Timeline", size=17, bold=True, color=COLOR_DARK)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(8)
    add_run(p_sub, "“Meet Jackie Ma”: Innovation Policy & Youth Employment in China", size=11, italic=True, color=COLOR_MUTED)

    meta_tbl = doc.add_table(rows=2, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta_tbl, COLOR_BORDER)
    meta_items = [
        ("Total Runtime & Format", "02:16.5 (136.5 seconds)  |  1280×720 (16:9) · 24 fps"),
        ("Structure", "8 Scenes (4A & 4B) · 16 Shots · 22 Spoken Cues · 297 Words"),
        ("Live Voiceover Video", "final_silent_subtitled.mp4 (silent + on-screen cue prompts) or final_silent_clean.mp4 (silent, clean)"),
        ("Full Audio Backup", "final_en_subtitled.mp4 (AI English voiceover + subtitles) / final_en_clean.mp4"),
    ]
    for idx, (lbl, val) in enumerate(meta_items):
        r, c = divmod(idx, 2)
        cell = meta_tbl.cell(r, c)
        set_cell_shading(cell, COLOR_META_BG)
        set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, f"{lbl}: ", size=8.8, bold=True, color=COLOR_DARK)
        add_run(p, val, size=8.8, color=COLOR_DARK)
    set_col_widths(meta_tbl, [9.1, 9.1])

    # Section 2: Cast & Role Assignment Summary
    p_h2_cast = doc.add_paragraph()
    p_h2_cast.paragraph_format.space_before = Pt(10)
    p_h2_cast.paragraph_format.space_after = Pt(4)
    add_run(p_h2_cast, "1. Cast & Role Assignment Summary", size=11.5, bold=True, color=COLOR_DARK)

    cast_tbl = doc.add_table(rows=1 + len(CAST_SUMMARY), cols=4)
    cast_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(cast_tbl)
    cast_headers = ["Role", "Line Count", "Approx. Speaking Time", "Recommended Tone & Splitting Notes"]
    hdr_row = cast_tbl.rows[0]
    repeat_header_row(hdr_row)
    keep_row_together(hdr_row)
    for idx, text in enumerate(cast_headers):
        cell = hdr_row.cells[idx]
        set_cell_shading(cell, COLOR_HEADER_BG)
        set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, text, size=8.8, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for row_idx, (role, cnt, dur, note) in enumerate(CAST_SUMMARY, 1):
        row = cast_tbl.rows[row_idx]
        keep_row_together(row)
        bg = COLOR_STRIPE_BG if row_idx % 2 == 0 else "FFFFFF"
        vals = [(role, True, ROLE_COLORS[role]), (cnt, False, COLOR_DARK), (dur, False, COLOR_DARK), (note, False, COLOR_DARK)]
        for c_idx, (txt, is_bold, col) in enumerate(vals):
            cell = row.cells[c_idx]
            if bg != "FFFFFF":
                set_cell_shading(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=90, right=90)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_run(p, txt, size=8.8, bold=is_bold, color=col)
    set_col_widths(cast_tbl, [2.7, 4.3, 2.8, 8.4])

    # Section 3: Complete Cue-by-Cue Rehearsal Script & Timeline Table
    p_h2_script = doc.add_paragraph()
    p_h2_script.paragraph_format.space_before = Pt(11)
    p_h2_script.paragraph_format.space_after = Pt(4)
    add_run(p_h2_script, "2. Complete Cue-by-Cue Rehearsal Script & Timeline", size=11.5, bold=True, color=COLOR_DARK)

    script_tbl = doc.add_table(rows=1, cols=5)
    script_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(script_tbl)

    col_widths = [1.1, 2.5, 2.1, 7.7, 4.8]
    shdr = script_tbl.rows[0]
    repeat_header_row(shdr)
    keep_row_together(shdr)
    for idx, label in enumerate(["Cue", "Timecode", "Role", "Spoken Line (Verbatim English)", "On-Screen Visual Cue & Delivery Notes"]):
        cell = shdr.cells[idx]
        set_cell_shading(cell, COLOR_HEADER_BG)
        set_cell_margins(cell, top=75, bottom=75, left=85, right=85)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, label, size=8.8, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for scene_title, cues in SCENES:
        # Scene banner row
        s_row = script_tbl.add_row()
        keep_row_together(s_row)
        merged = s_row.cells[0].merge(s_row.cells[4])
        set_cell_shading(merged, COLOR_SCENE_BG)
        set_cell_margins(merged, top=60, bottom=60, left=85, right=85)
        sp = merged.paragraphs[0]
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(0)
        add_run(sp, scene_title, size=9.0, bold=True, color=COLOR_DARK)

        for cue_idx, (cue_no, tc, role, line, notes) in enumerate(cues):
            row = script_tbl.add_row()
            keep_row_together(row)
            bg = COLOR_STRIPE_BG if cue_idx % 2 == 1 else "FFFFFF"
            specs = [
                (cue_no, True, COLOR_DARK, WD_ALIGN_PARAGRAPH.CENTER),
                (tc, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
                (role, True, ROLE_COLORS[role], WD_ALIGN_PARAGRAPH.LEFT),
                (line, False, COLOR_DARK, WD_ALIGN_PARAGRAPH.LEFT),
                (notes, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
            ]
            for c_idx, (txt, is_b, col, align) in enumerate(specs):
                cell = row.cells[c_idx]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                if bg != "FFFFFF":
                    set_cell_shading(cell, bg)
                set_cell_margins(cell, top=65, bottom=65, left=85, right=85)
                p = cell.paragraphs[0]
                p.alignment = align
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.12
                add_run(p, txt, size=9.0 if c_idx == 3 else 8.4, bold=is_b, color=col)

    # Set widths cleanly for both merged and unmerged rows
    script_tbl.autofit = False
    for row in script_tbl.rows:
        if len(row.cells) == 5 and row.cells[0]._tc is not row.cells[1]._tc:
            for idx, w in enumerate(col_widths):
                row.cells[idx].width = Cm(w)
        else:
            row.cells[0].width = Cm(sum(col_widths))

    # Section 4: Group Rehearsal & Classroom Playback Notes
    p_h2_notes = doc.add_paragraph()
    p_h2_notes.paragraph_format.space_before = Pt(11)
    p_h2_notes.paragraph_format.space_after = Pt(4)
    add_run(p_h2_notes, "3. Group Rehearsal & Classroom Playback Notes", size=11.5, bold=True, color=COLOR_DARK)

    bullets = [
        ("Choosing the Classroom Video File: ", "Play final_silent_subtitled.mp4 for live rehearsal/classroom presentation so all 4–5 speakers see on-screen subtitle timing prompts with zero competing audio. Switch to final_silent_clean.mp4 once the group is off-book, or play final_en_subtitled.mp4 (and clean backup final_en_clean.mp4) if pre-recorded English audio is needed."),
        ("Optional Narrator Split (2 Speakers): ", "If two group members share Narrator duties, Narrator A can cover Part 1 (Cues 01–06, 00:00.0 – 00:54.5) and Narrator B can take over cleanly at Scene 4B (Cues 09, 13–14, 19, 21, starting 01:02.5)."),
        ("Tight Turn-Taking Windows: ", "Dialogue exchanges in Scene 4A (Cues 07–08), Scene 4B (Cues 10–12), and Scene 6 (Cues 15–18) match on-screen lip movements. Watch the silent video once using final_en_subtitled.mp4 as a pacing reference before live classroom delivery."),
        ("Ending Hold (Cue 22): ", "Deliver the final line (\"How much is the monthly pass?\") calmly at 02:12.5 – 02:14.5, then hold silence for the final 2 seconds as the picture fades to black at 02:16.5."),
    ]
    for lead, body in bullets:
        bp = doc.add_paragraph(style="List Bullet")
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        add_run(bp, lead, size=9.0, bold=True, color=COLOR_DARK)
        add_run(bp, body, size=9.0, color=COLOR_DARK)

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_DOCX)

    # Automated verification
    check = Document(OUT_DOCX)
    all_texts = [p.text for p in check.paragraphs]
    for tbl in check.tables:
        for row in tbl.rows:
            for cell in row.cells:
                all_texts.append(cell.text)
    joined = "\n".join(all_texts)
    cjk = re.findall(r"[\u4e00-\u9fff]", joined)
    assert not cjk, f"Found unexpected Chinese characters in .docx: {cjk}"

    spoken_words = sum(len(line.split()) for _, cues in SCENES for _, _, _, line, _ in cues)
    total_cues = sum(len(cues) for _, cues in SCENES)
    assert total_cues == 22, f"Expected 22 spoken cues, got {total_cues}"
    assert spoken_words == 297, f"Expected 297 spoken words, got {spoken_words}"

    print(f"DOCX SAVED: {OUT_DOCX} ({OUT_DOCX.stat().st_size} bytes)")
    print(f"VERIFIED: {len(SCENES)} scenes, {total_cues} spoken cues, {spoken_words} verbatim spoken words, 0 CJK chars.")


if __name__ == "__main__":
    build_docx()
