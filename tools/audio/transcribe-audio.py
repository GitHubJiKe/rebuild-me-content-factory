"""
音频转写工具
使用 Whisper API 或本地 Whisper 转写音频
"""

import argparse
import json
from pathlib import Path


def transcribe_audio(
    audio_path: str,
    output_path: str | None = None,
    provider: str = "deepseek",
    language: str = "zh",
    api_key: str | None = None,
) -> dict:
    """
    转写音频为文本

    Args:
        audio_path: 音频文件路径
        output_path: 输出 JSON 路径
        provider: 转写服务提供商
        language: 语言代码
        api_key: API Key

    Returns:
        转写结果字典
    """
    audio = Path(audio_path)
    if not audio.exists():
        raise FileNotFoundError(f"音频文件不存在: {audio_path}")

    result = {
        "text": "",
        "segments": [],
        "language": language,
        "duration": 0,
    }

    # TODO: 实现 Whisper API / 本地 Whisper 集成
    print(f"[TODO] 转写音频: {audio_path}")
    print("请先配置 API Key 和转写服务")

    if output_path:
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        with open(output, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

    return result


def main():
    parser = argparse.ArgumentParser(description="音频转文字")
    parser.add_argument("audio", help="音频文件路径")
    parser.add_argument("-o", "--output", help="输出 JSON 路径")
    parser.add_argument("--provider", default="deepseek", help="转写服务提供商")
    parser.add_argument("--lang", default="zh", help="语言代码")
    parser.add_argument("--api-key", help="API Key")

    args = parser.parse_args()
    transcribe_audio(args.audio, args.output, args.provider, args.lang, args.api_key)


if __name__ == "__main__":
    main()
