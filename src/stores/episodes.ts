import { create } from 'zustand'
import type { Episode } from '@/types'
import { db } from '@/db'

interface EpisodesState {
  episodes: Episode[]
  loading: boolean
  fetchEpisodes: () => Promise<void>
  addEpisode: (episode: Omit<Episode, 'id' | 'createdAt' | 'updatedAt'>) => Promise<string>
  updateEpisode: (id: string, updates: Partial<Episode>) => Promise<void>
  deleteEpisode: (id: string) => Promise<void>
  getEpisode: (id: string) => Episode | undefined
}

export const useEpisodesStore = create<EpisodesState>((set, get) => ({
  episodes: [],
  loading: false,

  fetchEpisodes: async () => {
    set({ loading: true })
    const episodes = await db.episodes.orderBy('createdAt').reverse().toArray()
    set({ episodes, loading: false })
  },

  addEpisode: async (episode) => {
    const now = Date.now()
    const id = `ep-${now}`
    const newEpisode: Episode = {
      ...episode,
      id,
      createdAt: now,
      updatedAt: now,
    }
    await db.episodes.add(newEpisode)
    set((state) => ({
      episodes: [newEpisode, ...state.episodes],
    }))
    return id
  },

  updateEpisode: async (id, updates) => {
    const updatedAt = Date.now()
    await db.episodes.update(id, { ...updates, updatedAt })
    set((state) => ({
      episodes: state.episodes.map((e) =>
        e.id === id ? { ...e, ...updates, updatedAt } : e,
      ),
    }))
  },

  deleteEpisode: async (id) => {
    await db.episodes.delete(id)
    set((state) => ({
      episodes: state.episodes.filter((e) => e.id !== id),
    }))
  },

  getEpisode: (id) => {
    return get().episodes.find((e) => e.id === id)
  },
}))
