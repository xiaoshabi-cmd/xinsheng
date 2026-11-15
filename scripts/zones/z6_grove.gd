extends Zone
## Z6 对岸鹊林：终章对唱（P9）+ 结局分支。

var _magpie: Node2D
var _judge: DuetJudge
var _started := false

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(160, 520)
	show_zone_title("Z6 对岸鹊林")
	add_label(Vector2(160, 120), "靠近铃，开始对唱", 15, Color("#9FB3AC"))

	# 铃（喜鹊）
	_magpie = Node2D.new()
	_magpie.position = Vector2(860, 240)
	add_child(_magpie)
	_magpie.add_child(Art.sprite(&"actor_ling", "characters", Color("#1D2B27"), Vector2(44, 44), true))
	if not Art.has(&"actor_ling", "characters"):
		var chest := Placeholders.sprite(Color("#E8F1EC"), Vector2(20, 24), true)
		chest.position = Vector2(0, 4)
		_magpie.add_child(chest)
		for i in 3:
			var tail := Placeholders.sprite(Color("#E58A9C"), Vector2(4, 30))
			tail.position = Vector2(-10 + i * 6, 16)
			_magpie.add_child(tail)
	var nm := Label.new()
	nm.text = "铃"
	nm.add_theme_font_size_override("font_size", 14)
	nm.add_theme_color_override("font_color", Color("#E8F1EC"))
	nm.add_theme_font_override("font", load("res://resources/fonts/ui_sc.otf"))
	nm.position = Vector2(-10, -44)
	_magpie.add_child(nm)

	# 幼鸟 ×3
	for pos in [Vector2(760, 300), Vector2(940, 300), Vector2(860, 360)]:
		var h := Node2D.new()
		h.position = pos
		add_child(h)
		h.add_child(Art.sprite(&"actor_hatchling", "characters", Color("#E58A9C"), Vector2(20, 20), true))

	# 过场 CUT_03（每局一次）
	if not GameState.has_flag(&"cut_03_shown"):
		GameState.set_flag(&"cut_03_shown")
		var t := get_tree().create_timer(0.9)
		t.timeout.connect(func() -> void: SceneRouter.play_cutscene(&"cut_03"))

	# 对唱判定
	_judge = DuetJudge.new()
	add_child(_judge)
	_judge.finished.connect(_on_duet_finished)
	var bar := DuetBar.new()
	bar.judge = _judge
	add_child(bar)

func _process(_delta: float) -> void:
	if not _started and GameState.player != null:
		if (GameState.player as Node2D).global_position.distance_to(_magpie.global_position) < 260:
			_started = true
			_judge.start()

func _on_duet_finished(summary: Dictionary) -> void:
	SceneRouter.play_ending(StringName(str(summary["ending"])))
