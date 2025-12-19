# app/api/finetune.py
from fastapi import APIRouter

router = APIRouter()

# Optional: a placeholder endpoint
@router.get("/")
async def placeholder():
    return {"message": "Finetune API placeholder"}
