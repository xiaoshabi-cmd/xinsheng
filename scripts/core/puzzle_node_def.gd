class_name PuzzleNodeDef
extends Resource
## 机关定义（契约，数据驱动）：认哪些声纹、多响、多近、要不要时序窗口。

@export var id: StringName = &""
@export var accept: Array[StringName] = []   # 需要的声纹（多元素 = 需要在窗口内各出现一次）
@export var min_intensity: float = 0.5       # 强度阈值
@export var listen_radius: float = 240.0     # 收听半径
@export var window_s: float = 0.0            # 时序窗口（0 = 不要求时序）
@export var one_shot: bool = true            # true = 解开后永久
@export var hold_s: float = 0.0              # >0 = 开启后 hold_s 秒自动关闭（回声花）
@export var riddle: String = ""              # 未解开时的交互提示
