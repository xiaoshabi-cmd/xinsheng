extends Node
## 主场景根：WorldRoot / UIRoot / FadeRect，交给 SceneRouter 接管。

var world_root: Node2D
var ui_root: CanvasLayer
var fade_rect: ColorRect

func _ready() -> void:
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
