#!/usr/bin/env python3
"""生成策划案所需图示（真实 PNG，禁止 ASCII 图）。
用法: python3 tools/gen_design_images.py
输出: docs/pugc-preproduction/xinsheng/images/*.png
"""
from __future__ import annotations

import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "pugc-preproduction", "xinsheng", "images")
FONT_R = "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
FONT_B = "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc"

# 设计色板（与 07-美术占位与界面规范 保持一致）
BG = "#0E1412"
PANEL = "#16211E"
PANEL2 = "#1D2B27"
LINE = "#2E423B"
TEXT = "#E8F1EC"
SUB = "#9FB3AC"
GREEN = "#6FD3A8"
YELLOW = "#F2C14E"
PINK = "#E58A9C"
BLUE = "#6FA8DC"
GRAY = "#8A9A94"
BROWN = "#A9835B"


_font_cache: dict[tuple[int, bool], ImageFont.FreeTypeFont] = {}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    key = (size, bold)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONT_B if bold else FONT_R, size)
    return _font_cache[key]


def canvas(w: int, h: int, title: str = "", note: str = "") -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    # 细网点底纹，避免纯色背景
    for x in range(0, w, 40):
        for y in range(0, h, 40):
            d.point((x, y), fill="#16211E")
    if title:
        d.text((44, 30), title, font=font(34, True), fill=TEXT)
    if note:
        d.text((44, 78), note, font=font(18), fill=SUB)
    return img, d


def tw(d: ImageDraw.ImageDraw, s: str, f: ImageFont.FreeTypeFont) -> float:
    return d.textlength(s, font=f)


def center_text(d, box, s, f, fill):
    x0, y0, x1, y1 = box
    w = tw(d, s, f)
    asc, desc = f.getmetrics()
    h = asc + desc
    d.text(((x0 + x1 - w) / 2, (y0 + y1 - h) / 2), s, font=f, fill=fill)


def wrap_text(d, box, s, f, fill, lh=None, align="left"):
    """按像素宽度换行，中文按字符断行。"""
    x0, y0, x1, y1 = box
    lh = lh or (f.size + 8)
    lines: list[str] = []
    cur = ""
    for ch in s:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if tw(d, cur + ch, f) > (x1 - x0) and cur:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    y = y0
    for line in lines:
        x = x0 + ((x1 - x0 - tw(d, line, f)) / 2 if align == "center" else 0)
        d.text((x, y), line, font=f, fill=fill)
        y += lh
        if y + f.size > y1:
            break


def panel(d, box, radius=14, fill=PANEL, outline=LINE, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def node(d, box, title, sub="", fill=PANEL, outline=LINE, tcolor=TEXT, scolor=SUB,
         tsize=26, ssize=17, radius=16):
    panel(d, box, radius=radius, fill=fill, outline=outline)
    x0, y0, x1, y1 = box
    f1 = font(tsize, True)
    if sub:
        f2 = font(ssize)
        total = f1.size + 6 + f2.size * max(1, sub.count("\n") + 1)
        ty = (y0 + y1) / 2 - total / 2
        d.text(((x0 + x1 - tw(d, title, f1)) / 2, ty), title, font=f1, fill=tcolor)
        yy = ty + f1.size + 8
        for line in sub.split("\n"):
            d.text(((x0 + x1 - tw(d, line, f2)) / 2, yy), line, font=f2, fill=scolor)
            yy += f2.size + 4
    else:
        center_text(d, box, title, f1, tcolor)


def arrow(d, pts, color=GREEN, width=3, head=13, dash=False):
    if dash:
        _dashed_polyline(d, pts, color, width, 12, 8)
    else:
        d.line(pts, fill=color, width=width, joint="curve")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    for da in (math.radians(150), math.radians(-150)):
        d.line([(x1, y1), (x1 + head * math.cos(ang + da), y1 + head * math.sin(ang + da))],
               fill=color, width=width)


def _dashed_polyline(d, pts, color, width, dash, gap):
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        length = math.hypot(x1 - x0, y1 - y0)
        if length == 0:
            continue
        step = 0
        while step < length:
            a = step / length
            b = min(1.0, (step + dash) / length)
            d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a),
                    (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=color, width=width)
            step += dash + gap


def label(d, x, y, s, color=SUB, size=16, bold=False, anchor="la"):
    d.text((x, y), s, font=font(size, bold), fill=color, anchor=anchor)


def chip(d, x, y, s, fg, bg=None, pad=9, size=15):
    f = font(size, True)
    w = tw(d, s, f) + pad * 2
    d.rounded_rectangle((x, y, x + w, y + size + 12), radius=(size + 12) // 2,
                        fill=bg or PANEL2, outline=fg, width=2)
    d.text((x + pad, y + 5), s, font=f, fill=fg)
    return w


def legend(d, x, y, items, title="图例", size=16):
    label(d, x, y, title, TEXT, 19, True)
    yy = y + 32
    for kind, color, text in items:
        if kind == "box":
            d.rectangle((x, yy + 3, x + 22, yy + 19), fill=color, outline=SUB)
        elif kind == "line":
            d.line([(x, yy + 11), (x + 24, yy + 11)], fill=color, width=3)
            arrow(d, [(x + 24, yy + 11), (x + 30, yy + 11)], color, 3, 8)
        elif kind == "dash":
            d.line([(x, yy + 11), (x + 26, yy + 11)], fill=color, width=3)
        elif kind == "dot":
            d.ellipse((x + 5, yy + 5, x + 17, yy + 17), fill=color)
        label(d, x + 36, yy, text, SUB, size)
        yy += 30


