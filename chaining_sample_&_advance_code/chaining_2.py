from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
import os
from personality import personality

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    use_responses_api=True,
    output_version="responses/v1",
    openai_api_key=api_key
)

prompt = ChatPromptTemplate.from_messages([
    ("system", personality),
    ("human", "{user_message}")
])

parser = JsonOutputParser()

customer_support_chain = prompt | llm | parser     #chaining pipeline  

if __name__ == "__main__":
    query1 = "My order #BZ12345 is delayed, please check it."
    response1 = customer_support_chain.invoke({"user_message": query1})
    print("🧠 Extracted Info:", response1)

    # ❗ Now get response ID directly from the underlying llm
    # The chain doesn’t expose response_metadata, so you have to call the llm manually:
    # resp_obj = llm.invoke(
    #     [{"role": "user", "content": query1}]
    # )
    # response_id = resp_obj.response_metadata["id"]
    # print("🧩 Response Thread ID:", response_id)

    # query2 = "Yes my order number is 2323423432"
    # resp2 = llm.invoke(
    #     [{"role": "user", "content": query2}],
    #     previous_response_id=response_id
    # )
    # print("🧠 Rehbar (continued):", resp2.content)