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

	# 开始游戏 → Z1
	SceneRouter.start_new_game()
	await get_tree().create_timer(1.4).timeout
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

	if fails.is_empty():
		print("BOOT OK")
	else:
		print("BOOT FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
