extends Node
## 回归：启动黑幕淡出 + 主菜单铺满 + 进入 Z1 后玩家/房间就位。

func _ready() -> void:
	call_deferred("_run")

func _run() -> void:
	var fails: Array = []
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(1.2).timeout

	var fr: ColorRect = SceneRouter.fade_rect
	var menu: Control = SceneRouter._menu_screen
	var msize := menu.size if menu != null else Vector2.ZERO
	print("BOOT alpha=%.2f menu_visible=%s menu_size=%s" % [
		fr.color.a, menu != null and menu.visible, msize])
	if fr.color.a >= 0.1:
		fails.append("fade_not_cleared")
	if menu == null or not menu.visible or msize.x < 100.0:
		fails.append("menu_layout")

	# 开始游戏 → 跳过开场过场 → Z1
	SceneRouter.start_new_game()
	await get_tree().create_timer(0.6).timeout
	await _skip_cutscene()
	await get_tree().create_timer(2.0).timeout
	if SceneRouter.current_zone == null:
		fails.append("no_zone")
	if GameState.player == null:
		fails.append("no_player")
	else:
		var p := (GameState.player as Node2D).global_position
		print("ZONE player_pos=%s" % str(p))
		if p.distance_to(Vector2(160, 600)) > 140.0:
			fails.append("player_spawn")
	if SceneRouter.fade_rect.color.a >= 0.1:
		fails.append("zone_fade_stuck")

	# 全局字体：root 主题必须带 CJK 字体，且房间标签能解析到它
	var th := get_tree().root.theme
	if th == null or th.default_font == null:
		fails.append("no_global_font")
	else:
		var lbl: Label = null
		for n in SceneRouter.current_zone.find_children("*", "Label", true, false):
			lbl = n
			break
		if lbl == null:
			fails.append("no_zone_label")
		else:
			var lf := lbl.get_theme_font("font")
			if lf == null or not lf.has_char("断".unicode_at(0)):				fails.append("label_font")

	# 关卡标题：进入时浮现，随后自动淡出移除
	var title: Label = null
	for n in SceneRouter.current_zone.find_children("*", "Label", true, false):
		var l := n as Label
		if l.text.begins_with("Z1"):
			title = l
			break
	if title == null:
		fails.append("no_zone_title")
	else:
		await get_tree().create_timer(0.9).timeout
		print("[TITLE] alpha_after_in=%.2f" % title.modulate.a)
		if title.modulate.a < 0.6:
			fails.append("title_not_shown")
		await get_tree().create_timer(3.4).timeout
		if is_instance_valid(title) and title.is_inside_tree():
			fails.append("title_not_faded_out")

	if fails.is_empty():
		print("BOOT OK")
	else:
		print("BOOT FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)

func _skip_cutscene() -> void:
	var ev := InputEventKey.new(); ev.physical_keycode = KEY_ESCAPE; ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	var up := InputEventKey.new(); up.physical_keycode = KEY_ESCAPE; up.pressed = false
	Input.parse_input_event(up)
	await get_tree().process_frame
