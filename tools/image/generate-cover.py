"""
封面生成工具
生成多平台封面图
"""

import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def generate_cover(
    output_path: str,
    title: str,
    subtitle: str = "",
    episode: str = "",
    platform: str = "bilibili",
    width: int | None = None,
    height: int | None = None,
) -> str:
    """
    生成封面图

    Args:
        output_path: 输出路径
        title: 主标题
        subtitle: 副标题
        episode: 期数
        platform: 平台 (bilibili/douyin/xiaohongshu/wechat/zhihu)
        width: 自定义宽度
        height: 自定义高度

    Returns:
        输出文件路径
    """
    platform_sizes = {
        "bilibili": (1920, 1080),
        "douyin": (1080, 1920),
        "xiaohongshu": (1080, 1440),
        "wechat": (1280, 544),
        "zhihu": (1920, 1080),
    }

    if width and height:
        size = (width, height)
    else:
        size = platform_sizes.get(platform, (1920, 1080))

    img = Image.new("RGB", size, "#0D1117")
    draw = ImageDraw.Draw(img)

    w, h = size

    accent_color = "#FF6B35"
    data_color = "#38BDF8"
    text_color = "#FFFFFF"

    margin = int(w * 0.08)

    if episode:
        try:
            font_episode = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", int(h * 0.04))
        except (OSError, IOError):
            font_episode = ImageFont.load_default()
        draw.text((margin, margin), episode, fill=data_color, font=font_episode)

    try:
        font_title = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", int(h * 0.1))
    except (OSError, IOError):
        font_title = ImageFont.load_default()

    title_y = int(h * 0.35)
    draw.text((margin, title_y), title, fill=text_color, font=font_title)

    accent_bar_height = int(h * 0.015)
    draw.rectangle(
        [(margin, title_y - int(h * 0.04)), (margin + int(w * 0.15), title_y - int(h * 0.04) + accent_bar_height)],
        fill=accent_color,
    )

    if subtitle:
        try:
            font_sub = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", int(h * 0.05))
        except (OSError, IOError):
            font_sub = ImageFont.load_default()
        draw.text(
            (margin, title_y + int(h * 0.15)),
            subtitle,
            fill="#9CA3AF",
            font=font_sub,
        )

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(output)

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="生成封面图")
    parser.add_argument("-o", "--output", required=True, help="输出路径")
    parser.add_argument("--title", required=True, help="主标题")
    parser.add_argument("--subtitle", default="", help="副标题")
    parser.add_argument("--episode", default="", help="期数")
    parser.add_argument(
        "--platform",
        default="bilibili",
        choices=["bilibili", "douyin", "xiaohongshu", "wechat", "zhihu"],
        help="目标平台",
    )
    parser.add_argument("--width", type=int, help="自定义宽度")
    parser.add_argument("--height", type=int, help="自定义高度")

    args = parser.parse_args()
    output = generate_cover(
        args.output, args.title, args.subtitle, args.episode,
        args.platform, args.width, args.height,
    )
    print(f"封面图已保存到: {output}")


if __name__ == "__main__":
    main()
