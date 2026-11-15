#!/usr/bin/env python3
"""生成封面构图与安全区示意（真实 PNG，禁止 ASCII 图）。
输出: docs/pugc-preproduction/xinsheng/images/14-封面构图.png
"""
from __future__ import annotations

import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "pugc-preproduction", "xinsheng", "images", "14-封面构图.png")
FR = "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
FB = "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc"

BG = "#0E1412"
PANEL = "#16211E"
LINE = "#2E423B"
TEXT = "#E8F1EC"
SUB = "#9FB3AC"
YELLOW = "#F2C14E"
PINK = "#E58A9C"
BLUE = "#6FA8DC"
GREEN = "#6FD3A8"

_fc: dict = {}


def font(size: int, bold: bool = False):
    k = (size, bold)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FB if bold else FR, size)
    return _fc[k]


def tw(d, s, f):
    return d.textlength(s, font=f)


def panel(d, box, title, sub, color):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=10, fill=PANEL, outline=LINE, width=2)
    d.text((x0, y0 - 46), title, font=font(20, True), fill=color)
    d.text((x0, y0 - 24), sub, font=font(13), fill=SUB)


def safe(d, box, color=GREEN, dash=8, gap=6):
    x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), dash + gap):
        d.line([(x, y0), (min(x + dash, x1), y0)], fill=color, width=2)
        d.line([(x, y1), (min(x + dash, x1), y1)], fill=color, width=2)
    for y in range(int(y0), int(y1), dash + gap):
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=color, width=2)
        d.line([(x1, y), (x1, min(y + dash, y1))], fill=color, width=2)


def bird(d, cx, cy, r, color, tail=False):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color, outline=BG, width=2)
    d.polygon([(cx + r * 0.7, cy - r * 0.2), (cx + r * 1.35, cy), (cx + r * 0.7, cy + r * 0.2)], fill=color)
    if tail:
        for i in (-1, 0, 1):
            d.line([(cx - r * 0.6, cy + r * 0.5), (cx - r * 0.6 + i * 5, cy + r * 1.9)], fill=color, width=3)


def waves(d, cx, cy, color):
    for i in range(3):
        rr = 26 + i * 22
        d.arc((cx - rr, cy - rr * 0.6, cx + rr, cy + rr * 0.6), 200, 340, fill=color, width=3)


