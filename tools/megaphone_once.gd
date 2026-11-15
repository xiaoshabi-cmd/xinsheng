extends Node
## 回归：电喇叭开场对话每局只触发一次；房间标签用的是 CJK 字体。

var _dlg := 0

func _ready() -> void:
	call_deferred("_run")

func _find_item() -> Node:
	for n in get_tree().get_nodes_in_group("interactable"):
		if n is MegaphoneItem:
			return n
	return null

func _run() -> void:
	var fails: Array = []
	var zone: Node = load("res://scenes/zones/z3_hollow.tscn").instantiate()
	get_tree().root.add_child(zone)
	var player: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(player)
	player.global_position = Vector2(300, 560)
	AudioDirector.set_listener(player)
	await get_tree().process_frame

	EventBus.dialogue_requested.connect(func(_l): _dlg += 1)

	# 第一次拾取
	var item := _find_item()
	if item == null:
		fails.append("no_item")
	else:
		item.interact(player)
	await get_tree().process_frame
	print("[MEGA] 第一次拾取后 dialogue=%d" % _dlg)
	if _dlg != 1:
		fails.append("first=%d" % _dlg)

	# 放下再拾取
	player._drop_megaphone()
	await get_tree().process_frame
	var item2 := _find_item()
	if item2 == null:
		fails.append("no_item2")
	else:
		item2.interact(player)
	await get_tree().process_frame
	print("[MEGA] 第二次拾取后 dialogue=%d" % _dlg)
	if _dlg != 1:
		fails.append("repeat=%d" % _dlg)

	# 字体：子集必须包含所有房间名用字
	var f := load("res://resources/fonts/ui_sc.otf") as Font
	if f == null:
		fails.append("no_font")
	else:
		var miss := ""
		for ch in "断羽坡苔藓谷声纹渡口对岸鹊林电喇叭":
			if not f.has_char(ch.unicode_at(0)):
				miss += ch
		if miss != "":
			fails.append("font:" + miss)

	if fails.is_empty():
		print("MEGAPHONE OK")
	else:
		print("MEGAPHONE FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
