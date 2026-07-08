# Prompt 设计规范

Content Factory 的提示词应该模块化，不应该一个万能提示词处理所有任务。

## 目录结构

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

## 每个 Prompt 应包含

1. **角色设定** - 明确 AI 的身份和背景
2. **输入数据** - 明确需要提供什么信息
3. **输出格式** - 明确输出的结构和格式
4. **平台风格** - 明确目标平台的语气和风格
5. **字数限制** - 明确各部分的字数要求
6. **禁止事项** - 明确不应该做什么
7. **示例输出** - 提供一个完整的输出示例

## 输出原则

- 输出应尽量结构化，方便工具直接消费
- 优先使用 JSON 格式输出
- 保持各平台风格差异
- 保留真实经历和个人叙事
