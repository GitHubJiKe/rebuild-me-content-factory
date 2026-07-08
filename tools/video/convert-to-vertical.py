"""
横竖屏转换工具
将横屏视频转为竖屏，支持背景模糊、居中裁剪等模式
"""

import argparse
import subprocess
from pathlib import Path


def convert_to_vertical(
    video_path: str,
    output_path: str,
    mode: str = "blur",
    target_width: int = 1080,
    target_height: int = 1920,
) -> str:
    """
    横屏转竖屏

    Args:
        video_path: 视频文件路径
        output_path: 输出路径
        mode: 转换模式 (blur=背景模糊, crop=居中裁剪, pad=上下黑边)
        target_width: 目标宽度
        target_height: 目标高度

    Returns:
        输出文件路径
    """
    video = Path(video_path)
    if not video.exists():
        raise FileNotFoundError(f"视频文件不存在: {video_path}")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    if mode == "blur":
        filter_complex = (
            f"[0:v]scale={target_width}:{target_height}:force_original_aspect_ratio=increase,"
            f"crop={target_width}:{target_height},boxblur=50:50[bg];"
            f"[0:v]scale={target_width}:-1[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2"
        )
    elif mode == "crop":
        filter_complex = (
            f"[0:v]scale={target_width}:{target_height}:force_original_aspect_ratio=increase,"
            f"crop={target_width}:{target_height}"
        )
    elif mode == "pad":
        filter_complex = (
            f"[0:v]scale={target_width}:-1[fg];"
            f"[fg]pad={target_width}:{target_height}:(ow-iw)/2:(oh-ih)/2:black"
        )
    else:
        raise ValueError(f"不支持的模式: {mode}")

    cmd = [
        "ffmpeg",
        "-i", str(video),
        "-filter_complex", filter_complex,
        "-c:a", "copy",
        "-y",
        str(output),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="横屏视频转竖屏")
    parser.add_argument("video", help="视频文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出路径")
    parser.add_argument(
        "--mode",
        default="blur",
        choices=["blur", "crop", "pad"],
        help="转换模式 (blur=背景模糊, crop=居中裁剪, pad=上下黑边)",
    )
    parser.add_argument("--width", type=int, default=1080, help="目标宽度")
    parser.add_argument("--height", type=int, default=1920, help="目标高度")

    args = parser.parse_args()
    output = convert_to_vertical(args.video, args.output, args.mode, args.width, args.height)
    print(f"竖屏视频已保存到: {output}")


if __name__ == "__main__":
    main()
