extends Node
## 回归：拾电喇叭的 CUT_02 每局只播一次；房间名用字在字体里。

func _ready() -> void:
	call_deferred("_run")

func _find_item() -> Node:
	for n in get_tree().get_nodes_in_group("interactable"):
		if n is MegaphoneItem:
			return n
	return null

func _press(code: Key) -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = code; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = code; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame

func _run() -> void:
	var fails: Array = []

	# 最小 UI：一个 CanvasLayer + 过场播放器
	var ui := CanvasLayer.new()
	get_tree().root.add_child(ui)
	var cp: Node = load("res://scenes/ui/cutscene_player.tscn").instantiate()
	ui.add_child(cp)
	SceneRouter.ui_root = ui

	var zone: Node = load("res://scenes/zones/z3_hollow.tscn").instantiate()
	get_tree().root.add_child(zone)
	var player: Node2D = load("res://scenes/actors/player.tscn").instantiate()
	get_tree().root.add_child(player)
	player.global_position = Vector2(300, 560)
	AudioDirector.set_listener(player)
	await get_tree().process_frame

	# 第一次拾取 → 播 CUT_02
	var item := _find_item()
	if item == null:
		fails.append("no_item")
	else:
		item.interact(player)
	await get_tree().process_frame
	await get_tree().create_timer(0.2).timeout
	print("[MEGA] 第一次拾取 cutscene_active=%s" % cp.is_active())
	if not cp.is_active():
		fails.append("cutscene_not_played")

	# 跳过
	await _press(KEY_ESCAPE)
	await get_tree().create_timer(0.7).timeout
	print("[MEGA] 跳过后 active=%s" % cp.is_active())
	if cp.is_active():
		fails.append("cutscene_not_skipped")

	# 放下再拾取 → 不应再次播放
	player._drop_megaphone()
	await get_tree().process_frame
	var item2 := _find_item()
	if item2 == null:
		fails.append("no_item2")
	else:
		item2.interact(player)
	await get_tree().process_frame
	await get_tree().create_timer(0.2).timeout
	print("[MEGA] 第二次拾取 cutscene_active=%s" % cp.is_active())
	if cp.is_active():
		fails.append("cutscene_repeated")

	# 字体：房间名用字必须可渲染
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