# ---------------------------------------------------------------- 1. 世界地图
def img_world_map():
    img, d = canvas(1700, 1060, "《心声都已变历史》世界地图结构",
                    "6 个单屏房间 + 过场与结局；P1–P9 为声纹解谜节点，箭头为可行走通路")
    # 回声河（竖向水域，隔开 Z5 与 Z6）
    d.polygon([(1298, 690), (1378, 690), (1394, 1010), (1282, 1010)], fill="#16283A")
    d.line([(1298, 690), (1378, 690)], fill=BLUE, width=3)
    label(d, 1300, 656, "回声河", BLUE, 16, True)
    label(d, 1316, 930, "不", BLUE, 17, True)
    label(d, 1310, 960, "可渡", BLUE, 17, True)

    boxes = {
        "Z1": (90, 175, 390, 325),
        "Z2": (90, 455, 390, 605),
        "Z3": (470, 455, 770, 605),
        "Z4": (950, 440, 1250, 590),
        "Z5": (950, 740, 1250, 890),
        "Z6": (1390, 740, 1660, 890),
    }
    zones = {
        "Z1": ("Z1 断羽坡", "教学 · 受伤\n啄击 / 鸣叫", GREEN),
        "Z2": ("Z2 苔藓谷", "回声花三连\n声纹识别", GREEN),
        "Z3": ("Z3 空树洞", "拾得电喇叭\n录音 / 回放", YELLOW),
        "Z4": ("Z4 枯木岭", "惊鸦 · 潜行\n铁喙把守", PINK),
        "Z5": ("Z5 声纹渡口", "三声合鸣\n借声渡河", BLUE),
        "Z6": ("Z6 对岸鹊林", "终章对唱\n结局分支", PINK),
    }
    for k, box in boxes.items():
        t, sub, c = zones[k]
        node(d, box, t, sub, fill=PANEL, outline=c, tcolor=c, tsize=27)

    # 通路与门禁
    arrow(d, [(240, 327), (240, 453)], GREEN)
    label(d, 252, 372, "P1 藤蔓之门", SUB, 15)
    arrow(d, [(392, 530), (468, 530)], GREEN)
    label(d, 396, 496, "P2 三花", SUB, 14)
    arrow(d, [(772, 522), (948, 516)], GREEN)
    label(d, 772, 460, "P3 远程鼓", SUB, 15)
    label(d, 772, 480, "P4 双声叠合", SUB, 15)
    arrow(d, [(1100, 592), (1100, 738)], GREEN)
    label(d, 1112, 628, "P5 惊鸦", SUB, 15)
    label(d, 1112, 650, "P6 残响", SUB, 15)

    # 藤桥
    d.line([(1252, 815), (1388, 815)], fill=BROWN, width=14)
    for i in range(6):
        d.line([(1262 + i * 24, 800), (1262 + i * 24, 830)], fill="#5C4630", width=3)
    label(d, 1254, 742, "P7 三声合鸣", BLUE, 15)
    label(d, 1254, 838, "P8 藤桥 12s", BLUE, 15)
    label(d, 1394, 700, "P9 终章对唱", PINK, 15, True)

    chip(d, 90, 120, "起点 · 过场 CUT_01 喜鹊之歌", GREEN)
    chip(d, 470, 412, "关键道具：电喇叭", YELLOW)
    chip(d, 1402, 908, "结局 CUT_04A / CUT_04B", PINK)

    legend(d, 1340, 130, [
        ("line", GREEN, "可通行 / 已解锁"),
        ("line", PINK, "敌意或情绪压力区"),
        ("line", BLUE, "声音型机关"),
        ("dot", YELLOW, "关键道具 / 剧情锚点"),
        ("box", "#16283A", "不可通行水域"),
    ], "图例")
    label(d, 1340, 320, "地图尺寸约定", TEXT, 19, True)
    for i, s in enumerate(["每房间 1280×720，单屏无滚动", "房间出入口宽 96px", "主角移速 150 px/s", "横向单程 8.5s，约一屏"]):
        label(d, 1340, 352 + i * 30, "· " + s, SUB, 15)
    label(d, 1340, 486, "节奏目标", TEXT, 19, True)
    for i, s in enumerate(["Z1–Z2 各 3–4 分钟", "Z3–Z4 各 4–5 分钟", "Z5 5 分钟 / Z6 4 分钟", "全流程 22–28 分钟"]):
        label(d, 1340, 518 + i * 30, "· " + s, SUB, 15)

    img.save(os.path.join(OUT, "01-世界地图结构.png"))


