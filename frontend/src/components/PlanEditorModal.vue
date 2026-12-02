<template>
  <div v-if="visible" class="fixed inset-0 z-[60] flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
    <div class="glass-card max-h-[90vh] w-full max-w-2xl overflow-y-auto p-6">
      <div class="flex items-center justify-between">
        <div>
          <h2 class="text-2xl font-bold">{{ plan ? '编辑训练计划' : '创建训练计划' }}</h2>
          <p class="muted-text mt-1">把目标拆解成每周可执行的动作安排。</p>
        </div>
        <button type="button" class="ghost-button !px-3 !py-2" @click="$emit('close')">
          <X class="h-4 w-4" />
        </button>
      </div>

      <form class="mt-6 space-y-4" @submit.prevent="submit">
        <div>
          <label class="mb-2 block text-sm font-medium text-slate-300">计划名称</label>
          <input v-model="form.title" class="glass-input" required minlength="2" maxlength="120" placeholder="例如：12 周力量进阶计划" />
        </div>

        <div class="grid gap-4 sm:grid-cols-2">
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-300">训练目标</label>
            <select v-model="form.goal" class="glass-input">
              <option v-for="goal in goals" :key="goal" :value="goal">{{ goal }}</option>
            </select>
          </div>
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-300">训练经验</label>
            <select v-model="form.level" class="glass-input">
              <option value="beginner">初级</option>
              <option value="intermediate">进阶</option>
              <option value="advanced">高阶</option>
            </select>
          </div>
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-300">每周训练天数</label>
            <input v-model.number="form.days_per_week" class="glass-input" type="number" min="1" max="7" />
          </div>
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-300">计划周期（周）</label>
            <input v-model.number="form.duration_weeks" class="glass-input" type="number" min="1" max="52" />
          </div>
        </div>

        <div>
          <div class="flex items-center justify-between">
            <label class="text-sm font-medium text-slate-300">训练动作</label>
            <button type="button" class="ghost-button !px-3 !py-1.5" @click="addExercise">
              <Plus class="h-4 w-4" />
              添加动作
            </button>
          </div>
          <div class="mt-3 space-y-3">
            <div v-for="(item, index) in exercises" :key="index" class="grid gap-2 rounded-2xl border border-white/10 bg-black/20 p-3 sm:grid-cols-[70px_2fr_70px_90px_80px_36px]">
              <input v-model.number="item.day" class="glass-input !px-2 text-center" type="number" min="1" max="7" title="训练日" />
              <input v-model="item.name" class="glass-input !px-3" required maxlength="80" placeholder="动作名称，例如杠铃深蹲" />
              <input v-model.number="item.sets" class="glass-input !px-2 text-center" type="number" min="1" max="12" title="组数" />
              <input v-model="item.reps" class="glass-input !px-2 text-center" maxlength="32" placeholder="次数" />
              <input v-model.number="item.rest_seconds" class="glass-input !px-2 text-center" type="number" min="0" max="600" title="休息秒数" />
              <button type="button" class="ghost-button !px-2 !py-2 text-red-300" @click="removeExercise(index)">
                <Trash2 class="h-4 w-4" />
              </button>
            </div>
          </div>
        </div>

        <div>
          <label class="mb-2 block text-sm font-medium text-slate-300">备注</label>
          <textarea v-model="form.notes" class="glass-input min-h-[90px] resize-y" maxlength="1000" placeholder="例如：先热身 8 分钟，动作过程中保持核心收紧。" />
        </div>

        <div class="flex justify-end gap-3 pt-2">
          <button type="button" class="ghost-button" @click="$emit('close')">取消</button>
          <button type="submit" class="primary-button" :disabled="exercises.length === 0">
            <Save class="h-4 w-4" />
            保存计划
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref, watch } from 'vue'
import { Plus, Save, Trash2, X } from 'lucide-vue-next'

import type { ExerciseItem, PlanPayload, WorkoutPlan } from '@/types'

const props = defineProps<{
  visible: boolean
  plan?: WorkoutPlan | null
}>()

const emit = defineEmits<{
  close: []
  save: [payload: PlanPayload]
}>()

const goals = ['增肌', '减脂', '塑形', '提升耐力', '保持健康']
const exercises = ref<ExerciseItem[]>([])
const form = reactive({
  title: '',
  goal: '增肌',
  level: 'beginner',
  days_per_week: 3,
  duration_weeks: 4,
  notes: '',
  status: 'active',
})

watch(
  () => props.visible,
  (open) => {
    if (!open) return
    form.title = props.plan?.title || ''
    form.goal = props.plan?.goal || '增肌'
    form.level = props.plan?.level || 'beginner'
    form.days_per_week = props.plan?.days_per_week || 3
    form.duration_weeks = props.plan?.duration_weeks || 4
    form.notes = props.plan?.notes || ''
    form.status = props.plan?.status || 'active'
    exercises.value = props.plan?.exercises?.length
      ? props.plan.exercises.map((item) => ({ ...item }))
      : [newExercise()]
  },
  { immediate: true },
)

function newExercise(): ExerciseItem {
  return { day: 1, name: '', sets: 3, reps: '12', rest_seconds: 60, notes: '' }
}

function addExercise(): void {
  exercises.value.push(newExercise())
}

function removeExercise(index: number): void {
  exercises.value.splice(index, 1)
}

function submit(): void {
  emit('save', {
    title: form.title.trim(),
    goal: form.goal,
    level: form.level,
    days_per_week: form.days_per_week,
    duration_weeks: form.duration_weeks,
    exercises: exercises.value,
    notes: form.notes,
    status: form.status,
  })
}
</script>
