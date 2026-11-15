extends Zone
## Z3 空树洞：拾得电喇叭 + P3 远程鼓（录 DRUM 回放开木闸）+ P4 双声叠合（DRUM+CHIRP 开石门）。

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(240, 600)
	add_label(Vector2(530, 70), "Z3 空树洞", 26)

	# 电喇叭（拾取）
	var meg := MegaphoneItem.new()
	meg.position = Vector2(300, 560)
	add_child(meg)

	# 可录声源：空心木柱（DRUM）+ 洞内滴水（氛围）
	add_prop(Vector2(520, 520), AudioDirector.def_peck_drum, "空心木柱", Color("#A9835B"), Vector2(44, 44), false, &"prop_hollow_wood")
	add_source(Vector2(1000, 640), AudioDirector.def_amb_cave)

	# 木闸 A（整宽横向，挡下层→中层；录 DRUM 回放打开）
	var d1 := PuzzleNodeDef.new()
	d1.id = &"gate_wood_open"
	d1.accept = [&"DRUM"]
	d1.min_intensity = 0.55
	d1.listen_radius = 260.0
	d1.one_shot = true
	d1.riddle = "它要更响的鼓声"
	add_puzzle(Vector2(640, 420), d1, Color("#A9835B"), true, Vector2(1200, 60), "木闸", &"prop_wood_gate")

	# 石门 B（整宽横向，挡中层→顶层出口；DRUM+CHIRP 0.8s 内）
	var d2 := PuzzleNodeDef.new()
	d2.id = &"gate_stone_open"
	d2.accept = [&"DRUM", &"CHIRP"]
	d2.min_intensity = 0.50
	d2.listen_radius = 200.0
	d2.window_s = 0.8
	d2.one_shot = true
	d2.riddle = "鼓声与鸣叫要一起"
	add_puzzle(Vector2(640, 140), d2, Color("#7E8C93"), true, Vector2(1200, 80), "石门", &"prop_stone_door")

	add_exit(Vector2(640, 60), Vector2(100, 30), &"z4")
