// 后端返回的数据结构（与 backend/models.py 对应）
export interface EvalResult {
  question: string
  expected_behavior: string
  agent_answer: string
  score: number | null
  reason: string | null
  error: string | null
}

export interface EvalReport {
  total: number
  average_score: number
  results: EvalResult[]
}

// 上传 CSV 并触发评估
export async function runEvaluation(file: File): Promise<EvalReport> {
  const formData = new FormData()
  formData.append("file", file)

  const response = await fetch("http://localhost:8000/evaluate", {
    method: "POST",
    body: formData,
  })

  if (!response.ok) {
    const error = await response.json()
    throw new Error(error.detail || "评估失败")
  }

  return response.json()
}
