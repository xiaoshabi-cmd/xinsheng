extends Node
func _ready() -> void:
	call_deferred("_run")
func _run() -> void:
	get_tree().root.add_child(load("res://scenes/zones/z2_moss.tscn").instantiate())
	var p: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(p)
	p.global_position = Vector2(430, 560)
	GameState.player = p
	await get_tree().create_timer(0.6).timeout
	print("[AMB] World bus db=%.1f" % AudioServer.get_bus_volume_db(AudioServer.get_bus_index("World")))
	for n in get_tree().get_nodes_in_group("sound_source"):
		var pl: AudioStreamPlayer = n.get("_player")
		if pl == null:
			print("[AMB] %s no player" % n.def.id)
			continue
		var st = pl.stream
		print("[AMB] %s playing=%s vol=%.1f stream=%s loop=%s d=%.0f" % [
			n.def.id, pl.playing, pl.volume_db, st.get_class(),
			str(st.loop_mode) if st is AudioStreamWAV else "n/a",
			n.global_position.distance_to(p.global_position)])
	# 再手动 play 一次，看是否是 _ready 里 play 时机的问题
	for n in get_tree().get_nodes_in_group("sound_source"):
		var pl: AudioStreamPlayer = n.get("_player")
		if pl != null:
			pl.play()
	await get_tree().create_timer(0.3).timeout
	for n in get_tree().get_nodes_in_group("sound_source"):
		var pl: AudioStreamPlayer = n.get("_player")
		if pl != null:
			print("[AMB] retry %s playing=%s pos=%.2f len=%.2f" % [
				n.def.id, pl.playing, pl.get_playback_position(), pl.stream.get_length() if pl.stream else 0.0])
	get_tree().quit()
