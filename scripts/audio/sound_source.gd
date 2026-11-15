class_name SoundSource
extends Node2D
## 环境声源（可录/不可录）：循环播放 def.stream，按听者距离衰减音量。
## 注册进 SoundField，供录音时取最近声源与品质。

@export var def: SoundSourceDef
@export var show_visual := true

var _player: AudioStreamPlayer

func _ready() -> void:
	add_to_group("sound_source")
	SoundField.register_source(self)
	if show_visual:
		var pr: StringName = def.print_name if def != null else &""
		var icon_id := StringName("icon_print_" + String(pr).to_lower())
		add_child(Art.sprite(icon_id, "icons", _print_color(pr), Vector2(24, 24), true))
	if def != null and def.stream != null:
		_player = AudioStreamPlayer.new()
		_player.stream = def.stream
		_player.bus = "World"
		if _player.stream is AudioStreamWAV and def.loop:
			(_player.stream as AudioStreamWAV).loop_mode = AudioStreamWAV.LOOP_FORWARD
		add_child(_player)
		_player.play()
	_update(0.0)

func _process(_delta: float) -> void:
	_update(_delta)

func _update(_delta: float) -> void:
	if _player == null or not _player.playing or def == null:
		return
	var vol := 1.0
	if GameState.player != null:
		var d := global_position.distance_to((GameState.player as Node2D).global_position)
		var r := def.play_radius if def.play_radius > 0.0 else def.radius
		vol = maxf(0.0, 1.0 - d / r) ** 2
	_player.volume_db = linear_to_db(clampf(vol * def.intensity, 0.0001, 2.0))

func _exit_tree() -> void:
	SoundField.unregister_source(self)

static func _print_color(p: StringName) -> Color:
	match String(p):
		"DRUM": return Color("#A9835B")
		"WATER": return Color("#6FA8DC")
		"METAL": return Color("#B0BEC5")
		"CHIRP": return Color("#F2C14E")
		"MAGPIE": return Color("#E58A9C")
		_: return Color("#6FD3A8")
