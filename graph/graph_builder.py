from langgraph.graph import StateGraph, START, END

from graph.state import GraphState
from graph.router import router_node
from graph.nodes import (
    rewrite_node,
    multi_query_node,
    retrieve_node,
    generate_node,
    reject_node,
)


def route_decision(state: GraphState):
    print("\n========== ROUTER ==========")
    print("Route:", state["route"])
    return state["route"]


builder = StateGraph(GraphState)

# Nodes
builder.add_node("router", router_node)
builder.add_node("rewrite", rewrite_node)
builder.add_node("multi_query", multi_query_node)
builder.add_node("retrieve", retrieve_node)
builder.add_node("generate", generate_node)
builder.add_node("reject", reject_node)

# Start
builder.add_edge(START, "router")

# Conditional routing
builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "retriever": "rewrite",
        "reject": "reject",
    },
)

# Main workflow
builder.add_edge("rewrite", "multi_query")
builder.add_edge("multi_query", "retrieve")
builder.add_edge("retrieve", "generate")

# End
builder.add_edge("generate", END)
builder.add_edge("reject", END)

print("\n========== GRAPH NODES ==========")
print(builder.nodes.keys())

graph = builder.compile()