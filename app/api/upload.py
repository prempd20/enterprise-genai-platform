from pathlib import Path
import shutil

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from app.services.document_service import DocumentService

router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = DocumentService.extract_text(str(file_path))

    chunks = DocumentService.chunk_text(text)

    return {
        "filename": file.filename,
        "characters": len(text),
        "chunks": len(chunks),
        "message": "Document processed successfully"
    }