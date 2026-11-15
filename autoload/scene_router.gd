extends Node
## SceneRouter —— 场景切换、淡入淡出、暂停、菜单/地图流转（S0/S8）。

const ZONES := {
	"z1": "res://scenes/zones/z1_slope.tscn",
	"z2": "res://scenes/zones/z2_moss.tscn",
	"z3": "res://scenes/zones/z3_hollow.tscn",
	"z4": "res://scenes/zones/z4_ridge.tscn",
	"z5": "res://scenes/zones/z5_ford.tscn",
	"z6": "res://scenes/zones/z6_grove.tscn",
}

var world_root: Node2D
var ui_root: CanvasLayer
var fade_rect: ColorRect
var player: Node = null
var current_zone: Node = null
var _menu_screen: Control = null
var _hud: CanvasLayer = null
var _pause_menu: Control = null
var _ending_overlay: Control = null
var _fading := false

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_setup_input()

func _setup_input() -> void:
	_add("move_up", [KEY_W, KEY_UP])
	_add("move_down", [KEY_S, KEY_DOWN])
	_add("move_left", [KEY_A, KEY_LEFT])
	_add("move_right", [KEY_D, KEY_RIGHT])
	_add("voice", [KEY_J])
	_add("peck_pickup", [KEY_K])
	_add("record", [KEY_L])
	_add("slot_1", [KEY_1])
	_add("slot_2", [KEY_2])
	_add("slot_3", [KEY_3])
	_add("map", [KEY_M])
	_add("pause", [KEY_ESCAPE])
	_add("advance", [KEY_SPACE, KEY_ENTER])

func _add(name: String, keys: Array) -> void:
	if not InputMap.has_action(name):
		InputMap.add_action(name)
	for k in keys:
		var ev := InputEventKey.new()
		ev.physical_keycode = k as Key
		InputMap.action_add_event(name, ev)

func bind_roots(world: Node2D, ui: CanvasLayer, fade: ColorRect) -> void:
	world_root = world
	ui_root = ui
	fade_rect = fade

func _fade(alpha: float, time_s: float, then: Callable = Callable()) -> void:
	_fading = true
	fade_rect.mouse_filter = Control.MOUSE_FILTER_STOP
	var t := fade_rect.create_tween()
	t.tween_property(fade_rect, "color:a", alpha, time_s)
	t.finished.connect(func() -> void:
		_fading = false
		if alpha <= 0.0:
			fade_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
		if then.is_valid():
			then.call()
	)

func boot_to_main_menu() -> void:
	_clear_zone()
	_setup_ui()
	_show_main_menu()
	AudioDirector.fade_music(0.0)
	_fade(0.0, 0.4)  # 必须把开局的黑幕淡出，否则一直黑屏

func start_new_game() -> void:
	GameState.reset_run(true)
	play_cutscene(&"cut_01", func() -> void:
		goto_zone(&"z1", &"spawn")
	)

func continue_game() -> void:
	if GameState.load_game():
		var z := GameState.zone_id
		goto_zone(z if z != &"" else &"z1", GameState.last_spawn)
	else:
		start_new_game()

func goto_zone(zone_id: StringName, spawn_id: StringName = &"spawn") -> void:
	_fade(1.0, 0.3, func() -> void:
		_clear_zone()
		if _menu_screen != null and _menu_screen.has_method("stop_music"):
			_menu_screen.stop_music()
		_hide_menu()
		var path: String = ZONES.get(String(zone_id), "")
		if path == "":
			path = ZONES["z1"]
		var scene: PackedScene = load(path)
		# 关键：建新场景前先把玩家挪出所有出口范围。
		# 否则新场景出口若与旧场景出口同坐标，Area2D 会在创建瞬间误判重叠而连跳两关。
		if player != null and is_instance_valid(player):
			(player as Node2D).global_position = Vector2(-10000, -10000)
		current_zone = scene.instantiate()
		world_root.add_child(current_zone)
		_spawn_player(spawn_id)
		GameState.zone_id = zone_id
		GameState.last_spawn = spawn_id
		GameState.save_game()
		AudioDirector.fade_music(-60.0, 0.6)
		EventBus.zone_entered.emit(zone_id, spawn_id)
		_fade(0.0, 0.3)
	)

