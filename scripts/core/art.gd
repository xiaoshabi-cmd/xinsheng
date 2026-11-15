class_name Art
extends RefCounted
## 美术资源接入层：优先加载 resources/art/<分类>/<id>.png，缺失则回退几何占位。
## 与 10-美术资源需求清单 的 id / 分类 / 尺寸一一对应；场景与逻辑无需改动即可换皮。

const ROOT := "res://resources/art/"

static func path_of(id: StringName, category: String) -> String:
	return ROOT + category + "/" + String(id) + ".png"

static func has(id: StringName, category: String) -> bool:
	if id == &"":
		return false
	return ResourceLoader.exists(path_of(id, category))

static func tex(id: StringName, category: String, fallback_color: Color, size: Vector2, circle := false) -> Texture2D:
	if has(id, category):
		var t := load(path_of(id, category)) as Texture2D
		if t != null:
			return t
	return Placeholders.tex_circle(fallback_color, size.x * 0.5) if circle else Placeholders.tex_rect(fallback_color, size)

static func sprite(id: StringName, category: String, fallback_color: Color, size: Vector2, circle := false) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = tex(id, category, fallback_color, size, circle)
	s.centered = true
	return s

## 把图片等比缩放到目标尺寸（美术不需要再对齐像素，任何尺寸的图都能用）
static func sprite_fit(id: StringName, category: String, fallback_color: Color, size: Vector2, circle := false) -> Sprite2D:
	var s := sprite(id, category, fallback_color, size, circle)
	var ts := s.texture.get_size() if s.texture != null else Vector2.ZERO
	if ts.x > 0.0 and ts.y > 0.0:
		s.scale = size / ts
	return s
