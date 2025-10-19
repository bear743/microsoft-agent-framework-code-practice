import asyncio
from agent_framework.openai import OpenAIChatClient

agent = OpenAIChatClient(
    api_key="ollama",
        base_url="http://127.0.0.1:11434/v1",
        model_id="qwen3:8b",
).create_agent(
    instructions="You are good at telling jokes.",
    name="Joker",
)

# 1. Running the agent
# async def main():
#     result = await agent.run("Tell me a joke about a pirate.")
#     print(result.text)

# asyncio.run(main())



# 2. Running the agent with streaming
# async def main():
#     async for update in agent.run_stream("Tell me a joke about a pirate."):
#         if update.text:
#             print(update.text, end="", flush=True)
#     print()  # New line after streaming is complete

# asyncio.run(main())



# 3. Running the agent with a ChatMessage
from agent_framework import ChatMessage, TextContent, Role

message = ChatMessage(
    role=Role.USER,
    contents=[
        TextContent(text="Tell me a joke about a pirate.")
    ]
)

async def main():
    result = await agent.run(message)
    print(result.text)

asyncio.run(main())