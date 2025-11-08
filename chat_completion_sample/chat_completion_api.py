import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from personality import personality

# 1️⃣ Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# 2️⃣ Create the LLM instance
llm = ChatOpenAI(
    model="gpt-5-nano",  # lightweight, fast model
    temperature=0,       # creativity level (0=deterministic, 1=creative)
    openai_api_key=api_key
)

# 3️⃣ Define conversation messages
# For Single message
# messages = [
#     SystemMessage(content=personality),
#     HumanMessage(content="Hi, Who are you")
# ]

#For making conversation/chat-memory
messages = [
    SystemMessage(content=personality),
    HumanMessage(content="Hi, Who are you"),
    AIMessage(content="Hi there! I’m Rehbar, your customer care assistant at Bazaar Groceries. I’m here to help with orders, delivery updates, product questions, returns, and more. What can I help you with today?"),
    HumanMessage(content="Tell me about Bazaar")
]

# 4️⃣ Send messages to the model
response = llm.invoke(messages)

# 5️⃣ Print the reply
print("CareBot:", response)