class PromptService:

    @staticmethod
    def build_prompt(question: str, documents):

        context = "\n\n".join(
            doc.page_content for doc in documents
        )

        return f"""
You are an expert AI assistant.

Answer the question using ONLY the provided context.

Rules:

1. Give a concise answer first.
2. Then explain in detail.
3. If multiple definitions exist, summarize them.
4. Do not copy large portions verbatim.
5. If the answer is not in the context, say:
   "I couldn't find the answer in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""