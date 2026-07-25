from typing import TypedDict, List
from langchain_core.documents import Document


class GraphState(TypedDict):
    question: str
    rewritten_question: str
    search_queries: List[str]
    route: str
    documents: List[Document]
    context: str
    answer: str