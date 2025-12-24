from pydantic import BaseModel
from typing import Literal

class ExplainStructuredRequest(BaseModel):
    code: str
    spec: str

class ExplainStructuredResponse(BaseModel):
    explanation: str
    complexity: Literal["low", "medium", "high"]
