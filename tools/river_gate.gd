extends Node
## 回归：Z5 河不可涉水、开桥后可过；出口与门都用图片接口（非纯色块）。

func _ready() -> void:
	call_deferred("_run")

func _walk_right(sec: float) -> void:
	Input.action_press("move_right")
	await get_tree().create_timer(sec).timeout
	Input.action_release("move_right")
	await get_tree().process_frame

func _run() -> void:
	var fails: Array = []
	var zone: Node = load("res://scenes/zones/z5_ford.tscn").instantiate()
	get_tree().root.add_child(zone)
	var p: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(p)
	GameState.player = p
	AudioDirector.set_listener(p)
	await get_tree().process_frame

	# 1) 桥未生成：撞河停下
	p.global_position = Vector2(1000, 360)
	await _walk_right(1.3)
	var x_blocked := p.global_position.x
	print("[RIVER] 未开桥 x=%.0f" % x_blocked)
	if x_blocked > 1085.0:
		fails.append("river_not_blocking")

	# 2) 三声合鸣开桥
	var stone: Node = null
	for n in get_tree().get_nodes_in_group("puzzle"):
		if (n as PuzzleNode).def.accept.size() == 3:
			stone = n
	var pos := (stone as Node2D).global_position
	AudioDirector.emit_sound(AudioDirector.def_peck_drum, pos)
	await get_tree().create_timer(0.15).timeout
	AudioDirector.emit_sound(AudioDirector.def_peck_water, pos)
	await get_tree().create_timer(0.15).timeout
	AudioDirector.emit_sound(AudioDirector.def_peck_metal, pos)
	await get_tree().create_timer(0.6).timeout
	print("[RIVER] 渡口石 open=%s" % stone.is_open())
	if not stone.is_open():
		fails.append("stone_not_open")

	# 3) 过桥
	p.global_position = Vector2(1000, 360)
	await _walk_right(1.6)
	var x_cross := p.global_position.x
	print("[RIVER] 开桥后 x=%.0f" % x_cross)
	if x_cross < 1120.0:
		fails.append("cannot_cross")

	# 4) 图片接口：出口与门都是贴图，不是纯色块
	var exit_vis: Sprite2D = null
	for n in zone.get_children():
		if n is Area2D:
			exit_vis = n.get_node_or_null("Visual")
	if exit_vis == null or exit_vis.texture == null or not exit_vis.texture.resource_path.ends_with("prop_exit.png"):
		fails.append("exit_no_art")

	var z1: Node = load("res://scenes/zones/z1_slope.tscn").instantiate()
	get_tree().root.add_child(z1)
	await get_tree().process_frame
	var gate_art := ""
	for n in get_tree().get_nodes_in_group("puzzle"):
		var pz := n as PuzzleNode
		if pz.barrier and pz._visual != null and pz._visual.texture != null:
			gate_art = pz._visual.texture.resource_path
			break
	print("[RIVER] 门贴图=%s" % gate_art)
	if not gate_art.contains("prop_"):
		fails.append("gate_no_art")

	if fails.is_empty():
		print("RIVER OK")
	else:
		print("RIVER FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
