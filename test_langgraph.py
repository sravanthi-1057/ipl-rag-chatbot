from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    question: str
    route: str


def router(state: State):
    return {"route": "retriever"}


builder = StateGraph(State)

builder.add_node("router", router)

builder.add_edge(START, "router")
builder.add_edge("router", END)

graph = builder.compile()

result = graph.invoke(
    {
        "question": "hello",
        "route": ""
    }
)

print(result)