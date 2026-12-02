<template>
  <div class="glass-card p-5">
    <div class="flex items-center justify-between">
      <div>
        <h3 class="text-lg font-bold">打卡日历</h3>
        <p class="muted-text mt-1">霓虹圆点代表当天已完成训练。</p>
      </div>
      <div class="flex items-center gap-2">
        <button type="button" class="ghost-button !px-3 !py-2" @click="shiftMonth(-1)">
          <ChevronLeft class="h-4 w-4" />
        </button>
        <span class="min-w-[110px] text-center text-sm font-semibold">{{ monthLabel }}</span>
        <button type="button" class="ghost-button !px-3 !py-2" @click="shiftMonth(1)">
          <ChevronRight class="h-4 w-4" />
        </button>
      </div>
    </div>

    <div class="mt-5 grid grid-cols-7 gap-1 text-center text-[11px] text-slate-500">
      <span v-for="label in weekLabels" :key="label" class="py-2">{{ label }}</span>
    </div>
    <div class="grid grid-cols-7 gap-1">
      <button
        v-for="cell in cells"
        :key="cell.key"
        type="button"
        class="relative flex h-11 cursor-pointer items-center justify-center rounded-xl text-sm transition"
        :class="[
          cell.iso === today ? 'ring-1 ring-neon-cyan/70 text-white' : 'text-slate-300',
          checkedSet.has(cell.iso) ? 'bg-neon-lime/15 font-bold text-neon-lime' : 'hover:bg-white/5',
        ]"
        :disabled="!cell.iso"
        @click="cell.iso && $emit('select', cell.iso)"
      >
        {{ cell.day || '' }}
        <span v-if="checkedSet.has(cell.iso)" class="absolute bottom-1 h-1.5 w-1.5 rounded-full bg-neon-lime shadow-glow" />
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { ChevronLeft, ChevronRight } from 'lucide-vue-next'

import { todayISO } from '@/utils/format'

const props = defineProps<{ dates: string[] }>()
defineEmits<{ select: [date: string] }>()

const today = todayISO()
const viewDate = ref(new Date())
const weekLabels = ['日', '一', '二', '三', '四', '五', '六']

const checkedSet = computed(() => new Set(props.dates))
const monthLabel = computed(() => `${viewDate.value.getFullYear()} 年 ${viewDate.value.getMonth() + 1} 月`)

const cells = computed(() => {
  const year = viewDate.value.getFullYear()
  const month = viewDate.value.getMonth()
  const firstWeekday = new Date(year, month, 1).getDay()
  const daysInMonth = new Date(year, month + 1, 0).getDate()
  const result: Array<{ key: string; iso: string; day: number }> = []

  for (let index = 0; index < firstWeekday; index += 1) {
    result.push({ key: `blank-${index}`, iso: '', day: 0 })
  }
  for (let day = 1; day <= daysInMonth; day += 1) {
    const date = new Date(year, month, day)
    result.push({ key: isoOf(date), iso: isoOf(date), day })
  }
  return result
})

function isoOf(date: Date): string {
  const offset = date.getTimezoneOffset() * 60_000
  return new Date(date.getTime() - offset).toISOString().slice(0, 10)
}

function shiftMonth(value: number): void {
  viewDate.value = new Date(viewDate.value.getFullYear(), viewDate.value.getMonth() + value, 1)
}
</script>
