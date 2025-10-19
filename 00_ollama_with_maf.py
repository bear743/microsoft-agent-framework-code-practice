import asyncio
from agent_framework.openai import OpenAIChatClient

async def main():
    agent = OpenAIChatClient(
        api_key="ollama",
        base_url="http://127.0.0.1:11434/v1", # OpenAI-Compatible API (with /v1)
        model_id="qwen3:8b",
    ).create_agent(
        name="DemoAssistant",
        instructions="You are a helpful AI assistant",
    )

    print(f"Agent is ready to use!")

    while True:
        user_input = input("user: ")

        if user_input.lower() == "exit":
            print("\n Thanks for talking!")
            break

        if not user_input.strip():
            continue

        print("Agent: ", end="", flush=True)
        async for chunk in agent.run_stream(user_input):
            if chunk.text:
                print(chunk.text, end="", flush=True)
        print("\n")

if __name__ == "__main__":
    asyncio.run(main())