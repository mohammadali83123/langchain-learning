def validate_input(user_message):
    if not user_message.strip():
        return "Please provide a valid message."
    if "http" in user_message.lower():
        return "For security reasons, I can’t open links. Please describe your issue."
    return None

validated_chain = RunnableBranch(
    (lambda x: validate_input(x["user_message"]) is not None,
     RunnableLambda(lambda x: validate_input(x["user_message"]))),
    (lambda _: True,
     ChatPromptTemplate.from_messages([
         ("system", "You are Rehbar, a helpful support assistant."),
         ("human", "{user_message}")
     ]) | llm)
)

print(validated_chain.invoke({"user_message": "   "}))
print(validated_chain.invoke({"user_message": "check this link http://scam.com"}))
print(validated_chain.invoke({"user_message": "Where is my order?"}))