# 阶段 3：音频驱动的分镜脚本、精确时间轴与双账号全可灵预算（Gate 3）

- **定稿脚本**：[scripts/source-script-v2.md](../scripts/source-script-v2.md)（21 段、296 词，分 8 场 / 16 镜）
- **核心制作路线（全 Kling 720p 实拍 + 零乱码程序化 UI）**：
  - **旁白（`N01`–`N11`）**：本地 `mlx-audio` + `Qwen3-TTS`（`speaker="sohee"`）实测生成，11 段旁白合计真实语音时长 **`88.56s`**（`0` Kling 积分）。
  - **人物对白镜头（`SH07` / `SH09` / `SH12` / `SH14` / `SH16`）**：统一使用旗舰 **`kling-video-v4_0`（`720p`、`16:9`、`enable_audio="true"`）** 直出英文对白与现场环境音（实测单价 **`10.0` 积分/秒**）。
  - **非对白叙事镜（B-roll · 9 个实拍段，共 `67s`）**：全部走 **Kling `720p` 实拍**（`enable_audio="false"`，按 `kling-video-v4_0_flash` `6.0` 积分/秒 或 `kling-video-v4_0` `~7–10` 积分/秒分档生成，不再使用 Grok Video）。
  - **纯文字群聊与通知画面（`SH02-b` / `SH03` / `SH05-b` / `SH10`）**：坚持 Python `Pillow + ffmpeg` 程序化生成（`0` 积分），确保微信英文文本 100% 零乱码、零幻觉。
- **成片总时长**：**`02:17.04`（`137.04s`）**。
- **当前账号 1 余额**：`247.0` 积分（SSVIP 钻石会员）；配合二号新开会员账号（约 `600` 积分），双账号可用总预算约 **`847` 积分**。

---

## 一、11 段实测旁白音频清单（[audio/narration_en/](../audio/narration_en/)）

以下文件已全部在本地生成并测定真实样本时长，后续阶段可直接复用，无额外生成成本：

| 音频 ID | 文件路径 | 对应场次 | 实测时长 | 对应旁白台词 |
| :--- | :--- | :---: | :---: | :--- |
| `N01` | [n01_s1_intro.wav](../audio/narration_en/n01_s1_intro.wav) | S1 | `6.00s` | Hi everyone. How could innovation policy help young people find jobs in China? Meet Jackie Ma. |
| `N02` | [n02_s2_985_mum.wav](../audio/narration_en/n02_s2_985_mum.wav) | S2 | `13.52s` | When Jackie got into one of China’s elite “985” universities to study automation, his mum shared the program description in the family chat. She highlighted “excellent career prospects.” |
| `N03` | [n03_s2_relatives.wav](../audio/narration_en/n03_s2_relatives.wav) | S2 | `6.08s` | “Great choice!” “AI, robots… everyone’s going to need you!” his relatives said. |
| `N04` | [n04_s3_robotic_arm.wav](../audio/narration_en/n04_s3_robotic_arm.wav) | S3 | `7.52s` | Four years later, it looked like they were right. For his final project, Jackie had built and tested a robotic arm. |
| `N05` | [n05_s3_cancelled.wav](../audio/narration_en/n05_s3_cancelled.wav) | S3 | `10.88s` | A robotics company saw his video and invited him to interview for a role testing prototypes. The night before, they cancelled. The research funding hadn’t come through. |
| `N06` | [n06_s4a_job_fair.wav](../audio/narration_en/n06_s4a_job_fair.wav) | S4A | `4.56s` | At a job fair, Jackie spotted a video of a robotic arm sorting parts. |
| `N07` | [n07_s4b_factory_intro.wav](../audio/narration_en/n07_s4b_factory_intro.wav) | S4B | `11.36s` | A few days later, Jackie went to another factory for an interview. The owner showed him the same model he’d seen in the video, still in its crate beside the old production line. |
| `N08` | [n08_s5_roommates.wav](../audio/narration_en/n08_s5_roommates.wav) | S5 | `9.60s` | Jackie texted his old roommates. “I studied the right thing. All I needed was three years of work experience before graduation.” |
| `N09` | [n09_s6_morning_commute.wav](../audio/narration_en/n09_s6_morning_commute.wav) | S6 | `5.68s` | Soon, Jackie was leaving home every morning with his laptop. His mum beamed. |
| `N10` | [n10_s7_pretend_office.wav](../audio/narration_en/n10_s7_pretend_office.wav) | S7 | `5.52s` | He’d rented a desk at a “pretend-to-work” office. They offered him a monthly pass. |
| `N11` | [n11_s8_civil_service.wav](../audio/narration_en/n11_s8_civil_service.wav) | S8 | `7.84s` | A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand. |

