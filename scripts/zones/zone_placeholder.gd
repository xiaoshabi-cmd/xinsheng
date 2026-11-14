extends Zone
## 占位房间（Z4/Z5/Z6，MVP 范围外）。

func _setup() -> void:
	add_label(Vector2(480, 320), display_name + "（开发中）", 30)
	add_label(Vector2(460, 380), "MVP 至此 · Esc 返回主菜单", 16, Color("#9FB3AC"))
