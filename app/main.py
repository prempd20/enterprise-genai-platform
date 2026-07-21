from fastapi import FastAPI

app = FastAPI(
    title="Enterprise GenAI Platform",
    description="Production-grade GenAI Platform with RAG, Graph RAG, Agentic AI, Guardrails, and Evaluation.",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Enterprise GenAI Platform 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }