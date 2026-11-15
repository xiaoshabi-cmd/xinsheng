extends Control
## 主菜单（S9）：标题 + 开始游戏（含继续上次）/ 设置 / 退出。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

var _settings: Control
var _continue_panel: Control
var _bgm: AudioStreamPlayer

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	theme = UITheme.get_theme()  # 必须用 Theme 资源，才会传给子节点

	var bg := ColorRect.new()
	bg.color = Color("#0E1412")
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(bg)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 22)
	center.add_child(vbox)

	var title := Label.new()
	title.text = "心声都已变历史"
	title.add_theme_font_size_override("font_size", 60)
	title.add_theme_color_override("font_color", Color("#F2C14E"))
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	vbox.add_child(title)

	var sub := Label.new()
	sub.text = "主题「声」 · 2D 解谜"
	sub.add_theme_font_size_override("font_size", 16)
	sub.add_theme_color_override("font_color", Color("#9FB3AC"))
	sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	vbox.add_child(sub)

	vbox.add_child(_spacer(24))
	vbox.add_child(_btn("开始游戏", _on_start))
	vbox.add_child(_btn("设置", _on_settings))
	vbox.add_child(_btn("退出游戏", _on_quit))

	_settings = _build_settings()
	_settings.visible = false
	add_child(_settings)

	_continue_panel = _build_continue()
	_continue_panel.visible = false
	add_child(_continue_panel)

	# 主题曲（循环，Music 总线；进地图时由 SceneRouter 停掉并淡出）
	_setup_music()
	play_music()
	AudioDirector.fade_music(0.0)

func _setup_music() -> void:
	if _bgm != null:
		return
	_bgm = AudioStreamPlayer.new()
	_bgm.bus = "Music"
	if ResourceLoader.exists("res://resources/audio/bgm/bgm_title.wav"):
		_bgm.stream = load("res://resources/audio/bgm/bgm_title.wav")
		if _bgm.stream is AudioStreamWAV:
			(_bgm.stream as AudioStreamWAV).loop_mode = AudioStreamWAV.LOOP_FORWARD
	add_child(_bgm)

func play_music() -> void:
	if _bgm != null and _bgm.stream != null and not _bgm.playing:
		_bgm.play()

func stop_music() -> void:
	if _bgm != null:
		_bgm.stop()

func _spacer(h: float) -> Control:
	var c := Control.new()
	c.custom_minimum_size = Vector2(0, h)
	return c

func _btn(text: String, cb: Callable) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = Vector2(260, 48)
	b.add_theme_font_size_override("font_size", 20)
	b.pressed.connect(func() -> void:
		AudioDirector.play_ui(&"ui_click", -6.0)
		cb.call())
	b.mouse_entered.connect(func() -> void: AudioDirector.play_ui(&"ui_hover", -10.0))
	return b

func _on_start() -> void:
	if FileAccess.file_exists(GameState.SAVE_PATH):
		_continue_panel.visible = true
	else:
		SceneRouter.start_new_game()

func _on_quit() -> void:
	get_tree().quit()

func _on_settings() -> void:
	_settings.visible = not _settings.visible

func _build_settings() -> Control:
	var overlay := ColorRect.new()
	overlay.color = Color(0, 0, 0, 0.6)
	overlay.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(center)
	var panel := PanelContainer.new()
	center.add_child(panel)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 14)
	panel.add_child(v)
	var t := Label.new()
	t.text = "设置"
	t.add_theme_font_size_override("font_size", 24)
	v.add_child(t)
	v.add_child(_vol_row("主音量", "Master", 0.8))
	v.add_child(_vol_row("环境音", "World", 1.0))
	v.add_child(_vol_row("音乐", "Music", 1.0))
	v.add_child(_btn("关闭", func() -> void: _settings.visible = false))
	overlay.visible = false
	return overlay

func _vol_row(label: String, bus: String, default: float) -> HBoxContainer:
	var h := HBoxContainer.new()
	var l := Label.new()
	l.text = label
	l.custom_minimum_size = Vector2(80, 0)
	h.add_child(l)
	var s := HSlider.new()
	s.min_value = 0.0
	s.max_value = 1.0
	s.value = default
	s.custom_minimum_size = Vector2(200, 0)
	s.value_changed.connect(func(v: float) -> void:
		var idx := AudioServer.get_bus_index(bus)
		if idx >= 0:
			AudioServer.set_bus_volume_db(idx, linear_to_db(maxf(0.0001, v)))
	)
	h.add_child(s)
	return h

func _build_continue() -> Control:
	var overlay := ColorRect.new()
	overlay.color = Color(0, 0, 0, 0.6)
	overlay.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(center)
	var panel := PanelContainer.new()
	center.add_child(panel)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 14)
	panel.add_child(v)
	var t := Label.new()
	t.text = "检测到存档"
	t.add_theme_font_size_override("font_size", 24)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(t)
	v.add_child(_btn("继续上次", func() -> void: SceneRouter.continue_game()))
	v.add_child(_btn("重新开始", func() -> void: SceneRouter.start_new_game()))
	v.add_child(_btn("取消", func() -> void: _continue_panel.visible = false))
	overlay.visible = false
	return overlay
