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



# 1. Running the agent with a multi-turn conversation
thread = agent.get_new_thread()

async def main():
    result1 = await agent.run("Tell me a joke about a pirate.", thread=thread)
    print(result1.text)

    result2 = await agent.run("Now add some emojis to the joke and tell it in the voice of a pirate's parrot.", thread=thread)
    print(result2.text)

asyncio.run(main())



# 2. Single agent with multiple conversations
# async def main():
#     thread1 = agent.get_new_thread()
#     thread2 = agent.get_new_thread()

#     result1 = await agent.run("Tell me a joke about a pirate.", thread=thread1)
#     print(result1.text)

#     result2 = await agent.run("Tell me a joke about a robot.", thread=thread2)
#     print(result2.text)

#     result3 = await agent.run("Now add some emojis to the joke and tell it in the voice of a pirate's parrot.", thread=thread1)
#     print(result3.text)

#     result4 = await agent.run("Now add some emojis to the joke and tell it in the voice of a robot.", thread=thread2)
#     print(result4.text)

# asyncio.run(main())