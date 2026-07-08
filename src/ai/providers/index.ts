import type { AiMessage, AiChatOptions, AiProviderConfig } from '@/types'

export async function chat(
  messages: AiMessage[],
  options: AiChatOptions = {},
  provider?: AiProviderConfig,
): Promise<string> {
  if (!provider) {
    throw new Error('未配置 AI Provider，请先在设置中添加 API Key')
  }

  if (!provider.apiKey) {
    throw new Error('API Key 为空，请先配置')
  }

  const baseUrl = provider.baseUrl || 'https://api.deepseek.com/v1'
  const model = options.model || provider.model || 'deepseek-chat'

  const body: Record<string, unknown> = {
    model,
    messages,
    temperature: options.temperature ?? 0.7,
  }

  if (options.maxTokens) {
    body.max_tokens = options.maxTokens
  }

  if (options.responseFormat === 'json') {
    body.response_format = { type: 'json_object' }
  }

  const response = await fetch(`${baseUrl}/chat/completions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${provider.apiKey}`,
    },
    body: JSON.stringify(body),
  })

  if (!response.ok) {
    const errorText = await response.text()
    throw new Error(`AI 请求失败 (${response.status}): ${errorText}`)
  }

  const data = await response.json()
  const content = data.choices?.[0]?.message?.content

  if (!content) {
    throw new Error('AI 返回内容为空')
  }

  return content
}

export async function chatJson<T>(
  messages: AiMessage[],
  options: AiChatOptions = {},
  provider?: AiProviderConfig,
): Promise<T> {
  const content = await chat(
    messages,
    { ...options, responseFormat: 'json' },
    provider,
  )

  try {
    return JSON.parse(content) as T
  } catch {
    const jsonMatch = content.match(/\{[\s\S]*\}/)
    if (jsonMatch) {
      try {
        return JSON.parse(jsonMatch[0]) as T
      } catch {
        throw new Error('无法解析 AI 返回的 JSON')
      }
    }
    throw new Error('AI 返回格式不是有效的 JSON')
  }
}
