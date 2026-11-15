extends CanvasLayer
## 槽位选择器：3 槽全满时，让玩家选择「新录音覆盖哪一格」。
## 打开时锁定玩家操作，1/2/3 选择，Esc 取消。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

var _on_pick: Callable = Callable()
var _font: FontFile
var _cards: Array[PanelContainer] = []
var _slot_labels: Array[Label] = []
var _panel: PanelContainer

func _ready() -> void:
	layer = 45
	process_mode = Node.PROCESS_MODE_ALWAYS
	_font = load(FONT_PATH)

	var dim := ColorRect.new()
	dim.color = Color(0, 0, 0, 0.55)
	dim.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(dim)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	_panel = PanelContainer.new()
	center.add_child(_panel)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 14)
	_panel.add_child(v)

	var title := _mk_label("槽位已满 · 选择要覆盖的录音", 22, Color("#E8F1EC"))
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(title)

	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 12)
	v.add_child(row)
	for i in 3:
		var card := PanelContainer.new()
		card.custom_minimum_size = Vector2(160, 92)
		row.add_child(card)
		var cv := VBoxContainer.new()
		cv.add_theme_constant_override("separation", 6)
		card.add_child(cv)
		var key := _mk_label("%d" % (i + 1), 20, Color("#F2C14E"))
		key.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		cv.add_child(key)
		var info := _mk_label("空", 15, Color("#9FB3AC"))
		info.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		cv.add_child(info)
		_cards.append(card)
		_slot_labels.append(info)

	var hint := _mk_label("按 1 / 2 / 3 覆盖对应槽位 · Esc 取消", 13, Color("#8A9A94"))
	hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(hint)

	visible = false

func _mk_label(text: String, size: int, color: Color) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	if _font:
		l.add_theme_font_override("font", _font)
	return l

func open(on_pick: Callable) -> void:
	_on_pick = on_pick
	_refresh()
	visible = true
	GameState.in_ui = true

func _refresh() -> void:
	for i in 3:
		var s: RecordingSlot = GameState.get_slot(i)
		if s == null or s.is_empty():
			_slot_labels[i].text = "空"
			_slot_labels[i].add_theme_color_override("font_color", Color("#8A9A94"))
		else:
			_slot_labels[i].text = "%s %s %d%%" % [_cn(s.print_name), s.quality_label(), int(s.quality * 100)]
			_slot_labels[i].add_theme_color_override("font_color", Color("#E8F1EC"))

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

func _unhandled_input(event: InputEvent) -> void:
	if not visible:
		return
	if event.is_action_pressed("slot_1"):
		_pick(0)
	elif event.is_action_pressed("slot_2"):
		_pick(1)
	elif event.is_action_pressed("slot_3"):
		_pick(2)
	elif event.is_action_pressed("pause"):
		_close()
	get_viewport().set_input_as_handled()

func _pick(index: int) -> void:
	# 先取出回调：_close() 会清空 _on_pick
	var cb := _on_pick
	_close()
	if cb.is_valid():
		cb.call(index)

func _close() -> void:
	visible = false
	GameState.in_ui = false
	_on_pick = Callable()
