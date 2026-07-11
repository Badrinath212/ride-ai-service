
from app.clients.analytics_client import AnalyticsClient
from app.services.llm_service import LLM_Service
from app.prompts.analytics_prompt import SYSTEM_PROMPT, build_user_prompt

class AnalyticsService:

    def __init__(self):
        self.analytics_client = AnalyticsClient()
        self.LLM_service = LLM_Service()

    def process_question(self, question: str):

        # check the question and call's the appropriate method
        if 'daily analytics' in question.lower():
            date = question.split(' ')[-1].strip()

            analytics_data = self.analytics_client.get_daily_analytics(date)
            user_prompt = build_user_prompt(question=question, analytics_data=analytics_data)
            
            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=SYSTEM_PROMPT)
            return LLM_response

        # check the question and call's the appropriate method
        if 'hourly analytics' in question.lower():
            dateHour = question.split(' ')[-1].strip().split("#")
            print(f"dateHour: {dateHour}")

            date = dateHour[0]
            hour = dateHour[1]
            print(f"date: {date}, hour: {hour}")

            analytics_data = self.analytics_client.get_hourly_analytics(date, hour)
            user_prompt = build_user_prompt(question=question, analytics_data=analytics_data)

            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=SYSTEM_PROMPT)
            return LLM_response

        # check the question and call's the appropriate method
        if 'driver analytics' in question.lower():
            driverId = question.split(' ')[-1].strip()

            analytics_data = self.analytics_client.get_driver_analytics(driverId)
            user_prompt = build_user_prompt(question=question, analytics_data=analytics_data)

            LLM_response = self.LLM_service.chat(user_prompt=user_prompt, system_prompt=SYSTEM_PROMPT)
            return LLM_response
