from langchain_ollama import ChatOllama


def create_llm(
    model_name="gemma3:4b",
):
    llm = ChatOllama(
        model=model_name,
        temperature=0,
    )

    print(f"✅ Loaded {model_name}")

    return llm