from graph.state import GraphState


def router_node(state: GraphState):

    question = state["question"].lower()

    ipl_keywords = [
        "ipl",
        "cricket",
        "csk",
        "mi",
        "rcb",
        "kkr",
        "srh",
        "rr",
        "gt",
        "pbks",
        "dc",
        "lsg",
        "match",
        "player",
        "captain",
        "score",
        "team",
        "stadium",
        "season",
    ]

    if any(keyword in question for keyword in ipl_keywords):
        return {"route": "retriever"}

    return {"route": "reject"}