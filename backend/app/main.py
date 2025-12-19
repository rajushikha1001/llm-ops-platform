from fastapi import FastAPI 
from app.api import inference, finetune, evaluation

app = FastAPI(title="LLM Workflow Manager")

app.include_router(inference.router, prefix="/inference")
app.include_router(finetune.router, prefix="/finetune")
app.include_router(evaluation.router, prefix="/evaluation")  # fixed
