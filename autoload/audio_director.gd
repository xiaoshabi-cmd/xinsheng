extends Node
## AudioDirector —— 播放 / 录制 / 总线 / 距离衰减（S4）。
## 关键接线：世界声走 World 总线（挂 AudioEffectRecord），喇叭回放走 Voice 总线（不被录到）。

const BUS_MASTER := "Master"
const BUS_MUSIC := "Music"
const BUS_WORLD := "World"
const BUS_VOICE := "Voice"
const BUS_UI := "UI"

const MAX_RECORD_S := 3.0

## 20 个「一次性提示音」：机关开启/拒绝、UI、录音键、哨鸦/铁喙、结局曲。
## 缺失时静默（ResourceLoader.exists 检查），不依赖文件一定存在。
const CUE_PATHS := {
	&"sfx_pickup": "res://resources/audio/sfx/sfx_pickup.wav",
	&"sfx_error": "res://resources/audio/sfx/sfx_error.wav",
	&"sfx_gate_open": "res://resources/audio/sfx/sfx_gate_open.wav",
	&"sfx_vine_retract": "res://resources/audio/sfx/sfx_vine_retract.wav",
	&"sfx_flower_bloom": "res://resources/audio/sfx/sfx_flower_bloom.wav",
	&"sfx_stone_activate": "res://resources/audio/sfx/sfx_stone_activate.wav",
	&"sfx_bridge_grow": "res://resources/audio/sfx/sfx_bridge_grow.wav",
	&"sfx_record_start": "res://resources/audio/sfx/sfx_record_start.wav",
	&"sfx_record_stop": "res://resources/audio/sfx/sfx_record_stop.wav",
	&"sfx_slot_play": "res://resources/audio/sfx/sfx_slot_play.wav",
	&"ui_click": "res://resources/audio/sfx/ui_click.wav",
	&"ui_hover": "res://resources/audio/sfx/ui_hover.wav",
	&"ui_back": "res://resources/audio/sfx/ui_back.wav",
	&"sfx_crow_flap": "res://resources/audio/sfx/sfx_crow_flap.wav",
	&"sfx_crow_screech": "res://resources/audio/sfx/sfx_crow_screech.wav",
	&"sfx_ironbeak_roar": "res://resources/audio/sfx/sfx_ironbeak_roar.wav",
	&"sfx_ironbeak_flee": "res://resources/audio/sfx/sfx_ironbeak_flee.wav",
	&"amb_heartbeat": "res://resources/audio/amb/amb_heartbeat.wav",
	&"bgm_ending_good": "res://resources/audio/bgm/bgm_ending_good.wav",
	&"bgm_ending_bad": "res://resources/audio/bgm/bgm_ending_bad.wav",
}

# 玩家侧发声定义（05 §2 声事件表）
var def_chirp: SoundSourceDef
var def_chirp_long: SoundSourceDef
var def_chirp_amp: SoundSourceDef
var def_peck_drum: SoundSourceDef
var def_peck_click: SoundSourceDef
var def_peck_water: SoundSourceDef
var def_peck_metal: SoundSourceDef

# 可录环境声源定义
var def_amb_water: SoundSourceDef
var def_amb_metal: SoundSourceDef
var def_amb_insects: SoundSourceDef
var def_amb_cave: SoundSourceDef
var def_magpie: SoundSourceDef

var _record_effect: AudioEffectRecord
var _recording := false
var _rec_slot_index := 0
var _rec_start_usec := 0
var _listener: Node2D = null
var _pool: Array[AudioStreamPlayer] = []
var _cues: Dictionary = {}

func _ready() -> void:
	setup_buses()
	_build_defs()
	EventBus.megaphone_equipped.connect(_on_megaphone)

