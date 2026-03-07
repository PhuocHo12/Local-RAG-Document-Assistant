from pipeline.rag_pipeline import RAGPipeline


rag = RAGPipeline()

while True:

    question = input("Question: ")

    answer = rag.ask(question)

    print("\nAnswer:")
    print(answer)