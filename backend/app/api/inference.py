from fastapi import APIRouter
from pydantic import BasedModel
from app.core.llm import run_inference

router = APIRouter()

class InferenceRequest(BaseModel):
    prompt: str

@router.post("/")
def inference(req: InferenceRequest):
    output = run_inference(req.prompt)
    return ["output": output]
    
        