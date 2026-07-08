# Rebuild Me AI 内容生产流水线设计

## 核心定位

Rebuild Me Content Factory 是围绕 Rebuild Me 个人品牌搭建的 AI 内容生产流水线。它不是单纯替代剪映、Canva 或公众号编辑器，而是把脚本、录制、转写、切片、字幕、图文、长文、封面和多平台发布素材串成一套可复用的本地工具链。

它的目标是让一个人也能稳定完成多平台内容生产，同时把工具开发过程本身变成视频素材和开源项目。

这套系统服务两个方向：

| 方向 | 作用 |
|---|---|
| Rebuild Me 健身工具 | 记录身体、饮食、训练、AI 建议和体重趋势 |
| Rebuild Me Content Factory | 生成视频、图文、长文、封面、字幕和平台文案 |

这两个项目共同构成个人品牌的技术底座：一个重建身体，一个重建内容生产能力。

## 为什么自建

你已经具备几类基础能力：

- 使用 `ffmpeg` 处理音视频。
- 写脚本处理音频、生成字幕。
- 用图片制作 slide video。
- 开发网页端小工具。
- 做 Markdown 到公众号格式化。
- 接入大模型 API。
- 用 TRAE 辅助编写、修改、运行脚本。

这意味着很多第三方工具可以被替换成自建工具，至少可以替换其中 70% 到 80% 的重复劳动。第三方工具仍然有价值，但应作为补充，而不是核心依赖。

自建的价值不只是省钱，更重要的是：

- 工具完全贴合自己的内容风格。
- 流程可以自动化和批量化。
- 数据、模板、提示词都可控。
- 每个工具都可以开源。
- 每次迭代都可以拍成视频。
- 工具链本身会变成个人品牌资产。

## 总体架构

内容生产流水线可以分成八个阶段：

```text
选题
→ 脚本
→ 录制
→ 转写
→ 切片
→ 字幕
→ 多平台转制
→ 发布素材归档
```

AI 参与的重点不是“全自动发布”，而是负责中间的高重复、高文本密度、高结构化环节：

- 根据主题生成脚本。
- 根据长视频转写稿识别切片点。
- 生成抖音标题和口播字幕。
- 生成小红书图文结构。
- 生成知乎和公众号长文。
- 生成封面文案和图片提示词。
- 生成阶段复盘。
- 分析各平台数据，反推下周选题。

## 系统边界

第一阶段不追求无人值守自动运营。平台自动登录、自动上传、自动发布容易遇到风控、验证码、平台规则变化，不适合作为早期目标。

第一阶段的边界是：

- 本地生成视频切片。
- 本地生成字幕文件。
- 本地生成封面素材。
- 本地生成图文素材。
- 本地生成长文初稿。
- 人工检查后发布。

第二阶段再考虑：

- 半自动发布。
- 平台数据采集。
- 评论区选题分析。
- 多账号素材管理。
- 云端备份。

## 项目目录

建议建立一个独立仓库：

```text
rebuild-me-content-factory/
  README.md
  docs/
    product-positioning.md
    workflow-design.md
    prompt-design.md
    template-design.md
  content/
    raw-videos/
    raw-audios/
    transcripts/
    scripts/
    clips-plan/
    subtitles/
    platform-copy/
    articles/
    xiaohongshu-notes/
    wechat-html/
    covers/
    slide-videos/
    exports/
  assets/
    brand/
    fonts/
    templates/
    images/
    screenshots/
  prompts/
    topic-generator.md
    script-generator.md
    clip-detector.md
    subtitle-polisher.md
    xiaohongshu-converter.md
    zhihu-converter.md
    wechat-converter.md
    cover-copy-generator.md
    data-review.md
  tools/
    video/
      extract-audio.py
      cut-video.py
      convert-to-vertical.py
      burn-subtitles.py
      extract-cover-frame.py
    audio/
      transcribe-audio.py
      normalize-audio.py
    subtitle/
      generate-srt.py
      generate-ass.py
      polish-subtitle.py
    image/
      generate-cover.py
      export-xhs-images.py
    article/
      markdown-to-wechat-html.py
      transcript-to-article.py
    slide-video/
      markdown-to-slides.py
      slides-to-video.py
    platform/
      export-douyin-copy.py
      export-bilibili-copy.py
      export-xiaohongshu-note.py
      export-zhihu-article.py
  web/
    dashboard/
    xhs-editor/
    wechat-formatter/
    cover-generator/
    clip-reviewer/
```

这个结构不需要一开始全部实现。第一阶段只需要围绕一条视频完成从录制到多平台素材导出的闭环。

## 文件命名

