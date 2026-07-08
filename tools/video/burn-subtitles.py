"""
字幕烧录工具
将 SRT/ASS 字幕烧录到视频中
"""

import argparse
import subprocess
from pathlib import Path


def burn_subtitles(
    video_path: str,
    subtitle_path: str,
    output_path: str,
    subtitle_type: str | None = None,
) -> str:
    """
    烧录字幕到视频

    Args:
        video_path: 视频文件路径
        subtitle_path: 字幕文件路径
        output_path: 输出路径
        subtitle_type: 字幕类型 (srt/ass)，自动检测

    Returns:
        输出文件路径
    """
    video = Path(video_path)
    if not video.exists():
        raise FileNotFoundError(f"视频文件不存在: {video_path}")

    subtitle = Path(subtitle_path)
    if not subtitle.exists():
        raise FileNotFoundError(f"字幕文件不存在: {subtitle_path}")

    if subtitle_type is None:
        subtitle_type = subtitle.suffix.lower().lstrip(".")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    subtitle_path_escaped = str(subtitle).replace(":", "\\:").replace("'", "\\'")

    if subtitle_type == "ass":
        filter_str = f"ass='{subtitle_path_escaped}'"
    else:
        filter_str = f"subtitles='{subtitle_path_escaped}'"

    cmd = [
        "ffmpeg",
        "-i", str(video),
        "-vf", filter_str,
        "-c:a", "copy",
        "-y",
        str(output),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="烧录字幕到视频")
    parser.add_argument("video", help="视频文件路径")
    parser.add_argument("subtitle", help="字幕文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出路径")
    parser.add_argument("--type", choices=["srt", "ass"], help="字幕类型")

    args = parser.parse_args()
    output = burn_subtitles(args.video, args.subtitle, args.output, args.type)
    print(f"视频已保存到: {output}")


if __name__ == "__main__":
    main()
