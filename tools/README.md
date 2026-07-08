# 工具脚本

Python 脚本工具集，用于音视频处理、字幕生成、图片处理等。

## 目录结构

```
tools/
├── video/           # 视频处理
│   ├── extract-audio.py
│   ├── cut-video.py
│   ├── convert-to-vertical.py
│   ├── burn-subtitles.py
│   └── extract-cover-frame.py
├── audio/           # 音频处理
│   ├── transcribe-audio.py
│   └── normalize-audio.py
├── subtitle/        # 字幕处理
│   ├── generate-srt.py
│   ├── generate-ass.py
│   └── polish-subtitle.py
├── image/           # 图片处理
│   ├── generate-cover.py
│   └── export-xhs-images.py
├── article/         # 文章处理
│   ├── markdown-to-wechat-html.py
│   └── transcript-to-article.py
├── slide-video/     # 幻灯片视频
│   ├── markdown-to-slides.py
│   └── slides-to-video.py
└── platform/        # 平台导出
    ├── export-douyin-copy.py
    ├── export-bilibili-copy.py
    ├── export-xiaohongshu-note.py
    └── export-zhihu-article.py
```

## 依赖

- Python 3.10+
- ffmpeg
- 详见 requirements.txt
