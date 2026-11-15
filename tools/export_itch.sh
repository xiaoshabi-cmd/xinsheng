#!/usr/bin/env bash
# 一键导出 itch.io 投稿包：Linux 可执行 + Web(HTML5)
# 用法: bash tools/export_itch.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
GODOT=${GODOT:-godot}
export XDG_DATA_HOME="$ROOT/build/_xdg"
export XDG_CONFIG_HOME="$ROOT/build/_xdg_cfg"

VER="$("$GODOT" --version | cut -d. -f1-3)"          # 4.7.2
TPL="$XDG_DATA_HOME/godot/export_templates/${VER}.stable"
TPZ="$ROOT/build/_templates/templates.tpz"

echo "[0/5] Godot $VER"
if [ ! -f "$TPL/linux_release.x86_64" ] || [ ! -f "$TPL/web_release.zip" ]; then
  if [ ! -s "$TPZ" ]; then
    echo "缺少导出模板：先运行 bash tools/_fetch_templates.sh"; exit 1
  fi
  echo "[1/5] 安装导出模板 -> $TPL"
  mkdir -p "$TPL" "$ROOT/build/_tpl_extract"
  rm -rf "$ROOT/build/_tpl_extract"/*
  unzip -oq "$TPZ" -d "$ROOT/build/_tpl_extract"
  cp "$ROOT/build/_tpl_extract/templates/"* "$TPL/"
else
  echo "[1/5] 导出模板已就绪"
fi

cd "$ROOT"
echo "[2/5] 重新导入资源"
"$GODOT" --headless --path . --import >/dev/null 2>&1 || true

echo "[3/5] 导出 Linux"
rm -rf build/itch/linux build/itch/web
mkdir -p build/itch/linux build/itch/web
"$GODOT" --headless --path . --export-release "Linux" "$ROOT/build/itch/linux/xinsheng.x86_64"
cp README-itch.txt build/itch/linux/ 2>/dev/null || true

echo "[4/6] 导出 Web(HTML5)"
"$GODOT" --headless --path . --export-release "Web" "$ROOT/build/itch/web/index.html"

echo "[5/6] 导出 Windows（可选下载版）"
mkdir -p build/itch/windows
"$GODOT" --headless --path . --export-release "Windows Desktop" "$ROOT/build/itch/windows/xinsheng.exe"
cp README-itch.txt build/itch/windows/ 2>/dev/null || true

echo "[6/6] 打包"
(cd build/itch/linux && zip -qry ../xinsheng-linux.zip .)
(cd build/itch/web && zip -qry ../xinsheng-web.zip .)
(cd build/itch/windows && zip -qry ../xinsheng-windows.zip .)
ls -lh build/itch/*.zip
echo
echo "上传指引："
echo "  Web 版   -> itch 项目类型选 HTML，上传 build/itch/xinsheng-web.zip，勾选「This file will be played in the browser」"
echo "  Linux 版 -> 上传 build/itch/xinsheng-linux.zip，平台勾选 Linux"
