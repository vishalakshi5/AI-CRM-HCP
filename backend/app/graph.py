from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from app.llm import get_llm_with_tools
from app.tools import ALL_TOOLS


class CRMState(TypedDict):
    messages: Annotated[list, add_messages]


from langchain_core.messages import SystemMessage

SYSTEM_INSTRUCTIONS = SystemMessage(content=(
    "You are a CRM assistant. When the user describes an interaction, "
    "call the right tool exactly once. After you get a tool's result, "
    "reply to the user in one or two short, friendly sentences. "
    "If the tool returned specific details (like past interaction data), "
    "include those actual details in your reply — don't just say you did it, "
    "show what you found. Do NOT call the same tool again unless the user "
    "gives you new information to change."
))

import time

def agent_node(state: CRMState):
    messages = state["messages"]
    if not any(isinstance(m, SystemMessage) for m in messages):
        messages = [SYSTEM_INSTRUCTIONS] + messages

    last_error = None
    for attempt in range(3):
        try:
            llm = get_llm_with_tools(temperature=attempt * 0.3)  # 0, 0.3, 0.6
            response = llm.invoke(messages)
            return {"messages": [response]}
        except Exception as e:
            last_error = e
            time.sleep(1)

    raise last_error

def should_continue(state: CRMState):
    last_message = state["messages"][-1]
    if getattr(last_message, "tool_calls", None):
        return "tools"
    return END


workflow = StateGraph(CRMState)
workflow.add_node("agent", agent_node)
workflow.add_node("tools", ToolNode(ALL_TOOLS))

workflow.set_entry_point("agent")
workflow.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
workflow.add_edge("tools", "agent")

crm_graph = workflow.compile()