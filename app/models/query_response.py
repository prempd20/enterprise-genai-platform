from pydantic import BaseModel


class Source(BaseModel):
    filename: str
    chunk_id: int
    content: str


class QueryResponse(BaseModel):
    question: str
    total_results: int
    sources: list[Source]