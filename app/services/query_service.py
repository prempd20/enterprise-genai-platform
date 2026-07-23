from app.services.llm_service import LLMService
from app.services.prompt_service import PromptService
from app.services.vector_store_service import VectorStoreService


class QueryService:

    def __init__(self):
        self.vector_store = VectorStoreService()
        self.llm = LLMService()

    def ask(self, question: str, top_k: int = 5):

        docs = self.vector_store.similarity_search(
            query=question,
            k=top_k
        )

        prompt = PromptService.build_prompt(
            question,
            docs
        )

        answer = self.llm.generate(prompt)

        return answer, docs