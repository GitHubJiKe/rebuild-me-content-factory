"""
转写稿转文章工具
将视频转写稿整理为结构化文章（调用 AI）
"""

import argparse
import json
import os
from pathlib import Path


def transcript_to_article(
    transcript_path: str,
    output_path: str,
    platform: str = "wechat",
    api_key: str | None = None,
) -> str:
    """
    转写稿整理为文章

    Args:
        transcript_path: 转写稿路径
        output_path: 输出 Markdown 路径
        platform: 目标平台 (wechat/zhihu/xiaohongshu)
        api_key: API Key

    Returns:
        输出文件路径
    """
    transcript = Path(transcript_path)
    if not transcript.exists():
        raise FileNotFoundError(f"转写稿不存在: {transcript_path}")

    with open(transcript, "r", encoding="utf-8") as f:
        content = f.read()

    # TODO: 调用 AI 整理文章
    print(f"[TODO] 调用 AI 将转写稿整理为 {platform} 风格文章")
    print(f"输入: {transcript_path}")
    print("请先配置 AI Provider")

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    # 临时输出原文（占位）
    with open(output, "w", encoding="utf-8") as f:
        f.write(f"# AI 整理后的文章\n\n> 目标平台: {platform}\n\n{content}")

    return str(output)


def main():
    parser = argparse.ArgumentParser(description="转写稿整理为文章")
    parser.add_argument("transcript", help="转写稿文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出 Markdown 路径")
    parser.add_argument(
        "--platform",
        default="wechat",
        choices=["wechat", "zhihu", "xiaohongshu"],
        help="目标平台",
    )
    parser.add_argument("--api-key", help="API Key")

    args = parser.parse_args()
    output = transcript_to_article(args.transcript, args.output, args.platform, args.api_key)
    print(f"文章已保存到: {output}")


if __name__ == "__main__":
    main()
