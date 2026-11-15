class_name Prop
extends Node2D
## 可啄击物件（非阻挡）。玩家在 90px 内按 K 触发，发出 def 声纹的一次声事件。

@export var def: SoundSourceDef
@export var label := ""
@export var color: Color = Color("#A9835B")
@export var size: Vector2 = Vector2(48, 48)
@export var circle := false
@export var art_id: StringName = &""

var _cooldown_until := 0.0

func _ready() -> void:
	add_to_group("interactable")
	add_child(Art.sprite(art_id, "props", color, size, circle))

func get_interact_label() -> String:
	return label if label != "" else (def.label if def else "")

func interact(_player: Node) -> void:
	var now := Time.get_ticks_usec() / 1_000_000.0
	if now < _cooldown_until:
		return
	_cooldown_until = now + (def.cooldown if def else 0.6)
	if def:
		AudioDirector.emit_sound(def, global_position)

func _print_color(p: StringName) -> Color:
	return Color("#8A6B4F")
