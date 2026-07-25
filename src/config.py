import os
from dotenv import load_dotenv

load_dotenv()

DOCUMENT_PATH = "documents"

CHROMA_PATH = "./chroma_db"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

LLM_MODEL = "gemma3:4b"

CHUNK_SIZE = 800

CHUNK_OVERLAP = 150

TOP_K = 4