#!/usr/bin/env bash
# 一键自检：import → 冒烟 → 机关判定 → 启动画面 → 全流程 → 走门 → 对唱 → 硬引用
set -euo pipefail
GODOT=${GODOT:-godot}
export XDG_DATA_HOME="${XDG_DATA_HOME:-/tmp/xs_data}"
export XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-/tmp/xs_cfg}"
TOTAL=19
STEP=1

run_step() {
  local name="$1"; shift
  local log="$1"; shift
  echo "[$STEP/$TOTAL] $name"
  timeout 120 "$GODOT" --headless --path . "$@" 2>&1 | tee "$log" >/dev/null
  STEP=$((STEP + 1))
}

echo "[$STEP/$TOTAL] import"; STEP=$((STEP + 1))
"$GODOT" --headless --path . --import >/dev/null 2>&1 || { echo "IMPORT FAILED"; exit 1; }

run_step "smoke" /tmp/xs_smoke.log --quit-after 1000000 res://tests/smoke.tscn
grep -q "SMOKE OK" /tmp/xs_smoke.log || { echo "SMOKE FAIL"; exit 1; }

run_step "integration P1-P8" /tmp/xs_int.log --quit-after 1000000 res://tests/integration.tscn
grep -q "INTEGRATION OK" /tmp/xs_int.log || { echo "INTEGRATION FAIL"; exit 1; }

run_step "boot (黑幕/菜单/标题)" /tmp/xs_boot.log --quit-after 1000000 res://tests/boot_test.tscn
grep -q "BOOT OK" /tmp/xs_boot.log || { echo "BOOT FAIL"; exit 1; }

run_step "cutscene (黑屏文本)" /tmp/xs_cut.log --quit-after 1000000 res://tests/cutscene.tscn
grep -q "CUTSCENE OK" /tmp/xs_cut.log || { echo "CUTSCENE FAIL"; exit 1; }

run_step "ending flow (3 结局)" /tmp/xs_end.log --quit-after 1000000 res://tests/ending_flow.tscn
grep -q "ENDING OK" /tmp/xs_end.log || { echo "ENDING FAIL"; exit 1; }

run_step "playthrough Z1-Z6" /tmp/xs_play.log --quit-after 1000000 res://tests/playthrough.tscn
grep -q "PLAYTHROUGH OK" /tmp/xs_play.log || { echo "PLAYTHROUGH FAIL"; exit 1; }

run_step "river + art interface" /tmp/xs_river.log --quit-after 1000000 res://tests/river_gate.tscn
grep -q "RIVER OK" /tmp/xs_river.log || { echo "RIVER FAIL"; exit 1; }

run_step "walk through gate" /tmp/xs_walk.log --quit-after 1000000 res://tests/walk_gate.tscn
grep -q "WALK OK" /tmp/xs_walk.log || { echo "WALK FAIL"; exit 1; }

run_step "record flow (敲击才可录)" /tmp/xs_rec.log --quit-after 1000000 res://tests/record_flow.tscn
grep -q "RECORD OK" /tmp/xs_rec.log || { echo "RECORD FAIL"; exit 1; }

run_step "Z5 录音通关" /tmp/xs_z5.log --quit-after 1000000 res://tests/z5_record.tscn
grep -q "Z5 RECORD OK" /tmp/xs_z5.log || { echo "Z5 FAIL"; exit 1; }

run_step "duet judge" /tmp/xs_duet.log --quit-after 1000000 res://tests/duet_test.tscn
grep -q "DUET OK" /tmp/xs_duet.log || { echo "DUET FAIL"; exit 1; }

run_step "audio assets (36 WAV)" /tmp/xs_audio.log --quit-after 1000000 res://tests/audio_check.tscn
grep -q "AUDIO OK" /tmp/xs_audio.log || { echo "AUDIO FAIL"; exit 1; }

run_step "slot overwrite (满槽选择)" /tmp/xs_slot.log --quit-after 1000000 res://tests/slot_overwrite.tscn
grep -q "SLOT OK" /tmp/xs_slot.log || { echo "SLOT FAIL"; exit 1; }

run_step "megaphone dialogue once" /tmp/xs_mega.log --quit-after 1000000 res://tests/megaphone_once.tscn
grep -q "MEGAPHONE OK" /tmp/xs_mega.log || { echo "MEGAPHONE FAIL"; exit 1; }

run_step "ambience audibility" /tmp/xs_amb.log --quit-after 1000000 res://tests/amb_ok.tscn
grep -q "AMB OK" /tmp/xs_amb.log || { echo "AMB FAIL"; exit 1; }

run_step "menu font" /tmp/xs_mfont.log --quit-after 1000000 res://tests/menu_font_probe.tscn
grep -q "MENU FONT OK" /tmp/xs_mfont.log || { echo "MENU FONT FAIL"; exit 1; }

echo "[$STEP/$TOTAL] font coverage"
python3 tools/check_font_coverage.py | tee /tmp/xs_font.log
grep -q "FONT COVERAGE OK" /tmp/xs_font.log || { echo "FONT COVERAGE FAIL"; exit 1; }
STEP=$((STEP + 1))

echo "[$STEP/$TOTAL] forbidden patterns"
if grep -rn --include=*.gd -E 'get_node\("\.\./\.\.' scripts/ autoload/; then echo "CROSS-SCENE REF FOUND"; exit 1; fi
echo "CHECK OK"
