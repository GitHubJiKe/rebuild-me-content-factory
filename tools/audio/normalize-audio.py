"""
音频标准化工具
统一音量、降噪、标准化音频
"""

import argparse
import subprocess
from pathlib import Path


def normalize_audio(
    audio_path: str,
    output_path: str,
    target_loudness: float = -16.0,
) -> str:
    """
    音频响度标准化

    Args:
        audio_path: 输入音频路径
        output_path: 输出路径
        target_loudness: 目标响度 (LUFS)

    Returns:
        输出文件路径
    """
    audio = Path(audio_path)
    if not audio.exists():
        raise FileNotFoundError(f"音频文件不存在: {audio_path}")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    filter_str = (
        f"loudnorm=I={target_loudness}:TP=-1.5:LRA=11"
    )

    cmd = [
        "ffmpeg",
        "-i", str(audio),
        "-af", filter_str,
        "-y",
        str(output),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="音频响度标准化")
    parser.add_argument("audio", help="音频文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出路径")
    parser.add_argument("--loudness", type=float, default=-16.0, help="目标响度 LUFS")

    args = parser.parse_args()
    output = normalize_audio(args.audio, args.output, args.loudness)
    print(f"标准化音频已保存到: {output}")


if __name__ == "__main__":
    main()
