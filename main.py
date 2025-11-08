from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    use_responses_api=True,
    output_version="responses/v1",
    openai_api_key=api_key
)

json_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a customer care assistant that extracts information from messages."),
    ("human", """
    Extract the following details from this message:
    - order_id (if mentioned)
    - issue_type (delivery, refund, missing item, etc.)
    - urgency (low, medium, high)

    Message: {user_message}

    Respond ONLY in JSON format like:
    {{
      "order_id": "...",
      "issue_type": "...",
      "urgency": "..."
    }}
    """)
])

parser = JsonOutputParser()

json_chain = json_prompt | llm | parser           

response = json_chain.invoke({"user_message": "My order #BZ12345 is delayed, please check it."})
print(response)