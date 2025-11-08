from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from langchain.llms import OpenAI

def get_weather(city):
    return f"The temperature in {city} is 20°C"

tools = [
    Tool(
        name="WeatherTool",
        func=get_weather,
        description="Use this to get the weather in a city"
    )
]

llm = OpenAI(temperature=0)
agent = initialize_agent(
    tools,
    llm,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

response = agent.run("What's the weather in Paris?")
print(response)