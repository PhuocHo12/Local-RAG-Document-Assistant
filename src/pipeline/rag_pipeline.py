from ingestion.embedder import OllamaEmbedder
from retrieval.vector_store import VectorStore
from generation.ollama_client import OllamaClient

from src.prompts.rag_prompt import RAG_PROMPT



class RAGPipeline:

    def __init__(self):

        self.embedder = OllamaEmbedder()
        self.vector_store = VectorStore()
        self.llm = OllamaClient()

    def ask(self, question):

        query_embedding = self.embedder.embed(question)

        contexts = self.vector_store.search(query_embedding)

        context_text = "\n\n".join(contexts)

        prompt = RAG_PROMPT.format(
            context=context_text,
            question=question
        )

        return self.llm.generate(prompt)