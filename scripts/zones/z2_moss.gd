extends Zone
## Z2 苔藓谷：P2 三花齐放（CHIRP + DRUM + WATER，8s 窗口）。

var flower_yellow: PuzzleNode
var flower_brown: PuzzleNode
var flower_blue: PuzzleNode
var root_gate: PuzzleNode

func _setup() -> void:
	get_node("Spawns/spawn").position = Vector2(160, 600)
	add_label(Vector2(530, 70), "Z2 苔藓谷", 26)

	# 三朵回声花（单声纹，绽放 8s 自动闭合）
	flower_yellow = add_puzzle(Vector2(240, 340), _flower_def(&"CHIRP", 0.30), Color("#F2C14E"), false, Vector2(96, 128), "", &"prop_echo_flower")
	flower_brown = add_puzzle(Vector2(600, 240), _flower_def(&"DRUM", 0.40), Color("#A9835B"), false, Vector2(96, 128), "", &"prop_echo_flower")
	flower_blue = add_puzzle(Vector2(640, 600), _flower_def(&"WATER", 0.40), Color("#6FA8DC"), false, Vector2(96, 128), "", &"prop_echo_flower")

	# 声源：空心木（DRUM）+ 水洼（WATER）
	add_prop(Vector2(560, 200), AudioDirector.def_peck_drum, "空心木", Color("#A9835B"), Vector2(44, 44), false, &"prop_hollow_wood")
	add_prop(Vector2(720, 640), AudioDirector.def_peck_water, "水洼", Color("#6FA8DC"), Vector2(80, 48), false, &"prop_water_puddle")
	add_source(Vector2(430, 560), AudioDirector.def_amb_insects)

	# 树根门（三花同放时打开）
	var d := PuzzleNodeDef.new()
	d.id = &"gate_root_open"
	d.one_shot = true
	root_gate = add_puzzle(Vector2(1160, 360), d, Color("#3E5B47"), true, Vector2(60, 640), "树根门", &"prop_root_gate")

	add_exit(Vector2(1225, 620), Vector2(40, 100), &"z3")

func _flower_def(p: StringName, min_i: float) -> PuzzleNodeDef:
	var d := PuzzleNodeDef.new()
	d.accept = [p]
	d.min_intensity = min_i
	d.listen_radius = 240.0
	d.one_shot = false
	d.hold_s = 8.0
	return d

func _process(_delta: float) -> void:
	if root_gate == null or root_gate.is_open():
		return
	if flower_yellow.is_open() and flower_brown.is_open() and flower_blue.is_open():
		root_gate.force_open()
