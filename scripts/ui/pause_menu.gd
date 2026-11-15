extends Control
## 暂停菜单（S9）：继续 / 回主菜单 / 退出。Esc 恢复。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	theme = UITheme.get_theme()  # 必须用 Theme 资源，才会传给子节点

	var dim := ColorRect.new()
	dim.color = Color(0, 0, 0, 0.6)
	dim.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(dim)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var panel := PanelContainer.new()
	center.add_child(panel)

	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 16)
	panel.add_child(v)

	var t := Label.new()
	t.text = "暂停"
	t.add_theme_font_size_override("font_size", 30)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(t)

	v.add_child(_btn("继续", func() -> void: SceneRouter.request_pause(false)))
	v.add_child(_btn("回主菜单", _to_menu))
	v.add_child(_btn("退出游戏", func() -> void: get_tree().quit()))

func _btn(text: String, cb: Callable) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = Vector2(240, 46)
	b.add_theme_font_size_override("font_size", 18)
	b.pressed.connect(func() -> void:
		AudioDirector.play_ui(&"ui_click", -6.0)
		cb.call())
	b.mouse_entered.connect(func() -> void: AudioDirector.play_ui(&"ui_hover", -10.0))
	return b

func _to_menu() -> void:
	SceneRouter.request_pause(false)
	SceneRouter.boot_to_main_menu()

func _unhandled_input(event: InputEvent) -> void:
	if visible and event.is_action_pressed("pause"):
		AudioDirector.play_ui(&"ui_back", -8.0)
		SceneRouter.request_pause(false)
		get_viewport().set_input_as_handled()
