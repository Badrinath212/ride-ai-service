from app.llms.OpenRouterLLM import OpenRouterLLM

class LLM_Service:

    def __init__(self):
        self.open_router = OpenRouterLLM()

    def chat(self, user_prompt: str, system_prompt: str):
        return self.open_router.chat(user_prompt, system_prompt)
