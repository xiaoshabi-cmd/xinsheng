extends CanvasLayer
## HUD（S9）：区域名 / 交互提示 / 电喇叭 3 槽 / 操作提示 / 录音指示。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

var _font: FontFile
var _zone_label: Label
var _interact_label: Label
var _record_label: Label
var _slot_labels: Array[Label] = []

func _ready() -> void:
	layer = 10
	_font = load(FONT_PATH)
	_zone_label = _mk(Vector2(16, 12), "", 22, Color("#E8F1EC"))
	_interact_label = _mk(Vector2(1280 - 16, 12), "", 16, Color("#F2C14E"))
	_interact_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_record_label = _mk(Vector2(16, 46), "", 14, Color("#6FD3A8"))
	for i in 3:
		_slot_labels.append(_mk(Vector2(16, 720 - 120 + i * 24), "", 14, Color("#E8F1EC")))
	_mk(Vector2(16, 720 - 34), "J 鸣叫 · K 啄击 · L 录音 · 1/2/3 播放 · M 地图 · Esc 暂停", 13, Color("#9FB3AC"))

	EventBus.state_changed.connect(_on_state)
	EventBus.slot_changed.connect(func(_i: int, _s: RecordingSlot) -> void: _refresh_slots())
	EventBus.recording_started.connect(func(i: int) -> void: _record_label.text = "● 录音中 → %d 号槽" % (i + 1))
	EventBus.recording_finished.connect(func(_i: int, _s: RecordingSlot) -> void: _record_label.text = "")
	EventBus.megaphone_equipped.connect(func(_on: bool) -> void: _refresh_slots())

func _mk(pos: Vector2, text: String, size: int, color: Color) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	if _font:
		l.add_theme_font_override("font", _font)
	l.position = pos
	add_child(l)
	return l

func _process(_delta: float) -> void:
	var p: Node = GameState.player
	if p != null and p.has_method("get_interact_label"):
		var t: String = p.get_interact_label()
		_interact_label.text = ("K：%s" % t) if t != "" else ""
	_refresh_slots()

func _on_state(key: StringName, value: Variant) -> void:
	if key == &"zone_name":
		_zone_label.text = str(value)

func _refresh_slots() -> void:
	for i in 3:
		var s: RecordingSlot = GameState.get_slot(i)
		if s == null or s.is_empty():
			_slot_labels[i].text = "%d：空" % (i + 1)
		else:
			_slot_labels[i].text = "%d：%s %s %d%%" % [i + 1, _cn(s.print_name), s.quality_label(), int(s.quality * 100)]

func _cn(p: StringName) -> String:
	match String(p):
		"DRUM": return "木"
		"CHIRP": return "鸣"
		"WATER": return "水"
		"METAL": return "铁"
		"MAGPIE": return "鹊"
		"CLICK": return "石"
		"INSECT": return "虫"
		_: return String(p)
