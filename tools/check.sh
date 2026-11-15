#!/usr/bin/env bash
set -euo pipefail
GODOT=${GODOT:-godot}
export XDG_DATA_HOME="${XDG_DATA_HOME:-/tmp/xs_data}"
export XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-/tmp/xs_cfg}"
echo "[1/6] import"
"$GODOT" --headless --path . --import >/dev/null 2>&1 || { echo "IMPORT FAILED"; exit 1; }
echo "[2/6] smoke"
"$GODOT" --headless --path . --quit-after 200 res://tests/smoke.tscn 2>&1 | tee /tmp/xs_smoke.log >/dev/null
grep -q "SMOKE OK" /tmp/xs_smoke.log || { echo "SMOKE FAIL"; exit 1; }
echo "[3/6] integration (P1-P8)"
"$GODOT" --headless --path . --quit-after 400 res://tests/integration.tscn 2>&1 | tee /tmp/xs_int.log >/dev/null
grep -q "INTEGRATION OK" /tmp/xs_int.log || { echo "INTEGRATION FAIL"; exit 1; }
echo "[4/6] boot (黑幕淡出 + 菜单可见)"
"$GODOT" --headless --path . --quit-after 400 res://tests/boot_test.tscn 2>&1 | tee /tmp/xs_boot.log >/dev/null
grep -q "BOOT OK" /tmp/xs_boot.log || { echo "BOOT FAIL"; exit 1; }
echo "[5/6] duet judge"
"$GODOT" --headless --path . --quit-after 200 res://tests/duet_test.tscn 2>&1 | tee /tmp/xs_duet.log >/dev/null
grep -q "DUET OK" /tmp/xs_duet.log || { echo "DUET FAIL"; exit 1; }
echo "[6/6] forbidden patterns"
if grep -rn --include=*.gd -E 'get_node\("\.\./\.\.' scripts/ autoload/; then echo "CROSS-SCENE REF FOUND"; exit 1; fi
echo "CHECK OK"
