from fastapi import APIRouter
from pydantic import BaseModel
from src.services.app_metrics import RatingExtractor

router = APIRouter(prefix="/apps", tags=["App Metrics"])
extractor=RatingExtractor()

class AppQuery(BaseModel):
    #app_id: str
    #store: str = "ios"   # ios/android
    url: str

@router.post("/metrics")
def get_app_metrics(query: AppQuery):
    
    result = extractor.extract(query.url)
    return {"status": "success", "data": result}
