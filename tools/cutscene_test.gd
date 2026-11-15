extends Node
## 过场回归：开局黑屏文本 → 空格推进 → Esc 跳过 → 进入 Z1。

func _ready() -> void:
	call_deferred("_run")

func _key(code: Key) -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = code; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = code; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame

func _run() -> void:
	var fails: Array = []
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(0.8).timeout

	SceneRouter.start_new_game()
	await get_tree().create_timer(0.8).timeout
	var cp: Node = SceneRouter.ui_root.get_node_or_null("CutscenePlayer")
	if cp == null:
		fails.append("no_player")
		_finish(fails)
		return
	print("[CUT] active=%s visible=%s" % [cp.is_active(), cp.visible])
	if not cp.is_active():
		fails.append("not_active")
	if SceneRouter.current_zone != null:
		fails.append("zone_loaded_before_cutscene")

	# 空格推进若干次（含标题卡与逐字）
	for i in 3:
		await _key(KEY_SPACE)
		await get_tree().create_timer(0.2).timeout
	print("[CUT] after_space active=%s" % cp.is_active())
	if not cp.is_active():
		fails.append("ended_too_early")

	# Esc 跳过整段
	await _key(KEY_ESCAPE)
	await get_tree().create_timer(0.9).timeout
	print("[CUT] after_esc active=%s zone=%s" % [cp.is_active(), String(GameState.zone_id)])
	if cp.is_active():
		fails.append("esc_not_skipped")
	if SceneRouter.current_zone == null:
		fails.append("zone_not_loaded")

	_finish(fails)

func _finish(fails: Array) -> void:
	if fails.is_empty():
		print("CUTSCENE OK")
	else:
		print("CUTSCENE FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
