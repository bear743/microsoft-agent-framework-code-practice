# 1. Create the agent with function tools

from typing import Annotated
from pydantic import Field
# mock function
def get_weather(
    location: Annotated[str, Field(description="The location to get the weather for.")],
) -> str:
    """Get the weather for a given location."""
    return f"The weather in {location} is cloudy with a high of 15°C."



# can also use the ai_function decorator to explicitly specify the function's name and description:
from typing import Annotated
from pydantic import Field
from agent_framework import ai_function

@ai_function(name="weather_tool", description="Retrieves weather information for any location")
def get_weather(
    location: Annotated[str, Field(description="The location to get the weather for.")],
) -> str:
    return f"The weather in {location} is cloudy with a high of 15°C."



import asyncio
from agent_framework.openai import OpenAIChatClient

agent = OpenAIChatClient(
    api_key="ollama",
        base_url="http://127.0.0.1:11434/v1",
        model_id="qwen3:8b",
).create_agent(
    instructions="You are a helpful assistant",
    tools=get_weather,
)



# async def main():
#     result = await agent.run("What is the weather like in Amsterdam?")
#     print(result.text)

# asyncio.run(main())



# 2. Create a class with multiple function tools
class WeatherTools:
    def __init__(self):
        self.last_location = None

    def get_weather(
        self,
        location: Annotated[str, Field(description="The location to get the weather for.")],
    ) -> str:
        """Get the weather for a given location."""
        self.last_location = location
        return f"The weather in {location} is cloudy with a high of 15°C."

    def get_weather_details(self) -> int:
        """Get the detailed weather for the last requested location."""
        if self.last_location is None:
            return "No location specified yet."
        return f"The detailed weather in {self.last_location} is cloudy with a high of 15°C, low of 7°C, and 60% humidity."

tools = WeatherTools()

agent = OpenAIChatClient(
    api_key="ollama",
        base_url="http://127.0.0.1:11434/v1",
        model_id="qwen3:8b",
).create_agent(
    instructions="You are a helpful assistant",
    tools=[tools.get_weather, tools.get_weather_details],
)

async def main():
    result = await agent.run("What is the weather like in Amsterdam? Give me as much detail as possible.")
    print(result.text)

asyncio.run(main())