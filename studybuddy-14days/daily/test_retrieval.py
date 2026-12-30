
from studybuddy.kb import get_retriever

questions = [
    "What is Python?",
    "How is machine learning used?",
    "What is deep learning?",
    "What are neural networks?",
    "How does artificial intelligence work?"
]

retriever = get_retriever(k=2)

for question in questions:
    print("\nQUESTION:", question)

    results = retriever.invoke(question)

    for doc in results:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:200])
        print("-" * 50)