# ---------------------------------------------------------------- 2. 核心循环
def img_core_loop():
    img, d = canvas(1600, 820, "核心循环：听见 → 靠近 → 录下 → 用声音说话",
                    "声音既是信息，也是钥匙；电喇叭把「声音」变成可携带、可组合的道具")
    stage_boxes = [
        ((400, 198, 720, 342), "① 探索 / 听见", "远方声源随距离衰减\n用耳朵与声波环定位", GREEN),
        ((630, 398, 950, 542), "② 靠近 / 分辨", "看清声纹：木·石·水·鸟\n越近录音品质越高", YELLOW),
        ((400, 598, 720, 742), "③ 录制 / 组合", "3 个录音槽保留声纹与品质\n可单独播放或叠合", BLUE),
        ((170, 398, 490, 542), "④ 共鸣 / 推进", "声纹匹配的机关开启\n新区域 · 新剧情 · 新声源", PINK),
    ]
    for box, title, sub, col in stage_boxes:
        node(d, box, title, sub, fill=PANEL, outline=col, tcolor=col, tsize=25, ssize=16)

    # 顺时针正交回路
    arrow(d, [(722, 270), (790, 270), (790, 396)], LINE, 3, 12)
    arrow(d, [(790, 544), (790, 670), (722, 670)], LINE, 3, 12)
    arrow(d, [(398, 670), (330, 670), (330, 544)], LINE, 3, 12)
    arrow(d, [(330, 396), (330, 270), (398, 270)], LINE, 3, 12)

    label(d, 518, 420, "声", TEXT, 60, True)
    label(d, 500, 556, "PLAYER  LOOP", SUB, 13)

    # 右侧说明
    panel(d, (1000, 130, 1560, 450))
    label(d, 1024, 152, "三层循环", TEXT, 22, True)
    rows = [
        ("30 秒", "听到一声 → 走过去 → 找到声源", GREEN),
        ("3 分钟", "一个房间的声纹组合解谜 → 开门", YELLOW),
        ("一局", "6 房间 → 渡河 → 对唱 → 两种结局", PINK),
    ]
    yy = 200
    for tag, s, c in rows:
        chip(d, 1024, yy, tag, c)
        label(d, 1124, yy + 4, s, SUB, 17)
        yy += 66

    panel(d, (1000, 470, 1560, 790))
    label(d, 1024, 492, "失败与恢复", TEXT, 22, True)
    items = [
        "· 无战斗、无死亡：受伤只会减速 25%",
        "· 掉河 → 回渡口，保留全部录音",
        "· 录音品质不足 → 机关不响应，可重录",
        "· 对唱失败 → 直接进入结局，不重试",
        "· 无计时压力，唯一倒计时是 12s 藤桥",
    ]
    for k, s in enumerate(items):
        label(d, 1024, 536 + k * 40, s, SUB, 17)
    label(d, 1024, 744, "设计意图：让玩家敢试、敢错、敢把声音乱放", GREEN, 17, True)
    img.save(os.path.join(OUT, "01-核心循环.png"))


# ---------------------------------------------------------------- 3. 系统依赖
def img_system_deps():
    img, d = canvas(1600, 1040, "系统分层与并行开发边界",
                    "实线 = 直接依赖（只能向下调用）；虚线 = 事件广播（EventBus，可跨层）；同层系统可完全并行")
    layers = [
        ("表现层 S8 / S9", "UI · 过场呈现", GRAY, ["HUD / 地图", "主菜单 / 设置", "对话气泡 S8", "过场演出 CUT"]),
        ("叙事层 S7 / S10", "判定 · 分支", PINK, ["对唱判定 S7", "结局状态机 S10", "剧情触发器", "—"]),
        ("玩法层 S3 / S6", "道具 · 机关", YELLOW, ["电喇叭 S3", "共鸣节点 S6", "—", "—"]),
        ("声音层 S4 / S5", "传播 · 录音", BLUE, ["声音场 S4", "声源与录音 S5", "音频总线 AudioDirector", "—"]),
        ("基础层 S1 / S2", "行动 · 发声", GREEN, ["主角行动 S1", "发声与啄击 S2", "EventBus 信号总线", "存档 / 检查点（Later）"]),
    ]
    band_x0, band_x1 = 40, 1240
    centers: dict[tuple[int, int], float] = {}
    for li, (name, sub, col, items) in enumerate(layers):
        y = 140 + li * 160
        d.rounded_rectangle((band_x0, y, band_x1, y + 120), radius=14, fill="#121B18", outline=LINE, width=2)
        d.text((58, y + 16), name, font=font(18, True), fill=col)
        d.text((58, y + 46), sub, font=font(13), fill=SUB)
        for ci, it in enumerate(items):
            if it == "—":
                continue
            x = 200 + ci * 260
            box = (x, y + 36, x + 240, y + 106)
            outline = col if ci < 2 else LINE
            node(d, box, it, "", fill=PANEL, outline=outline, tcolor=TEXT, tsize=19)
            centers[(li, ci)] = (x + 120, y, y + 120)

    def cx(li, ci):
        return centers[(li, ci)][0]

    def up(li_from, ci_from, li_to, ci_to, dashed=False, color=GREEN):
        x0 = cx(li_from, ci_from)
        x1 = cx(li_to, ci_to)
        y0 = centers[(li_from, ci_from)][1]
        y1 = centers[(li_to, ci_to)][2]
        if abs(x0 - x1) < 1:
            pts = [(x0, y0), (x1, y1 + 2)]
        else:
            mid = (y0 + y1) / 2
            pts = [(x0, y0), (x0, mid), (x1, mid), (x1, y1 + 2)]
        arrow(d, pts, color, 2, 10, dashed)

    # 基础 → 声音
    up(4, 0, 3, 0, color=GREEN)
    up(4, 1, 3, 1, color=GREEN)
    # 声音 → 玩法
    up(3, 0, 2, 0, color=BLUE)
    up(3, 1, 2, 1, color=BLUE)
    # 玩法 → 叙事
    up(2, 0, 1, 0, dashed=True, color=YELLOW)
    up(2, 1, 1, 1, dashed=True, color=YELLOW)
    # 叙事 → 表现
    up(1, 0, 0, 0, dashed=True, color=PINK)
    up(1, 2, 0, 2, dashed=True, color=PINK)
    label(d, 200, 906, "所有跨层通知（听到声纹 / 机关开启 / 开始对唱 / 结算）只走 EventBus，不允许直接引用对方节点", SUB, 14)

    legend(d, 1290, 148, [
        ("line", GREEN, "直接依赖：向下调用接口"),
        ("dash", YELLOW, "事件广播：只发信号不看实现"),
    ], "连线含义")
    panel(d, (1280, 260, 1570, 620))
    label(d, 1300, 278, "并行开发边界", TEXT, 19, True)
    blocks = [
        ("S1 / S2 / S4 / S5", "可同时开工，互不引用场景"),
        ("S3 依赖 S4 的播放接口", "开工前先冻结 play_at() 签名"),
        ("S6 依赖 S4 + S5", "只认 SoundEvent 资源字段"),
        ("S7 只依赖 S3 的槽数据", "不碰输入，不吃 UI"),
        ("S8 / S9 只吃 EventBus", "可先做假数据联调"),
        ("S10 只读 GameState 标记", "不写玩法逻辑"),
    ]
    yy = 314
    for a, b in blocks:
        label(d, 1300, yy, a, GREEN, 14, True)
        wrap_text(d, (1300, yy + 20, 1552, yy + 40), b, font(13), SUB, 17)
        yy += 52
    panel(d, (1280, 650, 1570, 900))
    label(d, 1300, 668, "文件所有权（防冲突）", TEXT, 19, True)
    owns = [
        ("S1", "scripts/actors/player_*.gd"),
        ("S2", "scripts/audio/voice_emitter.gd"),
        ("S3", "scripts/items/megaphone.gd"),
        ("S4", "scripts/audio/sound_field.gd"),
        ("S5", "scripts/audio/sound_source.gd"),
        ("S6", "scripts/puzzle/*.gd + resources/puzzle/*"),
        ("S7", "scripts/narrative/duet_judge.gd"),
        ("S8", "scripts/ui/dialogue_*.gd + ui/dialogue.tscn"),
        ("S9", "scenes/ui/* + scripts/ui/menu_*.gd"),
        ("S10", "scripts/narrative/ending_*.gd"),
    ]
    yy = 704
    for a, b in owns:
        chip(d, 1300, yy - 3, a, GREEN, size=11, pad=5)
        label(d, 1345, yy, b, SUB, 12)
        yy += 20
    img.save(os.path.join(OUT, "03-系统依赖关系.png"))


