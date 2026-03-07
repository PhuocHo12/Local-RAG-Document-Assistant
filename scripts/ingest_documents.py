from ingestion.loader import DocumentLoader
from ingestion.chunker import TextChunker
from ingestion.embedder import OllamaEmbedder
from retrieval.vector_store import VectorStore
import uuid


loader = DocumentLoader("data/sample_docs")
chunker = TextChunker()

embedder = OllamaEmbedder()
vector_store = VectorStore()


documents = loader.load()

for doc in documents:

    chunks = chunker.chunk(doc)

    for chunk in chunks:

        embedding = embedder.embed(chunk["text"])

        vector_store.add(
            ids=[str(uuid.uuid4())],
            embeddings=[embedding],
            documents=[chunk["text"]],
            metadatas=[{"source": chunk["source"]}]
        )

print("Documents indexed.")