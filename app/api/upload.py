from pathlib import Path
import shutil
from time import perf_counter

from fastapi import APIRouter, UploadFile, File, HTTPException, status

from app.models.upload_response import UploadResponse
from app.services.document_service import DocumentService
from app.services.vector_store_service import VectorStoreService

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
    description="Upload a PDF, extract text, create embeddings and store them in ChromaDB."
)
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed."
        )

    try:

        start_time = perf_counter()

        # Save uploaded PDF
        file_path = UPLOAD_DIR / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print(f"✓ PDF saved : {file.filename}")

        # Extract pages and create chunks
        documents = DocumentService.extract_documents(
            pdf_path=str(file_path),
            filename=file.filename
        )

        print(f"✓ Total Chunks : {len(documents)}")

        # Calculate total characters
        characters = sum(
            len(doc.page_content)
            for doc in documents
        )

        # Store embeddings
        vector_store = VectorStoreService()

        batch_size = 100
        total_batches = (len(documents) + batch_size - 1) // batch_size

        for batch_no, i in enumerate(range(0, len(documents), batch_size), start=1):

            batch = documents[i:i + batch_size]

            print(f"Processing batch {batch_no}/{total_batches}...")

            vector_store.add_documents(batch)

        total_time = perf_counter() - start_time

        print(f"✓ Upload completed in {total_time:.2f} seconds")

        return UploadResponse(
            filename=file.filename,
            characters=characters,
            chunks=len(documents),
            message="Document uploaded and indexed successfully."
        )

    except Exception as e:

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing document: {str(e)}"
        )