class_name MegaphoneItem
extends Node2D
## 地上的电喇叭，按 K 拾取（口衔），之后消失。

@export var label := "电喇叭"

func _ready() -> void:
	add_to_group("interactable")
	var vis := Art.sprite(&"prop_megaphone", "props", Color("#F2C14E"), Vector2(40, 40))
	add_child(vis)
	var tip := Label.new()
	tip.text = "电喇叭"
	tip.add_theme_font_size_override("font_size", 12)
	var f: Font = load("res://resources/fonts/ui_sc.otf")
	if f:
		tip.add_theme_font_override("font", f)
	tip.position = Vector2(-24, 28)
	add_child(tip)

func get_interact_label() -> String:
	return label

func interact(_player: Node) -> void:
	AudioDirector.play_ui(&"sfx_pickup", -4.0)
	GameState.equip_megaphone(true)
	# 每局只播一次：后续捡起/放下不再重复弹对话
	if not GameState.has_flag(&"megaphone_intro_shown"):
		GameState.set_flag(&"megaphone_intro_shown")
		EventBus.dialogue_requested.emit([
			["啾", "……什么东西。"],
			["啾", "这也太像它了。"],
			["啾", "按下去……就会记住？"],
		])
	queue_free()
