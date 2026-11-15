#!/usr/bin/env python3
"""生成《心声都已变历史》主题曲与结局变奏的 AI 音乐提示词。

输出：
  docs/pugc-preproduction/xinsheng/15-主题曲提示词.md
  prompts/music/theme_prompts.json
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_MD = ROOT / "docs" / "pugc-preproduction" / "xinsheng" / "15-主题曲提示词.md"
OUT_JSON = ROOT / "prompts" / "music" / "theme_prompts.json"

MOTIF = {
    "name": "喜鹊 11 音动机",
    "durations": [1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 3],
    "notes": ["A4", "C5", "E5", "D5", "C5", "A4", "G4", "A4", "C5", "E5", "A5"],
    "game_bpm": 252,
    "theme_bpm": 64,
    "beat_s": 60.0 / 64.0,
    "statement_s": 16 * 60.0 / 64.0,
    "chords": ["Am", "F", "C", "G"],
    "description_zh": (
        "11 个音，时值比 1 2 2 2 1 1 1 1 1 1 3；"
        "游戏内 252 BPM，主题曲取 1/4 速的 63–64 BPM。"
        "推荐 64 BPM：16 拍 = 15.0 秒，4 遍正好 60 秒。"
    ),
    "description_en": (
        "11 notes, duration ratio 1 2 2 2 1 1 1 1 1 1 3; "
        "the in-game duet runs at 252 BPM, the theme uses a quarter-time 63–64 BPM. "
        "At 64 BPM one statement is exactly 15.0 s, so four statements fill a 60 s loop."
    ),
    "contour_en": "A4 C5 E5 D5 C5 A4 G4 A4 C5 E5 A5",
    "contour_zh": "A4 C5 E5 D5 C5 A4 G4 A4 C5 E5 A5",
}

GLOBAL_EXCLUDE = (
    "vocals, lyrics, words, spoken word, rap, choir, drums, drum kit, percussion, beat, "
    "EDM, synthwave, rock, jazz, lo-fi hip hop, epic trailer, orchestral bombast, brass fanfare, "
    "bird call samples, clipping"
)
GLOBAL_EXCLUDE_ZH = (
    "人声、歌词、念白、说唱、合唱、鼓、鼓组、打击乐、节拍、电子舞曲、合成器浪潮、"
    "摇滚、爵士、Lo-fi 嘻哈、史诗预告片、管弦大轰炸、铜管号角、真实鸟叫采样、"
    "削波"
)

TRACKS = [
    {
        "id": "bgm_title",
        "file": "bgm/bgm_title.wav",
        "title": "主题曲 · 心声都已变历史",
        "role": "主菜单 / 标题 / 过场",
        "duration": 60,
        "loop": True,
        "bpm": 64,
        "key": "A minor",
        "meter": "4/4",
        "mood": "intimate, breathing, bittersweet, a small ember of hope",
        "instrumentation": "close-miked felt piano, celesta/glockenspiel, solo cello, warm analog pad, rain and river field recordings, tape hiss",
        "suno_short": (
            "cinematic ambient neoclassical, felt piano, celesta, glockenspiel, solo cello, "
            "warm analog pad, rain field recording, tape hiss, 64 BPM, A minor, instrumental, "
            "sparse, intimate, bittersweet, seamless 60-second loop, no drums, no vocals"
        ),
        "suno_long": (
            "An intimate cinematic ambient neoclassical cue for a 2D game about a wounded songbird. "
            "64 BPM, A minor, 4/4. Close-miked felt piano, celesta and glockenspiel representing a "
            "magpie's bell-like song, solo cello, warm analog pad, distant rain and river field "
            "recordings, quiet tape hiss. A recurring 11-note motif with a long-short-long rhythm "
            "appears four times over 60 seconds: piano fragment, celesta statement, cello development, "
            "piano return. Sparse, breathing, bittersweet, hopeful but not triumphant. "
            "No drums, no percussion, no vocals, no lyrics, no epic climax, no bird-call samples. "
            "Seamless loop, mono-compatible, wide stereo."
        ),
        "lyrics": (
            "[Instrumental]\n"
            "[Intro: rain, tape hiss, solo piano fragment of the 11-note motif]\n"
            "[Theme A: celesta states the full motif, soft cello counterline]\n"
            "[Development: cello takes the motif, piano arpeggios, pad swells gently]\n"
            "[Return: piano fragment, suspended chord, rain and tape hiss return]\n"
            "[Outro: tape hiss, loop point]"
        ),
        "exclude_extra": "no fade in, no fade out at loop, no long silence at start, no sound effects, no foley, no distortion, no epic drop, no piano ballad cliches, no new age waterfall pads",
        "udio": (
            "cinematic ambient, neoclassical, felt piano, celesta, glockenspiel, solo cello, "
            "analog pad, rain, tape hiss, 64 bpm, a minor, instrumental, sparse, intimate, "
            "seamless loop, no drums, no vocals"
        ),
        "zh": (
            "电影感氛围新古典，毡音钢琴、钢片琴/钟琴、独奏大提琴、暖模拟铺底，远处雨声与河水实地录音，"
            "轻微磁带底噪；64 BPM，A 小调，4/4，器乐，无歌词、无鼓。11 音主题动机以"
            "“长-短-长”节奏出现 4 次：钢琴碎片 → 钢片琴完整陈述 → 大提琴发展 → 钢琴回归；"
            "稀疏、呼吸感、苦涩但有一线希望；不要史诗高潮，不要真实鸟叫采样。60 秒无缝循环，首尾可接。"
        ),
        "structure": [
            ("0:00–0:15", "前奏：雨声、磁带底噪、钢琴只弹动机前 3 个音；留白多"),
            ("0:15–0:30", "Theme A：钢片琴完整 11 音，大提琴低音对位，pad 轻铺"),
            ("0:30–0:45", "发展：大提琴接动机，钢琴分解和弦，情绪略起但不爆"),
            ("0:45–1:00", "回归：钢琴碎片，停在 Am(add9) 悬置和弦，雨声/底噪回到开头"),
        ],
        "mix": "60.000 s；-16 LUFS integrated；-1.5 dBTP；44.1 kHz/16-bit mono 游戏版；保留立体声母版；循环点无淡入淡出",
        "notes": "主菜单会循环很久：不要有大旋律钩子反复轰炸；钢片琴代表喜鹊，不要用真实鸟叫当主旋律。",
    },
    {
        "id": "bgm_ending_good",
        "file": "bgm/bgm_ending_good.wav",
        "title": "好结局 · 心声不必都变历史",
        "role": "CUT_04A 好结局",
        "duration": 45,
        "loop": False,
        "bpm": 64,
        "key": "C major",
        "meter": "4/4",
        "mood": "warm, grateful, quiet sunrise, tender resolution",
        "instrumentation": "felt piano, celesta, solo cello, warm string ensemble, wordless female hum, soft bell",
        "suno_short": (
            "warm cinematic neoclassical, felt piano, celesta, solo cello, warm strings, "
            "wordless female hum, soft bell, 64 BPM, C major, instrumental, hopeful, tender, "
            "45 seconds, no drums, no lyrics"
        ),
        "suno_long": (
            "A warm, resolved 45-second ending cue for the good ending of a 2D game about a songbird. "
            "64 BPM, C major, 4/4. The same 11-note magpie motif from the main theme, now in major, "
            "stated three times over 45 seconds: felt piano, then solo cello, then warm strings with "
            "a wordless female hum (no words). A single celesta bell at the final resolution. "
            "Intimate, grateful, a quiet sunrise after rain. No drums, no percussion, no lyrics, "
            "no epic trailer, no choir. Fade in 1 s, fade out 2 s, mono-compatible."
        ),
        "lyrics": (
            "[Instrumental]\n"
            "[Intro: soft piano, rain tail]\n"
            "[Theme: cello states the major 11-note motif]\n"
            "[Rise: strings and wordless female hum join, piano arpeggios]\n"
            "[Resolution: full statement resolves to C major; single celesta bell; fade]"
        ),
        "exclude_extra": "no sound effects, no foley, no distortion, no triumphant brass, no pop drums, no key change to bombast",
        "udio": (
            "warm cinematic neoclassical, felt piano, celesta, solo cello, string ensemble, "
            "wordless female hum, soft bell, 64 bpm, c major, instrumental, hopeful, tender, "
            "no drums, no lyrics"
        ),
        "zh": (
            "温暖、解决感强的 45 秒好结局配乐。64 BPM，C 大调，4/4。主题曲的 11 音喜鹊动机转到大调，"
            "45 秒内出现 3 次：钢琴 → 大提琴 → 暖弦乐 + 无词女声哼唱（不要歌词）。"
            "最后用一记钢片琴铃音落在 C 大调。亲密、感激、雨后初晴；无鼓、无歌词、无史诗预告片、无合唱。"
            "1 秒淡入、2 秒淡出，单声道兼容。"
        ),
        "structure": [
            ("0:00–0:08", "钢琴 + 雨声尾巴，动机碎片"),
            ("0:08–0:20", "大提琴完整大调动机，钢琴轻伴奏"),
            ("0:20–0:32", "暖弦乐与无词女声加入，情绪抬升但不爆"),
            ("0:32–0:45", "完整动机解决到 C 大调，一记钢片琴铃音，淡出"),
        ],
        "mix": "45.000 s；-15 LUFS integrated；-1.5 dBTP；1 s 淡入 / 2 s 淡出；44.1 kHz/16-bit mono 游戏版",
        "notes": "与主主题共用动机；好结局是“自己的声音被接住”，不是胜利进行曲。",
    },
    {
        "id": "bgm_ending_bad",
        "file": "bgm/bgm_ending_bad.wav",
        "title": "坏结局 B1 · 沉默",
        "role": "CUT_04B1 坏结局·沉默（当前单文件坏结局）",
        "duration": 40,
        "loop": False,
        "bpm": 58,
        "key": "A minor",
        "meter": "4/4",
        "mood": "hollow, unresolved, intimate, after the rain",
        "instrumentation": "detuned music box, felt piano, low cello, rain, tape hiss",
        "suno_short": (
            "melancholic neoclassical, detuned music box, felt piano, low cello, rain, tape hiss, "
            "58 BPM, A minor, instrumental, sparse, unresolved, 40 seconds, no drums, no vocals"
        ),
        "suno_long": (
            "A sparse, unresolved 40-second bad-ending cue for the 'silent' ending of a 2D game. "
            "58 BPM, A minor, 4/4. The 11-note magpie motif is fragmented: only the first three notes "
            "appear, then a long pause, then a detuned music-box echo. Felt piano, low cello, rain and "
            "tape hiss. No vocals, no drums, no resolution; end on a suspended chord and let the tape "
            "hiss continue. Intimate, hollow, not horror. No jump scares, no gore."
        ),
        "lyrics": (
            "[Instrumental]\n"
            "[Intro: rain, tape hiss, piano plays only the first three notes]\n"
            "[Pause: long silence, low cello swell]\n"
            "[Echo: detuned music box repeats a broken fragment]\n"
            "[End: suspended chord, tape hiss continues, no resolution]"
        ),
        "exclude_extra": "no sound effects, no foley, no distortion, no horror stings, no jump scare, no dissonant screaming, no drums",
        "udio": (
            "melancholic neoclassical, detuned music box, felt piano, low cello, rain, tape hiss, "
            "58 bpm, a minor, instrumental, sparse, unresolved, no drums, no vocals"
        ),
        "zh": (
            "稀疏、未解决的 40 秒坏结局配乐（沉默结局）。58 BPM，A 小调，4/4。"
            "11 音喜鹊动机被拆碎：只出现前 3 个音，长停顿，然后是一段走音的音乐盒回声。"
            "毡音钢琴、低音大提琴、雨声、磁带底噪；无人声、无鼓、无解决；"
            "停在悬置和弦上，让底噪继续。亲密、空洞，不要恐怖片惊吓、不要血腥。"
        ),
        "structure": [
            ("0:00–0:08", "雨声、底噪，钢琴只弹动机前 3 个音"),
            ("0:08–0:20", "长停顿，低音大提琴缓慢起伏"),
            ("0:20–0:32", "走音音乐盒重复破碎动机"),
            ("0:32–0:40", "悬置和弦，底噪继续，不解决"),
        ],
        "mix": "40.000 s；-18 LUFS integrated；-2.0 dBTP；1 s 淡入 / 2 s 淡出；44.1 kHz/16-bit mono 游戏版",
        "notes": "当前游戏只加载一个 bgm_ending_bad；B1 用于这个文件。若拆分 B1/B2，需要加第二个文件和代码分支。",
    },
    {
        "id": "bgm_ending_bad_scare",
        "file": "bgm/bgm_ending_bad_scare.wav",
        "title": "坏结局 B2 · 惊飞（可选扩展）",
        "role": "CUT_04B2 坏结局·惊飞（可选，当前未单独加载）",
        "duration": 45,
        "loop": False,
        "bpm": 60,
        "key": "A minor",
        "meter": "4/4",
        "mood": "memory played back wrong, degraded, unsettling, not horror",
        "instrumentation": "degraded radio/megaphone, tape saturation, low drone, feedback, felt piano fragments",
        "suno_short": (
            "dark ambient neoclassical, degraded radio, megaphone, tape saturation, low drone, "
            "feedback, felt piano fragments, 60 BPM, A minor, instrumental, unsettling, "
            "45 seconds, no drums, no vocals"
        ),
        "suno_long": (
            "A 45-second 'scare away' bad-ending cue. The same 11-note motif is played through a broken "
            "megaphone and radio: bit-crushed, pitch-unstable, swallowed by feedback and tape saturation. "
            "Low drone, distorted piano fragments, no drums, no vocals, no lyrics. It should feel like a "
            "memory being played back incorrectly, not a horror jump scare. End with a power-down click "
            "and three seconds of static. No gore, no screaming, no jump scare."
        ),
        "lyrics": (
            "[Instrumental]\n"
            "[Intro: megaphone click, radio static, first motif notes]\n"
            "[Degrade: motif through broken speaker, pitch drifts, feedback rises]\n"
            "[Collapse: low drone, fragments of the motif, no resolution]\n"
            "[End: power-down click, three seconds of static]"
        ),
        "exclude_extra": "no horror, no jump scare, no screaming, no gore, no drums",
        "udio": (
            "dark ambient, neoclassical, degraded radio, megaphone, tape saturation, low drone, "
            "feedback, piano fragments, 60 bpm, a minor, instrumental, unsettling, no drums, no vocals"
        ),
        "zh": (
            "45 秒“惊飞”坏结局配乐（可选扩展）。同一个 11 音动机通过破损的喇叭/收音机播放："
            "位深压缩、音高不稳、被反馈和磁带饱和吞没；低音 drone、失真钢琴碎片；"
            "无人声、无鼓、无歌词。像一段记忆被错误回放，不要恐怖片惊吓、不要尖叫、不要血腥。"
            "结尾用断电咔哒 + 3 秒静电。"
        ),
        "structure": [
            ("0:00–0:10", "喇叭咔哒、收音机静电，动机前几个音"),
            ("0:10–0:25", "动机经过破喇叭，音高漂移，反馈渐起"),
            ("0:25–0:38", "低音 drone，动机碎片崩塌，不解决"),
            ("0:38–0:45", "断电咔哒，3 秒静电，结束"),
        ],
        "mix": "45.000 s；-15 LUFS integrated；-1.5 dBTP；1 s 淡入 / 2 s 淡出；44.1 kHz/16-bit mono 游戏版",
        "notes": "只作为可选扩展；当前代码没有单独加载这个文件。若使用，需要 EndingOverlay 按 ending_id 分支。",
    },
]

MOTIF_TABLE = [
    (1, "A4", 1, "Am"),
    (2, "C5", 2, "Am"),
    (3, "E5", 2, "Am"),
    (4, "D5", 2, "F"),
    (5, "C5", 1, "F"),
    (6, "A4", 1, "C"),
    (7, "G4", 1, "C"),
    (8, "A4", 1, "C"),
    (9, "C5", 1, "C"),
    (10, "E5", 1, "G"),
    (11, "A5", 3, "G"),
]


def join_parts(*parts: str) -> str:
    return ", ".join(p.strip().strip(",") for p in parts if p and p.strip())


def exclude_for(track: dict, lang: str = "en") -> str:
    base = GLOBAL_EXCLUDE if lang == "en" else GLOBAL_EXCLUDE_ZH
    extra = track.get("exclude_extra", "")
    return join_parts(base, extra)


def build_json() -> dict:
    tracks = []
    for t in TRACKS:
        tracks.append({
            **t,
            "exclude_en": exclude_for(t, "en"),
            "exclude_zh": exclude_for(t, "zh"),
            "suno_style_short": t["suno_short"],
            "suno_style_long": t["suno_long"],
            "suno_lyrics": t["lyrics"],
            "udio_tags": t["udio"],
            "zh_prompt": t["zh"],
        })
    return {
        "version": 1,
        "project": "心声都已变历史",
        "purpose": "AI music prompts for the main theme and ending variations",
        "motif": MOTIF,
        "global_exclude_en": GLOBAL_EXCLUDE,
        "global_exclude_zh": GLOBAL_EXCLUDE_ZH,
        "tracks": tracks,
    }


def build_md(data: dict) -> str:
    L: list[str] = []
    add = L.append
    add("# 15 主题曲生成提示词")
    add("")
    add("> 目标：给《心声都已变历史》生成**主题曲 + 两个结局变奏**。")
    add("> 默认工具：Suno / Udio / Stable Audio / MusicGen；全部 **instrumental，无歌词**。")
    add("> 机器可读版：[`prompts/music/theme_prompts.json`](../../../prompts/music/theme_prompts.json)。")
    add("")
    add("## 0. 音乐定位")
    add("")
    add("| 项 | 设定 |")
    add("|---|---|")
    add("| 一句话 | 一只受伤的小山雀，用捡来的电喇叭学会别人的歌，最后必须用自己的声音回答。 |")
    add("| 听感 | 雨后森林、近距离、呼吸感、克制；不是史诗，不是治愈系咖啡厅，不是恐怖片。 |")
    add("| 三个关键词 | distance / breath / answer（距离、呼吸、回答） |")
    add("| 主题动机 | 喜鹊 11 音：时值 `1 2 2 2 1 1 1 1 1 1 3`；游戏内 252 BPM，主题曲取 1/4 速 63–64 BPM |")
    add("| 推荐速度 | **64 BPM**：16 拍 = 15.0 秒，4 遍正好 60 秒循环 |")
    add("| 主调性 | A 小调；好结局转 C 大调；坏结局留在 A 小调/悬置 |")
    add("| 配器 | 毡音钢琴、钢片琴/钟琴（代表喜鹊）、独奏大提琴、暖模拟 pad、雨/河/磁带底噪；可选无词女声哼唱 |")
    add("| 禁止 | 鼓组、打击乐、EDM、摇滚、爵士、史诗预告片、铜管大轰炸、真实鸟叫采样、歌词、念白 |")
    add("")
    add("> 当前占位：`bgm_title.wav` 是 60 秒 CC0 钢琴曲；本提示词用于替换为**有 11 音动机的定制主题**。")
    add("> 地图内仍然**绝不播放 BGM**；主题曲只出现在菜单/标题/过场/结局。")
    add("")
    add("## 1. 11 音主题动机")
    add("")
    add("```text")
    add("时值比：1  2  2  2  1  1  1  1  1  1  3")
    add("音高： A4 C5 E5 D5 C5 A4 G4 A4 C5 E5 A5")
    add("和弦： Am Am Am F  F  C  C  C  C  G  G")
    add("```")
    add("")
    add("| # | 音高 | 时值（拍） | 起始拍 | 和弦 |")
    add("|---|---|---:|---:|---|")
    start = 1
    for idx, note, dur, chord in MOTIF_TABLE:
        add(f"| {idx} | {note} | {dur} | {start} | {chord} |")
        start += dur
    add("")
    add("> 64 BPM 下一拍 0.9375 秒；一个动机 16 拍 = 15.0 秒；4 遍 = 60 秒。")
    add("")
    add(f"- {MOTIF['description_zh']}")
    add("- 动机轮廓：`A4 C5 E5 D5 C5 A4 G4 A4 C5 E5 A5`，先上行、回落、再上行到 A5。")
    add("- 主题曲里不要严格照搬游戏内的 252 BPM；用 **63–64 BPM 的四分速**，让同一比例听起来像“回忆中的歌”。")
    add("- 好结局把最后落点改成 C6/E5，解决到 C 大调；坏结局保留 A5 悬置，或不弹最后一个音。")
    add("")
    add("## 2. 主主题曲 · 60 秒循环")
    add("")
    add(f"**文件**：`{TRACKS[0]['file']}` · **时长**：60.0 s · **循环**：是 · **BPM**：64 · **调性**：A minor")
    add("")
    add("### 2.1 Suno")
    add("")
    add("**Style（短）**")
    add("")
    add("```text")
    add(TRACKS[0]["suno_short"])
    add("```")
    add("")
    add("**Style（长 / Stable Audio 可用）**")
    add("")
    add("```text")
    add(TRACKS[0]["suno_long"])
    add("```")
    add("")
    add("> 可选：如果想让主题曲有人声，只允许**无词哼唱**。在 Style 短版末尾加 `distant wordless female hum, no words`；Lyrics 仍写 `[Instrumental]`；Exclude 保留 `lyrics, words`。如果工具仍然生成歌词，放弃人声版。")
    add("")
    add("**Lyrics / Structure**")
    add("")
    add("```text")
    add(TRACKS[0]["lyrics"])
    add("```")
    add("")
    add("**Exclude**")
    add("")
    add("```text")
    add(exclude_for(TRACKS[0]))
    add("```")
    add("")
    add("**中文提示词**")
    add("")
    add("```text")
    add(TRACKS[0]["zh"])
    add("```")
    add("")
    add("**Udio tags**")
    add("")
    add("```text")
    add(TRACKS[0]["udio"])
    add("```")
    add("")
    add("### 2.2 编曲时间轴")
    add("")
    add("| 时间 | 编曲 | 动机 |")
    add("|---|---|---|")
    for t, desc in TRACKS[0]["structure"]:
        add(f"| {t} | {desc} | 见上表 |")
    add("")
    add("### 2.3 混音 / 循环")
    add("")
    add(f"- {TRACKS[0]['mix']}")
    add("- 生成 1:30–2:00，取 0:00–1:00；用 1–2 秒等功率交叉淡化把尾巴接回开头；不要淡出。")
    add("- 单声道兼容检查：在 mono 下不能有相位抵消导致的动机消失。")
    add("")
    add("## 3. 好结局 · 45 秒")
    add("")
    add(f"**文件**：`{TRACKS[1]['file']}` · **时长**：45.0 s · **循环**：否 · **BPM**：64 · **调性**：C major")
    add("")
    add("**Suno Style（短）**")
    add("")
    add("```text")
    add(TRACKS[1]["suno_short"])
    add("```")
    add("")
    add("**Suno Style（长）**")
    add("")
    add("```text")
    add(TRACKS[1]["suno_long"])
    add("```")
    add("")
    add("**Lyrics / Structure**")
    add("")
    add("```text")
    add(TRACKS[1]["lyrics"])
    add("```")
    add("")
    add("**Exclude**")
    add("")
    add("```text")
    add(exclude_for(TRACKS[1]))
    add("```")
    add("")
    add("**中文提示词**")
    add("")
    add("```text")
    add(TRACKS[1]["zh"])
    add("```")
    add("")
    add("**Udio tags**")
    add("")
    add("```text")
    add(TRACKS[1]["udio"])
    add("```")
    add("")
    add("**编曲时间轴**")
    add("")
    add("| 时间 | 编曲 |")
    add("|---|---|")
    for t, desc in TRACKS[1]["structure"]:
        add(f"| {t} | {desc} |")
    add("")
    add(f"- {TRACKS[1]['mix']}")
    add("")
    add("## 4. 坏结局 B1 · 沉默 · 40 秒")
    add("")
    add(f"**文件**：`{TRACKS[2]['file']}` · **时长**：40.0 s · **循环**：否 · **BPM**：58 · **调性**：A minor")
    add("")
    add("**Suno Style（短）**")
    add("")
    add("```text")
    add(TRACKS[2]["suno_short"])
    add("```")
    add("")
    add("**Suno Style（长）**")
    add("")
    add("```text")
    add(TRACKS[2]["suno_long"])
    add("```")
    add("")
    add("**Lyrics / Structure**")
    add("")
    add("```text")
    add(TRACKS[2]["lyrics"])
    add("```")
    add("")
    add("**Exclude**")
    add("")
    add("```text")
    add(exclude_for(TRACKS[2]))
    add("```")
    add("")
    add("**中文提示词**")
    add("")
    add("```text")
    add(TRACKS[2]["zh"])
    add("```")
    add("")
    add("**Udio tags**")
    add("")
    add("```text")
    add(TRACKS[2]["udio"])
    add("```")
    add("")
    add("**编曲时间轴**")
    add("")
    add("| 时间 | 编曲 |")
    add("|---|---|")
    for t, desc in TRACKS[2]["structure"]:
        add(f"| {t} | {desc} |")
    add("")
    add(f"- {TRACKS[2]['mix']}")
    add("")
    add("## 5. 坏结局 B2 · 惊飞 · 45 秒（可选扩展）")
    add("")
    add(f"**文件**：`{TRACKS[3]['file']}` · **时长**：45.0 s · **循环**：否 · **BPM**：60 · **调性**：A minor")
    add("")
    add("> 当前代码只加载 `bgm_ending_bad.wav`。B2 是可选扩展；若要单独使用，需要 `EndingOverlay` 按 `ending_id` 分支。")
    add("")
    add("**Suno Style（短）**")
    add("")
    add("```text")
    add(TRACKS[3]["suno_short"])
    add("```")
    add("")
    add("**Suno Style（长）**")
    add("")
    add("```text")
    add(TRACKS[3]["suno_long"])
    add("```")
    add("")
    add("**Lyrics / Structure**")
    add("")
    add("```text")
    add(TRACKS[3]["lyrics"])
    add("```")
    add("")
    add("**Exclude**")
    add("")
    add("```text")
    add(exclude_for(TRACKS[3]))
    add("```")
    add("")
    add("**中文提示词**")
    add("")
    add("```text")
    add(TRACKS[3]["zh"])
    add("```")
    add("")
    add("**Udio tags**")
    add("")
    add("```text")
    add(TRACKS[3]["udio"])
    add("```")
    add("")
    add("## 6. 生成工作流")
    add("")
    add("| 步骤 | 做法 |")
    add("|---|---|")
    add("| 1 | Suno 开 Custom + Instrumental；Style 用短版；Lyrics 只放结构标签；Exclude 单独填 |")
    add("| 2 | Style influence 60–70%，Weirdness 10–20%，Audio influence 0；固定 seed 生成 3–4 版 |")
    add("| 3 | 选“动机清楚、无鼓、无人声、无鸟叫采样”的一版；用 Extend 补到 1:30–2:00 |")
    add("| 4 | 导出 stems（人声/鼓/贝斯/其他），删掉意外出现的人声与鼓 |")
    add("| 5 | 取 0:00–1:00，做 1–2 秒等功率循环交叉淡化；检查循环点无咔哒 |")
    add("| 6 | 单声道折叠检查；导出 44.1 kHz/16-bit mono WAV，替换 `resources/audio/bgm/` |")
    add("| 7 | 更新 [11 音效资源需求清单](11-音效资源需求清单.md) / [12 音频来源与许可](12-音频来源与许可.md)；登记 AI 工具、日期、许可 |")
    add("")
    add("### Suno / Udio / Stable Audio 参数")
    add("")
    add("| 工具 | 设置 |")
    add("|---|---|")
    add("| Suno | Custom Mode；Instrumental ON；Style 用短版；Lyrics 用结构标签；Exclude 单独填；生成 1:30–2:00 |")
    add("| Udio | Instrumental ON；Prompt 用英文长版；Tags 用 `udio_tags`；Clarity 60%；生成 1:30 |")
    add("| Stable Audio | 用英文长版；Duration 60 s；Steps 100；Guidance 7；生成 3 版挑动机最清楚的 |")
    add("| MusicGen | 用英文长版前 2 句；30 s 分段生成后拼接；只适合做草图 |")
    add("")
    add("## 7. 验收清单")
    add("")
    add("- [ ] 60.0 s 循环版能听出至少 3–4 次 11 音动机；不是只有氛围 pad")
    add("- [ ] 无人声、无歌词、无鼓、无真实鸟叫采样、无史诗高潮")
    add("- [ ] 循环点无咔哒、无淡出；开头没有长静音")
    add("- [ ] 单声道折叠后动机仍在；峰值 ≤ −3 dBFS，整体 −16 LUFS 左右")
    add("- [ ] 好结局与主主题共用动机，但转大调、有解决；坏结局不解决")
    add("- [ ] 菜单循环 10 分钟不疲劳；地图内仍然 0 BGM")
    add("- [ ] 文件名/时长与 11 号清单一致；AI 生成许可已登记")
    add("")
    add("## 8. 许可与记录")
    add("")
    add("- Suno / Udio 的商用许可取决于订阅与生成时间；入库前确认条款，并在 [12 音频来源与许可](12-音频来源与许可.md) 增加一行“AI 生成”记录（工具、版本、日期、prompt id）。")
    add("- 不要把受版权保护的参考曲放进 audio influence；本提示词只描述听感，不克隆具体作品。")
    add("- 若保留 CC0 占位版，注意 `bgm_title.wav` 当前是 CC0；替换后许可类型会变成 AI 工具条款。")
    add("")
    add("## 9. 文件索引")
    add("")
    add("- [`prompts/music/theme_prompts.json`](../../../prompts/music/theme_prompts.json)：机器可读 prompt 包")
    add("- [`tools/gen_music_prompts.py`](../../../tools/gen_music_prompts.py)：本文件生成脚本")
    add("- [06 声音系统设计](06-声音系统设计.md)：音乐规则与总线")
    add("- [11 音效资源需求清单](11-音效资源需求清单.md)：bgm 文件名/时长")
    add("- [12 音频来源与许可](12-音频来源与许可.md)：许可记录")
    add("")
    return "\n".join(L) + "\n"


def main() -> None:
    data = build_json()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    md = build_md(data)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"wrote {OUT_MD.relative_to(ROOT)} ({len(md)} chars)")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
