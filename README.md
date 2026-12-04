# AI 短剧制作工作台（script-to-video）

本仓库用于将文字脚本系统化制作成高完成度的 AI 短剧演示（当前项目：**GLA 1011 AV Presentation**），并沉淀可复用的 Agent 短剧生产标准流程。

---

## 一、核心规范与配置

- 协作流程与原则：[AGENTS.md](AGENTS.md)
- 原脚本逐字归档：[scripts/source-script.md](scripts/source-script.md)
- 项目级 MCP 配置：[`.agents/mcp_config.json`](.agents/mcp_config.json)（[`.agents/`](.agents/)）

---

## 二、阶段文档（[`docs/`](docs/)）

| 阶段 | 文档 | 当前状态 |
| :--- | :--- | :--- |
| 阶段 1 · 立项对焦 | [docs/01-director-treatment.md](docs/01-director-treatment.md) | `v1.1` · Gate 1 已确认锁定 |
| 阶段 2 · 资产圣经 | [docs/02-asset-bible.md](docs/02-asset-bible.md) | `v1.1` · 7 张基准图待验收 |
| 阶段 3 · 音频驱动分镜 | `docs/03-storyboard.md` | 待生成（Gate 2 通过后产出） |
| 阶段 5 · 逐镜质检日志 | `docs/04-qc-log.md` | 待生成（视频阶段创建） |
| 实战经验沉淀 | `docs/lessons.md` | 按需创建（产生首条经验时写入） |

---

## 三、已产出资产与试音素材

### 1. 基准定妆 / 场景 / 道具图（[`assets/`](assets/)）
- 小林 · 面试衬衫态（`CHAR_XIAOLIN` 主图）：[assets/char_xiaolin_s1_front.png](assets/char_xiaolin_s1_front.png)
- 小林 · 日常卫衣态（`CHAR_XIAOLIN` 副图）：[assets/char_xiaolin_s2_daily.png](assets/char_xiaolin_s2_daily.png)
- 爸爸（`CHAR_DAD`）：[assets/char_dad.png](assets/char_dad.png)
- 妈妈（`CHAR_MOM`）：[assets/char_mom.png](assets/char_mom.png)
- 家中餐厅空镜（`LOC_DINING_ROOM`）：[assets/loc_dining_room.png](assets/loc_dining_room.png)
- 假装上班公司空镜（`LOC_FAKE_OFFICE`）：[assets/loc_fake_office.png](assets/loc_fake_office.png)
- 《行政职业能力测验》道具特写（`PROP_XINGCE_BOOK`）：[assets/prop_xingce_book.png](assets/prop_xingce_book.png)

### 2. 旁白音色试听（[`audio/`](audio/) · [`audio/auditions/`](audio/auditions/)）
- 模型：`mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit`（本地 `uv` + `mlx-audio`）
- 样条 1（`vivian` 纪录片旁白风 · `18.40s`）：[audio/auditions/qwen3_1_vivian_documentary.wav](audio/auditions/qwen3_1_vivian_documentary.wav)
- 样条 2（`serena` 沉静故事女声 · `17.28s`）：[audio/auditions/qwen3_2_serena_calm.wav](audio/auditions/qwen3_2_serena_calm.wav)
- 样条 3（`vivian` 亲切口语讲述风 · `21.68s`）：[audio/auditions/qwen3_3_vivian_storytelling.wav](audio/auditions/qwen3_3_vivian_storytelling.wav)

### 3. 最小分片样本交付物（结局 · 掏出《行测》问月卡）
- **成片交付（[`output/`](output/)）**：
  - 原始无字幕混音版（`1080p` / `24fps` / `15.04s`）：[output/pilot_ending_clean.mp4](output/pilot_ending_clean.mp4)
  - 嵌入英文字幕版（`1080p` / `24fps` / `15.04s`）：[output/pilot_ending_subtitled.mp4](output/pilot_ending_subtitled.mp4)
- **样本过程资产**：
  - 可灵原生无水印源片：[shots/videos/pilot_ending_raw.mp4](shots/videos/pilot_ending_raw.mp4)
  - 样本英文字幕轴：[subtitles/pilot_ending_en.srt](subtitles/pilot_ending_en.srt)
  - 样本首帧锚图：[shots/keyframes/pilot_ending_start.png](shots/keyframes/pilot_ending_start.png)（`1672x941`）
  - 样本旁白音频（[`audio/pilot/`](audio/pilot/)）：[pilot_narration_full.wav](audio/pilot/pilot_narration_full.wav)（`11.34s`）、[pilot_n1.wav](audio/pilot/pilot_n1.wav)（`4.08s`）、[pilot_n2.wav](audio/pilot/pilot_n2.wav)（`4.72s`）、[pilot_n3.wav](audio/pilot/pilot_n3.wav)（`1.84s`）

---

## 四、后续生产目录（按阶段创建并同步更新链接）

- [`scripts/`](scripts/) — 原脚本归档（[source-script.md](scripts/source-script.md)）、Qwen3-TTS 试音脚本（[audition_qwen3_tts.py](scripts/audition_qwen3_tts.py)）、样本旁白脚本（[generate_pilot_narration.py](scripts/generate_pilot_narration.py)）、样本合成与字幕烧录脚本（[build_pilot_deliverables.py](scripts/build_pilot_deliverables.py)）
- `ui/` — 程序化生成的微信群聊天动效等纯文字 UI 资产（阶段 4 创建）
- [`shots/`](shots/) · [`shots/keyframes/`](shots/keyframes/) · [`shots/videos/`](shots/videos/) — 各镜首尾帧锚图与视频成品
- [`subtitles/`](subtitles/) — 中英对照与定稿 `.srt` 英文字幕
- [`output/`](output/) — 无字幕母版、硬字幕成片与外挂字幕交付包
- `.agents/skills/` — 从本流程凝练的可复用短剧制作 Skills
