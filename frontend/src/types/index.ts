export interface User {
  id: number
  email: string
  username: string
  nickname: string
  fitness_goal: string
  experience_level: string
  created_at?: string | null
}

export interface TokenResponseLike {
  access_token: string
  token_type: string
}

export interface ExerciseItem {
  day: number
  name: string
  sets: number
  reps: string
  rest_seconds: number
  notes?: string
}

export interface WorkoutPlan {
  id: number
  user_id: number
  title: string
  goal: string
  level: string
  days_per_week: number
  duration_weeks: number
  exercises: ExerciseItem[]
  notes: string
  status: string
  created_at?: string | null
  updated_at?: string | null
}

export interface PlanPayload {
  title: string
  goal: string
  level: string
  days_per_week: number
  duration_weeks: number
  exercises: ExerciseItem[]
  notes: string
  status?: string
}

export interface PageResult<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

export interface Checkin {
  id: number
  user_id: number
  plan_id: number | null
  checkin_date: string
  duration_minutes: number
  intensity: 'low' | 'medium' | 'high'
  note: string
  created_at?: string | null
}

export interface CheckinStats {
  total_checkins: number
  total_minutes: number
  average_minutes: number
  weekly_count: number
  current_streak: number
  longest_streak: number
  completion_rate: number
}

export interface Recommendation {
  title: string
  goal: string
  level: string
  days_per_week: number
  duration_weeks: number
  weekly_schedule: Array<{
    day: number
    focus: string
    exercises: string[]
  }>
  notes: string
  [key: string]: unknown
}

export interface AIChatResponse {
  reply: string
  recommendation: Recommendation | null
  session_id: string
  degraded: boolean
}

export interface AIHistoryResponse {
  items: ChatMessage[]
  session_id: string
}

export interface ChatMessage {
  id?: number
  role: 'user' | 'assistant'
  content: string
  message_type?: string
  recommendation?: Recommendation | null
  created_at?: string | null
}

export interface ApiErrorShape {
  code?: string
  message?: string
  path?: string
}
