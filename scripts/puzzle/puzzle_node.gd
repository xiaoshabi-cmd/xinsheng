class_name PuzzleNode
extends Node2D
## 共鸣节点：声纹 + 强度 + 收听半径 + 时序窗口的通用判定（S6）。
## 门类机关额外带一个 StaticBody2D 阻挡体，开启后移除。

@export var def: PuzzleNodeDef
@export var label := ""
@export var color: Color = Color("#6FD3A8")
@export var barrier: bool = false
@export var barrier_size: Vector2 = Vector2(96, 128)
@export var barrier_offset: Vector2 = Vector2.ZERO
@export var show_hint_radius := true
@export var art_id: StringName = &""

var _active := true
var _satisfied: Array[StringName] = []
var _first_match_usec := 0
var _body: StaticBody2D = null
var _shape: CollisionShape2D = null
var _visual: Sprite2D = null
var _visual_home := Vector2.ZERO
var _open_tween: Tween = null
var _last_reject_usec := -1_000_000

func _ready() -> void:
	add_to_group("puzzle")
	if def == null:
		def = PuzzleNodeDef.new()
	_visual = Art.sprite(art_id, "props", color, Vector2(48, 48) if not barrier else barrier_size)
	_visual.modulate = Color(1, 1, 1, 0.9)
	add_child(_visual)
	_visual_home = _visual.position
	if barrier:
		_body = StaticBody2D.new()
		_shape = CollisionShape2D.new()
		var shape := RectangleShape2D.new()
		shape.size = barrier_size
		_shape.shape = shape
		_shape.position = barrier_offset
		_body.add_child(_shape)
		add_child(_body)
	EventBus.sound_emitted.connect(_on_sound)

func is_open() -> bool:
	return not _active

func force_open() -> void:
	if _active:
		_open()

func _on_sound(ev: SoundEvent) -> void:
	if not _active:
		return
	if def.accept.is_empty():
		return
	if ev.position.distance_to(global_position) > def.listen_radius:
		return
	if ev.intensity < def.min_intensity:
		_reject(&"too_quiet")
		return
	if not def.accept.has(ev.print_name):
		_reject(&"wrong_print")
		return
	_handle_match(ev)

func _handle_match(ev: SoundEvent) -> void:
	if def.accept.size() == 1:
		_open()
		return
	# 多声纹：窗口内各出现一次
	if _satisfied.has(ev.print_name):
		return
	if _satisfied.is_empty():
		_first_match_usec = Time.get_ticks_usec()
	_satisfied.append(ev.print_name)
	if _satisfied.size() >= def.accept.size():
		# 校验窗口（若要求）
		if def.window_s > 0.0:
			var spread := (Time.get_ticks_usec() - _first_match_usec) / 1_000_000.0
			if spread > def.window_s:
				_reset()
				_reject(&"too_slow")
				return
		_open()
	else:
		# 单音起窗：若窗口超时，重置
		if def.window_s > 0.0:
			_hint_wait()

func _hint_wait() -> void:
	# 简化：由 _process 检查窗口是否过期
	pass

func _process(_delta: float) -> void:
	if _active and not _satisfied.is_empty() and def.window_s > 0.0 and def.accept.size() > 1:
		var spread := (Time.get_ticks_usec() - _first_match_usec) / 1_000_000.0
		if spread > def.window_s:
			_reset()

func _reset() -> void:
	_satisfied.clear()
	_first_match_usec = 0

## 机关拒绝反馈：UI 总线上的一声闷响，250ms 内只响一次，避免连续 J 刷屏。
func _reject(reason: StringName) -> void:
	var now := Time.get_ticks_usec()
	if now - _last_reject_usec < 250_000:
		return
	_last_reject_usec = now
	AudioDirector.play_ui(&"sfx_error", -8.0)
	EventBus.puzzle_rejected.emit(def.id, reason)

## 按机关类型挑开启音：藤/根 = 收缩，花 = 绽放，渡口石 = 合鸣，门 = 木闸。
func _play_open_cue() -> void:
	var cue := &"sfx_gate_open"
	var did := String(def.id)
	if did == "stone_sung":
		cue = &"sfx_stone_activate"
	elif did.contains("vine") or did.contains("root") or art_id == &"prop_root_gate":
		cue = &"sfx_vine_retract"
	elif art_id == &"prop_echo_flower":
		cue = &"sfx_flower_bloom"
	elif did.contains("gate"):
		cue = &"sfx_gate_open"
	AudioDirector.play_cue_at(cue, global_position, 420.0, -2.0)

func _open() -> void:
	_active = false
	_satisfied.clear()
	_play_open_cue()
	EventBus.puzzle_activated.emit(def.id)
	# 视觉：变亮 + 渐隐
	if _visual:
		_visual.modulate = Color("#6FD3A8")
	if _open_tween:
		_open_tween.kill()
	_open_tween = create_tween()
	if barrier and _shape:
		_shape.set_deferred("disabled", true)
		# 门是「打开」不是「消失」：横向门向上抬起、竖向门沉入地下，同时淡出
		var slide := Vector2.ZERO
		if barrier_size.x >= barrier_size.y:
			slide = Vector2(0, -barrier_size.y * 0.95)
		else:
			slide = Vector2(0, barrier_size.y * 0.95)
		_open_tween.tween_property(_visual, "position", _visual_home + slide, 0.5).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
		_open_tween.parallel().tween_property(_visual, "modulate:a", 0.0, 0.5)
	else:
		_open_tween.tween_property(_visual, "modulate:a", 0.25, 0.3)
	if def.hold_s > 0.0:
		_open_tween.tween_interval(def.hold_s)
		_open_tween.tween_callback(_close)

func _close() -> void:
	_active = true
	if _visual:
		_visual.position = _visual_home
		_visual.modulate = Color(1, 1, 1, 0.9)
	if barrier and _shape:
		_shape.set_deferred("disabled", false)
