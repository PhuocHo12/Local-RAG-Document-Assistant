class HybridRetriever:

    def __init__(self, vector_store, bm25):

        self.vector_store = vector_store
        self.bm25 = bm25

    def search(self, query, embedding, k=3):

        vector_results = self.vector_store.search(embedding, k)
        bm25_results = self.bm25.search(query, k)

        results = list(set(vector_results + bm25_results))

        return results[:k]