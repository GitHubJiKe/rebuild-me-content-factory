"""
幻灯片转视频工具
将多张幻灯片图片合成为视频，可加配音
"""

import argparse
import json
import subprocess
from pathlib import Path


def slides_to_video(
    images_dir: str,
    output_path: str,
    duration_per_slide: float = 5.0,
    audio_path: str | None = None,
    fps: int = 30,
) -> str:
    """
    幻灯片图片合成为视频

    Args:
        images_dir: 幻灯片图片目录（按文件名排序）
        output_path: 输出视频路径
        duration_per_slide: 每张幻灯片时长（秒）
        audio_path: 配音音频路径（可选）
        fps: 帧率

    Returns:
        输出文件路径
    """
    img_dir = Path(images_dir)
    if not img_dir.exists():
        raise FileNotFoundError(f"图片目录不存在: {images_dir}")

    images = sorted(img_dir.glob("*.png")) + sorted(img_dir.glob("*.jpg"))
    if not images:
        raise ValueError(f"目录中没有找到图片: {images_dir}")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    list_file = output.parent / "slides_list.txt"
    with open(list_file, "w", encoding="utf-8") as f:
        for img in images:
            f.write(f"file '{img}'\n")
            f.write(f"duration {duration_per_slide}\n")
        f.write(f"file '{images[-1]}'\n")

    cmd = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_file),
        "-vsync", "vfr",
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
    ]

    if audio_path:
        cmd.extend(["-i", audio_path, "-c:a", "aac", "-shortest"])
    else:
        cmd.extend(["-an"])

    cmd.extend(["-y", str(output)])

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    if list_file.exists():
        list_file.unlink()

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="幻灯片图片合成视频")
    parser.add_argument("images_dir", help="幻灯片图片目录")
    parser.add_argument("-o", "--output", required=True, help="输出视频路径")
    parser.add_argument("-d", "--duration", type=float, default=5.0, help="每张幻灯片时长(秒)")
    parser.add_argument("-a", "--audio", help="配音音频路径")
    parser.add_argument("--fps", type=int, default=30, help="帧率")

    args = parser.parse_args()
    output = slides_to_video(
        args.images_dir, args.output, args.duration, args.audio, args.fps
    )
    print(f"视频已保存到: {output}")


if __name__ == "__main__":
    main()
