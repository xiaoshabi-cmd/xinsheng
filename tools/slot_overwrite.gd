extends Node
## 回归：3 槽全满时按 L → 弹出覆盖选择 → 按 2 覆盖 2 号槽。

func _ready() -> void:
	call_deferred("_run")

func _key(code: Key) -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = code; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = code; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame

func _mk(p: StringName, q: float) -> RecordingSlot:
	var s := RecordingSlot.new(); s.print_name = p; s.quality = q; return s

func _run() -> void:
	var fails: Array = []
	# 最小 UI 环境
	var ui := CanvasLayer.new()
	get_tree().root.add_child(ui)
	var ss: Node = load("res://scenes/ui/slot_select.tscn").instantiate()
	ui.add_child(ss)
	SceneRouter.ui_root = ui

	var zone: Node = load("res://scenes/zones/z3_hollow.tscn").instantiate()
	get_tree().root.add_child(zone)
	var player: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(player)
	player.global_position = Vector2(520, 560)
	AudioDirector.set_listener(player)
	GameState.equip_megaphone(true)
	await get_tree().process_frame

	# 三槽占满
	GameState.set_slot(0, _mk(&"WATER", 0.8))
	GameState.set_slot(1, _mk(&"WATER", 0.8))
	GameState.set_slot(2, _mk(&"WATER", 0.8))

	# 敲响木柱后按 L
	var wood: Node = null
	for n in get_tree().get_nodes_in_group("interactable"):
		if n is Prop and (n as Prop).art_id == &"prop_hollow_wood":
			wood = n
	if wood == null:
		fails.append("no_wood")
	wood.interact(player)
	await get_tree().process_frame

	player._record()
	await get_tree().process_frame
	print("[SLOT] select_open=%s in_ui=%s recording=%s" % [ss.visible, GameState.in_ui, AudioDirector.is_recording()])
	if not ss.visible:
		fails.append("selector_not_open")
	if AudioDirector.is_recording():
		fails.append("recorded_before_choice")

	# 按 2 → 覆盖 1 号槽
	await _key(KEY_2)
	await get_tree().process_frame
	print("[SLOT] after_key2 recording=%s" % AudioDirector.is_recording())
	if not AudioDirector.is_recording():
		fails.append("not_recording_after_choice")

	await get_tree().create_timer(0.25).timeout
	AudioDirector.stop_recording()
	await get_tree().process_frame
	var s1: RecordingSlot = GameState.get_slot(1)
	var s0: RecordingSlot = GameState.get_slot(0)
	print("[SLOT] slot0=%s slot1=%s" % [str(s0.print_name), str(s1.print_name)])
	if s1.print_name != &"DRUM":
		fails.append("slot1_not_replaced")
	if s0.print_name != &"WATER":
		fails.append("slot0_should_keep")

	if fails.is_empty():
		print("SLOT OK")
	else:
		print("SLOT FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
