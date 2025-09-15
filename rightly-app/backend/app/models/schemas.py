from pydantic import BaseModel
from typing import Optional

class QueryRequest(BaseModel):
    query: str
    language: Optional[str] = None  # Allow null for auto-detection

class QuizAnswer(BaseModel):
    question_id: int
    answer: str