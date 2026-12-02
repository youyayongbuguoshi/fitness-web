<template>
  <form class="glass-card p-5" @submit.prevent="submit">
    <div class="flex items-center justify-between">
      <div>
        <h3 class="text-lg font-bold">记录今天的训练</h3>
        <p class="muted-text mt-1">每次打卡都会计入连续训练天数。</p>
      </div>
      <Flame class="h-6 w-6 text-neon-lime" />
    </div>

    <div class="mt-5 grid gap-4 sm:grid-cols-2">
      <div>
        <label class="mb-2 block text-sm font-medium text-slate-300">打卡日期</label>
        <input v-model="form.checkin_date" class="glass-input" type="date" required />
      </div>
      <div>
        <label class="mb-2 block text-sm font-medium text-slate-300">关联计划</label>
        <select v-model="form.plan_id" class="glass-input">
          <option :value="null">不关联计划</option>
          <option v-for="plan in plans" :key="plan.id" :value="plan.id">{{ plan.title }}</option>
        </select>
      </div>
      <div>
        <label class="mb-2 block text-sm font-medium text-slate-300">训练时长（分钟）</label>
        <input v-model.number="form.duration_minutes" class="glass-input" type="number" min="1" max="1440" required />
      </div>
      <div>
        <label class="mb-2 block text-sm font-medium text-slate-300">训练强度</label>
        <select v-model="form.intensity" class="glass-input">
          <option value="low">低强度 · 恢复</option>
          <option value="medium">中强度 · 稳定</option>
          <option value="high">高强度 · 突破</option>
        </select>
      </div>
    </div>

    <div class="mt-4">
      <label class="mb-2 block text-sm font-medium text-slate-300">训练感受</label>
      <textarea v-model="form.note" class="glass-input min-h-[80px] resize-y" maxlength="500" placeholder="例如：深蹲动作稳定，核心收紧，最后一组略有挑战。" />
    </div>

    <button type="submit" class="primary-button mt-5 w-full">
      <CheckCircle2 class="h-4 w-4" />
      完成打卡
    </button>
  </form>
</template>

<script setup lang="ts">
import { reactive, watch } from 'vue'
import { CheckCircle2, Flame } from 'lucide-vue-next'

import type { CheckinPayload } from '@/api/checkins'
import type { WorkoutPlan } from '@/types'

const props = defineProps<{
  plans: WorkoutPlan[]
  initialDate: string
}>()

const emit = defineEmits<{ submit: [payload: CheckinPayload] }>()

const form = reactive<CheckinPayload>({
  plan_id: null,
  checkin_date: props.initialDate,
  duration_minutes: 45,
  intensity: 'medium',
  note: '',
})

watch(
  () => props.initialDate,
  (value) => {
    form.checkin_date = value
  },
)

function submit(): void {
  emit('submit', { ...form })
}
</script>
