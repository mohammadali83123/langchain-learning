from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import os

# Load environment
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# LLM
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    openai_api_key=api_key
)

# Memory - stores past user & bot messages
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a friendly female customer support assistant for Bazaar Groceries."),
    ("human", "{user_message}"),
])

# Combine everything in a Chain
chain = LLMChain(
    llm=llm,
    prompt=prompt,
    memory=memory,
    verbose=True  # to see the stored memory during execution
)

# Simulate conversation
response1 = chain.invoke({"user_message": "Hi Rehbar, my order #BZ12345 is delayed."})
response2 = chain.invoke({"user_message": "Can you tell me if it’s out for delivery yet?"})

print("🧠 Response 1:", response1["text"])
print("🧠 Response 2:", response2["text"])