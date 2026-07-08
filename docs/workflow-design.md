# 工作流设计

## 内容生产流水线

```text
选题 → 脚本 → 录制 → 转写 → 切片 → 字幕 → 多平台转制 → 发布素材归档
```

## 工作流示例

一条 B 站长视频的完整处理流程：

1. 在 TRAE 中生成 B 站长视频脚本
2. 人工修改成自己的口吻
3. 录制视频和录屏
4. 用脚本提取音频
5. 导入转写稿
6. AI 清理转写稿
7. AI 生成 3 个抖音切片方案
8. 人工确认切片起止时间
9. ffmpeg 自动导出短视频
10. AI 生成抖音标题和文案
11. AI 生成小红书 9 图结构
12. 网页工具导出小红书图文
13. AI 生成知乎和公众号文章
14. 公众号格式化器输出可粘贴 HTML
15. 人工发布所有平台
16. 记录平台数据
17. 一周后 AI 复盘数据，生成下周选题

## 文件命名规范

每期内容使用统一编号：

```text
EP001-rebuild-me-start
EP002-html-prototype
EP003-tech-stack
EP004-ai-prompt-schema
```

每期目录结构：

```text
content/episodes/EP001-rebuild-me-start/
  raw/                    # 原始素材
    original.mp4
    screen-recording.mp4
    voice.wav
  transcript/             # 转写稿
    transcript.raw.md
    transcript.cleaned.md
  script/                 # 多平台脚本
    bilibili-script.md
    douyin-clips-script.md
    xhs-note.md
    zhihu-article.md
    wechat-article.md
  clips/                  # 视频切片
    clip-01.mp4
    clip-02.mp4
    clip-03.mp4
  subtitles/              # 字幕文件
    bilibili.srt
    douyin-01.ass
    douyin-02.ass
  covers/                 # 封面图
    bilibili-cover.png
    douyin-cover-01.png
    xhs-cover-01.png
  publish/                # 发布素材
    bilibili.md
    douyin.md
    xiaohongshu.md
    zhihu.md
    wechat.md
```
