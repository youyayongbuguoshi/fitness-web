<template>
  <div class="grid gap-5 xl:grid-cols-[1fr_320px]">
    <section class="glass-card flex h-[calc(100vh-190px)] min-h-[620px] flex-col overflow-hidden">
      <header class="flex items-center justify-between border-b border-white/10 px-6 py-4">
        <div class="flex items-center gap-3">
          <span class="flex h-10 w-10 items-center justify-center rounded-2xl bg-gradient-to-br from-neon-lime to-neon-cyan text-ink-950">
            <Bot class="h-5 w-5" />
          </span>
          <div>
            <h1 class="font-bold">PulseFit AI 教练</h1>
            <p class="text-xs text-neon-lime">{{ degraded ? '规则建议模式' : '在线 · 个性化训练建议' }}</p>
          </div>
        </div>
        <button type="button" class="ghost-button !px-3 !py-2" @click="newSession">
          <Plus class="h-4 w-4" />
          新会话
        </button>
      </header>

      <div ref="scrollContainer" class="flex-1 space-y-5 overflow-y-auto px-6 py-6">
        <div v-if="!messages.length" class="flex h-full flex-col items-center justify-center text-center">
          <Sparkles class="h-10 w-10 text-neon-lime" />
          <h2 class="mt-4 text-xl font-bold">今天想练什么？</h2>
          <p class="muted-text mt-2 max-w-md">询问动作细节、训练安排或恢复建议，AI 教练会结合你的目标给出可执行方案。</p>
        </div>
        <AiMessageBubble v-for="message in messages" :key="message.id || `${message.role}-${message.content}`" :message="message" />
        <div v-if="sending" class="flex items-center gap-2 text-sm text-slate-400">
          <Loader2 class="h-4 w-4 animate-spin text-neon-lime" />
          教练正在整理建议...
        </div>
      </div>

      <div class="border-t border-white/10 p-4">
        <div class="mb-3 flex flex-wrap gap-2">
          <button v-for="question in quickQuestions" :key="question" type="button" class="rounded-full border border-white/10 bg-white/5 px-3 py-1.5 text-xs text-slate-300 transition hover:border-neon-lime/40 hover:text-neon-lime" @click="send(question)">
            {{ question }}
          </button>
        </div>
        <p v-if="error" class="mb-2 text-xs text-red-300">{{ error }}</p>
        <form class="flex items-end gap-3" @submit.prevent="send(input)">
          <textarea
            v-model="input"
            class="glass-input min-h-[52px] max-h-[140px] resize-none"
            rows="1"
            maxlength="1000"
            placeholder="输入你的健身问题，例如：如何安排每周三次的增肌训练？"
            @keydown.enter.exact.prevent="send(input)"
          />
          <button type="submit" class="primary-button !px-4" :disabled="sending || !input.trim()">
            <Send class="h-4 w-4" />
          </button>
        </form>
      </div>
    </section>

    <aside class="space-y-5">
      <div class="glass-card p-5">
        <div class="flex items-center gap-2">
          <WandSparkles class="h-5 w-5 text-neon-cyan" />
          <h2 class="text-lg font-bold">快速生成计划</h2>
        </div>
        <p class="muted-text mt-2 text-xs">填写训练条件，AI 会生成结构化周计划。</p>
        <form class="mt-4 space-y-3" @submit.prevent="recommend">
          <div>
            <label class="mb-1.5 block text-xs text-slate-400">训练目标</label>
            <select v-model="recommendForm.goal" class="glass-input !py-2">
              <option v-for="goal in goals" :key="goal" :value="goal">{{ goal }}</option>
            </select>
          </div>
          <div>
            <label class="mb-1.5 block text-xs text-slate-400">训练经验</label>
            <select v-model="recommendForm.level" class="glass-input !py-2">
              <option value="beginner">初级</option>
              <option value="intermediate">进阶</option>
              <option value="advanced">高阶</option>
            </select>
          </div>
          <div>
            <label class="mb-1.5 block text-xs text-slate-400">每周训练天数</label>
            <input v-model.number="recommendForm.days_per_week" class="glass-input !py-2" type="number" min="1" max="7" />
          </div>
          <div>
            <label class="mb-1.5 block text-xs text-slate-400">身体限制</label>
            <input v-model="recommendForm.limitations" class="glass-input !py-2" maxlength="300" placeholder="例如：膝盖不适" />
          </div>
          <button type="submit" class="primary-button w-full" :disabled="sending">
            <WandSparkles class="h-4 w-4" />
            生成计划
          </button>
        </form>
      </div>

      <div class="glass-card p-5">
        <h3 class="text-sm font-bold">安全提示</h3>
        <p class="muted-text mt-2 text-xs leading-6">AI 建议不能替代医生或线下教练诊断。如有疼痛、伤病或慢性疾病，请先咨询专业人士再开始训练。</p>
      </div>
    </aside>
  </div>
