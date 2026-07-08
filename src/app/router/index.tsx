import { Routes, Route, Navigate } from 'react-router'
import { AppLayout } from '@/components/layout/AppLayout'
import { DashboardPage } from '@/pages/dashboard'
import { ScriptEditorPage } from '@/pages/script-editor'
import { ClipReviewerPage } from '@/pages/clip-reviewer'
import { XiaohongshuEditorPage } from '@/pages/xhs-editor'
import { WechatFormatterPage } from '@/pages/wechat-formatter'
import { CoverGeneratorPage } from '@/pages/cover-generator'
import { DataReviewPage } from '@/pages/data-review'
import { AiSettingsPage } from '@/pages/ai-settings'
import { EpisodesPage } from '@/pages/episodes'

export function AppRouter() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/episodes" element={<EpisodesPage />} />
        <Route path="/script-editor" element={<ScriptEditorPage />} />
        <Route path="/clip-reviewer" element={<ClipReviewerPage />} />
        <Route path="/xhs-editor" element={<XiaohongshuEditorPage />} />
        <Route path="/wechat-formatter" element={<WechatFormatterPage />} />
        <Route path="/cover-generator" element={<CoverGeneratorPage />} />
        <Route path="/data-review" element={<DataReviewPage />} />
        <Route path="/ai-settings" element={<AiSettingsPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  )
}
