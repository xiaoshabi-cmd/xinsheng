extends Zone
## Z4 枯木岭：P5 惊鸦（哨鸦被扩音惊飞）+ P6 残响（录喜鹊之歌逼退铁喙）。

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(140, 600)
	add_label(Vector2(520, 70), "Z4 枯木岭", 26)
	add_label(Vector2(120, 120), "录下喜鹊之歌，播放给铁喙", 15, Color("#9FB3AC"))

	# 喜鹊残响（可录 MAGPIE）
	add_source(Vector2(740, 620), AudioDirector.def_magpie)

	# 哨鸦 ×2（扩音惊飞）
	var c1 := CrowSentry.new()
	c1.position = Vector2(500, 200)
	add_child(c1)
	var c2 := CrowSentry.new()
	c2.position = Vector2(800, 160)
	add_child(c2)

	# 铁喙（整宽竖向阻挡，MAGPIE 逼退）
	var ib := Ironbeak.new()
	ib.spawn_pos = Vector2(140, 600)
	ib.position = Vector2(1100, 360)
	add_child(ib)

	add_exit(Vector2(1230, 300), Vector2(30, 100), &"z5")
