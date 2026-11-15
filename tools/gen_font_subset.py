#!/usr/bin/env python3
"""重建中文字体子集：收录 .gd / .md 里出现的所有字符 + ASCII + CJK 标点。
用法: python3 tools/gen_font_subset.py
输出: resources/fonts/ui_sc.otf
新增任何中文文案后请重跑本脚本（check.sh 会校验覆盖率）。
"""
import glob
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
FONT_INDEX = 2  # Noto Sans CJK SC
OUT = os.path.join(ROOT, "resources", "fonts", "ui_sc.otf")

BASE = set(chr(c) for c in range(0x20, 0x7F))
BASE |= set("　·—–…「」『』《》〈〉、。，；：？！（）【】〖〗％℃×÷±→←↑↓↔●○■□▲△✦♪♫")
BASE |= set("一二三四五六七八九十百千零")

SOURCES = glob.glob(os.path.join(ROOT, "scripts/**/*.gd"), recursive=True)
SOURCES += glob.glob(os.path.join(ROOT, "autoload/*.gd"))
SOURCES += glob.glob(os.path.join(ROOT, "*.gd"))
SOURCES += glob.glob(os.path.join(ROOT, "tools/*.gd"))
SOURCES += glob.glob(os.path.join(ROOT, "docs/**/*.md"), recursive=True)
SOURCES += [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "prompt.md")]


def collect() -> set:
    chars = set(BASE)
    for p in SOURCES:
        if os.path.exists(p):
            with open(p, encoding="utf-8", errors="ignore") as fh:
                chars |= set(fh.read())
    return {c for c in chars if c not in "\n\r\t"}


def main() -> int:
    chars = collect()
    font = TTFont(SRC, fontNumber=FONT_INDEX)
    opts = subset.Options()
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.name_legacy = True
    opts.glyph_names = True
    opts.symbol_cmap = True
    opts.legacy_cmap = True
    opts.notdef_glyph = True
    opts.notdef_outline = True
    opts.recommended_glyphs = True
    s = subset.Subsetter(options=opts)
    s.populate(unicodes=[ord(c) for c in chars])
    s.subset(font)
    font.save(OUT)
    print("字符 %d 个 -> %s (%.0f KB)" % (len(chars), OUT, os.path.getsize(OUT) / 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
