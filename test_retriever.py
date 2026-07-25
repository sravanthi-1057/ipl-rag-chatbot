from tools.retriever import Retriever

retriever = Retriever()

results = retriever.search(
    "Who won IPL 2024?"
)

for i, doc in enumerate(results, start=1):

    print("=" * 60)

    print("Result:", i)

    print("Page:", doc.metadata["page"])

    print("Source:", doc.metadata["source"])

    print(doc.page_content[:300])