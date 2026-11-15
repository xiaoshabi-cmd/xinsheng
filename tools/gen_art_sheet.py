#!/usr/bin/env python3
"""生成「美术资源需求」总览图。
用法: python3 tools/gen_art_sheet.py
输出: docs/pugc-preproduction/xinsheng/images/10-美术需求总览.png
数据与当前代码实测一致（尺寸/颜色），改动代码后请同步本表。
"""
from __future__ import annotations
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "pugc-preproduction", "xinsheng", "images", "10-美术需求总览.png")
FR = "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
FB = "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc"

BG = "#0E1412"; PANEL = "#16211E"; LINE = "#2E423B"
TEXT = "#E8F1EC"; SUB = "#9FB3AC"
GREEN = "#6FD3A8"; YELLOW = "#F2C14E"; BLUE = "#6FA8DC"; PINK = "#E58A9C"; GRAY = "#8A9A94"

_fc: dict = {}
def font(size: int, bold: bool = False):
    k = (size, bold)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FB if bold else FR, size)
    return _fc[k]

def tw(d, s, f):
    return d.textlength(s, font=f)

# id, 中文名, w, h, shape, color, priority, note
ASSETS = [
    # ---------- 角色 ----------
    ("actor_jiu", "主角·啾", 32, 32, "circle", "#F2C14E", "MVP", "4帧走 + 2帧待机 + 1帧受伤(左翅下垂)"),
    ("actor_jiu_beak", "啾的喙", 14, 10, "tri", "#E58A9C", "MVP", "随身体动画，或独立图层"),
    ("actor_ling", "喜鹊·铃", 48, 72, "circle", "#1D2B27", "MVP", "白胸 + 3 条长尾；2帧待机 + 1帧唱"),
    ("actor_hatchling", "幼鸟", 24, 24, "circle", "#E58A9C", "VS", "3 只，可共用一张"),
    ("actor_crow_sentry", "哨鸦", 36, 36, "circle", "#4A5A66", "VS", "2帧：蹲守 / 惊飞"),
    ("actor_ironbeak", "铁喙", 64, 64, "circle", "#4A5A66", "VS", "红眼点；3帧：守望 / 警觉 / 俯冲"),
    # ---------- 道具与机关 ----------
    ("prop_stump_solid", "实心树桩", 48, 48, "rect", "#6E6255", "MVP", "同图 ×2，做诱饵"),
    ("prop_stump_hollow", "空心树桩", 48, 48, "rect", "#A9835B", "MVP", "中心圆孔要一眼可辨"),
    ("prop_hollow_wood", "空心木柱", 44, 44, "rect", "#A9835B", "MVP", "可录 DRUM 声源"),
    ("prop_water_puddle", "水洼", 80, 48, "rect", "#6FA8DC", "MVP", "可啄 WATER"),
    ("prop_echo_flower", "回声花", 48, 48, "circle", "#6FD3A8", "MVP", "3 色（黄/棕/蓝）；2 帧：闭合 / 绽放"),
    ("prop_stream", "溪流", 320, 64, "rect", "#6FA8DC", "VS", "可录 WATER，横置长条"),
    ("prop_metal_sheet", "废铁皮", 48, 48, "rect", "#B0BEC5", "VS", "可录 METAL"),
    ("prop_ferry_stone", "渡口石", 80, 80, "rect", "#7E8C93", "VS", "3 道刻痕，按声纹逐道点亮"),
    ("prop_vine_gate", "藤蔓门", 60, 640, "rect", "#3E5B47", "MVP", "2帧：覆盖 / 收缩；竖向满高"),
    ("prop_root_gate", "树根门", 60, 640, "rect", "#3E5B47", "MVP", "同上，树根纹理"),
    ("prop_wood_gate", "木闸", 1200, 60, "rect", "#A9835B", "VS", "整宽横向阻挡，Z3"),
    ("prop_stone_door", "石门", 1200, 80, "rect", "#7E8C93", "VS", "整宽横向阻挡，Z3"),
    ("prop_bridge", "藤桥", 700, 48, "rect", "#A9835B", "VS", "左端锚点，横向生长"),
    ("prop_megaphone", "电喇叭", 40, 40, "rect", "#F2C14E", "MVP", "喇叭口 + 手柄；口衔时缩到 80%"),
    ("prop_exit", "过关出口", 48, 120, "rect", "#6FA8DC", "MVP", "发光门洞；等比缩放到出口尺寸"),
    ("prop_bush", "灌木(藏身)", 72, 56, "circle", "#6FD3A8", "Later", "可藏身时描边亮起"),
    ("prop_moss_lamp", "苔藓灯", 32, 32, "circle", "#6FD3A8", "Later", "发光用代码画，不画进贴图"),
    # ---------- 场景 ----------
    ("env_floor", "地面", 1200, 640, "rect", "#16211E", "MVP", "铺满可行走区，勿画死具体物件"),
    ("env_wall", "边界墙", 8, 8, "rect", "#2E423B", "MVP", "8x8 平铺，代码拉伸到四边"),
    ("env_river", "河面", 200, 800, "rect", "#6FA8DC", "VS", "Z5 渡口右侧，竖向水带"),
    ("env_room_bg_z1", "Z1 背景", 1280, 720, "rect", "#16211E", "VS", "断羽坡：蕨丛、湿土、倒木"),
    ("env_room_bg_z2", "Z2 背景", 1280, 720, "rect", "#16211E", "VS", "苔藓谷：苔石、菌类、水洼"),
    ("env_room_bg_z3", "Z3 背景", 1280, 720, "rect", "#16211E", "VS", "空树洞：树洞内壁、垂根"),
    ("env_room_bg_z4", "Z4 背景", 1280, 720, "rect", "#16211E", "Later", "枯木岭：枯树、枝桥"),
    ("env_room_bg_z5", "Z5 背景", 1280, 720, "rect", "#16211E", "Later", "声纹渡口：河岸、芦苇"),
    ("env_room_bg_z6", "Z6 背景", 1280, 720, "rect", "#16211E", "Later", "对岸鹊林：树冠平台"),
    # ---------- 特效 ----------
    ("fx_flower_bloom", "回声花绽放", 64, 64, "circle", "#6FD3A8", "VS", "3帧序列（0.5s），或代码缩放代替"),
    ("fx_dust", "脚步尘土", 16, 16, "circle", "#A9835B", "Later", "2帧"),
    ("fx_duet_note", "对唱音波", 48, 48, "circle", "#E58A9C", "Later", "5 瓣花形；也可代码绘制"),
    # ---------- UI ----------
    ("ui_panel", "面板 9-patch", 48, 48, "rect", "#16211E", "MVP", "边距 16，可拉伸"),
    ("ui_btn_normal", "按钮·常态", 200, 56, "rect", "#2E423B", "MVP", "9-patch，边距 12"),
    ("ui_btn_hover", "按钮·悬停", 200, 56, "rect", "#3E5B47", "MVP", "同上"),
    ("ui_btn_pressed", "按钮·按下", 200, 56, "rect", "#1D2B27", "MVP", "同上"),
    ("ui_btn_disabled", "按钮·禁用", 200, 56, "rect", "#1A2420", "VS", "同上"),
    ("ui_slot_frame", "录音槽框", 140, 90, "rect", "#2E423B", "MVP", "3 态：空 / 有货 / 选中"),
    ("ui_quality_bar_bg", "品质条底", 120, 10, "rect", "#1D2B27", "MVP", "—"),
    ("ui_quality_fill", "品质条填充", 120, 10, "rect", "#6FD3A8", "MVP", "4 色：绿/青/黄/灰"),
    ("ui_slider_track", "滑条轨道", 200, 12, "rect", "#2E423B", "VS", "—"),
    ("ui_slider_grab", "滑条把手", 24, 24, "circle", "#F2C14E", "VS", "—"),
    ("ui_bubble_tail", "气泡尖角", 16, 16, "tri", "#16211E", "VS", "与 ui_dialog_panel 同色"),
    ("ui_dialog_panel", "对话面板", 840, 150, "rect", "#16211E", "MVP", "9-patch，半透明 88%"),
    ("ui_title_logo", "标题字", 520, 120, "rect", "#F2C14E", "VS", "「心声都已变历史」，可手写体"),
    ("ui_menu_bg", "主菜单背景", 1280, 720, "rect", "#0E1412", "Later", "极慢河面波动，单帧 + 代码动"),
    # ---------- 声纹图标 ----------
    ("icon_print_chirp", "声纹·鸣", 24, 24, "circle", "#F2C14E", "MVP", "HUD 槽位 + 机关提示"),
    ("icon_print_drum", "声纹·木", 24, 24, "circle", "#A9835B", "MVP", "—"),
    ("icon_print_click", "声纹·石", 24, 24, "circle", "#8A9A94", "MVP", "—"),
    ("icon_print_water", "声纹·水", 24, 24, "circle", "#6FA8DC", "MVP", "—"),
    ("icon_print_metal", "声纹·铁", 24, 24, "circle", "#B0BEC5", "VS", "—"),
    ("icon_print_magpie", "声纹·鹊", 24, 24, "circle", "#E58A9C", "VS", "—"),
    ("icon_print_crow", "声纹·鸦", 24, 24, "circle", "#4A5A66", "Later", "—"),
    ("icon_print_insect", "声纹·虫", 24, 24, "circle", "#9FD3A8", "Later", "—"),
]

