extends Node
## headless 音频资源验收：36 个文件、44.1k/16-bit/单声道、时长、峰值、CUE 接线。

const EXPECTED := {
	"res://resources/audio/sfx/sfx_chirp_short.wav": 0.18,
	"res://resources/audio/sfx/sfx_chirp_long.wav": 2.40,
	"res://resources/audio/sfx/sfx_chirp_amp.wav": 0.90,
	"res://resources/audio/sfx/sfx_drum_peck.wav": 0.35,
	"res://resources/audio/sfx/sfx_click_peck.wav": 0.10,
	"res://resources/audio/sfx/sfx_water_peck.wav": 0.30,
	"res://resources/audio/sfx/sfx_metal_peck.wav": 0.60,
	"res://resources/audio/sfx/sfx_pickup.wav": 0.30,
	"res://resources/audio/sfx/sfx_error.wav": 0.25,
	"res://resources/audio/sfx/sfx_gate_open.wav": 1.20,
	"res://resources/audio/sfx/sfx_vine_retract.wav": 1.20,
	"res://resources/audio/sfx/sfx_flower_bloom.wav": 0.50,
	"res://resources/audio/sfx/sfx_stone_activate.wav": 1.00,
	"res://resources/audio/sfx/sfx_bridge_grow.wav": 1.50,
	"res://resources/audio/sfx/sfx_record_start.wav": 0.12,
	"res://resources/audio/sfx/sfx_record_stop.wav": 0.12,
	"res://resources/audio/sfx/sfx_slot_play.wav": 0.10,
	"res://resources/audio/sfx/ui_click.wav": 0.08,
	"res://resources/audio/sfx/ui_hover.wav": 0.06,
	"res://resources/audio/sfx/ui_back.wav": 0.10,
	"res://resources/audio/sfx/sfx_crow_flap.wav": 0.40,
	"res://resources/audio/sfx/sfx_crow_screech.wav": 0.70,
	"res://resources/audio/sfx/sfx_ironbeak_roar.wav": 1.00,
	"res://resources/audio/sfx/sfx_ironbeak_flee.wav": 0.80,
	"res://resources/audio/amb/amb_heartbeat.wav": 1.50,
	"res://resources/audio/amb/amb_stream.wav": 6.00,
	"res://resources/audio/amb/amb_metal_hum.wav": 6.00,
	"res://resources/audio/amb/amb_insects.wav": 8.00,
	"res://resources/audio/amb/amb_cave.wav": 6.00,
	"res://resources/audio/amb/magpie_3notes.wav": 4.00,
	"res://resources/audio/amb/magpie_r1.wav": 1.30,   # 252 BPM (84×3)
	"res://resources/audio/amb/magpie_r2.wav": 2.23,
	"res://resources/audio/amb/magpie_loop11.wav": 3.86,
	"res://resources/audio/bgm/bgm_title.wav": 60.00,
	"res://resources/audio/bgm/bgm_ending_good.wav": 45.00,
	"res://resources/audio/bgm/bgm_ending_bad.wav": 40.00,
}

func _ready() -> void:
	var fails: Array = []
	for path: String in EXPECTED:
		if not ResourceLoader.exists(path):
			fails.append("missing:" + path)
			continue
		var s: AudioStream = load(path)
		if not (s is AudioStreamWAV):
			fails.append("not_wav:" + path)
			continue
		var w := s as AudioStreamWAV
		if w.format != AudioStreamWAV.FORMAT_16_BITS:
			fails.append("not_16bit:" + path)
		if w.mix_rate != 44100:
			fails.append("rate_%d:%s" % [w.mix_rate, path])
		if w.stereo:
			fails.append("stereo:" + path)
		var length := w.get_length()
		if absf(length - float(EXPECTED[path])) > 0.06:
			fails.append("dur_%.2f_want_%.2f:%s" % [length, EXPECTED[path], path])
		var data: PackedByteArray = w.data
		if data.size() < 4:
			fails.append("empty:" + path)
			continue
		var peak := 0
		var i := 0
		while i + 1 < data.size():
			peak = maxi(peak, absi(data.decode_s16(i)))
			i += 2
		var peak_db := 20.0 * log(maxf(float(peak) / 32768.0, 0.000001)) / log(10.0)
		if peak_db > -2.5:
			fails.append("peak_%.1f:%s" % [peak_db, path])
		if peak_db < -40.0:
			fails.append("too_quiet_%.1f:%s" % [peak_db, path])

	# 20 个 CUE 全部存在，并且 AudioDirector 启动时已加载
	for id: StringName in AudioDirector.CUE_PATHS:
		var p: String = AudioDirector.CUE_PATHS[id]
		if not ResourceLoader.exists(p):
			fails.append("cue_missing:" + String(id))
		if not AudioDirector._cues.has(id):
			fails.append("cue_not_loaded:" + String(id))
	if AudioDirector._cues.size() < 20:
		fails.append("cue_count=%d" % AudioDirector._cues.size())

	# 8 个玩家/环境声源定义必须有音色
	for d: SoundSourceDef in [AudioDirector.def_chirp, AudioDirector.def_chirp_long,
			AudioDirector.def_chirp_amp, AudioDirector.def_peck_drum,
			AudioDirector.def_peck_click, AudioDirector.def_peck_water,
			AudioDirector.def_peck_metal, AudioDirector.def_amb_water,
			AudioDirector.def_amb_metal, AudioDirector.def_amb_insects,
			AudioDirector.def_amb_cave, AudioDirector.def_magpie]:
		if d == null or d.stream == null:
			fails.append("def_stream_null")

	# 环境循环的播放半径必须明显大于录音半径，否则房间另一头会静音
	for d: SoundSourceDef in [AudioDirector.def_amb_water, AudioDirector.def_amb_metal,
			AudioDirector.def_amb_insects, AudioDirector.def_amb_cave, AudioDirector.def_magpie]:
		if d != null and d.play_radius < 900.0:
			fails.append("play_radius_%s=%.0f" % [String(d.id), d.play_radius])

	# 弃用文件不应再被加载
	if ResourceLoader.exists("res://resources/audio/amb/amb_drum_drone.wav"):
		fails.append("deprecated_drum_drone_still_exists")

	if fails.is_empty():
		print("AUDIO OK (36 files, 20 cues)")
	else:
		print("AUDIO FAIL: ", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
