from llm.groq_llm import GroqLLM

llm = GroqLLM()

response = llm.generate(
    "Explain what the Indian Premier League is in two sentences."
)

print(response)