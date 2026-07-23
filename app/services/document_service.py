import uuid
from datetime import datetime

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentService:

    @staticmethod
    def extract_documents(pdf_path: str, filename: str):

        reader = PdfReader(pdf_path)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=2000,
            chunk_overlap=200
        )

        document_id = str(uuid.uuid4())

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text()

            if not page_text:
                continue

            chunks = splitter.split_text(page_text)

            for chunk_index, chunk in enumerate(chunks):

                documents.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "document_id": document_id,
                            "filename": filename,
                            "page": page_number,
                            "chunk_id": chunk_index,
                            "uploaded_at": datetime.utcnow().isoformat()
                        }
                    )
                )

        return documents