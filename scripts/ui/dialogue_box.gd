extends CanvasLayer
## 对话气泡（S8）：逐句显示，Space/Enter/K 推进，结束时解锁操作。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

var _lines: Array = []
var _idx := 0
var _panel: PanelContainer
var _speaker: Label
var _text: Label
var _hint: Label

func _ready() -> void:
	layer = 40
	process_mode = Node.PROCESS_MODE_ALWAYS
	_panel = PanelContainer.new()
	_panel.anchor_left = 0.5
	_panel.anchor_right = 0.5
	_panel.anchor_top = 1.0
	_panel.anchor_bottom = 1.0
	_panel.offset_left = -420
	_panel.offset_right = 420
	_panel.offset_top = -190
	_panel.offset_bottom = -40
	add_child(_panel)

	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 6)
	_panel.add_child(v)

	_speaker = Label.new()
	_speaker.add_theme_font_size_override("font_size", 18)
	_speaker.add_theme_color_override("font_color", Color("#6FD3A8"))
	_speaker.add_theme_font_override("font", load(FONT_PATH))
	v.add_child(_speaker)

	_text = Label.new()
	_text.add_theme_font_size_override("font_size", 20)
	_text.add_theme_color_override("font_color", Color("#E8F1EC"))
	_text.add_theme_font_override("font", load(FONT_PATH))
	_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_text.custom_minimum_size = Vector2(800, 0)
	v.add_child(_text)

	_hint = Label.new()
	_hint.text = "Space / Enter 继续"
	_hint.add_theme_font_size_override("font_size", 12)
	_hint.add_theme_color_override("font_color", Color("#8A9A94"))
	_hint.add_theme_font_override("font", load(FONT_PATH))
	_hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	v.add_child(_hint)

	visible = false
	EventBus.dialogue_requested.connect(show_lines)

func show_lines(lines: Array) -> void:
	if lines.is_empty():
		return
	_lines = lines
	_idx = 0
	_show_current()
	visible = true
	GameState.in_dialogue = true

func _show_current() -> void:
	var line: Array = _lines[_idx]
	_speaker.text = str(line[0]) if line[0] != "" else "……"
	_text.text = str(line[1])
	_speaker.visible = str(line[0]) != ""

func _unhandled_input(event: InputEvent) -> void:
	if not visible:
		return
	if event.is_action_pressed("advance") or event.is_action_pressed("peck_pickup"):
		_advance()
		get_viewport().set_input_as_handled()

func _advance() -> void:
	_idx += 1
	if _idx >= _lines.size():
		_hide()
	else:
		_show_current()

func _hide() -> void:
	visible = false
	GameState.in_dialogue = false
