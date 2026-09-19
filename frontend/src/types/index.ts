export interface User {
  id: number
  email: string
}

export interface Challenge {
  id: number
  slug: string
  title: string
  description: string
  category: string
  difficulty: 'easy' | 'medium' | 'hard'
  estimated_time: number
  skills: string[]
  challenge_type: string
  starter_code: string
  language: string
  visible_tests: VisibleTest[]
  allowed_tools: string[]
  constraints: string[]
  hints: string[]
  executable: boolean
  entry_point: string
  entry_signature: string
}

export interface VisibleTest {
  name: string
  points: number
}

export interface ExecutionResult {
  execution_id: string
  status: string
  duration_ms: number
  llm_calls: number
  tool_calls: number
  token_usage: number
  tests_passed: number
  tests_total: number
  score: number
  feedback: string
  breakdown?: Record<string, number>
  test_results?: TestResult[]
  console?: { stdout: string; stderr: string }
  output?: string
}

export interface TestResult {
  name: string
  passed: boolean
  feedback: string
}

export interface ProgressData {
  attempted: number
  completed: number
  average: number
  best: number
  streak: number
  skills: SkillProgress[]
  recent: RecentActivity[]
}

export interface SkillProgress {
  name: string
  completed: number
  total: number
  percent: number
}

export interface RecentActivity {
  title: string
  slug: string
  score: number
  created_at: string
  duration_ms: number
  status: string
}
