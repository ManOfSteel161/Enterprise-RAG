from langchain_community.document_loaders import PyPDFDirectoryLoader

def load_documents(document_path: str):
    """
    Load all PDF documents from a directory.

    Args:
        document_path (str): Path to the directory containing PDF files.

    Returns:
        list: LangChain Document objects.
    """

    loader = PyPDFDirectoryLoader(document_path)

    documents = loader.load()

    print(f"✅ Loaded {len(documents)} pages.")

    return documents