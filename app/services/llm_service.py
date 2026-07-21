import json

from app.llms.OpenRouterLLM import OpenRouterLLM
from app.llms.GeminiLLM import GeminiLLM 
from app.tools.analytics_tools import tools
from app.clients.analytics_client import AnalyticsClient

analytics_client = AnalyticsClient()

tool_mapping = {
    "get_daily_analytics": analytics_client.get_daily_analytics,
    "get_hourly_analytics": analytics_client.get_hourly_analytics,
    "get_driver_analytics": analytics_client.get_driver_analytics,
    "get_driver_daily_analytics": analytics_client.get_driver_daily_analytics,
    "get_driver_hourly_analytics": analytics_client.get_driver_hourly_analytics
}


class LLM_Service:

    def __init__(self):
        self.open_router = OpenRouterLLM()
        self.gemini = GeminiLLM()

    def chat(self, user_prompt: str, system_prompt: str):
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        print(f"User prompt: {user_prompt}")
        print(f"System prompt: {system_prompt}")

        # call to open router
        llm = self.open_router.get_client().chat.completions.create(
            model='openrouter/free', 
            messages=messages, 
            tools=tools, 
            max_tokens=500)

        # # call to gemini 
        # llm = self.gemini.get_client().chat.completions.create(
        #     model='gemini-3.1-flash-lite',
        #     messages=messages,
        #     tools=tools,
        #     max_tokens=500
        # )
        
        assistant_message = llm.choices[0].message

        print(f"Assistant message: {assistant_message}")
        print(f"Assistant message tool: {assistant_message.tool_calls}")

        # No tool call required, return the assistant's message content
        if not assistant_message.tool_calls:
            return assistant_message.content
        
        print(f"Assistant message : {assistant_message}")
        messages.append(assistant_message)
        
        # multiple tool calls
        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            result = tool_mapping.get(tool_name)(**arguments)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                }
            )

        final_response = self.open_router.get_client().chat.completions.create(
            model='openrouter/free',
            messages=messages
        )

        # final_response = self.gemini.get_client().chat.completions.create(
        #     model='gemini-3.1-flash-lite',
        #     messages=messages
        # )

        return final_response.choices[0].message.content
