extends Zone
## Z5 声纹渡口：P7 三声合鸣（录 3 种声纹，2.5s 内各播一次）+ P8 借声渡河（藤桥 12s）。

var ferry_stone: PuzzleNode
var bridge: Sprite2D
var exit_area: Area2D
var _was_bridge_open := false

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(160, 600)
	add_label(Vector2(520, 70), "Z5 声纹渡口", 26)
	add_label(Vector2(120, 120), "录三种声音，回渡口石依次播放", 15, Color("#9FB3AC"))

	# 空心木：必须敲响才能录（P7 的木声来源）
	add_prop(Vector2(300, 200), AudioDirector.def_peck_drum, "空心木", Color("#A9835B"), Vector2(44, 44), false, &"prop_hollow_wood")
	# 溪流 / 废铁皮：自然持续发声，靠近即可录
	add_source(Vector2(1050, 240), AudioDirector.def_amb_water)
	add_source(Vector2(1080, 600), AudioDirector.def_amb_metal)

	# 渡口石（三声纹，2.5s 窗口，开启持续 12s）
	var d := PuzzleNodeDef.new()
	d.id = &"stone_sung"
	d.accept = [&"DRUM", &"WATER", &"METAL"]
	d.min_intensity = 0.50
	d.listen_radius = 200.0
	d.window_s = 2.5
	d.one_shot = false
	d.hold_s = 12.0
	ferry_stone = add_puzzle(Vector2(640, 420), d, Color("#7E8C93"), false, Vector2(96, 128), "", &"prop_ferry_stone")

	# 藤桥视觉（在右侧河面）
	bridge = Art.sprite(&"prop_bridge", "props", Color("#A9835B"), Vector2(700, 48))
	bridge.position = Vector2(890, 360)
	bridge.visible = false
	add_child(bridge)

	# 出口（桥开启时可用）
	exit_area = _make_exit(Vector2(1240, 360), Vector2(30, 80), &"z6")
	exit_area.monitoring = false
	for c in exit_area.get_children():
		if c is Sprite2D:
			c.visible = false

func _make_exit(pos: Vector2, size: Vector2, target: StringName) -> Area2D:
	var a := Area2D.new()
	var cs := CollisionShape2D.new()
	var s := RectangleShape2D.new()
	s.size = size
	cs.shape = s
	a.add_child(cs)
	a.position = pos
	a.body_entered.connect(func(b: Node2D) -> void:
		if b == GameState.player:
			SceneRouter.goto_zone(target, &"spawn")
	)
	add_child(a)
	a.add_child(Placeholders.sprite(Color("#6FA8DC"), size))
	return a

func _process(_delta: float) -> void:
	var open := ferry_stone != null and ferry_stone.is_open()
	if open and not _was_bridge_open and bridge != null:
		AudioDirector.play_cue_at(&"sfx_bridge_grow", bridge.global_position, 700.0, -4.0)
	_was_bridge_open = open
	if bridge != null:
		bridge.visible = open
	if exit_area != null:
		exit_area.monitoring = open
		for c in exit_area.get_children():
			if c is Sprite2D:
				c.visible = open
