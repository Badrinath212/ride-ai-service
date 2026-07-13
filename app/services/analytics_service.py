
from app.clients.analytics_client import AnalyticsClient
from app.services.llm_service import LLM_Service
from app.prompts.analytics_prompt import SYSTEM_PROMPT, build_user_prompt

class AnalyticsService:

    def __init__(self):
        self.analytics_client = AnalyticsClient()
        self.LLM_service = LLM_Service()

    def process_question(self, question: str):

        # tool calling using the question and getting the analytics data
        print(f"Processing question: {question}")
        return self.LLM_service.chat(user_prompt=question, system_prompt=SYSTEM_PROMPT)

