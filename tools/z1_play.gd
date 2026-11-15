extends Node
## 追踪 Z1 通关：逐帧记录 zone_entered 与玩家坐标。

var _events: Array = []

func _ready() -> void:
	call_deferred("_run")

func _press(code: Key) -> void:
	var ev := InputEventKey.new()
	ev.physical_keycode = code
	ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new()
	up.physical_keycode = code
	up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame

func _run() -> void:
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(0.8).timeout

	EventBus.zone_entered.connect(func(z, s): _events.append("entered %s spawn=%s" % [z, s]))
	EventBus.zone_exited.connect(func(z): _events.append("exited %s" % z))

	SceneRouter.start_new_game()
	await get_tree().create_timer(0.6).timeout
	await _skip_cutscene()
	await get_tree().create_timer(1.8).timeout
	for i in 4:
		await _press(KEY_SPACE)

	var player: Node2D = GameState.player
	print("[Z1] start zone=%s player=%s" % [GameState.zone_id, player.global_position])

	player.global_position = Vector2(1000, 480)
	await get_tree().process_frame
	await _press(KEY_K)
	await get_tree().create_timer(0.3).timeout

	player.global_position = Vector2(1225, 620)
	# 每 0.1s 采样一次
	for i in 12:
		await get_tree().create_timer(0.1).timeout
		print("[Z1] t=%.1f zone=%s pos=%s" % [(i + 1) * 0.1, GameState.zone_id, GameState.player.global_position])

	print("[Z1] events=%s" % str(_events))
	print("Z1 PLAY DONE")
	get_tree().quit()

func _skip_cutscene() -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = KEY_ESCAPE; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = KEY_ESCAPE; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame
