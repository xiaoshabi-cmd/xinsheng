extends Node2D
## 声波环：一次发声的视觉反馈（07 §3：3 圈扩散，0.45s 渐隐）。

var radius_max := 200.0
var color := Color("#F2C14E")
var _t := 0.0
var _dur := 0.45

func _ready() -> void:
	top_level = true

func setup(pos: Vector2, r: float, c: Color) -> void:
	global_position = pos
	radius_max = r
	color = c
	_dur = 0.45

func _process(delta: float) -> void:
	_t += delta
	queue_redraw()
	if _t >= _dur:
		queue_free()

func _draw() -> void:
	var k := clampf(_t / _dur, 0.0, 1.0)
	for i in 3:
		var rr := radius_max * k * (1.0 - i * 0.18)
		if rr <= 0:
			continue
		draw_arc(Vector2.ZERO, rr, 0, TAU, 48, Color(color, (1.0 - k) * (1.0 - i * 0.25)), 3.0, true)
