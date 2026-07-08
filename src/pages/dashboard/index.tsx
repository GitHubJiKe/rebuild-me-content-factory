export function DashboardPage() {
  const stats = [
    { label: '内容项目', value: '0', color: 'text-brand-orange' },
    { label: '已发布', value: '0', color: 'text-success' },
    { label: '草稿中', value: '0', color: 'text-brand-cyan' },
    { label: '本周产出', value: '0h', color: 'text-warning' },
  ]

  const pipelineSteps = [
    { name: '选题', status: 'pending' },
    { name: '脚本', status: 'pending' },
    { name: '录制', status: 'pending' },
    { name: '转写', status: 'pending' },
    { name: '切片', status: 'pending' },
    { name: '字幕', status: 'pending' },
    { name: '多平台转制', status: 'pending' },
    { name: '发布归档', status: 'pending' },
  ] as const

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-text-primary">内容工厂</h1>
        <p className="text-text-secondary mt-1">
          用 AI 和代码重建你的内容生产能力
        </p>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {stats.map((stat) => (
          <div
            key={stat.label}
            className="bg-card border border-border rounded-xl p-5"
          >
            <div className={`text-3xl font-bold ${stat.color}`}>
              {stat.value}
            </div>
            <div className="text-sm text-text-secondary mt-1">{stat.label}</div>
          </div>
        ))}
      </div>

      <div className="bg-card border border-border rounded-xl p-6">
        <h2 className="text-lg font-semibold text-text-primary mb-4">
          内容生产流水线
        </h2>
        <div className="flex flex-wrap items-center gap-2">
          {pipelineSteps.map((step, index) => (
            <div key={step.name} className="flex items-center">
              <div className="flex items-center gap-2 px-3 py-2 rounded-lg bg-card-secondary text-text-secondary text-sm">
                <span className="w-5 h-5 rounded-full bg-page-bg flex items-center justify-center text-xs">
                  {index + 1}
                </span>
                {step.name}
              </div>
              {index < pipelineSteps.length - 1 && (
                <div className="mx-1 text-text-muted">→</div>
              )}
            </div>
          ))}
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="bg-card border border-border rounded-xl p-6">
          <h2 className="text-lg font-semibold text-text-primary mb-4">
            快速开始
          </h2>
          <div className="space-y-3">
            <QuickAction
              title="创建新内容项目"
              desc="从零开始一期新内容"
              href="/episodes"
            />
            <QuickAction
              title="配置 AI Provider"
              desc="设置 API Key 以使用 AI 功能"
              href="/ai-settings"
            />
            <QuickAction
              title="查看使用指南"
              desc="了解内容生产流程"
              href="/"
            />
          </div>
        </div>

        <div className="bg-card border border-border rounded-xl p-6">
          <h2 className="text-lg font-semibold text-text-primary mb-4">
            最近动态
          </h2>
          <div className="text-text-secondary text-sm">
            暂无内容，创建你的第一个内容项目吧！
          </div>
        </div>
      </div>
    </div>
  )
}

function QuickAction({
  title,
  desc,
  href,
}: {
  title: string
  desc: string
  href: string
}) {
  return (
    <a
      href={href}
      className="block p-4 rounded-lg bg-card-secondary hover:bg-card-hover transition-colors border border-border-subtle"
    >
      <div className="font-medium text-text-primary">{title}</div>
      <div className="text-sm text-text-secondary mt-0.5">{desc}</div>
    </a>
  )
}
