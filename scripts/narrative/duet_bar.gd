class_name DuetBar
extends CanvasLayer
## 对唱节拍条：显示本轮音块（宽度∝时值），已按的音高亮 + 状态文字。

var judge: DuetJudge

var _ctl: Control
var _status: Label
var _font: FontFile

func _ready() -> void:
	layer = 30
	_font = load("res://resources/fonts/ui_sc.otf")
	_ctl = Control.new()
	_ctl.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_ctl.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_ctl.draw.connect(_draw)
	add_child(_ctl)
	_status = Label.new()
	_status.add_theme_font_size_override("font_size", 22)
	_status.add_theme_color_override("font_color", Color("#E8F1EC"))
	if _font:
		_status.add_theme_font_override("font", _font)
	_status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_status.anchor_left = 0.5
	_status.anchor_right = 0.5
	_status.offset_left = -500
	_status.offset_right = 500
	_status.offset_top = 80
	add_child(_status)

func _process(_delta: float) -> void:
	if judge == null:
		return
	_status.text = _status_text()
	_ctl.queue_redraw()

func _status_text() -> String:
	match judge._phase:
		"sing":
			return "第 %d 轮 · 听喜鹊唱" % (judge._round + 1)
		"respond":
			return "回应！按 J（长音按住）· %d 个音" % _note_count()
		_:
			return ""

func _note_count() -> int:
	if judge._round >= DuetJudge.ROUNDS.size():
		return 0
	return int(DuetJudge.ROUNDS[judge._round]["notes"])

func _draw() -> void:
	if judge == null:
		return
	var n := _note_count()
	if n == 0:
		return
	var durs: Array = DuetJudge.DURATIONS.slice(0, n)
	var px := 52.0
	var total := 0
	for d in durs:
		total += int(d)
	var x0 := 640.0 - total * px / 2.0
	var y := 720.0 - 130.0
	var beat := 0
	var done := judge._onsets.size()
	for i in range(durs.size()):
		var w: float = int(durs[i]) * px - 6.0
		var col := Color("#6FD3A8") if i < done else Color("#1D2B27")
		_ctl.draw_rect(Rect2(x0 + beat * px, y, w, 56), col)
		_ctl.draw_rect(Rect2(x0 + beat * px, y, w, 56), Color("#8A9A94"), false, 2.0)
		beat += int(durs[i])
