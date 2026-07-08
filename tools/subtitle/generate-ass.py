"""
ASS 字幕生成工具
生成带样式的 ASS 字幕文件
"""

import argparse
import json
from pathlib import Path


ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{fontname},{fontsize},&H{primary_color}&,&H{secondary_color}&,&H{outline_color}&,&H{back_color}&,{bold},0,0,0,100,100,0,0,1,{outline},{shadow},{alignment},100,100,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def format_ass_time(seconds: float) -> str:
    """将秒数格式化为 ASS 时间戳"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    centis = int((seconds % 1) * 100)
    return f"{hours:d}:{minutes:02d}:{secs:02d}.{centis:02d}"


def generate_ass(
    segments: list[dict],
    output_path: str,
    style: dict | None = None,
) -> str:
    """
    生成 ASS 字幕文件

    Args:
        segments: 分段列表
        output_path: 输出路径
        style: 样式配置

    Returns:
        输出文件路径
    """
    default_style = {
        "fontname": "PingFang SC",
        "fontsize": 64,
        "primary_color": "FFFFFF",
        "secondary_color": "FFFFFF",
        "outline_color": "000000",
        "back_color": "80000000",
        "bold": 1,
        "outline": 4,
        "shadow": 0,
        "alignment": 2,
        "margin_v": 120,
    }
    if style:
        default_style.update(style)

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    content = ASS_HEADER.format(**default_style)

    for seg in segments:
        start = format_ass_time(seg["start"])
        end = format_ass_time(seg["end"])
        text = seg["text"].strip().replace("\n", "\\N")
        content += f"Dialogue: 0,{start},{end},Default,,0,0,0,,{text}\n"

    with open(output, "w", encoding="utf-8") as f:
        f.write(content)

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="生成 ASS 样式字幕")
    parser.add_argument("input", help="输入 JSON 文件（分段数据）")
    parser.add_argument("-o", "--output", required=True, help="输出 ASS 路径")
    parser.add_argument("--font-size", type=int, help="字体大小")
    parser.add_argument("--font-name", help="字体名称")

    args = parser.parse_args()

    style = {}
    if args.font_size:
        style["fontsize"] = args.font_size
    if args.font_name:
        style["fontname"] = args.font_name

    with open(args.input, "r", encoding="utf-8") as f:
        segments = json.load(f)

    output = generate_ass(segments, args.output, style if style else None)
    print(f"ASS 字幕已保存到: {output}")


if __name__ == "__main__":
    main()
