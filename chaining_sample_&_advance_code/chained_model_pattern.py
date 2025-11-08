from langchain_core.runnables import RunnableParallel

fast_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
smart_llm = ChatOpenAI(model="gpt-4.1", temperature=0.7)

prompt_classify = ChatPromptTemplate.from_messages([
    ("system", "Classify the user request type as one of [order_issue, refund, feedback]."),
    ("human", "{user_message}")
])

prompt_reason = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a customer care assistant."),
    ("human", "Handle this {request_type} request: {user_message}")
])

classify_chain = prompt_classify | fast_llm | JsonOutputParser()
reason_chain = prompt_reason | smart_llm

# Combine
combined_chain = classify_chain | RunnableLambda(
    lambda output: {"request_type": output["category"], "user_message": output["message"]}
) | reason_chain

response = combined_chain.invoke({"user_message": "I want a refund for order #BZ1234"})
print(response)