# ---------------------------------------------------------------- 4. 音频架构
def img_audio_arch():
    img, d = canvas(1680, 1160, "Godot 4 音频总线与录音架构",
                    "玩家侧 3 条低通 bus 按距离切换音色；三条都汇入可录的 WorldMix；喇叭回放走 Voice，不进录音 —— 从根上杜绝自激")
    label(d, 70, 140, "世界声源（可录）", TEXT, 18, True)
    a = (70, 170, 380, 280)
    b = (70, 320, 380, 430)
    c = (70, 780, 380, 890)
    node(d, a, "主角鸣叫 / 啄击", "CHIRP · DRUM · CLICK\nWATER · METAL", outline=GREEN, tsize=21, ssize=14)
    node(d, b, "环境声源（不可拾取）", "虫鸣 · 溪流 · 鸟群\n部分随风向开关", outline=BLUE, tsize=20, ssize=14)
    node(d, c, "电喇叭播放器", "AudioStreamPlayer2D\nbus = Voice（不可录）", outline=YELLOW, tsize=21, ssize=14)

    # 世界声源汇流再扇出到三条分带
    d.line([(382, 225), (412, 225)], fill=LINE, width=3)
    d.line([(382, 375), (412, 375)], fill=LINE, width=3)
    d.line([(412, 225), (412, 375)], fill=LINE, width=3)
    label(d, 452, 492, "按听者距离切换 player.bus", SUB, 14)

    bands = [
        ("Near 0–30%", "无滤波 · 0 dB", 160, GREEN),
        ("Mid 30–70%", "低通 4 kHz · −6 dB", 280, BLUE),
        ("Far 70–100%", "低通 1.2 kHz · −14 dB", 400, GRAY),
    ]
    for name, sub, y, col in bands:
        box = (450, y, 680, y + 80)
        node(d, box, name, sub, outline=col, tcolor=col, tsize=18, ssize=13, radius=12)
        arrow(d, [(414, 297), (414, y + 40), (448, y + 40)], LINE, 2, 9)

    world = (760, 230, 1010, 410)
    node(d, world, "WorldMix（可录）", "AudioEffectRecord\n16bit / 44.1kHz\n单次上限 3.0s", fill="#1F2E29", outline=GREEN, tcolor=GREEN, tsize=22, ssize=15)
    arrow(d, [(682, 200), (720, 200), (720, 270), (758, 270)], LINE, 2, 9)
    arrow(d, [(682, 320), (758, 320)], LINE, 2, 9)
    arrow(d, [(682, 440), (720, 440), (720, 370), (758, 370)], LINE, 2, 9)

    master = (1330, 300, 1600, 430)
    node(d, master, "Master", "总线压缩 + 总音量", outline=TEXT, tsize=25)
    arrow(d, [(1012, 320), (1328, 350)], LINE, 2, 10)

    music = (1330, 110, 1600, 210)
    node(d, music, "Music 总线", "菜单 / 过场主题曲\n进入地图淡出至 0", outline=GRAY, tsize=20, ssize=13)
    arrow(d, [(1465, 212), (1465, 298)], LINE, 2, 9)

    # 录音链
    label(d, 762, 500, "录音链", TEXT, 18, True)
    wav = (760, 540, 1010, 650)
    slots = (1060, 540, 1310, 650)
    voice = (1060, 780, 1310, 890)
    node(d, wav, "录音缓冲 AudioStreamWAV", "时域采样 + 品质 Q\n+ 声纹标签", fill="#1B2530", outline=BLUE, tcolor=BLUE, tsize=18, ssize=13)
    node(d, slots, "录音槽 1–3", "声纹标签 · 品质 Q · 时长", fill="#1B2530", outline=BLUE, tcolor=BLUE, tsize=21, ssize=13)
    arrow(d, [(885, 412), (885, 538)], BLUE, 2, 10, True)
    label(d, 896, 452, "停止录音，取回缓冲", BLUE, 13)
    arrow(d, [(1012, 595), (1058, 595)], BLUE, 2, 10)
    arrow(d, [(1185, 652), (1185, 700), (1185, 778)], BLUE, 2, 10, True)
    label(d, 1196, 706, "载入槽", BLUE, 13)

    node(d, voice, "Voice 总线（不可录）", "喇叭回放专用\n+6 dB 扩音", fill="#2A241B", outline=YELLOW, tcolor=YELLOW, tsize=21, ssize=13)
    arrow(d, [(382, 835), (1058, 835)], YELLOW, 2, 10)
    arrow(d, [(1312, 835), (1490, 835), (1490, 432)], YELLOW, 2, 10)

    # 约束说明
    panel(d, (70, 950, 1610, 1130))
    label(d, 92, 966, "实现约束（每条都会影响玩法判定，不许改）", TEXT, 19, True)
    notes_l = [
        "① 为什么分带：Godot 4 的 AudioEffect 挂在 bus 上，无法按单个 player 做距离低通；三条预置 bus 近似距离音色，脚本只改 player.bus。",
        "② 录音品质：Q = clamp(1 − d / R, 0, 1)。Q < 0.5 标记为「噪杂」，可播放但不能过机关判定。",
        "③ 回放响度：dB = −18 + 18 × Q；喇叭扩音再 +6 dB，传播半径由 200 px 提升到 480 px。",
    ]
    notes_r = [
        "④ 自激防护：录音期间若 Voice 正在播放，直接丢弃本次录制并提示「噪声太大」。",
        "⑤ 无声地图：地图内 Music 为 0，只留环境声与声源；进出场景淡入淡出 0.6s。",
        "⑥ 空资源保护：音频留空时 player.stream == null 必须静默且不报错，判定用「是否可听」而非「是否加载」。",
    ]
    for i, t in enumerate(notes_l):
        wrap_text(d, (92, 998 + i * 42, 800, 1034 + i * 42), t, font(14), SUB, 19)
    for i, t in enumerate(notes_r):
        wrap_text(d, (830, 998 + i * 42, 1590, 1034 + i * 42), t, font(14), SUB, 19)
    img.save(os.path.join(OUT, "06-声音传播与录音架构.png"))


