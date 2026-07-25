from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(
    documents,
    chunk_size: int = 800,
    chunk_overlap: int = 150,
):
    """
    Split documents into smaller chunks.

    Args:
        documents (list): LangChain Document objects.
        chunk_size (int): Maximum chunk size.
        chunk_overlap (int): Overlap between chunks.

    Returns:
        list: Chunked documents.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks = splitter.split_documents(documents)

    print(f"✅ Created {len(chunks)} chunks.")

    return chunks