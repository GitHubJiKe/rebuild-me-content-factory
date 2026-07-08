import Dexie, { type Table } from 'dexie'
import type {
  Episode,
  Script,
  Clip,
  XiaohongshuNote,
  Article,
  Cover,
  PlatformData,
  Topic,
  Transcript,
} from '@/types'

export class ContentFactoryDB extends Dexie {
  episodes!: Table<Episode, string>
  scripts!: Table<Script, string>
  clips!: Table<Clip, string>
  xiaohongshuNotes!: Table<XiaohongshuNote, string>
  articles!: Table<Article, string>
  covers!: Table<Cover, string>
  platformData!: Table<PlatformData, string>
  topics!: Table<Topic, string>
  transcripts!: Table<Transcript, string>

  constructor() {
    super('rebuild-me-content-factory')
    this.version(1).stores({
      episodes: 'id, episodeNumber, status, topicType, createdAt, updatedAt',
      scripts: 'id, episodeId, platform, createdAt, updatedAt',
      clips: 'id, episodeId, createdAt',
      xiaohongshuNotes: 'id, episodeId, createdAt, updatedAt',
      articles: 'id, episodeId, platform, createdAt, updatedAt',
      covers: 'id, episodeId, platform, createdAt',
      platformData: 'id, episodeId, platform, publishDate',
      topics: 'id, topicType, createdAt',
      transcripts: 'id, episodeId, createdAt',
    })
  }
}

export const db = new ContentFactoryDB()
