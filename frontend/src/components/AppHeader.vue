<template>
  <header class="fixed inset-x-0 top-0 z-50 border-b border-white/10 bg-ink-950/80 backdrop-blur-xl">
    <div class="mx-auto flex h-[72px] max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
      <RouterLink to="/" class="group flex items-center gap-3">
        <span class="relative flex h-10 w-10 items-center justify-center rounded-2xl bg-gradient-to-br from-neon-lime to-neon-cyan text-ink-950 shadow-glow">
          <Activity class="h-5 w-5" />
          <span class="absolute -right-1 -top-1 h-2.5 w-2.5 rounded-full bg-neon-violet animate-pulse-glow" />
        </span>
        <span>
          <span class="block text-lg font-black tracking-tight">PulseFit</span>
          <span class="block text-[10px] uppercase tracking-[0.28em] text-slate-500">Train smarter</span>
        </span>
      </RouterLink>

      <nav class="hidden items-center gap-1 rounded-2xl border border-white/10 bg-white/[0.03] p-1 md:flex">
        <RouterLink
          v-for="item in navItems"
          :key="item.path"
          :to="item.path"
          class="flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-medium text-slate-400 transition hover:bg-white/10 hover:text-white"
          :class="route.path === item.path ? 'bg-white/10 text-white shadow-sm' : ''"
        >
          <component :is="item.icon" class="h-4 w-4" />
          {{ item.label }}
        </RouterLink>
      </nav>

      <div class="hidden items-center gap-3 md:flex">
        <div class="text-right">
          <p class="text-sm font-semibold text-white">{{ displayName }}</p>
          <p class="text-xs text-neon-lime">{{ auth.user?.fitness_goal || '保持健康' }}</p>
        </div>
        <div class="flex h-9 w-9 items-center justify-center rounded-full border border-neon-lime/40 bg-neon-lime/10 text-sm font-bold text-neon-lime">
          {{ displayName.slice(0, 1).toUpperCase() }}
        </div>
        <button type="button" class="ghost-button !px-3 !py-2" title="退出登录" @click="logout">
          <LogOut class="h-4 w-4" />
        </button>
      </div>

      <button
        type="button"
        class="flex h-10 w-10 cursor-pointer items-center justify-center rounded-xl border border-white/10 bg-white/5 text-white md:hidden"
        @click="menuOpen = !menuOpen"
      >
        <X v-if="menuOpen" class="h-5 w-5" />
        <Menu v-else class="h-5 w-5" />
      </button>
    </div>

    <div v-if="menuOpen" class="border-t border-white/10 bg-ink-950/95 px-4 py-4 md:hidden">
      <RouterLink
        v-for="item in navItems"
        :key="item.path"
        :to="item.path"
        class="flex items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-300 transition hover:bg-white/10"
        @click="close"
      >
        <component :is="item.icon" class="h-4 w-4" />
        {{ item.label }}
      </RouterLink>
      <button type="button" class="ghost-button mt-3 w-full" @click="logout">
        <LogOut class="h-4 w-4" />
        退出登录
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import {
  Activity,
  Bot,
  CalendarCheck,
  Flame,
  LayoutDashboard,
  LogOut,
  Menu,
  X,
} from 'lucide-vue-next'

import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()
const menuOpen = ref(false)

const navItems = [
  { path: '/', label: '训练总览', icon: LayoutDashboard },
  { path: '/plans', label: '训练计划', icon: Flame },
  { path: '/checkins', label: '打卡记录', icon: CalendarCheck },
  { path: '/assistant', label: 'AI 助手', icon: Bot },
]

const displayName = computed(() => auth.user?.nickname || '健身玩家')

function logout(): void {
  auth.logout()
  router.push('/auth')
}

function close(): void {
  menuOpen.value = false
}
</script>
