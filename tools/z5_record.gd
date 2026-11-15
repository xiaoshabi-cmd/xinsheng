extends Node
## Z5 回归：敲木/近水/近铁各录一槽 → 渡口石三声合鸣 → 藤桥开启。

func _ready() -> void:
	call_deferred("_run")

func _wait(t: float) -> void:
	await get_tree().create_timer(t).timeout

func _rec(player: Node2D, pos: Vector2, idx: int) -> String:
	player.global_position = pos
	await get_tree().process_frame
	AudioDirector.start_recording(idx)
	await _wait(0.2)
	var s = AudioDirector.stop_recording()
	print("[Z5] slot%d @%s -> %s q=%.2f" % [idx, str(pos), str(s.print_name if s else "null"), s.quality if s else 0.0])
	return String(s.print_name) if s else ""

func _run() -> void:
	var fails: Array = []
	var zone: Node = load("res://scenes/zones/z5_ford.tscn").instantiate()
	get_tree().root.add_child(zone)
	var player: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(player)
	AudioDirector.set_listener(player)
	GameState.equip_megaphone(true)
	await get_tree().process_frame

	# 木：必须敲
	player.global_position = Vector2(300, 240)
	await get_tree().process_frame
	var wood: Node = null
	for n in get_tree().get_nodes_in_group("interactable"):
		if n is Prop and (n as Prop).art_id == &"prop_hollow_wood":
			wood = n
	if wood == null:
		fails.append("no_wood")
	else:
		wood.interact(player)
		await get_tree().process_frame
	AudioDirector.start_recording(0)
	await _wait(0.2)
	var s0 = AudioDirector.stop_recording()
	if s0 == null or s0.print_name != &"DRUM":
		fails.append("drum")

	var p1 := await _rec(player, Vector2(1000, 260), 1)
	if p1 != "WATER":
		fails.append("water:" + p1)
	var p2 := await _rec(player, Vector2(1040, 620), 2)
	if p2 != "METAL":
		fails.append("metal:" + p2)

	# 三声合鸣
	var stone: Node = null
	for n in get_tree().get_nodes_in_group("puzzle"):
		if (n as PuzzleNode).def.accept.size() == 3:
			stone = n
	player.global_position = Vector2(640, 460)
	await get_tree().process_frame
	AudioDirector.play_slot(0, player.global_position)
	await _wait(0.25)
	AudioDirector.play_slot(1, player.global_position)
	await _wait(0.25)
	AudioDirector.play_slot(2, player.global_position)
	await _wait(0.3)
	print("[Z5] 渡口石 open=%s" % stone.is_open())
	if not stone.is_open():
		fails.append("ferry_stone")

	await _wait(0.2)
	var bridge_ok := false
	for c in zone.get_children():
		if c is Sprite2D and c.visible and (c as Sprite2D).texture and (c as Sprite2D).texture.get_size().x >= 700:
			bridge_ok = true
	print("[Z5] 藤桥可见=%s" % bridge_ok)
	if not bridge_ok:
		fails.append("bridge")

	if fails.is_empty():
		print("Z5 RECORD OK")
	else:
		print("Z5 RECORD FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
