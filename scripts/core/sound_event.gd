class_name SoundEvent
extends RefCounted
## 一次「发声」的运行时值对象：声纹 + 强度 + 坐标 + 传播半径 + 时间戳。
## 全游戏所有机关判定的唯一依据（见 05/06）。

var print_name: StringName = &""      # 声纹：CHIRP/DRUM/CLICK/WATER/METAL/MAGPIE/CROW/INSECT
var intensity: float = 0.0            # 强度 0..1
var position: Vector2 = Vector2.ZERO  # 声事件世界坐标
var radius: float = 200.0             # 传播半径 R
var timestamp_usec: int = 0
var source_key: StringName = &""      # 来源标识（用于调试与排除自反馈）
var def: SoundSourceDef = null        # 产生它的声源定义（录音时要取 print/Q/stream）

func _init(p_print: StringName = &"", p_intensity: float = 0.0,
		p_pos: Vector2 = Vector2.ZERO, p_radius: float = 200.0,
		p_key: StringName = &"", p_def: SoundSourceDef = null) -> void:
	print_name = p_print
	intensity = p_intensity
	position = p_pos
	radius = p_radius
	source_key = p_key
	timestamp_usec = Time.get_ticks_usec()
	def = p_def
