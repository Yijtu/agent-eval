"use client"

import { useState } from "react"
import UploadForm from "@/components/UploadForm"
import ResultTable from "@/components/ResultTable"
import { EvalReport } from "@/lib/api"

export default function Home() {
  const [report, setReport] = useState<EvalReport | null>(null)

  return (
    <main className="max-w-3xl mx-auto px-4 py-10">
      <h1 className="text-3xl font-bold mb-2">Agent 评估平台</h1>
      <p className="text-gray-500 mb-8">上传测试集，自动评估 LLM Agent 的回答质量</p>

      <UploadForm onComplete={setReport} />

      {report && (
        <div className="mt-10">
          <h2 className="text-xl font-semibold mb-4">评估结果</h2>
          <ResultTable report={report} />
        </div>
      )}
    </main>
  )
}
