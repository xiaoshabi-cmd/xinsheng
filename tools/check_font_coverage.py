#!/usr/bin/env python3
"""校验：.gd / .md 里出现的每个字符，字体里都必须有字形（防"字块缺失"）。"""
import glob
import os
import sys

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "resources", "fonts", "ui_sc.otf")

sources = glob.glob(os.path.join(ROOT, "scripts/**/*.gd"), recursive=True)
sources += glob.glob(os.path.join(ROOT, "autoload/*.gd"))
sources += glob.glob(os.path.join(ROOT, "*.gd"))
sources += glob.glob(os.path.join(ROOT, "tools/*.gd"))
sources += glob.glob(os.path.join(ROOT, "docs/**/*.md"), recursive=True)
sources += [os.path.join(ROOT, "README.md")]

chars = set()
for p in sources:
    if os.path.exists(p):
        chars |= set(open(p, encoding="utf-8", errors="ignore").read())
chars -= set("\n\r\t")

f = TTFont(FONT)
cmap = set()
for t in f["cmap"].tables:
    cmap |= set(t.cmap.keys())
missing = sorted(c for c in chars if 0x20 <= ord(c) and ord(c) not in cmap)
if missing:
    print("FONT COVERAGE FAIL missing:", "".join(missing[:80]))
    sys.exit(1)
print("FONT COVERAGE OK (%d chars)" % len(chars))
