import type { ApiErrorShape } from '@/types'

export function todayISO(): string {
  const now = new Date()
  const offset = now.getTimezoneOffset() * 60_000
  return new Date(now.getTime() - offset).toISOString().slice(0, 10)
}

export function formatDate(value: string): string {
  if (!value) return ''
  const date = new Date(value)
  return Number.isNaN(date.getTime()) ? value : date.toLocaleDateString('zh-CN')
}

export function formatDuration(minutes: number): string {
  if (minutes < 60) return `${minutes} 分钟`
  const hours = Math.floor(minutes / 60)
  const rest = minutes % 60
  return rest ? `${hours} 小时 ${rest} 分钟` : `${hours} 小时`
}

export function intensityLabel(value: string): string {
  const labels: Record<string, string> = {
    low: '低强度',
    medium: '中强度',
    high: '高强度',
  }
  return labels[value] || value
}

export function goalLabel(value: string): string {
  const labels: Record<string, string> = {
    '增肌': '力量增肌',
    '减脂': '燃脂塑形',
    '塑形': '线条塑形',
    '提升耐力': '耐力提升',
    '保持健康': '健康维持',
  }
  return labels[value] || value
}

export function levelLabel(value: string): string {
  const labels: Record<string, string> = {
    beginner: '初级',
    intermediate: '进阶',
    advanced: '高阶',
  }
  return labels[value] || value
}

export function errorMessage(error: unknown): string {
  const candidate = error as { response?: { data?: ApiErrorShape }; message?: string }
  return candidate?.response?.data?.message || candidate?.message || '请求失败，请稍后重试'
}

export function clampPage(value: number): number {
  return Math.max(1, Math.floor(value || 1))
}
