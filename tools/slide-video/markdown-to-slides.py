"""
Markdown 转幻灯片工具
将 Markdown 文章拆分为幻灯片页面
"""

import argparse
import json
import re
from pathlib import Path


def markdown_to_slides(md_content: str) -> list[dict]:
    """
    将 Markdown 拆分为幻灯片页面

    Args:
        md_content: Markdown 文本

    Returns:
        幻灯片页面列表
    """
    slides = []
    lines = md_content.split("\n")
    current_slide = {"title": "", "body": []}

    for line in lines:
        if line.startswith("# "):
            if current_slide["title"] or current_slide["body"]:
                slides.append(current_slide.copy())
            current_slide = {"title": line[2:].strip(), "body": []}
        elif line.startswith("## "):
            if current_slide["title"] or current_slide["body"]:
                slides.append(current_slide.copy())
            current_slide = {"title": line[3:].strip(), "body": []}
        else:
            current_slide["body"].append(line)

    if current_slide["title"] or current_slide["body"]:
        current_slide["body"] = "\n".join(current_slide["body"]).strip()
        slides.append(current_slide)

    for i, slide in enumerate(slides):
        slide["page"] = i + 1
        if isinstance(slide.get("body"), list):
            slide["body"] = "\n".join(slide["body"]).strip()

    return slides


def main():
    parser = argparse.ArgumentParser(description="Markdown 转幻灯片结构")
    parser.add_argument("input", help="输入 Markdown 文件")
    parser.add_argument("-o", "--output", required=True, help="输出 JSON 路径")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        content = f.read()

    slides = markdown_to_slides(content)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        json.dump(slides, f, ensure_ascii=False, indent=2)

    print(f"已生成 {len(slides)} 页幻灯片")
    print(f"输出: {output}")


if __name__ == "__main__":
    main()
