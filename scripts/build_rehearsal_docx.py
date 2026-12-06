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

SPEAKER_COLORS = {
    "Chiara": RGBColor(0x1D, 0x4E, 0xD8),    # Blue
    "Zimo": RGBColor(0xC2, 0x41, 0x0C),      # Deep Orange
    "Qingyi": RGBColor(0x15, 0x80, 0x3D),    # Forest Green
    "Qianrong": RGBColor(0x0F, 0x76, 0x6E),  # Teal
}

CAST_SUMMARY = [
    (
        "Chiara",
        "Main Narrator + Policy Transition + Option C (Slide 5)",
        "Cues 01–02, 05–07, 10, 14–15, 20, 22 + Slides Bridge & Option C",
        "Warm, articulate documentary pacing; leads story openings and anchors the Option C solution.",
    ),
    (
        "Zimo",
        "Jackie Ma (All 6 Dialogue Lines)",
        "Cues 08, 12, 17, 19, 21, 23",
        "Upbeat & hopeful at the job fair (Cue 08), then progressively understated and deadpan through Cues 19 & 23.",
    ),
    (
        "Qingyi",
        "Relative 1 + Recruiter + Mum + Option B (Slide 4)",
        "Cues 03, 09, 16, 18 + Option B",
        "Bright praise on Cue 03; polite sheepish recruiter on Cue 09; excited then stunned Mum on Cues 16 & 18.",
    ),
    (
        "Qianrong",
        "Relative 2 + Factory Owner + Option A (Slide 3) & Outro",
        "Cues 04, 11, 13 + Option A & Closing Question",
        "Enthusiastic relative quote on Cue 04; direct, matter-of-fact factory owner on Cues 11 & 13.",
    ),
]