---

## 二、逐镜时间轴与全可灵制作清单

> **说明**：`SH09`（S4B 工厂木箱对白，实测 `8.04s`）已通过试片验收直接复用（**`0` 新增积分**）；`SH16` 为 **`5s` Kling 直出对白 + `1.50s` 本地静帧定格渐黑尾奏**（`ffmpeg tpad` + fade）；非对白实拍镜头必要时配合局部慢放/轻推镜精确匹配旁白时长。

| 镜号 | 起止时间码 | 剪辑镜长 | 声音层级与实测时长 | 画面动作与运镜设计 | 生成引擎（Kling 请求秒数） | 英文硬字幕定稿 |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **SH01** | `00:00.00 – 00:07.00` | `7.00s` | **旁白 `N01`**（`6.00s` + `1.00s` 起落留白） | 985 工大校园林荫道外景：Jackie 背黑双肩包走过阳光梧桐路，镜头平缓横摇跟拍后推进停在半身微笑定格。 | `Kling 720p` 无音频 B-roll（**`7s`**） | Hi everyone. How could innovation policy help young people find jobs in China? Meet Jackie Ma. |
| **SH02** | `00:07.00 – 00:21.50` | `14.50s` | **旁白 `N02`**（`13.52s` + `0.98s` 留白） | 双段拼接：① `SH02-a`（`6s`）家中餐厅桌上放着红色 985 录取通知书，妈妈低头欣喜拍照；② `SH02-b`（`8.5s`）程序化手机微信界面，妈妈转发专业介绍并红笔高亮圈出 **“excellent career prospects”**。 | `SH02-a`: `Kling 720p` 无音频（**`6s`**）<br>`SH02-b`: 程序化微信 UI（**`0` 积分**） | When Jackie got into one of China’s elite “985” universities to study automation, his mum shared the program description in the family chat. She highlighted “excellent career prospects.” |
| **SH03** | `00:21.50 – 00:28.50` | `7.00s` | **旁白 `N03`**（`6.08s` + `0.92s` 留白） | 家庭微信群消息连环弹出与点赞动效（亲戚英文祝福气泡相继弹出 + 温馨消息提示音，零错字渲染）。 | 程序化微信群 UI 动效（**`0` 积分**） | “Great choice!” “AI, robots… everyone’s going to need you!” his relatives said. |
| **SH04** | `00:28.50 – 00:37.00` | `8.50s` | **旁白 `N04`**（`7.52s` + `0.98s` 留白） | 大学工科实验室：橙黑工业机械臂平稳夹起零件精准旋转测试，Jackie 在一旁手持平板盯看调试记录。 | `Kling 720p` 无音频 B-roll（**`9s`**，剪取 `8.5s`） | Four years later, it looked like they were right. For his final project, Jackie had built and tested a robotic arm. |
| **SH05** | `00:37.00 – 00:49.00` | `12.00s` | **旁白 `N05`**（`10.88s` + `1.12s` 留白） | 双段镜头：① `SH05-a`（`6s`）夜晚昏暗台灯下，Jackie 对着笔记本电脑屏幕准备次日面试；② `SH05-b`（`6s`）手机微信/邮件弹出 HR 夜间取消通知（*科研经费未落地，面试取消*）。 | `SH05-a`: `Kling 720p` 无音频（**`6s`**）<br>`SH05-b`: 程序化取消通知 UI（**`0` 积分**） | A robotics company saw his video and invited him to interview for a role testing prototypes. The night before, they cancelled. The research funding hadn’t come through. |
| **SH06** | `00:49.00 – 00:54.50` | `5.50s` | **旁白 `N06`**（`4.56s` + `0.94s` 留白） | 招聘会展厅：Jackie 挤过人流停在一个工业展台前，屏幕正播放橙黑机械臂高速分拣零件的视频，他眼前一亮。 | `Kling 720p` 无音频 B-roll（**`6s`**，剪取 `5.5s`） | At a job fair, Jackie spotted a video of a robotic arm sorting parts. |
| **SH07** | `00:54.50 – 01:02.50` | **`8.00s`** | **Kling 原生英文对白（S4A）** | 招聘会展台双人中近景：Jackie 兴奋指向屏幕提问，西装招聘人员先尴尬一笑再坦白摇头（双人轮替讲话口型精准同步）。 | **`Kling v4_0 720p` 音画直出（`8s` · 账号 1）** | Jackie: “I tested one of those at university! Is that your factory?”<br>Recruiter: “That’s the supplier’s demo. We’re still saving up for one.” |
| **SH08** | `01:02.50 – 01:15.00` | `12.50s` | **旁白 `N07`**（`11.36s` + `1.14s` 留白） | 小型制造车间：Jackie 背书包跟在厂长身后穿过老旧金属传送带产线，镜头最终落向地上敞开木箱里未拆封的橙黑新机械臂（`10s` 实拍轻微降速至 `12.5s` 平顺衔接 `SH09`）。 | `Kling 720p` 无音频 B-roll（**`10s`**） | A few days later, Jackie went to another factory for an interview. The owner showed him the same model he’d seen in the video, still in its crate beside the old production line. |
| **SH09** | `01:15.00 – 01:23.04` | `8.04s` | **Kling 原生英文对白（S4B）** | **【直接复用已过审样片】** 车间木箱旁：厂长提问、Jackie 回应需要培训、厂长摇头回绝。 | **复用 [pilot_s4_v2_8s_raw.mp4](../shots/videos/pilot_s4_v2_8s_raw.mp4)（`0` 新增积分 ✅）** | Owner: “Can you set up our production line?” / Jackie: “With some training.” / Owner: “We need someone who can do it already.” |
| **SH10** | `01:23.04 – 01:33.54` | `10.50s` | **旁白 `N08`**（`9.60s` + `0.90s` 留白） | 夜晚卧室手机微信宿舍群聊天动画：Jackie 敲出“我只需要毕业前就有三年工作经验”，附轻微打字与发送提示音，零错字。 | 程序化微信宿舍群 UI 动效（**`0` 积分**） | Jackie texted his old roommates. “I studied the right thing. All I needed was three years of work experience before graduation.” |
| **SH11** | `01:33.54 – 01:40.04` | `6.50s` | **旁白 `N09`**（`5.68s` + `0.82s` 留白） | 清晨公寓餐厅与玄关：Jackie 利落背好电脑包准备上班出门，妈妈在餐桌旁笑眯眯目送他，欣慰点头。 | `Kling 720p` 无音频 B-roll（**`7s`**，剪取 `6.5s`） | Soon, Jackie was leaving home every morning with his laptop. His mum beamed. |
| **SH12** | `01:40.04 – 01:50.04` | **`10.00s`** | **Kling 原生英文对白（S6）** | **全片喜剧高潮** · 家中暖光餐桌双人中景：妈妈兴奋问挣多少 → Jackie 答一天三十 → 妈妈错愕反问就给你三十？→ Jackie 平静回“是我给他三十”（四回合口型切换）。 | **`Kling v4_0 720p` 音画直出（`10s` · 账号 1）** | Mum: “How much do you make?” / Jackie: “Thirty yuan a day.” / Mum: “That’s all they pay you?” / Jackie: “No. That’s what I pay them.” |
| **SH13** | `01:50.04 – 01:56.54` | `6.50s` | **旁白 `N10`**（`5.52s` + `0.98s` 留白） | 极简冷白“假装上班”共享办公区：工位坐满认真敲电脑的年轻人，镜头从 Jackie 工位平缓推向前台区域。 | `Kling 720p` 无音频 B-roll（**`7s`**，剪取 `6.5s`） | He’d rented a desk at a “pretend-to-work” office. They offered him a monthly pass. |
| **SH14** | `01:56.54 – 02:01.54` | **`5.00s`** | **Kling 原生英文对白（S7）** | 前台近中景：接待员递出月卡登记单示意，Jackie 略带执拗又不失希望地礼貌拒绝，拿手机准备扫日卡费用。 | **`Kling v4_0 720p` 音画直出（`5s` · 账号 1）** | Jackie: “Just one day. I might find a job tomorrow.” |
| **SH15** | `02:01.54 – 02:10.54` | `9.00s` | **旁白 `N11`**（`7.84s` + `1.16s` 留白） | 餐桌旁爸爸递上一本蓝色《行政职业能力测验》并温和劝考公；随后无缝转为次日清晨 Jackie 手持该书走向假装上班公司前台背影/侧身（利用 `v4_0` `prefer_multi_shots` 两镜连贯或 5s+4s 实拍）。 | `Kling 720p` 无音频 B-roll（**`9s`**） | A few weeks later, his dad suggested the civil service exam. The next morning, Jackie walked up to reception, exam prep book in hand. |
| **SH16** | `02:10.54 – 02:17.04` | **`6.50s`** | **Kling 原生英文对白（S8）** + 静帧尾奏 | **全片 Mic-drop 终局**：前台台面近景，Jackie 把《行测》轻放桌面，抬头平视接待员问道：*“How much is the monthly pass?”*；最后 `1.50s` 本地定格渐黑落幕。 | **`Kling v4_0 720p` 音画直出（`5s` · 账号 2）** + 本地渐黑 | Jackie: “How much is the monthly pass?” |

