from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferWindowMemory
from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7, openai_api_key=api_key)

# Only keep last 2 interactions
memory = ConversationBufferWindowMemory(k=2, memory_key="chat_history", return_messages=True)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a helpful grocery assistant."),
    ("human", "{user_message}")
])

chain = LLMChain(llm=llm, prompt=prompt, memory=memory, verbose=True)

# Simulate chat
chain.invoke({"user_message": "My name is Ali."})
chain.invoke({"user_message": "I ordered bananas yesterday."})
chain.invoke({"user_message": "Do you remember my name?"})  # Might forget if window < 3