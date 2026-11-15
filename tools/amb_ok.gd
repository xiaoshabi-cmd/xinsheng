extends Node
## 断言：环境声源都在循环、且房间中段有可听音量（headless 听不到，但能校验混音参数）。

func _ready() -> void:
	call_deferred("_run")

func _run() -> void:
	var fails: Array = []
	var zone: Node = load("res://scenes/zones/z5_ford.tscn").instantiate()
	get_tree().root.add_child(zone)
	var p: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(p)
	GameState.player = p
	AudioDirector.set_listener(p)
	await get_tree().process_frame

	var sources := get_tree().get_nodes_in_group("sound_source")
	if sources.is_empty():
		fails.append("no_sources")
	for n in sources:
		var pl: AudioStreamPlayer = n.get("_player")
		if pl == null:
			fails.append("no_player:" + str(n.def.id))
			continue
		if not (pl.stream is AudioStreamWAV) or (pl.stream as AudioStreamWAV).loop_mode != AudioStreamWAV.LOOP_FORWARD:
			fails.append("not_loop:" + str(n.def.id))
		var r: float = n.def.play_radius if n.def.play_radius > 0.0 else n.def.radius
		p.global_position = (n as Node2D).global_position + Vector2(r * 0.5, 0)
		await get_tree().process_frame
		await get_tree().process_frame
		print("[AMB2] %s play_r=%.0f vol@half=%.1f dB" % [n.def.id, r, pl.volume_db])
		if pl.volume_db < -30.0:
			fails.append("too_quiet:" + str(n.def.id))
	# World 总线不应被意外压到静音
	var wdb := AudioServer.get_bus_volume_db(AudioServer.get_bus_index("World"))
	if wdb < -40.0:
		fails.append("world_bus_muted")
	if fails.is_empty():
		print("AMB OK")
	else:
		print("AMB FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
