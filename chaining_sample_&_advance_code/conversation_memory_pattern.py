from langchain_core.messages import HumanMessage

response1 = llm.invoke([HumanMessage(content="My order hasn’t arrived yet")])
print("🧠 Rehbar:", response1.content)

# Continue same thread using memory ID
response2 = llm.invoke(
    [HumanMessage(content="Order ID is BZ1234")],
    previous_response_id=response1.response_metadata["id"]
)
print("🧠 Rehbar (continued):", response2.content)