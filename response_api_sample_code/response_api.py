# v1/response API

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from personality import personality

# 1️⃣ Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Create LLM configured to use Responses API
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    use_responses_api=True,
    output_version="responses/v1",
    openai_api_key=api_key
)

# First user message
resp1 = llm.invoke([
    SystemMessage(content=personality),
    HumanMessage(content="Hi, where is my order?")
])
print("Reply 1 from Rehbar:", resp1.content)

# Continue the conversation without resending full history
resp2 = llm.invoke(
    [HumanMessage(content="Can you check order #BZ12345?")],
    previous_response_id=resp1.response_metadata["id"]
)

print("Reply 2:", resp2.content)
