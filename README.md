# Local RAG Document Assistant

A lightweight **Retrieval-Augmented Generation (RAG)** system that allows users to query their own documents using a **local LLM powered by Ollama**.

This project show a **production-style RAG architecture**, including document ingestion, semantic retrieval, and grounded answer generation.

---

# Features

* Local LLM inference using **Ollama**
* Document ingestion pipeline
* Semantic search with vector embeddings
* Context-aware question answering
* Modular RAG architecture
* FastAPI interface for querying documents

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
