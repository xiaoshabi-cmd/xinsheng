extends CanvasLayer
## 过场播放器：黑屏 + 逐字文本。标题卡/字幕自动前进，对白按键前进，Esc 跳过整段。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"
const CPS := 32.0          # 每秒显示字数
const MAX_W := 960

var _bg: ColorRect
var _speaker: Label
var _body: Label
var _big: Label
var _hint: Label
var _font: FontFile

var _lines: Array = []
var _i := -1
var _typing := false
var _shown := 0.0
var _hold := 0.0
var _auto := false
var _active := false
var _on_done: Callable

func _ready() -> void:
	layer = 60
	process_mode = Node.PROCESS_MODE_ALWAYS
	_font = load(FONT_PATH)

	_bg = ColorRect.new()
	_bg.color = Color(0, 0, 0, 1)
	_bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_bg)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	center.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(center)

	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 18)
	v.custom_minimum_size = Vector2(MAX_W, 0)
	center.add_child(v)

	_big = _mk(44, Color("#E8F1EC"), HORIZONTAL_ALIGNMENT_CENTER)
	_big.visible = false
	v.add_child(_big)

	_speaker = _mk(20, Color("#6FD3A8"), HORIZONTAL_ALIGNMENT_CENTER)
	v.add_child(_speaker)

	_body = _mk(24, Color("#E8F1EC"), HORIZONTAL_ALIGNMENT_CENTER)
	_body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_body.custom_minimum_size = Vector2(MAX_W, 0)
	v.add_child(_body)

	_hint = Label.new()
	_hint.text = "空格 继续   ·   Esc 跳过"
	_hint.add_theme_font_size_override("font_size", 13)
	_hint.add_theme_color_override("font_color", Color("#5A6A64"))
	if _font:
		_hint.add_theme_font_override("font", _font)
	_hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hint.anchor_left = 0.5
	_hint.anchor_right = 0.5
	_hint.anchor_top = 1.0
	_hint.anchor_bottom = 1.0
	_hint.offset_left = -300
	_hint.offset_right = 300
	_hint.offset_top = -56
	_hint.offset_bottom = -24
	add_child(_hint)

	visible = false

func _mk(size: int, color: Color, align: int) -> Label:
	var l := Label.new()
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	if _font:
		l.add_theme_font_override("font", _font)
	l.horizontal_alignment = align
	return l

func play(lines: Array, on_done: Callable = Callable()) -> void:
	if lines.is_empty():
		if on_done.is_valid():
			on_done.call()
		return
	_lines = lines
	_i = -1
	_on_done = on_done
	_active = true
	GameState.in_ui = true
	visible = true
	_hint.visible = true
	_bg.color.a = 0.0
	visible = true
	var t := create_tween()
	t.tween_property(_bg, "color:a", 1.0, 0.45)
	t.tween_callback(_next)

func is_active() -> bool:
	return _active

func _next() -> void:
	_i += 1
	if _i >= _lines.size():
		_finish()
		return
	var e: Dictionary = _lines[_i]
	var kind := String(e.get("k", "line"))
	var text := String(e.get("t", ""))
	if kind == "title" or kind == "card":
		_auto = true
		_hold = float(e.get("hold", 2.0))
		_typing = false
		_speaker.visible = false
		_body.visible = false
		_big.visible = true
		_big.text = text
		_big.add_theme_color_override("font_color",
			Color("#F2C14E") if kind == "title" else Color("#E58A9C"))
		_big.modulate.a = 0.0
		var t := create_tween()
		t.tween_property(_big, "modulate:a", 1.0, 0.35)
	else:
		_auto = false
		_typing = true
		_shown = 0.0
		_big.visible = false
		_speaker.visible = true
		_body.visible = true
		var sp := String(e.get("s", ""))
		_speaker.text = sp
		_speaker.add_theme_color_override("font_color", CutsceneData.color_for(sp))
		_body.text = text
		_body.visible_characters = 0
		_body.add_theme_color_override("font_color",
			Color("#9FB3AC") if sp == "" else Color("#E8F1EC"))

func _process(delta: float) -> void:
	if not _active:
		return
	if _typing:
		_shown += delta * CPS
		_body.visible_characters = int(_shown)
		if _shown >= float(_body.text.length()):
			_typing = false
			_body.visible_characters = -1
	elif _auto:
		_hold -= delta
		if _hold <= 0.0:
			_auto = false
			_next()

func _unhandled_input(event: InputEvent) -> void:
	if not _active:
		return
	if event.is_action_pressed("pause"):
		_finish()
	elif event.is_action_pressed("advance") or event.is_action_pressed("peck_pickup"):
		if _typing:
			_typing = false
			_body.visible_characters = -1
		elif _auto:
			_auto = false
			_next()
		else:
			_next()
	else:
		return
	get_viewport().set_input_as_handled()

func _finish() -> void:
	if not _active:
		return
	_active = false
	_typing = false
	_auto = false
	_hint.visible = false
	var cb := _on_done
	_on_done = Callable()
	var t := create_tween()
	t.tween_property(_bg, "color:a", 0.0, 0.35)
	t.tween_callback(func() -> void:
		visible = false
		GameState.in_ui = false
		if cb.is_valid():
			cb.call()
	)
