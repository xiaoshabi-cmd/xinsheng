extends Node
func _ready() -> void:
	call_deferred("_run")
func _run() -> void:
	var fails := []
	GameState.equip_megaphone(true)
	if not AudioDirector.start_recording(0):
		fails.append("start")
	await get_tree().create_timer(0.3).timeout
	var slot := AudioDirector.stop_recording()
	if slot == null:
		fails.append("stop_null")
	# 手动造一个槽，验证回放不崩
	var s := RecordingSlot.new()
	s.print_name = &"DRUM"
	s.quality = 0.9
	s.stream = load("res://resources/audio/sfx/sfx_drum_peck.wav")
	s.label = "空心木"
	GameState.set_slot(1, s)
	AudioDirector.play_slot(1, Vector2.ZERO)
	await get_tree().process_frame
	print("RECORD OK" if fails.is_empty() else "RECORD FAIL:" + str(fails))
	get_tree().quit(0 if fails.is_empty() else 1)