统一命名能降低后续自动化成本。

建议每期内容使用统一编号：

```text
EP001-rebuild-me-start
EP002-html-prototype
EP003-tech-stack
EP004-ai-prompt-schema
```

每期目录结构：

```text
content/episodes/EP001-rebuild-me-start/
  raw/
    original.mp4
    screen-recording.mp4
    voice.wav
  transcript/
    transcript.raw.md
    transcript.cleaned.md
  script/
    bilibili-script.md
    douyin-clips-script.md
    xhs-note.md
    zhihu-article.md
    wechat-article.md
  clips/
    clip-01.mp4
    clip-02.mp4
    clip-03.mp4
  subtitles/
    bilibili.srt
    douyin-01.ass
    douyin-02.ass
  covers/
    bilibili-cover.png
    douyin-cover-01.png
    xhs-cover-01.png
  publish/
    bilibili.md
    douyin.md
    xiaohongshu.md
    zhihu.md
    wechat.md
```

这样每期内容都能被追踪、复用、归档，也方便后续做一个网页端管理界面。

## 输入与输出

### 输入

第一阶段支持这些输入：

| 输入 | 来源 |
|---|---|
| 选题主题 | 手动输入或 AI 生成 |
| 视频脚本 | TRAE 生成后人工修改 |
| 长视频文件 | 手机、相机或录屏工具 |
| 音频文件 | 视频中提取或单独录音 |
| 过程截图 | 项目开发、代码、体重记录、工具界面 |
| 品牌模板 | Rebuild Me 视觉规范 |
| 平台要求 | 抖音、B站、小红书、知乎、公众号的格式差异 |

### 输出

第一阶段应输出：

| 输出 | 用途 |
|---|---|
| B站长视频 | 完整开发过程和个人记录 |
| 抖音短视频切片 | 快节奏传播和涨粉 |
| 小红书图文 | 搜索流量和干货沉淀 |
| 知乎长文 | 技术思考和搜索沉淀 |
| 公众号文章 | 私域沉淀 |
| 字幕文件 | 视频字幕和转写素材 |
| 封面图 | 平台发布封面 |
| 发布文案 | 标题、简介、话题标签 |

## 模块设计

## 选题模块

选题模块的目标是把每天的想法、评论区问题、开发进度和身体记录转成可拍摄主题。

输入：

- 当前开发进度。
- 本周身体记录。
- 评论区问题。
- 账号历史数据。
- 竞品爆款标题。

输出：

- B站长视频选题。
- 抖音短视频切片角度。
- 小红书图文标题。
- 知乎长文标题。
- 公众号标题。

AI 可以做：

- 批量生成选题。
- 分析哪个选题更适合哪个平台。
- 优化前 3 秒钩子。
- 根据历史数据判断下周拍什么。

示例 Prompt：

```text
我是 Rebuild Me 的创作者，一个前端工程师，正在用 AI、代码和自动化工具重建身体与内容生产系统。

本周开发进度：
[填写进度]

本周身体记录：
[填写体重、训练、饮食情况]

评论区问题：
[填写评论]

请生成 10 个下周选题。每个选题要包含：
1. B站长视频标题
2. 抖音切片标题
3. 小红书图文标题
4. 适合的开头钩子
5. 为什么这个选题值得拍
```

## 脚本模块

脚本模块应该围绕“一个主题，多平台版本”设计。

同一个主题应生成：

- B站长视频脚本。
- 抖音短视频脚本。
- 小红书图文结构。
- 知乎长文框架。
- 公众号文章框架。

脚本生成流程：

```text
主题输入
→ AI 生成长视频结构
→ 人工调整口吻
→ AI 拆成多个短视频切片
→ AI 生成图文和长文版本
→ 人工确认后进入录制
```

脚本不能完全交给 AI。AI 负责结构和初稿，你负责真实经历、情绪判断和表达口吻。

## 转写模块

转写模块把视频或音频转成可处理文本。

可选实现：

- 本地 Whisper。
- Whisper API。
- 飞书妙记导出的文本。
- 讯飞听见导出的文本。

第一阶段可以先支持导入已有转写文本，不必马上实现完整语音识别。等流程跑顺后，再接入本地 Whisper 或第三方 API。

输出文件：

```text
transcript.raw.md
transcript.cleaned.md
```

AI 可以做：

- 清理口癖。
- 按主题分段。
- 标记适合切片的段落。
- 提取标题候选。
- 提取金句。

## 切片模块

切片模块的目标是从长视频中生成抖音、视频号、小红书短视频素材。

第一阶段可以半自动：

```text
转写稿
→ AI 建议切片点
→ 人工确认 start/end
→ ffmpeg 自动切片
```

