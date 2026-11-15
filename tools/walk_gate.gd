extends Node
## 验证：藤蔓门打开后，玩家能否真的「走过去」。

func _ready() -> void:
	call_deferred("_run")

func _run() -> void:
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(0.8).timeout
	SceneRouter.start_new_game()
	await get_tree().create_timer(0.6).timeout
	await _skip_cutscene()
	await get_tree().create_timer(1.8).timeout
	for i in 4:
		var ev := InputEventKey.new(); ev.physical_keycode = KEY_SPACE; ev.pressed = true
		Input.parse_input_event(ev); await get_tree().process_frame
		var up := InputEventKey.new(); up.physical_keycode = KEY_SPACE; up.pressed = false
		Input.parse_input_event(up); await get_tree().process_frame

	var player: Node2D = GameState.player
	var gate: Node = null
	for n in get_tree().get_nodes_in_group("puzzle"):
		gate = n

	# 先确认门是关着的：从左侧撞墙，应停在 x<1130
	player.global_position = Vector2(1080, 500)
	Input.action_press("move_right")
	await get_tree().create_timer(0.9).timeout
	var x_closed := player.global_position.x
	print("[WALK] 门关闭时撞墙停在 x=%.1f" % x_closed)

	# 开门
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, (gate as Node2D).global_position)
	await get_tree().process_frame
	await get_tree().process_frame
	print("[WALK] gate_open=%s" % gate.is_open())

	# 再走一次
	player.global_position = Vector2(1080, 500)
	await get_tree().create_timer(1.4).timeout
	Input.action_release("move_right")
	var x_open := player.global_position.x
	print("[WALK] 开门后走到 x=%.1f" % x_open)

	if x_closed > 1135.0:
		print("WALK TEST: 门关闭时没挡住（异常）")
	print("WALK OK" if x_open > 1200.0 else "WALK FAIL: 门开了仍走不过去")
	get_tree().quit(0 if x_open > 1200.0 else 1)

func _skip_cutscene() -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = KEY_ESCAPE; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = KEY_ESCAPE; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame
