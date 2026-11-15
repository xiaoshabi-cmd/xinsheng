extends Node
## 全流程回归：Z1→Z2→Z3→Z4→Z5→Z6，逐关验证机关可解、出口不连跳。

var fails: Array = []
var player: Node2D

func _ready() -> void:
	call_deferred("_run")

func _wait(t: float) -> void:
	await get_tree().create_timer(t).timeout

func _def_for(p: StringName) -> SoundSourceDef:
	match String(p):
		"DRUM": return AudioDirector.def_peck_drum
		"CHIRP": return AudioDirector.def_chirp_amp
		"WATER": return AudioDirector.def_peck_water
		"METAL": return AudioDirector.def_peck_metal
		_: return null

func _puzzles() -> Array:
	return get_tree().get_nodes_in_group("puzzle")

func _find(accept: Array) -> Node:
	for n in _puzzles():
		if n.def.accept == accept:
			return n
	return null

func _step(name: String, expected_zone: String) -> bool:
	await _wait(0.9)
	var ok := String(GameState.zone_id) == expected_zone
	fails.append(name + ":" + expected_zone) if not ok else null
	print("[FLOW] %s -> zone=%s %s" % [name, GameState.zone_id, "OK" if ok else "FAIL"])
	return ok

func _run() -> void:
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await _wait(0.8)
	SceneRouter.start_new_game()
	await _wait(0.6)
	await _skip_cutscene()
	await _wait(1.8)
	player = GameState.player
	for i in 4:
		var ev := InputEventKey.new(); ev.physical_keycode = KEY_SPACE; ev.pressed = true
		Input.parse_input_event(ev); await get_tree().process_frame
		var up := InputEventKey.new(); up.physical_keycode = KEY_SPACE; up.pressed = false
		Input.parse_input_event(up); await get_tree().process_frame

	# Z1：啄空心桩 → 门开 → 出口
	var g1 := _find([&"DRUM"])
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, (g1 as Node2D).global_position)
	await get_tree().process_frame
	if not g1.is_open(): fails.append("P1")
	player.global_position = Vector2(1225, 620)
	await _step("Z1exit", "z2")

	# Z2：三花
	for n in _puzzles():
		if n.def.accept.size() == 1:
			var d := _def_for(n.def.accept[0])
			if d: AudioDirector.emit_sound(d, (n as Node2D).global_position)
	await get_tree().process_frame
	await get_tree().process_frame
	var g2 := _find([])
	if g2 == null or not g2.is_open(): fails.append("P2")
	player.global_position = Vector2(1225, 620)
	await _step("Z2exit", "z3")

	# Z3：木闸 + 石门
	var wood := _find([&"DRUM"])
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, (wood as Node2D).global_position, 0.9)
	await get_tree().process_frame
	if not wood.is_open(): fails.append("P3")
	var stone := _find([&"DRUM", &"CHIRP"])
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, (stone as Node2D).global_position, 0.9)
	await _wait(0.1)
	AudioDirector.emit_sound(AudioDirector.def_chirp_amp, (stone as Node2D).global_position, 0.95)
	await get_tree().process_frame
	if not stone.is_open(): fails.append("P4")
	player.global_position = Vector2(640, 60)
	await _step("Z3exit", "z4")

	# Z4：喜鹊声逼退铁喙
	var ib: Node = null
	for n in get_tree().get_nodes_in_group("ironbeak"): ib = n
	if ib == null: fails.append("no_ironbeak")
	else:
		AudioDirector.emit_sound(AudioDirector.def_magpie, (ib as Node2D).global_position)
		await get_tree().process_frame
		if not ib.get("_fled"): fails.append("P6")
	player.global_position = Vector2(1230, 300)
	await _step("Z4exit", "z5")

	# Z5：三声合鸣
	var fs := _find([&"DRUM", &"WATER", &"METAL"])
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, (fs as Node2D).global_position)
	await _wait(0.15)
	AudioDirector.emit_sound(AudioDirector.def_peck_water, (fs as Node2D).global_position)
	await _wait(0.15)
	AudioDirector.emit_sound(AudioDirector.def_peck_metal, (fs as Node2D).global_position)
	await _wait(0.1)
	if not fs.is_open(): fails.append("P7")
	player.global_position = Vector2(1240, 360)
	await _step("Z5exit", "z6")

	# Z6：三层都到齐即可
	player.global_position = Vector2(860, 300)
	await _wait(0.5)
	print("[FLOW] Z6 zone=%s in_duet=%s" % [GameState.zone_id, GameState.in_duet])

	if fails.is_empty():
		print("PLAYTHROUGH OK")
	else:
		print("PLAYTHROUGH FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)

func _skip_cutscene() -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = KEY_ESCAPE; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = KEY_ESCAPE; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame
