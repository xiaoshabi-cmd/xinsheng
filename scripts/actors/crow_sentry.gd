class_name CrowSentry
extends Node2D
## 哨鸦：听到扩音叫（CHIRP ≥0.90）在 480px 内 → 惊飞（P5，可选障碍）。

@export var hear_radius := 480.0

var _fled := false
var _noticed := false

func _ready() -> void:
	add_to_group("crow")
	add_child(Art.sprite(&"actor_crow_sentry", "characters", Color("#4A5A66"), Vector2(36, 36), true))
	if not Art.has(&"actor_crow_sentry", "characters"):
		var eye := Placeholders.sprite(Color("#E58A9C"), Vector2(6, 6), true)
		eye.position = Vector2(10, -8)
		add_child(eye)
	EventBus.sound_emitted.connect(_on_sound)

func _process(_delta: float) -> void:
	if _fled or _noticed or GameState.player == null:
		return
	if global_position.distance_to((GameState.player as Node2D).global_position) < 260.0:
		_noticed = true
		AudioDirector.play_cue(&"sfx_crow_screech", -5.0)

func _on_sound(ev: SoundEvent) -> void:
	if _fled:
		return
	if ev.print_name == &"CHIRP" and ev.intensity >= 0.90 and ev.position.distance_to(global_position) <= hear_radius:
		_fled = true
		_flee()

func _flee() -> void:
	AudioDirector.play_cue(&"sfx_crow_screech", -3.0)
	AudioDirector.play_cue(&"sfx_crow_flap", -4.0)
	var t := create_tween()
	t.tween_property(self, "position", position + Vector2(0, -300), 0.6).set_trans(Tween.TRANS_QUAD)
	t.parallel().tween_property(self, "modulate:a", 0.0, 0.6)
	t.tween_callback(queue_free)
