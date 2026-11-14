class_name Placeholders
extends RefCounted
## 占位美术：运行时生成纯色几何纹理（07 规范：色板 + 形状）。

static func tex_rect(color: Color, size: Vector2) -> Texture2D:
	var img := Image.create(int(size.x), int(size.y), false, Image.FORMAT_RGBA8)
	img.fill(color)
	return ImageTexture.create_from_image(img)

static func tex_circle(color: Color, radius: float) -> Texture2D:
	var r := int(radius)
	var img := Image.create(r * 2 + 2, r * 2 + 2, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	for y in range(img.get_height()):
		for x in range(img.get_width()):
			var dx := float(x) - radius
			var dy := float(y) - radius
			if dx * dx + dy * dy <= radius * radius:
				img.set_pixel(x, y, color)
	return ImageTexture.create_from_image(img)

static func sprite(color: Color, size: Vector2, circle := false) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = tex_circle(color, size.x * 0.5) if circle else tex_rect(color, size)
	s.centered = true
	return s
