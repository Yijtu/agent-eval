from backend.agent import ask_agent
from backend.judge import judge_answer
from backend.models import EvalItem, EvalResult, EvalReport

def run_evaluation(items: list[EvalItem]) -> EvalReport:
    """逐条评估，返回完整报告"""
    results = []
    
    for item in items:
        # 1. 调用 Agent 获取回答
        try:
            agent_answer = ask_agent(item.question)
        except Exception as e:
            results.append(EvalResult(
                question=item.question,
                expected_behavior=item.expected_behavior,
                agent_answer="",
                error=f"Agent 调用失败: {str(e)}"
            ))
            continue
        
        # 2. 调用 Judge 打分
        judgment = judge_answer(item.question, item.expected_behavior, agent_answer)
        
        results.append(EvalResult(
            question=item.question,
            expected_behavior=item.expected_behavior,
            agent_answer=agent_answer,
            score=judgment.get("score"),
            reason=judgment.get("reason")
        ))
    
    # 计算平均分（只统计有分数的条目）
    scores = [r.score for r in results if r.score is not None]
    average = sum(scores) / len(scores) if scores else 0.0
    
    return EvalReport(
        total=len(results),
        average_score=round(average, 2),
        results=results
    )