# ---------------------------------------------------------------- 5. 时值谱
def img_melody():
    img, d = canvas(1680, 790, "喜鹊之歌：11 音 / 每循环 16 拍（时值比 1 2 2 2 1 1 1 1 1 1 3）",
                    "判定只看起音间隔比例（IOI），不看音高；BPM 252（84×3）→ 每拍 0.238s，一轮 3.81s")
    durations = [1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 3]
    beat_w = 92.0
    x0, y0 = 100, 250
    bar_h = 150
    total_beats = sum(durations)
    for b in range(total_beats + 1):
        x = x0 + b * beat_w
        h = 40 if b % 4 == 0 else 20
        d.line([(x, y0 - 26), (x, y0 - 26 + h)], fill=LINE, width=2)
        if b % 4 == 0:
            label(d, x, y0 - 52, str(b), SUB, 14, anchor="ma")
    d.line([(x0, y0 - 26), (x0 + total_beats * beat_w, y0 - 26)], fill=LINE, width=2)

    colors = [GREEN, BLUE, YELLOW, PINK]
    beat = 0
    for i, dur in enumerate(durations):
        x = x0 + beat * beat_w
        w = dur * beat_w - 8
        c = colors[i % len(colors)]
        d.rounded_rectangle((x, y0, x + w, y0 + bar_h), radius=10, fill=PANEL2, outline=c, width=3)
        d.rounded_rectangle((x + 4, y0 + 4, x + w - 4, y0 + 16), radius=4, fill=c)
        center_text(d, (x, y0 + 24, x + w, y0 + 104), f"音{i + 1}", font(22, True), TEXT)
        label(d, x + 8, y0 + bar_h + 8, f"{dur} 拍", c, 15)
        label(d, x + 8, y0 + bar_h + 32, f"{dur * 0.238:.2f}s", SUB, 13)
        beat += dur
    label(d, x0, y0 + bar_h + 72, "时值序列 1 · 2 · 2 · 2 · 1 · 1 · 1 · 1 · 1 · 1 · 3 = 16 拍，共 11 个音", TEXT, 20, True)
    label(d, x0 + 900, y0 + bar_h + 72, "长音（音 11，3 拍）必须按住 J，松开即停", YELLOW, 17)

    panels = [
        (90, 530, 620, 750, "判定规则", [
            "· 只比较相邻起音的间隔比例，不看音高、不看音色",
            "· 单音容差 = 0.30 × 目标时值 + 0.06s",
            "· 正确率 ≥ 75%（向上取整）即通过该轮",
            "· 每轮喜鹊先唱 2 遍，玩家有 2 次回应机会",
            "· 总时长偏差 > 25% 视为抢拍/拖拍，整轮失败",
        ]),
        (660, 530, 1190, 750, "三轮对唱", [
            "第 1 轮：音 1–3（1·2·2）→ 需 3/3 正确",
            "第 2 轮：音 1–6 → 需 5/6 正确",
            "第 3 轮：完整 11 音 × 2 循环 → 需 9/11 正确",
            "三轮中通过 ≥ 2 轮 → 好结局",
            "任一轮两遍都未过 → 记为失败，不重试",
        ]),
        (1230, 530, 1610, 750, "玩家听到什么", [
            "· 轮唱时 HUD 出现 11 格节拍条",
            "· 节拍器辅助默认开启（设置可关）",
            "· 对唱期间环境声全关，只留歌声",
            "· 每次起音有花瓣状音波反馈",
        ]),
    ]
    for x0p, y0p, x1p, y1p, title, lines in panels:
        panel(d, (x0p, y0p, x1p, y1p))
        label(d, x0p + 22, y0p + 18, title, TEXT, 19, True)
        for i, ln in enumerate(lines):
            wrap_text(d, (x0p + 22, y0p + 54 + i * 36, x1p - 20, y0p + 86 + i * 36), ln, font(14), SUB, 19)
    img.save(os.path.join(OUT, "06-对唱时值谱.png"))


