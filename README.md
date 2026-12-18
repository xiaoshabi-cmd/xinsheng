# [developing]心声都已变历史 · 策划与构建方案

> Game Jam 主题「声」｜2D 单屏房间探索解谜｜Godot 4.5 / GDScript
> 一句话：一只被啄伤翅膀的山雀捡到人类遗落的电喇叭，用「录下别人的声音、拿去别处放」的方式穿过密林，去对岸找那只曾为它唱过歌的喜鹊——最后一刻，它必须决定用自己的声音回答，还是用机器。

## 一句话玩法

**听见 → 靠近 → 录下 → 拿去用。** 声音既是信息，也是钥匙；电喇叭把声音变成可携带、可组合的道具。全游戏无战斗、无死亡、无 BGM，只有环境声、距离与回声。

## 文档索引

| # | 文档 | 回答什么 |
|---|---|---|
| 01 | [玩法分析](docs/pugc-preproduction/xinsheng/01-玩法分析.md) | 做什么、为什么好玩、MVP 验证什么 |
| 02 | [实现可行性评估](docs/pugc-preproduction/xinsheng/02-实现可行性评估.md) | Godot 4 能不能做、风险与范围取舍 |
| 03 | [玩法系统拆分](docs/pugc-preproduction/xinsheng/03-玩法系统拆分.md) | 11 个系统、优先级、依赖、agent 分工 |
| 04 | [剧情与叙事脚本](docs/pugc-preproduction/xinsheng/04-剧情与叙事脚本.md) | 世界观、五幕、4 段过场与 3 个结局的逐句台词 |
| 05 | [关卡与解密设计](docs/pugc-preproduction/xinsheng/05-关卡与解密设计.md) | 6 个房间、9 个谜题、判定参数与失败反馈 |
| 06 | [声音系统设计](docs/pugc-preproduction/xinsheng/06-声音系统设计.md) | 8 类声纹、传播与录音数值、对唱判定公式、音效清单 |
| 07 | [美术占位与界面规范](docs/pugc-preproduction/xinsheng/07-美术占位与界面规范.md) | 色板、实体尺寸、HUD/界面线框、动效规范 |
| 08 | [项目架构与并发开发方案](docs/pugc-preproduction/xinsheng/08-项目架构与并发开发方案.md) | 目录、autoload 契约、信号表、文件所有权、Git 协议 |
| 09 | [12 小时排期与验收](docs/pugc-preproduction/xinsheng/09-12小时排期与验收.md) | 里程碑、甘特、砍范围顺序、验收与提交清单 |
| 10 | [美术资源需求清单](docs/pugc-preproduction/xinsheng/10-美术资源需求清单.md) | 56 项素材的 id/尺寸/优先级，占位图已生成 |
| 11 | [音效资源需求清单](docs/pugc-preproduction/xinsheng/11-音效资源需求清单.md) | 36 项音频全部接入、触发点与验收 |
| 12 | [音频来源与许可](docs/pugc-preproduction/xinsheng/12-音频来源与许可.md) | 59 条 CC0 候选（实用 38 条）→ 36 个目标 WAV 的映射 |
| 13 | [动画提示词](docs/pugc-preproduction/xinsheng/13-动画提示词.md) | 23 个序列帧 + 44 个分镜（38 个生成）+ 6 个环境循环的 AI 生成 prompt |
| 15 | [主题曲提示词](docs/pugc-preproduction/xinsheng/15-主题曲提示词.md) | 11 音主题动机 + 主题曲/好结局/坏结局的 Suno/Udio prompt |
| — | [系统策划案](docs/pugc-preproduction/xinsheng/systems/) | S0–S10 逐系统规则、边界、验收 |

## 关键设计决策（5 条，改它们要一起改文档）

1. **判定只用「声纹 + 强度 + 时序」，不用音高**：玩家只有 J 一个音，音高无法表达；这套模型也让音频缺失时仍可通关。
2. **录音质量 Q = clamp(1 − d/R, 0, 1)**：靠得越近录得越清楚，Q<0.50 记为「噪杂」不能过机关。这既是教学也是反作弊。
3. **喇叭回放走独立 Voice 总线，不进录音总线**：从架构上杜绝「录进自己的回放」导致的自激与刷分。
4. **对唱作弊 = 坏结局**：终章按 1/2/3 播放录音，立即进入 bad_scare。口衔喇叭用 J 扩音唱不算作弊——那是自己的声音。
5. **地图内绝不播放 BGM**：只用距离衰减的环境声；主题曲只出现在菜单与结局。这是主题「声」的形式表达。

## 技术栈与前置

- 引擎：Godot 4.5 stable（本机尚未安装，第 0 小时必须完成，见 [02](docs/pugc-preproduction/xinsheng/02-实现可行性评估.md) §2）
- 中文字体：内置 Noto Sans CJK 子集（OFL），否则中文变方框
- 音频资源：**36 项 CC0 实录音效已接入**（原占位已替换）；缺失时静默不报错
- 主交付：Linux x86_64 可执行包；Web 导出为加分项（录音可能降级）

## 音频资源

- 36 个 WAV（18 世界音效 / 7 环境循环 / 3 对唱 / 3 音乐 / 5 UI 类），全部 44.1 kHz、16-bit、单声道。
- 源素材来自 [Freesound](https://freesound.org/) 的 **CC0 1.0** 录音，共 59 条候选、实际使用 38 条；作者、页面与许可逐条记录在 [12](docs/pugc-preproduction/xinsheng/12-音频来源与许可.md)。
- 可复现流水线：`python3 tools/audio_pipeline.py --fetch && python3 tools/audio_pipeline.py --build`（源缓存 `.audio-cache/` 不入库）。
- 自动验收：`godot --headless --path . res://tests/audio_check.tscn` → `AUDIO OK (36 files, 20 cues)`，已并入 `tools/check.sh`。
- 设计约束不变：地图内没有 BGM；喇叭回放走 Voice 总线；录音判定只用声纹+强度+时序。

## 作品规模

| 项 | 数量 |
|---|---|
| 房间 | 6（Z1 断羽坡 / Z2 苔藓谷 / Z3 空树洞 / Z4 枯木岭 / Z5 声纹渡口 / Z6 对岸鹊林） |
| 谜题 | 9（P1–P9）+ 终章对唱 |
| 过场 | 4 段（CUT_01–04，含 3 个结局变体） |
| 结局 | 3（good / bad_silent / bad_scare） |
| 台词 | 62 行 |
| 通关时长 | 22–28 分钟 |

## 目录

```text
docs/pugc-preproduction/xinsheng/
  01…09 文档
  systems/          S0–S10 系统策划案
  images/           8 张图示（地图/循环/依赖/音频架构/时值谱/HUD/界面流/占位美术）
tools/
  gen_design_images.py   图示生成脚本（可复现）
```

## 下一步（实现轮次的第一条指令）

> 按 08 §2 落盘目录骨架与 §3–§7 契约文件（空实现可 import），跑通 `tools/check.sh`，然后按 09 的 M2 做「走 → 鸣叫 → 录音 → 换位置 → 回放 → 门开」的最小闭环。
