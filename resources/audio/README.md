# 音频资源（36 项）

规格：44.1 kHz / 16-bit / 单声道 WAV，峰值 ≤ −3 dBFS。

- `sfx/` 24 项（世界 18 + UI/录音/槽位 6）
- `amb/` 9 项（环境循环 6 + 对唱 3）
- `bgm/` 3 项
- 全部源素材来自 Freesound 的 **CC0 1.0** 录音；作者、页面、许可与
  逐目标映射见 [`docs/pugc-preproduction/xinsheng/12-音频来源与许可.md`](../../docs/pugc-preproduction/xinsheng/12-音频来源与许可.md)。
- 可复现流水线：`python3 tools/audio_pipeline.py --fetch && python3 tools/audio_pipeline.py --build`
- 自动验收：`godot --headless --path . res://tests/audio_check.tscn` → `AUDIO OK`

> 缺失任一文件时游戏应静默运行、不崩溃；`AudioDirector` 的
> `CUE_PATHS` 与各 `SoundSourceDef` 都用 `ResourceLoader.exists` 保护。
