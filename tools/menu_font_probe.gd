extends Node
func _ready() -> void:
	call_deferred("_run")
func _run() -> void:
	var main: Node = load("res://main.tscn").instantiate()
	get_tree().root.add_child(main)
	await get_tree().create_timer(0.8).timeout
	var menu: Control = SceneRouter._menu_screen
	var bad: Array = []
	if get_tree().root.theme == null:
		bad.append("no_root_theme")
	for n in menu.find_children("*", "Label", true, false):
		var l := n as Label
		var f := l.get_theme_font("font")
		print("[MF] label '%s' font=%s" % [l.text.substr(0, 8), f.resource_path if f else "null"])
		if f == null or not f.has_char("心".unicode_at(0)):
			bad.append("label:" + l.text.substr(0, 6))
	for n in menu.find_children("*", "Button", true, false):
		var b := n as Button
		var f := b.get_theme_font("font")
		print("[MF] button '%s' font=%s" % [b.text, f.resource_path if f else "null"])
		if f == null or not f.has_char("心".unicode_at(0)):
			bad.append("button:" + b.text)
	print("MENU FONT OK" if bad.is_empty() else "MENU FONT FAIL: " + str(bad))
	get_tree().quit(0 if bad.is_empty() else 1)
