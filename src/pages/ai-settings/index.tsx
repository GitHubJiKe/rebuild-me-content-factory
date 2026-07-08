import { useState } from 'react'
import { Plus, Trash2, Check } from 'lucide-react'
import { useAiSettingsStore } from '@/stores/ai-settings'
import type { AiProviderType } from '@/types'

const providerTypes: { value: AiProviderType; label: string; desc: string }[] = [
  { value: 'deepseek', label: 'DeepSeek', desc: '深度求索，性价比高' },
  { value: 'openai', label: 'OpenAI', desc: 'GPT 系列模型' },
  { value: 'anthropic', label: 'Anthropic', desc: 'Claude 系列模型' },
  { value: 'custom', label: '自定义', desc: 'OpenAI 兼容接口' },
]

export function AiSettingsPage() {
  const { providers, activeProviderId, setActiveProvider, addProvider, removeProvider } =
    useAiSettingsStore()
  const [showAdd, setShowAdd] = useState(false)
  const [newType, setNewType] = useState<AiProviderType>('deepseek')
  const [newName, setNewName] = useState('')
  const [newApiKey, setNewApiKey] = useState('')
  const [newBaseUrl, setNewBaseUrl] = useState('')
  const [newModel, setNewModel] = useState('')

  const handleAdd = () => {
    if (!newName || !newApiKey) return
    addProvider({
      type: newType,
      name: newName,
      apiKey: newApiKey,
      baseUrl: newBaseUrl || undefined,
      model: newModel || undefined,
    })
    setShowAdd(false)
    setNewName('')
    setNewApiKey('')
    setNewBaseUrl('')
    setNewModel('')
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-text-primary">AI 设置</h1>
        <p className="text-text-secondary mt-1">配置 AI Provider 和 API Key</p>
      </div>

      <div className="bg-card border border-border rounded-xl p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-semibold text-text-primary">
            AI 服务提供商
          </h2>
          <button
            onClick={() => setShowAdd(!showAdd)}
            className="flex items-center gap-2 px-3 py-1.5 bg-brand-orange text-white text-sm rounded-lg hover:bg-brand-orange/90 transition-colors"
          >
            <Plus size={16} />
            添加
          </button>
        </div>

        {showAdd && (
          <div className="mb-6 p-4 bg-card-secondary rounded-lg space-y-4">
            <div>
              <label className="text-sm text-text-secondary mb-2 block">
                提供商类型
              </label>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
                {providerTypes.map((pt) => (
                  <button
                    key={pt.value}
                    onClick={() => setNewType(pt.value)}
                    className={`p-3 rounded-lg text-left transition-colors ${
                      newType === pt.value
                        ? 'bg-brand-orange/20 border border-brand-orange'
                        : 'bg-page-bg border border-border hover:border-text-muted'
                    }`}
                  >
                    <div className="font-medium text-text-primary text-sm">
                      {pt.label}
                    </div>
                    <div className="text-xs text-text-secondary mt-0.5">
                      {pt.desc}
                    </div>
                  </button>
                ))}
              </div>
            </div>

            <div className="grid md:grid-cols-2 gap-4">
              <div>
                <label className="text-sm text-text-secondary mb-1 block">
                  名称
                </label>
                <input
                  type="text"
                  value={newName}
                  onChange={(e) => setNewName(e.target.value)}
                  placeholder="如：我的 DeepSeek"
                  className="w-full px-3 py-2 bg-page-bg border border-border rounded-lg text-text-primary focus:outline-none focus:border-brand-orange"
                />
              </div>
              <div>
                <label className="text-sm text-text-secondary mb-1 block">
                  API Key
                </label>
                <input
                  type="password"
                  value={newApiKey}
                  onChange={(e) => setNewApiKey(e.target.value)}
                  placeholder="sk-..."
                  className="w-full px-3 py-2 bg-page-bg border border-border rounded-lg text-text-primary focus:outline-none focus:border-brand-orange font-mono"
                />
              </div>
              <div>
                <label className="text-sm text-text-secondary mb-1 block">
                  Base URL（可选）
                </label>
                <input
                  type="text"
                  value={newBaseUrl}
                  onChange={(e) => setNewBaseUrl(e.target.value)}
                  placeholder="https://api.deepseek.com/v1"
                  className="w-full px-3 py-2 bg-page-bg border border-border rounded-lg text-text-primary focus:outline-none focus:border-brand-orange font-mono text-sm"
                />
              </div>
              <div>
                <label className="text-sm text-text-secondary mb-1 block">
                  模型（可选）
                </label>
                <input
                  type="text"
                  value={newModel}
                  onChange={(e) => setNewModel(e.target.value)}
                  placeholder="deepseek-chat"
                  className="w-full px-3 py-2 bg-page-bg border border-border rounded-lg text-text-primary focus:outline-none focus:border-brand-orange font-mono text-sm"
                />
              </div>
            </div>

            <div className="flex justify-end gap-2">
              <button
                onClick={() => setShowAdd(false)}
                className="px-4 py-2 text-text-secondary hover:text-text-primary transition-colors"
              >
                取消
              </button>
              <button
                onClick={handleAdd}
                disabled={!newName || !newApiKey}
                className="px-4 py-2 bg-brand-orange text-white rounded-lg hover:bg-brand-orange/90 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                添加
              </button>
            </div>
          </div>
        )}

        {providers.length === 0 ? (
          <div className="text-text-secondary text-center py-8">
            还没有配置 AI Provider
          </div>
        ) : (
          <div className="space-y-3">
            {providers.map((provider) => (
              <div
                key={provider.id}
                className={`p-4 rounded-lg border transition-colors ${
                  provider.id === activeProviderId
                    ? 'border-brand-orange bg-brand-orange/5'
                    : 'border-border bg-card-secondary'
                }`}
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    {provider.id === activeProviderId && (
                      <Check size={18} className="text-brand-orange" />
                    )}
                    <div>
                      <div className="font-medium text-text-primary">
                        {provider.name}
                        {provider.isDefault && (
                          <span className="ml-2 px-2 py-0.5 bg-brand-cyan/10 text-brand-cyan text-xs rounded">
                            默认
                          </span>
                        )}
                      </div>
                      <div className="text-sm text-text-secondary mt-0.5 font-mono">
                        {provider.model || '默认模型'}
                      </div>
                    </div>
                  </div>
                  <div className="flex items-center gap-2">
                    {provider.id !== activeProviderId && (
                      <button
                        onClick={() => setActiveProvider(provider.id)}
                        className="px-3 py-1 text-sm text-brand-orange hover:bg-brand-orange/10 rounded transition-colors"
                      >
                        设为默认
                      </button>
                    )}
                    {!provider.isDefault && (
                      <button
                        onClick={() => removeProvider(provider.id)}
                        className="p-1.5 text-danger hover:bg-danger/10 rounded transition-colors"
                      >
                        <Trash2 size={16} />
                      </button>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="bg-card border border-border rounded-xl p-6">
        <h2 className="text-lg font-semibold text-text-primary mb-4">
          隐私说明
        </h2>
        <p className="text-text-secondary text-sm leading-relaxed">
          API Key 仅保存在本地浏览器的 localStorage 中，不会上传到任何服务器。
          所有 AI 请求直接从浏览器发送到对应的 AI 服务提供商。
        </p>
      </div>
    </div>
  )
}
