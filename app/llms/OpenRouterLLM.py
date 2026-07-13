import json

from openai import OpenAI
import os
from dotenv import load_dotenv
from app.clients.analytics_client import AnalyticsClient
load_dotenv(override=True)

analytics_client = AnalyticsClient()

tool_mapping = {
    "get_daily_analytics": analytics_client.get_daily_analytics,
    "get_hourly_analytics": analytics_client.get_hourly_analytics,
    "get_driver_analytics": analytics_client.get_driver_analytics
}

class OpenRouterLLM:
    def __init__(self):
        pass

    def get_client(self):
        BASE_URL = "https://openrouter.ai/api/v1"
        open_router_key = os.getenv("OPENROUTER_API_KEY")
        
        if not open_router_key:
            raise ValueError("OPENROUTER_API_KEY environment variable is not set.")
        
        open_router = OpenAI(base_url=BASE_URL, api_key=open_router_key)
        return open_router

    def chat(self, user_prompt: str, system_prompt: str, tools: list):
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        open_router = self.get_client().chat.completions.create(
            model='openrouter/free', 
            messages=messages, 
            tools=tools, 
            max_tokens=500)
        
        assistant_message = open_router.choices[0].message

        print(f"Assistant message: {assistant_message}")
        print(f"Assistant message tool: {assistant_message.tool_calls}")

        # No tool call required, return the assistant's message content
        if not assistant_message.tool_calls:
            return assistant_message.content
        
        # Tool call
        tool_call = assistant_message.tool_calls[0]
        print(f"Tool call: {tool_call}")
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        result = tool_mapping.get(tool_name)(**arguments)

        messages.append(assistant_message)
        messages.append(
            {"role": "tool",
             "tool_call_id": tool_call.id,
             "content": json.dumps(result)
             }
        )

        final_response = self.get_client().chat.completions.create(
            model='openrouter/free',
            messages=messages
        )

        return final_response.choices[0].message.content
