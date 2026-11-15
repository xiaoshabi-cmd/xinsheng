class_name Player
extends CharacterBody2D
## 主角·啾（S1/S2）：八向移动 + 鸣叫/啄击/录音/回放。

const SPEED := 150.0
const PECK_RANGE := 90.0
const RING_SCENE := preload("res://scripts/audio/sound_ring.gd")

var _chirp_cd := 0.0

func _ready() -> void:
	add_to_group("player")
	GameState.player = self
	_build_visual()
	_build_collision()

func _build_collision() -> void:
	var cs := CollisionShape2D.new()
	var shape := CircleShape2D.new()
	shape.radius = 12.0
	cs.shape = shape
	add_child(cs)

func _build_visual() -> void:
	var body := Art.sprite(&"actor_jiu", "characters", Color("#F2C14E"), Vector2(32, 32), true)
	body.position = Vector2(0, -8)
	add_child(body)
	if Art.has(&"actor_jiu", "characters"):
		return  # 正式立绘自带喙与翅膀
	# 喙（粉色三角）
	var beak := Polygon2D.new()
	beak.polygon = PackedVector2Array([
		Vector2(14, -10), Vector2(26, -6), Vector2(14, -2),
	])
	beak.color = Color("#E58A9C")
	add_child(beak)
	# 受伤的左翅（下垂灰点）
	var wing := Placeholders.sprite(Color("#8A9A94"), Vector2(10, 18))
	wing.position = Vector2(-12, 6)
	add_child(wing)

func _physics_process(delta: float) -> void:
	if GameState.in_dialogue or GameState.in_ui:
		velocity = Vector2.ZERO
		return
	var dir := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = dir * SPEED
	move_and_slide()
	_chirp_cd = maxf(0.0, _chirp_cd - delta)

func _unhandled_input(event: InputEvent) -> void:
	if GameState.in_dialogue or GameState.in_ui:
		if event.is_action_pressed("pause"):
			SceneRouter.request_pause(true)
		return
	if event.is_action_pressed("voice"):
		_voice()
	elif event.is_action_pressed("peck_pickup"):
		_peck()
	elif event.is_action_pressed("record"):
		_record()
	elif event.is_action_pressed("slot_1"):
		_play(0)
	elif event.is_action_pressed("slot_2"):
		_play(1)
	elif event.is_action_pressed("slot_3"):
		_play(2)
	elif event.is_action_pressed("map"):
		EventBus.state_changed.emit(&"map_toggle", true)
	elif event.is_action_pressed("pause"):
		SceneRouter.request_pause(true)

func _voice() -> void:
	if GameState.in_duet:
		return  # 对唱期间由 DuetJudge 接管发声
	var now := Time.get_ticks_usec() / 1_000_000.0
	if now < _chirp_cd:
		return
	var def: SoundSourceDef = AudioDirector.def_chirp_amp if GameState.megaphone else AudioDirector.def_chirp
	_chirp_cd = now + def.cooldown
	AudioDirector.emit_sound(def, global_position)
	_ring(def.radius, Color("#F2C14E"))

func _peck() -> void:
	var target: Node = nearest_interactable()
	if GameState.megaphone:
		# 口衔时：挨着可敲物件就「用喇叭敲响它」，否则才是放下喇叭
		if target is Prop:
			target.interact(self)
		else:
			_drop_megaphone()
		return
	if target != null:
		target.interact(self)

func _drop_megaphone() -> void:
	GameState.equip_megaphone(false)
	var m := MegaphoneItem.new()
	m.position = global_position + Vector2(32, 0)
	get_tree().current_scene.add_child(m)

func _record() -> void:
	if not GameState.megaphone:
		return
	if AudioDirector.is_recording():
		AudioDirector.stop_recording()
		AudioDirector.play_ui(&"sfx_record_stop", -5.0)
		return
	var idx := _first_empty_slot()
	if idx >= 0:
		if AudioDirector.start_recording(idx):
			AudioDirector.play_ui(&"sfx_record_start", -5.0)
			_ring(200.0, Color("#6FD3A8"))
		return
	# 3 槽全满：先让玩家选要覆盖哪一格，再开始录音
	SceneRouter.show_slot_select(func(choice: int) -> void:
		if AudioDirector.start_recording(choice):
			AudioDirector.play_ui(&"sfx_record_start", -5.0)
			_ring(200.0, Color("#6FD3A8"))
	)

func _play(index: int) -> void:
	AudioDirector.play_ui(&"sfx_slot_play", -8.0)
	var slot: RecordingSlot = GameState.get_slot(index)
	if slot != null and not slot.is_empty():
		AudioDirector.play_slot(index, global_position)
		_ring(600.0, Color("#6FA8DC"))
	else:
		AudioDirector.play_slot(index, global_position)

func _first_empty_slot() -> int:
	for i in GameState.SLOT_COUNT:
		var s: RecordingSlot = GameState.get_slot(i)
		if s == null or s.is_empty():
			return i
	return -1  # 全满

func nearest_interactable() -> Node:
	var best: Node = null
	var best_d := PECK_RANGE
	for n in get_tree().get_nodes_in_group("interactable"):
		if n == null or not is_instance_valid(n) or not (n is Node2D):
			continue
		var d := global_position.distance_to((n as Node2D).global_position)
		if d <= best_d:
			best_d = d
			best = n
	return best

func get_interact_label() -> String:
	var n := nearest_interactable()
	if n != null and n.has_method("get_interact_label"):
		return n.get_interact_label()
	return ""

func _ring(r: float, c: Color) -> void:
	var ring: Node2D = RING_SCENE.new()
	ring.setup(global_position, r, c)
	get_tree().current_scene.add_child(ring)
