class_name Ironbeak
extends Node2D
## 铁喙（Z4 把守）：扩音叫 → 警觉 +34，满 100 啄回入口；听到 MAGPIE ≥0.50 → 逃走（P6）。

@export var spawn_pos := Vector2(140, 600)
@export var hear_radius := 480.0
@export var magpie_radius := 320.0

var alert := 0.0
var _fled := false
var _body: StaticBody2D
var _last_roar_usec := -1_000_000

func _ready() -> void:
	add_to_group("ironbeak")
	_body = StaticBody2D.new()
	var cs := CollisionShape2D.new()
	var s := RectangleShape2D.new()
	s.size = Vector2(80, 640)
	cs.shape = s
	_body.add_child(cs)
	add_child(_body)
	var vis := Art.sprite(&"actor_ironbeak", "characters", Color("#4A5A66"), Vector2(60, 60), true)
	vis.position = Vector2(0, -10)
	add_child(vis)
	if not Art.has(&"actor_ironbeak", "characters"):
		var eye := Placeholders.sprite(Color("#E58A9C"), Vector2(8, 8), true)
		eye.position = Vector2(14, -16)
		add_child(eye)
	EventBus.sound_emitted.connect(_on_sound)

func _on_sound(ev: SoundEvent) -> void:
	if _fled:
		return
	var d := ev.position.distance_to(global_position)
	if ev.print_name == &"MAGPIE" and ev.intensity >= 0.50 and d <= magpie_radius:
		_flee()
	elif ev.print_name == &"CHIRP" and ev.intensity >= 0.90 and d <= hear_radius:
		alert += 34.0
		var now := Time.get_ticks_usec()
		if now - _last_roar_usec > 500_000:
			_last_roar_usec = now
			AudioDirector.play_cue(&"sfx_ironbeak_roar", -9.0)
		EventBus.danger_changed.emit(minf(alert / 100.0, 1.0))
		if alert >= 100.0:
			_dive()

func _dive() -> void:
	AudioDirector.play_cue(&"sfx_ironbeak_roar", -3.0)
	alert = 0.0
	EventBus.danger_changed.emit(0.0)
	if GameState.player != null:
		(GameState.player as Node2D).global_position = spawn_pos

func _flee() -> void:
	_fled = true
	AudioDirector.play_cue(&"sfx_ironbeak_flee", -3.0)
	EventBus.danger_changed.emit(0.0)
	if is_instance_valid(_body):
		_body.queue_free()
	var t := create_tween()
	t.tween_property(self, "position", position + Vector2(0, -420), 0.8).set_trans(Tween.TRANS_QUAD)
	t.parallel().tween_property(self, "modulate:a", 0.0, 0.8)
	t.tween_callback(queue_free)
