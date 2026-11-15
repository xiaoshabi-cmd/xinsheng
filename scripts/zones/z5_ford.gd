extends Zone
## Z5 声纹渡口：P7 三声合鸣（录 3 种声纹，2.5s 内各播一次）+ P8 借声渡河（藤桥 12s）。
## 右侧是回声河：平时不可通行，藤桥生成后才能过河。

const RIVER_X := 1160.0
const RIVER_W := 160.0
const BRIDGE_Y := 360.0
const GAP_H := 64.0

var ferry_stone: PuzzleNode
var bridge: Sprite2D
var exit_area: Area2D
var _gap_body: StaticBody2D
var _gap_shape: CollisionShape2D
var _was_bridge_open := false

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(160, 600)
	show_zone_title("Z5 声纹渡口")
	add_label(Vector2(120, 120), "录三种声音，回渡口石依次播放", 15, Color("#9FB3AC"))

	# 空心木：必须敲响才能录（P7 的木声来源）
	add_prop(Vector2(300, 200), AudioDirector.def_peck_drum, "空心木", Color("#A9835B"), Vector2(44, 44), false, &"prop_hollow_wood")
	# 溪流 / 废铁皮：都在近岸（河左侧），靠近即可录
	add_source(Vector2(1010, 210), AudioDirector.def_amb_water)
	add_source(Vector2(960, 620), AudioDirector.def_amb_metal)

	_build_river()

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

	# 藤桥（横跨河面，开启时升起）
	bridge = Art.sprite_fit(&"prop_bridge", "props", Color("#A9835B"), Vector2(700, 48))
	bridge.position = Vector2(890, BRIDGE_Y)
	bridge.visible = false
	bridge.modulate.a = 0.0
	add_child(bridge)

	# 出口（过河后才可用）
	exit_area = add_exit(Vector2(1240, BRIDGE_Y), Vector2(30, 80), &"z6")
	exit_area.monitoring = false
	var vis := exit_area.get_node_or_null("Visual")
	if vis != null:
		vis.visible = false

func _build_river() -> void:
	# 河面：直接用 env_river 美术，等比缩放到河道宽度
	var water := Art.sprite_fit(&"env_river", "env", Color("#16283A"), Vector2(RIVER_W, 640))
	water.position = Vector2(RIVER_X, 360)
	water.z_index = -1
	add_child(water)
	# 两岸湿土边
	for x in [RIVER_X - RIVER_W * 0.5, RIVER_X + RIVER_W * 0.5]:
		var edge := Placeholders.sprite(Color("#1B2A24"), Vector2(10, 640))
		edge.position = Vector2(x, 360)
		edge.z_index = -1
		add_child(edge)
	# 碰撞：桥口之外整段河都不可通行
	var top_h := (BRIDGE_Y - GAP_H * 0.5) - 40.0
	var bot_top := BRIDGE_Y + GAP_H * 0.5
	_wall_at(Vector2(RIVER_X, 40.0 + top_h * 0.5), Vector2(RIVER_W, top_h))
	_wall_at(Vector2(RIVER_X, bot_top + (680.0 - bot_top) * 0.5), Vector2(RIVER_W, 680.0 - bot_top))
	# 桥口在桥生成前也是堵住的
	_gap_body = _wall_at(Vector2(RIVER_X, BRIDGE_Y), Vector2(RIVER_W, GAP_H))
	_gap_shape = _gap_body.get_child(0) as CollisionShape2D

func _wall_at(center: Vector2, size: Vector2) -> StaticBody2D:
	var b := StaticBody2D.new()
	var cs := CollisionShape2D.new()
	var s := RectangleShape2D.new()
	s.size = size
	cs.shape = s
	b.add_child(cs)
	b.position = center
	add_child(b)
	return b

func _process(_delta: float) -> void:
	var open := ferry_stone != null and ferry_stone.is_open()
	if open and not _was_bridge_open:
		AudioDirector.play_cue_at(&"sfx_bridge_grow", bridge.global_position, 700.0, -4.0)
		_show_bridge(true)
	elif not open and _was_bridge_open:
		_show_bridge(false)
	_was_bridge_open = open
	if _gap_shape != null:
		# StaticBody2D 没有 disabled 属性，必须切 CollisionShape2D
		_gap_shape.set_deferred("disabled", open)
	if exit_area != null:
		exit_area.monitoring = open
		var vis := exit_area.get_node_or_null("Visual")
		if vis != null:
			vis.visible = open

func _show_bridge(on: bool) -> void:
	if bridge == null:
		return
	var t := create_tween().set_parallel(true)
	if on:
		bridge.visible = true
		bridge.position = Vector2(890, BRIDGE_Y + 16)
		t.tween_property(bridge, "modulate:a", 1.0, 0.35)
		t.tween_property(bridge, "position:y", BRIDGE_Y, 0.35).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	else:
		t.tween_property(bridge, "modulate:a", 0.0, 0.3)
		t.chain().tween_callback(func() -> void: bridge.visible = false)
