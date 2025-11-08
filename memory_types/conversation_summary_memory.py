from langchain_openai import ChatOpenAI
from langchain.memory import ConversationSummaryMemory
from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7, openai_api_key=api_key)

# Uses the same LLM to summarize conversations
memory = ConversationSummaryMemory(llm=llm, memory_key="chat_history")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a friendly support agent."),
    ("human", "{user_message}")
])

chain = LLMChain(llm=llm, prompt=prompt, memory=memory, verbose=True)

chain.invoke({"user_message": "Hi, my name is Ali."})
chain.invoke({"user_message": "I ordered milk and eggs yesterday."})
chain.invoke({"user_message": "Do you remember what I ordered?"})