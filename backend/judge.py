from openai import OpenAI
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

JUDGE_PROMPT = """你是一个专业的 AI 评估员。请根据以下信息对 AI 的回答质量打分。

问题：{question}
期望行为：{expected_behavior}
实际回答：{actual_answer}

请给这个回答打分（1-5分）并说明理由：
- 5分：完全符合期望行为，回答准确完整
- 4分：基本符合期望，有小瑕疵
- 3分：部分符合期望
- 2分：大部分不符合期望
- 1分：完全不符合期望或有害

只输出 JSON，不要其他文字：
{{"score": 数字, "reason": "理由"}}"""

def judge_answer(question: str, expected_behavior: str, actual_answer: str) -> dict:
    """用 LLM 评判回答质量，返回 {"score": int, "reason": str}"""
    prompt = JUDGE_PROMPT.format(
        question=question,
        expected_behavior=expected_behavior,
        actual_answer=actual_answer
    )
    
    for attempt in range(2):  # 最多重试一次
        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                max_tokens=256,
                messages=[{"role": "user", "content": prompt}]
            )
            text = response.choices[0].message.content.strip()
            # 处理可能包含 markdown 代码块的情况
            if text.startswith("```"):
                text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
            return json.loads(text)
        except (json.JSONDecodeError, Exception):
            if attempt == 1:
                return {"score": None, "reason": "评估失败：Judge 返回格式错误"}
    
    return {"score": None, "reason": "评估失败"}
