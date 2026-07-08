"""
SRT 字幕生成工具
从转写文本和时间戳生成 SRT 字幕文件
"""

import argparse
import json
from pathlib import Path


def format_timestamp(seconds: float) -> str:
    """将秒数格式化为 SRT 时间戳格式"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_srt(segments: list[dict], output_path: str) -> str:
    """
    从分段数据生成 SRT 文件

    Args:
        segments: 分段列表，每项含 start, end, text
        output_path: 输出 SRT 文件路径

    Returns:
        输出文件路径
    """
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    lines = []
    for i, seg in enumerate(segments, 1):
        start = format_timestamp(seg["start"])
        end = format_timestamp(seg["end"])
        text = seg["text"].strip()
        lines.extend([
            str(i),
            f"{start} --> {end}",
            text,
            "",
        ])

    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="生成 SRT 字幕文件")
    parser.add_argument("input", help="输入 JSON 文件（分段数据）")
    parser.add_argument("-o", "--output", required=True, help="输出 SRT 路径")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        segments = json.load(f)

    output = generate_srt(segments, args.output)
    print(f"SRT 字幕已保存到: {output}")


if __name__ == "__main__":
    main()
