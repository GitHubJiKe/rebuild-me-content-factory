import { Outlet, NavLink } from 'react-router'
import {
  LayoutDashboard,
  FolderKanban,
  FileText,
  Scissors,
  Image as ImageIcon,
  BookOpen,
  Palette,
  BarChart3,
  Bot,
} from 'lucide-react'

const navItems = [
  { to: '/', label: '仪表盘', icon: LayoutDashboard },
  { to: '/episodes', label: '内容项目', icon: FolderKanban },
  { to: '/script-editor', label: '脚本编辑器', icon: FileText },
  { to: '/clip-reviewer', label: '切片计划', icon: Scissors },
  { to: '/xhs-editor', label: '小红书图文', icon: ImageIcon },
  { to: '/wechat-formatter', label: '公众号', icon: BookOpen },
  { to: '/cover-generator', label: '封面生成', icon: Palette },
  { to: '/data-review', label: '数据复盘', icon: BarChart3 },
  { to: '/ai-settings', label: 'AI 设置', icon: Bot },
] as const

export function AppLayout() {
  return (
    <div className="flex min-h-screen">
      <nav className="hidden md:flex w-60 flex-col border-r border-border bg-card p-4 gap-1">
        <div className="mb-6 px-3">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-md bg-brand-orange flex items-center justify-center">
              <span className="text-white font-bold text-sm">R</span>
            </div>
            <div>
              <h1 className="text-base font-semibold text-text-primary">Content Factory</h1>
              <p className="text-xs text-text-muted">Rebuild Me</p>
            </div>
          </div>
        </div>

        <div className="text-xs text-text-muted uppercase tracking-wider px-3 mb-2 mt-4">
          内容生产
        </div>
        {navItems.slice(0, 7).map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2 text-sm transition-colors ${
                isActive
                  ? 'bg-card-secondary text-brand-orange font-medium'
                  : 'text-text-secondary hover:bg-card-secondary hover:text-text-primary'
              }`
            }
          >
            <Icon size={18} />
            {label}
          </NavLink>
        ))}

        <div className="text-xs text-text-muted uppercase tracking-wider px-3 mb-2 mt-6">
          系统设置
        </div>
        {navItems.slice(7).map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2 text-sm transition-colors ${
                isActive
                  ? 'bg-card-secondary text-brand-orange font-medium'
                  : 'text-text-secondary hover:bg-card-secondary hover:text-text-primary'
              }`
            }
          >
            <Icon size={18} />
            {label}
          </NavLink>
        ))}

        <div className="mt-auto pt-4 border-t border-border">
          <div className="px-3 text-xs text-text-muted font-mono">
            v0.0.1
          </div>
        </div>
      </nav>

      <main className="flex-1 p-6 max-w-6xl mx-auto w-full pb-20 md:pb-6">
        <Outlet />
      </main>

      <nav className="md:hidden fixed bottom-0 left-0 right-0 bg-card border-t border-border flex justify-around py-2 z-50">
        {navItems.slice(0, 5).map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `flex flex-col items-center gap-0.5 text-xs px-2 py-1 ${
                isActive ? 'text-brand-orange' : 'text-text-secondary'
              }`
            }
          >
            <Icon size={20} />
            {label}
          </NavLink>
        ))}
      </nav>
    </div>
  )
}
