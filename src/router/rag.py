from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/rag", tags=["RAG Search"])

class RAGQuery(BaseModel):
    query: str

@router.post("/ask")
def rag_query(req: RAGQuery):
    # placeholder until embeddings + vector DB added
    return {
        "query": req.query,
        "answer": "This is a mock RAG response for now."
    }
