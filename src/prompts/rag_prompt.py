RAG_PROMPT = """
You are a helpful assistant.

Answer the question using ONLY the provided context.

If the answer cannot be found in the context,
say "I cannot find the answer in the documents."

Context:
{context}

Question:
{question}

Answer:
"""