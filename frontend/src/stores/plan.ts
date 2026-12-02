import { ref } from 'vue'
import { defineStore } from 'pinia'

import * as plansApi from '@/api/plans'
import type { PlanPayload, WorkoutPlan } from '@/types'

export interface PlanFilters {
  goal: string
  status: string
}

export const usePlanStore = defineStore('plan', () => {
  const items = ref<WorkoutPlan[]>([])
  const total = ref(0)
  const page = ref(1)
  const pageSize = ref(12)
  const loading = ref(false)
  const filters = ref<PlanFilters>({ goal: '', status: '' })
  const current = ref<WorkoutPlan | null>(null)

  async function load(): Promise<void> {
    loading.value = true
    const result = await plansApi
      .fetchPlans({
        goal: filters.value.goal || undefined,
        status: filters.value.status || undefined,
        page: page.value,
        page_size: pageSize.value,
      })
      .finally(() => {
        loading.value = false
      })
    items.value = result.items
    total.value = result.total
  }

  async function loadOne(id: number): Promise<WorkoutPlan> {
    current.value = await plansApi.fetchPlan(id)
    return current.value
  }

  async function create(payload: PlanPayload): Promise<WorkoutPlan> {
    const created = await plansApi.createPlan(payload)
    await load()
    return created
  }

  async function update(id: number, payload: Partial<PlanPayload>): Promise<WorkoutPlan> {
    const updated = await plansApi.updatePlan(id, payload)
    await load()
    return updated
  }

  async function remove(id: number): Promise<void> {
    await plansApi.deletePlan(id)
    await load()
  }

  function setPage(value: number): void {
    page.value = Math.max(1, value)
  }

  return { items, total, page, pageSize, loading, filters, current, load, loadOne, create, update, remove, setPage }
})
