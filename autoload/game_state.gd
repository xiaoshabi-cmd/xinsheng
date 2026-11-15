extends Node
## GameState —— 全局进度状态（S0）。房间门禁标记、道具、3 个录音槽、当前房间。

const SLOT_COUNT := 3
const SAVE_PATH := "user://save.json"

var zone_id: StringName = &""
var flags: Dictionary = {}
var megaphone: bool = false
var slots: Array[RecordingSlot] = []
var last_spawn: StringName = &"default"
var player: Node = null               # 当前玩家节点（SceneRouter 注入）
var in_duet: bool = false             # 对唱进行中（由 DuetJudge 接管 J 发声）
var in_dialogue: bool = false          # 对话气泡显示中（锁定移动与操作）
var in_ui: bool = false                 # 槽位选择等模态 UI 打开中（锁定操作）

func _ready() -> void:
	for i in SLOT_COUNT:
		slots.append(RecordingSlot.new())

func has_flag(key: StringName) -> bool:
	return flags.get(String(key), false) == true

func set_flag(key: StringName, value: bool = true) -> void:
	flags[String(key)] = value
	EventBus.state_changed.emit(key, value)

func equip_megaphone(on: bool) -> void:
	if megaphone == on:
		return
	megaphone = on
	EventBus.megaphone_equipped.emit(on)

func set_slot(index: int, slot: RecordingSlot) -> void:
	if index < 0 or index >= SLOT_COUNT:
		return
	slots[index] = slot
	EventBus.slot_changed.emit(index, slot)

func get_slot(index: int) -> RecordingSlot:
	if index < 0 or index >= SLOT_COUNT:
		return null
	return slots[index]

func reset_run(new_game: bool) -> void:
	flags.clear()
	megaphone = false
	for i in SLOT_COUNT:
		set_slot(i, RecordingSlot.new())
	zone_id = &""
	last_spawn = &"default"
	if new_game:
		save_game()

func save_game() -> void:
	var data := {
		"zone_id": String(zone_id),
		"last_spawn": String(last_spawn),
		"flags": flags,
		"megaphone": megaphone,
		"slots": [],
	}
	for i in SLOT_COUNT:
		var s: RecordingSlot = slots[i]
		data["slots"].append({
			"print": String(s.print_name),
			"quality": s.quality,
			"duration": s.duration,
			"noisy": s.noisy,
			"label": s.label,
		})
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(data))
		f.close()

func load_game() -> bool:
	if not FileAccess.file_exists(SAVE_PATH):
		return false
	var f := FileAccess.open(SAVE_PATH, FileAccess.READ)
	if not f:
		return false
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if typeof(parsed) != TYPE_DICTIONARY:
		return false
	var data: Dictionary = parsed
	zone_id = StringName(str(data.get("zone_id", "")))
	last_spawn = StringName(str(data.get("last_spawn", "default")))
	flags = data.get("flags", {})
	megaphone = bool(data.get("megaphone", false))
	var arr: Array = data.get("slots", [])
	for i in SLOT_COUNT:
		var s := RecordingSlot.new()
		if i < arr.size() and typeof(arr[i]) == TYPE_DICTIONARY:
			var d: Dictionary = arr[i]
			s.print_name = StringName(str(d.get("print", "")))
			s.quality = float(d.get("quality", 0.0))
			s.duration = float(d.get("duration", 0.0))
			s.noisy = bool(d.get("noisy", false))
			s.label = str(d.get("label", ""))
		set_slot(i, s)
	return true
