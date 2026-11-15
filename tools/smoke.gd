extends Node
## headless 冒烟测试：autoload 存在性、声事件逻辑、资源与场景加载。

func _ready() -> void:
	var fails := _basic_checks()
	# 延迟一帧，实际把一个房间挂进树里跑一次 _ready 接线
	call_deferred("_deferred_zone_check", fails)

func _basic_checks() -> Array:
	var fails: Array = []
	for a in ["EventBus", "GameState", "AudioDirector", "SoundField", "SceneRouter"]:
		if get_node_or_null("/root/" + a) == null:
			fails.append("autoload:" + a)

	var ev := SoundEvent.new(&"DRUM", 0.7, Vector2.ZERO, 220.0)
	SoundField.register_event(ev)
	if SoundField.last_match(&"DRUM", Vector2.ZERO, 240.0, 0.4, 1.0) == null:
		fails.append("last_match")

	var font := load("res://resources/fonts/ui_sc.otf") as Font
	if font == null:
		fails.append("font")
	else:
		var miss := ""
		for ch in "心声都已变历史●册助挨校逃唧咚第轮回应按住长音":
			if not font.has_char(ch.unicode_at(0)):
				miss += ch
		if miss != "":
			fails.append("font_missing:" + miss)
	if load("res://resources/audio/sfx/sfx_drum_peck.wav") == null:
		fails.append("wav")

	# 美术占位图：数量 + 关键素材可被 Art 接入层命中
	var art_count := 0
	for cat in ["characters", "props", "env", "ui", "fx", "icons"]:
		var dir := DirAccess.open("res://resources/art/" + cat)
		if dir == null:
			fails.append("art_dir:" + cat)
			continue
		for fn in dir.get_files():
			if fn.ends_with(".png"):
				art_count += 1
	if art_count < 50:
		fails.append("art_count=%d" % art_count)
	for pair in [[&"actor_jiu", "characters"], [&"prop_vine_gate", "props"], [&"icon_print_chirp", "icons"]]:
		if not Art.has(pair[0], pair[1]):
			fails.append("art_miss:" + String(pair[0]))

	for z in ["z1_slope", "z2_moss", "z3_hollow", "z4_ridge", "z5_ford", "z6_grove", "player"]:
		var path := "res://scenes/zones/%s.tscn" % z if z != "player" else "res://scenes/actors/player.tscn"
		var scene: PackedScene = load(path)
		if scene == null:
			fails.append("load:" + z)
			continue
		var node: Node = scene.instantiate()
		if node == null:
			fails.append("instantiate:" + z)
		else:
			node.free()
	return fails

func _deferred_zone_check(fails: Array) -> void:
	var scene: PackedScene = load("res://scenes/zones/z1_slope.tscn")
	if scene:
		var z: Node = scene.instantiate()
		get_tree().root.add_child(z)
		await get_tree().process_frame
		if not is_instance_valid(z):
			fails.append("zone_ready")
	_finish(fails)

func _finish(fails: Array) -> void:
	if fails.is_empty():
		print("SMOKE OK")
	else:
		print("SMOKE FAIL:", fails)
	get_tree().quit(0 if fails.is_empty() else 1)
