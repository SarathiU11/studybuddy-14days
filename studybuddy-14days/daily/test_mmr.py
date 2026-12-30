
from studybuddy.kb import get_retriever

question = "Explain artificial intelligence and machine learning"

search_types = ["similarity", "mmr"]

for search_type in search_types:
    print("\n" + "=" * 50)
    print("SEARCH TYPE:", search_type.upper())

    retriever = get_retriever(
        k=3,
        search_type=search_type
    )

    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:180])
