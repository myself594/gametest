# GameTest

基于 Godot 4.5 的地面纹理游戏测试项目。

## 项目结构

```
gametest/
├── project.godot          # Godot 项目配置
├── icon.svg               # 项目图标
├── scenes/                # 场景文件
│   └── main.tscn          # 主场景
├── scripts/               # GDScript 脚本
│   └── main.gd            # 主场景脚本
├── assets/                # 游戏资源
│   └── textures/
│       └── ground/        # 地面纹理 (9块 PNG)
│           ├── ground_tile_0_0.png
│           ├── ground_tile_0_1.png
│           └── ...
└── split_tiles.py         # 纹理切割工具脚本
```

## 地面纹理

包含 9 块 341x341 像素的地面纹理，可用于 TileMap 或直接作为 Sprite 使用。

| 位置 | 文件名 | 风格 |
|------|--------|------|
| 左上 | ground_tile_0_0.png | 白色碎石 |
| 中上 | ground_tile_0_1.png | 灰色石板 |
| 右上 | ground_tile_0_2.png | 灰白石砖 |
| 左中 | ground_tile_1_0.png | 米色碎石 |
| 中心 | ground_tile_1_1.png | 青灰石砖 |
| 右中 | ground_tile_1_2.png | 棕色碎石 |
| 左下 | ground_tile_2_0.png | 蓝灰石砖 |
| 中下 | ground_tile_2_1.png | 黄色石砖 |
| 右下 | ground_tile_2_2.png | 灰蓝石砖 |

## 运行

1. 下载 [Godot 4.5+](https://godotengine.org/download/)
2. 打开项目: `godot project.godot` 或通过编辑器导入
3. 按 F5 运行主场景

## 工具

### 纹理切割脚本

```bash
python split_tiles.py
```

可修改脚本参数切割其他纹理图集。
