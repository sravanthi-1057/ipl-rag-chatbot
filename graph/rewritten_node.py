from llm.groq_llm import GroqLLM


def rewrite_node(state):

    question = state["question"]

    prompt = f"""
Rewrite the following IPL question to make it clearer for semantic search.

Only return the rewritten question.

Question:
{question}
"""

    llm = GroqLLM()

    rewritten = llm.generate(prompt)

    return {
        "rewritten_question": rewritten
    }