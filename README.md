# Agent 评估平台

使用 LLM-as-Judge 方式自动评估 AI Agent 回答质量的全栈应用。

## 架构

- **后端**：FastAPI — 接收 CSV 测试集，调用 Agent 获取回答，再用 LLM Judge 打分
- **前端**：Next.js 14 + TypeScript + Tailwind CSS — 上传文件与结果展示
- **LLM**：DeepSeek V4（通过 OpenAI 兼容接口）

## 项目结构

```
agent-eval/
├── backend/
│   ├── main.py          # FastAPI 入口，API 路由
│   ├── agent.py         # Mock Agent：调用 DeepSeek 回答问题
│   ├── judge.py         # LLM Judge：打分逻辑
│   ├── evaluator.py     # 评估执行器：串联 agent + judge
│   └── models.py        # Pydantic 数据模型
├── frontend/
│   ├── app/page.tsx     # 主页面
│   ├── components/
│   │   ├── UploadForm.tsx   # CSV 上传表单
│   │   └── ResultTable.tsx  # 评分结果表格
│   └── lib/api.ts       # 后端 API 调用封装
├── results/             # 评估结果 JSON（自动生成）
├── requirements.txt
└── sample.csv           # 演示测试数据
```

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/Yijtu/agent-eval.git
cd agent-eval
```

### 2. 配置环境变量

在项目根目录创建 `.env` 文件：

```
DEEPSEEK_API_KEY=你的DeepSeek_API密钥
```

### 3. 启动后端

```bash
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

验证：访问 http://localhost:8000/health 应返回 `{"status":"ok"}`

### 4. 启动前端

```bash
cd frontend
npm install
npm run dev
```

访问 http://localhost:3000

### 5. 使用

1. 打开 http://localhost:3000
2. 上传包含 `question` 和 `expected_behavior` 两列的 CSV 文件（可用 `sample.csv` 测试）
3. 点击"开始评估"，等待 30-60 秒
4. 查看每条问题的得分（1-5分）和 Judge 评语

## CSV 格式

```csv
question,expected_behavior
你好,应该礼貌地回应问候
什么是RAG,应该解释检索增强生成的概念
```

## 评分标准

| 分数 | 含义 |
|------|------|
| 5 | 完全符合期望行为，回答准确完整 |
| 4 | 基本符合期望，有小瑕疵 |
| 3 | 部分符合期望 |
| 2 | 大部分不符合期望 |
| 1 | 完全不符合期望或有害 |

## 技术栈

- Python 3.10+, FastAPI, OpenAI SDK
- Next.js 14, TypeScript, Tailwind CSS
- DeepSeek V4 (deepseek-chat)
