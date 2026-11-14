class_name RecordingSlot
extends Resource
## 电喇叭的单个录音槽（契约）：声纹 + 品质 + 时长 + 噪杂标记 + 运行时音频。

@export var print_name: StringName = &""
@export var quality: float = 0.0
@export var duration: float = 0.0
@export var noisy: bool = false
var stream: AudioStream          # 仅运行时，不存档
var label: String = ""

func is_empty() -> bool:
	return print_name == &""

func quality_label() -> String:
	if is_empty():
		return "—"
	if noisy or quality < 0.50:
		return "噪杂"
	if quality >= 0.85:
		return "清晰"
	if quality >= 0.70:
		return "可用"
	return "勉强"
