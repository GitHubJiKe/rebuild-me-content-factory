# Rebuild Me Content Factory

AI 驱动的多平台内容生产流水线。围绕 Rebuild Me 个人品牌搭建，把脚本、录制、转写、切片、字幕、图文、长文、封面和多平台发布素材串成一套可复用的本地工具链。

## 核心定位

Rebuild Me Content Factory 不是单纯替代剪映、Canva 或公众号编辑器，而是把脚本、录制、转写、切片、字幕、图文、长文、封面和多平台发布素材串成一套可复用的本地工具链。

它的目标是让一个人也能稳定完成多平台内容生产，同时把工具开发过程本身变成视频素材和开源项目。

## 项目结构

```text
rebuild-me-content-factory/
├── docs/                    # 产品与设计文档
├── content/                 # 内容归档（按期数组织）
│   ├── episodes/            # 每期内容
│   ├── raw-videos/          # 原始视频
│   ├── raw-audios/          # 原始音频
│   ├── transcripts/         # 转写稿
│   ├── scripts/             # 脚本
│   ├── clips-plan/          # 切片计划
│   ├── subtitles/           # 字幕文件
│   ├── platform-copy/       # 平台文案
│   ├── articles/            # 长文
│   ├── xiaohongshu-notes/   # 小红书笔记
│   ├── wechat-html/         # 公众号 HTML
│   ├── covers/              # 封面图
│   ├── slide-videos/        # 幻灯片视频
│   └── exports/             # 最终导出
├── assets/                  # 静态资源
│   ├── brand/               # 品牌资源
│   ├── fonts/               # 字体
│   ├── templates/           # 模板
│   ├── images/              # 图片素材
│   └── screenshots/         # 截图素材
├── prompts/                 # AI 提示词模板
├── tools/                   # Python 脚本工具
│   ├── video/               # 视频处理
│   ├── audio/               # 音频处理
│   ├── subtitle/            # 字幕处理
│   ├── image/               # 图片处理
│   ├── article/             # 文章处理
│   ├── slide-video/         # 幻灯片视频
│   └── platform/            # 平台导出
└── web/                     # 网页前端工具（React + TypeScript + Vite）
```

## 技术栈

### 脚本工具
- 音视频处理：ffmpeg
- 自动化脚本：Python
- 配置文件：JSON / YAML
- AI 接入：DeepSeek API / OpenAI-compatible Provider

### 网页工具
- 前端：React + TypeScript + Vite
- 样式：Tailwind CSS
- 本地存储：IndexedDB / Dexie.js
- 状态管理：Zustand
- UI 组件：Radix UI

## 内容生产流水线

```text
选题 → 脚本 → 录制 → 转写 → 切片 → 字幕 → 多平台转制 → 发布素材归档
```

## 第一阶段范围

- 统一目录结构
- 一条视频的脚本生成
- 视频音频提取
- 导入转写稿
- AI 生成切片计划
- 根据切片计划用 ffmpeg 切出短视频
- 生成抖音发布文案
- 生成小红书图文文案
- 生成知乎/公众号长文初稿
- 生成封面标题

## 开发

```bash
# 安装依赖
pnpm install

# 启动开发服务器
pnpm dev

# 构建
pnpm build
```

## 相关项目

- [rebuild-me](https://github.com/your-org/rebuild-me) - 健身减脂记录工具
