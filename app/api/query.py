from fastapi import APIRouter

from app.models.query_request import QueryRequest
from app.services.query_service import QueryService

router = APIRouter(
    prefix="",
    tags=["Query"]
)


@router.post("/query")
async def query(request: QueryRequest):

    service = QueryService()

    answer, docs = service.ask(
        request.question,
        request.top_k
    )

    return {
        "question": request.question,
        "answer": answer,
        "total_results": len(docs),
        "sources": [
            {
                "filename": doc.metadata["filename"],
                "page": doc.metadata.get("page"),
                "chunk_id": doc.metadata["chunk_id"],
                "content": doc.page_content
            }
            for doc in docs
        ]
    }