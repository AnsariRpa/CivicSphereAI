from pydantic import BaseModel
from typing import List


class DecisionResponse(BaseModel):
    summary: str
    findings: List[str]
    recommendations: List[str]
    confidence: str
    source: str