func _build_defs() -> void:
	def_chirp = _def(&"chirp", &"CHIRP", 0.45, 200.0, "res://resources/audio/sfx/sfx_chirp_short.wav", "鸣叫")
	def_chirp_long = _def(&"chirp_long", &"CHIRP", 0.45, 200.0, "res://resources/audio/sfx/sfx_chirp_long.wav", "长鸣")
	def_chirp_amp = _def(&"chirp_amp", &"CHIRP", 0.95, 480.0, "res://resources/audio/sfx/sfx_chirp_amp.wav", "扩音叫")
	def_peck_drum = _def(&"peck_drum", &"DRUM", 0.70, 220.0, "res://resources/audio/sfx/sfx_drum_peck.wav", "空心木", true)
	def_peck_click = _def(&"peck_click", &"CLICK", 0.70, 220.0, "res://resources/audio/sfx/sfx_click_peck.wav", "实心木", true)
	def_peck_water = _def(&"peck_water", &"WATER", 0.70, 220.0, "res://resources/audio/sfx/sfx_water_peck.wav", "水", true)
	def_peck_metal = _def(&"peck_metal", &"METAL", 0.70, 220.0, "res://resources/audio/sfx/sfx_metal_peck.wav", "铁皮", true)
	# 环境循环：radius 260 继续用于录音 Q；play_radius 放大到 1000–1700，
	# 让玩家在房间另一头也能听到虫鸣/水声/铁皮嗡鸣（距离衰减仍在）。
	def_amb_water = _def(&"amb_water", &"WATER", 0.85, 260.0, "res://resources/audio/amb/amb_stream.wav", "溪流", true, 0.90, true, 1700.0)
	def_amb_metal = _def(&"amb_metal", &"METAL", 0.85, 260.0, "res://resources/audio/amb/amb_metal_hum.wav", "废铁皮", true, 0.85, true, 1400.0)
	def_amb_insects = _def(&"amb_insects", &"INSECT", 0.85, 260.0, "res://resources/audio/amb/amb_insects.wav", "虫鸣", true, 0.90, true, 1000.0)
	def_amb_cave = _def(&"amb_cave", &"INSECT", 0.85, 260.0, "res://resources/audio/amb/amb_cave.wav", "滴水", true, 0.90, true, 1600.0)
	def_magpie = _def(&"magpie", &"MAGPIE", 0.85, 260.0, "res://resources/audio/amb/magpie_3notes.wav", "喜鹊之歌", true, 0.90, true, 1300.0)
	_load_cues()

func _load_cues() -> void:
	for id: StringName in CUE_PATHS:
		var path: String = CUE_PATHS[id]
		if ResourceLoader.exists(path):
			_cues[id] = load(path)

func _def(id: StringName, print_name: StringName, intensity: float, radius: float,
		path: String, label: String, recordable: bool = true, cap: float = 0.95,
		loop: bool = false, play_radius: float = 0.0) -> SoundSourceDef:
	var d := SoundSourceDef.new()
	d.id = id
	d.print_name = print_name
	d.intensity = intensity
	d.radius = radius
	d.play_radius = play_radius
	d.recordable = recordable
	d.quality_cap = cap
	d.label = label
	d.loop = loop
	if ResourceLoader.exists(path):
		d.stream = load(path)
	return d

func setup_buses() -> void:
	_ensure_bus(BUS_MASTER)
	_ensure_bus(BUS_MUSIC, BUS_MASTER)
	_ensure_bus(BUS_WORLD, BUS_MASTER)
	_ensure_bus(BUS_VOICE, BUS_MASTER)
	_ensure_bus(BUS_UI, BUS_MASTER)
	_record_effect = AudioEffectRecord.new()
	_record_effect.set_format(AudioStreamWAV.FORMAT_16_BITS)
	AudioServer.add_bus_effect(AudioServer.get_bus_index(BUS_WORLD), _record_effect)

func _ensure_bus(name: String, send_to: String = "") -> int:
	var idx := AudioServer.get_bus_index(name)
	if idx == -1:
		idx = AudioServer.bus_count
		AudioServer.add_bus(idx)
		AudioServer.set_bus_name(idx, name)
	if send_to != "":
		AudioServer.set_bus_send(idx, send_to)
	return idx

func set_listener(node: Node2D) -> void:
	_listener = node

## 发出一个声事件并播放其音色
func emit_sound(def: SoundSourceDef, at: Vector2, intensity_override: float = -1.0, key: StringName = &"") -> SoundEvent:
	if def == null:
		return null
	var intensity := def.intensity if intensity_override < 0.0 else intensity_override
	var ev := SoundEvent.new(def.print_name, intensity, at, def.radius, key, def)
	_play_at(def.stream, at, def.radius, intensity, BUS_WORLD)
	SoundField.register_event(ev)
	return ev

func _play_at(stream: AudioStream, at: Vector2, radius: float, intensity: float, bus: String) -> void:
	if stream == null:
		return
	var p := _acquire()
	p.stream = stream
	p.bus = bus
	var vol := 1.0
	if _listener != null:
		var d := _listener.global_position.distance_to(at)
		vol = maxf(0.0, 1.0 - d / radius) ** 2
	p.volume_db = linear_to_db(clampf(vol * intensity, 0.0001, 2.0))
	p.play()
	p.finished.connect(_release.bind(p), CONNECT_ONE_SHOT)

func _acquire() -> AudioStreamPlayer:
	if _pool.size() > 0:
		return _pool.pop_back()
	var p := AudioStreamPlayer.new()
	add_child(p)
	return p

func _release(p: AudioStreamPlayer) -> void:
	if is_instance_valid(p):
		p.stop()
		p.stream = null
		_pool.append(p)

