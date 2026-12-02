import http from '@/api/http'
import type { Checkin, CheckinStats, PageResult } from '@/types'

export interface CheckinPayload {
  plan_id: number | null
  checkin_date: string
  duration_minutes: number
  intensity: 'low' | 'medium' | 'high'
  note: string
}

export async function fetchCheckinStats(): Promise<CheckinStats> {
  const response = await http.get<CheckinStats>('/checkins/stats')
  return response.data
}

export async function fetchCheckins(page = 1, pageSize = 20): Promise<PageResult<Checkin>> {
  const response = await http.get<PageResult<Checkin>>('/checkins', {
    params: { page, page_size: pageSize },
  })
  return response.data
}

export async function createCheckin(payload: CheckinPayload): Promise<Checkin> {
  const response = await http.post<Checkin>('/checkins', payload)
  return response.data
}

export async function deleteCheckin(id: number): Promise<void> {
  await http.delete(`/checkins/${id}`)
}
