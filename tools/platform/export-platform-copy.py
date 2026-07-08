"""
平台文案导出工具
生成各平台发布文案
"""

import argparse
import json
from pathlib import Path


def export_platform_copy(
    script_path: str,
    output_dir: str,
    platforms: list[str] | None = None,
) -> dict[str, str]:
    """
    导出多平台发布文案

    Args:
        script_path: 脚本 JSON 路径
        output_dir: 输出目录
        platforms: 目标平台列表

    Returns:
        各平台文件路径映射
    """
    if platforms is None:
        platforms = ["bilibili", "douyin", "xiaohongshu", "zhihu", "wechat"]

    with open(script_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    results = {}

    for platform in platforms:
        content = generate_platform_copy(data, platform)
        filename = f"{platform}.md"
        filepath = output / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        results[platform] = str(filepath)
        print(f"已生成: {filename}")

    return results


def generate_platform_copy(data: dict, platform: str) -> str:
    """生成单个平台的文案"""
    title = data.get("title", "")
    summary = data.get("summary", "")
    tags = data.get("tags", [])

    if platform == "bilibili":
        tag_str = ",".join(tags[:10])
        return f"""# B站发布素材

## 标题
{title}

## 简介
{summary}

## 标签
{tag_str}

## 置顶评论
欢迎在评论区分享你的想法！如果觉得有用，记得三连支持～
"""
    elif platform == "douyin":
        hashtag_str = " ".join([f"#{t}" for t in tags[:5]])
        return f"""# 抖音发布素材

## 标题
{title}

## 文案
{summary}

{hashtag_str}

## 评论区引导
你们觉得怎么样？评论区聊聊～
"""
    elif platform == "xiaohongshu":
        hashtag_str = " ".join([f"#{t}" for t in tags[:10]])
        return f"""# 小红书发布素材

## 标题
{title}

## 正文
{summary}

{hashtag_str}
"""
    elif platform == "zhihu":
        return f"""# 知乎发布素材

## 问题/标题
{title}

## 摘要
{summary}

## 话题
{', '.join(tags[:5])}
"""
    elif platform == "wechat":
        return f"""# 公众号发布素材

## 标题
{title}

## 摘要
{summary}

## 封面文案
{title}
"""
    else:
        return f"# {platform}\n\n{title}\n\n{summary}\n"


def main():
    parser = argparse.ArgumentParser(description="导出多平台发布文案")
    parser.add_argument("script", help="脚本 JSON 路径")
    parser.add_argument("-o", "--output-dir", required=True, help="输出目录")
    parser.add_argument(
        "--platforms",
        nargs="+",
        default=["bilibili", "douyin", "xiaohongshu", "zhihu", "wechat"],
        help="目标平台",
    )

    args = parser.parse_args()
    results = export_platform_copy(args.script, args.output_dir, args.platforms)
    print(f"\n共生成 {len(results)} 个平台的文案")


if __name__ == "__main__":
    main()