def main():
    W, H = 1720, 1180
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        for y in range(0, H, 40):
            d.point((x, y), fill=PANEL)

    d.text((36, 30), "《心声都已变历史》封面构图与安全区", font=font(32, True), fill=TEXT)
    d.text((36, 74), "三种尺寸的核心构图一致：左岸啾 + 电喇叭 → 中间声波跨河 → 右岸铃；标题只压在下三分之一",
           font=font(16), fill=SUB)

    # ---------- A: 16:9 ----------
    ax, ay, aw = 36, 150, 900
    ah = int(aw * 9 / 16)
    panel(d, (ax, ay, ax + aw, ay + ah), "A · 横版主视觉 1920×1080（16:9）", "itch.io / 视频封面 / 商店页头图", GREEN)
    # 三分线
    for i in (1, 2):
        d.line([(ax + aw * i / 3, ay), (ax + aw * i / 3, ay + ah)], fill="#243530", width=1)
        d.line([(ax, ay + ah * i / 3), (ax + aw, ay + ah * i / 3)], fill="#243530", width=1)
    # 河
    d.rectangle((ax, ay + ah * 0.62, ax + aw, ay + ah * 0.82), fill="#16283A")
    for i in range(8):
        d.arc((ax + i * 120, ay + ah * 0.66, ax + i * 120 + 90, ay + ah * 0.74), 200, 340, fill=BLUE, width=2)
    # 啾 + 喇叭（左下三分点附近）
    bird(d, ax + aw * 0.17, ay + ah * 0.55, 26, YELLOW)
    d.rectangle((ax + aw * 0.17 + 30, ay + ah * 0.55 - 8, ax + aw * 0.17 + 58, ay + ah * 0.55 + 8), fill="#D2453F")
    waves(d, ax + aw * 0.30, ay + ah * 0.52, GREEN)
    # 铃 + 幼鸟（右上三分点）
    bird(d, ax + aw * 0.82, ay + ah * 0.30, 24, PINK, tail=True)
    for i in range(3):
        d.ellipse((ax + aw * 0.74 + i * 16, ay + ah * 0.36, ax + aw * 0.74 + i * 16 + 12, ay + ah * 0.36 + 12), fill=PINK)
    # 标题安全区
    tbox = (ax + aw * 0.06, ay + ah * 0.80, ax + aw * 0.94, ay + ah * 0.95)
    d.rectangle(tbox, outline=YELLOW, width=2)
    d.text((tbox[0] + 12, tbox[1] + 10), "标题安全区（下 15%）", font=font(14, True), fill=YELLOW)
    safe(d, (ax + 24, ay + 24, ax + aw - 24, ay + ah - 24), GREEN)
    d.text((ax + aw - 250, ay + 30), "外框 = 安全边距 24px", font=font(12), fill=GREEN)

    # ---------- B: 3:4 竖版 ----------
    bx, by, bw = 980, 150, 340
    bh = int(bw * 4 / 3)
    panel(d, (bx, by, bx + bw, by + bh), "B · 竖版海报 1200×1600（3:4）", "社媒 / 手机 / 竖排宣传图", BLUE)
    d.rectangle((bx, by + bh * 0.58, bx + bw, by + bh * 0.72), fill="#16283A")
    bird(d, bx + bw * 0.5, by + bh * 0.78, 22, YELLOW)
    d.rectangle((bx + bw * 0.5 + 24, by + bh * 0.78 - 7, bx + bw * 0.5 + 46, by + bh * 0.78 + 7), fill="#D2453F")
    d.line([(bx + bw * 0.5 - 4, by + bh * 0.83), (bx + bw * 0.5 + 2, by + bh * 0.90)], fill=YELLOW, width=2)
    bird(d, bx + bw * 0.52, by + bh * 0.26, 20, PINK, tail=True)
    for i in range(3):
        d.arc((bx + bw * 0.5 - 60 - i * 22, by + bh * 0.36, bx + bw * 0.5 + 60 + i * 22, by + bh * 0.30 + 40 + i * 26),
              200, 340, fill=GREEN, width=2)
    tbox = (bx + bw * 0.08, by + bh * 0.86, bx + bw * 0.92, by + bh * 0.96)
    d.rectangle(tbox, outline=YELLOW, width=2)
    d.text((tbox[0] + 8, tbox[1] + 4), "标题（竖排可两行）", font=font(12, True), fill=YELLOW)
    safe(d, (bx + 20, by + 20, bx + bw - 20, by + bh - 20), GREEN)

    # ---------- C: 1:1 ----------
    cx_, cy_, cs = 1370, 150, 300
    panel(d, (cx_, cy_, cx_ + cs, cy_ + cs), "C · 方形图标 1024×1024", "商店图标 / 社交头像", PINK)
    d.ellipse((cx_ + cs * 0.5 - 88, cy_ + cs * 0.5 - 88, cx_ + cs * 0.5 + 88, cy_ + cs * 0.5 + 88), fill=YELLOW, outline=BG, width=3)
    d.polygon([(cx_ + cs * 0.5 + 70, cy_ + cs * 0.5 - 16), (cx_ + cs * 0.5 + 128, cy_ + cs * 0.5),
               (cx_ + cs * 0.5 + 70, cy_ + cs * 0.5 + 16)], fill=PINK)
    d.ellipse((cx_ + cs * 0.5 + 26, cy_ + cs * 0.5 - 34, cx_ + cs * 0.5 + 42, cy_ + cs * 0.5 - 18), fill=BG)
    for i in range(3):
        rr = 96 + i * 26
        d.arc((cx_ + cs * 0.5 - rr, cy_ + cs * 0.5 - rr * 0.7, cx_ + cs * 0.5 + rr, cy_ + cs * 0.5 + rr * 0.7),
              200, 340, fill=GREEN, width=3)
    safe(d, (cx_ + 40, cy_ + 40, cx_ + cs - 40, cy_ + cs - 40), GREEN)
    d.text((cx_ + 50, cy_ + cs - 70), "安全边距 40px", font=font(12), fill=GREEN)

    # ---------- 说明 ----------
    iy = ay + ah + 26
    d.text((36, iy), "构图要点", font=font(20, True), fill=TEXT)
    tips = [
        "① 左岸啾（黄油黄）+ 脚边红色电喇叭 = 主角与关键道具，必须一眼可辨",
        "② 中间 3 圈薄荷绿声波跨过深蓝河面 = 玩法与主题（声音是桥）",
        "③ 右岸铃（深蓝黑 + 白胸 + 3 根粉尾）+ 3 只幼鸟 = 目标与结局暗示",
        "④ 标题只压在下 15%：横版居中一行，竖版可两行；不要盖住鸟与声波",
        "⑤ 全图只出现 2 只成鸟 + 3 只幼鸟；不要多余肢体、不要人物、不要 UI",
    ]
    for i, t in enumerate(tips):
        d.text((36, iy + 34 + i * 30), t, font=font(15), fill=SUB)

    d.text((36, H - 52), "生成时不要带文字：AI 写中文几乎必错。先出图，再用 UITheme 字体在编辑器里叠标题。",
           font=font(15, True), fill=YELLOW)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT)
    print("saved", OUT, img.size, os.path.getsize(OUT) // 1024, "KB")


if __name__ == "__main__":
    main()
