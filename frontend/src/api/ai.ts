import http from '@/api/http'
import type { AIChatResponse, AIHistoryResponse } from '@/types'

export interface RecommendPayload {
  session_id: string
  goal: string
  level: string
  days_per_week: number
  limitations: string
  notes: string
}

export async function chatWithCoach(message: string, sessionId: string): Promise<AIChatResponse> {
  const response = await http.post<AIChatResponse>('/ai/chat', {
    message,
    session_id: sessionId,
  })
  return response.data
}

export async function recommendPlan(payload: RecommendPayload): Promise<AIChatResponse> {
  const response = await http.post<AIChatResponse>('/ai/recommend', payload)
  return response.data
}

export async function fetchAIHistory(sessionId: string): Promise<AIHistoryResponse> {
  const response = await http.get<AIHistoryResponse>('/ai/history', {
    params: { session_id: sessionId },
  })
  return response.data
}
