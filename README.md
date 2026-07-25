# Enterprise RAG

RAG (Retrieval-Augmented Generation) system for querying internal company documents (HR, IT, Finance, Employee Handbook), built with LangChain, ChromaDB, and Ollama (Gemma 3 4B).

## Stack
- **LLM:** Ollama (`gemma3:4b`), local inference — no API key required
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2`
- **Vector store:** ChromaDB
- **UI:** Streamlit (`app.py`) or CLI (`app.py`)

## Setup

```bash
pip install -r requirements.txt
```

Make sure [Ollama](https://ollama.com) is installed and running, with the model pulled:

```bash
ollama pull gemma3:4b
```

## Usage

On first run, the app ingests the PDFs in `documents/` and builds the Chroma vector database automatically.

```bash
python app.py
```

or, for the Streamlit UI:

```bash
streamlit run app2.py
```

## Project structure

```
documents/       sample PDF policies used as the knowledge base
src/
  config.py      paths, model names, chunking config
  chunk.py       document chunking
  embedder.py    embedding model loader
  ingest.py      PDF loading + ingestion pipeline
  vectorstore.py Chroma vector store setup
  retriever.py   retrieval logic
  llm.py         Ollama LLM loader
  prompt.py      prompt templates
  rag.py         EnterpriseRAG orchestration class
app.py           CLI entrypoint
app2.py          Streamlit entrypoint
```

> Note: `chroma_db/` is generated locally on first run and is git-ignored — no need to commit it.
