from src.rag import EnterpriseRAG
import os

rag = EnterpriseRAG()

print("Loading Vector Database...")

if not os.path.exists("chroma_db"):
    print("Building Vector Database...")
    rag.ingest()
else:
    rag.load()
    if rag.vector_db._collection.count() == 0:
        print("Empty database. Building...")
        rag.ingest()

print("Ready!")
print("Documents in Chroma:", rag.vector_db._collection.count())

while True:

    question = input("\nQuestion: ")

    if question.lower() == "exit":
        break

    result = rag.ask(question)

    print("\nAnswer")
    print("="*60)

    print(result["answer"])