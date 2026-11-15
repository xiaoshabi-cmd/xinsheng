#!/usr/bin/env python3
"""生成全部美术占位图（56 张，尺寸严格按需求清单）。
用法: python3 tools/gen_art_placeholders.py
输出: resources/art/<分类>/<id>.png
替换：直接覆盖同名文件即可，代码无需改动。
"""
from __future__ import annotations

import importlib.util
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "resources", "art")
FONT_B = "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc"

spec = importlib.util.spec_from_file_location("gas", os.path.join(ROOT, "tools", "gen_art_sheet.py"))
_gas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_gas)
ASSETS = _gas.ASSETS

CATEGORY = {"actor": "characters", "prop": "props", "env": "env", "fx": "fx", "ui": "ui", "icon": "icons"}

# ---- 色板 ----
DARK = "#0E1412"
FLOOR = "#16211E"
LINE = "#2E423B"
TEXT = "#E8F1EC"
YELLOW = "#F2C14E"
PINK = "#E58A9C"
BLUE = "#6FA8DC"
GREEN = "#6FD3A8"
WOOD = "#A9835B"
CROW = "#4A5A66"
METAL = "#B0BEC5"
GRAY = "#8A9A94"
LEAF = "#8A6B4F"


def hexc(h: str, a: int = 255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def col(v):
    return v if isinstance(v, tuple) else hexc(v)


def col_a(v, a: int = 255):
    r, g, b, _ = col(v)
    return (r, g, b, a)


def shade(h: str, k: float, a: int = 255):
    r, g, b, _ = hexc(h)
    return (max(0, min(255, int(r * k))), max(0, min(255, int(g * k))), max(0, min(255, int(b * k))), a)


class C:
    """在设计尺寸坐标系里画，内部 4x 超采样。"""

    def __init__(self, w, h, S=4):
        self.w, self.h, self.S = w, h, S
        self.img = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def _s(self, v):
        return int(round(v * self.S))

    def ell(self, cx, cy, rx, ry=None, fill=None, outline=None, width=1, alpha=255):
        ry = rx if ry is None else ry
        f = hexc(fill, alpha) if isinstance(fill, str) else fill
        o = hexc(outline) if isinstance(outline, str) else outline
        self.d.ellipse((self._s(cx - rx), self._s(cy - ry), self._s(cx + rx), self._s(cy + ry)),
                       fill=f, outline=o, width=max(1, self._s(width)))

    def rrect(self, x, y, w, h, r, fill=None, outline=None, width=1):
        f = hexc(fill) if isinstance(fill, str) else fill
        o = hexc(outline) if isinstance(outline, str) else outline
        self.d.rounded_rectangle((self._s(x), self._s(y), self._s(x + w), self._s(y + h)),
                                 radius=self._s(r), fill=f, outline=o, width=max(1, self._s(width)))

    def rect(self, x, y, w, h, fill=None, outline=None, width=1):
        f = hexc(fill) if isinstance(fill, str) else fill
        o = hexc(outline) if isinstance(outline, str) else outline
        self.d.rectangle((self._s(x), self._s(y), self._s(x + w), self._s(y + h)),
                         fill=f, outline=o, width=max(1, self._s(width)))

    def poly(self, pts, fill=None, outline=None, width=1):
        f = hexc(fill) if isinstance(fill, str) else fill
        o = hexc(outline) if isinstance(outline, str) else outline
        self.d.polygon([(self._s(x), self._s(y)) for x, y in pts], fill=f, outline=o, width=max(1, self._s(width)))

    def line(self, pts, fill, width=1):
        self.d.line([(self._s(x), self._s(y)) for x, y in pts], fill=col(fill),
                    width=max(1, self._s(width)), joint="curve")

    def arc(self, cx, cy, rx, ry, a0, a1, fill, width=1):
        self.d.arc((self._s(cx - rx), self._s(cy - ry), self._s(cx + rx), self._s(cy + ry)),
                   a0, a1, fill=col(fill), width=max(1, self._s(width)))

    def text(self, xy, s, size, fill, anchor="mm"):
        f = ImageFont.truetype(FONT_B, self._s(size))
        self.d.text((self._s(xy[0]), self._s(xy[1])), s, font=f, fill=col(fill), anchor=anchor)

    def dashes_rect(self, x, y, w, h, fill, dash=4, gap=3):
        # 9-patch 边距示意
        for xx in range(int(x), int(x + w), dash + gap):
            self.line([(xx, y), (min(xx + dash, x + w), y)], fill)
            self.line([(xx, y + h), (min(xx + dash, x + w), y + h)], fill)
        for yy in range(int(y), int(y + h), dash + gap):
            self.line([(x, yy), (x, min(yy + dash, y + h))], fill)
            self.line([(x + w, yy), (x + w, min(yy + dash, y + h))], fill)

    def save(self, path):
        self.img.resize((self.w, self.h), Image.LANCZOS).save(path)


# ---------------------------------------------------------------- 角色
def actor_jiu(c):
    c.ell(15, 16, 13, 13, YELLOW, shade(YELLOW, .6), 1.2)
    c.poly([(25, 13), (31, 16), (25, 19)], shade(PINK, 1.0), shade(PINK, .6), 0.8)
    # 受伤的左翅（下垂）
    c.ell(6, 21, 4, 7, GRAY, shade(GRAY, .6), 0.8)
    # 眼睛
    c.ell(19, 11, 1.6, 1.6, DARK)
    # 头顶呆毛
    c.line([(14, 3), (13, -1)], shade(YELLOW, .7), 1.4)


def actor_jiu_beak(c):
    c.poly([(0, 2), (14, 5), (0, 8)], PINK, shade(PINK, .6), 0.8)


def actor_ling(c):
    # 尾羽（三条，向下）
    for i, dx in enumerate((-7, 0, 7)):
        c.rrect(20 + dx - 1.5, 34, 3, 34, 1.5, shade(PINK, .85 - i * .08))
    c.ell(24, 22, 16, 17, "#1D2B27", shade("#1D2B27", 1.8), 1)
    c.ell(26, 26, 7, 10, TEXT, shade(TEXT, .75), 0.8)     # 白胸
    c.poly([(39, 18), (47, 23), (39, 26)], GRAY, shade(GRAY, .6), 0.8)
    c.ell(31, 15, 2, 2, TEXT)                              # 眼白
    c.ell(31, 15, 1, 1, DARK)


def actor_hatchling(c):
    c.ell(11, 14, 8, 8, PINK, shade(PINK, .65), 1)
    c.poly([(18, 12), (23, 14), (18, 16)], shade(PINK, 1.1), shade(PINK, .7), 0.7)
    c.ell(14, 11, 1.3, 1.3, DARK)


def actor_crow_sentry(c):
    c.ell(17, 19, 14, 14, CROW, shade(CROW, .65), 1.2)
    c.poly([(30, 16), (36, 19), (30, 22)], shade(CROW, 1.4), shade(CROW, .6), 0.8)
    c.ell(23, 14, 1.8, 1.8, PINK)


def actor_ironbeak(c):
    c.ell(30, 34, 27, 28, CROW, shade(CROW, .6), 1.6)
    c.poly([(55, 29), (63, 34), (55, 39)], shade(CROW, 1.5), shade(CROW, .5), 1)
    c.ell(41, 25, 3.2, 3.2, "#D2453F")
    c.ell(41, 25, 1.2, 1.2, "#3A0A08")
    # 颈部羽毛
    c.line([(18, 56), (30, 60), (42, 56)], shade(CROW, .5), 1.4)


# ---------------------------------------------------------------- 道具 / 机关
def prop_stump_solid(c):
    c.rrect(2, 6, 44, 38, 6, WOOD, shade(WOOD, .55), 1.2)
    for k in (0.55, 0.75, 0.9):
        c.ell(24, 14, 13 * k, 5 * k, None, shade(WOOD, .5), 0.8)


def prop_stump_hollow(c):
    c.rrect(2, 6, 44, 38, 6, WOOD, shade(WOOD, .55), 1.2)
    c.ell(24, 14, 13, 5, shade(WOOD, .5), shade(WOOD, .4), 0.8)
    c.ell(24, 14, 6, 3, DARK)                       # 中心圆孔


def prop_hollow_wood(c):
    c.rrect(4, 2, 36, 40, 5, WOOD, shade(WOOD, .55), 1.2)
    c.ell(22, 12, 7, 4, DARK)
    for y in (24, 30, 36):
        c.line([(8, y), (36, y)], shade(WOOD, .7), 0.8)


def prop_water_puddle(c):
    c.ell(40, 25, 38, 20, BLUE, shade(BLUE, .6), 1.2)
    c.arc(40, 22, 22, 8, 200, 340, shade(BLUE, 1.35), 1.2)
    c.arc(40, 30, 16, 6, 20, 160, shade(BLUE, 1.35), 1.2)


def prop_echo_flower(c):
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        c.ell(24 + 11 * math.cos(a), 24 + 11 * math.sin(a), 9, 9, GREEN, shade(GREEN, .6), 1)
    c.ell(24, 24, 5, 5, YELLOW, shade(YELLOW, .6), 0.8)


def prop_vine_gate(c):
    c.rect(0, 0, 60, 640, hexc("#3E5B47", 235))
    rnd = random.Random(7)
    for x in (10, 30, 50):
        pts = [(x + rnd.uniform(-4, 4), y) for y in range(0, 641, 32)]
        c.line(pts, shade("#3E5B47", .7), 1.4)
        for y in range(30, 640, 64):
            c.ell(x + rnd.uniform(-8, 8), y, 5, 3, shade(GREEN, .8))
    c.dashes_rect(2, 2, 56, 636, shade(GREEN, .9), dash=10, gap=8)


def prop_root_gate(c):
    c.rect(0, 0, 60, 640, hexc("#3E5B47", 235))
    rnd = random.Random(11)
    for x in (8, 24, 40, 56):
        pts = [(x, y + rnd.uniform(-6, 6)) for y in range(0, 641, 40)]
        c.line(pts, shade(WOOD, .9), 2.2)
    for y in range(40, 620, 90):
        c.line([(4, y), (56, y + rnd.uniform(-18, 18))], shade(WOOD, .7), 1.2)


def prop_wood_gate(c):
    c.rect(0, 0, 1200, 60, hexc(WOOD, 245))
    for x in range(0, 1200, 80):
        c.line([(x, 0), (x, 60)], shade(WOOD, .6), 1.2)
    for y in (6, 30, 54):
        c.line([(0, y), (1200, y)], shade(WOOD, .75), 1.0)
    c.rect(0, 0, 1200, 60, None, shade(WOOD, .45), 1.5)


def prop_stone_door(c):
    c.rect(0, 0, 1200, 80, hexc("#7E8C93", 245))
    for x in range(0, 1200, 100):
        c.line([(x, 0), (x, 80)], shade("#7E8C93", .65), 1.2)
    for y in (0, 40, 80):
        c.line([(0, y), (1200, y)], shade("#7E8C93", .6), 1.2)
    c.rect(0, 0, 1200, 80, None, shade("#7E8C93", .45), 1.5)


def prop_ferry_stone(c):
    c.rrect(4, 4, 72, 72, 8, "#7E8C93", shade("#7E8C93", .5), 1.4)
    for i, y in enumerate((24, 40, 56)):
        col = GREEN if i == 0 else shade("#7E8C93", .45)
        c.line([(14, y), (66, y)], col, 2.0)


def prop_bridge(c):
    c.rect(0, 14, 700, 20, hexc(WOOD, 245))
    for x in range(0, 700, 24):
        c.line([(x, 10), (x, 38)], shade(WOOD, .6), 1.0)
    c.line([(0, 12), (700, 12)], shade(WOOD, 1.25), 1.4)
    c.line([(0, 36), (700, 36)], shade(WOOD, .55), 1.4)


def prop_megaphone(c):
    c.poly([(4, 12), (26, 4), (26, 30), (4, 22)], YELLOW, shade(YELLOW, .55), 1.2)
    c.rrect(25, 14, 12, 7, 2, METAL, shade(METAL, .55), 1.0)
    c.rrect(9, 26, 6, 12, 2, shade(YELLOW, .8), shade(YELLOW, .5), 1.0)
    c.line([(6, 17), (24, 17)], shade(YELLOW, .6), 1.0)


def prop_stream(c):
    c.rect(0, 8, 320, 48, hexc(BLUE, 210))
    for y in (18, 30, 42):
        c.line([(0, y), (320, y)], shade(BLUE, 1.35, 160), 1.4)


def prop_bush(c):
    rnd = random.Random(3)
    for i in range(7):
        c.ell(14 + i * 9, 30 + rnd.uniform(-6, 6), 13, 11, GREEN, shade(GREEN, .62), 1.0)
    for i in range(5):
        c.ell(20 + i * 11, 18 + rnd.uniform(-3, 3), 6, 5, shade(GREEN, 1.1))


def prop_moss_lamp(c):
    c.ell(16, 16, 9, 9, GREEN, shade(GREEN, .6), 1.0)
    c.ell(16, 16, 14, 14, hexc(GREEN, 60))


# ---------------------------------------------------------------- 场景
def env_floor(c):
    c.rect(0, 0, 1200, 640, FLOOR)
    rnd = random.Random(5)
    for _ in range(420):
        x, y = rnd.uniform(0, 1200), rnd.uniform(0, 640)
        c.ell(x, y, rnd.uniform(1, 2.4), rnd.uniform(1, 2.2), shade(LEAF, 1.0, 26))


def env_wall(c):
    c.rect(0, 0, 8, 8, LINE)


def env_river(c):
    c.rect(0, 0, 200, 800, "#16283A")
    for y in range(10, 800, 28):
        c.arc(100, y, 70, 9, 200, 340, hexc(BLUE, 110), 1.2)


def make_bg(accent):
    def _f(c):
        c.rect(0, 0, 1280, 720, DARK)
        c.ell(640, 300, 560, 300, hexc(accent, 26))
        c.ell(300, 560, 320, 200, hexc(accent, 18))
        c.ell(980, 520, 260, 170, hexc(accent, 16))
    return _f


# ---------------------------------------------------------------- 特效
def fx_flower_bloom(c):
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        c.ell(32 + 17 * math.cos(a), 32 + 17 * math.sin(a), 12, 12, hexc(GREEN, 200))
    c.ell(32, 32, 8, 8, hexc(YELLOW, 230))


def fx_dust(c):
    c.ell(8, 8, 6.5, 6.5, hexc(LEAF, 150))


def fx_duet_note(c):
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        c.ell(24 + 13 * math.cos(a), 24 + 13 * math.sin(a), 10, 10, hexc(PINK, 230))


# ---------------------------------------------------------------- UI
def ui_panel(c):
    c.rrect(0, 0, 48, 48, 8, hexc(FLOOR, 225), hexc(LINE, 255), 1.5)
    c.dashes_rect(6, 6, 36, 36, hexc(GRAY, 90), dash=4, gap=4)


def _btn(fill, outline):
    def _f(c):
        c.rrect(1, 1, 198, 54, 8, col_a(fill, 235), col_a(outline, 255), 1.5)
    return _f


def ui_slot_frame(c):
    c.rrect(1, 1, 138, 88, 8, hexc(DARK, 200), hexc(LINE, 255), 1.5)
    c.dashes_rect(8, 8, 124, 74, hexc(GRAY, 80), dash=5, gap=5)


def ui_quality_bar_bg(c):
    c.rrect(0, 0, 120, 10, 4, hexc(LINE, 255))


def ui_quality_fill(c):
    c.rrect(0, 0, 120, 10, 4, hexc(GREEN, 255))


def ui_slider_track(c):
    c.rrect(0, 3, 200, 6, 3, hexc(LINE, 255))


def ui_slider_grab(c):
    c.ell(12, 12, 10, 10, YELLOW, shade(YELLOW, .6), 1.2)


def ui_bubble_tail(c):
    c.poly([(0, 0), (16, 0), (8, 16)], hexc(FLOOR, 225))


def ui_dialog_panel(c):
    c.rrect(0, 0, 840, 150, 14, hexc(FLOOR, 225), hexc(LINE, 255), 2)
    c.dashes_rect(16, 16, 808, 118, hexc(GRAY, 70), dash=6, gap=6)


def ui_title_logo(c):
    c.text((260, 60), "心声都已变历史", 64, YELLOW, "mm")
    c.text((260, 104), "——  主 题 「 声 」  ——", 18, hexc(PINK, 200), "mm")


def ui_menu_bg(c):
    c.rect(0, 0, 1280, 720, DARK)
    for y in range(120, 720, 46):
        c.arc(640, y, 620, 26, 200, 340, hexc(BLUE, 22), 1.4)


# ---------------------------------------------------------------- 声纹图标
def _icon(c, base, glyph):
    c.ell(12, 12, 10.5, 10.5, hexc(base, 40), hexc(base, 200), 1.2)
    glyph(c, base)


def icon_chirp(c):
    _icon(c, YELLOW, lambda c, b: [c.arc(9, 12, 3 + i * 3, 3 + i * 3, -55, 55, shade(b, .8), 1.4) for i in range(3)])


def icon_drum(c):
    _icon(c, WOOD, lambda c, b: (c.ell(12, 12, 7, 7, b, shade(b, .6), 1.0), c.ell(12, 12, 2.6, 2.6, DARK)))


def icon_click(c):
    _icon(c, GRAY, lambda c, b: c.poly([(12, 4), (18, 12), (12, 20), (6, 12)], b, shade(b, .6), 0.9))


def icon_water(c):
    _icon(c, BLUE, lambda c, b: [c.arc(12, 8 + i * 4, 6, 2.4, 200, 340, b, 1.4) for i in range(3)])


def icon_metal(c):
    _icon(c, METAL, lambda c, b: (c.line([(5, 15), (9, 8), (13, 16), (17, 8), (19, 15)], b, 1.6)))


def icon_magpie(c):
    _icon(c, PINK, lambda c, b: (c.ell(10, 11, 4.5, 4.5, b, shade(b, .6), 0.8),
                                 c.poly([(13, 10), (19, 11), (13, 13)], shade(b, 1.2)),
                                 c.line([(8, 15), (4, 21), (9, 21)], shade(b, .8), 1.2)))


def icon_crow(c):
    _icon(c, CROW, lambda c, b: (c.ell(11, 12, 5.5, 5.5, b, shade(b, .5), 0.8),
                                 c.poly([(15, 11), (21, 12), (15, 14)], shade(b, 1.4)),
                                 c.ell(13, 10, 1.2, 1.2, "#D2453F")))


def icon_insect(c):
    _icon(c, "#9FD3A8", lambda c, b: (c.ell(12, 9, 1.6, 1.6, b), c.ell(9, 17, 1.6, 1.6, b), c.ell(15, 17, 1.6, 1.6, b)))


SPECIAL = {
    "actor_jiu": actor_jiu, "actor_jiu_beak": actor_jiu_beak, "actor_ling": actor_ling,
    "actor_hatchling": actor_hatchling, "actor_crow_sentry": actor_crow_sentry,
    "actor_ironbeak": actor_ironbeak,
    "prop_stump_solid": prop_stump_solid, "prop_stump_hollow": prop_stump_hollow,
    "prop_hollow_wood": prop_hollow_wood, "prop_water_puddle": prop_water_puddle,
    "prop_echo_flower": prop_echo_flower, "prop_vine_gate": prop_vine_gate,
    "prop_root_gate": prop_root_gate, "prop_wood_gate": prop_wood_gate,
    "prop_stone_door": prop_stone_door, "prop_ferry_stone": prop_ferry_stone,
    "prop_bridge": prop_bridge, "prop_megaphone": prop_megaphone,
    "prop_stream": prop_stream, "prop_bush": prop_bush, "prop_moss_lamp": prop_moss_lamp,
    "env_floor": env_floor, "env_wall": env_wall, "env_river": env_river,
    "env_room_bg_z1": make_bg(GREEN), "env_room_bg_z2": make_bg(GREEN),
    "env_room_bg_z3": make_bg(WOOD), "env_room_bg_z4": make_bg(CROW),
    "env_room_bg_z5": make_bg(BLUE), "env_room_bg_z6": make_bg(PINK),
    "fx_flower_bloom": fx_flower_bloom, "fx_dust": fx_dust, "fx_duet_note": fx_duet_note,
    "ui_panel": ui_panel,
    "ui_btn_normal": _btn(LINE, shade(LINE, 1.5)),
    "ui_btn_hover": _btn("#3E5B47", GREEN),
    "ui_btn_pressed": _btn("#1D2B27", shade(LINE, .8)),
    "ui_btn_disabled": _btn("#1A2420", "#26332E"),
    "ui_slot_frame": ui_slot_frame,
    "ui_quality_bar_bg": ui_quality_bar_bg, "ui_quality_fill": ui_quality_fill,
    "ui_slider_track": ui_slider_track, "ui_slider_grab": ui_slider_grab,
    "ui_bubble_tail": ui_bubble_tail, "ui_dialog_panel": ui_dialog_panel,
    "ui_title_logo": ui_title_logo, "ui_menu_bg": ui_menu_bg,
    "icon_print_chirp": icon_chirp, "icon_print_drum": icon_drum, "icon_print_click": icon_click,
    "icon_print_water": icon_water, "icon_print_metal": icon_metal,
    "icon_print_magpie": icon_magpie, "icon_print_crow": icon_crow,
    "icon_print_insect": icon_insect,
}


def generic(w, h, kind, color):
    def _f(c):
        if kind == "circle":
            c.ell(w / 2, h / 2, min(w, h) / 2 - 1, min(w, h) / 2 - 1, color, shade(color, .6), 1.2)
        else:
            c.rrect(1, 1, w - 2, h - 2, 4, color, shade(color, .6), 1.2)
    return _f


def main():
    random.seed(20261115)
    made = 0
    total_bytes = 0
    for (aid, cn, w, h, kind, color, pri, note) in ASSETS:
        cat = CATEGORY[aid.split("_")[0]]
        outdir = os.path.join(ART, cat)
        os.makedirs(outdir, exist_ok=True)
        S = 2 if max(w, h) > 300 else 4
        c = C(w, h, S)
        fn = SPECIAL.get(aid) or generic(w, h, kind, color)
        fn(c)
        path = os.path.join(outdir, aid + ".png")
        c.save(path)
        made += 1
        total_bytes += os.path.getsize(path)
    print("生成 %d 张占位图，共 %.1f KB" % (made, total_bytes / 1024))


if __name__ == "__main__":
    main()
