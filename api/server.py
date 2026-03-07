from fastapi.responses import StreamingResponse


@app.post("/query_stream")
def query_stream(req: QueryRequest):

    def generator():

        for chunk in rag.ask_stream(req.question):
            yield chunk

    return StreamingResponse(generator(), media_type="text/plain")