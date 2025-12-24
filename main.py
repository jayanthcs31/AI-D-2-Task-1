from fastapi import FastAPI
from models import ExplainStructuredRequest, ExplainStructuredResponse
from utils.gemini_client import explain_code_structured  # your helper function

app = FastAPI(title="AI Code Explanation Structured API", version="1.0.0")

@app.post("/ai/explain-structured", response_model=ExplainStructuredResponse)
def explain_structured(request: ExplainStructuredRequest):
    result = explain_code_structured(request.code, request.spec)
    return ExplainStructuredResponse(**result)
