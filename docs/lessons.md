# AI 短剧制作实战经验库（docs/lessons.md）

记录在本项目制作过程中经真实跑通验证的模型单价、工具链坑点、音画分工铁律与最佳 Prompt 范式。

---

## 一、视频模型实测性价比与积分基准（Kling）

| 模型与规格 | `enable_audio` | 实测单价 | 画质与表演评价 | 适用定位 |
| :--- | :---: | :---: | :--- | :--- |
| `kling-video-v4_0`（`1080p`） | `true` | **`15.0` 积分/秒** | 极高，但 15s 消耗 `225` 积分，预算压力过大 | 仅极重要终局大片或预算充裕时使用 |
| **`kling-video-v4_0`（`720p`）** | **`true`** | **`10.0` 积分/秒** | **性价比甜点（Sweet Spot）**：角色轮替说话、口型同步与微表情极准，教室投屏 720p 完全够用 | **全片人物对白镜头主力方案** |
| `kling-video-v4_0_flash`（`720p`） | `false` | **`6.0` 积分/秒** | 动作较生硬、长对话容易后半段误开口型，不适合贴外部 TTS 对白 | 仅适合无人物对话的简单环境切镜（但非对话镜现优先用 0 积分方案） |

### 关键发现
- 即使传 `enable_audio="false"`，Kling 导出的 `.mp4` 容器中仍会带一条静音 `aac` 音轨；制作**真人配音用无音频母版**时，后期 `ffmpeg` 必须显式使用 `-map 0:v:0 -an` 并用 `ffprobe` 校验流列表不含 `audio`。
- Kling `omni_ref_video` 绑定 Element 主体时，`elements` 参数必须是 JSON 数组字符串（例：`[{"id":"328287420204216","bindName":"小林","type":"image"}]`），Prompt 中用 `<<<id>>>` 引用，图片输入用 `图片1` 引用，且 `v4_0` / `v4_0_flash` 必须保持 `prefer_multi_shots="true"`。

---

## 二、音画分工铁律：本地 TTS 管旁白，Kling 原生管对白

1. **为什么外部 TTS 不能贴在角色说话镜头上**：试验证明，`Qwen3-TTS` 的角色单句对白一旦与 `enable_audio="false"` 的画面硬拼，缺乏自然呼吸节奏、空间混响与精准唇动对应，极易产生「嘴在动但声音不对人」的抽离感。
2. **定版双引擎语音架构**：
   - **旁白音轨**：本地 `mlx-audio` + `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit`（`speaker="sohee"`），免费、语速稳、质感接近大学纪录片解说。
   - **人物对白**：凡有人物张口说话的镜头，一律用 `kling-video-v4_0`（`720p` + `enable_audio="true"`）直出英文原声与车间/室内底噪，并用 Prompt 明确标注秒数区间、说话人与禁止出现多余文字/BGM。
   - **双版本交付兼容**：成片阶段直接基于同一条过审剪辑母版输出三件套：
     1. 完整英文成片（Sohee 旁白 + Kling 原声对白 + 轻配乐 + 硬字幕）；
     2. 无音频真人配音母版（`-an` 彻底剥离音轨，可选无字幕 / 带提示英文字幕两版）；
     3. 外挂 `.srt` 字幕。

---

## 三、生图、UI 与本地音视频工程坑点

1. **生图模型选型（`magpie-image`）**：`codex/gpt-image-2` 2K 曾出现超过 420 秒未返回的情况；切换为 **`grok/grok-imagine-image-quality`（2K 16:9）** 后约 16 秒即可出图，且传入 `reference_images` 时主角人脸与服装还原度极高。
2. **本地 TTS 工具链**：macOS 下社区 GGUF 版 `Qwen3-TTS` 不支持 Ollama `/v1/audio/speech`（报错 `does not support speech`）；直接使用 `uv run --with mlx-audio --with soundfile --with numpy` 调用 `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit` 稳定且极快（Apple Silicon 48GB 下单条约 1–3 秒）。
3. **Homebrew `ffmpeg 9.1` 缺 `libass` / `libfreetype`**：本机 `ffmpeg` 不包含 `subtitles`、`ass` 与 `drawtext` 滤镜。烧录硬字幕必须先用 `Pillow` 渲染透明背景 RGBA PNG 字幕条（调用 `/System/Library/Fonts/HelveticaNeue.ttc`），再用 `ffmpeg` 的 `overlay=0:0:enable='between(t,start,end)'` 精确叠加，实测 `720p` 与 `1080p` 均清晰锐利。
4. **原生音轨字幕精确对轴**：`kling-video-v4_0` 直出英文对白时，不要靠手猜起止秒数；先将原片音轨导出 16kHz 单声道 PCM 按 0.25s 分箱计算 RMS 能量峰谷，再以实测说话窗口生成 `.srt` 与 PNG 叠层时间点，误差可控制在 0.25s 以内。
5. **纯信息展示与聊天界面零幻觉**：家庭群、宿舍群微信对话绝不交给 AI 视频生成汉字，全部采用 Python `Pillow` + `ffmpeg` 程序化渲染微信气泡渐显动效（0 Kling 积分，100% 零错字）。
6. **抑制 `v4_0_flash` 运镜抽风与混音音画防坑**：
   - `omni_ref_video` 下 `kling-video-v4_0_flash` 即使无多镜需求也强制要求 `prefer_multi_shots="true"`，因此应在 Prompt 开头强约束「一镜到底固定机位/极缓微推、严禁切镜、严禁突变缩放、严禁画面闪色」，并优先在 `0.1s`（排片头泛蓝/闪色）与 `2s–3s` 区间做密集抽帧核查。
   - 对白跨场切换的旁白长镜（如 `SH15` 7.84s 旁白从父亲劝考公切至次日走向前台），与其赌单条 9s 模型内部切镜，不如顺着旁白句间停顿拆为两张首帧（`5s + 4s`，总积分完全相等），可精确卡中情绪停顿并对齐下镜场景。
   - **后期总装 `ffmpeg 9.1` 实测细节**：① `ffmpeg 9.1` 已移除 `-filter_complex_script`，多路滤镜需直接传参 `-filter_complex`；② `loudnorm` 默认会把采样率临时升频至 `192kHz`，其后务必接 `aresample=48000`；③ 多轨 `adelay` + `amix` 叠加时必须设 `normalize=0`（并配 `alimiter=limit=0.95`），否则 12 路输入会被均分衰减近 `-21dB`；④ 先将各片压为 `H.264 + pcm_s16le` `.mkv` 再拼接，可规避 AAC 帧头填充造成的累积时码漂移。
