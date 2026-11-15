extends Node
## 主场景根：WorldRoot / UIRoot / FadeRect，交给 SceneRouter 接管。

var world_root: Node2D
var ui_root: CanvasLayer
var fade_rect: ColorRect

func _ready() -> void:
	_install_global_font()
	world_root = Node2D.new()
	add_child(world_root)

	ui_root = CanvasLayer.new()
	ui_root.layer = 20
	add_child(ui_root)

	fade_rect = ColorRect.new()
	fade_rect.color = Color(0, 0, 0, 1)
	fade_rect.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	fade_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	fade_rect.z_index = 100
	ui_root.add_child(fade_rect)

	SceneRouter.bind_roots(world_root, ui_root, fade_rect)
	SceneRouter.boot_to_main_menu()

## 把 CJK 子集设成全局主题默认字体，避免任何「忘了给 Control 设字体」的地方出现方框。
func _install_global_font() -> void:
	var font := load("res://resources/fonts/ui_sc.otf") as Font
	if font == null:
		push_warning("ui_sc.otf 加载失败，中文会显示为方框")
		return
	var th := Theme.new()
	th.default_font = font
	th.default_font_size = 16
	# 显式给常用控件类型挂上字体，保证 get_theme_font("font") 与渲染都拿得到 CJK 字形
	for t in ["Label", "Button", "RichTextLabel", "LineEdit", "CheckBox", "ItemList", "PopupMenu"]:
		th.set_font("font", t, font)
	get_tree().root.theme = th
