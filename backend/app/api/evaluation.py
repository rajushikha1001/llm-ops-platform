from fastapi import APIRouter
from rouge_score import rouge_scorer

router = APIRouter()

@router.post("/")
def evaluate(prediction: str, reference:str):
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)
    score = scorer.score(reference, prediction)
    return score