# ---------------------------------------------------------------- 6. HUD 线框
def img_hud():
    W, H = 1600, 900
    img, d = canvas(W, H, "地图 HUD 线框（1280×720 画面等比放大）",
                    "左下：电喇叭 3 槽；右下：操作提示；声波环是唯一的「声音可视化」")
    gx0, gy0, gx1, gy1 = 40, 130, 1240, 830
    d.rectangle((gx0, gy0, gx1, gy1), fill="#101A17", outline=LINE, width=3)
    # 场景元素简示
    d.rectangle((80, 170, 1200, 790), fill="#13201C", outline="#1C2B26", width=1)
    for (x, y) in [(180, 300), (240, 480), (420, 260), (980, 620), (1090, 330)]:
        d.ellipse((x - 38, y - 38, x + 38, y + 38), fill="#1B2A24", outline=LINE, width=2)
    d.polygon([(560, 700), (760, 700), (700, 760), (620, 760)], fill="#1A2836", outline=BLUE)
    # 主角
    px, py = 400, 520
    for r, alpha in [(120, "#24352E"), (210, "#1E2C27"), (300, "#19241F")]:
        d.ellipse((px - r, py - r, px + r, py + r), outline=r == 120 and GREEN or LINE, width=2)
    d.ellipse((px - 20, py - 20, px + 20, py + 20), fill=YELLOW, outline="#B08A2E")
    d.polygon([(px + 18, py - 6), (px + 34, py), (px + 18, py + 6)], fill=PINK)
    label(d, px - 26, py + 40, "主角", SUB, 14)
    label(d, px + 128, py - 116, "声波环 3 档\n（近/中/远 与音频分带同步）", GREEN, 13)

    # 左上：区域名
    panel(d, (64, 152, 420, 208), fill="#0C1613", outline=LINE)
    label(d, 84, 168, "Z5 声纹渡口   ·   第 5 区", TEXT, 20, True)

    # 右上：交互提示
    panel(d, (860, 152, 1216, 250), fill="#0C1613", outline=LINE)
    label(d, 880, 168, "可交互：空心木鼓", YELLOW, 18, True)
    label(d, 880, 200, "K 啄击    L 录音（品质 92%）", SUB, 16)
    label(d, 880, 224, "距声源 48px / 传播半径 320px", SUB, 14)

    # 左下：喇叭状态
    panel(d, (64, 620, 560, 806), fill="#0C1613", outline=YELLOW)
    label(d, 84, 636, "电喇叭（口衔中）", YELLOW, 20, True)
    slots = [("1", "木·DRUM", "88%", GREEN), ("2", "水·WATER", "74%", BLUE), ("3", "空", "—", GRAY)]
    for i, (k, name, q, c) in enumerate(slots):
        x = 84 + i * 155
        d.rounded_rectangle((x, 674, x + 140, 764), radius=10, fill=PANEL2, outline=c, width=2)
        d.text((x + 10, 682), k, font=font(18, True), fill=c)
        d.text((x + 34, 682), name, font=font(17, True), fill=TEXT)
        d.text((x + 10, 714), f"品质 {q}", font=font(15), fill=SUB)
        if q != "—":
            d.rectangle((x + 10, 740, x + 130, 750), outline=LINE)
            d.rectangle((x + 10, 740, x + 10 + 120 * int(q[:-1]) / 100, 750), fill=c)
    label(d, 84, 780, "J 扩音叫   L 录音   1/2/3 播放   K 放下", SUB, 15)

    # 右下：静默/隐蔽提示
    panel(d, (900, 690, 1216, 806), fill="#0C1613", outline=PINK)
    label(d, 920, 706, "铁喙正在听", PINK, 19, True)
    label(d, 920, 738, "距你 386px · 状态：搜索", SUB, 16)
    d.rectangle((920, 766, 1196, 776), fill=PANEL2, outline=LINE)
    d.rectangle((920, 766, 920 + 276 * 0.62, 776), fill=PINK)

    # 对话气泡
    panel(d, (300, 220, 760, 356), fill="#10201B", outline=GREEN, radius=18)
    d.polygon([(360, 356), (400, 356), (368, 396)], fill="#10201B", outline=GREEN)
    label(d, 322, 238, "喜鹊 · 铃", GREEN, 17, True)
    wrap_text(d, (322, 266, 738, 344), "「你也听见了吗？河水会把声音带走，但不会把它忘掉。」", font(18), TEXT)

    legend(d, 1300, 150, [
        ("box", "#0C1613", "HUD 面板（半透明 88%）"),
        ("line", GREEN, "声波 / 正向反馈"),
        ("line", PINK, "危险 / 情绪压力"),
        ("line", BLUE, "水与声音机关"),
        ("line", YELLOW, "电喇叭与关键道具"),
    ], "图例")
    label(d, 1300, 350, "HUD 常驻信息", TEXT, 19, True)
    for i, s in enumerate(["区域名 + 区号", "可交互对象与品质", "喇叭 3 槽（声纹/品质）", "乌鸦察觉条（仅 Z4）", "操作提示随状态切换"]):
        label(d, 1300, 384 + i * 30, "· " + s, SUB, 16)
    label(d, 1300, 556, "刻意不做的", TEXT, 19, True)
    for i, s in enumerate(["不做血条 / 精力条", "不做音符判定线（结局除外）", "不做小地图缩略图", "不做字幕滚动（只用气泡）"]):
        label(d, 1300, 590 + i * 30, "· " + s, SUB, 16)
    img.save(os.path.join(OUT, "07-HUD线框.png"))


