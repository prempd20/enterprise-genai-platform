from fastapi import FastAPI

from app.api.upload import router as upload_router

app = FastAPI(
    title="Enterprise GenAI Platform",
    description="Production-grade Enterprise GenAI Platform",
    version="1.0.0",
)

app.include_router(upload_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Enterprise GenAI Platform 🚀"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }