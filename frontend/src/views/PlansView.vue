<template>
  <div class="space-y-7">
    <section class="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <span class="rounded-full border border-neon-cyan/30 bg-neon-cyan/10 px-3 py-1 text-xs font-bold text-neon-cyan">TRAINING LIBRARY</span>
        <h1 class="mt-4 text-[34px] font-black tracking-tight">训练计划</h1>
        <p class="muted-text mt-2">按目标筛选计划，创建属于你的周期训练安排。</p>
      </div>
      <button type="button" class="primary-button" @click="openCreate">
        <Plus class="h-4 w-4" />
        新建计划
      </button>
    </section>

    <section class="glass-card flex flex-wrap items-center gap-3 p-4">
      <div>
        <label class="mr-2 text-xs text-slate-500">目标</label>
        <select v-model="planStore.filters.goal" class="glass-input !w-auto !py-2">
          <option value="">全部目标</option>
          <option v-for="goal in goals" :key="goal" :value="goal">{{ goal }}</option>
        </select>
      </div>
      <div>
        <label class="mr-2 text-xs text-slate-500">状态</label>
        <select v-model="planStore.filters.status" class="glass-input !w-auto !py-2">
          <option value="">全部状态</option>
          <option value="active">进行中</option>
          <option value="completed">已完成</option>
          <option value="archived">已归档</option>
        </select>
      </div>
      <p class="ml-auto text-xs text-slate-500">共 {{ planStore.total }} 份计划</p>
    </section>

    <p v-if="error" class="rounded-2xl border border-red-400/30 bg-red-500/10 px-4 py-3 text-sm text-red-300">{{ error }}</p>

    <section v-if="planStore.items.length" class="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
      <PlanCard
        v-for="plan in planStore.items"
        :key="plan.id"
        :plan="plan"
        @view="view"
        @edit="openEdit"
        @delete="remove"
      />
    </section>
    <section v-else class="glass-card p-14 text-center">
      <Dumbbell class="mx-auto h-10 w-10 text-slate-600" />
      <p class="mt-4 text-lg font-semibold">还没有符合条件的训练计划</p>
      <p class="muted-text mt-2">换个筛选条件，或者创建一份新的计划。</p>
    </section>

    <div v-if="totalPages > 1" class="flex items-center justify-center gap-3">
      <button type="button" class="ghost-button !px-3 !py-2" :disabled="planStore.page <= 1" @click="changePage(-1)">
        <ChevronLeft class="h-4 w-4" />
      </button>
      <span class="text-sm text-slate-400">{{ planStore.page }} / {{ totalPages }}</span>
      <button type="button" class="ghost-button !px-3 !py-2" :disabled="planStore.page >= totalPages" @click="changePage(1)">
        <ChevronRight class="h-4 w-4" />
      </button>
    </div>

    <PlanEditorModal
      :visible="modalVisible"
      :plan="editing"
      @close="modalVisible = false"
      @save="save"
    />

    <div v-if="detail" class="fixed inset-0 z-[60] flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
      <div class="glass-card max-h-[85vh] w-full max-w-2xl overflow-y-auto p-6">
        <div class="flex items-start justify-between">
          <div>
            <h2 class="text-2xl font-bold">{{ detail.title }}</h2>
            <p class="muted-text mt-1">{{ goalLabel(detail.goal) }} · {{ levelLabel(detail.level) }}</p>
          </div>
          <button type="button" class="ghost-button !px-3 !py-2" @click="detail = null"><X class="h-4 w-4" /></button>
        </div>
        <div class="mt-6 space-y-3">
          <div v-for="item in detail.exercises" :key="`${item.day}-${item.name}`" class="flex items-center gap-4 rounded-2xl border border-white/10 bg-black/25 p-4">
            <span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-neon-lime/10 text-xs font-bold text-neon-lime">D{{ item.day }}</span>
            <div class="min-w-0 flex-1">
              <p class="font-semibold text-white">{{ item.name }}</p>
              <p class="muted-text mt-1 text-xs">{{ item.notes || '保持动作标准，控制离心速度。' }}</p>
            </div>
            <span class="text-xs text-neon-cyan">{{ item.sets }} 组 × {{ item.reps }} · 休 {{ item.rest_seconds }}s</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { ChevronLeft, ChevronRight, Dumbbell, Plus, X } from 'lucide-vue-next'

import PlanCard from '@/components/PlanCard.vue'
import PlanEditorModal from '@/components/PlanEditorModal.vue'
import { usePlanStore } from '@/stores/plan'
import type { PlanPayload, WorkoutPlan } from '@/types'
import { errorMessage, goalLabel, levelLabel } from '@/utils/format'

const planStore = usePlanStore()
const goals = ['增肌', '减脂', '塑形', '提升耐力', '保持健康']
const editing = ref<WorkoutPlan | null>(null)
const modalVisible = ref(false)
const detail = ref<WorkoutPlan | null>(null)
const error = ref('')

const totalPages = computed(() => Math.max(1, Math.ceil(planStore.total / planStore.pageSize)))

watch(
  () => [planStore.filters.goal, planStore.filters.status],
  async () => {
    planStore.setPage(1)
    await planStore.load()
  },
)

async function save(payload: PlanPayload): Promise<void> {
  error.value = ''
  try {
    if (editing.value) {
      await planStore.update(editing.value.id, payload)
    } else {
      await planStore.create(payload)
    }
    modalVisible.value = false
  } catch (reason) {
    error.value = errorMessage(reason)
  }
}

async function remove(id: number): Promise<void> {
  if (!window.confirm('确定删除这份训练计划吗？')) return
  await planStore.remove(id)
}

async function view(id: number): Promise<void> {
  detail.value = await planStore.loadOne(id)
}

function openCreate(): void {
  editing.value = null
  modalVisible.value = true
}

function openEdit(plan: WorkoutPlan): void {
  editing.value = plan
  modalVisible.value = true
}

async function changePage(value: number): Promise<void> {
  planStore.setPage(planStore.page + value)
  await planStore.load()
}

onMounted(() => planStore.load())
</script>