切片计划格式：

```json
[
  {
    "id": "clip-01",
    "title": "我为什么不用一个万能 AI 提示词",
    "platform": ["douyin", "xiaohongshu"],
    "start": "00:03:12",
    "end": "00:04:28",
    "hook": "我一开始也以为，一个系统提示词就够了。",
    "reason": "这个片段有明确反差和技术判断，适合短视频。"
  }
]
```

`ffmpeg` 可处理：

- 按时间切片。
- 横屏转竖屏。
- 添加背景模糊。
- 保留中间主体区域。
- 调整码率和分辨率。
- 合并片头片尾。

第一阶段先实现按时间切片和横竖屏转换，不急着做复杂自动剪辑。

## 字幕模块

字幕模块包括两类输出：

- 平台可识别字幕：`.srt`
- 烧录到视频里的样式字幕：`.ass`

字幕生成流程：

```text
转写文本
→ 按句子切分
→ 对齐时间轴
→ 生成 SRT
→ 生成 ASS 样式字幕
→ ffmpeg 烧录字幕
```

第一阶段可先手动提供时间轴，或从转写工具导出 SRT。AI 负责：

- 清理语病。
- 缩短长句。
- 调整字幕断句。
- 生成短视频风格字幕。

字幕风格建议：

- 抖音：大字、快节奏、重点词高亮。
- B站：清晰、完整、不过度花哨。
- 小红书：适合竖屏，标题感强。

## 小红书图文生成器

小红书图文生成器可以做成网页工具。

输入：

- 视频脚本。
- 转写稿。
- 主题。
- 过程截图。
- 数据截图。

AI 输出：

- 9 图结构。
- 每张图标题。
- 每张图正文。
- 封面标题。
- 正文文案。
- 话题标签。

页面功能：

- 选择模板。
- 编辑每张图的标题和正文。
- 上传截图。
- 自动套用 Rebuild Me 品牌样式。
- 导出 PNG。

第一阶段模板：

| 模板 | 用途 |
|---|---|
| 技术拆解模板 | 适合讲 AI、代码、工具链 |
| 阶段总结模板 | 适合周报、月报 |
| 对比模板 | 适合前后状态、方案对比 |
| 过程模板 | 适合从问题到解决方案 |

## 公众号 Markdown 格式化器

公众号格式化器可以基于你已有的 Markdown 转公众号样式能力升级。

新增 AI 能力：

- 视频转写稿整理成文章。
- 自动生成标题和摘要。
- 自动生成小标题。
- 自动插入引用和重点句。
- 自动生成图片占位。
- 自动生成结尾引导。

工具输出：

- 公众号可粘贴 HTML。
- Markdown 原文。
- 图片清单。
- 封面标题建议。

注意：公众号文章不能只是视频逐字稿。AI 应把口播内容整理成更适合阅读的结构。

## 知乎长文生成器

知乎更适合技术思考和经验复盘。

输入：

- B站脚本。
- 转写稿。
- 代码片段。
- 项目截图。
- 本周数据。

输出：

- 文章标题。
- 摘要。
- 正文。
- 代码块。
- 插图说明。
- 结尾问题。

知乎文章应比公众号更偏分析，少一点情绪，多一点推理。比如：

- 为什么 AI 应用不该只有一个全局提示词。
- 本地优先应用为什么要选择 IndexedDB。
- 我如何用 ffmpeg 和 AI 设计短视频切片工具。

## Slide Video 生成器

你已有图片制作 slide video 的脚本基础，可以升级成 Markdown 到视频的流水线。

输入：

- Markdown 文章。
- 图片素材。
- 配音文件。
- 字幕文本。

流程：

```text
Markdown
→ AI 拆成 slides
→ 生成每页标题和要点
→ 套用品牌模板
→ 导出图片
→ 合成 slide video
→ 加配音和字幕
```

适合内容：

- 技术解释。
- 工具使用教程。
- 周报总结。
- 小红书图文转视频。

第一阶段不用追求复杂动画。清晰的文字、稳定的节奏、统一的视觉风格更重要。

## 封面生成器

封面生成器应该支持不同平台尺寸：

| 平台 | 推荐比例 |
|---|---|
| B站 | 16:9 |
| 抖音 | 9:16 |
| 小红书 | 3:4 或 4:5 |
| 公众号 | 2.35:1 |
| 知乎 | 16:9 或横图 |

输入：

- 标题。
- 副标题。
- 期数。
- 核心数据。
- 背景图。
- 平台。

输出：

- PNG 封面。
- 可编辑模板数据。

Rebuild Me 封面风格应统一：

