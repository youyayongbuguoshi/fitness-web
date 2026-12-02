import { computed, ref } from 'vue'
import { defineStore } from 'pinia'

import * as checkinsApi from '@/api/checkins'
import type { CheckinPayload } from '@/api/checkins'
import type { Checkin, CheckinStats } from '@/types'

const emptyStats: CheckinStats = {
  total_checkins: 0,
  total_minutes: 0,
  average_minutes: 0,
  weekly_count: 0,
  current_streak: 0,
  longest_streak: 0,
  completion_rate: 0,
}

export const useCheckinStore = defineStore('checkin', () => {
  const stats = ref<CheckinStats>({ ...emptyStats })
  const items = ref<Checkin[]>([])
  const total = ref(0)
  const loading = ref(false)
  const checkedDates = computed(() => items.value.map((item) => item.checkin_date))

  async function load(): Promise<void> {
    loading.value = true
    const [statResult, listResult] = await Promise.all([
      checkinsApi.fetchCheckinStats(),
      checkinsApi.fetchCheckins(1, 50),
    ]).finally(() => {
      loading.value = false
    })
    stats.value = statResult
    items.value = listResult.items
    total.value = listResult.total
  }

  async function create(payload: CheckinPayload): Promise<Checkin> {
    const created = await checkinsApi.createCheckin(payload)
    await load()
    return created
  }

  async function remove(id: number): Promise<void> {
    await checkinsApi.deleteCheckin(id)
    await load()
  }

  return { stats, items, total, loading, checkedDates, load, create, remove }
})
