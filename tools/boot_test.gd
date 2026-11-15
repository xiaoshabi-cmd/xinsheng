extends Node
## 验证：启动后黑幕必须淡出、主菜单可见。
func _ready() -> void:
	call_deferred("_run")

func _run() -> void:
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(1.2).timeout
	var fr: ColorRect = SceneRouter.fade_rect
	var a := fr.color.a
	var menu_ok := SceneRouter._menu_screen != null and SceneRouter._menu_screen.visible
	print("BOOT alpha=%.2f menu_visible=%s" % [a, menu_ok])
	if a < 0.1 and menu_ok:
		print("BOOT OK")
	else:
		print("BOOT FAIL")
	get_tree().quit(0 if (a < 0.1 and menu_ok) else 1)
