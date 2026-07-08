import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { AiProviderConfig } from '@/types'

interface AiSettingsState {
  providers: AiProviderConfig[]
  activeProviderId: string | null
  setActiveProvider: (id: string) => void
  addProvider: (provider: Omit<AiProviderConfig, 'id'>) => void
  updateProvider: (id: string, updates: Partial<AiProviderConfig>) => void
  removeProvider: (id: string) => void
  getActiveProvider: () => AiProviderConfig | undefined
}

const defaultProviders: AiProviderConfig[] = [
  {
    id: 'deepseek-default',
    type: 'deepseek',
    name: 'DeepSeek',
    apiKey: '',
    baseUrl: 'https://api.deepseek.com/v1',
    model: 'deepseek-chat',
    isDefault: true,
  },
]

export const useAiSettingsStore = create<AiSettingsState>()(
  persist(
    (set, get) => ({
      providers: defaultProviders,
      activeProviderId: 'deepseek-default',

      setActiveProvider: (id: string) => set({ activeProviderId: id }),

      addProvider: (provider) =>
        set((state) => ({
          providers: [
            ...state.providers,
            { ...provider, id: `provider-${Date.now()}` },
          ],
        })),

      updateProvider: (id, updates) =>
        set((state) => ({
          providers: state.providers.map((p) =>
            p.id === id ? { ...p, ...updates } : p,
          ),
        })),

      removeProvider: (id) =>
        set((state) => ({
          providers: state.providers.filter((p) => p.id !== id),
          activeProviderId:
            state.activeProviderId === id
              ? state.providers[0]?.id ?? null
              : state.activeProviderId,
        })),

      getActiveProvider: () => {
        const { providers, activeProviderId } = get()
        return providers.find((p) => p.id === activeProviderId)
      },
    }),
    {
      name: 'cf-ai-settings',
    },
  ),
)
