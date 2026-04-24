import { EvalReport } from "@/lib/api"

interface Props {
  report: EvalReport
}

function ScoreBadge({ score }: { score: number | null }) {
  if (score === null) return <span className="text-gray-400">失败</span>
  const color = score <= 2 ? "bg-red-100 text-red-700" : score >= 4 ? "bg-green-100 text-green-700" : "bg-yellow-100 text-yellow-700"
  return <span className={`px-2 py-1 rounded font-bold ${color}`}>{score}/5</span>
}

export default function ResultTable({ report }: Props) {
  return (
    <div className="flex flex-col gap-6">
      {/* 总览 */}
      <div className="bg-gray-50 border rounded-lg p-4 flex gap-8">
        <div>
          <div className="text-sm text-gray-500">测试总数</div>
          <div className="text-2xl font-bold">{report.total}</div>
        </div>
        <div>
          <div className="text-sm text-gray-500">平均分</div>
          <div className="text-2xl font-bold">{report.average_score} / 5</div>
        </div>
      </div>

      {/* 逐条结果 */}
      <div className="flex flex-col gap-4">
        {report.results.map((result, i) => (
          <div
            key={i}
            className={`border rounded-lg p-4 ${result.score !== null && result.score <= 2 ? "border-red-300 bg-red-50" : "border-gray-200"}`}
          >
            <div className="flex justify-between items-start mb-2">
              <div className="font-medium text-gray-800">Q: {result.question}</div>
              <ScoreBadge score={result.score} />
            </div>
            <div className="text-sm text-gray-500 mb-1">期望：{result.expected_behavior}</div>
            {result.error ? (
              <div className="text-sm text-red-600">错误：{result.error}</div>
            ) : (
              <>
                <div className="text-sm text-gray-700 mb-1">回答：{result.agent_answer}</div>
                <div className="text-sm text-blue-600">评语：{result.reason}</div>
              </>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
