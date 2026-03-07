# Local RAG Document Assistant

Built a **Retrieval-Augmented Generation (RAG)** system using
local LLMs via Ollama.

Features:
- document ingestion pipeline
- semantic search with vector embeddings
- context-aware answer generation
- modular RAG architecture
- FastAPI service for query interface

Inspired by production experience deploying RAG systems.
---

# System Architecture

```
Documents
   ↓
Chunking
   ↓
Embedding Model
   ↓
Vector Database
   ↓
Retriever
   ↓
Prompt Builder
   ↓
Ollama LLM
   ↓
Answer
```

---

# Tech Stack

* **LLM**: Ollama
* **Embeddings**: BGE / Nomic embeddings
* **Vector Store**: ChromaDB / Qdrant
* **Backend API**: FastAPI
* **Language**: Python
* **Containerization**: Docker

---

# Installation

### 1 Install Ollama

https://ollama.com

Pull a model:

```
ollama pull llama3
```

---

### 2 Install dependencies

Using **uv**:

```
uv sync
```

---

### 3 Ingest documents

```
python scripts/ingest_documents.py
```

---

### 4 Start API server

```
python api/server.py
```

---

# Example Query

```
What information is contained in the documents?
```

Example response:

```
The documents describe the architecture of a Retrieval-Augmented
Generation system used for document understanding.
```

---

# Demo

Example pipeline:

```
User Question
    ↓
FastAPI Server
    ↓
Retriever
    ↓
Relevant Documents
    ↓
Prompt Construction
    ↓
Ollama LLM
    ↓
Answer
```

---

# Future Improvements

* RAG evaluation metrics
* streaming responses
* hybrid search
* document metadata filtering
* web interface

---

# Learning Goals

This project explores practical aspects of building **real-world RAG systems**, including:

* document chunking strategies
* embedding selection
* retrieval quality
* prompt construction
* latency optimization

---

# License

MIT