# ---------------------------------------------------------------- 7. 界面流程
def img_screen_flow():
    img, d = canvas(1600, 800, "界面与场景流转",
                    "地图内无 BGM；主菜单与过场使用主题曲，淡入淡出 0.6s")
    main = (80, 150, 360, 270)
    settings = (80, 340, 360, 430)
    quit_box = (80, 490, 360, 600)
    cut1 = (450, 150, 730, 270)
    mapb = (820, 150, 1100, 270)
    pause = (820, 340, 1100, 460)
    end = (1190, 150, 1470, 270)

    node(d, main, "主菜单", "开始 / 设置 / 退出", outline=GREEN, tcolor=GREEN)
    node(d, settings, "设置", "音量 · 键位 · 画面", outline=GRAY)
    node(d, quit_box, "退出游戏", "确认弹窗", outline=GRAY)
    node(d, cut1, "过场 CUT_01", "喜鹊之歌 · 主题曲", outline=PINK, tcolor=PINK)
    node(d, mapb, "地图（6 房间）", "无声 · 只剩环境声", outline=BLUE, tcolor=BLUE)
    node(d, pause, "暂停菜单", "继续 / 设置 / 主菜单", outline=GRAY)
    node(d, end, "结局 CUT_04A/B", "好结局 / 坏结局", outline=PINK, tcolor=PINK)

    arrow(d, [(362, 210), (448, 210)], GREEN)
    label(d, 366, 178, "开始游戏", SUB, 14)
    arrow(d, [(732, 210), (818, 210)], GREEN)
    label(d, 734, 178, "淡出 0.6s", SUB, 14)
    arrow(d, [(1102, 210), (1188, 210)], PINK)
    label(d, 1104, 178, "对唱结束", SUB, 14)

    arrow(d, [(220, 272), (220, 338)], GRAY)
    label(d, 232, 292, "设置", SUB, 14)
    arrow(d, [(300, 338), (300, 272)], GRAY, dash=True)
    label(d, 310, 292, "Esc 返回", SUB, 14)
    arrow(d, [(220, 432), (220, 488)], GRAY)
    label(d, 232, 448, "退出游戏", SUB, 14)

    arrow(d, [(900, 272), (900, 338)], GRAY)
    label(d, 860, 296, "Esc", SUB, 14)
    arrow(d, [(980, 338), (980, 272)], GRAY, dash=True)
    label(d, 992, 296, "继续", SUB, 14)
    arrow(d, [(818, 385), (362, 385)], GRAY)
    label(d, 560, 392, "设置（暂停时同样可达）", SUB, 14)

    arrow(d, [(1030, 462), (1030, 508)], GRAY, dash=True)
    chip(d, 930, 516, "← 回到主菜单", GRAY)
    arrow(d, [(1330, 272), (1330, 298)], PINK, dash=True)
    chip(d, 1240, 306, "← 回到主菜单", GRAY)

    panel(d, (420, 570, 1240, 720))
    label(d, 442, 588, "音频状态机（与界面同源，由 AudioDirector 统一驱动）", TEXT, 19, True)
    rows = [
        ("主菜单 / 设置 / 过场", "Music bus 播放主题曲，World 静音", GREEN),
        ("地图", "Music 关闭，World 由距离衰减驱动", BLUE),
        ("暂停", "Music 暂停，World 音量 ×0.25", GRAY),
        ("结局", "Music 切结局曲，World 保留环境声", PINK),
    ]
    for k, (a, b, c) in enumerate(rows):
        chip(d, 442, 620 + k * 23, a, c, size=12, pad=6)
        label(d, 700, 622 + k * 23, b, SUB, 13)
    img.save(os.path.join(OUT, "07-界面流程图.png"))


