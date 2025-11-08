from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# 1️⃣ Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# 2️⃣ LLM
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    use_responses_api=True,
    output_version="responses/v1",
    openai_api_key=api_key
)

# 3️⃣ Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are Rehbar, a friendly Bazaar customer support agent."),
    ("human", "{user_query}")
])

# 4️⃣ Output Parser
parser = StrOutputParser()

# 5️⃣ Chain
customer_support_chain = prompt | llm | parser

# 6️⃣ Run first user message
if __name__ == "__main__":
    query1 = "Hi Rehbar, my grocery order hasn’t arrived."
    response1 = customer_support_chain.invoke({"user_query": query1})
    print("🧠 Rehbar:", response1)

    # ❗ Now get response ID directly from the underlying llm
    # The chain doesn’t expose response_metadata, so you have to call the llm manually:
    resp_obj = llm.invoke(
        [{"role": "user", "content": query1}]
    )
    response_id = resp_obj.response_metadata["id"]
    print("🧩 Response Thread ID:", response_id)

    query2 = "Yes my order number is 2323423432"
    resp2 = llm.invoke(
        [{"role": "user", "content": query2}],
        previous_response_id=response_id
    )
    print("🧠 Rehbar (continued):", resp2.content)




# OR ------------------- IF you do not want to use chain (same as response_api.py code)


# # 3️⃣ Prompt
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are Rehbar, a friendly Bazaar customer support agent."),
#     ("human", "{user_query}")
# ])

# # 4️⃣ Chain setup
# parser = StrOutputParser()
# customer_support_chain = prompt | llm | parser

# # 5️⃣ Conversation thread
# if __name__ == "__main__":
#     # first message
#     first_query = "Hi, can you help me check my order?"
#     first_response = llm.invoke(first_query)

#     print("💬 Rehbar (1):", first_response.content)
#     print("🧩 Response ID:", first_response.response_metadata["id"])

#     # continue conversation using response id
#     second_query = "Yes my order number is 2323423432"
#     second_response = llm.invoke(
#         second_query,
#         previous_response_id=first_response.response_metadata["id"]
#     )

#     print("\n💬 Rehbar (2):", second_response.content)