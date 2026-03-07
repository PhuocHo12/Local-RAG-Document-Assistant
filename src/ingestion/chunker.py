class TextChunker:
    def __init__(self, chunk_size=500, overlap=100):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, document):
        text = document["text"]
        chunks = []

        start = 0
        while start < len(text):
            end = start + self.chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "text": chunk_text,
                "source": document["source"]
            })

            start += self.chunk_size - self.overlap

        return chunks