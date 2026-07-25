from graph.graph_builder import graph

question = input("Ask your question: ")

state = {
    "question": question,
    "documents": [],
    "context": "",
    "answer": "",
    "route": ""
}

result = graph.invoke(state)

print("\nRESULT TYPE:", type(result))
print("RESULT:", result)

print("\nFINAL STATE:")
print(result)

print("\n")
print("=" * 60)
print("QUESTION")
print(result["question"])

print("=" * 60)
print("ROUTE")
print(result["route"])

print("=" * 60)
print("ANSWER")
print(result["answer"])

if result["route"] == "retriever":

    print("=" * 60)
    print("SOURCES")

    seen = set()

    for doc in result["documents"]:

        source = (
            doc.metadata["source"],
            doc.metadata["page"]
        )

        if source not in seen:

            seen.add(source)

            print(
                f"Page {doc.metadata['page']} | {doc.metadata['source']}"
            )