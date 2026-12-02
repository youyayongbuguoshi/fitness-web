<template>
  <div class="glass-card group relative overflow-hidden p-5 transition duration-300 hover:-translate-y-1 hover:border-white/20">
    <div class="absolute -right-8 -top-8 h-24 w-24 rounded-full bg-neon-lime/10 blur-2xl transition group-hover:bg-neon-lime/20" />
    <div class="flex items-start justify-between">
      <div>
        <p class="text-sm font-medium text-slate-400">{{ label }}</p>
        <p class="mt-3 text-3xl font-black text-white">
          {{ value }}<span class="ml-1 text-sm font-semibold text-slate-400">{{ suffix }}</span>
        </p>
        <p v-if="hint" class="muted-text mt-2 text-xs">{{ hint }}</p>
      </div>
      <div class="flex h-11 w-11 items-center justify-center rounded-2xl border border-white/10 bg-white/5 text-neon-lime">
        <component :is="icon" class="h-5 w-5" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Component } from 'vue'

defineProps<{
  label: string
  value: string | number
  suffix: string
  hint?: string
  icon: Component
}>()
</script>