- 深色背景。
- 代码或终端感。
- 一个核心数字。
- 暖橙行动色。
- 青蓝数据色。
- 少装饰，强识别。

## 多平台文案生成器

同一个视频发布到不同平台时，标题和简介不能完全一样。

工具应生成：

| 平台 | 输出 |
|---|---|
| B站 | 标题、简介、分P、标签、置顶评论 |
| 抖音 | 标题、口播式简介、话题、评论区引导 |
| 小红书 | 标题、正文、标签、图片文案 |
| 知乎 | 标题、摘要、正文、问题匹配建议 |
| 公众号 | 标题、摘要、正文、封面文案 |

每个平台的语气不同：

- 抖音更直接，前 3 秒要有冲突。
- B站更完整，强调过程和技术细节。
- 小红书更像笔记，强调可收藏和图文结构。
- 知乎更重分析，强调为什么和怎么做。
- 公众号更重连续性和个人叙事。

## 数据复盘模块

后续应建立内容数据表，记录每条内容的表现。

字段建议：

| 字段 | 说明 |
|---|---|
| episodeId | 内容期数 |
| platform | 平台 |
| title | 标题 |
| publishDate | 发布时间 |
| views | 播放/阅读 |
| likes | 点赞 |
| comments | 评论 |
| shares | 分享 |
| saves | 收藏 |
| followersGained | 涨粉 |
| productionHours | 制作耗时 |
| topicType | 选题类型 |
| notes | 备注 |

AI 可分析：

- 哪类选题更容易爆。
- 哪个平台更适合你。
- 哪种标题更有效。
- 哪种内容更容易转粉。
- 哪些评论可以变成新选题。

## AI Prompt 设计

Content Factory 的提示词也应该模块化，不应该一个万能提示词处理所有任务。

建议提示词目录：

```text
prompts/
  topic-generator.md
  long-script-generator.md
  short-clip-script-generator.md
  clip-detector.md
  xiaohongshu-converter.md
  zhihu-converter.md
  wechat-converter.md
  subtitle-polisher.md
  cover-copy-generator.md
  data-review.md
```

每个 Prompt 都应明确：

- 输入数据。
- 输出格式。
- 平台风格。
- 字数限制。
- 禁止事项。
- 示例输出。

输出应尽量结构化，方便工具直接消费。例如小红书图文生成器输出 JSON：

```json
{
  "title": "我用 AI 和代码做了第一版健身工具原型",
  "cover": {
    "headline": "不画原型，直接写出来",
    "subtitle": "Rebuild Me Day 02"
  },
  "pages": [
    {
      "page": 1,
      "title": "为什么不先画 Figma",
      "body": "因为我需要的是能录屏、能点击、能快速迭代的真实原型。"
    }
  ],
  "caption": "今天把 Rebuild Me 第一版 HTML 原型跑起来了...",
  "tags": ["程序员", "AI工具", "独立开发", "健身减脂"]
}
```

## Web 工具设计

Content Factory 不应只是一堆脚本，后续可以逐步做成网页端工具。

第一阶段可开发这些页面：

| 页面 | 功能 |
|---|---|
| 内容项目管理 | 查看每期内容状态 |
| 脚本编辑器 | 生成和修改多平台脚本 |
| 切片计划编辑器 | 查看 AI 建议切片点，人工调整 |
| 小红书图文编辑器 | 生成 9 图并导出 |
| 公众号格式化器 | Markdown 转公众号 HTML |
| 封面生成器 | 多平台封面导出 |
| 数据复盘页 | 记录各平台数据并分析 |

这套网页工具也可以开源，成为 `Rebuild Me Content Factory` 的正式产品形态。

## 技术选型

第一阶段脚本工具：

| 模块 | 技术 |
|---|---|
| 音视频处理 | `ffmpeg` |
| 自动化脚本 | Python |
| 配置文件 | JSON / YAML |
| 文档 | Markdown |
| AI 接入 | DeepSeek API / OpenAI-compatible Provider |
| 字幕 | SRT / ASS |
| 图片生成 | Python PIL / SVG / HTML Canvas |

网页工具阶段：

| 模块 | 技术 |
|---|---|
| 前端 | React + TypeScript + Vite |
| 样式 | Tailwind CSS |
| 本地存储 | IndexedDB / Dexie.js |
| 模板渲染 | HTML/CSS/SVG/Canvas |
| 图片导出 | snapdom / SVG export / Canvas |
| 状态管理 | Zustand |
| AI 配置 | localStorage 保存 API Key 和 Provider 配置 |

这个技术栈可以与 Rebuild Me 主项目保持一致，降低维护成本。

## 开源拆分

