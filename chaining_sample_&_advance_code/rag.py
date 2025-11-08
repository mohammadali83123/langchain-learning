# Simulated database
mock_db = {
    "BZ1234": {"status": "Delivered", "date": "2025-10-01"},
    "BZ5678": {"status": "In Transit", "date": "2025-10-07"}
}

def lookup_order(order_id):
    order = mock_db.get(order_id)
    if order:
        return f"Your order {order_id} is {order['status']} (as of {order['date']})."
    return "Order not found."

retrieval_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "Extract order_id from user message"),
        ("human", "{user_message}")
    ])
    | llm
    | JsonOutputParser()
    | RunnableLambda(lambda data: lookup_order(data.get("order_id")))
)

print(retrieval_chain.invoke({"user_message": "Track my order #BZ5678"}))