extends Node
## EventBus —— 全局信号（S0 契约，冻结）。
## 跨层通知只走这里，禁止跨场景的相对路径 get_node 硬引用。

# 世界
signal sound_emitted(event: SoundEvent)
signal zone_entered(zone_id: StringName, spawn_id: StringName)
signal zone_exited(zone_id: StringName)
signal interact_target_changed(target_key: StringName)

# 玩法
signal megaphone_equipped(equipped: bool)
signal slot_changed(index: int, slot: RecordingSlot)
signal recording_started(index: int)
signal recording_finished(index: int, slot: RecordingSlot)
signal playback_started(index: int, slot: RecordingSlot)
signal puzzle_activated(puzzle_id: StringName)
signal puzzle_rejected(puzzle_id: StringName, reason: StringName)
signal danger_changed(value: float)

# 叙事
signal dialogue_requested(lines: Array)
signal dialogue_finished(dialogue_id: StringName)
signal cutscene_requested(cutscene_id: StringName)
signal duet_started(round_index: int)
signal duet_note_judged(ok: bool, offset_s: float)
signal duet_round_finished(round_index: int, passed: bool)
signal duet_finished(summary: Dictionary)
signal ending_requested(ending_id: StringName)

# 系统
signal hint_requested(level: int, target_key: StringName)
signal state_changed(key: StringName, value: Variant)
