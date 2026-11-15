class_name SoundSourceDef
extends Resource
## 声源定义（契约，数据驱动）：声纹、强度、半径、音色、可录性与品质上限。
## 与 06 §1 声纹表、05 §2 声事件表一致。

@export var id: StringName = &""
@export var print_name: StringName = &""      # CHIRP/DRUM/CLICK/WATER/METAL/MAGPIE/CROW/INSECT
@export var intensity: float = 0.7            # 播放/事件的基准强度
@export var radius: float = 220.0             # 录音/判定半径 R（Q 用这个）
@export var play_radius: float = 0.0          # 播放半径；0 = 沿用 radius。环境循环可放大，避免房间另一头完全静音
@export var cooldown: float = 0.6             # 玩家制造同类事件的冷却（秒）
@export var recordable: bool = true           # 是否可作为录音声纹来源
@export var quality_cap: float = 0.95         # Q_max
@export var stream: AudioStream               # 音色（可空；空则静默）
@export var loop: bool = false                # 环境声源循环播放
@export var label: String = ""                # 玩家可见名（HUD 交互提示）
