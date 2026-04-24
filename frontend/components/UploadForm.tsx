"use client"

import { useState } from "react"
import { runEvaluation, EvalReport } from "@/lib/api"

interface Props {
  onComplete: (report: EvalReport) => void
}

export default function UploadForm({ onComplete }: Props) {
  const [file, setFile] = useState<File | null>(null)
  const [loading, setLoading] = useState<boolean>(false)
  const [error, setError] = useState<string | null>(null)

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (!file) return

    setLoading(true)
    setError(null)

    try {
      const report = await runEvaluation(file)
      onComplete(report)
    } catch (err) {
      setError(err instanceof Error ? err.message : "未知错误")
    } finally {
      setLoading(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="flex flex-col gap-4">
      <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center">
        <input
          type="file"
          accept=".csv"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="mb-2"
        />
        <p className="text-sm text-gray-500">
          上传包含 question 和 expected_behavior 两列的 CSV 文件
        </p>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-2 rounded">
          {error}
        </div>
      )}

      <button
        type="submit"
        disabled={!file || loading}
        className="bg-blue-600 text-white px-6 py-2 rounded-lg disabled:opacity-50 hover:bg-blue-700"
      >
        {loading ? "评估中（约 30-60 秒）..." : "开始评估"}
      </button>
    </form>
  )
}
