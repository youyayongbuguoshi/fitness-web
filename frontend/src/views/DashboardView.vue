<template>
  <div class="space-y-8">
    <section class="glass-card relative overflow-hidden border-neon-lime/20 p-7 sm:p-10">
      <div class="absolute -right-24 -top-24 h-72 w-72 rounded-full bg-neon-lime/20 blur-3xl" />
      <div class="absolute bottom-0 right-0 hidden w-[42%] opacity-70 lg:block">
        <img
          src="https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=900&q=80"
          alt="健身房训练设备"
          class="h-[300px] w-full object-cover [mask-image:linear-gradient(to_left,black,transparent)]"
        />
      </div>
      <div class="relative max-w-2xl">
        <span class="rounded-full border border-neon-lime/30 bg-neon-lime/10 px-3 py-1 text-xs font-bold text-neon-lime">
          今日训练状态
        </span>
        <h1 class="mt-5 text-[36px] leading-tight font-black md:text-[42px]">
          你好，{{ auth.user?.nickname || '健身玩家' }}<span class="neon-gradient-text">，继续突破</span>
        </h1>
        <p class="muted-text mt-4 max-w-xl text-base">
          你已经连续训练 {{ checkinStore.stats.current_streak }} 天。保持节奏，用今天的训练为长期目标再添一块基石。
        </p>
        <div class="mt-7 flex flex-wrap gap-3">
          <RouterLink to="/checkins" class="primary-button">
            <CalendarCheck class="h-4 w-4" />
            立即打卡
          </RouterLink>
          <RouterLink to="/assistant" class="ghost-button">
            <Bot class="h-4 w-4" />
            让 AI 调整计划
          </RouterLink>
        </div>
      </div>
    </section>

    <section class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard label="连续训练" :value="checkinStore.stats.current_streak" suffix="天" hint="保持节奏，别中断" :icon="Flame" />
      <StatCard label="本周训练" :value="checkinStore.stats.weekly_count" suffix="次" hint="近 7 天有效打卡" :icon="CalendarCheck" />
      <StatCard label="累计时长" :value="Math.round(checkinStore.stats.total_minutes / 60)" suffix="小时" hint="每一次投入都有记录" :icon="Clock3" />
      <StatCard label="执行率" :value="checkinStore.stats.completion_rate" suffix="%" hint="按首次至今计算" :icon="Target" />
    </section>

    <section class="grid gap-5 xl:grid-cols-[1.25fr_0.75fr]">
      <div class="glass-card p-6">
        <div class="flex items-center justify-between">
          <div>
            <h2 class="section-title">近 7 天训练时长</h2>
            <p class="muted-text mt-1">分钟数越稳定，训练习惯越牢固。</p>
          </div>
          <BarChart3 class="h-6 w-6 text-neon-cyan" />
        </div>
        <VChart class="mt-4 h-[280px] w-full" :option="chartOption" autoresize />
      </div>

      <div class="glass-card p-6">
        <div class="flex items-center justify-between">
          <div>
            <h2 class="section-title">今日推荐计划</h2>
            <p class="muted-text mt-1">来自你的训练库</p>
          </div>
          <RouterLink to="/plans" class="text-xs font-semibold text-neon-lime hover:underline">全部计划</RouterLink>
        </div>
        <div v-if="planStore.items.length" class="mt-5 rounded-3xl border border-white/10 bg-black/25 p-5">
          <span class="rounded-full bg-neon-cyan/10 px-3 py-1 text-xs text-neon-cyan">
            {{ goalLabel(planStore.items[0].goal) }}
          </span>
          <h3 class="mt-4 text-xl font-bold">{{ planStore.items[0].title }}</h3>
          <p class="muted-text mt-2 line-clamp-3">{{ planStore.items[0].notes || '按照计划完成动作，注意热身与拉伸。' }}</p>
          <div class="mt-5">
            <div class="mb-2 flex justify-between text-xs text-slate-400">
              <span>本周进度</span>
              <span>{{ checkinStore.stats.weekly_count }}/{{ planStore.items[0].days_per_week }} 天</span>
            </div>
            <div class="h-2 rounded-full bg-white/10">
              <div
                class="h-full rounded-full bg-gradient-to-r from-neon-lime to-neon-cyan transition-all duration-500"
                :style="{ width: `${Math.min(100, checkinStore.stats.weekly_count / planStore.items[0].days_per_week * 100)}%` }"
              />
            </div>
          </div>
        </div>
        <div v-else class="mt-5 rounded-3xl border border-dashed border-white/15 p-8 text-center">
          <Dumbbell class="mx-auto h-8 w-8 text-slate-600" />
          <p class="muted-text mt-3">还没有训练计划，去创建第一份吧。</p>
          <RouterLink to="/plans" class="primary-button mt-5">创建计划</RouterLink>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import VChart from 'vue-echarts'
import type { EChartsOption } from 'echarts'
import { LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import { use } from 'echarts/core'
import {
  BarChart3,
  Bot,
  CalendarCheck,
  Clock3,
  Dumbbell,
  Flame,
  Target,
} from 'lucide-vue-next'

import StatCard from '@/components/StatCard.vue'
import { useAuthStore } from '@/stores/auth'
import { useCheckinStore } from '@/stores/checkin'
import { usePlanStore } from '@/stores/plan'
import { goalLabel } from '@/utils/format'

use([LineChart, GridComponent, TooltipComponent, CanvasRenderer])

const auth = useAuthStore()
const checkinStore = useCheckinStore()
const planStore = usePlanStore()

const chartOption = computed<EChartsOption>(() => {
  const dates: string[] = []
  for (let index = 6; index >= 0; index -= 1) {
    const date = new Date()
    date.setDate(date.getDate() - index)
    dates.push(isoOf(date))
  }
  const values = dates.map((date) => {
    const total = checkinStore.items
      .filter((item) => item.checkin_date === date)
      .reduce((sum, item) => sum + item.duration_minutes, 0)
    return total
  })
  return {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'axis', backgroundColor: '#111820', borderColor: '#334155', textStyle: { color: '#fff' } },
    grid: { left: 16, right: 16, top: 24, bottom: 16, containLabel: true },
    xAxis: {
      type: 'category',
      data: dates.map((date) => date.slice(5)),
      axisLine: { lineStyle: { color: 'rgba(255,255,255,0.12)' } },
      axisLabel: { color: '#94A3B8' },
    },
    yAxis: {
      type: 'value',
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } },
      axisLabel: { color: '#94A3B8' },
    },
    series: [
      {
        type: 'line',
        smooth: true,
        symbolSize: 8,
        data: values,
        lineStyle: { width: 3, color: '#B8FF3C' },
        itemStyle: { color: '#00D4FF' },
        areaStyle: { color: 'rgba(184,255,60,0.12)' },
      },
    ],
  }
})

function isoOf(date: Date): string {
  const offset = date.getTimezoneOffset() * 60_000
  return new Date(date.getTime() - offset).toISOString().slice(0, 10)
}

onMounted(async () => {
  await Promise.all([auth.initialize(), planStore.load(), checkinStore.load()])
})
</script>
