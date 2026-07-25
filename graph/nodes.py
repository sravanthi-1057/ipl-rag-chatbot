from graph.state import GraphState
from tools.retriever import Retriever
from llm.prompt_builder import PromptBuilder
from llm.groq_llm import GroqLLM


def rewrite_node(state: GraphState):

    print("\n>>> ENTERED REWRITE NODE <<<")

    question = state["question"]

    prompt = f"""
Rewrite the following IPL question into a clear and complete search query.

Return only the rewritten question.

Question:
{question}
"""

    llm = GroqLLM()

    rewritten = llm.generate(prompt)

    print("\n========== QUERY REWRITE ==========")
    print("Original :", question)
    print("Rewritten:", rewritten)

    return {
        "rewritten_question": rewritten
    }


def multi_query_node(state: GraphState):

    print("\n>>> ENTERED MULTI QUERY NODE <<<")

    rewritten_question = state["rewritten_question"]

    prompt = f"""
Generate 3 different search queries for the following IPL question.

Return ONLY the 3 queries, one per line.

Question:
{rewritten_question}
"""

    llm = GroqLLM()

    response = llm.generate(prompt)

    print("\nRaw LLM Output:")
    print(response)

    queries = []

    for line in response.split("\n"):

        line = line.strip()

        if not line:
            continue

        line = line.lstrip("1234567890.-• ")

        queries.append(line)

    print("\n========== MULTI QUERY ==========")

    for i, query in enumerate(queries, 1):
        print(f"{i}. {query}")

    return {
        "search_queries": queries
    }


def retrieve_node(state: GraphState):

    print("\n>>> ENTERED RETRIEVE NODE <<<")

    retriever = Retriever()

    documents = []
    seen = set()

    for query in state["search_queries"]:

        print(f"\nSearching with: {query}")

        results = retriever.search(query, k=2)

        for doc, score in results:

            key = (
                doc.metadata.get("source"),
                doc.metadata.get("page"),
                doc.page_content,
            )

            if key not in seen:
                seen.add(key)
                documents.append(doc)

    context = ""

    for doc in documents:

        context += (
            f"Source: {doc.metadata['source']}, "
            f"Page: {doc.metadata['page']}\n"
            f"{doc.page_content}\n\n"
        )

    print(f"\nRetrieved {len(documents)} unique documents.")

    return {
        "documents": documents,
        "context": context,
    }


def generate_node(state: GraphState):

    print("\n>>> ENTERED GENERATE NODE <<<")

    builder = PromptBuilder()

    messages = builder.build(
        context=state["context"],
        question=state["rewritten_question"]
    )

    llm = GroqLLM()

    answer = llm.generate(messages)

    print("\n========== ANSWER ==========")
    print(answer)

    return {
        "answer": answer
    }


def reject_node(state: GraphState):

    print("\n>>> ENTERED REJECT NODE <<<")

    return {
        "answer": "I can answer only IPL-related questions."
    }