# ---------------------------------------------------------------- 8. 占位美术
def img_placeholder_art():
    img, d = canvas(1600, 940, "占位美术规范（色板 + 形状 + 尺寸）",
                    "所有资源可被同名 PNG 直接替换；尺寸与色值即验收标准，agent 不得自创颜色")
    # 色板
    label(d, 50, 130, "色板", TEXT, 20, True)
    palette = [("深林底", "#0E1412", BG), ("面板", "#16211E", PANEL), ("分割线", "#2E423B", LINE),
               ("主角黄", "#F2C14E", YELLOW), ("喜鹊粉", "#E58A9C", PINK), ("水与声", "#6FA8DC", BLUE),
               ("机关绿", "#6FD3A8", GREEN), ("木材", "#A9835B", BROWN), ("鸦羽", "#4A5A66", "#4A5A66")]
    for i, (name, hexs, c) in enumerate(palette):
        x = 50 + (i % 3) * 190
        y = 164 + (i // 3) * 96
        d.rounded_rectangle((x, y, x + 74, y + 62), radius=8, fill=c, outline=LINE, width=2)
        label(d, x + 84, y + 8, name, TEXT, 16, True)
        label(d, x + 84, y + 32, hexs, SUB, 14)

    # 物件表
    items = [
        ("主角·山雀", 32, YELLOW, "circle", "圆身 + 粉色三角喙\n左翅向下（受伤）"),
        ("喜鹊·铃", 44, PINK, "circle", "深色圆身 + 白胸\n长尾三条线"),
        ("乌鸦·哨兵", 36, "#4A5A66", "circle", "圆身 + 灰喙"),
        ("乌鸦·铁喙", 60, "#4A5A66", "circle", "大圆 + 红眼点"),
        ("空心木鼓", 64, BROWN, "rect", "方 + 中心圆孔"),
        ("回声花", 48, GREEN, "flower", "五瓣圆 + 中心点"),
        ("水洼 / 河", 320, BLUE, "rect", "矩形 + 波浪线"),
        ("废铁皮", 48, "#B0BEC5", "poly", "梯形 + 高光"),
        ("电喇叭", 40, "#F2C14E", "poly", "喇叭口 + 手柄"),
        ("藤蔓门", 96, "#3E5B47", "rect", "竖条 ×3"),
        ("渡口石", 80, "#7E8C93", "rect", "方块 + 三道刻痕"),
        ("苔藓灯", 32, "#9FD3A8", "dot", "小圆 + 外发光"),
    ]
    label(d, 660, 130, "实体占位清单", TEXT, 20, True)
    for i, (name, size, color, shape, desc) in enumerate(items):
        col = i % 3
        row = i // 3
        x = 660 + col * 305
        y = 168 + row * 190
        d.rounded_rectangle((x, y, x + 285, y + 168), radius=12, fill=PANEL, outline=LINE, width=2)
        cx, cy = x + 62, y + 84
        s = min(size, 56)
        if shape == "circle":
            d.ellipse((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), fill=color, outline=BG, width=2)
        elif shape == "rect":
            d.rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), fill=color, outline=BG, width=2)
        elif shape == "poly":
            d.polygon([(cx - s / 2, cy - s / 3), (cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2), (cx - s / 2, cy + s / 3)],
                      fill=color, outline=BG)
        elif shape == "flower":
            for k in range(5):
                a = -math.pi / 2 + k * 2 * math.pi / 5
                fx, fy = cx + 14 * math.cos(a), cy + 14 * math.sin(a)
                d.ellipse((fx - 9, fy - 9, fx + 9, fy + 9), fill=color, outline=BG)
            d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=YELLOW)
        else:
            d.ellipse((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), fill=color, outline=BG, width=2)
        label(d, x + 112, y + 20, name, TEXT, 17, True)
        label(d, x + 112, y + 48, f"PNG {size}×{size}", SUB, 14)
        wrap_text(d, (x + 112, y + 70, x + 275, y + 160), desc, font(14), SUB, 20)

    panel(d, (50, 470, 610, 900))
    label(d, 72, 490, "替换规则", TEXT, 20, True)
    rules = [
        "① 路径固定：res://resources/art/<场景>/<实体>.png",
        "② 尺寸必须等于表中标称尺寸，超出按 2× 缩放居中裁切",
        "③ 主角与 NPC 锚点 = 脚底中心（offset 0, -h/2）",
        "④ 机关类必须另给 2 帧：待机 / 激活",
        "⑤ 所有占位图四周留 4px 透明边，避免描边被裁",
        "⑥ 音效与音乐一律留空：AudioStream 引用为空时",
        "   播放器静默，不报错（AudioDirector 负责空值保护）",
        "⑦ 发光/声波统一用代码画圆环，不要画进贴图",
    ]
    for i, s in enumerate(rules):
        wrap_text(d, (72, 528 + i * 44, 590, 570 + i * 44), s, font(15), SUB, 20)
    img.save(os.path.join(OUT, "07-占位美术规范.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    img_world_map()
    img_core_loop()
    img_system_deps()
    img_audio_arch()
    img_melody()
    img_hud()
    img_screen_flow()
    img_placeholder_art()
    for name in sorted(os.listdir(OUT)):
        print(name, os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")