---

## 三、全 Kling 双账号积分精确预算盘点

### 1. 两个模块的总秒数盘点
- **A 类 · 人物英文对白镜头（4 个新增 · 共 `28s`）**：统一使用旗舰 **`kling-video-v4_0`（`720p`、`enable_audio="true"`，已实测单价 `10.0` 积分/秒）**：
  - `SH07`（8s · 80 积分） + `SH09`（已过审复用 `0` 积分） + `SH12`（10s · 100 积分） + `SH14`（5s · 50 积分） + `SH16`（5s · 50 积分） = **`280.0` 积分**。
- **B 类 · 无对白纯动作/空镜镜头（9 个实拍段 · 共 `67s`）**：`SH01 (7s)` + `SH02-a (6s)` + `SH04 (9s)` + `SH05-a (6s)` + `SH06 (6s)` + `SH08 (10s)` + `SH11 (7s)` + `SH13 (7s)` + `SH15 (9s)` = **`67s`**（全部 `enable_audio="false"`）。

### 2. 双账号预算总览（账号 1 现有 `247.0` 积分 + 账号 2 预计 `~600` 积分 = 约 `847` 积分）

| 预算配置 | 对白镜（`28s` · `v4_0`） | 无对白镜（`67s` · 关闭音频） | 全片总积分需求 | 对比双账号总余额（~`847` 积分） |
| :--- | :---: | :---: | :---: | :--- |
| **配置 1：混合双档（推荐）**<br>对白旗舰 `v4_0` + 空镜 `v4_0_flash`（已实测 `6.0` 积分/秒） | `280` 积分 | `67 × 6 = 402` 积分 | **`682.0` 积分** | **盈余约 `165` 积分**（可充分覆盖 2–3 个镜头局部返修，极稳） |
| **配置 2：全片统一旗舰 `v4_0 720p`**<br>无对白关音频按 `~7–10` 积分/秒估算（首条实测确认） | `280` 积分 | `469 ~ 670` 积分 | **`749 ~ 950` 积分** | 若关音频单价为 `7–8` 积分/秒（总 `~749–816`）仍可覆盖；若同为 `10` 积分/秒则无返修余量 |

