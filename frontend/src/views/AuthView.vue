<template>
  <div class="min-h-screen grid-noise">
    <header class="mx-auto flex h-20 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
      <div class="flex items-center gap-3">
        <span class="flex h-10 w-10 items-center justify-center rounded-2xl bg-gradient-to-br from-neon-lime to-neon-cyan text-ink-950 shadow-glow">
          <Activity class="h-5 w-5" />
        </span>
        <span class="text-lg font-black">PulseFit</span>
      </div>
      <a href="https://github.com" target="_blank" rel="noreferrer" class="ghost-button !px-3 !py-2">
        <font-awesome-icon icon="fa-brands fa-github" />
      </a>
    </header>

    <main class="mx-auto grid max-w-7xl gap-10 px-4 pb-16 pt-6 sm:px-6 lg:grid-cols-[1.08fr_0.92fr] lg:items-center lg:px-8">
      <section class="relative hidden min-h-[620px] overflow-hidden rounded-[40px] border border-white/10 lg:block">
        <img
          src="https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=1400&q=85"
          alt="力量训练中的运动员"
          class="absolute inset-0 h-full w-full object-cover"
        />
        <div class="absolute inset-0 bg-gradient-to-t from-ink-950 via-ink-950/60 to-ink-950/10" />
        <div class="absolute inset-x-0 bottom-0 p-12">
          <span class="rounded-full border border-neon-lime/40 bg-neon-lime/10 px-4 py-1.5 text-xs font-bold uppercase tracking-[0.24em] text-neon-lime">
            Science-backed training
          </span>
          <h1 class="mt-6 text-[46px] leading-[1.08] font-black tracking-tight text-white">
            每一次打卡，<br />
            都在重塑更强的<span class="neon-gradient-text">自己</span>
          </h1>
          <p class="mt-6 max-w-lg text-base leading-8 text-slate-300">
            制定个性化训练计划，记录每天的训练强度与时长，让 AI 教练帮你调整节奏。数据、反馈、行动形成闭环，进步清晰可见。
          </p>
          <div class="mt-10 flex gap-6">
            <div>
              <p class="text-3xl font-black text-neon-lime">12 周</p>
              <p class="text-xs text-slate-400">科学进阶周期</p>
            </div>
            <div>
              <p class="text-3xl font-black text-neon-cyan">24/7</p>
              <p class="text-xs text-slate-400">AI 训练建议</p>
            </div>
          </div>
        </div>
      </section>

      <section class="mx-auto w-full max-w-lg">
        <div class="glass-card p-7 sm:p-9">
          <div class="flex rounded-2xl border border-white/10 bg-black/30 p-1">
            <button
              v-for="item in modes"
              :key="item.value"
              type="button"
              class="flex-1 cursor-pointer rounded-xl py-2.5 text-sm font-semibold transition"
              :class="mode === item.value ? 'bg-gradient-to-r from-neon-lime to-neon-cyan text-ink-950' : 'text-slate-400 hover:text-white'"
              @click="switchMode(item.value)"
            >
              {{ item.label }}
            </button>
          </div>

          <h2 class="mt-8 text-3xl font-black">
            {{ mode === 'login' ? '欢迎回来' : '开启训练计划' }}
          </h2>
          <p class="muted-text mt-2">
            {{ mode === 'login' ? '继续你的训练旅程，今天也突破一点点。' : '创建账号，保存你的训练计划和打卡记录。' }}
          </p>

          <form class="mt-7 space-y-4" @submit.prevent="submit">
            <div v-if="mode === 'register'" class="grid gap-4 sm:grid-cols-2">
              <div>
                <label class="mb-2 block text-sm font-medium text-slate-300">昵称</label>
                <input v-model="registerForm.nickname" class="glass-input" maxlength="64" placeholder="例如：健身玩家" />
              </div>
              <div>
                <label class="mb-2 block text-sm font-medium text-slate-300">用户名</label>
                <input v-model="registerForm.username" class="glass-input" required minlength="2" maxlength="64" placeholder="例如：pulse_athlete" />
              </div>
            </div>

            <div v-if="mode === 'register'" class="grid gap-4 sm:grid-cols-2">
              <div>
                <label class="mb-2 block text-sm font-medium text-slate-300">训练目标</label>
                <select v-model="registerForm.fitness_goal" class="glass-input">
                  <option v-for="goal in goals" :key="goal" :value="goal">{{ goal }}</option>
                </select>
              </div>
              <div>
                <label class="mb-2 block text-sm font-medium text-slate-300">训练经验</label>
                <select v-model="registerForm.experience_level" class="glass-input">
                  <option value="beginner">初级</option>
                  <option value="intermediate">进阶</option>
                  <option value="advanced">高阶</option>
                </select>
              </div>
            </div>

            <div>
              <label class="mb-2 block text-sm font-medium text-slate-300">邮箱</label>
              <input v-model="email" class="glass-input" type="email" required autocomplete="email" placeholder="you@example.com" />
            </div>
            <div>
              <label class="mb-2 block text-sm font-medium text-slate-300">密码</label>
              <input v-model="password" class="glass-input" type="password" required minlength="8" autocomplete="current-password" placeholder="至少 8 位字符" />
            </div>

            <p v-if="error" class="rounded-xl border border-red-400/30 bg-red-500/10 px-4 py-3 text-sm text-red-300">{{ error }}</p>

            <button type="submit" class="primary-button w-full" :disabled="auth.loading">
              {{ auth.loading ? '处理中...' : mode === 'login' ? '登录并开始训练' : '创建账号' }}
              <ArrowRight class="h-4 w-4" />
            </button>
          </form>

          <p class="mt-6 text-center text-xs leading-6 text-slate-500">
            登录即表示你同意平台的训练建议仅作参考，身体不适时请及时咨询专业人士。
          </p>
        </div>
      </section>
    </main>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { Activity, ArrowRight } from 'lucide-vue-next'

import { useAuthStore } from '@/stores/auth'
import { errorMessage } from '@/utils/format'

type Mode = 'login' | 'register'

const router = useRouter()
const auth = useAuthStore()
const mode = ref<Mode>('login')
const email = ref('')
const password = ref('')
const error = ref('')
const goals = ['保持健康', '增肌', '减脂', '塑形', '提升耐力']
const modes = [
  { value: 'login' as Mode, label: '登录' },
  { value: 'register' as Mode, label: '注册' },
]

const registerForm = reactive({
  username: '',
  nickname: '',
  fitness_goal: '保持健康',
  experience_level: 'beginner',
})

function switchMode(value: Mode): void {
  mode.value = value
  error.value = ''
}

async function submit(): Promise<void> {
  error.value = ''
  try {
    if (mode.value === 'login') {
      await auth.login(email.value, password.value)
    } else {
      await auth.register({
        email: email.value,
        password: password.value,
        ...registerForm,
      })
    }
    await router.push('/')
  } catch (reason) {
    error.value = errorMessage(reason)
  }
}
</script>
