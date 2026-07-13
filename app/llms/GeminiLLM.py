
import os
from openai import OpenAI


class GeminiLLM:
    def __init__(self):
        pass

    def get_client(self):
        BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
        gemini_api_key = os.getenv("GEMINI_API_KEY")
        if not gemini_api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set.")
        
        client = OpenAI(base_url=BASE_URL, api_key=gemini_api_key)
        return client;