import { Plus } from 'lucide-react'
import { useEpisodesStore } from '@/stores/episodes'
import { formatDate, formatEpisodeNumber } from '@/utils'
import type { Episode } from '@/types'

const statusLabels: Record<Episode['status'], string> = {
  idea: '选题阶段',
  scripting: '脚本阶段',
  recording: '录制阶段',
  editing: '剪辑阶段',
  published: '已发布',
  archived: '已归档',
}

const statusColors: Record<Episode['status'], string> = {
  idea: 'bg-brand-cyan/10 text-brand-cyan',
  scripting: 'bg-warning/10 text-warning',
  recording: 'bg-brand-orange/10 text-brand-orange',
  editing: 'bg-brand-cyan/10 text-brand-cyan',
  published: 'bg-success/10 text-success',
  archived: 'bg-text-muted/20 text-text-muted',
}

export function EpisodesPage() {
  const { episodes, loading, addEpisode } = useEpisodesStore()

  const handleCreate = () => {
    const number = episodes.length + 1
    addEpisode({
      episodeNumber: number,
      title: '新内容项目',
      slug: `episode-${number}`,
      status: 'idea',
      topicType: '技术分享',
      tags: [],
    })
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-text-primary">内容项目</h1>
          <p className="text-text-secondary mt-1">管理所有内容期数</p>
        </div>
        <button
          onClick={handleCreate}
          className="flex items-center gap-2 px-4 py-2 bg-brand-orange text-white rounded-lg hover:bg-brand-orange/90 transition-colors"
        >
          <Plus size={18} />
          新建项目
        </button>
      </div>

      {loading ? (
        <div className="text-text-secondary">加载中...</div>
      ) : episodes.length === 0 ? (
        <div className="bg-card border border-border rounded-xl p-12 text-center">
          <div className="text-text-secondary mb-4">还没有内容项目</div>
          <button
            onClick={handleCreate}
            className="px-4 py-2 bg-brand-orange text-white rounded-lg hover:bg-brand-orange/90 transition-colors"
          >
            创建第一个项目
          </button>
        </div>
      ) : (
        <div className="grid gap-4">
          {episodes.map((episode) => (
            <EpisodeCard key={episode.id} episode={episode} />
          ))}
        </div>
      )}
    </div>
  )
}

function EpisodeCard({ episode }: { episode: Episode }) {
  return (
    <div className="bg-card border border-border rounded-xl p-5 hover:border-brand-orange/50 transition-colors cursor-pointer">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 rounded-lg bg-card-secondary flex items-center justify-center font-mono text-brand-orange font-bold">
            {formatEpisodeNumber(episode.episodeNumber)}
          </div>
          <div>
            <h3 className="font-semibold text-text-primary">{episode.title}</h3>
            <div className="flex items-center gap-3 mt-1 text-sm text-text-secondary">
              <span>{formatDate(episode.createdAt)}</span>
              <span>·</span>
              <span>{episode.topicType}</span>
            </div>
          </div>
        </div>
        <span
          className={`px-3 py-1 rounded-full text-xs font-medium ${statusColors[episode.status]}`}
        >
          {statusLabels[episode.status]}
        </span>
      </div>

      {episode.tags.length > 0 && (
        <div className="flex flex-wrap gap-2 mt-4">
          {episode.tags.map((tag) => (
            <span
              key={tag}
              className="px-2 py-0.5 bg-card-secondary text-text-secondary text-xs rounded"
            >
              #{tag}
            </span>
          ))}
        </div>
      )}
    </div>
  )
}
