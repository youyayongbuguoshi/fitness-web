<template>
  <footer class="border-t border-white/10 bg-ink-950/70">
    <div class="mx-auto flex max-w-7xl flex-col gap-6 px-4 py-10 sm:px-6 md:flex-row md:items-center md:justify-between lg:px-8">
      <div>
        <div class="flex items-center gap-2 text-white">
          <Zap class="h-5 w-5 text-neon-lime" />
          <span class="text-lg font-black">PulseFit</span>
        </div>
        <p class="muted-text mt-2 max-w-lg">
          用科学计划记录每一次进步。训练、恢复、复盘循环往复，让强健成为长期习惯。
        </p>
      </div>
      <div class="flex flex-wrap gap-x-6 gap-y-2 text-sm text-slate-400">
        <RouterLink to="/plans" class="transition hover:text-neon-lime">训练计划</RouterLink>
        <RouterLink to="/checkins" class="transition hover:text-neon-lime">打卡记录</RouterLink>
        <RouterLink to="/assistant" class="transition hover:text-neon-lime">AI 助手</RouterLink>
        <font-awesome-icon icon="fa-brands fa-github" class="text-slate-500" />
      </div>
    </div>
    <div class="border-t border-white/5 py-4 text-center text-xs text-slate-600">
      © 2026 PulseFit. 坚持训练，进步自然发生。
    </div>
  </footer>
</template>

<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { Zap } from 'lucide-vue-next'
</script>
