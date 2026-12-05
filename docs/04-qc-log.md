# 阶段 5：逐镜视频生成与质检日志（`docs/04-qc-log.md`）

记录所有实拍视频分片的 Kling 生成参数、积分开销、音轨波形实测窗口与逐帧视觉质检结果。采用 **逐条出片 → 逐条听审观片 → 确认过关再投下一条** 机制。

---

## 一、已完成生成分片台账

| 镜号 | 视频文件 | 模型与参数 | `generationId` | 实测消耗积分 | 实测语音窗口（RMS） | 视觉与音画质检（QC） | 当前状态 |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| **`SH09`**（S4B 工厂木箱对白） | [pilot_s4_v2_8s_raw.mp4](../shots/videos/pilot_s4_v2_8s_raw.mp4) | `kling-video-v4_0` · `720p` · `16:9` · `8s` · `enable_audio=true` | `ATy4ioXPAm3fkfAxVG8J97qF-UE9u8LkK5BOhYYuNbNI1fQxl_9VkvQ1yOT47n55dbk8Urh3` | `80.0`（试片阶段已结算） | `0.50–2.05s`（厂长）<br>`4.00–4.95s`（Jackie）<br>`5.25–7.15s`（厂长） | 双方轮替说话、手势与口型精确对应，机械臂/木箱与角色零漂移 | **`passed`** ✅ |
| **`SH14`**（S7 假装上班前台“先住一天”） | [sh14_reception_daypass_raw.mp4](../shots/videos/sh14_reception_daypass_raw.mp4) | `kling-video-v4_0` · `720p` · `16:9` · `5s` · `enable_audio=true` | `AVVQftTYHrHYaOMeLyUtpZjbZrJvll2tODE74Gh6IIZcnDkf25pp-MsJw7vxwVll_yAp53vx` | `50.0`（账号 1 余额 `197.0`） | `1.75–2.50s`（*"Just one day."*）<br>`3.25–4.50s`（*"I might find a job tomorrow."*） | 抽帧 `1.0s` / `2.5s` / `4.2s` 核查：Jackie 握手机手部自然、女前台双手稳定平放台面，仅 Jackie 开口说话，无多余文字水印 | **`passed`** ✅ |
| **`SH07`**（S4A 招聘会展位双人对白） | [sh07_jobfair_booth_raw.mp4](../shots/videos/sh07_jobfair_booth_raw.mp4) | `kling-video-v4_0` · `720p` · `16:9` · `8s` · `enable_audio=true` | `AXtcJcFb7b96ZQ8b7526qXz_h1PozBAx6j11UZKBqPjde0ry_0tAXNE-Ea0UDT7ShRBUD9RJ` | `80.0`（账号 1 余额 `117.0`） | `0.25–2.00s` + `2.50–3.50s`（Jackie）<br>`4.00–5.50s` + `6.25–7.50s`（招聘官） | 抽帧 `1.5s` / `3.5s` / `5.5s` / `7.5s` 核查：Jackie 热切比划双手十指自然、后景机械臂屏幕稳定、招聘官接话笑容尴尬克制，轮替口型清晰，无多余文字水印 | **`passed`** ✅ |
| **`SH12`**（S6 餐桌“一天三十”四回合反转） | [sh12_dining_table_twist_raw.mp4](../shots/videos/sh12_dining_table_twist_raw.mp4) | `kling-video-v4_0` · `720p` · `16:9` · `10s` · `enable_audio=true`（双绑定 `CHAR_XIAOLIN` + `CHAR_MOM`） | `AWgplERquXw2f_Pn2W1fcOKQcmLwQEoQgd455pVCMsGIO1KCIDKGuSQsYLVY5RZ82plReL0A` | `100.0`（账号 1 余额 `17.0`） | `1.00–2.50s`（妈妈 Q1）<br>`3.50–4.75s`（Jackie A1）<br>`5.50–6.75s`（妈妈 Q2）<br>`8.00–8.25s` + `8.75–9.85s`（Jackie A2） | 抽帧 `1.2s` / `3.5s` / `5.8s` / `8.2s` / `9.7s` 核查：四回合轮替口型极准，妈妈从欣喜笑容转为皱眉错愕眼神极到位，Jackie 结尾微露冷幽默表情，餐具与人物高度稳定，无多余字幕水印 | **`passed`** ✅ |
| **`SH16`**（S8 终局放《行测》问月卡） | [sh16_reception_monthly_raw.mp4](../shots/videos/sh16_reception_monthly_raw.mp4) | `kling-video-v4_0` · `720p` · `16:9` · `5s` · `enable_audio=true`（账号 2 `CHAR_XIAOLIN: 328419592255775`） | `AWZ5Mr1KnfNqNj_kLZjSZKwIrMkzqT2yVwMvN6Q2g8gvpoXT_4oF5MJCeW_TM4zBLqmQCD3k` | `50.0`（账号 2 余额 `550.0`） | `0.50–0.75s`（书落桌声）<br>`2.75–4.15s`（*"How much is the monthly pass?"*）<br>`4.25–5.04s`（静默定格） | 抽帧 `1.0s` / `2.5s` / `4.2s` 核查：Jackie 放书双手自然、《行测》封面稳定清晰，问完月卡后定格眼神克制平实，底部干净无多余字幕 | **`passed`** ✅ |
| **`SH01`**（S1 校园林荫道开场 B-roll） | [sh01_campus_intro_raw.mp4](../shots/videos/sh01_campus_intro_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `7s` · `enable_audio=false` | `AcwqVPHaeCuG98lQIcb25Ua7DI2ARGxoCRDp-R9PXnJ4Y2UdyVnt0oFqAC1XuYwvYKbuXDUE` | `42.0`（账号 2 余额 `508.0`） | `N/A`（无对白旁白 B-roll） | 抽帧 `1.0s` / `3.5s` / `6.0s` 核查：主角面部与服饰 0 漂移、全程闭口淡定微笑步行、后景学生走动与梧桐阳光教学楼稳固无闪烁，底部干净 | **`passed`** ✅ |
| **`SH02-a`**（S2 妈妈拍录取通知书） | [sh02a_admission_dining_raw.mp4](../shots/videos/sh02a_admission_dining_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `6s` · `enable_audio=false`（绑定 `CHAR_MOM`） | `AfF1C9T-wyPQ-Jijm3mYJK0mPYa-0pGArf12RhvSNdkM0HLCRZJlJ5SxKxcfWb15YD3adzKe` | `36.0` | `N/A`（旁白 B-roll） | 抽帧 `1.5s` / `4.5s` 核查：先拍妈妈持手机开心拍照，后切入手机屏幕轻点（小瑕疵已接受），手指自然、全程闭口，完美衔接 `ui_sh02b` | **`passed`** ✅ |
| **`SH04`**（S3 大学实验室机械臂） | [sh04_lab_robotic_arm_raw.mp4](../shots/videos/sh04_lab_robotic_arm_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `9s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `AeUpDgGr0xAVs6KKEmWhyU6DpJMKIAGr8tEd3xhDTlH1ylioLR6wVnvcDbbDE2xc6AIF3QY6` | `54.0` | `N/A`（旁白 B-roll） | 抽帧 `2.0s` / `5.0s` / `8.0s` 核查：橙黑六轴机械臂平稳抬升转动铝块无畸变，Jackie 专注盯看且闭口、双手自然交叠 | **`passed`** ✅ |
| **`SH05-a`**（S3 深夜台灯准备面试） | `已移入废纸篓`（`/Users/yangqiuyu/.Trash/20261205-144451-sh05a_night_desk_raw.mp4`） | `kling-video-v4_0_flash` · `720p` · `16:9` · `6s` · `enable_audio=false` | `ASXhjHdztbeakF2vXyS_bgv-HjezL3rWRORGYn0BRJ_N2AziYgbuoPHXcmJLR39xRYElF7SD` | `36.0`（账号 2 余额 `382.0`） | `N/A` | 第 2–3 秒存在镜头缩放跳变，已被 `v2` 替代并安全移入 `~/.Trash/` | **`replaced_trashed`** 🗑️ |
| **`SH05-a (v2 返修)`**（S3 深夜台灯准备面试） | [sh05a_night_desk_v2_raw.mp4](../shots/videos/sh05a_night_desk_v2_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `6s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `AUGiZGmqx7LcmiCwtQHGfXaeiUzSO_LU1jn7D__4SJ1neTkmQo9zViBnZIZ3zhJ9Qr--9hAn` | `36.0`（账号 2 余额 `112.0`） | `N/A`（旁白 B-roll） | 密集抽帧 `0.1s` / `1.2s` / `2.2s` / `3.0s` / `4.2s` / `5.5s` 核查：`0.1s` 开头色温正常无泛蓝闪色；`2.2s–3.0s` 全程极缓连续微推、零切镜、零缩放跳变；Jackie 写笔记后抬眼望向电脑屏幕中的橙黑机械臂并微笑低头续写，全程闭口、手部握笔与台灯桌面稳固，底部 15% 干净 | **`passed`** ✅ |
| **`SH06`**（S4A 招聘会看大屏演示） | [sh06_jobfair_screen_raw.mp4](../shots/videos/sh06_jobfair_screen_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `6s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `AVHE3FnVdskheMwIWpHfrQFtsDL1KoLcz6wq-CBv0Fzc0D4rNXeuSaohUp09ACMyWoICKJlw` | `36.0`（账号 2 余额 `346.0`） | `N/A`（旁白 B-roll） | 抽帧 `1.0s` / `2.5s` / `4.0s` / `5.5s` 核查：全程单镜平稳缓推（无切镜无突变缩放），Jackie 从惊讶微怔到渐露欣喜前倾，右侧机械臂屏幕与背景人流稳定 | **`passed`** ✅ |
| **`SH08`**（S4B 工厂实地走访产线） | [sh08_factory_walkin_raw.mp4](../shots/videos/sh08_factory_walkin_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `10s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `Abqzyznn4YQb9tRSaCAdd_GBv-OsSrQtpE6kgj1Sw8FkaL6OQaUUM1j4kFrnjJQJ08tWmfOh` | `60.0`（账号 2 余额 `286.0`） | `N/A`（旁白 B-roll） | 抽帧 `1.5s` / `4.0s` / `6.5s` / `9.0s` 核查：全程一镜平稳后退跟拍（无切镜无突变缩放），厂长与 Jackie 并肩插兜缓行并转头察看左侧木箱与橙黑机械臂，结构稳固、手部自然、底部 15% 干净（用户静音验收通过，阶段 6 混音时剥离 B-roll 原声） | **`passed`** ✅ |
| **`SH11`**（S6 清晨带电脑出门 · 妈妈目送） | [sh11_morning_departure_raw.mp4](../shots/videos/sh11_morning_departure_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `7s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN` + `CHAR_MOM`） | `AQmT1A7X8N1CGtVpr7Hmfpi6HfT_Bkj1sh-fpAzE03FT3JCcy9K7jdOq7_Bg0QawyGwtc5bF` | `42.0`（账号 2 余额 `244.0`） | `N/A`（旁白 B-roll） | 抽帧 `1.0s` / `2.5s` / `4.5s` / `6.2s` 核查：单镜平稳无切镜突变，Jackie 夹灰笔记本自然走出左侧出画，妈妈端盘全程慈爱微笑目送且未张嘴说话，餐桌菜肴、盘碗与客厅陈设稳固，底部 15% 干净 | **`passed`** ✅ |
| **`SH13`**（S7 “假装上班”共享办公区工位） | [sh13_fake_office_desk_raw.mp4](../shots/videos/sh13_fake_office_desk_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `7s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `Ad4o21GBTQoEqzwgHGPlBKvTGDinLRNz4Qig54pUFH-tz4MDj0p--I8ZWPYJEdhH0_2zTMjt` | `42.0`（账号 2 余额 `202.0`） | `N/A`（旁白 B-roll） | 抽帧 `1.0s` / `2.5s` / `4.5s` / `6.2s` 核查：全程一镜极缓横移微推（无切镜无突变缩放），Jackie 专注打字间短暂抬眼随后收回视线，全程闭口不说话、双手与笔记本形态自然无畸变，左侧白色前台与右侧背景工位稳固，底部 15% 干净 | **`passed`** ✅ |
| **`SH15-a`**（S8 傍晚餐桌爸爸递《行测》书） | [sh15a_dad_exam_book_raw.mp4](../shots/videos/sh15a_dad_exam_book_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `5s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN` + `CHAR_DAD`） | `ASz_T9L8pwwftDQXRA-jHwEVNwz8DtoLeJ2rWLQ-CPr5G38aw3hmpq_bNqCNiR46SBdL9nm3` | `30.0`（账号 2 余额 `172.0`） | `N/A`（旁白 B-roll，衔接 `N11` 前半句） | 抽帧 `0.8s` / `2.0s` / `3.2s` / `4.4s` 核查：单镜极缓微推无切镜突变，爸爸双手推书后收手望向儿子，Jackie 低头沉思后右手自然搭上书角；全程闭口无对话嘴型，封面汉字《行政职业能力测验》与手部自然稳固，底部 15% 干净 | **`passed`** ✅ |
| **`SH15-b`**（S8 次日带书走向前台） | [sh15b_walk_to_reception_raw.mp4](../shots/videos/sh15b_walk_to_reception_raw.mp4) | `kling-video-v4_0_flash` · `720p` · `16:9` · `4s` · `enable_audio=false`（绑定 `CHAR_XIAOLIN`） | `Adwiz2gBsad0nzQ5fws_ed6_Mycy9W9RJqxCnDyV-hYvQ7U3ySo_ODFpZs0jHQg7pefD-90C` | `24.0`（账号 2 余额 `148.0`） | `N/A`（旁白 B-roll，衔接 `N11` 后半句与 `SH16`） | 抽帧 `0.6s` / `1.5s` / `2.5s` / `3.5s` 核查：单镜平稳无切镜无突变缩放，Jackie 手持白蓝红《行测》书从办公区走向白色前台并停步，米白西装接待员迎视；全员闭口无说话，白墙绿植办公区与终场 `SH16` 空间连贯，底部 15% 干净（实查前 3 帧 `0.00s–0.125s` 整体泛蓝，第 4 帧起完全恢复正常白光；阶段 6 剪辑直接从 `ss=0.20s` 切入保留 `3.84s` 干净画面，无需重抽） | **`passed`** ✅ |

---

## 二、账户积分实时追踪

- **账号 1（`userId: 5939913830` · SSVIP）**：初始 `247.0` → 完成 `SH14`（`50`）+ `SH07`（`80`）+ `SH12`（`100`）→ 剩余 **`17.0` 积分**。
- **账号 2（`userId: 5943574958` · SSVIP）**：
  - 免费登记主体（0 积分）：`CHAR_XIAOLIN` (`328419592255775`)、`CHAR_DAD` (`328419594257020`)、`CHAR_MOM` (`328419595225559`)
  - 初始 `600.0` → 扣减 `SH16`（`50`）+ `SH01`（`42`）+ 第 1 批（`126`）+ `SH06`（`36`）+ `SH08`（`60`）+ `SH11`（`42`）+ `SH13`（`42`）+ `SH15-a`（`30`）+ `SH15-b`（`24`）+ `SH05-a v2`（`36`）→ 剩余 **`112.0` 积分**
  - **Gate 5 已 100% 清空 ✅**：全部 16 镜（含 4 段程序化 UI 与全部实拍/返修片）已全部验收通过，现进入阶段 6 全片剪辑混音与双版本导出。

---

## 三、阶段 6 · 全片混音合成、字幕烧录与双版本验证（`Gate 6`）

- **打包脚本**：[build_final_deliverables.py](../scripts/build_final_deliverables.py)
- **合成方案**：全片 19 段视频（含 `SH15-b` 去头 `ss=0.20s` 与 `SH16` 末帧静帧渐黑 `tpad+fade`）标准化为 `1280×720 / 24fps / yuv420p` 后无缝拼接；全 9 段 B-roll 原声彻底静音；5 段原生对白（`SH07`/`SH09`/`SH12`/`SH14`/`SH16`）与 11 段 `Sohee` 英文旁白（`N01`–`N11`）按 `-16 LUFS` 响度均衡后使用 `amix(normalize=0)+alimiter` 精确合成，并通过 Pillow RGBA 底部透明条叠加烧录 37 条英文字幕。

| 交付文件 | 路径 | 规格（`ffprobe` 实测） | 流数量与响度（`volumedetect`） | 核查状态 |
| :--- | :--- | :--- | :--- | :---: |
| **英文完整成片（主力播映版）** | [final_en_subtitled.mp4](../output/final_en_subtitled.mp4) | `1280×720` · `24fps` · `136.489s`（`02:16.49`）· `33.38 MB` | `2` 流（H.264 + AAC `48kHz 2ch`）<br>`mean: -20.1 dB` / `max: -1.0 dB` | **终验通过** ✅ |
| **英文无字幕混音母版** | [final_en_clean.mp4](../output/final_en_clean.mp4) | `1280×720` · `24fps` · `136.489s` · `45.90 MB` | `2` 流（H.264 + AAC `48kHz 2ch`）<br>`mean: -20.1 dB` / `max: -1.0 dB` | **`ffprobe` 校验通过** ✅ |
| **无音频课堂配音版（无字幕）** | [final_silent_clean.mp4](../output/final_silent_clean.mp4) | `1280×720` · `24fps` · `136.472s` · `43.03 MB` | **`1` 流（纯 H.264，无任何音轨）** | **`-an` 校验通过** ✅ |
| **无音频课堂配音版（含英文字幕）** | [final_silent_subtitled.mp4](../output/final_silent_subtitled.mp4) | `1280×720` · `24fps` · `136.458s` · `30.52 MB` | **`1` 流（纯 H.264，无任何音轨）** | **`-an` 校验通过** ✅ |
| **外挂英文字幕** | [final_en.srt](../subtitles/final_en.srt) | `37` 条 · 波形实测精确对轴、无重叠、≤2 行 | `UTF-8` 标准 `.srt` | **已校验** ✅ |
| **全英文打印排练脚本（`.docx`）** | [GLA_1011_Rehearsal_Script_and_Timeline.docx](../output/GLA_1011_Rehearsal_Script_and_Timeline.docx) | A4 打印版（`44,219 B`）· `5` 角色汇总 + `9` 场次模块 `22` 条时间码台词与表演提示 | `0` 中文字符 · `297` 词全量核验 | **生成与自动化校验通过** ✅ |

- **8 帧成品画面抽检（`final_en_subtitled.mp4`）**：覆盖 `SH01`、`SH02-b`（UI 卡片底边不遮挡）、`SH05-a v2`、`SH07`、`SH08`、`SH12`、`SH15-b`（入点 `+0.15s` 确认无泛蓝帧）与 `SH16` 终局，双语/单语字幕条位于底部 15% 安全区，清晰无遮挡。
