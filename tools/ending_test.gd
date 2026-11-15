extends Node
## 结局回归：CUT_04x 黑屏文本 → 跳过 → 结局卡出现且文案正确。

func _ready() -> void:
	call_deferred("_run")

func _press(code: Key) -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = code; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = code; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame

func _check(ending: String, expect_word: String, fails: Array) -> void:
	SceneRouter.play_ending(StringName(ending))
	await get_tree().create_timer(0.7).timeout
	var cp: Node = SceneRouter.ui_root.get_node_or_null("CutscenePlayer")
	if cp == null or not cp.is_active():
		fails.append("cutscene_not_playing:" + ending)
		return
	await _press(KEY_ESCAPE)
	await get_tree().create_timer(0.8).timeout
	var ov: Control = SceneRouter.ui_root.get_node_or_null("EndingOverlay")
	if ov == null or not ov.visible:
		fails.append("overlay_missing:" + ending)
		return
	var found := false
	for n in ov.find_children("*", "Label", true, false):
		if expect_word in (n as Label).text:
			found = true
	print("[END] %s overlay_shown=%s word_ok=%s" % [ending, ov.visible, found])
	if not found:
		fails.append("text:" + ending)
	ov.visible = false

func _run() -> void:
	var fails: Array = []
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(0.8).timeout
	SceneRouter.start_new_game()
	await get_tree().create_timer(0.6).timeout
	await _press(KEY_ESCAPE)
	await get_tree().create_timer(1.8).timeout

	await _check("good", "心声不必都变历史", fails)
	await _check("bad_silent", "心声都已变历史", fails)
	await _check("bad_scare", "心声都已变历史", fails)

	if fails.is_empty():
		print("ENDING OK")
	else:
		print("ENDING FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
