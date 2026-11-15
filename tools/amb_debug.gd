extends Node

func _ready() -> void:
	var p := Node2D.new()
	add_child(p)
	GameState.player = p
	AudioDirector.set_listener(p)
	for zid in ["z2_moss", "z5_ford"]:
		var z: Node = load("res://scenes/zones/%s.tscn" % zid).instantiate()
		add_child(z)
		await get_tree().process_frame
		await get_tree().process_frame
		print("=== ", zid, " WorldBus=", AudioServer.get_bus_volume_db(AudioServer.get_bus_index("World")))
		for n in z.get_children():
			if n is SoundSource:
				var def: SoundSourceDef = n.def
				var pl: AudioStreamPlayer = n.get("_player")
				print("source ", def.id, " pos=", n.position, " R=", def.radius, " I=", def.intensity,
					" stream=", def.stream, " loop=", def.loop,
					" playing=", pl.playing if pl else null, " vol=", pl.volume_db if pl else null,
					" len=", def.stream.get_length() if def.stream else null)
		# sample volumes along a path
		for pos in [Vector2(160,600), Vector2(430,560), Vector2(640,420), Vector2(1000,240), Vector2(1080,600), Vector2(740,620)]:
			p.global_position = pos
			await get_tree().process_frame
			var line := "  at %s:" % pos
			for n in z.get_children():
				if n is SoundSource:
					var pl2: AudioStreamPlayer = n.get("_player")
					line += " %s=%.1fdB" % [n.def.id, pl2.volume_db]
			print(line)
		z.queue_free()
		await get_tree().process_frame
	get_tree().quit()
