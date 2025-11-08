from langchain_openai import ChatOpenAI
from langchain.tools import StructuredTool
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import initialize_agent, AgentType
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Step 1: Define a Python function (tool logic)
def get_order_status(order_id: str) -> str:
    fake_orders = {
        "BZ12345": "Delivered",
        "BZ98765": "In Transit",
        "BZ55555": "Cancelled",
    }
    return fake_orders.get(order_id, "Order not found")

# Step 2: Wrap function into a LangChain Tool
order_tool = StructuredTool.from_function(
    func=get_order_status,
    name="get_order_status",
    description="Fetches the order status given an order ID."
)

# Step 3: Create LLM instance
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    use_responses_api=True,
    output_version="responses/v1",
    openai_api_key=api_key
)

# Step 4: Initialize Agent
agent = initialize_agent(
    tools=[order_tool],
    llm=llm,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Step 5: Run a query
response = agent.invoke({"input": "Check the status of order BZ98765"})
print("🤖 Rehbar:", response["output"])