<template>
  <div class="min-h-screen grid-noise">
    <AppHeader />
    <main class="mx-auto min-h-[calc(100vh-260px)] w-full max-w-7xl px-4 pb-24 pt-[92px] sm:px-6 lg:px-8">
      <RouterView />
    </main>
    <AppFooter />
  </div>
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'
</script>
