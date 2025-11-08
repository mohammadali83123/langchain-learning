from langchain_core.runnables import RunnableLambda, RunnableBranch

def detect_type(msg):
    if "refund" in msg.lower():
        return "refund_chain"
    return "delivery_chain"

router = RunnableBranch(
    (lambda x: "refund" in x["user_message"], refund_chain),
    (lambda x: True, delivery_chain)
)

final_chain = router


from langchain_core.runnables import RunnableParallel

parallel = RunnableParallel({
    "extract": extract_chain,
    "summarize": summarize_chain
})


from langchain_core.runnables import RunnableLambda

inject_memory = RunnableLambda(lambda x: {"history": chat_history, "user_message": x["user_message"]})
chain_with_memory = inject_memory | prompt | llm | parser



for chunk in chain.stream({"user_message": "What's the order status?"}):
    print(chunk, end="", flush=True)