import http from '@/api/http'
import type { PageResult, PlanPayload, WorkoutPlan } from '@/types'

export interface PlanQuery {
  goal?: string
  status?: string
  page?: number
  page_size?: number
}

export async function fetchPlans(query: PlanQuery = {}): Promise<PageResult<WorkoutPlan>> {
  const response = await http.get<PageResult<WorkoutPlan>>('/plans', { params: query })
  return response.data
}

export async function fetchPlan(id: number): Promise<WorkoutPlan> {
  const response = await http.get<WorkoutPlan>(`/plans/${id}`)
  return response.data
}

export async function createPlan(payload: PlanPayload): Promise<WorkoutPlan> {
  const response = await http.post<WorkoutPlan>('/plans', payload)
  return response.data
}

export async function updatePlan(id: number, payload: Partial<PlanPayload>): Promise<WorkoutPlan> {
  const response = await http.patch<WorkoutPlan>(`/plans/${id}`, payload)
  return response.data
}

export async function deletePlan(id: number): Promise<void> {
  await http.delete(`/plans/${id}`)
}
