export type Platform = 'bilibili' | 'douyin' | 'xiaohongshu' | 'zhihu' | 'wechat'

export type AiProviderType = 'deepseek' | 'openai' | 'anthropic' | 'custom'

export interface AiProviderConfig {
  id: string
  type: AiProviderType
  name: string
  apiKey: string
  baseUrl?: string
  model?: string
  isDefault?: boolean
}

export interface AiMessage {
  role: 'system' | 'user' | 'assistant'
  content: string
}

export interface AiChatOptions {
  providerId?: string
  model?: string
  temperature?: number
  maxTokens?: number
  responseFormat?: 'json' | 'text'
}

export interface Episode {
  id: string
  episodeNumber: number
  title: string
  slug: string
  status: 'idea' | 'scripting' | 'recording' | 'editing' | 'published' | 'archived'
  topicType: string
  createdAt: number
  updatedAt: number
  publishedAt?: number
  tags: string[]
  notes?: string
}

export interface Script {
  id: string
  episodeId: string
  platform: Platform
  title: string
  summary: string
  content: string
  tags: string[]
  createdAt: number
  updatedAt: number
}

export interface Clip {
  id: string
  episodeId: string
  title: string
  start: string
  end: string
  hook: string
  reason: string
  platforms: Platform[]
  confidence?: number
  createdAt: number
}

export interface XiaohongshuNote {
  id: string
  episodeId: string
  title: string
  cover: {
    headline: string
    subtitle: string
    template: string
  }
  pages: XhsPage[]
  caption: string
  tags: string[]
  topics: string[]
  createdAt: number
  updatedAt: number
}

export interface XhsPage {
  page: number
  title: string
  body: string
  visualType: 'text' | 'screenshot' | 'data' | 'illustration'
  imagePrompt?: string
}

export interface Article {
  id: string
  episodeId: string
  platform: 'zhihu' | 'wechat'
  title: string
  summary: string
  content: string
  topics: string[]
  endingQuestion?: string
  createdAt: number
  updatedAt: number
}

export interface Cover {
  id: string
  episodeId: string
  platform: Platform
  mainTitle: string
  subtitle: string
  episodeNumber?: string
  keyNumber?: string
  tag?: string
  layout: string
  imageUrl?: string
  createdAt: number
}

export interface PlatformData {
  id: string
  episodeId: string
  platform: Platform
  title: string
  publishDate: number
  views: number
  likes: number
  comments: number
  shares: number
  saves: number
  followersGained: number
  productionHours: number
  notes?: string
}

export interface Topic {
  id: string
  bilibiliTitle: string
  douyinTitle: string
  xiaohongshuTitle: string
  hook: string
  reason: string
  suitablePlatforms: Platform[]
  topicType: string
  createdAt: number
}

export interface TranscriptSegment {
  index: number
  start: number
  end: number
  text: string
  highlight?: string[]
}

export interface Transcript {
  id: string
  episodeId: string
  rawText: string
  cleanedText?: string
  segments: TranscriptSegment[]
  language: string
  duration: number
  createdAt: number
}
