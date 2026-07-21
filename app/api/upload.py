from pathlib import Path
import shutil

from fastapi import APIRouter, UploadFile, File, HTTPException, status

from app.services.document_service import DocumentService
from app.models.upload_response import UploadResponse

router = APIRouter(
    prefix="",
    tags=["Document Upload"]
)

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post(
    "/upload",
    response_model=UploadResponse,
    summary="Upload a PDF document",
    description="Upload a PDF, extract text, split it into chunks and prepare it for RAG."
)
async def upload_pdf(file: UploadFile = File(...)):

    # Validate file type
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed."
        )

    try:
        file_path = UPLOAD_DIR / file.filename

        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract text
        text = DocumentService.extract_text(str(file_path))

        # Split into chunks
        chunks = DocumentService.chunk_text(text)

        # Return response
        return UploadResponse(
            filename=file.filename,
            characters=len(text),
            chunks=len(chunks),
            message="Document processed successfully."
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing document: {str(e)}"
        )