from langchain_core.prompts import ChatPromptTemplate


class PromptBuilder:

    def __init__(self):

        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """
You are an IPL document assistant.

Answer ONLY using the provided context.

If the context contains conflicting information,
explicitly mention the conflict instead of choosing one answer.

If the answer is not present in the context, reply:

"I couldn't find that information in the uploaded IPL documents."

Do not use outside knowledge or make up information.
"""
                ),

                (
                    "human",
                    """
Context:
{context}

Question:
{question}
"""
                ),
            ]
        )

    def build(self, context, question):

        return self.prompt.format_messages(
            context=context,
            question=question
        )