CW, CH, GAP, MARGIN = 285, 150, 10, 34
COLS = 5
TOP = 190

def shape(d, cx, cy, w, h, kind, color):
    k = min(1.0, 44.0 / max(w, h, 1))
    w2, h2 = max(10, w * k), max(10, h * k)
    c = color
    if kind == "circle":
        r = min(w2, h2) / 2
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c, outline="#0E1412", width=2)
    elif kind == "rect":
        d.rounded_rectangle((cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2),
                            radius=4, fill=c, outline="#0E1412", width=2)
    else:  # tri
        d.polygon([(cx - w2 / 2, cy + h2 / 2), (cx + w2 / 2, cy), (cx - w2 / 2, cy - h2 / 2)],
                  fill=c, outline="#0E1412")

def chip(d, x, y, text, color):
    f = font(12, True)
    w = tw(d, text, f) + 14
    d.rounded_rectangle((x, y, x + w, y + 20), radius=10, fill="#0E1412", outline=color, width=2)
    d.text((x + 7, y + 3), text, font=f, fill=color)
    return w

def main():
    rows = math.ceil(len(ASSETS) / COLS)
    W = MARGIN * 2 + COLS * CW + (COLS - 1) * GAP
    H = TOP + rows * (CH + GAP) + 90
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        for y in range(0, H, 40):
            d.point((x, y), fill=PANEL)

    d.text((MARGIN, 34), "《心声都已变历史》美术资源需求总览", font=font(34, True), fill=TEXT)
    d.text((MARGIN, 82), "数量 %d ｜ 尺寸 = 实际像素（1x，不缩放）｜ 路径 resources/art/<分类>/<id>.png ｜ 32-bit RGBA，四周留 4px 透明边" % len(ASSETS),
           font=font(17), fill=SUB)
    # 优先级图例
    lx = MARGIN
    for label, col in [("MVP 必做", GREEN), ("VS 垂直切片", YELLOW), ("Later 可选", GRAY)]:
        lx += chip(d, lx, 118, label, col) + 12
    d.text((lx + 8, 120), "角色锚点=脚底中心 ｜ 道具/机关锚点=中心 ｜ 门类=左中（横向）/中心（竖向）",
           font=font(15), fill=SUB)

    for i, (aid, cn, w, h, kind, color, pri, note) in enumerate(ASSETS):
        col = i % COLS
        row = i // COLS
        x = MARGIN + col * (CW + GAP)
        y = TOP + row * (CH + GAP)
        d.rounded_rectangle((x, y, x + CW, y + CH), radius=12, fill=PANEL, outline=LINE, width=2)
        pcol = GREEN if pri == "MVP" else (YELLOW if pri == "VS" else GRAY)
        shape(d, x + 52, y + 62, w, h, kind, color)
        tx = x + 104
        d.text((tx, y + 16), cn, font=font(18, True), fill=TEXT)
        d.text((tx, y + 44), "%d × %d" % (w, h), font=font(14, True), fill=pcol)
        chip(d, tx, y + 66, pri, pcol)
        d.text((tx, y + 96), aid, font=font(11), fill=SUB)
        # note 换行
        f = font(12)
        line, lines = "", []
        for ch in note:
            if tw(d, line + ch, f) > CW - 116 and line:
                lines.append(line); line = ch
            else:
                line += ch
        lines.append(line)
        for k, ln in enumerate(lines[:2]):
            d.text((tx, y + 114 + k * 17), ln, font=f, fill=SUB)

    fy = H - 62
    d.text((MARGIN, fy), "代码侧现状：当前所有图形由 Placeholders 运行时生成（纯色几何）。接入正式美术需加一个 ArtRegistry：",
           font=font(15), fill=TEXT)
    d.text((MARGIN, fy + 24), "按 id 尝试 load(\"res://resources/art/<分类>/<id>.png\")，加载失败则回退当前几何占位 —— 场景与逻辑零改动。",
           font=font(15), fill=SUB)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT)
    print("saved", OUT, img.size, os.path.getsize(OUT) // 1024, "KB")

if __name__ == "__main__":
    main()
