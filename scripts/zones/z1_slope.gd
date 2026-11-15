extends Zone
## Z1 断羽坡：教学（移动/鸣叫/啄击）+ P1 藤蔓之门。

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(160, 600)
	show_zone_title("Z1 断羽坡")
	add_label(Vector2(120, 120), "WASD 移动 · J 鸣叫 · K 啄击", 15, Color("#9FB3AC"))

	# 森林底噪：虫鸣在整张图都能听到（play_radius 1000），但不影响录音 Q
	add_source(Vector2(640, 360), AudioDirector.def_amb_insects)

	# 三个树桩（两个实心诱饵 + 一个空心）
	add_prop(Vector2(420, 420), AudioDirector.def_peck_click, "实心树桩", Color("#6E6255"), Vector2(48, 48), false, &"prop_stump_solid")
	add_prop(Vector2(760, 360), AudioDirector.def_peck_click, "实心树桩", Color("#6E6255"), Vector2(48, 48), false, &"prop_stump_solid")
	var hollow := add_prop(Vector2(1000, 430), AudioDirector.def_peck_drum, "空心树桩", Color("#A9835B"), Vector2(48, 48), false, &"prop_stump_hollow")
	# 空心桩画一个孔
	var hole := Placeholders.sprite(Color("#0E1412"), Vector2(14, 14), true)
	hole.position = Vector2(0, 0)
	hollow.add_child(hole)

	# 藤蔓门（整宽竖向阻挡，只认 DRUM）
	var d := PuzzleNodeDef.new()
	d.id = &"gate_vine_open"
	d.accept = [&"DRUM"]
	d.min_intensity = 0.40
	d.listen_radius = 320.0
	d.one_shot = true
	d.riddle = "它要更闷的声音"
	add_puzzle(Vector2(1160, 360), d, Color("#3E5B47"), true, Vector2(60, 640), "藤蔓门", &"prop_vine_gate")

	add_exit(Vector2(1225, 620), Vector2(40, 100), &"z2")

	# 开场对话（每局一次）
	if not GameState.has_flag(&"intro_shown"):
		GameState.set_flag(&"intro_shown")
		var t := get_tree().create_timer(0.9)
		t.timeout.connect(func() -> void:
			EventBus.dialogue_requested.emit([
				["铁喙", "跑调。"],
				["啾", "……疼。"],
				["啾", "……那是什么声音。"],
			])
		)
