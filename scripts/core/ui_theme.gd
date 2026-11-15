class_name UITheme
extends RefCounted
## 统一的 UI 主题：CJK 字体 + 字号。
## 注意：`add_theme_font_override` 只作用于当个控件，**不会传给子节点**；
## 必须把 Theme 资源挂到根 Control 的 `theme` 属性上，子节点才会继承。

static var _theme: Theme

static func get_theme() -> Theme:
	if _theme != null:
		return _theme
	_theme = Theme.new()
	var f := load("res://resources/fonts/ui_sc.otf") as Font
	if f == null:
		push_warning("ui_sc.otf 缺失，中文会显示为方框")
		return _theme
	_theme.default_font = f
	_theme.default_font_size = 16
	for t in ["Label", "Button", "RichTextLabel", "LineEdit", "CheckBox", "ItemList", "PopupMenu", "OptionButton", "HSlider"]:
		_theme.set_font("font", t, f)
	return _theme
