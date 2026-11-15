#!/usr/bin/env bash
# 断点/多线程拉取 Godot 导出模板（约 1.22 GB）。只用于本机导出，不入库。
set -u
URL="https://github.com/godotengine/godot/releases/download/4.7.2-stable/Godot_v4.7.2-stable_export_templates.tpz"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/build/_templates"
mkdir -p "$OUT"
SIZE=1281349702
PARTS=6
CHUNK=$(( (SIZE + PARTS - 1) / PARTS ))
for i in $(seq 0 $((PARTS-1))); do
  START=$(( i * CHUNK )); END=$(( START + CHUNK - 1 ))
  [ $END -ge $SIZE ] && END=$((SIZE-1))
  if [ -s "$OUT/part_$i" ] && [ "$(stat -c%s "$OUT/part_$i")" -eq $((END-START+1)) ]; then
    echo "part $i cached"; continue
  fi
  ( curl -sL --retry 6 --retry-all-errors -r ${START}-${END} -o "$OUT/part_$i" "$URL" && \
    echo "part $i done $(stat -c%s "$OUT/part_$i")" ) &
done
wait
cat "$OUT"/part_0 "$OUT"/part_1 "$OUT"/part_2 "$OUT"/part_3 "$OUT"/part_4 "$OUT"/part_5 > "$OUT/templates.tpz" 2>/dev/null
echo "TOTAL=$(stat -c%s "$OUT/templates.tpz" 2>/dev/null) EXPECT=$SIZE"