> **建议执行分工（精准吃满账号 1 现有 `247` 积分）**：
> - **账号 1（现有 `247.0` 积分）**：正好跑完 3 个高难度人物对白旗舰镜头——**`SH07`（80）+ `SH12`（100）+ `SH14`（50）= `230.0` 积分**（余 `17` 积分）；
> - **账号 2（新开会员账号）**：负责收尾 **`SH16` 终局对白（`50` 积分）** + 其余 **9 个无对白 B-roll 镜头（`402` 积分，先测一条看 `v4_0` 无音频 vs `v4_0_flash` 观感与单价再批量跑）**，总计只需约 `452` 积分，轻松留足返修缓冲。

### 3. 双账号切换防穿帮规范
1. 切换至账号 2 前，先将 `assets/char_xiaolin_s1_front.png`（主角色 Jackie）、`assets/char_dad.png` 与 `assets/char_mom.png` 在账号 2 内通过 `file_upload` + `element_create` 重新注册一遍主体（**注册 Element 不扣积分**），更新 Prompt 中的新 `<<<element_id>>>`。
2. 凡是在阶段 4 用 `grok/grok-imagine-image-quality` 生成并过审的高清首帧锚图，均直接传入对应镜头作 `image_1`，确保双账号接力镜头画风、光影与服装零跳变。

