from langchain_core.vectorstores import VectorStoreRetriever


def create_retriever(
    vector_db,
    k: int = 4,
):
    """
    Create retriever from vector database.

    Args:
        vector_db (Chroma)
        k (int): Number of retrieved chunks.

    Returns:
        Retriever
    """

    retriever = vector_db.as_retriever(
        search_type="mmr",
        search_kwargs={
        "k": k,
        "fetch_k": 10,
        }
    )

    print(f"✅ Retriever ready (Top-{k})")

    return retriever