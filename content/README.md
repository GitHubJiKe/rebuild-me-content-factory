# 内容归档目录

本目录用于存放所有内容生产过程中的文件。

## 目录结构

```
content/
├── episodes/           # 按每期内容组织（推荐方式）
│   └── EP001-xxx/      # 每期内容独立目录
├── raw-videos/         # 原始视频文件
├── raw-audios/         # 原始音频文件
├── transcripts/        # 转写稿
├── scripts/            # 脚本
├── clips-plan/         # 切片计划
├── subtitles/          # 字幕文件
├── platform-copy/      # 平台文案
├── articles/           # 长文
├── xiaohongshu-notes/  # 小红书笔记
├── wechat-html/        # 公众号 HTML
├── covers/             # 封面图
├── slide-videos/       # 幻灯片视频
└── exports/            # 最终导出
```

> 注意：大型媒体文件（raw-videos, raw-audios, exports）默认在 .gitignore 中，不会提交到 git。
