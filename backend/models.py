from pydantic import BaseModel
from typing import Optional

class EvalItem(BaseModel):
    question: str
    expected_behavior: str

class EvalResult(BaseModel):
    question: str
    expected_behavior: str
    agent_answer: str
    score: Optional[int] = None
    reason: Optional[str] = None
    error: Optional[str] = None

class EvalReport(BaseModel):
    total: int
    average_score: float
    results: list[EvalResult]
