extends Node
## 集成测试：P1–P8 机关判定逻辑（headless）。

func _ready() -> void:
	call_deferred("_run")

func _run() -> void:
	var fails: Array = []

	await _zone_test("z1_slope", func(z: Node) -> void:
		var gate := _find(z, [&"DRUM"])
		AudioDirector.emit_sound(AudioDirector.def_peck_drum, (gate as Node2D).global_position)
		await get_tree().process_frame
		if not (gate as PuzzleNode).is_open():
			fails.append("P1")
	)

	await _zone_test("z2_moss", func(z: Node) -> void:
		for n in get_tree().get_nodes_in_group("puzzle"):
			var pz := n as PuzzleNode
			if pz.def.accept.size() == 1:
				var d := _def_for(pz.def.accept[0])
				if d:
					AudioDirector.emit_sound(d, pz.global_position)
		await get_tree().process_frame
		var gate := _find(z, [])
		if not (gate as PuzzleNode).is_open():
			fails.append("P2")
	)

	await _zone_test("z3_hollow", func(z: Node) -> void:
		var wood := _find(z, [&"DRUM"])
		AudioDirector.emit_sound(AudioDirector.def_peck_drum, (wood as Node2D).global_position, 0.9)
		await get_tree().process_frame
		if not (wood as PuzzleNode).is_open():
			fails.append("P3")
		var stone := _find(z, [&"DRUM", &"CHIRP"])
		AudioDirector.emit_sound(AudioDirector.def_peck_drum, (stone as Node2D).global_position, 0.9)
		await get_tree().create_timer(0.1).timeout
		AudioDirector.emit_sound(AudioDirector.def_chirp_amp, (stone as Node2D).global_position, 0.95)
		await get_tree().process_frame
		if not (stone as PuzzleNode).is_open():
			fails.append("P4")
	)

	await _zone_test("z4_ridge", func(z: Node) -> void:
		var ib: Node = null
		for n in get_tree().get_nodes_in_group("ironbeak"):
			ib = n
		if ib == null:
			fails.append("P6_no_ironbeak")
		else:
			AudioDirector.emit_sound(AudioDirector.def_magpie, (ib as Node2D).global_position)
			await get_tree().process_frame
			if not ib.get("_fled"):
				fails.append("P6")
	)

	await _zone_test("z5_ford", func(z: Node) -> void:
		var stone := _find(z, [&"DRUM", &"WATER", &"METAL"])
		var p := (stone as Node2D).global_position
		AudioDirector.emit_sound(AudioDirector.def_peck_drum, p)
		await get_tree().create_timer(0.2).timeout
		AudioDirector.emit_sound(AudioDirector.def_peck_water, p)
		await get_tree().create_timer(0.2).timeout
		AudioDirector.emit_sound(AudioDirector.def_peck_metal, p)
		await get_tree().process_frame
		if not (stone as PuzzleNode).is_open():
			fails.append("P7")
	)

	if fails.is_empty():
		print("INTEGRATION OK")
	else:
		print("INTEGRATION FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)

func _zone_test(id: String, body: Callable) -> void:
	var scene: PackedScene = load("res://scenes/zones/%s.tscn" % id)
	var z: Node = scene.instantiate()
	get_tree().root.add_child(z)
	await get_tree().process_frame
	await body.call(z)
	z.queue_free()
	await get_tree().process_frame

func _find(z: Node, accept: Array) -> Node:
	for n in get_tree().get_nodes_in_group("puzzle"):
		var pz := n as PuzzleNode
		if pz.def.accept == accept:
			return n
	return null

func _def_for(p: StringName) -> SoundSourceDef:
	match String(p):
		"DRUM": return AudioDirector.def_peck_drum
		"CHIRP": return AudioDirector.def_chirp
		"WATER": return AudioDirector.def_peck_water
		"METAL": return AudioDirector.def_peck_metal
		_: return null
