extends Control
## 结局演出（S10）：好结局 / 坏结局·沉默 / 坏结局·惊飞，字幕 + 回主菜单。

const FONT_PATH := "res://resources/fonts/ui_sc.otf"

const ENDINGS := {
	"good": {"title": "心声不必都变历史", "sub": "「你的声音，就是你的翅膀。」"},
	"bad_silent": {"title": "心声都已变历史", "sub": "「我录下来了……可是没有人回答。」"},
	"bad_scare": {"title": "心声都已变历史", "sub": "「这不是你的声音。……走。」"},
}

var _title: Label
var _sub: Label

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_theme_font_override("font", load(FONT_PATH))

	var bg := ColorRect.new()
	bg.color = Color("#0E1412")
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(bg)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 28)
	center.add_child(v)

	_title = Label.new()
	_title.add_theme_font_size_override("font_size", 52)
	_title.add_theme_color_override("font_color", Color("#E58A9C"))
	_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(_title)

	_sub = Label.new()
	_sub.add_theme_font_size_override("font_size", 22)
	_sub.add_theme_color_override("font_color", Color("#9FB3AC"))
	_sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(_sub)

	var b := Button.new()
	b.text = "回主菜单"
	b.custom_minimum_size = Vector2(240, 48)
	b.add_theme_font_size_override("font_size", 18)
	b.pressed.connect(func() -> void: SceneRouter.boot_to_main_menu())
	v.add_child(b)

func show_ending(id: String) -> void:
	var d: Dictionary = ENDINGS.get(id, ENDINGS["bad_silent"])
	_title.text = d["title"]
	_sub.text = d["sub"]
	visible = true