func _spawn_player(spawn_id: StringName) -> void:
	if player == null:
		var pscene: PackedScene = load("res://scenes/actors/player.tscn")
		player = pscene.instantiate()
		world_root.add_child(player)
		AudioDirector.set_listener(player as Node2D)
	elif player.get_parent() != world_root:
		world_root.add_child(player)
	world_root.move_child(player, world_root.get_child_count() - 1)
	var pos := Vector2(160, 600)
	var marker: Node = current_zone.get_node_or_null("Spawns/" + String(spawn_id)) if current_zone else null
	if marker == null and current_zone:
		marker = current_zone.get_node_or_null("Spawns")
	if marker != null:
		pos = (marker as Node2D).global_position
	(player as Node2D).global_position = pos

func _clear_zone() -> void:
	SoundField.clear_zone()
	if current_zone != null and is_instance_valid(current_zone):
		current_zone.queue_free()
	current_zone = null

func request_pause(on: bool) -> void:
	if on:
		if _pause_menu == null:
			return
		get_tree().paused = true
		_pause_menu.visible = true
		AudioServer.set_bus_volume_db(AudioServer.get_bus_index("World"), -12.0)
	else:
		get_tree().paused = false
		if _pause_menu != null:
			_pause_menu.visible = false
		AudioServer.set_bus_volume_db(AudioServer.get_bus_index("World"), 0.0)

## 播放黑屏文本过场；结束后执行 then（如果正在过场则忽略新的请求）
func play_cutscene(cutscene_id: StringName, then: Callable = Callable()) -> void:
	var cp := ui_root.get_node_or_null("CutscenePlayer") if ui_root != null else null
	if cp == null:
		if then.is_valid():
			then.call()
		return
	if cp.is_active():
		return
	_hide_menu()
	if _menu_screen != null and _menu_screen.has_method("stop_music"):
		_menu_screen.stop_music()
	cp.play(CutsceneData.get_lines(cutscene_id), then)


func play_ending(ending_id: StringName) -> void:
	EventBus.ending_requested.emit(ending_id)
	var cut_id := StringName("cut_04a")
	match String(ending_id):
		"bad_silent": cut_id = &"cut_04b1"
		"bad_scare": cut_id = &"cut_04b2"
	play_cutscene(cut_id, func() -> void: _show_ending_card(ending_id))

func _show_ending_card(ending_id: StringName) -> void:
	if _menu_screen != null and _menu_screen.has_method("stop_music"):
		_menu_screen.stop_music()
	if _ending_overlay == null:
		var s: PackedScene = load("res://scenes/ui/ending_overlay.tscn")
		_ending_overlay = s.instantiate()
		ui_root.add_child(_ending_overlay)
	if _ending_overlay.has_method("show_ending"):
		_ending_overlay.show_ending(String(ending_id))

func _setup_ui() -> void:
	if _hud == null:
		var hud_scene: PackedScene = load("res://scenes/ui/hud.tscn")
		_hud = hud_scene.instantiate()
		ui_root.add_child(_hud)
	if _pause_menu == null:
		var pm_scene: PackedScene = load("res://scenes/ui/pause_menu.tscn")
		_pause_menu = pm_scene.instantiate()
		_pause_menu.visible = false
		ui_root.add_child(_pause_menu)
	if ui_root.get_node_or_null("DialogueBox") == null:
		var db: PackedScene = load("res://scenes/ui/dialogue_box.tscn")
		ui_root.add_child(db.instantiate())
	if ui_root.get_node_or_null("SlotSelect") == null:
		var ss: PackedScene = load("res://scenes/ui/slot_select.tscn")
		ui_root.add_child(ss.instantiate())
	if ui_root.get_node_or_null("CutscenePlayer") == null:
		var cs: PackedScene = load("res://scenes/ui/cutscene_player.tscn")
		ui_root.add_child(cs.instantiate())

## 3 槽全满时，让玩家选择覆盖哪一格（on_pick 收到 0/1/2）
func show_slot_select(on_pick: Callable) -> void:
	if ui_root == null:
		on_pick.call(0)  # 无 UI 兜底：覆盖 0 号槽
		return
	var ss := ui_root.get_node_or_null("SlotSelect")
	if ss != null and ss.has_method("open"):
		ss.open(on_pick)

func _show_main_menu() -> void:
	# 离开结局画面时释放结局 BGM，避免回菜单后两层音乐叠在一起
	if _ending_overlay != null and is_instance_valid(_ending_overlay):
		_ending_overlay.queue_free()
		_ending_overlay = null
	if _menu_screen == null:
		var m_scene: PackedScene = load("res://scenes/ui/main_menu.tscn")
		_menu_screen = m_scene.instantiate()
		ui_root.add_child(_menu_screen)
	_menu_screen.visible = true
	if _menu_screen.has_method("play_music"):
		_menu_screen.play_music()

func _hide_menu() -> void:
	if _menu_screen != null:
		_menu_screen.visible = false
