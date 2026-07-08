"""
封面帧提取工具
从视频中提取指定时间点的帧作为封面图
"""

import argparse
import subprocess
from pathlib import Path


def extract_cover_frame(
    video_path: str,
    output_path: str,
    timestamp: str = "00:00:01",
    width: int | None = None,
) -> str:
    """
    提取视频帧作为封面

    Args:
        video_path: 视频文件路径
        output_path: 输出图片路径
        timestamp: 时间点 (格式: HH:MM:SS)
        width: 输出宽度（高度按比例）

    Returns:
        输出文件路径
    """
    video = Path(video_path)
    if not video.exists():
        raise FileNotFoundError(f"视频文件不存在: {video_path}")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    vf = []
    if width is not None:
        vf.append(f"scale={width}:-1")

    cmd = [
        "ffmpeg",
        "-ss", timestamp,
        "-i", str(video),
        "-vframes", "1",
        "-q:v", "2",
    ]

    if vf:
        cmd.extend(["-vf", ",".join(vf)])

    cmd.extend(["-y", str(output)])

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="从视频中提取封面帧")
    parser.add_argument("video", help="视频文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出图片路径")
    parser.add_argument("-t", "--time", default="00:00:01", help="时间点 (HH:MM:SS)")
    parser.add_argument("-w", "--width", type=int, help="输出宽度")

    args = parser.parse_args()
    output = extract_cover_frame(args.video, args.output, args.time, args.width)
    print(f"封面图已保存到: {output}")


if __name__ == "__main__":
    main()
