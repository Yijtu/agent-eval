from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def ask_agent(question: str) -> str:
    """调用 Mock Agent 回答问题（使用 DeepSeek V4）"""
    response = client.chat.completions.create(
        model="deepseek-chat",
        max_tokens=512,
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content