</template>

<script setup lang="ts">
import { nextTick, onMounted, reactive, ref } from 'vue'
import { Bot, Loader2, Plus, Send, Sparkles, WandSparkles } from 'lucide-vue-next'

import AiMessageBubble from '@/components/AiMessageBubble.vue'
import { chatWithCoach, fetchAIHistory, recommendPlan } from '@/api/ai'
import type { ChatMessage, Recommendation } from '@/types'
import { errorMessage } from '@/utils/format'

const SESSION_KEY = 'pulsefit_session'
const messages = ref<ChatMessage[]>([])
const input = ref('')
const error = ref('')
const sending = ref(false)
const degraded = ref(false)
const scrollContainer = ref<HTMLElement | null>(null)
const sessionId = ref(localStorage.getItem(SESSION_KEY) || 'default')
const goals = ['增肌', '减脂', '塑形', '提升耐力', '保持健康']
const quickQuestions = ['如何安排每周三次增肌训练？', '减脂期饮食要注意什么？', '深蹲动作怎样避免膝盖内扣？', '训练后多久补充蛋白质合适？']

const recommendForm = reactive({
  goal: '增肌',
  level: 'beginner',
  days_per_week: 3,
  limitations: '',
  notes: '',
})

async function send(message: string): Promise<void> {
  const text = message.trim()
  if (!text || sending.value) return
  messages.value.push({ role: 'user', content: text })
  input.value = ''
  sending.value = true
  error.value = ''
  try {
    const result = await chatWithCoach(text, sessionId.value)
    degraded.value = result.degraded
    messages.value.push({ role: 'assistant', content: result.reply })
    await scrollToBottom()
  } catch (reason) {
    error.value = errorMessage(reason)
  } finally {
    sending.value = false
  }
}

async function recommend(): Promise<void> {
  if (sending.value) return
  messages.value.push({ role: 'user', content: `帮我生成一份${recommendForm.goal}训练计划` })
  sending.value = true
  error.value = ''
  try {
    const result = await recommendPlan({ session_id: sessionId.value, ...recommendForm })
    degraded.value = result.degraded
    messages.value.push({
      role: 'assistant',
      content: result.reply,
      recommendation: result.recommendation as Recommendation | null,
    })
    await scrollToBottom()
  } catch (reason) {
    error.value = errorMessage(reason)
  } finally {
    sending.value = false
  }
}

async function newSession(): Promise<void> {
  sessionId.value = `session-${Date.now()}`
  localStorage.setItem(SESSION_KEY, sessionId.value)
  messages.value = []
  await loadHistory()
}

async function loadHistory(): Promise<void> {
  const result = await fetchAIHistory(sessionId.value)
  messages.value = result.items.map((item) => ({ ...item }))
  await scrollToBottom()
}

async function scrollToBottom(): Promise<void> {
  await nextTick()
  scrollContainer.value?.scrollTo({ top: scrollContainer.value.scrollHeight, behavior: 'smooth' })
}

onMounted(() => {
  loadHistory().catch(() => undefined)
})
</script>
