class_name DuetBar
extends CanvasLayer
## 对唱节拍条 + 实时反馈：音块按判定着色、每音弹出「准/早了/晚了」、每轮结果横幅。

var judge: DuetJudge

var _ctl: Control
var _status: Label
var _toast: Label
var _banner: Label
var _font: FontFile
var _toast_tween: Tween
var _banner_tween: Tween

func _ready() -> void:
	layer = 30
	_font = load("res://resources/fonts/ui_sc.otf")
	_ctl = Control.new()
	_ctl.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_ctl.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_ctl.draw.connect(_draw)
	add_child(_ctl)

	_status = _mk(22, Color("#E8F1EC"), 80, 60)
	_toast = _mk(30, Color("#6FD3A8"), 150, 60)
	_banner = _mk(38, Color("#F2C14E"), 300, 80)

	EventBus.duet_note_judged.connect(_on_note_judged)
	EventBus.duet_round_finished.connect(_on_round_finished)

func _mk(size: int, color: Color, top: int, h: int) -> Label:
	var l := Label.new()
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	if _font:
		l.add_theme_font_override("font", _font)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.anchor_left = 0.5
	l.anchor_right = 0.5
	l.offset_left = -500
	l.offset_right = 500
	l.offset_top = top
	l.offset_bottom = top + h
	l.modulate.a = 0.0
	add_child(l)
	return l

func _flash(label: Label, text: String, color: Color, dur: float, ref: String) -> void:
	label.text = text
	label.add_theme_color_override("font_color", color)
	label.modulate.a = 1.0
	var t: Tween = null
	if ref == "toast":
		if _toast_tween:
			_toast_tween.kill()
		t = create_tween()
		_toast_tween = t
	else:
		if _banner_tween:
			_banner_tween.kill()
		t = create_tween()
		_banner_tween = t
	t.tween_property(label, "modulate:a", 0.0, dur).set_delay(dur * 0.6)

func _on_note_judged(ok: bool, delta_s: float) -> void:
	if ok:
		_flash(_toast, "准！", Color("#6FD3A8"), 0.5, "toast")
	else:
		_flash(_toast, "早了" if delta_s < 0.0 else "晚了", Color("#E58A9C"), 0.5, "toast")
	# 打点震动：轻微缩放让反馈更"有手感"
	if _toast_tween == null or not _toast_tween.is_running():
		_toast.scale = Vector2(1.12, 1.12)
		var s := create_tween()
		s.tween_property(_toast, "scale", Vector2.ONE, 0.18)

func _on_round_finished(round_index: int, passed: bool) -> void:
	var txt: String
	if passed:
		txt = "第 %d 轮 · 通过" % (round_index + 1)
	else:
		txt = "第 %d 轮 · 未通过" % (round_index + 1)
	_flash(_banner, txt, Color("#6FD3A8") if passed else Color("#E58A9C"), 1.1, "banner")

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
			var done: int = judge._onsets.size()
			return "回应！按 J（长音按住）· %d / %d" % [done, _note_count()]
		_:
			return ""

func _note_count() -> int:
	if judge == null or judge._round >= DuetJudge.ROUNDS.size():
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
	var y := 720.0 - 138.0
	var beat := 0
	var done: int = judge._onsets.size()
	var marks: Array = judge._marks
	for i in range(durs.size()):
		var w: float = int(durs[i]) * px - 6.0
		var col := Color("#1D2B27")
		if i < marks.size():
			col = Color("#6FD3A8") if int(marks[i]) > 0 else Color("#E58A9C")
		elif i == done and judge._phase == "respond":
			col = Color("#6FA8DC")   # 当前该按的音
		_ctl.draw_rect(Rect2(x0 + beat * px, y, w, 56), col)
		_ctl.draw_rect(Rect2(x0 + beat * px, y, w, 56), Color("#8A9A94"), false, 2.0)
		if i < marks.size() and int(marks[i]) > 0:
			_ctl.draw_line(Vector2(x0 + beat * px + w * 0.5 - 8, y + 28),
					Vector2(x0 + beat * px + w * 0.5, y + 40), Color("#0E1412"), 3.0)
			_ctl.draw_line(Vector2(x0 + beat * px + w * 0.5, y + 40),
					Vector2(x0 + beat * px + w * 0.5 + 12, y + 16), Color("#0E1412"), 3.0)
		beat += int(durs[i])
