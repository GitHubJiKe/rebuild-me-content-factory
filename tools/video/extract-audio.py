"""
视频音频提取工具
从视频文件中提取音频轨道
"""

import argparse
import subprocess
from pathlib import Path


def extract_audio(video_path: str, output_path: str | None = None, format: str = "wav") -> str:
    """
    从视频中提取音频

    Args:
        video_path: 视频文件路径
        output_path: 输出音频路径，默认为视频同目录同名
        format: 输出格式，默认 wav

    Returns:
        输出音频文件路径
    """
    video = Path(video_path)
    if not video.exists():
        raise FileNotFoundError(f"视频文件不存在: {video_path}")

    if output_path is None:
        output_path = str(video.with_suffix(f".{format}"))

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-i", str(video),
        "-vn",
        "-acodec", "pcm_s16le" if format == "wav" else "libmp3lame",
        "-ar", "44100",
        "-ac", "2",
        "-y",
        str(output),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="从视频中提取音频")
    parser.add_argument("video", help="视频文件路径")
    parser.add_argument("-o", "--output", help="输出音频路径")
    parser.add_argument("-f", "--format", default="wav", help="输出格式 (wav/mp3)")

    args = parser.parse_args()
    output = extract_audio(args.video, args.output, args.format)
    print(f"音频已提取到: {output}")


if __name__ == "__main__":
    main()
