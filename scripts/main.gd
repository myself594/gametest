extends Node2D
## 主场景脚本
## 用于管理游戏主逻辑

# 地面纹理路径
const GROUND_TEXTURES_PATH = "res://assets/textures/ground/"

# 纹理列表
var ground_textures: Array[Texture2D] = []

func _ready() -> void:
	_load_ground_textures()
	_create_tile_preview()

func _load_ground_textures() -> void:
	"""加载所有地面纹理"""
	var dir = DirAccess.open(GROUND_TEXTURES_PATH)
	if dir:
		dir.list_dir_begin()
		var file_name = dir.get_next()
		while file_name != "":
			if file_name.ends_with(".png"):
				var texture = load(GROUND_TEXTURES_PATH + file_name)
				if texture:
					ground_textures.append(texture)
			file_name = dir.get_next()
		dir.list_dir_end()
	print("已加载 %d 个地面纹理" % ground_textures.size())

func _create_tile_preview() -> void:
	"""创建纹理预览网格"""
	var start_x = 100
	var start_y = 100
	var spacing = 360  # 纹理间距

	for i in range(ground_textures.size()):
		var sprite = Sprite2D.new()
		sprite.texture = ground_textures[i]
		sprite.position = Vector2(
			start_x + (i % 3) * spacing,
			start_y + (i / 3) * spacing
		)
		add_child(sprite)

func _input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_tree().quit()
