<template>
  <div class="flex gap-3" :class="message.role === 'user' ? 'justify-end' : 'justify-start'">
    <div
      v-if="message.role === 'assistant'"
      class="flex h-9 w-9 shrink-0 items-center justify-center rounded-2xl border border-neon-lime/30 bg-neon-lime/10 text-neon-lime"
    >
      <Bot class="h-4 w-4" />
    </div>

    <div class="max-w-[82%]">
      <div
        class="rounded-3xl px-5 py-4 text-sm leading-7"
        :class="message.role === 'user'
          ? 'rounded-br-md bg-gradient-to-r from-neon-lime to-neon-cyan text-ink-950 font-semibold'
          : 'rounded-bl-md border border-white/10 bg-white/5 text-slate-200'"
      >
        <p class="whitespace-pre-wrap">{{ message.content }}</p>
      </div>

      <div v-if="message.recommendation" class="glass-card mt-3 border-neon-cyan/20 p-4">
        <div class="flex items-center justify-between gap-3">
          <p class="font-bold text-white">{{ message.recommendation.title }}</p>
          <span class="rounded-full bg-neon-cyan/10 px-2 py-1 text-[11px] text-neon-cyan">
            每周 {{ message.recommendation.days_per_week }} 练
          </span>
        </div>
        <div class="mt-3 space-y-2">
          <div v-for="day in message.recommendation.weekly_schedule" :key="day.day" class="rounded-xl bg-black/25 p-3">
            <p class="text-xs font-semibold text-neon-lime">第 {{ day.day }} 天 · {{ day.focus }}</p>
            <p class="muted-text mt-1 text-xs">{{ day.exercises.join('；') }}</p>
          </div>
        </div>
        <p class="muted-text mt-3 text-xs">{{ message.recommendation.notes }}</p>
      </div>

      <p v-if="message.created_at" class="mt-1 text-[10px] text-slate-600">
        {{ formatDate(message.created_at) }}
      </p>
    </div>

    <div
      v-if="message.role === 'user'"
      class="flex h-9 w-9 shrink-0 items-center justify-center rounded-2xl bg-white/10 text-white"
    >
      <UserRound class="h-4 w-4" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { Bot, UserRound } from 'lucide-vue-next'

import type { ChatMessage } from '@/types'
import { formatDate } from '@/utils/format'

defineProps<{ message: ChatMessage }>()
</script>
