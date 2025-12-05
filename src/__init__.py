from fastapi import FastAPI
from src.middleware import register_middleware
from src.errors import register_all_exceptions
from src.router import apps, reviews, scrape, rag

app = FastAPI(
    title="AppMetrics Sentinel API",
    description="Backend API for app intelligence, scraping, NLP and RAG search.",
    version="0.1.0"
)

# register routes
app.include_router(apps.router)
app.include_router(reviews.router)
app.include_router(scrape.router)
app.include_router(rag.router)

@app.get("/")
def home():
    return {"status": "ok", "message": "AppMetrics Sentinel API running"}


# Register middleware
register_middleware(app)

# Register custom exception handlers
register_all_exceptions(app)
