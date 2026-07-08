
from app.routes import analytics
from clients.analytics_client import AnalyticsClient
from services.llm_service import LLM_Service
from prompts.analytics_prompt import analytics_prompt

class AnalyticsService:

    def __init__(self):
        self.analytics_client = AnalyticsClient()
        self.LLM_service = LLM_Service()
        self.analytics_prompt = analytics_prompt

    def process_question(self, question: str):

        # check the question and call's the appropriate method
        if 'daily analytics' in question.lower():
            date = question.split(' ')[-1].strip()

            analytics_data = self.analytics_client.get_daily_analytics(date)
            user_prompt = self.analytics_prompt.format(question=question, analytics_data=analytics_data)
            
            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=analytics_prompt.get_system_prompt())
            return LLM_response

        # check the question and call's the appropriate method
        if 'hourly analytics' in question.lower():
            dateHour = question.split(' ')[-1].strip()

            analytics_data = self.analytics_client.get_hourly_analytics(dateHour)
            user_prompt = self.analytics_prompt.format(question=question, analytics_data=analytics_data)

            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=analytics_prompt.get_system_prompt())
            return LLM_response

        # check the question and call's the appropriate method
        if 'driver analytics' in question.lower():
            driverId = question.split(' ')[-1].strip()

            analytics_data = self.analytics_client.get_driver_analytics(driverId)
            user_prompt = self.analytics_prompt.format(question=question, analytics_data=analytics_data)

            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=analytics_prompt.get_system_prompt())
            return LLM_response
