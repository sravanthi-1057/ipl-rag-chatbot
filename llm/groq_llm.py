from langchain_groq import ChatGroq
from config import GROQ_API_KEY


# Load once
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0,
)


class GroqLLM:

    def generate(self, messages):

        response = llm.invoke(messages)

        return response.content