<template>
  <article class="glass-card group flex h-full flex-col p-5 transition duration-300 hover:-translate-y-1 hover:border-neon-lime/30 hover:shadow-glow">
    <div class="flex items-start justify-between gap-3">
      <div>
        <span class="rounded-full border border-neon-cyan/30 bg-neon-cyan/10 px-3 py-1 text-xs font-semibold text-neon-cyan">
          {{ goalLabel(plan.goal) }}
        </span>
        <h3 class="mt-4 text-xl font-bold text-white">{{ plan.title }}</h3>
      </div>
      <span class="rounded-xl bg-white/5 px-3 py-1 text-xs text-slate-400">{{ levelLabel(plan.level) }}</span>
    </div>

    <p class="muted-text mt-3 line-clamp-2 min-h-[42px]">{{ plan.notes || '专注于动作质量与循序渐进，让每次训练都有明确目标。' }}</p>

    <div class="mt-5 grid grid-cols-3 gap-2 text-center">
      <div class="rounded-xl bg-black/25 py-3">
        <p class="text-lg font-bold text-neon-lime">{{ plan.days_per_week }}</p>
        <p class="text-[11px] text-slate-500">每周天数</p>
      </div>
      <div class="rounded-xl bg-black/25 py-3">
        <p class="text-lg font-bold text-neon-cyan">{{ plan.duration_weeks }}</p>
        <p class="text-[11px] text-slate-500">计划周数</p>
      </div>
      <div class="rounded-xl bg-black/25 py-3">
        <p class="text-lg font-bold text-white">{{ plan.exercises.length }}</p>
        <p class="text-[11px] text-slate-500">训练动作</p>
      </div>
    </div>

    <div class="mt-5 flex items-center gap-2">
      <button type="button" class="ghost-button flex-1 !py-2" @click="$emit('view', plan.id)">
        <Eye class="h-4 w-4" />
        查看动作
      </button>
      <button type="button" class="ghost-button !px-3 !py-2" title="编辑" @click="$emit('edit', plan)">
        <Edit3 class="h-4 w-4" />
      </button>
      <button type="button" class="ghost-button !px-3 !py-2 hover:!border-red-400/50 hover:!text-red-300" title="删除" @click="$emit('delete', plan.id)">
        <Trash2 class="h-4 w-4" />
      </button>
    </div>
  </article>
</template>

<script setup lang="ts">
import { Edit3, Eye, Trash2 } from 'lucide-vue-next'

import type { WorkoutPlan } from '@/types'
import { goalLabel, levelLabel } from '@/utils/format'

defineProps<{ plan: WorkoutPlan }>()
defineEmits<{
  view: [id: number]
  edit: [plan: WorkoutPlan]
  delete: [id: number]
}>()
</script>
