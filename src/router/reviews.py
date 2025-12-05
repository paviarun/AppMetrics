from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/reviews", tags=["Reviews"])

class ReviewRequest(BaseModel):
    app_id: str
    store: str = "ios"

@router.post("/analyze")
def analyze_reviews(req: ReviewRequest):
    # placeholder for NLP pipeline
    return {
        "app_id": req.app_id,
        "sentiment": "positive",
        "top_keywords": ["easy", "useful", "clean UI"],
        "pain_points": ["notifications", "slow loading"]
    }
