class_name Zone
extends Node2D
## 房间基类：边界墙、背景、出生点、出口、声源/物件/机关的搭建助手。

const WALL := Color("#2E423B")
const BG := Color("#0E1412")
const FLOOR := Color("#16211E")

@export var zone_id: StringName = &""
@export var display_name: String = ""

func _ready() -> void:
	add_to_group("zone")
	_build_background()
	_build_boundaries()
	var spawns := Node2D.new()
	spawns.name = "Spawns"
	add_child(spawns)
	add_spawn("spawn", Vector2(160, 600))
	_setup()
	EventBus.state_changed.emit(&"zone_name", display_name)

## 子类重写：摆放物件/机关/声源
func _setup() -> void:
	pass

func _build_background() -> void:
	var bg := Art.sprite(&"env_floor", "env", FLOOR, Vector2(1200, 640))
	bg.position = Vector2(640, 360)
	add_child(bg)
	var rim := Placeholders.sprite(BG, Vector2(1280, 720))
	rim.position = Vector2(640, 360)
	rim.z_index = -2
	add_child(rim)
	bg.z_index = -1

func _build_boundaries() -> void:
	_wall(Vector2(640, 36), Vector2(1200, 8))   # 顶
	_wall(Vector2(640, 684), Vector2(1200, 8))  # 底
	_wall(Vector2(36, 360), Vector2(8, 640))    # 左
	_wall(Vector2(1244, 360), Vector2(8, 640))  # 右

func _wall(center: Vector2, size: Vector2) -> void:
	var b := StaticBody2D.new()
	var cs := CollisionShape2D.new()
	var s := RectangleShape2D.new()
	s.size = size
	cs.shape = s
	b.add_child(cs)
	b.position = center
	var vis := Art.sprite(&"env_wall", "env", WALL, size)
	vis.z_index = 5
	b.add_child(vis)
	add_child(b)

func add_spawn(name: String, pos: Vector2) -> void:
	var m := Marker2D.new()
	m.name = name
	m.position = pos
	get_node("Spawns").add_child(m)

func add_exit(pos: Vector2, size: Vector2, target: StringName, spawn: StringName = &"spawn",
		art_id: StringName = &"prop_exit") -> Area2D:
	var a := Area2D.new()
	a.name = "Exit"
	var cs := CollisionShape2D.new()
	var s := RectangleShape2D.new()
	s.size = size
	cs.shape = s
	a.add_child(cs)
	a.position = pos
	a.body_entered.connect(func(b: Node2D) -> void:
		if b != GameState.player:
			return
		if (b as Node2D).global_position.distance_to(a.global_position) > maxf(size.x, size.y):
			return
		SceneRouter.goto_zone(target, spawn)
	)
	add_child(a)
	# 出口视觉：图片接口（默认 prop_exit），等比缩放到出口尺寸 + 呼吸提示
	var vis := Art.sprite_fit(art_id, "props", Color("#6FA8DC"), size)
	vis.name = "Visual"
	vis.z_index = -1
	a.add_child(vis)
	var pulse := vis.create_tween().set_loops()
	pulse.tween_property(vis, "modulate:a", 0.55, 1.0).set_trans(Tween.TRANS_SINE)
	pulse.tween_property(vis, "modulate:a", 1.0, 1.0).set_trans(Tween.TRANS_SINE)
	return a

func add_prop(pos: Vector2, def: SoundSourceDef, label: String, color: Color,
		size := Vector2(48, 48), circle := false, art_id: StringName = &"") -> Prop:
	var p := Prop.new()
	p.def = def
	p.label = label
	p.color = color
	p.size = size
	p.circle = circle
	p.art_id = art_id
	p.position = pos
	add_child(p)
	return p

func add_source(pos: Vector2, def: SoundSourceDef) -> SoundSource:
	var s := SoundSource.new()
	s.def = def
	s.position = pos
	add_child(s)
	return s

func add_puzzle(pos: Vector2, def: PuzzleNodeDef, color: Color, barrier := false,
		bsize := Vector2(96, 128), label := "", art_id: StringName = &"") -> PuzzleNode:
	var pz := PuzzleNode.new()
	pz.def = def
	pz.color = color
	pz.barrier = barrier
	pz.barrier_size = bsize
	pz.label = label
	pz.art_id = art_id
	pz.position = pos
	add_child(pz)
	return pz

## 关卡标题：进入时浮现，停留片刻后淡出（不留在画面上）
func show_zone_title(text: String) -> void:
	if text == "":
		return
	var l := Label.new()
	l.text = text
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.add_theme_font_size_override("font_size", 34)
	l.add_theme_color_override("font_color", Color("#E8F1EC"))
	var f: Font = load("res://resources/fonts/ui_sc.otf")
	if f:
		l.add_theme_font_override("font", f)
	l.position = Vector2(0, 74)
	l.size = Vector2(1280, 48)
	l.modulate.a = 0.0
	l.z_index = 50
	add_child(l)
	var t := create_tween()
	t.tween_property(l, "modulate:a", 1.0, 0.6)
	t.tween_interval(1.8)
	t.tween_property(l, "modulate:a", 0.0, 0.9)
	t.tween_callback(l.queue_free)

func add_label(pos: Vector2, text: String, size := 18, color := Color("#E8F1EC")) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	var f: Font = load("res://resources/fonts/ui_sc.otf")
	if f:
		l.add_theme_font_override("font", f)
	l.position = pos
	add_child(l)
	return l

## 占位字体设置（Godot 默认字体不含 CJK，需手动指定子集字体）
func _apply_cjk_font(control: Control) -> void:
	var f: FontFile = load("res://resources/fonts/ui_sc.otf")
	if f:
		control.add_theme_font_override("font", f)
