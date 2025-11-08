from langchain_core.runnables import RunnableBranch

def handle_missing_order(data):
    if not data.get("order_id"):
        return "Please provide your order ID so I can check your order."
    return f"Thank you! I found order {data['order_id']} and will check it."

extract_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "Extract order_id from message"),
        ("human", "{user_message}")
    ])
    | llm
    | JsonOutputParser()
)

# Conditional logic
validated_chain = RunnableBranch(
    (lambda data: not data.get("order_id"), RunnableLambda(lambda _: "⚠️ Missing order ID!")),
    (lambda _: True, RunnableLambda(handle_missing_order))
)

final_chain = extract_chain | validated_chain

print(final_chain.invoke({"user_message": "My order is delayed"}))