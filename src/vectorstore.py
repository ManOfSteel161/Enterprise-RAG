from langchain_chroma import Chroma

def build_vectorstore(
    chunks,
    embedding,
    persist_directory: str = "./chroma_db",
):
    """
    Build and persist Chroma vector database.

    Args:
        chunks (list): Chunked LangChain documents.
        embedding: HuggingFace embedding model.
        persist_directory (str): Directory to save Chroma DB.

    Returns:
        Chroma
    """

    vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory=persist_directory,
    )
    print("Chunks:", len(chunks))
    print("Count:", vector_db._collection.count())

    return vector_db

def load_vectorstore(
    embedding,
    persist_directory: str = "./chroma_db",
):
    """
    Load existing Chroma vector database.
    """

    vector_db = Chroma(
        persist_directory=persist_directory,
        embedding_function=embedding,
    )

    print("✅ Existing vector database loaded.")

    return vector_db