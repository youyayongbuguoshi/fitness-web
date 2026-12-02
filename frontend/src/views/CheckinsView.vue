<template>
  <div class="space-y-7">
    <section>
      <span class="rounded-full border border-neon-lime/30 bg-neon-lime/10 px-3 py-1 text-xs font-bold text-neon-lime">CONSISTENCY WINS</span>
      <h1 class="mt-4 text-[34px] font-black tracking-tight">打卡记录</h1>
      <p class="muted-text mt-2">记录训练时长与强度，让每一次坚持都有迹可循。</p>
    </section>

    <section class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard label="当前连续" :value="checkinStore.stats.current_streak" suffix="天" hint="今天继续保持" :icon="Flame" />
      <StatCard label="最长连续" :value="checkinStore.stats.longest_streak" suffix="天" hint="你的历史最佳" :icon="Trophy" />
      <StatCard label="本月打卡" :value="checkinStore.stats.weekly_count" suffix="次" hint="近 7 天统计" :icon="CalendarCheck" />
      <StatCard label="平均时长" :value="checkinStore.stats.average_minutes" suffix="分钟" hint="单训练日均值" :icon="Timer" />
    </section>

    <p v-if="error" class="rounded-2xl border border-red-400/30 bg-red-500/10 px-4 py-3 text-sm text-red-300">{{ error }}</p>

    <section class="grid gap-5 xl:grid-cols-[1.05fr_0.95fr]">
      <CheckinCalendar :dates="checkinStore.checkedDates" @select="selectedDate = $event" />
      <CheckinForm :plans="planStore.items" :initial-date="selectedDate" @submit="submit" />
    </section>

    <section class="glass-card p-6">
      <div class="flex items-center justify-between">
        <div>
          <h2 class="section-title">训练历史</h2>
          <p class="muted-text mt-1">共 {{ checkinStore.total }} 条记录</p>
        </div>
        <History class="h-6 w-6 text-neon-cyan" />
      </div>
      <div v-if="checkinStore.items.length" class="mt-5 divide-y divide-white/5">
        <div v-for="item in checkinStore.items" :key="item.id" class="flex flex-col gap-3 py-4 sm:flex-row sm:items-center sm:justify-between">
          <div class="flex items-center gap-4">
            <span class="flex h-11 w-11 items-center justify-center rounded-2xl bg-neon-lime/10 text-neon-lime">
              <Check class="h-5 w-5" />
            </span>
            <div>
              <p class="font-semibold text-white">{{ formatDate(item.checkin_date) }}</p>
              <p class="muted-text mt-1 text-xs">{{ item.note || intensityLabel(item.intensity) }}</p>
            </div>
          </div>
          <div class="flex items-center gap-4">
            <span class="rounded-full bg-white/5 px-3 py-1 text-xs text-slate-300">{{ intensityLabel(item.intensity) }}</span>
            <span class="text-sm font-bold text-neon-cyan">{{ formatDuration(item.duration_minutes) }}</span>
            <button type="button" class="ghost-button !px-3 !py-2 text-red-300" @click="remove(item.id)">
              <Trash2 class="h-4 w-4" />
            </button>
          </div>
        </div>
      </div>
      <div v-else class="mt-5 rounded-2xl border border-dashed border-white/10 p-10 text-center muted-text">
        还没有打卡记录，完成第一次训练后就来看看吧。
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import {
  CalendarCheck,
  Check,
  Flame,
  History,
  Timer,
  Trash2,
  Trophy,
} from 'lucide-vue-next'

import CheckinCalendar from '@/components/CheckinCalendar.vue'
import CheckinForm from '@/components/CheckinForm.vue'
import StatCard from '@/components/StatCard.vue'
import type { CheckinPayload } from '@/api/checkins'
import { useCheckinStore } from '@/stores/checkin'
import { usePlanStore } from '@/stores/plan'
import { errorMessage, formatDate, formatDuration, intensityLabel, todayISO } from '@/utils/format'

const checkinStore = useCheckinStore()
const planStore = usePlanStore()
const selectedDate = ref(todayISO())
const error = ref('')

async function submit(payload: CheckinPayload): Promise<void> {
  error.value = ''
  try {
    await checkinStore.create(payload)
  } catch (reason) {
    error.value = errorMessage(reason)
  }
}

async function remove(id: number): Promise<void> {
  if (!window.confirm('确定删除这条打卡记录吗？')) return
  await checkinStore.remove(id)
}

onMounted(async () => {
  await Promise.all([checkinStore.load(), planStore.load()])
})
</script>
