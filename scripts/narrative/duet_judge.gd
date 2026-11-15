class_name DuetJudge
extends Node
## 终章对唱（S7）：三轮（3/6/11 音），判定起音间隔 + 尾音时长；按 1/2/3 播放即坏结局·惊飞。

const BPM := 252.0   # 84 × 3：更快的对唱节奏
const BEAT := 60.0 / BPM          # ≈0.238s
const DURATIONS: Array = [1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 3]
const TOL_K := 0.30
const TOL_B := 0.06

const ROUNDS := [
	{"notes": 3, "required": 3, "audio": "res://resources/audio/amb/magpie_r1.wav"},
	{"notes": 6, "required": 5, "audio": "res://resources/audio/amb/magpie_r2.wav"},
	{"notes": 11, "required": 9, "audio": "res://resources/audio/amb/magpie_loop11.wav"},
]

signal finished(summary: Dictionary)

var _song_player: AudioStreamPlayer
var _sustain: AudioStreamPlayer
var _heartbeat: AudioStreamPlayer

var _round := 0
var _attempt := 0
var _passed_rounds := 0
var _cheated := false
var _phase := ""
var _onsets: Array = []      # 绝对秒
var _durations: Array = []
var _marks: Array = []       # 每音判定：1=准, -1=偏, 用于界面反馈
var _holding := false
var _response_start := 0.0
var _last_onset := 0.0

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_song_player = AudioStreamPlayer.new()
	_song_player.bus = "World"
	_song_player.process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(_song_player)
	_sustain = AudioStreamPlayer.new()
	_sustain.bus = "World"
	_sustain.process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(_sustain)
	_heartbeat = AudioStreamPlayer.new()
	_heartbeat.bus = "World"
	_heartbeat.process_mode = Node.PROCESS_MODE_ALWAYS
	if ResourceLoader.exists("res://resources/audio/amb/amb_heartbeat.wav"):
		_heartbeat.stream = load("res://resources/audio/amb/amb_heartbeat.wav")
		if _heartbeat.stream is AudioStreamWAV:
			(_heartbeat.stream as AudioStreamWAV).loop_mode = AudioStreamWAV.LOOP_FORWARD
	add_child(_heartbeat)

func start() -> void:
	GameState.in_duet = true
	_round = 0
	_passed_rounds = 0
	_cheated = false
	if _heartbeat.stream != null:
		_heartbeat.play()
	_do_round()

func _do_round() -> void:
	if _round >= ROUNDS.size() or _cheated:
		_finish()
		return
	_attempt = 0
	_do_attempt()

func _do_attempt() -> void:
	if _cheated:
		_finish()
		return
	if _attempt >= 2:
		_round += 1
		_do_round()
		return
	_phase = "sing"
	EventBus.duet_started.emit(_round)
	var stream: AudioStream = load(ROUNDS[_round]["audio"])
	_song_player.stream = stream
	_song_player.play()
	await _song_player.finished
	await get_tree().create_timer(0.25).timeout
	if _cheated:
		_finish()
		return

	# 回应阶段
	_phase = "respond"
	_onsets.clear()
	_durations.clear()
	_marks.clear()
	_holding = false
	_response_start = Time.get_ticks_usec() / 1_000_000.0
	var n: int = ROUNDS[_round]["notes"]
	while true:
		await get_tree().process_frame
		if _cheated:
			_finish()
			return
		if _response_done(n) or _response_timeout(n):
			break

	_phase = "judge"
	var passed := _judge(n)
	EventBus.duet_round_finished.emit(_round, passed)
	if passed:
		_passed_rounds += 1
		_attempt = 2  # 跳过第二次
	_attempt += 1
	_do_attempt()

func _response_done(n: int) -> bool:
	return _onsets.size() >= n and not _holding

func _response_timeout(n: int) -> bool:
	var now := Time.get_ticks_usec() / 1_000_000.0
	if _onsets.is_empty():
		return (now - _response_start) > 4.0
	return (now - _last_onset) > 1.2

func _unhandled_input(event: InputEvent) -> void:
	if _phase != "respond":
		return
	if event.is_action_pressed("voice"):
		_on_voice_press()
	elif event.is_action_released("voice"):
		_on_voice_release()
	elif event.is_action_pressed("slot_1") or event.is_action_pressed("slot_2") or event.is_action_pressed("slot_3"):
		_on_cheat()

func _on_voice_press() -> void:
	if _holding:
		return
	_holding = true
	var now := Time.get_ticks_usec() / 1_000_000.0
	# 第 2 个音起：用相邻起音间隔判定「上一个音」的时值
	if not _onsets.is_empty() and _marks.size() < _onsets.size():
		_judge_span(_onsets.size() - 1, now - _onsets[-1])
	_onsets.append(now)
	_last_onset = now
	_sustain.stream = AudioDirector.def_chirp_long.stream
	_sustain.play()
	AudioDirector.play_ui(&"ui_click", -18.0)

func _judge_span(idx: int, actual: float) -> void:
	if idx < 0 or idx >= DURATIONS.size():
		return
	var target: float = float(DURATIONS[idx]) * BEAT
	var ok := absf(actual - target) <= TOL_K * target + TOL_B
	_marks.append(1 if ok else -1)
	EventBus.duet_note_judged.emit(ok, actual - target)

func _on_voice_release() -> void:
	if not _holding:
		return
	_holding = false
	_sustain.stop()
	var now := Time.get_ticks_usec() / 1_000_000.0
	var hold: float = now - float(_onsets[-1])
	_durations.append(hold)
	# 只在「本轮最后一个音」上判尾音时长（避免每敲一下就多判一项）
	var n: int = ROUNDS[_round]["notes"]
	if _onsets.size() >= n and _marks.size() == n - 1:
		_judge_span(n - 1, hold)

func _on_cheat() -> void:
	if _cheated:
		return
	_cheated = true
	_sustain.stop()
	_song_player.stop()

func _judge(n: int) -> bool:
	if _onsets.size() < n:
		return false
	var correct := 0
	# IOI 项：onset[i+1] - onset[i] vs durations[i]*BEAT
	for i in range(n - 1):
		var actual: float = _onsets[i + 1] - _onsets[i]
		var target: float = float(DURATIONS[i]) * BEAT
		if absf(actual - target) <= TOL_K * target + TOL_B:
			correct += 1
	# 尾音时长
	var hold: float = _durations[n - 1] if _durations.size() > n - 1 else 0.0
	var target_hold: float = float(DURATIONS[n - 1]) * BEAT
	if absf(hold - target_hold) <= TOL_K * target_hold + TOL_B:
		correct += 1
	return correct >= int(ROUNDS[_round]["required"])

func _finish() -> void:
	GameState.in_duet = false
	_sustain.stop()
	_song_player.stop()
	_heartbeat.stop()
	var ending_id := "bad_silent"
	if _cheated:
		ending_id = "bad_scare"
	elif _passed_rounds >= 2:
		ending_id = "good"
	var summary := {"ending": ending_id, "passed": _passed_rounds, "cheated": _cheated}
	finished.emit(summary)
	EventBus.duet_finished.emit(summary)
