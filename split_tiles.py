#!/usr/bin/env python3
"""
将地面纹理图集切割成独立的地面块
"""

from PIL import Image
import os

def split_tiles(image_path, output_dir, rows=3, cols=3):
    """
    将图片按网格切割成小块

    Args:
        image_path: 源图片路径
        output_dir: 输出目录
        rows: 行数
        cols: 列数
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 打开图片
    img = Image.open(image_path)
    width, height = img.size
    print(f"原图尺寸: {width}x{height}")

    # 计算每块的尺寸
    tile_width = width // cols
    tile_height = height // rows
    print(f"每块尺寸: {tile_width}x{tile_height}")

    # 切割并保存
    tile_count = 0
    for row in range(rows):
        for col in range(cols):
            # 计算切割区域
            left = col * tile_width
            top = row * tile_height
            right = left + tile_width
            bottom = top + tile_height

            # 切割
            tile = img.crop((left, top, right, bottom))

            # 保存为PNG
            tile_name = f"ground_tile_{row}_{col}.png"
            tile_path = os.path.join(output_dir, tile_name)
            tile.save(tile_path, "PNG")

            tile_count += 1
            print(f"已保存: {tile_name}")

    print(f"\n完成! 共生成 {tile_count} 块地面纹理")
    print(f"输出目录: {output_dir}")

if __name__ == "__main__":
    # 源图片
    source_image = "0_3 (1).jpeg"
    # 输出目录
    output_directory = "tiles"

    split_tiles(source_image, output_directory)
