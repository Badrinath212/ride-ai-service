import json

from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv(override=True)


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

    