# Exact verified v3 timeline cues aligned 1:1 with subtitles/final_en.srt & build_final_deliverables.py
SCENES = [
    (
        "Scene 1 · Opening Title Card & Campus Hook (00:00.0 – 00:17.5 · Shots SH00, SH01)",
        [
            (
                "01",
                "00:00.5 – 00:16.0\n(15.5s)",
                "Chiara",
                "Narrator",
                "Hi everyone! We’re the China Group. Today, we’d like to explore how innovation policy can create better job opportunities for young graduates in China. Let’s start with a story. Meet Jackie Ma.",
                "00:00.0 Dark-blurred Title Card. 00:12.0 Cut to sunlit campus walk on \"Let’s start with a story.\" (00:12.8) -> \"Meet Jackie Ma.\" (00:14.6).",
            ),
        ],
    ),
    (
        "Scene 2 · 985 Admission & Family Chat (00:17.5 – 00:39.0 · Shots SH02-a, SH02-b, SH03)",
        [
            (
                "02",
                "00:18.0 – 00:31.6\n(13.6s)",
                "Chiara",
                "Narrator",
                "When Jackie got into one of China’s elite “985” universities to study automation, his mum shared the program description in the family chat. She highlighted “excellent career prospects.”",
                "00:17.5 Mum photographs admission letter -> 00:23.5 WeChat card (\"his mum shared...\" at 00:24.4) -> 00:28.3 Red circle highlights \"excellent career prospects.\"",
            ),
            (
                "03",
                "00:32.5 – 00:33.8\n(1.3s)",
                "Qingyi",
                "Relative 1",
                "“Great choice!”",
                "00:32.0 Family group chat bubble 1 pops in. Bright, enthusiastic tone.",
            ),
            (
                "04",
                "00:34.4 – 00:38.6\n(4.2s)",
                "Qianrong",
                "Relative 2 / Narrator",
                "“AI, robots… everyone’s going to need you!” his relatives said.",
                "Chat bubbles 2–3 pop in sequentially; enthusiastic quote tapering calmly into \"his relatives said.\"",
            ),
        ],
    ),
    (
        "Scene 3 · Final Project & Cancelled Interview (00:39.0 – 01:01.4 · Shots SH04, SH05-a, SH05-b)",
        [
            (
                "05",
                "00:39.4 – 00:47.8\n(8.4s)",
                "Chiara",
                "Narrator",
                "Four years later, Jackie graduated with a robotic arm project under his belt. He had built and tested the arm himself.",
                "00:39.0 University lab: orange robotic arm rotates part; Jackie inspects. Brief pause at 00:44.3.",
            ),
            (
                "06",
                "00:48.4 – 01:00.8\n(12.4s)",
                "Chiara",
                "Narrator",
                "A robotics company saw his project video and invited him to interview for a job testing prototypes. But the night before the interview, they cancelled. The research funding hadn’t come through.",
                "00:48.0 Late-night desk lamp & notebook -> 00:54.9 Cut to phone cancellation notice (\"But the night before...\" at 00:55.1 -> 1.0s beat -> 00:58.8 \"The research funding...\").",
            ),
        ],
    ),
    (
        "Scene 4A · Job Fair Booth (01:01.4 – 01:14.9 · Shots SH06, SH07)",
        [
            (
                "07",
                "01:01.8 – 01:06.5\n(4.7s)",
                "Chiara",
                "Narrator",
                "At a job fair, Jackie spotted a video of a robotic arm sorting parts.",
                "01:01.4 Crowded job fair hall; Jackie spots a robotic arm demo screen and lights up.",
            ),
            (
                "08",
                "01:07.3 – 01:10.4\n(3.1s)",
                "Zimo",
                "Jackie",
                "“I tested one of those at university! Is that your factory?”",
                "01:06.9 Cut to booth two-shot. Jackie gestures excitedly toward the monitor.",
            ),
            (
                "09",
                "01:11.0 – 01:14.4\n(3.4s)",
                "Qingyi",
                "Recruiter",
                "“That’s the supplier’s demo. We’re still saving up for one.”",
                "Polite, slightly awkward smile with a gentle head shake.",
            ),
        ],
    ),
    (
        "Scene 4B · Factory Interview & Crated Robotic Arm (01:14.9 – 01:35.2 · Shots SH08, SH09)",
        [
            (
                "10",
                "01:15.3 – 01:26.8\n(11.5s)",
                "Chiara",
                "Narrator",
                "A few days later, Jackie went to another factory for an interview. The owner showed him the same model he’d seen in the video, still in its crate beside the old production line.",
                "01:14.9 Slow walk down factory aisle past wooden crate & wrapped orange arm. Brief pause after \"interview.\" (01:20.0).",
            ),
            (
                "11",
                "01:27.6 – 01:29.2\n(1.6s)",
                "Qianrong",
                "Factory Owner",
                "“Can you set up our production line?”",
                "01:27.1 Cut to owner & Jackie beside crated arm. Direct, no-nonsense tone.",
            ),
            (
                "12",
                "01:31.1 – 01:32.1\n(1.0s)",
                "Zimo",
                "Jackie",
                "“With some training.”",
                "1.9s visual pause as Jackie hesitates, then answers honestly.",
            ),
            (
                "13",
                "01:32.4 – 01:34.3\n(1.9s)",
                "Qianrong",
                "Factory Owner",
                "“We need someone who can do it already.”",
                "Owner shakes head immediately; firm, pragmatic closing beat.",
            ),
        ],
    ),
    (
        "Scene 5 · Dorm Group Chat (01:35.2 – 01:45.7 · Shot SH10)",
        [
            (
                "14",
                "01:35.6 – 01:45.3\n(9.7s)",
                "Chiara",
                "Narrator",
                "Jackie texted his old roommates. “I studied the right thing. All I needed was three years of work experience before graduation.”",
                "01:35.2 Dark-mode WeChat dorm chat animation. Dry, ironic tone on the last sentence (01:40.7).",
            ),
        ],
    ),
    (
        "Scene 6 · Morning Commute & Dinner Table Twist (01:45.7 – 02:00.7 · Shots SH11, SH12)",
        [
            (
                "15",
                "01:46.1 – 01:50.1\n(4.0s)",
                "Chiara",
                "Narrator",
                "Soon, Jackie was leaving home with his laptop. His mum beamed.",
                "01:45.7 Morning apartment: Jackie walks out past camera; pause -> \"His mum beamed.\" (01:48.9) on mum smiling.",
            ),
            (
                "16",
                "01:51.8 – 01:53.1\n(1.3s)",
                "Qingyi",
                "Mum",
                "“How much do you make?”",
                "01:50.7 Cut to warm family dinner table. Mum leans in excitedly.",
            ),
            (
                "17",
                "01:54.3 – 01:55.3\n(1.0s)",
                "Zimo",
                "Jackie",
                "“Thirty yuan a day.”",
                "Calm, completely deadpan delivery.",
            ),
            (
                "18",
                "01:56.2 – 01:57.5\n(1.3s)",
                "Qingyi",
                "Mum",
                "“That’s all they pay you?”",
                "Mum blinks in disbelief; shocked rising inflection.",
            ),
            (
                "19",
                "01:58.6 – 02:00.5\n(1.9s)",
                "Zimo",
                "Jackie",
                "“No. That’s what I pay them.”",
                "KEY PUNCHLINE: 1.1s beat before answering; completely calm, matter-of-fact.",
            ),
        ],
    ),
    (
        "Scene 7 · Pretend-to-Work Office & Day Pass (02:00.7 – 02:12.3 · Shots SH13, SH14)",
        [
            (
                "20",
                "02:01.2 – 02:06.8\n(5.6s)",
                "Chiara",
                "Narrator",
                "He’d rented a desk at a “pretend-to-work” office. They offered him a monthly pass.",
                "02:00.7 Bright minimalist coworking office; Jackie types with white reception behind him.",
            ),
            (
                "21",
                "02:09.1 – 02:11.7\n(2.6s)",
                "Zimo",
                "Jackie",
                "“Just one day. I might find a job tomorrow.”",
                "02:07.2 Cut to reception counter. 1.9s visual setup as receptionist hands card -> quiet hope.",
            ),
        ],
    ),
    (
        "Scene 8 · Civil Service Exam & Monthly Pass Finale (02:12.3 – 02:27.3 · Shots SH15-a, SH15-b, SH16)",
        [
            (
                "22",
                "02:12.7 – 02:20.6\n(7.9s)",
                "Chiara",
                "Narrator",
                "A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand.",
                "02:12.3 Dusk dining table: dad slides exam book -> 02:16.5 Cut to coworking lobby (\"The next morning...\" at 02:16.6).",
            ),
            (
                "23",
                "02:23.3 – 02:25.3\n(2.0s)",
                "Zimo",
                "Jackie",
                "“How much is the monthly pass?”",
                "02:20.7 Cut to reception close-up: Jackie sets book on counter (02:21.4), delivers final mic-drop line. Picture holds & fades to black (02:25.3–02:27.3).",
            ),
        ],
    ),
]

