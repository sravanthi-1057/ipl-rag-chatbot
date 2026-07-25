from tools.retriever import Retriever
from llm.prompt_builder import PromptBuilder
from llm.groq_llm import GroqLLM

# Ask a question
question = "Who won IPL 2024?"

# Retrieve relevant chunks
retriever = Retriever()
results = retriever.search(question, k=10)

docs = []

for doc, score in results:
    print(f"Score: {score:.4f}")
    docs.append(doc)

# Build context with source information
context = ""

for doc in docs:
    context += (
        f"Source: {doc.metadata['source']}, "
        f"Page: {doc.metadata['page']}\n"
        f"{doc.page_content}\n\n"
    )

# Build the prompt
builder = PromptBuilder()
messages = builder.build(
    context=context,
    question=question
)

# Send to Groq
llm = GroqLLM()
answer = llm.generate(messages)

print("=" * 60)
print("QUESTION")
print(question)

print("\n" + "=" * 60)
print("ANSWER")
print(answer)

print("\n" + "=" * 60)
print("SOURCES")

for doc in docs:
    print(f"Page {doc.metadata['page']} | {doc.metadata['source']}")