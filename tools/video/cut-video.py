"""
视频切片工具
根据时间戳从长视频中切出短视频片段
"""

import argparse
import json
import subprocess
from pathlib import Path


def cut_video(
    video_path: str,
    start_time: str,
    end_time: str,
    output_path: str,
    reencode: bool = False,
) -> str:
    """
    按时间切片视频

    Args:
        video_path: 视频文件路径
        start_time: 开始时间 (格式: HH:MM:SS 或 秒数)
        end_time: 结束时间
        output_path: 输出路径
        reencode: 是否重新编码（更精准但更慢）

    Returns:
        输出文件路径
    """
    video = Path(video_path)
    if not video.exists():
        raise FileNotFoundError(f"视频文件不存在: {video_path}")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    if reencode:
        cmd = [
            "ffmpeg",
            "-i", str(video),
            "-ss", start_time,
            "-to", end_time,
            "-c:v", "libx264",
            "-c:a", "aac",
            "-y",
            str(output),
        ]
    else:
        cmd = [
            "ffmpeg",
            "-ss", start_time,
            "-to", end_time,
            "-i", str(video),
            "-c", "copy",
            "-y",
            str(output),
        ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg 执行失败: {result.stderr}")

    return str(output)


def batch_cut(video_path: str, clips_plan_path: str, output_dir: str) -> list[str]:
    """
    批量切片

    Args:
        video_path: 视频文件路径
        clips_plan_path: 切片计划 JSON 文件路径
        output_dir: 输出目录

    Returns:
        输出文件路径列表
    """
    with open(clips_plan_path, "r", encoding="utf-8") as f:
        clips = json.load(f)

    outputs = []
    video = Path(video_path)

    for clip in clips:
        clip_id = clip.get("id", f"clip-{len(outputs)+1:02d}")
        output_path = str(Path(output_dir) / f"{clip_id}{video.suffix}")
        result = cut_video(video_path, clip["start"], clip["end"], output_path)
        outputs.append(result)
        print(f"已生成: {clip_id} -> {output_path}")

    return outputs


def main():
    parser = argparse.ArgumentParser(description="按时间切片视频")
    parser.add_argument("video", help="视频文件路径")
    parser.add_argument("--start", help="开始时间 (HH:MM:SS)")
    parser.add_argument("--end", help="结束时间 (HH:MM:SS)")
    parser.add_argument("-o", "--output", help="输出路径")
    parser.add_argument("--plan", help="切片计划 JSON 文件（批量模式）")
    parser.add_argument("--output-dir", help="批量输出目录")
    parser.add_argument("--reencode", action="store_true", help="重新编码（更精准）")

    args = parser.parse_args()

    if args.plan:
        if not args.output_dir:
            parser.error("批量模式需要 --output-dir")
        outputs = batch_cut(args.video, args.plan, args.output_dir)
        print(f"\n共生成 {len(outputs)} 个切片")
    else:
        if not args.start or not args.end or not args.output:
            parser.error("单切片模式需要 --start, --end, --output")
        output = cut_video(args.video, args.start, args.end, args.output, args.reencode)
        print(f"切片已保存到: {output}")


if __name__ == "__main__":
    main()