POLICY_SECTION = [
    (
        "P1",
        "~30s",
        "Chiara",
        "Policy Bridge\n(Transition)",
        "Jackie’s story reflects a wider mismatch. China leads the world in industrial scaling, yet urban youth unemployment remains stubbornly high, hitting 17.2 percent in late 2026 [verify year]. Innovation does not automatically create good jobs. To get companies to actually hire graduates like Jackie, China needs to rethink how it allocates additional innovation funding.\n\nTo address Jackie’s issue, there are three policy options China can consider:",
        "Deliver immediately after the video fades to black at 02:27.3 (switch screen to Policy Overview slide). Note: tightened final clause grammar from \"can consider are:\".",
    ),
    (
        "P2",
        "~22s",
        "Qianrong",
        "Option A\n(Slide 3)",
        "First, Option A: Frontier R&D Grants, like China’s National Key R&D Programs. This funds Company One’s cutting-edge robotics lab. Great for prestige, but from a company’s view, it’s super capital-intensive. It favors big state-backed giants and hires maybe two PhDs—leaving everyday engineering grads like Jackie behind.",
        "Advance to Slide 3 (Option A — Frontier R&D Grants). Emphasize the contrast between prestige and graduate hiring.",
    ),
    (
        "P3",
        "~22s",
        "Qingyi",
        "Option B\n(Slide 4)",
        "Second, Option B: Direct SME Subsidies, like R&D tax super-deductions or equipment renewal programs. This gives Company Two cash to buy that robotic arm. The catch? Cash doesn't buy know-how. Under brutal price wars, factories often buy labor-saving machines and hire fewer people—or leave the robot stuck in a crate, like Company Three.",
        "Advance to Slide 4 (Option B — Direct SME Subsidies). Callback smoothly to \"stuck in a crate, like Company Three.\"",
    ),
    (
        "P4",
        "~22s",
        "Chiara",
        "Option C\n(Slide 5)",
        "That’s where Option C: SME Tech Extension Services comes in, building on China’s digital transformation pilot cities. Instead of just handing out cash, regional tech hubs send engineers to help Company Three unbox the robot and modernize its line. This removes the trial-and-error risk—and once running, they actually need digital-savvy grads like Jackie to operate it.",
        "Advance to Slide 5 (Option C — SME Tech Extension Services). Confident, constructive tone closing the argument.",
    ),
    (
        "P5",
        "~6s",
        "Qianrong",
        "Closing Prompt",
        "With limited funds, China can only prioritize one path. What do you think? Let us know in your feedback!",
        "Direct eye contact with audience / class to open Q&A and feedback.",
    ),
]


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=75, bottom=75, left=100, right=100):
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


