# AI 短剧制作工作台（script-to-video）

本仓库用于将文字脚本系统化制作成高完成度的 AI 短剧演示（当前项目：**GLA 1011 AV Presentation**），并沉淀可复用的 Agent 短剧生产标准流程。

---

## 一、核心规范与配置

- 协作流程与原则：[AGENTS.md](AGENTS.md)
- 英文定稿正式生产脚本（`v2` · 21 段 / 296 词）：[scripts/source-script-v2.md](scripts/source-script-v2.md)
- 中文原始脚本归档（`v1` 历史留档）：[scripts/source-script.md](scripts/source-script.md)
- 项目级 MCP 配置：[`.agents/mcp_config.json`](.agents/mcp_config.json)（[`.agents/`](.agents/)）

---

## 二、阶段文档（[`docs/`](docs/)）

| 阶段 | 文档 | 当前状态 |
| :--- | :--- | :--- |
| 阶段 1 · 立项对焦 | [docs/01-director-treatment.md](docs/01-director-treatment.md) | `v1.1` · 核心规格（已调整为英文配音 + 720p 路线） |
| 阶段 2 · 资产圣经 | [docs/02-asset-bible.md](docs/02-asset-bible.md) | `v1.2` · `CHAR_XIAOLIN` (`328287420204216`) + `CHAR_MOM` (`328414787208267`) 已入库 |
| 阶段 3 · 音频驱动分镜与预算 | [docs/03-storyboard.md](docs/03-storyboard.md) | `Gate 3` · 11 段英文旁白实测定轴 + 全 Kling 双账号预算已确认 |
| 阶段 4 · 首帧锚图与 UI 动效 | [`shots/keyframes/`](shots/keyframes/) · [`ui/`](ui/) | `Gate 4` ✅ · 14 张首帧锚图 + 4 套程序化微信/通知动效已验收 |
| 阶段 5 · 逐镜质检日志 | [docs/04-qc-log.md](docs/04-qc-log.md) | `Gate 5` ✅ · 全片 16 镜素材全部验收通过（含 `SH05-a v2` 返修与 `SH15-b` 去头方案） |
| 阶段 6 · 全片成品交付 | [`output/`](output/) · [docs/04-qc-log.md](docs/04-qc-log.md) | `Gate 6` ✅ · `02:16.49` 四版本成片、`.srt` 与全英文排练脚本 `.docx` 已终验定版 |
| 实战经验沉淀 | [docs/lessons.md](docs/lessons.md) | 已持续更新（含 `v4_0_flash` 控跳变、切分 B-roll 与混音防衰减经验） |

---

## 三、已产出资产与试音素材

### 1. 基准定妆 / 场景 / 道具图（[`assets/`](assets/)）
- Jackie / 小林 · 面试衬衫态（`CHAR_XIAOLIN` 主图 · `element_id: 328287420204216`）：[assets/char_xiaolin_s1_front.png](assets/char_xiaolin_s1_front.png)
- Jackie / 小林 · 日常卫衣态（`CHAR_XIAOLIN` 副图）：[assets/char_xiaolin_s2_daily.png](assets/char_xiaolin_s2_daily.png)
- 爸爸（`CHAR_DAD`）：[assets/char_dad.png](assets/char_dad.png)
- 妈妈（`CHAR_MOM`）：[assets/char_mom.png](assets/char_mom.png)
- 家中餐厅空镜（`LOC_DINING_ROOM`）：[assets/loc_dining_room.png](assets/loc_dining_room.png)
- 假装上班公司空镜（`LOC_FAKE_OFFICE`）：[assets/loc_fake_office.png](assets/loc_fake_office.png)
- 《行政职业能力测验》道具特写（`PROP_XINGCE_BOOK`）：[assets/prop_xingce_book.png](assets/prop_xingce_book.png)

### 2. 英文声线定版与全片旁白（[`audio/`](audio/)）
- **定版旁白试音保留（[`audio/auditions_en/`](audio/auditions_en/)）**：[en_narrator_3_sohee_warm.wav](audio/auditions_en/en_narrator_3_sohee_warm.wav)（`Sohee` · `13.12s`）
- **全片 11 段定稿英文旁白（[`audio/narration_en/`](audio/narration_en/)，合计 `88.56s`，`0` Kling 积分）**：
  - `N01`–`N11` 已由本地 `mlx-audio` Qwen3-TTS 生成落盘，逐段时长见 [docs/03-storyboard.md](docs/03-storyboard.md)。

### 3. 阶段 6 最终成片与分享排练交付包（[`output/`](output/) · `02:16.49` / `1280×720` / `24fps`）
- **全英文小组分享与排练脚本（打印版 `.docx`）**：[output/GLA_1011_Rehearsal_Script_and_Timeline.docx](output/GLA_1011_Rehearsal_Script_and_Timeline.docx)（含 5 角色分工汇总、8 场 22 条精确时间码台词及表演提示，已纳入 Git 同步）
- **主力英文完整版（硬字幕 · 教室播映主文件，本地保留）**：[output/final_en_subtitled.mp4](output/final_en_subtitled.mp4)（`33.38 MB` · `Sohee` 旁白 + 5 段 Kling 原生英文对白 + 37 条英文字幕）
- **英文无字幕混音母版（本地保留）**：[output/final_en_clean.mp4](output/final_en_clean.mp4)（`45.90 MB`）
- **现场真人配音无音频版（纯画面 · `-an`，本地保留）**：[output/final_silent_clean.mp4](output/final_silent_clean.mp4)（`43.03 MB`）
- **现场真人配音无音频版（含英文字幕 · `-an`，本地保留）**：[output/final_silent_subtitled.mp4](output/final_silent_subtitled.mp4)（`30.52 MB`）
- **外挂英文字幕**：[subtitles/final_en.srt](subtitles/final_en.srt)（`37` 条波形精确对轴，已纳入 Git 同步）

---

## 四、脚本与后续生产目录

- [`scripts/`](scripts/) — 全片总装脚本（[build_final_deliverables.py](scripts/build_final_deliverables.py)）、全英文排练脚本导出（[build_rehearsal_docx.py](scripts/build_rehearsal_docx.py)）、定稿脚本（[source-script-v2.md](scripts/source-script-v2.md)、[source-script.md](scripts/source-script.md)）、全片英文旁白脚本（[generate_full_en_narration.py](scripts/generate_full_en_narration.py)）、UI 动效生成脚本（[build_ui_animations.py](scripts/build_ui_animations.py)）
- [`ui/`](ui/) — 程序化虚化背景微信群/通知动效（`1280x720`, `24fps`，本地保留）：[ui_sh02b_family_highlight.mp4](ui/ui_sh02b_family_highlight.mp4)（`8.50s`）、[ui_sh03_family_chat.mp4](ui/ui_sh03_family_chat.mp4)（`7.00s`）、[ui_sh05b_cancel_notice.mp4](ui/ui_sh05b_cancel_notice.mp4)（`6.00s`）、[ui_sh10_dorm_chat.mp4](ui/ui_sh10_dorm_chat.mp4)（`10.50s`）
- [`shots/`](shots/) · [`shots/keyframes/`](shots/keyframes/) · [`shots/videos/`](shots/videos/) — 全部 15 张首帧锚图（已纳入 Git）+ 15 个定稿分镜视频（本地保留）
- [`subtitles/`](subtitles/) — 实测对轴 `.srt` 英文字幕
- [`output/`](output/) — 全英文排练脚本 `.docx` + 本地保留的四版本最终成片
- `.agents/skills/` — 从本流程凝练的可复用短剧制作 Skills
