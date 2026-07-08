"""
小红书 9 图导出工具
生成小红书图文笔记图片
"""

import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def export_xhs_images(
    pages_data: list[dict],
    output_dir: str,
    template: str = "tech",
) -> list[str]:
    """
    导出小红书图文图片

    Args:
        pages_data: 每页数据（含 title, body 等）
        output_dir: 输出目录
        template: 模板类型

    Returns:
        输出文件路径列表
    """
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    size = (1080, 1440)
    outputs = []

    for i, page in enumerate(pages_data, 1):
        img = Image.new("RGB", size, "#0D1117")
        draw = ImageDraw.Draw(img)

        w, h = size
        margin = 80

        accent_color = "#FF6B35"
        text_color = "#FFFFFF"
        sub_color = "#9CA3AF"

        page_num = f"{i:02d} / {len(pages_data):02d}"
        try:
            font_num = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 32)
        except (OSError, IOError):
            font_num = ImageFont.load_default()
        draw.text((margin, margin), page_num, fill=sub_color, font=font_num)

        title = page.get("title", "")
        try:
            font_title = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 64)
        except (OSError, IOError):
            font_title = ImageFont.load_default()
        draw.text((margin, 200), title, fill=text_color, font=font_title)

        draw.rectangle([(margin, 180), (margin + 120, 188)], fill=accent_color)

        body = page.get("body", "")
        try:
            font_body = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 42)
        except (OSError, IOError):
            font_body = ImageFont.load_default()

        y = 350
        max_width = w - margin * 2
        lines = []
        current_line = ""
        for char in body:
            test_line = current_line + char
            bbox = draw.textbbox((0, 0), test_line, font=font_body)
            if bbox[2] - bbox[0] > max_width and current_line:
                lines.append(current_line)
                current_line = char
            else:
                current_line = test_line
        if current_line:
            lines.append(current_line)

        for line in lines:
            draw.text((margin, y), line, fill=sub_color, font=font_body)
            y += 70
            if y > h - margin:
                break

        filename = f"page-{i:02d}.png"
        filepath = output / filename
        img.save(filepath)
        outputs.append(str(filepath))
        print(f"已生成: {filename}")

    return outputs


def main():
    parser = argparse.ArgumentParser(description="生成小红书 9 图")
    parser.add_argument("input", help="输入 JSON 文件（页面数据）")
    parser.add_argument("-o", "--output-dir", required=True, help="输出目录")
    parser.add_argument("--template", default="tech", help="模板类型")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    pages = data.get("pages", [])
    outputs = export_xhs_images(pages, args.output_dir, args.template)
    print(f"\n共生成 {len(outputs)} 张图片")


if __name__ == "__main__":
    main()
