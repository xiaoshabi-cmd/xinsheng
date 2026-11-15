extends Node
## SoundField —— 声事件登记与查询（S4）。
## 机关用 register_event / recent_events；录音用 nearest_recordable_source。

const EVENT_KEEP_S := 5.0
const RECALL_S := 6.0        # 敲击声可被「回录」的时间窗

var _recordable_sources: Array = []   # 挂 SoundSourceDef 的可录声源节点（SoundSource）
var _recent: Array[SoundEvent] = []

func register_source(node: Node2D) -> void:
	if not _recordable_sources.has(node):
		_recordable_sources.append(node)

func unregister_source(node: Node2D) -> void:
	_recordable_sources.erase(node)

func clear_zone() -> void:
	_recordable_sources.clear()
	_recent.clear()

func register_event(ev: SoundEvent) -> void:
	_recent.append(ev)
	var now := Time.get_ticks_usec()
	while _recent.size() > 0 and (now - _recent[0].timestamp_usec) > int(EVENT_KEEP_S * 1_000_000):
		_recent.pop_front()
	EventBus.sound_emitted.emit(ev)

func recent_events(print_name: StringName = &"", window_s: float = 1.0) -> Array[SoundEvent]:
	var out: Array[SoundEvent] = []
	var cutoff := Time.get_ticks_usec() - int(window_s * 1_000_000)
	for ev in _recent:
		if ev.timestamp_usec >= cutoff and (print_name == &"" or ev.print_name == print_name):
			out.append(ev)
	return out

## 返回最近窗口内「品质最高」的可录声源：{node, def, distance, quality}
func nearest_recordable_source(window_s: float = 3.0) -> Dictionary:
	var result: Dictionary = {}
	if GameState.player == null:
		return result
	var pp: Vector2 = (GameState.player as Node2D).global_position
	var best_q := -1.0
	var cutoff := Time.get_ticks_usec() - int(window_s * 1_000_000)
	for node in _recordable_sources:
		if node == null or not is_instance_valid(node):
			continue
		var def: SoundSourceDef = node.get("def") if node.get("def") != null else null
		if def == null or not def.recordable:
			continue
		var dist: float = pp.distance_to((node as Node2D).global_position)
		if dist > def.radius:
			continue
		var q := clampf(def.quality_cap, 0.0, 1.0) * clampf(1.0 - dist / def.radius, 0.0, 1.0)
		if q > best_q:
			best_q = q
			result = {"node": node, "def": def, "distance": dist, "quality": q}
	return result

## 录音候选：连续声源（水/铁/虫/喜鹊残响）按距离取 Q；
## 敲击类（木/石/水洼/铁皮）必须在最近 RECALL_S 秒内被敲过、且你在它的传播半径内。
## 取分数最高者，返回 {print_name, quality, label, stream}。
func recording_candidate() -> Dictionary:
	if GameState.player == null:
		return {}
	var pp: Vector2 = (GameState.player as Node2D).global_position
	var best: Dictionary = {}
	var best_score := -1.0
	# 1) 连续声源
	for node in _recordable_sources:
		if node == null or not is_instance_valid(node):
			continue
		var def: SoundSourceDef = node.get("def")
		if def == null or not def.recordable:
			continue
		var d: float = pp.distance_to((node as Node2D).global_position)
		if d > def.radius:
			continue
		var q := clampf(1.0 - d / def.radius, 0.0, 1.0) * def.quality_cap
		if q > best_score:
			best_score = q
			best = {"print_name": def.print_name, "quality": q, "label": def.label, "stream": def.stream}
	# 2) 近期被敲响的物件（必须先制造声音）
	var now := Time.get_ticks_usec()
	for ev in _recent:
		if ev.def == null or not ev.def.recordable:
			continue
		var age := (now - ev.timestamp_usec) / 1_000_000.0
		if age > RECALL_S:
			continue
		var d2: float = pp.distance_to(ev.position)
		if d2 > ev.radius:
			continue
		var q2 := clampf(1.0 - d2 / ev.radius, 0.0, 1.0) * ev.def.quality_cap
		var score := q2 * ev.intensity * (1.0 - age / RECALL_S)
		if score > best_score:
			best_score = score
			best = {"print_name": ev.print_name, "quality": q2, "label": ev.def.label, "stream": ev.def.stream}
	return best

## 某个声纹是否在半径内出现过、且强度达标
func last_match(print_name: StringName, at: Vector2, radius: float, min_intensity: float, window_s: float) -> SoundEvent:
	var cutoff := Time.get_ticks_usec() - int(window_s * 1_000_000)
	for i in range(_recent.size() - 1, -1, -1):
		var ev: SoundEvent = _recent[i]
		if ev.timestamp_usec < cutoff:
			break
		if ev.print_name == print_name and ev.intensity >= min_intensity and at.distance_to(ev.position) <= radius:
			return ev
	return null
