from app.services.document_service import DocumentService
from app.services.vector_store_service import VectorStoreService


class IndexingService:

    def process_pdf(self, file_path, filename):
        text = DocumentService.extract_text(file_path)

        documents = DocumentService.chunk_text(
            text=text,
            filename=filename
        )

        vector_store = VectorStoreService()

        batch_size = 100

        for i in range(0, len(documents), batch_size):
            vector_store.add_documents(
                documents[i:i + batch_size]
            )

        return len(text), len(documents)