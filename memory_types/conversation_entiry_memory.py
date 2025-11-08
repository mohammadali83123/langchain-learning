from langchain_openai import ChatOpenAI
from langchain.memory import ConversationEntityMemory
from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7, openai_api_key=api_key)

# Tracks entities like user names, orders, items
memory = ConversationEntityMemory(llm=llm)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a helpful support assistant."),
    ("human", "{user_message}")
])

chain = LLMChain(llm=llm, prompt=prompt, memory=memory, verbose=True)

chain.invoke({"user_message": "My name is Ali."})
chain.invoke({"user_message": "I ordered mangoes yesterday."})
chain.invoke({"user_message": "What did I order, Rehbar?"})