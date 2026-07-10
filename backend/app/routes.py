from fastapi import APIRouter
from langchain_core.messages import HumanMessage
from app.graph import crm_graph
from app.tools import current_draft

router = APIRouter()

# Simple in-memory conversation history.
# Good enough for one user/demo; a real app would key this by session/user id.
conversation_history = []


@router.post("/chat")
def chat(data: dict):
    conversation_history.append(HumanMessage(content=data["message"]))

    result = crm_graph.invoke(
        {"messages": conversation_history},
        {"recursion_limit": 10},
    )

    conversation_history[:] = result["messages"]

    reply = result["messages"][-1].content
    return {"reply": reply, "form_state": current_draft}