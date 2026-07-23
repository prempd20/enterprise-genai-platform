from langchain_chroma import Chroma

from app.config.settings import settings
from app.services.embedding_service import EmbeddingService


class VectorStoreService:

    _vector_store = None

    def __init__(self):

        if VectorStoreService._vector_store is None:
            print("Loading ChromaDB...")

            VectorStoreService._vector_store = Chroma(
                collection_name="enterprise_documents",
                embedding_function=EmbeddingService.get_embeddings(),
                persist_directory=settings.CHROMA_DB_PATH,
            )

        self.vector_store = VectorStoreService._vector_store

    def add_documents(self, documents):
        self.vector_store.add_documents(documents)

    def similarity_search(
        self,
        query: str,
        k: int = 5
):

        return self.vector_store.similarity_search(
            query=query,
            k=k
        )