---

## 四、资产盘点与阶段 4 待补清单（全部 `0` Kling 积分）

### 已有可复用资产
- 角色/场景/道具基准图（7 张）：`char_xiaolin_s1_front.png`、`char_xiaolin_s2_daily.png`、`char_dad.png`、`char_mom.png`、`loc_dining_room.png`、`loc_fake_office.png`、`prop_xingce_book.png`
- 账号 1 已注册主体：`CHAR_XIAOLIN`（`element_id: 328287420204216`），阶段 4 将在当前账号补注册 `CHAR_MOM`（供 `SH12` 餐桌对话）
- 已验收成品片段：`SH09`（[pilot_s4_v2_8s_raw.mp4](../shots/videos/pilot_s4_v2_8s_raw.mp4)）与全部 11 段 `Sohee` 英文旁白（[audio/narration_en/](../audio/narration_en/)）

### 阶段 4 待制作内容（全部 `0` Kling 积分）
1. **首帧锚图（约 12 张 `16:9` 2K）**：覆盖 `SH01` 校园林荫道、`SH02-a` 录取通知书餐桌、`SH04` 实验室机械臂、`SH05-a` 深夜电脑前、`SH06` 招聘会看视频、`SH07` 招聘会展位双人、`SH08` 车间带看产线、`SH11` 清晨出门妈妈微笑、`SH12` 餐桌妈妈与 Jackie 对话、`SH13` 假装上班工位、`SH14` 前台日卡、`SH15` 爸爸递《行测》书（`SH16` 可升级复用高质量 16:9 首帧 [pilot_ending_start.png](../shots/keyframes/pilot_ending_start.png)）。
2. **程序化 UI / 微信群动效（`ui/`）**：
   - 家庭群转发与红圈标注动效（`SH02-b`）+ 亲戚祝福连环消息（`SH03`）
   - 深夜 HR 取消面试通知（`SH05-b`）
   - 宿舍微信群吐槽动效（`SH10`）

---

## 五、终片双版本交付规格（阶段 6）

同一套定稿剪辑母版在最终 `ffmpeg` 混音封版阶段同步输出：
1. **英文完整版（课堂主力播映版）**：`Sohee` 旁白 + `Kling v4_0` 原声对白 + 轻配乐与环境音 + 实测波形精确对轴硬字幕（`output/final_en_subtitled.mp4`），另保留无字幕混音母版（`output/final_en_clean.mp4`）与外挂 `.srt`（`subtitles/final_en.srt`）。
2. **无音频真人配音版**：`ffmpeg -an` 彻底剥离音轨（经 `ffprobe` 校验零音频流），提供无字幕与带英文字幕提示版两个 MP4（`output/final_silent_clean.mp4`、`output/final_silent_subtitled.mp4`）。
