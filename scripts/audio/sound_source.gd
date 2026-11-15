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
		_apply_loop(def.stream, def.loop)
		add_child(_player)
		# 延迟一帧再播：避免在 _ready 里 play 时节点尚未进入可播放状态
		_player.play.call_deferred()
		if def.loop:
			# 万一声道不支持循环，播完自动续上，而不是永久静音
			_player.finished.connect(_restart_loop)
	_update(0.0)

func _apply_loop(stream: AudioStream, on: bool) -> void:
	if stream is AudioStreamWAV:
		(stream as AudioStreamWAV).loop_mode = AudioStreamWAV.LOOP_FORWARD if on else AudioStreamWAV.LOOP_DISABLED
	elif stream is AudioStreamOggVorbis:
		(stream as AudioStreamOggVorbis).loop = on
	elif stream is AudioStreamMP3:
		(stream as AudioStreamMP3).loop = on

func _restart_loop() -> void:
	if def != null and def.loop and _player != null:
		_player.play()

func _process(_delta: float) -> void:
	_update(_delta)
	if _player != null and def != null and def.loop and not _player.playing:
		# 兜底：被外部停掉时重新开始（每帧调用 play 对已播放的玩家是空操作）
		_player.play()

func _update(_delta: float) -> void:
	if _player == null or def == null:
		return
	var vol := 1.0
	if GameState.player != null:
		var d := global_position.distance_to((GameState.player as Node2D).global_position)
		var r := def.play_radius if def.play_radius > 0.0 else def.radius
		# 线性衰减：比平方衰减更远也能听清，避免房间里段"整段静音"
		vol = clampf(1.0 - d / maxf(r, 1.0), 0.0, 1.0)
	vol *= clampf(def.intensity, 0.0, 1.0)
	_player.volume_db = linear_to_db(clampf(vol, 0.0015, 1.0))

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
