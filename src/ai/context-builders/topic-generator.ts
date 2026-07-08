import { chatJson } from '@/ai/providers'
import { useAiSettingsStore } from '@/stores/ai-settings'
import type { Topic } from '@/types'

const SYSTEM_PROMPT = `你是 Rebuild Me 的内容策划助手，擅长根据开发进度、身体记录和平台数据生成多平台选题。

请输出 JSON 格式，结构如下：
{
  "topics": [
    {
      "bilibiliTitle": "B站长视频标题",
      "douyinTitle": "抖音切片标题",
      "xiaohongshuTitle": "小红书图文标题",
      "hook": "开头钩子（前3秒）",
      "reason": "为什么这个选题值得拍",
      "suitablePlatforms": ["bilibili", "douyin"],
      "topicType": "技术分享|个人记录|工具教程|数据复盘"
    }
  ]
}

要求：
- 生成 10 个选题
- 每个选题要真实可行，符合 Rebuild Me 主题
- 标题要有吸引力但不标题党
- 选题类型包括：技术分享、个人记录、工具教程、数据复盘等`

export async function generateTopics(input: {
  devProgress: string
  bodyRecord: string
  comments?: string
  count?: number
}): Promise<Topic[]> {
  const provider = useAiSettingsStore.getState().getActiveProvider()

  const userPrompt = `本周开发进度：
${input.devProgress}

本周身体记录：
${input.bodyRecord}

${input.comments ? `评论区问题：\n${input.comments}` : ''}

请生成 ${input.count || 10} 个下周选题。`

  const result = await chatJson<{ topics: Omit<Topic, 'id' | 'createdAt'>[] }>(
    [
      { role: 'system', content: SYSTEM_PROMPT },
      { role: 'user', content: userPrompt },
    ],
    { temperature: 0.8 },
    provider,
  )

  const now = Date.now()
  return result.topics.map((t, i) => ({
    ...t,
    id: `topic-${now}-${i}`,
    createdAt: now,
  }))
}
