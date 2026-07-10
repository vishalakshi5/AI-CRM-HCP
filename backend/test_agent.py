from app.graph import crm_graph
from langchain_core.messages import HumanMessage

messages = [HumanMessage(content="Met Dr. Smith today, positive sentiment, shared brochure")]
result = crm_graph.invoke({"messages": messages}, {"recursion_limit": 10})
print("After logging:", result["messages"][-1].content)

messages = result["messages"] + [HumanMessage(content="Actually, change the sentiment to negative")]
result = crm_graph.invoke({"messages": messages}, {"recursion_limit": 10})
print("After editing:", result["messages"][-1].content)

messages = result["messages"] + [HumanMessage(content="Can you summarize this interaction for me?")]
result = crm_graph.invoke({"messages": messages}, {"recursion_limit": 10})
print("After summary:", result["messages"][-1].content)

messages = result["messages"] + [HumanMessage(content="Please save this interaction")]
result = crm_graph.invoke({"messages": messages}, {"recursion_limit": 10})
print("After saving:", result["messages"][-1].content)

messages = result["messages"] + [HumanMessage(content="What have we discussed with Dr. Smith before?")]
result = crm_graph.invoke({"messages": messages}, {"recursion_limit": 10})
print("After retrieving:", result["messages"][-1].content)