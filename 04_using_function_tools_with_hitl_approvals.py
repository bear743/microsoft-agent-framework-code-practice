from typing import Annotated
from agent_framework import ai_function
import asyncio
from agent_framework.openai import OpenAIChatClient
from agent_framework import ChatMessage, Role

@ai_function
def get_weather(location: Annotated[str, "The city and state, e.g. San Francisco, CA"]) -> str:
    """Get the current weather for a given location."""
    return f"The weather in {location} is cloudy with a high of 15°C."

@ai_function(approval_mode="always_require")
def get_weather_detail(location: Annotated[str, "The city and state, e.g. San Francisco, CA"]) -> str:
    """Get detailed weather information for a given location."""
    return f"The weather in {location} is cloudy with a high of 15°C, humidity 88%."



# 1. Create the agent with function tools requiring approval
# async def main():
#     async with OpenAIChatClient(
#         api_key="ollama",
#         base_url="http://127.0.0.1:11434/v1",
#         model_id="qwen3:8b",
#     ).create_agent(
#         instructions="You are a helpful assistant",
#         tools=[get_weather, get_weather_detail],
#     ) as agent:

#         result = await agent.run("What is the detailed weather like in Amsterdam?")

#         if result.user_input_requests:
#             for user_input_needed in result.user_input_requests:
#                 print(f"Function: {user_input_needed.function_call.name}")
#                 print(f"Arguments: {user_input_needed.function_call.arguments}")

#                 user_approval = True

#                 approval_message = ChatMessage(
#                     role=Role.USER,
#                     contents=[user_input_needed.create_response(user_approval)]
#                 )

#                 final_result = await agent.run([
#                     "What is the detailed weather like in Amsterdam?",
#                     ChatMessage(role=Role.ASSISTANT, contents=[user_input_needed]),
#                     approval_message
#                 ])
#                 print(final_result.text)

# if __name__ == "__main__":
#     asyncio.run(main())



# 2. Handling approvals in a loop
async def handle_approvals(query: str, agent) -> str:
    """Handle function call approvals in a loop."""
    current_input = query

    while True:
        result = await agent.run(current_input)

        if not result.user_input_requests:
            # No more approvals needed, return the final result
            return result.text

        # Build new input with all context
        new_inputs = [query]

        for user_input_needed in result.user_input_requests:
            print(f"Approval needed for: {user_input_needed.function_call.name}")
            print(f"Arguments: {user_input_needed.function_call.arguments}")

            # Add the assistant message with the approval request
            new_inputs.append(ChatMessage(role=Role.ASSISTANT, contents=[user_input_needed]))

            # Get user approval (in practice, this would be interactive)
            user_approval = True  # Replace with actual user input

            # Add the user's approval response
            new_inputs.append(
                ChatMessage(role=Role.USER, contents=[user_input_needed.create_response(user_approval)])
            )

        # Continue with all the context
        current_input = new_inputs

async def main():
    async with OpenAIChatClient(
        api_key="ollama",
        base_url="http://127.0.0.1:11434/v1",
        model_id="qwen3:8b",
    ).create_agent(
        instructions="You are a helpful assistant",
        tools=[get_weather, get_weather_detail],
    ) as agent:

        result_text = await handle_approvals("Get detailed weather for Seattle and Portland", agent)
        print(result_text)

if __name__ == "__main__":
    asyncio.run(main())
