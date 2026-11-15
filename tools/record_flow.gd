extends Node
## 录音回归：不敲木录不到木声；敲过之后能录到 DRUM，并能开 Z3 木闸。

func _ready() -> void:
	call_deferred("_run")

func _wait(t: float) -> void:
	await get_tree().create_timer(t).timeout

func _run() -> void:
	var fails: Array = []
	var zone: Node = load("res://scenes/zones/z3_hollow.tscn").instantiate()
	get_tree().root.add_child(zone)
	var player: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(player)
	player.global_position = Vector2(520, 560)
	AudioDirector.set_listener(player)
	GameState.equip_megaphone(true)
	await get_tree().process_frame

	# 1) 没敲过木头：录不到
	AudioDirector.start_recording(0)
	await _wait(0.25)
	var slot0 = AudioDirector.stop_recording()
	print("[REC] 未敲击 -> print=%s" % str(slot0.print_name if slot0 else "null"))
	if slot0 != null and not slot0.is_empty():
		fails.append("recorded_without_peck")

	# 2) 敲响空心木柱
	var wood: Node = null
	for n in get_tree().get_nodes_in_group("interactable"):
		if n is Prop and (n as Prop).art_id == &"prop_hollow_wood":
			wood = n
	if wood == null:
		fails.append("no_wood")
	else:
		wood.interact(player)
		await get_tree().process_frame
		AudioDirector.start_recording(1)
		await _wait(0.25)
		var slot1 = AudioDirector.stop_recording()
		print("[REC] 敲击后 -> print=%s q=%.2f" % [str(slot1.print_name if slot1 else "null"), slot1.quality if slot1 else 0.0])
		if slot1 == null or slot1.print_name != &"DRUM":
			fails.append("peck_not_recorded")
		elif slot1.quality < 0.5:
			fails.append("quality_low")

	# 3) 用录到的 DRUM 开木闸
	var gate: Node = null
	for n in get_tree().get_nodes_in_group("puzzle"):
		if (n as PuzzleNode).def.accept == [&"DRUM"]:
			gate = n
	if gate != null:
		player.global_position = Vector2(640, 460)
		await get_tree().process_frame
		AudioDirector.play_slot(1, player.global_position)
		await _wait(0.2)
		print("[REC] 木闸 open=%s" % gate.is_open())
		if not gate.is_open():
			fails.append("gate_not_open")

	if fails.is_empty():
		print("RECORD OK")
	else:
		print("RECORD FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
