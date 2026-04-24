import csv
import io
import json
import os
from datetime import datetime
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.models import EvalItem, EvalReport
from backend.evaluator import run_evaluation

app = FastAPI(title="Agent 评估平台")

# 允许前端（localhost:3000）访问后端
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("results", exist_ok=True)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/evaluate", response_model=EvalReport)
async def evaluate(file: UploadFile = File(...)):
    # 验证文件格式
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="请上传 CSV 文件")
    
    # 解析 CSV
    content = await file.read()
    text = content.decode("utf-8-sig")  # 支持带 BOM 的 UTF-8
    reader = csv.DictReader(io.StringIO(text))
    
    if "question" not in reader.fieldnames or "expected_behavior" not in reader.fieldnames:
        raise HTTPException(
            status_code=400,
            detail="CSV 必须包含 question 和 expected_behavior 两列"
        )
    
    items = [
        EvalItem(question=row["question"], expected_behavior=row["expected_behavior"])
        for row in reader
        if row["question"].strip()
    ]
    
    if not items:
        raise HTTPException(status_code=400, detail="CSV 文件中没有有效数据")
    
    # 执行评估
    report = run_evaluation(items)
    
    # 保存结果
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_path = f"results/eval_{timestamp}.json"
    with open(result_path, "w", encoding="utf-8") as f:
        json.dump(report.model_dump(), f, ensure_ascii=False, indent=2)
    
    return report
