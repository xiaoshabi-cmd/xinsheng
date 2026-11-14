class_name MegaphoneItem
extends Node2D
## 地上的电喇叭，按 K 拾取（口衔），之后消失。

@export var label := "电喇叭"

func _ready() -> void:
	add_to_group("interactable")
	var vis := Placeholders.sprite(Color("#F2C14E"), Vector2(40, 40))
	add_child(vis)
	var tip := Label.new()
	tip.text = "电喇叭"
	tip.add_theme_font_size_override("font_size", 12)
	tip.position = Vector2(-24, 28)
	add_child(tip)

func get_interact_label() -> String:
	return label

func interact(_player: Node) -> void:
	GameState.equip_megaphone(true)
	# 播一段拾取提示（气泡由 HUD/房间处理）
	queue_free()
