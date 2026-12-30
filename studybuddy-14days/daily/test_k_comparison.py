
from studybuddy.kb import get_retriever

question = "What is artificial intelligence and machine learning?"

for k in [2, 6]:
    print("\n", "=" * 50)
    print("RESULTS WITH k =", k)

    retriever = get_retriever(k=k)
    results = retriever.invoke(question)

    print("Number of results:", len(results))

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:150])
