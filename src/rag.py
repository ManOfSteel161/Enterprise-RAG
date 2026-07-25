from src.config import *

from src.ingest import load_documents
from src.chunk import split_documents
from src.embedder import create_embedding
from src.vectorstore import (
    build_vectorstore,
    load_vectorstore
)
from src.retriever import create_retriever
from src.prompt import build_prompt
from src.llm import create_llm


class EnterpriseRAG:

    def __init__(self):

        self.embedding = create_embedding(
            EMBEDDING_MODEL
        )

        self.llm = create_llm(
            LLM_MODEL
        )

        self.vector_db = None
        self.retriever = None

    def ingest(self):

        documents = load_documents(
            DOCUMENT_PATH
        )

        chunks = split_documents(
            documents,
            CHUNK_SIZE,
            CHUNK_OVERLAP
        )

        print(f"Chunks: {len(chunks)}")

        self.vector_db = build_vectorstore(
            chunks,
            self.embedding,
            CHROMA_PATH
        )

        self.retriever = create_retriever(
            self.vector_db,
            TOP_K
        )

    def load(self):

        self.vector_db = load_vectorstore(
            self.embedding,
            CHROMA_PATH
        )

        if self.vector_db._collection.count() == 0:
            raise Exception("Empty vector database")

        self.retriever = create_retriever(
            self.vector_db,
            TOP_K
        )

    def ask(self, question):

        docs = self.retriever.invoke(
            question
        )

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        prompt = build_prompt(
            question,
            context
        )

        response = self.llm.invoke(
            prompt
        )

        return {
            "question": question,
            "answer": response.content,
            "sources": docs
        }