可以拆成两个仓库，也可以先放在一个组织下：

```text
rebuild-me
rebuild-me-content-factory
```

`rebuild-me` 是身体重建工具，`rebuild-me-content-factory` 是内容生产工具。

两者共享：

- 品牌视觉。
- AI Provider 抽象。
- Prompt 管理方式。
- 本地优先原则。
- 导入导出设计。
- 数据复盘思路。

## 视频素材设计

每个工具模块都能成为一期视频。

| 模块 | 视频选题 |
|---|---|
| 切片工具 | 我用 ffmpeg 和 AI 做了一个自动切片工具 |
| 小红书图文生成器 | 我给自己做了一个小红书图文生成器 |
| 公众号格式化器 | 我把视频脚本自动转成公众号长文 |
| Slide Video 生成器 | 我把一篇 Markdown 自动生成成短视频 |
| 数据复盘模块 | 我用 AI 分析自己的内容数据，决定下周拍什么 |
| Prompt 模块 | 为什么内容工厂也不能只有一个万能提示词 |
| 封面生成器 | 我做了一个统一品牌风格的封面生成器 |

这会让你的账号形成一条非常清晰的内容线：

> 我不仅在做内容，我还在做自己的内容生产工具。

## 第一阶段范围

第一阶段目标是跑通一条完整内容链路，不做大而全。

建议先实现：

- 统一目录结构。
- 一条视频的脚本生成。
- 视频音频提取。
- 导入转写稿。
- AI 生成切片计划。
- 根据切片计划用 `ffmpeg` 切出短视频。
- 生成抖音发布文案。
- 生成小红书图文文案。
- 生成知乎/公众号长文初稿。
- 生成封面标题。

暂不做：

- 自动上传发布。
- 自动登录平台。
- 自动抓取平台数据。
- 复杂时间轴编辑器。
- 多人协作。
- 云同步。

## 第二阶段范围

第二阶段可以加入：

- 小红书图文网页编辑器。
- 公众号 Markdown 格式化网页工具。
- 封面生成器。
- ASS 字幕样式编辑器。
- Slide Video 生成器。
- 平台数据录入和复盘。
- Prompt 模板管理。
- AI Provider 配置页面。

## 第三阶段范围

第三阶段可以探索：

- 本地 Whisper 自动转写。
- 自动检测高能片段。
- 自动生成竖屏版布局。
- 自动生成多语言字幕。
- 自动生成英文版内容。
- 接入评论区分析。
- 半自动发布。
- 开源插件生态。

## 工作流示例

一条 B站长视频可以这样处理：

```text
1. 在 TRAE 中生成 B站长视频脚本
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
```

## 风险与边界

### 不要一开始追求全自动

全自动剪辑容易产生看起来正确但不好看的视频。早期应该保留人工判断，尤其是切片点、标题和情绪表达。

### 不要让 AI 味太重

AI 可以生成初稿，但个人叙事必须保留你的语言。Rebuild Me 的价值在于真实，不是内容工厂的机械产出。

### 不要让工具开发吞掉内容生产

工具是为了生产内容，不是为了逃避发布。每个工具模块都应该围绕真实发布需求开发，不要做与当前内容无关的复杂功能。

### 不要忽视运动本身

Content Factory 是为了帮你更高效地产出内容，不是让你坐得更久。工具链也应该记录每周运动和休息，避免内容系统反过来压垮身体。

## 成功标准

第一阶段成功标准：

- 一条长视频能生成 3 个短视频切片。
- 一条视频能生成小红书图文初稿。
- 一条视频能生成知乎/公众号长文初稿。
- 所有素材能按期数归档。
- 整个流程比纯手工至少节省一半时间。

第二阶段成功标准：

- 有可视化网页工具。
- 小红书图文和公众号格式化能稳定使用。
- 每周能稳定输出多平台内容。
- 工具链本身开始获得开源关注。

第三阶段成功标准：

- 内容生产流程形成个人标准。
- 工具链可以被其他创作者使用。
- 项目带来粉丝、Star、咨询、合作或工作机会。

## 总结

Rebuild Me Content Factory 的意义不只是提高剪辑效率。它是你用前端、脚本、AI 和自动化重新组织个人生产力的系统。

这套系统会让你从“一个正在做自媒体的人”，变成“一个正在用代码搭建自媒体生产系统的人”。前者容易被平台节奏牵着走，后者有更强的技术壁垒、内容壁垒和开源价值。

Rebuild Me 的主线因此可以更完整：

> 我用 AI 和代码重建身体，也用 AI 和代码重建自己的内容生产能力。

这句话可以成为你后续账号和项目的长期叙事核心。
