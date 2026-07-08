"""
Markdown 转公众号 HTML 工具
将 Markdown 文章转换为适合公众号粘贴的 HTML
"""

import argparse
import re
from pathlib import Path

import markdown


WECHAT_STYLE = """
<style>
  body {
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
    font-size: 16px;
    line-height: 1.75;
    color: #333;
    max-width: 677px;
    margin: 0 auto;
    padding: 20px;
  }
  h1, h2, h3, h4 {
    font-weight: 600;
    line-height: 1.4;
    margin-top: 1.5em;
    margin-bottom: 0.8em;
  }
  h1 { font-size: 24px; }
  h2 { font-size: 20px; border-left: 4px solid #FF6B35; padding-left: 12px; }
  h3 { font-size: 18px; }
  p { margin: 1em 0; }
  blockquote {
    border-left: 4px solid #FF6B35;
    margin: 1.5em 0;
    padding: 10px 15px;
    background: #FFF5F0;
    color: #555;
  }
  code {
    background: #f5f5f5;
    padding: 2px 6px;
    border-radius: 4px;
    font-family: Consolas, Monaco, monospace;
    font-size: 14px;
  }
  pre {
    background: #1e1e1e;
    color: #d4d4d4;
    padding: 16px;
    border-radius: 8px;
    overflow-x: auto;
  }
  pre code {
    background: none;
    padding: 0;
    color: inherit;
  }
  ul, ol { padding-left: 1.5em; margin: 1em 0; }
  li { margin: 0.5em 0; }
  hr {
    border: none;
    border-top: 1px solid #eee;
    margin: 2em 0;
  }
  img { max-width: 100%; border-radius: 8px; }
  strong { color: #FF6B35; }
</style>
"""


def markdown_to_wechat_html(md_content: str) -> str:
    """
    Markdown 转公众号 HTML

    Args:
        md_content: Markdown 文本

    Returns:
        HTML 字符串
    """
    html_body = markdown.markdown(
        md_content,
        extensions=["fenced_code", "tables", "toc"],
    )

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>公众号文章</title>
  {WECHAT_STYLE}
</head>
<body>
{html_body}
</body>
</html>
"""
    return full_html


def main():
    parser = argparse.ArgumentParser(description="Markdown 转公众号 HTML")
    parser.add_argument("input", help="输入 Markdown 文件")
    parser.add_argument("-o", "--output", required=True, help="输出 HTML 路径")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        md_content = f.read()

    html = markdown_to_wechat_html(md_content)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"公众号 HTML 已保存到: {output}")


if __name__ == "__main__":
    main()
