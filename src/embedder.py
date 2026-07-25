from langchain_huggingface import HuggingFaceEmbeddings

def create_embedding(
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
):
    """
    Create HuggingFace embedding model.
    """

    embedding = HuggingFaceEmbeddings(
        model_name=model_name
    )

    print(f"✅ Embedding model loaded: {model_name}")

    return embedding