def add_run(p, text: str, size: float = 9.2, bold: bool = False, italic: bool = False, color: RGBColor = COLOR_DARK):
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
        if len(row.cells) == len(widths_cm) and (len(widths_cm) == 1 or row.cells[0]._tc is not row.cells[1]._tc):
            for idx, w in enumerate(widths_cm):
                row.cells[idx].width = Cm(w)
        else:
            row.cells[0].width = Cm(sum(widths_cm))


def build_docx():
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.4)
    section.bottom_margin = Cm(1.4)
    section.left_margin = Cm(1.4)
    section.right_margin = Cm(1.4)

    hdr = section.header
    hp = hdr.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(hp, "GLA 1011 · China Group — Rehearsal Script & Timeline", size=8.5, color=COLOR_MUTED)

    ftr = section.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_page_number_field(fp)

    # Title & Quick Reference
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    add_run(p_title, "GLA 1011 AV Presentation — Rehearsal Script & Timeline", size=16.5, bold=True, color=COLOR_DARK)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(8)
    add_run(p_sub, "China Group · Innovation Policy & Youth Employment in China (“Meet Jackie Ma”)", size=10.5, italic=True, color=COLOR_MUTED)

    meta_tbl = doc.add_table(rows=2, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta_tbl)
    meta_items = [
        ("Short Film Runtime", "02:27.3 (147.3 seconds)  |  1280×720 (16:9) · 24 fps"),
        ("Total Structure", "Part 1 Film (8 Scenes, 23 Spoken Cues)  +  Part 2 Policy Slides (~1m 40s, 5 Cues)"),
        ("Live Voiceover Video", "final_silent_subtitled.mp4 (silent + on-screen subtitle prompts) or final_silent_clean.mp4"),
        ("Full AI Audio Reference", "final_en_subtitled.mp4 (with AI voiceover for timing practice) / final_en_clean.mp4"),
    ]
    for idx, (lbl, val) in enumerate(meta_items):
        r, c = divmod(idx, 2)
        cell = meta_tbl.cell(r, c)
        set_cell_shading(cell, COLOR_META_BG)
        set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, f"{lbl}: ", size=8.6, bold=True, color=COLOR_DARK)
        add_run(p, val, size=8.6, color=COLOR_DARK)
    set_col_widths(meta_tbl, [9.1, 9.1])

    # Section 1: Team Cast & Role Assignment
    p_h2_cast = doc.add_paragraph()
    p_h2_cast.paragraph_format.space_before = Pt(10)
    p_h2_cast.paragraph_format.space_after = Pt(4)
    add_run(p_h2_cast, "1. Group Role Assignment Summary", size=11.5, bold=True, color=COLOR_DARK)

    cast_tbl = doc.add_table(rows=1 + len(CAST_SUMMARY), cols=4)
    cast_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(cast_tbl)
    cast_headers = ["Speaker", "Assigned Parts", "Cue Numbers", "Delivery Notes"]
    hdr_row = cast_tbl.rows[0]
    repeat_header_row(hdr_row)
    keep_row_together(hdr_row)
    for idx, text in enumerate(cast_headers):
        cell = hdr_row.cells[idx]
        set_cell_shading(cell, COLOR_HEADER_BG)
        set_cell_margins(cell, top=70, bottom=70, left=85, right=85)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, text, size=8.6, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for row_idx, (speaker, parts, cue_refs, note) in enumerate(CAST_SUMMARY, 1):
        row = cast_tbl.rows[row_idx]
        keep_row_together(row)
        bg = COLOR_STRIPE_BG if row_idx % 2 == 0 else "FFFFFF"
        vals = [(speaker, True, SPEAKER_COLORS[speaker]), (parts, False, COLOR_DARK), (cue_refs, False, COLOR_MUTED), (note, False, COLOR_DARK)]
        for c_idx, (txt, is_b, col) in enumerate(vals):
            cell = row.cells[c_idx]
            if bg != "FFFFFF":
                set_cell_shading(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=85, right=85)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_run(p, txt, size=8.6, bold=is_b, color=col)
    set_col_widths(cast_tbl, [2.1, 4.7, 3.6, 7.8])

    # Section 2: Part 1 Short Film Rehearsal Script & Timeline
    p_h2_script = doc.add_paragraph()
    p_h2_script.paragraph_format.space_before = Pt(11)
    p_h2_script.paragraph_format.space_after = Pt(4)
    add_run(p_h2_script, "2. Part 1 — Short Film Rehearsal Script & Timecode (00:00.0 – 02:27.3)", size=11.5, bold=True, color=COLOR_DARK)

    script_tbl = doc.add_table(rows=1, cols=5)
    script_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(script_tbl)

    col_widths = [1.0, 2.4, 2.5, 7.6, 4.7]
    shdr = script_tbl.rows[0]
    repeat_header_row(shdr)
    keep_row_together(shdr)
    for idx, label in enumerate(["Cue", "Timecode", "Speaker / Role", "Spoken Line (Verbatim English)", "Visual Cue & Delivery Notes"]):
        cell = shdr.cells[idx]
        set_cell_shading(cell, COLOR_HEADER_BG)
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, label, size=8.6, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for scene_title, cues in SCENES:
        s_row = script_tbl.add_row()
        keep_row_together(s_row)
        merged = s_row.cells[0].merge(s_row.cells[4])
        set_cell_shading(merged, COLOR_SCENE_BG)
        set_cell_margins(merged, top=55, bottom=55, left=80, right=80)
        sp = merged.paragraphs[0]
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(0)
        add_run(sp, scene_title, size=8.8, bold=True, color=COLOR_DARK)

        for cue_idx, (cue_no, tc, speaker, role_lbl, line, notes) in enumerate(cues):
            row = script_tbl.add_row()
            keep_row_together(row)
            bg = COLOR_STRIPE_BG if cue_idx % 2 == 1 else "FFFFFF"
            specs = [
                (cue_no, True, COLOR_DARK, WD_ALIGN_PARAGRAPH.CENTER),
                (tc, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
                (f"{speaker}\n({role_lbl})", True, SPEAKER_COLORS[speaker], WD_ALIGN_PARAGRAPH.LEFT),
                (line, False, COLOR_DARK, WD_ALIGN_PARAGRAPH.LEFT),
                (notes, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
            ]
            for c_idx, (txt, is_b, col, align) in enumerate(specs):
                cell = row.cells[c_idx]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                if bg != "FFFFFF":
                    set_cell_shading(cell, bg)
                set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
                p = cell.paragraphs[0]
                p.alignment = align
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.12
                add_run(p, txt, size=8.9 if c_idx == 3 else 8.2, bold=is_b, color=col)

    set_col_widths(script_tbl, col_widths)

    # Section 3: Part 2 Post-Video Live Presentation Script — Policy Options
    p_h2_policy = doc.add_paragraph()
    p_h2_policy.paragraph_format.space_before = Pt(12)
    p_h2_policy.paragraph_format.space_after = Pt(4)
    add_run(p_h2_policy, "3. Part 2 — Post-Video Live Presentation Script: Policy Options (Slides 3–5)", size=11.5, bold=True, color=COLOR_DARK)

    pol_tbl = doc.add_table(rows=1 + len(POLICY_SECTION), cols=5)
    pol_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(pol_tbl)
    phdr = pol_tbl.rows[0]
    repeat_header_row(phdr)
    keep_row_together(phdr)
    for idx, label in enumerate(["Step", "Est. Time", "Speaker / Slide", "Spoken Script (English)", "Slide & Presentation Notes"]):
        cell = phdr.cells[idx]
        set_cell_shading(cell, COLOR_HEADER_BG)
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, label, size=8.6, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for idx, (step_no, est, speaker, sec_lbl, text, note) in enumerate(POLICY_SECTION, 1):
        row = pol_tbl.rows[idx]
        keep_row_together(row)
        bg = COLOR_STRIPE_BG if idx % 2 == 0 else "FFFFFF"
        specs = [
            (step_no, True, COLOR_DARK, WD_ALIGN_PARAGRAPH.CENTER),
            (est, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
            (f"{speaker}\n({sec_lbl})", True, SPEAKER_COLORS[speaker], WD_ALIGN_PARAGRAPH.LEFT),
            (text, False, COLOR_DARK, WD_ALIGN_PARAGRAPH.LEFT),
            (note, False, COLOR_MUTED, WD_ALIGN_PARAGRAPH.LEFT),
        ]
        for c_idx, (txt, is_b, col, align) in enumerate(specs):
            cell = row.cells[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            if bg != "FFFFFF":
                set_cell_shading(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = align
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            add_run(p, txt, size=8.9 if c_idx == 3 else 8.2, bold=is_b, color=col)
    set_col_widths(pol_tbl, col_widths)

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_DOCX)

    # Verification
    check = Document(OUT_DOCX)
    all_texts = [p.text for p in check.paragraphs]
    for tbl in check.tables:
        for row in tbl.rows:
            for cell in row.cells:
                all_texts.append(cell.text)
    cjk = re.findall(r"[\u4e00-\u9fff]", "\n".join(all_texts))
    assert not cjk, f"Found unexpected CJK characters: {cjk}"

    film_cues = sum(len(cues) for _, cues in SCENES)
    assert film_cues == 23, f"Expected 23 short-film cues, got {film_cues}"
    print(f"DOCX SAVED: {OUT_DOCX} ({OUT_DOCX.stat().st_size} bytes)")
    print(f"VERIFIED: {len(SCENES)} film scenes, {film_cues} film cues, {len(POLICY_SECTION)} policy cues, 0 CJK chars.")


if __name__ == "__main__":
    build_docx()
