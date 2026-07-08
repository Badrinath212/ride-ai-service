from pydantic import BaseModel

class Analytics_Request(BaseModel):
    question: str