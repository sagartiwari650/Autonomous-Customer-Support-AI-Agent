from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.graph.state import SupportState

from app.database.checkpointer import checkpointer_cm

from app.graph.nodes import (
    vision_node,
    classify_node,
    rag_node,
    reply_node,
    supervisor_node,
    email_node,
)


def supervisor_router(state: SupportState):

    decision = state["supervisor"]["decision"]

    if decision == "AUTO_APPROVE":
        return "done"

    return "human_review"


builder = StateGraph(SupportState)

# -------------------------
# Nodes
# -------------------------

builder.add_node("vision", vision_node)
builder.add_node("classify", classify_node)
builder.add_node("rag", rag_node)
builder.add_node("reply", reply_node)
builder.add_node("supervisor", supervisor_node)

# -------------------------
# Edges
# -------------------------

builder.add_edge(
    START,
    "vision",
)

builder.add_edge(
    "vision",
    "classify",
)

builder.add_edge(
    "classify",
    "rag",
)

builder.add_edge(
    "rag",
    "reply",
)

builder.add_edge(
    "reply",
    "supervisor",
)

builder.add_conditional_edges(

    "supervisor",

    supervisor_router,

    {
        "done": END,
        "human_review": END,
    },

)


workflow = builder.compile()