## 播放一个一次性提示音（UI / 机关 / 敌对生物）。缺失时静默。
func play_cue(id: StringName, volume_db: float = 0.0, bus: String = BUS_WORLD, pitch: float = 1.0) -> void:
	var stream: AudioStream = _cues.get(id)
	if stream == null:
		return
	var p := AudioStreamPlayer.new()
	p.stream = stream
	p.bus = bus
	p.volume_db = volume_db
	p.pitch_scale = pitch
	p.process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(p)
	p.finished.connect(p.queue_free, CONNECT_ONE_SHOT)
	p.play()

## UI 按钮专用（走 UI 总线，默认比世界声轻 6 dB）。
func play_ui(id: StringName, volume_db: float = -6.0) -> void:
	play_cue(id, volume_db, BUS_UI)

## 带距离衰减的世界提示音（机关/敌人）。radius 内线性平方衰减。
func play_cue_at(id: StringName, at: Vector2, radius: float = 320.0,
		volume_db: float = 0.0, bus: String = BUS_WORLD) -> void:
	var vol := 1.0
	if _listener != null:
		var d := _listener.global_position.distance_to(at)
		vol = maxf(0.0, 1.0 - d / radius) ** 2
	if vol <= 0.001:
		return
	play_cue(id, volume_db + linear_to_db(vol), bus)

## 距离衰减音量（供他处显示/判断）
func distance_volume(at: Vector2, radius: float) -> float:
	if _listener == null:
		return 1.0
	var d := _listener.global_position.distance_to(at)
	return maxf(0.0, 1.0 - d / radius) ** 2

func quality_at(source_pos: Vector2, source_radius: float, cap: float = 0.95) -> float:
	if _listener == null:
		return 0.0
	var d := _listener.global_position.distance_to(source_pos)
	return cap * clampf(1.0 - d / source_radius, 0.0, 1.0)

# ---------- 录音 ----------
func start_recording(index: int) -> bool:
	if _recording:
		return false
	if not GameState.megaphone:
		return false
	if index < 0 or index >= GameState.SLOT_COUNT:
		return false
	_recording = true
	_rec_slot_index = index
	_rec_start_usec = Time.get_ticks_usec()
	EventBus.recording_started.emit(index)
	return true

func is_recording() -> bool:
	return _recording

## 录音 = 记住最近 6 秒内、你听得见的、最响的那一声（声纹快照）。
## 不依赖 AudioEffectRecord：即使机器上录不到音频，玩法判定依然成立；
## 回放用该声源自己的音色，因此「敲一下木头再录」才能真正录到木声。
func stop_recording() -> RecordingSlot:
	if not _recording:
		return null
	_recording = false
	var dur := (Time.get_ticks_usec() - _rec_start_usec) / 1_000_000.0
	var cand := SoundField.recording_candidate()
	var slot := RecordingSlot.new()
	if cand.is_empty() or dur < 0.1:
		EventBus.recording_finished.emit(_rec_slot_index, slot)
		return slot
	slot.print_name = StringName(str(cand["print_name"]))
	slot.quality = float(cand["quality"])
	slot.duration = minf(dur, 3.0)
	slot.noisy = slot.quality < 0.50
	slot.stream = cand["stream"]
	slot.label = str(cand["label"])
	GameState.set_slot(_rec_slot_index, slot)
	EventBus.recording_finished.emit(_rec_slot_index, slot)
	return slot

# ---------- 回放 ----------
func play_slot(index: int, at: Vector2) -> void:
	var slot: RecordingSlot = GameState.get_slot(index)
	if slot == null or slot.is_empty():
		_play_at(def_peck_click.stream, at, 220.0, 0.4, BUS_UI)
		EventBus.playback_started.emit(index, slot)
		return
	_play_at(slot.stream, at, 600.0, maxf(0.0, slot.quality), BUS_VOICE)
	var ev := SoundEvent.new(slot.print_name, slot.quality, at, 600.0, &"playback")
	SoundField.register_event(ev)
	EventBus.playback_started.emit(index, slot)

func fade_music(target_db: float, time_s: float = 0.6) -> void:
	var idx := AudioServer.get_bus_index(BUS_MUSIC)
	if idx < 0:
		return
	var t := create_tween()
	t.tween_property(self, "music_volume_db", target_db, time_s)

var music_volume_db: float = 0.0:
	set(v):
		music_volume_db = v
		var idx := AudioServer.get_bus_index(BUS_MUSIC)
		if idx >= 0:
			AudioServer.set_bus_volume_db(idx, v)

func _process(_delta: float) -> void:
	if _recording and (Time.get_ticks_usec() - _rec_start_usec) / 1_000_000.0 >= MAX_RECORD_S:
		stop_recording()

func _on_megaphone(_on: bool) -> void:
	pass
